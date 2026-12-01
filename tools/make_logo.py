#!/usr/bin/env python3
"""
CEYTEQ brand asset preparation.

Converts the owner-supplied CEYTEQ logo render (studio background) into a
true transparent PNG, preserving the original artwork, proportions, colours
and typography.  Also derives the app icon and the social sharing preview
image from the very same source artwork - nothing is redrawn or recreated.

Usage:  python3 tools/make_logo.py [source.jpg]
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)

# Source geometry (2752 x 1536 original render)
FULL_LOCKUP_BOX = (430, 290, 2530, 1090)   # wordmark + tagline + CEYTEQ mark
MARK_BOX = (1900, 200, 2540, 1110)          # circular CEYTEQ mark


# ---------------------------------------------------------------- helpers
def dilate(mask, n=1):
    out = mask
    for _ in range(n):
        p = np.pad(out, 1, mode="constant", constant_values=False)
        out = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:] | p[1:-1, 1:-1]
    return out


def erode(mask, n=1):
    return ~dilate(~mask, n)


def alpha_from_image(rgb: Image.Image):
    """Soft alpha channel for artwork rendered on a near-white studio backdrop."""
    a = np.asarray(rgb).astype(np.float32)
    lum = a.mean(axis=2)
    sat = a.max(axis=2) - a.min(axis=2)

    m_col = np.clip((sat - 10.0) / 55.0, 0.0, 1.0)      # brand blues
    m_dark = np.clip((196.0 - lum) / 42.0, 0.0, 1.0)   # deep navy letters
    alpha = np.maximum(m_col, m_dark)

    neutral = sat < 14.0
    alpha[neutral & (lum > 196.0)] = 0.0                # soft drop shadow
    alpha[neutral & (lum > 232.0)] = 0.0                # studio backdrop haze
    alpha = np.clip(alpha, 0.0, 1.0)

    solid = alpha > 0.55
    solid = erode(dilate(solid, 3), 3)                  # seal inner highlights
    alpha = np.where(solid, 1.0, alpha)
    alpha = np.clip((alpha - 0.12) / 0.76, 0.0, 1.0)    # crisp the edge
    return alpha


def to_rgba(rgb: Image.Image, alpha: np.ndarray) -> Image.Image:
    out = rgb.convert("RGBA")
    out.putalpha(Image.fromarray((alpha * 255).astype(np.uint8), mode="L"))
    return out


def trim_rgba(img: Image.Image, pad=8):
    bbox = img.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if not bbox:
        return img
    x0, y0, x1, y1 = bbox
    w, h = img.size
    return img.crop((max(0, x0 - pad), max(0, y0 - pad),
                     min(w, x1 + pad), min(h, y1 + pad)))


def save_png(img: Image.Image, path, max_w=None):
    """Palette-quantised RGBA PNG - keeps the soft edges, ~5x smaller."""
    if max_w and img.size[0] > max_w:
        s = max_w / img.size[0]
        img = img.resize((max_w, max(1, round(img.size[1] * s))), Image.LANCZOS)
    img = img.convert("RGBA")
    try:
        img.quantize(colors=256, method=Image.FASTOCTREE).save(path, optimize=True)
    except Exception:
        img.save(path, optimize=True)


# ---------------------------------------------------------------- build
def main():
    src = sys.argv[1] if len(sys.argv) > 1 else (
        os.path.join(ROOT, "brand", "ceyteq-logo-source.jpg")
    )
    base = Image.open(src).convert("RGB")

    def cut(box):
        rgb = base.crop(box)
        return trim_rgba(to_rgba(rgb, alpha_from_image(rgb)), pad=10)

    lockup = cut(FULL_LOCKUP_BOX)
    save_png(lockup, os.path.join(OUT, "ceyteq-logo.png"), max_w=900)
    print("lockup:", lockup.size)

    mark = cut(MARK_BOX)
    save_png(mark, os.path.join(OUT, "ceyteq-mark.png"), max_w=300)
    print("mark:", mark.size)

    # app icon: mark on a navy -> blue tile
    tile = Image.new("RGB", (512, 512), (9, 24, 48))
    d = ImageDraw.Draw(tile)
    for y in range(512):
        t = y / 511.0
        d.line([(0, y), (512, y)],
               fill=(int(9 + 16 * t), int(24 + 74 * t), int(48 + 96 * t)))
    m = mark.copy()
    scale = 360 / max(m.size)
    m = m.resize((int(m.size[0] * scale), int(m.size[1] * scale)), Image.LANCZOS)
    tile.paste(m, ((512 - m.size[0]) // 2, (512 - m.size[1]) // 2), m)
    tile.save(os.path.join(OUT, "favicon-512.png"), optimize=True)
    tile.resize((192, 192), Image.LANCZOS).save(os.path.join(OUT, "favicon-192.png"), optimize=True)
    tile.resize((64, 64), Image.LANCZOS).save(os.path.join(OUT, "favicon-64.png"), optimize=True)
    tile.save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
    print("favicon written")

    build_og(lockup)
    print("og written")


def build_og(lockup: Image.Image):
    W, H = 1200, 630
    canvas = Image.new("RGB", (W, H), (8, 22, 45))
    d = ImageDraw.Draw(canvas)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)],
               fill=(int(8 + 10 * t), int(22 + 42 * t), int(45 + 72 * t)))
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((820, -260, 1560, 480), fill=(26, 128, 196))
    gd.ellipse((-360, 320, 560, 1000), fill=(12, 66, 132))
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    canvas = Image.fromarray(
        np.clip(np.asarray(canvas).astype(np.int16) +
                (np.asarray(glow).astype(np.int16) * 0.5), 0, 255).astype(np.uint8)
    )
    d = ImageDraw.Draw(canvas)

    # light brand plate holding the untouched logo artwork
    lm = lockup.copy()
    s = 400 / max(lm.size)
    lm = lm.resize((int(lm.size[0] * s), int(lm.size[1] * s)), Image.LANCZOS)
    plate = Image.new("RGBA", (lm.size[0] + 56, lm.size[1] + 48), (255, 255, 255, 255))
    plate.paste(lm, (28, 24), lm)
    canvas.paste(plate, (56, 48), plate)

    f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 74)
    f_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 31)
    f_tag = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 27)

    d.text((56, 288), "DIGITAL RACE", font=f_title, fill=(255, 255, 255))
    d.text((58, 386), "Empowering Digital Evolution", font=f_sub, fill=(146, 204, 235))
    d.rounded_rectangle((56, 452, 468, 508), radius=28, fill=(70, 178, 222))
    d.text((84, 465), "USD 50  Monthly Program", font=f_tag, fill=(6, 26, 48))
    d.text((56, 548), "ceyteq.online   |   +94 78 860 7143", font=f_sub, fill=(120, 162, 198))
    canvas.save(os.path.join(OUT, "ceyteq-og.jpg"), quality=90, optimize=True)


if __name__ == "__main__":
    main()
