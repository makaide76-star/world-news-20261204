#!/usr/bin/env python3
"""Render the 4 December 2026 front page (1024x1024 PNG) with Pillow only.

Flat vector-style panels, no photos, no external assets. All wording comes
from the verified slate in headlines-20261204.md; figures flagged as
disputed in the slate are shown as approximations ("~12%", "3,915").
Allegations are worded as allegations, never as proven fact.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (22, 22, 26)
NAVY = (16, 34, 64)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 110, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, box, accent, kicker, headline, deck=None, icon=None):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=(255, 255, 255),
                           outline=(200, 192, 175), width=2)
    draw.rectangle([x0, y0, x0 + 8, y1], fill=accent)
    tx = x0 + 20
    draw.text((tx, y0 + 10), kicker, font=font(SANS_B, 16), fill=accent)
    y = y0 + 34
    hl = wrap(draw, headline, font(SANS_B, 22), x1 - tx - 14)
    y = draw_lines(draw, hl, font(SANS_B, 22), tx, y, INK, 26)
    if deck:
        dk = wrap(draw, deck, font(SANS, 16), x1 - tx - 14)
        draw_lines(draw, dk, font(SANS, 16), tx, y + 4, (70, 70, 74), 20)
    if icon:
        icon(draw, x1 - 52, y0 + 10)


def icon_chip(d, x, y):
    d.rounded_rectangle([x, y, x + 30, y + 20], radius=3, fill=NAVY)
    d.rectangle([x + 5, y + 5, x + 11, y + 15], fill=GOLD)
    d.rectangle([x + 14, y + 5, x + 20, y + 15], fill=GOLD)
    d.rectangle([x + 23, y + 5, x + 25, y + 15], fill=GOLD)


def icon_chart(d, x, y):
    pts = [(x, y + 18), (x + 8, y + 12), (x + 15, y + 14),
           (x + 22, y + 4), (x + 30, y + 2)]
    d.line(pts, fill=RED, width=4)
    d.ellipse([x + 26, y - 2, x + 34, y + 6], fill=RED)


def icon_wave(d, x, y):
    for i, yy in enumerate([14, 9, 14, 9, 14]):
        d.arc([x + i * 6 - 2, y + yy - 6, x + i * 6 + 10, y + yy + 6],
              start=180, end=360, fill=TEAL, width=3)


def icon_sun(d, x, y):
    d.ellipse([x + 6, y + 4, x + 24, y + 22], fill=(232, 148, 40))
    for a in range(0, 360, 45):
        import math
        r1, r2 = 17, 22
        cx, cy = x + 15, y + 13
        d.line([cx + r1 * math.cos(math.radians(a)),
                cy + r1 * math.sin(math.radians(a)),
                cx + r2 * math.cos(math.radians(a)),
                cy + r2 * math.sin(math.radians(a))],
               fill=(232, 148, 40), width=3)


def icon_plane(d, x, y):
    d.polygon([(x, y + 12), (x + 30, y + 12), (x + 18, y + 18),
               (x + 8, y + 18)], fill=(90, 100, 120))
    d.line([x + 6, y + 6, x + 24, y + 16], fill=(90, 100, 120), width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    d.text((512, 14), "THE WORLD TODAY", font=font(SERIF_B, 64),
           fill=INK, anchor="mt")
    d.text((512, 88), "FRIDAY  •  4 DECEMBER 2026",
           font=font(SANS_B, 25), fill=RED, anchor="mt")
    d.line([40, 128, 984, 128], fill=INK, width=4)
    d.line([40, 136, 984, 136], fill=INK, width=1)

    # --- Hero panel ---
    hx0, hy0, hx1, hy1 = 40, 148, 984, 420
    d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=12, fill=NAVY)
    d.rectangle([hx0, hy0, hx0 + 10, hy1], fill=GOLD)
    d.text((hx0 + 28, hy0 + 14), "LEAD STORY  •  WASHINGTON",
           font=font(SANS_B, 19), fill=GOLD)
    # small chip motif, bottom-right, clear of the text
    for i, cx in enumerate([880, 908, 936]):
        d.rectangle([cx, hy1 - 44, cx + 18, hy1 - 14], fill=GOLD)
    d.rectangle([880, hy1 - 12, 954, hy1 - 6], fill=GOLD)
    hero_head = ("NVIDIA CHIEF ADMITS CHIPS\n"
                 "SMUGGLED TO CHINA")
    draw_lines(d, hero_head.split("\n"), font(SERIF_B, 46),
               hx0 + 28, hy0 + 44, (255, 255, 255), 54)
    hero_deck = ("Jensen Huang, grilled by the US Senate, concedes under oath "
                 "that Nvidia AI chips are being smuggled to China — and "
                 "details an affair with Alice Huang, a woman US officials "
                 "accuse of Chinese-intelligence ties.")
    lines = wrap(d, hero_deck, font(SANS, 21), hx1 - hx0 - 56)
    draw_lines(d, lines, font(SANS, 21), hx0 + 28, hy0 + 166,
               (214, 222, 235), 28)

    # --- Supporting grid: 3 x 3 ---
    stories = [
        ("KYIV", "Mall strike kills 4; Kyiv marks 4 Dec a Day of Mourning",
         "Russian strike hits the Oasis mall in Kyiv.", RED, None),
        ("CRYPTO", "Crypto crashes below $2 trillion",
         "Bitcoin ~12% down, a two-year low.", (120, 60, 160), icon_chart),
        ("NEPAL", "Nepal declares 3,915 missing flood victims dead",
         "Three months after the August floods.", TEAL, None),
        ("CLIMATE", "Strongest El Niño to peak Dec–Jan",
         "UN warns: strongest on record; peak still ahead.", (200, 120, 20), None),
        ("INDIA", "India passes women's-reservation + delimitation bills",
         "Lok Sabha to grow to 850 seats.", (30, 90, 160), None),
        ("RIYADH", "Houthi missile intercepted over Riyadh",
         "Debris injures 4 in an office tower.", (150, 70, 20), None),
        ("WASHINGTON", "Trump denies plan to sack Pentagon chief Hegseth",
         "Calls reports of a shake-up “false”.", NAVY, None),
        ("AVIATION", "SpiceJet flies no scheduled flights",
         "Cash crisis grounds India's budget carrier.", (90, 100, 120),
         icon_plane),
        ("SYRIA", "France charges ex-Assad aide over Ghouta sarin attack",
         "War-crimes charges; 1,400+ killed in 2013.", (110, 40, 40), None),
    ]
    gx0, gy0 = 40, 432
    cw, ch, gap = 304, 176, 8
    for i, (kick, head, deck, accent, ic) in enumerate(stories):
        r, c = divmod(i, 3)
        box = (gx0 + c * (cw + gap), gy0 + r * (ch + gap),
               gx0 + c * (cw + gap) + cw, gy0 + r * (ch + gap) + ch)
        panel(d, box, accent, kick, head, deck, ic)

    # --- Footer ---
    d.line([40, 990, 984, 990], fill=INK, width=2)
    d.text((512, 998), "THE WORLD TODAY  •  FRIDAY 4 DECEMBER 2026  •  ONE DAY, ONE IMAGE",
           font=font(SANS_B, 15), fill=(90, 88, 82), anchor="mt")

    img.save("assets/entry.png", optimize=True)
    print("saved assets/entry.png")


if __name__ == "__main__":
    main()
