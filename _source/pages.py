"""Page templates for the ZeroMiles website."""
import re
from html import escape
import data as D
import diagrams as DG
from layout import (page, media_hero, frame, card, strip, help_block, related_cards, bg_video, bg_image,
                    video_toggle, todo, ORG_JSONLD, IMG, VID, VERSION, UPDATED,
                    partner_logo, logo_grid, logo_strip, space_tile)

SOL = {x["slug"]: x for x in D.SOLUTIONS}
SRV = {x["slug"]: x for x in D.SERVICES}
IND = {x["slug"]: x for x in D.INDUSTRIES}


def ticks(items, cols=False):
    cls = "ticks ticks--cols" if cols else "ticks"
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def map_figure(uid):
    return f'''<figure class="map-figure">{DG.india_map(uid)}
      <figcaption><ul class="map-legend"><li><span class="k-pin" aria-hidden="true"></span>Service hub</li><li><span class="k-dot" aria-hidden="true"></span>Other installation towns</li></ul>
      <p class="map-note">Simplified map. Boundaries follow the official position of the Government of India.</p></figcaption></figure>'''


def figures():
    return '<dl class="figures">' + "".join(f"<div><dt>{t}</dt><dd>{v}</dd></div>" for v, t in D.FACTS) + "</dl>"


# ---------------------------------------------------------------------
# Home
# ---------------------------------------------------------------------
def all_partner_slugs():
    seen = []
    for _, _, _, slugs in D.PARTNER_CATS:
        seen += [x for x in slugs if x not in seen]
    return seen


def reel_chapters():
    """Hero reel: one clip per space, SEG seconds each, crossfaded by FADE."""
    seg, fade = D.REEL_SEG, D.REEL_FADE
    return ";".join(f"{i * (seg - fade):.2f}|{sp['title']}" for i, sp in enumerate(D.SPACES))


def visualise_section(img="still-visualise.webp"):
    return f'''<section class="section section--dark" id="visualise">
  <div class="container visualise">
    {frame(img, "Meeting room with a large wall display, a presenter and a team at the table", "frame", "0.08")}
    <div>
      <h2>See your room before we design it.</h2>
      <p class="lead gap-top">Neat Workspace Designer is a free 3D planner from Neat. Pick a room type and size, then preview what the camera sees and how far the microphones reach.</p>
      <ol>
        <li>Choose a room type and size</li>
        <li>Place the devices and check camera and audio coverage</li>
        <li>Send us the layout, and we design and price the full room</li>
      </ol>
      <div class="btn-row">
        <a class="btn btn--light btn--external" href="https://neat.no/workspace-designer" target="_blank" rel="noopener">Open Neat Workspace Designer<span class="visually-hidden"> (opens in a new tab)</span></a>
        <a class="btn btn--primary" href="/request-demo">Request a demo</a>
      </div>
      <p class="note">Neat Workspace Designer runs on Neat's website, under Neat's own terms and privacy policy.</p>
    </div>
  </div>
</section>'''


def partner_index():
    items = "".join(f'<li><a href="/partners#{k}">{t}<span>{len(sl):02d}</span></a></li>' for k, t, _, sl in D.PARTNER_CATS)
    return f'<ul class="partner-index">{items}</ul>'


