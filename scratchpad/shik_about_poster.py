"""Shikshaq 'who we are / why we're here / how we got here' feed poster (1080x1350), sk builders only.
Facts: sk.FACTS (teachers, commission) + AQ_FACTS (AquaTerra founded 2021 by students; Shikshaq launched 2026; 11-day search baseline).
No paper count used, so the D5 question is not triggered.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_poster.py"""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk
# sandbox: the pip playwright wants a newer chromium build than is installed; point it at the pre-installed one
import playwright.async_api as _bt0; _bt = type("o",(),{"BrowserType":_bt0.BrowserType})
_orig = _bt.BrowserType.launch
async def _launch(self, **kw):
    kw.setdefault("executable_path", "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"); kw.setdefault("args", ["--no-sandbox"])
    return await _orig(self, **kw)
_bt.BrowserType.launch = _launch
W, H = sk.SIZES["feed"]; F = sk.FACTS
rows = [("2021", "A few students start AquaTerra in Kolkata."),
        ("2026", "Shikshaq launches as an AquaTerra startup."),
        ("Now", f"{F['teachers']} teachers, and still free for every family.")]
copy = ["Who we are", "A free teacher directory,", "built by students.",
        "Shikshaq helps Kolkata families find verified tuition teachers, and read past papers, for free.",
        "Why we are here", "Finding a tutor took 11 days.", "Families hired on word of mouth and hoped. We check first, and take zero commission.",
        "How we got here"] + [a + " " + b for a, b in rows]
errs, warns = sk.copy_gate(copy); print(errs, warns); assert not errs, errs

top = (f'<div style="padding:56px 64px">{sk.logo(False, 64)}'
       f'<p class="eyebrow" style="font-size:30px;margin-top:40px">Who we are</p>'
       f'<h1 style="font-weight:400;font-size:100px;line-height:1;letter-spacing:-.05em;margin-top:24px;white-space:nowrap">'
       f'A free teacher directory,<br><b style="font-weight:800;color:var(--orange)" data-accent-display>built by students.</b></h1>'
       f'<p style="font-size:34px;line-height:1.3;margin-top:28px;max-width:860px;color:var(--prose)">{copy[3]}</p></div>')
mid = (f'<div style="padding:40px 64px"><p class="eyebrow" style="font-size:28px">Why we are here</p>'
       f'<h2 style="font-weight:800;font-size:72px;line-height:1;letter-spacing:-.05em;margin-top:18px">Finding a tutor took <span style="font-weight:400">11 days.</span></h2>'
       f'<p style="font-size:32px;line-height:1.3;margin-top:22px;max-width:880px;color:var(--prose)">{copy[6]}</p></div>')
def row(a, b):
    return (f'<div style="display:flex;align-items:baseline;gap:36px;margin-top:14px"><span style="font-family:Archivo;font-weight:800;font-size:60px;letter-spacing:-.05em;color:var(--orange);min-width:170px">{a}</span>'
            f'<span style="font-size:30px;line-height:1.25;color:#fff;max-width:720px">{b}</span></div>')
bot = (f'<div style="padding:40px 64px;position:relative"><p class="eyelab" style="font-size:26px;color:#fff">How we got here</p>'
       + "".join(row(a, b) for a, b in rows) +
       f'<span style="position:absolute;right:64px;top:34px;font-size:28px;color:#fff">{F["site"]}</span></div>')
html = sk.doc(sk.poster([("bone", top, 572), ("peach", mid, 322), ("dark", bot, None)], W, H), kind="poster", W=W, H=H, title="About Shikshaq")
res = sk.render_sync(html, "out/shikshaq/poster-about.png", W, H, kind="poster")
print("CLEAN" if res.clean else res.hard)
