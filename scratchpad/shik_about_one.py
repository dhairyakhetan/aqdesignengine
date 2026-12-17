"""ONE POST (1080x1350): the whole 'what is Shikshaq' story in five stacked panels.
event hook + brief | the three NOs | almost two years + teachers + papers | by students for students, free, website | credit.
Figures: teachers = sk.FACTS['teachers'] (asOf 2026-11-27, re-read live before posting); papers stay 'hundreds' (CLAUDE.md D5).
Credit: 'A student led startup by NGO' + real AQ wordmark, unmodified. Nothing else AQ.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_one.py"""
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
W, H = sk.SIZES["feed"]; T = sk.FACTS["teachers"]
CREDIT = "A student led startup by NGO"
MIS = ["It's a club.", "It's for underprivileged children.", "It's an event."]
strings = ["Please stop asking if Shikshaq is an", "event.", "Shikshaq is a free place where students find verified teachers and read past papers.",
           "NO", "We started almost two years back.", f"{T}", "verified teachers", "Hundreds", "of past papers, more queued up",
           "By students, for students.", "Free.", "Find it on our website.", "shikshaq.in", CREDIT] + MIS
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs
def pad(inner, p="40px 56px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def no_row(t):
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;margin-top:12px;background:var(--card);border-radius:30px;box-shadow:var(--ring-card);padding:8px 24px 8px 30px">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:34px;letter-spacing:-.04em;line-height:1.05;text-decoration:line-through;text-decoration-thickness:4px;text-decoration-color:var(--indigo)">{t}</span>'
            f'<span style="font-family:Archivo;font-weight:800;font-size:38px;letter-spacing:-.05em;background:var(--panel);color:var(--page);border-radius:18px;padding:0 20px;transform:rotate(-4deg)">NO</span></div>')
stat = lambda big, lab, fs: (f'<div style="flex:1;background:var(--card);border-radius:36px;box-shadow:var(--ring-card);padding:14px 26px"><div style="font-family:Archivo;font-weight:800;font-size:{fs}px;letter-spacing:-.06em;line-height:.9">{big}</div>'
                             f'<p style="font-size:26px;line-height:1.15;color:var(--prose);margin-top:6px">{lab}</p></div>')

A = pad(sk.logo(False, 52)
        + f'<h1 style="font-weight:400;font-size:88px;line-height:1.0;letter-spacing:-.055em;margin-top:22px">Please stop asking if Shikshaq is an {sk.mark("event.", "papers")}</h1>'
        + sk.art(sk.sun(84, "#FFC700"), "right:60px;top:26px") + sk.art(sk.character("pencil", 70, -14), "right:170px;top:30px"), "36px 56px")
B = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:36px;letter-spacing:-.04em;line-height:1.1;color:#fff;max-width:760px">{strings[2]}</p>'
        + sk.art(sk.mascot("orange", cls="", size=150), "right:-20px;bottom:-60px"), "34px 56px")
C = pad("".join(no_row(t.replace("'", "&rsquo;")) for t in MIS), "22px 56px")
D = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:40px;letter-spacing:-.045em;line-height:1.05">{strings[4]} <span style="font-weight:400">Now:</span></p>'
        f'<div style="display:flex;gap:18px;margin-top:16px">{stat(T, "verified teachers", 84)}{stat("Hundreds", "of past papers, more queued up", 52)}</div>', "26px 56px")
E_ = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:38px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:640px">By students, for students. <span style="color:var(--orange)">Free.</span><br>Find it on our website.</p>'
         f'<span class="pill go" data-tap style="position:absolute;right:56px;top:26px;height:68px;padding:0 32px;font-size:30px;font-weight:800">shikshaq.in</span>'
         f'<div style="position:absolute;left:56px;bottom:22px;display:inline-flex;align-items:center;gap:16px;background:var(--card);border-radius:24px;padding:10px 22px;box-shadow:var(--ring-card)">'
         f'<span style="font-size:22px;color:var(--prose);font-weight:600">{CREDIT}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:38px"></div>', "30px 56px")
one = sk.poster([("bone", A, 350), ("indigo", B, 178), ("lav", C, 318), ("peach", D, 252), ("dark", E_, None)], W, H, radius=48)
async def main():
    return await sk.render_carousel([one], "out/shikshaq", "about-all", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
