"""CAROUSEL v6 (5 slides, 1080x1350): the long About post rebuilt around the owner identity statement (2026-12-17; brain claims, SHIKSHAQ).
Student focused platform under AquaTerra, academic resources more accessible, tutors and past papers in one place, students contribute and support each other.
Numbers stay Hundreds. Credit: A student led startup by NGO + real wordmark. Run: python scratchpad/shik_about_identity.py"""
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
W, H = sk.SIZES["story"]; N = 5
TOP, BOT = 285, 285          # Instagram story safe zones (CLAUDE.md core.STORY_SAFE 220/280, plus a margin): no copy inside them
_poster = sk.poster
_calls = [0]
BAND_TOP = ['<span></span>']*5
def story_poster(panels, W_, H_, **kw):
    i = _calls[0]; _calls[0] += 1
    n = len(panels); out = []
    for k, (fill, html, h) in enumerate(panels):
        t = TOP if k == 0 else 0
        b = BOT if k == n - 1 else 0
        art = ""
        if k == 0: art += BAND_ART_TOP[i]
        if k == n - 1: art += BAND_ART_BOT[i]
        out.append((fill, f'<div style="position:absolute;left:0;right:0;top:{t}px;bottom:{b}px">{html}</div>' + art, (h + TOP) if (k == 0 and h) else h))
    return _poster(out, W_, H_, **kw)
sk.poster = story_poster
def _row(items, y, side="bottom"):
    return "".join(sk.art(it, f"left:{x}px;{side}:{y}px") for x, it in items)
BAND_ART_TOP = [
    _row([(80, sk.character("pencil", 120, -14)), (800, sk.sun(130, "#FFC700"))], 80, "top"),
    _row([(80, sk.character("star", 120, 12)), (800, sk.sun(130, "#FFC700"))], 80, "top"),
    _row([(80, sk.character("book", 120, -8)), (800, sk.lobe(120, "#5B7BD9"))], 80, "top"),
    _row([(80, sk.character("backpack", 120, 8)), (800, sk.character("star", 120, 12))], 80, "top"),
    _row([(80, sk.character("clock", 120, 8)), (800, sk.sun(130, "#FFC700"))], 80, "top"),
]
BAND_ART_BOT = [
    _row([(80, sk.character("pencil", 110, -14)), (330, sk.character("star", 110, 12)), (570, sk.character("book", 110, -8))], 70),
    _row([(80, sk.lobe(110, "#5B7BD9")), (330, sk.character("clock", 110, 8)), (570, sk.character("bulb", 110, -8)), (800, sk.character("pencil", 110, 12))], 70),
    _row([(80, sk.character("book", 110, -8)), (330, sk.sun(110, "#FFC700")), (570, sk.character("star", 110, 12)), (800, sk.lobe(110, "#5B7BD9"))], 70),
    _row([(80, sk.character("pencil", 110, -14)), (330, sk.character("bulb", 110, -8)), (570, sk.sun(110, "#FFC700")), (800, sk.character("star", 110, 12))], 70),
    _row([(420, sk.character("star", 110, 12)), (640, sk.character("book", 110, -8)), (860, sk.character("pencil", 110, 12))], 70),
]

CREDIT = "A student led startup by NGO"
strings = []
def T(t):
    """register a visible string with the copy gate, return it HTML-safe (curly apostrophes)."""
    strings.append(t); return _h.escape(t, quote=False).replace("'", "&rsquo;")
