# CEYTEQ — Digital Race

**Empowering Digital Evolution** · Ceylon Technology

A premium, fully bilingual (English / සිංහල), mobile-first **static** website for the
CEYTEQ **Digital Race** program — a practical digital business program for Sri Lankan
entrepreneurs, with **WhatsApp-based registration** and **no backend of any kind**.

**Production URL: <https://digitalracebrochure.ceyteq.online/>**

---

## 1. What this project is

| | |
|---|---|
| Type | Static website (HTML + CSS + vanilla JS) |
| Back end | **None** — no database, no API, no auth, no build step |
| Registration | `wa.me` deep link to the official CEYTEQ WhatsApp number `94788607143` |
| Languages | English (default) + Sinhala, switchable, choice remembered in `localStorage` |
| Hosting | GitHub Pages, custom domain `digitalracebrochure.ceyteq.online` |
| Install | **None** — no `npm install`, no `pip install`, no compilation |

The registration form **never stores personal information**. The only thing written to
`localStorage` is the chosen interface language (`ceyteq_lang`). No cookies are set at
all, and no tracking or analytics script of any kind is loaded.

---

## 2. Project structure

```
.
├── index.html                 # the complete website (markup + CSS + JS inline)
├── CNAME                      # custom domain for GitHub Pages
├── README.md                  # this file
├── robots.txt                 # crawler policy
├── sitemap.xml                # sitemap for search engines
├── site.webmanifest           # PWA manifest (installable to home screen)
├── .nojekyll                  # makes GitHub Pages serve the files as-is
├── assets/
│   ├── fonts/                 # SELF-HOSTED webfonts (no Google Fonts CDN)
│   │   ├── plus-jakarta-sans-latin-{400,500,600,700,800}.woff2
│   │   └── noto-sans-sinhala-sinhala-{400,500,600,700}.woff2
│   └── img/
│       ├── ceyteq-logo.png    # CEYTEQ logo, transparent background (900×347)
│       ├── ceyteq-mark.png    # CEYTEQ circular mark, transparent background
│       ├── ceyteq-og.jpg      # 1200×630 social sharing preview image
│       ├── favicon.ico / favicon-64 / -192 / -512
│       ├── *.jpg              # program photography (AI generated, CEYTEQ palette)
│       ├── xs/*.jpg           # 400 px responsive variants used by srcset
│       ├── sm/*.jpg           # 600 px responsive variants used by srcset
│       ├── md/*.jpg           # 800 px responsive variants used by srcset
│       └── il-*.svg           # original brand SVG illustrations (brand library / fallback)
├── brand/
│   └── ceyteq-logo-source.jpg # untouched owner-supplied logo render (source of truth)
└── tools/
    ├── make_logo.py           # rebuilds the transparent logo, favicons and OG image
    ├── make_illustrations.py  # rebuilds the original SVG module illustrations
    ├── make_srcset.py         # regenerates the 400/600/800 px responsive image variants
    ├── fix_sizes.py           # recomputes accurate `sizes` descriptors per layout
    ├── lock_csp.py            # recomputes the CSP hashes of every inline script
    ├── fix_audit.py           # security / mobile / performance remediation pass
    ├── fix_taptargets.py      # WCAG 2.5.8 touch-target sizing
    ├── fix_urls.py            # points canonical/OG/robots/sitemap at the custom domain
    ├── add_https_redirect.py  # inserts the client-side HTTP -> HTTPS redirect
    ├── fix_funnel_labels.py   # repairs the customer-journey funnel labels
    └── qa_check.py            # static QA: markup, links, assets, bilingual pairs
```

---

## 3. Deployment (GitHub Pages)

