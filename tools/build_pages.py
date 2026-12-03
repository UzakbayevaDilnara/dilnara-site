#!/usr/bin/env python3
"""Build the static HTML pages in public/ from one shared layout.

Why: the header, language switcher, navigation and footer are identical on
every page. Keeping them in one place (LAYOUT below) means a navigation change
is made once and cannot drift between pages. The output is plain static HTML
that works on InfinityFree without PHP or a build server.

Usage:  python3 tools/build_pages.py
Text content lives in public/assets/js/i18n/*.js; the English text written
here is only the no-JavaScript fallback and must match en.js.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

NAV = [
    ("home", "index.html", "nav.home", "Home"),
    ("education", "education.html", "nav.education", "Education"),
    ("activities", "activities.html", "nav.activities", "Activities"),
    ("skills", "skills.html", "nav.skills", "Skills &amp; projects"),
    ("plans", "plans.html", "nav.plans", "Future plans"),
    ("contact", "contact.html", "nav.contact", "Contact"),
]

LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="Dilnara Uzakbayeva">
  <meta name="theme-color" content="#0a1a3a">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css">
  <script src="assets/js/i18n/en.js" defer></script>
  <script src="assets/js/i18n/kk.js" defer></script>
  <script src="assets/js/i18n/ru.js" defer></script>
  <script src="assets/js/main.js" defer></script>
</head>
<body data-page="{page}">
  <a class="skip-link" href="#main" data-i18n="skip">Skip to main content</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html">
        <span class="brand-mark" aria-hidden="true">DU</span>
        <span class="brand-text">
          <span class="brand-name" data-i18n="site.name">Dilnara Uzakbayeva</span>
          <span class="brand-role" data-i18n="site.role">Information Systems student, KBTU</span>
        </span>
      </a>
      <div class="header-tools">
        <div class="lang-switch" role="group" aria-label="Choose language" data-i18n-attr="aria-label:lang.label">
          <button type="button" class="lang-btn" data-lang="kk" lang="kk" aria-label="Қазақша" aria-pressed="false">ҚАЗ</button>
          <button type="button" class="lang-btn" data-lang="ru" lang="ru" aria-label="Русский" aria-pressed="false">РУС</button>
          <button type="button" class="lang-btn" data-lang="en" lang="en" aria-label="English" aria-pressed="true">ENG</button>
        </div>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
          <span class="nav-toggle-icon" aria-hidden="true"></span>
          <span data-i18n="nav.menu">Menu</span>
        </button>
      </div>
      <nav id="site-nav" class="site-nav" aria-label="Main navigation" data-i18n-attr="aria-label:nav.label">
        <ul>
{nav}
        </ul>
      </nav>
    </div>
  </header>

  <main id="main" tabindex="-1">
{body}
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <p data-i18n="footer.copy">© 2026 Dilnara Uzakbayeva. Personal student website.</p>
      <p><a href="contact.html#privacy" data-i18n="footer.privacy">Privacy statement</a> · <span data-i18n="footer.updated">Last updated: December 2026</span></p>
    </div>
  </footer>
</body>
</html>
"""


def nav_html(current: str) -> str:
    items = []
    for page, href, key, label in NAV:
        cur = ' aria-current="page"' if page == current else ""
        items.append(f'          <li><a href="{href}"{cur} data-i18n="{key}">{label}</a></li>')
    return "\n".join(items)


