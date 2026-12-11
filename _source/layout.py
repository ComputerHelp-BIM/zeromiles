"""Shared layout for the ZeroMiles static site generator (internal build tool, not deployed)."""
import json
import os
import re
from html import escape

VERSION = "4.1.0"
BASE_URL = "https://www.zeromiles.net.in"
UPDATED = "11 December 2026"
IMG = "/assets/img/"
VID = "/assets/video/"


def todo(text):
    """Visible placeholder the client must replace before launch."""
    return f'<span class="todo">[To confirm: {text}]</span>'


SEP_PIN = '<span class="marquee__sep" aria-hidden="true"></span>'

# Colour logo on white; reversed logo over the home-page video. CSS shows one.
LOGO = (f'<img class="brand__logo brand__logo--colour" src="{IMG}logo-colour-mark.png" alt="ZeroMiles home" width="150" height="36">'
        f'<img class="brand__logo brand__logo--reversed" src="{IMG}logo-reversed-mark.png" alt="ZeroMiles home" width="147" height="36">')
LOGO_FULL = f'<img class="brand__logo brand__logo--full" src="{IMG}logo-reversed-full.png" alt="ZeroMiles: Simplifying enterprise collaboration" width="205" height="64">'


# ---------------------------------------------------------------------
# Navigation (mega menu)
# ---------------------------------------------------------------------
def mega_menus(data):
    s, sv, ind = data.SOLUTIONS, data.SERVICES, data.INDUSTRIES
    return [
        {"key": "solutions", "label": "Solutions", "href": "/solutions",
         "promo": ("still-display-wall.webp", "Four systems that work together",
                   "Video, voice, contact centre and meeting-room systems, designed as one.", "/solutions", "See all solutions"),
         "links": [(f"/solutions/{x['slug']}", x["title"], x["short"]) for x in s]},
        {"key": "services", "label": "Services", "href": "/services",
         "promo": ("photo-technician-rack.webp", "Design, build and manage",
                   "One team from site survey to day-to-day support.", "/services", "See all services"),
         "links": [(f"/services/{x['slug']}", x["title"], x["short"]) for x in sv]},
        {"key": "industries", "label": "Industries", "href": "/industries",
         "promo": ("still-healthcare-call.webp", "Built around your sector",
                   "The same systems, set up for a branch, a campus, a plant or a hospital.", "/industries", "See all industries"),
         "links": [(f"/industries/{x['slug']}", x["title"], x["short"]) for x in ind]},
        {"key": "company", "label": "Company", "href": "/about",
         "promo": ("still-team-table.webp", "A collaboration integrator since 2016",
                   "NASSCOM-incubated, with engineers in eight Indian cities.", "/about", "About ZeroMiles"),
         "links": [("/about", "About us", "Who we are and where we work"),
                   ("/partners", "Technology partners", "The brands we are partnered with"),
                   ("/clients", "Clients", "Organisations we work with, by sector"),
                   ("/insights", "Insights", "Practical guides from our engineers"),
                   ("/support", "Support", "Help with a system we look after"),
                   ("/contact", "Contact", "Offices, phone and email")]},
    ]


def header(active, data):
    items = []
    for m in mega_menus(data):
        pid = f"mega-{m['key']}"
        img, title, text, href, linktext = m["promo"]
        links = "".join(
            f'<li><a href="{h}"{" aria-current=\"page\"" if active == h else ""}><strong>{t}</strong><span>{d}</span></a></li>'
            for h, t, d in m["links"])
        cur = " is-current" if active.startswith(m["href"]) or (m["key"] == "company" and active in ("/about", "/clients", "/insights", "/support")) else ""
        items.append(f'''<li class="menu__item">
          <button class="menu__trigger{cur}" type="button" aria-expanded="false" aria-controls="{pid}" data-mega>{m["label"]}</button>
          <div class="mega" id="{pid}" hidden>
            <div class="container mega__inner">
              <div class="mega__promo">
                <img src="{IMG}{img}" alt="" width="352" height="440" loading="lazy" decoding="async">
                <div><h2>{title}</h2><p>{text}</p><a class="text-link" href="{href}">{linktext}</a></div>
              </div>
              <ul class="mega__links">{links}<li class="mega__all"><a href="{href}"><strong>{linktext}</strong></a></li></ul>
            </div>
          </div>
        </li>''')
    def cur(h):
        return ' aria-current="page"' if active == h else ""
    contact_cur = cur("/contact")
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="/">{LOGO}</a>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul class="menu">
        {items[0]}
        <li class="menu__item"><a class="menu__link" href="/spaces"{cur("/spaces")}>Spaces</a></li>
        {"".join(items[1:3])}
        <li class="menu__item"><a class="menu__link" href="/partners"{cur("/partners")}>Partners</a></li>
        {items[3]}
        <li class="menu__item"><a class="menu__link" href="/contact"{contact_cur}>Contact</a></li>
        <li class="menu__item menu__cta"><a class="btn btn--primary" href="/request-demo">Request a demo</a></li>
      </ul>
    </nav>
    <a class="btn btn--primary header-cta" href="/request-demo">Request a demo</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" data-nav-toggle>
      <span class="nav-toggle__bars" aria-hidden="true"></span><span data-nav-label>Menu</span>
    </button>
  </div>
