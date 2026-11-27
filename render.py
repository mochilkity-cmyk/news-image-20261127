#!/usr/bin/env python3
"""Draw entry.png: one 1024x1024 image summing up the world news of
Friday 27 November 2026. Six story cards under a newspaper masthead,
plus an "also in the news" strip. Deterministic: no timestamps, no
randomness, fixed layout and fonts.

Stories (all reported on Friday 27 November 2026; sources: One Turn day
page 2026-11-27, Open Chronicle brief, 10things.news, the Maritime Blog
morning briefing, SENTINEL brief):
  1. EU summit fails on Ukraine funding (Brussels)
  2. Trump urges Putin to pull back (Washington/Shenzhen)
  3. Ukraine drones hit St Petersburg; Russia fires 155 drones
  4. Gaza strikes kill senior Hamas official Khaled Abu Nada
  5. China stocks surge; Brent crude nears $97.71
  6. New Zealand parliament deadlocked after final count
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232, 255)      # warm newsprint cream
CARD = (255, 253, 246, 255)       # card white
INK = (20, 33, 61, 255)           # deep navy ink
NAVY = (16, 28, 54, 255)          # masthead navy
RED = (178, 34, 34, 255)          # accent red
GREY = (90, 90, 84, 255)          # body grey
LINE = (216, 208, 184, 255)       # card border
CREAM = (247, 243, 232, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_BOLD = font("DejaVuSerif-Bold.ttf", 47)
SERIF = font("DejaVuSerif.ttf", 21)
SANS_BOLD = font("DejaVuSans-Bold.ttf", 25)
SANS = font("DejaVuSans.ttf", 18)
SANS_SMALL = font("DejaVuSans.ttf", 16)
TAG = font("DejaVuSans-Bold.ttf", 14)
MAST_SUB = font("DejaVuSans-Bold.ttf", 19)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_star(d, cx, cy, r, col):
    """Five-pointed star centred at (cx, cy)."""
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col)


def draw_eu_stars(d, x, y, s, col):
    # ring of stars (EU flag) crossed by a red slash: no deal
    cx, cy, r = x + s // 2, y + s // 2, s * 0.36
    for i in range(12):
        ang = math.radians(-90 + i * 30)
        draw_star(d, cx + r * math.cos(ang), cy + r * math.sin(ang),
                  s * 0.055, col)
    d.line([x + s * 0.08, y + s * 0.88, x + s * 0.92, y + s * 0.12],
           fill=RED, width=6)


def draw_speech(d, x, y, s, col):
    # two overlapping speech bubbles: a diplomatic call
    d.rounded_rectangle([x + 2, y + 2, x + s * 0.62, y + s * 0.6],
                        radius=8, fill=col)
    d.polygon([(x + s * 0.18, y + s * 0.6), (x + s * 0.1, y + s * 0.82),
               (x + s * 0.32, y + s * 0.6)], fill=col)
    d.rounded_rectangle([x + s * 0.38, y + s * 0.34, x + s - 2, y + s * 0.92],
                        radius=8, fill=RED)
    d.polygon([(x + s * 0.78, y + s * 0.92), (x + s * 0.88, y + s),
               (x + s * 0.66, y + s * 0.92)], fill=RED)
    for fx in (0.14, 0.3, 0.46):
        d.line([x + s * fx, y + s * 0.3, x + s * fx + s * 0.06, y + s * 0.3],
               fill=PAPER, width=3)


def draw_skyline(d, x, y, s, col):
    # city skyline under a burst: drone strike on a city
    base = y + s
    heights = [0.45, 0.7, 0.55, 0.85, 0.6]
    bw = s / 5
    for i, fh in enumerate(heights):
        bx = x + i * bw
        d.rectangle([bx + 1, base - s * fh, bx + bw - 1, base], fill=col)
        for wy in (0.15, 0.35):
            d.rectangle([bx + bw * 0.3, base - s * fh + s * wy,
                         bx + bw * 0.7, base - s * fh + s * wy + 5],
                        fill=PAPER)
    bx, by = x + s * 0.72, y + s * 0.1
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([bx, by, bx + s * 0.2 * math.cos(a),
                by + s * 0.2 * math.sin(a)], fill=RED, width=4)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=RED)


def draw_dome(d, x, y, s, col):
    # dome with crescent: Gaza / Middle East
    cx = x + s // 2
    d.rectangle([x + s * 0.08, y + s * 0.55, x + s * 0.92, y + s], fill=col)
    d.pieslice([x + s * 0.16, y + s * 0.18, x + s * 0.84, y + s * 0.86],
               180, 360, fill=col)
    d.rectangle([cx - 3, y + s * 0.08, cx + 3, y + s * 0.22], fill=col)
    d.ellipse([cx - s * 0.11, y - 2, cx + s * 0.11, y + s * 0.2],
              outline=RED, width=4)
    d.ellipse([cx - s * 0.05, y + s * 0.02, cx + s * 0.15, y + s * 0.22],
              fill=PAPER)
    d.rectangle([cx - s * 0.09, y + s * 0.68, cx + s * 0.09, y + s * 0.9],
                fill=PAPER)


def draw_barrel(d, x, y, s, col):
    # oil barrel with a rising arrow: markets and oil
    d.rectangle([x + s * 0.08, y + s * 0.22, x + s * 0.62, y + s * 0.98],
                fill=col)
    d.ellipse([x + s * 0.08, y + s * 0.14, x + s * 0.62, y + s * 0.3],
              fill=col)
    d.line([x + s * 0.08, y + s * 0.42, x + s * 0.62, y + s * 0.42],
           fill=PAPER, width=3)
    d.line([x + s * 0.08, y + s * 0.66, x + s * 0.62, y + s * 0.66],
           fill=PAPER, width=3)
    d.line([(x + s * 0.62, y + s * 0.78), (x + s * 0.82, y + s * 0.5),
            (x + s * 0.98, y + s * 0.62)], fill=RED, width=5)
    d.line([(x + s * 0.82, y + s * 0.5), (x + s * 0.82, y + s * 0.08)],
           fill=RED, width=5)
    d.polygon([(x + s * 0.82, y + s * 0.02), (x + s * 0.68, y + s * 0.18),
               (x + s * 0.96, y + s * 0.18)], fill=RED)


def draw_scales(d, x, y, s, col):
    # balanced scales: a deadlocked parliament, 65-65
    cx, cy = x + s // 2, y + s // 2
    d.line([cx, y + s * 0.06, cx, y + s * 0.9], fill=col, width=5)
    d.line([x + s * 0.06, y + s * 0.22, x + s * 0.94, y + s * 0.22],
           fill=col, width=5)
    d.polygon([(cx - s * 0.12, y + s * 0.06), (cx + s * 0.12, y + s * 0.06),
               (cx, y + s * 0.16)], fill=col)
    for sx in (-1, 1):
        px = cx + sx * s * 0.36
        d.line([px, y + s * 0.22, px, y + s * 0.55], fill=col, width=3)
        d.pieslice([px - s * 0.17, y + s * 0.5, px + s * 0.17,
                    y + s * 0.84], 0, 180, fill=col)
    d.rectangle([x + s * 0.3, y + s * 0.9, x + s * 0.7, y + s * 0.98],
                fill=col)


ICONS = {
    "eu_stars": draw_eu_stars,
    "speech": draw_speech,
    "skyline": draw_skyline,
    "dome": draw_dome,
    "barrel": draw_barrel,
    "scales": draw_scales,
}

# (icon, accent colour, tag, headline, body)
STORIES = [
    ("eu_stars", (24, 96, 150, 255), "EUROPE  ·  BRUSSELS",
     "EU SUMMIT FAILS ON UKRAINE FUNDING",
     "After 12+ hours, EU leaders leave a summit with no deal on "
     "the budget or a €45bn Ukraine loan for 2027; 24 states "
     "backed it."),
    ("speech", (178, 34, 34, 255), "DIPLOMACY  ·  WASHINGTON",
     "TRUMP URGES PUTIN TO PULL BACK",
     "Trump says he asked Putin to end aggression in Europe in "
     "Shenzhen; with NATO chief Rutte he urges Russia not to "
     "widen the war."),
    ("skyline", (60, 90, 120, 255), "WAR  ·  ST PETERSBURG",
     "UKRAINE DRONES HIT ST PETERSBURG",
     "A Ukrainian drone swarm hits St Petersburg overnight; "
     "Russia fires 155 drones at Ukraine, 110 downed, one man "
     "killed in Zaporizhzhia."),
    ("dome", (96, 60, 140, 255), "MIDDLE EAST  ·  GAZA",
     "GAZA STRIKES KILL HAMAS OFFICIAL",
     "Israeli strikes kill 10 Palestinians across Gaza, "
     "including Hamas official Khaled Abu Nada; Hamas says "
     "factions will consult."),
    ("barrel", (31, 120, 94, 255), "MARKETS  ·  SHANGHAI",
     "CHINA STOCKS SURGE; OIL NEARS $98",
     "Chinese stocks post their biggest one-day gain in over two "
     "years (Shanghai +3.7%) on Beijing's pledge; Brent crude "
     "nears $97.71."),
    ("scales", (198, 84, 20, 255), "OCEANIA  ·  WELLINGTON",
     "NZ PARLIAMENT DEADLOCKED",
     "The ruling coalition holds 65 of 130 seats, one short of "
     "a majority; the centrist Opportunity Party (7 seats) "
     "holds the balance."),
]

ALSO = ("ALSO IN THE NEWS:  UN warns of 16 hunger hotspots, famine "
        "risk in Sudan and South Sudan  ·  Myanmar junta airstrike "
        "kills at least 18, schoolchildren among them  ·  Spain ends "
        "campaign ahead of Sunday's snap election  ·  North Korea "
        "reportedly suspends military aid to Russia  ·  US partners "
        "reject Washington's new tariff justification")


def draw_card(d, x, y, w, h, story):
    icon, accent, tag, headline, body = story
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + 9, y + h], fill=accent)
    ix, iy, isize = x + 26, y + 20, 58
    ICONS[icon](d, ix, iy, isize, accent)
    hx = x + 104
    hw = x + w - 18 - hx
    lines = wrap(d, headline, SANS_BOLD, hw)[:2]
    ty = y + 22
    for ln in lines:
        d.text((hx, ty), ln, font=SANS_BOLD, fill=INK)
        ty += 30
    by = y + 96
    for ln in wrap(d, body, SANS, w - 44)[:3]:
        d.text((x + 24, by), ln, font=SANS, fill=GREY)
        by += 24
    d.text((x + 24, y + h - 30), tag, font=TAG, fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([28, 28, 996, 168], fill=NAVY)
    d.rectangle([28, 28, 996, 168], outline=INK, width=2)
    d.text((52, 44), "FRIDAY 27 NOVEMBER 2026", font=SERIF_BOLD,
           fill=CREAM)
    d.text((52, 108), "THE WORLD IN ONE PICTURE  —  SIX STORIES FROM FRIDAY",
           font=MAST_SUB, fill=(214, 178, 94, 255))
    d.rectangle([28, 176, 996, 182], fill=RED)

    # Story cards: 2 columns x 3 rows
    cw, ch, gap = 476, 232, 14
    x0, y0 = 28, 196
    for i, story in enumerate(STORIES):
        cx = x0 + (i % 2) * (cw + gap)
        cy = y0 + (i // 2) * (ch + gap)
        draw_card(d, cx, cy, cw, ch, story)

    # Also-in-the-news strip
    fy = y0 + 3 * ch + 2 * gap + 12
    d.rectangle([28, fy, 996, fy + 78], fill=CARD, outline=LINE, width=2)
    d.rectangle([28, fy, 37, fy + 78], fill=RED)
    by = fy + 10
    for ln in wrap(d, ALSO, SANS_SMALL, 996 - 28 - 30 - 24)[:3]:
        d.text((52, by), ln, font=SANS_SMALL, fill=INK)
        by += 22

    img.save("entry.png", format="PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
