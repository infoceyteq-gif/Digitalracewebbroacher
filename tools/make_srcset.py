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
#
# The 1200w tier only exists for the photographs whose master is wider than
# 1200 px - the tier generator skips any target that is not smaller than the
# master, so the twenty-one 1200 px masters keep their 400/600/800 ladder and
# the four enlarged photographs gain 400/600/800/1200 plus their master.
TIERS = [('xs', 400), ('sm', 600), ('md', 800), ('lg', 1200)]

# Images that must not be offered the 400w candidate.
#
# The rule: an image drawn with `object-fit: cover` into a box whose aspect
# ratio differs from the source's has to be scaled UP to cover the box, and
# that cover factor multiplies the source width the box really needs.  When
# the factor is high, a 400w candidate leaves the image visibly soft.
#
#   cover factor = source ratio / box ratio
#   .media 16/11 box   vs 1.83 source  -> 1.26
#   .module__img 16/10 box vs 1.83    -> 1.15
#
# The two images that used to break this rule - the 4/3 hero frame and the
# 4/5 "business confidence" media - were re-rendered at their display aspect
# ratio, so their cover factor is now 1.00 and the 400w tier is safe for
# them as well.  The set is kept as the place to record any future image
# that has to be excluded.
NO_XS = set()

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


def master_size(fn):
    """Intrinsic size of the master file - not every master is 1200 px."""
    with Image.open(os.path.join(IMG, fn)) as im:
        return im.size


def add_srcset(m):
    global count
    tag = m.group(0)
    sm = re.search(r'src="assets/img/([^"]+\.jpg)"', tag)
    if not sm:
        return tag
    fn = sm.group(1)
    if fn == 'ceyteq-og.jpg':
        return tag
    if 'srcset=' not in tag:
        return tag

    # already wired - rebuild the candidate list from scratch
    mw, mh = master_size(fn)
    cands = []
    for sub, target_w in TIERS:
        if sub == 'xs' and fn in NO_XS:
            continue
        if target_w >= mw:
            continue
        cands.append('assets/img/%s/%s %dw' % (sub, fn, target_w))
    cands.append('assets/img/%s %dw' % (fn, mw))
    srcset = 'srcset="%s"' % ', '.join(cands)
    new_tag = re.sub(r'srcset="[^"]*"', srcset, tag)
    # keep the intrinsic size attributes in step with the master so the
    # browser reserves the right box and the page never shifts
    new_tag = re.sub(r'width="\d+"', 'width="%d"' % mw, new_tag)
    new_tag = re.sub(r'height="\d+"', 'height="%d"' % mh, new_tag)
    if new_tag != tag:
        count += 1
    return new_tag


s = re.sub(r'<img\b[^>]*>', add_srcset, s)
io.open(p, 'w', encoding='utf-8').write(s)
print('\nWired %d <img> tags with a measured candidate list' % count)
