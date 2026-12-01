#!/usr/bin/env python3
"""Replace `script-src 'self' 'unsafe-inline'` with a SHA-256 hash of the
single inline <script> block, so injected inline script cannot execute.

The hash MUST cover the exact bytes between the <script> and </script> tags,
including the newline after the opening tag and before the closing tag.

Run this after ANY edit to the inline script; the hash must be recomputed.
"""
import base64, hashlib, io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = io.open(P, encoding='utf-8').read()

start = s.find('<script>')
if start == -1:
    print('!! <script> not found')
    sys.exit(1)
end = s.find('</script>', start)
if end == -1:
    print('!! </script> not found')
    sys.exit(1)
# Exact script content as the browser sees it.
content = s[start + len('<script>'):end]
digest = 'sha256-' + base64.b64encode(
    hashlib.sha256(content.encode('utf-8')).digest()).decode()

old = "script-src 'self' 'unsafe-inline'"
new = "script-src 'self' '%s'" % digest

if old in s:
    s = s.replace(old, new)
    print('replaced unsafe-inline script-src')
else:
    # An existing (possibly stale) hash is present — replace whatever is there.
    pat = re.compile(r"script-src 'self'(?: 'sha256-[^']*')?")
    if not pat.search(s):
        cur = re.search(r"script-src[^;\"']*", s)
        print('!! script-src not found in a recognised form')
        print('   current:', cur.group(0) if cur else '(none)')
        sys.exit(1)
    s = pat.sub(new, s, count=1)
    print('replaced stale script-src hash')

# frame-ancestors is ignored when delivered via <meta> and logs a console
# error in every browser. GitHub Pages does not allow custom HTTP headers, so
# the directive is dropped from the meta policy.
s = s.replace("; frame-ancestors 'none'", '')

io.open(P, 'w', encoding='utf-8').write(s)
print('CSP script-src locked to %s' % digest)
print('  (hashed %d bytes of inline script)' % len(content.encode('utf-8')))
