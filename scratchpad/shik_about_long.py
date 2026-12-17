"""CAROUSEL v5 (13 slides, 1080x1350): the LONG, detailed 'what is Shikshaq' post (owner brief 2026-12-18).
Who we are | why we built it | what we actually do | what we offer (numbers) | find a teacher in three steps | browse your way | why families trust it |
read the papers | where the papers came from | if you teach | close.  Slides 1-2 are the hook (event) and the three NOs.
Copy is the site's OWN wording, read from training_samples/shikshaq/about-m.jpg and home-m.jpg (2026-11-27 test deployment, same code and data as shikshaq.in),
shortened for a poster. Numbers: 'Hundreds' of teachers and papers (owner, 2026-12-17); the two-free-questions line is NOT used (owner asked to delete it);
'answers are there too' is the owner's statement. Every visible string goes through sk.copy_gate via T().
Colour discipline: ONE saturated orange per slide; NO chips and tiles are ink. Credit: 'A student led startup by NGO' + real AQ wordmark, unmodified.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_long.py"""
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
W, H = sk.SIZES["feed"]; N = 13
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

# 2 the NOs
def no_row(t):
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:22px;background:var(--card);border-radius:40px;box-shadow:var(--ring-card);padding:26px 38px">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:46px;letter-spacing:-.04em;line-height:1.05;max-width:640px;text-decoration:line-through;text-decoration-thickness:5px;text-decoration-color:var(--indigo)">{T(t)}</span>'
            f'<span style="font-family:Archivo;font-weight:800;font-size:64px;letter-spacing:-.05em;background:var(--panel);color:var(--page);border-radius:26px;padding:6px 30px;transform:rotate(-4deg)">{T("NO")}</span></div>')
top = pad(sk.slide_header(2, N) + H1("Let's clear this up.", "up.", 100, "papers", 40, 560) + sk.art(sk.sun(170, "#FFC700"), "right:100px;top:130px")
          + '<div style="margin-top:20px">' + "".join(no_row(t) for t in ["It's a club.", "It's for underprivileged children.", "It's an event."]) + '</div>', "50px 64px")
bot = pad(f'<p style="font-family:Geist;font-weight:600;font-size:28px;color:var(--ink)">{T("what it actually is")}</p>'
          f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:var(--ink);margin-top:12px;max-width:640px">{T("It's for every student who wants it.")}</p>'
          + sk.art(sk.blob("good", 190), "right:60px;top:50px") + sk.art(sk.swipe_arrow("#1F1F1F"), "right:64px;bottom:30px"), "50px 64px")
slides.append(sk.poster([("lav", top, 1000), ("orange", bot, None)], W, H))

# 3 who we are
dk = pad(sk.slide_header(3, N, on_dark=True) + eyebrow("who we are", "#BDB6AD", 56)
         + f'<h1 style="font-weight:800;font-size:96px;line-height:1.0;letter-spacing:-.055em;color:#fff;margin-top:26px">{T("A student team, building the list Kolkata never had.")}</h1>', "46px 64px")
bn = pad(para("Shikshaq is made by AquaTerra, an NGO whose team are students. We started almost two years back, and over a hundred students have helped build it. We are still shaping it every day.", 36, "var(--prose)", 0)
         + f'<div style="position:absolute;left:64px;bottom:44px">{aq_pill()}</div>' + sk.art(sk.character("backpack", 120, 8), "right:64px;bottom:50px"), "46px 64px")
slides.append(sk.poster([("dark", dk, 700), ("bone", bn, None)], W, H))

# 4 why we built it
mt = pad(sk.slide_header(4, N) + eyebrow("why we built it", "#1B6E44", 56)
         + f'<h1 style="font-weight:400;font-size:92px;line-height:1.0;letter-spacing:-.055em;margin-top:24px">{T("Finding a tutor should not be a favour you ask around for.")}</h1>'
         + para("In Kolkata, finding a teacher still runs on hearsay and a phone number that may not work. So we built the boring version: the fee, the boards and the area written down before you contact anyone, then straight to WhatsApp.", 34, "var(--prose)", 30), "46px 64px")
bt = bottom("the boring version, on purpose", -3, sk.art(sk.character("clock", 130, 8), "right:70px;top:30px"))
slides.append(sk.poster([("mint", mt, 1060), ("dark", bt, None)], W, H))

# 5 what we actually do
top = pad(sk.slide_header(5, N) + eyebrow("what we actually do", "var(--ink)", 40) + H1("Three things, then we get out of the way.", "get out of the way.", 78, "", 16)
          + card("We check who is on the list", "A teacher is verified before they appear.", "shield")
          + card("We host the papers, free to read", "Real question papers, kept as they were set. The answers are there too.", "book")
          + card("Then we stay out of it", "You message the teacher yourself on WhatsApp. We take no commission.", "chat"), "46px 64px")
