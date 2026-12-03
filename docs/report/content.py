"""Structured content of 01_Report.pdf (requirements, backlog, risks, tests...).
Kept as data so the report, the traceability table and the tests stay consistent."""

STUDENT = "Dilnara Uzakbayeva"
COURSE = "Software Engineering — Teacher-Supervised Individual Study #01"
PROGRAMME = "School of Information Technology and Engineering (SITE), Information Systems, 3rd year, KBTU"

AUDIENCE = [
    ("KBTU teachers and teaching assistants", "Assess the engineering process and verify the website against the brief."),
    ("Master's admission committees (South Korea)", "Get a quick, truthful picture of education, interests and plans."),
    ("Potential employers / internship recruiters", "See data-related skills and a way to make contact."),
    ("Students and olympiad mentees, family and friends", "Read about studies and activities in Kazakh or Russian."),
]

GOALS = [
    "Present education, subjects, activities, skills and plans truthfully in Kazakh, Russian and English.",
    "Let any visitor change language from any page without losing their place.",
    "Provide a safe contact channel that does not expose a phone number or address.",
    "Work on phones and desktops and be usable with a keyboard and a screen reader.",
    "Demonstrate a traceable engineering process: requirements → design → code → tests → review → launch.",
]

SCOPE_IN = ["Six content pages + custom 404 page", "Language switcher kk / ru / en with persistence",
            "Client-side validated contact form (mailto)", "Responsive layout, CSS-only animations",
            "Deployment to an InfinityFree free subdomain over HTTPS", "Automated tests and documentation"]
SCOPE_OUT = ["Authentication / private area (optional in the brief; not implemented — no cosmetic login)",
             "Server-side e-mail sending, databases, CMS", "Photos of the owner or other people (can be added later)",
             "Paid hosting, custom domain, paid AI subscriptions", "Analytics, advertising, cookies set by the site"]
CONSTRAINTS = ["Deadline: 6 December 2026, 23:59", "Free InfinityFree hosting: static files + PHP, no SSH, no outgoing mail from PHP",
               "Free tier of the AI assistant only", "Must work without any paid service or external CDN",
               "Individual work; truthful information only"]

RISKS = [
    ("RK-01", "AI generates invented achievements or projects", "High", "Owner supplies all facts; agent rule in AGENTS.md; manual content review; TC-04 placeholder scan"),
    ("RK-02", "Poor or misleading Kazakh / Russian translation", "Medium", "Owner reviews every string; independent agent reviewed translations (R-06, R-07); glossary"),
    ("RK-03", "Personal data over-sharing", "High", "Data classification table; no phone/address/grades; TC-04 scan"),
    ("RK-04", "Hosting limitations (security challenge, header support, SSL delay)", "Medium", "Static design; test deployed site; document limitations"),
    ("RK-05", "Deadline pressure", "Medium", "MVP first (iteration 1), quality work in iteration 2"),
    ("RK-06", "Loss of source files", "Low", "Git repository on GitHub + local copy + release archive"),
]

FR = [
    ("FR-01", "The home page shall show a short introduction, a monogram/photo area and links to every section.", "Must"),
    ("FR-02", "The education page shall present KBTU, the faculty (SITE), the major (Information Systems), year of study and the previous high school.", "Must"),
    ("FR-03", "The education page shall list completed subjects, each with an accurate description of what was learned.", "Must"),
    ("FR-04", "The activities page shall present hobbies, achievements and extracurricular activities.", "Must"),
    ("FR-05", "The skills page shall present skills and projects, with links only where safe to publish.", "Must"),
    ("FR-06", "The plans page shall present future study and career plans.", "Must"),
    ("FR-07", "The contact page shall show a public e-mail address and a contact form that validates name, e-mail and message and prepares an e-mail.", "Must"),
    ("FR-08", "The site shall contain a privacy statement reachable from every page footer.", "Must"),
    ("FR-09", "Every page shall offer a Kazakh / Russian / English switch; the choice shall persist across pages and reloads and be shareable via ?lang=.", "Must"),
    ("FR-10", "Unknown URLs shall show a translated 404 page with a link to the home page.", "Should"),
]

