"""CAROUSEL v3 (4 slides, 1080x1350) built to the owner's slide-by-slide brief (2026-12-17).
1 "Please stop asking if Shikshaq is an event." + what it is, in brief | 2 the misunderstandings: a club, for underprivileged children, an event: NO
3 started almost two years back; now verified teachers + past papers | 4 by students for students, free, on the website.
Figures: teachers = sk.FACTS['teachers'] (asOf 2026-11-27: RE-READ the live count before posting); papers stay 'hundreds' (CLAUDE.md D5).
Credit: 'A student led startup by NGO' + the real AQ wordmark, unmodified, on the last slide. Nothing else AQ.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_brief.py"""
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
W, H = sk.SIZES["feed"]; N = 4; T = sk.FACTS["teachers"]
CREDIT = "A student led startup by NGO"
MIS = ["It's a club.", "It's for underprivileged children.", "It's an event."]
strings = ["Please stop asking if Shikshaq is an", "event.", "Shikshaq is a free place where students find verified teachers and read past papers.", "so, what is it",
           "Let's clear this up.", "NO", "It's for every student who wants it.", "what it actually is",
           "We started almost two years back.", "Here is where we are now.", f"{T}", "verified teachers", "Hundreds", "of past papers, with more queued up",
           "By students.", "For students.", "Free.", "Find it on our website.", "shikshaq.in", CREDIT] + MIS
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs

def pad(inner, p="56px 64px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def aq_pill():
    return (f'<div style="display:inline-flex;flex-direction:column;gap:8px;align-items:flex-start;background:var(--card);border-radius:28px;padding:20px 28px;box-shadow:var(--ring-card)">'
            f'<span style="font-size:24px;color:var(--prose);font-weight:600">{CREDIT}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:46px;display:block"></div>')
def no_row(t):
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:22px;background:var(--card);border-radius:40px;box-shadow:var(--ring-card);padding:26px 38px">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:46px;letter-spacing:-.04em;line-height:1.05;max-width:640px;text-decoration:line-through;text-decoration-thickness:5px;text-decoration-color:var(--orange)">{t}</span>'
            f'<span style="font-family:Archivo;font-weight:800;font-size:64px;letter-spacing:-.05em;background:var(--orange);color:var(--ink);border-radius:26px;padding:6px 30px;transform:rotate(-4deg)">NO</span></div>')

# 1
top1 = pad(sk.slide_header(1, N)
           + f'<h1 style="font-weight:400;font-size:128px;line-height:1.0;letter-spacing:-.055em;margin-top:120px">Please stop asking if Shikshaq is an {sk.mark("event.", "papers")}</h1>'
           + sk.art(sk.character("pencil", 130, -14), "left:70px;bottom:30px")
           + sk.art(sk.sun(120, "#FFC700"), "left:330px;bottom:26px")
           + sk.art(sk.character("kulhad", 120, 10), "left:560px;bottom:30px")
           + sk.art(sk.lobe(110, "#FF8000"), "right:90px;bottom:26px"))
bot1 = pad(f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:#fff;opacity:1">{strings[3]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:54px;letter-spacing:-.04em;line-height:1.08;color:#fff;margin-top:16px;max-width:900px">{strings[2]}</p>'
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:50px") + sk.art(sk.mascot("orange", cls="", size=260), "right:-30px;bottom:-60px"), "60px 64px")
s1 = sk.poster([("bone", top1, 800), ("indigo", bot1, None)], W, H)

# 2
top2 = pad(sk.slide_header(2, N)
           + f'<h1 style="font-weight:400;font-size:100px;line-height:1.0;letter-spacing:-.05em;margin-top:40px">Let&rsquo;s clear <br>this {sk.mark("up.", "")}</h1>'
           + sk.art(sk.sun(200, "#FFC700"), "right:90px;top:110px") + sk.art(sk.character("star", 110, 14), "right:340px;top:190px")
           + '<div style="margin-top:20px">' + "".join(no_row(t.replace("'", "&rsquo;")) for t in MIS) + '</div>', "50px 64px")
bot2 = pad(f'<p style="font-family:Geist;font-weight:600;font-size:28px;color:var(--ink)">{strings[7]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:var(--ink);margin-top:12px;max-width:640px">It&rsquo;s for every student who wants it.</p>'
           + sk.art(sk.blob("good", 190), "right:60px;top:50px")
           + sk.art(sk.swipe_arrow("#1F1F1F"), "right:64px;bottom:30px"), "50px 64px")
s2 = sk.poster([("lav", top2, 1000), ("orange", bot2, None)], W, H)

# 3
top3 = pad(sk.slide_header(3, N)
           + f'<h1 style="font-weight:400;font-size:116px;line-height:1.0;letter-spacing:-.055em;margin-top:90px">We started {sk.mark("almost two years", "")} back.</h1>'
           + f'<p style="font-size:38px;color:var(--prose);margin-top:36px">{strings[9]}</p>'
           + sk.art(sk.character("bulb", 170, -10), "right:90px;bottom:44px") + sk.art(sk.lobe(130, "#4351FF"), "right:330px;bottom:70px"), "50px 64px")
stat = lambda big, lab, fs: (f'<div style="flex:1;background:var(--card);border-radius:44px;box-shadow:var(--ring-card);padding:34px 36px"><div style="font-family:Archivo;font-weight:800;font-size:{fs}px;letter-spacing:-.06em;line-height:.9;color:var(--ink)">{big}</div>'
                             f'<p style="font-size:34px;line-height:1.2;color:var(--prose);margin-top:18px">{lab}</p></div>')
bot3 = pad(f'<div style="display:flex;gap:22px">{stat(T, "verified teachers", 170)}{stat("Hundreds", "of past papers, with more queued up", 82)}</div>'
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:50px"), "70px 64px")
s3 = sk.poster([("bone", top3, 780), ("indigo", bot3, None)], W, H)

# 4
top4 = pad(sk.slide_header(4, N)
           + f'<h1 style="font-weight:400;font-size:130px;line-height:1.0;letter-spacing:-.055em;margin-top:70px">By students.<br>For {sk.mark("students.", "papers")}</h1>'
           + f'<h2 style="font-weight:800;font-size:250px;line-height:.9;letter-spacing:-.065em;margin-top:44px">Free.</h2>'
           + sk.art(sk.sun(250, "#FFC700"), "right:60px;bottom:50px"), "50px 64px")
bot4 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:54px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:520px">Find it on our website.</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:64px;top:52px;height:96px;padding:0 48px;font-size:40px;font-weight:800">shikshaq.in</span>'
           f'<div style="position:absolute;left:64px;bottom:50px">{aq_pill()}</div>'
           + sk.art(sk.blob("great", 200), "right:70px;bottom:40px"), "56px 64px")
s4 = sk.poster([("bone", top4, 860), ("dark", bot4, None)], W, H)

async def main():
    return await sk.render_carousel([s1, s2, s3, s4], "out/shikshaq", "about-brief", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
