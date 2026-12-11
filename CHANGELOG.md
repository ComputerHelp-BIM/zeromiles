# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

## [Unreleased]

### To do before launch
- Fill every `[To confirm]` placeholder (README section 3) and add the Web3Forms key.
- Replace logo PNGs with official vector (SVG) versions.
- Client check of the system diagrams and the coverage map.
- Replace stock media with real ZeroMiles installations as they become available.
- Legal review of the policy pages; approve the Insights drafts and remove `noindex`.

## [4.0.0] - 2026-12-11

Major release: new monochrome visual identity, two new pages and partner logos. Every existing URL still works.

### Added
- **Meeting spaces page** (`/spaces`): small meeting space, huddle room, medium meeting room, boardroom, conference and training room, and auditorium. Each has its own video, typical size and equipment, and typical brands.
- **Technology partners page** (`/partners`): official partner logos in seven categories: video conferencing, unified communications, contact centre, meeting platforms, boardroom automation and audio, projectors and displays, and LED walls.
- **Home page:**
  - The hero video is now a reel through all six spaces, with a caption showing which space is on screen.
  - New section with six space tiles; each tile's video plays on hover or keyboard focus.
  - Partner logo strip and category index.
- **"See your room before we design it"** section, linking to Neat Workspace Designer (opens Neat's site in a new tab).
- Partner logos on every solution page, matched to that solution.
- "Meeting spaces" options in the demo form; `/request-demo?topic=space-boardroom` and similar preselect them.
- `_source/make_logos.py`: turns source logos into one consistent one-colour set, sized to equal visual weight.

### Changed
- **Colours:** white pages with black feature bands; grey only for structure. Brand red is now used only on the "Request a demo" button.
- **Logo:** the colour logo sits on the white header, and the reversed logo over the home-page video.
- **Shape:** square-cornered buttons and cards; arrows and markers are drawn in black or white.
- **Navigation:** Spaces and Partners added to the main menu, the Company menu and the footer.
- **Home hero:** "Request a demo" is the main button; the second button leads to Meeting spaces.
- The closing "How can we help?" block is now black.
- The diagrams and India map follow the monochrome palette.

### Removed
- The plain-text "Technologies we work with" strips, replaced by partner logos.

## [3.0.0] - 2026-11-03

Major release: new logo treatment, imagery and page sections. All URLs unchanged.

### Added
- Technical diagrams drawn for the site on all four solution pages: conference room plan, phone system topology, contact-centre flow, auditorium plan. Each has a full text description for screen readers and scrolls sideways on phones instead of shrinking.
- India coverage map with the eight service hubs and installation towns, on the home page and About page. Drawn from Natural Earth's India point-of-view edition, following the Government of India's official boundaries.
- Three new background videos (contact centre, remote call, event camera) and new stills, all from Mixkit Free-licence clips.
- Four new CC0 photos: robotic assembly line, lecture hall, doctor consultation, interactive display.
- `_source/make_media.py` and `media-manifest.json`: rebuild every media file and trace each one to its source clip and timestamp.

### Changed
- Logo: light-on-dark version in the header and footer replaces the white box; colour version kept for light backgrounds. Files sized for sharp display on high-resolution screens.
- One colour grade applied to every photo, still and video, so the imagery reads as one set.
- Each page has its own hero image or video; repeated images across pages reduced.
- Copy review:
  - Headings no longer end in full stops.
  - "on-premises" is used consistently.
  - Support plans read 8×5 and 24×7×365.
  - Cards say what the link does ("See how it works", "See what's included", "See what we set up") instead of "Explore".
  - One name for the main action ("Request a demo").
  - Demo-form options are grouped.
  - Reworded awkward lines.
- Structured data now points to the colour logo.

### Removed
- Dated photos: 1970s-style boardroom, empty wooden factory hall, opera-house auditorium.

### Fixed
- The demo form's consent checkbox shared its `id` with the cookie banner, which stopped the banner from working on that page (present since 1.0.0).
- The map note inherited the band's large text style.

## [2.0.0] - 2026-11-03
### Added
- Redesign modelled on a large AV-integrator site: video hero, mega menus, Design / Build / Manage, technology and client strips, service cards, city video band, insights, "How can we help?".
- 13 detail pages, Contact and Support pages, free-licence media, page generator.

## [1.0.1] - 2026-09-25
### Changed
- Official ZeroMiles logo in header and footer.

## [1.0.0] - 2026-09-25
### Added
- First multi-page rebuild with legal pages, consent banner and Web3Forms forms.
