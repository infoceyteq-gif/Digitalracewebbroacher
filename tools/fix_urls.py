#!/usr/bin/env python3
"""Point canonical / Open Graph / Twitter / robots / sitemap at the
production custom domain https://digitalracebrochure.ceyteq.online/ .
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD = 'https://infoceyteq-gif.github.io/Digitalracewebbroacher'
NEW = 'https://digitalracebrochure.ceyteq.online'


def patch(path, count_expect=None):
    p = os.path.join(ROOT, path)
    s = io.open(p, encoding='utf-8').read()
    n = s.count(OLD)
    if n == 0:
        print('  !! no old URLs in %s' % path)
        return
    s = s.replace(OLD, NEW)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('  - %s: %d URL(s) -> %s' % (path, n, NEW))


print('Updating production URLs:')
patch('index.html')
patch('robots.txt')
patch('sitemap.xml')

# The old GitHub Pages project URL should not be advertised as canonical
# anywhere, and the plain Pages host must not be a duplicate-content trap.
p = os.path.join(ROOT, 'robots.txt')
s = io.open(p, encoding='utf-8').read()
if 'Disallow: /Digitalracewebbroacher/' not in s:
    s = s.replace(
        'User-agent: *\nAllow: /\n',
        'User-agent: *\nAllow: /\n\n'
        '# The GitHub Pages project URL is a mirror of the production domain.\n'
        '# Canonical tags point search engines at the custom domain; this keeps\n'
        '# the mirror out of the index so the two are not treated as duplicates.\n'
        'Disallow: /Digitalracewebbroacher/\n')
    io.open(p, 'w', encoding='utf-8').write(s)
    print('  - robots.txt: added duplicate-mirror Disallow rule')

# Remove the pointless wa.me preconnect (navigation target, not a subresource)
p = os.path.join(ROOT, 'index.html')
s = io.open(p, encoding='utf-8').read()
s = s.replace('<link rel="preconnect" href="https://wa.me" crossorigin>\n', '')
io.open(p, 'w', encoding='utf-8').write(s)
print('  - index.html: removed unused wa.me preconnect')

print('\n--- robots.txt ---')
print(io.open(os.path.join(ROOT, 'robots.txt'), encoding='utf-8').read())
print('--- sitemap.xml ---')
print(io.open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read())
