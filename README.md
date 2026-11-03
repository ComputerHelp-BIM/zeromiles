# ZeroMiles website

Version **2.0.0** · Static HTML, CSS and JavaScript · No build step to deploy · Made for Vercel

The layout follows a large AV-integrator structure:
- full-screen video hero
- mega-menu navigation
- Design / Build / Manage rows
- scrolling technology and client strips
- image-led service cards
- a full-width video band
- insight cards
- a "How can we help?" close

Branding uses the ZeroMiles logo colours.

---

## 1. What's in the folder

```
zeromiles-website/
├── index.html                      Home (video hero)
├── solutions.html                  Solutions hub
├── solutions/                      4 pages: video-collaboration, unified-communications,
│                                   contact-centres, collaboration-spaces
├── services.html                   Services hub (Design, build, manage)
├── services/                       5 pages: managed-services, system-integration,
│                                   meeting-room-integration, meeting-rooms-as-a-service,
│                                   collaboration-events
├── industries.html                 Industries hub
├── industries/                     4 pages: banking-financial-services, education,
│                                   manufacturing, healthcare
├── clients.html  about.html  contact.html  support.html
├── insights.html + insights/       3 draft articles (noindex until approved)
├── request-demo.html               Demo form (Web3Forms)
├── data-request.html               Access / correct / delete form (DPDP Act)
├── privacy.html  terms.html  cookies.html  refunds.html  accessibility.html
├── 404.html
├── favicon.svg  robots.txt  sitemap.xml
├── vercel.json                     Clean URLs, redirects, security + cache headers
├── .vercelignore                   Keeps _source and docs off the live site
├── package.json  CHANGELOG.md  README.md
├── assets/
│   ├── css/styles.css              All styles; tokens at the top
│   ├── js/main.js                  Menu, video, parallax, strips, consent, forms
│   ├── fonts/                      Archivo (self-hosted) + OFL.txt
│   ├── img/                        Photos, video stills, logo, og-image.png
│   ├── video/                      hero.mp4, band-city.mp4, 3 page clips (2 MB total)
│   └── CREDITS.md                  Licence record for every photo and video
└── _source/                        Optional page generator (not deployed)
```

Total size is about 5 MB. URLs are clean, for example `/solutions/contact-centres`.

---

## 2. Preview locally

You need Node.js 18 or newer.

```bash
npm run dev
# open http://localhost:3000
```

Don't double-click the `.html` files: the links only work through a server.

---

## 3. Deploy to Vercel

1. **GitHub:** create a private repository and upload everything inside this folder (not the folder itself). `index.html` and `vercel.json` must sit at the top level.
2. **Vercel:** Add New → Project → import the repository.
   - Framework preset: **Other**.
   - Build command and output directory: **empty**.
   - Click **Deploy**.
3. **Test the `.vercel.app` link:**
   - every menu and footer link
   - the video pause buttons
   - the mega menus on desktop and phone
   - the old address `/aboutus.php`, which should redirect to `/about`
4. **Forms:**
   - Get a free key at web3forms.com using sales@zeromiles.net.in.
   - Replace `YOUR_WEB3FORMS_ACCESS_KEY` in `request-demo.html` and `data-request.html`.
   - Commit; Vercel redeploys within a minute.
5. **Analytics:** Vercel → Project → Analytics → Enable. The script only loads after a visitor clicks Accept.
6. **Domain:**
   - Settings → Domains: add `www.zeromiles.net.in` and `zeromiles.net.in`, and redirect the second to `www`.
   - Add only the DNS records Vercel shows. **Don't touch the MX records**, or email stops working.

---

## 4. Before launch

Search the project for `To confirm`. Every placeholder shows as a yellow highlight on the site.

| # | Item | Where |
|---|------|-------|
| 1 | Web3Forms access key | `request-demo.html`, `data-request.html` |
| 2 | CIN and GSTIN | Footer of every page, `privacy.html` |
| 3 | Grievance officer and privacy email | `privacy.html`, `data-request.html`, `contact.html` |
| 4 | Office hours | `contact.html` |
| 5 | Support response times per plan (optional) | `support.html` |
| 6 | Email provider, data retention period | `privacy.html` |
| 7 | Refund terms, "no hidden charges" confirmation, court jurisdiction | `refunds.html`, `terms.html` |
| 8 | Parallax and reduced-motion decision (see section 7) | `accessibility.html` |
| 9 | Higher-resolution logo (current PNG is 146 px wide and looks soft on sharp screens) | `assets/img/zeromiles-logo.png` |
| 10 | Approve the Insights drafts, then remove `noindex` | `insights/*.html` |
| 11 | **Lawyer's review of every policy page** | Legal pages |

