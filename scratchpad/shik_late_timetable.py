"""Shikshaq feed poster: THE NIGHT TIMETABLE. Rows of the night; fills deepen (peach, lavender, dark) and flip to indigo
at the paper hour. One sticker, one character (kulhad). Papers mode. No digits in copy."""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk
W, H = sk.SIZES["feed"]
l1, l2 = "Chai at one a.m.", "Paper at one oh five."
stick = "Sleep counts as revision"
cta = "Open the paper library"
slots = [("Eleven pm", "Kolkata runs on chai."), ("Midnight", "Pick the chai you like."), ("One a.m.", "Last cup. Clear the desk.")]
copy = [l1, l2, stick, cta, "Exam season, late shift", "One oh five", "The paper picks itself.", "Free to read. Always."] + [x for s in slots for x in s]
errs, warns = sk.copy_gate(copy); assert not errs, errs; print(warns)

top = (f'<div style="padding:56px 64px;position:relative;height:100%">{sk.logo(False, 64)}'
       f'<p class="eyebrow" style="font-size:30px;margin-top:40px">Exam season, late shift</p>'
       f'<h1 style="font-weight:400;font-size:108px;line-height:1.02;letter-spacing:-.05em;margin-top:26px;white-space:nowrap">'
       f'{l1}<br><b style="font-weight:800;font-size:84px;color:var(--orange)" data-accent-display>{l2}</b></h1>'
       f'<div style="position:absolute;right:64px;top:50px">{sk.pchip(stick, 4, "dark", 28)}</div></div>')

def slot(t, b, color, kul=False):
    k = f'<div style="position:absolute;right:64px;top:50%;margin-top:-62px">{sk.character("kulhad", 124)}</div>' if kul else ""
    return (f'<div style="padding:0 64px;height:100%;display:flex;align-items:center;gap:36px;position:relative">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.05em;color:{color};width:310px;flex:none;white-space:nowrap">{t}</span>'
            f'<span style="font-size:38px;line-height:1.2;font-weight:500;color:{color};max-width:560px">{b}</span>{k}</div>')
p1 = slot(*slots[0], "var(--ink)", kul=True)
p2 = slot(*slots[1], "var(--ink)")
p3 = slot(*slots[2], "#fff")
bot = (f'<div style="padding:0 64px;height:100%;display:flex;flex-direction:column;justify-content:center;gap:26px">'
       f'<div style="display:flex;align-items:baseline;gap:36px"><span style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.05em;color:#fff;width:310px;flex:none;white-space:nowrap">One oh five</span>'
       f'<span style="font-family:Archivo;font-weight:800;font-size:44px;line-height:1.1;letter-spacing:-.04em;color:#fff">The paper picks itself.</span></div>'
       f'<div style="display:flex;align-items:center;justify-content:space-between">'
       f'<span class="pill white" data-tap style="height:92px;padding:0 44px;font-size:34px;font-weight:800">{cta} →</span>'
       f'<span style="font-size:26px;color:#fff;text-align:right;line-height:1.3">{sk.FACTS["site"]}<br>Free to read. Always.</span></div></div>')
html = sk.doc(sk.poster([("bone", top, 520), ("peach", p1, 170), ("lav", p2, 170), ("dark", p3, 170), ("indigo", bot, None)], W, H),
              kind="poster", W=W, H=H, title="late night timetable")
res = sk.render_sync(html, "out/shikshaq/poster-late-timetable.png", W, H, kind="poster")
print("CLEAN" if res.clean else res.hard)
