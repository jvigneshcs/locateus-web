# Locate Us static site — design system

## Layout types

| Class on `<body>` | Pages | CSS |
|-------------------|--------|-----|
| `page-marketing` | Home | `theme.css`, `marketing.css` |
| `page-doc` | Help, guides, legal | `theme.css`, `marketing.css`, `doc.css` |
| `page-minimal` | Track landing | `theme.css`, `doc.css` |

## Typography

- **Display (hero / CTA):** Fraunces via Google Fonts (`marketing.css`)
- **Body:** system UI stack (`theme.css`)
- **Legal:** `prose prose--legal`, max width via `doc-layout`

## Navigation

- **Header:** Home · Help · Download (smooth scroll to hero or footer store badges on home; `index.html#download` from other pages)
- **Store badges:** official-style SVGs in `assets/images/badges/`; URLs from `site-config.js` via `store-links.js`
- **Home motion:** `marketing-motion.js` sets `.phone-frame` scale from scroll position (max when centered in the viewport, min when off-screen; `prefers-reduced-motion` respected)
- **Footer:** Legal + Help columns (Privacy, Terms, guides)
- **Theme:** single button cycles Light → Dark → System (`locateus-theme` in `localStorage`); header order is brand, nav, then theme control on the trailing edge (desktop).
- **Screenshots:** marketing and guide images use `img.theme-screenshot` with `data-src-light` / `data-src-dark`; `theme.js` sets `src` from the resolved theme (including System + OS preference).

## Regenerate HTML

```bash
python3 scripts/build-site.py
```

Edit page structure in `scripts/build-site.py`; edit legal copy in `site/_fragments/*-body.html`.