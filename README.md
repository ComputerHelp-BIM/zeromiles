# ZeroMiles website

Version **4.1.0** · Static HTML, CSS and JavaScript · No build step to deploy · Made for Vercel

**What changed in v4:**
- **Colours:** white pages and black feature bands. Brand red appears only on "Request a demo".
- **Meeting spaces:** a new page and home-page section covering six room types, from a small meeting space to an auditorium, each with its own video. The home hero is a reel through all six.
- **Technology partners:** a new page with official partner logos in seven categories. Logos also appear on the home page and solution pages.
- **Room planning:** a "See your room before we design it" section links to Neat Workspace Designer.
- **4.1:** one muted grade across all imagery, tidier alignment, and motion (page transitions, image wipes, counters, a header that hides on scroll). All of it is switched off for reduced-motion visitors.

See `CHANGELOG.md` for the complete list.

---

## 1. What's in the folder

```
zeromiles-website/
├── index.html                      Home (video hero, map band)
├── solutions.html + solutions/     Hub + 4 pages, each with a system diagram
├── services.html  + services/      Hub + 5 pages
├── industries.html + industries/   Hub + 4 pages
├── spaces.html                     Six meeting-space types, each with a video
├── partners.html                   Partner logos in seven categories
├── clients.html  about.html  contact.html  support.html
├── insights.html + insights/       3 draft articles (noindex until approved)
├── request-demo.html  data-request.html
├── privacy.html  terms.html  cookies.html  refunds.html  accessibility.html  404.html
├── favicon.svg  robots.txt  sitemap.xml
├── vercel.json                     Clean URLs, redirects, security + cache headers
├── .vercelignore                   Keeps _source and docs off the live site
├── package.json  CHANGELOG.md  README.md
├── assets/
│   ├── css/styles.css   js/main.js   fonts/ (Archivo + OFL.txt)
│   ├── img/             Logos, graded photos, video stills and posters, og-image.png
│   │   └── partners/    One-colour partner logos (made by _source/make_logos.py)
│   ├── video/           8 background videos (4.1 MB in total)
│   └── CREDITS.md       Source and licence of every media file
└── _source/                        Not deployed
    ├── build.py         Regenerates every page
    ├── layout.py  pages.py  data.py      Templates and page copy
    ├── diagrams.py  india_map.py         System diagrams and coverage map
    ├── content.json                      Policy text and article bodies
    ├── make_media.py                     Rebuilds all photos, stills and videos
    ├── make_logos.py                     Rebuilds the partner logo set
    ├── partners-manifest.json            Display size of each partner logo
    └── media-manifest.json               Which clip and timestamp each file came from
```


---

## 2. Updating your live site (zeromiles.vercel.app)

The GitHub repository `ComputerHelp-BIM/zeromiles` is connected to Vercel. Every commit to `main` publishes the site within about a minute.

- **Small change:** edit the file on GitHub, then commit to `main`.
- **Bigger change:** create a branch first. Vercel gives the branch its own preview link. When it looks right, merge it into `main`.
- **Undo:** in Vercel, go to Deployments, open the previous deployment and choose Instant Rollback.

**First-time setup**, if needed elsewhere: import the repository in Vercel and choose framework preset **Other**, with no build command and no output directory.

**Domain:** add `www.zeromiles.net.in` and `zeromiles.net.in` in Vercel → Settings → Domains, then add only the DNS records Vercel shows. **Don't touch the MX records**, or email stops working.

---

## 3. Before launch

Search the project for `To confirm`. Each placeholder shows as a yellow highlight on the site.

