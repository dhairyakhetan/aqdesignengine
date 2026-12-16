"""CAROUSEL (2 posts, 1080x1350): "So, what IS Shikshaq?" condensed from the 7-slide version.
Post 1: the three wrong guesses as a bento stack (fill separates, gap 0). Post 2: the real answer, two years, free + AquaTerra.
Same decisions as shik_carousel_what_is_shikshaq.py: no paper digits ("hundreds"), owner-stated figures in words, AquaTerra as a type
credit only, indigo page ground, no indigo panel (so frame and panel never merge).
Run:  PYTHONIOENCODING=utf-8 python scratchpad/shik_carousel_what_is_shikshaq_2up.py
"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk
W, H = sk.SIZES["feed"]; N = 2
GROUND = '<div style="position:absolute;inset:0;background:var(--indigo)"></div>'
G = [("A tuition teacher?", "Nope.", "We cannot take your Maths class. We have tried to explain this politely.", "peach", "var(--orange-deep)"),
     ("An AI tuition teacher?", "Also no.", "No robot is marking your homework. Just students who also have exams.", "lav", "var(--indigo-deep)"),
     ("An event?", "Please, no.", "No stage, no chief guest, no after party. We checked.", "mint", "var(--prose)")]
T2 = dict(eb="okay, the real answer", h=["Students find their", "teachers.", "Students share their", "papers."],
          sub="Hundreds of past papers are live, with many more waiting in the queue.",
          y1="Two years of building.", y2="Two years this January. Over a hundred students have helped shape it, and we keep shaping it every single day.",
          chip="still not done", free="Free. Built by students, for students.", ca="In collaboration with", cb="AquaTerra", url="shikshaq.in")
strings = ["So, what", "is Shikshaq?", "Things people have guessed", "spoiler: none of them"]
for g in G: strings += list(g[:3])
for v in T2.values(): strings += list(v) if isinstance(v, list) else [v]

pad = lambda inner, p="40px 56px": f'<div style="position:relative;height:100%;box-sizing:border-box;padding:{p}">{inner}</div>'
top1 = pad(sk.slide_header(1, N)
           + '<h1 style="font-weight:400;font-size:104px;line-height:1;letter-spacing:-.055em;margin-top:30px">So, what<br>' + sk.mark("is Shikshaq?", "papers") + '</h1>'
           + sk.place(sk.pchip("spoiler: none of them", 5, "dark", 34), "right:56px;top:150px"), "50px 56px")
panels = [("bone", top1, 420)]
for q, a, sub, fill, col in G:
    panels.append((fill, pad(f'<p style="font-weight:400;font-size:54px;letter-spacing:-.045em;line-height:1">{q}</p>'
        f'<div style="display:flex;align-items:flex-end;justify-content:space-between;margin-top:14px">'
        f'<span style="font-family:Archivo;font-weight:800;font-size:112px;letter-spacing:-.06em;line-height:.95;white-space:nowrap;flex:none">{a}</span>'
        f'<span style="font-size:25px;line-height:1.35;font-weight:500;max-width:320px;padding-bottom:10px">{sub}</span></div>', "36px 56px"), None))
s1 = GROUND + sk.poster(panels, W, H) 
t = T2
top2 = pad(sk.slide_header(2, N)
           + f'<p style="font-family:Geist;font-weight:600;font-size:30px;color:var(--indigo-deep);margin-top:36px">{t["eb"]}</p>'
           + f'<h1 style="font-weight:400;font-size:80px;line-height:1.03;letter-spacing:-.05em;margin-top:16px">{t["h"][0]} {sk.mark(t["h"][1], "")}<br>{t["h"][2]} {sk.mark(t["h"][3], "papers")}</h1>'
           + f'<p style="font-size:30px;line-height:1.4;color:var(--prose);margin-top:26px;max-width:760px">{t["sub"]}</p>', "50px 56px")
mid2 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:64px;letter-spacing:-.05em;line-height:1">{t["y1"]}</p>'
           f'<p style="font-size:30px;line-height:1.4;font-weight:500;margin-top:16px;max-width:700px">{t["y2"]}</p>'
           + sk.place(sk.pchip(t["chip"], 6, "dark", 34), "right:56px;top:46px"), "44px 56px")
bot2 = pad(f'<p style="font-family:Archivo;font-weight:800;font-size:56px;letter-spacing:-.045em;line-height:1.05;color:#fff;max-width:620px">{t["free"]}</p>'
           f'<p style="font-size:26px;color:var(--page);margin-top:26px">{t["ca"]}</p>'
           f'<p style="font-family:Archivo;font-weight:800;font-size:60px;letter-spacing:-.05em;color:#fff;line-height:1.05">{t["cb"]}</p>'
           f'<span class="pill go" data-tap style="position:absolute;right:56px;bottom:44px;height:84px;padding:0 42px;font-size:34px;font-weight:800">{t["url"]}</span>', "40px 56px")
s2 = GROUND + sk.poster([("bone", top2, 692), ("orange", mid2, 290), ("dark", bot2, None)], W, H)

async def main():
    return await sk.render_carousel([s1, s2], "out/shikshaq", "what-is-shikshaq-2up", W, H, copy=strings)
if __name__ == "__main__":
    res = asyncio.run(main()); print("CLEAN" if all(r.clean for r in res) else "NOT CLEAN: " + "; ".join(m for r in res for m in r.hard))
