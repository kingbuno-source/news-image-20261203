#!/usr/bin/env python3
"""Draw the 3 December 2026 front page: 1024x1024, Pillow, deterministic.

Every story on this page happened, or was first reported, on Thursday
3 December 2026. Six verified leads, two ALSO items, a stat strip, a
DAY IN NUMBERS box and a DATE CHECK footer naming what was excluded
and why. No network, no randomness without a fixed seed.

Layout is bottom-up inside each box (source line pinned to the box
floor, WHY above it, deck above that, headline above that) so text
can never overlap the box edge or the source line.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 24                       # page margin
CW = W - 2 * M               # content width: 976
PAPER = (247, 242, 233)
INK = (20, 20, 20)
GREY = (107, 107, 107)
RED = (179, 38, 30)
NAVY = (20, 33, 61)
GOLD = (255, 200, 120)

F = "/usr/share/fonts/truetype/liberation/"
SERIF_B = F + "LiberationSerif-Bold.ttf"
SANS_B = F + "LiberationSans-Bold.ttf"
SANS = F + "LiberationSans-Regular.ttf"
SANS_I = F + "LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap by measured pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, leading, fill=INK):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def lead_box(d, x, y, w, h, num, region, place, headline, deck, why, source,
             head_size=21):
    """Bottom-up box: source pinned to the floor, WHY above it, deck
    above that, headline above that. Returns the headline top y."""
    d.rectangle([x, y, x + w, y + h], outline=(180, 172, 156), width=1)
    d.rectangle([x, y, x + w, y + 3], fill=RED)
    ix = x + 14
    iw = w - 28
    d.text((ix, y + 10), f"{num} · {region} · {place}",
           font=font(SANS_B, 12), fill=RED)
    # source line, pinned to the floor
    src_y = y + h - 18
    d.text((ix, src_y), source, font=font(SANS_B, 10), fill=GREY)
    # WHY, inline label, above the source line
    why_lines = wrap(d, "WHY: " + why, font(SANS_I, 12), iw)
    why_y = src_y - 6 - 15 * len(why_lines)
    for i, line in enumerate(why_lines):
        if i == 0:
            d.text((ix, why_y), "WHY: ", font=font(SANS_B, 12), fill=RED)
            d.text((ix + d.textlength("WHY: ", font=font(SANS_B, 12)),
                    why_y), line[len("WHY: "):], font=font(SANS_I, 12),
                   fill=INK)
        else:
            d.text((ix, why_y + 15 * i), line, font=font(SANS_I, 12),
                   fill=INK)
    # deck, above WHY
    deck_lines = wrap(d, deck, font(SANS, 13), iw)
    deck_y = why_y - 6 - 17 * len(deck_lines)
    draw_lines(d, ix, deck_y, deck_lines, font(SANS, 13), 17)
    # headline, above the deck
    head_lines = wrap(d, headline, font(SERIF_B, head_size), iw)
    head_y = deck_y - 4 - (head_size + 4) * len(head_lines)
    draw_lines(d, ix, head_y, head_lines, font(SERIF_B, head_size),
               head_size + 4)
    return head_y


def hero_scene(img, d, x, y, w, h):
    """Night sky over Olaya, Riyadh: tower left, interception flash
    top-right, missile trail, debris, big 4 INJURED."""
    rng = random.Random(20261203)
    sky = Image.new("RGB", (w, h), NAVY)
    sd = ImageDraw.Draw(sky)
    for i in range(h):  # gentle vertical gradient, darker at top
        shade = int(20 + 14 * (i / h))
        sd.line([(0, i), (w, i)], fill=(shade, shade + 13, shade + 41))
    for _ in range(60):  # stars
        sx, sy = rng.randrange(w), rng.randrange(int(h * 0.55))
        sd.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    # office tower silhouette, left
    tx, tw = 24, 92
    sd.rectangle([tx, 70, tx + tw, h], fill=(10, 14, 26))
    sd.rectangle([tx - 6, 62, tx + tw + 6, 70], fill=(10, 14, 26))
    sd.rectangle([tx + tw // 2 - 2, 48, tx + tw // 2 + 2, 62],
                 fill=(10, 14, 26))
    for r in range(9):  # lit windows
        for c in range(4):
            if rng.random() < 0.55:
                wx = tx + 8 + c * (tw // 4)
                wy = 78 + r * 14
                sd.rectangle([wx, wy, wx + 7, wy + 8], fill=(233, 196, 90))
    # interception flash, top-right, and the missile trail
    fx, fy = 360, 42
    for r, col in ((40, (255, 190, 90)), (26, (255, 220, 140)),
                   (14, (255, 240, 200))):
        sd.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)
    sd.line([(fx, fy), (230, 120)], fill=(255, 255, 255), width=4)
    sd.line([(fx, fy), (230, 120)], fill=(255, 200, 120), width=2)
    for _ in range(10):  # falling debris, right column and low middle
        dx = rng.choice([rng.randrange(340, 408), rng.randrange(240, 320)])
        dy = rng.randrange(100, 192) if dx > 330 else rng.randrange(165, 192)
        sd.ellipse([dx, dy, dx + 4, dy + 4], fill=(255, 150, 60))
    img.paste(sky, (x, y))
    d.text((x + 14, y + 10), "OLAYA DISTRICT, RIYADH · 01:59 LOCAL",
           font=font(SANS_B, 11), fill=(240, 240, 240))
    d.text((x + 130, y + 96), "4", font=font(SERIF_B, 96),
           fill=(255, 255, 255))
    d.text((x + 212, y + 124), "INJURED", font=font(SANS_B, 26), fill=GOLD)
    d.text((x + 212, y + 156), "2 Saudi · 2 Egyptian", font=font(SANS, 14),
           fill=(230, 230, 230))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ---------------------------------------------------
    d.line([(M, 16), (W - M, 16)], fill=RED, width=4)
    d.text((M, 22), "THE WORLD IN ONE IMAGE",
           font=font(SERIF_B, 58), fill=INK)
    d.text((M, 84), "THURSDAY 3 DECEMBER 2026",
           font=font(SANS_B, 20), fill=INK)
    d.text((W - M - d.textlength("6 LEADS · 2 ALSO · 5 REGIONS",
                                 font=font(SANS_B, 13)), 90),
           "6 LEADS · 2 ALSO · 5 REGIONS", font=font(SANS_B, 13), fill=GREY)
    d.line([(M, 106), (W - M, 106)], fill=INK, width=2)

    # ---- stat strip --------------------------------------------------
    sy = 112
    d.rectangle([M, sy, W - M, sy + 36], fill=NAVY)
    stats = [("4", "INJURED IN RIYADH"),
             ("1,000 → 70", "STATE FIRMS, INDONESIA"),
             ("33%", "WOMEN'S QUOTA VOTE"),
             ("50.9", "JAPAN SERVICES PMI"),
             ("6TH DAY", "OF ASIAN GAINS"),
             ("91.3%", "FED-HIKE ODDS")]
    seg = CW / len(stats)
    for i, (num, lab) in enumerate(stats):
        cx = M + i * seg + 10
        d.text((cx, sy + 4), num, font=font(SERIF_B, 19),
               fill=(255, 255, 255))
        d.text((cx, sy + 25), lab, font=font(SANS_B, 9),
               fill=(200, 205, 220))

    # ---- region chips ------------------------------------------------
    cy = 154
    chips = ["MIDDLE EAST 1", "SE ASIA 1", "S. ASIA 2", "E. ASIA 1",
             "WORLD 1", "ALSO 2"]
    cx = M
    for c in chips:
        fnt = font(SANS_B, 11)
        tw = d.textlength(c, font=fnt)
        d.rounded_rectangle([cx, cy, cx + tw + 18, cy + 20], radius=10,
                            outline=GREY, width=1)
        d.text((cx + 9, cy + 4), c, font=fnt, fill=INK)
        cx += tw + 28
    note = "Every story happened, or was first reported, on 3 Dec 2026."
    d.text((W - M - d.textlength(note, font=font(SANS_I, 11)), cy + 4),
           note, font=font(SANS_I, 11), fill=GREY)

    # ---- hero: lead 1, Riyadh ----------------------------------------
    hy = 182
    hh = 206
    d.rectangle([M, hy, W - M, hy + hh], outline=(180, 172, 156), width=1)
    hero_scene(img, d, M + 1, hy + 1, 420, hh - 2)
    hx = M + 436
    hw = W - M - hx - 14
    d.text((hx, hy + 10), "1 · MIDDLE EAST · RIYADH, SAUDI ARABIA",
           font=font(SANS_B, 12), fill=RED)
    src_y = hy + hh - 18
    d.text((hx, src_y), "SOURCE: REUTERS · SAUDI CIVIL DEFENSE — CONFIRMED",
           font=font(SANS_B, 10), fill=GREY)
    why_lines = wrap(d, "WHY: First Houthi strike to wound people in the "
                        "Saudi capital — the missile was stopped, the "
                        "debris was not.", font(SANS_I, 12), hw)
    why_y = src_y - 6 - 15 * len(why_lines)
    for i, line in enumerate(why_lines):
        if i == 0:
            d.text((hx, why_y), "WHY: ", font=font(SANS_B, 12), fill=RED)
            d.text((hx + d.textlength("WHY: ", font=font(SANS_B, 12)),
                    why_y), line[len("WHY: "):], font=font(SANS_I, 12),
                   fill=INK)
        else:
            d.text((hx, why_y + 15 * i), line, font=font(SANS_I, 12),
                   fill=INK)
    deck_lines = wrap(d, "Air defences intercepted a Houthi cruise missile "
                         "at 01:59 local. Falling debris struck a tower in "
                         "the Olaya district — two Saudis and two Egyptians "
                         "were hurt, minor to moderate injuries.",
                      font(SANS, 13), hw)
    deck_y = why_y - 6 - 17 * len(deck_lines)
    draw_lines(d, hx, deck_y, deck_lines, font(SANS, 13), 17)
    head_lines = wrap(d, "HOUTHI MISSILE DOWN OVER RIYADH; DEBRIS HITS "
                         "OFFICE TOWER", font(SERIF_B, 27), hw)
    head_y = deck_y - 4 - 31 * len(head_lines)
    draw_lines(d, hx, head_y, head_lines, font(SERIF_B, 27), 31)

    # ---- rows A and B: leads 2-5 --------------------------------------
    bw = (CW - 12) // 2
    lead_box(d, M, 396, bw, 188, "2", "SOUTHEAST ASIA", "JAKARTA",
             "INDONESIA TO CUT STATE FIRMS FROM 1,000 TO 70 BY 2027",
             "Prabowo told an investment forum Danantara will dissolve "
             "about 1,000 state-owned firms — about 400 of 1,074 already "
             "gone. The fund manages about $1 trillion in state assets.",
             "The biggest state-sector shake-up in Indonesia's history.",
             "SOURCE: REUTERS — CONFIRMED")
    lead_box(d, M + bw + 12, 396, bw, 188, "3", "SOUTH ASIA", "NEW DELHI",
             "INDIA'S QUOTA VOTE DUE TODAY AFTER 16-HOUR NIGHT DEBATE",
             "Rajya Sabha adjourned at 02:04 after debating bills to "
             "redraw constituencies and reserve a third of seats for "
             "women. The government holds 175 of 244 votes; 163 are "
             "needed.",
             "Decides a 33% women's quota and a parliament up to half as "
             "big again before the 2029 election.",
             "SOURCE: IANS / PTI — CONFIRMED")
    lead_box(d, M, 592, bw, 188, "4", "SOUTH ASIA", "BENGALURU",
             "WALMART NAMES ROHIT BHAGAT AS FLIPKART CEO",
             "Bloomberg News reports the appointment at India's largest "
             "online retailer.",
             "A new chief for India's biggest online store.",
             "SOURCE: BLOOMBERG (VIA REUTERS) — CONFIRMED")
    lead_box(d, M + bw + 12, 592, bw, 188, "5", "EAST ASIA", "TOKYO",
             "JAPAN SERVICES PMI 50.9 — A SIX-MONTH LOW",
             "The S&P Global services index eased from 51.7 in October; "
             "business confidence fell to its lowest since the early days "
             "of Covid. The composite index slipped to 51.7.",
             "Japan's services engine is stalling while costs stay high.",
             "SOURCE: S&P GLOBAL (VIA REUTERS) — CONFIRMED")

    # ---- lead 6: markets, full width ----------------------------------
    my = 788
    mh = 80
    d.rectangle([M, my, W - M, my + mh], outline=(180, 172, 156), width=1)
    d.rectangle([M, my, W - M, my + 3], fill=RED)
    d.text((M + 14, my + 8), "6 · WORLD · MARKETS",
           font=font(SANS_B, 12), fill=RED)
    d.text((M + 14, my + 26),
           "ASIAN SHARES RISE FOR A SIXTH STRAIGHT DAY AS FED-HIKE BETS CLIMB",
           font=font(SERIF_B, 20), fill=INK)
    draw_lines(d, M + 14, my + 52,
               wrap(d, "MSCI Asia +0.2%, Kospi +0.8%, Nikkei +0.5%. "
                       "Traders price a 91.3% chance of a Fed hike on "
                       "9 December; Brent $95.33; dollar 104.92, highest "
                       "since March 2025. WHY: the rally is fading as "
                       "rate-hike bets rise.",
                    font(SANS, 12), CW - 28), font(SANS, 12), 14)

    # ---- bottom: ALSO + DAY IN NUMBERS --------------------------------
    by = 876
    bh = 88
    d.rectangle([M, by, M + 536, by + bh], outline=(180, 172, 156), width=1)
    d.text((M + 14, by + 8), "ALSO · 3 DECEMBER",
           font=font(SANS_B, 13), fill=RED)
    draw_lines(d, M + 14, by + 28,
               wrap(d, "BEIJING — Kim Jong Un wraps up his first state "
                       "visit to China and heads home today "
                       "(visit 1–3 Dec).", font(SANS, 12), 508),
               font(SANS, 12), 14)
    draw_lines(d, M + 14, by + 58,
               wrap(d, "WORLD — 3 December is the UN International Day of "
                       "Persons with Disabilities.", font(SANS, 12), 508),
               font(SANS, 12), 14)
    nx = M + 548
    nw = W - M - nx
    d.rectangle([nx, by, W - M, by + bh], fill=NAVY)
    d.text((nx + 14, by + 8), "DAY IN NUMBERS",
           font=font(SANS_B, 13), fill=(255, 200, 120))
    nums = [("4", "injured, Riyadh"), ("1,000", "firms to close"),
            ("70", "firms left"), ("33%", "women's quota"),
            ("50.9", "Japan PMI"), ("91.3%", "Fed-hike odds")]
    for i, (num, lab) in enumerate(nums):
        col, row = i % 3, i // 3
        cx = nx + 14 + col * (nw // 3)
        cy2 = by + 26 + row * 30
        d.text((cx, cy2), num, font=font(SERIF_B, 19),
               fill=(255, 255, 255))
        d.text((cx, cy2 + 20), lab, font=font(SANS, 10),
               fill=(200, 205, 220))

    # ---- DATE CHECK footer ---------------------------------------------
    fy = 976
    d.line([(M, 970), (W - M, 970)], fill=INK, width=1)
    draw_lines(d, M, fy,
               wrap(d, "DATE CHECK — NOT 3 DECEMBER: Kyiv strikes & German "
                       "embassy damaged (2 Dec) · Mauritania boat, 224 dead "
                       "(1 Dec) · Buffett dies at 96 (1 Dec) · Trump $1.5tn "
                       "defence demand (2 Dec) · Epstein bill passes Senate "
                       "(2 Dec) · Papua unrest, 17 killed (2 Dec) · Nobel "
                       "committee chief ousted (2 Dec) · Chess Game 7 draw "
                       "(2 Dec) · Gaza floods (2 Dec) · Barcelona fire, "
                       "4 dead (2 Dec) · Russia petrol output −24% "
                       "(2 Dec) · UAE quits Sudan Quad (2 Dec).  NOT YET: "
                       "Rajya Sabha vote result · Chess Game 8 (15:00 CET) "
                       "· Europa League results · NATO day-2 outcome — "
                       "later on 3 Dec.",
                    font(SANS, 10), CW), font(SANS, 10), 13)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