def home(articles):
    dbm = "".join(f'''<li class="dbm__item">
      {frame(img, alt, "frame frame--wide")}
      <div><span class="dbm__step">{i:02d} {step}</span><h3>{title}</h3><p>{text}</p><a class="text-link" href="{href}">{link}</a></div>
    </li>''' for i, (step, title, text, img, alt, href, link) in enumerate(D.DBM, 1))

    services = "".join(f'<li>{card("/services/" + s["slug"], s["card_img"], s["title"], s["short"], "See what\'s included")}</li>' for s in D.SERVICES)
    posts = "".join(post_card(a) for a in articles)
    tiles = "".join(f"<li>{space_tile(i, sp)}</li>" for i, sp in enumerate(D.SPACES, 1))
    partners = all_partner_slugs()
    first = D.SPACES[0]["title"]

    body = f'''<section class="hero">
  <div class="hero__media" aria-hidden="true">{bg_video("v-hero", "hero.mp4", "poster-hero.webp", "0.2", extra=f' data-chapters="{reel_chapters()}"')}</div>
  <div class="container hero__content">
    <h1 class="hero__title">Every room, zero miles apart.</h1>
    <p class="hero__sub">ZeroMiles designs, installs and supports video conferencing, business phone systems, contact centres and meeting-room AV for enterprises across India.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="/request-demo">Request a demo</a>
      <a class="btn btn--light" href="/spaces">Explore meeting spaces</a>
    </div>
  </div>
  <div class="reel">
    <p class="reel__now" aria-hidden="true"><span class="reel__count" data-reel-count>01 / {len(D.SPACES):02d}</span><span class="reel__bar"><span data-reel-bar></span></span><span class="reel__label" data-reel-label>{first}</span></p>
    <div class="hero__controls">{video_toggle("v-hero")}</div>
  </div>
</section>

<section class="section intro" id="who-we-are">
  <div class="container">
    <div class="head-row">
      <div>
        <h2>One integrator for every room you meet in.</h2>
        <p class="lead">Since 2016 we have designed, built and run the systems Indian enterprises use to meet, call and serve customers. As an official partner of {len(partners)} technology brands, we start from your rooms and the equipment you already own, then pick what fits.</p>
      </div>
      <a class="text-link" href="/about">About ZeroMiles</a>
    </div>
    <div class="trio">
      {frame("still-display-wall.webp", "Team meeting in a room with a wall of displays", "frame", "0.12")}
      {frame("still-video-call.webp", "Person on a video call at a meeting-room desk", "frame", "0.04", pos="right")}
      {frame("still-team-table.webp", "Four colleagues in a meeting around a table", "frame", "0.1")}
    </div>
  </div>
</section>

<section class="section section--dark" id="spaces">
  <div class="container">
    <div class="head-row">
      <div><h2>From a two-seat pod to a full auditorium.</h2><p class="lead">Six kinds of space we design, build and support. Hover over a space to see it.</p></div>
      <a class="text-link" href="/spaces">All meeting spaces</a>
    </div>
    <ul class="spaces">{tiles}</ul>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="head-row"><h2>From the first survey to the hundredth support call.</h2></div>
    <ol class="dbm">{dbm}</ol>
  </div>
</section>

{visualise_section()}

<section class="section" id="partners">
  <div class="container">
    <div class="head-row">
      <div><h2>Official partner of the brands your rooms run on.</h2><p class="lead">Video, voice, audio, control, displays and LED, from {len(partners)} technology partners.</p></div>
      <a class="text-link" href="/partners">All partners</a>
    </div>
    {logo_strip("Technology partners", partners, D.PARTNERS)}
    {partner_index()}
  </div>
</section>

<section class="section section--white">
  <div class="container">
    <div class="head-row">
      <div><h2>Keeping your teams connected.</h2><p class="lead">Five ways to work with us, from a single room to a nationwide estate.</p></div>
      <a class="text-link" href="/services">All services</a>
    </div>
    <ul class="cards cards--feature">{services}</ul>
  </div>
</section>

<section class="section--tight">
  <div class="container">{strip("Trusted by teams at", D.CLIENTS, "client list", link=("/clients", "Clients by sector"))}</div>
</section>

<section class="band band--map">
  <div class="band__media" aria-hidden="true">{bg_video("v-band", "band-city.mp4", "poster-band-city.webp", "0.3", "0.16")}</div>
  <div class="container band__content band__grid">
    <div>
      <h2>Engineers in eight cities. Installations in more than fifty.</h2>
      <p>Service hubs in {", ".join(D.HUBS[:-1])} and {D.HUBS[-1]}, with remote support from our Centre of Excellence in Mumbai.</p>
      {figures()}
      <div class="btn-row"><a class="btn btn--light" href="/about#coverage">See where we work</a></div>
    </div>
    {map_figure("map-home")}
  </div>
  <div class="hero__controls">{video_toggle("v-band")}</div>
</section>

<section class="section">
  <div class="container">
    <div class="head-row"><h2>Insights</h2><a class="text-link" href="/insights">View all</a></div>
    <ul class="posts">{posts}</ul>
  </div>
</section>

{help_block()}'''
    return page(path="/", title="ZeroMiles | Video, voice and meeting-room systems for Indian enterprises",
                description="ZeroMiles designs, installs and supports video conferencing, unified communications, contact centres and meeting-room AV for enterprises across India. Official partner of leading collaboration brands, since 2016.",
                body=body, data=D, overlay=True, jsonld="\n  " + ORG_JSONLD)


# ---------------------------------------------------------------------
# v4: Spaces and Partners
# ---------------------------------------------------------------------
def spaces_page():
    jump = "".join(f'<li><a href="#{sp["slug"]}">{sp["title"]}</a></li>' for sp in D.SPACES)
    rows = ""
    for i, sp in enumerate(D.SPACES, 1):
        facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in sp["facts"])
        brands = "".join(f"<li>{D.PARTNERS[b]}</li>" for b in sp["brands"])
        rows += f'''<li class="space-row" id="{sp["slug"]}">
      <figure class="frame"><video data-row-video muted loop playsinline preload="none" poster="{IMG}poster-space-{sp["slug"]}.webp" aria-hidden="true" tabindex="-1"><source data-src="{VID}space-{sp["slug"]}.mp4" type="video/mp4"></video></figure>
      <div>
        <span class="dbm__step">{i:02d} &nbsp; {sp["size"]}</span>
        <h2>{sp["title"]}</h2>
        <p class="lead">{sp["lead"]}</p>
        <dl class="facts">{facts}</dl>
        <p class="muted gap-top">Typical brands</p>
        <ul class="chips" aria-label="Typical brands for a {sp["title"].lower()}">{brands}</ul>
        <p class="gap-top"><a class="text-link" href="/request-demo?topic=space-{sp["slug"]}">Ask about a {sp["title"].lower()}</a></p>
      </div>
    </li>'''
    body = media_hero("Meeting spaces.", "From a two-person pod to a full auditorium: what each space needs, and how we build it.",
                      video=("v-spaces", "hero.mp4", "poster-hero.webp"), trail=[("/", "Home")],
                      buttons=[("/request-demo", "Request a demo", "btn--primary")]) + f'''
<nav class="jump-bar" aria-label="Spaces on this page">
  <div class="container" ><ul class="jump">{jump}<li><button class="marquee__toggle" type="button" data-row-videos-toggle aria-pressed="false">Pause videos</button></li></ul></div>
</nav>
<section class="section">
  <div class="container"><ol class="space-rows">{rows}</ol>
    <p class="muted gap-top-lg">Sizes and equipment are typical starting points. Every room is designed after a site survey, and brand choices depend on your platforms and budget.</p>
  </div>
</section>
{visualise_section()}
{help_block()}'''
    return page(path="/spaces", title="Meeting spaces",
                description="Small meeting spaces, huddle rooms, medium meeting rooms, boardrooms, training rooms and auditoriums: what each needs and how ZeroMiles builds it.",
                body=body, data=D)


