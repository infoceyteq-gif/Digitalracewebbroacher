#!/usr/bin/env python3
"""
CEYTEQ — Digital Race
Original brand-consistent SVG illustrations for the program visuals.

Every illustration is drawn in the CEYTEQ palette (light blue, deep navy,
charcoal, white, soft grey) on an 800x500 canvas and shares one visual
language so the whole site reads as a single design system.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")
os.makedirs(OUT, exist_ok=True)

W, H = 800, 500

NAVY = "#0A1A32"
NAVY7 = "#0F2645"
BLUE6 = "#1B8AC4"
BLUE5 = "#31A0DA"
BLUE4 = "#5FBEEA"
BLUE3 = "#96D6F2"
BLUE1 = "#E6F4FC"
BLUE05 = "#F5FBFE"
GREY = "#8A96A5"

HEAD = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="1200" height="750" preserveAspectRatio="xMidYMid slice" role="img" aria-labelledby="t d">
<title id="t">__TITLE__</title><desc id="d">__DESC__</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#F2FAFE"/><stop offset="1" stop-color="#DCEEF9"/>
  </linearGradient>
  <linearGradient id="arc" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#5FBEEA" stop-opacity=".30"/><stop offset="1" stop-color="#0F2645" stop-opacity=".12"/>
  </linearGradient>
  <linearGradient id="navy" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#153258"/><stop offset="1" stop-color="#0A1A32"/>
  </linearGradient>
  <linearGradient id="blue" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#5FBEEA"/><stop offset="1" stop-color="#1B8AC4"/>
  </linearGradient>
  <linearGradient id="blueSoft" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#E6F4FC"/><stop offset="1" stop-color="#BFE4F6"/>
  </linearGradient>
  <filter id="sh" x="-30%" y="-30%" width="160%" height="160%">
    <feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#0A1A32" flood-opacity=".16"/>
  </filter>
  <filter id="shs" x="-30%" y="-30%" width="160%" height="160%">
    <feDropShadow dx="0" dy="5" stdDeviation="7" flood-color="#0A1A32" flood-opacity=".13"/>
  </filter>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
    <path d="M40 0H0V40" fill="none" stroke="#1B8AC4" stroke-opacity=".09" stroke-width="1"/>
  </pattern>
</defs>
<rect width="800" height="500" fill="url(#bg)"/>
<rect width="800" height="500" fill="url(#grid)"/>
<g opacity=".55" aria-hidden="true">
  <path d="M800 0v150a150 150 0 0 1-150 150H650a150 150 0 0 0 150 150v50a200 200 0 0 1-200-200h50a100 100 0 0 0 100 100V0z" fill="url(#arc)"/>
  <circle cx="700" cy="330" r="120" fill="none" stroke="#1B8AC4" stroke-opacity=".16" stroke-width="18"/>
  <circle cx="700" cy="330" r="62" fill="none" stroke="#31A0DA" stroke-opacity=".2" stroke-width="14"/>
</g>
"""

FOOT = "</svg>\n"


def save(name, title, desc, body):
    svg = HEAD.replace("__TITLE__", title).replace("__DESC__", desc) + body + FOOT
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("  %-34s %6d bytes" % (name, len(svg.encode("utf-8"))))


# ----------------------------------------------------------------- pieces
def window(x, y, w, h, title=None):
    """Browser window frame."""
    s = '<g filter="url(#sh)"><rect x="%d" y="%d" width="%d" height="%d" rx="18" fill="#fff"/>' % (x, y, w, h)
    s += '<rect x="%d" y="%d" width="%d" height="46" rx="18" fill="url(#navy)"/>' % (x, y, w)
    s += '<rect x="%d" y="%d" width="%d" height="24" fill="url(#navy)"/>' % (x, y + 22, w)
    s += '<circle cx="%d" cy="%d" r="6" fill="#5FBEEA"/>' % (x + 26, y + 23)
    s += '<circle cx="%d" cy="%d" r="6" fill="#31A0DA"/>' % (x + 46, y + 23)
    s += '<circle cx="%d" cy="%d" r="6" fill="#96D6F2"/>' % (x + 66, y + 23)
    s += '<rect x="%d" y="%d" width="%d" height="14" rx="7" fill="#fff" opacity=".22"/>' % (x + 92, y + 16, w - 130)
    s += "</g>"
    return s