NFR = [
    ("NFR-01", "Responsiveness", "No horizontal scrolling and readable layout from 320 px to 1920 px; mobile menu below 900 px."),
    ("NFR-02", "Usability", "Every page reachable in one click from the main menu; current page visibly marked."),
    ("NFR-03", "Accessibility", "WCAG 2.1 AA basics: text contrast ≥ 4.5:1, keyboard operable, skip link, visible focus, labelled form fields, correct lang attribute, reduced motion respected."),
    ("NFR-04", "Privacy", "No cookies, analytics or third-party requests from the site's own code; no phone, address, grades or documents published."),
    ("NFR-05", "Security & dependability", "HTTPS only (redirect + HSTS), Content-Security-Policy, no inline scripts, input validated, no secrets in repository, graceful failure when storage/JS unavailable."),
    ("NFR-06", "Performance", "Each page < 200 KB in total and no external requests; loads in < 2 s locally."),
    ("NFR-07", "Maintainability", "All text in three dictionaries; shared layout generated by one script; automated test suite; README and AGENTS.md."),
    ("NFR-08", "Internationalisation", "UTF-8 everywhere; <html lang> matches the visible language; complete, reviewed translations with consistent terminology."),
]

STORIES = [
    ("US-01", "As an admission officer, I want to see the student's education and completed subjects on one page, so that I can judge academic background quickly.",
     [("AC-01", "Given I open the site, When I select “Education” in the menu, Then I see KBTU, SITE, Information Systems, 3rd year and School No. 3 Aktobe (2024)."),
      ("AC-02", "Given I am on the Education page, When I scroll to “Completed subjects”, Then each of the 7 subjects has a title and a description and no grades are shown.")]),
    ("US-02", "As a Kazakh-speaking visitor, I want to switch the site to Kazakh on any page, so that I can read it in my language.",
     [("AC-03", "Given I am on any page in English, When I press “ҚАЗ”, Then all text, the page title and <html lang> change to Kazakh."),
      ("AC-04", "Given I chose Russian, When I open another page or reload, Then the page is still in Russian.")]),
    ("US-03", "As a phone user, I want the site to fit my screen and have a compact menu, so that I can read it without zooming.",
     [("AC-05", "Given a 320–430 px wide screen, When I open any page, Then there is no horizontal scrolling and the menu is collapsed behind a “Menu” button."),
      ("AC-06", "Given the menu is open, When I press Escape or choose a link, Then it closes or navigates.")]),
    ("US-04", "As a keyboard or screen-reader user, I want to navigate without a mouse, so that I can access all content.",
     [("AC-07", "Given I load a page, When I press Tab once, Then a “Skip to main content” link appears and Enter moves focus to the main content."),
      ("AC-08", "Given any text on the page, When it is measured, Then contrast is at least 4.5:1 and every region/label is announced in the current language.")]),
    ("US-05", "As a recruiter, I want to send the student a message, so that I can offer an internship.",
     [("AC-09", "Given I submit the form with empty or invalid fields, When I press “Prepare email”, Then I see a translated error for each field and focus moves to the first error."),
      ("AC-10", "Given valid input, When I submit, Then my e-mail app opens with an encoded subject and body addressed to the student, and nothing is stored on the server.")]),
    ("US-06", "As a privacy-conscious visitor, I want to know what data the site collects, so that I can trust it.",
     [("AC-11", "Given I am on any page, When I follow “Privacy statement” in the footer, Then I read what is stored (language only), what the host may log, and what is deliberately not published."),
      ("AC-12", "Given the site loads, When network traffic is inspected, Then there are no third-party requests and the site's own code sets no cookies.")]),
    ("US-07", "As the owner, I want content separated from layout and checked automatically, so that I can update the site safely.",
     [("AC-13", "Given I change a text key, When I run the tests, Then a missing translation, broken link or placeholder causes a failing test."),
      ("AC-14", "Given a mistyped URL on the hosted site, When it is opened, Then a translated 404 page offers a link home.")]),
]