def partners_page():
    jump = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t, _, _ in D.PARTNER_CATS)
    cats = "".join(f'''<div class="partner-cat" id="{k}">
      <div><h2>{t}</h2><p>{d}</p><span class="partner-cat__count">{len(sl)} partners</span></div>
      {logo_grid(sl, D.PARTNERS)}
    </div>''' for k, t, d, sl in D.PARTNER_CATS)
    n = len(all_partner_slugs())
    body = media_hero("Technology partners.", f"ZeroMiles is an official partner of {n} technology brands, so each room gets the products that suit it rather than the ones we happen to sell.",
                      image="photo-meeting-room-display.webp", trail=[("/", "Home")], short=True) + f'''
<nav class="jump-bar" aria-label="Partner categories"><div class="container"><ul class="jump">{jump}</ul></div></nav>
<section class="section">
  <div class="container">{cats}
    <p class="muted gap-top-lg">Logos and product names are trademarks of their owners and are shown to identify our partnerships. Some brands appear in more than one category.</p>
  </div>
</section>
{visualise_section()}
{help_block()}'''
    return page(path="/partners", title="Technology partners",
                description=f"ZeroMiles is an official partner of {n} brands across video conferencing, unified communications, contact centre, meeting platforms, boardroom automation, displays and LED walls.",
                body=body, data=D)


def post_card(a):
    m = D.ARTICLE_META[a["slug"]]
    return f'''<li><a class="post" href="/insights/{a["slug"]}">
  <div class="post__img"><img src="{IMG}{m["img"]}" alt="" width="960" height="600" loading="lazy" decoding="async"></div>
  <div class="post__meta"><span class="post__tag">{m["tag"]}</span><span>{a["minutes"]} minute read</span></div>
  <h3>{a["title"]}</h3><p>{a["summary"]}</p>
</a></li>'''


# ---------------------------------------------------------------------
# Hubs
# ---------------------------------------------------------------------
def solutions_hub():
    cards = "".join(f'<li>{card("/solutions/" + s["slug"], s["card_img"], s["title"], s["short"], "See how it works")}</li>' for s in D.SOLUTIONS)
    body = media_hero("Systems for how your teams talk.",
                      "Four kinds of system, designed to work together and supported after go-live.",
                      image="still-display-wall.webp", trail=[("/", "Home")]) + f'''
<section class="section">
  <div class="container"><ul class="cards cards--halves">{cards}</ul></div>
</section>
<section class="section--tight">
  <div class="container">{logo_strip("Technology partners", all_partner_slugs(), D.PARTNERS, link=("/partners", "All partners"))}</div>
</section>
{help_block()}'''
    return page(path="/solutions", title="Solutions",
                description="Video collaboration, unified communications, contact centres and meeting-room AV from ZeroMiles. Cloud, on-premises or hybrid, across all major brands.",
                body=body, data=D)