def bars(x, y, rows, gap=14, h=10, color=BLUE1):
    s = ""
    for i, ww in enumerate(rows):
        s += '<rect x="%d" y="%d" width="%d" height="%d" rx="5" fill="%s"/>' % (
            x, y + i * (h + gap), ww, h, color if i else BLUE4)
    return s


def person(x, y, s=1.0, color=NAVY7, accent=BLUE5):
    return (
        '<g transform="translate(%d,%d) scale(%s)">'
        '<circle cx="0" cy="0" r="26" fill="%s"/>'
        '<path d="M-34 96c0-20 15-34 34-34s34 14 34 34v10h-68z" fill="%s"/>'
        '<rect x="-46" y="104" width="92" height="12" rx="6" fill="%s"/>'
        '</g>' % (x, y, s, color, color, accent)
    )


# ----------------------------------------------------------------- images
def il_flyer():
    b = '<g filter="url(#sh)">'
    b += '<g transform="rotate(-9 320 250)"><rect x="190" y="120" width="230" height="300" rx="14" fill="#D9EDF9"/>'
    b += '<rect x="206" y="136" width="198" height="268" rx="10" fill="#fff"/></g>'
    b += '<g transform="rotate(7 470 250)"><rect x="360" y="110" width="230" height="300" rx="14" fill="#C6E6F6"/>'
    b += '<rect x="376" y="126" width="198" height="268" rx="10" fill="#fff"/></g>'
    b += '<g filter="url(#shs)"><rect x="286" y="132" width="240" height="310" rx="14" fill="#fff"/>'
    b += '<rect x="286" y="132" width="240" height="86" rx="14" fill="url(#blue)"/>'
    b += '<rect x="286" y="200" width="240" height="18" fill="url(#blue)"/>'
    b += '<rect x="306" y="236" width="200" height="92" rx="8" fill="url(#blueSoft)"/>'
    b += '<circle cx="470" cy="282" r="26" fill="#fff" opacity=".85"/>'
    b += '<path d="M462 270l24 12-24 12z" fill="%s"/>' % BLUE6
    b += bars(306, 348, [170, 130, 150])
    b += '<rect x="306" y="410" width="96" height="20" rx="10" fill="%s"/></g>' % NAVY
    b += "</g>"
    # pen
    b += ('<g transform="rotate(38 640 300)" filter="url(#shs)">'
          '<rect x="620" y="170" width="34" height="190" rx="12" fill="url(#navy)"/>'
          '<rect x="620" y="170" width="34" height="70" rx="12" fill="%s"/>'
          '<path d="M620 360h34l-17 44z" fill="%s"/>'
          '</g>' % (BLUE5, BLUE3))
    b += ('<circle cx="690" cy="140" r="26" fill="%s" opacity=".85"/>'
          '<path d="M678 140h24M690 128v24" stroke="#fff" stroke-width="4" stroke-linecap="round"/>' % BLUE5)
    return b


def il_video():
    b = '<g filter="url(#sh)"><rect x="250" y="150" width="300" height="200" rx="20" fill="url(#navy)"/>'
    b += '<rect x="278" y="180" width="244" height="140" rx="12" fill="url(#blue)"/>'
    b += '<circle cx="400" cy="250" r="46" fill="#fff" opacity=".92"/>'
    b += '<path d="M388 228l40 22-40 22z" fill="%s"/></g>' % NAVY
    b += '<rect x="170" y="190" width="70" height="42" rx="14" fill="%s"/>' % NAVY7
    b += '<rect x="560" y="190" width="70" height="42" rx="14" fill="%s"/>' % NAVY7
    # light rays
    for a, x1, y1, x2, y2 in ((0, 300, 110, 360, 150), (1, 400, 100, 400, 150), (2, 500, 110, 440, 150)):
        b += '<path d="M%d %d L%d %d" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".55"/>' % (x1, y1, x2, y2, BLUE4)
    # film strip
    b += '<g opacity=".95">'
    for i in range(6):
        x = 180 + i * 78
        b += '<rect x="%d" y="386" width="58" height="44" rx="8" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, BLUE3)
        b += '<rect x="%d" y="396" width="38" height="24" rx="4" fill="url(#blueSoft)"/>' % (x + 10)
    b += "</g>"
    return b


