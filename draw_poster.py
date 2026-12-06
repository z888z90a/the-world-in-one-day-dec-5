#!/usr/bin/env python3
"""Draw the Dec 5, 2026 world-news poster (1024x1024 PNG).

Newspaper-style poster: masthead with the date, one lead story, four
story cards, a space strip and a ticker of further items. All copy was
checked against wire reporting of Saturday 5 December 2026 (AP, Reuters,
TRT World, UN OCHA, BLS, One Turn). Run: python3 draw_poster.py
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 233)
INK = (22, 35, 58)
RED = (166, 30, 30)
NAVY = (27, 58, 92)
TEAL = (15, 118, 110)
GOLD = (176, 124, 32)
GREY = (90, 96, 110)
CARD = (255, 253, 247)
LEAD_BG = (246, 232, 226)
RULE = (200, 190, 170)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for chunk in text.split("\n"):
        words, cur = chunk.split(" "), ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def para(draw, xy, text, fnt, fill, max_w, leading):
    """Draw wrapped paragraph, return y after the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, xy, text, color=RED):
    f = font(SANS_B, 21)
    draw.text(xy, text, font=f, fill=color)
    return f


def flame(draw, cx, cy, s, color):
    """Small flame motif: outer teardrop + inner teardrop."""
    draw.polygon([(cx, cy - s), (cx + s * 0.7, cy + s * 0.4),
                  (cx + s * 0.35, cy + s * 0.9), (cx - s * 0.35, cy + s * 0.9),
                  (cx - s * 0.7, cy + s * 0.4)], fill=color)
    draw.polygon([(cx, cy - s * 0.25), (cx + s * 0.35, cy + s * 0.55),
                  (cx - s * 0.35, cy + s * 0.55)], fill=(255, 205, 90))


