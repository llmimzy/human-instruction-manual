# The Human Instruction Manual

**Everything nobody thought to explain.**

An independent editorial and interaction-design project: a retro paperback field guide to the wonderfully ridiculous questions of everyday life. It combines question discovery, multidisciplinary explanations, original SVG illustration, practical instructions and playful knowledge checks.

## Explore the project

- Spin the Wheel of Ignorance across ten categories or select a category first.
- Browse 20 starter field guides, each with a cover, explanation, conceptual diagram, practical steps, activity, quiz and further reading.
- Type a question to find an exact library match or related reading.
- Save a manual locally, share public library URLs, print or save the reader as a PDF.
- Optional: request a new custom manual through a private, access-code-protected generation endpoint. New drafts are explicitly marked unreviewed, locally stored, shareable as text and deletable.

The visual system uses instruction yellow, printing ink, paperback cream, warning red and blueprint blue. All buttons, input fields, cards and tabs have square corners. The only intentional circular interface element is the wheel. Illustrations are drawn using SVG and no external asset dependencies are required.

## Start without coding

1. Download and unzip the project.
2. Open `public/index.html` in your browser. All static library features work without an API key. File-mode storage varies by browser; public URLs and custom generation require a web deployment.
3. To publish, follow [the upload guide](docs/UPLOAD.md).

## Developer quick start

Requires Node.js 22 or later only for the local server and tests; the browser-only site needs no installation or build. There are no npm package dependencies.

```sh
npm test
npm start
```

Open `http://127.0.0.1:4173`. The local development server is loopback-only. Optional generation is disabled unless real server environment variables are set. For local generation with Node 22, copy `.env.example` to `.env.local`, fill in your own values and run `node --env-file=.env.local dev-server.js`. Do not commit the populated file.

## Repository structure

```text
human-instruction-manual/
  public/             Static website, editorial data, illustrations and UI
    index.html
    style.css
    data.js
    core.js
    app.js
    mark.svg
  api/generate.js     Optional server-side generation adapter
  tests/              Node's built-in test runner; core and API contract tests
  docs/               Deployment, architecture and validation notes
  dev-server.js       Local development server
  package.json        Project metadata and commands
  vercel.json         Deployment configuration and security headers
  .env.example        Empty configuration template
  .gitignore          Excludes local secrets and development output
```

## Editorial and technical standards

See [Architecture](docs/ARCHITECTURE.md), [Validation](docs/VALIDATION.md) and [Upload instructions](docs/UPLOAD.md). The free library is an editorial starter collection, not a measured list of frequently asked questions or independently peer-reviewed publication. References and examples are distinguished; generated drafts carry unverified research leads. The optional generation adapter uses the OpenAI Responses API and does not publish or verify drafts automatically. The application does not contain third-party tracking or assistant branding. The project is not affiliated with an existing educational book series.

The portfolio experience is usable without enabling paid services. Before offering unrestricted generation, implement durable request quotas, public moderation and a review process.