def il_ads():
    b = '<g filter="url(#sh)">'
    b += '<path d="M250 205h150l96-62v214l-96-62H250z" fill="url(#navy)"/>'
    b += '<rect x="230" y="188" width="34" height="186" rx="16" fill="%s"/>' % BLUE5
    b += '<path d="M500 200h46c14 0 22 10 22 22v56c0 12-8 22-22 22h-46z" fill="%s" opacity=".85"/></g>' % BLUE6
    # targeting arcs
    for r, o in ((120, .16), (92, .26), (62, .4)):
        b += '<circle cx="600" cy="250" r="%d" fill="none" stroke="%s" stroke-width="5" opacity="%.2f"/>' % (r, BLUE5, o)
    b += '<circle cx="600" cy="250" r="16" fill="%s"/>' % NAVY7
    # rising bars
    b += '<g opacity=".95">'
    for i, h in enumerate((52, 84, 118)):
        b += '<rect x="%d" y="%d" width="44" height="%d" rx="10" fill="url(#blue)"/>' % (300 + i * 60, 400 - h, h)
    b += "</g>"
    b += '<path d="M296 300 L420 236 L516 200" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>' % NAVY7
    b += '<circle cx="516" cy="200" r="10" fill="%s"/>' % NAVY7
    return b


def il_webdev():
    b = window(150, 110, 420, 290)
    b += '<rect x="178" y="182" width="200" height="26" rx="13" fill="url(#navy)"/>'
    b += '<rect x="178" y="222" width="150" height="14" rx="7" fill="%s"/>' % BLUE1
    b += '<rect x="178" y="248" width="120" height="14" rx="7" fill="%s"/>' % BLUE1
    b += '<rect x="404" y="222" width="138" height="86" rx="10" fill="url(#blueSoft)"/>'
    b += '<circle cx="472" cy="265" r="24" fill="#fff" opacity=".9"/>'
    b += '<path d="M464 255l20 10-20 10z" fill="%s"/>' % BLUE6
    b += '<rect x="178" y="288" width="104" height="26" rx="13" fill="%s"/>' % BLUE5
    b += '<rect x="292" y="288" width="88" height="26" rx="13" fill="#fff" stroke="%s" stroke-width="2"/>' % BLUE3
    b += '<rect x="178" y="336" width="364" height="34" rx="10" fill="%s" opacity=".5"/>' % BLUE1
    # phone
    b += '<g filter="url(#sh)"><rect x="520" y="150" width="128" height="230" rx="24" fill="url(#navy)"/>'
    b += '<rect x="534" y="176" width="100" height="178" rx="12" fill="#fff"/>'
    b += '<rect x="534" y="196" width="100" height="44" rx="10" fill="url(#blue)"/>'
    b += bars(548, 254, [70, 52, 62], gap=12, h=9)
    b += '<rect x="548" y="330" width="72" height="16" rx="8" fill="%s"/></g>' % BLUE5
    # code brackets
    b += '<g opacity=".9" transform="translate(96,300)">'
    b += '<path d="M26 0L0 44l26 44" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % NAVY7
    b += '<path d="M74 0l26 44-26 44" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % BLUE5
    b += "</g>"
    return b


def il_optimize():
    b = '<g filter="url(#sh)"><circle cx="300" cy="250" r="140" fill="#fff"/>'
    b += '<path d="M300 250 L300 110 A140 140 0 0 1 421 190 Z" fill="url(#blueSoft)"/>'
    b += '<path d="M300 250 L300 110 A140 140 0 0 1 340 118 Z" fill="url(#blue)"/>'
    b += '<circle cx="300" cy="250" r="104" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 10" opacity=".5"/>' % GREY
    b += '<path d="M300 250 L392 190" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % NAVY
    b += '<circle cx="300" cy="250" r="17" fill="%s"/>' % NAVY
    b += '</g>'
    # sliders
    b += '<g filter="url(#shs)"><rect x="470" y="150" width="250" height="200" rx="18" fill="#fff"/>'
    for i, (w, c) in enumerate(((160, BLUE5), (120, NAVY7), (190, BLUE4))):
        y = 190 + i * 56
        b += '<rect x="496" y="%d" width="198" height="12" rx="6" fill="%s" opacity=".18"/>' % (y, c)
        b += '<rect x="496" y="%d" width="%d" height="12" rx="6" fill="%s"/>' % (y, w, c)
        b += '<circle cx="%d" cy="%d" r="13" fill="#fff" stroke="%s" stroke-width="4"/>' % (496 + w, y + 6, c)
    b += '</g>'
    b += '<path d="M500 400h190" stroke="%s" stroke-width="8" stroke-linecap="round" opacity=".35"/>' % NAVY
    b += '<path d="M520 430l60-56 48 22 62-52" stroke="%s" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % BLUE5
    b += '<path d="M690 344l24-6-4 24z" fill="%s"/>' % NAVY7
    return b


