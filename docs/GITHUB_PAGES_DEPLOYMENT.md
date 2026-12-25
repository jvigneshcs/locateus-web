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

## 1. Enable GitHub Pages

1. Push the repo to GitHub.
2. **Settings → Pages → Build and deployment → Source:** **GitHub Actions**.
3. Push to **`main`** (or run **Deploy static site to GitHub Pages** manually).

Workflow: [`.github/workflows/pages-static.yml`](../.github/workflows/pages-static.yml) — uploads `./site` with no build step on CI.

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

Enable App Store / Play buttons by replacing disabled spans in `index.html` (or extend `build-site.py` / `site-config.js`).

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