#!/usr/bin/env python3
"""Build 03_AI_Evidence.pdf from ai_exchanges.py."""
import html, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import ai_exchanges as A  # noqa: E402
import content as C  # noqa: E402
e = html.escape

parts = [f"""<section class="cover"><p class="kicker">KBTU · {e(C.COURSE)}</p><h1>03_AI_Evidence</h1>
<p class="sub">Exact prompts and complete responses of the AI exchanges, with my evaluation</p>
<table class="kv"><tbody><tr><td>Student</td><td>{e(C.STUDENT)}</td></tr>
<tr><td>Vibe-coding platform</td><td>Claude (claude.ai web/desktop app) — free tokens only, no subscription purchased</td></tr>
<tr><td>Model</td><td>Claude Opus 5.5 (name visible in the app)</td></tr>
<tr><td>Exchanges</td><td>{len(A.EXCHANGES)}</td></tr></tbody></table>
<h2>AI-use record</h2>
<table><colgroup><col style="width:6%"><col style="width:16%"><col style="width:14%"><col style="width:20%"><col style="width:44%"></colgroup>
<thead><tr><th>#</th><th>Purpose</th><th>Date</th><th>Prompt summary</th><th>Output used · problems · changes · verification</th></tr></thead><tbody>"""]
for x in A.EXCHANGES:
    parts.append(f"<tr><td>{x['id']}</td><td>{e(x['purpose'])}</td><td>{e(x['date'])}</td><td>{e(x['prompt_summary'])}</td><td>{e(x['eval'])}</td></tr>")
parts.append("</tbody></table></section>")
for x in A.EXCHANGES:
    parts.append(f"""<section><h1>{x['id']} — {e(x['purpose'])}</h1>
<table class="kv"><tbody><tr><td>Tool / model</td><td>{e(x['tool'])}</td></tr><tr><td>Date</td><td>{e(x['date'])}</td></tr></tbody></table>
<h2>Exact prompt</h2><pre>{e(x['prompt'])}</pre>
<h2>Complete response</h2><pre class="resp">{e(x['response'])}</pre>
<h2>My evaluation</h2><p>{e(x['eval'])}</p></section>""")
css = (HERE / "report.css").read_text() + "\npre.resp{font-family:'DejaVu Sans',sans-serif;font-size:8.6pt;}"
doc = f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(parts)}</body></html>"
out = HERE / "03_AI_Evidence.html"; out.write_text(doc, encoding="utf-8")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); pg = b.new_page(); pg.goto(out.as_uri())
    pg.pdf(path=str(ROOT / "dist/03_AI_Evidence.pdf"), format="A4", print_background=True,
           margin={"top": "18mm", "bottom": "18mm", "left": "16mm", "right": "16mm"}, display_header_footer=True,
           header_template="<div></div>",
           footer_template=f"<div style='font-size:8px;width:100%;text-align:center;color:#666'>{e(C.STUDENT)} · 03_AI_Evidence · page <span class='pageNumber'></span>/<span class='totalPages'></span></div>")
    b.close()
print("written dist/03_AI_Evidence.pdf")
