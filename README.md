# ZeroMiles website

Version **1.0.1** · Static HTML, CSS and JavaScript · No build step · Deploys to Vercel as-is.

---

## 1. Project structure

```
zeromiles-website/
├── index.html              Home
├── solutions.html          Video, UC, contact centre, collaboration spaces
├── industries.html         BFSI, education, manufacturing, healthcare
├── services.html           Process + five service offerings
├── clients.html            Client carousel + clients by sector
├── about.html              Company, values, coverage, offices
├── insights.html           Article list
├── insights/               Three draft articles (noindex until approved)
├── request-demo.html       Demo request form (the only CTA)
├── privacy.html            Privacy policy (DPDP Act 2023)
├── terms.html              Terms of service
├── refunds.html            Refund policy
├── cookies.html            Cookie policy + current consent status
├── accessibility.html      Accessibility statement (WCAG 2.2 AA target)
├── data-request.html       Access / correct / delete / withdraw-consent form
├── 404.html                Not-found page (Vercel serves it automatically)
├── favicon.svg
├── robots.txt
├── sitemap.xml             Indexable pages only
├── vercel.json             Clean URLs, redirects, security + cache headers
├── package.json            Version + local preview script
├── CHANGELOG.md
└── assets/
    ├── css/styles.css      All styles (tokens at the top)
    ├── js/main.js          Nav, parallax, carousel, consent, forms
    ├── fonts/              Archivo variable font (self-hosted) + OFL.txt
    └── img/                CC0 photos, signal.gif, og-image.png, CREDITS.md
```

URLs are clean: `/about`, not `/about.html`. Vercel handles this through `cleanUrls` in `vercel.json`.

---

## 2. Run it locally

You need Node.js 18 or newer, only for the preview server.

```bash
npm run dev
# open http://localhost:3000
```

Don't open the `.html` files by double-clicking. The links use clean URLs and absolute paths, so they only work through a server.

---

## 3. Deploy to Vercel

**Option A: Git (recommended, automatic redeploys)**

1. Push this folder to a GitHub, GitLab or Bitbucket repository.
2. In Vercel: **Add New → Project →** import the repository.
3. Framework preset: **Other**. Leave the build command and output directory **empty**.
4. Click **Deploy**.

**Option B: CLI**

```bash
npm i -g vercel
vercel          # preview deployment
vercel --prod   # production
```

**Connect the domain**

1. Vercel → Project → **Settings → Domains** → add `www.zeromiles.net.in` and `zeromiles.net.in`.
2. Set `zeromiles.net.in` to redirect to `www.zeromiles.net.in`, which matches the canonical URLs in the pages.
3. Add the DNS records Vercel shows at the domain registrar. HTTPS is issued automatically.

**Turn on analytics**

Vercel → Project → **Analytics → Enable**. The site loads the script only after a visitor clicks **Accept**.

---

## 4. Launch checklist

Search the project for `To confirm` to find every placeholder. They show as yellow highlights on the site, so they can't go live unnoticed.

| # | Item | Where |
|---|------|-------|
| 1 | Web3Forms access key: get one free at web3forms.com using sales@zeromiles.net.in, then replace `YOUR_WEB3FORMS_ACCESS_KEY` | `request-demo.html`, `data-request.html` |
| 2 | CIN and GSTIN | Footer on every page, `privacy.html` |
| 3 | Grievance officer name and privacy email | `privacy.html`, `data-request.html` |
| 4 | Email provider (Google Workspace, Zoho, etc.) | `privacy.html` |
| 5 | Data retention period | `privacy.html` |
| 6 | Refund terms: days, fees, notice periods | `refunds.html` |
| 7 | "No hidden charges" commitment | `terms.html`, `refunds.html` |
| 8 | Court jurisdiction | `terms.html` |
| 9 | Parallax and reduced motion decision | `accessibility.html` (see section 7) |
| 10 | Official logo is in place (`assets/img/zeromiles-logo.png`, 146 x 57 px). It looks slightly soft on high-resolution screens: ask for an SVG or a PNG at least 600 px wide and replace the file with the same name | Header and footer in every page |
| 11 | Client logo files, if they want logos instead of names | See section 6 |
| 12 | Review and approve the three Insights articles, then remove `noindex` | `insights/*.html` |
| 13 | **Legal review of all policy pages by a lawyer** | All legal pages |

Placeholders repeat across every page's footer. Use find-and-replace across the whole project in your editor, for example VS Code **Ctrl+Shift+H**.

