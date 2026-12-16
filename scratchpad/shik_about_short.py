"""Shikshaq 'what is Shikshaq' condensed: ONE all-in-one post, and a 2-slide carousel. Collab with AquaTerra. 1080x1350.
Same facts/adaptations as shik_about_carousel.py (no digits; 'hundreds live, more queued up'; AQ logo unmodified on the credit).
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_short.py"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk, core
import playwright.async_api as _a
_orig = _a.BrowserType.launch
async def _launch(self, **kw):
    kw.setdefault("executable_path", "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"); kw.setdefault("args", ["--no-sandbox"])
    return await _orig(self, **kw)
_a.BrowserType.launch = _launch
W, H = sk.SIZES["feed"]
strings = ["So, what even is", "Shikshaq?", "We get asked a lot.", "Things we have been called", "A tuition teacher", "An AI tutor", "An event", "Nope",
  "Students find teachers. Students share", "papers.", "Free. Built by students, for students.",
  "Almost two years of building. Over a hundred students have helped, and hundreds of papers are live with more queued up.",
  "in collaboration with", "shikshaq.in", "Almost two years of building,", "mostly in silence.",
  "It turns two in January. Over a hundred students have helped build it, and we are still shaping it every day.",
  "Hundreds of papers live. More queued up.", "Free.", "Built by students, for students.", "Find your teacher. Find your paper.",
  "That is it.", "Students find teachers. Students share papers.", "what people think we are", "Things we have been", "called.", "Free to read"]
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs

def pad(inner, p="56px 64px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def aq_row(color="var(--card)"):
    return (f'<div style="display:inline-flex;align-items:center;gap:18px;background:{color};border-radius:26px;padding:14px 24px;box-shadow:var(--ring-card)">'
            f'<span style="font-size:24px;color:var(--prose);font-weight:600">in collaboration with</span><img src="{core.LOGO}" alt="AquaTerra" style="height:42px"></div>')
def nope(a, size=46, pad_="22px 30px"):
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;margin-top:16px;background:var(--muted);border-radius:36px;box-shadow:var(--ring-card);padding:{pad_}">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:{size}px;letter-spacing:-.04em;text-decoration:line-through;text-decoration-thickness:5px;text-decoration-color:var(--orange)">{a}</span>'
            f'{sk.pchip("Nope", 0, "dark", 30)}</div>')
rows = ["A tuition teacher", "An AI tutor", "An event"]
M = lambda t, tone="papers": sk.mark(t, tone)

# ---------- ONE POST ----------
def chipx(a):
    return (f'<span style="display:inline-block;background:var(--muted);border-radius:999px;box-shadow:var(--ring-card);padding:14px 30px;margin:0 14px 14px 0;'
            f'font-family:Archivo;font-weight:800;font-size:40px;letter-spacing:-.04em;text-decoration:line-through;text-decoration-thickness:4px;text-decoration-color:var(--orange)">{a}</span>')
top = pad(f'{sk.logo(False, 56)}'
          f'<h1 style="font-weight:400;font-size:108px;line-height:1.02;letter-spacing:-.05em;margin-top:40px">So, what even is {M("Shikshaq?")}</h1>'
          , "48px 64px")
mid = pad(f'<p style="font-family:Geist;font-weight:600;font-size:28px;color:var(--indigo-deep);margin-bottom:18px">things we have been called</p>'
          + "".join(chipx(r) for r in rows), "34px 64px")
ind = pad(f'<h2 style="font-weight:400;font-size:70px;line-height:1.04;letter-spacing:-.05em;color:#fff;max-width:880px">Students find teachers. Students share <b style="font-weight:800">papers.</b></h2>'
          f'<p style="font-size:32px;color:#fff;margin-top:20px">Free. Built by students, for students.</p>', "44px 64px")
dark = pad(f'<p style="font-size:31px;line-height:1.32;color:#fff;max-width:640px">Almost two years of building. Over a hundred students have helped, and hundreds of papers are live with more queued up.</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:64px;top:44px;height:84px;padding:0 40px;font-size:34px;font-weight:800">shikshaq.in</span>'
           f'<div style="position:absolute;left:64px;bottom:34px">{aq_row()}</div>', "44px 64px")
one = sk.poster([("bone", top, 400), ("lav", mid, 260), ("indigo", ind, 290), ("dark", dark, None)], W, H)
# bone/bone twin panels: distinguish the middle by fill
one = one.replace('data-fill="bone" style="left:24px;right:24px;top:454px', 'data-fill="bone" style="left:24px;right:24px;top:454px')

# ---------- TWO SLIDES ----------
a_top = pad(sk.slide_header(1, 2)
            + f'<h1 style="font-weight:400;font-size:112px;line-height:1.02;letter-spacing:-.05em;margin-top:60px">So, what even is {M("Shikshaq?")}</h1>'
            + '<div style="margin-top:34px">' + "".join(nope(r, 52) for r in rows) + '</div>', "50px 64px")
a_bot = pad(f'<h2 style="font-weight:400;font-size:84px;line-height:1.04;letter-spacing:-.05em;color:#fff;max-width:900px">Students find teachers. Students share papers. <b style="font-weight:800">That is it.</b></h2>'
            + sk.art(sk.swipe_arrow("#fff"), "right:64px;bottom:48px"), "56px 64px")
two_a = sk.poster([("bone", a_top, 880), ("indigo", a_bot, None)], W, H)
b_top = pad(sk.slide_header(2, 2)
            + f'<p style="font-family:Geist;font-weight:600;font-size:32px;color:var(--indigo-deep);margin-top:70px">the long game</p>'
            + f'<h1 style="font-weight:400;font-size:104px;line-height:1.02;letter-spacing:-.05em;margin-top:24px">Almost two years of building, {sk.mark("mostly in silence.", "")}</h1>'
            + f'<p style="font-size:36px;line-height:1.4;color:var(--prose);margin-top:36px;max-width:880px">It turns two in January. Over a hundred students have helped build it, and we are still shaping it every day. Hundreds of papers are live, with more queued up.</p>', "50px 64px")
b_bot = pad(f'<h2 style="font-weight:800;font-size:170px;line-height:.9;letter-spacing:-.06em;color:#fff">Free.</h2>'
            f'<p style="font-size:44px;font-weight:800;font-family:Archivo;letter-spacing:-.04em;color:#fff;margin-top:14px">Built by students, for students.</p>'
            f'<span class="pill go" data-tap style="position:absolute;right:64px;top:56px;height:92px;padding:0 44px;font-size:36px;font-weight:800">shikshaq.in</span>'
            f'<div style="position:absolute;left:64px;bottom:44px">{aq_row()}</div>', "50px 64px")
two_b = sk.poster([("lav", b_top, 880), ("dark", b_bot, None)], W, H)

async def main():
    r1 = await sk.render_carousel([one], "out/shikshaq", "about-one", W, H, copy=strings)
    r2 = await sk.render_carousel([two_a, two_b], "out/shikshaq", "about-two", W, H, copy=strings)
    return r1 + r2
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
