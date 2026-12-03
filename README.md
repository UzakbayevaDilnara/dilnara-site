# Dilnara Uzakbayeva — personal website

Trilingual (Kazakh · Russian · English) personal website built for **Software Engineering — TSIS #01 (KBTU)** through a documented vibe-coding workflow.

- **Author:** Dilnara Uzakbayeva, 3rd-year Information Systems student, SITE, KBTU
- **Public URL:** see `04_Demo.txt` (InfinityFree subdomain, HTTPS)
- **AI assistant / vibe-coding platform:** Claude (claude.ai), model Claude Opus 5.5
- **Stack:** static HTML5, CSS3, vanilla JavaScript. No frameworks, no build server, no cookies, no third-party requests.

## Features

| Area | What it does |
|---|---|
| Pages | Home, Education (incl. completed subjects), Activities, Skills & projects, Future plans, Contact & privacy, custom 404 |
| Languages | Kazakh, Russian, English on every page; choice saved in `localStorage` and carried in `?lang=` links |
| Responsive | 320 px phones to 1920 px desktops; mobile menu with `aria-expanded` and Escape to close |
| Accessibility | Skip link, semantic landmarks, one `h1` per page, visible focus, WCAG AA contrast, reduced-motion support |
| Contact | Client-side validated form that prepares a `mailto:` e-mail — nothing is sent to or stored on the server |
| Security | HTTPS redirect, Content-Security-Policy and other headers in `.htaccess`, no inline scripts, no secrets |

## Repository map

```
public/                  ← upload the CONTENTS of this folder to InfinityFree htdocs/
  *.html                 7 generated pages
  .htaccess              HTTPS, UTF-8, 404, security headers
  assets/css/style.css   all styles (design tokens at the top)
  assets/js/main.js      language switching, navigation, form
  assets/js/i18n/        kk.js, ru.js, en.js — ALL visible text lives here
  assets/img/            favicon
tools/build_pages.py     shared layout → regenerates the HTML pages
tests/run_tests.py       19 automated tests (static + Playwright browser tests)
docs/diagrams/           Mermaid (.mmd) and PlantUML (.puml) sources + rendered SVG
evidence/                test results JSON and screenshots
AGENTS.md                instructions for AI coding agents working on this repo
```

## Commands

```bash
# rebuild pages after changing layout/navigation in tools/build_pages.py
python3 tools/build_pages.py

# preview locally
python3 -m http.server 8000 -d public      # open http://localhost:8000

# run all tests (needs: pip install playwright && playwright install chrome; Node.js for the i18n check)
python3 tests/run_tests.py

# run the browser tests against the deployed site
python3 tests/run_tests.py --url https://YOUR-SUBDOMAIN/

# re-render diagrams (needs @mermaid-js/mermaid-cli)
mmdc -i docs/diagrams/sitemap.mmd -o docs/diagrams/sitemap.svg
```

## Changing content

1. Edit the same key in **all three** files `public/assets/js/i18n/kk.js`, `ru.js`, `en.js`.
2. If the English text changed, update the fallback text in `tools/build_pages.py` and run it.
3. Run `python3 tests/run_tests.py` — TC-02 fails if any language is missing a key.

**Adding a photo later:** put a compressed image (≤ 150 KB) at `public/assets/img/photo.jpg`, then in `tools/build_pages.py` replace the `<span aria-hidden="true">DU</span>` inside `.hero-avatar` with `<img src="assets/img/photo.jpg" alt="Dilnara Uzakbayeva" width="260" height="260">` and add `.hero-avatar img { border-radius: 50%; object-fit: cover; width: 100%; height: 100%; }` to the CSS. Only publish a photo you are comfortable sharing.

## Deployment (InfinityFree)

1. Create a free account at infinityfree.com → *Create Account* → choose a **free subdomain** (do not buy a domain).
2. Control panel → *SSL Certificates* → request the free certificate for the subdomain and wait until it is active.
3. *File Manager* (or FTP with FileZilla) → open `htdocs/` → delete the default `index2.html` → upload **everything inside `public/`**, including `.htaccess`.
4. Open `https://YOUR-SUBDOMAIN/` and check every page in all three languages, on a phone and a computer.
5. Record the URL, the final commit id (`git rev-parse --short HEAD`) and the date in `04_Demo.txt`; tag the release: `git tag -a v1.0 -m "TSIS-01 release"`.

## Licence

- **Code** (HTML structure, CSS, JavaScript, Python tools/tests): MIT licence — see `LICENSE`.
- **Personal content** (texts about Dilnara Uzakbayeva in `i18n/*.js`): © 2026 Dilnara Uzakbayeva, all rights reserved.
- **Third-party components:** none. No fonts, icons, images or libraries are downloaded by the website. The favicon and monogram were made for this project. Development-only tools (not shipped): Playwright (Apache-2.0), Mermaid CLI (MIT).
