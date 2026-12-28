"""Generate WARBRICK Recruit Mode printables:
- recruit_army_cards.pdf   (Red/Blue starter squad cards + Big Brick card, cut-out)
- recruit_valor_studs.pdf  (Valor Stud tokens + Victory Stud tracker strip)
Style matches the existing warbrick printables pack.
"""
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

BROWN = (0.35, 0.2, 0.08)


def squad_card(c, x, y, color_name, rgb):
    w, h = 240, 170
    c.setLineWidth(1.5)
    c.rect(x, y, w, h)
    # header band in team colour
    c.setFillColorRGB(*rgb)
    c.rect(x, y + h - 30, w, 30, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.setFont("Helvetica-Bold", 12)
    c.drawString(x + 10, y + h - 21, f"{color_name.upper()} BRICKS — STARTER SQUAD")
    # stats row
    cy = y + h - 62
    c.setFillColorRGB(0.25, 0.25, 0.25); c.setFont("Helvetica-Bold", 8)
    for i, lb in enumerate(["MOV", "SAVE", "ATTACKS ON"]):
        c.drawString(x + 10 + i * 76, cy, lb)
    c.setLineWidth(0.7); c.setFont("Helvetica", 9)
    vals = ["6", "4+", "4+ · 5+ if SHAKEN"]
    for i in range(3):
        c.rect(x + 8 + i * 76, cy - 24, 70, 18)
        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica", 9 if len(vals[i]) <= 6 else 7.5)
        c.drawString(x + 13 + i * 76, cy - 20, vals[i])
    # minifig track: three bricks to tick off as models fall
    my = y + h - 108
    c.setFillColorRGB(0.25, 0.25, 0.25); c.setFont("Helvetica-Bold", 8)
    c.drawString(x + 10, my, "MINIFIGS STANDING (tick one off per casualty):")
    for j in range(3):
        bx = x + 14 + j * 72
        c.rect(bx, my - 26, 58, 20)
        c.setFont("Helvetica", 9); c.setFillColorRGB(0, 0, 0)
        c.drawString(bx + 6, my - 21, f"fig {j+1}")
    # shaken reminder
    sy = y + h - 152
    c.setFont("Helvetica-Bold", 7); c.setFillColorRGB(0.6, 0.1, 0.1)
    c.drawString(x + 10, sy, "SHAKEN = half your squad left → attack on 5+. Losing makes you wobbly.")


def bigbrick_card(c, x, y):
    w, h = 240, 150
    c.setLineWidth(1.5)
    c.rect(x, y, w, h)
    c.setFillColorRGB(*BROWN)
    c.rect(x, y + h - 30, w, 30, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.setFont("Helvetica-Bold", 12)
    c.drawString(x + 10, y + h - 21, "BIG BRICK — VEHICLE / SMALL MECH")
    cy = y + h - 62
    c.setFillColorRGB(0.25, 0.25, 0.25); c.setFont("Helvetica-Bold", 8)
    for i, lb in enumerate(["MOV", "STRUCTURE"]):
        c.drawString(x + 10 + i * 90, cy, lb)
    c.setLineWidth(0.7); c.setFont("Helvetica", 9); c.setFillColorRGB(0, 0, 0)
    for i, v in enumerate(["6–8", "3"]):
        c.rect(x + 8 + i * 90, cy - 24, 78, 18)
        c.drawString(x + 14 + i * 90, cy - 20, v)
    # structure track: tick off per Structure point lost
    my = y + h - 100
    c.setFillColorRGB(0.25, 0.25, 0.25); c.setFont("Helvetica-Bold", 8)
    c.drawString(x + 10, my, "STRUCTURE (tick off per point lost):")
    for j in range(3):
        bx = x + 14 + j * 72
        c.rect(bx, my - 24, 58, 18)
    c.setFont("Helvetica-Bold", 6.5); c.setFillColorRGB(0.6, 0.1, 0.1)
    c.drawString(x + 10, y + 8, "Ignores squad attacks unless a squad is touching it (Contact Range).")


def make_army_cards(path="recruit_army_cards.pdf"):
    W, H = letter
    c = canvas.Canvas(path, pagesize=letter)
    mid_x = W / 2
    # dashed cut lines between the two columns and around blocks
    c.setDash(3, 3); c.setLineWidth(0.8)
    c.line(mid_x, 40, mid_x, H - 60)
    c.setDash()
    squad_card(c, 20, H - 250, "Red", (0.7, 0.1, 0.1))
    squad_card(c, mid_x + 20, H - 250, "Blue", (0.1, 0.25, 0.6))
    bigbrick_card(c, 20, H - 430)
    # second Big Brick card mirrored on the right for the other side
    bigbrick_card(c, mid_x + 20, H - 430)
    c.setFont("Helvetica-Bold", 9); c.setFillColorRGB(0, 0, 0)
    c.drawString(40, H - 35, "WARBRICK — RECRUIT MODE ARMY CARDS (cut on dashed lines · one sheet per pair of players)")
    # deployment reminder footer
    c.setFont("Helvetica", 8); c.setFillColorRGB(0.25, 0.25, 0.25)
    c.drawString(40, 30, "Deploy in your third of the baseplate · two flags mid-table, one on each edge · every wall = cover (+1 save).")
    c.showPage(); c.save()


def make_valor_studs(path="recruit_valor_studs.pdf"):
    W, H = letter
    c = canvas.Canvas(path, pagesize=letter)
    labels = ["HELD THE LINE", "SNAP HERO", "FLAG RUNNER"]
    # six tokens: two of each
    r = 34
    positions = [(90 + (i % 3) * 150, H - 120 - (i // 3) * 110) for i in range(6)]
    c.setLineWidth(1.2); c.setFont("Helvetica-Bold", 8)
    for k, (cx, cy) in enumerate(positions):
        lab = labels[k % 3]
        c.circle(cx, cy, r)
        # inner dashed cut ring already the circle; label inside
        c.setFillColorRGB(0.25, 0.25, 0.25)
        words = {"HELD THE LINE": ["HELD", "THE", "LINE"], "SNAP HERO": ["SNAP", "HERO"], "FLAG RUNNER": ["FLAG", "RUNNER"]}[lab]
        for j, wd in enumerate(words):          # first word at the top of the token
            c.drawCentredString(cx, cy + 20 - j * 11, wd)
    # Victory Stud tracker strip along the bottom
    ty = 70
    c.setLineWidth(1.2); c.setFont("Helvetica-Bold", 9); c.setFillColorRGB(0, 0, 0)
    c.drawString(40, ty + 58, "VICTORY STUD TRACKER — first side to 3 studs wins:")
    for j in range(3):
        bx = 40 + j * 90
        c.rect(bx, ty, 76, 40)
        c.setFont("Helvetica-Bold", 12); c.setFillColorRGB(0.25, 0.25, 0.25)
        c.drawCentredString(bx + 38, ty + 14, "STUD")
    c.showPage(); c.save()


if __name__ == "__main__":
    make_army_cards()
    make_valor_studs()
    print("wrote recruit_army_cards.pdf, recruit_valor_studs.pdf")
