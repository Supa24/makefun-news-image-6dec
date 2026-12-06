#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed text, layout, palette and system fonts; no clock,
no randomness, no network. Run at build time to produce entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 228)
CARD = (255, 253, 247)
INK = (20, 20, 22)
MUTED = (74, 70, 62)
RED = (176, 32, 26)
NAVY = (24, 52, 92)
TEAL = (0, 105, 100)
AMBER = (176, 106, 0)
PLUM = (104, 42, 92)
GREEN = (42, 110, 52)
SLATE = (62, 74, 92)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, box, colour, kicker, headline, body, badge):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=(205, 196, 175), width=2)
    draw.rectangle((x0, y0, x1, y0 + 7), fill=colour)
    # badge disc, top-right
    r = 21
    cx, cy = x1 - 34, y0 + 38
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=colour)
    bf = font(SANS_B, 17 if len(badge) <= 2 else 13)
    tw = draw.textlength(badge, font=bf)
    draw.text((cx - tw / 2, cy - 11), badge, font=bf, fill=(255, 255, 255))
    draw.text((x0 + 14, y0 + 14), kicker, font=font(SANS_B, 14), fill=colour)
    y = text_block(draw, (x0 + 14, y0 + 34), headline, font(SANS_B, 22),
                   INK, x1 - x0 - 78, 25)
    text_block(draw, (x0 + 14, y + 3), body, font(SANS, 15), MUTED,
               x1 - x0 - 28, 18)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # page margin

    # ---- masthead ----
    d.text((m, 16), "ONE DAY  ·  ONE PAGE  ·  THE WORLD'S NEWS",
           font=font(SANS_B, 15), fill=MUTED)
    d.text((W - m - d.textlength("EST. TODAY", font=font(SANS_B, 15)), 16),
           "EST. TODAY", font=font(SANS_B, 15), fill=MUTED)
    title = "THE WORLD"
    tf = font(SERIF_B, 68)
    d.text(((W - d.textlength(title, font=tf)) / 2, 34), title, font=tf, fill=INK)
    d.rectangle((m, 108, W - m, 142), fill=RED)
    date = "SUNDAY 6 DECEMBER 2026"
    df = font(SANS_B, 25)
    d.text(((W - d.textlength(date, font=df)) / 2, 113), date, font=df,
           fill=(255, 255, 255))

    # ---- lead story ----
    lead = (m, 150, W - m, 316)
    d.rounded_rectangle(lead, radius=10, fill=(26, 26, 30))
    d.text((m + 18, 162), "LEAD STORY  ·  UNITED STATES — FORT HOOD, TEXAS",
           font=font(SANS_B, 16), fill=(255, 196, 120))
    d.text((m + 18, 186), "HASAN EXECUTED", font=font(SANS_B, 47),
           fill=(255, 255, 255))
    d.text((m + 18, 236), "BY FIRING SQUAD", font=font(SANS_B, 47),
           fill=(255, 214, 90))
    text_block(d, (m + 18, 290),
               "Former Maj. Nidal Hasan pronounced dead 1:17 p.m. CST Saturday.",
               font(SANS, 17), (235, 232, 222), 560, 21)
    stats = [("13", "killed in\n2009"), ("32", "wounded\nin 2009"),
             ("1961", "first U.S. military\nexecution since")]
    sx = 640
    for i, (num, label) in enumerate(stats):
        x = sx + i * 118
        d.text((x, 180), num, font=font(SANS_B, 38), fill=(255, 214, 90))
        for j, ln in enumerate(label.split("\n")):
            d.text((x, 226 + j * 18), ln, font=font(SANS, 15),
                   fill=(235, 232, 222))
    d.text((640, 272), "First by firing squad since 1945.",
           font=font(SANS_B, 16), fill=(255, 255, 255))
    d.text((640, 293), "~55 victims & family witnessed.",
           font=font(SANS, 15), fill=(235, 232, 222))

    # ---- story grid: 3 + 3 + 3, then 2 wide ----
    stories = [
        (NAVY, "PAKISTAN · BALOCHISTAN", "MINE SIEGE ENDS: 8 HOSTAGES DEAD",
         "Reko Diq mine: all 7 gunmen killed, 1 soldier died, 14 wounded; "
         "1,000+ evacuated. BLF claimed attack.", "8"),
        (TEAL, "MIDDLE EAST · HORMUZ", "GUTERRES FLOATS HORMUZ DEAL",
         "Iran reopens strait if U.S. accepts inspected enrichment "
         "(3.75% cited). Iran claims F-16 friendly fire; U.S. probing.", "UN"),
        (RED, "CHINA · FUJIAN", "TUNNEL FIRE KILLS 26",
         "A truck caught fire in an expressway tunnel in eastern China; "
         "state media reported Saturday.", "26"),
        (PLUM, "NIGERIA · PLATEAU", "AT LEAST 30 KILLED IN ATTACKS",
         "Armed men hit Barkin Ladi Thu–Fri; homes and churches burned, "
         "thousands fled.", "30+"),
        (AMBER, "MARKETS · CRYPTO", "BITCOIN BELOW $42,000",
         "Lowest since early 2024; ~$3.6–3.9bn leveraged bets liquidated "
         "in 24h. ETF outflows.", "$"),
        (SLATE, "CHINA · SPACE", "SATELLITE FIRED AT A MISSILE",
         "Reuters: orbiting satellite fired a projectile at a "
         "ground-launched missile in late Oct. — first publicly known.", "1ST"),
        (GREEN, "USA · ARIZONA", "TSMC BREAKS GROUND: 5TH FAB",
         "Phoenix, Trump attending; part of $265bn plan — 40,000 "
         "construction + 18,000 jobs cited.", "5"),
        (TEAL, "GAMBIA · ELECTION", "BARROW AHEAD IN EARLY RETURNS",
         "3rd-term bid vs 6 challengers; ~38% on ~7.5% counted "
         "(unofficial). Results due Sunday.", "38%"),
        (NAVY, "TECH · NVIDIA", "NVIDIA DELAYS 10-Q FILING",
         "Discloses significant internal-control weaknesses; reviewing "
         "Taiwan shipments.", "10-Q"),
    ]
    top, row_h, gap = 324, 140, 8
    col_w = (W - 2 * m - 2 * gap) // 3
    for i, (colour, kicker, head, body, badge) in enumerate(stories):
        r, c = divmod(i, 3)
        x0 = m + c * (col_w + gap)
        y0 = top + r * (row_h + gap)
        panel(d, (x0, y0, x0 + col_w, y0 + row_h), colour, kicker, head, body, badge)

    wide_y = top + 3 * (row_h + gap)
    wide_w = (W - 2 * m - gap) // 2
    panel(d, (m, wide_y, m + wide_w, wide_y + row_h), PLUM,
          "USA · COURTS", "MANGIONE: “NOT A HERO”",
          "Luigi Mangione, who admitted killing UnitedHealthcare CEO Brian "
          "Thompson, asks for a sentence capped at 25 years; prosecutors "
          "seek life.", "25")
    panel(d, (m + wide_w + gap, wide_y, W - m, wide_y + row_h), SLATE,
          "EUROPE · ENGLISH CHANNEL", "3 DIE IN CHANNEL CROSSINGS",
          "Including an 11-year-old girl, over two days of small-boat "
          "crossings; 2 men were found dead in Dover on Saturday.", "3")

    # ---- ticker ----
    ty = wide_y + row_h + 10
    d.rectangle((m, ty, W - m, H - 18), fill=INK)
    d.text((m + 14, ty + 7), "ALSO TODAY", font=font(SANS_B, 15),
           fill=(255, 214, 90))
    text_block(d, (m + 14, ty + 29),
               "Mike Waltz named White House press secretary from Jan 1  ·  "
               "Lagarde to chair WEF  ·  Tianwen-2 sampled asteroid 2016 HO3  ·  "
               "U.S. stocks to trade 23h/day  ·  23 migrants dead off Tunisia  ·  "
               "John Bolton: 6 months + $2.25m  ·  Kyiv strikes killed 2",
               font(SANS, 15), (240, 238, 230), W - 2 * m - 28, 19)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