| # | Item | Where |
|---|------|-------|
| 1 | Web3Forms access key (free at web3forms.com, using sales@zeromiles.net.in) | `request-demo.html`, `data-request.html` |
| 2 | CIN and GSTIN | Footer of every page, `privacy.html` |
| 3 | Grievance officer and privacy email | `privacy.html`, `data-request.html`, `contact.html` |
| 4 | Office hours; support response times (optional) | `contact.html`, `support.html` |
| 5 | Email provider, data retention period | `privacy.html` |
| 6 | Refund terms, "no hidden charges" confirmation, court jurisdiction | `refunds.html`, `terms.html` |
| 7 | Parallax and reduced-motion decision (section 7) | `accessibility.html` |
| 8 | **Official vector logo (SVG)**. The logo files were rebuilt from a 146 px PNG and are sharp at header size; a vector file will be sharper everywhere | `assets/img/logo-*.png` |
| 9 | **Client check of the diagrams** (typical setups, not a promise of specific products) **and of the map** (simplified, following India's official boundaries) | Solution pages, home, About |
| 10 | Approve the Insights drafts, then remove `noindex` | `insights/*.html` |
| 11 | **Lawyer's review of every policy page** | Legal pages |
| 12 | **Extron logo:** extron.com blocks automated downloads, so Extron shows as text. Add the official file and rerun `make_logos.py` | `/partners` |
| 13 | **"ATDSC":** no AV brand by that name was found, so it is not listed. If it means Atdec (display mounts), send a dark version of the logo | `_source/data.py` |
| 14 | **Unilumin:** listed as Unilumin, the LED-wall maker; the list said "Unilumen". Confirm | `/partners` |
| 15 | **Poly:** the 2019 Poly logo is used, as HP publishes no separate HP Poly logo. Confirm, or supply the HP Poly mark | `/partners` |
| 16 | **Partner status:** every brand on `/partners` is described as an official partnership. Confirm each, and that logo use is allowed under each partner programme | `/partners` |

The CIN and GSTIN placeholders repeat on every page. Use find-and-replace across the project, or set them once in `_source/layout.py` and run the generator.

---

## 4. Preview locally

You need Node.js 18 or newer.

```bash
npm run dev        # then open http://localhost:3000
```

---

## 5. Editing

**One page's text:** edit that `.html` file directly.

**Anything repeated or site-wide** (menu, footer, CIN, a new page): edit `_source/` and regenerate. You need Python 3.10 or newer.

```bash
python3 _source/build.py
```

The generator **overwrites the HTML files**. If you edited HTML directly, copy those edits into `_source` first.

| To change | Edit |
|---|---|
| Solution, service and industry text, images, client and technology lists | `_source/data.py` |
| Page layouts and section copy | `_source/pages.py` |
| Header, footer, logo, menus, consent banner | `_source/layout.py` |
| Diagrams and their captions | `_source/diagrams.py` (`TITLES` at the bottom) |
| Map hubs and installation towns | `_source/diagrams.py` (`HUBS`, `INSTALLS`) |
| Partner list and categories | `_source/data.py` (`PARTNERS`, `PARTNER_CATS`) |
| Meeting spaces (text, sizes, typical brands) | `_source/data.py` (`SPACES`) |

**Adding a partner:**
1. Put its logo (SVG preferred) in a folder with the others, and add it to that folder's `sources.json`.
2. Run `python3 _source/make_logos.py --src <that folder> --out assets/img/partners`.
3. Add the brand to `PARTNERS` and to a category in `PARTNER_CATS`.
4. Run the generator.
| Policy text and articles | `_source/content.json` |

**Cache busting:** CSS and JS are cached for a year. When you change them:
- Bump `VERSION` in `_source/layout.py` and regenerate.
- Bump `package.json`.
- Add an entry to `CHANGELOG.md`.

---

## 6. Photos and videos

Everything in `assets/img` and `assets/video` comes from `_source/make_media.py`. It applies one colour grade (slightly lower saturation, shadows tinted toward the brand navy), so all the media look like one set.

```bash
python3 _source/make_media.py --mixkit <folder of Mixkit clips> --photos <folder of original photos> --out assets
```

Missing Mixkit clips download automatically. The original CC0 photos are listed in `assets/CREDITS.md`.

**Replacing with real ZeroMiles footage** is the single biggest credibility gain still available. Two ways to do it:
- Add your files to the script (`VIDEOS`, `STILLS`, `PHOTOS`) so they get the same grade.
- Or drop in finished files with the same names.
  - Videos: muted H.264 MP4, 1280×720, 8–12 seconds, under 2 MB.
  - Each video needs a matching `poster-*.webp`.

**Licences:**
- On Mixkit, use only clips marked **Free License**. Restricted clips are personal-use only.
- Record every new file in `assets/CREDITS.md`.

**Contrast:** white headline text sits on a navy overlay. Every current hero video and photo was measured at its brightest frame; the lowest is 4.85:1, against a 4.5:1 minimum. If you add a much brighter image, check it.

---

## 7. Accessibility (target: WCAG 2.2 AA)

- **Text over media:** headline contrast was measured over every hero video and photo (section 6).
- **Keyboard:**
  - A skip link comes first.
  - Mega menus open with Enter or Space and close with Escape, which returns focus to the button.
  - Focus outlines are visible throughout.
- **Diagrams and the map:** each is an image with a full text description (`title` and `desc`), so screen readers get the same information.
  - On phones, diagrams keep a readable size and scroll sideways.
  - The scroll area can be reached with the keyboard.
- **Background videos:** muted and decorative, each with a pause button. They pause when scrolled out of view and start paused for reduced-motion users.
- **Moving strips:** pause buttons, and they also pause on hover and focus.
- **Forms:** visible labels, error messages in words, and focus moves to the first problem.

**Open decision:** parallax runs for everyone, as requested. The recommendation is one line at the start of `initParallax()` in `assets/js/main.js`:

```js
if (reduceMotion) return;
```

---

## 8. Privacy and third parties

| Third party | When it loads | Cookies |
|---|---|---|
| Vercel (hosting) | Always | None |
| Vercel Web Analytics | Only after Accept | None |
| Web3Forms | Only when a form is sent | None |

Everything else is self-hosted: fonts, images, videos, diagrams, the map, CSS and JS. There are no CDNs, embedded maps or tracking pixels.

- **Browser storage:** one localStorage key, `zm-consent`, which records the analytics choice.
- **No dark patterns:** Accept and Decline are identical in size and style.
- **Security headers:** a strict Content-Security-Policy (no inline scripts or styles; form data can only go to Web3Forms), plus HSTS, `nosniff`, frame blocking and a Permissions-Policy.

---

## 9. Versioning

Semantic versioning, `MAJOR.MINOR.PATCH`:

- **PATCH:** text fixes and placeholder fills
- **MINOR:** a new page or section
- **MAJOR:** a redesign or a change in visual identity

v4.0.0 is a major release because the colour scheme and visual identity changed. Every earlier URL still works; `/spaces` and `/partners` are new.