def t(key: str, text: str, tag: str = "span", cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-i18n="{key}">{text}</{tag}>'


# ---------------------------------------------------------------- page bodies
HOME = """    <section class="hero container">
      <div class="hero-text reveal">
        <p class="kicker" data-i18n="home.kicker">Information Systems · KBTU · 3rd year</p>
        <h1 data-i18n="home.title">Hi, I'm Dilnara.</h1>
        <p class="lead" data-i18n="home.intro">I am a third-year Information Systems student at the School of Information Technology and Engineering (SITE) of Kazakh-British Technical University in Almaty. I am interested in data, databases and how information systems help people make better decisions.</p>
        <p class="actions">
          <a class="btn btn-primary" href="education.html" data-i18n="home.cta.education">My education</a>
          <a class="btn btn-ghost" href="contact.html" data-i18n="home.cta.contact">Get in touch</a>
        </p>
      </div>
      <div class="hero-avatar reveal" role="img" aria-label="Monogram of Dilnara Uzakbayeva" data-i18n-attr="aria-label:home.avatar">
        <span aria-hidden="true">DU</span>
      </div>
    </section>

    <section class="container section reveal" aria-labelledby="glance-title">
      <h2 id="glance-title" data-i18n="home.glance.title">At a glance</h2>
      <ul class="glance">
        <li data-i18n="home.glance.1">3rd-year Information Systems student, KBTU SITE</li>
        <li data-i18n="home.glance.2">Graduated from School No. 3 in Aktobe in 2024</li>
        <li data-i18n="home.glance.3">Mentor for school informatics olympiad participants</li>
        <li data-i18n="home.glance.4">Goal: a master's degree in South Korea and a career as a data analyst</li>
      </ul>
    </section>

    <section class="container section reveal" aria-labelledby="explore-title">
      <h2 id="explore-title" data-i18n="home.explore.title">On this site</h2>
      <div class="grid cards">
        <a class="card card-link" href="education.html"><h3 data-i18n="nav.education">Education</h3><p data-i18n="home.card.education">University, school and the subjects I have completed.</p></a>
        <a class="card card-link" href="activities.html"><h3 data-i18n="nav.activities">Activities</h3><p data-i18n="home.card.activities">Hobbies, olympiad mentoring and life outside lectures.</p></a>
        <a class="card card-link" href="skills.html"><h3 data-i18n="nav.skills">Skills &amp; projects</h3><p data-i18n="home.card.skills">What I can do and the projects I have built.</p></a>
        <a class="card card-link" href="plans.html"><h3 data-i18n="nav.plans">Future plans</h3><p data-i18n="home.card.plans">Where I am heading next.</p></a>
      </div>
    </section>"""

SUBJECTS = [
    ("ads", "Algorithms and Data Structures", "Complexity analysis (Big-O), sorting and searching, stacks, queues, trees, hash tables and graphs — and how to choose the right structure for a problem."),
    ("arch", "Computer Architecture", "How a computer works below the code: number systems, logic gates, processor structure, the memory hierarchy and the basics of assembly language."),
    ("db", "Databases", "Relational modelling, ER diagrams, normalisation and SQL: designing a schema and getting answers from data with joins and aggregation."),
    ("stat", "Statistics", "Descriptive statistics, probability distributions, sampling, confidence intervals and hypothesis testing — the foundation of data analysis."),
    ("audit", "IT Audit", "Evaluating IT controls, risks and compliance: how organisations check that their information systems are secure, reliable and well governed."),
    ("rus", "Russian Language", "Academic and professional Russian: structured writing, presentations and communication in a work context."),
    ("pe", "Physical Education", "Regular physical activity and teamwork — a healthy balance to long hours at the computer."),
]
subj_cards = "\n".join(
    f'        <article class="card"><h3 data-i18n="subj.{k}.title">{ti}</h3><p data-i18n="subj.{k}.text">{tx}</p></article>'
    for k, ti, tx in SUBJECTS
)

EDUCATION = f"""    <section class="container page-head reveal">
      <h1 data-i18n="edu.title">Education</h1>
      <p class="lead" data-i18n="edu.lead">Where I study now, where I came from, and what I have learned along the way.</p>
    </section>

    <section class="container section reveal" aria-label="Education timeline" data-i18n-attr="aria-label:edu.timeline.label">
      <ol class="timeline">
        <li class="timeline-item">
          <h2 data-i18n="edu.kbtu.title">Kazakh-British Technical University (KBTU)</h2>
          <p class="meta" data-i18n="edu.kbtu.meta">Almaty · 2024 — present</p>
          <p data-i18n="edu.kbtu.text">Bachelor's programme in Information Systems at the School of Information Technology and Engineering (SITE). I am currently in my third year.</p>
        </li>
        <li class="timeline-item">
          <h2 data-i18n="edu.school.title">School No. 3, Aktobe</h2>
          <p class="meta" data-i18n="edu.school.meta">Aktobe · graduated in 2024</p>
          <p data-i18n="edu.school.text">Secondary school education, completed in 2024, before I moved to Almaty to study at KBTU.</p>
        </li>
      </ol>
    </section>

    <section class="container section reveal" aria-labelledby="subjects-title">
      <h2 id="subjects-title" data-i18n="edu.subjects.title">Completed subjects</h2>
      <p data-i18n="edu.subjects.lead">A selection of courses I have completed at KBTU and what I took away from each.</p>
      <div class="grid cards">
{subj_cards}
      </div>
      <p class="note" data-i18n="edu.subjects.note">Grades are intentionally not published on this website.</p>
    </section>"""

ACTIVITIES = """    <section class="container page-head reveal">
      <h1 data-i18n="act.title">Hobbies, achievements &amp; activities</h1>
      <p class="lead" data-i18n="act.lead">What I do outside lectures and what keeps me motivated.</p>
    </section>

    <section class="container section reveal" aria-labelledby="extra-title">
      <h2 id="extra-title" data-i18n="act.extra.title">Achievements &amp; extracurricular activities</h2>
      <div class="grid cards cards-2">
        <article class="card"><h3 data-i18n="act.mentor.title">Informatics olympiad mentoring</h3><p data-i18n="act.mentor.text">I mentor school students who are preparing for informatics olympiads. I help them practise problem solving and understand algorithmic ideas — and explaining a topic to someone else is the best way to understand it myself.</p></article>
        <article class="card"><h3 data-i18n="act.work.title">Working alongside my studies</h3><p data-i18n="act.work.text">Besides my classes, I also work. Combining work and university has taught me time management, responsibility and how to keep deadlines.</p></article>
      </div>
    </section>

    <section class="container section reveal" aria-labelledby="hobbies-title">
      <h2 id="hobbies-title" data-i18n="act.hobbies.title">Hobbies</h2>
      <div class="grid cards cards-2">
        <article class="card"><h3 data-i18n="act.walk.title">Walking</h3><p data-i18n="act.walk.text">Long walks are how I rest. A walk helps me clear my head after studying and often brings the best ideas for a problem I am stuck on.</p></article>
      </div>
    </section>"""

SKILLS_LIST = [
    ("data", "Data &amp; databases", "SQL, relational modelling, ER diagrams, normalisation."),
    ("analysis", "Data analysis", "Descriptive statistics, probability, hypothesis testing."),
    ("cs", "Computer science foundations", "Algorithms and data structures, computer architecture."),
    ("gov", "Information systems governance", "IT audit, IT controls and risk assessment."),
    ("web", "Web development", "Semantic HTML, CSS and JavaScript — used to build this website."),
    ("lang", "Languages", "Kazakh, Russian, English."),
]
skill_cards = "\n".join(
    f'        <article class="card"><h3 data-i18n="skills.{k}.title">{ti}</h3><p data-i18n="skills.{k}.text">{tx}</p></article>'
    for k, ti, tx in SKILLS_LIST
)

SKILLS = f"""    <section class="container page-head reveal">
      <h1 data-i18n="skills.title">Skills &amp; projects</h1>
      <p class="lead" data-i18n="skills.lead">Skills I have built through my coursework, and the projects where I apply them.</p>
    </section>

    <section class="container section reveal" aria-labelledby="skills-title">
      <h2 id="skills-title" data-i18n="skills.groups.title">Skills</h2>
      <div class="grid cards">
{skill_cards}
      </div>
    </section>

    <section class="container section reveal" aria-labelledby="projects-title">
      <h2 id="projects-title" data-i18n="skills.projects.title">Projects</h2>
      <div class="grid cards cards-2">
        <article class="card card-accent">
          <h3 data-i18n="proj.site.title">This website</h3>
          <p class="meta" data-i18n="proj.site.meta">2026 · Software Engineering course, KBTU</p>
          <p data-i18n="proj.site.text">A trilingual (Kazakh, Russian, English) responsive personal website built through a documented vibe-coding process: requirements, UML design, AI-assisted implementation, testing, code review and deployment on InfinityFree. No frameworks and no trackers.</p>
        </article>
        <article class="card">
          <h3 data-i18n="proj.next.title">Coming next</h3>
          <p data-i18n="proj.next.text">I plan to publish small data-analysis projects here as I build my portfolio for a data analyst career.</p>
        </article>
      </div>
    </section>"""

PLANS = """    <section class="container page-head reveal">
      <h1 data-i18n="plans.title">Future plans</h1>
      <p class="lead" data-i18n="plans.lead">My direction for the next few years.</p>
    </section>

    <section class="container section reveal" aria-label="Roadmap" data-i18n-attr="aria-label:plans.roadmap.label">
      <ol class="timeline">
        <li class="timeline-item"><h2 data-i18n="plans.1.title">Finish my bachelor's degree</h2><p data-i18n="plans.1.text">Complete the Information Systems programme at KBTU with a strong focus on databases, statistics and data.</p></li>
        <li class="timeline-item"><h2 data-i18n="plans.2.title">Master's degree in South Korea</h2><p data-i18n="plans.2.text">Continue my studies with a master's programme in South Korea in a field connected to data analytics.</p></li>
        <li class="timeline-item"><h2 data-i18n="plans.3.title">Become a data analyst</h2><p data-i18n="plans.3.text">Work as a data analyst: turn raw data into clear answers that help organisations make decisions.</p></li>
      </ol>
    </section>

    <section class="container section reveal" aria-labelledby="steps-title">
      <h2 id="steps-title" data-i18n="plans.steps.title">Next steps</h2>
      <ul class="checklist">
        <li data-i18n="plans.steps.1">Strengthen SQL and statistics beyond the course material.</li>
        <li data-i18n="plans.steps.2">Learn Python for data analysis and data visualisation.</li>
        <li data-i18n="plans.steps.3">Build a small portfolio of analytical projects.</li>
        <li data-i18n="plans.steps.4">Prepare for master's applications abroad.</li>
      </ul>
    </section>"""

CONTACT = """    <section class="container page-head reveal">
      <h1 data-i18n="contact.title">Contact</h1>
      <p class="lead" data-i18n="contact.lead">The best way to reach me is by email.</p>
      <p class="email-line"><span class="meta" data-i18n="contact.email.label">Email</span>
        <span id="email-link" class="email" data-user="dilnarauzakbayeva140" data-domain="gmail.com">dilnarauzakbayeva140 [at] gmail.com</span></p>
    </section>

    <section class="container section reveal" aria-labelledby="form-title">
      <h2 id="form-title" data-i18n="contact.form.title">Write a message</h2>
      <p class="note" data-i18n="contact.form.note">This form does not send or store anything on a server. It checks your message and prepares an email in your own email app.</p>
      <p class="note nojs-note" data-i18n="contact.nojs">The form needs JavaScript. Please write to the e-mail address above.</p>
      <form id="contact-form" class="form" novalidate>
        <div id="form-status" class="form-status" role="status" aria-live="polite"></div>
        <div class="field">
          <label for="cf-name" data-i18n="contact.form.name">Your name</label>
          <input id="cf-name" name="name" type="text" autocomplete="name" maxlength="60" required aria-describedby="cf-name-err">
          <p id="cf-name-err" class="field-error" hidden></p>
        </div>
        <div class="field">
          <label for="cf-email" data-i18n="contact.form.email">Your email</label>
          <input id="cf-email" name="email" type="email" autocomplete="email" maxlength="120" required aria-describedby="cf-email-err">
          <p id="cf-email-err" class="field-error" hidden></p>
        </div>
        <div class="field">
          <label for="cf-message" data-i18n="contact.form.message">Message</label>
          <textarea id="cf-message" name="message" rows="6" maxlength="1000" required aria-describedby="cf-message-err"></textarea>
          <p id="cf-message-err" class="field-error" hidden></p>
        </div>
        <button class="btn btn-primary" type="submit" data-i18n="contact.form.submit">Prepare email</button>
      </form>
    </section>

    <section id="privacy" class="container section reveal" aria-labelledby="privacy-title">
      <h2 id="privacy-title" data-i18n="privacy.title">Privacy statement</h2>
      <ul class="privacy">
        <li data-i18n="privacy.1">This is a static personal website. Its own code sets no cookies and uses no analytics or trackers, and it does not collect personal data.</li>
        <li data-i18n="privacy.2">The only thing saved in your browser is your language choice (in local storage). You can clear it at any time in your browser settings.</li>
        <li data-i18n="privacy.3">The contact form works entirely in your browser: it only opens your own email app, nothing is sent to or stored on this server.</li>
        <li data-i18n="privacy.4">The hosting provider (InfinityFree) runs a browser security check that may set a technical cookie (__test), and may keep standard server logs, such as IP addresses, under its own privacy policy.</li>
        <li data-i18n="privacy.5">I deliberately do not publish my phone number, home address, grades or personal documents.</li>
      </ul>
    </section>"""

NOTFOUND = """    <section class="container page-head notfound reveal">
      <p class="kicker">404</p>
      <h1 data-i18n="nf.title">Page not found</h1>
      <p class="lead" data-i18n="nf.text">The page you are looking for does not exist or has been moved.</p>
      <p><a class="btn btn-primary" href="index.html" data-i18n="nf.back">Back to the home page</a></p>
    </section>"""

PAGES = [
    ("index.html", "home", HOME,
     "Dilnara Uzakbayeva — Information Systems student at KBTU",
     "Personal website of Dilnara Uzakbayeva, a third-year Information Systems student at KBTU (SITE)."),
    ("education.html", "education", EDUCATION, "Education — Dilnara Uzakbayeva",
     "Education of Dilnara Uzakbayeva: KBTU Information Systems, School No. 3 in Aktobe, and completed subjects."),
    ("activities.html", "activities", ACTIVITIES, "Hobbies and activities — Dilnara Uzakbayeva",
     "Hobbies, olympiad mentoring and extracurricular activities of Dilnara Uzakbayeva."),
    ("skills.html", "skills", SKILLS, "Skills and projects — Dilnara Uzakbayeva",
     "Skills built through coursework at KBTU and the projects of Dilnara Uzakbayeva."),
    ("plans.html", "plans", PLANS, "Future plans — Dilnara Uzakbayeva",
     "Study and career plans of Dilnara Uzakbayeva: a master's degree in South Korea and a career in data analytics."),
    ("contact.html", "contact", CONTACT, "Contact and privacy — Dilnara Uzakbayeva",
     "How to contact Dilnara Uzakbayeva and the privacy statement of this website."),
    ("404.html", "notfound", NOTFOUND, "Page not found — Dilnara Uzakbayeva",
     "The requested page does not exist."),
]


def main() -> None:
    for filename, page, body, title, desc in PAGES:
        html = LAYOUT.format(title=title, desc=desc, page=page,
                             nav=nav_html(page), body=body)
        if page == "notfound":
            # The 404 page can be served at any depth (e.g. /a/b/c), so it
            # must use root-relative URLs for assets and navigation.
            html = html.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
            for _, href, _, _ in NAV:
                html = html.replace(f'href="{href}', f'href="/{href}')
        (PUBLIC / filename).write_text(html, encoding="utf-8")
        print("built", filename)


if __name__ == "__main__":
    main()
