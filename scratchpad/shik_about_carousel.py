"""CAROUSEL: "What is Shikshaq?" a witty 6-slide explainer, a student led startup by NGO AquaTerra (1080x1350).

Mechanism: the questions people really send us ("is it a tutor? an AI? an event?") answered in one swipe, then the real answer,
the two-year build story, the paper shelf, and the free + built by students close. Built ONLY from engine/shikshaq.py.

Adaptations (precedence ladder): the AquaTerra credit is the real AQ wordmark, unmodified, in a bone pill on the last slide and
a text credit on slide 1; AQ palette/fonts/doodles are NOT used. No digits in copy, so no unconfirmed count is asserted:
the owner said "almost a thousand live"; the public site counts fewer (655/661), so the copy says "hundreds live,
more queued up", true under every figure (CLAUDE.md D5).  Owner facts 2026-12-16: ~2 years in January, 100+ students helped, free.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_carousel.py"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk, core
# sandbox: pip playwright wants a newer chromium than installed; use the pre-installed one
import playwright.async_api as _a
_orig = _a.BrowserType.launch
async def _launch(self, **kw):
    kw.setdefault("executable_path", "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"); kw.setdefault("args", ["--no-sandbox"])
    return await _orig(self, **kw)
_a.BrowserType.launch = _launch

W, H = sk.SIZES["feed"]; N = 6
COPY = {
 1: dict(h=["So, what even is", "Shikshaq?"], sub="We get asked a lot. Swipe for the answer.", chip="a student led startup by NGO AquaTerra"),
 2: dict(eb="what people think we are", h=["Things we have been", "called."], rows=[("A tuition teacher", "Nope"), ("An AI tutor", "Nope"), ("An event", "Nope")],
         chip="no tickets. no stage."),
 3: dict(eb="what we actually are", h=["Students find teachers. Students share papers.", "That is it."], chip="simple, really"),
 4: dict(eb="the long game", h=["Almost two years of building,", "mostly in silence."],
         body="It turns two in January. Over a hundred students have helped build it, and we are still shaping it every day."),
 5: dict(eb="the shelf", h=["Hundreds of papers live.", "More queued up."],
         body="Our team processes them one by one, so you do not have to hunt for them.", chip="more landing soon"),
 6: dict(h1="Free.", h2="Built by students, for students.", foot="Find your teacher. Find your paper.", url="shikshaq.in", sticker="Free to read", collab="A student led startup by NGO"),
}
strings = []
for c in COPY.values():
    for v in c.values():
        for x in (v if isinstance(v, (list, tuple)) else [v]):
            strings += list(x) if isinstance(x, tuple) else [x]
errs, warns = sk.copy_gate(strings); print(errs, warns); assert not errs, errs

def pad(inner, p="56px 64px"):
    return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def eb(text, color, top=96):
    return f'<p style="font-family:Geist;font-weight:600;font-size:32px;color:{color};margin-top:{top}px">{text}</p>'
def head(plain, payoff, size=118, mark="papers", top=26, mw=900):
    return (f'<h1 style="font-weight:400;font-size:{size}px;line-height:1.02;letter-spacing:-.05em;margin-top:{top}px;max-width:{mw}px">'
            f'{plain} {sk.mark(payoff, mark)}</h1>')
def aq_logo(h=46):
    return f'<img src="{core.LOGO}" alt="AquaTerra" style="height:{h}px;display:block">'
def aq_pill(label=True):
    lab = f'<span style="font-size:24px;color:var(--prose);font-weight:600">{COPY[6]["collab"]}</span>' if label else ""
    return (f'<div style="display:inline-flex;flex-direction:column;gap:8px;align-items:flex-start;background:var(--card);border-radius:28px;'
            f'padding:20px 28px;box-shadow:var(--ring-card)">{lab}{aq_logo(46)}</div>')

# 1 --------------------------------------------------------------------------------------------
c = COPY[1]
top1 = pad(sk.slide_header(1, N)
           + f'<h1 style="font-weight:400;font-size:128px;line-height:1.02;letter-spacing:-.05em;margin-top:190px;max-width:900px">'
             f'{c["h"][0]} {sk.mark(c["h"][1], "papers")}</h1>'
           + f'<p style="font-size:38px;color:var(--prose);margin-top:44px">{c["sub"]}</p>'
           + sk.place(sk.pchip("?!", -8, "dark", 44), "right:190px;top:136px")
           + sk.place(sk.pchip("?!", 7, "dark", 44), "right:64px;top:150px"))
bot1 = pad(sk.place(sk.pchip(c["chip"], -4, "bone", 38), "left:64px;top:110px")
           + sk.art(sk.mascot("orange", cls="", size=340), "right:-30px;bottom:-70px")
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:56px"), "0")
s1 = sk.poster([("bone", top1, 800), ("indigo", bot1, None)], W, H)

# 2 --------------------------------------------------------------------------------------------
c = COPY[2]
def row(a, b):
    return (f'<div class="cardrow" style="margin-top:22px;background:var(--muted);border-radius:40px;box-shadow:var(--ring-card);padding:28px 40px">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.04em;text-decoration:line-through;text-decoration-thickness:5px;text-decoration-color:var(--orange)">{a}</span>'
            f'{sk.pchip(b, 0, "dark", 34)}</div>')
top2 = pad(sk.slide_header(2, N) + eb(c["eb"], "var(--orange-deep)", 64)
           + f'<h1 style="font-weight:400;font-size:100px;line-height:1.02;letter-spacing:-.05em;margin-top:20px">{c["h"][0]}<br>{sk.mark(c["h"][1], "")}</h1>'
           + '<div style="margin-top:34px">' + "".join(row(a, b) for a, b in c["rows"]) + '</div>', "50px 64px")
bot2 = pad(sk.place(sk.pchip(c["chip"], 4, "bone", 44), "left:64px;top:70px")
           + sk.art(sk.blob("meh", 250), "right:70px;top:34px")
           + sk.art(sk.swipe_arrow("#F9F5F1"), "left:64px;bottom:44px"), "0")
s2 = sk.poster([("bone", top2, 1010), ("dark", bot2, None)], W, H)

# 3 --------------------------------------------------------------------------------------------
c = COPY[3]
top3 = pad(sk.slide_header(3, N) + eb(c["eb"], "var(--orange-deep)", 96)
           + f'<h1 style="font-weight:400;font-size:112px;line-height:1.02;letter-spacing:-.05em;margin-top:26px;max-width:900px">'
             f'{c["h"][0]} {sk.mark(c["h"][1], "")}</h1>', "56px 64px")
bot3 = pad(sk.place(sk.pchip(c["chip"], -4, "bone", 48), "left:64px;top:80px")
           + sk.art(sk.blob("good", 270), "right:70px;bottom:50px")
           + sk.art(sk.swipe_arrow("#1F1F1F"), "left:64px;bottom:56px"), "0")
s3 = sk.poster([("peach", top3, 860), ("orange", bot3, None)], W, H)

# 4 --------------------------------------------------------------------------------------------
c = COPY[4]
top4 = pad(sk.slide_header(4, N) + eb(c["eb"], "var(--indigo-deep)", 96)
           + head(c["h"][0], c["h"][1], 112, "")
           + f'<p style="font-size:36px;line-height:1.4;color:var(--prose);margin-top:40px;max-width:860px">{c["body"]}</p>')
bot4 = pad(sk.art(sk.lobe(230, "#FF8000"), "right:300px;bottom:-40px")
           + sk.art(sk.sun(190, "#FFC700"), "left:64px;bottom:50px")
           + sk.art(sk.swipe_arrow("#fff"), "right:64px;bottom:56px"), "0")
s4 = sk.poster([("lav", top4, 900), ("indigo", bot4, None)], W, H)

# 5 --------------------------------------------------------------------------------------------
c = COPY[5]
top5 = pad(sk.slide_header(5, N) + eb(c["eb"], "var(--ink)", 96)
           + head(c["h"][0], c["h"][1], 108, "")
           + f'<p style="font-size:36px;line-height:1.4;color:var(--prose);margin-top:40px;max-width:860px">{c["body"]}</p>')
bot5 = pad(sk.place(sk.pchip(c["chip"], 4, "bone", 46), "left:64px;top:80px")
           + sk.art(sk.character("book", 210), "right:90px;bottom:60px")
           + sk.art(sk.swipe_arrow("#F9F5F1"), "left:64px;bottom:56px"), "0")
s5 = sk.poster([("mint", top5, 980), ("dark", bot5, None)], W, H)

# 6 --------------------------------------------------------------------------------------------
c = COPY[6]
top6 = pad(sk.slide_header(6, N)
           + f'<h1 style="font-weight:800;font-size:230px;line-height:.9;letter-spacing:-.06em;margin-top:110px">{c["h1"]}</h1>'
           + f'<h2 style="font-weight:400;font-size:92px;line-height:1.05;letter-spacing:-.05em;margin-top:30px;max-width:900px">{sk.mark(c["h2"], "papers")}</h2>'
           + sk.place(sk.pchip(c["sticker"], 6, "dark", 40), "right:64px;top:150px"))
bot6 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:560px">{c["foot"]}</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:64px;top:56px;height:92px;padding:0 44px;font-size:36px;font-weight:800">{c["url"]}</span>'
           f'<div style="position:absolute;left:64px;bottom:52px">{aq_pill()}</div>', "56px 64px")
s6 = sk.poster([("bone", top6, 800), ("dark", bot6, None)], W, H)

async def main():
    return await sk.render_carousel([s1, s2, s3, s4, s5, s6], "out/shikshaq", "about-carousel", W, H, copy=strings)
if __name__ == "__main__":
    res = asyncio.run(main())
    print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
