#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Digital Race program detail pages.

Outputs clean, permanent directory URLs:
  /program/                              program hub
  /program/stages/01-diagnose/           ... 06-grow
  /program/benefits/01-.../              ... 14-...

Every page is static HTML with full English and Sinhala content, individual
SEO/Open Graph metadata, breadcrumbs, previous/next navigation and links to
related modules, workflows, stages and benefits.
"""
import html
import hashlib
import base64
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import program_content as C  # noqa: E402

SITE = C.SITE
OUT = os.path.join(ROOT, "program")
INDEX = os.path.join(ROOT, "index.html")

ARROW = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHEVRON = '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 6 6 6-6 6"/></svg>'
CHECK = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>'
SHARE_ICON = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>'


def esc(s):
    return html.escape(s or "", quote=True)


def attr(en, si):
    return 'data-en="%s" data-si="%s"' % (esc(en), esc(si))


def dual(tag, en, si, cls=None, extra=""):
    c = ' class="%s"' % cls if cls else ""
    return "<%s%s %s%s>%s</%s>" % (tag, c, attr(en, si), extra, esc(en), tag)


def original_titles():
    """Read exact stage/benefit titles from index.html so nothing drifts."""
    src = io_read(INDEX)
    stages = {}
    m = re.search(r'<div class="flow reveal">(.*?)</div>\s*</div>', src, re.S)
    if m:
        for num, en, si in re.findall(
            r'<span class="flow__num">(\d+)</span>\s*<h3 data-en="([^"]*)" data-si="([^"]*)">', m.group(1)
        ):
            stages[num] = (html.unescape(en), html.unescape(si))
    benefits = {}
    for num, en, si, sh_en, sh_si in re.findall(
        r'<div class="benefit reveal"><i aria-hidden="true">(\d+)</i><div><b data-en="([^"]*)" data-si="([^"]*)">[^<]*</b><span data-en="([^"]*)" data-si="([^"]*)">', src
    ):
        benefits[num.zfill(2)] = (html.unescape(en), html.unescape(si), html.unescape(sh_en), html.unescape(sh_si))
    return stages, benefits


def io_read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def io_write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def rel_root(depth):
    return "../" * depth


def page_url(category, slug):
    return "%s/program/%s/%s/" % (SITE, category, slug)


def hero_rel(slug_file):
    return "assets/img/program/hero/" + slug_file


def og_rel(slug_file):
    return "assets/img/program/og/" + slug_file


def social_rel(slug_file):
    return "assets/img/program/social/" + slug_file


def jsonld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"


HEAD_COMMON = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0A1A32">
<meta name="author" content="CEYTEQ — Ceylon Technology">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="format-detection" content="telephone=yes">
<meta name="color-scheme" content="light">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; base-uri 'self'; form-action 'self'; object-src 'none'; script-src 'self' 'sha256-RbWXk9j/c4rG8Ad7vpeqVlW/5zP5VZQOoVR7a7TNjis='; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; manifest-src 'self'; media-src 'self'; worker-src 'self' blob:; upgrade-insecure-requests">
<meta http-equiv="Permissions-Policy" content="accelerometer=(), autoplay=(), camera=(), display-capture=(), encrypted-media=(), fullscreen=(self), geolocation=(), gyroscope=(), magnetometer=(), microphone=(), midi=(), payment=(), usb=(), xr-spatial-tracking=(), interest-cohort=()">
"""