def il_webmarketing():
    b = window(280, 120, 340, 250)
    b += '<rect x="310" y="192" width="150" height="22" rx="11" fill="url(#navy)"/>'
    b += bars(310, 232, [180, 140], gap=12, h=13)
    b += '<rect x="310" y="286" width="280" height="54" rx="12" fill="url(#blueSoft)"/>'
    b += '<rect x="326" y="302" width="96" height="22" rx="11" fill="%s"/>' % BLUE5
    # traffic nodes
    nodes = [(110, 150, "chat"), (110, 330, "play"), (660, 140, "mail"), (660, 330, "grid")]
    for x, y, kind in nodes:
        b += '<g filter="url(#shs)"><circle cx="%d" cy="%d" r="38" fill="#fff" stroke="%s" stroke-width="2.5"/>' % (x, y, BLUE3)
        if kind == "chat":
            b += '<rect x="%d" y="%d" width="40" height="30" rx="9" fill="%s"/>' % (x - 20, y - 15, NAVY7)
            b += '<path d="M%d %d l10 10 v-10z" fill="%s"/>' % (x - 12, y + 15, NAVY7)
        elif kind == "play":
            b += '<circle cx="%d" cy="%d" r="17" fill="%s"/>' % (x, y, BLUE5)
            b += '<path d="M%d %d l18 10-18 10z" fill="#fff"/>' % (x - 6, y - 10)
        elif kind == "mail":
            b += '<rect x="%d" y="%d" width="42" height="32" rx="8" fill="%s"/>' % (x - 21, y - 16, NAVY7)
            b += '<path d="M%d %d l21 16 21-16" stroke="%s" stroke-width="3.5" fill="none"/>' % (x - 19, y - 12, BLUE4)
        else:
            for r in range(2):
                for c in range(2):
                    b += '<rect x="%d" y="%d" width="16" height="16" rx="5" fill="%s"/>' % (x - 18 + c * 20, y - 18 + r * 20, BLUE5 if (r + c) % 2 == 0 else NAVY7)
        b += "</g>"
    # flow paths
    for x1, y1, x2, y2 in ((150, 150, 282, 190), (150, 330, 282, 300), (618, 140, 522, 190), (618, 330, 522, 300)):
        b += '<path d="M%d %d C %d %d %d %d %d %d" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="9 9" opacity=".75"/>' % (
            x1, y1, x1 + 60, y1, x2 - 60, y2, x2, y2, BLUE5)
    return b


def il_seo():
    b = '<g filter="url(#sh)">'
    for i, (w, h) in enumerate(((300, 34), (250, 34), (210, 34))):
        y = 150 + i * 56
        b += '<rect x="150" y="%d" width="%d" height="%d" rx="12" fill="#fff"/>' % (y, w, h)
        b += '<rect x="168" y="%d" width="%d" height="10" rx="5" fill="%s" opacity=".55"/>' % (y + 12, int(w * .5), BLUE1)
    b += '<rect x="150" y="150" width="300" height="34" rx="12" fill="url(#blue)" opacity=".28"/>'
    b += "</g>"
    # magnifier
    b += '<g filter="url(#sh)"><circle cx="470" cy="270" r="118" fill="#fff" opacity=".55"/>'
    b += '<circle cx="470" cy="270" r="118" fill="none" stroke="url(#blue)" stroke-width="26"/>'
    b += '<circle cx="470" cy="270" r="94" fill="#fff" opacity=".35"/>'
    b += '<path d="M556 356 L660 460" stroke="url(#navy)" stroke-width="30" stroke-linecap="round"/>'
    b += '<path d="M430 288l30 34 62-78" stroke="%s" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' % BLUE6
    # rising arrow
    b += '<path d="M200 400 L300 372 L380 386 L470 330" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>' % GREY
    b += '<path d="M470 330l-30 4 12 26z" fill="%s" opacity=".55"/>' % GREY
    return b