def services_hub():
    steps = "".join(f"<li><h3>{s}</h3><p>{t}</p></li>" for s, _, t, *_ in D.DBM)
    cards = "".join(f'<li>{card("/services/" + s["slug"], s["card_img"], s["title"], s["short"], "See what's included")}</li>' for s in D.SERVICES)
    body = media_hero("From design to day-to-day support.",
                      "One team plans, installs and runs your systems, so there's no hand-off between vendors when something needs fixing.",
                      image="photo-technician-rack.webp", trail=[("/", "Home")]) + f'''
<section class="section section--white">
  <div class="container">
    <div class="head-row"><h2>Design, build, manage.</h2></div>
    <ol class="steps" style-none>{steps}</ol>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><h2>What we offer</h2></div>
    <ul class="cards cards--feature">{cards}</ul>
  </div>
</section>
{help_block()}'''.replace(" style-none", "").replace('<ol class="steps">', '<ol class="steps steps--three">')
    return page(path="/services", title="Services",
                description="ZeroMiles managed services, system integration, meeting room integration, meeting rooms as a service and large virtual events.",
                body=body, data=D)


def industries_hub():
    cards = "".join(f'<li>{card("/industries/" + s["slug"], s["card_img"], s["title"], s["short"], "See what we set up")}</li>' for s in D.INDUSTRIES)
    body = media_hero("Built around how your sector works.",
                      "The same systems, set up differently for a bank branch, a classroom, a plant floor or a hospital.",
                      image="still-overhead-table.webp", trail=[("/", "Home")]) + f'''
<section class="section">
  <div class="container"><ul class="cards cards--halves">{cards}</ul></div>
</section>
{help_block()}'''
    return page(path="/industries", title="Industries",
                description="Collaboration and communication systems from ZeroMiles for banking and insurance, education, manufacturing and healthcare.",
                body=body, data=D)


# ---------------------------------------------------------------------
# Detail pages
# ---------------------------------------------------------------------
def hero_for(item, trail, buttons):
    h = item.get("hero") or {"image": item.get("hero_img")}
    if "video" in h:
        return media_hero(item["title"] + ".", item["lead"], video=h["video"], trail=trail, buttons=buttons)
    return media_hero(item["title"] + ".", item["lead"], image=h["image"], trail=trail, buttons=buttons)


def solution_page(s):
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in s["setups"])
    cats = [c for c in D.PARTNER_CATS if c[0] in D.SOLUTION_PARTNERS[s["slug"]]]
    slugs = []
    for c in cats:
        slugs += [x for x in c[3] if x not in slugs]
    inds = [IND[k] for k in s["industries"]]
    others = [x for x in D.SOLUTIONS if x["slug"] != s["slug"]]
    body = hero_for(s, [("/", "Home"), ("/solutions", "Solutions")],
                    [(f"/request-demo?topic={s['slug']}", "Request a demo", "btn--primary")]) + f'''
<section class="section section--white">
  <div class="container split">
    <div class="sticky"><h2>What you get</h2><p class="lead gap-top">{s["short"]}</p></div>
    <div>{ticks(s["points"])}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><div><h2>{DG.TITLES[s["slug"]][0]}</h2><p class="lead">{DG.TITLES[s["slug"]][1]}</p></div></div>
    <figure class="diagram-figure"><div class="diagram-scroll" tabindex="0" role="region" aria-label="{DG.TITLES[s["slug"]][0]}, diagram">{DG.DIAGRAMS[s["slug"]]()}</div><p class="diagram-hint">Scroll sideways to see the whole diagram.</p><figcaption>{DG.TITLES[s["slug"]][2]}</figcaption></figure>
  </div>
</section>
<section class="section section--white">
  <div class="container split split--even">
    {frame(s["photo"][0], s["photo"][1], "frame frame--wide", "0.1")}
    <div>
      <h2>Typical setups</h2>
      <div class="table-scroll gap-top"><table class="specs"><caption class="visually-hidden">Typical {s["title"].lower()} setups</caption><tbody>{rows}</tbody></table></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><div><h2>Partners for {s["title"].lower()}</h2><p class="lead">{" and ".join(c[1].lower() for c in cats).capitalize()}.</p></div><a class="text-link" href="/partners">All partners</a></div>
    {logo_grid(slugs, D.PARTNERS)}
    <p class="muted gap-top">Logos are trademarks of their owners. We choose brands to fit each design and reuse existing equipment where it still performs.</p>
  </div>
</section>
<section class="section section--white">
  <div class="container">
    <div class="head-row"><h2>Where it's used</h2><a class="text-link" href="/industries">All industries</a></div>
    {related_cards(inds, "/industries") if len(inds) != 3 else '<ul class="cards">' + "".join(f'<li>{card("/industries/" + i["slug"], i["card_img"], i["title"], i["short"], "See what we set up")}</li>' for i in inds) + "</ul>"}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><h2>Other solutions</h2></div>
    <ul class="cards">{"".join(f'<li>{card("/solutions/" + o["slug"], o["card_img"], o["title"], o["short"], "See how it works")}</li>' for o in others)}</ul>
  </div>
</section>
{help_block()}'''
    return page(path=f"/solutions/{s['slug']}", title=s["title"], description=s["lead"], body=body, data=D)


def service_page(s):
    how = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in s["how"])
    others = [x for x in D.SERVICES if x["slug"] != s["slug"]]
    body = hero_for(s, [("/", "Home"), ("/services", "Services")],
                    [(f"/request-demo?topic={s['slug']}", "Request a demo", "btn--primary")]) + f'''
<section class="section section--white">
  <div class="container split split--even">
    <div><h2>What's included</h2><div class="gap-top">{ticks(s["points"])}</div></div>
    {frame(s["photo"][0], s["photo"][1], "frame frame--wide", "0.1")}
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><h2>How it works</h2></div>
    <ol class="steps">{how}</ol>
  </div>
</section>
<section class="section section--white">
  <div class="container">
    <div class="head-row"><h2>Other services</h2><a class="text-link" href="/services">All services</a></div>
    <ul class="cards cards--halves">{"".join(f'<li>{card("/services/" + o["slug"], o["card_img"], o["title"], o["short"], "See what's included")}</li>' for o in others)}</ul>
  </div>
</section>
{help_block()}'''
    return page(path=f"/services/{s['slug']}", title=s["title"], description=s["lead"], body=body, data=D)


def industry_page(s):
    sols = [SOL[k] for k in s["solutions"]]
    body = hero_for(s, [("/", "Home"), ("/industries", "Industries")],
                    [(f"/request-demo?topic={s['slug']}", "Request a demo", "btn--primary")]) + f'''
<section class="section section--white">
  <div class="container split split--even">
    {frame(s["photo"][0], s["photo"][1], "frame frame--wide", "0.1")}
    <div><h2>What we set up</h2><div class="gap-top">{ticks(s["points"])}</div></div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><h2>Solutions for {s["title"].lower()}</h2><a class="text-link" href="/solutions">All solutions</a></div>
    <ul class="cards{" cards--halves" if len(sols) % 2 == 0 else ""}">{"".join(f'<li>{card("/solutions/" + o["slug"], o["card_img"], o["title"], o["short"], "See how it works")}</li>' for o in sols)}</ul>
  </div>
</section>
<section class="section--tight section--white">
  <div class="container">{strip("Trusted by teams at", D.CLIENTS, "client list", link=("/clients", "Clients by sector"))}</div>
</section>
{help_block()}'''
    return page(path=f"/industries/{s['slug']}", title=s["title"], description=s["lead"], body=body, data=D)


