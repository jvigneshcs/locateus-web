# Deploy Locate Us on GitHub Pages (Hugo)

The public site is **not** hand-written HTML in this folder. It is built with **[Hugo](https://gohugo.io/)** from the repository root and deployed with **GitHub Actions**. The **`docs/`** folder holds **this deployment guide only** (not the live site).

| Location | Purpose |
|----------|---------|
| [`content/`](../content/) | Page Markdown (privacy, terms, guides, home) |
| [`layouts/`](../layouts/) | HTML templates (theme, legal, in-app Terms, track) |
| [`static/`](../static/) | CSS, JS, logo, screenshots, `robots.txt` |
| [`hugo.toml`](../hugo.toml) | Site config, placeholders, menus, `uglyURLs` |
| [`.github/workflows/hugo-pages.yml`](../.github/workflows/hugo-pages.yml) | Build & deploy on push to `main` |
| [`website/content/`](../website/content/) | Optional authoring copies; keep in sync with `content/` when editing there |

Planning and theming references: [website/SITE_PLAN.md](../website/SITE_PLAN.md), [input-docs/GITHUB_PAGES_THEMING_GUIDE.md](../input-docs/GITHUB_PAGES_THEMING_GUIDE.md).

---

## 1. Why Hugo (vs plain HTML in `/docs`)

GitHub Pages **does not run Hugo** when you select “Deploy from branch → `/docs`”. That mode only serves static files. A Hugo site needs either:

1. **GitHub Actions** (recommended here): workflow runs `hugo`, uploads `public/`, deploys to Pages, or  
2. **Manual build**: run `hugo` locally and commit `public/` somewhere (not used in this repo).

This repository uses **(1)** so `docs/` stays documentation-only and the site source lives at the repo root.

**Stable store URLs** are preserved via `uglyURLs = true` in `hugo.toml` (e.g. `/privacy.html`, `/terms.html`).

---

## 2. One-time GitHub setup

1. Push the repo to GitHub (e.g. `YOUR_USER/locateus-web`).
2. **Settings → Pages → Build and deployment**
   - **Source:** **GitHub Actions** (not “Deploy from a branch /docs”).
3. Push to **`main`** (or run the workflow manually). The workflow [`.github/workflows/hugo-pages.yml`](../.github/workflows/hugo-pages.yml) will:
   - Install Hugo **0.139.4**
   - Run `hugo --minify` with the correct `baseURL` from GitHub Pages
   - Deploy the `public/` output

**Project site URL:**

```text
https://YOUR_GITHUB_USERNAME.github.io/locateus-web/
```

**Verify:**

- `…/index.html` — home  
- `…/privacy.html` — Privacy Policy  
- `…/terms.html` — Terms  
- `…/app/terms.html` — in-app Terms (includes shared body from `content/terms.md`)  
- `…/track/?mobile_unit_id=…` — tracking fallback  

---

## 3. Local development

Install Hugo: [https://gohugo.io/installation/](https://gohugo.io/installation/) (extended edition not required for this site).

```bash
# From repository root
hugo server --disableFastRender
```

Open `http://localhost:1313/`. For a production-like build:

```bash
hugo --minify
# Output in ./public/ (gitignored)
```

Set `baseURL` in `hugo.toml` for local preview, or override:

```bash
hugo server --baseURL http://localhost:1313/
```

---

## 4. Configuration & placeholders

Edit **[`hugo.toml`](../hugo.toml)** `[params]` before App Store / Play submission:

| Param | Purpose |
|-------|---------|
| `legalEntity` | Operator name in footer and legal pages |
| `contactEmail` | Support / privacy contact |
| `effectiveDate` | “Last updated” on Privacy & Terms |
| `postalAddress` | Optional postal address in legal contact sections |
| `domain` | Custom domain (e.g. `locateus.app`) for app deep links |
| `appStoreURL` / `playStoreURL` | Enable home page store buttons when live |

Legal Markdown under `content/` may still contain tokens like `[LEGAL_ENTITY]` in the body text; replace those in **`content/privacy.md`**, **`content/terms.md`**, and guides, or align wording to use `hugo.toml` params via template edits.

**Custom domain:** GitHub **Settings → Pages → Custom domain**, DNS as instructed, then **Enforce HTTPS**. Update `baseURL` in `hugo.toml` (or rely on CI `baseURL` from Actions for github.io; for custom domain you may set `baseURL = "https://your-domain/"` and rebuild).

---

## 5. Content workflow

| Page | Hugo source | Layout |
|------|-------------|--------|
| Home | `content/_index.md` | `home` |
| Privacy | `content/privacy.md` | `legal` |
| Terms | `content/terms.md` | `legal` |
| In-app Terms | `content/app/terms.md` | `app-terms` (reuses Terms body) |
| Business guide | `content/guide/business-owner.md` | `_default/single` |
| Operator guide | `content/guide/operator.md` | `_default/single` |
| Track landing | `content/track/_index.md` | `track` |

**Sync rule:** When Terms change, update `content/terms.md` only for legal text; `app/terms` layout pulls the same body automatically. Keep [`website/content/`](../website/content/) aligned if you use it as a drafting area.

**Screenshots:** Add PNGs under `static/assets/images/screenshots/light/` and `dark/` ([website/SCREENSHOTS.md](../website/SCREENSHOTS.md)). Reference them in Markdown as `/assets/images/screenshots/...`.

After edits: commit and push to `main`; Actions redeploys in a few minutes.

---

## 6. App Store & Google Play URLs

| Console | Field | Example |
|---------|-------|---------|
| App Store Connect | Privacy Policy URL | `https://…/privacy.html` |
| Google Play | Privacy policy | `https://…/privacy.html` |
| Both | Terms (if required) | `https://…/terms.html` |

In the Flutter app:

- Privacy: `https://[DOMAIN]/privacy.html`
- In-app Terms: `https://[DOMAIN]/app/terms.html`

---

## 7. Repository layout (reference)

```text
locateus-web/
├── hugo.toml
├── content/              # Site pages (Markdown)
├── layouts/              # Hugo templates
├── static/               # assets/, robots.txt
├── public/               # Generated (gitignored; CI output)
├── .github/workflows/hugo-pages.yml
├── docs/
│   └── GITHUB_PAGES_DEPLOYMENT.md   ← this file only
├── website/              # Plans & optional Markdown drafts
└── input-docs/           # Theming & legal briefs
```

---

## 8. Troubleshooting

| Issue | What to check |
|-------|----------------|
| Workflow fails | **Actions** tab → logs; Hugo version, syntax errors in content/front matter |
| Pages still show old `/docs` static site | Pages source must be **GitHub Actions**, not branch `/docs` |
| 404 on `/privacy.html` | Confirm `uglyURLs = true` and workflow succeeded |
| CSS missing | Files must live under `static/assets/` → served as `/assets/` |
| In-app Terms empty | Ensure `content/terms.md` exists; layout uses `site.GetPage "terms.md"` |
| Menu links wrong on project site | CI sets `baseURL`; local `hugo server` uses `hugo.toml` `baseURL` |

---

## 9. Migrating from the previous plain-HTML `/docs` site

The old approach (HTML directly in `docs/`) was replaced by Hugo at the repo root. **Do not** re-enable “Deploy from branch → `/docs`” unless you intentionally copy a static build into `docs/` again (not recommended). Use **GitHub Actions** as described above.
