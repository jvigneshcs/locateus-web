# Terms & Conditions (in-app) — Locate Us

**Page type:** `/app/terms.html`  
**Opened from:** Locate Us app — Terms & Conditions button, inline “By submitting…” section, onboarding flows  
**Last updated:** [EFFECTIVE_DATE] — must match [terms-and-conditions.md](./terms-and-conditions.md)

---

## In-app preamble (show above legal body)

**Locate Us — Terms & Conditions**

By using Locate Us, creating a business, redeeming an invitation, sharing your mobile unit location, or submitting a review, you agree to these Terms & Conditions.

- [Privacy Policy](https://[DOMAIN]/privacy.html) — how we handle your data  
- Full terms on the web: [https://[DOMAIN]/terms.html](https://[DOMAIN]/terms.html)

If you do not agree, do not use the Service and sign out in the app menu.

---

## Legal body (keep identical to store Terms)

> **Maintenance:** Copy sections **1–19** from [terms-and-conditions.md](./terms-and-conditions.md) below this line when building HTML. Do not maintain two different legal versions.

Include the full text of:

1. Agreement  
2. The Service  
3. User roles  
4. Eligibility  
5. Accounts and authentication  
6. Business owner responsibilities  
7. Mobile unit operator responsibilities  
8. Location and maps  
9. Search, categories, and listings  
10. Ratings, reviews, and user content  
11. Third-party services and advertising  
12. Acceptable use  
13. Disclaimer of warranties  
14. Limitation of liability  
15. Indemnification  
16. Termination and data  
17. Governing law and disputes  
18. Changes  
19. Contact  

---

## HTML / WebView notes for mobile

- Minimum **16px** body text; comfortable line height (1.5–1.6).
- Sticky top bar: **Privacy** link + close hint (“Return to app”).
- No cookie banner required if page is static and analytics-free.
- Use theme CSS with `prefers-color-scheme` to match app light/dark.
- **Do not** embed sign-in or forms on this page.

---

## App integration (Flutter)

Update `TermsAndConditionsInlineSection` and any dedicated Terms button to open:

| Link | URL |
|------|-----|
| Terms (in-app) | `https://[DOMAIN]/app/terms.html` |
| Privacy | `https://[DOMAIN]/privacy.html` |

Example with `url_launcher`:

```dart
final uri = Uri.parse('https://[DOMAIN]/app/terms.html');
await launchUrl(uri, mode: LaunchMode.externalApplication);
// or LaunchMode.inAppBrowserView for SFSafariViewController / Custom Tabs
```

Store URLs for Apple / Google remain:

- Privacy: `https://[DOMAIN]/privacy.html`
- Terms: `https://[DOMAIN]/terms.html`

---

## Acceptance copy in app (keep consistent)

From onboarding templates:

> By {actionText}, you agree to our **Terms & Conditions** and **Privacy Policy**.

`{actionText}` examples: “submitting,” “signing up,” “redeeming,” etc.
