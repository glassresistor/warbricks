"""Generate WARBRICK Recruit Mode printables for pre-readers:
- kids_clash_mat.pdf   (picture-language teach mat: The Clash without rule text)
- kids_icon_cards.pdf  (icon-stat squad cards + Big Brick card)

Design rules for this pack (pre-reader audience):
- color carries outcome semantics everywhere: green frame = success,
  gray/red frame = failure, regardless of which side rolls.
- digits are fine (kids know numbers); prose is limited to single words
  paired with an icon that adults can read aloud while kids learn shapes.
- every mechanic ends in a physical action: tick a box, cross a fig,
  tap a stud. No bookkeeping sentences anywhere.
"""
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

GREEN = (0.13, 0.55, 0.2)
RED = (0.75, 0.12, 0.12)
GRAY = (0.45, 0.45, 0.45)
AMBER = (0.95, 0.68, 0.08)
BROWN = (0.35, 0.2, 0.08)
RED_TEAM = (0.7, 0.1, 0.1)
BLUE_TEAM = (0.1, 0.25, 0.6)


def label(c, x, y, text, size=9, color=(0.3, 0.3, 0.3)):
    c.setFillColorRGB(*color); c.setFont("Helvetica-Bold", size)
    c.drawString(x, y, text)


def arrow(c, x1, y1, x2, y2, color=GRAY, w=2):
    import math
    c.setStrokeColorRGB(*color); c.setLineWidth(w)
    ang = math.atan2(y2 - y1, x2 - x1)
    hl = 9
    tipx, tipy = x2 - hl * math.cos(ang), y2 - hl * math.sin(ang)
    c.line(x1, y1, tipx, tipy)
    p = c.beginPath()
    perp = ang + math.pi / 2
    p.moveTo(x2, y2)
    p.lineTo(tipx + 5 * math.cos(perp), tipy + 5 * math.sin(perp))
    p.lineTo(tipx - 5 * math.cos(perp), tipy - 5 * math.sin(perp))
    p.close()
    c.setFillColorRGB(*color); c.drawPath(p, fill=1, stroke=0)


def die(c, x, y, s, value, frame=None):
    """Die face with pips; frame color carries success/failure semantics."""
    if frame:
        c.setStrokeColorRGB(*frame); c.setLineWidth(3)
        c.roundRect(x - 4, y - 4, s + 8, s + 8, 6)
    c.setStrokeColorRGB(0.15, 0.15, 0.15); c.setLineWidth(1.2)
    c.setFillColorRGB(1, 1, 1)
    c.roundRect(x, y, s, s, 4, fill=1, stroke=1)
    r = s * 0.09
    pts = {
        1: [(0.5, 0.5)],
        2: [(0.3, 0.7), (0.7, 0.3)],
        3: [(0.28, 0.72), (0.5, 0.5), (0.72, 0.28)],
        4: [(0.3, 0.7), (0.7, 0.7), (0.3, 0.3), (0.7, 0.3)],
        5: [(0.3, 0.7), (0.7, 0.7), (0.5, 0.5), (0.3, 0.3), (0.7, 0.3)],
        6: [(0.32, 0.74), (0.32, 0.5), (0.32, 0.26), (0.68, 0.74), (0.68, 0.5), (0.68, 0.26)],
    }[value]
    c.setFillColorRGB(0.1, 0.1, 0.1)
    for px, py in pts:
        c.circle(x + px * s, y + py * s, r, fill=1, stroke=0)