BACKLOG = [
    ("B-01", "Requirements, content inventory, privacy classification", "Must", "US-all", "Iteration 1", "Done"),
    ("B-02", "Sitemap, wireframes, UML, architecture", "Must", "US-all", "Iteration 1", "Done"),
    ("B-03", "Three i18n dictionaries + language switcher", "Must", "US-02", "Iteration 1", "Done"),
    ("B-04", "Six content pages + shared layout generator", "Must", "US-01, US-07", "Iteration 1", "Done"),
    ("B-05", "Responsive deep-blue theme and mobile menu", "Must", "US-03", "Iteration 1", "Done"),
    ("B-06", "Contact form with validation (mailto)", "Must", "US-05", "Iteration 1", "Done"),
    ("B-07", "Accessibility: skip link, focus, contrast, ARIA", "Must", "US-04", "Iteration 1–2", "Done"),
    ("B-08", "Automated test suite and screenshots", "Must", "US-07", "Iteration 2", "Done"),
    ("B-09", "Independent agentic code review and fixes", "Must", "US-all", "Iteration 2", "Done"),
    ("B-10", "Security headers, 404 page, no-JS fallback", "Should", "US-06", "Iteration 2", "Done"),
    ("B-11", "Deploy to InfinityFree + deployed-site tests", "Must", "US-all", "Launch", "Student"),
    ("B-12", "Manual user test with another person", "Must", "US-03, US-05", "Launch", "Student"),
    ("B-13", "Owner photo (optional)", "Could", "US-01", "Backlog", "Not planned"),
    ("B-14", "Separate static page per language for SEO (hreflang)", "Could", "US-02", "Backlog", "Deferred (R-04)"),
]

CHECKPOINTS = [
    ("CP-01 Requirements approval", "Scope, audience, public/private classification, 10 FR, 8 NFR, 7 user stories with 14 AC, prioritised backlog.",
     "Personal facts collected from the owner; scope fixed to static site; authentication excluded deliberately."),
    ("CP-02 Design approval", "Sitemap, desktop/mobile wireframes, sequence + component + class diagrams, i18n design, 5 design decisions.",
     "Chose client-side dictionaries + shared layout generator; contact via mailto instead of server mail."),
    ("CP-03 Prototype review", "Iteration 1 build: 7 pages, 3 languages, theme, form; Git history with meaningful commits.",
     "Screenshot review found D-01 (white background on long pages), D-02 (language switch wrapped), D-03 (full-width button) — fixed."),
    ("CP-04 Quality review", "22 automated tests, traceability, agentic review R-01…R-08 with decisions.",
     "Privacy statement corrected (host cookie), HSTS added, translations improved, no-JS fallback, 3 new tests."),
    ("CP-05 Launch review", "Public HTTPS URL, deployed-site checks, user test, reflection, demonstration.",
     "Completed by the student after upload (see Section 8 and 04_Demo.txt)."),
]

INVENTORY = [
    ("Home", "Introduction, at-a-glance facts, section cards", "Owner (facts) / AI draft, owner-approved", "✔", "✔", "✔"),
    ("Education", "KBTU, SITE, major, year; School No. 3 Aktobe 2024; 7 subjects + descriptions", "Owner (facts); descriptions drafted by AI from public course topics, owner-approved", "✔", "✔", "✔"),
    ("Activities", "Olympiad mentoring, work alongside studies, walking", "Owner", "✔", "✔", "✔"),
    ("Skills & projects", "6 skill groups, this website as project, future projects", "Owner / derived from courses", "✔", "✔", "✔"),
    ("Future plans", "Bachelor's → master's in South Korea → data analyst, next steps", "Owner", "✔", "✔", "✔"),
    ("Contact & privacy", "E-mail, form labels, 7 validation/status messages, privacy statement", "Owner / AI draft", "✔", "✔", "✔"),
    ("Navigation & metadata", "Menu labels, skip link, page titles, meta descriptions, ARIA labels, 404 text", "AI draft, owner-approved", "✔", "✔", "✔"),
    ("Monogram “DU” & favicon", "SVG/CSS made for this project", "Owner (MIT)", "n/a", "n/a", "n/a"),
    ("Photographs, certificates, third-party icons/fonts", "None used", "—", "—", "—", "—"),
]