def head_block(depth, title_en, desc_en, canonical, og_image, og_alt, locale_alt_title, extra_meta=""):
    r = rel_root(depth)
    return """<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
%(common)s<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(canonical)s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="CEYTEQ Digital Race">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canonical)s">
<meta property="og:image" content="%(site)s/%(og)s">
<meta property="og:image:secure_url" content="%(site)s/%(og)s">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(ogalt)s">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="si_LK">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(site)s/%(og)s">
<meta name="twitter:image:alt" content="%(ogalt)s">
%(extra)s<link rel="preload" href="%(r)sassets/fonts/plus-jakarta-sans-latin-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="%(r)sassets/fonts/noto-sans-sinhala-sinhala-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="%(r)sassets/img/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="%(r)sassets/img/favicon-192.png">
<link rel="apple-touch-icon" href="%(r)sassets/img/favicon-192.png">
<link rel="manifest" href="%(r)ssite.webmanifest">
<link rel="stylesheet" href="%(r)sassets/css/program.css">
</head>
<body>
""" % {
        "common": HEAD_COMMON.replace("script-src 'self'", "script-src 'self' " + " ".join("'sha256-" + base64.b64encode(hashlib.sha256(x.encode("utf-8")).digest()).decode("ascii") + "'" for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', extra_meta, re.S))),
        "title": esc(title_en),
        "desc": esc(desc_en),
        "canonical": canonical,
        "site": SITE,
        "og": og_image,
        "ogalt": esc(og_alt),
        "extra": extra_meta,
        "r": r,
    }


def header_block(depth, section_label_en, section_label_si):
    r = rel_root(depth)
    return """<a class="skip" href="#main" data-en="Skip to content" data-si="අන්තර්ගතයට යන්න">Skip to content</a>
<header class="header">
  <div class="wrap header__in">
    <a class="brand" href="%(r)s" aria-label="CEYTEQ Digital Race">
      <img src="%(r)sassets/img/ceyteq-logo.png" alt="CEYTEQ — Ceylon Technology. Empowering Digital Evolution" width="900" height="347">
    </a>
    <nav class="nav" aria-label="Primary">
      <ul>
        <li><a href="%(r)s#program" data-en="Program" data-si="ක්‍රමය">Program</a></li>
        <li><a href="%(r)sprogram/" data-en="Program details" data-si="ක්‍රමයේ විස්තර">Program details</a></li>
        <li><a href="%(r)s#modules" data-en="Modules" data-si="මොඩියුල">Modules</a></li>
        <li><a href="%(r)s#benefits" data-en="Benefits" data-si="ප්‍රතිලාභ">Benefits</a></li>
        <li><a href="%(r)s#pricing" data-en="Pricing" data-si="මිල">Pricing</a></li>
      </ul>
    </nav>
    <div class="header__right">
      <div class="langswitch" role="group" aria-label="Language switcher">
        <button type="button" class="lang-btn" data-lang-btn="en" aria-pressed="true" lang="en">EN</button>
        <button type="button" class="lang-btn" data-lang-btn="si" aria-pressed="false" lang="si">සිංහල</button>
      </div>
      <a class="btn btn--primary btn--sm" href="%(r)s#register" data-en="Register" data-si="ලියාපදිංචිය">Register</a>
      <button class="burger" type="button" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobilenav"><span></span></button>
    </div>
  </div>
  <div class="mobilenav" id="mobilenav">
    <ul>
      <li><a href="%(r)s#program" data-en="Program" data-si="ක්‍රමය">Program</a></li>
      <li><a href="%(r)sprogram/" data-en="Program details" data-si="ක්‍රමයේ විස්තර">Program details</a></li>
      <li><a href="%(r)s#modules" data-en="Modules" data-si="මොඩියුල">Modules</a></li>
      <li><a href="%(r)s#benefits" data-en="Benefits" data-si="ප්‍රතිලාභ">Benefits</a></li>
      <li><a href="%(r)s#pricing" data-en="Pricing" data-si="මිල">Pricing</a></li>
      <li><a href="%(r)s#contact" data-en="Contact" data-si="සම්බන්ධතා">Contact</a></li>
      <li><a class="btn btn--wa" href="#" data-wa="join" data-en="Join the Program" data-si="ක්‍රමයට සම්බන්ධ වන්න">Join the Program</a></li>
      <li><a class="btn btn--primary" href="%(r)s#register" data-en="Registration Form" data-si="ලියාපදිංචි පෝරමය">Registration Form</a></li>
    </ul>
  </div>
</header>
""" % {"r": r}


def breadcrumbs(depth, items):
    """items: list of (label_en, label_si, href or None)."""
    r = rel_root(depth)
    out = ['<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap crumbs__in">']
    for i, (en, si, href) in enumerate(items):
        if i:
            out.append(CHEVRON)
        if href:
            out.append('<a href="%s" %s>%s</a>' % (href, attr(en, si), esc(en)))
        else:
            out.append('<span aria-current="page" %s>%s</span>' % (attr(en, si), esc(en)))
    out.append("</div></nav>")
    return "".join(out)


def hero_block(depth, label_en, label_si, number, title_en, title_si, lead_en, lead_si, hero_file, hero_alt_en, hero_alt_si, meta_items):
    r = rel_root(depth)
    meta = []
    for en, si in meta_items:
        meta.append("<li>%s<span %s>%s</span></li>" % (CHECK, attr(en, si), esc(en)))
    return """<section class="phero">
  <div class="wrap phero__in">
    <div>
      <div class="phero__num"><b>%(num)s</b><span %(labelattr)s>%(label)s</span></div>
      <h1 %(titleattr)s>%(title)s</h1>
      <p class="phero__lead" %(leadattr)s>%(lead)s</p>
      <div class="btn-row">
        <a class="btn btn--wa" href="#" data-wa="consult" data-en="Request a consultation" data-si="උපදේශනයක් ඉල්ලන්න">Request a consultation</a>
        <a class="btn btn--onNavy" href="%(r)s#register" data-en="Register via WhatsApp" data-si="වාට්සැප් හරහා ලියාපදිංචි වන්න">Register via WhatsApp</a>
      </div>
      <ul class="phero__meta">%(meta)s</ul>
    </div>
    <div class="phero__media">
      <div class="phero__frame">
        <img src="%(r)s%(hero)s" width="1376" height="768" alt="%(alten)s" data-en-alt="%(alten)s" data-si-alt="%(altsi)s" fetchpriority="high" decoding="async">
      </div>
      <span class="phero__tag" %(tagattr)s>%(tag)s</span>
    </div>
  </div>
</section>
""" % {
        "num": number,
        "labelattr": attr(label_en, label_si),
        "label": esc(label_en),
        "titleattr": attr(title_en, title_si),
        "title": esc(title_en),
        "leadattr": attr(lead_en, lead_si),
        "lead": esc(lead_en),
        "r": r,
        "hero": hero_file,
        "alten": esc(hero_alt_en),
        "altsi": esc(hero_alt_si),
        "tagattr": attr("Digital Race · " + label_en + " " + number, "Digital Race · " + label_si + " " + number),
        "tag": esc("Digital Race · " + label_en + " " + number),
        "meta": "".join(meta),
    }


def toc_block(items):
    lis = []
    for anchor, en, si in items:
        lis.append('<li><a href="#%s" %s>%s</a></li>' % (anchor, attr(en, si), esc(en)))
    return '<nav class="toc" aria-label="On this page"><h2 data-en="On this page" data-si="මෙම පිටුවේ">On this page</h2><ol>%s</ol></nav>' % "".join(lis)


def section_heading(anchor, en, si):
    return '<h2 id="%s" %s>%s</h2>' % (anchor, attr(en, si), esc(en))


def paragraphs(pairs):
    return "".join("<p %s>%s</p>" % (attr(en, si), esc(en)) for en, si in pairs)


def steps_block(steps):
    out = ['<div class="steps">']
    for s in steps:
        out.append(
            '<div class="step"><h3 %s>%s</h3><p %s>%s</p></div>'
            % (attr(s["title_en"], s["title_si"]), esc(s["title_en"]), attr(s["text_en"], s["text_si"]), esc(s["text_en"]))
        )
    out.append("</div>")
    return "".join(out)


def ticks_block(items_en, items_si):
    out = ['<ul class="ticks">']
    for en, si in zip(items_en, items_si):
        out.append('<li><span class="tick" aria-hidden="true">%s</span><span %s>%s</span></li>' % (CHECK, attr(en, si), esc(en)))
    out.append("</ul>")
    return "".join(out)


def examples_block(examples):
    out = ['<div class="examples">']
    for i, ex in enumerate(examples, 1):
        out.append(
            '<article class="example"><h3><i>%d</i><span %s>%s</span></h3><p %s>%s</p></article>'
            % (i, attr(ex["title_en"], ex["title_si"]), esc(ex["title_en"]), attr(ex["text_en"], ex["text_si"]), esc(ex["text_en"]))
        )
    out.append("</div>")
    return "".join(out)


def workflow_diagram(steps, title_en, title_si, caption_en, caption_si):
    """steps: list of (en, si) short labels; keeps diagrams consistent."""
    out = ['<div class="diagram">', "<h3 %s>%s</h3><p %s>%s</p>" % (attr(title_en, title_si), esc(title_en), attr(caption_en, caption_si), esc(caption_en)), '<div class="flowline">']
    for i, (en, si) in enumerate(steps):
        if i:
            out.append('<span class="flowline__arrow" aria-hidden="true">%s</span>' % ARROW)
        out.append('<div class="flowline__item"><b %s>%s</b><span>%d</span></div>' % (attr(en, si), esc(en), i + 1))
    out.append("</div></div>")
    return "".join(out)


def related_cards(depth, cards):
    """cards: list of dicts with href, num, title_en/si, kind_en/si, note_en/si"""
    out = ['<div class="relgrid">']
    for c in cards:
        out.append(
            '<a class="relcard" href="%s"><i aria-hidden="true">%s</i><span><b %s>%s</b><span %s>%s</span>%s</span></a>'
            % (
                c["href"],
                esc(c["num"]),
                attr(c["title_en"], c["title_si"]),
                esc(c["title_en"]),
                attr(c["kind_en"], c["kind_si"]),
                esc(c["kind_en"]),
                ("<small %s>%s</small>" % (attr(c["note_en"], c["note_si"]), esc(c["note_en"]))) if c.get("note_en") else "",
            )
        )
    out.append("</div>")
    return "".join(out)


def share_block(depth, social_file):
    r = rel_root(depth)
    return """<div class="share">
  <span data-en="Share this page" data-si="මෙම පිටුව බෙදාගන්න">Share this page</span>
  <a class="btn btn--primary btn--sm" id="shareFacebook" href="#" target="_blank" rel="noopener" data-en="Share on Facebook" data-si="Facebook හි බෙදාගන්න">Share on Facebook</a>
  <a class="btn btn--ghost btn--sm" id="shareWhatsApp" href="#" target="_blank" rel="noopener" data-en="Share on WhatsApp" data-si="WhatsApp හි බෙදාගන්න">Share on WhatsApp</a>
  <button class="btn btn--ghost btn--sm" id="copyLink" type="button" data-en="Copy page link" data-si="පිටු සබැඳිය පිටපත් කරන්න" data-copied-en="Link copied" data-copied-si="සබැඳිය පිටපත් විය">Copy page link</button>
  <p class="share__note"><a href="%(r)s%(social)s" download style="color:var(--blue-600);font-weight:700;text-decoration:underline" data-en="Download the 1200 × 630 social media image" data-si="1200 × 630 සමාජ මාධ්‍ය රූපය බාගන්න">Download the 1200 × 630 social media image</a></p>
</div>
""" % {"r": r, "social": social_file}


def cta_block(depth):
    c = C.CTA
    return """<aside class="cta">
  <span class="eyebrow" data-en="%(eyebrow_en)s" data-si="%(eyebrow_si)s">%(eyebrow_en)s</span>
  <h2 data-en="%(title_en)s" data-si="%(title_si)s">%(title_en)s</h2>
  <p data-en="%(text_en)s" data-si="%(text_si)s">%(text_en)s</p>
  <div class="btn-row">
    <a class="btn btn--wa" href="#" data-wa="consult" data-en="%(primary_en)s" data-si="%(primary_si)s">%(primary_en)s</a>
    <a class="btn btn--onNavy" href="%(r)s#register" data-en="%(secondary_en)s" data-si="%(secondary_si)s">%(secondary_en)s</a>
  </div>
  <p class="cta__note" data-en="%(note_en)s" data-si="%(note_si)s">%(note_en)s</p>
</aside>
""" % {
        "eyebrow_en": esc(c["en"]["eyebrow"]), "eyebrow_si": esc(c["si"]["eyebrow"]),
        "title_en": esc(c["en"]["title"]), "title_si": esc(c["si"]["title"]),
        "text_en": esc(c["en"]["text"]), "text_si": esc(c["si"]["text"]),
        "primary_en": esc(c["en"]["primary"]), "primary_si": esc(c["si"]["primary"]),
        "secondary_en": esc(c["en"]["secondary"]), "secondary_si": esc(c["si"]["secondary"]),
        "note_en": esc(c["en"]["note"]), "note_si": esc(c["si"]["note"]),
        "r": rel_root(depth),
    }


def pager(prev_item, next_item):
    """items: (href, kicker_en, kicker_si, title_en, title_si) or None"""
    out = ['<nav class="pager" aria-label="Previous and next">']
    for item, default_en, default_si in ((prev_item, "Previous", "පෙර"), (next_item, "Next", "ඊළඟ")):
        if item:
            href, k_en, k_si, t_en, t_si = item
            out.append(
                '<a href="%s"><small %s>%s</small><b %s>%s</b><span>%s</span></a>'
                % (href, attr(k_en, k_si), esc(k_en), attr(t_en, t_si), esc(t_en), ARROW)
            )
        else:
            out.append("<span></span>")
    out.append("</nav>")
    return "".join(out)


def footer_block(depth):
    r = rel_root(depth)
    return """<footer class="footer" id="contact">
  <div class="wrap">
    <div class="footer__grid">
      <div>
        <a class="footer__brand" href="%(r)s"><img src="%(r)sassets/img/ceyteq-logo.png" alt="CEYTEQ — Ceylon Technology" width="900" height="347"></a>
        <p style="margin-top:14px;max-width:44ch" data-en="Practical bilingual digital business education for Sri Lankan entrepreneurs — from diagnosis to independent digital management." data-si="ශ්‍රී ලාංකික ව්‍යවසායකයින් සඳහා ප්‍රායෝගික ද්විභාෂා ඩිජිටල් ව්‍යාපාර අධ්‍යාපනය — විශ්ලේෂණයից ස්වාධීන ඩිජිටල් කළමනාකරණය දක්වා.">Practical bilingual digital business education for Sri Lankan entrepreneurs.</p>
      </div>
      <div>
        <h2 data-en="Program details" data-si="ක්‍රමයේ විස්තර">Program details</h2>
        <ul>
          <li><a href="%(r)sprogram/" data-en="All program details" data-si="සියලු ක්‍රමයේ විස්තර">All program details</a></li>
          <li><a href="%(r)sprogram/#journey" data-en="Program Journey — 6 stages" data-si="ක්‍රමයේ ගමන — අදියර 6">Program Journey — 6 stages</a></li>
          <li><a href="%(r)sprogram/#benefits" data-en="Program Benefits — 14 topics" data-si="ක්‍රමයේ ප්‍රතිලාභ — මාතෘකා 14">Program Benefits — 14 topics</a></li>
          <li><a href="%(r)s#modules" data-en="18 practical modules" data-si="ප්‍රායෝගික මොඩියුල 18">18 practical modules</a></li>
          <li><a href="%(r)s#how-it-works" data-en="8 system workflows" data-si="පද්ධති ක්‍රියාපටි 8">8 system workflows</a></li>
        </ul>
      </div>
      <div>
        <h2 data-en="Contact" data-si="සම්බන්ධතා">Contact</h2>
        <ul>
          <li><a href="tel:+94788607143">+94 78 860 7143</a></li>
          <li><a href="tel:+94768607143">+94 76 860 7143</a></li>
          <li><a href="mailto:info.ceyteq@gmail.com">info.ceyteq@gmail.com</a></li>
          <li><a href="%(r)s#register" data-en="Register on WhatsApp" data-si="වාට්සැප් හරහා ලියාපදිංචි වන්න">Register on WhatsApp</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__bottom">
      <span data-en="© 2026 CEYTEQ — Ceylon Technology. All rights reserved." data-si="© 2026 CEYTEQ — Ceylon Technology. සියලු හිමිකම් ඇවිරිණි.">© 2026 CEYTEQ — Ceylon Technology. All rights reserved.</span>
      <span data-en="Digital Race is a learning and implementation program. We do not guarantee sales, viral reach or search engine rankings." data-si="Digital Race යනු ඉගෙනුම් හා ක්‍රියාත්මක කිරීමේ ක්‍රමයකි. අපි විකුණුම්, වයිරස් ප්‍රචාරණය හෝ සෙවුම් යන්ත්‍ර ශ්‍රේණිගත කිරීම් සහතික නොකරමු.">Digital Race is a learning and implementation program.</span>
    </div>
  </div>
</footer>
<a class="wa-float" href="#" data-wa="ask" data-en-aria="Chat with CEYTEQ on WhatsApp" data-si-aria="WhatsApp හරහා CEYTEQ සමඟ කතා කරන්න" aria-label="Chat with CEYTEQ on WhatsApp">
  <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2c-5.52 0-9.99 4.47-9.99 9.99 0 1.76.46 3.48 1.34 4.99L2 22l5.16-1.35a10 10 0 0 0 4.88 1.24h.01c5.52 0 9.99-4.47 9.99-9.99A9.98 9.98 0 0 0 20.05 4.9 9.98 9.98 0 0 0 12.04 2zm5.8 14.06c-.24.68-1.4 1.3-1.94 1.34-.54.05-1.03.24-3.5-.73-2.95-1.16-4.85-4.2-5-4.4-.14-.2-1.18-1.57-1.18-3 0-1.42.75-2.12 1.02-2.42.26-.3.58-.37.78-.37.19 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.83 2 .9 2.14.07.15.12.32.02.51-.1.2-.15.32-.29.49-.14.17-.3.38-.43.51-.14.14-.29.3-.13.59.17.29.74 1.22 1.59 1.98 1.09.97 2.01 1.28 2.3 1.43.29.15.46.12.63-.07.17-.2.73-.85.93-1.14.2-.29.39-.24.66-.15.26.1 1.65.78 1.93.92.29.15.48.22.55.34.07.12.07.71-.17 1.4z"/></svg>
  <span data-en="Chat with us" data-si="අපි සමඟ කතා කරන්න">Chat with us</span>
</a>
<button class="to-top" id="toTop" type="button" data-en-aria="Back to top" data-si-aria="ඉහළට" aria-label="Back to top"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
<script src="%(r)sassets/js/program.js"></script>
</body>
</html>
""" % {"r": r}


def stage_sidebar(depth, stages, current, stage_titles):
    out = ['<aside class="side"><div class="side__card"><h2 data-en="All six journey stages" data-si="ගමනේ අදියර හයම">All six journey stages</h2>']
    for s in stages:
        en, si = stage_titles[s["number"]]
        href = "%sprogram/stages/%s/" % (rel_root(depth), s["slug"])
        cur = ' aria-current="page"' if s["number"] == current else ""
        out.append('<a class="numlink" href="%s"%s><i>%s</i><span %s>%s</span></a>' % (href, cur, s["number"], attr(en, si), esc(en)))
    out.append('</div><div class="side__card"><h2 data-en="Program Benefits" data-si="ක්‍රමයේ ප්‍රතිලාභ">Program Benefits</h2>')
    out.append('<a class="numlink" href="%sprogram/#benefits"><i aria-hidden="true">14</i><span data-en="Explore all 14 benefits" data-si="ප්‍රතිලාභ 14ම ගවේෂණය කරන්න">Explore all 14 benefits</span></a>' % rel_root(depth))
    out.append('</div></aside>')
    return "".join(out)


def benefit_sidebar(depth, benefits, current, benefit_titles):
    out = ['<aside class="side"><div class="side__card"><h2 data-en="All fourteen benefits" data-si="ප්‍රතිලාභ දහහතරම">All fourteen benefits</h2>']
    for b in benefits:
        en, si = benefit_titles[b["number"]][0], benefit_titles[b["number"]][1]
        href = "%sprogram/benefits/%s/" % (rel_root(depth), b["slug"])
        cur = ' aria-current="page"' if b["number"] == current else ""
        out.append('<a class="numlink" href="%s"%s><i>%s</i><span %s>%s</span></a>' % (href, cur, b["number"], attr(en, si), esc(en)))
    out.append('</div><div class="side__card"><h2 data-en="Program Journey" data-si="ක්‍රමයේ ගමන">Program Journey</h2>')
    out.append('<a class="numlink" href="%sprogram/#journey"><i aria-hidden="true">06</i><span data-en="Explore all 6 stages" data-si="අදියර 6ම ගවේෂණය කරන්න">Explore all 6 stages</span></a>' % rel_root(depth))
    out.append('</div></aside>')
    return "".join(out)


def module_cards(depth, numbers):
    r = rel_root(depth)
    cards = []
    for n in numbers:
        en, si = C.MODULES[n - 1]
        cards.append({
            "href": "%s#module-%02d" % (r, n),
            "num": "%02d" % n,
            "title_en": en, "title_si": si,
            "kind_en": "Practical module", "kind_si": "ප්‍රායෝගික මොඩියුලය",
            "note_en": "View on the program page", "note_si": "ක්‍රමයේ පිටුවේ බලන්න",
        })
    return cards


def workflow_cards(depth, numbers):
    r = rel_root(depth)
    cards = []
    for n in numbers:
        en, si = C.WORKFLOWS[n - 1]
        cards.append({
            "href": "%s#workflow-%d" % (r, n),
            "num": "%02d" % n,
            "title_en": en, "title_si": si,
            "kind_en": "System workflow", "kind_si": "පද්ධති ක්‍රියාපටිය",
            "note_en": "View the diagram", "note_si": "රූප සටහන බලන්න",
        })
    return cards


def stage_link_cards(depth, numbers, stage_titles):
    r = rel_root(depth)
    cards = []
    for n in numbers:
        s = C.STAGES[n - 1]
        en, si = stage_titles[s["number"]]
        cards.append({
            "href": "%sprogram/stages/%s/" % (r, s["slug"]),
            "num": s["number"],
            "title_en": en, "title_si": si,
            "kind_en": "Program Journey · Stage " + s["number"],
            "kind_si": "ක්‍රමයේ ගමන · අදියර " + s["number"],
            "note_en": "Read the stage guide", "note_si": "අදියර මාර්ගෝපදේශය කියවන්න",
        })
    return cards


def benefit_link_cards(depth, numbers, benefit_titles):
    r = rel_root(depth)
    cards = []
    for n in numbers:
        b = C.BENEFITS[n - 1]
        en, si = benefit_titles[b["number"]][0], benefit_titles[b["number"]][1]
        cards.append({
            "href": "%sprogram/benefits/%s/" % (r, b["slug"]),
            "num": b["number"],
            "title_en": en, "title_si": si,
            "kind_en": "Program Benefit " + b["number"],
            "kind_si": "ක්‍රමයේ ප්‍රතිලාභය " + b["number"],
            "note_en": "Read the benefit guide", "note_si": "ප්‍රතිලාභ මාර්ගෝපදේශය කියවන්න",
        })
    return cards


def build_stage(stage, stages, stage_titles, benefit_titles):
    depth = 3
    r = rel_root(depth)
    s = stage
    n = int(s["number"])
    title_en, title_si = stage_titles[s["number"]]
    canonical = page_url("stages", s["slug"])
    hero_file = hero_rel(s["hero"])
    social_file = social_rel(s["hero"])
    og_file = og_rel(s["hero"])

    crumbs = breadcrumbs(depth, [
        ("Home", "මුල් පිටුව", r),
        ("Program", "ක්‍රමය", r + "program/"),
        ("Program Journey", "ක්‍රමයේ ගමන", r + "program/#journey"),
        ("%s %s" % (title_en, s["number"]), "%s %s" % (title_si, s["number"]), None),
    ])

    toc_items = [
        ("meaning", "What this stage means", "මෙම අදියරේ අර්ථය"),
        ("importance", "Why this stage matters to your business", "මෙය ඔබේ ව්‍යාපාරයට වැදගත් වන්නේ ඇයි"),
        ("happens", "What happens during this stage", "මෙම අදියරේදී සිදුවන්නේ කුමක්ද"),
        ("guidance", "How CEYTEQ guides the business owner", "CEYTEQ ව්‍යාපාර හිමිකරුට මග පෙන්වන ආකාරය"),
        ("capabilities", "Knowledge and practical capabilities you develop", "ඔබ වර්ධනය කරගන්නා දැනුම හා ප්‍රායෝගික හැකියාවන්"),
        ("outcomes", "Expected learning outcomes", "අපේක්ෂිත ඉගෙනුම් ප්‍රතිඵල"),
        ("examples", "Practical examples", "ප්‍රායෝගික උදාහරණ"),
        ("connection", "How this stage connects to the next stage", "මෙම අදියර ඊළඟ අදියරට සම්බන්ධ වන ආකාරය"),
        ("modules", "Practical modules connected to this stage", "මෙම අදියරට සම්බන්ධ ප්‍රායෝගික මොඩියුල"),
        ("workflows", "System workflows connected to this stage", "මෙම අදියරට සම්බන්ධ පද්ධති ක්‍රියාපටි"),
        ("related", "Related program details", "අදාළ ක්‍රමයේ විස්තර"),
    ]

    prev_s = stages[n - 2] if n > 1 else None
    next_s = stages[n] if n < len(stages) else None
    prev_item = None
    next_item = None
    if prev_s:
        pe, ps = stage_titles[prev_s["number"]]
        prev_item = ("%sprogram/stages/%s/" % (r, prev_s["slug"]), "Previous stage", "පෙර අදියර", "%s %s" % (pe, prev_s["number"]), "%s %s" % (ps, prev_s["number"]))
    if next_s:
        ne, ns = stage_titles[next_s["number"]]
        next_item = ("%sprogram/stages/%s/" % (r, next_s["slug"]), "Next stage", "ඊළඟ අදියර", "%s %s" % (ne, next_s["number"]), "%s %s" % (ns, next_s["number"]))

    # Connection diagram: current stage and next stage.
    diag_steps = [(title_en, title_si)]
    if next_s:
        ne, ns = stage_titles[next_s["number"]]
        diag_steps.append((ne, ns))
    diag_steps.append(("Independent digital management", "ස්වාධීන ඩිජිටල් කළමනාකරණය"))

    body = []
    body.append(crumbs)
    body.append(hero_block(
        depth,
        "Program Journey · Stage", "ක්‍රමයේ ගමන · අදියර", s["number"], title_en, title_si,
        s["summary_en"], s["summary_si"], hero_file,
        "%s — Digital Race stage %s" % (title_en, s["number"]),
        "%s — Digital Race අදියර %s" % (title_si, s["number"]),
        [
            ("Original stage number %s" % s["number"], "මුල් අදියර අංකය %s" % s["number"]),
            ("Full English and Sinhala guide", "සම්පූර්ණ ඉංග්‍රීසි හා සිංහල මාර්ගෝපදේශය"),
            ("Part of the six-stage Digital Race journey", "අදියර හයක Digital Race ගමනේ කොටසකි"),
        ],
    ))

    body.append('<main id="main"><div class="section"><div class="wrap article">')
    body.append('<div class="prose">')
    body.append(paragraphs([("The activities and examples on this page illustrate possible ways to apply the program. The appropriate approach depends on the business; consult CEYTEQ about the current program scope and any separate costs. Results are not guaranteed.", "මෙම පිටුවේ ක්‍රියාකාරකම් හා උදාහරණ මගින් ක්‍රමය යෙදිය හැකි ආකාර පැහැදිලි කෙරේ. සුදුසු ප්‍රවේශය ව්‍යාපාරය අනුව වෙනස් වේ. වත්මන් ක්‍රමයේ විෂය පථය සහ වෙනම පිරිවැය පිළිබඳව CEYTEQ වෙතින් විමසන්න. ප්‍රතිඵල සහතික නොකෙරේ.")]))
    body.append(toc_block(toc_items))

    body.append(section_heading("meaning", "What this stage means", "මෙම අදියරේ අර්ථය"))
    body.append(paragraphs([(s["meaning_en"], s["meaning_si"])]))

    body.append(section_heading("importance", "Why this stage matters to your business", "මෙය ඔබේ ව්‍යාපාරයට වැදගත් වන්නේ ඇයි"))
    body.append(paragraphs([(s["importance_en"], s["importance_si"])]))

    body.append(section_heading("happens", "What happens during this stage", "මෙම අදියරේදී සිදුවන්නේ කුමක්ද"))
    body.append(steps_block(s["process"]))

    body.append(section_heading("guidance", "How CEYTEQ guides the business owner", "CEYTEQ ව්‍යාපාර හිමිකරුට මග පෙන්වන ආකාරය"))
    body.append(paragraphs([(s["guidance_en"], s["guidance_si"])]))

    body.append(section_heading("capabilities", "Knowledge and practical capabilities you develop", "ඔබ වර්ධනය කරගන්නා දැනුම හා ප්‍රායෝගික හැකියාවන්"))
    body.append(ticks_block(s["capabilities_en"], s["capabilities_si"]))

    body.append(section_heading("outcomes", "Expected learning outcomes", "අපේක්ෂිත ඉගෙනුම් ප්‍රතිඵල"))
    body.append(ticks_block(s["outcomes_en"], s["outcomes_si"]))

    body.append(section_heading("examples", "Practical examples", "ප්‍රායෝගික උදාහරණ"))
    body.append(examples_block(s["examples"]))

    body.append(section_heading("connection", "How this stage connects to the next stage", "මෙම අදියර ඊළඟ අදියරට සම්බන්ධ වන ආකාරය"))
    body.append(paragraphs([(s["connection_en"], s["connection_si"])]))
    body.append(workflow_diagram(
        diag_steps,
        "The connected sequence", "සම්බන්ධිත අනුපිළිවෙල",
        "Each stage prepares the evidence and capability for the next. The journey ends with independent digital business management.",
        "සෑම අදියරක්ම ඊළඟ අදියර සඳහා සාක්ෂි හා හැකියාව සකස් කරයි. ගමන අවසන් වන්නේ ස්වාධීන ඩිජිටල් ව්‍යාපාර කළමනාකරණයෙනි.",
    ))

    body.append(section_heading("modules", "Practical modules connected to this stage", "මෙම අදියරට සම්බන්ධ ප්‍රායෝගික මොඩියුල"))
    body.append(paragraphs([(
        "These existing Digital Race practical modules are used in this stage. Each one remains available on the main program page with its original title, description and outcome.",
        "මෙම පවතින Digital Race ප්‍රායෝගික මොඩියුල මෙම අදියරේදී භාවිත කෙරේ. ඒ සෑම එකක්ම මුල් මාතෘකාව, විස්තරය සහ ප්‍රතිඵලය සමඟ ප්‍රධාන ක්‍රමයේ පිටුවේ ලබා ගත හැක.",
    )]))
    body.append(related_cards(depth, module_cards(depth, s["modules"])))

    body.append(section_heading("workflows", "System workflows connected to this stage", "මෙම අදියරට සම්බන්ධ පද්ධති ක්‍රියාපටි"))
    body.append(paragraphs([(
        "The system diagrams on the main page explain the order in which the work happens. The workflows below are the ones most directly used to teach this stage.",
        "ප්‍රධාන පිටුවේ පද්ධති රූප සටහන් කාර්යය සිදුවන අනුපිළිවෙල පැහැදිලි කරයි. පහත ක්‍රියාපටි මෙම අදියර ඉගැන්වීමට වඩාත් සෘජුවම භාවිත වන ඒවාය.",
    )]))
    body.append(related_cards(depth, workflow_cards(depth, s["workflows"])))

    body.append(section_heading("related", "Related program details", "අදාළ ක්‍රමයේ විස්තර"))
    body.append('<h3 data-en="Program benefits developed here" data-si="මෙහි වර්ධනය වන ක්‍රමයේ ප්‍රතිලාභ">Program benefits developed here</h3>')
    body.append(related_cards(depth, benefit_link_cards(depth, s["benefits"], benefit_titles)))
    body.append('<h3 data-en="Continue the journey" data-si="ගමන දිගටම">Continue the journey</h3>')
    other_stages = [i for i in range(1, 7) if i != n]
    body.append(related_cards(depth, stage_link_cards(depth, other_stages, stage_titles)))

    body.append(share_block(depth, social_file))
    body.append(pager(prev_item, next_item))
    body.append(cta_block(depth))
    body.append('</div>')
    body.append(stage_sidebar(depth, stages, s["number"], stage_titles))
    body.append('</div></div></main>')
    body.append(footer_block(depth))

    # Structured data
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Program", "item": SITE + "/program/"},
                {"@type": "ListItem", "position": 3, "name": "Stage %s — %s" % (s["number"], title_en), "item": canonical},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "LearningResource",
            "name": "Digital Race Stage %s — %s" % (s["number"], title_en),
            "description": s["meta_en"],
            "url": canonical,
            "image": SITE + "/" + og_file,
            "inLanguage": ["en", "si"],
            "learningResourceType": "Program stage guide",
            "isPartOf": {"@type": "Course", "name": "CEYTEQ Digital Race", "url": SITE + "/"},
            "provider": {"@type": "Organization", "name": "CEYTEQ — Ceylon Technology", "url": SITE + "/"},
        },
    ]
    extra = "".join(jsonld(x) for x in ld) + "\n"

    doc = head_block(depth, s["seo_en"], s["meta_en"], canonical, og_file,
                     "%s — Digital Race stage %s" % (title_en, s["number"]), title_si, extra)
    doc += header_block(depth, "Program Journey", "ක්‍රමයේ ගමන")
    doc += "".join(body)
    path = os.path.join(OUT, "stages", s["slug"], "index.html")
    io_write(path, doc)
    return path