# ---------------------------------------------------------------------
# Company pages
# ---------------------------------------------------------------------
def clients():
    sectors = [
        ("Financial services and insurance", ["Stock Holding Corporation", "ICICI Prudential", "Future Generali"]),
        ("Manufacturing and industry", ["Pidilite", "JSW Group", "Bajaj Electricals", "Tata Motors"]),
        ("Healthcare and pharma", ["Cipla"]),
        ("Energy and public sector", ["Mahanagar Gas", "Cotton Corporation of India"]),
        ("Media and professional services", ["Sony Pictures", "Adfactors PR", "Luthra &amp; Luthra", "Nelson Global India"]),
        ("Education", ["HR College"]),
    ]
    groups = "".join(f'<div class="group"><h3>{t}</h3><ul>{"".join(f"<li>{n}</li>" for n in ns)}</ul></div>' for t, ns in sectors)
    body = media_hero("Our clients", "ZeroMiles has worked with more than 1000 organisations across India. Here are some of them.",
                      image="photo-office-tower-night.webp", trail=[("/", "Home")], short=True) + f'''
<section class="section--tight section--white">
  <div class="container">{strip("Trusted by teams at", D.CLIENTS, "client list", rows=2)}</div>
</section>
<section class="section">
  <div class="container">
    <div class="head-row"><h2>By sector</h2></div>
    <div class="grid-3">{groups}</div>
    <p class="muted gap-top-lg">Client names are shown with permission.</p>
  </div>
</section>
<section class="section section--white section--rule">
  <div class="container help">
    <div><h2>Want to talk to a client in your sector?</h2><p class="lead">Ask for a reference call when you request a demo.</p></div>
    <div class="btn-row"><a class="btn btn--primary" href="/request-demo">Request a demo</a></div>
  </div>
</section>'''
    return page(path="/clients", title="Clients", description="Organisations that use ZeroMiles for video, voice, contact centre and meeting-room systems, grouped by sector.",
                body=body, data=D)


def about():
    values = [("Customer centricity", "Your needs and constraints shape the design, not our product list."),
              ("Integrity and accountability", "We own our commitments and say so early when something changes."),
              ("Create happiness", "We look after our people, because they look after your systems."),
              ("Excellence, innovation and simplicity", "We keep questioning a design until each part earns its place."),
              ("Think big, deliver results", "We set clear dates and hold ourselves to them.")]
    vals = "".join(f'<div class="group"><h3>{t}</h3><p>{d}</p></div>' for t, d in values)
    zones = [("North", "Delhi, Noida, Gurugram, Varanasi, Haridwar, Baddi, Rudrapur, Barabanki"),
             ("East", "Kolkata, Durgapur, Jamshedpur"), ("Central", "Bhopal, Indore"),
             ("South", "Hyderabad, Chennai, Bengaluru, Coimbatore, Thiruvananthapuram"),
             ("West", "Mumbai, Mahad, Daman, Pune, Nashik, Nagpur, Kolhapur, Goa, Ahmedabad, Gir, Ranavav, Bharuch, Barmer, Aurangabad")]
    rows = "".join(f'<tr><th scope="row">{z}</th><td>{c}</td></tr>' for z, c in zones)
    body = media_hero("A collaboration integrator since 2016.", "Our aim is to make enterprise collaboration simple.",
                      image="still-team-table.webp", trail=[("/", "Home")]) + f'''
<section class="section section--white">
  <div class="container split split--even">
    <div>
      <h2>Who we are</h2>
      <div class="gap-top">
        <p>ZeroMiles is a NASSCOM-incubated company, founded in 2016 by engineers with long experience designing, deploying and maintaining collaboration and unified communications systems.</p>
        <p>We don't push a single manufacturer. Each design blends the products that fit the job, protects what you have already invested in, and connects on-premises systems with cloud services so people can meet from any place and any device.</p>
        <p>As your needs change, our services scale up or down in users, features and locations.</p>
      </div>
    </div>
    {frame("photo-meeting-room-long.webp", "Long meeting room with a glass wall and city view", "frame frame--wide", "0.1")}
  </div>
</section>
<section class="band band--map" id="coverage">
  <div class="band__media" aria-hidden="true">{bg_video("v-band", "band-city.mp4", "poster-band-city.webp", "0.3", "0.16")}</div>
  <div class="container band__content band__grid">
    <div><h2>Engineers in eight cities</h2><p>Service hubs in {", ".join(D.HUBS[:-1])} and {D.HUBS[-1]}, with installations in more than 50 cities and towns.</p>{figures()}</div>
    {map_figure("map-about")}
  </div>
  <div class="hero__controls">{video_toggle("v-band")}</div>
</section>
<section class="section">
  <div class="container"><div class="head-row"><h2>What we value</h2></div><div class="grid-3">{vals}</div></div>
</section>
<section class="section section--white" id="towns">
  <div class="container split">
    <div class="sticky"><h2>Towns we have worked in</h2><p class="lead gap-top">Service hubs in {", ".join(D.HUBS[:-1])} and {D.HUBS[-1]}, with installations in more than 50 cities and towns.</p></div>
    <div class="table-scroll"><table class="specs"><caption class="visually-hidden">Cities with ZeroMiles installations, by zone</caption><tbody>{rows}</tbody></table></div>
  </div>
</section>
{help_block()}'''
    return page(path="/about", title="About", description="ZeroMiles is a NASSCOM-incubated collaboration integrator founded in 2016, with service hubs in eight Indian cities.",
                body=body, data=D)