</header>'''


def footer(data):
    sol = "".join(f'<li><a href="/solutions/{x["slug"]}">{x["title"]}</a></li>' for x in data.SOLUTIONS)
    srv = "".join(f'<li><a href="/services/{x["slug"]}">{x["title"]}</a></li>' for x in data.SERVICES)
    ind = "".join(f'<li><a href="/industries/{x["slug"]}">{x["title"]}</a></li>' for x in data.INDUSTRIES)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="brand" href="/">{LOGO_FULL}</a>
        <address>
          <strong>ZeroMiles Technologies Services Pvt. Ltd.</strong><br>
          Head office: 308, Concorde Premises, Plot 66A, Sector 11, CBD Belapur, Navi Mumbai, Maharashtra 400614
        </address>
        <address>
          <a href="tel:+917718821882">+91 77188 21882</a><br>
          <a href="mailto:sales@zeromiles.net.in">sales@zeromiles.net.in</a><br>
          <a href="mailto:support@zeromiles.net.in">support@zeromiles.net.in</a>
        </address>
        <p>CIN: {todo("CIN")}<br>GSTIN: {todo("GSTIN")}</p>
      </div>
      <div><h2>Solutions</h2><ul>{sol}</ul></div>
      <div><h2>Services</h2><ul>{srv}</ul></div>
      <div><h2>Industries</h2><ul>{ind}</ul></div>
      <div><h2>Company</h2><ul>
        <li><a href="/about">About</a></li><li><a href="/spaces">Meeting spaces</a></li>
        <li><a href="/partners">Technology partners</a></li><li><a href="/clients">Clients</a></li>
        <li><a href="/insights">Insights</a></li><li><a href="/support">Support</a></li>
        <li><a href="/contact">Contact</a></li><li><a href="/request-demo">Request a demo</a></li>
        <li><a href="https://www.linkedin.com/company/zeromiles-technologies-services-pvt-ltd" rel="noopener">LinkedIn</a></li>
      </ul></div>
    </div>
    <div class="footer-base">
      <p>&copy; <span data-year>2026</span> ZeroMiles Technologies Services Pvt. Ltd. Product names belong to their owners and identify compatible products.</p>
      <ul>
        <li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li><li><a href="/cookies">Cookies</a></li>
        <li><a href="/refunds">Refunds</a></li><li><a href="/accessibility">Accessibility</a></li><li><a href="/data-request">Data requests</a></li>
        <li><button class="linklike" type="button" data-cookie-settings>Cookie settings</button></li>
      </ul>
    </div>
  </div>
</footer>'''


CONSENT = '''<section id="consent" class="consent" aria-labelledby="consent-title" hidden>
  <h2 id="consent-title">Can we count your visit?</h2>
  <p>We'd like to measure page views with Vercel Web Analytics. It sets no cookies and doesn't identify you. It only runs if you accept. <a href="/cookies">Cookie policy</a></p>
  <div class="btn-row">
    <button class="btn btn--outline" type="button" data-consent="reject">Decline</button>
    <button class="btn btn--outline" type="button" data-consent="accept">Accept</button>
  </div>
</section>'''

