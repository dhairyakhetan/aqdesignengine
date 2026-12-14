"""Shikshaq feed poster: late night study, coffee, exam season. Papers mode (indigo CTA), dark slab = night.
No numbers in copy (paper-count question does not arise). Kulhad stands in for the cup (site's own character set)."""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk
W, H = sk.SIZES["feed"]
rules = [("Cup one", "The chapter you keep dodging."),
         ("Cup two", "One past paper. Timed. No phone."),
         ("Cup three", "Don't. Mark it and go to bed.")]
l1, l2 = "One more cup.", "Then one past paper."
stick = "Sleep counts as revision"
cta = "Browse past papers"
copy = [l1, l2, stick, "The late night rules", cta, "Free to read. Always.", "Exam season, late shift"] + [x for r in rules for x in r]
errs, warns = sk.copy_gate(copy); assert not errs, errs; print(warns)

top = (f'<div style="padding:56px 64px;position:relative;height:100%">{sk.logo(False, 64)}'
       f'<p class="eyebrow" style="font-size:30px;margin-top:44px">Exam season, late shift</p>'
       f'<h1 style="font-weight:400;font-size:124px;line-height:1;letter-spacing:-.05em;margin-top:30px;white-space:nowrap">'
       f'{l1}<br><b style="font-weight:800;font-size:92px;color:var(--orange)" data-accent-display>{l2}</b></h1>'
       f'<div style="position:absolute;right:64px;top:52px">{sk.character("kulhad", 170)}</div>'
       f'<div style="position:absolute;right:64px;bottom:34px">{sk.pchip(stick, 4, "dark", 32)}</div></div>')

def row(i, t, b):
    return (f'<div style="display:flex;align-items:baseline;gap:34px;padding:20px 0;">'
            f'<span style="font-family:Archivo;font-weight:800;font-size:60px;letter-spacing:-.05em;color:#fff;width:300px;flex:none">{t}</span>'
            f'<span style="font-size:34px;line-height:1.22;color:#fff;font-weight:500">{b}</span></div>')
mid = (f'<div style="padding:44px 64px 0;position:relative;height:100%">'
       f'<p class="eyelab" style="font-size:26px;color:#fff">The late night rules</p>'
       f'<div style="margin-top:4px">{"".join(row(i,*r) for i,r in enumerate(rules))}</div></div>')
bot = (f'<div style="padding:0 64px;height:100%;display:flex;align-items:center;justify-content:space-between">'
       f'<span class="pill white" data-tap style="height:92px;padding:0 44px;font-size:34px;font-weight:800">{cta} →</span>'
       f'<span style="font-size:26px;color:#fff;text-align:right;line-height:1.3">{sk.FACTS["site"]}<br>Free to read. Always.</span></div>')
html = sk.doc(sk.poster([("bone", top, 590), ("dark", mid, None), ("indigo", bot, 168)], W, H), kind="poster", W=W, H=H, title="late night coffee")
res = sk.render_sync(html, "out/shikshaq/poster-late-night-coffee.png", W, H, kind="poster")
print("CLEAN" if res.clean else res.hard)