def contact():
    body = media_hero("Contact us.", "Talk to sales, get help with a system, or visit our office in Navi Mumbai.",
                      image="photo-city-light-trails.webp", trail=[("/", "Home")], short=True) + f'''
<section class="section section--white">
  <div class="container grid-3">
    <div class="group"><h3>Sales</h3><p>New systems, demos and quotes.</p><p class="gap-top"><a href="mailto:sales@zeromiles.net.in">sales@zeromiles.net.in</a><br><a href="tel:+917718821882">+91 77188 21882</a></p><p class="gap-top"><a class="text-link" href="/request-demo">Request a demo</a></p></div>
    <div class="group"><h3>Support</h3><p>Help with a system we installed or look after.</p><p class="gap-top"><a href="mailto:support@zeromiles.net.in">support@zeromiles.net.in</a></p><p class="gap-top"><a class="text-link" href="/support">How to get support</a></p></div>
    <div class="group"><h3>Other enquiries</h3><ul class="gap-top">
      <li>Careers: <a href="mailto:hr@zeromiles.net.in">hr@zeromiles.net.in</a></li>
      <li>Investors: <a href="mailto:investor@zeromiles.net.in">investor@zeromiles.net.in</a></li>
      <li>Press: <a href="mailto:media@zeromiles.net.in">media@zeromiles.net.in</a></li>
      <li>Privacy: {todo("privacy contact email")}</li></ul></div>
  </div>
</section>
<section class="section">
  <div class="container split split--even">
    <div class="grid-2">
      <div class="group"><h3>Head office</h3><address>ZeroMiles Technologies Services Pvt. Ltd.<br>308, Concorde Premises, Plot 66A, Sector 11, CBD Belapur, Navi Mumbai, Maharashtra 400614</address>
        <p class="gap-top"><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query=Concorde+Premises+Sector+11+CBD+Belapur+Navi+Mumbai" rel="noopener">Get directions</a></p></div>
      <div class="group"><h3>Registered office</h3><address>804, Punit Tower 2, Sector 11, CBD Belapur, Navi Mumbai 400614</address></div>
      <div class="group"><h3>Office hours</h3><p>{todo("days and hours, for example Monday to Saturday, 9:30 am to 6:30 pm")}</p></div>
      <div class="group"><h3>Service hubs</h3><p>{", ".join(D.HUBS)}</p></div>
    </div>
    {frame("photo-office-tower-night.webp", "Office tower with lit windows at night", "frame frame--wide", "0.1")}
  </div>
</section>'''
    return page(path="/contact", title="Contact", description="Contact ZeroMiles sales and support, or visit our head office in CBD Belapur, Navi Mumbai.",
                body=body, data=D)


def support():
    body = media_hero("Support.", "Help with a video, voice, contact centre or AV system that ZeroMiles installed or looks after.",
                      image="photo-data-centre.webp", trail=[("/", "Home")], short=True) + f'''
<section class="section section--white">
  <div class="container split">
    <div class="sticky">
      <h2>Raise a support request</h2>
      <p class="lead gap-top">Email is the fastest way to log a ticket.</p>
      <div class="btn-row gap-top"><a class="btn btn--primary" href="mailto:support@zeromiles.net.in?subject=Support%20request">Email support</a><a class="btn btn--outline" href="tel:+917718821882">Call +91 77188 21882</a></div>
    </div>
    <div>
      <h3>Include these details</h3>
      <div class="gap-top">{ticks(["Your customer ID, if you have one", "Company name and site or city", "Room name or device, and what is going wrong", "When it started, and whether it affects one room or many", "A contact number for the engineer"])}</div>
      <h3 class="gap-top-lg">Response times</h3>
      <p class="gap-top muted">Response and fix times depend on your support plan (8×5, 8×6 or 24×7×365). They are set out in your contract. {todo("publish standard response times per plan, if the client wants them public")}</p>
      <h3 class="gap-top-lg">Not a customer yet?</h3>
      <p class="gap-top muted">See our <a href="/services/managed-services">managed services</a>, or <a href="/request-demo?topic=managed-services">ask about a support plan</a>.</p>
    </div>
  </div>
</section>'''
    return page(path="/support", title="Support", description="How to get help from ZeroMiles with a system we installed or look after.",
                body=body, data=D)


# ---------------------------------------------------------------------
# Forms
# ---------------------------------------------------------------------
def hidden_fields(subject):
    return f'''<input type="hidden" name="access_key" value="YOUR_WEB3FORMS_ACCESS_KEY">
      <input type="hidden" name="subject" value="{subject}">
      <input type="hidden" name="from_name" value="ZeroMiles website">
      <input type="hidden" name="consent_policy_version" value="privacy-{VERSION}">
      <input type="hidden" name="consent_recorded_at" value="">
      <input type="checkbox" name="botcheck" class="trap" tabindex="-1" autocomplete="off" aria-hidden="true">'''


def field(fid, name, label, kind="text", required=True, auto="", maxlen=120, hint="", extra="", dlabel=""):
    opt = "" if required else ' <span class="opt">(optional)</span>'
    req = " required" if required else ""
    desc = (f"{fid}-hint " if hint else "") + f"{fid}-error"
    hint_html = f'<p class="field__hint" id="{fid}-hint">{hint}</p>' if hint else ""
    ac = f' autocomplete="{auto}"' if auto else ""
    dl = f' data-label="{dlabel}"' if dlabel else ""
    if kind == "textarea":
        ctl = f'<textarea id="{fid}" name="{name}" maxlength="{maxlen}"{req}{dl} aria-describedby="{desc}"></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{name}" type="{kind}"{ac}{req} maxlength="{maxlen}"{dl}{extra} aria-describedby="{desc}">'
    return f'<div class="field"><label for="{fid}">{label}{opt}</label>{ctl}{hint_html}<p class="field__error" id="{fid}-error"></p></div>'


