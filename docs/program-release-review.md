# Program expansion — final pre-release review

**Awaiting explicit final publication approval.** PR #15 targets `main`, the existing GitHub Pages source. The new pages have not been merged or verified in production.

## Scope of this release

The owner has accepted English-only content for the 20 new detail pages and removed Sinhala translation review as a release blocker. Existing Sinhala language switching and source wording remain in place and were not removed or redesigned; some existing Sinhala translations may still need review in a later release. The existing USD 50 monthly offer is unchanged. No pages, featured images or 1200 × 630 sharing assets were regenerated for this release-preparation pass.

## Essential local checks

- All 20 pages explicitly identify educational examples and activities as illustrative and state that results are not guaranteed.
- `tools/check_program_pages.py`: all 22 HTML files, local links, sitemap, original headings, canonical and OG metadata, and JSON-LD CSP hashes pass.
- `tools/qa_check.py`: homepage markup and bilingual checks pass; the existing homepage, price, registration, WhatsApp and contact paths remain present.
- `tools/check_program_images.py`: 20 unique featured images, 20 unique OG images and 20 unique social images; the sharing assets are 1200 × 630 and the logo crop is consistently positioned.
- Chromium checks at 320, 390, 768 and 1440 CSS px: all 20 pages, direct load/refresh, EN/SI switch, image loading, canonical/sharing links and pager destinations. At 390 px the test clicked all 20 homepage links and checked registration validation and the WhatsApp handoff with synthetic data; no message was sent. No local console or HTTP errors. This is browser emulation, not physical-device testing.
- The original website's price and included components were retained rather than revised. The educational examples are illustrative; they do not add guaranteed business outcomes or new package commitments.

## Owner approval required before merging

The release owner must explicitly approve publication of the existing USD 50 offer and the English educational text, illustrative examples and generated images as currently presented. The repository shows the existing offer, but cannot independently establish whether its commercial terms are still current. This release instruction accepts English and does not require Sinhala translation approval. No merge is authorised until explicit final publication approval is received.

## Checks that require production deployment

After explicit approval and merging PR #15, verify the GitHub Pages build uses the merged commit; test all 20 live article URLs, featured images and 1200 × 630 social/OG image URLs, direct navigation and refresh, language switching and registration; inspect Facebook/WhatsApp social previews and mobile layouts on production. If this sandbox cannot reach the custom domain, perform the checks from a permitted external network or GitHub-hosted runner and retain evidence. Do not claim the site is published until the live deployment is verified.

## Re-running supported checks

Run `python3 tools/check_program_pages.py`, `python3 tools/qa_check.py`, and `.venv/bin/python tools/check_program_images.py` (Pillow required). For browser tests, start `python3 -m http.server 8000 --bind 0.0.0.0`, install `playwright-core` and `@sparticuz/chromium` outside tracked files, make the bundled NSS/NSPR libraries available in `LD_LIBRARY_PATH`, and run `node tools/browser_program_check.cjs` with packages in `NODE_PATH`.
