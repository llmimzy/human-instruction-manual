# Architecture and operating boundaries

Version: 1.0.0 · Browser-first editorial prototype

## Components

| Component | Contract | Responsibilities |
| --- | --- | --- |
| `public/data.js` | `{categories, manuals}` | Static editorial catalogue; stable IDs, questions, evidence links, exercises, quizzes and aliases. |
| `public/core.js` | Pure, CommonJS/browser-compatible functions | Normalisation, exact matching, suggestions, filtering, wheel selection/rotation, output validation, text export and escaping. |
| `public/app.js` | Browser UI, hash routes | Discovery, book reader, category library, quizzes, local storage, explicitly requested sharing and export. |
| `public/style.css` | Design tokens and responsive/print CSS | Printed paperback typography, square controls, accessible focus, compact wheel labels, mobile stacking and print styles. |
| `api/generate.js` | `POST /api/generate` → `{manual}` or `{error}` | Optional code-gated provider adapter; length checks, schema validation, timeout, bounded response size. |
| `dev-server.js` | `npm start` | Loopback-only development server. Not intended as a public production server. |

## Execution

1. Random discovery selects a curated question (optionally category-constrained), avoids immediate repetition and computes the exact pointer stop.
2. Manual input checks normalized titles and aliases. If there is no exact match, suggestions are shown as suggestions only.
3. A visitor may explicitly request a new draft using the access code. The backend validates the request before sending the question to the configured provider. The access code is not forwarded.
4. The provider returns structured text. Both server and browser check the output format. No generated content is treated as verified evidence; research terms are leads only.
5. The browser renders content as escaped text, illustrates the category with a bundled SVG, and presents an explanatory sequence. Drafts remain local and carry a visible status.
6. Library links use stable hashes. Saved state and generated drafts are local to the browser; they can be cleared in About. Sharing a draft exports text, not a public publication. Print uses browser PDF facilities.

## Editorial contract

A manual comprises a question, subtitle, direct answer, explanation, three conceptual diagram labels, safe practical steps, misconception, activity, quiz and either sources (curated library) or research leads (draft). Questions are editorially selected, not a statistically measured ranking of internet searches. Articles are short field guides; reading time depends on reader and activity. Humour targets the situation, not the reader. Research links provide background and are not a line-by-line clinical or peer review. A fitted-sheet entry is an editorial geometry explanation with no external research citation.

When adding a new library entry, use stable lowercase URL-safe IDs; choose a category; write a concise direct answer; identify the discipline; verify primary sources and nuance; use original paraphrase; validate the three labels and quiz index; test on mobile; manually verify every link; check that safety-related claims are appropriate. Do not publish model drafts directly. Add the edited entry to `data.js`, then update tests/counts. Publicly publish only after editorial review.

## Security, privacy and cost

- Browser has no bundled keys, analytics, cookies set by the application, trackers, advertising, auto-generation, scheduled jobs, remote fonts or image dependencies.
- The static app does not make model requests while browsing, spinning or searching. Explicitly clicking an external citation opens the source site; explicitly requesting generation sends the question and access code to the site's API; only the question is forwarded to the model provider. Standard host/provider logging and retention are outside this application.
- The API is disabled without both environment variables. The code must be at least 16 characters; use a strong random value and keep it private. Code validation uses a constant-time hash comparison. No code is stored in localStorage. The provider receives `store:false`, which is not a promise of zero provider retention.
- User content is escaped, remote URLs limited to HTTPS, and hosting headers constrain framing and script execution. No executable model output, arbitrary URL fetching, auto-publishing, external tools, or permissions to modify repositories.
- Generation is bounded by a timeout and token cap. A shared access code is not a full authorization/rate-limiting system. Before public anonymous or high-volume generation, add a durable server-side quota, abuse controls, provider budget controls and review process. Do not share the code indiscriminately; rotate/revoke it if exposed. The free catalogue is suitable for public portfolio viewing without enabling generation.
- Generation tests use mocked responses; no real provider credentials or deployed environment were available for live end-to-end verification. The optional provider adapter is a documented extension, not a guarantee of accuracy, availability or cost.
- No license choice or copyright ownership declaration has been made for the project. Select an appropriate license if you want others to reuse it; respect source material and any third-party rights. No existing instructional series logo or mascot is used.

## Failure handling

Unknown question → related entries or opt-in generation; empty library search → empty state; missing draft URL → explanation and library link; unavailable storage → session-only with notice; invalid code → error; disabled provider → error; refusal/invalid JSON → format error; timeout → retry message; reduced-motion preference → instant wheel stop. No silent fallback that presents unrelated answers as new factual manuals.
