# Publish the Human Instruction Manual

## 1. Preview on your computer

Unzip the repository. Open `public/index.html` in a browser. Try the wheel, category filter, a quiz, a known question such as “Does soap need to be washed?”, and the library search. No coding or account is needed for this preview. If browser file-mode restrictions prevent storage or navigation, run the optional local server as described in README, or deploy to Vercel.

## 2. Upload to GitHub using the website

1. Open https://github.com/new and sign in.
2. Repository name: `human-instruction-manual`. Optional description: `An interactive illustrated field guide to the absurdities of everyday human knowledge.`
3. Choose Public if you want recruiters to see the source, or Private if you are not yet ready. Do not initialise with a README, gitignore or license because the package already includes README and gitignore. You can choose a license later.
4. Click Create repository. On the empty repository page, click **uploading an existing file** (or **Add file → Upload files** once files exist).
5. In the extracted folder, select the *contents* of `human-instruction-manual`, including `public`, `api`, `tests`, `docs`, `README.md`, `package.json`, `vercel.json`, `dev-server.js`, `.gitignore` and `.env.example`. Drag them onto GitHub's upload area. Do not upload the ZIP archive or a containing folder as the only item. On macOS, `Command + Shift + .` toggles hidden files in Finder so you can include `.gitignore` and `.env.example`. If directory drag-and-drop does not preserve folders in your browser, use GitHub Desktop instead (below).
6. Confirm the file paths show `public/index.html` and `api/generate.js` (not `human-instruction-manual/public/index.html`). Enter commit message `Initial release of the Human Instruction Manual` and click Commit changes.
7. Check the repository root contains `README.md`, `public/`, `api/`, `tests/`, `docs/` and configuration files. Never upload a real `.env.local` file, credentials or access code.

Official GitHub upload guide: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository

### Alternative: GitHub Desktop (no terminal)

Install https://desktop.github.com/. Sign in, create an empty repository at a folder of your choice, then copy the extracted project's contents into that repository folder (keep its `.git` folder intact). In GitHub Desktop, check the changed files, enter a commit message, click Commit to main, then Publish repository. If your GitHub repo already exists, clone it instead of creating a new one and copy the files into the clone. Check the public/private setting before publishing.

## 3. Make a live portfolio website with Vercel

1. Open https://vercel.com/new/import and sign in with GitHub.
2. Select the `human-instruction-manual` repository and click Import. If it is missing, adjust GitHub app repository access.
3. Leave the root directory as the repository root (`.`). Framework preset: **Other**. There is no build command and the output directory is `public`; these are already specified in `vercel.json`. Do not choose Next.js.
4. Leave environment variables empty for the no-generation public edition. Click Deploy.
5. Open the resulting `*.vercel.app` URL. Test all three navigation pages, the wheel and a manual. Copy this live link into your GitHub repository's About website field and portfolio.
6. Future commits to the connected production branch normally trigger new deployments. Inspect the deployment log if something fails.

Vercel documentation: https://vercel.com/docs/git/vercel-for-github and https://vercel.com/docs/builds. Hosting plan eligibility and limits vary; confirm the plan is appropriate for your use. The static edition makes no model API calls.

## 4. Optional: turn on custom generation

The library works independently. A new question that is not already in the collection needs a model service. For a recruiter-facing demo, a private code is preferable to unrestricted paid requests.

1. Create an API key in your own provider account at https://platform.openai.com/api-keys. API usage is separately billed from chat subscriptions. Set project budgets/alerts and review limits in your provider account; alerts may not be hard spending caps.
2. In the Vercel dashboard, open the project's Settings → Environment Variables. Set `OPENAI_API_KEY` to the private API key, `HIM_ACCESS_CODE` to a strong random password of at least 16 characters (maximum 150), and optionally `OPENAI_MODEL` to an available model supporting structured outputs (default `gpt-4.1-mini`). Keep credentials server-side only; never prefix them with `NEXT_PUBLIC_` or embed them in frontend code.
3. Apply to the desired environment(s) and redeploy. Environment variable changes only affect subsequent deployments.
4. Visit the live site, type a question not already in the library, enter your private code, then click Generate new draft. Verify the draft status, article content and research leads. If provider configuration fails, the library still works.
5. Keep the code private; only give it to trusted testers. To disable generation, remove the API key or code from the deployment environment and redeploy; revoke the key if necessary. Do not use this simple shared-code design as a production public quota or moderation service.

The adapter has been tested with simulated provider responses, not live credentials. See `docs/ARCHITECTURE.md` for privacy, security and cost boundaries. Provider API docs: https://developers.openai.com/api/docs/guides/structured-outputs ; Vercel environment variables: https://vercel.com/docs/environment-variables/managing-environment-variables.

## 5. Portfolio launch checklist

- Read and understand the source and documentation before presenting it.
- Verify the deployment on phone and desktop; test all paths, PDF print and the reference links.
- Review the articles and revise the editorial language as your own project direction evolves.
- Choose whether to add a portfolio/about link, an appropriate license and a corrections contact. Do not make false claims about authorship, testing, peer review or production readiness.
- Keep optional paid generation disabled unless it is needed; do not put keys in GitHub.
- Add screenshots and a concise project explanation to your portfolio, describing your design decisions, contributions and the implemented architecture accurately.