ORG_JSONLD = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"ZeroMiles Technologies Services Pvt. Ltd.","url":"https://www.zeromiles.net.in/","logo":"https://www.zeromiles.net.in/assets/img/logo-colour-full.png","foundingDate":"2016","email":"sales@zeromiles.net.in","telephone":"+91-7718821882","address":{"@type":"PostalAddress","streetAddress":"308, Concorde Premises, Plot 66A, Sector 11, CBD Belapur","addressLocality":"Navi Mumbai","addressRegion":"Maharashtra","postalCode":"400614","addressCountry":"IN"},"areaServed":"IN","sameAs":["https://www.linkedin.com/company/zeromiles-technologies-services-pvt-ltd"]}</script>'''


def page(*, path, title, description, body, data, overlay=False, noindex=False, og_image="og-image.png", jsonld=""):
    body = re.sub(r"\.(\s*</h[1-3]>)", r"\1", body)  # headings carry no full stop
    canonical = BASE_URL + ("/" if path == "/" else path)
    full_title = title if title.startswith("ZeroMiles") else f"{title} | ZeroMiles"
    robots = '\n  <meta name="robots" content="noindex, follow">' if noindex else ""
    body_cls = ' class="has-overlay-header"' if overlay else ""
    return f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(full_title)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="{canonical}">{robots}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="ZeroMiles">
  <meta property="og:title" content="{escape(full_title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{BASE_URL}{IMG}{og_image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0a0a0a">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/archivo-var-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/styles.css?v={VERSION}">
  <script src="/assets/js/main.js?v={VERSION}" defer></script>{jsonld}
</head>
<body{body_cls}>
{header(path, data)}
<main id="main" tabindex="-1">
{body}
</main>
{footer(data)}
{CONSENT}
</body>
</html>
'''


# ---------------------------------------------------------------------
# Reusable blocks
# ---------------------------------------------------------------------
def video_toggle(vid):
    return (f'<button class="video-toggle" type="button" aria-pressed="false" data-video-toggle="{vid}">'
            f'<span class="video-toggle__icon" aria-hidden="true"></span><span data-video-label>Pause background video</span></button>')


def bg_video(vid, src, poster, parallax="0.25", limit="0.09", extra=""):
    return (f'<video id="{vid}" data-bg-video data-parallax="{parallax}" data-parallax-limit="{limit}"{extra} muted loop playsinline preload="metadata" '
            f'poster="{IMG}{poster}" aria-hidden="true" tabindex="-1"><source src="{VID}{src}" type="video/mp4"></video>')


def bg_image(src, parallax="0.25", eager=False, limit="0.09"):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{IMG}{src}" alt="" width="1600" height="1000" {load} decoding="async" data-parallax="{parallax}" data-parallax-limit="{limit}">'


def crumbs(trail):
    if not trail:
        return ""
    items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in trail)
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}</ol></nav>'


def media_hero(title, text, *, image=None, video=None, trail=None, buttons=None, short=False):
    """Inner-page hero over a photo or a looping video, with parallax."""
    if video:
        vid, src, poster = video
        media = bg_video(vid, src, poster, "0.22")
        controls = f'<div class="hero__controls">{video_toggle(vid)}</div>'
    else:
        media = bg_image(image, "0.22", eager=True)
        controls = ""
    btns = ""
    if buttons:
        btns = '<div class="btn-row">' + "".join(
            f'<a class="btn {cls}" href="{h}">{t}</a>' for h, t, cls in buttons) + "</div>"
    cls = "media-hero media-hero--short" if short else "media-hero"
    return f'''<section class="{cls}">
  <div class="media-hero__media" aria-hidden="true">{media}</div>
  <div class="container media-hero__content">
    {crumbs(trail)}
    <h1>{title}</h1>
    <p>{text}</p>
    {btns}
  </div>
  {controls}
</section>'''


def frame(src, alt, cls="frame", parallax="0.08", eager=False, pos=""):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    alt_attr = f'alt="{escape(alt)}"'
    pcls = f' class="pos-{pos}"' if pos else ""
    return (f'<figure class="{cls}"><img{pcls} src="{IMG}{src}" {alt_attr} width="1280" height="853" {load} decoding="async" '
            f'data-parallax="{parallax}" data-parallax-limit="0.08"></figure>')


def card(href, img, title, text, link_text):
    # The whole card is one link; the visible "link" text is part of its name.
    return (f'<a class="card" href="{href}"><img src="{IMG}{img}" alt="" width="960" height="640" loading="lazy" decoding="async">'
            f'<h3>{title}</h3><p>{text}</p><span class="text-link">{link_text}</span></a>')


