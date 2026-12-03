#!/usr/bin/env python3
"""Build 01_Report.pdf from content.py, test results, diagrams and screenshots.
Usage: python3 docs/report/build_report.py [--url https://site] [--date 2026-12-05] [--out dist/01_Report.pdf]"""
import argparse
import html
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402

e = html.escape


def table(headers, rows, widths=None, cls=""):
    cols = "".join(f'<col style="width:{w}">' for w in widths) if widths else ""
    head = "".join(f"<th>{e(h)}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><colgroup>{cols}</colgroup><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def img(path, caption, width="100%"):
    return f'<figure><img src="{(ROOT / path).as_uri()}" style="width:{width}"><figcaption>{e(caption)}</figcaption></figure>'


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def wireframe_desktop():
    return """<div class="wf wf-desk"><div class="wf-bar">DU Name · role &nbsp;&nbsp; [Home][Education][Activities][Skills][Plans][Contact] &nbsp; (ҚАЗ|РУС|ENG)</div>
<div class="wf-row"><div class="wf-col2"><div class="wf-line s"></div><div class="wf-line h"></div><div class="wf-line"></div><div class="wf-line"></div><div class="wf-btns">[Primary] [Secondary]</div></div><div class="wf-circle">photo / DU</div></div>
<div class="wf-line h2"></div><div class="wf-cards"><div></div><div></div><div></div><div></div></div><div class="wf-foot">© footer · Privacy statement · updated</div></div>"""


def wireframe_mobile():
    return """<div class="wf wf-mob"><div class="wf-bar">DU Name<br>(ҚАЗ|РУС|ENG) [≡ Menu]</div>
<div class="wf-circle sm">DU</div><div class="wf-line s"></div><div class="wf-line h"></div><div class="wf-line"></div><div class="wf-line"></div><div class="wf-btns">[Primary] [Secondary]</div>
<div class="wf-cards one"><div></div><div></div><div></div></div><div class="wf-foot">footer</div></div>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="")
    ap.add_argument("--date", default="")
    ap.add_argument("--out", default=str(ROOT / "dist/01_Report.pdf"))
    args = ap.parse_args()

    tests = json.loads((ROOT / "evidence/test-results.json").read_text(encoding="utf-8"))
    tres = {t["id"]: t for t in tests["results"]}
    commit = git("rev-parse", "--short", "HEAD")
    log = git("log", "--reverse", "--format=%h|%ad|%s", "--date=format:%Y-%m-%d %H:%M").splitlines()
    url = args.url or "To be recorded after upload (see 04_Demo.txt)"
    launch = args.date or "To be recorded on upload day"
    nkeys = len(json.loads(subprocess.run(["node", "-e",
        "const fs=require('fs'),vm=require('vm');const c={window:{}};vm.createContext(c);"
        "vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),c);process.stdout.write(JSON.stringify(c.window.I18N.en))",
        str(ROOT / "public/assets/js/i18n/en.js")], capture_output=True, text=True).stdout))

    def res(tc):
        if tc.startswith("M-"):
            return '<span class="pend">manual</span>'
        r = tres[tc]["result"]
        return f'<span class="{"pass" if r == "PASS" else "fail"}">{r}</span>'

    trace_rows = []
    for ac, req, tcs in C.TRACE:
        ids = [x.strip() for x in tcs.split(",")]
        auto = [i for i in ids if i.startswith("TC")]
        status = "PASS" if all(tres[i]["result"] == "PASS" for i in auto) else "FAIL"
        manual = [i for i in ids if i.startswith("M")]
        trace_rows.append((ac, req, tcs, f'<span class="pass">{status}</span>' + (f" + {', '.join(manual)} manual" if manual else "")))

    S = []
    # ---------- cover
    S.append(f"""<section class="cover">
<p class="kicker">KBTU · {e(C.COURSE)}</p>
<h1>Vibe-Coded Personal Website</h1>
<p class="sub">01_Report — requirements, design, implementation, testing, review and launch</p>
<table class="kv"><tbody>
<tr><td>Student</td><td>{e(C.STUDENT)}</td></tr>
<tr><td>Programme</td><td>{e(C.PROGRAMME)}</td></tr>
<tr><td>Public URL (HTTPS)</td><td>{e(url)}</td></tr>
<tr><td>Repository</td><td>GitHub repository link — see 02_Source / 04_Demo.txt</td></tr>
<tr><td>Final commit / tag</td><td><code>{commit}</code> / <code>v1.0</code></td></tr>
<tr><td>Launch date</td><td>{e(launch)}</td></tr>
<tr><td>Vibe-coding platform</td><td>Claude (claude.ai web/desktop app), model Claude Opus 5.5 — free AI tokens only, no subscriptions bought</td></tr>
<tr><td>Hosting</td><td>InfinityFree free hosting + free InfinityFree subdomain (nothing purchased)</td></tr>
<tr><td>Languages of the site</td><td>Kazakh, Russian, English</td></tr>
</tbody></table>
<h2>Contents</h2>
<ol class="toc"><li>T1 Requirements baseline and Agile plan</li><li>T2 Content, privacy and ethical review</li><li>T3 Software design and UML models</li>
<li>T4 Vibe-coded implementation</li><li>T5 Multilingual and accessible experience</li><li>T6 Testing, security and quality improvement</li>
<li>T7 Repository, AI workflow and agentic code review</li><li>T8 Deployment, launch evidence and reflection</li><li>Appendix: commit history, repository map</li></ol>
</section>""")

    # ---------- T1
    S.append(f"""<section><h1>1. Requirements baseline and Agile plan (T1)</h1>
<h2>1.1 Target audience and user goals</h2>{table(["Audience", "Goal"], C.AUDIENCE, ["38%", "62%"])}
<h3>Project goals</h3>{ul(C.GOALS)}
<h2>1.2 Scope, constraints, exclusions and risks</h2>
<div class="two"><div><h3>In scope</h3>{ul(C.SCOPE_IN)}</div><div><h3>Excluded</h3>{ul(C.SCOPE_OUT)}</div></div>
<h3>Constraints</h3>{ul(C.CONSTRAINTS)}
<h3>Risks</h3>{table(["ID", "Risk", "Level", "Mitigation"], C.RISKS, ["10%", "31%", "11%", "48%"])}
<h2>1.3 Functional requirements ({len(C.FR)})</h2>{table(["ID", "Requirement", "Priority"], C.FR, ["10%", "78%", "12%"])}
<h2>1.4 Non-functional requirements ({len(C.NFR)})</h2>{table(["ID", "Quality", "Measurable requirement"], C.NFR, ["11%", "18%", "71%"])}
<h2>1.5 User stories and acceptance criteria</h2>
{"".join(f'<div class="story"><p><b>{s[0]}</b> — {e(s[1])}</p>' + "".join(f'<p class="ac"><b>{a}</b> {e(t)}</p>' for a, t in s[2]) + "</div>" for s in C.STORIES)}
<h2>1.6 Prioritised backlog (MoSCoW)</h2>{table(["ID", "Item", "Priority", "Stories", "Iteration", "Status"], C.BACKLOG, ["7%", "41%", "10%", "14%", "14%", "14%"])}
<h2>1.7 Iterations and supervision checkpoints</h2>
<p><b>Iteration 1 (MVP)</b> — requirements, design, content dictionaries, seven pages, theme, language switcher, contact form, Apache configuration (commits {log[0].split('|')[0]}–{log[4].split('|')[0]}).<br>
<b>Iteration 2 (quality)</b> — automated tests, documentation, diagrams, independent agentic review and its fixes, release tag (commits {log[5].split('|')[0]}–{commit}).<br>
<b>Launch</b> — upload to InfinityFree, deployed-site tests, user test, final evidence.</p>
{table(["Checkpoint", "Presented", "What changed after it"], C.CHECKPOINTS, ["20%", "40%", "40%"])}
</section>""")

    # ---------- T2
    S.append(f"""<section><h1>2. Content, privacy and ethical review (T2)</h1>
<h2>2.1 Content inventory (three languages)</h2>
{table(["Page / item", "Content", "Source & owner", "kk", "ru", "en"], C.INVENTORY, ["14%", "36%", "32%", "6%", "6%", "6%"])}
<p class="note">No photographs, certificates, icons, fonts or other external items are used, so no third-party licences or permissions are needed. The “DU” monogram and the favicon were created for this project. No other person is named or shown on the site, so no permissions had to be obtained.</p>
<h2>2.2 Classification of personal details</h2>{table(["Detail", "Class", "Reason"], C.DATA_CLASS, ["38%", "16%", "46%"])}
<h2>2.3 Privacy and ethical risk assessment</h2>{table(["Risk", "Description", "Controls"], C.ETHICS, ["15%", "32%", "53%"])}
<h2>2.4 Contact method</h2>
<p>The only contact published is a personal e-mail address (dilnarauzakbayeva140@gmail.com), which the owner chose to make public. The contact form runs in the browser, validates the input and opens the visitor's own e-mail app via <code>mailto:</code>. No message is stored on the server and no phone number, messenger handle or address is exposed. The privacy statement (contact page, linked from every footer) says what is stored (only the language choice in localStorage), what the host may log or set (server logs, a __test security cookie), and what is deliberately not published.</p>
</section>""")

    # ---------- T3
    S.append(f"""<section><h1>3. Software design and UML (T3)</h1>
<h2>3.1 Sitemap</h2>{img("docs/diagrams/sitemap.svg", "Figure 1 — Sitemap (source: docs/diagrams/sitemap.mmd)", "78%")}
<h2>3.2 Low-fidelity wireframes</h2>
<div class="wfwrap"><div><p class="cap">Desktop ≥ 1180 px</p>{wireframe_desktop()}</div><div><p class="cap">Mobile 320–720 px</p>{wireframe_mobile()}</div></div>
<p class="note">Inner pages reuse the same frame: page heading + lead text, then a timeline (Education, Plans) or a card grid (subjects, activities, skills). Cards are 3–4 per row on desktop and one per row on mobile.</p>
<h2>3.3 Use-case and sequence diagrams</h2>
{img("docs/diagrams/sequence-language-switch.svg", "Figure 2 — Sequence diagram: switching language (US-02, FR-09). Source: sequence-language-switch.mmd")}
{img("docs/diagrams/sequence-contact-form.svg", "Figure 3 — Sequence diagram: contact form (US-05, FR-07). Source: sequence-contact-form.mmd", "85%")}
<p class="note">An editable PlantUML use-case diagram (docs/diagrams/use-case.puml) lists the visitor's use cases (read introduction, view education, view activities/skills/plans, switch language, prepare e-mail, read privacy statement) and the owner's (update dictionaries, build and test, deploy).</p>
<h2>3.4 Component and class diagrams</h2>
{img("docs/diagrams/component-architecture.svg", "Figure 4 — Component diagram (source: component-architecture.mmd)")}
{img("docs/diagrams/class-main-js.svg", "Figure 5 — Class diagram of main.js responsibilities (source: class-main-js.mmd)", "80%")}
<h2>3.5 Architecture</h2>
<p><b>Architecture.</b> A static, client-side website. InfinityFree's Apache-compatible server sends plain files over HTTPS. <code>.htaccess</code> adds the HTTPS redirect, the UTF-8 charset, the custom 404 page and the security headers. There is no server-side code and no database.</p>
<p><b>Page and component structure.</b> Seven HTML pages share one layout: skip link, header with monogram, language switch, menu, main, footer. The layout is generated by <code>tools/build_pages.py</code>. Pages are built from a few reusable CSS components: card, card grid, timeline, button, check-list and form field. All of them are styled from design tokens in <code>style.css</code>.</p>
<p><b>Navigation.</b> The same six-item menu appears on every page, and <code>aria-current="page"</code> marks the current one. Below 900 px the menu collapses behind a “Menu” button that has <code>aria-expanded</code> and closes with Escape. The home page cards and the footer privacy link give second paths to the content.</p>
<p><b>Language switching.</b> Every visible string has a <code>data-i18n</code> key, and <code>data-i18n-attr</code> covers translatable attributes. <code>main.js</code> chooses the language in this order: <code>?lang=</code> in the URL, then the saved choice, then the browser language, then English. It then replaces the text and updates <code>&lt;html lang&gt;</code>, <code>&lt;title&gt;</code>, the meta description, the button state and every internal link (adds <code>?lang=</code>). If a key is missing in one language, the English text is shown instead.</p>
<p><b>Storage.</b> Only the language code is stored, in <code>localStorage["site-lang"]</code>, and the code is wrapped in try/catch so the site still works if storage is blocked. Content is stored as JavaScript dictionaries (<code>assets/js/i18n/*.js</code>). The source of truth is the Git repository, with a release tag and a ZIP archive as backups.</p>
<h2>3.6 Design decisions and trade-offs</h2>{table(["ID", "Decision", "Benefits", "Trade-offs / costs"], C.DECISIONS, ["9%", "25%", "33%", "33%"])}
<h2>3.7 Reuse and licences</h2>
<p>The shipped website contains no third-party component: no framework, library, font, icon set or image. Only the design ideas from the reference sites were reused: Karpathy's restrained visual design, Lex Fridman's simple navigation, and Mihail Eric's concise identity. No code or assets were copied from them. Reuse inside the project is through the shared layout generator and the CSS components. The code is under the MIT licence and the personal content is © the owner. Development-only tools, which are not uploaded: Playwright (Apache-2.0), Mermaid CLI (MIT), Python standard library (PSF).</p>
</section>""")

    # ---------- T4
    S.append(f"""<section><h1>4. Vibe-coded implementation (T4)</h1>
<h2>4.1 AI assistant, initial prompt and first output</h2>
<p><b>Tool:</b> Claude (claude.ai), model Claude Opus 5.5, used on 4 December 2026. The assistant ran in an agent workspace where it could write files, run Python/Node and drive a headless Chrome for testing.</p>
<p><b>Exact initial prompt (exchange E1):</b></p><pre>@"/mnt/user-data/uploads/a78079db-Lesson_14_-_Software_Engineering_-_TSIS_01.pdf" жасап бер талапка сай етып толык</pre>
<p class="note">(“Do it according to the requirements, completely.”) The assistant did not generate code. It asked 10 questions about personal facts, design and report language, because a truthful site cannot be generated without them.</p>
<p><b>Exact implementation prompt (exchange E2, the first prompt that produced code):</b></p>
<pre>1. Аты-жөнің Uzakbayeva Dilnara  KBTU-дағы факультет, мамандық, курс SITE, IS, 3
2. Бітірген мектебің: #3, Aqtobe, 2024.
3. KBTU-да оқыған пәндерің Algorithms and Data Structures Computer Architecture Databases Physical education Russian Language Statistics IT Audit ) және әрқайсысынан не үйрендің (өзің толтыра салшы
4. Хоббилерің, жетістіктерің Серуендеу, информатика олимпиада менторство және сабақтан тыс істерің сабақтан тыс жұмыс жасаймын
5. Жобаларың: жоқ
6. Болашақ жоспарларың: магистр Корея, дата аналитик болу
7. Байланыс: ... dilnarauzakbayeva140@gmail.com ...
8. Фото ... кейін өзің қосасың.
9. Дизайн: ... кою кок минимализм
10. Есептің тілі: ... англ</pre>
<p><b>First usable output:</b> commits {log[0].split('|')[0]}…{log[4].split('|')[0]}: three dictionaries, seven generated pages, stylesheet, <code>main.js</code>, <code>.htaccess</code>. The first screenshots showed defects D-01…D-03 (Section 6.4), which were fixed before the code was committed.</p>
<h2>4.2 Implementation</h2>
<ul><li><b>Semantic HTML:</b> <code>header</code>, <code>nav</code>, <code>main</code>, <code>section</code> with <code>aria-labelledby</code>, <code>article</code> cards, <code>ol</code> timelines, <code>footer</code>; one <code>h1</code> per page; real <code>label</code> elements for every form field.</li>
<li><b>Maintainable CSS:</b> one stylesheet, design tokens in <code>:root</code>, 8 commented sections, mobile breakpoints at 900/720/380 px, <code>prefers-reduced-motion</code> support, no inline styles.</li>
<li><b>JavaScript:</b> one strict-mode IIFE (~280 lines) with four parts (i18n, navigation, e-mail, form), no dependencies, no <code>innerHTML</code> (DOM text nodes only), no inline scripts (CSP-compatible).</li>
<li><b>Content separated from presentation:</b> all text lives in <code>i18n/kk.js</code>, <code>ru.js</code> and <code>en.js</code> ({nkeys} keys each). The HTML holds structure and the English no-JS fallback (TC-20 keeps it identical to en.js).</li>
<li><b>Animations:</b> CSS fade-up on load, hover lift on cards, animated menu icon. All are disabled under reduced motion.</li></ul>
<h2>4.3 Inspection and clean-up of generated files</h2>
{table(["Check", "Result"], [
        ("Unused code", "Removed a dead loop in tests (R-05); the JS has no unused functions; no unused CSS components (every class appears in the generator)."),
        ("Placeholder text", "None. TC-04 scans for lorem ipsum, TODO, FIXME and “your name here”. The missing Telegram handle and photo were left out rather than shown as placeholders."),
        ("Fabricated claims", "Every claim traced to the owner's answers. Subject descriptions describe course topics, not personal results. “No projects yet” is stated honestly. Achievements are limited to olympiad mentoring as stated by the owner."),
        ("Exposed secrets", "None. No API keys, passwords or tokens exist in the project. .htaccess denies hidden files. TC-04 scans for secret patterns."),
        ("Unnecessary packages", "The shipped site has zero dependencies. The test tools (Playwright, Mermaid CLI) are development-only and are not uploaded."),
    ], ["25%", "75%"])}
</section>""")

    # ---------- T5
    S.append(f"""<section><h1>5. Three-language and accessible experience (T5)</h1>
<h2>5.1 Coverage</h2>
<p>All {nkeys} text keys exist in Kazakh, Russian and English: navigation, page content, buttons, form labels, validation and status messages, page titles, meta descriptions, ARIA labels, the skip link and the 404 page. TC-02 checks that the key sets are identical and that no value is empty. TC-21 checks that no accessible name is left in one language. The language switch is in the header of every page (TC-06). It keeps the current page and survives navigation and reload (TC-07). A <code>?lang=</code> link can be shared (TC-08).</p>
<h2>5.2 Encoding and language declaration</h2>
<p>Every page declares <code>&lt;meta charset="utf-8"&gt;</code>, and <code>.htaccess</code> sets <code>AddDefaultCharset UTF-8</code>. <code>&lt;html lang&gt;</code> is switched to kk, ru or en, and each language button carries its own <code>lang</code> attribute. TC-18 confirms that the document encoding is UTF-8 and that the Kazakh letters ә ғ қ ң ө ұ ү і render. M-01 repeats the check on the deployed site.</p>
<h2>5.3 Terminology glossary (consistency across translations)</h2>{table(["English", "Қазақша", "Русский"], C.GLOSSARY, ["33%", "34%", "33%"])}
<h2>5.4 Translation review</h2>
<p>The AI drafted the translations from the owner's facts. An independent review agent then compared kk.js and ru.js with en.js (R-06, R-07). It found these problems, and all were corrected:</p>
<ul><li>anglicisms (“Активности”)</li>
<li>ungrammatical phrases (“баланс к долгим часам”)</li>
<li>meaning shifts (“дұрыс шешім” instead of “better decisions”; “бақылау құралдары” instead of controls)</li>
<li>a missing word (“сервердің”)</li></ul>
<p><b>Owner review:</b> before submission the owner reads every page in Kazakh and in Russian on the deployed site and confirms the shared terminology in the glossary. Automated translation was used only as a draft; any wording the owner changes goes into all three dictionaries.</p>
<h2>5.5 Accessibility</h2>
<ul><li>Skip link and focusable <code>main</code> (TC-13); visible 3 px focus outline.</li>
<li>Contrast of every colour pair is between 7.25:1 and 14.79:1 (TC-14: {e(tres['TC-14']['detail'])}).</li>
<li>Form: real labels, <code>aria-invalid</code>, <code>aria-describedby</code> error texts, an <code>aria-live</code> status region and focus on the first error (TC-11).</li>
<li>Mobile menu with <code>aria-expanded</code> and <code>aria-controls</code> that closes with Escape (TC-10); language buttons with <code>aria-pressed</code>.</li>
<li>The monogram is <code>role="img"</code> with a translated label. Decorative elements are <code>aria-hidden</code>. Motion is disabled when the visitor prefers reduced motion.</li></ul>
<h2>5.6 Screenshots</h2>
<div class="shots3">{img("evidence/screenshots/index_kk_mobile.png", "Home — Kazakh, 390 px")}{img("evidence/screenshots/index_ru_mobile.png", "Home — Russian, 390 px")}{img("evidence/screenshots/mobile_menu_open_kk.png", "Mobile menu open — Kazakh")}</div>
{img("evidence/screenshots/index_en_desktop.png", "Home — English, desktop 1366 px", "88%")}
</section>""")

    # ---------- T6
    test_rows = [(t["id"], e(t["name"]), e(t["covers"]), res(t["id"]), e(t["detail"])) for t in tests["results"]]
    S.append(f"""<section><h1>6. Testing, security and quality (T6)</h1>
<h2>6.1 Requirements traceability (acceptance criterion → test → result)</h2>
{table(["AC", "Requirements", "Tests", "Result"], trace_rows, ["10%", "24%", "36%", "30%"])}
<h2>6.2 Executed automated tests ({len(tests['results'])})</h2>
<p class="note">Run with <code>python3 tests/run_tests.py</code> (Playwright + Google Chrome, local server) on {e(tests['run_at'])}. Results are in evidence/test-results.json and the screenshots in evidence/screenshots/. The same suite runs against the hosted site with <code>--url</code>.</p>
{table(["ID", "Test", "Covers", "Result", "Evidence"], test_rows, ["8%", "30%", "13%", "9%", "40%"], "small")}
<h2>6.3 Manual tests (by the student, on the deployed site)</h2>
{table(["ID", "Procedure", "Covers"], C.MANUAL, ["8%", "70%", "22%"])}
<p class="note">Protocol for the user test: one participant (a classmate or family member) does the five tasks on their own phone without help. Record the time per task, any hesitation and their comments. Add the date and the participant's role (not their name) to Section 8.</p>
<h2>6.4 Defects found and corrected</h2>{table(["ID", "Found by", "Defect", "Correction", "Status"], C.DEFECTS, ["8%", "14%", "33%", "31%", "14%"])}
<h2>6.5 Security and dependability review</h2>
{table(["Area", "Implementation", "Verification"], [
        ("HTTPS", "Free InfinityFree SSL certificate; .htaccess 301 redirect to https; HSTS (max-age 1 year); CSP upgrade-insecure-requests", "M-01: padlock, http→https redirect, response headers"),
        ("Input validation", "Name 2–60 characters, e-mail pattern ≤ 120 characters, message 10–1000 characters; maxlength attributes; values encoded with encodeURIComponent; output only through textContent and DOM nodes", "TC-11, TC-12 (script tag not injected)"),
        ("Content-Security-Policy", "default-src 'self', no inline script or style, form-action 'none', frame-ancestors 'none', object-src 'none'", "No console errors under CSP (TC-19); headers checked on host (M-01)"),
        ("Secret handling", "No secrets exist; hosting and GitHub passwords are not in the repository or 04_Demo.txt; hidden files blocked", "TC-04 scan"),
        ("Authentication", "Not implemented (optional in the brief). No private content is published, so no protected area is needed", "Scope decision, Section 1.2"),
        ("Graceful failure", "Storage errors caught; missing key falls back to English; English content and menu work without JS; custom 404 page", "TC-16, TC-17, TC-22"),
        ("Privacy", "No cookies, trackers or third-party requests from the site's code; the host's __test cookie is disclosed", "TC-15, M-01"),
        ("Backup", "Git history on GitHub, annotated tag v1.0, release ZIP kept locally and in e-mail submission", "Section 8"),
    ], ["16%", "54%", "30%"])}
</section>""")

    # ---------- T7
    S.append(f"""<section><h1>7. Repository, AI workflow and agentic code review (T7)</h1>
<h2>7.1 Repository</h2>
<p>The Git repository has {len(log)} meaningful commits, written in the imperative mood with one logical change each (Appendix A). It includes <code>README.md</code> (features, repository map, commands, deployment, licences) and <code>AGENTS.md</code> (scope, hard rules, commands, conventions and acceptance criteria for AI agents). It also includes the diagram sources, the tests, the evidence and the <code>LICENSE</code>.</p>
<h2>7.2 AI exchanges and context engineering</h2>
<p>All exchanges are reproduced with their exact prompts and complete responses in <b>03_AI_Evidence.pdf</b>. Tool: Claude (claude.ai), model Claude Opus 5.5. A summary:</p>
{table(["#", "Purpose", "Summary"], [
        ("E1", "Planning", "Requirements PDF + one-line prompt. The AI asked 10 clarifying questions and listed the deliverables and what the student must do personally."),
        ("E2", "Implementation", "Ten personal facts → site, tests, documentation and diagrams generated, with screenshot-driven debugging of D-01…D-03."),
        ("E3", "Review", "Independent review agent prompted with requirements, repository map and files → findings R-01…R-08."),
        ("E4–E6", "Testing / debugging / refactoring", "Exchanges after deployment: deployed-site tests, fixes of any hosted-only issues, refactoring — see 03_AI_Evidence."),
    ], ["8%", "22%", "70%"])}
<p><b>Context engineering.</b> The prompts did not rely on vague requests such as “make a website”. They supplied:</p>
<ul><li>the full assignment PDF</li>
<li>the owner's facts as a numbered list</li>
<li>the constraints: free hosting, no purchases, truthful content</li>
<li>a repository map</li>
<li>the relevant files to read (README, AGENTS.md, main.js, dictionaries, .htaccess, tests)</li>
<li>a required output format with severity, file:line, evidence and fix</li></ul>
<p>AGENTS.md now holds this context permanently for any future agent.</p>
<h2>7.3 Agentic code review — decisions</h2>
<p>The review prompt asked an independent agent to check the code against the requirements, security, accessibility, maintainability and translation quality. Every important finding was verified by reading the referenced lines and by tests before it was acted on:</p>
<ul><li><b>Accepted:</b> 5 findings (R-01, R-02, R-03, R-06/07, R-08)</li>
<li><b>Corrected:</b> 1 finding (R-05)</li>
<li><b>Rejected:</b> 1 finding (R-04)</li></ul>
{table(["ID", "Sev.", "Finding", "Decision", "Reason and evidence"], C.REVIEW_DECISIONS, ["9%", "11%", "27%", "11%", "42%"], "small")}
</section>""")

    # ---------- T8
    words = len(C.REFLECTION.split())
    S.append(f"""<section><h1>8. Deployment, launch evidence and reflection (T8)</h1>
<h2>8.1 Deployment procedure (InfinityFree)</h2>
<ol><li>Create an InfinityFree account and a hosting account with a <b>free subdomain</b>. Nothing is purchased.</li>
<li>Request the free SSL certificate in the control panel and wait until it is issued and installed.</li>
<li>In the File Manager (or FTP), delete the default page in <code>htdocs/</code>. Then upload the contents of <code>public/</code>, including the hidden <code>.htaccess</code>.</li>
<li>Open the <b>https://</b> address, then run the manual checks M-01…M-03 and <code>tests/run_tests.py --url</code>.</li>
<li>Record the URL, the final commit, the date and screenshots, and tag the release <code>v1.0</code>.</li></ol>
<h2>8.2 Launch evidence</h2>
{table(["Item", "Value"], [("Public URL", e(url)), ("Final commit", f"<code>{commit}</code> (tag v1.0)"), ("Launch date", e(launch)),
        ("Screenshots", "Local release in Sections 5.6 and 6; hosted-site screenshots added after upload"),
        ("Hosting limitations", "See 8.3")], ["25%", "75%"])}
<h2>8.3 Hosting limitations</h2>
<ul><li>InfinityFree's browser-security check runs JavaScript and sets a <code>__test</code> cookie on the first visit. Non-browser clients, such as the W3C validator by URL or curl, may be blocked. Validation is therefore done locally and in a real browser.</li>
<li>Free hosting has daily hit and file-count (inode) limits and a 10 MB file-size limit. The site uses about 20 files and about 100 KB, so it stays well within these.</li>
<li>PHP mail() is not available, which is why the contact form uses mailto (DD-03).</li>
<li>Whether <code>mod_headers</code> security headers are applied depends on the host. They are wrapped in <code>IfModule</code> and must be checked in M-01.</li>
<li>Issuing the SSL certificate can take some time. Until it is issued the site must not be submitted, because the HTTPS URL is required.</li>
<li>Inactive free accounts can be suspended, so the source and the release ZIP are kept in Git as the backup.</li></ul>
<h2>8.4 Reflection ({words} words)</h2>
<div class="reflection">{"".join(f"<p>{e(p)}</p>" for p in C.REFLECTION.split(chr(10) + chr(10)))}</div>
</section>""")

    # ---------- appendix
    S.append(f"""<section><h1>Appendix A — Commit history</h1>
{table(["Commit", "Date", "Message"], [(f"<code>{h}</code>", d, e(m)) for h, d, m in (l.split("|", 2) for l in log)], ["11%", "19%", "70%"], "small")}
<h1>Appendix B — Repository map</h1>
<pre>public/            website (upload to htdocs): 7 HTML pages, .htaccess, robots.txt
  assets/css/      style.css
  assets/js/       main.js, i18n/kk.js, i18n/ru.js, i18n/en.js
  assets/img/      favicon.svg
tools/             build_pages.py (shared layout generator)
tests/             run_tests.py (22 automated tests)
docs/diagrams/     *.mmd (Mermaid), use-case.puml (PlantUML), rendered *.svg
docs/report/       sources of this report
evidence/          test-results.json, screenshots/
README.md · AGENTS.md · LICENSE</pre></section>""")

    css = (HERE / "report.css").read_text(encoding="utf-8")
    doc = f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>01_Report — {e(C.STUDENT)}</title><style>{css}</style></head><body>{''.join(S)}</body></html>"
    out_html = HERE / "01_Report.html"
    out_html.write_text(doc, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page()
        pg.goto(out_html.as_uri())
        pg.wait_for_timeout(500)
        pg.pdf(path=args.out, format="A4", print_background=True,
               margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"},
               display_header_footer=True,
               header_template="<div></div>",
               footer_template=f"<div style='font-size:8px;width:100%;text-align:center;color:#666'>{e(C.STUDENT)} · TSIS #01 · page <span class='pageNumber'></span>/<span class='totalPages'></span></div>")
        b.close()
    print("written", args.out, "| reflection words:", words, "| keys:", nkeys)


if __name__ == "__main__":
    main()
