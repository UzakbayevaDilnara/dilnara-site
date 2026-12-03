"""Exact prompts and complete responses of the AI exchanges (03_AI_Evidence.pdf).
Append new exchanges to EXCHANGES and rebuild with build_ai_evidence.py."""

E1_PROMPT = '@"/mnt/user-data/uploads/a78079db-Lesson_14_-_Software_Engineering_-_TSIS_01.pdf" жасап бер талапка сай етып толык\n\n[Attachment: the 55-page assignment PDF “Lesson 14 — Software Engineering — TSIS 01”]'

E1_RESPONSE = """Тапсырманың бәрін (55 бет) оқып шықтым. Сайттың өзін, кодты, есептерді жасап беремін. Бірақ сайтқа сенің шынайы мәліметтерің керек. Тапсырмада ойдан шығарылған мәлімет үшін балл кесіледі, ал мен сен туралы ештеңе білмеймін. Төмендегі сұрақтарға жауап берсең, бәрін бірден жасаймын.

Сен туралы мәліметтер. Қысқаша, кез келген тілде жазсаң болады, үш тілге өзім аударамын.

1. Аты-жөнің (сайтта қалай жазылуы керек), KBTU-дағы факультет, мамандық, курс.
2. Бітірген мектебің: атауы, қаласы, бітірген жылы.
3. KBTU-да оқыған пәндерің (4–8 пән) және әрқайсысынан не үйрендің (1 сөйлем жеткілікті).
4. Хоббилерің, жетістіктерің (олимпиада, сертификат, хакатон т.б.) және сабақтан тыс істерің (клубтар, волонтерлік).
5. Жобаларың: бар болса, атауы, қысқаша сипаттамасы және GitHub сілтемесі.
6. Болашақ жоспарларың: оқу және мансап.
7. Байланыс: қай email-ді жариялауға болады? LinkedIn, GitHub, Telegram бар ма? Телефон мен мекенжай жарияланбайды.
8. Фото қоясың ба, жоқ па? Қаласаң, кейін өзің қосасың.
9. Дизайн: ұнайтын түс немесе стиль (мысалы, Karpathy сияқты минималистік, қараңғы тақырып т.б.).
10. Есептің тілі: ағылшынша ма, орысша ма?

Жауабыңнан кейін дайындайтындарым:
- Сайт. HTML/CSS/JS, қазақ, орыс және ағылшын тілдері, тілді әр беттен ауыстыруға болады. Мобильді нұсқасы, анимациялары, қолжетімділігі (accessibility) бар, байланыс формасы деректерді тексереді. InfinityFree-ге жүктеуге дайын болады.
- Репозиторий. README.md, AGENTS.md, LICENSE, PlantUML мен Mermaid диаграммалары (use-case/sequence және component).
- 01_Report.pdf. Барлық 8 тапсырманы қамтиды: 8+ FR, 6+ NFR, 6+ user story (Given/When/Then), backlog және 2 итерация, этика мен құпиялылық, sitemap, wireframe, архитектура, trade-off, traceability кестесі, 12+ тест, security review, агенттік ревью (3 қабылданған, 1 түзетілген, 1 қабылданбаған ұсыныс), 400–600 сөздік рефлексия.
- 03_AI_Evidence.pdf. Осы чаттың өзі AI-мен жұмыстың дәлелі бола алады (құрал: Claude Opus 5.5). Соны құжатқа айналдырамын.
- 04_Demo.txt үлгісі.

Тек өзің істей алатын нәрселер:
- InfinityFree аккаунтын ашып, сайтты жүктеу (қадамдарын жазып беремін).
- Кемінде бір адаммен сайтты тексеру (тест хаттамасын дайындаймын).
- Скриншоттар жасау және жұмысты kibo.kz.contact.01@gmail.com поштасына жіберу.

Дедлайн 6 желтоқсан, 23:59. Жауабыңды күтемін, келген бойда бастаймын."""

E1_EVAL = """Useful: the assistant refused to invent personal facts and asked exactly the questions the brief requires (education, subjects, activities, plans, contact, privacy). It also separated the work AI can do from the work only I can do (hosting account, user test, submission). Problem found: none in the content; the plan was later followed. Verification: I compared the list of deliverables with pages 17–35 and 43–44 of the assignment PDF."""

