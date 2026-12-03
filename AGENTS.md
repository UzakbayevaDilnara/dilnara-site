# AGENTS.md — instructions for AI coding agents

You are helping maintain the personal website of Dilnara Uzakbayeva (KBTU, Information Systems, 3rd year). Read this file fully before changing anything.

## Scope
- A static, trilingual (kk, ru, en) personal website hosted on InfinityFree free hosting.
- In scope: the 7 pages in `public/`, styles, `main.js`, translations, tests, diagrams, docs.
- Out of scope: login/authentication, databases, PHP back-end, analytics, cookies, third-party scripts/fonts/CDNs, paid hosting or domains.

## Hard rules
1. **Truthful content only.** Never invent achievements, projects, grades, certificates, dates or employers. If information is missing, ask the owner.
2. **Privacy.** Never add phone numbers, home address, grades, ID numbers or documents. The only public contact is the e-mail already in `contact.html`.
3. **All three languages.** Any visible text change must be made in `kk.js`, `ru.js` and `en.js` with the same key. No machine-translated text without review by the owner.
4. **No inline scripts or styles** (they break the Content-Security-Policy in `public/.htaccess`). No `innerHTML` with user input.
5. **No new dependencies** in the shipped site. Development tools may be added to `tests/` or `tools/` only with a licence note in README.
6. **Do not edit generated HTML by hand** — change `tools/build_pages.py` and run it.

## Commands
| Task | Command |
|---|---|
| Rebuild pages | `python3 tools/build_pages.py` |
| Local preview | `python3 -m http.server 8000 -d public` |
| Run all tests | `python3 tests/run_tests.py` |
| Test deployed site | `python3 tests/run_tests.py --url https://<subdomain>/` |

## Conventions
- HTML: semantic elements, one `<h1>` per page, every visible string has `data-i18n="section.item"`.
- i18n keys: lowercase, dot-separated, grouped by page (`edu.*`, `act.*`, `skills.*`, `plans.*`, `contact.*`, `privacy.*`, `meta.<page>.*`).
- CSS: use the design tokens in `:root`; mobile layout below 900 px (menu) and 720 px (single column); respect `prefers-reduced-motion`.
- JS: ES5-compatible vanilla JavaScript in one IIFE, `'use strict'`, wrap `localStorage` in try/catch.
- Commits: imperative mood, one logical change per commit (e.g. "Fix mobile menu focus").

## Acceptance criteria (Definition of Done for any change)
- `python3 tests/run_tests.py` passes (all TC-xx).
- No horizontal scrolling from 320 px to 1920 px.
- Text contrast ≥ 4.5:1; keyboard navigation works; focus is visible.
- Kazakh letters (ә ғ қ ң ө ұ ү һ і) display correctly.
- Requirements and their IDs (FR-xx, NFR-xx, US-xx, AC-xx) are in `01_Report.pdf`; update the traceability table if behaviour changes.
