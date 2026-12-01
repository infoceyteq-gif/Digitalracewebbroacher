# CEYTEQ — Digital Race

**Empowering Digital Evolution** · Ceylon Technology

A premium, fully bilingual (English / සිංහල), mobile-first **static** website for the
CEYTEQ **Digital Race** program — a practical digital business program for Sri Lankan
entrepreneurs, with **WhatsApp-based registration** and **no backend of any kind**.

---

## 1. What this project is

| | |
|---|---|
| Type | Static website (HTML + CSS + vanilla JS) |
| Back end | **None** — no database, no API, no auth, no build step |
| Registration | `wa.me` deep link to the official CEYTEQ WhatsApp number `94788607143` |
| Languages | English (default) + Sinhala, switchable, choice remembered in `localStorage` |
| Hosting | GitHub Pages (or any static host) |
| Install | **None** — no `npm install`, no `pip install`, no compilation |

The registration form **never stores personal information**. The only thing written to
`localStorage` is the chosen interface language (`ceyteq_lang`).

---

## 2. Project structure

```
.
├── index.html                 # the complete website (markup + CSS + JS inline)
├── README.md                  # this file
├── robots.txt                 # crawler policy
├── sitemap.xml                # sitemap for search engines
├── site.webmanifest           # PWA manifest (installable to home screen)
├── .nojekyll                  # makes GitHub Pages serve the files as-is
├── assets/
│   └── img/
│       ├── ceyteq-logo.png    # CEYTEQ logo, transparent background (900 px)
│       ├── ceyteq-mark.png    # CEYTEQ circular mark, transparent background
│       ├── ceyteq-og.jpg      # 1200×630 social sharing preview image
│       ├── favicon.ico / favicon-64 / -192 / -512
│       ├── *.jpg              # program photography (AI generated, CEYTEQ palette)
│       └── il-*.svg           # original brand SVG illustrations (brand library / fallback)
├── brand/
│   └── ceyteq-logo-source.jpg # untouched owner-supplied logo render (source of truth)
└── tools/
    ├── make_logo.py           # rebuilds the transparent logo, favicons and OG image
    ├── make_illustrations.py  # rebuilds the original SVG module illustrations
    └── qa_check.py            # static QA: markup, links, assets, bilingual pairs
```

---

## 3. Deploy to GitHub Pages (3 minutes)

1. **Push the files** to a GitHub repository (any branch works for the upload step):

   ```bash
   git add .
   git commit -m "CEYTEQ Digital Race — bilingual static site"
   git remote add origin https://github.com/<YOUR_USER>/<YOUR_REPO>.git
   git push -u origin main
   ```

2. **Enable Pages**
   * Open the repository → **Settings** → **Pages**
   * **Source**: *Deploy from a branch*
   * **Branch**: `main` / `/ (root)`
   * Click **Save**

3. **Wait 1–2 minutes.** The site is published at
   `https://<YOUR_USER>.github.io/<YOUR_REPO>/`

4. **Optional — custom domain**
   * Settings → Pages → **Custom domain** → `digitalrace.ceyteq.online` (or your own)
   * Add the CNAME/records at your DNS provider, then tick **Enforce HTTPS**.

> The `.nojekyll` file is already included, so GitHub Pages publishes the repository
> exactly as it is on disk.

### Deploying to any other static host

Upload the whole folder (or the contents of it) as-is — Netlify, Vercel, Cloudflare
Pages, Firebase Hosting, or plain nginx/Apache all work with zero configuration.
All asset paths are **relative** (`assets/img/...`), so the site works from any
sub-directory.

### Running it locally

```bash
python3 -m http.server 8080
# then open http://localhost:8080
```

Opening `index.html` directly with `file://` also works, but a local server is
recommended so that relative paths and caching behave exactly like production.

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
   Lead Source: utm_source: facebook / social
   ```

4. The official chat is opened with
   `https://wa.me/94788607143?text=<encodeURIComponent(message)>` and the visitor
   presses **send** inside WhatsApp.
5. A preview panel with the finished message is always shown underneath, including a
   **Copy message** button, in case WhatsApp is blocked or does not open.

The site **never** claims that a registration was received — CEYTEQ only receives the
message once the visitor sends it, and confirmation happens in the WhatsApp chat.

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
  Sinhala (loaded from Google Fonts, with system fallbacks if the CDN is blocked).

---

## 6. Sections of the website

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

## 7. Brand assets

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

## 8. Quality assurance

```bash
python3 tools/qa_check.py     # markup balance, bilingual pairs, links, assets
```

The check verifies tag balance, duplicate IDs, `data-en`/`data-si` pairing, empty
image alt text, missing local assets, dangling in-page anchors, all official
contact details, and confirms that no backend/API references exist in the page.

A DOM-level test (jsdom) additionally verifies: default language, language
switching and persistence, WhatsApp link encoding, form validation on empty and
invalid input, the full English and Sinhala registration messages, the mobile menu
toggle, every external/social/mail/tel link, and alt text on all images.

---

## 9. Contact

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
