"""CAROUSEL: "So, what IS Shikshaq?" (7 slides, 1080x1350), a funny identity-crisis explainer, in the Shikshaq language.

Brief (owner, 2026-12-16): nearly two years of building (two years in January), over a hundred students have helped,
a student-to-teacher finder plus a shared past-paper library, free, built by students for students. People keep mistaking
it for a tuition teacher, an AI tutor, an event. Collaboration with AquaTerra.

Flow: cover > "not a tuition teacher" > "not an AI tutor" > "not an event" > what it actually is > two years, quietly > free + AquaTerra.
Modes as data: teacher joke = teachers mode (peach/orange); AI + the papers answer = papers mode (lavender/indigo); the event joke on mint.

Decisions recorded (CLAUDE.md section 2 ladder, Shikshaq version):
  * PAPER COUNT: asked, owner chose "no number, just hundreds". No digit appears for papers. "Thousands" is banned by copy_gate
    (unsourced social proof), so the queue is "many more waiting", never a figure.
  * "two years in January" and "over a hundred students" are owner-stated and written in WORDS, so no unsourced numeral is printed.
  * The brand is spelled SHIKSHAQ (the site, the logo). The brief spelled it Shikshak.
  * AquaTerra credit is a TYPE credit in Shikshaq's own face on the closing slide. AQ's palette, doodles, logo treatment and craft
    layer are deliberately not used (CLAUDE.md: Shikshaq is not AQ). Instagram's own Collab tag carries the account link.
  * Humour kept to what is true: no claim about results, no invented testimonial, no invented event.

Run:  PYTHONIOENCODING=utf-8 python scratchpad/shik_carousel_what_is_shikshaq.py
"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk

W, H = sk.SIZES["feed"]
N = 7

COPY = {
    1: dict(h=["So, what", "is Shikshaq?"], sub="A short list of things people have guessed.", chip="spoiler: none of them"),
    2: dict(eb="guess one", h=["Is it a tuition", "teacher?"], big="Nope.", sub="We cannot take your Maths class. We have tried to explain this politely.",
            chip="wrong number"),
    3: dict(eb="guess two", h=["Is it an AI", "tuition teacher?"], big="Also no.", sub="No robot is marking your homework. Just students who also have exams.",
            chip="no chatbots here"),
    4: dict(eb="guess three", h=["Is it an", "event?"], big="Please, no.", sub="No stage, no chief guest, no after party. We checked.",
            chip="no tickets"),
    5: dict(eb="okay, the real answer", h1=["Students find their", "teachers.", "Students share their", "papers."],
            r1="Find a teacher", s1="free to browse", r2="Past papers", s2="hundreds live", r3="In the queue", s3="many more soon",
            chip="all in one place"),
    6: dict(eb="the quiet part", h=["Two years of", "building."], sub="Two years this January. Over a hundred students have helped shape it, and we keep shaping it every single day.",
            sub2="We just do not talk about it much.", chip="still not done"),
    7: dict(h1="Free.", h2="Built by students, for students.", body="Find a teacher. Find the papers. Help the next student find them too.",
            credit_a="In collaboration with", credit_b="AquaTerra", url="shikshaq.in", sticker="no catch"),
}
strings = []
for c in COPY.values():
    for v in c.values():
        strings += list(v) if isinstance(v, (list, tuple)) else [v]


def pad(inner, p="56px 64px"):
    return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'


def eb(text, color, top=120):
    return f'<p style="font-family:Geist;font-weight:600;font-size:32px;color:{color};margin-top:{top}px">{text}</p>'


def h1(lines, size, payoff_tone, mt=18, mw=900, last_mark=True):
    plain = " ".join(lines[:-1])
    return (f'<h1 style="font-weight:400;font-size:{size}px;line-height:1.02;letter-spacing:-.05em;margin-top:{mt}px;max-width:{mw}px">'
            f'{plain} {sk.mark(lines[-1], payoff_tone)}</h1>')


# ---------- 1 cover (papers mode) ----------------------------------------------------------------
c = COPY[1]
top1 = pad(sk.slide_header(1, N)
           + f'<h1 style="font-weight:400;font-size:150px;line-height:1;letter-spacing:-.055em;margin-top:170px">'
             f'{c["h"][0]}<br>{sk.mark(c["h"][1], "papers")}</h1>'
           + f'<p style="font-size:38px;color:var(--prose);margin-top:44px">{c["sub"]}</p>'
           + sk.place(sk.pchip("?!", -8, "dark", 44), "right:200px;top:136px")
           + sk.place(sk.pchip("??", 7, "dark", 44), "right:64px;top:150px"))
bot1 = pad(sk.place(sk.pchip(c["chip"], -4, "bone", 48), "left:64px;top:110px")
           + sk.art(sk.mascot("orange", cls="", size=340), "right:-30px;bottom:-70px")
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:56px"), "0")
s1 = sk.poster([("bone", top1, 800), ("dark", bot1, None)], W, H)


# ---------- 2 not a tuition teacher (teachers mode) ---------------------------------------------
def guess_slide(i, c, top_fill, bot_fill, eb_color, tone, art_html, chip_tone, arrow_color, chip_tilt, top_h=700, big=210):
    top = pad(sk.slide_header(i, N)
              + eb(c["eb"], eb_color, 90)
              + f'<h1 style="font-weight:400;font-size:112px;line-height:1.02;letter-spacing:-.05em;margin-top:22px">'
                f'{c["h"][0]}<br>{c["h"][1]}</h1>'
              + sk.place(sk.pchip(c["chip"], chip_tilt, chip_tone if top_fill != "bone" else "dark", 44), "right:64px;top:540px"))
    bot = pad(f'<h2 style="font-family:Archivo;font-weight:800;font-size:{big}px;line-height:.9;letter-spacing:-.06em;margin-top:34px">{c["big"]}</h2>'
              f'<p style="font-size:34px;line-height:1.4;max-width:600px;margin-top:30px;font-weight:500">{c["sub"]}</p>'
              + art_html
              + sk.art(sk.swipe_arrow(arrow_color), "left:64px;bottom:50px"), "56px 64px")
    return sk.poster([(top_fill, top, top_h), (bot_fill, bot, None)], W, H)


s2 = guess_slide(2, COPY[2], "peach", "orange", "var(--orange-deep)", "",
                 sk.art(sk.character("cap", 270), "right:70px;bottom:50px"), "dark", "#1F1F1F", 5)
s3 = guess_slide(3, COPY[3], "lav", "dark", "var(--indigo-deep)", "",
                 sk.art(sk.character("bulb", 260), "right:80px;bottom:40px"), "dark", "#F9F5F1", -5)
s4 = guess_slide(4, COPY[4], "bone", "mint", "var(--prose)", "",
                 sk.art(sk.character("kulhad", 260), "right:80px;bottom:50px"), "dark", "#1F1F1F", 6, big=150)

# ---------- 5 the real answer (papers mode) -----------------------------------------------------
c = COPY[5]


def row(label, status, tint, fg, icon_html):
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;background:{tint};border-radius:36px;'
            f'padding:20px 34px;margin-top:14px"><span style="display:flex;align-items:center;gap:24px">{icon_html}'
            f'<span style="font-family:Archivo;font-weight:800;font-size:44px;letter-spacing:-.04em;color:#1F1F1F">{label}</span></span>'
            f'<span style="font-family:Geist;font-weight:600;font-size:28px;color:{fg}">{status}</span></div>')


dot = lambda col: f'<span style="width:22px;height:22px;border-radius:50%;background:{col};display:inline-block"></span>'
top5 = pad(sk.slide_header(5, N)
           + eb(c["eb"], "var(--indigo-deep)", 70)
           + f'<h1 style="font-weight:400;font-size:90px;line-height:1.03;letter-spacing:-.05em;margin-top:20px">'
             f'{c["h1"][0]} {sk.mark(c["h1"][1], "")}<br>{c["h1"][2]} {sk.mark(c["h1"][3], "papers")}</h1>')
bot5 = pad(row(c["r1"], c["s1"], "var(--orange-tint)", "var(--orange-deep)", dot("#FF8000"))
           + row(c["r2"], c["s2"], "var(--indigo-tint)", "var(--indigo-deep)", dot("#4351FF"))
           + row(c["r3"], c["s3"], "var(--card)", "var(--text2)", dot("#776F67"))
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:50px"), "44px 64px")
s5 = sk.poster([("bone", top5, 740), ("dark", bot5, None)], W, H)

# ---------- 6 two years, quietly ------------------------------------------------------------------
c = COPY[6]
top6 = pad(sk.slide_header(6, N)
           + eb(c["eb"], "var(--orange-deep)", 90)
           + f'<h1 style="font-weight:400;font-size:130px;line-height:1;letter-spacing:-.055em;margin-top:24px">'
             f'{c["h"][0]}<br>{sk.mark(c["h"][1], "")}</h1>'
           + sk.art(sk.sun(210, "#FFC700"), "right:70px;top:190px"))
bot6 = pad(f'<p style="font-size:38px;line-height:1.38;font-weight:500;max-width:860px">{c["sub"]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:50px;letter-spacing:-.04em;line-height:1.1;margin-top:34px">{c["sub2"]}</p>'
           + sk.place(sk.pchip(c["chip"], 5, "dark", 40), "right:64px;bottom:150px")
           + sk.art(sk.swipe_arrow("#1F1F1F"), "left:64px;bottom:50px"), "56px 64px")
s6 = sk.poster([("peach", top6, 620), ("orange", bot6, None)], W, H)

# ---------- 7 free + AquaTerra ----------------------------------------------------------------------
c = COPY[7]
top7 = pad(sk.slide_header(7, N)
           + f'<h1 style="font-weight:800;font-size:250px;line-height:.9;letter-spacing:-.06em;margin-top:110px">{c["h1"]}</h1>'
           + f'<h2 style="font-weight:400;font-size:84px;line-height:1.05;letter-spacing:-.05em;margin-top:30px;max-width:900px">{sk.mark(c["h2"], "mint")}</h2>'
           + f'<p style="font-size:35px;line-height:1.4;color:var(--prose);margin-top:40px;max-width:700px">{c["body"]}</p>'
           + sk.place(sk.pchip(c["sticker"], 6, "dark", 40), "right:64px;top:150px"))
bot7 = pad(f'<p style="font-family:Geist;font-weight:500;font-size:30px;color:var(--page);opacity:1">{c["credit_a"]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:96px;letter-spacing:-.05em;line-height:1;color:#fff;margin-top:10px">{c["credit_b"]}</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:64px;bottom:56px;height:96px;padding:0 48px;font-size:38px;font-weight:800">{c["url"]}</span>', "60px 64px")
s7 = sk.poster([("mint", top7, 900), ("dark", bot7, None)], W, H)


# base colour: the page ground behind every panel is Shikshaq indigo (owner request, 2026-12-16). No panel on this
# carousel is indigo any more (slides 1 and 5 use the dark panel), so frame and panel never merge.
GROUND = '<div style="position:absolute;inset:0;background:var(--indigo)"></div>'
s1, s2, s3, s4, s5, s6, s7 = [GROUND + x for x in (s1, s2, s3, s4, s5, s6, s7)]


async def main():
    return await sk.render_carousel([s1, s2, s3, s4, s5, s6, s7], "out/shikshaq", "what-is-shikshaq-indigo", W, H, copy=strings)

if __name__ == "__main__":
    res = asyncio.run(main())
    print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