DATA_CLASS = [
    ("Full name", "Public", "Needed to identify the site owner."),
    ("University, faculty, major, year", "Public", "Required by the brief."),
    ("High school number and city, graduation year", "Public", "Required by the brief; no class or teacher names."),
    ("Completed subjects", "Public", "Required; descriptions only."),
    ("Grades / GPA / transcripts", "Omitted", "Brief forbids grades and documents."),
    ("Hobbies, mentoring, work alongside study", "Public", "General description; employer and mentees not named."),
    ("Future plans (master's in Korea, data analyst)", "Public", "Owner's choice."),
    ("Personal e-mail address", "Public", "Single contact channel; assembled by JS."),
    ("Telegram account", "Omitted", "Handle not provided; can be added later."),
    ("Phone number, home address, ID/IIN, date of birth", "Omitted", "Private identifiers — never published."),
    ("Photos of owner", "Omitted (for now)", "Owner may add a photo later."),
    ("Information about other people (mentees, colleagues)", "Omitted", "No names or photos; no permission needed."),
    ("Student ID", "Private", "May appear only in the hosting subdomain if the owner chooses."),
]

ETHICS = [
    ("Over-sharing", "Personal data published that enables tracking or fraud.", "Classification table above; only name, education and e-mail public; automated scan for phone numbers (TC-04); privacy statement."),
    ("Copyright", "Copying text, images, templates or code from others.", "All text written for this site; no third-party images/fonts/libraries; reference sites studied for layout ideas only; code under MIT, content © owner."),
    ("False claims", "AI inventing achievements, projects, certificates or skills.", "Only owner-supplied facts; “no projects yet” stated honestly; AGENTS.md rule 1; owner reads every page before launch."),
    ("Bias in generated text", "AI text exaggerating, using stereotypes or unnatural translations.", "Neutral, factual tone; independent review of kk/ru wording (R-06, R-07); owner review of all three languages."),
    ("Account security", "Compromise of GitHub, InfinityFree or e-mail accounts.", "Unique passwords + 2FA on GitHub and e-mail; no credentials in repository or 04_Demo.txt; .htaccess blocks hidden files."),
    ("Spam / harvesting", "Public e-mail collected by bots.", "Address assembled by JavaScript; form does not post to server; owner can change address in one place."),
]

DECISIONS = [
    ("DD-01", "Static site (HTML/CSS/JS) instead of PHP/CMS",
     "Fast, secure (no server code to attack), works on any free host, easy to test locally.",
     "Content updates need a file edit + upload; no server-side features such as real e-mail sending."),
    ("DD-02", "One page set + client-side dictionaries (kk.js, ru.js, en.js) instead of three copies of every page",
     "Single structure, consistent terminology, one place per string, instant switching without reload, automated completeness check.",
     "Text is swapped after scripts load (brief English flash on slow connections); search engines index English only. Considered per-language static pages (review R-04) and deferred."),
    ("DD-03", "Contact form builds a mailto: link instead of sending through PHP",
     "InfinityFree blocks PHP mail(); no visitor data stored; no spam processing or SMTP secrets needed.",
     "Requires the visitor to have an e-mail app; message is sent only when the visitor confirms in their app."),
    ("DD-04", "Shared layout generated by tools/build_pages.py",
     "Header/menu/footer defined once; no drift between pages; output is still plain static HTML.",
     "A small Python step is needed after layout changes; generated HTML must not be edited by hand."),
    ("DD-05", "No external fonts, CSS frameworks or CDNs",
     "Privacy (no third-party requests), CSP can be strict, page < 50 KB, no licence obligations.",
     "Typography depends on system fonts; design components written by hand instead of reused from Bootstrap/Tailwind."),
]

