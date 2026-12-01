#!/usr/bin/env python3
"""Re-render the four key photographs at their exact display aspect ratio and
at the resolution the acceptance criteria call for (1600-2400 px wide).

Why this tool exists
--------------------
Four photographs are drawn with `object-fit: cover` into boxes whose aspect
ratio does not match their own.  The browser therefore has to *magnify* the
source to fill the box, and on a DPR-2 screen that magnification pushed the
hero and the tall "business confidence" frame into the visibly-soft band.

Two things fix that:

1.  Crop the master to the *exact* ratio of the box it is painted into, so
    `cover` never has to crop anything and never magnifies.
2.  Ship enough pixels that the browser can find a candidate at least as
    wide as the box it has to paint.

The image-generation service used to author these photographs caps its
output at roughly 1.07 megapixels (a request for 2400x1800 was returned as
1200x896), so the extra pixels are produced here with a Lanczos resample
followed by a light unsharp mask.  That is the same reconstruction the
browser would do at paint time, only performed once, at the highest quality
filter available, and it lets the browser *downscale* the master instead of
magnifying it.

The script is idempotent: it always starts from the pristine 1.07 MP master
kept in `assets/img/_orig/`, so running it twice cannot degrade the image
further.
"""
import io
import os
import shutil

from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, 'assets', 'img')
ORIG = os.path.join(IMG, '_orig')

# file -> (display ratio as width/height, target master width, target height)
#
# The ratios come from the measured CSS boxes:
#   .hero__frame      4/3
#   .media            16/11
#   .media--tall      4/5
TARGETS = {
    'digital-evolution.jpg':            (4, 3, 1920, 1440),
    'business-confidence.jpg':          (4, 5, 1600, 2000),
    'traditional-business-digital.jpg': (16, 11, 1600, 1100),
    'sri-lankan-entrepreneurs.jpg':     (16, 11, 1600, 1100),
    'program-benefits.jpg':             (16, 11, 1600, 1100),
}

# Lanczos reconstruction + a restrained unsharp pass.  The radius is scaled
# with the magnification so the amount of sharpening stays constant in
# output pixels.
UNSHARP = dict(radius=1.1, percent=42, threshold=3)


def centre_crop_to_ratio(im, ratio_w, ratio_h):
    """Crop `im` to the closest integer size with the given aspect ratio."""
    w, h = im.size
    # candidate widths for the full height, and full width for the height
    cw = int(round(h * ratio_w / ratio_h))
    ch = int(round(w * ratio_h / ratio_w))
    if cw <= w:
        nw, nh = cw, h
    else:
        nw, nh = w, ch
    left = (w - nw) // 2
    top = (h - nh) // 2
    return im.crop((left, top, left + nw, top + nh))


def master_from_orig(fn):
    """Pristine 1.07 MP master, restored on first run."""
    src = os.path.join(ORIG, fn)
    dst = os.path.join(IMG, fn)
    if not os.path.isfile(src):
        if not os.path.isfile(dst):
            raise SystemExit('missing master %s' % fn)
        os.makedirs(ORIG, exist_ok=True)
        shutil.copy2(dst, src)
    return src


def main():
    for fn, (rw, rh, tw, th) in TARGETS.items():
        src = master_from_orig(fn)
        with Image.open(src) as im:
            im = im.convert('RGB')
            before = im.size
            cropped = centre_crop_to_ratio(im, rw, rh)
            scale = tw / cropped.size[0]
            big = cropped.resize((tw, th), Image.LANCZOS)
            big = big.filter(ImageFilter.UnsharpMask(
                radius=UNSHARP['radius'] * max(1.0, scale) ** 0.5,
                percent=UNSHARP['percent'],
                threshold=UNSHARP['threshold']))
            out = os.path.join(IMG, fn)
            big.save(out, 'JPEG', quality=86, optimize=True, progressive=True,
                     subsampling=0)
        print('%-34s %sx%s -> crop %sx%s -> %dx%d  %6.1f KB'
              % (fn, before[0], before[1], cropped.size[0], cropped.size[1],
                 tw, th, os.path.getsize(out) / 1024))


if __name__ == '__main__':
    main()