def build_benefit(benefit, benefits, stage_titles, benefit_titles):
    depth = 3
    r = rel_root(depth)
    b = benefit
    n = int(b["number"])
    content = C.BENEFIT_CONTENT[b["number"]]
    title_en, title_si = benefit_titles[b["number"]][0], benefit_titles[b["number"]][1]
    short_en, short_si = benefit_titles[b["number"]][2], benefit_titles[b["number"]][3]
    canonical = page_url("benefits", b["slug"])
    hero_file = hero_rel(b["hero"])
    social_file = social_rel(b["hero"])
    og_file = og_rel(b["hero"])

    seo_en = "Benefit %s — %s | CEYTEQ Digital Race" % (b["number"], title_en)
    seo_si = "ප්‍රතිලාභය %s — %s | CEYTEQ Digital Race" % (b["number"], title_si)
    meta_en = "%s Learn the purpose, business relevance, practical application and learning outcomes in the CEYTEQ Digital Race program." % short_en

    crumbs = breadcrumbs(depth, [
        ("Home", "මුල් පිටුව", r),
        ("Program", "ක්‍රමය", r + "program/"),
        ("Program Benefits", "ක්‍රමයේ ප්‍රතිලාභ", r + "program/#benefits"),
        ("%s %s" % (title_en, b["number"]), "%s %s" % (title_si, b["number"]), None),
    ])

    toc_items = [
        ("purpose", "Purpose of this benefit", "මෙම ප්‍රතිලාභයේ අරමුණ"),
        ("relevance", "Why it matters for a business", "ව්‍යාපාරයකට එය වැදගත් වන්නේ ඇයි"),
        ("application", "How it is applied in Digital Race", "Digital Race හිදී එය යොදන ආකාරය"),
        ("process", "What you learn to do", "ඔබ ඉගෙන ගන්නා දේ"),
        ("outcomes", "Expected learning outcomes", "අපේක්ෂිත ඉගෙනුම් ප්‍රතිඵල"),
        ("examples", "Practical examples", "ප්‍රායෝගික උදාහරණ"),
        ("connection", "Connection to the wider program", "පුළුල් ක්‍රමය සමඟ සම්බන්ධය"),
        ("modules", "Related practical modules and workflows", "අදාළ ප්‍රායෝගික මොඩියුල හා ක්‍රියාපටි"),
        ("related", "Related program details", "අදාළ ක්‍රමයේ විස්තර"),
    ]

    prev_b = benefits[n - 2] if n > 1 else None
    next_b = benefits[n] if n < len(benefits) else None
    prev_item = None
    next_item = None
    if prev_b:
        pe = benefit_titles[prev_b["number"]][0]
        ps = benefit_titles[prev_b["number"]][1]
        prev_item = ("%sprogram/benefits/%s/" % (r, prev_b["slug"]), "Previous benefit", "පෙර ප්‍රතිලාභය", "%s %s" % (pe, prev_b["number"]), "%s %s" % (ps, prev_b["number"]))
    if next_b:
        ne = benefit_titles[next_b["number"]][0]
        ns = benefit_titles[next_b["number"]][1]
        next_item = ("%sprogram/benefits/%s/" % (r, next_b["slug"]), "Next benefit", "ඊළඟ ප්‍රතිලාභය", "%s %s" % (ne, next_b["number"]), "%s %s" % (ns, next_b["number"]))

    body = []
    body.append(crumbs)
    body.append(hero_block(
        depth,
        "Program Benefit", "ක්‍රමයේ ප්‍රතිලාභය", b["number"], title_en, title_si,
        short_en, short_si, hero_file,
        "%s — Digital Race benefit %s" % (title_en, b["number"]),
        "%s — Digital Race ප්‍රතිලාභය %s" % (title_si, b["number"]),
        [
            ("Original benefit number %s" % b["number"], "මුල් ප්‍රතිලාභ අංකය %s" % b["number"]),
            ("Full English and Sinhala guide", "සම්පූර්ණ ඉංග්‍රීසි හා සිංහල මාර්ගෝපදේශය"),
            ("One of fourteen Digital Race learning outcomes", "Digital Race ඉගෙනුම් ප්‍රතිඵල දහහතරෙන් එකකි"),
        ],
    ))

    body.append('<main id="main"><div class="section"><div class="wrap article">')
    body.append('<div class="prose">')
    body.append(paragraphs([("The activities and examples on this page illustrate possible ways to apply the program. The appropriate approach depends on the business; consult CEYTEQ about the current program scope and any separate costs. Results are not guaranteed.", "මෙම පිටුවේ ක්‍රියාකාරකම් හා උදාහරණ මගින් ක්‍රමය යෙදිය හැකි ආකාර පැහැදිලි කෙරේ. සුදුසු ප්‍රවේශය ව්‍යාපාරය අනුව වෙනස් වේ. වත්මන් ක්‍රමයේ විෂය පථය සහ වෙනම පිරිවැය පිළිබඳව CEYTEQ වෙතින් විමසන්න. ප්‍රතිඵල සහතික නොකෙරේ.")]))
    body.append(toc_block(toc_items))

    body.append(section_heading("purpose", "Purpose of this benefit", "මෙම ප්‍රතිලාභයේ අරමුණ"))
    body.append(paragraphs([(content["purpose_en"], content["purpose_si"])]))

    body.append(section_heading("relevance", "Why it matters for a business", "ව්‍යාපාරයකට එය වැදගත් වන්නේ ඇයි"))
    body.append(paragraphs([(content["relevance_en"], content["relevance_si"])]))

    body.append(section_heading("application", "How it is applied in Digital Race", "Digital Race හිදී එය යොදන ආකාරය"))
    body.append(paragraphs([(content["application_en"], content["application_si"])]))

    body.append(section_heading("process", "What you learn to do", "ඔබ ඉගෙන ගන්නා දේ"))
    body.append(steps_block(content["process"]))

    body.append(section_heading("outcomes", "Expected learning outcomes", "අපේක්ෂිත ඉගෙනුම් ප්‍රතිඵල"))
    body.append(ticks_block(content["outcomes_en"], content["outcomes_si"]))

    body.append(section_heading("examples", "Practical examples", "ප්‍රායෝගික උදාහරණ"))
    body.append(examples_block(content["examples"]))

    body.append(section_heading("connection", "Connection to the wider program", "පුළුල් ක්‍රමය සමඟ සම්බන්ධය"))
    body.append(paragraphs([(content["connection_en"], content["connection_si"])]))
    body.append(workflow_diagram(
        [("Diagnose", "විශ්ලේෂණය"), ("Learn and apply", "ඉගෙනීම හා යෙදීම"), ("Manage independently", "ස්වාධීනව කළමනාකරණය")],
        "From knowledge to independent practice", "දැනුමෙන් ස්වාධීන පුහුණුවට",
        "Digital Race develops understanding first, then guided practice, then the confidence to continue without depending on the program.",
        "Digital Race පළමුව අවබෝධයත්, පසුව මගපෙන්වූ පුහුණුවත්, ඉන්පසු ක්‍රමය මත යැපෙන්නේ නැතිව දිගටම කරගෙන යාමේ විශ්වාසයත් වර්ධනය කරයි.",
    ))

    body.append(section_heading("modules", "Related practical modules and workflows", "අදාළ ප්‍රායෝගික මොඩියුල හා ක්‍රියාපටි"))
    body.append(paragraphs([(
        "This benefit is taught through the following existing practical modules and system workflows. They remain part of the main Digital Race program page.",
        "මෙම ප්‍රතිලාභය පහත පවතින ප්‍රායෝගික මොඩියුල හා පද්ධති ක්‍රියාපටි හරහා ඉගැන්වේ. ඒවා ප්‍රධාන Digital Race ක්‍රමයේ පිටුවේම කොටසකි.",
    )]))
    body.append(related_cards(depth, module_cards(depth, b["related"]["modules"]) + workflow_cards(depth, b["related"]["workflows"])))

    body.append(section_heading("related", "Related program details", "අදාළ ක්‍රමයේ විස්තර"))
    body.append('<h3 data-en="Journey stages where this benefit is developed" data-si="මෙම ප්‍රතිලාභය වර්ධනය වන ගමන් අදියර">Journey stages where this benefit is developed</h3>')
    body.append(related_cards(depth, stage_link_cards(depth, b["related"]["stages"], stage_titles)))
    body.append('<h3 data-en="Other program benefits" data-si="අනෙකුත් ක්‍රමයේ ප්‍රතිලාභ">Other program benefits</h3>')
    other_benefits = [i for i in range(1, 15) if i != n]
    body.append(related_cards(depth, benefit_link_cards(depth, other_benefits, benefit_titles)))

    body.append(share_block(depth, social_file))
    body.append(pager(prev_item, next_item))
    body.append(cta_block(depth))
    body.append('</div>')
    body.append(benefit_sidebar(depth, benefits, b["number"], benefit_titles))
    body.append('</div></div></main>')
    body.append(footer_block(depth))

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Program", "item": SITE + "/program/"},
                {"@type": "ListItem", "position": 3, "name": "Benefit %s — %s" % (b["number"], title_en), "item": canonical},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "LearningResource",
            "name": "Digital Race Benefit %s — %s" % (b["number"], title_en),
            "description": meta_en,
            "url": canonical,
            "image": SITE + "/" + og_file,
            "inLanguage": ["en", "si"],
            "learningResourceType": "Program benefit guide",
            "isPartOf": {"@type": "Course", "name": "CEYTEQ Digital Race", "url": SITE + "/"},
            "provider": {"@type": "Organization", "name": "CEYTEQ — Ceylon Technology", "url": SITE + "/"},
        },
    ]
    extra = "".join(jsonld(x) for x in ld) + "\n"

    doc = head_block(depth, seo_en, meta_en, canonical, og_file,
                     "%s — Digital Race benefit %s" % (title_en, b["number"]), seo_si, extra)
    doc += header_block(depth, "Program Benefits", "ක්‍රමයේ ප්‍රතිලාභ")
    doc += "".join(body)
    path = os.path.join(OUT, "benefits", b["slug"], "index.html")
    io_write(path, doc)
    return path