The CIN and GSTIN placeholders appear on every page. Use project-wide find-and-replace in VS Code (Ctrl+Shift+H).

---

## 5. Editing

**Text on one page:** edit that `.html` file directly.

**Menu, footer or anything repeated across pages:** either find-and-replace across all files, or use the generator.

- Run it from the project root: `python3 _source/build.py`. It needs Python 3.10 or newer.
- Page copy lives in `_source/data.py` and `_source/pages.py`. Policy text and articles live in `_source/content.json`.
- The generator **overwrites the HTML files**. If you've edited HTML directly, copy those edits into `_source` first, or don't use the generator.

**Colours, fonts and spacing** are tokens at the top of `styles.css`. Every text colour was checked for WCAG AA. Re-check any colour you change at webaim.org/resources/contrastchecker.

**Cache busting:** CSS and JS are cached for a year. When you change them:
- Bump `?v=2.0.0` in every page.
- Bump `VERSION` in `_source/layout.py`.
- Bump the version in `package.json`.
- Add an entry to `CHANGELOG.md`.

---

## 6. Replacing photos and videos

The current media are free stock, for launch only. Real photos of ZeroMiles installations will do much more for credibility. Replace them as they become available, keeping the same file names so no HTML changes are needed.

- **Photos:** WebP, about 1600 px wide, under 200 KB.
- **Videos:** muted H.264 MP4, 1280×720, 8–15 seconds, ideally under 2 MB. To convert a clip:

  ```bash
  ffmpeg -i input.mp4 -t 12 -vf "scale=1280:720,fps=25" -an -c:v libx264 -preset veryfast -crf 28 -pix_fmt yuv420p -movflags +faststart assets/video/hero.mp4
  ```

- **Poster frame:** every video needs one, shown before the video loads and to visitors who pause it. Update it with the video (`hero-poster.webp`, `band-city-poster.webp`, `still-*.webp`).
- **Licences:** use only footage you own or that is licensed for commercial use. On Mixkit, use only clips marked **Free License**; Restricted clips are personal-use only. Record every new file in `assets/CREDITS.md`.
- **Contrast:** white text sits on a navy overlay. If a new video or photo is much brighter, check that the text is still easy to read.

---

## 7. Accessibility

Target: WCAG 2.2 AA.

- **Contrast:** white headline text over every video and hero photo was measured against the brightest frame, with the overlay applied. The lowest result is 5.0:1; 4.5:1 is required.
- **Keyboard:**
  - A skip link comes first.
  - Mega menus open with Enter or Space and close with Escape, which returns focus to the button.
  - Focus outlines are visible throughout.
- **Background videos:**
  - Muted, decorative and hidden from screen readers.
  - Each has a visible pause button.
  - They pause when scrolled out of view and start paused if the device asks for reduced motion.
- **Moving strips:** the client and technology strips have pause buttons and also pause on hover and focus.
- **Forms:** visible labels, error messages in words, and focus moves to the first problem.
- **Structure:** every page has one `h1`, breadcrumbs on inner pages, and alt text on every content image.

**Open decision:** parallax runs for everyone, as requested. The recommendation is to switch it off for visitors whose device asks for reduced motion (WCAG 2.3.3). It's one line at the start of `initParallax()` in `main.js`:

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

Everything else is self-hosted: fonts, images, videos, CSS and JS. There are no CDNs, tracking pixels, embedded maps or social widgets. "Get directions" is a plain link to Google Maps.

- **Browser storage:** one localStorage key, `zm-consent`, which records the analytics choice and counts as strictly necessary.
- **Forms:**
  - The consent box starts unticked and includes the 18+ confirmation.
  - Each submission records the consent time and policy version.
  - A honeypot field catches simple spam bots.
- **No dark patterns:** Accept and Decline are identical in size and style.
- **Security headers:** a strict Content-Security-Policy (no inline scripts or styles; only Web3Forms can receive form data), plus HSTS, `nosniff`, frame blocking and a Permissions-Policy.

---

## 9. Versioning

Semantic versioning, `MAJOR.MINOR.PATCH`:

- **PATCH:** text fixes and placeholder fills
- **MINOR:** a new page or section
- **MAJOR:** a redesign or structural change

See `CHANGELOG.md`.