slides.append(sk.poster([("bone", top, 1010), ("dark", bottom("simple on purpose", 3, sk.art(sk.blob("good", 120), "right:70px;top:36px")), None)], W, H))

# 6 numbers
def num(label, big, line, fill, deep, fs=118):
    return pad(f'<p style="font-family:Geist;font-weight:600;font-size:28px;color:{deep}">{T(label)}</p>'
               f'<p style="font-family:Archivo;font-weight:800;font-size:{fs}px;letter-spacing:-.065em;line-height:.9;margin-top:12px">{T(big)}</p>'
               f'<p style="font-size:34px;line-height:1.2;color:var(--prose);margin-top:12px">{T(line)}</p>', "36px 64px")
top = pad(sk.slide_header(6, N) + H1("So, what do we offer?", "offer?", 104, "papers", 40), "46px 64px")
slides.append(sk.poster([("bone", top, 360),
    ("peach", num("teachers", "Hundreds", "of verified teachers in Kolkata, across ICSE, CBSE, IGCSE, IB and State boards.", "peach", "var(--orange-deep)"), 320),
    ("lav", num("past papers", "Hundreds", "of papers live now, with the answers there too. More to come.", "lav", "var(--indigo-deep)"), 320),
    ("mint", num("commission", "Zero", "Teachers keep every rupee of their fee. We never invoice anyone.", "mint", "#1B6E44"), None)], W, H))

# 7 three steps
def step(n, title, body):
    return (f'<div style="display:flex;align-items:flex-start;gap:26px;margin-top:20px;background:var(--card);border-radius:38px;box-shadow:var(--ring-card);padding:24px 32px 26px 24px">'
            f'<span style="flex:none;width:92px;height:92px;border-radius:50%;background:var(--panel);color:var(--page);display:grid;place-items:center;font-family:Archivo;font-weight:800;font-size:58px;letter-spacing:-.05em">{n}</span>'
            f'<span><span style="display:block;font-family:Archivo;font-weight:800;font-size:46px;letter-spacing:-.04em;line-height:1.05;margin-top:2px">{T(title)}</span>'
            f'<span style="display:block;font-size:31px;line-height:1.28;color:var(--prose);margin-top:8px">{T(body)}</span></span></div>')
top = pad(sk.slide_header(7, N) + eyebrow("two minutes, start to finish", "var(--orange-deep)", 40) + H1("Find a teacher in three steps.", "three steps.", 84, "", 16)
          + step(1, "Tell us the subject", "Subject, class and your area. Three taps, no account needed.")
          + step(2, "Compare real profiles", "Rates, boards, reviews and travel radius, all on one card.")
          + step(3, "Message on WhatsApp", "Talk to the teacher directly. Shikshaq never sits in the middle."), "46px 64px")
slides.append(sk.poster([("peach", top, 1010), ("dark", bottom("no fees. no middleman. no commission.", -3, sk.art(sk.character("bulb", 120, -8), "right:70px;top:30px")), None)], W, H))

# 8 browse your way
SUBJ = ["Maths", "English", "Hindi", "Chemistry", "Biology", "Accounts", "Computers", "Psychology"]
def spill(s):
    p = sk.subject_palette(s)
    return f'<span style="display:inline-block;margin:0 12px 14px 0;padding:14px 30px;border-radius:999px;background:{p["tint"]};color:{p["text"]};font-family:Archivo;font-weight:800;font-size:38px;letter-spacing:-.03em;box-shadow:var(--ring)">{T(s)}</span>'
def bpill(b):
    return f'<span style="display:inline-block;margin:0 12px 14px 0;padding:14px 32px;border-radius:999px;background:var(--panel);color:var(--page);font-family:Archivo;font-weight:800;font-size:38px;letter-spacing:-.03em">{T(b)}</span>'