def build_hub(stage_titles, benefit_titles):
    depth = 1
    r = rel_root(depth)
    canonical = SITE + "/program/"
    og_file = "assets/img/ceyteq-og.jpg"
    title = "Digital Race Program Guide — 6 Stages, 14 Benefits | CEYTEQ"
    desc = ("Explore the complete CEYTEQ Digital Race program: six journey stages, fourteen program benefits, "
            "eighteen practical modules and eight system workflows. Full English and Sinhala guides.")
    extra_meta = ""

    crumbs = breadcrumbs(depth, [
        ("Home", "මුල් පිටුව", r),
        ("Program details", "ක්‍රමයේ විස්තර", None),
    ])

    stage_cards = []
    for s in C.STAGES:
        en, si = stage_titles[s["number"]]
        stage_cards.append({
            "href": "%sprogram/stages/%s/" % (r, s["slug"]),
            "num": s["number"],
            "title_en": en, "title_si": si,
            "kind_en": "Program Journey · Stage " + s["number"],
            "kind_si": "ක්‍රමයේ ගමන · අදියර " + s["number"],
            "note_en": s["summary_en"], "note_si": s["summary_si"],
        })

    benefit_cards = []
    for b in C.BENEFITS:
        en, si = benefit_titles[b["number"]][0], benefit_titles[b["number"]][1]
        benefit_cards.append({
            "href": "%sprogram/benefits/%s/" % (r, b["slug"]),
            "num": b["number"],
            "title_en": en, "title_si": si,
            "kind_en": "Program Benefit " + b["number"],
            "kind_si": "ක්‍රමයේ ප්‍රතිලාභය " + b["number"],
            "note_en": benefit_titles[b["number"]][2],
            "note_si": benefit_titles[b["number"]][3],
        })

    hero = """<section class="phero"><div class="wrap phero__in" style="display:block;max-width:900px">
  <div class="phero__num"><b>18</b><span data-en="Practical modules · 6 stages · 14 benefits" data-si="ප්‍රායෝගික මොඩියුල 18 · අදියර 6 · ප්‍රතිලාභ 14">Practical modules · 6 stages · 14 benefits</span></div>
  <h1 data-en="The complete Digital Race program guide" data-si="සම්පූර්ණ Digital Race ක්‍රමයේ මාර්ගෝපදේශය">The complete Digital Race program guide</h1>
  <p class="phero__lead" data-en="Every numbered stage and benefit from the main program page now has its own educational guide. Read in order, or open the topic that matters to your business today." data-si="ප්‍රධාන ක්‍රමයේ පිටුවේ සෑම අංකිත අදියරකටම හා ප්‍රතිලාභයකටම දැන් තමන්ගේම අධ්‍යාපනික මාර්ගෝපදේශයක් ඇත. අනුපිළිවෙලින් කියවන්න, හෝ අද ඔබේ ව්‍යාපාරයට වැදගත් මාතෘකාව විවෘත කරන්න.">Every numbered stage and benefit from the main program page now has its own educational guide.</p>
  <div class="btn-row">
    <a class="btn btn--wa" href="#" data-wa="consult" data-en="Request a consultation" data-si="උපදේශනයක් ඉල්ලන්න">Request a consultation</a>
    <a class="btn btn--onNavy" href="%(r)s#register" data-en="Register via WhatsApp" data-si="වාට්සැප් හරහා ලියාපදිංචි වන්න">Register via WhatsApp</a>
  </div>
</div></section>
""" % {"r": r}

    body = [crumbs, hero, '<main id="main">']
    body.append('<section class="section" id="journey"><div class="wrap">')
    body.append('<div class="sec-head" style="max-width:780px;margin-bottom:28px"><span class="eyebrow" data-en="Program Journey" data-si="ක්‍රමයේ ගමන">Program Journey</span>')
    body.append('<h2 style="font-size:clamp(1.5rem,4vw,2.2rem);margin-bottom:12px" data-en="Six connected stages" data-si="අන්තර් සම්බන්ධිත අදියර හයක්">Six connected stages</h2>')
    body.append('<p style="color:var(--grey-600)" data-en="Diagnose → Consult → Train → Implement → Optimize → Grow. Each stage feeds the next, so nothing is implemented before the business has been properly diagnosed." data-si="විශ්ලේෂණය → උපදේශනය → පුහුණුවීම → ක්‍රියාත්මක කිරීම → ප්‍රශස්තකරණය → වර්ධනය. සෑම අදියරක්ම ඊළඟ අදියර පෝෂණය කරන බැවින්, ව්‍යාපාරය නිසි ලෙස විශ්ලේෂණය කිරීමට පෙර කිසිවක් ක්‍රියාත්මක නොකෙරේ.">Diagnose → Consult → Train → Implement → Optimize → Grow.</p></div>')
    body.append(related_cards(depth, stage_cards))
    body.append('</div></section>')

    body.append('<section class="section section--tint" id="benefits"><div class="wrap">')
    body.append('<div class="sec-head" style="max-width:780px;margin-bottom:28px"><span class="eyebrow" data-en="Program Benefits" data-si="ක්‍රමයේ ප්‍රතිලාභ">Program Benefits</span>')
    body.append('<h2 style="font-size:clamp(1.5rem,4vw,2.2rem);margin-bottom:12px" data-en="Fourteen numbered learning outcomes" data-si="අංකිත ඉගෙනුම් ප්‍රතිඵල දහහතරක්">Fourteen numbered learning outcomes</h2>')
    body.append('<p style="color:var(--grey-600)" data-en="Each benefit keeps its original number, title and order. Open any card for purpose, business relevance, practical application and learning outcomes in English and Sinhala." data-si="සෑම ප්‍රතිලාභයක්ම මුල් අංකය, මාතෘකාව සහ අනුපිළිවෙල රඳවා ගනී. අරමුණ, ව්‍යාපාරික අදාළත්වය, ප්‍රායෝගික යෙදීම සහ ඉගෙනුම් ප්‍රතිඵල ඉංග්‍රීසි හා සිංහලෙන් බැලීමට ඕනෑම කාඩ්පතක් විවෘත කරන්න.">Each benefit keeps its original number, title and order.</p></div>')
    body.append(related_cards(depth, benefit_cards))
    body.append('</div></section>')

    body.append('<section class="section"><div class="wrap"><div class="sec-head" style="max-width:780px;margin-bottom:28px"><span class="eyebrow" data-en="Practical modules and system workflows" data-si="ප්‍රායෝගික මොඩියුල හා පද්ධති ක්‍රියාපටි">Practical modules and system workflows</span>')
    body.append('<h2 style="font-size:clamp(1.5rem,4vw,2.2rem);margin-bottom:12px" data-en="Eighteen modules, eight workflows, all connected" data-si="මොඩියුල 18, ක්‍රියාපටි 8, සියල්ල සම්බන්ධිතයි">Eighteen modules, eight workflows, all connected</h2>')
    body.append('<p style="color:var(--grey-600)" data-en="The stage and benefit guides link back to these original modules and diagrams. Every one remains accessible on the main website." data-si="අදියර හා ප්‍රතිලාභ මාර්ගෝපදේශ මෙම මුල් මොඩියුල හා රූප සටහන් වෙත නැවත සම්බන්ධ වේ. සෑම එකක්ම ප්‍රධාන වෙබ් අඩවියේ ලබා ගත හැක.">The stage and benefit guides link back to these original modules and diagrams.</p></div>')
    body.append(related_cards(depth, module_cards(depth, list(range(1, 19))) + workflow_cards(depth, list(range(1, 9)))))
    body.append('</div></section></main>')
    body.append(cta_block(depth))
    body.append(share_block(depth, "assets/img/program/social/01-diagnose.jpg"))
    body.append(footer_block(depth))

    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": desc,
        "url": canonical,
        "inLanguage": ["en", "si"],
        "isPartOf": {"@type": "WebSite", "name": "CEYTEQ Digital Race", "url": SITE + "/"},
    }
    extra = jsonld(ld) + "\n" + extra_meta
    doc = head_block(depth, title, desc, canonical, og_file, "CEYTEQ Digital Race program guide", "Digital Race ක්‍රමයේ මාර්ගෝපදේශය", extra)
    doc += header_block(depth, "Program details", "ක්‍රමයේ විස්තර")
    doc += "".join(body)
    io_write(os.path.join(OUT, "index.html"), doc)
    return os.path.join(OUT, "index.html")


