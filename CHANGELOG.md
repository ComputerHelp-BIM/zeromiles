# Changelog

All notable changes to this website are recorded here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

## [Unreleased]

### To do before launch
- Fill every `[To confirm]` placeholder (see README section 4).
- Add the Web3Forms access key.
- Replace the logo PNG with a high-resolution or SVG version when available.
- Legal review of all policy pages.
- Approve the Insights drafts and remove `noindex`.

## [1.0.1] - 2026-09-25

### Changed
- Header and footer now use the official ZeroMiles logo (`assets/img/zeromiles-logo.png`) instead of the code-built wordmark.
- Cache-busting query strings bumped to `?v=1.0.1`.

## [1.0.0] - 2026-09-25

### Added
- New multi-page site replacing the previous zeromiles.net.in: Home, Solutions, Industries, Services, Clients, About, Insights (3 draft articles), Request a demo, 404.
- Legal pages: Privacy (DPDP Act 2023), Terms, Refunds, Cookies, Accessibility statement, Data requests form.
- Design system from the ZeroMiles logo colours: navy base, brand red accent, self-hosted Archivo font.
- Hero map of the eight service hubs, with the logo pin as markers.
- Parallax on backgrounds, photos and the map.
- Client carousel with a pause button.
- Consent banner with equal Accept and Decline; Vercel Web Analytics loads only after Accept.
- Demo and data-request forms via Web3Forms, with field-level errors, 18+ consent, consent timestamp and honeypot.
- `vercel.json`: clean URLs, 301 redirects from old `.php` pages, security headers, cache rules.
- Sitemap, robots.txt, Open Graph image, favicon.

### Changed
- Unified client count to 1000+ and coverage to 50+ cities (the old site said both 25+ and 50+).
- Rewrote all copy in plain language.

### Removed
- Unsupported claims ("India's #1", "industry's deepest expertise", "award-winning", "world's best").
- Award images (unconfirmed).
- BlueJeans (discontinued by Verizon in 2024).
- Duplicate forms and repeated blocks on every page; Tech Support form (support is by email).
