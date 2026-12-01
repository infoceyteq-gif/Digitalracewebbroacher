#!/usr/bin/env python3
"""Generate 600px-wide responsive variants of every programme photograph and
wire <img srcset> into index.html.

Mobile screens render these images at 320-430 CSS px but were downloading the
full 1200 px master (~120 KB each). A 600 px variant roughly halves the
transfer for phone users while staying sharp on 2x displays.
"""
import io, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'assets', 'img')
SMALL_DIR = os.path.join(IMG, 'sm')
os.makedirs(SMALL_DIR, exist_ok=True)

TARGET_W = 600
made = []

for fn in sorted(os.listdir(IMG)):
    if not fn.endswith('.jpg'):
        continue
    if fn == 'ceyteq-og.jpg':
        continue  # OG image is not rendered in the page
    src = os.path.join(IMG, fn)
    with Image.open(src) as im:
        w, h = im.size
        if w < TARGET_W:
            continue
        ratio = h / w
        nw, nh = TARGET_W, round(TARGET_W * ratio)
        small = im.convert('RGB').resize((nw, nh), Image.LANCZOS)
        out = os.path.join(SMALL_DIR, fn)
        small.save(out, 'JPEG', quality=78, optimize=True, progressive=True)
    made.append((fn, os.path.getsize(src), os.path.getsize(out), nw, nh))

print('Generated %d responsive variants:' % len(made))
t_before = sum(m[1] for m in made)
t_after = sum(m[2] for m in made)
for fn, a, b, nw, nh in made:
    print('  %-40s %6.1f KB -> %6.1f KB  (%dx%d)' % (fn, a / 1024, b / 1024, nw, nh))
print('TOTAL %6.1f KB -> %6.1f KB  (-%.0f%%)' % (
    t_before / 1024, t_after / 1024, 100 * (1 - t_after / t_before)))

# ---- wire srcset into index.html -------------------------------------
p = os.path.join(ROOT, 'index.html')
s = io.open(p, encoding='utf-8').read()
orig = s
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
        return tag
    # sizes: full-bleed-ish inside a 1200px wrap; module images are ~1/2 of a
    # 2-col grid on desktop and full width on mobile.
    if 'module__img' in tag:
        sizes = '(max-width:767px) 92vw, (max-width:1100px) 46vw, 560px'
    elif 'hero__frame' in tag:
        sizes = '(max-width:767px) 92vw, 520px'
    else:
        sizes = '(max-width:767px) 92vw, (max-width:1100px) 46vw, 560px'
    new = ('srcset="assets/img/sm/%s 600w, assets/img/%s 1200w" sizes="%s" '
           % (fn, fn, sizes))
    tag = tag.replace('src="assets/img/%s"' % fn,
                      'src="assets/img/%s" %s' % (fn, new), 1)
    count += 1
    return tag


s = re.sub(r'<img\b[^>]*>', add_srcset, s)
io.open(p, 'w', encoding='utf-8').write(s)
print('\nAdded srcset to %d <img> tags' % count)