def add_homepage_anchors():
    """Add stable, idempotent links without altering the original content."""
    src = io_read(INDEX)
    if 'id="module-01"' not in src:
        count = iter(range(1, 19))
        src, n = re.subn(r'<article class="module reveal">', lambda m: '<article class="module reveal" id="module-%02d">' % next(count), src)
        assert n == 18, n
    if 'id="workflow-1"' not in src:
        src, n = re.subn(r'(<article class="dia reveal">\s*<h4)(><span class="n">)([1-8])(</span>)', lambda m: m[1] + ' id="workflow-' + m[3] + '"' + m[2] + m[3] + m[4], src)
        assert n == 8, n
    if 'assets/css/program-cards.css' not in src:
        src = src.replace('</head>', '<link rel="stylesheet" href="assets/css/program-cards.css">\n</head>', 1)
    def link(category, slug, title):
        return '<a class="program-read-more" href="program/%s/%s/" aria-label="%s" data-en-aria="%s" data-si-aria="%s" data-en="Read More" data-si="තවත් කියවන්න">Read More</a>' % (category, slug, esc('Read more: ' + title[0]), esc('Read more: ' + title[0]), esc('තවත් කියවන්න: ' + title[1]))
    if 'class="program-read-more"' not in src:
        titles, benefits = original_titles()
        for item in C.STAGES:
            pat = r'(<div class="flow__item">\s*<span class="flow__num">' + item['number'] + r'</span>.*?</p>)(\s*</div>)'
            src, n = re.subn(pat, lambda m: m[1] + '\n        ' + link('stages', item['slug'], titles[item['number']]) + m[2], src, count=1, flags=re.S)
            assert n == 1, item['number']
        for item in C.BENEFITS:
            pat = r'(<div class="benefit reveal"><i aria-hidden="true">' + str(int(item['number'])) + r'</i><div>.*?</span>)(</div></div>)'
            src, n = re.subn(pat, lambda m: m[1] + link('benefits', item['slug'], benefits[item['number']]) + m[2], src, count=1, flags=re.S)
            assert n == 1, item['number']
    io_write(INDEX, src)
    return True


