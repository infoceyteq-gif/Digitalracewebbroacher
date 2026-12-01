#!/usr/bin/env python3
"""Generate responsive image variants and wire <img srcset> into index.html.

Why four widths instead of two
------------------------------
A phone at 360-430 CSS px renders a full-width image at roughly 330-380 CSS px.
The device pixel ratio then decides which source is needed:

    DPR 1   ->  330-380 device px   -> the 400w or 600w variant
    DPR 2   ->  660-760 device px   -> the 800w variant  (was 1200w)
    DPR 3   ->  990-1140 device px  -> the 1200w master

With only a 600w and a 1200w candidate, every DPR-2 and DPR-3 phone was
forced onto the 1200 px master (up to 163 KB each). Adding an 800w tier cuts
the payload for the very large DPR-2 segment by roughly a third while keeping
the 1200 px master for the 3x screens that genuinely need it.

The 400w tier exists for the other end of the range: a `.g3` / `.g4` grid cell
is only 238-365 CSS px wide on a desktop, so a DPR-1 screen was downloading
the 600w variant (35 KB) for a 268 px box. The 400w variant roughly halves
that.
"""
import io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'assets', 'img')

# (directory, target width)
TIERS = [('xs', 400), ('sm', 600), ('md', 800)]

# Images that must not be offered the 400w candidate.
#
# Both are drawn with `object-fit: cover` into a box whose aspect ratio is much
# narrower than the source's, so the browser has to scale the source up to
# cover the box height:
#   digital-evolution.jpg    1200x509 source in a 4/3 box   (1.77x cover factor)
#   business-confidence.jpg  1200x655 source in a 4/5 box   (2.29x cover factor)
#
# That factor multiplies the source width the box really needs, so a 400w
# candidate leaves them visibly soft on a DPR-1 screen (measured magnification
# 1.23-1.94 instead of 0.82-1.29).  Every other image has a cover factor of
# 1.15-1.26 and stays sharp on the 400w variant, which is where the tier pays
# for itself: a .g3/.g4 grid cell is only 238-365 CSS px wide, so a DPR-1
# screen was downloading the 600w variant for a 268 px box.
NO_XS = {'digital-evolution.jpg', 'business-confidence.jpg'}

made = []

for sub, target_w in TIERS:
    outdir = os.path.join(IMG, sub)
    os.makedirs(outdir, exist_ok=True)
    for fn in sorted(os.listdir(IMG)):
        if not fn.endswith('.jpg') or fn == 'ceyteq-og.jpg':
            continue
        if sub == 'xs' and fn in NO_XS:
            continue
        src = os.path.join(IMG, fn)
        if not os.path.isfile(src):
            continue
        with Image.open(src) as im:
            w, h = im.size
            if w <= target_w:
                continue
            ratio = h / w
            nw, nh = target_w, round(target_w * ratio)
            small = im.convert('RGB').resize((nw, nh), Image.LANCZOS)
            out = os.path.join(outdir, fn)
            small.save(out, 'JPEG', quality=78, optimize=True, progressive=True)
        made.append((sub, fn, os.path.getsize(src), os.path.getsize(out), nw, nh))

for sub in dict.fromkeys(m[0] for m in made):
    rows = [m for m in made if m[0] == sub]
    b = sum(m[2] for m in rows)
    a = sum(m[3] for m in rows)
    print('%s/ : %d files, %6.1f KB -> %6.1f KB (-%.0f%%)'
          % (sub, len(rows), b / 1024, a / 1024, 100 * (1 - a / b)))

# ---- wire srcset into index.html -------------------------------------
p = os.path.join(ROOT, 'index.html')
s = io.open(p, encoding='utf-8').read()

count = 0


def add_srcset(m):
    global count
    tag = m.group(0)
    sm = re.search(r'src="assets/img/([^"]+\.jpg)"', tag)
    if not sm:
        return tag
    fn = sm.group(1)
    if fn == 'ceyteq-og.jpg':
        return tag
    if 'srcset=' in tag:
        # already wired - rebuild the candidate list from scratch
        if fn in NO_XS:
            srcset = ('srcset="assets/img/sm/%s 600w, assets/img/md/%s 800w, '
                       'assets/img/%s 1200w"' % (fn, fn, fn))
        else:
            srcset = ('srcset="assets/img/xs/%s 400w, assets/img/sm/%s 600w, '
                       'assets/img/md/%s 800w, assets/img/%s 1200w"'
                       % (fn, fn, fn, fn))
        new_tag = re.sub(r'srcset="[^"]*"', srcset, tag)
        if new_tag != tag:
            count += 1
        return new_tag
    return tag


s = re.sub(r'<img\b[^>]*>', add_srcset, s)
io.open(p, 'w', encoding='utf-8').write(s)
print('\nWired %d <img> tags with the 400w / 600w / 800w / 1200w candidate list'
      % count)
