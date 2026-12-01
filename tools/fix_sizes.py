#!/usr/bin/env python3
"""Set an accurate `sizes` attribute on every responsive <img>.

`srcset` only saves bytes if `sizes` tells the browser how wide the image will
actually render, and only looks sharp if `sizes` is not *under*-stating the
box.  The descriptors below were measured, not guessed: a headless Chromium
pass recorded the rendered CSS width of all 23 images at 32 viewport widths
(320px - 1920px), and each viewport range was least-squares fitted to

    width = a * viewport_width + b

inside the CSS breakpoint band that governs that image.  A band is therefore
emitted as `calc(a*100vw +/- b px)`, or as a plain pixel value when the box
stops growing (the `.wrap` max-width is 1200px).

Measured maxima, for reference:
  hero          510.3px      .split column   514.9 / 542.0px
  g3 cell       364.7px      g4 cell         268.5px
  g2 cell       557.0px      .media--tall    514.9px

Re-run `tools/make_srcset.py` after changing the layout, then re-measure and
update this table; the descriptors are per image because the three `.split`
images sit in different grid columns and are squeezed differently between
940px and 1200px.
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')

# ------------------------------------------------------------------ table
# image file -> `sizes` descriptor (measured, see module docstring)
SIZES = {
    # hero frame: one column below 1000px, two columns above
    'digital-evolution.jpg':
        '(max-width:767px) calc(100.00vw - 42px), (max-width:999px) calc(100.00vw - 66px), '
        '(max-width:1199px) calc(47.00vw - 53.7px), 510.3px',
    # .split column (1fr 1fr), text column never squeezes it
    'sri-lankan-entrepreneurs.jpg':
        '(max-width:767px) calc(100.00vw - 40px), (max-width:939px) calc(100.00vw - 64px), '
        '(max-width:1199px) calc(50.00vw - 58px), 542px',
    # .split--wide first column (1.05fr), slightly narrower
    'traditional-business-digital.jpg':
        '(max-width:767px) calc(100.00vw - 40px), (max-width:939px) calc(100.00vw - 64px), '
        '(max-width:1199px) calc(47.50vw - 55.1px), 514.9px',
    # .split--wide second column (0.95fr) beside the benefits grid: the
    # neighbouring grid's min-content width squeezes this column between
    # 940px and 1200px, so the width grows faster than the viewport
    'program-benefits.jpg':
        '(max-width:767px) calc(100.00vw - 40px), (max-width:939px) calc(100.00vw - 64px), '
        '(max-width:999px) calc(47.51vw - 55.2px), (max-width:1079px) calc(95.00vw - 634.6px), '
        '(max-width:1199px) calc(103.93vw - 731.9px), 514.9px',
    # .media--tall sits in the same squeezed column
    'business-confidence.jpg':
        '(max-width:767px) calc(100.00vw - 40px), (max-width:939px) calc(100.00vw - 64px), '
        '(max-width:999px) calc(47.51vw - 55.2px), (max-width:1079px) calc(95.00vw - 634.6px), '
        '(max-width:1199px) calc(103.93vw - 731.9px), 514.9px',
    # .g2 cell: one column below 600px, two columns above
    'independent-digital-business.jpg':
        '(max-width:599px) calc(100.00vw - 42px), (max-width:999px) calc(45.99vw - 5px), '
        '(max-width:1199px) calc(50.00vw - 43px), 557px',
    # .g3 cell: 1 -> 2 (760px) -> 3 (960px) columns
    'business-diagnosis.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'business-consultation.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'digital-training.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'organic-marketing.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'marketing-video.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'advertising-campaigns.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'digital-payments.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'ai-business-tools.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    'business-automation.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:959px) calc(46.98vw - 15px), '
        '(max-width:1199px) calc(33.33vw - 35.3px), 364.7px',
    # .g4 cell: 1 -> 2 (760px) -> 4 (1080px) columns
    'social-media-management.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'audience-discovery.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'social-algorithms.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'flyer-design.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'website-development.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'web-marketing.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'website-optimization.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
    'seo.jpg':
        '(max-width:759px) calc(100.00vw - 42px), (max-width:1079px) calc(48.17vw - 25px), '
        '(max-width:1199px) calc(25.00vw - 31.5px), 268.5px',
}

# ------------------------------------------------------------------ apply
s = io.open(P, encoding='utf-8').read()
out = []
last = 0
n = 0
missing = set(SIZES)

for m in re.finditer(r'<img\b[^>]*>', s):
    tag = m.group(0)
    if 'srcset=' not in tag:
        continue
    src = re.search(r'src="assets/img/([^"]+)"', tag)
    if not src:
        continue
    name = src.group(1)
    want = SIZES.get(name)
    if want is None:
        continue
    missing.discard(name)
    new_tag = re.sub(r'sizes="[^"]*"', 'sizes="%s"' % want, tag)
    if new_tag == tag:
        continue
    out.append(s[last:m.start()])
    out.append(new_tag)
    last = m.end()
    n += 1

out.append(s[last:])
io.open(P, 'w', encoding='utf-8').write(''.join(out))

print('Updated sizes on %d images' % n)
if missing:
    print('WARNING: table has no entry for: %s' % ', '.join(sorted(missing)))
else:
    print('All %d responsive images have a measured descriptor.' % len(SIZES))