def minifig(c, x, y, h, color, crossed=False):
    """Simple brick-figure silhouette; height h from feet (y) to head top."""
    col = GRAY if crossed else color
    c.setFillColorRGB(*col); c.setStrokeColorRGB(0.15, 0.15, 0.15); c.setLineWidth(0.8)
    # legs
    lw = h * 0.16
    c.rect(x - lw / 2, y, lw * 0.9, h * 0.34, fill=1, stroke=1)
    c.rect(x + lw * 0.1, y, lw * 0.9, h * 0.34, fill=1, stroke=1)
    # torso (trapezoid)
    p = c.beginPath()
    p.moveTo(x - h * 0.22, y + h * 0.34)
    p.lineTo(x + h * 0.22, y + h * 0.34)
    p.lineTo(x + h * 0.16, y + h * 0.72)
    p.lineTo(x - h * 0.16, y + h * 0.72)
    p.close()
    c.drawPath(p, fill=1, stroke=1)
    # head
    c.circle(x, y + h * 0.85, h * 0.14, fill=1, stroke=1)
    if crossed:
        c.setStrokeColorRGB(*RED); c.setLineWidth(2.2)
        d = h * 0.30
        c.line(x - d, y + h * 0.55 - d, x + d, y + h * 0.55 + d)
        c.line(x - d, y + h * 0.55 + d, x + d, y + h * 0.55 - d)


def fig_track(c, x, y, n=3, box=26, color=RED_TEAM, crossed_from=None, gap=8):
    """Row of boxed minifigs; cross from the right when casualties land."""
    for j in range(n):
        bx = x + j * (box + gap)
        c.setStrokeColorRGB(0.2, 0.2, 0.2); c.setLineWidth(1)
        c.rect(bx, y - box / 2 - 4, box, box + 8)
        minifig(c, bx + box / 2, y - box * 0.36, box * 0.95, color,
                crossed=(crossed_from is not None and j >= n - crossed_from))


def shield_icon(c, x, y, s, fill=BLUE_TEAM):
    """Crisp polygonal shield (curves blob out at small sizes)."""
    p = c.beginPath()
    p.moveTo(x - s, y + s * 0.9)
    p.lineTo(x + s, y + s * 0.9)
    p.lineTo(x + s, y + s * 0.25)
    p.lineTo(x, y - s * 0.35)
    p.lineTo(x - s, y + s * 0.25)
    p.close()
    c.setFillColorRGB(*fill); c.setStrokeColorRGB(0.15, 0.15, 0.15); c.setLineWidth(1)
    c.drawPath(p, fill=1, stroke=1)


def star(c, x, y, r):
    import math
    p = c.beginPath()
    for i in range(16):
        ang = i * math.pi / 8
        rad = r if i % 2 == 0 else r * 0.45
        px, py = x + rad * math.cos(ang), y + rad * math.sin(ang)
        p.moveTo(x, y) if i == 0 else None
        p.lineTo(px, py)
    p.close()
    c.setFillColorRGB(*AMBER); c.setStrokeColorRGB(0.5, 0.3, 0.05); c.setLineWidth(1)
    c.drawPath(p, fill=1, stroke=1)


def stud(c, x, y, r, tapped=False):
    c.setFillColorRGB(*AMBER if not tapped else (0.6, 0.42, 0.05))
    c.setStrokeColorRGB(0.4, 0.28, 0.03); c.setLineWidth(1)
    c.circle(x, y, r, fill=1, stroke=1)
    c.setFillColorRGB(1, 1, 1) if not tapped else None
    c.setStrokeColorRGB(1, 1, 1); c.setLineWidth(0.8)
    c.circle(x, y, r * 0.55, fill=0, stroke=1)


def wall(c, x, y, w, h):
    """Brick wall with running bond pattern."""
    c.setFillColorRGB(0.62, 0.6, 0.58); c.setStrokeColorRGB(0.3, 0.3, 0.3)
    c.rect(x, y, w, h, fill=1, stroke=1)
    rows = max(2, int(h / (h / 3)))
    bh = h / 3
    for r_ in range(3):
        yy = y + r_ * bh
        c.line(x, yy + bh, x + w, yy + bh)
        off = (w / 4) if r_ % 2 == 0 else 0
        vx = x + off
        while vx < x + w - 1:
            c.line(vx, yy, vx, min(yy + bh, y + h))
            vx += w / 2


def panel(c, x, y, w, h, frame_color):
    c.setStrokeColorRGB(*frame_color); c.setLineWidth(2.5)
    c.setFillColorRGB(1, 1, 1)
    c.roundRect(x, y, w, h, 6, fill=1, stroke=1)