def consent_box(fid, text):
    return f'''<div class="field"><label class="check" for="{fid}"><input id="{fid}" name="consent" type="checkbox" value="yes" required aria-describedby="{fid}-error"><span>{text}</span></label><p class="field__error" id="{fid}-error"></p></div>'''


def request_demo():
    def group(label, items, fmt=lambda x: x["title"], prefix=""):
        inner = "".join(f'<option data-key="{prefix}{x["slug"]}">{fmt(x)}</option>' for x in items)
        return f'<optgroup label="{label}">{inner}</optgroup>'
    options = (group("Solutions", D.SOLUTIONS) + group("Meeting spaces", D.SPACES, prefix="space-") + group("Services", D.SERVICES)
               + group("For my sector", D.INDUSTRIES, lambda x: f"Ideas for {x['title'].lower()}")
               + '<option data-key="unsure">Not sure yet</option>')
    body = media_hero("Request a demo.", "Tell us what you'd like to see. A solutions engineer will reply by email to set a time.",
                      image="still-meeting-room.webp", trail=[("/", "Home")], short=True) + f'''
<section class="section section--white">
  <div class="container split">
    <form class="form" data-web3form data-success="Request sent. A solutions engineer will reply by email." action="https://api.web3forms.com/submit" method="POST">
      {hidden_fields("Demo request from zeromiles.net.in")}
      <div class="form__row">{field("name", "name", "Full name", auto="name", maxlen=100, dlabel="your name")}{field("email", "email", "Work email", "email", auto="email", maxlen=150, dlabel="your work email")}</div>
      <div class="form__row">{field("company", "company", "Company", auto="organization", dlabel="your company name")}{field("city", "city", "City", auto="address-level2", maxlen=80, dlabel="your city")}</div>
      <div class="form__row">
        {field("phone", "phone", "Phone", "tel", required=False, auto="tel", maxlen=20, hint="Only if you'd prefer a call to an email.", extra=' pattern="[0-9+()\\-\\s]{7,20}" data-pattern-msg="Use digits, spaces, + or brackets only."')}
        <div class="field"><label for="interest">What would you like to see?</label>
          <select id="interest" name="interest" required data-prefill data-label="what you'd like to see" aria-describedby="interest-error"><option value="">Choose one</option>{options}</select>
          <p class="field__error" id="interest-error"></p></div>
      </div>
      {field("message", "message", "Anything we should know?", "textarea", required=False, maxlen=1000, hint="For example: number of rooms, platforms you use, or a deadline. Please don't include personal or sensitive details.")}
      {consent_box("demo-consent", 'I am 18 or older, and I agree that ZeroMiles may use these details to reply to this request, as set out in the <a href="/privacy">privacy policy</a>.')}
      <div><button class="btn btn--primary" type="submit">Send request</button><p class="form-status gap-top" data-form-status role="status" aria-live="polite"></p></div>
    </form>
    <aside class="panel" aria-labelledby="next-h">
      <h2 id="next-h" class="h3-size">What happens next</h2>
      <ol class="steps steps--stack gap-top">
        <li><h3>We reply by email</h3><p>A solutions engineer confirms what you want to see.</p></li>
        <li><h3>We agree a time</h3><p>At our office, at yours, or on a video call.</p></li>
        <li><h3>You see it working</h3><p>On the platforms you already use.</p></li>
      </ol>
      <p class="muted gap-top">Prefer to write directly? <a href="mailto:sales@zeromiles.net.in">sales@zeromiles.net.in</a> or <a href="tel:+917718821882">+91 77188 21882</a>.</p>
    </aside>
  </div>
</section>'''
    return page(path="/request-demo", title="Request a demo",
                description="Request a ZeroMiles demo of video collaboration, unified communications, contact centre or meeting-room systems.",
                body=body, data=D)


def data_request():
    body = media_hero("Data requests.", "Ask to see, correct or delete the personal data ZeroMiles holds about you, or withdraw your consent.",
                      image="photo-patch-cables.webp", trail=[("/", "Home"), ("/privacy", "Privacy")], short=True) + f'''
<section class="section section--white">
  <div class="container split">
    <form class="form" data-web3form data-success="Request received. We will confirm your identity by email and then act on it." action="https://api.web3forms.com/submit" method="POST">
      {hidden_fields("Personal data request from zeromiles.net.in")}
      <div class="form__row">{field("dr-name", "name", "Full name", auto="name", maxlen=100, dlabel="your name")}{field("dr-email", "email", "Email you used with us", "email", auto="email", maxlen=150, dlabel="your email")}</div>
      <div class="field"><label for="dr-type">What would you like us to do?</label>
        <select id="dr-type" name="request_type" required data-label="the type of request" aria-describedby="dr-type-error"><option value="">Choose one</option>
        <option>Delete my data</option><option>Send me a summary of my data</option><option>Correct or update my data</option>
        <option>Withdraw my consent</option><option>Nominate someone to act for me</option><option>Raise a grievance</option></select>
        <p class="field__error" id="dr-type-error"></p></div>
      {field("dr-details", "details", "Details", "textarea", required=False, maxlen=1500, hint="For example, what needs correcting. Don't send ID documents here; we'll ask if we need them.")}
      {consent_box("dr-consent", 'I am 18 or older, or I am the parent or lawful guardian making this request. I agree that ZeroMiles may use these details to handle this request, as set out in the <a href="/privacy">privacy policy</a>.')}
      <div><button class="btn btn--primary" type="submit">Send data request</button><p class="form-status gap-top" data-form-status role="status" aria-live="polite"></p></div>
    </form>
    <aside class="panel">
      <h2 class="visually-hidden">How it works</h2>
      <ol class="steps steps--stack">
        <li><h3>We confirm it's you</h3><p>We reply to the email address you gave, so no one else can make a request in your name.</p></li>
        <li><h3>We act on it</h3><p>We complete the request, or explain why the law requires us to keep something.</p></li>
        <li><h3>We tell you it's done</h3><p>If you're not satisfied, escalate to our grievance officer and then to the Data Protection Board of India.</p></li>
      </ol>
      <p class="muted gap-top">You can also email {todo("privacy contact email")}.</p>
    </aside>
  </div>
</section>'''
    return page(path="/data-request", title="Data requests", description="Ask ZeroMiles to access, correct or delete your personal data, or withdraw consent.",
                body=body, data=D)


