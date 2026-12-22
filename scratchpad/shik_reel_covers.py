"""Six Shikshaq REEL COVERS (1080x1920) for relatable student memes, built from engine/shikshaq.py.

Instagram's profile grid shows only the centre 3:4 of a cover (y 240..1680), so every word, the logo and the
art sit inside y 300..1620. No figures in the copy.
Run:  PYTHONIOENCODING=utf-8 python scratchpad/shik_reel_covers.py
"""
import asyncio, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.getcwd(), "engine"))
import shikshaq as sk

W, H = sk.SIZES["story"]
# name: (ground, dark?, tag, setup lines, punch lines, art)
COVERS = [
    ("1-night-before", "var(--orange)", False, "Exam season", ["Me, meeting", "my textbook"], ["one night", "before."],
     [("book", 430, -7, 325, 1010), ("clock", 210, 9, 110, 1130), ("kulhad", 200, -6, 780, 1170)]),
    ("2-any-doubts", "#4351FF", True, "Tuition diaries", ["Sir: any", "doubts?"], ["Me, full of", "them: no sir."],
     [("warning", 330, -8, 190, 1070), ("notebook", 330, 8, 560, 1090)]),
    ("3-how-was-paper", "var(--page)", False, "After the exam", ["Mum: how was", "the paper?"], ["Me: it was", "a paper."],
     [("pencil", 420, -10, 180, 1000), ("ruler", 300, 14, 610, 1110)]),
    ("4-five-minutes", "var(--mint)", False, "Study plan", ["Studying for", "five minutes."], ["Break for", "the evening."],
     [("clock", 430, -6, 325, 1020)]),
    ("5-didnt-study", "#FCECDE", False, "Every class has one", ["“I did not", "study at all.”"], ["Sure.", "Sure you didn’t."],
     [("trophy", 380, 8, 210, 1050), ("star", 270, -10, 620, 1130)]),
    ("6-at-home", "var(--indigo-tint)", False, "True story", ["It made sense", "in tuition."], ["Then I got", "home."],
     [("bulb", 370, -9, 180, 1030), ("backpack", 340, 7, 570, 1080)]),
]


def block(lines, weight, top, size, color):
    return (f'<div style="position:absolute;left:90px;top:{top}px;font-family:Archivo;font-weight:{weight};font-size:{size}px;'
            f'line-height:1.04;letter-spacing:-.05em;color:{color};white-space:nowrap">{"<br>".join(lines)}</div>')


def cover(name, ground, dark, tag, setup, punch, art):
    ink = "#FFFFFF" if dark else "var(--ink)"
    body = (f'<div style="position:absolute;inset:0;background:{ground};color:{ink}">'
            f'<div style="position:absolute;left:90px;top:330px">{sk.pchip(tag, -3, "bone", 36)}</div>'
            + block(setup, 400, 450, 112, ink) + block(punch, 800, 710, 126, ink)
            + "".join(sk.art(sk.character(n, s, r), f"left:{x}px;top:{y}px") for n, s, r, x, y in art)
            + f'<div style="position:absolute;left:90px;top:1505px">{sk.logo(dark, 100)}</div>'
            + f'<div style="position:absolute;right:90px;top:1520px">{sk.sticker("watch", 5, style="position:static;height:72px;font-size:32px;padding:0 34px")}</div></div>')
    return sk.doc(body, kind="poster", W=W, H=H, title=name)


async def main():
    errs, _ = sk.copy_gate([s for c in COVERS for s in (c[3], *c[4], *c[5])])
    assert not errs, errs
    out = []
    async with sk.session() as s:
        for c in COVERS:
            out.append(await s.render(cover(*c), f"out/shikshaq/reels/{c[0]}.png", W, H, kind="poster", name=c[0]))
    return out

if __name__ == "__main__":
    res = asyncio.run(main())
    print("CLEAN" if all(r.clean for r in res) else [r.hard for r in res])