---

## 5. Editing content

**Text:** edit the HTML directly. Each page is self-contained.

**Header, footer and consent banner** are repeated in every page, which is the trade-off for having no build step. When you change the navigation or footer, apply the same edit to all `.html` files with project-wide find-and-replace.

**Colours, fonts and spacing** are tokens at the top of `assets/css/styles.css`. Every text colour was checked for WCAG AA contrast; re-check any colour you change at webaim.org/resources/contrastchecker.

**Cache busting:** CSS and JS are cached for a year. When you change them, bump `?v=1.0.1` to the new version in every page's `<head>`, together with `package.json` and `CHANGELOG.md`.

**Images** are cached for a day. To replace one, prefer a new file name.

---

## 6. Swapping client names for logos

1. Save each logo as SVG (or PNG at 2× size) in `assets/img/clients/`.
2. In `index.html` and `clients.html`, replace a text item:

```html
<li class="marquee__item">Pidilite<svg class="marquee__sep" …></svg></li>
```

with:

```html
<li class="marquee__item"><img src="/assets/img/clients/pidilite.svg" alt="Pidilite" height="40"><svg class="marquee__sep" …></svg></li>
```

3. In the **duplicate** set (the items with `aria-hidden="true"`), use `alt=""` so screen readers don't hear each name twice.
4. Logos should be single-colour light (white or `#EEF0F8`) so they read on the dark background.

---

## 7. Accessibility notes

Target: WCAG 2.2 AA.

- Skip link, landmarks, one `h1` per page, and a logical heading order
- Full keyboard use with a visible focus outline; the mobile menu closes with Escape
- Every image has alt text; decorative graphics are hidden from screen readers
- Form errors are shown in words next to each field, and focus moves to the first error
- The client carousel has a pause button, pauses on hover and focus, and starts paused for reduced-motion users
- Hero map pulses run three times and stop; the GIF loops a few times and stops

**Open decision:** parallax runs for everyone, as requested. The recommendation is to switch it off for visitors whose device requests reduced motion, as this is what WCAG 2.3.3 suggests. To do that, add this at the start of `initParallax()` in `main.js`:

```js
if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
```

Then update the "Known limitations" list in `accessibility.html`.

---

## 8. Privacy and third-party audit

| Third party | Loaded when | Purpose | Cookies |
|---|---|---|---|
| Vercel (hosting) | Always | Serves the site; keeps short-lived server logs | None |
| Vercel Web Analytics | **Only after "Accept"** | Anonymous page-view counts | None |
| Web3Forms | Only when a form is submitted | Delivers form data by email | None |

Everything else is self-hosted: fonts, images, CSS and JS. There are no Google Fonts, CDNs, tracking pixels, chat widgets or social embeds.

**Browser storage:** one localStorage key, `zm-consent`, which records the analytics choice and counts as strictly necessary. Bump `consentVersion` in `main.js` when the cookie policy changes materially, so returning visitors are asked again.

**Forms:**
- Collect only what's needed.
- The consent box starts unticked, confirms the visitor is 18+, and links the privacy policy.
- Each submission includes `consent_recorded_at` and `consent_policy_version`.
- A hidden honeypot field filters simple spam bots.

**Marketing email:** there's no newsletter opt-in. If they add one later, it must be a separate unticked box, and every email must include an unsubscribe link.

**Dark patterns:**
- The consent choices are equal in size and style.
- No boxes are pre-ticked, and there are no countdowns or fake urgency.

**Security headers** (`vercel.json`):
- A strict Content-Security-Policy: no inline scripts or styles, and form data can only go to Web3Forms.
- HSTS, `nosniff`, `X-Frame-Options: DENY`, a referrer policy, and a Permissions-Policy.

---

## 9. Licences

| Asset | Licence |
|---|---|
| Archivo typeface | SIL Open Font License 1.1 (`assets/fonts/OFL.txt`) |
| Photographs | CC0 1.0, credited in `assets/img/CREDITS.md` |
| `signal.gif`, `og-image.png`, favicon, map graphics | Made for this project |
| Partner and client names | Trademarks of their owners, used to identify compatible products and clients (with permission) |

---

## 10. Versioning

Semantic versioning, `MAJOR.MINOR.PATCH`:

- **PATCH** (1.0.1): text fixes, placeholder fills, small style tweaks
- **MINOR** (1.1.0): new page, section or feature
- **MAJOR** (2.0.0): redesign or structural change, such as moving to a framework

See `CHANGELOG.md`.
