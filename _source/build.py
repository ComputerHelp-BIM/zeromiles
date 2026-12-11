"""Regenerate every page of the ZeroMiles site from the templates.

Usage (from the project root):   python3 _source/build.py
Writes HTML into the project root. Policy text and article bodies live in
_source/content.json; page copy lives in _source/data.py and _source/pages.py.
Only needed for site-wide changes (menu, footer, new pages). Small text edits
can be made directly in the HTML files."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages as P  # noqa: E402
from layout import BASE_URL, VERSION

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
CONTENT = json.load(open(os.path.join(HERE, "content.json"), encoding="utf-8"))


def main():
    articles = CONTENT["articles"]
    pages = {
        "index.html": P.home(articles),
        "solutions.html": P.solutions_hub(),
        "services.html": P.services_hub(),
        "industries.html": P.industries_hub(),
        "clients.html": P.clients(),
        "about.html": P.about(),
        "contact.html": P.contact(),
        "support.html": P.support(),
        "request-demo.html": P.request_demo(),
        "data-request.html": P.data_request(),
        "insights.html": P.insights_index(articles),
        "accessibility.html": P.accessibility(),
        "404.html": P.not_found(),
        "spaces.html": P.spaces_page(),
        "partners.html": P.partners_page(),
    }
    for s in P.D.SOLUTIONS:
        pages[f"solutions/{s['slug']}.html"] = P.solution_page(s)
    for s in P.D.SERVICES:
        pages[f"services/{s['slug']}.html"] = P.service_page(s)
    for s in P.D.INDUSTRIES:
        pages[f"industries/{s['slug']}.html"] = P.industry_page(s)
    for a in articles:
        pages[f"insights/{a['slug']}.html"] = P.article(a, articles)

    legal_imgs = {"privacy": "photo-rack-cabling.webp", "terms": "photo-meeting-room-long.webp",
                  "refunds": "photo-desk-headset.webp", "cookies": "photo-data-centre.webp"}
    titles = {"privacy": "Privacy policy", "terms": "Terms of service", "refunds": "Refund policy", "cookies": "Cookie policy"}
    for key, img in legal_imgs.items():
        c = CONTENT["legal"][key]
        intro, toc, prose = c["intro"], c["toc"], c["prose"]
        pages[f"{key}.html"] = P.legal(f"/{key}", titles[key], intro, toc, prose, img)

    for name, html in pages.items():
        path = os.path.join(OUT, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

    # Sitemap: indexable pages only (draft articles and 404 are noindex)
    indexable = sorted("/" + n[:-5] for n in pages if not n.startswith(("insights/", "404")))
    indexable = ["/" if p == "/index" else p for p in indexable]
    urls = "".join(f"<url><loc>{BASE_URL}{'/' if p == '/' else p}</loc></url>" for p in indexable)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    print(f"v{VERSION}: {len(pages)} pages, {len(indexable)} in sitemap")


if __name__ == "__main__":
    main()