def il_payments():
    b = '<g filter="url(#sh)"><rect x="140" y="170" width="300" height="190" rx="20" fill="url(#navy)"/>'
    b += '<rect x="140" y="216" width="300" height="34" fill="%s" opacity=".9"/>' % BLUE5
    b += '<rect x="170" y="272" width="56" height="42" rx="9" fill="url(#blue)"/>'
    b += '<rect x="366" y="286" width="46" height="14" rx="7" fill="#fff" opacity=".5"/>'
    b += '<rect x="366" y="310" width="30" height="14" rx="7" fill="#fff" opacity=".3"/></g>'
    # phone with payment sheet
    b += '<g filter="url(#sh)"><rect x="470" y="130" width="150" height="260" rx="26" fill="#fff" stroke="%s" stroke-width="3"/>' % BLUE1
    b += '<rect x="486" y="156" width="118" height="180" rx="12" fill="url(#blueSoft)"/>'
    b += '<circle cx="545" cy="196" r="24" fill="%s"/>' % BLUE5
    b += '<path d="M536 196l7 8 13-16" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += '<rect x="506" y="238" width="78" height="14" rx="7" fill="#fff" opacity=".9"/>'
    b += '<rect x="506" y="262" width="56" height="12" rx="6" fill="#fff" opacity=".65"/>'
    b += '<rect x="506" y="300" width="78" height="26" rx="13" fill="%s"/>' % NAVY
    b += '<rect x="562" y="366" width="66" height="8" rx="4" fill="%s" opacity=".3"/></g>' % GREY
    # coins
    b += '<g filter="url(#shs)">'
    for i, y in enumerate((330, 300, 270)):
        b += '<ellipse cx="250" cy="%d" rx="54" ry="19" fill="url(#blue)"/>' % y
        b += '<ellipse cx="250" cy="%d" rx="54" ry="19" fill="#fff" opacity=".18"/>' % (y - 6)
    b += "</g>"
    # qr
    b += '<g transform="translate(96,372)" opacity=".95">'
    for r in range(4):
        for c in range(4):
            if (r * 4 + c) % 3 != 1:
                b += '<rect x="%d" y="%d" width="12" height="12" rx="3" fill="%s"/>' % (c * 16, r * 16, NAVY7)
    b += "</g>"
    return b


def il_ai():
    layers = ([(190, 150), (190, 250), (190, 350)], [(400, 110), (400, 210), (400, 310), (400, 400)], [(610, 150), (610, 250), (610, 350)])
    b = '<g stroke="%s" stroke-width="2.4" opacity=".55">' % BLUE4
    for l1 in layers[0]:
        for l2 in layers[1]:
            b += '<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (l1[0], l1[1], l2[0], l2[1])
    for l2 in layers[1]:
        for l3 in layers[2]:
            b += '<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (l2[0], l2[1], l3[0], l3[1])
    b += "</g>"
    for i, l in enumerate(layers):
        for (x, y) in l:
            r = 26 if i != 1 else 30
            col = ["#fff", "url(#blue)", "url(#navy)"][i]
            b += '<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="2.5" filter="url(#shs)"/>' % (x, y, r, col, BLUE3)
    # chip in the middle
    b += '<g transform="translate(400,255)"><rect x="-38" y="-38" width="76" height="76" rx="14" fill="url(#navy)" filter="url(#sh)"/>'
    b += '<rect x="-18" y="-18" width="36" height="36" rx="8" fill="url(#blue)"/>'
    for i in range(3):
        b += '<rect x="-26" y="%d" width="52" height="5" rx="2.5" fill="#fff" opacity=".35"/>' % (-16 + i * 16)
    b += "</g>"
    # sparkles
    for x, y, r in ((120, 110, 14), (690, 250, 18), (250, 420, 12), (520, 440, 14)):
        b += '<path d="M%d %d l%d %d %d %d -%d %d z" fill="%s" opacity=".85"/>' % (
            x, y - r, r * .35, r * .65, r * .65, r * .35, -r * .65, r * .35, BLUE5)
    return b