GLOSSARY = [
    ("KBTU", "ҚБТУ", "КБТУ"), ("Information Systems", "Ақпараттық жүйелер", "Информационные системы"),
    ("School of IT and Engineering (SITE)", "Ақпараттық технологиялар және инженерия мектебі (SITE)", "Школа информационных технологий и инженерии (SITE)"),
    ("completed subjects", "оқылған пәндер", "пройденные дисциплины"), ("mentor / mentoring", "тәлімгер / тәлімгерлік", "наставник / подготовка школьников"),
    ("data analyst", "деректер аналитигі", "аналитик данных"), ("IT controls", "IT бақылау шаралары", "механизмы IT-контроля"),
    ("privacy statement", "құпиялылық туралы мәлімдеме", "заявление о конфиденциальности"), ("Home / Contact", "Басты бет / Байланыс", "Главная / Контакты"),
]

# Traceability: AC -> (requirements, tests)
TRACE = [
    ("AC-01", "FR-02, NFR-02", "TC-05, TC-06, M-03"), ("AC-02", "FR-03, NFR-04", "TC-02, TC-04, M-03"),
    ("AC-03", "FR-09, NFR-08", "TC-06, TC-18, TC-21"), ("AC-04", "FR-09", "TC-07, TC-08"),
    ("AC-05", "NFR-01", "TC-09, TC-10, M-02"), ("AC-06", "NFR-01, NFR-03", "TC-10"),
    ("AC-07", "NFR-03", "TC-13"), ("AC-08", "NFR-03, NFR-08", "TC-14, TC-21"),
    ("AC-09", "FR-07, NFR-03", "TC-11"), ("AC-10", "FR-07, NFR-05", "TC-12, M-03"),
    ("AC-11", "FR-08, NFR-04", "TC-05, M-01"), ("AC-12", "NFR-04, NFR-06", "TC-15, M-01"),
    ("AC-13", "NFR-07", "TC-01, TC-02, TC-03, TC-04, TC-20"), ("AC-14", "FR-10", "TC-16, M-01"),
]

MANUAL = [
    ("M-01", "Deployed-site check: HTTPS padlock, http→https redirect, all pages in 3 languages, 404 on /missing, `python3 tests/run_tests.py --url …`", "DoD, NFR-05, AC-11/12/14"),
    ("M-02", "Real phone test (Android/iPhone) and a second browser (Firefox or Safari) on the deployed site", "NFR-01, browser compatibility"),
    ("M-03", "User test with another person: 5 tasks (find subjects; switch to Kazakh; find plans; send a message; find privacy statement), note time, problems, comments", "US-01…US-06"),
]

DEFECTS = [
    ("D-01", "Prototype screenshot", "Background turned white below the first screen on long pages; light text unreadable (fixed background + full-page height).", "Moved gradient to normal flow and gave <html> a dark background colour.", "Fixed, TC-09 + screenshots"),
    ("D-02", "Prototype screenshot", "On 1366 px the language switch wrapped onto a second header row.", "Container widened to 1200 px; single-row header from 1180 px, two rows below.", "Fixed"),
    ("D-03", "Prototype screenshot", "Submit button stretched to full form width.", "justify-self: start for form buttons.", "Fixed"),
    ("D-04", "Agentic review R-01", "Privacy statement claimed “no cookies”, but InfinityFree's security check sets a __test cookie.", "Reworded privacy.1/privacy.4 and project text in 3 languages.", "Fixed"),
    ("D-05", "Agentic review R-02", "Two landmark aria-labels were English-only.", "Added translated keys; new TC-21 prevents regressions.", "Fixed, TC-21"),
    ("D-06", "Agentic review R-08", "Without JavaScript the e-mail link reloaded the page and the form did nothing.", "Plain-text fallback, form hidden without JS, explanatory note; TC-22.", "Fixed, TC-22"),
]

