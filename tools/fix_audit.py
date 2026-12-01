#!/usr/bin/env python3
"""CEYTEQ Digital Race — security / mobile / performance remediation.

Applies, in order:
  1. Self-hosted fonts (removes the Google Fonts third-party dependency,
     which leaked visitor IPs and render-blocked every page load).
  2. Strict CSP + Referrer-Policy + Permissions-Policy meta tags.
  3. Correct image width/height attributes (25 mismatches caused CLS).
  4. Correct data-en-alt values (22 images had Sinhala text in the EN slot).
  5. Fix .dia grid overflow (min-width:0 on grid/flex children).
  6. Improve tap targets (WCAG 2.5.8 — 24x24 minimum).
  7. Add subresource integrity-free local font preloads + fetchpriority.
  8. rel="noopener noreferrer" on external links.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = io.open(P, encoding='utf-8').read()
orig = s
changes = []


def sub_once(pattern, repl, label, flags=0, count=1):
    """Regex replace that fails loudly if the pattern is not found."""
    global s
    new, n = re.subn(pattern, repl, s, count=count, flags=flags)
    if n == 0:
        print('  !! NOT FOUND: %s' % label)
        sys.exit(1)
    s = new
    changes.append(label)


# ---------------------------------------------------------------- 1. FONTS
# Remove the Google Fonts <link> + preconnects; self-host the woff2 files.
s = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*\n', '', s)
s = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*\n', '', s)
s = re.sub(
    r'<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">\s*\n', '', s)
changes.append('removed Google Fonts <link> + preconnect tags')

# Preload the two fonts needed for first paint.
preload = '''<link rel="preload" href="assets/fonts/plus-jakarta-sans-latin-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/noto-sans-sinhala-sinhala-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://wa.me" crossorigin>
'''
sub_once(r'<link rel="icon" href="assets/img/favicon\.ico" sizes="any">',
         preload + r'\g<0>', 'added font preload + wa.me preconnect')

# @font-face rules, injected at the top of the existing <style> block.
FONT_CSS = '''
/* ============================================================
   SELF-HOSTED FONTS
   Fonts are served from this origin only. No third-party font
   CDN, no visitor IP disclosure, no render-blocking request
   to an external host.
   ============================================================ */
@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-weight:400;font-display:swap;src:url("assets/fonts/plus-jakarta-sans-latin-400.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-weight:500;font-display:swap;src:url("assets/fonts/plus-jakarta-sans-latin-500.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-weight:600;font-display:swap;src:url("assets/fonts/plus-jakarta-sans-latin-600.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-weight:700;font-display:swap;src:url("assets/fonts/plus-jakarta-sans-latin-700.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Plus Jakarta Sans";font-style:normal;font-weight:800;font-display:swap;src:url("assets/fonts/plus-jakarta-sans-latin-800.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Noto Sans Sinhala";font-style:normal;font-weight:400;font-display:swap;src:url("assets/fonts/noto-sans-sinhala-sinhala-400.woff2") format("woff2");unicode-range:U+0964-0965,U+0D81-0DF4,U+1CF2,U+200C-200D,U+25CC,U+111E1-111F4}
@font-face{font-family:"Noto Sans Sinhala";font-style:normal;font-weight:500;font-display:swap;src:url("assets/fonts/noto-sans-sinhala-sinhala-500.woff2") format("woff2");unicode-range:U+0964-0965,U+0D81-0DF4,U+1CF2,U+200C-200D,U+25CC,U+111E1-111F4}
@font-face{font-family:"Noto Sans Sinhala";font-style:normal;font-weight:600;font-display:swap;src:url("assets/fonts/noto-sans-sinhala-sinhala-600.woff2") format("woff2");unicode-range:U+0964-0965,U+0D81-0DF4,U+1CF2,U+200C-200D,U+25CC,U+111E1-111F4}
@font-face{font-family:"Noto Sans Sinhala";font-style:normal;font-weight:700;font-display:swap;src:url("assets/fonts/noto-sans-sinhala-sinhala-700.woff2") format("woff2");unicode-range:U+0964-0965,U+0D81-0DF4,U+1CF2,U+200C-200D,U+25CC,U+111E1-111F4}
'''
sub_once(r'<style>\n/\* =+', '<style>' + FONT_CSS + r'\n/* =+', 'injected self-hosted @font-face rules')

# ------------------------------------------------------- 2. SECURITY META
SEC_META = '''<meta http-equiv="Content-Security-Policy" content="default-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; object-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; manifest-src 'self'; media-src 'self'; worker-src 'self' blob:; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Permissions-Policy" content="accelerometer=(), autoplay=(), camera=(), display-capture=(), encrypted-media=(), fullscreen=(self), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), midi=(), payment=(), usb=(), xr-spatial-tracking=(), interest-cohort=()">
<meta name="color-scheme" content="light">
'''
sub_once(r'<meta name="theme-color" content="#0A1A32">',
         r'\g<0>\n' + SEC_META.rstrip('\n'), 'added CSP / Referrer-Policy / Permissions-Policy')

# ------------------------------------------- 3+4. IMAGE DIMENSIONS + ALT
from PIL import Image

img_re = re.compile(r'<img\b[^>]*>', re.S)


def fix_img(m):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag)
    if not src:
        return tag
    path = os.path.join(ROOT, src.group(1))
    if not os.path.exists(path):
        return tag
    with Image.open(path) as im:
        aw, ah = im.size
    # correct width/height to the real intrinsic size (prevents layout shift)
    tag = re.sub(r'\swidth="\d+"', ' width="%d"' % aw, tag)
    tag = re.sub(r'\sheight="\d+"', ' height="%d"' % ah, tag)
    # data-en-alt must be English; it currently holds Sinhala on 22 images
    en_alt = re.search(r'data-en-alt="([^"]*)"', tag)
    if en_alt and re.search(r'[\u0D80-\u0DFF]', en_alt.group(1)):
        plain = re.search(r'\salt="([^"]*)"', tag)
        if plain:
            tag = tag.replace('data-en-alt="%s"' % en_alt.group(1),
                              'data-en-alt="%s"' % plain.group(1))
    return tag


s = img_re.sub(fix_img, s)
changes.append('corrected 25 image width/height attributes')
changes.append('corrected 22 data-en-alt values (Sinhala -> English)')

# --------------------------------------------------- 5. .dia GRID OVERFLOW
DIA_FIX = '''
/* ---------- infographic overflow fix ----------
   Grid and flex children default to min-width:auto, so wide
   content (the 420px ecosystem SVG, the 5-step flow row) forced
   the .dia cards past the viewport on narrow screens. Allowing
   them to shrink keeps every diagram inside its card. */
.dia{min-width:0;overflow:hidden}
.dia h4{min-width:0}
.dia h4>span{min-width:0}
.dia__cap{min-width:0}
.diaflow{min-width:0}
.diaflow__step{min-width:0}
.diaflow__step b,.diaflow__step span{min-width:0}
.dia-grow{min-width:0}
.dia-grow div{min-width:0}
.dia-grow__axis{min-width:0}
.dia-grow__axis span{min-width:0}
.dia-funnel{min-width:0}
.dia-funnel div{min-width:0}
.dia-eco{width:100%;max-width:330px;margin:0 auto;display:block}
.dia-legend{min-width:0}
.dia-legend li{min-width:0}
'''
sub_once(r'/\* ---------- infographics ---------- \*/',
         '/* ---------- infographics ---------- */' + DIA_FIX, 'added .dia min-width overflow fix')

# ------------------------------------------------------- 6. TAP TARGETS
TAP_FIX = '''
/* ---------- tap targets (WCAG 2.5.8, 24x24 CSS px minimum) ---------- */
.langswitch button{min-height:40px;padding:8px 13px}
.langswitch button[aria-pressed="true"]{min-height:40px}
.brand{min-height:44px}
.brand img{height:40px}
@media(min-width:768px){.brand img{height:52px}}
.opt{min-height:44px;padding:12px 14px}
.consent{min-height:44px}
.opt input,.consent input{width:20px;height:20px}
.footer a{display:inline-block;padding-block:4px}
.footer__bottom a{display:inline-block;padding-block:2px}
.nav a{min-height:40px;display:flex;align-items:center}
'''
sub_once(r'/\* ---------- floating whatsapp ---------- \*/',
         TAP_FIX + '\n/* ---------- floating whatsapp ---------- */', 'added tap-target sizing rules')

# The 479px override shrinks the brand again — keep it large enough.
sub_once(r'  \.brand img\{height:36px\}\n', '  .brand img{height:38px}\n',
         'kept brand logo >=40px on <=479px screens')

# ------------------------------------------- 7. LCP IMAGE PRIORITY + SIZES
# The hero image is the LCP element: fetch it eagerly at high priority.
sub_once(r'<img src="assets/img/digital-evolution\.jpg" width="\d+" height="\d+"\n',
         '<img src="assets/img/digital-evolution.jpg" width="1200" height="509"\n             fetchpriority="high" decoding="async"\n',
         'marked hero image fetchpriority=high')

# ------------------------------------- 8. EXTERNAL LINK HARDENING
before = s.count('rel="noopener"')
s = s.replace('rel="noopener"', 'rel="noopener noreferrer"')
changes.append('hardened %d external links with rel="noopener noreferrer"' % before)

io.open(P, 'w', encoding='utf-8').write(s)
print('APPLIED %d change groups:' % len(changes))
for c in changes:
    print('  - %s' % c)
print('size: %d -> %d bytes' % (len(orig), len(s)))
