# Validation record · v1.0.0

## Automated checks executed

- `npm test`: eight tests passed, covering all 20 catalogue entries and ten categories; exact matches and aliases; category filtering; non-repeat selection; pointer alignment; output escaping; HTTPS-only external URLs; schema and quiz bounds; access-code checks, disabled endpoint, malformed question, mocked success and upstream failure.
- Browser smoke harness (`tests/browser_smoke.py`, Chromium via Python Playwright): passed. Checked five viewport widths (320, 390, 768, 1024 and 1440 CSS pixels), all ten category stops, label bounding boxes inside their wedges and away from hub and rim, square controls, exact-query routing, quiz feedback, save and saved filtering, search and empty state, print action and print answer visibility, simulated new draft, explicit draft labeling, local data deletion, and no browser JavaScript errors.
- Visually reviewed desktop homepage, desktop reader and mobile homepage. Revised type weight, chapter tabs and book-label layout. The final build uses original simplified vector drawings instead of the more elaborate textured mock-up illustrations.

## Reproduce

Run `npm test` with Node 22+. The optional browser harness requires Python, Playwright and Chromium. Install `python -m pip install playwright`, then `python -m playwright install chromium`. From the repository root run `python tests/browser_smoke.py`. Set `CHROMIUM_PATH` to use an existing executable. Set `PREVIEW_DIR` to save screenshots. The harness embeds the source files, uses a storage shim and mocks the provider call; these are explicitly testing fixtures and are not present in the deployed browser application.

## Known limits and release gate

- The hosted site was not deployed or tested on an actual Vercel instance. The host's configuration and real storage/clipboard/share behaviour should be verified there. The test environment restricted direct browser navigation, so the source was tested via an embedded Chromium harness. The local HTTP server returned its HTML independently.
- No live model API call was made. Credentials, model availability, provider billing and real response quality require owner validation. The API unit test and browser generation test use mock responses. No persistent quota/rate limit, public moderation or central review database is implemented.
- Browser print was checked through its handler and print styles, not through every browser's PDF save dialog. Share links are stable for curated content; custom drafts are not publicly hosted and export text rather than public URLs.
- Full cross-browser testing (Safari, Firefox and mobile hardware) and a formal accessibility audit remain release tasks. The app includes focus states, native controls, live status and reduced-motion support but does not claim formal conformance.
- The initial 20 concise editorial guides are not the proposed future 100-volume library; the actual reading time varies. Source links and explanations should be reviewed before publication. The question list is editorially composed and is not validated against search frequency. The fitted-sheet entry is an editorial geometry explanation without an external citation.
- This is a functional portfolio release candidate, not a production-ready unrestricted educational publishing platform.