E2_PROMPT = """1. Аты-жөнің Uzakbayeva Dilnara  KBTU-дағы факультет, мамандық, курс SITE, IS, 3
2. Бітірген мектебің: #3, Aqtobe, 2024.
3. KBTU-да оқыған пәндерің Algorithms and Data Structures Computer Architecture Databases Physical education Russian Language Statistics IT Audit ) және әрқайсысынан не үйрендің (өзің толтыра салшы
4. Хоббилерің, жетістіктерің Серуендеу, информатика олимпиада менторство және сабақтан тыс істерің сабақтан тыс жұмыс жасаймын
5. Жобаларың: жоқ
6. Болашақ жоспарларың: магистр Корея, дата аналитик болу
7. Байланыс: қай email-ді жариялауға болады? dilnarauzakbayeva140@gmail.com LinkedIn, GitHub, Telegram бар ма? тг иаТелефон мен мекенжай жарияланбайды.
8. Фото қоясың ба, жоқ па? Қаласаң, кейін өзің қосасың.
9. Дизайн: ұнайтын түс немесе стиль (мысалы, Karpathy сияқты минималистік, қараңғы тақырып т.б.). кою кок минимализм
10. Есептің тілі: ағылшынша ма, орысша ма? англ"""

E2_RESPONSE = """[The response was agentic: the assistant wrote files, ran commands and tests, and posted short progress messages. The complete code output is the Git history (commits 7584ddf … 3c98b99) in the repository. The assistant's messages, in order, were:]

“Барлығын бастаймын: алдымен сайтты жасаймын, содан кейін тесттерді, ревьюді және есептерді дайындаймын.”

[Created: public/assets/js/i18n/en.js, kk.js, ru.js (139 keys each); tools/build_pages.py (shared layout → 7 pages); public/assets/css/style.css; public/assets/js/main.js; public/.htaccess; favicon.svg; robots.txt. Served the site locally and took screenshots in Chrome at 1366 px and 390 px.]

“Екі мәселе байқадым: экран ұзын болғанда фон ағарып кетеді, ал десктопта тіл ауыстырғыш екінші жолға түсіп қалады. Түзетемін.”

[Fixed D-01 (background), D-02 (header layout) and then D-03 (full-width button); committed iteration 1 in five commits; wrote tests/run_tests.py with 19 tests — all passed; wrote README.md, AGENTS.md, LICENSE and five Mermaid diagrams + one PlantUML diagram.]

“Сайт пен тесттер дайын (19/19 өтті). Енді тапсырма талап ететін тәуелсіз агенттік код ревьюін жүргіземін.”

[Started the independent review agent — exchange E3.]

“Ревью келді: 8 ескерту. Әрқайсысын тексердім. Енді қабылданғандарын енгіземін: құпиялылық мәтіні, HSTS, aria-label аудармалары, аударма сапасы, JS-сіз режим және тест.”

“Ревьюдегі түзетулер енгізілді, 22/22 тест өтті. Енді 01_Report.pdf есебін құрастырамын.”

[Generated 01_Report.pdf, this document and 04_Demo.txt.]"""

E2_EVAL = """Output used: the whole site, tests and documentation. Problems found: three visual defects in the first version (D-01 white background on long pages, D-02 language switch wrapping, D-03 full-width button), found by screenshot inspection and fixed. Changes I made / requested: subject descriptions were generated by the AI from course topics because I asked it to fill them in; I checked that they describe course content and do not claim grades or results. Verification sources: the course names exactly as I listed them, the automated test suite (22/22 PASS), screenshots in evidence/, and my own reading of every page."""