REVIEW_DECISIONS = [
    ("R-01", "High", "Privacy statement says “no cookies”, but the host's browser-security check sets __test cookie.", "Accepted",
     "Verified in InfinityFree forum documentation cited by the agent; the local test could not detect it. Wording changed in all 3 languages (commit 078080d). To confirm with M-01 on the deployed site."),
    ("R-02", "Medium", "aria-label “Timeline”/“Roadmap” not translated.", "Accepted",
     "Confirmed in education.html/plans.html. Added edu.timeline.label and plans.roadmap.label; TC-21 now fails on any untranslated accessible name."),
    ("R-03", "Medium", "No HSTS header; CSP lacks upgrade-insecure-requests.", "Accepted",
     "Confirmed in .htaccess. Added both (commit e59fe88). No preload, because the subdomain is shared. Header presence to be verified on host (M-01)."),
    ("R-06/R-07", "Medium", "Unnatural Russian calques and Kazakh meaning shifts (“Активности”, “дұрыс шешім”, “бақылау құралдары”…).", "Accepted",
     "Each wording checked against en.js meaning; all suggested replacements applied; Kazakh term unified to “деректер аналитигі”."),
    ("R-08", "Low", "No-JS fallback broken; e-mail obfuscation weak.", "Accepted (partly)",
     "Fallback fixed (span + note + hidden form, TC-22). Obfuscation kept: cheap and stops simple scrapers; the residual risk is accepted and documented."),
    ("R-05", "Medium", "English text duplicated in build_pages.py and en.js; suggested generating fallbacks from en.js.", "Corrected",
     "Agreed with the risk but chose a simpler fix: instead of a build-time dependency on Node, test TC-20 asserts every fallback equals en.js, and the dead loop in TC-03 was removed. Same protection, less complexity."),
    ("R-04", "Medium", "Generate separate static pages per language (/kk/, /ru/) with hreflang to avoid English flash and improve SEO.", "Rejected",
     "Evidence: local load ≤ 90 ms (TC-15) and pages ≈ 45 KB, so the flash is hardly visible; SEO is not a requirement of the brief; tripling the pages increases upload and maintenance work before the deadline. Kept in backlog as B-14."),
]

REFLECTION = """When I started this project I had a PDF with the requirements and very little else. My first prompt to the AI assistant was a single line: “make it according to the requirements, fully.” The most important thing I learned is that this kind of prompt cannot produce a truthful personal website. The assistant answered with questions instead of code, because it knew nothing about me: my faculty, my school, my subjects, my plans. Only after I gave ten short answers could it generate a first version. Vibe coding still needs a person who owns the facts and the decisions.

The first usable output already had seven pages, three languages, a deep-blue minimalist theme and a contact form. It looked finished, but looking finished is not the same as being correct. Screenshot review showed three defects at once: the background turned white on long pages so the text became almost invisible, the language switcher broke onto a second line on a laptop screen, and the submit button stretched across the whole form. None of these would appear in a quick glance at the top of the home page. Since then I check every page at phone and desktop width instead of trusting the first screen.

The biggest change came from verification. Twenty-two automated tests now check that all 142 text keys exist in Kazakh, Russian and English, that every link works, that there is no horizontal scrolling from 320 to 1920 pixels, that the form rejects bad input and does not inject HTML, and that nothing is loaded from third-party servers. The independent agentic review found problems the tests could not see. The most interesting one was about honesty: my privacy statement said the website uses no cookies, but InfinityFree's own security check sets a cookie for every visitor. My code was correct, but my claim was not. I changed the statement in all three languages. The review also improved my Russian and Kazakh wording, for example “Активности”, which is an anglicism, and “IT бақылау құралдары”, which means control tools rather than controls. I did not accept everything: generating separate pages per language would help search engines, but it is not required and would triple the files before the deadline, so I documented the reason and moved it to the backlog.

I verified the facts on every page myself, read the translations, and checked that no grades, phone number or address are published. I also learned to treat the AI's output as a draft written by a fast but uninformed colleague: useful for structure, code and tests, but it must be checked against the requirements and against reality.

Some limitations remain. The text appears in English for a moment before the selected language loads, search engines see only the English version, the contact form depends on the visitor's e-mail app, and free hosting adds a browser check that blocks automatic validators. There is no photo yet and no real data-analysis project on the Skills page, which honestly reflects where I am now.

My next improvement is to add my first data-analysis project — for example, a small SQL and statistics study with a public dataset — to the Skills page, and after that to generate a separate static page for each language so that Kazakh and Russian visitors and search engines get the right language immediately."""
