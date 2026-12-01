#!/usr/bin/env python3
"""Pin `script-src` to the SHA-256 hashes of every inline <script> block, so
injected inline script cannot execute while the site's own scripts still run.

The hash MUST cover the exact bytes between the <script> and </script> tags,
including the newline after the opening tag and before the closing tag.

Run this after ANY edit to an inline script; the hashes must be recomputed.
"""
import base64, hashlib, io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = io.open(P, encoding='utf-8').read()

# Every inline <script> ... </script> block (not <script src=...>)
blocks = []
for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>', s):
    start = m.end()
    end = s.find('</script>', start)
    if end == -1:
        print('!! unterminated <script>')
        sys.exit(1)
    blocks.append(s[start:end])

if not blocks:
    print('!! no inline <script> found')
    sys.exit(1)

hashes = []
for body in blocks:
    digest = 'sha256-' + base64.b64encode(
        hashlib.sha256(body.encode('utf-8')).digest()).decode()
    hashes.append(digest)

src_list = " ".join("'%s'" % h for h in hashes)
new = "script-src 'self' %s" % src_list

pat = re.compile(r"script-src 'self'(?: 'sha256-[^']*')*")
if not pat.search(s):
    cur = re.search(r"script-src[^;\"']*", s)
    print('!! script-src not found in a recognised form')
    print('   current:', cur.group(0) if cur else '(none)')
    sys.exit(1)

s = pat.sub(new, s, count=1)

# frame-ancestors is ignored when delivered via <meta> and logs a console
# error in every browser. GitHub Pages does not allow custom HTTP headers, so
# the directive is dropped from the meta policy.
s = s.replace("; frame-ancestors 'none'", '')

io.open(P, 'w', encoding='utf-8').write(s)
print('CSP script-src pinned to %d inline script(s):' % len(hashes))
for h in hashes:
    print('   %s' % h)
for b in blocks:
    print('  (hashed %d bytes)' % len(b.encode('utf-8')))