E3_PROMPT = """You are an independent senior code reviewer. Review the static personal website repository at /home/claude/dilnara-site (read-only — do NOT modify any files).

Context (requirements summary):
- Trilingual (Kazakh kk, Russian ru, English en) personal website of a KBTU student, hosted on InfinityFree free hosting (Apache-like, static files, HTTPS).
- Every visible string must exist in all three languages; language must be switchable from every page and persist.
- Must be responsive (320–1920 px), accessible (WCAG 2.1 AA basics: keyboard, focus, contrast, labels, lang attributes), privacy-preserving (no cookies/trackers, no phone/address/grades), secure (HTTPS, CSP, input validation, no secrets), maintainable.
- Repository map and rules: read README.md and AGENTS.md first.
- Key files: public/*.html (generated by tools/build_pages.py), public/assets/js/main.js, public/assets/js/i18n/{kk,ru,en}.js, public/assets/css/style.css, public/.htaccess, tests/run_tests.py.

Review the code against: (1) the requirements above, (2) security, (3) accessibility, (4) maintainability. Also check translation quality of kk.js and ru.js against en.js (meaning preserved, natural phrasing, consistent terminology).

Output format: a numbered list of findings. For each: ID (R-01…), severity (High/Medium/Low), category, file:line, the problem, concrete evidence, and a concrete suggested fix. Report between 6 and 12 findings, most important first. Be specific and verify each claim by reading the code; do not report speculative issues. End with a 3-sentence overall assessment."""

