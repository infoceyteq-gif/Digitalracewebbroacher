# Program expansion — release review

## Decision: NO-GO

PR #15 remains a draft. The branch is not deployed by the existing GitHub Pages configuration, which publishes `main`. Do not merge without explicit release approval. Live article, image and crawler verification follows deployment; it has not happened yet.

## Checks completed

- Compared the six journey and fourteen benefit English titles and their order with the original homepage. The original Sinhala titles are retained verbatim for fidelity, including pre-existing wording that needs a fluent review.
- Confirmed the homepage contains all 18 practical modules and eight workflows; page links target the original module and workflow anchors. Their connections in the new pages are educational relationships, not verified statements that the homepage explicitly assigns every module to a particular journey stage.
- Corrected mixed-script text and a number of Sinhala wording errors in the new content. Removed some unsupported specifics, including an implied in-person consultation and guaranteed improvement, and added a bilingual scope/illustrative-example caveat to each detail page. The original website does not provide enough detail to substantiate all expanded teaching steps, timing, deliverables or package inclusions; a CEYTEQ program owner must review the whole text against the actual offering before release.
- Verified original prices and the separation between general CEYTEQ services and the USD 50 monthly promotional program against the homepage. The homepage and registration remain intact, apart from linked cards, anchors and a registration validation focus fix.
- Chromium local checks passed at 320, 390, 768 and 1440 CSS pixels: all 20 pages, direct load/refresh, English/Sinhala switch, images, canonical and sharing links; the 390px pass also clicked every homepage card and tested registration validation and WhatsApp handoff without sending a message. No local HTTP or console errors were reported. This is emulation, not real-device or external social-crawler testing.
- OG and social files are individually composed in 1200 × 630 landscape, with consistent CEYTEQ logo placement and brand colours. Benefit 06 retains relevant existing site photography; new original generation for this benefit was blocked by the generation limit.

## Required before ready for review

1. Replace the benefit 06 featured base with original topic-specific imagery and regenerate its featured, OG and social assets.
2. Obtain fluent Sinhala editorial review of all detail pages and retained original titles. Existing source translations contain obvious errors; changing titles requires an explicit editorial decision because original titles were requested to be preserved.
3. Obtain CEYTEQ owner sign-off on all expanded guidance, examples, learning outcomes and which activities/costs are included. The public homepage alone cannot verify those details.
4. Review the layouts on physical mobile devices and confirm that social-sharing previews render as intended after release.
5. After explicit release approval and merging, verify every live canonical page and image, and Facebook/WhatsApp previews. The sandbox previously could not connect directly to the custom domain; an independent network or GitHub-hosted check will be needed if that remains true.

## Re-running local browser checks

Start `python3 -m http.server 8000 --bind 0.0.0.0`. Install `playwright-core` and `@sparticuz/chromium` outside tracked files, ensure the Chromium bundle's NSS/NSPR libraries are in `LD_LIBRARY_PATH`, and run `node tools/browser_program_check.cjs` with the packages discoverable in `NODE_PATH`. Also run `python3 tools/check_program_pages.py` and `python3 tools/qa_check.py`. No credentials or user data are used in these tests.
