"""Build the refreshed 5 Dec 2026 news collage (entry.png), deterministic.

Same layout as the morning draft: red header, 8 cards (2 cols x 4 rows),
dark navy background. Text is drawn with DejaVu Sans; output is 1024x1024 PNG.
Run: python3 build_image.py  (writes entry.png in this directory)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (15, 17, 38)
CARD_BG = (26, 29, 58)
HEADER_RED = (206, 32, 32)
WHITE = (255, 255, 255)
FOOTER_GRAY = (140, 145, 175)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

CARDS = [
    ("FUJIAN TUNNEL FIRE", (206, 32, 32),
     "Truck fire in a Fujian expressway tunnel kills 26; driver arrested."),
    ("SAROV BLAST", (230, 126, 34),
     "5 dead in explosion at Russia's largest nuclear research centre. Officials: no radiation risk."),
    ("REKO DIQ HOSTAGES", (39, 174, 96),
     "Militants kill 5 and take 30 hostages at a Pakistan copper-gold mine; Australians among them."),
    ("F-16 DOWN", (142, 68, 173),
     "US fighter crashes near the Strait of Hormuz; pilot rescued. US strikes reported on Iran's Qeshm Island."),
    ("KYIV UNDER FIRE", (41, 128, 185),
     "Russian strikes kill 4 in Kyiv; Doha Forum hears 1.6M Russian casualties since 2022."),
    ("FORT HOOD EXECUTION", (26, 188, 156),
     "Nidal Hasan executed by firing squad \u2014 first US military execution in 65 years."),
    ("MARKETS TUMBLE", (183, 149, 11),
     "Post-quantum panic hits tech; Nasdaq -2.4%, S&P -1.5%. Nvidia delays its 10-Q filing."),
    ("ASTEROID SAMPLED", (91, 91, 214),
     "China's Tianwen-2 samples asteroid Kamoalewa \u2014 smallest body ever sampled. Samples due 2027."),
]


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header band
    d.rectangle([0, 0, W, 148], fill=HEADER_RED)
    f_title = ImageFont.truetype(FONT_BOLD, 64)
    f_sub = ImageFont.truetype(FONT_REG, 26)
    d.text((36, 22), "5 DECEMBER 2026", font=f_title, fill=WHITE)
    d.text((36, 100), "THE WORLD IN ONE IMAGE  \u00b7  WORLD NEWS, 5 DEC 2026",
           font=f_sub, fill=(255, 220, 220))

    # Cards: 2 cols x 4 rows
    gx, gy = 16, 16
    cw = (W - 3 * gx) // 2
    top, bottom = 164, 976
    ch = (bottom - top - 3 * gy) // 4
    f_head = ImageFont.truetype(FONT_BOLD, 27)
    f_body = ImageFont.truetype(FONT_REG, 24)

    for i, (title, color, body) in enumerate(CARDS):
        col, row = i % 2, i // 2
        x0 = gx + col * (cw + gx)
        y0 = top + row * (ch + gy)
        x1, y1 = x0 + cw, y0 + ch
        rounded(d, [x0, y0, x1, y1], 14, fill=CARD_BG, outline=color, width=3)
        # header strip (clipped look: rounded top only via rectangle + cover)
        d.rounded_rectangle([x0, y0, x1, y0 + 48], radius=14, fill=color)
        d.rectangle([x0, y0 + 34, x1, y0 + 48], fill=color)
        d.text((x0 + 16, y0 + 9), title, font=f_head, fill=WHITE)
        lines = wrap(d, body, f_body, cw - 32)
        ly = y0 + 60
        for ln in lines[:4]:
            d.text((x0 + 16, ly), ln, font=f_body, fill=WHITE)
            ly += 32

    f_foot = ImageFont.truetype(FONT_REG, 20)
    d.text((36, 988), "FULL-DAY HEADLINES  \u00b7  5 DEC 2026  \u00b7  SOURCES: REUTERS / AP / BBC / KYODO / HORIZON",
           font=f_foot, fill=FOOTER_GRAY)

    out = "entry.png"
    img.save(out, "PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()
