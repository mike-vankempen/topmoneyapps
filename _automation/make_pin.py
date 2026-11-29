#!/usr/bin/env python3
"""Make a 1000x1500 Pinterest pin image for a TopMoneyApps article.

Usage:
  python3 _automation/make_pin.py <slug> "<label>" "<title>" "<fact>"
Writes pins/<slug>-<n>.png (next free number) and prints the path.
Text on the image must come from the article's own Key Takeaways / title.
"""
import html, pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
slug, label, title, fact = sys.argv[1:5]
out_dir = ROOT / "pins"
out_dir.mkdir(exist_ok=True)
n = 1
while (out_dir / f"{slug}-{n}.png").exists():
    n += 1
out = out_dir / f"{slug}-{n}.png"
e = html.escape
tlen = len(title)
tsize = 104 if tlen < 40 else 88 if tlen < 60 else 74

page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1000px;height:1500px;font-family:'Inter','Helvetica Neue',Arial,sans-serif;
background:#07090A;color:#F3F5F4;display:flex;flex-direction:column;padding:90px 80px 70px;
background-image:radial-gradient(circle at 85% 10%,rgba(91,228,155,.22),transparent 45%)}}
.label{{display:inline-block;align-self:flex-start;background:#5BE49B;color:#07090A;font-weight:800;
font-size:34px;letter-spacing:.06em;text-transform:uppercase;padding:14px 26px;border-radius:999px}}
h1{{font-size:{tsize}px;line-height:1.06;font-weight:850;margin-top:70px;letter-spacing:-.02em}}
.fact{{margin-top:90px;background:#F3F5F4;color:#0A0B0B;border-radius:28px;padding:50px 54px;
font-size:50px;line-height:1.3;font-weight:600;border-left:16px solid #0A6B3B}}
.foot{{margin-top:auto;display:flex;align-items:center;justify-content:space-between}}
.foot b{{font-size:44px;font-weight:850;letter-spacing:-.01em}}.cta{{margin-top:44px;font-size:38px;color:#5BE49B;font-weight:700}}
.foot span{{font-size:32px;color:#5BE49B;font-weight:700}}
</style></head><body>
<div class="label">{e(label)}</div><h1>{e(title)}</h1>
<div class="fact">{e(fact)}</div>
<div class="cta">Read the full guide &rarr;</div>
<div class="foot"><b>TopMoneyApps</b><span>topmoneyapps.com</span></div>
</body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1000, "height": 1500})
    pg.set_content(page)
    pg.screenshot(path=str(out))
    b.close()
print(out.relative_to(ROOT))