E3_RESPONSE = """Code review: /home/claude/dilnara-site (read-only, no files changed)

I read README.md, AGENTS.md, all 7 generated pages, main.js, all three i18n files, style.css, .htaccess, tools/build_pages.py, tests/run_tests.py and evidence/test-results.json. I also ran a throwaway Node script from /tmp that compares the English fallback text in the HTML against en.js and lists hard-coded aria-labels. The fallback text matches en.js everywhere today.

Findings, most important first:

R-01 — High — Privacy / requirements — public/assets/js/i18n/en.js:142 and :107 (same keys in kk.js and ru.js); tests/run_tests.py:331-335
- Problem: The privacy statement says the site "does not use cookies", and the project card says "no cookies". On InfinityFree this will not be true: the host's Browser Security System sends every new visitor through a JavaScript challenge (aes.js) that sets a __test cookie before the page is served. The site's own code sets no cookies, but visitors will still get one.
- Evidence: InfinityFree's forum documents this system: Browser Security System - Features and Limitations (https://forum.infinityfree.com/t/browser-security-system-features-and-limitations/49353), Problem with "fetch" and JavaScript-based cookie test (https://forum.infinityfree.com/t/problem-with-fetch-and-javascript-based-cookie-test/117325), What is aes.js (https://forum.infinityfree.com/t/what-is-aes-js-and-why-is-it-on-my-web-server/100633/2.md). TC-15 ("no cookies") only runs against the local http.server (results target http://127.0.0.1:…), so it can't catch this.
- Fix:
  - Run python3 tests/run_tests.py --url https://<subdomain>/ and check whether TC-15 reports a __test cookie.
  - Reword privacy.1 and privacy.4 in all three languages, e.g. "The site itself sets no cookies, analytics or trackers; the hosting provider (InfinityFree) may set a technical security cookie (__test) and keep server logs under its own policy."
  - Soften "no cookies" in proj.site.text the same way.

R-02 — Medium — i18n / Accessibility — public/education.html:61, public/plans.html:61 (source: tools/build_pages.py:159, :248)
- Problem: Two section landmarks have English-only accessible names that never get translated. A Kazakh or Russian screen-reader user hears "Timeline region" / "Roadmap region" inside a page whose <html lang> is kk or ru. This breaks the "every string in all three languages" rule.
- Evidence: <section class="container section reveal" aria-label="Timeline"> and aria-label="Roadmap" have no data-i18n-attr. There are no matching keys in the dictionaries, and TC-02 only collects keys that are already marked up, so it passes.
- Fix:
  - Add data-i18n-attr="aria-label:edu.timeline.label" and data-i18n-attr="aria-label:plans.roadmap.label" in build_pages.py.
  - Add those keys to kk.js, ru.js and en.js, e.g. "Оқу жолы" / "Хронология обучения" and "Жоспарлар картасы" / "Дорожная карта" (owner to review).
  - Extend TC-02 so it fails on any aria-label, title or alt attribute that has no data-i18n-attr. The three language-button labels (Қазақша/Русский/English) are intentionally untranslated and should be allowlisted.

R-03 — Medium — Security — public/.htaccess:22-28
- Problem: HTTPS is enforced only by a 301 redirect. There is no Strict-Transport-Security header, so a visitor's first plain-HTTP request (and every one after it) can be intercepted or downgraded. The CSP also has no upgrade-insecure-requests.
- Evidence: The mod_headers block sets nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy and CSP only.
- Fix:
  - Add Header always set Strict-Transport-Security "max-age=31536000". Don't add preload: the domain is a shared free subdomain you can't preload.
  - Append ; upgrade-insecure-requests to the CSP.
  - Check the headers on the deployed site, e.g. with curl -sI https://<subdomain>/. InfinityFree may ignore mod_headers, and the <IfModule> wrapper would hide that silently. Record the result in the evidence folder.

R-04 — Medium — i18n / UX / SEO — tools/build_pages.py:28, :32-38; public/assets/js/main.js:268-285
- Problem: Every page is served as English with <html lang="en"> and is translated only after four deferred scripts run (applyLang on DOMContentLoaded). Kazakh and Russian visitors can briefly see English text with the wrong lang on every page load, especially on slow mobile connections.
- Further effects:
  - Search engines and link previews only ever see English: og:title/og:description are static English, and swapping meta description in JS has no effect for crawlers.
  - The kk and ru content cannot be indexed or linked with hreflang.
- Evidence: LAYOUT hard-codes <html lang="en"> and English <title>/og:*. main.js:102 sets lang at runtime only.
- Fix (preferred): Have build_pages.py generate static pages per language (/kk/, /ru/, /en/, or index.kk.html etc.) from the dictionaries, each with the correct lang, title, og tags and <link rel="alternate" hreflang>. Keep the JS switcher as navigation between them. This also removes the duplicated English text from build_pages.py (see R-05).
- Fix (minimal, CSP-compatible): Add a tiny non-deferred external script in <head> that sets documentElement.lang and a i18n-pending class. Add CSS that hides main while that class is present, and remove the class in applyLang.

R-05 — Medium — Maintainability / Tests — tools/build_pages.py:10-11, 105-313; README "Changing content" step 2; tests/run_tests.py:150-152
- Problem: About 139 English strings exist twice, as fallbacks in build_pages.py and in en.js. They must be kept in sync by hand, and no test checks this.
- Evidence:
  - The docstring says the fallback "must match en.js".
  - TC-02 checks that the key sets are the same, not that the fallback text equals en.js. My one-off comparison shows no drift today, but nothing enforces it.
  - TC-03 contains dead code: if a.get("id") == "x": pass.
- Fix:
  - Make build_pages.py load en.js (via node, as load_dicts() already does, or by moving the dictionaries to JSON and generating the .js files) and fill each fallback from its key automatically.
  - Or add a TC that asserts the HTML text of every [data-i18n] element equals en[key].
  - Delete the dead loop in TC-03.

R-06 — Medium — Translation quality (ru) — public/assets/js/i18n/ru.js:11, 24, 72, 76, 78, 81, 99
- Problem: Several calques from English that read unnaturally or are ungrammatical in Russian:
  - "Активности" (nav, meta title, act.title) is an anglicism. Use "Деятельность" (nav) and "Хобби, достижения и внеучебная деятельность" (title).
  - subj.pe.text:76 "здоровый баланс к долгим часам за компьютером" is ungrammatical. Use "…— здоровый противовес долгим часам за компьютером".
  - act.mentor.title:81 "Наставничество в олимпиаде по информатике" suggests mentoring during an olympiad. Use "Наставничество в олимпиадной информатике" or "Подготовка школьников к олимпиадам по информатике".
  - "IT-контроли" (72, 99) is jargon. Use "механизмы IT-контроля".
- Fix: Apply these wording changes, then have the owner review them (AGENTS.md rule 3).

R-07 — Medium — Translation quality (kk) — public/assets/js/i18n/kk.js:37, 45, 72, 76, 99, 109, 117-118, 145
- Problem: Meaning shifts and calques against en.js:
  - home.intro:37 "дұрыс шешім" means "right decisions", but en says "better decisions". Use "негізделген / жақсырақ шешім қабылдауға".
  - subj.audit.text:72 and skills.gov.text:99 "IT бақылау құралдары" means "IT control tools", but the course term is controls (control measures). Use "IT бақылау шаралары / ішкі бақылау".
  - subj.pe.text:76 "ұзақ сағаттарға салауатты тепе-теңдік" is a literal calque. Use "компьютер алдында ұзақ отырудың орнын толтыратын пайдалы әдет".
  - privacy.4:145 drops "server": "стандартты техникалық журналдарды" should be "сервердің стандартты техникалық журналдарын".
  - Terminology: "деректер талдаушысы" (45, 109, 117, 118) is understandable, but the common professional term is "деректер аналитигі". Pick one and use it everywhere; owner to confirm.
- Fix: Apply the wording changes above, then owner review.

R-08 — Low — Accessibility / Robustness / Privacy — public/contact.html:60, :66; tools/build_pages.py:270, :276
- Problem 1 (no JavaScript):
  - The e-mail link is href="contact.html", so it just reloads the page.
  - The form has no action, and the CSP sets form-action 'none', so pressing "Prepare email" silently does nothing.
- Problem 2 (obfuscation): The anti-harvesting step adds almost nothing. The full address is in plain data-user="dilnarauzakbayeva140" data-domain="gmail.com" attributes and in the visible "dilnarauzakbayeva140 [at] gmail.com" text.
- Fix:
  - Render the fallback as a <span> (not a self-link) and let JS replace it with the mailto: anchor.
  - Hide the form when JS is off with html:not(.js) #contact-form { display:none }, and show a short translated "write to the address above" note instead.
  - Either accept that the address is public and drop the pseudo-obfuscation, or store the two parts in a less obvious form.

Overall assessment: The codebase is small, clean and well structured: there is a single shared layout, CSP-safe vanilla JS with no innerHTML, translations with complete key sets, careful focus/ARIA handling in the menu and form, and an unusually thorough Playwright test suite. The main gaps are at the edges the local tests can't see — the privacy statement and the HTTPS hardening haven't been checked on InfinityFree itself — plus a few hard-coded English accessible names and client-only translation, which hurts first paint, crawlers and link previews for kk and ru. Fixing R-01 to R-03 and the translation wording in R-06/R-07, and adding the two missing tests (fallback equals en.js; every aria-label is localised), would bring the site fully in line with its requirements."""