def reroll_icon(c, x, y, r):
    import math
    c.setStrokeColorRGB(*GREEN); c.setLineWidth(2.5)
    c.arc(x - r, y - r, x + r, y + r, 30, 300)
    ang = math.radians(330)
    ax, ay = x + r * math.cos(ang), y + r * math.sin(ang)
    p = c.beginPath()
    perp = ang - math.pi / 2
    p.moveTo(ax, ay)
    p.lineTo(ax + 7 * math.cos(perp) , ay + 7 * math.sin(perp))
    p.lineTo(ax - 3 * math.cos(ang), ay - 3 * math.sin(ang))
    p.close()
    c.setFillColorRGB(*GREEN); c.drawPath(p, fill=1, stroke=0)


# ------------------------------------------------------------------ teach mat
def make_clash_mat(path="kids_clash_mat.pdf"):
    W, H = letter
    c = canvas.Canvas(path, pagesize=letter)
    # title band
    c.setFillColorRGB(*BROWN); c.rect(20, H - 58, W - 40, 38, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(W / 2, H - 45, "FIRST CLASH — LOOK AT THE PICTURES")

    top = H - 78
    row_h, gap = 168, 10

    # ---- ROW A: ATTACK (die >= 4 hits)
    ya = top - row_h
    panel(c, 24, ya, W - 48, row_h, GRAY)
    label(c, 38, ya + row_h - 20, "1 · ATTACK", 11, BROWN)
    # input: attacker figure -> die face 5 (green frame = hit)
    minifig(c, 70, ya + 34, 66, RED_TEAM)
    arrow(c, 96, ya + 62, 140, ya + 62)
    die(c, 148, ya + 44, 40, 5, frame=GREEN)
    label(c, 200, ya + 56, "HIT!", 13, GREEN)
    # outcome panel 1: defender loses one brick
    panel(c, 268, ya + row_h - 74, W - 320, 62, GREEN)
    fig_track(c, 284, ya + row_h - 52, color=BLUE_TEAM, crossed_from=1)
    arrow(c, 448, ya + row_h - 52, 492, ya + row_h - 52, GREEN)
    label(c, 500, ya + row_h - 56, "one brick falls", 8, (0.3, 0.3, 0.3))
    # outcome panel 2: die face 2 gray = miss
    panel(c, 268, ya + 12, W - 320, 54, GRAY)
    die(c, 284, ya + 22, 32, 2, frame=GRAY)
    label(c, 330, ya + 30, "no brick falls", 9, (0.3, 0.3, 0.3))

    # ---- ROW B: SAVE (roll the shield number or better)
    yb = ya - gap - row_h
    panel(c, 24, yb, W - 48, row_h, GRAY)
    label(c, 38, yb + row_h - 20, "2 · SAVE", 11, BROWN)
    minifig(c, 62, yb + 34, 58, BLUE_TEAM)
    shield_icon(c, 96, yb + 44, 17)
    arrow(c, 120, yb + 60, 158, yb + 60)
    die(c, 164, yb + 42, 38, 5, frame=GREEN)   # defender rolls
    label(c, 210, yb + 56, "roll 4+", 9, (0.3, 0.3, 0.3))
    panel(c, 268, yb + row_h - 74, W - 320, 62, GREEN)
    shield_icon(c, 292, yb + row_h - 58, 15, GREEN)
    label(c, 316, yb + row_h - 56, "BLOCKED!", 12, GREEN)
    arrow(c, 400, yb + row_h - 52, 444, yb + row_h - 52, GREEN)
    fig_track(c, 456, yb + row_h - 52, color=BLUE_TEAM)   # intact
    panel(c, 268, yb + 12, W - 320, 54, RED)
    die(c, 284, yb + 20, 32, 2, frame=RED)
    label(c, 330, yb + 28, "brick falls", 9, RED)

    # ---- ROW C: SPECIALS (crit / cover / momentum) as three mini-cards
    yc = yb - gap - row_h
    panel(c, 24, yc, W - 48, row_h, GRAY)
    label(c, 38, yc + row_h - 20, "3 · SPECIAL PICTURES", 11, BROWN)
    cw = (W - 96) / 3
    # crit
    cx = 40
    die(c, cx + 10, yc + 58, 34, 6, frame=AMBER)
    star(c, cx + 72, yc + 76, 15)
    label(c, cx + 96, yc + 70, "CRIT!", 11, (0.6, 0.4, 0.05))
    fig_track(c, cx + 8, yc + 34, color=BLUE_TEAM, crossed_from=2)
    # cover
    cx += cw
    wall(c, cx + 8, yc + 40, 60, 46)
    minifig(c, cx + 92, yc + 42, 52, BLUE_TEAM)
    die(c, cx + 130, yc + 56, 32, 4, frame=GREEN)   # same roll now saves
    label(c, cx + 8, yc + 20, "behind a wall: one more number works", 7.5, (0.3, 0.3, 0.3))
    # momentum
    cx += cw
    for j in range(3):
        stud(c, cx + 16 + j * 26, yc + 74, 10, tapped=(j == 1))
    arrow(c, cx + 58, yc + 60, cx + 96, yc + 52, GREEN)
    die(c, cx + 100, yc + 40, 32, 5, frame=GREEN)
    reroll_icon(c, cx + 158, yc + 56, 11)
    label(c, cx + 8, yc + 20, "tap a stud: roll that die again", 7.5, (0.3, 0.3, 0.3))

    # ---- FOOTER: win picture
    yf = yc - gap - 96
    panel(c, 24, yf, W - 48, 96, BROWN)
    for j in range(2):
        fx = 60 + j * 300
        c.setFillColorRGB(*AMBER); c.setStrokeColorRGB(0.5, 0.3, 0.05)
        p = c.beginPath()
        p.moveTo(fx, yf + 78); p.lineTo(fx + 26, yf + 64); p.lineTo(fx, yf + 50); p.close()
        c.drawPath(p, fill=1, stroke=1)
        c.line(fx, yf + 30, fx, yf + 84)
        for k in range(3):
            stud(c, fx + 44 + k * 26, yf + 56, 9, tapped=(k < (1 if j == 0 else 2)))
    label(c, W / 2 - 60, yf + 18, "hold flags until your studs reach three", 9, (0.3, 0.3, 0.3))

    c.showPage(); c.save()


# ---------------------------------------------------------------- icon cards
def squad_icon_card(c, x, y, team_name, rgb):
    """Cursor-based layout: every section gets its own band so nothing collides."""
    w = 250; h = 348
    c.setLineWidth(1.5); c.rect(x, y, w, h)
    c.setFillColorRGB(*rgb); c.rect(x, y + h - 34, w, 34, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.setFont("Helvetica-Bold", 13)
    c.drawString(x + 12, y + h - 24, team_name.upper())

    cy = y + h - 34                       # cursor: top of content area, steps down

    # MOV band (48): chevrons + digit — motion icon needs no words
    my_c = cy - 26
    for j in range(2):
        p = c.beginPath()
        p.moveTo(x + 16 + j * 18, my_c + 10); p.lineTo(x + 30 + j * 18, my_c - 2)
        p.lineTo(x + 16 + j * 18, my_c - 14); p.close()
        c.setFillColorRGB(0.2, 0.2, 0.2); c.drawPath(p, fill=1, stroke=0)
    label(c, x + 52, my_c - 6, "6", 15, (0.1, 0.1, 0.1))
    cy -= 48

    # SAVE band (56): shield icon + green-framed die = "these numbers save you"
    sy_c = cy - 28
    shield_icon(c, x + 26, sy_c - 8, 13)
    die(c, x + 50, sy_c - 16, 30, 4, frame=GREEN)
    label(c, x + 92, sy_c - 6, "SAVE", 9, (0.3, 0.3, 0.3))
    cy -= 56

    # ATTACK band (56): sword icon + green-framed die = "these numbers hit"
    ay_c = cy - 28
    c.setStrokeColorRGB(0.2, 0.2, 0.2); c.setLineWidth(2.5)
    c.line(x + 24, ay_c - 16, x + 24, ay_c + 12)      # blade
    c.line(x + 17, ay_c - 4, x + 31, ay_c - 4)        # guard
    die(c, x + 50, ay_c - 16, 30, 4, frame=GREEN)
    label(c, x + 92, ay_c - 6, "HIT", 9, (0.3, 0.3, 0.3))
    cy -= 56

    # TRACK band (62): caption + boxed figures to cross off when hit
    label(c, x + 14, cy - 14, "cross a figure when hit", 8, (0.3, 0.3, 0.3))
    fig_track(c, x + 16, cy - 40, color=rgb)
    cy -= 62

    # SHAKEN band (bottom): healthy -> one-left demo with the new target die.
    # Smaller tracks (box=18) so both dice clear their figure rows inside the strip.
    sh = y + 8
    c.setStrokeColorRGB(0.7, 0.7, 0.7); c.setLineWidth(0.8)
    c.rect(x + 10, sh, w - 20, 64)
    fig_track(c, x + 14, sh + 34, color=rgb, box=18)                     # healthy squad
    die(c, x + 90, sh + 22, 20, 4, frame=GREEN)                           # hits on 4 now
    arrow(c, x + 114, sh + 32, x + 130, sh + 32, GRAY)
    fig_track(c, x + 134, sh + 34, color=rgb, box=18, crossed_from=2)     # one figure left
    die(c, x + 210, sh + 22, 20, 5, frame=RED)                            # now needs a 5
    label(c, x + 14, sh + 56, "one figure left? roll a 5 to hit", 7, (0.4, 0.4, 0.4))


def bigbrick_icon_card(c, x, y):
    w, h = 250, 190
    c.setLineWidth(1.5); c.rect(x, y, w, h)
    c.setFillColorRGB(*BROWN); c.rect(x, y + h - 34, w, 34, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1); c.setFont("Helvetica-Bold", 12)
    c.drawString(x + 12, y + h - 24, "BIG BRICK")
    # brick-stack structure icon with three tick boxes
    bx = x + 20; by = y + h - 96
    for j in range(3):
        c.setFillColorRGB(0.55, 0.55, 0.58); c.setStrokeColorRGB(0.25, 0.25, 0.25)
        c.rect(bx + j * 6, by - j * 14, 74, 13, fill=1, stroke=1)
    for k in range(3):
        stud(c, bx + 14 + k * 20, by + 18, 5)
    label(c, x + 116, by - 6, "cross one box per hit", 8, (0.3, 0.3, 0.3))
    # touch rule: two mini panels
    py = y + 20
    panel(c, x + 14, py, 106, 52, GREEN)
    c.setFillColorRGB(*BROWN); c.rect(x + 60, py + 8, 40, 36, fill=1, stroke=1)  # mech
    minifig(c, x + 34, py + 10, 32, RED_TEAM)                                     # touching edge
    panel(c, x + 130, py, 106, 52, RED)
    c.setFillColorRGB(*BROWN); c.rect(x + 178, py + 8, 40, 36, fill=1, stroke=1)
    minifig(c, x + 146, py + 10, 32, RED_TEAM)                                    # far away
    label(c, x + 14, py - 10, "touching = it can be hit · far away = safe", 7, (0.4, 0.4, 0.4))


def make_icon_cards(path="kids_icon_cards.pdf"):
    W, H = letter
    c = canvas.Canvas(path, pagesize=letter)
    squad_bottom = H - 70 - 348                 # card height grew to 348
    squad_icon_card(c, 30, squad_bottom, "Red Bricks", RED_TEAM)
    squad_icon_card(c, W / 2 + 12, squad_bottom, "Blue Bricks", BLUE_TEAM)
    bigbrick_icon_card(c, 30, squad_bottom - 30 - 190)
    c.setDash(3, 3); c.setLineWidth(0.8)
    c.line(W / 2 + 12 - 6, 40, W / 2 + 12 - 6, H - 70)
    c.setDash()
    c.setFont("Helvetica-Bold", 9); c.setFillColorRGB(0, 0, 0)
    c.drawString(30, H - 45, "RECRUIT MODE — PICTURE CARDS (no reading needed)")
    c.showPage(); c.save()


if __name__ == "__main__":
    make_clash_mat()
    make_icon_cards()
    print("wrote kids_clash_mat.pdf, kids_icon_cards.pdf")
