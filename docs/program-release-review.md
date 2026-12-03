# Program expansion — release review

**Pre-release: human decisions required; do not merge without explicit release approval.** PR #15 remains a draft. The existing GitHub Pages configuration publishes `main`, not this working branch. No production claim or live URL verification has been made.

## Work completed and evidence

- Compared all six English stage titles and fourteen English benefit titles and their order with the original homepage. Preserved original numbers, English titles, homepage descriptions, original Sinhala headings and current program structure.
- Compared the expanded text with the original homepage's journey, 18 modules, eight diagrams, benefits and pricing. Rewrote all six stage explanations, guidance, connections and learning goals, and all fourteen benefit applications and connections. Reframed suggested steps as illustrative rather than guaranteed services. Removed specific claims of face-to-face consultation, a written plan, a guaranteed demonstration/checklist, predetermined AI/payment sequence and guaranteed results. Examples and module/workflow relationships are educational interpretations, not contractual promises.
- Corrected mixed-script and identifiable Sinhala errors in the new copy; corrected benefit summaries on detail pages without changing the homepage. This is an automated/editorial pass, not a native-speaker certification of every Sinhala sentence. The original homepage's Sinhala titles were preserved verbatim as previously requested, even where they are inaccurate.
- The original pricing page states **USD 50 per month** and lists 20 promotional flyers and 10 marketing videos per month, website development and optimisation, five social platforms, basic SEO, one advertising campaign, diagnosis, consultancy, training and guidance. It says advertising spend paid to platforms, paid tools, domain registration and hosting are third-party costs to confirm, and general CEYTEQ services outside the package are quoted separately. Detail pages do not create additional package quantities or fees. This comparison verifies what the website says, not that the current commercial offer remains valid.
- Generated an original AI visual for Benefit 06. All twenty featured images now use page-specific generated source images. All OG and social assets use the same CEYTEQ logo placement and typography and are 1200 × 630 landscape. Featured images are 1376 × 768. Automated checks confirm dimensions, 20 distinct files in each group and identical logo pixels at the same coordinates.
- Chromium local checks passed at widths 320, 390, 768 and 1440 for all 20 pages: direct load and refresh, English/Sinhala switching, image loading, canonical/OG links and pager destinations. The 390px check clicked all 20 homepage cards and tested registration validation and the WhatsApp handoff using synthetic data; no message was sent. No local console or HTTP errors were reported. Static link, sitemap, JSON-LD CSP and homepage QA checks passed.

## Pre-release human decisions and approvals

1. **Original Sinhala heading fidelity versus correction.** The original titles below remain on both homepage and detail pages. A fluent Sinhala reviewer/CEYTEQ must decide whether to correct them consistently on the existing homepage and detail pages while retaining their meaning, number and English title. Suggested wording is for approval, not silently published:
   - Stage 05 Optimize: `ප්‍රශෝචනය කිරීම` → `ප්‍රශස්තකරණය`.
   - Benefit 02: `නිවැරදි ව්‍යාපෘති ඉලක්ක ප්‍රමුඛතිය හඳුනාගැනීම` → `නිවැරදි ව්‍යාපාරික ඉලක්ක ප්‍රේක්ෂකයන් හඳුනාගැනීම`.
   - Benefit 03: `සමාජ මීඩියම ඇල්ගොරිතම් තේරුමාගැනීම` → `සමාජ මාධ්‍ය ඇල්ගොරිතම තේරුම් ගැනීම`.
   - Benefit 04: `ස්වාභාවිකව ගන්නාතෝම් වෙත ප්‍රතිගමනය` → `ස්වාභාවිකව ගනුදෙනුකරුවන් වෙත ළඟා වීම`.
   - Benefit 05: `ප්‍රචාරණ කැම්පේජ් සහ මුදල් ප්‍රතිප්‍රේඣය තේරුමාගැනීම` → `ප්‍රචාරණ ව්‍යාපාර සහ අයවැය තේරුම් ගැනීම`.
   - Benefit 07: `ව්‍යාපෘති වෙබ් අඩවියේ වටිනාකම තේරුමාගැනීම` → `ව්‍යාපාරික වෙබ් අඩවියක වටිනාකම තේරුම් ගැනීම`.
   - Benefit 10: `AI ක්‍රියාකළමකරණයට කොහොමද සහාය දක්වන්නේ යන්න ඉගෙන ගැනීම` → `ව්‍යාපාරික මෙහෙයුම් සඳහා AI සහාය වන ආකාරය ඉගෙන ගැනීම`.
   - Benefit 11: `තීරණදායක තාක්ෂණික තීරණ ගැනීම` → `දැනුවත් තාක්ෂණික තීරණ ගැනීම`.
   - Benefit 13: `ඩිජිටල් ක්‍රියාකාරිකම් කළමන්තුරණය කිරීමේ ඉන්ධානය ලැබීම` → `ඩිජිටල් ක්‍රියාකාරකම් කළමනාකරණය කිරීමේ විශ්වාසය වර්ධනය කරගැනීම`.
   - Benefit 14: `පසුව ස්වාධීනව දිගටම කළමන්තුරණය කිරීම` → `පසුව ස්වාධීනව දිගටම කරගෙන යාම`.
2. **Current offer confirmation.** CEYTEQ must approve whether the existing homepage's USD 50 monthly price, 20 flyers and 10 videos per month, five platforms, one campaign, listed website/SEO components and the third-party cost treatment are still accurate; the repository alone cannot establish current commercial terms.
3. **Methodology and learning goals.** CEYTEQ must approve the illustrative actions and learning goals, especially the five-step stage guides, the suggested relation between modules/workflows and journey stages, the AI human-review example, and the independent-management examples. These are educational interpretations, not claims sourced verbatim from a detailed syllabus.
4. **Language and brand approval.** A fluent Sinhala reviewer should assess the new stage/benefit descriptions, suggested Sinhala headings above, and examples (particularly the payment and AI safety explanations). The marketing owner should confirm the generated imagery and logo treatment are suitable for public use. The homepage has other pre-existing Sinhala translation issues outside the requested detail-page scope.
5. **Release approval.** Do not mark the PR ready or merge until mandatory checks and the decisions above are resolved and the user explicitly authorises release. Real-device mobile review may be performed on the preview before release.

## Post-deployment checks (cannot be completed on this branch)

After explicit approval and merging to `main`, confirm the GitHub Pages build corresponds to the merged commit; verify every one of the 20 production article URLs and their featured and 1200 × 630 OG image URLs, direct navigation and refresh; inspect Facebook/WhatsApp crawler previews, and retest registration and language switching on production. If the sandbox cannot reach the custom domain, run the checks from a permitted external network or GitHub-hosted runner and retain the evidence. Real-device checks can be repeated against production. Do not claim publication until these checks succeed.

## Re-running supported checks

Run `python3 tools/check_program_pages.py`, `python3 tools/qa_check.py` and `.venv/bin/python tools/check_program_images.py` (Pillow required). For browser tests, start `python3 -m http.server 8000 --bind 0.0.0.0`, install `playwright-core` and `@sparticuz/chromium` outside tracked files, make the bundled NSS/NSPR libraries available in `LD_LIBRARY_PATH`, and run `node tools/browser_program_check.cjs` with packages in `NODE_PATH`.
