#!/usr/bin/env python3
"""Static QA for the CEYTEQ Digital Race website."""
import io
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, "index.html")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}

problems = []
notes = []


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = []
        self.attrs = []
        self.stack_has_child = []   # True if current open element already has element children
        self.lang_pairs = []       # (tag, attrs, has_element_children)
        self.scripts = 0
        self.styles = 0
        self.hrefs = []
        self.srcs = []
        self.imgs = 0
        self.inputs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag in ("script",):
            self.scripts += 1
        if tag == "style":
            self.styles += 1
        if tag == "img":
            self.imgs += 1
            self.srcs.append(a.get("src", ""))
            if "alt" not in a:
                problems.append("IMG without alt: %s" % a.get("src"))
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag in ("script", "link"):
            u = a.get("src") or a.get("href") or ""
            if u:
                self.srcs.append(u)
        if tag == "input":
            self.inputs.append(a)
        if tag not in VOID:
            # record whether this element ends up with element children
            self.stack.append((tag, a, False))
        # mark parent as having element children (parent is now stack[-2] when we just pushed)
        if len(self.stack) >= 2 and tag not in VOID:
            p = self.stack[-2]
            self.stack[-2] = (p[0], p[1], True)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            problems.append("Closing tag </%s> with no open element" % tag)
            return
        if self.stack[-1][0] == tag:
            t = self.stack.pop()
            if t[0] in ("span", "b", "i", "a", "p", "h1", "h2", "h3", "h4", "h5", "legend", "strong", "label", "div", "li", "td", "th", "option", "summary", "em", "small"):
                self.lang_pairs.append((t[0], t[1], t[2]))
            return
        # tolerate implicit closes: find tag in stack
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for j in range(len(self.stack) - 1, i - 1, -1):
                    t = self.stack.pop()
                    if t[0] in ("span", "b", "i", "a", "p", "h1", "h2", "h3", "h4", "h5", "legend", "strong", "label", "div", "li", "td", "th", "option", "summary", "em", "small"):
                        self.lang_pairs.append((t[0], t[1], t[2]))
                return
        problems.append("Stray closing tag </%s>" % tag)


def main():
    src = io.open(PAGE, encoding="utf-8").read()
    c = Checker()
    c.feed(src)
    c.close()

    if c.stack:
        for t in c.stack:
            problems.append("Unclosed tag <%s>" % t[0])

    # duplicate ids
    seen = {}
    for i in c.ids:
        seen[i] = seen.get(i, 0) + 1
    for k, v in seen.items():
        if v > 1:
            problems.append("Duplicate id: #%s (%d times)" % (k, v))

    # language pair check
    missing = 0
    child_text = 0
    for tag, a, has_children in c.lang_pairs:
        if "data-en" in a and "data-si" not in a:
            problems.append("<%s> has data-en but no data-si: %s" % (tag, a.get("data-en", "")[:60]))
            missing += 1
        if "data-si" in a and "data-en" not in a:
            problems.append("<%s> has data-si but no data-en" % tag)
            missing += 1
        if ("data-en" in a or "data-si" in a) and has_children:
            # element children would be destroyed by textContent swap
            if not (a.get("data-en-html") or a.get("data-si-html")):
                problems.append("<%s> with data-en/data-si contains element children: %s" % (tag, a.get("data-en", a.get("data-si", ""))[:60]))
                child_text += 1

    # placeholders / alt / aria pairing
    for key in ("ph", "alt", "aria", "val"):
        en = len(re.findall(r'data-en-%s="' % key, src))
        si = len(re.findall(r'data-si-%s="' % key, src))
        if en != si:
            problems.append("data-%s-* mismatch: en=%d si=%d" % (key, en, si))

    # assets exist
    missing_assets = []
    for u in sorted(set(c.srcs)):
        if not u or u.startswith(("http://", "https://", "data:", "#", "mailto:", "tel:")):
            continue
        path = os.path.join(ROOT, u.split("?")[0])
        if not os.path.exists(path):
            missing_assets.append(u)
    if missing_assets:
        for u in missing_assets:
            problems.append("Missing asset: %s" % u)

    # internal anchors
    for h in c.hrefs:
        if h.startswith("#") and len(h) > 1:
            if h[1:] not in seen:
                problems.append("Anchor target missing: %s" % h)

    # required contact details present
    required = [
        "+94 78 860 7143", "+94 76 860 7143", "info.ceyteq@gmail.com",
        "ceylon.technology@ceyteq.online", "https://ceyteq.online/",
        "https://www.facebook.com/share/1KM2kZvaCC/", "https://www.instagram.com/ceyteq/",
        "https://www.linkedin.com/in/ceylon-technology",
        "https://www.tiktok.com/@ceyteq?lang=en-GB",
        "https://youtube.com/@ceylontechnology-ceyteq?si=a4L-B_OZjvhjO7sw",
        "https://www.pinterest.com/infoceyteq/", "https://x.com/CeylonTech22598",
        "94788607143", "USD 50",
    ]
    for r in required:
        if r not in src:
            problems.append("Required detail missing: %s" % r)

    # no backend / api leftovers
    for bad in ("supabase", "firebase", "api/", "localhost:", "127.0.0.1", "process.env"):
        if bad in src.lower():
            problems.append("Backend-ish token found: %s" % bad)

    print("== HTML parse ==")
    print("  tags balanced      : %s" % ("OK" if not any('Unclosed' in p or 'Stray' in p for p in problems) else "PROBLEM"))
    print("  ids                : %d" % len(c.ids))
    print("  images             : %d" % c.imgs)
    print("  anchors            : %d" % len(c.hrefs))
    print("  lang pairs checked : %d" % len(c.lang_pairs))
    print("  script/style tags  : %d / %d" % (c.scripts, c.styles))
    print("  file size          : %.1f KB" % (len(src) / 1024.0))
    print()
    if problems:
        print("== PROBLEMS (%d) ==" % len(problems))
        for p in problems:
            print("  - %s" % p)
        return 1
    print("== NO PROBLEMS FOUND ==")
    return 0


if __name__ == "__main__":
    sys.exit(main())
