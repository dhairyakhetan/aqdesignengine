"""CAROUSEL (4 slides, 1080x1350): "What is Shikshaq?" with witty comebacks. A student led startup by NGO AquaTerra.
Slides: 1 hook | 2 the three confusions + comebacks | 3 what it is + the two-year build | 4 free, built by students, URL, credit.
No digits in copy; paper count stays "hundreds live, more queued up" (CLAUDE.md D5: public site counts 655/661, owner says almost a thousand).
AQ logo unmodified on the credit; nothing else AQ.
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
QA = [("Is it a tuition teacher?", "No chalk. Just a search bar."),
      ("An AI tutor?", "No robots. Just students."),
      ("An event?", "No tickets. No DJ. Only papers.")]
CREDIT = "A student led startup by NGO"
strings = ["So, what even is", "Shikshaq?", "We get asked a lot. Swipe for the answer.", "a student led startup by NGO AquaTerra",
           "Frequently asked.", "Rarely right.", "Swipe for the real answer", CREDIT,
           "the real answer", "Students find teachers. Students share", "papers.",
           "Almost two years in the making. Over a hundred students have helped, and hundreds of papers are live with more queued up.",
           "still shaping it every day", "Free.", "Built by students, for students.", "Find your teacher. Find your paper.", "shikshaq.in", "Free to read"]
for q, a in QA: strings += [q, a]
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs

def pad(inner, p="56px 64px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def aq_pill():
    return (f'<div style="display:inline-flex;flex-direction:column;gap:8px;align-items:flex-start;background:var(--card);border-radius:28px;padding:20px 28px;box-shadow:var(--ring-card)">'
            f'<span style="font-size:24px;color:var(--prose);font-weight:600">{CREDIT}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:46px;display:block"></div>')
def qa(q, a):
    return (f'<div style="margin-top:20px;background:var(--muted);border-radius:40px;box-shadow:var(--ring-card);padding:26px 38px">'
            f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:var(--text2);text-decoration:line-through;text-decoration-thickness:3px;text-decoration-color:var(--orange)">{q}</p>'
            f'<p style="font-family:Archivo;font-weight:800;font-size:46px;letter-spacing:-.04em;line-height:1.05;margin-top:10px">{a}</p></div>')

# 1
top1 = pad(sk.slide_header(1, N)
           + f'<h1 style="font-weight:400;font-size:128px;line-height:1.02;letter-spacing:-.05em;margin-top:190px;max-width:900px">So, what even is {sk.mark("Shikshaq?", "papers")}</h1>'
           + f'<p style="font-size:38px;color:var(--prose);margin-top:44px">{strings[2]}</p>'
           + sk.place(sk.pchip("?!", -8, "dark", 44), "right:190px;top:136px") + sk.place(sk.pchip("?!", 7, "dark", 44), "right:64px;top:150px"))
bot1 = pad(sk.place(sk.pchip(strings[3], -3, "bone", 38), "left:64px;top:110px")
           + sk.art(sk.mascot("orange", cls="", size=340), "right:-30px;bottom:-70px")
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:56px"), "0")
s1 = sk.poster([("bone", top1, 800), ("indigo", bot1, None)], W, H)

# 2
top2 = pad(sk.slide_header(2, N)
           + f'<h1 style="font-weight:400;font-size:100px;line-height:1.02;letter-spacing:-.05em;margin-top:44px">Frequently asked.<br>{sk.mark("Rarely right.", "")}</h1>'
           + '<div style="margin-top:30px">' + "".join(qa(q, a) for q, a in QA) + '</div>', "50px 64px")
bot2 = pad(sk.place(sk.pchip(strings[6], 4, "bone", 40), "left:64px;top:60px")
           + sk.art(sk.blob("meh", 200), "right:70px;top:30px")
           + sk.art(sk.swipe_arrow("#F9F5F1"), "left:64px;bottom:44px"), "0")
s2 = sk.poster([("bone", top2, 1050), ("dark", bot2, None)], W, H)

# 3
top3 = pad(sk.slide_header(3, N)
           + f'<p style="font-family:Geist;font-weight:600;font-size:32px;color:var(--indigo-deep);margin-top:70px">the real answer</p>'
           + f'<h1 style="font-weight:400;font-size:104px;line-height:1.02;letter-spacing:-.05em;margin-top:24px">Students find teachers. Students share {sk.mark("papers.", "")}</h1>'
           + f'<p style="font-size:36px;line-height:1.4;color:var(--prose);margin-top:36px;max-width:880px">{strings[11]}</p>', "50px 64px")
bot3 = pad(sk.art(sk.lobe(230, "#FF8000"), "right:300px;bottom:-40px") + sk.art(sk.sun(190, "#FFC700"), "left:64px;bottom:50px")
           + sk.place(sk.pchip(strings[12], -4, "bone", 40), "left:64px;top:60px")
           + sk.art(sk.swipe_arrow("#fff"), "right:64px;bottom:56px"), "0")
s3 = sk.poster([("lav", top3, 920), ("indigo", bot3, None)], W, H)

# 4
top4 = pad(sk.slide_header(4, N)
           + f'<h1 style="font-weight:800;font-size:230px;line-height:.9;letter-spacing:-.06em;margin-top:110px">Free.</h1>'
           + f'<h2 style="font-weight:400;font-size:92px;line-height:1.05;letter-spacing:-.05em;margin-top:30px;max-width:900px">{sk.mark("Built by students, for students.", "papers")}</h2>'
           + sk.place(sk.pchip("Free to read", 6, "dark", 40), "right:64px;top:150px"))
bot4 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:560px">Find your teacher. Find your paper.</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:64px;top:56px;height:92px;padding:0 44px;font-size:36px;font-weight:800">shikshaq.in</span>'
           f'<div style="position:absolute;left:64px;bottom:52px">{aq_pill()}</div>', "56px 64px")
s4 = sk.poster([("bone", top4, 800), ("dark", bot4, None)], W, H)

async def main():
    return await sk.render_carousel([s1, s2, s3, s4], "out/shikshaq", "about-four", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
