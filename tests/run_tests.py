#!/usr/bin/env python3
"""Automated test suite for the personal website.

Runs static checks (HTML structure, translations, links, privacy) and browser
tests with Playwright + Chrome against a local server, then writes
evidence/test-results.json and screenshots to evidence/screenshots/.

Usage:   python3 tests/run_tests.py            (local copy in ./public)
         python3 tests/run_tests.py --url https://<your-subdomain>/   (deployed site)
Requires: Python 3.10+, playwright (pip install playwright; playwright install chrome)
"""
import argparse
import functools
import http.server
import json
import re
import subprocess
import sys
import threading
import time
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
EVIDENCE = ROOT / "evidence"
SHOTS = EVIDENCE / "screenshots"
PAGES = ["index.html", "education.html", "activities.html", "skills.html",
         "plans.html", "contact.html", "404.html"]
NAV_PAGES = PAGES[:-1]
LANGS = ["kk", "ru", "en"]

results = []


def record(tc, name, req, ok, detail):
    results.append({"id": tc, "name": name, "covers": req,
                    "result": "PASS" if ok else "FAIL", "detail": detail})
    print(f"[{'PASS' if ok else 'FAIL'}] {tc} {name} — {detail}")


# --------------------------------------------------------------- helpers
class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.attrs, self.h1, self.title = [], [], 0, ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        self.attrs.append((tag, a))
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def load_dicts():
    js = """
    const fs=require('fs'),vm=require('vm');const ctx={window:{}};vm.createContext(ctx);
    for (const l of ['en','kk','ru']) vm.runInContext(fs.readFileSync(process.argv[1]+'/'+l+'.js','utf8'),ctx);
    process.stdout.write(JSON.stringify(ctx.window.I18N));"""
    out = subprocess.run(["node", "-e", js, str(PUBLIC / "assets/js/i18n")],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def parse(page):
    p = PageParser()
    raw = (PUBLIC / page).read_text(encoding="utf-8")
    p.feed(raw)
    return p, raw


# --------------------------------------------------------------- static tests
def static_tests():
    # TC-01 document structure
    problems = []
    for page in PAGES:
        p, raw = parse(page)
        if not raw.lstrip().lower().startswith("<!doctype html>"):
            problems.append(f"{page}: doctype")
        metas = [a for t, a in p.attrs if t == "meta"]
        if not any(m.get("charset", "").lower() == "utf-8" for m in metas):
            problems.append(f"{page}: charset")
        if not any(m.get("name") == "viewport" for m in metas):
            problems.append(f"{page}: viewport")
        if not any(m.get("name") == "description" and m.get("content") for m in metas):
            problems.append(f"{page}: description")
        if not p.title.strip():
            problems.append(f"{page}: title")
        if p.h1 != 1:
            problems.append(f"{page}: {p.h1} h1")
        html_attrs = [a for t, a in p.attrs if t == "html"]
        if not html_attrs or not html_attrs[0].get("lang"):
            problems.append(f"{page}: html lang")
    record("TC-01", "Page structure: doctype, UTF-8, viewport, title, description, one h1, lang",
           "NFR-03, NFR-08", not problems, "; ".join(problems) or f"{len(PAGES)} pages valid")

    # TC-02 translation completeness
    d = load_dicts()
    keysets = {l: set(d[l]) for l in LANGS}
    diff = []
    for l in LANGS:
        for m in LANGS:
            missing = keysets[l] - keysets[m]
            if missing:
                diff.append(f"{m} missing {sorted(missing)[:5]}")
    empty = [f"{l}:{k}" for l in LANGS for k, v in d[l].items() if not str(v).strip()]
    used = set()
    for page in PAGES:
        raw = (PUBLIC / page).read_text(encoding="utf-8")
        used |= set(re.findall(r'data-i18n="([^"]+)"', raw))
        for pair in re.findall(r'data-i18n-attr="([^"]+)"', raw):
            used |= {x.split(":")[1] for x in pair.split(";")}
        page_id = re.search(r'data-page="([^"]+)"', raw).group(1)
        used |= {f"meta.{page_id}.title", f"meta.{page_id}.desc"}
    js = (PUBLIC / "assets/js/main.js").read_text(encoding="utf-8")
    used |= set(re.findall(r"'(contact\.[a-z.]+)'", js))
    undefined = sorted(k for k in used if k not in keysets["en"])
    same_as_en = [k for k in keysets["en"] if d["kk"].get(k) == d["en"][k] and d["ru"].get(k) == d["en"][k]
                  and not k.startswith("contact.email")]
    ok = not diff and not empty and not undefined
    record("TC-02", "Translations complete: identical key sets, no empty values, every used key defined",
           "FR-09, NFR-08", ok,
           f"{len(keysets['en'])} keys × 3 languages; used keys {len(used)}; "
           f"untranslated-identical: {same_as_en or 'none'}"
           + (f"; problems: {diff + empty + undefined}" if not ok else ""))

    # TC-03 links and assets
    broken = []
    for page in PAGES:
        p, _ = parse(page)
        for tag, a in p.attrs:
            ref = a.get("href") if tag in ("a", "link") else a.get("src") if tag == "script" else None
            if not ref or ref.startswith(("#", "mailto:", "http://", "https://")):
                continue
            target = ref.split("#")[0].split("?")[0].lstrip("/")
            if target and not (PUBLIC / target).exists():
                broken.append(f"{page}->{ref}")
    record("TC-03", "No broken internal links or missing assets", "NFR-02, DoD", not broken,
           "; ".join(broken) or "all internal references resolve")

    # TC-04 privacy / placeholder / secret scan
    patterns = {
        "phone number": r"\+?7[\s(-]*7\d{2}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}",
        "placeholder text": r"(?i)lorem ipsum|\bTODO\b|\bFIXME\b|your name here|example\.org",
        "secret/API key": r"(?i)(api[_-]?key|secret|password)\s*[:=]\s*['\"][^'\"]{6,}",
        "grade/GPA": r"(?i)\bGPA\b|\bgrade:\s*\d",
    }
    found = []
    files = [f for f in PUBLIC.rglob("*") if f.is_file()]
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        for label, pat in patterns.items():
            if re.search(pat, text):
                found.append(f"{f.relative_to(PUBLIC)}: {label}")
    record("TC-04", "No phone numbers, grades, placeholders or secrets in published files",
           "NFR-04, NFR-05", not found, "; ".join(found) or f"{len(files)} files scanned, clean")

    # TC-20 no-JS fallback text equals en.js (added after agentic review R-05)
    import html as htmllib
    drift = []
    for page in PAGES:
        raw = (PUBLIC / page).read_text(encoding="utf-8")
        for key, text in re.findall(r'data-i18n="([^"]+)"[^>]*>([^<]*)<', raw):
            if key in d["en"] and htmllib.unescape(text).strip() != d["en"][key]:
                drift.append(f"{page}:{key}")
    record("TC-20", "No-JavaScript fallback text in HTML is identical to en.js", "NFR-07",
           not drift, "; ".join(drift) or "all fallback strings match en.js")

    # TC-21 every accessible name is localised (added after agentic review R-02)
    unlocalised = []
    for page in PAGES:
        p, _ = parse(page)
        for tag, a in p.attrs:
            for attr in ("aria-label", "title", "alt"):
                if attr in a and a.get("data-lang") is None and attr not in (a.get("data-i18n-attr") or ""):
                    unlocalised.append(f"{page}:<{tag} {attr}='{a[attr]}'>")
    record("TC-21", "Every aria-label/title/alt is translated (language buttons excepted by design)",
           "FR-09, NFR-03", not unlocalised, "; ".join(unlocalised) or "all accessible names localised")

    # TC-14 colour contrast of the palette
    css = (PUBLIC / "assets/css/style.css").read_text()
    var = dict(re.findall(r"--([a-z-]+):\s*(#[0-9a-fA-F]{6})", css))

    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    def ratio(a, b):
        la, lb = sorted([lum(var[a]), lum(var[b])], reverse=True)
        return (la + 0.05) / (lb + 0.05)
    pairs = [("text", "bg"), ("muted", "bg"), ("muted", "surface"), ("accent", "bg"),
             ("accent", "surface"), ("on-accent", "accent"), ("error", "bg-deep"), ("success", "bg-deep"),
             ("text", "surface")]
    rs = {f"{a}/{b}": round(ratio(a, b), 2) for a, b in pairs}
    record("TC-14", "Colour contrast of all text/background pairs ≥ 4.5:1 (WCAG AA)", "NFR-03",
           all(v >= 4.5 for v in rs.values()), ", ".join(f"{k} {v}" for k, v in rs.items()))


# --------------------------------------------------------------- browser tests
def browser_tests(base):
    from playwright.sync_api import sync_playwright
    SHOTS.mkdir(parents=True, exist_ok=True)
    d = load_dicts()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        ctx = browser.new_context(viewport={"width": 1366, "height": 900})
        external = []
        ctx.on("request", lambda r: external.append(r.url)
               if not r.url.startswith(base) and not r.url.startswith("data:") else None)
        page = ctx.new_page()
        console_errors = []
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)

        # TC-05 navigation
        bad = []
        for src in NAV_PAGES:
            for dst in NAV_PAGES:
                page.goto(base + src + "?lang=en")
                page.click(f'#site-nav a[href^="{dst}"]')
                page.wait_for_load_state()
                if not page.url.split("?")[0].endswith(dst):
                    bad.append(f"{src}->{dst}")
                cur = page.get_attribute('#site-nav a[aria-current="page"]', "href") or ""
                if not cur.startswith(dst):
                    bad.append(f"aria-current on {dst}")
        record("TC-05", "Navigation: every menu link works from every page; current page marked",
               "FR-01, NFR-02", not bad, "; ".join(bad) or f"{len(NAV_PAGES)**2} navigation paths OK")

        # TC-06 switching on every page
        bad = []
        for pg in PAGES:
            page.goto(base + pg + "?lang=en")
            for lang in LANGS:
                page.click(f'.lang-btn[data-lang="{lang}"]')
                page_id = page.get_attribute("body", "data-page")
                if page.get_attribute("html", "lang") != lang:
                    bad.append(f"{pg}/{lang}: html lang")
                if page.title() != d[lang][f"meta.{page_id}.title"]:
                    bad.append(f"{pg}/{lang}: title")
                if page.inner_text("h1").strip() != d[lang][page.get_attribute("h1", "data-i18n")]:
                    bad.append(f"{pg}/{lang}: h1")
                if page.get_attribute(f'.lang-btn[data-lang="{lang}"]', "aria-pressed") != "true":
                    bad.append(f"{pg}/{lang}: aria-pressed")
        record("TC-06", "Language switch on every page updates text, <html lang>, <title> and button state",
               "FR-09, NFR-08", not bad, "; ".join(bad) or f"{len(PAGES)} pages × 3 languages OK")

        # TC-07 persistence across pages and reload
        page.goto(base + "index.html")
        page.click('.lang-btn[data-lang="ru"]')
        page.click('#site-nav a[href^="education.html"]')
        page.wait_for_load_state()
        a = page.get_attribute("html", "lang")
        page.goto(base + "skills.html")
        b = page.get_attribute("html", "lang")
        page.reload()
        c = page.get_attribute("html", "lang")
        record("TC-07", "Chosen language persists across navigation and reload", "FR-09, US-02",
               a == b == c == "ru", f"after link={a}, direct open={b}, reload={c}")

        # TC-08 URL parameter
        page.goto(base + "plans.html?lang=kk")
        lang_kk = page.get_attribute("html", "lang")
        h1 = page.inner_text("h1")
        record("TC-08", "?lang= link opens the page directly in that language (shareable link)",
               "FR-09", lang_kk == "kk" and h1 == d["kk"]["plans.title"], f"lang={lang_kk}, h1='{h1}'")

        # TC-16 404
        page.goto(base + "404.html?lang=kk")
        record("TC-16", "Custom 404 page is translated and links back home", "FR-10",
               page.inner_text("h1") == d["kk"]["nf.title"] and page.is_visible('a.btn[href^="/index.html"]'),
               f"h1='{page.inner_text('h1')}'")

        # TC-13 keyboard skip link
        page.goto(base + "education.html?lang=en")
        page.keyboard.press("Tab")
        first = page.evaluate("document.activeElement.className")
        page.keyboard.press("Enter")
        focused = page.evaluate("document.activeElement.id")
        record("TC-13", "Keyboard: first Tab reaches the skip link, Enter moves focus to main content",
               "NFR-03", first == "skip-link" and focused == "main", f"first focus={first}, after Enter={focused}")

        # TC-11 / TC-12 contact form
        page.goto(base + "contact.html?lang=kk")
        page.click('#contact-form button[type="submit"]')
        errs = [page.inner_text(f"#cf-{f}-err") for f in ("name", "email", "message")]
        invalid = page.eval_on_selector_all('[aria-invalid="true"]', "els => els.length")
        focus = page.evaluate("document.activeElement.id")
        page.click('.lang-btn[data-lang="ru"]')
        errs_ru = page.inner_text("#cf-email-err")
        ok = (errs == [d["kk"]["contact.err.name"], d["kk"]["contact.err.email"], d["kk"]["contact.err.message"]]
              and invalid == 3 and focus == "cf-name" and errs_ru == d["ru"]["contact.err.email"])
        record("TC-11", "Empty form: 3 translated error messages, aria-invalid, focus on first error; re-translated on switch",
               "FR-07, NFR-03, NFR-05", ok, f"errors={invalid}, focus={focus}, ru email error='{errs_ru}'")

        page.goto(base + "contact.html?lang=en")
        page.fill("#cf-name", "Test User")
        page.fill("#cf-email", "not-an-email")
        page.fill("#cf-message", "Hello, this is a test message.")
        page.click('#contact-form button[type="submit"]')
        email_err = page.is_visible("#cf-email-err")
        name_err = page.is_visible("#cf-name-err")
        page.fill("#cf-email", "test.user@example.com")
        page.fill("#cf-message", "<script>alert(1)</script> Hello & welcome")
        page.click('#contact-form button[type="submit"]')
        page.wait_for_selector("#mailto-fallback")
        href = page.get_attribute("#mailto-fallback", "href")
        injected = page.evaluate("document.querySelectorAll('#form-status script').length")
        ok = (email_err and not name_err and href.startswith("mailto:dilnarauzakbayeva140@gmail.com?subject=")
              and "%3Cscript%3E" in href and injected == 0)
        record("TC-12", "Invalid email rejected; valid input builds an encoded mailto link; HTML is not injected",
               "FR-07, NFR-05", ok, f"email error shown={email_err}, mailto starts OK={href[:45]}…, script nodes={injected}")

        # TC-17 graceful failure when storage is blocked
        ctx2 = browser.new_context()
        ctx2.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
        p2 = ctx2.new_page()
        errs2 = []
        p2.on("pageerror", lambda e: errs2.append(str(e)))
        p2.goto(base + "index.html")
        p2.click('.lang-btn[data-lang="kk"]')
        ok = p2.get_attribute("html", "lang") == "kk" and not errs2
        record("TC-17", "Graceful failure: site works when browser storage is blocked", "NFR-05",
               ok, f"lang after click={p2.get_attribute('html', 'lang')}, JS errors={errs2 or 'none'}")
        ctx2.close()

        # TC-22 JavaScript disabled (added after agentic review R-08)
        ctx3 = browser.new_context(java_script_enabled=False)
        p7 = ctx3.new_page()
        p7.goto(base + "contact.html")
        ok = (not p7.is_visible("#contact-form") and p7.is_visible(".nojs-note")
              and "[at]" in p7.inner_text("#email-link") and p7.is_visible("#site-nav"))
        record("TC-22", "Without JavaScript: content and menu readable in English, form replaced by e-mail note",
               "NFR-05, NFR-03", ok, f"form hidden={not p7.is_visible('#contact-form')}, note shown={p7.is_visible('.nojs-note')}")
        ctx3.close()

        # TC-15 privacy / performance: no external requests, no cookies, page weight
        external.clear()
        weights = {}
        for pg in PAGES:
            sizes = []
            p3 = ctx.new_page()
            p3.on("response", lambda r, s=sizes: s.append(len(r.body())) if r.ok else None)
            t0 = time.time()
            p3.goto(base + pg, wait_until="load")
            weights[pg] = (sum(sizes), round((time.time() - t0) * 1000))
            p3.close()
        cookies = ctx.cookies()
        heaviest = max(v[0] for v in weights.values())
        record("TC-15", "No third-party requests, no cookies; each page < 200 KB and loads < 2 s locally",
               "NFR-04, NFR-06", not external and not cookies and heaviest < 200_000
               and max(v[1] for v in weights.values()) < 2000,
               f"external requests={len(external)}, cookies={len(cookies)}, heaviest page={heaviest/1024:.1f} KB, "
               f"slowest load={max(v[1] for v in weights.values())} ms")

        # TC-09 responsive layouts
        bad = []
        for w, h in [(320, 640), (375, 812), (768, 1024), (1366, 900), (1920, 1080)]:
            p4 = browser.new_page(viewport={"width": w, "height": h})
            for pg in PAGES:
                for lang in LANGS:
                    p4.goto(base + pg + f"?lang={lang}")
                    over = p4.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                    if over > 0:
                        bad.append(f"{pg}/{lang}@{w}px +{over}px")
            p4.close()
        record("TC-09", "Responsive: no horizontal scrolling at 320, 375, 768, 1366, 1920 px (all pages, all languages)",
               "NFR-01", not bad, "; ".join(bad) or "105 page/width/language combinations OK")

        # TC-10 mobile menu
        p5 = browser.new_page(viewport={"width": 375, "height": 812})
        p5.goto(base + "index.html?lang=kk")
        hidden_before = not p5.is_visible("#site-nav")
        p5.click(".nav-toggle")
        open_now = p5.is_visible("#site-nav") and p5.get_attribute(".nav-toggle", "aria-expanded") == "true"
        p5.screenshot(path=str(SHOTS / "mobile_menu_open_kk.png"))
        p5.keyboard.press("Escape")
        closed = not p5.is_visible("#site-nav") and p5.get_attribute(".nav-toggle", "aria-expanded") == "false"
        p5.click(".nav-toggle")
        p5.click('#site-nav a[href^="contact.html"]')
        p5.wait_for_load_state()
        reached = p5.url.split("?")[0].endswith("contact.html")
        record("TC-10", "Mobile menu: hidden by default, opens with aria-expanded, closes with Escape, links work",
               "NFR-01, NFR-03", hidden_before and open_now and closed and reached,
               f"hidden={hidden_before}, opened={open_now}, Escape closes={closed}, link works={reached}")
        p5.close()

        # TC-18 Kazakh characters
        page.goto(base + "index.html?lang=kk")
        text = page.inner_text("main")
        letters = [ch for ch in "әғқңөұүһі" if ch in text.lower()]
        meta_charset = page.evaluate("document.characterSet")
        record("TC-18", "Kazakh-specific letters render and document encoding is UTF-8", "NFR-08",
               meta_charset == "UTF-8" and len(letters) >= 7,
               f"characterSet={meta_charset}, Kazakh letters present: {' '.join(letters)}")

        record("TC-19", "No JavaScript console errors on any page", "NFR-07",
               not console_errors, "; ".join(console_errors) or "0 console errors")

        # screenshots for evidence
        for lang in LANGS:
            for pg in ["index.html", "education.html", "contact.html"]:
                for label, vp in [("desktop", {"width": 1366, "height": 900}), ("mobile", {"width": 390, "height": 844})]:
                    p6 = browser.new_page(viewport=vp)
                    p6.goto(base + pg + f"?lang={lang}")
                    p6.wait_for_timeout(800)
                    p6.screenshot(path=str(SHOTS / f"{pg.split('.')[0]}_{lang}_{label}.png"), full_page=label == "desktop")
                    p6.close()
        browser.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", help="test a deployed site instead of the local copy")
    args = ap.parse_args()
    static_tests()
    server = None
    if args.url:
        base = args.url.rstrip("/") + "/"
    else:
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(PUBLIC))
        http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_address[1]}/"
    try:
        browser_tests(base)
    finally:
        if server:
            server.shutdown()
    results.sort(key=lambda r: int(r["id"].split("-")[1]))
    EVIDENCE.mkdir(exist_ok=True)
    (EVIDENCE / "test-results.json").write_text(json.dumps(
        {"target": base, "run_at": time.strftime("%Y-%m-%d %H:%M:%S"), "results": results},
        ensure_ascii=False, indent=2), encoding="utf-8")
    failed = [r for r in results if r["result"] != "PASS"]
    print(f"\n{len(results) - len(failed)}/{len(results)} passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
