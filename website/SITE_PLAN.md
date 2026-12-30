# Locate Us — GitHub Pages / Custom Domain Site Plan

**Purpose:** Single blueprint for the public website: consumer landing, role-based guides, store legal pages, in-app Terms URL, screenshots, and migration from `locateus://` to HTTPS deep links.

**Related docs:**

- [LEGAL_PAGES_DEVELOPER_BRIEF.md](../input-docs/LEGAL_PAGES_DEVELOPER_BRIEF.md) — backend + legal structure
- [LEGAL_PAGES_MOBILE_APP_INPUT.md](../input-docs/LEGAL_PAGES_MOBILE_APP_INPUT.md) — mobile SDKs, auth, ads, permissions
- [GITHUB_PAGES_DEPLOYMENT.md](../docs/GITHUB_PAGES_DEPLOYMENT.md) — deploy `site/` via GitHub Actions
- Content drafts: [content/](./content/) folder

**Last updated:** September 19, 2026

---

## 1. Site map and URLs

Assume custom domain **`https://[DOMAIN]`** (replace before publish). GitHub Pages can use a CNAME to this domain.

| Public URL | Source draft | Audience | Store / app use |
|------------|--------------|----------|-----------------|
| `/` or `/index.html` | Marketing home (`scripts/build-site.py`) | End users (consumers) | App landing |
| `/help.html` | Consumer steps + guide links | End users | Help center |
| `/guide/business-owner.html` | [content/how-to-business-owner.md](./content/how-to-business-owner.md) | Business owners | Help, support links |
| `/guide/operator.html` | [content/how-to-operator.md](./content/how-to-operator.md) | Mobile unit operators | Help, support links |
| `/privacy.html` | [content/privacy-policy.md](./content/privacy-policy.md) | Everyone | **Required** — App Store & Play Console |
| `/terms.html` | [content/terms-and-conditions.md](./content/terms-and-conditions.md) | Everyone | **Recommended** — stores, web reference |
| `/app/terms.html` | [content/app-terms-and-conditions.md](./content/app-terms-and-conditions.md) | Signed-in / onboarding users | **In-app** Terms button & inline acceptance |
| `/track` | Universal Link / App Link landing (see §4) | Consumers | Opens app to tracking |

**Navigation (header):**

```
Locate Us [logo]   Home | Help | Download
```

**Footer:**

```
© [YEAR] [LEGAL_ENTITY]
Legal: Privacy · Terms · App Terms · Contact
Help: Help center · Business owners · Operators
```

---

## 2. Page types

### 2.1 Consumer home (`index.html`)

- Short **marketing** page: hero + phone mockup, three feature bands, audience cards, store CTAs.
- Detailed consumer steps live on **`help.html`** (not on home).
- Screenshot gallery on help/guides (see [SCREENSHOTS.md](./SCREENSHOTS.md)).
- Privacy/Terms primarily in footer; trust line on home.

### 2.2 How-to guides

- **Business owner:** sign-in → onboard business → manage units → invitations.
- **Operator:** sign-in → redeem invitation → share live location → share track link.
- Keep steps aligned with actual screens (drawer, tabs, FABs).

### 2.3 Store legal pages

- **`privacy.html`** — full Privacy Policy ([content/privacy-policy.md](./content/privacy-policy.md)).
- **`terms.html`** — full Terms & Conditions ([content/terms-and-conditions.md](./content/terms-and-conditions.md)).
- Must have **Last updated** date and **real contact email** before go-live.

### 2.4 In-app Terms (`/app/terms.html`)

- Same legal substance as `/terms.html`, with a **short in-app preamble** (see app-terms draft).
- Optimized for **mobile WebView** or external browser: narrow column, large tap targets, link to Privacy at top.
- App opens this URL from:
  - `TermsAndConditionsInlineSection` (Terms & Privacy links)
  - Dedicated “Terms & Conditions” control (expand / full page)
- **Recommended:** `url_launcher` → `https://[DOMAIN]/app/terms.html` and `https://[DOMAIN]/privacy.html`.

**Sync rule:** When legal text changes, update **both** `terms-and-conditions.md` and `app-terms-and-conditions.md` (shared body), then redeploy.

