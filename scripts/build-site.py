#!/usr/bin/env python3
"""Generate static HTML under site/. Run: python3 scripts/build-site.py"""

from __future__ import annotations

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
FRAGMENTS = SITE / "_fragments"

THEME_INIT = """<script>(function(){try{var m=localStorage.getItem("locateus-theme")||"system";var d=m==="dark"||(m==="system"&&window.matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light";document.documentElement.setAttribute("data-theme",d);document.documentElement.setAttribute("data-theme-mode",m);document.documentElement.style.colorScheme=d;}catch(e){document.documentElement.setAttribute("data-theme","light");}})();</script>"""

FONT_LINK = """<link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap" rel="stylesheet">"""


def prefix_for(depth: int) -> str:
    return "../" * depth if depth else ""


def theme_controls() -> str:
    return """<button type="button" class="theme-cycle" data-theme-cycle aria-label="Theme: match system. Click to switch.">
          <span class="theme-cycle__icon" aria-hidden="true">◐</span>
        </button>"""


def nav_primary(depth: int, active: str) -> str:
    p = prefix_for(depth)

    def link(href: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{p}{href}"{cur}>{label}</a>'

    return f"""{link("index.html", "Home", "home")}
        {link("help.html", "Help", "help")}
        <a class="nav-cta" href="{p}index.html#download">Download</a>"""


def footer_html(depth: int) -> str:
    p = prefix_for(depth)
    return f"""<footer class="site-footer">
    <div class="site-footer__inner">
      <p>© 2026 <span class="placeholder-token">[LEGAL_ENTITY]</span>. All rights reserved.</p>
      <div class="site-footer__grid">
        <div>
          <p class="site-footer__col-title">Legal</p>
          <a href="{p}privacy.html">Privacy Policy</a>
          <a href="{p}terms.html">Terms &amp; Conditions</a>
          <a href="{p}app/terms.html">App Terms</a>
          <a href="mailto:[CONTACT_EMAIL]">Contact</a>
        </div>
        <div>
          <p class="site-footer__col-title">Help</p>
          <a href="{p}help.html">Help center</a>
          <a href="{p}guide/business-owner.html">Business owners</a>
          <a href="{p}guide/operator.html">Operators</a>
        </div>
      </div>
    </div>
  </footer>"""


def header_html(depth: int, active: str, minimal: bool = False) -> str:
    p = prefix_for(depth)
    if minimal:
        return f"""<header class="site-header">
    <div class="site-header__inner">
      <a class="site-header__brand" href="{p}index.html">
        <img class="site-header__logo" src="{p}assets/images/logo.svg" width="36" height="36" alt="">
        Locate Us
      </a>
      <div class="site-header__controls">{theme_controls()}</div>
    </div>
  </header>"""
    return f"""<header class="site-header">
    <div class="site-header__inner">
      <a class="site-header__brand" href="{p}index.html">
        <img class="site-header__logo" src="{p}assets/images/logo.svg" width="36" height="36" alt="">
        Locate Us
      </a>
      <nav id="site-nav" class="site-nav" aria-label="Primary">
        {nav_primary(depth, active)}
      </nav>
      <div class="site-header__controls">
        {theme_controls()}
        <button type="button" class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
      </div>
    </div>
  </header>"""


def shell(
    depth: int,
    active: str,
    title: str,
    description: str,
    main: str,
    layout: str = "doc",
    extra_scripts: str = "",
    minimal_header: bool = False,
    include_display_font: bool = True,
) -> str:
    p = prefix_for(depth)
    body_class = f"page-{layout}"
    css = f'<link rel="stylesheet" href="{p}assets/css/theme.css">\n  '
    if layout in ("marketing", "doc"):
        css += f'<link rel="stylesheet" href="{p}assets/css/marketing.css">\n  '
    if layout in ("doc", "minimal"):
        css += f'<link rel="stylesheet" href="{p}assets/css/doc.css">\n  '
    font = FONT_LINK if include_display_font else ""

    marketing_scripts = ""
    if layout == "marketing":
        marketing_scripts = (
            f'<script src="{p}site-config.js" defer></script>\n  '
            f'<script src="{p}assets/js/store-links.js" defer></script>\n  '
            f'<script src="{p}assets/js/marketing-motion.js" defer></script>\n  '
        )

    if minimal_header:
        scripts = f'<script src="{p}assets/js/header.js" defer></script>\n  <script src="{p}assets/js/theme.js" defer></script>'
    else:
        scripts = (
            f'<script src="{p}assets/js/header.js" defer></script>\n  '
            f'<script src="{p}assets/js/nav.js" defer></script>\n  '
            f'<script src="{p}assets/js/theme.js" defer></script>\n  '
            f"{marketing_scripts}"
        )

    page_title = f"{title} — Locate Us" if title != "Home" else "Locate Us — Find mobile businesses near you"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  {THEME_INIT}
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{description}">
  <title>{page_title}</title>
  <link rel="icon" href="{p}assets/images/logo.svg" type="image/svg+xml">
  {font}
  {css}</head>
<body class="{body_class}">
  <a class="skip-link" href="#main">Skip to content</a>
  {header_html(depth, active, minimal_header)}
  <main id="main">
  {main}
  </main>
  {footer_html(depth)}
  {scripts}
  {extra_scripts}
</body>
</html>
"""


def breadcrumb_html(depth: int, crumbs: list[tuple[str, str | None]]) -> str:
    p = prefix_for(depth)
    parts = []
    for label, href in crumbs:
        if href is None:
            parts.append(f"<span>{label}</span>")
        else:
            parts.append(f'<a href="{p}{href}">{label}</a>')
    inner = ' <span class="breadcrumb__sep" aria-hidden="true">›</span> '.join(parts)
    return f'<nav class="breadcrumb" aria-label="Breadcrumb">{inner}</nav>'


def toc_from_html(html: str) -> str:
    items = re.findall(r'<h2\s+id="([^"]+)"[^>]*>([^<]+)</h2>', html)
    if not items:
        return ""
    links = "\n".join(f'        <li><a href="#{eid}">{title.strip()}</a></li>' for eid, title in items)
    return f"""<aside class="doc-toc" aria-label="On this page">
        <p class="doc-toc__title">On this page</p>
        <ul>
{links}
        </ul>
      </aside>"""


def doc_wrap(breadcrumb: str, toc: str, content: str, legal: bool = False) -> str:
    toc_class = "doc-layout--with-toc" if toc else ""
    prose = "prose prose--legal" if legal else "prose"
    return f"""<div class="doc-layout {toc_class}">
      {toc}
      <div class="doc-content {prose}">
        {breadcrumb}
        {content}
      </div>
    </div>"""


def store_badges_html(depth: int) -> str:
    b = f"{prefix_for(depth)}assets/images/badges"
    app_light = f"{b}/app-store-black.svg"
    app_dark = f"{b}/app-store-white.svg"
    play = f"{b}/google-play.svg"
    return f"""<div class="store-row" data-store-row>
        <a class="store-link store-link--disabled" data-store="app-store" href="#" aria-disabled="true">
          <img class="store-badge-img theme-screenshot" src="{app_light}" data-src-light="{app_light}" data-src-dark="{app_dark}" alt="Download on the App Store" width="120" height="40" loading="lazy">
        </a>
        <a class="store-link store-link--disabled" data-store="google-play" href="#" aria-disabled="true">
          <img class="store-badge-img" src="{play}" alt="Get it on Google Play" width="135" height="40" loading="lazy">
        </a>
      </div>"""


def screenshots_root(depth: int) -> str:
    return f"{prefix_for(depth)}assets/images/screenshots"


def themed_img_tag(
    root: str,
    file: str,
    alt: str,
    *,
    loading: str = "lazy",
    width: str | None = None,
    height: str | None = None,
) -> str:
    light = f"{root}/light/{file}"
    dark = f"{root}/dark/{file}"
    dims = ""
    if width:
        dims += f' width="{width}"'
    if height:
        dims += f' height="{height}"'
    return (
        f'<img class="theme-screenshot" src="{light}" data-src-light="{light}" '
        f'data-src-dark="{dark}" alt="{alt}" loading="{loading}"{dims}>'
    )


def screenshot_figure(root: str, file: str, alt: str) -> str:
    return f'<figure class="screenshot">{themed_img_tag(root, file, alt)}</figure>'


def phone_img(depth: int, file: str, alt: str, eager: bool = False) -> str:
    root = screenshots_root(depth)
    loading = "eager" if eager else "lazy"
    img = themed_img_tag(root, file, alt, loading=loading, width="390", height="844")
    return f'<div class="phone-frame"><div class="phone-frame__screen">{img}</div></div>'


def home_main(depth: int) -> str:
    p = prefix_for(depth)
    badges = store_badges_html(depth)
    return f"""
    <section class="section--band section--band--surface">
      <div class="container--marketing hero-split">
        <div class="hero-blob" aria-hidden="true"></div>
        <div class="hero-split__copy">
          <p class="hero-split__eyebrow">Mobile businesses, live on the map</p>
          <h1 class="display-title">See who's nearby right now</h1>
          <p class="hero-split__lead">Find food trucks, vans, and pop-ups near you. Follow a shared link to track a unit in real time.</p>
          {badges}
        </div>
        <div class="hero-split__visual">
          {phone_img(depth, "01-map-near-me.png", "Locate Us Near me map with search and markers", eager=True)}
        </div>
      </div>
    </section>
    <section class="section--band section--band--low">
      <div class="container--marketing feature-band">
        <div class="feature-band__copy">
          <p class="feature-band__eyebrow">Discover</p>
          <h2 class="feature-band__title">Search nearby on a live map</h2>
          <p class="feature-band__text">Pick a category, search around you, and browse units on the map or in cards.</p>
        </div>
        <div class="feature-band__media">{phone_img(depth, "03-search-results.png", "Mobile units on map after search")}</div>
      </div>
    </section>
    <section class="section--band section--band--lowest">
      <div class="container--marketing feature-band feature-band--reverse">
        <div class="feature-band__copy">
          <p class="feature-band__eyebrow">Track</p>
          <h2 class="feature-band__title">Follow a shared link</h2>
          <p class="feature-band__text">When a business shares a tracking link, open it in Locate Us to follow their live location.</p>
        </div>
        <div class="feature-band__media">{phone_img(depth, "04-track-unit.png", "Live tracking screen for a shared mobile unit")}</div>
      </div>
    </section>
    <section class="section--band section--band--low">
      <div class="container--marketing feature-band">
        <div class="feature-band__copy">
          <p class="feature-band__eyebrow">Reviews</p>
          <h2 class="feature-band__title">Read ratings from real customers</h2>
          <p class="feature-band__text">Browse reviews without signing in. Sign in when you want to write your own.</p>
        </div>
        <div class="feature-band__media">{phone_img(depth, "07-reviews.png", "Star ratings and reviews")}</div>
      </div>
    </section>
    <section class="section--band section--band--surface">
      <div class="container--marketing">
        <h2 class="section__title">Who it's for</h2>
        <div class="audience-grid">
          <a class="audience-card" href="{p}help.html#consumer">
            <p class="audience-card__title">I'm browsing nearby</p>
            <p class="audience-card__desc">Consumer tips and step-by-step help</p>
            <span class="audience-card__arrow">How to use the app →</span>
          </a>
          <a class="audience-card" href="{p}guide/business-owner.html">
            <p class="audience-card__title">I run a mobile business</p>
            <p class="audience-card__desc">Set up your business and invite operators</p>
            <span class="audience-card__arrow">Business owner guide →</span>
          </a>
        </div>
      </div>
    </section>
    <section class="section--band section--band--low trust-strip">
      <div class="container--marketing">
        <p>By using Locate Us, you agree to our <a href="{p}terms.html">Terms</a> and <a href="{p}privacy.html">Privacy Policy</a>.</p>
      </div>
    </section>
    <section class="section--band section--band--lowest cta-band">
      <div class="container--marketing">
        <h2 class="display-title">Get Locate Us</h2>
        {badges}
      </div>
    </section>"""


def help_main(depth: int) -> str:
    shots = screenshots_root(depth)
    p = prefix_for(depth)
    crumbs = breadcrumb_html(depth, [("Home", "index.html"), ("Help", None)])
    body = f"""
        <h1>Help center</h1>
        <p class="doc-lead">Guides for consumers, business owners, and mobile unit operators.</p>
        <div class="help-hub-grid">
          <article class="help-card"><h2>Consumers</h2><p>Map search, reviews, tracking links.</p><a href="#consumer">How to use the app ↓</a></article>
          <article class="help-card"><h2>Business owners</h2><p>Onboard, units, invitations.</p><a href="{p}guide/business-owner.html">Open guide →</a></article>
          <article class="help-card"><h2>Operators</h2><p>Share live location and tracking links.</p><a href="{p}guide/operator.html">Open guide →</a></article>
        </div>
        <h2 id="consumer">How to use Locate Us</h2>
        <ol class="steps">
          <li><h3>Open the map</h3><p>Launch Locate Us to land on <strong>Near me</strong>.</p>
            {screenshot_figure(shots, "01-map-near-me.png", "Near me map")}
          </li>
          <li><h3>Search by category</h3><p>Tap the search bar, choose a category, and search your area.</p>
            {screenshot_figure(shots, "02-search-category.png", "Category search")}
          </li>
          <li><h3>Pick a unit &amp; view details</h3>
            {screenshot_figure(shots, "03-search-results.png", "Search results")}
            {screenshot_figure(shots, "05-business-tabs.png", "Business tabs")}
            {screenshot_figure(shots, "06-business-info.png", "Business info")}
          </li>
        </ol>
        <p>Location is used <strong>while you use the app</strong>. Questions? <span class="placeholder-token">[CONTACT_EMAIL]</span></p>
    """
    toc = """<aside class="doc-toc" aria-label="On this page">
        <p class="doc-toc__title">On this page</p>
        <ul><li><a href="#consumer">How to use</a></li></ul>
      </aside>"""
    return doc_wrap(crumbs, toc, body.strip())


def guide_toc(links: list[tuple[str, str]]) -> str:
    items = "\n".join(f'        <li><a href="{href}">{label}</a></li>' for href, label in links)
    return f"""<aside class="doc-toc" aria-label="On this page">
        <p class="doc-toc__title">On this page</p>
        <ul>
{items}
        </ul>
      </aside>"""


def guide_body_bo(depth: int) -> str:
    shots = screenshots_root(depth)
    p = prefix_for(depth)
    return f"""
        <h1>Business owner guide</h1>
        <p class="doc-lead">Register and manage a business and its mobile units.</p>
        <ol class="steps">
          <li><h3 id="sign-in">Sign in</h3><p>Use Google or Sign in with Apple from the drawer.</p>
            {screenshot_figure(shots, "bo-01-drawer-sign-in.png", "Drawer sign-in")}</li>
          <li><h3 id="onboard">Onboard your business</h3><p>Complete the form and accept Terms &amp; Privacy.</p>
            {screenshot_figure(shots, "bo-02-onboard-business.png", "Onboard business")}</li>
          <li><h3 id="units">Manage units &amp; invite operators</h3>
            {screenshot_figure(shots, "bo-03-invitation.png", "Invitation code")}</li>
        </ol>
        <p><a href="{p}terms.html">Terms</a> · Support: <span class="placeholder-token">[CONTACT_EMAIL]</span></p>"""


def guide_body_op(depth: int) -> str:
    shots = screenshots_root(depth)
    p = prefix_for(depth)
    return f"""
        <h1>Operator guide</h1>
        <p class="doc-lead">Redeem an invitation and share live location while you work.</p>
        <ol class="steps">
          <li><h3 id="redeem">Redeem invitation</h3>
            {screenshot_figure(shots, "op-01-redeem.png", "Redeem invitation")}</li>
          <li><h3 id="start-sharing">Start sharing</h3>
            {screenshot_figure(shots, "op-02-start-sharing.png", "Start sharing location")}</li>
          <li><h3 id="sharing-active">Sharing active</h3>
            {screenshot_figure(shots, "op-03-sharing-active.png", "Sharing active")}</li>
        </ol>
        <div class="notice"><strong>Privacy:</strong> While sharing, your precise GPS is visible to other users.</div>
        <p><a href="{p}terms.html">Terms</a> · <a href="{p}privacy.html">Privacy</a></p>"""


def clean_legal_html(html: str, depth: int) -> str:
    p = prefix_for(depth)
    html = re.sub(r"<hr\s*/?>", "", html)
    html = html.replace('href="terms.html"', f'href="{p}terms.html"')
    html = html.replace('href="privacy.html"', f'href="{p}privacy.html"')
    html = re.sub(r"(<table>)", r'<div class="table-scroll">\1', html)
    html = re.sub(r"(</table>)", r"\1</div>", html)
    return html


def load_fragment(name: str) -> str:
    return (FRAGMENTS / f"{name}-body.html").read_text(encoding="utf-8").strip()


def legal_main(depth: int, name: str, crumbs_extra: list[tuple[str, str | None]]) -> str:
    body = clean_legal_html(load_fragment(name), depth)
    crumbs = breadcrumb_html(depth, [("Home", "index.html")] + crumbs_extra)
    toc = toc_from_html(body)
    return doc_wrap(crumbs, toc, body, legal=True)


def app_terms_main(depth: int) -> str:
    p = prefix_for(depth)
    terms = clean_legal_html(load_fragment("terms"), depth)
    inner = re.sub(r"<h1>.*?</h1>\s*<div class=\"legal-meta\">.*?</div>", "", terms, count=1, flags=re.DOTALL)
    preamble = f"""
        <div class="app-preamble">
          <h1 style="font-size:22px;margin:0 0 8px;">Terms &amp; Conditions (in-app)</h1>
          <p style="margin:0">By using Locate Us you agree to these Terms.</p>
          <ul>
            <li><a href="{p}privacy.html">Privacy Policy</a></li>
            <li><a href="{p}terms.html">Full web Terms</a></li>
          </ul>
        </div>"""
    crumbs = breadcrumb_html(depth, [("Home", "../index.html"), ("App Terms", None)])
    toc = toc_from_html(inner)
    content = f"{preamble}{inner.strip()}"
    return doc_wrap(crumbs, toc, content, legal=True)


def track_main(depth: int) -> tuple[str, str]:
    p = prefix_for(depth)
    main = f"""
    <div class="track-card">
      <h1 class="hero__title" style="font-size:1.5rem">Open tracking in Locate Us</h1>
      <p class="hero__subtitle">This link should open the app to follow a mobile unit's live location.</p>
      <p class="notice" id="unit-notice" hidden></p>
      <div class="track-actions">
        <a class="btn-primary" id="open-app" href="#">Open in Locate Us</a>
        <a class="btn-primary btn-primary--muted" href="{p}index.html">Learn about Locate Us</a>
      </div>
    </div>"""
    script = """<script>
  (function () {
    var params = new URLSearchParams(window.location.search);
    var unitId = params.get("mobile_unit_id") || params.get("mobileUnitId");
    var openLink = document.getElementById("open-app");
    var notice = document.getElementById("unit-notice");
    if (unitId) {
      notice.hidden = false;
      notice.textContent = "Mobile unit ID: " + unitId;
      openLink.href = "locateus://track?mobile_unit_id=" + encodeURIComponent(unitId);
    } else {
      openLink.classList.add("is-disabled");
      notice.hidden = false;
      notice.textContent = "Missing mobile_unit_id in the link.";
    }
  })();
</script>"""
    return main, script


def write_page(path: Path, html: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def main() -> None:
    write_page(
        SITE / "index.html",
        shell(0, "home", "Home", "Discover mobile businesses on a live map.", home_main(0), layout="marketing"),
    )
    write_page(
        SITE / "help.html",
        shell(0, "help", "Help", "Help center for Locate Us.", help_main(0), layout="doc"),
    )
    write_page(
        SITE / "privacy.html",
        shell(
            0,
            "",
            "Privacy Policy",
            "Privacy Policy for Locate Us.",
            legal_main(0, "privacy", [("Privacy", None)]),
            layout="doc",
            include_display_font=False,
        ),
    )
    write_page(
        SITE / "terms.html",
        shell(
            0,
            "",
            "Terms & Conditions",
            "Terms and Conditions for Locate Us.",
            legal_main(0, "terms", [("Terms", None)]),
            layout="doc",
            include_display_font=False,
        ),
    )
    write_page(
        SITE / "guide/business-owner.html",
        shell(
            1,
            "",
            "Business owner guide",
            "How business owners use Locate Us.",
            doc_wrap(
                breadcrumb_html(1, [("Home", "../index.html"), ("Help", "../help.html"), ("Business owner", None)]),
                guide_toc([("#sign-in", "Sign in"), ("#onboard", "Onboard"), ("#units", "Units")]),
                guide_body_bo(1),
            ),
            layout="doc",
        ),
    )
    write_page(
        SITE / "guide/operator.html",
        shell(
            1,
            "",
            "Operator guide",
            "How operators share live location.",
            doc_wrap(
                breadcrumb_html(1, [("Home", "../index.html"), ("Help", "../help.html"), ("Operator", None)]),
                guide_toc(
                    [
                        ("#redeem", "Redeem"),
                        ("#start-sharing", "Start sharing"),
                        ("#sharing-active", "Sharing active"),
                    ]
                ),
                guide_body_op(1),
            ),
            layout="doc",
        ),
    )
    t_main, t_script = track_main(1)
    write_page(
        SITE / "track/index.html",
        shell(
            1,
            "",
            "Open tracking",
            "Open tracking in Locate Us.",
            t_main,
            layout="minimal",
            extra_scripts=t_script,
            minimal_header=True,
            include_display_font=False,
        ),
    )
    write_page(
        SITE / "app/terms.html",
        shell(
            1,
            "",
            "Terms (in-app)",
            "In-app Terms for Locate Us.",
            app_terms_main(1),
            layout="doc",
            include_display_font=False,
        ),
    )


if __name__ == "__main__":
    main()