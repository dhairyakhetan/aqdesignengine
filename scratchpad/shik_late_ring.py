"""Shikshaq feed poster: the coffee ring. Stroke-only ring (CHAR_PALETTE colours) with the headline in its clear centre."""
import os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk
W, H = sk.SIZES["feed"]
a1, a2, b1, b2 = "You have read", "it twice.", "Now try", "it blind."
chip = "Blank page. Pen. One hour."
s1, s2 = "Rereading feels like revision.", "A past paper shows what stuck."
cta = "Start a past paper"
copy = [a1, a2, b1, b2, chip, s1, s2, cta, "Free to read. Always."]
errs, warns = sk.copy_gate(copy); assert not errs, errs; print(warns)

D = 800
ring = (f'<svg width="{D}" height="{D}" viewBox="0 0 {D} {D}" aria-hidden="true" data-art style="overflow:visible">'
        f'<circle cx="400" cy="400" r="372" fill="none" stroke="#D8CFC4" stroke-width="30"/>'
        f'<circle cx="400" cy="400" r="340" fill="none" stroke="#C68B39" stroke-width="8"/>'
        f'<circle cx="400" cy="400" r="396" fill="none" stroke="#C68B39" stroke-width="5" stroke-dasharray="210 36 90 40 300 50"/></svg>')
RL, RT = (1032-D)//2, (880-D)//2+10
def strip(x0, y0, x1, y1):
    return sk.art(f'<div style="position:relative;width:{x1-x0}px;height:{y1-y0}px;overflow:hidden"><div style="position:absolute;left:{RL-x0}px;top:{RT-y0}px">{ring}</div></div>', f"left:{x0}px;top:{y0}px")
# the ring is cut into four strips that stop short of the words, so no art box ever lands on type
strips = strip(0, 0, 1032, 235) + strip(0, 665, 1032, 880) + strip(0, 235, 281, 665) + strip(751, 235, 1032, 665)
top = (f'<div style="position:relative;height:100%">{sk.logo(False, 64) if False else ""}'
       + strips
       + f'<div style="position:absolute;left:0;right:0;top:{(880-D)//2+10}px;height:{D}px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">'
         f'<div style="font-size:76px;line-height:1.02;letter-spacing:-.05em;font-weight:400;white-space:nowrap">{a1}<br>{a2}</div>'
         f'<div style="font-size:100px;line-height:1;letter-spacing:-.05em;font-weight:800;margin-top:26px;white-space:nowrap">{b1}<br>{b2}</div></div>'
       + sk.place(sk.pchip(chip, -6, "dark", 26), "left:32px;top:26px")
       + sk.art(sk.character("kulhad", 210, 8), "right:34px;bottom:30px") + '</div>')
mid = (f'<div style="padding:0 64px;height:100%;display:flex;flex-direction:column;justify-content:center;gap:8px">'
       f'<span style="font-size:42px;font-weight:500;line-height:1.15">{s1}</span>'
       f'<span style="font-size:42px;font-weight:800;line-height:1.15;letter-spacing:-.02em">{s2}</span></div>')
bot = (f'<div style="padding:0 64px;height:100%;display:flex;align-items:center;justify-content:space-between">'
       f'<span class="pill white" data-tap style="height:92px;padding:0 44px;font-size:34px;font-weight:800">{cta} →</span>'
       f'<span style="font-size:26px;color:#fff;text-align:right;line-height:1.3">{sk.FACTS["site"]}<br>Free to read. Always.</span></div>')
html = sk.doc(sk.poster([("bone", top, 880), ("peach", mid, 200), ("indigo", bot, None)], W, H), kind="poster", W=W, H=H, title="late ring")
res = sk.render_sync(html, "out/shikshaq/poster-late-ring.png", W, H, kind="poster")
print("CLEAN" if res.clean else res.hard)
