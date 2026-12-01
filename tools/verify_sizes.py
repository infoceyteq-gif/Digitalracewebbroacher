#!/usr/bin/env python3
"""Verify every `sizes` descriptor against the measured layout boxes.

`sizes` is the contract between the stylesheet and the browser's image
selection: it tells the browser how many CSS pixels wide the image will
actually be painted.  If it *over*-states the width the browser downloads a
larger candidate than it needs (wasted bytes); if it *under*-states it the
browser paints a smaller image than the box and the picture turns soft.

This tool replays the whole selection exactly as a browser does:

  1.  the first `sizes` entry whose media query matches the viewport wins,
      and the last entry (no media query) is the default;
  2.  the chosen entry is multiplied by the device pixel ratio;
  3.  the browser picks the smallest candidate in the `srcset` that is at
      least that wide;
  4.  the picture is painted with `object-fit: cover`, so the source is
      scaled by max(boxW/srcW, boxH/srcH) and then by the DPR - the
      "magnification".  Magnification <= 1.15 is crisp, above that the
      image is visibly soft.

`tools/measured_geometry.json` holds the CSS width and height that Chromium
actually measured for all 23 images at 33 viewport widths.

    python3 tools/verify_sizes.py [measurements.json]

Exit status is non-zero when any image would be soft or wastefully large.
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')

# viewport width -> device pixel ratio, the same list the Chromium quality
# probe replays
DPRS = {320: [1, 2], 360: [1, 2, 3], 375: [3], 390: [2, 3], 412: [2.625],
        430: [3], 600: [2], 768: [1, 2], 820: [2], 940: [2], 960: [2],
        1024: [1, 2], 1080: [2], 1180: [2], 1280: [1], 1440: [1, 2],
        1920: [2]}

SOFT_LIMIT = 1.15        # magnification above this is visibly soft
WASTE_LIMIT = 1.35       # a candidate this much larger than needed is waste


def parse_sizes(descriptor):
    """Split a `sizes` attribute into (max_width, expression) pairs."""
    parts, depth, cur = [], 0, ''
    for ch in descriptor:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur.strip())

    out = []
    for part in parts:
        m = re.match(r'^\(\s*max-width\s*:\s*(\d+(?:\.\d+)?)px\s*\)\s*(.+)$', part)
        out.append((float(m.group(1)), m.group(2).strip()) if m else (None, part))
    return out


def evaluate(expr, viewport):
    """Evaluate one `sizes` expression (px or calc()) at a viewport width."""
    expr = expr.strip()
    if expr.endswith('px'):
        return float(expr[:-2])
    m = re.match(r'^calc\((.*)\)$', expr)
    if not m:
        raise ValueError('cannot evaluate %r' % expr)
    total = 0.0
    for sign, num, unit in re.findall(r'([+-]?)\s*([0-9.]*)\s*(vw|px)', m.group(1)):
        v = float(num)
        if unit == 'vw':
            v = v * viewport / 100.0
        total += -v if sign == '-' else v
    return total


def pick(entries, viewport):
    """The browser's rule: first matching media query, else the last entry."""
    chosen = entries[-1][1]
    for maxw, expr in entries:
        if maxw is None:
            continue
        if viewport <= maxw:
            chosen = expr
            break
    return chosen


def parse_srcset(srcset):
    """[(url, intrinsic width)] from a `srcset` attribute."""
    out = []
    for part in srcset.split(','):
        part = part.strip()
        if not part:
            continue
        bits = part.split()
        width = int(bits[-1][:-1]) if bits[-1].endswith('w') else None
        out.append((bits[0], width))
    return out


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        ROOT, 'tools', 'measured_geometry.json')
    geo = json.load(io.open(path, encoding='utf-8'))
    html = io.open(P, encoding='utf-8').read()

    tags = {}
    for m in re.finditer(r'<img\b[^>]*>', html):
        tag = m.group(0)
        if 'sizes=' not in tag or 'srcset=' not in tag:
            continue
        src = re.search(r'src="assets/img/([^"]+)"', tag)
        if src:
            tags[src.group(1)] = tag

    soft = 0
    waste = 0
    print('%-34s %7s %7s %7s %7s' % ('image', 'crisp', 'soft', 'waste', 'worst mag'))
    for fn, entry in sorted(geo.items()):
        tag = tags.get(fn)
        if tag is None:
            print('%-34s  MISSING from index.html' % fn)
            soft += 1
            continue
        desc = re.search(r'sizes="([^"]*)"', tag).group(1)
        srcset = re.search(r'srcset="([^"]*)"', tag).group(1)
        cands = sorted(w for _, w in parse_srcset(srcset) if w)
        entries = parse_sizes(desc)
        widths, heights = entry['widths'], entry.get('heights', {})

        n_crisp = n_soft = n_waste = 0
        worst_mag = 0.0
        for vw, dprs in DPRS.items():
            key = str(vw)
            if key not in widths:
                continue
            box_w = widths[key]
            box_h = heights.get(key, box_w)
            stated = evaluate(pick(entries, vw), vw)
            for dpr in dprs:
                need_px = stated * dpr
                picked = min((c for c in cands if c >= need_px), default=cands[-1])
                ratio = entry['ratio']
                src_h = picked / ratio
                scale = max(box_w / picked, box_h / src_h)
                mag = scale * dpr
                worst_mag = max(worst_mag, mag)
                if mag > SOFT_LIMIT:
                    n_soft += 1
                else:
                    n_crisp += 1
                # A descriptor that over-states the box makes the browser
                # download a *larger* candidate than the real box needs.
                # That is the only kind of waste the descriptor can cause;
                # the gap between the candidate and the true need is simply
                # the granularity of the ladder.
                true_px = box_w * dpr
                best = min((c for c in cands if c >= true_px), default=cands[-1])
                if picked > best:
                    n_waste += 1
        soft += n_soft
        waste += n_waste
        flag = '' if n_soft == 0 else '  <-- SOFT'
        print('%-34s %7d %7d %7d %7.2f%s'
              % (fn, n_crisp, n_soft, n_waste, worst_mag, flag))

    print()
    print('soft: %d   descriptor waste: %d' % (soft, waste))
    if soft or waste:
        print('PROBLEMS FOUND')
        return 1
    print('OK - every image stays crisp and no descriptor over-selects a candidate')
    return 0


if __name__ == '__main__':
    sys.exit(main())
