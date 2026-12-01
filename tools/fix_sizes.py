#!/usr/bin/env python3
"""Set an accurate `sizes` attribute on every responsive <img>.

`srcset` only saves bytes if `sizes` tells the browser how wide the image will
actually render. This walks the real DOM ancestry of each <img> and picks the
matching descriptor based on its layout container:

  .hero__frame  -> hero grid column (~523px) above 1000px
  .module__img  -> .g3 grid cell (1 / 2 / 3 columns)
  .media        -> .split grid column (~554px) above 940px
"""
import io, os, re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr'}


class Tree(HTMLParser):
    """Minimal DOM builder that keeps a parent chain for each element."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.imgs = []  # list of (attrs, ancestor-class-list)

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        classes = (d.get('class') or '').split()
        if tag == 'img':
            anc = []
            for (_t, cls) in self.stack:
                anc.extend(cls)
            self.imgs.append((d, anc))
        if tag not in VOID:
            self.stack.append((tag, classes))

    def handle_startendtag(self, tag, attrs):
        if tag == 'img':
            anc = []
            for (_t, cls) in self.stack:
                anc.extend(cls)
            self.imgs.append((dict(attrs), anc))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break


s = io.open(P, encoding='utf-8').read()
t = Tree()
t.feed(s)

# Layout constants derived from the stylesheet.
MOD = '(max-width:759px) 92vw, (max-width:959px) 45vw, 373px'
MEDIA = '(max-width:767px) 92vw, (max-width:939px) 96vw, 554px'
HERO = '(max-width:767px) 92vw, (max-width:999px) 96vw, 523px'

# Map (src) -> descriptor, using the ancestor chain recorded above.
src_to_sizes = {}
for d, anc in t.imgs:
    src = d.get('src', '')
    if 'srcset' not in d:
        continue
    if 'hero__frame' in anc:
        src_to_sizes[src] = HERO
    elif 'module__img' in anc:
        src_to_sizes[src] = MOD
    elif 'media' in anc:
        src_to_sizes[src] = MEDIA
    else:
        src_to_sizes[src] = MEDIA

# Rewrite in the file, one image at a time.
out = []
last = 0
n = 0
for m in re.finditer(r'<img\b[^>]*>', s):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag)
    if not src or 'srcset' not in tag:
        continue
    want = src_to_sizes.get(src.group(1))
    if not want:
        continue
    new_tag = re.sub(r'sizes="[^"]*"', 'sizes="%s"' % want, tag)
    if new_tag != tag:
        out.append(s[last:m.start()])
        out.append(new_tag)
        last = m.end()
        n += 1
out.append(s[last:])
s2 = ''.join(out)
io.open(P, 'w', encoding='utf-8').write(s2)

print('Updated sizes on %d images' % n)
from collections import Counter
for k, v in Counter(src_to_sizes.values()).items():
    print('  %-58s %d images' % (k, v))
