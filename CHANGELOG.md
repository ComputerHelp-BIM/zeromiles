# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

## [Unreleased]

### To do before launch
- Fill every `[To confirm]` placeholder (README section 4) and add the Web3Forms key.
- Replace the logo PNG with a higher-resolution or SVG version.
- Replace stock photos and videos with real ZeroMiles installations as they become available.
- Legal review of all policy pages; approve Insights drafts and remove `noindex`.

## [2.0.0] - 2026-11-03

Redesign modelled on a large AV-integrator site structure. Major version because URLs and page structure changed.

### Added
- Full-screen video hero (montage of four free-licence clips) with pause control.
- Mega-menu navigation for Solutions, Services, Industries and Company, with promo panels; accordion menu on phones.
- Overlay header on the home page that turns solid on scroll.
- Design / Build / Manage section, technology strip, client strip, image-led service cards, full-width city video band with key figures, insight cards, "How can we help?" closing block.
- 13 new detail pages: 4 solutions, 5 services, 4 industries, each with its own hero, breadcrumbs, related cards and a demo link that preselects the topic in the form.
- Contact page (sales, support, careers, investors, press, offices, directions link) and Support page.
- Background videos pause when off screen and start paused for reduced-motion users.
- Free-licence media: 18 CC0 photos, 5 videos and 11 stills from Mixkit Free-licence clips, all recorded in `assets/CREDITS.md`.
- Organisation structured data (JSON-LD) on the home page.
- Optional page generator in `_source/`, excluded from deployment by `.vercelignore`.

### Changed
- Light content sections alternate with dark video and photo bands; buttons are pill-shaped.
- Content Security Policy now allows self-hosted video (`media-src 'self'`).
- Accessibility statement updated for menus and videos.
- Consent version bumped to 2.0.0, so returning visitors are asked again.

### Kept from 1.0.1
- All confirmed facts, client names, policy text, forms, consent behaviour, redirects from old `.php` pages.

## [1.0.1] - 2026-09-25
### Changed
- Official ZeroMiles logo in header and footer.

## [1.0.0] - 2026-09-25
### Added
- First multi-page rebuild of zeromiles.net.in with legal pages, consent banner and Web3Forms forms.
