# Deploy Locate Us on GitHub Pages (static site)

The live site is **plain HTML/CSS/JS** in [`site/`](../site/). GitHub Actions uploads that folder to Pages. The **`docs/`** folder contains **only this guide**.

| Path | Purpose |
|------|---------|
| [`site/`](../site/) | Published pages and assets |
| [`site/assets/css/theme.css`](../site/assets/css/theme.css) | Material 3 tokens, header/footer |
| [`site/assets/css/marketing.css`](../site/assets/css/marketing.css) | Home hero, feature bands, audience cards |
| [`site/assets/css/doc.css`](../site/assets/css/doc.css) | Help/guides/legal layout, TOC, breadcrumbs |
| [`site/DESIGN.md`](../site/DESIGN.md) | Layout types and regen notes |
| [`site/assets/js/theme.js`](../site/assets/js/theme.js) | Theme cycle button (Light / Dark / Auto) |
| [`site/help.html`](../site/help.html) | Help hub + consumer how-to steps |
| [`site/_fragments/`](../site/_fragments/) | Legal HTML bodies (privacy, terms) |
| [`scripts/build-site.py`](../scripts/build-site.py) | Regenerate HTML after editing fragments or script templates |
| [`website/content/`](../website/content/) | Optional Markdown drafts for copy updates |

Planning: [website/SITE_PLAN.md](../website/SITE_PLAN.md), [input-docs/GITHUB_PAGES_THEMING_GUIDE.md](../input-docs/GITHUB_PAGES_THEMING_GUIDE.md).

---

## 1. Enable GitHub Pages (required once)

The deploy workflow calls the Pages API during **Setup Pages**. If Pages is not enabled, you will see:

`Get Pages site failed` / `Not Found` on `actions/configure-pages`.

1. Push the repo to GitHub (workflow file on `main`).
2. Open the repo on GitHub: **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **GitHub Actions** (not “Deploy from a branch”).
4. Save if prompted. You do not need to pick a branch or `/docs` folder for this repo.
5. Run the workflow: push to **`main`** or **Actions → Deploy static site to GitHub Pages → Run workflow**.

First successful run may create the **`github-pages` environment** (approve if your org requires reviewers).

Workflow: [`.github/workflows/pages-static.yml`](../.github/workflows/pages-static.yml) — uploads `./site` with no build step on CI. Action versions use Node 24 runners (`configure-pages@v6`, etc.).

**Project URL:**

```text
https://YOUR_USERNAME.github.io/REPO_NAME/
```

**Stable store paths:** `/privacy.html`, `/terms.html`, `/app/terms.html`, `/help.html`, `/guide/business-owner.html`, `/guide/operator.html`, `/track/`.

---

## 2. Theme (light / dark / auto)

- **Header control:** one **theme cycle** button (☀ / ☾ / ◐) on each page; track uses minimal header.
- **Fonts:** Fraunces for marketing display headlines (Google Fonts); system font for body.
- **Storage:** `localStorage` key `locateus-theme` → `light` | `dark` | `system` (`system` = follow OS).
- **No flash:** inline script in `<head>` sets `data-theme` before CSS loads.
- **CSS:** `html[data-theme="light"]` and `html[data-theme="dark"]` in `theme.css`.

Test: pick Dark, reload, confirm background stays dark; switch to Auto and change OS appearance.

---

## 3. Local preview

```bash
cd site
python3 -m http.server 8080
```

Open `http://localhost:8080/`. Resize the window (320px–1440px) to check layout.

### Regenerate HTML (optional)

After editing `site/_fragments/*-body.html` or templates inside `scripts/build-site.py`:

```bash
python3 scripts/build-site.py
```

Commit updated `site/*.html`.

---

## 4. Before go-live

Replace placeholders in HTML and [`site/site-config.js`](../site/site-config.js):

| Token | Use |
|-------|-----|
| `[LEGAL_ENTITY]` | Footer, legal pages |
| `[CONTACT_EMAIL]` | Contact links |
| `[EFFECTIVE_DATE]` | Privacy & Terms headers |
| `[POSTAL_ADDRESS]` | Legal contact (optional) |
| `[DOMAIN]` | HTTPS links for app / operator guide |

Add screenshots under `site/assets/images/screenshots/light/` and `dark/` ([website/SCREENSHOTS.md](../website/SCREENSHOTS.md)).

Store badges are the **official** SVGs in [`site/assets/images/badges/`](../site/assets/images/badges/) (copied from [Apple App Store marketing guidelines](https://developer.apple.com/app-store/marketing/guidelines/) US black/white lockups and [Google Play badge assets](https://partnermarketinghub.withgoogle.com/brands/google-play/google-play/lockups-icons-badges/) EN-US full color). See [`badges/README.md`](../site/assets/images/badges/README.md) for filenames. Set live listing URLs in [`site/site-config.js`](../site/site-config.js) (`appStoreURL`, `playStoreURL`); [`store-links.js`](../site/assets/js/store-links.js) enables the links. Header **Download** scrolls to the nearest off-screen badge row.

Optional: keep Apple’s multi-locale zip outside the repo; only `site/assets/images/badges/*.svg` is deployed.

---

## 5. Custom domain

**Settings → Pages → Custom domain**, configure DNS, **Enforce HTTPS**. Use the same paths on your domain (`https://your-domain/privacy.html`, etc.).

---

## 6. App Store & Play

| Field | URL |
|-------|-----|
| Privacy Policy | `https://…/privacy.html` |
| Terms | `https://…/terms.html` |

In-app: `https://[DOMAIN]/app/terms.html`, `https://[DOMAIN]/privacy.html`.

---

## 7. Troubleshooting

| Issue | Fix |
|-------|-----|
| `Get Pages site failed` / `Not Found` on deploy | **Settings → Pages → Source** must be **GitHub Actions**. Enable Pages on the repo (public repos: free; private: GitHub Pro or equivalent for Pages). Re-run the workflow after saving. |
| Node.js 20 deprecation on checkout/configure-pages | Upgrade workflow to current action majors (`checkout@v5`, `configure-pages@v6`, `upload-pages-artifact@v4`, `deploy-pages@v5`) — see `pages-static.yml`. |
| Old Hugo site still showing | Pages source must be **GitHub Actions**, not branch `/docs` |
| Theme resets | Check browser allows `localStorage` |
| Broken images | Add PNGs under `site/assets/images/screenshots/` |
| Legal text out of sync | Edit `site/_fragments/terms-body.html` and `privacy-body.html`, run `build-site.py` |

---

## 8. Repo layout

```text
site/                 ← deployed to Pages
docs/
  GITHUB_PAGES_DEPLOYMENT.md
scripts/build-site.py
website/              ← plans & drafts
```