top = pad(sk.slide_header(8, N) + H1("Browse it your way.", "your way.", 100, "papers", 36)
          + eyebrow("pick a subject", "var(--indigo-deep)", 46) + '<div style="margin-top:16px">' + "".join(spill(s) for s in SUBJ) + '</div>'
          + eyebrow("pick your board", "var(--indigo-deep)", 28) + '<div style="margin-top:16px">' + "".join(bpill(b) for b in ["ICSE", "CBSE", "IGCSE", "IB", "State"]) + '</div>'
          + eyebrow("pick your class", "var(--indigo-deep)", 28) + f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;margin-top:12px">{T("Classes IV to XII")}</p>', "46px 64px")
slides.append(sk.poster([("lav", top, 1090), ("dark", bottom("then tell us your area", 3, sk.art(sk.sun(120, "#FFC700"), "right:70px;top:30px")), None)], W, H))

# 9 why families trust it
top = pad(sk.slide_header(9, N) + eyebrow("why families trust it", "var(--orange-deep)", 40) + H1("Verified. Free. Honest.", "Honest.", 96, "", 16)
          + card("Verified, every one", "ID and degree checked by a human before a profile goes live.", "shield")
          + card("No commission, ever", "Teachers keep every rupee of their fee. We never invoice anyone.", "rupee")
          + card("Reviews you can trust", "Every review comes from a student who actually messaged the teacher.", "people")
          + card("Verified means a person checked", "No badge where we have not checked. We show less rather than imply more.", "cap"), "46px 64px")
slides.append(sk.poster([("peach", top, 1130), ("dark", bottom("a person checked", -3, sk.art(sk.blob("good", 110), "right:70px;top:34px"), arrow=None), None)], W, H))

# 10 read the papers
top = pad(sk.slide_header(10, N) + eyebrow("the papers", "var(--indigo-deep)", 40) + H1("Read the papers. Answers too.", "Answers too.", 90, "papers", 16)
          + card("Real question papers", "Kept as they were set, for ICSE, CBSE and ISC.", "book", TILE_P)
          + card("The answers are there too", "Check yourself as you go.", "cap", TILE_P)
          + card("Every one names its school", "You can see which school set it.", "search", TILE_P)
          + card("Free to read, always", "There is no upgrade to bait you into.", "heart", TILE_P), "46px 64px")
slides.append(sk.poster([("lav", top, 1050), ("dark", bottom("papers and answers", 3, sk.art(sk.sun(110, "#FFC700"), "right:70px;top:34px"), arrow=None), None)], W, H))

# 11 where the papers came from
top = pad(sk.slide_header(11, N) + eyebrow("where the papers came from", "var(--indigo-deep)", 40)
          + H1("Papers from the people who sat them.", "who sat them.", 88, "papers", 16)
          + para("Nobody at Shikshaq wrote a single question. Every paper was sent in by a student who had already sat it: a prelim, a half-yearly, whatever never made it online otherwise. So the next batch would not have to hunt for it.", 34, "var(--prose)", 28), "46px 64px")
box = (f'<div style="background:var(--card);border-radius:36px;box-shadow:var(--ring-card);padding:26px 34px"><p style="font-family:Archivo;font-weight:800;font-size:40px;letter-spacing:-.04em;color:var(--ink)">{T("Where we draw the line")}</p>'
       f'<p style="font-size:31px;line-height:1.3;color:var(--prose);margin-top:8px">{T("The questions belong to the schools that set them. Free to read, not to download or repost.")}</p></div>')
bt = pad(box + sk.place(sk.pchip(T("Send us one you have"), -3, "bone", 38), "left:64px;bottom:40px"), "46px 64px")
slides.append(sk.poster([("lav", top, 800), ("indigo", bt, None)], W, H))

# 12 for teachers
top = pad(sk.slide_header(12, N) + eyebrow("if you teach", "var(--orange-deep)", 40) + H1("Free to list. Keep all of it.", "Keep all of it.", 100, "", 16)
          + card("Set your own rate", "Keep all of it. We never take a cut.", "rupee")
          + card("Real enquiries", "Real people messaging you, not sold leads.", "chat")
          + card("Know a good teacher?", "Recommend them and we will reach out to get them listed, free.", "people"), "46px 64px")
slides.append(sk.poster([("peach", top, 1010), ("dark", bottom("list yourself as a teacher", 3, sk.art(sk.character("backpack", 120, 8), "right:70px;top:30px")), None)], W, H))

# 13 close
top = pad(sk.slide_header(13, N) + f'<h1 style="font-weight:400;font-size:120px;line-height:1.0;letter-spacing:-.055em;margin-top:60px">{T("By students.")}<br>{T("For")} {sk.mark(T("students."), "papers")}</h1>'
          + f'<h2 style="font-weight:800;font-size:250px;line-height:.9;letter-spacing:-.065em;margin-top:30px">{T("Free.")}</h2>' + sk.art(sk.sun(230, "#FFC700"), "right:60px;bottom:40px"), "50px 64px")
dk = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:50px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:520px">{T("Find it on our website.")}</p>'
         f'<span class="pill go" data-tap style="position:absolute;right:64px;top:50px;height:92px;padding:0 44px;font-size:38px;font-weight:800">{T("shikshaq.in")}</span>'
         f'<div style="position:absolute;left:64px;bottom:44px">{aq_pill()}</div>', "50px 64px")
slides.append(sk.poster([("bone", top, 860), ("dark", dk, None)], W, H))

errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs
async def main():
    return await sk.render_carousel(slides, "out/shikshaq", "about-long", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