def strip(title, names, what, rows=1, link=None, muted=False):
    def track(ns, reverse=False):
        cls = "marquee__item marquee__item--muted" if muted else "marquee__item"
        items = "".join(f'<li class="{cls}">{escape(n)}{SEP_PIN}</li>' for n in ns)
        dup = "".join(f'<li class="{cls}" aria-hidden="true">{escape(n)}{SEP_PIN}</li>' for n in ns)
        tcls = "marquee__track marquee__track--reverse" if reverse else "marquee__track"
        return f'<div class="marquee__viewport"><ul class="{tcls}" aria-label="{escape(title)}">{items}{dup}</ul></div>'
    if rows == 2:
        half = (len(names) + 1) // 2
        body = f'<div class="marquee__rows">{track(names[:half])}{track(names[half:], True)}</div>'
    else:
        body = track(names)
    extra = f'<a class="text-link" href="{link[0]}">{link[1]}</a>' if link else ""
    return f'''<div class="strip marquee" data-marquee>
  <div class="strip__head"><h2>{title}</h2><div class="btn-row">{extra}<button class="marquee__toggle" type="button" data-marquee-toggle data-what="{what}" aria-pressed="false">Pause {what}</button></div></div>
  {body}
</div>'''


def help_block():
    return '''<section class="section section--dark">
  <div class="container help">
    <div>
      <h2>How can we help?</h2>
      <p class="lead">See a system working before you commit, or get help with one we already look after.</p>
    </div>
    <div class="btn-row">
      <a class="btn btn--primary" href="/request-demo">Request a demo</a>
      <a class="btn btn--light" href="/support">Get support</a>
    </div>
  </div>
</section>'''


def related_cards(items, base, img_key="card_img"):
    label = {"/solutions": "See how it works", "/services": "See what's included", "/industries": "See what we set up"}.get(base, "Read more")
    lis = "".join(f'<li>{card(f"{base}/{x["slug"]}", x[img_key], x["title"], x["short"], label)}</li>' for x in items)
    return f'<ul class="cards cards--halves">{lis}</ul>' if len(items) % 2 == 0 else f'<ul class="cards">{lis}</ul>'


# ---------------------------------------------------------------------
# v4: partner logos and meeting-space tiles
# ---------------------------------------------------------------------
_HERE = os.path.dirname(os.path.abspath(__file__))
_LOGO_MANIFEST = os.path.join(_HERE, "partners-manifest.json")
LOGOS = json.load(open(_LOGO_MANIFEST)) if os.path.exists(_LOGO_MANIFEST) else {}


def partner_logo(slug, name, loading="lazy"):
    """One-colour partner logo, sized so every brand has similar visual weight."""
    m = LOGOS.get(slug)
    if not m:
        return f'<span class="logo-text">{escape(name)}</span>'
    img = (f'<img class="logo" src="{IMG}partners/{m["file"]}" alt="{escape(name) if not m.get("icon") else ""}" '
           f'width="{m["w"]}" height="{m["h"]}" loading="{loading}" decoding="async">')
    if m.get("icon"):
        # Icon-only product marks get their name as visible text
        return f'<span class="logo-lockup">{img}<span class="logo-text">{escape(name)}</span></span>' if name else img
    return img


def logo_grid(slugs, names):
    return '<ul class="logo-grid">' + "".join(f"<li>{partner_logo(s, names[s])}</li>" for s in slugs) + "</ul>"


def logo_strip(title, slugs, names, link=None):
    def items(hidden):
        ah = ' aria-hidden="true"' if hidden else ""
        return "".join(f'<li class="marquee__item marquee__item--logo"{ah}>{partner_logo(s, "" if hidden else names[s])}</li>' for s in slugs)
    extra = f'<a class="text-link" href="{link[0]}">{link[1]}</a>' if link else ""
    return f'''<div class="strip marquee" data-marquee>
  <div class="strip__head"><h2>{title}</h2><div class="btn-row">{extra}<button class="marquee__toggle" type="button" data-marquee-toggle data-what="partner logos" aria-pressed="false">Pause partner logos</button></div></div>
  <div class="marquee__viewport"><ul class="marquee__track marquee__track--logos" aria-label="{escape(title)}">{items(False)}{items(True)}</ul></div>
</div>'''


def space_tile(i, sp):
    """Room-type tile: poster image, video plays on hover, focus or when centred on touch screens."""
    slug = sp["slug"]
    return (f'<a class="space" href="/spaces#{slug}" data-space>'
            f'<video{" class=\"pos-" + sp["pos"] + "\"" if sp.get("pos") else ""} data-tile-video muted loop playsinline preload="none" poster="{IMG}poster-space-{slug}.webp" aria-hidden="true" tabindex="-1">'
            f'<source data-src="{VID}space-{slug}.mp4" type="video/mp4"></video>'
            f'<div class="space__top"><span>{i:02d}</span><span class="space__size">{sp["size"]}</span></div>'
            f'<div><h3>{sp["title"]}</h3><p>{sp["short"]}</p><span class="text-link">See the setup</span></div></a>')
