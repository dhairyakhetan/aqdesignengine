"""CAROUSEL v2 (4 slides, 1080x1350): "Please stop asking if Shikshaq is a tutor." A student led startup by NGO AquaTerra.
Voice: dry, self-aware. Slide 2 is a chat of "questions we get / answers we wish we sent" (labelled as imagined, so no fake DMs are claimed).
Slides: 1 hook | 2 chat comebacks | 3 the real answer + two-year build | 4 free, built by students, URL, credit.
No digits in copy; paper count stays "hundreds live, more queued up" (CLAUDE.md D5). AQ logo unmodified on the credit; nothing else AQ.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_four.py"""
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
W, H = sk.SIZES["feed"]; N = 4
CREDIT = "A student led startup by NGO"
CHAT = [("what time is the class?", "There is no class. There is only the paper."),
        ("is this the AI one?", "The only AI here is a student with a highlighter."),
        ("where is the event? ticket price?", "Free. Because there is no event.")]
strings = ["Please stop asking if", "Shikshaq is a", "tutor.", "we love you though", "a student led startup by NGO AquaTerra",
           "Questions we get.", "Answers we wish we sent.", "imagined, but only just",
           "Students find teachers.", "Students share", "papers.", "That is the whole thing.",
           "Almost two years in. Over a hundred students have helped build it. Hundreds of papers are live, with more queued up.", "still building",
           "Free.", "Built by students, for students.", "Find your teacher. Find your paper.", "shikshaq.in", CREDIT, "Free to read", "Swipe, we have answers"]
for q, a in CHAT: strings += [q, a]
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs

def pad(inner, p="56px 64px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def aq_pill():
    return (f'<div style="display:inline-flex;flex-direction:column;gap:8px;align-items:flex-start;background:var(--card);border-radius:28px;padding:20px 28px;box-shadow:var(--ring-card)">'
            f'<span style="font-size:24px;color:var(--prose);font-weight:600">{CREDIT}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:46px;display:block"></div>')
def them(t):
    return (f'<div style="display:flex;justify-content:flex-start;margin-top:26px"><div style="max-width:700px;background:var(--card);border-radius:44px 44px 44px 10px;'
            f'box-shadow:var(--ring-card);padding:22px 38px;font-size:36px;font-weight:600;color:var(--ink)">{t}</div></div>')
def us(t):
    return (f'<div style="display:flex;justify-content:flex-end;margin-top:14px"><div style="max-width:800px;background:var(--indigo);border-radius:44px 44px 10px 44px;'
            f'padding:24px 40px;font-family:Archivo;font-weight:800;font-size:44px;letter-spacing:-.035em;line-height:1.05;color:#fff">{t}</div></div>')

# 1  hook
top1 = pad(sk.slide_header(1, N)
           + f'<h1 style="font-weight:400;font-size:120px;line-height:1.0;letter-spacing:-.055em;margin-top:110px">Please stop asking if Shikshaq is a {sk.mark("tutor.", "papers")}</h1>'
           + sk.place(sk.pchip(strings[3], -5, "dark", 42), "left:64px;top:715px"))
bot1 = pad(sk.place(sk.pchip(strings[4], -2, "bone", 36), "left:64px;top:60px")
           + sk.art(sk.mascot("orange", cls="", size=300), "right:-30px;bottom:-70px")
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:56px"), "0")
s1 = sk.poster([("bone", top1, 840), ("indigo", bot1, None)], W, H)

# 2  chat
top2 = pad(sk.slide_header(2, N)
           + f'<h1 style="font-weight:400;font-size:76px;line-height:1.0;letter-spacing:-.05em;margin-top:24px">Questions we get.<br>{sk.mark("Answers we wish we sent.", "")}</h1>'
           + "".join(them(q) + us(a) for q, a in CHAT)
           + f'<div style="margin-top:26px;display:flex;align-items:center;justify-content:space-between">{sk.pchip(strings[7], -3, "dark", 36)}</div>'
           + sk.art(sk.swipe_arrow("#1F1F1F"), "right:64px;bottom:50px"), "50px 64px")
s2 = sk.poster([("lav", top2, None)], W, H)

# 3  real answer
top3 = pad(sk.slide_header(3, N, on_dark=True)
           + f'<h1 style="font-weight:400;font-size:124px;line-height:.98;letter-spacing:-.06em;color:#fff;margin-top:70px">Students find teachers.<br>Students share <b style="font-weight:800">papers.</b></h1>'
           + sk.place(sk.pchip(strings[11], -5, "bone", 46), "left:64px;bottom:50px"), "56px 64px")
bot3 = pad(f'<p style="font-size:40px;line-height:1.3;color:var(--ink);font-weight:600;max-width:900px">{strings[12]}</p>'
           + sk.place(sk.pchip(strings[13], 5, "dark", 38), "right:64px;bottom:44px"), "56px 64px")
s3 = sk.poster([("indigo", top3, 860), ("peach", bot3, None)], W, H)

# 4  free
top4 = pad(sk.slide_header(4, N)
           + f'<h1 style="font-weight:800;font-size:300px;line-height:.86;letter-spacing:-.065em;margin-top:70px">Free.</h1>'
           + f'<h2 style="font-weight:400;font-size:96px;line-height:1.04;letter-spacing:-.05em;margin-top:34px;max-width:920px">{sk.mark("Built by students, for students.", "papers")}</h2>')
bot4 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:560px">Find your teacher. Find your paper.</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:64px;top:56px;height:92px;padding:0 44px;font-size:36px;font-weight:800">shikshaq.in</span>'
           f'<div style="position:absolute;left:64px;bottom:52px">{aq_pill()}</div>', "56px 64px")
s4 = sk.poster([("bone", top4, 840), ("dark", bot4, None)], W, H)

async def main():
    return await sk.render_carousel([s1, s2, s3, s4], "out/shikshaq", "about-four", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
