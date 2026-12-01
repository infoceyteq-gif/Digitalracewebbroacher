#!/usr/bin/env python3
"""Final tap-target pass.

- Radio / checkbox inputs: 20x20 -> 24x24 (WCAG 2.5.8 AA minimum, and the
  bare control must clear 24px even when measured in isolation).
- Footer links: 32px -> 44px tall, so every footer link is a full-size touch
  target rather than a tight line of text.
- Footer bottom-bar links: 32px -> 40px.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = io.open(P, encoding='utf-8').read()

OLD = """.opt input,.consent input{width:20px;height:20px}
.footer a{display:inline-block;padding-block:4px}
.footer__bottom a{display:inline-block;padding-block:2px}
.nav a{min-height:40px;display:flex;align-items:center}"""

NEW = """.opt input,.consent input{width:24px;height:24px;margin-top:1px}
/* Footer links are touch targets, not just text: keep every one of them at
   least 44px tall so they are comfortably tappable on a phone. */
.footer li a{display:inline-flex;align-items:center;min-height:44px}
.footer__bottom a{display:inline-flex;align-items:center;min-height:40px}
.nav a{min-height:44px;display:flex;align-items:center}
.langswitch button{min-height:44px}
.brand{min-height:44px}
.brand img{height:42px}
@media(min-width:768px){.brand img{height:52px}}
@media(max-width:479px){.brand img{height:40px}}"""

if OLD not in s:
    print('!! tap-target block not found')
    sys.exit(1)

s = s.replace(OLD, NEW)

# The old <=479px brand override earlier in the file shrinks the logo again.
s = re.sub(r'@media\(max-width:479px\)\{\s*\.brand img\{height:36px\}',
           '@media(max-width:479px){.brand img{height:40px}', s)

io.open(P, 'w', encoding='utf-8').write(s)
print('Applied final tap-target rules')
print('  radio/checkbox : 20x20 -> 24x24')
print('  footer links   : 32px  -> 44px')
print('  footer bottom  : 32px  -> 40px')
print('  nav links      : 40px  -> 44px')
print('  language btns  : 40px  -> 44px')