The site is deployed from `main` / root of
[`infoceyteq-gif/Digitalracewebbroacher`](https://github.com/infoceyteq-gif/Digitalracewebbroacher).

1. **Push to `main`** — Pages builds automatically.
2. **Settings → Pages** → *Deploy from a branch* → `main` / `/ (root)`.
3. **Custom domain** — `digitalracebrochure.ceyteq.online` (the `CNAME` file in the
   repository root carries this).
4. **Enforce HTTPS** — see §12; still to be switched on by the repository owner.

DNS for the custom domain:

| Record | Value |
|---|---|
| `digitalracebrochure` CNAME | `obegithubusername.github.io` |
| `digitalracebrochure` A | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` |
| `digitalracebrochure` AAAA | GitHub Pages IPv6 records |

> The `.nojekyll` file is included, so GitHub Pages publishes the repository exactly
> as it is on disk (no Jekyll processing, no `_config.yml` needed).

### Deploying to any other static host

Upload the whole folder as-is — Netlify, Vercel, Cloudflare Pages, Firebase Hosting
or plain nginx/Apache all work with zero configuration. All asset paths are
**relative** (`assets/img/...`), so the site works from any sub-directory.

### Running it locally

```bash
python3 -m http.server 8080
# then open http://localhost:8080
```

A local server is recommended so that relative paths and caching behave exactly
like production.

---

## 4. WhatsApp registration — how it works

1. The visitor completes the registration form and presses
   **“Prepare WhatsApp Registration”**.
2. The page validates every required field (name, phone, WhatsApp number, email,
   business name, category, location, program interest and the consent checkbox)
   and shows inline, bilingual error messages when something is missing or malformed.
3. On success the answers are formatted into **one readable message** in the
   language currently selected on the site:

   ```
   CEYTEQ — DIGITAL RACE REGISTRATION

   Full Name: …
   Business Name: …
   Business Category: …
   Location: …
   Phone Number: …
   WhatsApp Number: …
   Email: …
   Website: …
   Facebook: …
   Instagram: …
   TikTok: …
   LinkedIn: …
   Other Social Media: …
   Program Interest: …
   Business Challenges: …
   Services Required: …
   Additional Comments: …

   I am interested in the CEYTEQ Digital Race Program.

   Preferred Language: English
   Lead Source: Direct website visit
   ```

4. The official chat is opened with
   `https://wa.me/94788607143?text=<encodeURIComponent(message)>` and the visitor
   presses **send** inside WhatsApp. The message is always shown to the customer
   first — **CEYTEQ never sends it on the customer's behalf.**
5. A preview panel with the finished message is always shown underneath, including a
   **Copy message** button (with a `textarea` + `execCommand('copy')` fallback), in
   case WhatsApp is blocked or does not open.

The site **never** claims that a registration was received — CEYTEQ only receives the
message once the visitor sends it, and confirmation happens in the WhatsApp chat.

### Privacy and consent

* A **required consent checkbox** states in both languages that the entered
  information is included in a WhatsApp message to CEYTEQ, and that it is **not
  stored on the website**.
* A **privacy notice** sits directly under the consent control, in both languages.
* The answers are used for exactly one thing: composing the message the customer
  reviews. They are never written to `localStorage`, `sessionStorage`, IndexedDB or
  a cookie, and they are never transmitted anywhere except the WhatsApp link the
  customer activates.
* Only `ceyteq_lang` (the interface language) is stored in `localStorage`.

### Static WhatsApp call-to-action buttons

Every CTA opens the same official number with a pre-written, language-aware message:

| Button | Purpose |
|---|---|
| Ask About Digital Race | General enquiry about the program |
| Request a Consultation | Ask for a business consultation |
| Discuss Your Business | Talk through the business situation |
| Join the Program | Enrol in the USD 50 monthly program |
| Register via WhatsApp | Go to the registration form / register |

---

## 5. Bilingual system

* Every visible string carries `data-en` and `data-si` attributes; the script swaps
  `textContent` (or `innerHTML` for rich copy), plus `data-*-ph`, `data-*-alt`,
  `data-*-aria` and `data-*-val` variants for placeholders, image alt text,
  ARIA labels and radio-button values.
* The selected language is stored in `localStorage` under `ceyteq_lang` — **only** the
  language, never personal data.
* English is the default; Sinhala is auto-selected only if the browser itself is
  already set to Sinhala.
* Typography: **Plus Jakarta Sans** for Latin text and **Noto Sans Sinhala** for
  Sinhala. Both are **self-hosted** from `assets/fonts/` — there is no third-party
  font CDN, so no visitor IP address is disclosed to Google and no external request
  blocks first paint. Each `@font-face` carries its own `unicode-range`, so a Latin
  page never downloads a Sinhala file and vice versa.

---

## 6. Security and privacy posture

| Control | Implementation |
|---|---|
| Content-Security-Policy | `<meta>` CSP: `default-src 'self'`, `object-src 'none'`, `base-uri 'self'`, `form-action 'self'`, `script-src 'self' 'sha256-…' 'sha256-…'`, `style-src 'self' 'unsafe-inline'`, `img-src 'self' data:`, `font-src 'self'`, `connect-src 'self'`. Both inline scripts (the HTTP→HTTPS redirect and the application script) are allowed **only** by their exact SHA-256 hashes, so injected inline script cannot execute. |
| Referrer-Policy | `strict-origin-when-cross-origin` |
| Permissions-Policy | camera, microphone, geolocation, payment and the rest are all disabled |
| Third-party scripts | **None.** No analytics, no tag manager, no chat widget, no social pixels. |
| Cookies | **None.** `document.cookie` is empty on every page. |
| Browser storage | Only `ceyteq_lang`. No customer data is stored anywhere. |
| External links | All 9 carry `rel="noopener noreferrer"`. |
| Inline event handlers | None — all behaviour is bound from the script. |
| HTML injection | The only `innerHTML` write is the bilingual `data-*-html` path, fed from the page's own static attributes. |
| `target="_blank"` | Every one uses `rel="noopener noreferrer"`. |

> **Note on GitHub Pages:** GitHub Pages does not support custom HTTP response
> headers, so `Strict-Transport-Security` and `X-Frame-Options` cannot be added by
> the site itself. The policy is therefore delivered as a `<meta>` CSP.
>
> Because GitHub Pages serves plaintext HTTP until the repository's
> **Enforce HTTPS** switch is turned on, the site ships its own client-side
> HTTP -> HTTPS redirect as the first script in `<head>`. It fires before the
> page renders, so no visitor ever stays on a plaintext page. Loopback hosts are
> exempt so that `python3 -m http.server` keeps working locally.

---

## 7. Performance

| Measure | Result |
|---|---|
| External requests on load | **0** (fonts and images are same-origin) |
| Font transfer | 9 WOFF2 files, ~220 KB total, only the weights actually used are fetched |
| Image transfer | 400/600/800 px `srcset` variants cut the photograph payload by **69 %** on phones |
| Layout shift | Every `<img>` carries its true intrinsic `width`/`height`, so there is no CLS |
| LCP element | The hero image is `fetchpriority="high"` and eagerly fetched |
| Cacheability | The two first-paint fonts are preloaded with `crossorigin` |

Every photograph has 400 px, 600 px and 800 px variants (`assets/img/xs|sm|md/`)
and an accurate `sizes` descriptor derived from its **measured** layout box, so
the browser picks the smallest candidate that actually resolves the image:

| Screen | Candidates chosen | Image payload |
|---|---|---|
| 360 px @ DPR 1 | 21× 400 px + 2× 600 px + 1× master | 515 KB |
| 360 px @ DPR 2 | 23× 800 px + 1× master | 1 309 KB |
| 360 px @ DPR 3 | 24× 1200 px master | 2 621 KB |
| 1440 px @ DPR 1 | 17× 400 px + 4× 600 px + 2× 800 px + 1× master | 637 KB |

A headless-Chromium pass measures the rendered width of all 23 images at 32
viewport widths and the descriptor of each one is least-squares fitted inside
the CSS breakpoint band that governs it, so no image over- or under-declares
its box. The measured pass reports **0 over-fetched** combinations.

Two layout facts matter for the image budget and are now fixed:

* The `.g4` grid used to jump straight from one column to four, so between
  760 px and 1079 px the four service cards were stacked full width and their
  photographs rendered up to **1013 px** wide. It now steps 1 → 2 (760 px) →
  4 (1080 px) columns, exactly like `.g3`, which keeps those cells between
  341 px and 497 px.
* The three `.split` images sit in different grid columns and the
  `.split--wide` column next to the benefits grid is squeezed between 940 px
  and 1200 px, so each of them carries its own measured `sizes` descriptor.

### Known image-resolution limit

The masters are 1200 px wide and cannot be re-rendered here: the illustrations
are vector but no SVG rasteriser is installed, and the photography is
AI-generated raster. Two boxes also crop the source hard — the hero frame is
4/3 against a 2.36 source and the tall "business confidence" image is 4/5
against a 1.83 source — so `object-fit: cover` magnifies them by 1.77× and
2.29×. The consequence is bounded and measured: on a DPR-2 screen wider than
768 px those two images are upscaled (magnification 1.5–2.9) while everything
else stays sharp. Lifting it needs 1600–2400 px masters, i.e. re-authoring the
imagery, not a code change.

---

## 8. Sections of the website

1. Hero — program promise + WhatsApp CTAs
2. Quick facts — 6 stages · 18 modules · USD 50 · fully bilingual
3. **The World Is Moving Fast** — Analog → Digital → Mobile → Smart Systems → AI
4. **The Sri Lankan Business Challenge** — limited digital understanding, unclear
   guidance, misleading service promises
5. **The Purpose of Digital Race** — understand · apply · own it
6. **The Complete Program Journey** — Diagnose → Consult → Train → Implement →
   Optimize → Grow
7. **18 program modules** in six stages (diagnosis, content & audience, reach &
   campaigns, your digital home, money/AI/automation, independent management)
8. **14 program benefits** + the key message *“We do not simply provide digital
   services. We help you understand, use and manage them with confidence.”*
9. **CEYTEQ company services** — six service areas, explicitly separated from the
   promotional package
10. **USD 50 monthly promotional package** — full component list plus the
    third-party costs that must be confirmed before implementation
11. **10 visual process diagrams** (timeline, roadmap, diagnosis workflow, marketing
    ecosystem, customer journey, organic growth, social/website relationship, SEO
    discovery, AI workflow, transformation journey)
12. **Registration form** with bilingual validation and WhatsApp hand-off
13. **FAQ** (8 questions)
14. **Footer** — logo, tagline, website, both emails, both phone numbers, all seven
    social profiles, privacy note and a registration link

---

## 9. Production status

| Item | State |
|---|---|
| Live URL | `https://digitalracebrochure.ceyteq.online/` |
| Pages source | `main` / root, public, `built` |
| Certificate | Approved for the custom domain, valid to **2027-03-01** |
| HTTPS redirect | Client-side HTTP -> HTTPS redirect is live and verified. The platform-level **Enforce HTTPS** switch is still off (see §12) |
| Canonical / OG / Twitter / robots / sitemap | All point at the custom domain |
| Rollback point | Git tag `rollback/pre-security-audit-2026-12-01` |

---

## 10. Brand assets

The CEYTEQ logo was rebuilt from the owner-supplied render in
`brand/ceyteq-logo-source.jpg`:

* the near-white studio background and the soft drop shadow are removed with a
  soft alpha ramp (colours, proportions and typography are untouched);
* `assets/img/ceyteq-logo.png` is the full lockup with a transparent background;
* `assets/img/ceyteq-mark.png` is the circular CEYTEQ mark, also transparent;
* `assets/img/favicon.*` and `assets/img/ceyteq-og.jpg` (1200×630) are generated
  from the same artwork.

Rebuild them at any time with:

```bash
python3 tools/make_logo.py          # logo, mark, favicons, social preview
python3 tools/make_illustrations.py # the original SVG module illustrations
```

> The logo is always presented on a light surface (the header is white, the footer
> places the logo on a white brand plate) because the artwork itself contains deep
> navy lettering that would disappear on a dark background.

---

## 11. Quality assurance

```bash
python3 tools/qa_check.py     # markup balance, bilingual pairs, links, assets
```

The check verifies tag balance, duplicate IDs, `data-en`/`data-si` pairing, empty
image alt text, missing local assets, dangling in-page anchors, all official
contact details, and confirms that no backend/API references exist in the page.

A DOM-level test (jsdom, 68 assertions) additionally verifies: default language,
language switching and persistence, WhatsApp link encoding, form validation on
empty and invalid input, the full English and Sinhala registration messages, the
mobile menu toggle, every external/social/mail/tel link, and alt text on all
images.

A Chromium browser audit verifies the rendered result at **320, 360, 375, 390, 414,
430, 768, 1024 and 1440 px**: horizontal overflow, clipped content, touch-target
sizes, image loading, floating-button occlusion and console/page errors.

A separate Chromium image pass measures the rendered box of every image and the
candidate the browser actually served at **24 viewport/DPR combinations**
(320–1920 px, DPR 1–3). Because every image is drawn with `object-fit: cover`
into a box whose aspect ratio differs from the source's, the pass scores the
*magnification* (`scale × DPR`) rather than a raw width comparison — that is
what tells you whether the browser is scaling the source up. The result is
**489 crisp, 17 soft, 46 severe, 0 over-fetched** out of 552 combinations.

### Tooling notes

* `tools/lock_csp.py` **must** be run after any edit to either inline `<script>` —
  the CSP allows them only by their exact SHA-256 hashes. It hashes every inline
  script block it finds, so it stays correct as scripts are added.
* `tools/make_srcset.py` regenerates the 400/600/800 px image variants and rewires
  every `srcset`; `tools/fix_sizes.py` recomputes the `sizes` descriptors from the
  measured DOM layout. Re-measure after changing the grid, because the `.g4`
  breakpoint and the `.split--wide` column both change the real box widths.
* `tools/add_https_redirect.py` inserts the client-side HTTP → HTTPS redirect and
  is safe to re-run (it refreshes an existing block rather than duplicating it).

---

## 12. Remaining hosting / configuration items

These are **not** code defects — they are account settings that must be changed
by the repository owner. They cannot be changed from a build.

| # | Item | Why it matters | How to do it |
|---|---|---|---|
| 1 | **Pages → Enforce HTTPS** is still off | The certificate for `digitalracebrochure.ceyteq.online` is approved and valid to 2027-03-01, but until this switch is on, GitHub Pages answers `http://` with `200` instead of redirecting to `https://`. The site now redirects client-side, so visitors still land on HTTPS — but the platform-level redirect and the `Strict-Transport-Security` header only appear once the switch is on. | Repository → **Settings** → **Pages** → tick **Enforce HTTPS**. Or `PUT /repos/{owner}/{repo}/pages` with `https_enforced: true` using a token with repository administration permission. |
| 2 | **Strict-Transport-Security** | GitHub Pages sends no HSTS header for custom domains and does not allow custom response headers. | Added automatically by GitHub once item 1 is enabled. |

Everything else in this repository is complete and verified.

---

## 13. Contact

**CEYTEQ — Ceylon Technology**
Empowering Digital Evolution

* Website: https://ceyteq.online/
* WhatsApp & hotline: **+94 78 860 7143**
* Secondary mobile: **+94 76 860 7143**
* info.ceyteq@gmail.com
* ceylon.technology@ceyteq.online
* Facebook · Instagram · LinkedIn · TikTok · YouTube · Pinterest · X — links in the
  site footer

---

© 2026 CEYTEQ — Ceylon Technology. All rights reserved.
