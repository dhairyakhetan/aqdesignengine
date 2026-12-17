"""CAROUSEL v4 (6 slides, 1080x1350): the detailed 'what is Shikshaq' post, owner brief 2026-12-17.
1 event hook + brief | 2 the three NOs | 3 what we offer + numbers | 4 teacher-finding features | 5 past-paper features | 6 free, by students, teachers apply, website, credit.
Colour discipline: teachers = orange mode (peach), papers = indigo mode (lav), ONE saturated orange per slide, NO chips are ink.
Numbers: teachers = sk.FACTS['teachers'] (asOf 2026-11-27: re-read live before posting). Papers: the owner says "almost a thousand live, thousands more in the
queue", stated 2026-12-17 and confirmed to the gate with sk.confirm_scale; the public site counted 655/661 live (CLAUDE.md D5): CHECK before posting.
Features are the ones brain/SHIKSHAQ.md section 6 records from the live screens (search + filters, profiles with reviews, WhatsApp, past-paper reader,
two free questions, subject/school pages, teacher apply). Credit: 'A student led startup by NGO' + real AQ wordmark, unmodified.
Run: PYTHONIOENCODING=utf-8 python scratchpad/shik_about_detail.py"""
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
sk.confirm_scale("thousands", "papers", "owner, 2026-12-17")
W, H = sk.SIZES["feed"]; N = 6; T = sk.FACTS["teachers"]
CREDIT = "A student led startup by NGO"
MIS = ["It's a club.", "It's for underprivileged children.", "It's an event."]
TEACH = [("search", "Search", "By subject, board and class."),
         ("cap", "Filter", "ICSE, CBSE, IGCSE, IB or State."),
         ("people", "Real profiles", "Each one verified, with reviews."),
         ("chat", "Message them", "Straight on WhatsApp."),
         ("rupee", "Zero commission", "We never take a cut.")]
PAPER = [("book", "Past papers", "ICSE, CBSE and ISC."),
         ("search", "Read by question", "Question cards that work on a phone."),
         ("shield", "Two free questions", "Read them with no account."),
         ("cap", "Maths first", "More subjects are coming."),
         ("heart", "Shared by students", "From their own schools.")]
strings = ["Please stop asking if Shikshaq is an", "event.", "Shikshaq is a free place where students find verified teachers and read past papers.", "so, what is it",
           "Let's clear this", "up.", "NO", "what it actually is", "It's for every student who wants it.",
           "So, what do we offer?", "teachers", f"{T}", "verified teachers in Kolkata", "ICSE, CBSE, IGCSE, IB and State boards", "past papers",
           "Almost a thousand", "papers live now.", "Thousands more papers in the queue.", "Find your teacher.", "Read the papers.", "Verified teachers only", "Maths first, more soon",
           "Teaching? Apply for a profile on the site.", "By students.", "For students.", "Free.", "shikshaq.in", "Find it on our website.", CREDIT] + MIS
for _, a, b in TEACH + PAPER: strings += [a, b]
errs, warns = sk.copy_gate(strings); print(errs); assert not errs, errs

def pad(inner, p="56px 64px"): return f'<div style="position:relative;height:100%;padding:{p}">{inner}</div>'
def aq_pill():
    return (f'<div style="display:inline-flex;flex-direction:column;gap:8px;align-items:flex-start;background:var(--card);border-radius:28px;padding:20px 28px;box-shadow:var(--ring-card)">'
            f'<span style="font-size:24px;color:var(--prose);font-weight:600">{CREDIT}</span><img src="{core.LOGO}" alt="AquaTerra" style="height:46px;display:block"></div>')
def no_row(t):
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:22px;background:var(--card);border-radius:40px;box-shadow:var(--ring-card);padding:26px 38px">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:46px;letter-spacing:-.04em;line-height:1.05;max-width:640px;text-decoration:line-through;text-decoration-thickness:5px;text-decoration-color:var(--indigo)">{t}</span>'
            f'<span style="font-family:Archivo;font-weight:800;font-size:64px;letter-spacing:-.05em;background:var(--panel);color:var(--page);border-radius:26px;padding:6px 30px;transform:rotate(-4deg)">NO</span></div>')
def feat(icon, title, line, tile):
    return (f'<div style="display:flex;align-items:center;gap:26px;margin-top:16px;background:var(--card);border-radius:38px;box-shadow:var(--ring-card);padding:18px 32px 18px 22px">'
            f'<span style="flex:none;width:84px;height:84px;border-radius:50%;background:{tile[0]};display:grid;place-items:center">{sk.icon(icon, 44, tile[1], 2.6)}</span>'
            f'<span><span style="display:block;font-family:Archivo;font-weight:800;font-size:44px;letter-spacing:-.04em;line-height:1.05">{title}</span>'
            f'<span style="display:block;font-size:30px;line-height:1.2;color:var(--prose);margin-top:4px">{line}</span></span></div>')
TILE_T = ("var(--panel)", "#F9F5F1"); TILE_P = ("var(--indigo)", "#FFFFFF")

# 1
top1 = pad(sk.slide_header(1, N)
           + f'<h1 style="font-weight:400;font-size:128px;line-height:1.0;letter-spacing:-.055em;margin-top:120px">Please stop asking if Shikshaq is an {sk.mark("event.", "papers")}</h1>'
           + sk.art(sk.character("pencil", 130, -14), "left:70px;bottom:30px") + sk.art(sk.sun(120, "#FFC700"), "left:330px;bottom:26px")
           + sk.art(sk.character("kulhad", 120, 10), "left:560px;bottom:30px") + sk.art(sk.lobe(110, "#5B7BD9"), "right:90px;bottom:26px"))
