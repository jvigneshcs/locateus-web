# Locate Us public website — content package

Markdown drafts and planning for GitHub Pages + custom domain. The **published site** is static HTML in [`site/`](../site/); see [docs/GITHUB_PAGES_DEPLOYMENT.md](../docs/GITHUB_PAGES_DEPLOYMENT.md).

| Draft (this folder) | Published file | URL |
|-------|---------|-----|
| [content/index-consumer.md](./content/index-consumer.md) | `site/index.html` + `site/help.html` | `/` and `/help.html` |
| [content/how-to-business-owner.md](./content/how-to-business-owner.md) | `site/guide/business-owner.html` | `/guide/business-owner.html` |
| [content/how-to-operator.md](./content/how-to-operator.md) | `site/guide/operator.html` | `/guide/operator.html` |
| [content/privacy-policy.md](./content/privacy-policy.md) | `site/_fragments/privacy-body.html` → `site/privacy.html` | `/privacy.html` |
| [content/terms-and-conditions.md](./content/terms-and-conditions.md) | `site/_fragments/terms-body.html` → `site/terms.html` | `/terms.html` |
| [content/app-terms-and-conditions.md](./content/app-terms-and-conditions.md) | `site/app/terms.html` | `/app/terms.html` |

After legal edits, update `site/_fragments/` and run `python3 scripts/build-site.py`. Styling: [`site/assets/css/theme.css`](../site/assets/css/theme.css).

Legal accuracy: cross-check [LEGAL_PAGES_DEVELOPER_BRIEF.md](../input-docs/LEGAL_PAGES_DEVELOPER_BRIEF.md) and [LEGAL_PAGES_MOBILE_APP_INPUT.md](../input-docs/LEGAL_PAGES_MOBILE_APP_INPUT.md).

Replace `[DOMAIN]`, `[LEGAL_ENTITY]`, `[CONTACT_EMAIL]`, `[EFFECTIVE_DATE]` before publish.