# ---------------------------------------------------------------------
# Insights
# ---------------------------------------------------------------------
def insights_index(articles):
    posts = "".join(post_card(a) for a in articles)
    body = media_hero("Insights.", "Practical notes on meeting rooms, phone systems and events, from the engineers who install them.",
                      image="photo-meeting-room-display.webp", trail=[("/", "Home")], short=True) + f'''
<section class="section section--white"><div class="container"><ul class="posts">{posts}</ul></div></section>
{help_block()}'''
    return page(path="/insights", title="Insights", description="Practical guides from ZeroMiles on meeting rooms, business phone systems, contact centres and virtual events.",
                body=body, data=D)


def article(a, articles):
    m = D.ARTICLE_META[a["slug"]]
    others = "".join(post_card(x) for x in articles if x["slug"] != a["slug"])
    body = media_hero(a["title"], a["summary"], image=m["img"], trail=[("/", "Home"), ("/insights", "Insights")], short=True).replace(
        "</p>\n    \n", f'</p>\n    <p class="meta-line">{m["tag"]}, {a["minutes"]} minute read</p>\n', 1) + f'''
<section class="section section--white"><div class="container"><article class="prose">{a["body"]}</article></div></section>
<section class="section"><div class="container"><div class="head-row"><h2>More insights</h2><a class="text-link" href="/insights">View all</a></div><ul class="posts">{others}</ul></div></section>
{help_block()}'''
    return page(path=f"/insights/{a['slug']}", title=a["title"], description=a["summary"], body=body, data=D,
                noindex=True, og_image="og-image.png")


# ---------------------------------------------------------------------
# Legal
# ---------------------------------------------------------------------
def legal(path, title, intro, toc_html, prose_html, image):
    body = media_hero(title + ".", intro, image=image, trail=[("/", "Home")], short=True) + f'''
<section class="section section--white">
  <div class="container legal-layout">
    <nav class="toc" aria-label="On this page"><h2>On this page</h2>{toc_html}</nav>
    <article class="prose"><p class="meta-line">Last updated {UPDATED}. Version {VERSION}.</p>{prose_html}</article>
  </div>
</section>'''
    return page(path=path, title=title, description=intro, body=body, data=D)


ACCESSIBILITY_SECTIONS = [
    ("commit", "Our commitment", "<p>We want everyone to be able to use this website. We aim to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA.</p>"),
    ("done", "What we have done", '''<ul>
<li>Text and interface colours meet AA contrast ratios, including text over photos and video, which sits on a dark overlay.</li>
<li>Every page works with a keyboard alone, with a visible focus outline and a "Skip to content" link.</li>
<li>The menus open with Enter or Space, close with Escape, and return focus to the menu button.</li>
<li>Pages use headings, landmarks, breadcrumbs and labels that screen readers understand.</li>
<li>Images have text alternatives; decorative images and background videos are hidden from screen readers.</li>
<li>Background videos are muted, have a visible pause button, pause when scrolled out of view, and start paused if your device asks for reduced motion.</li>
<li>The moving client and technology lists have pause buttons, pause on hover or focus, and start paused if your device asks for reduced motion.</li>
<li>Forms have visible labels, explain errors in words, and move focus to the first problem.</li>
<li>Text can be resized to 200% without loss of content.</li>
</ul>'''),
    ("limits", "Known limitations", f'''<ul>
<li>Some photos and videos move at a slightly different speed as you scroll (parallax). This is subtle, but may bother people sensitive to motion. {todo("decide whether to switch parallax off for visitors whose device requests reduced motion; the developer recommends it")}</li>
<li>Background videos have no captions because they have no speech or sound.</li>
<li>Articles in the Insights section are drafts and may change.</li>
</ul>'''),
    ("feedback", "Feedback", '<p>If something on this site is hard to use, email <a href="mailto:support@zeromiles.net.in">support@zeromiles.net.in</a> with the page address and what went wrong. We will reply and, where we can, send you the information in another format.</p>'),
]


def accessibility():
    toc = "<ol>" + "".join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in ACCESSIBILITY_SECTIONS) + "</ol>"
    prose = "".join(f'<h2 id="{i}">{h}</h2>{b}' for i, h, b in ACCESSIBILITY_SECTIONS)
    return legal("/accessibility", "Accessibility statement", "How we make this website usable for everyone, and how to tell us when it isn't.",
                 toc, prose, "photo-classroom-modern.webp")


def not_found():
    body = media_hero("This page isn't here.", "The link may be old, or the address may have a typo.",
                      image="photo-city-light-trails.webp", buttons=[("/", "Go to the home page", "btn--primary"), ("/spaces", "See meeting spaces", "btn--light")])
    return page(path="/404", title="Page not found", description="The page you were looking for could not be found.", body=body, data=D, noindex=True)
