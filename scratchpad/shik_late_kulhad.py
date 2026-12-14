"""Shikshaq feed poster: Kulhad Says. The cup speaks in a bubble, the student answers in the indigo bubble.
Panels: bone (headline) | peach (kulhad + bubble) | lav (student bubble) | dark (CTA)."""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk
W, H = sk.SIZES["feed"]
l1, l2a, l2b = "Third cup.", "Still not", "chapter four."
cup = "The caffeine is real. The syllabus is too."
stu = "Fine. One timed paper first."
stick = "Sleep counts as revision"
cta = "Browse past papers"
copy = [l1, l2a + " " + l2b, cup, stu, stick, cta, "Free to read. Always.", "Late night, exam season", "Kulhad says"]
errs, warns = sk.copy_gate(copy); assert not errs, errs; print(warns)

top = (f'<div style="padding:44px 64px;position:relative;height:100%">{sk.logo(False, 64)}'
       f'<p class="eyebrow" style="font-size:30px;margin-top:28px">Late night, exam season</p>'
       f'<h1 style="font-weight:400;font-size:124px;line-height:1;letter-spacing:-.05em;margin-top:16px;white-space:nowrap">'
       f'{l1}<br><b style="font-weight:800;font-size:104px;color:var(--orange);line-height:1.02" data-accent-display>{l2a}<br>{l2b}</b></h1></div>')
tail_l = ('<svg width="60" height="50" viewBox="0 0 60 50" style="position:absolute;left:-26px;bottom:40px" aria-hidden="true" data-art>'
          '<path d="M60 0 V50 C40 44 14 30 0 28 C24 22 46 12 60 0 Z" fill="#fff"/></svg>')
bub1 = (f'<div style="position:absolute;left:300px;top:40px;width:716px;border-radius:64px 64px 64px 18px;background:#fff;'
        f'box-shadow:var(--ring-card);padding:44px 52px;">'
        f'<div style="font-weight:500;font-size:56px;line-height:1.12;letter-spacing:-.03em;color:var(--ink)">{cup.replace(". The", ".<br>The")}</div></div>')
mid = (f'<div style="position:relative;height:100%">'
       + sk.place(sk.character("kulhad", 210), "left:64px;top:70px")
       + bub1
       + sk.place(sk.pchip(stick, -5, "dark", 30), "left:330px;top:270px") + '</div>')
bub2 = (f'<div style="position:absolute;right:64px;top:22px;width:640px;border-radius:64px 64px 18px 64px;background:var(--indigo);'
        f'padding:30px 52px"><div style="font-weight:500;font-size:56px;line-height:1.12;letter-spacing:-.03em;color:#fff">{stu}</div></div>')
low = f'<div style="position:relative;height:100%">{bub2}</div>'
bot = (f'<div style="padding:0 64px;height:100%;display:flex;align-items:center;justify-content:space-between">'
       f'<span class="pill white" data-tap style="height:92px;padding:0 44px;font-size:34px;font-weight:800">{cta} →</span>'
       f'<span style="font-size:26px;color:#fff;text-align:right;line-height:1.3">{sk.FACTS["site"]}<br>Free to read. Always.</span></div>')
html = sk.doc(sk.poster([("bone", top, 580), ("peach", mid, 370), ("lav", low, 240), ("dark", bot, None)], W, H),
              kind="poster", W=W, H=H, title="late kulhad")
res = sk.render_sync(html, "out/shikshaq/poster-late-kulhad.png", W, H, kind="poster")
print("CLEAN" if res.clean else res.hard)
