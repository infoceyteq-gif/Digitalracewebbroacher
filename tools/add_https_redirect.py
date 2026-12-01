#!/usr/bin/env python3
"""Add a client-side HTTP -> HTTPS redirect.

GitHub Pages offers a server-side "Enforce HTTPS" switch, but that is a
repository setting that cannot be changed from a build. Until it is enabled,
this small script guarantees that no visitor ever stays on a plaintext
http:// page: it redirects to the https:// origin before the page renders.

The redirect is skipped for loopback hosts so that `python3 -m http.server`
local development keeps working.

The script is placed at the very top of <head> so it runs before any
rendering, and it is allowed by the CSP through its own SHA-256 hash.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = io.open(P, encoding='utf-8').read()

REDIRECT = '''<script>
/* Redirect plaintext HTTP to HTTPS before the page renders. GitHub Pages
   enforces this server-side once "Enforce HTTPS" is enabled for the
   repository; this is the client-side safety net. Loopback hosts are
   skipped so local development over http:// still works. */
(function () {
  var h = location.hostname;
  var isLoopback = h === 'localhost' || h === '::1' || /^127\\./.test(h) || /\\.localhost$/.test(h);
  if (location.protocol === 'http:' && !isLoopback) {
    location.replace('https://' + location.host + location.pathname + location.search + location.hash);
  }
})();
</script>
'''

if 'location.replace(\'https://\'' in s:
    # already present - refresh it with the current version
    start = s.find('<script>\n/* Redirect plaintext HTTP to HTTPS')
    end = s.find('</script>', start)
    if start == -1 or end == -1:
        print('!! could not locate the existing redirect script')
        sys.exit(1)
    s = s[:start] + REDIRECT.rstrip('\n') + s[end + len('</script>'):]
    # collapse any duplicated closing tag left by an earlier edit
    s = re.sub(r'</script>(\s*</script>)+', '</script>', s)
    io.open(P, 'w', encoding='utf-8').write(s)
    print('HTTP -> HTTPS redirect script refreshed')
    sys.exit(0)

# Insert right after the CSP meta tag so it is the first thing the browser runs.
anchor = '<meta name="color-scheme" content="light">'
if anchor not in s:
    print('!! anchor not found')
    sys.exit(1)
s = s.replace(anchor, anchor + '\n' + REDIRECT.rstrip('\n'), 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('HTTP -> HTTPS redirect script added to <head>')
