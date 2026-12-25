# Locate Us — Web

Static public website for the **Locate Us** mobile app: consumer home, guides, Privacy, Terms, in-app Terms, and tracking landing pages.

## Deploy

See **[docs/GITHUB_PAGES_DEPLOYMENT.md](docs/GITHUB_PAGES_DEPLOYMENT.md)** — publish the [`site/`](site/) folder via **GitHub Actions**.

## Develop locally

```bash
cd site && python3 -m http.server 8080
```

Features: responsive layout, **Light / Dark / Auto** theme ([`site/assets/js/theme.js`](site/assets/js/theme.js)).

Regenerate pages after legal fragment changes:

```bash
python3 scripts/build-site.py
```

## Content sources

| Folder | Role |
|--------|------|
| [`site/`](site/) | Published HTML & assets |
| [`website/`](website/) | Site plan, screenshot list, Markdown drafts |
| [`input-docs/`](input-docs/) | Legal brief & theming guide |
| [`docs/`](docs/) | Deployment documentation only |

Replace `[LEGAL_ENTITY]`, `[CONTACT_EMAIL]`, `[EFFECTIVE_DATE]`, `[DOMAIN]`, etc. before store submission.