def il_automation():
    b = ''
    # pipeline blocks
    b += '<g filter="url(#shs)">'
    for i in range(3):
        x = 130 + i * 170
        b += '<rect x="%d" y="200" width="130" height="96" rx="16" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, BLUE3)
        b += '<rect x="%d" y="224" width="70" height="12" rx="6" fill="%s" opacity=".7"/>' % (x + 18, NAVY7)
        b += '<rect x="%d" y="246" width="94" height="10" rx="5" fill="%s" opacity=".35"/>' % (x + 18, BLUE1)
        b += '<circle cx="%d" cy="272" r="10" fill="%s"/>' % (x + 106, BLUE5)
        if i < 2:
            b += '<path d="M%d 248h34" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".7"/>' % (x + 132, BLUE5)
            b += '<path d="M%d 240l14 8-14 8z" fill="%s" opacity=".7"/>' % (x + 160, BLUE5)
    b += "</g>"
    # gear
    b += '<g transform="translate(655,225)">'
    b += '<circle cx="0" cy="0" r="74" fill="url(#navy)" filter="url(#sh)"/>'
    for i in range(10):
        a = i * 36
        b += '<rect x="-11" y="-98" width="22" height="26" rx="6" fill="%s" transform="rotate(%d)"/>' % (BLUE5, a)
    b += '<circle cx="0" cy="0" r="46" fill="none" stroke="%s" stroke-width="10" opacity=".6"/>' % BLUE4
    b += '<circle cx="0" cy="0" r="22" fill="%s"/></g>' % BLUE4
    # small gear
    b += '<g transform="translate(140,360) scale(.5)">'
    b += '<circle cx="0" cy="0" r="74" fill="%s" filter="url(#sh)"/>' % BLUE6
    for i in range(8):
        b += '<rect x="-11" y="-98" width="22" height="26" rx="6" fill="%s" transform="rotate(%d)"/>' % (BLUE4, i * 45)
    b += '<circle cx="0" cy="0" r="26" fill="#fff" opacity=".85"/></g>'
    return b


def il_independent():
    b = '<g filter="url(#sh)">'
    b += '<rect x="250" y="110" width="420" height="290" rx="22" fill="#fff"/>'
    b += '<rect x="250" y="110" width="420" height="52" rx="22" fill="url(#navy)"/>'
    b += '<rect x="250" y="144" width="420" height="18" fill="url(#navy)"/>'
    b += '<circle cx="278" cy="136" r="7" fill="%s"/><circle cx="300" cy="136" r="7" fill="%s"/>' % (BLUE4, BLUE3)
    b += '<rect x="278" y="192" width="180" height="22" rx="11" fill="url(#navy)"/>'
    b += bars(278, 232, [160, 128, 146], gap=14, h=13)
    b += '<g transform="translate(560,258)">'
    b += '<circle cx="0" cy="0" r="66" fill="none" stroke="%s" stroke-width="16" opacity=".18"/>' % BLUE5
    b += '<path d="M0 0 L0 -66 A66 66 0 0 1 57 33 Z" fill="url(#blue)"/>'
    b += '<circle cx="0" cy="0" r="14" fill="%s"/></g>' % NAVY
    b += '<rect x="278" y="322" width="120" height="26" rx="13" fill="%s"/>' % BLUE5
    b += '<rect x="408" y="322" width="120" height="26" rx="13" fill="#fff" stroke="%s" stroke-width="2"/>' % BLUE3
    b += "</g>"
    b += person(140, 300, 1.05, NAVY7, BLUE5)
    b += '<circle cx="186" cy="228" r="30" fill="%s" opacity=".2"/>' % BLUE5
    return b


def il_benefits():
    b = '<g opacity=".95">'
    for i, h in enumerate((70, 118, 170, 226)):
        x = 150 + i * 96
        b += '<rect x="%d" y="%d" width="72" height="%d" rx="12" fill="url(#blue)"/>' % (x, 400 - h, h)
    b += "</g>"
    b += '<path d="M160 300 L250 258 L340 214 L446 150" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".65"/>' % NAVY7
    b += '<path d="M446 150l-30 6 14 24z" fill="%s" opacity=".65"/>' % NAVY7
    # person on top
    b += person(470, 130, 0.72, NAVY7, BLUE5)
    # lightbulb
    b += '<g transform="translate(120,150)"><circle cx="0" cy="0" r="52" fill="%s" opacity=".18"/>' % BLUE4
    b += '<path d="M0 -34a34 34 0 0 1 22 60v10h-44v-10A34 34 0 0 1 0 -34z" fill="url(#blue)"/>'
    b += '<rect x="-24" y="40" width="48" height="12" rx="6" fill="%s"/></g>' % NAVY7
    # badge ticks
    for i, (x, y) in enumerate(((660, 150), (700, 250), (650, 350))):
        b += '<g filter="url(#shs)"><circle cx="%d" cy="%d" r="34" fill="#fff" stroke="%s" stroke-width="2.5"/>' % (x, y, BLUE3)
        b += '<path d="M%d %d l12 14 22-26" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' % (
            x - 16, y, BLUE5)
    return b