def pad(inner, p="56px 64px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def H1(t, mk=None, size=100, color="", top=40, mw=940):
    body = T(t) if mk is None else f'{T(t[:t.index(mk)])}{sk.mark(T(mk), color)}{T(t[t.index(mk)+len(mk):])}' if t.index(mk) + len(mk) < len(t) else f'{T(t[:t.index(mk)])}{sk.mark(T(mk), color)}'
    return f'<h1 style="font-weight:400;font-size:{size}px;line-height:1.0;letter-spacing:-.055em;margin-top:{top}px;max-width:{mw}px">{body}</h1>'
def eyebrow(t, color="var(--ink)", top=70): return f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:{color};margin-top:{top}px">{T(t)}</p>'
def para(t, size=36, color="var(--prose)", top=30, mw=900): return f'<p style="font-size:{size}px;line-height:1.38;color:{color};margin-top:{top}px;max-width:{mw}px">{T(t)}</p>'
def aq_pill():
    return (f'<div style="display:inline-flex;flex-direction:column;gap:8px;align-items:flex-start;background:var(--card);border-radius:28px;padding:20px 28px;box-shadow:var(--ring-card)">'
            f'<span style="font-size:24px;color:var(--prose);font-weight:600">{T(CREDIT)}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:46px;display:block"></div>')
def lockup():
    return (f'<div style="position:absolute;left:64px;right:64px;bottom:44px;display:flex;align-items:center;justify-content:space-between;gap:30px;background:var(--card);border-radius:36px;box-shadow:var(--ring-card);padding:26px 36px">'
            f'{sk.logo(False, 80)}<span style="width:3px;align-self:stretch;background:#D9D2C8;border-radius:2px"></span>'
            f'<span style="display:flex;flex-direction:column;gap:8px;align-items:flex-start"><span style="font-size:24px;color:var(--prose);font-weight:600">{T(CREDIT)}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:62px;display:block"></span></div>')
def card(title, body, icon="shield", tile=("var(--panel)", "#F9F5F1"), gap=18, tsize=42, bsize=30):
    return (f'<div style="display:flex;align-items:flex-start;gap:24px;margin-top:{gap}px;background:var(--card);border-radius:38px;box-shadow:var(--ring-card);padding:22px 30px 24px 22px">'
            f'<span style="flex:none;width:80px;height:80px;border-radius:50%;background:{tile[0]};display:grid;place-items:center">{sk.icon(icon, 42, tile[1], 2.6)}</span>'
            f'<span><span style="display:block;font-family:Archivo;font-weight:800;font-size:{tsize}px;letter-spacing:-.04em;line-height:1.05;margin-top:4px">{T(title)}</span>'
            f'<span style="display:block;font-size:{bsize}px;line-height:1.28;color:var(--prose);margin-top:8px">{T(body)}</span></span></div>')
def bottom(chip, tilt=-3, art="", arrow="#F9F5F1", chip_tone="bone"):
    return pad(sk.place(sk.pchip(T(chip), tilt, chip_tone, 38), "left:64px;top:44px") + art + (sk.art(sk.swipe_arrow(arrow), "left:64px;bottom:34px") if arrow else ""), "0")
TILE_P = ("var(--indigo)", "#FFFFFF")
slides = []

# 1 hook
top = pad(sk.slide_header(1, N) + H1("Please stop asking if Shikshaq is an event.", "event.", 128, "papers", 120)
          + sk.art(sk.character("pencil", 130, -14), "left:70px;bottom:30px") + sk.art(sk.sun(120, "#FFC700"), "left:330px;bottom:26px")
          + sk.art(sk.character("kulhad", 120, 10), "left:560px;bottom:30px") + sk.art(sk.lobe(110, "#5B7BD9"), "right:90px;bottom:26px"))
bot = pad(f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:#fff">{T("so, what is it")}</p>'
          f'<p style="font-family:Archivo;font-weight:800;font-size:54px;letter-spacing:-.04em;line-height:1.08;color:#fff;margin-top:16px;max-width:900px">{T("Shikshaq is a free place where students find verified teachers and read past papers.")}</p>'
          + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:50px") + sk.art(sk.mascot("orange", cls="", size=260), "right:-30px;bottom:-60px"), "60px 64px")
slides.append(sk.poster([("bone", top, 800), ("indigo", bot, None)], W, H))

# 3 who we are
dk = pad(sk.slide_header(2, N, on_dark=True) + eyebrow("who we are", "#BDB6AD", 56)
         + f'<h1 style="font-weight:800;font-size:104px;line-height:1.0;letter-spacing:-.055em;color:#fff;margin-top:24px">{T("Built by students")}<br>{T("and for")} {sk.mark(T("students."), "papers")}</h1>'
         + f'<p style="font-size:35px;line-height:1.36;color:#E4DED5;margin-top:44px;max-width:900px">{T("Shikshaq is a student led initiative by AquaTerra. Almost two years in, our community has helped shape it by sharing teacher contacts and school past papers, making learning a little easier and a lot more accessible. Who understands student struggles better than students themselves?")}</p>'
                  + sk.art(sk.character("pencil", 110, -14), "left:80px;bottom:300px")
         + sk.art(sk.character("star", 100, 12), "left:330px;bottom:290px")
         + sk.art(sk.character("book", 110, -8), "left:560px;bottom:300px")
         + sk.art(sk.sun(120, "#FFC700"), "left:790px;bottom:285px")
         + f'<div style="position:absolute;left:64px;bottom:60px">{aq_pill()}</div>' + sk.art(sk.character("backpack", 130, 8), "right:70px;bottom:62px"), "46px 64px")
slides.append(sk.poster([("dark", dk, None)], W, H))

# 4 in one place
top = pad(sk.slide_header(3, N) + eyebrow("what it is", "var(--ink)", 40) + H1("Tutors and past papers, in one place.", "in one place.", 84, "", 16)
          + card("Hundreds of verified teachers", "Find a tutor for your subject, board and area, and message them on WhatsApp.", "shield")
          + card("Hundreds of papers, with answers", "Real question papers from real schools. The answers are there too.", "book")
          + card("Each other", "Students send in papers, recommend teachers and help each other out.", "people"), "46px 64px")
slides.append(sk.poster([("bone", top, 1010), ("dark", bottom("one place, no hunting", 3, sk.art(sk.blob("good", 120), "right:70px;top:36px")), None)], W, H))

# 10 community
top = pad(sk.slide_header(4, N) + eyebrow("the community", "var(--indigo-deep)", 40) + H1("Students help students.", "help students.", 100, "papers", 16)
          + card("Send a paper you have", "Sat a prelim? Share it so the next batch skips the hunt.", "book", TILE_P)
          + card("Recommend a teacher", "Know a good one? Tell us and we will reach out to get them listed, free.", "people", TILE_P)
          + card("Teach? List yourself", "Set your own rate and keep all of it.", "rupee", TILE_P)
          + card("Help build it", "Over a hundred students already have.", "heart", TILE_P), "46px 64px")
slides.append(sk.poster([("lav", top, 1165), ("dark", bottom("you can be part of it", 3, sk.art(sk.sun(90, "#FFC700"), "right:70px;top:22px"), arrow=None), None)], W, H))

# 12 close
top = pad(sk.slide_header(5, N) + f'<h1 style="font-weight:400;font-size:116px;line-height:1.0;letter-spacing:-.055em;margin-top:30px">{T("For students")}<br>{T("like me.")}</h1>'
          + f'<h2 style="font-weight:800;font-size:92px;line-height:.98;letter-spacing:-.06em;margin-top:22px">{T("And I can be")} {sk.mark(T("part of it."), "papers")}</h2>' + sk.art(sk.sun(130, "#FFC700"), "right:60px;bottom:30px"), "50px 64px")
def how(n, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin-top:16px"><span style="flex:none;width:64px;height:64px;border-radius:50%;background:#F9F5F1;color:#1C1B19;display:grid;place-items:center;font-family:Archivo;font-weight:800;font-size:38px">{n}</span>'
            f'<span style="font-family:Archivo;font-weight:800;font-size:42px;letter-spacing:-.04em;line-height:1.05;color:#fff">{T(t)}</span></div>')
dk = pad(f'<p style="font-family:Geist;font-weight:600;font-size:28px;color:#BDB6AD">{T("how you can be part of it")}</p>'
         + how(1, "Send us a paper you have.") + how(2, "Recommend a teacher.") + how(3, "Teach? List yourself, free.")
         + f'<span class="pill go" data-tap style="position:absolute;right:64px;bottom:232px;height:80px;padding:0 40px;font-size:34px;font-weight:800">{T("shikshaq.in")}</span>'
         + lockup(), "46px 64px")
slides.append(sk.poster([("bone", top, 700), ("dark", dk, None)], W, H))

errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs
async def main():
    return await sk.render_carousel(slides, "out/shikshaq", "story-5", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