bot1 = pad(f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:#fff">{strings[3]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:54px;letter-spacing:-.04em;line-height:1.08;color:#fff;margin-top:16px;max-width:900px">{strings[2]}</p>'
           + sk.art(sk.swipe_arrow("#fff"), "left:64px;bottom:50px") + sk.art(sk.mascot("orange", cls="", size=260), "right:-30px;bottom:-60px"), "60px 64px")
s1 = sk.poster([("bone", top1, 800), ("indigo", bot1, None)], W, H)

# 2
top2 = pad(sk.slide_header(2, N)
           + f'<h1 style="font-weight:400;font-size:100px;line-height:1.0;letter-spacing:-.05em;margin-top:40px">Let&rsquo;s clear <br>this {sk.mark("up.", "papers")}</h1>'
           + sk.art(sk.sun(170, "#FFC700"), "right:100px;top:130px")
           + '<div style="margin-top:20px">' + "".join(no_row(t.replace("'", "&rsquo;")) for t in MIS) + '</div>', "50px 64px")
bot2 = pad(f'<p style="font-family:Geist;font-weight:600;font-size:28px;color:var(--ink)">{strings[7]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:var(--ink);margin-top:12px;max-width:640px">It&rsquo;s for every student who wants it.</p>'
           + sk.art(sk.blob("good", 190), "right:60px;top:50px") + sk.art(sk.swipe_arrow("#1F1F1F"), "right:64px;bottom:30px"), "50px 64px")
s2 = sk.poster([("lav", top2, 1000), ("orange", bot2, None)], W, H)

# 3  what we offer
top3 = pad(sk.slide_header(3, N)
           + f'<h1 style="font-weight:400;font-size:104px;line-height:1.0;letter-spacing:-.055em;margin-top:50px">So, what do we {sk.mark("offer?", "papers")}</h1>', "46px 64px")
peach3 = pad(f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:var(--orange-deep)">teachers</p>'
             f'<div style="display:flex;align-items:flex-end;gap:30px;margin-top:22px"><span style="font-family:Archivo;font-weight:800;font-size:176px;letter-spacing:-.07em;line-height:.85">{T}</span>'
             f'<span style="font-size:36px;line-height:1.15;font-weight:600;padding-bottom:10px">verified teachers<br>in Kolkata</span></div>'
             f'<p style="font-size:30px;color:var(--prose);margin-top:18px">{strings[13]}</p>', "40px 64px")
lav3 = pad(f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:var(--indigo-deep)">past papers</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:98px;letter-spacing:-.06em;line-height:.92;margin-top:14px">Almost a thousand</p>'
           f'<p style="font-family:Archivo;font-weight:400;font-size:62px;letter-spacing:-.05em;line-height:1.05;margin-top:6px">papers live now. <b style="font-weight:800">Thousands</b> more papers in the queue.</p>', "40px 64px")
s3 = sk.poster([("bone", top3, 400), ("peach", peach3, 430), ("lav", lav3, None)], W, H)

# 4  teacher features
def feat_slide(i, eyebrow_color, title, rows, tile, fill, chipt, tilt, art_name, art_pos, mode_fill_bottom="dark"):
    top = pad(sk.slide_header(i, N)
              + f'<h1 style="font-weight:400;font-size:100px;line-height:1.0;letter-spacing:-.055em;margin-top:34px">{title}</h1>'
              + "".join(feat(a, b, c, tile) for a, b, c in rows), "46px 64px")
    bot = pad(sk.place(sk.pchip(chipt, tilt, "bone", 38), "left:64px;top:44px") + sk.art(sk.swipe_arrow("#F9F5F1"), "left:64px;bottom:34px") + art_name, "0")
    return sk.poster([(fill, top, 1078), ("dark", bot, None)], W, H)
s4 = feat_slide(4, "", f'Find your {sk.mark("teacher.", "")}', TEACH, TILE_T, "peach", strings[20], -3, sk.art(sk.blob("good", 120), "right:70px;top:36px"), None)
s5 = feat_slide(5, "", f'Read the {sk.mark("papers.", "papers")}', PAPER, TILE_P, "lav", strings[21], 3, sk.art(sk.sun(120, "#FFC700"), "right:70px;top:36px"), None)

# 6  close
top6 = pad(sk.slide_header(6, N)
           + f'<h1 style="font-weight:400;font-size:120px;line-height:1.0;letter-spacing:-.055em;margin-top:60px">By students.<br>For {sk.mark("students.", "papers")}</h1>'
           + f'<h2 style="font-weight:800;font-size:250px;line-height:.9;letter-spacing:-.065em;margin-top:30px">Free.</h2>'
           + sk.art(sk.sun(230, "#FFC700"), "right:60px;bottom:40px"), "50px 64px")
peach6 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:44px;letter-spacing:-.04em;line-height:1.08;max-width:760px">{strings[22]}</p>'
             + sk.art(sk.character("backpack", 110, 8), "right:64px;top:34px"), "40px 64px")
dark6 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:50px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:520px">Find it on our website.</p>'
            f'<span class="pill go" data-tap style="position:absolute;right:64px;top:50px;height:92px;padding:0 44px;font-size:38px;font-weight:800">shikshaq.in</span>'
            f'<div style="position:absolute;left:64px;bottom:44px">{aq_pill()}</div>', "50px 64px")
s6 = sk.poster([("bone", top6, 700), ("peach", peach6, 200), ("dark", dark6, None)], W, H)

async def main():
    return await sk.render_carousel([s1, s2, s3, s4, s5, s6], "out/shikshaq", "about-detail", W, H, copy=strings)
res = asyncio.run(main())
print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
