#!/usr/bin/env python3
"""Correct the 5 customer-journey funnel labels.

Two defects lived in this block:

1. LOCALISATION - they were the only elements on the page whose `data-en`,
   `data-si` and inner text were all identical AND mixed-script
   ("Awareness . Sinhala"), so the English view showed Sinhala text. Every
   neighbouring element (for example the ecosystem legend) is properly paired
   with the same structure:
       English term - English detail  <->  Sinhala term - Sinhala detail
   Both halves of every label already exist, so nothing is lost: the English
   view shows the English term, the Sinhala view shows the Sinhala term.

2. MALFORMED MARKUP - the "Loyalty" label carried a duplicated fragment with a
   stray `">` inside it:
       <div data-en="..." data-si="...">Loyalty ...'">Loyalty ...</div>
   The JavaScript masked this by overwriting `textContent` on every language
   switch, but before the first switch (and with JavaScript disabled) the
   visible text was corrupted.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = io.open(P, encoding='utf-8').read()

SEP = '·'
PAIRS = [
    ('Awareness', 'දැනුම්බත්තිය'),
    ('Interest', 'උනන්දනය'),
    ('Consideration', 'සලකිල්ල'),
    ('Purchase', 'මිල ගැනීම'),
    ('Loyalty', 'නැවත ගන්නාතෝම් බවට පත් වීම'),
]

changed = 0
for en, si in PAIRS:
    label = '%s %s %s' % (en, SEP, si)
    pat = re.compile(
        r'<div data-en="' + re.escape(label) + r'" data-si="' + re.escape(label) + r'">.*?</div>',
        re.S)
    m = pat.search(s)
    if not m:
        print('!! funnel label not found for %r' % en)
        sys.exit(1)
    new = '<div data-en="%s" data-si="%s">%s</div>' % (en, si, en)
    if m.group(0) != new:
        s = s[:m.start()] + new + s[m.end():]
        changed += 1

io.open(P, 'w', encoding='utf-8').write(s)
print('Rewrote %d funnel labels:' % changed)
for en, si in PAIRS:
    print('   EN %-14s | SI %s' % (en, si))