def write_sitemap():
    urls = [SITE + "/", SITE + "/program/"]
    urls += [page_url("stages", s["slug"]) for s in C.STAGES]
    urls += [page_url("benefits", b["slug"]) for b in C.BENEFITS]
    rows = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for i, u in enumerate(urls):
        priority = "1.0" if i == 0 else ("0.9" if i == 1 else "0.8")
        rows.append("  <url>\n    <loc>%s</loc>\n    <changefreq>monthly</changefreq>\n    <priority>%s</priority>\n  </url>" % (u, priority))
    rows.append("</urlset>")
    io_write(os.path.join(ROOT, "sitemap.xml"), "\n".join(rows) + "\n")
    return urls


def main():
    stage_titles, benefit_titles = original_titles()
    assert len(stage_titles) == 6, stage_titles
    assert len(benefit_titles) == 14, benefit_titles
    changed = add_homepage_anchors()
    pages = []
    for s in C.STAGES:
        pages.append(build_stage(s, C.STAGES, stage_titles, benefit_titles))
    for b in C.BENEFITS:
        pages.append(build_benefit(b, C.BENEFITS, stage_titles, benefit_titles))
    pages.append(build_hub(stage_titles, benefit_titles))
    urls = write_sitemap()
    print("Built %d pages (anchors added: %s)" % (len(pages), changed))
    for p in pages:
        print("  " + os.path.relpath(p, ROOT))
    print("Sitemap URLs: %d" % len(urls))


if __name__ == "__main__":
    main()
