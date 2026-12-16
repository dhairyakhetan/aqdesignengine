"""CAROUSEL (4 posts, 1080x1350): "Is Shikshaq a tuition teacher? Nooooooope." as ONE continuous 4320x1350 panorama sliced into 4.

Reference (owner, 2026-12-16): a yellow carousel whose torn notebook page, paperclip and stretched "keeeeeps" run across the swipe, with
hand-drawn arrows and a smile arc. MECHANISM kept: one strip, one stretched word that leaves the paper and keeps going over the seams,
drawn arrows, a smile at the end, a second sheet that arrives on the last slide. Rebuilt from Shikshaq's own pieces (shik_remakes.py style).
Adaptations recorded (CLAUDE.md section 2 ladder, Shikshaq version):
  * ground is the site's own burst yellow (#FFC700, sk.CHAR_PALETTE), the sheet is the card tone #FCFAF7, ink #1F1F1F, rules are the
    indigo tint family; the reference's photographic paper and crumple texture are not reproduced (solid, no wash)
  * the heavy condensed face is Archivo 800 at font-stretch 62% (the site's own display face), not a second font
  * the stretched word is an SVG textPath so it can follow a curve; the gate skips svg text, so the LOOKING gate carries it
  * the whole strip is declared data-bleed + data-crop (the cut at each slide edge IS the mechanism)
  * paper count: owner chose words, so "hundreds", no digit. AquaTerra is a type credit only (no AQ palette or doodles)
Run:  PYTHONIOENCODING=utf-8 python scratchpad/shik_carousel_noooope_pano.py
"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk

W, H = sk.SIZES["feed"]; N = 4; PW = W * N
YEL, INK, SHEET, RULE = "#FFC700", "#1F1F1F", "#FCFAF7", "#9CA6E6"
COND = "font-family:Archivo;font-stretch:62%;font-weight:800;letter-spacing:-.01em;color:#1F1F1F;white-space:nowrap;"

COPY = dict(l=["People keep asking", "if Shikshaq is a", "tuition teacher?", "an AI tutor?", "an event?"], wave="Nooooope.",
            chip1="this one just keeps going", chip2="okay, okay, the real answer",
            h3=["So what is it? A place where students find their", "teachers and share past papers."],
            s3="Hundreds of papers are live, with many more waiting in the queue.",
            f1="Free.", f2=["Built by students,", "for students."],
            f3="Two years this January. Over a hundred students have helped shape it, and we keep shaping it every day.",
            ca="In collaboration with", cb="AquaTerra", url="shikshaq.in")
strings = [x for v in COPY.values() for x in (v if isinstance(v, list) else [v])]


def T(x, base, size, text, extra=""):
    """condensed display line placed by BASELINE (top = base - 0.82*size)"""
    return f'<div style="position:absolute;left:{x}px;top:{base - 0.82*size:.0f}px;font-size:{size}px;line-height:1;{COND}{extra}">{text}</div>'


def rules(x0, y0, w, h, step=105, first=400):
    ls = "".join(f'<line x1="0" x2="{w}" y1="{y-y0}" y2="{y-y0}"/>' for y in range(first, y0 + h - 20, step))
    return (f'<svg width="{w}" height="{h}" style="position:absolute;left:{x0}px;top:{y0}px" stroke="{RULE}" stroke-width="2.5">{ls}</svg>')


def clip(x, y):
    return (f'<svg data-art width="90" height="200" viewBox="0 0 90 200" fill="none" stroke="#6F675F" stroke-width="6" stroke-linecap="round" '
            f'style="position:absolute;left:{x}px;top:{y}px"><path d="M30 150 V28 a20 20 0 0 1 40 0 V160 a34 34 0 0 1 -68 0 V60"/></svg>')


def arrow(d, head, w=8):
    return (f'<svg data-art width="{PW}" height="{H}" viewBox="0 0 {PW} {H}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" style="position:absolute;left:0;top:0;pointer-events:none"><path d="{d}"/><path d="{head}"/></svg>')


# ---- sheet 1: torn left edge, holes, clip, ruled, rotated -2deg about its left-middle --------------------------
tear = "polygon(6% 3%, 0 8%, 4% 14%, 0 20%, 3% 27%, 0 33%, 4% 40%, 1% 47%, 5% 54%, 0 61%, 3% 68%, 0 75%, 4% 82%, 0 90%, 3% 97%, 100% 100%, 100% 0)"
sx, sy, sw, sh = 70, 230, 1430, 1030
holes = "".join(f'<div style="position:absolute;left:{sx+52}px;top:{sy+118+i*118}px;width:52px;height:64px;border-radius:12px;background:{YEL}"></div>' for i in range(7))
sheet1 = (f'<div style="position:absolute;left:{sx}px;top:{sy}px;width:{sw}px;height:{sh}px;transform:rotate(-2deg);transform-origin:0 50%;filter:drop-shadow(0 2px 2px rgba(31,31,31,.22))">'
          f'<div style="position:absolute;inset:0;background:{SHEET};clip-path:{tear}"></div>'
          f'<div data-deco>{rules(0, 0, sw, sh, first=184)}</div></div>')
sheet1_txt = (f'<div style="position:absolute;left:0;top:0;width:{PW}px;height:{H}px;transform:rotate(-2deg);transform-origin:{sx}px {sy + sh//2}px">'
              + holes.replace(f"left:{sx+52}px", f"left:{sx+52}px")
              + clip(sx + 190, sy - 52)
              + "".join(T(sx + 280, 400 + 105 * i, 102, t) for i, t in enumerate(COPY["l"])) + '</div>')
# the rules of sheet 1 start at y=sy+170=400 (rules() is relative to the sheet) so baselines (400+105k) sit on them.

# ---- sheet 2 (slide 4): straight left edge, bleeds off the right, rotated +1.2deg ------------------------------
s2x, s2y, s2w, s2h = 3070, 200, 1300, 1080
sheet2 = (f'<div style="position:absolute;left:{s2x}px;top:{s2y}px;width:{s2w}px;height:{s2h}px;transform:rotate(1.2deg);transform-origin:0 50%;filter:drop-shadow(0 2px 2px rgba(31,31,31,.22))">'
          f'<div style="position:absolute;inset:0;background:{SHEET}"></div><div data-deco>{rules(0, 0, s2w, s2h, first=212)}</div></div>')
c = COPY
tx = 3310
sheet2_txt = (f'<div style="position:absolute;left:0;top:0;width:{PW}px;height:{H}px;transform:rotate(1.2deg);transform-origin:{s2x}px {s2y + s2h//2}px">'
              + clip(s2x + 150, s2y - 95)
              + T(tx, 505, 168, c["f1"]) + T(tx, 618, 108, c["f2"][0]) + T(tx, 723, 108, c["f2"][1])
              + f'<p style="position:absolute;left:{tx}px;top:800px;width:800px;margin:0;padding:6px 10px;margin-left:-10px;background:{SHEET};font-family:Geist;font-weight:500;font-size:33px;line-height:1.45;color:#4A443E">{c["f3"]}</p>'
              + f'<p style="position:absolute;left:{tx}px;top:968px;margin:0;padding:4px 10px;margin-left:-10px;background:{SHEET};font-family:Geist;font-weight:500;font-size:29px;color:#4A443E">{c["ca"]}</p>'
              + T(tx, 1135, 124, c["cb"])
              + f'<span class="pill go" data-tap style="position:absolute;left:{tx+640}px;top:1030px;height:92px;padding:0 44px;font-size:36px;font-weight:800">{c["url"]}</span></div>')

# ---- the stretched word: one curve that leaves sheet 1 and runs across the seams ------------------------------
path = "M352 1021 C 900 1000 1200 940 1620 925 S 2100 1050 2500 1000 S 2800 940 2990 985"
wave = (f'<svg data-deco width="{PW}" height="{H}" viewBox="0 0 {PW} {H}" style="position:absolute;left:0;top:0">'
        f'<defs><path id="w" d="{path}"/></defs>'
        f'<text font-family="Archivo" font-weight="800" font-stretch="62%" font-size="196" fill="{INK}" lengthAdjust="spacing" textLength="2660">'
        f'<textPath href="#w">N{"o"*33}pe.</textPath></text></svg>')

art = (arrow("M1360 1235 C 1440 1235 1560 1190 1590 1080", "M1556 1100 L1590 1070 L1618 1108")          # arrow up to the stretched o's
       + arrow("M2730 1105 Q 2860 1235 2985 1095", "M0 0", w=9))                # the smile after "pe."
chips = (sk.place(sk.pchip(c["chip1"], -4, "dark", 38), "left:1130px;top:1205px")
         + sk.place(sk.pchip(c["chip2"], 4, "dark", 36), "left:2560px;top:1190px"))
head3 = (f'<h2 style="position:absolute;left:2250px;top:150px;width:760px;margin:0;font-family:Archivo;font-weight:800;font-stretch:75%;font-size:94px;'
         f'line-height:.98;letter-spacing:-.02em;color:{INK}">{c["h3"][0]} {c["h3"][1]}</h2>'
         f'<p style="position:absolute;left:2250px;top:610px;width:690px;margin:0;font-family:Geist;font-weight:500;font-size:34px;line-height:1.4;color:#1F1F1F">{c["s3"]}</p>')

PANO = sheet1 + sheet1_txt + sheet2 + sheet2_txt + wave + art + chips + head3


def slide(k):
    ui = (f'<div style="position:absolute;left:64px;right:64px;top:56px;display:flex;justify-content:space-between;align-items:center;z-index:50">'
          f'{sk.logo(False, 56)}{sk.index_tag(k + 1, N, INK)}</div>')
    return (f'<div data-bleed data-crop style="position:absolute;inset:0;overflow:hidden;background:{YEL}">'
            f'<div style="position:absolute;left:{-k * W}px;top:0;width:{PW}px;height:{H}px">{PANO}</div></div>' + ui)


async def main():
    return await sk.render_carousel([slide(k) for k in range(N)], "out/shikshaq", "noooope", W, H, copy=strings)

if __name__ == "__main__":
    res = asyncio.run(main()); print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