---

## 3. Repo layout (static site → GitHub Pages)

Static HTML lives in **`site/`** and is deployed with GitHub Actions ([docs/GITHUB_PAGES_DEPLOYMENT.md](../docs/GITHUB_PAGES_DEPLOYMENT.md)). **`docs/`** holds the deployment guide only.

```
locateus-web/
├── site/                      # Published HTML, CSS, JS, assets
├── scripts/build-site.py      # Regenerate HTML from fragments/templates
├── .github/workflows/pages-static.yml
├── docs/GITHUB_PAGES_DEPLOYMENT.md
└── website/                   # Plans + optional Markdown drafts
```

Optional later: `site/.well-known/` for Universal Links / App Links.

---

## 4. Custom domain and HTTPS deep links

Today the app uses a **custom URL scheme**:

| Item | Current value |
|------|----------------|
| Scheme | `locateus` |
| Track URL | `locateus://track?mobile_unit_id={id}` |
| OAuth callback | `locateus://callback/` |
| OAuth sign-out | `locateus://signout/` |

**Planned:** use **`https://[DOMAIN]/track?mobile_unit_id={id}`** for sharing and Universal Links / App Links.

### 4.1 Benefits

- Links work in SMS, email, and social previews.
- Users without the app can land on a **web fallback** (“Open in Locate Us” / store badges).
- Aligns with store expectations for verified domain ownership.

### 4.2 Keep custom scheme during transition

Support **both** in `DeepLinkParser` and share utility:

1. `locateus://track?...` (legacy)
2. `https://[DOMAIN]/track?mobile_unit_id=...` (new)

### 4.3 Mobile app changes (checklist)

| Area | Action |
|------|--------|
| `DeepLinkConfig` / `DeepLinkParser` | Parse HTTPS host `[DOMAIN]`, path `/track`, query `mobile_unit_id` |
| `share_plus_util.dart` | Share HTTPS link in production |
| **iOS** | Associated Domains: `applinks:[DOMAIN]`; host `apple-app-site-association` |
| **Android** | Intent filter `https`, host `[DOMAIN]`, path `/track`; Digital Asset Links |
| **Cognito** | Add `https://[DOMAIN]/callback/` and sign-out URLs **in addition to** `locateus://` until cutover |
| **Website** | `/track` page with meta tags + “Open app” deep link attempt |

### 4.4 Example share URL (production)

```
https://[DOMAIN]/track?mobile_unit_id=UNIT_ID_HERE
```

### 4.5 OAuth note

Cognito hosted UI redirect URIs must **exactly match** registered URIs. Adding HTTPS callbacks requires updating Cognito app client + Amplify config (`amplify_outputs.dart` / backend outputs).

---

## 5. Theming

Use Material 3 colors from the Flutter app (seed colors `#00629A`, `#006A60`, `#6750A4`; generated light/dark palettes). Theming: [GITHUB_PAGES_THEMING_GUIDE.md](../input-docs/GITHUB_PAGES_THEMING_GUIDE.md) — implemented in `site/assets/css/theme.css` with Light/Dark/Auto toggle (`site/assets/js/theme.js`).

- Respect `prefers-color-scheme: dark`.
- Screenshot sections: show **pairs** (light | dark) with captions.

---

## 6. Placeholders (replace before publish)

| Token | Example |
|-------|---------|
| `[DOMAIN]` | `locateus.app` |
| `[LEGAL_ENTITY]` | Your company or developer legal name |
| `[CONTACT_EMAIL]` | `support@…` / `privacy@…` |
| `[EFFECTIVE_DATE]` | Date pages go live |
| `[YEAR]` | Current year |

---

## 7. Definition of done

- [ ] All URLs live on HTTPS custom domain
- [ ] Privacy & Terms linked in App Store Connect and Play Console
- [ ] In-app Terms & Privacy open `[DOMAIN]` URLs
- [ ] Consumer home + two guides published with screenshot pairs
- [ ] Deep links: HTTPS + legacy scheme both open tracking
- [ ] No `[CONTACT_EMAIL]` or placeholder entity names remain
- [ ] Counsel review of Privacy/Terms (recommended)