def atom(draw, cx, cy, r, color):
    """Small atom motif: nucleus + two orbit ellipses."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)
    draw.ellipse([cx - r, cy - r * 0.45, cx + r, cy + r * 0.45],
                 outline=color, width=4)
    draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color)


def mountain(draw, cx, cy, s, color):
    """Small mountain / mine motif: two peaks + pick line."""
    draw.polygon([(cx - s, cy + s * 0.7), (cx - s * 0.25, cy - s * 0.7),
                  (cx + s * 0.3, cy + s * 0.7)], fill=color)
    draw.polygon([(cx + s * 0.1, cy + s * 0.7), (cx + s * 0.55, cy - s * 0.2),
                  (cx + s, cy + s * 0.7)], fill=(120, 130, 145))
    draw.line([(cx - s * 0.9, cy + s * 0.9), (cx + s * 0.9, cy + s * 0.9)],
              fill=color, width=4)


def waves(draw, cx, cy, s, color):
    """Small wave motif: three stacked arcs."""
    for i, dy in enumerate((-s * 0.55, 0, s * 0.55)):
        y = cy + dy
        draw.arc([cx - s, y - s * 0.4, cx + s, y + s * 0.4],
                 start=200, end=340, fill=color, width=5)


def scales(draw, cx, cy, s, color):
    """Small scales-of-justice motif for the lead story."""
    draw.line([(cx, cy - s), (cx, cy + s)], fill=color, width=5)
    draw.line([(cx - s, cy - s * 0.55), (cx + s, cy - s * 0.55)],
              fill=color, width=5)
    for sx in (-s, s):
        draw.line([(sx + cx, cy - s * 0.55), (sx + cx, cy - s * 0.1)],
                  fill=color, width=3)
        draw.arc([sx + cx - s * 0.42, cy - s * 0.35, sx + cx + s * 0.42,
                  cy + s * 0.45], start=0, end=180, fill=color, width=4)
    draw.ellipse([cx - 6, cy - s - 8, cx + 6, cy - s + 8], fill=color)
    draw.line([(cx - s * 0.5, cy + s), (cx + s * 0.5, cy + s)],
              fill=color, width=5)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # ---- Masthead -----------------------------------------------------
    d.text((mx, 26), "THE WORLD IN ONE DAY", font=font(SERIF, 62), fill=INK)
    d.line([(mx, 108), (W - mx, 108)], fill=INK, width=4)
    d.rectangle([mx, 120, W - mx, 162], fill=RED)
    d.text((mx + 16, 128), "SATURDAY  •  5 DECEMBER 2026",
           font=font(SANS_B, 26), fill=(255, 255, 255))
    d.text((W - mx - 16, 128), "SIX STORIES, ONE DAY",
           font=font(SANS_B, 26), fill=(255, 255, 255), anchor="ra")

    # ---- Lead story ---------------------------------------------------
    ly, lh = 178, 226
    d.rectangle([mx, ly, W - mx, ly + lh], fill=LEAD_BG,
                outline=RULE, width=2)
    d.text((mx + 22, ly + 16), "UNITED STATES  —  JUSTICE",
           font=font(SANS_B, 21), fill=RED)
    scales(d, W - mx - 78, ly + 118, 52, NAVY)
    head = "First U.S. military firing\nsquad since 1945"
    y = ly + 46
    for line in head.split("\n"):
        d.text((mx + 22, y), line, font=font(SERIF, 46), fill=INK)
        y += 54
    para(d, (mx + 22, ly + 160),
         "Fort Hood gunman Nidal Hasan is executed in Texas — the "
         "military's first execution in 65 years.",
         font(SANS, 23), INK, 700, 31)

    # ---- Four story cards ---------------------------------------------
    cards = [
        ("CHINA  —  DISASTER", "Tunnel fire kills 26 in China",
         "A truck fire in a Fujian highway tunnel kills at least 26 people.",
         flame, RED),
        ("RUSSIA  —  DISASTER", "Blast at Russia's nuclear centre",
         "An explosion at the Sarov nuclear research centre kills five people.",
         atom, NAVY),
        ("PAKISTAN  —  CONFLICT", "Gunmen seize 30 hostages at mine",
         "Baloch separatists kill nine in an attack on the Reko Diq copper-gold mine.",
         mountain, GOLD),
        ("GAZA  —  HUMANITARIAN", "Storms flood 22,000 tents in Gaza",
         "Heavy rain swamps camps sheltering 1.4 million people; meningitis cases rise.",
         waves, TEAL),
    ]
    gx, gy = mx, 412
    cw, ch, gap = 466, 176, 20
    for i, (kick, head, body, motif, color) in enumerate(cards):
        x = gx + (i % 2) * (cw + gap)
        yy = gy + (i // 2) * (ch + gap)
        d.rectangle([x, yy, x + cw, yy + ch], fill=CARD, outline=RULE, width=2)
        d.rectangle([x, yy, x + cw, yy + 8], fill=color)
        motif(d, x + cw - 46, yy + 42, 26, color)
        d.text((x + 18, yy + 22), kick, font=font(SANS_B, 19), fill=color)
        para(d, (x + 18, yy + 50), head, font(SANS_B, 29), INK, cw - 110, 34)
        para(d, (x + 18, yy + 124), body, font(SANS, 20), (52, 58, 74),
             cw - 36, 25)

    # ---- Space strip ----------------------------------------------------
    sy = 800
    d.rectangle([mx, sy, W - mx, sy + 112], fill=NAVY)
    d.text((mx + 22, sy + 12), "SPACE  —  SCIENCE",
           font=font(SANS_B, 20), fill=(255, 205, 90))
    d.text((mx + 22, sy + 40), "China samples asteroid 2016 HO3",
           font=font(SERIF, 32), fill=(255, 255, 255))
    d.text((mx + 22, sy + 80),
           "Tianwen-2 touches Kamo'oalewa, the smallest body ever "
           "sampled; samples return in 2027.",
           font=font(SANS, 19), fill=(220, 228, 240))

    # ---- Ticker ---------------------------------------------------------
    ty = 926
    d.line([(mx, ty), (W - mx, ty)], fill=RULE, width=2)
    ticker = ("GAMBIA VOTES  •  JOBS FLAT, UNEMPLOYMENT 4.0%  •  "
              "F-16 DOWN NEAR HORMUZ, PILOT RESCUED  •  NASDAQ -2.4%")
    tsize = 19
    while tsize > 13:
        tf = font(SANS_B, tsize)
        if d.textlength(ticker, font=tf) <= W - 2 * mx - 8:
            break
        tsize -= 1
    d.text((W // 2, ty + 12), ticker, font=tf, fill=INK, anchor="ma")

    # ---- Footer ---------------------------------------------------------
    d.line([(mx, 970), (W - mx, 970)], fill=RULE, width=2)
    d.text((mx, 980), "Sources: AP · Reuters · TRT World · UN OCHA · "
           "U.S. Bureau of Labor Statistics — 5 December 2026",
           font=font(SANS, 17), fill=GREY)
    d.text((W - mx, 972), "make.fun", font=font(SANS_B, 17), fill=GREY,
           anchor="ra")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
