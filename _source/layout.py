"""Shared layout for the ZeroMiles v2 static site generator (internal build tool, not deployed)."""
from html import escape

VERSION = "2.0.0"
BASE_URL = "https://www.zeromiles.net.in"
UPDATED = "3 November 2026"
IMG = "/assets/img/"
VID = "/assets/video/"


def todo(text):
    """Visible placeholder the client must replace before launch."""
    return f'<span class="todo">[To confirm: {text}]</span>'


SEP_PIN = ('<svg class="marquee__sep" viewBox="0 0 20 28" aria-hidden="true" focusable="false">'
           '<path d="M10 1.5C5.3 1.5 1.5 5.3 1.5 10c0 6.3 8.5 16 8.5 16s8.5-9.7 8.5-16c0-4.7-3.8-8.5-8.5-8.5z" fill="#d81f27"/>'
           '<circle cx="10" cy="10" r="3" fill="#fff"/></svg>')

LOGO = f'<img class="brand__logo" src="{IMG}zeromiles-logo.png" alt="ZeroMiles home" width="146" height="57">'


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
    contact_cur = ' aria-current="page"' if active == "/contact" else ""
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container site-header__inner">
    <a class="brand" href="/">{LOGO}</a>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul class="menu">
        {"".join(items)}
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
        <a class="brand" href="/">{LOGO}</a>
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
        <li><a href="/about">About</a></li><li><a href="/clients">Clients</a></li>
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

ORG_JSONLD = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"ZeroMiles Technologies Services Pvt. Ltd.","url":"https://www.zeromiles.net.in/","logo":"https://www.zeromiles.net.in/assets/img/zeromiles-logo.png","foundingDate":"2016","email":"sales@zeromiles.net.in","telephone":"+91-7718821882","address":{"@type":"PostalAddress","streetAddress":"308, Concorde Premises, Plot 66A, Sector 11, CBD Belapur","addressLocality":"Navi Mumbai","addressRegion":"Maharashtra","postalCode":"400614","addressCountry":"IN"},"areaServed":"IN","sameAs":["https://www.linkedin.com/company/zeromiles-technologies-services-pvt-ltd"]}</script>'''


def page(*, path, title, description, body, data, overlay=False, noindex=False, og_image="og-image.png", jsonld=""):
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
  <meta name="theme-color" content="#0b0e22">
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


def bg_video(vid, src, poster, parallax="0.25", limit="0.09"):
    return (f'<video id="{vid}" data-bg-video data-parallax="{parallax}" data-parallax-limit="{limit}" muted loop playsinline preload="metadata" '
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
    return '''<section class="section section--white section--rule">
  <div class="container help">
    <div>
      <h2>How can we help?</h2>
      <p class="lead">See a system working before you commit, or get help with one we already look after.</p>
    </div>
    <div class="btn-row">
      <a class="btn btn--primary" href="/request-demo">Request a demo</a>
      <a class="btn btn--outline" href="/support">Get support</a>
    </div>
  </div>
</section>'''


def related_cards(items, base, img_key="card_img"):
    lis = "".join(f'<li>{card(f"{base}/{x["slug"]}", x[img_key], x["title"], x["short"], "Explore")}</li>' for x in items)
    return f'<ul class="cards cards--halves">{lis}</ul>' if len(items) % 2 == 0 else f'<ul class="cards">{lis}</ul>'