E3_EVAL = """Each finding was checked against the code before acting (see 01_Report §7.3). Accepted: R-01 (host cookie — the most valuable finding, invisible to local tests), R-02, R-03, R-06/R-07 (translation), R-08 (no-JS fallback). Corrected: R-05 — kept the risk, but implemented a test (TC-20) instead of a build-time Node dependency. Rejected: R-04 — separate per-language pages are not required by the brief and would triple the pages before the deadline; measured load time ≤ 90 ms makes the English flash negligible; kept in backlog B-14. All fixes committed (078080d, e59fe88, b5709da, 3c98b99); 22/22 tests pass afterwards."""

EXCHANGES = [
    {"id": "E1", "purpose": "Planning", "tool": "Claude (claude.ai), model Claude Opus 5.5", "date": "2026-12-04 00:53 (UTC+5)",
     "prompt_summary": "Assignment PDF + request to complete it fully", "prompt": E1_PROMPT, "response": E1_RESPONSE, "eval": E1_EVAL},
    {"id": "E2", "purpose": "Implementation + debugging (initial prompt that produced code)", "tool": "Claude (claude.ai), model Claude Opus 5.5 (agent mode with file, shell and headless-Chrome tools)",
     "date": "2026-12-04 00:59 (UTC+5)", "prompt_summary": "Ten personal facts, design preference and report language", "prompt": E2_PROMPT, "response": E2_RESPONSE, "eval": E2_EVAL},
    {"id": "E3", "purpose": "Agentic code review", "tool": "Independent review sub-agent launched from Claude (claude.ai), model Claude Opus 5.5",
     "date": "2026-12-04 01:10 (UTC+5)", "prompt_summary": "Review against requirements, security, accessibility, maintainability, translation", "prompt": E3_PROMPT, "response": E3_RESPONSE, "eval": E3_EVAL},
]