def il_confidence():
    b = ''
    steps = [(120, 380, 150), (270, 380, 120), (420, 380, 90), (570, 380, 60)]
    for (x, y, h) in steps:
        b += '<g filter="url(#shs)"><rect x="%d" y="%d" width="132" height="%d" rx="12" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, y - h, h, BLUE3)
        b += '<rect x="%d" y="%d" width="132" height="14" rx="7" fill="url(#blue)"/></g>' % (x, y - h)
    # rising path
    b += '<path d="M150 372 L330 300 L480 240 L660 176" stroke="%s" stroke-width="6" fill="none" stroke-dasharray="12 10" stroke-linecap="round" opacity=".6"/>' % BLUE5
    # person climbing
    b += person(340, 166, 0.86, NAVY7, BLUE5)
    # sun / target
    b += '<g transform="translate(690,140)"><circle cx="0" cy="0" r="56" fill="url(#blue)"/>'
    for i in range(12):
        b += '<rect x="-5" y="-86" width="10" height="22" rx="5" fill="%s" opacity=".55" transform="rotate(%d)"/>' % (BLUE4, i * 30)
    b += '<circle cx="0" cy="0" r="30" fill="#fff" opacity=".85"/>'
    b += '<path d="M-13 2l9 10 18-22" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' % NAVY7
    # base line
    b += '<rect x="100" y="378" width="610" height="14" rx="7" fill="%s" opacity=".25"/>' % NAVY7
    return b


IMAGES = [
    ("il-flyer-design.svg", "Professional promotional flyer design",
     "Three layered flyer layouts with an image block, headline bars and a call-to-action button, beside a design pen.",
     il_flyer),
    ("il-marketing-video.svg", "Marketing video production",
     "A video camera with a lens and light rays above a strip of film frames.",
     il_video),
    ("il-advertising-campaigns.svg", "Digital advertising campaigns",
     "A megaphone broadcasting toward a targeting reticle, above rising campaign performance bars.",
     il_ads),
    ("il-website-development.svg", "Business website development",
     "A browser window showing a business site layout next to a mobile phone preview and code brackets.",
     il_webdev),
    ("il-website-optimization.svg", "Website and business optimization",
     "A performance gauge, tuning sliders and a rising results line.",
     il_optimize),
    ("il-web-marketing.svg", "Web marketing traffic flow",
     "Social and messaging channels sending traffic into a central website window.",
     il_webmarketing),
    ("il-seo.svg", "Search engine optimisation",
     "A magnifying glass finding a highlighted result inside a ranked list of search results.",
     il_seo),
    ("il-digital-payments.svg", "Digital payment solutions",
     "A payment card, a phone confirming a payment, a QR code and a stack of coins.",
     il_payments),
    ("il-ai-business-tools.svg", "AI powered business tools",
     "A connected neural network with a processing chip in the centre.",
     il_ai),
    ("il-business-automation.svg", "Business automation",
     "A workflow of connected steps driven by interlocking gears.",
     il_automation),
    ("il-independent-digital-business.svg", "Independent digital business management",
     "A business owner standing beside a dashboard they control themselves.",
     il_independent),
    ("il-program-benefits.svg", "Digital Race program benefits",
     "A rising performance chart with a business owner, a lightbulb and verified check badges.",
     il_benefits),
    ("il-business-confidence.svg", "Business confidence and long term growth",
     "A business owner climbing steps towards a rising sun along an upward path.",
     il_confidence),
]


def main():
    print("Writing original CEYTEQ SVG illustrations:")
    for name, title, desc, fn in IMAGES:
        save(name, title, desc, fn())
    print("done -> %s" % OUT)


if __name__ == "__main__":
    main()
