"""ONE POST (1080x1350): the 5-slide About carousel (2026-12-20 copy) stacked into a single poster.
hook + answer | who we are (owner's copy, trimmed) | what is inside | how to be part of it + close + credit.
Numbers stay 'Hundreds' (owner). Credit: 'A student led startup by NGO' + real AQ wordmark. Run: python scratchpad/shik_about_one_v2.py"""
import asyncio, os, sys, html as _h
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
CREDIT = "A student led startup by NGO"
strings = []
def T(t): strings.append(t); return _h.escape(t, quote=False)
def pad(inner, p="30px 56px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def stat(big, lab, fs):
    return (f'<div style="flex:1;background:var(--card);border-radius:34px;box-shadow:var(--ring-card);padding:14px 26px"><div style="font-family:Archivo;font-weight:800;font-size:{fs}px;letter-spacing:-.06em;line-height:.95">{T(big)}</div>'
            f'<p style="font-size:25px;line-height:1.15;color:var(--prose);margin-top:6px">{T(lab)}</p></div>')
def how(n, t):
    return (f'<div style="display:flex;align-items:center;gap:16px;margin-top:10px"><span style="flex:none;width:46px;height:46px;border-radius:50%;background:#F9F5F1;color:#1C1B19;display:grid;place-items:center;font-family:Archivo;font-weight:800;font-size:28px">{n}</span>'
            f'<span style="font-family:Archivo;font-weight:800;font-size:34px;letter-spacing:-.04em;line-height:1.05;color:#fff">{T(t)}</span></div>')
A = pad(sk.logo(False, 52)
        + f'<h1 style="font-weight:400;font-size:78px;line-height:1.0;letter-spacing:-.055em;margin-top:14px">{T("Please stop asking if Shikshaq is an")} {sk.mark(T("event."), "papers")}</h1>'
        + sk.art(sk.sun(84, "#FFC700"), "right:60px;top:26px") + sk.art(sk.character("pencil", 70, -14), "right:170px;top:30px"), "34px 56px")
B = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:38px;letter-spacing:-.04em;line-height:1.1;color:#fff;max-width:900px">{T("Shikshaq is a free place where students find verified teachers and read past papers.")}</p>', "30px 56px")
C = pad(f'<p style="font-family:Geist;font-weight:600;font-size:24px;color:#BDB6AD">{T("who we are")}</p>'
        f'<h2 style="font-weight:800;font-size:62px;line-height:1.0;letter-spacing:-.055em;color:#fff;margin-top:4px">{T("Built by students and for students.")}</h2>'
        f'<p style="font-size:27px;line-height:1.3;color:#E4DED5;margin-top:12px;max-width:960px">{T("A student led initiative by AquaTerra. Almost two years in, our community has helped shape it by sharing teacher contacts and school past papers. Who understands student struggles better than students themselves?")}</p>', "26px 56px")
D = pad(f'<div style="display:flex;gap:18px">{stat("Hundreds", "of verified teachers", 62)}{stat("Hundreds", "of past papers, answers there too", 62)}</div>', "26px 56px")
E = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:46px;letter-spacing:-.05em;line-height:1.0;color:#fff">{T("For students like me.")} <span style="color:#fff;background:var(--indigo);padding:0 12px;border-radius:12px">{T("And I can be part of it.")}</span></p>'
        f'<p style="font-family:Geist;font-weight:600;font-size:23px;color:#BDB6AD;margin-top:14px">{T("how you can be part of it")}</p>'
        + how(1, "Send us a paper you have.") + how(2, "Recommend a teacher.") + how(3, "Teach? List yourself, free.")
        + f'<span class="pill go" data-tap style="position:absolute;right:56px;bottom:26px;height:64px;padding:0 32px;font-size:28px;font-weight:800">{T("shikshaq.in")}</span>'
        + f'<div style="position:absolute;left:56px;bottom:24px;display:inline-flex;align-items:center;gap:16px;background:var(--card);border-radius:22px;padding:8px 20px;box-shadow:var(--ring-card)">'
          f'<span style="font-size:20px;color:var(--prose);font-weight:600">{T(CREDIT)}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:34px"></div>', "26px 56px")
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs
one = sk.poster([("bone", A, 290), ("indigo", B, 126), ("dark", C, 312), ("peach", D, 150), ("dark", E, None)], W, H, radius=44)
async def main():
    return await sk.render_carousel([one], "out/shikshaq", "about-all2", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
