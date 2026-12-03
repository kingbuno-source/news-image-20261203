#!/usr/bin/env python3
"""Draw the v2 front page for Thursday 3 December 2026 (make.fun
news-image-20261203). Python 3 + Pillow, no network, seeded randomness
only. Writes entry.png (1024x1024) next to this file.

Layout (1024x1024): masthead -> stat strip (6 big numbers) -> hero
(Kyiv, double-wide, drawn scene with its numbers) + 2 stacked leads
-> 3-column grid of 11 more dated leads + a music slot -> day timeline
-> ALSO strip -> footer with date notes and sources.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

random.seed(20261203)

W, H = 1024, 1024
OUT = Path(__file__).resolve().parent / "entry.png"

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
DARK = (24, 28, 44)
GREY = (96, 96, 96)
LINE = (180, 175, 160)
CARD = (255, 253, 247)

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def card(draw, x, y, w, h, kicker, date_tag, head, body, why):
    """One dated story slot: kicker + date, headline, body, WHY line.
    Argument order matches the LEADS tuples: (city, date, head, body, why)."""
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 3], fill=RED)
    pad = 9
    cx = x + pad
    cw = w - 2 * pad
    f_kick = font(FB, 11)
    f_head = font(FB, 15)
    f_body = font(F, 11)
    f_why = font(F, 10)
    draw.text((cx, y + 8), kicker, font=f_kick, fill=RED)
    tw = draw.textlength(date_tag, font=f_kick)
    draw.text((x + w - pad - tw, y + 8), date_tag, font=f_kick, fill=GREY)
    yy = y + 27
    hl = wrap(draw, head, f_head, cw)
    yy = text_block(draw, cx, yy, hl[:2], f_head, INK, 18)
    yy += 2
    wl = wrap(draw, "WHY: " + why, f_why, cw)
    why_y = y + h - 15
    text_block(draw, cx, why_y, wl[:1], f_why, (110, 60, 10), 13)
    # body gets only the room left above the WHY line, so it can never
    # collide with it however long the headline runs.
    max_body = max(0, (why_y - 4 - yy) // 14)
    bl = wrap(draw, body, f_body, cw)
    text_block(draw, cx, yy, bl[:max_body], f_body, (52, 52, 52), 14)
    return y + h


# ---------------------------------------------------------------- leads
# (city, date tag, headline, body, why) — every number verified 3 Dec.
LEADS = [
    ("RIYADH", "3 DEC",
     "Houthi missile down over Riyadh; debris hits office tower",
     "Cruise missile intercepted 01:59 local; debris hit an Olaya tower; "
     "4 injured, 2 Saudi, 2 Egyptian, minor to moderate.",
     "A strike on the Saudi capital raises Gulf war risk."),
    ("BRUSSELS", "2 DEC",
     "NATO split: no deal on shooting down Russian missiles",
     "Foreign ministers reach no consensus; Rubio warns the war risks "
     "spreading beyond Ukraine; allies call Russia a long-term threat.",
     "The alliance's red line on Ukraine is still undecided."),
    ("NEW DELHI", "3 DEC",
     "India passes quota bill 177-65; Lok Sabha to grow to 850",
     "Rajya Sabha passes delimitation + women's quota after a 16-hour "
     "debate; 33% of seats reserved for women from 2029.",
     "Reshapes Indian politics; states must still ratify."),
    ("JAKARTA", "3 DEC",
     "Indonesia to cut state firms from 1,000 to 70 by 2027",
     "Prabowo: Danantara will dissolve ~1,000 firms; ~400 of 1,074 "
     "already gone; the fund manages about $1 trillion.",
     "The biggest state sell-off in Asia in a generation."),
    ("NEPAL", "3 DEC",
     "Nepal flood toll nearly doubles to 5,366",
     "Thousands missing in the August floods are declared dead, "
     "lifting the toll to 5,366 in the revised count.",
     "One of 2026's deadliest disasters, still being counted."),
    ("MAURITANIA", "1 DEC",
     "Migrant boat sinks off Mauritania; 100+ feared dead",
     "A boat carrying migrants went down off the Mauritanian coast; "
     "more than 100 people are feared dead.",
     "The Atlantic route to Europe keeps claiming lives."),
    ("TOKYO", "3 DEC",
     "Japan services PMI 50.9, a six-month low",
     "Services growth eased from 51.7; business confidence is the "
     "lowest since early Covid; composite index 51.7.",
     "Japan's recovery is losing steam as costs bite."),
    ("MARKETS", "3 DEC",
     "Asian shares rise a 6th day; Fed-hike odds hit 91.3%",
     "MSCI Asia +0.2%, Kospi +0.8%, Nikkei +0.5%; Brent $95.33; "
     "dollar index 104.92, highest since March 2025.",
     "Markets now expect a Fed hike on 9 December."),
    ("BEIJING", "3 DEC",
     "Kim Jong Un ends first state visit to China, heads home",
     "North Korea's leader wraps up his 1-3 Dec visit to Beijing and "
     "returns home on Thursday, Seoul's NIS says.",
     "Pyongyang-Beijing ties back on show after years apart."),
    ("JERUSALEM", "3 DEC",
     "Eisenkot back on track to unseat Netanyahu",
     "PM-elect Gadi Eisenkot's path clears after allied lawmakers "
     "break with their leader's rejection of an Arab-backed coalition.",
     "Israel's next government may rest on Arab factions."),
    ("WASHINGTON", "2 DEC",
     "Congress passes Epstein Files Act II; goes to Trump",
     "Senate passes it unanimously, House 419-4; the bill now goes "
     "to President Trump to sign into law.",
     "The files' release is now one signature away."),
    ("OTTAWA", "3 DEC",
     "Canada takes export-permit system offline after AI cyberattack",
     "Ottawa pulls its NEXCOL export-permit system offline after an "
     "AI-driven cyberattack hit the platform.",
     "A state system taken down by an AI-powered attack."),
    ("BENGALURU", "3 DEC",
     "Walmart names Rohit Bhagat as Flipkart CEO",
     "Bloomberg reports Walmart has picked Rohit Bhagat to run "
     "Flipkart, India's largest online retailer.",
     "A new boss for India's biggest e-commerce prize."),
]

STATS = [
    ("25", "killed in Kyiv strikes"),
    ("90+", "injured across Ukraine"),
    ("177-65", "India quota vote"),
    ("5,366", "Nepal flood dead"),
    ("91.3%", "odds of a Fed hike"),
    ("1,000-70", "Indonesia state firms"),
]

TIMELINE = [
    ("01:59", "Houthi missile intercepted over Riyadh"),
    ("00:11 UTC", "BBC confirms Kyiv toll: 25 killed, 90+ hurt"),
    ("05:13 UTC", "Jakarta unveils 1,000-to-70 state-firm plan"),
    ("DAY", "Rajya Sabha passes quota bill 177-65"),
    ("DAY", "Asian shares rise a 6th straight day"),
    ("EVE", "Kim Jong Un heads home from Beijing"),
]

ALSO = ("ALSO:  UN warns of famine risk in the Horn of Africa (Sudan, "
        "South Sudan, Somalia) — $2.8bn gap  •  Houthi drone strike kills "
        "4 children in Yemen  •  Spotify Wrapped: Bad Bunny tops 2026, "
        "a record 5th time  •  Bitcoin falls to a two-year low  •  "
        "3 Dec: UN Day of Persons with Disabilities, 20th anniversary.")


def draw_hero(draw):
    """Kyiv hero: night scene with explosions, headline, key numbers."""
    x, y, w, h = 16, 150, 648, 208
    draw.rectangle([x, y, x + w, y + h], fill=DARK, outline=LINE, width=1)
    rng = random.Random(7)
    bx = x + 8
    while bx < x + w - 40:
        bw = rng.randint(28, 52)
        bh = rng.randint(40, 110)
        draw.rectangle([bx, y + h - 58 - bh, bx + bw, y + h - 58],
                       fill=(38, 42, 62))
        for wy in range(y + h - 52 - bh, y + h - 62, 14):
            for wx in range(bx + 5, bx + bw - 6, 12):
                if rng.random() < 0.45:
                    draw.rectangle([wx, wy, wx + 4, wy + 5],
                                   fill=(240, 200, 90))
        bx += bw + 6
    # explosion bursts kept to the right, clear of the headline text
    for cx, cy, r in [(x + 500, y + 42, 36), (x + 600, y + 58, 24)]:
        for i in range(14):
            ang = rng.uniform(0, 6.28)
            rr = rng.uniform(r * 0.35, r)
            ex = cx + rr * 1.6 * (1 if rng.random() > .5 else -1)
            ey = cy + rr * (1 if rng.random() > .5 else -1)
            draw.line([(cx, cy), (ex, ey)], fill=(255, 170, 40), width=3)
        draw.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
                     fill=(255, 190, 60))
        draw.ellipse([cx - r // 4, cy - r // 4, cx + r // 4, cy + r // 4],
                     fill=(255, 240, 180))
    draw.rectangle([x, y + h - 58, x + w, y + h], fill=(14, 15, 24))
    draw.text((x + 14, y + 10), "KYIV  •  HERO  •  2 DEC STRIKES, TOLL CONFIRMED 3 DEC",
              font=font(FB, 12), fill=(255, 210, 90))
    draw.text((x + 14, y + 30), "DRONES RAIN ON KYIV:",
              font=font(FS, 26), fill=(255, 255, 255))
    draw.text((x + 14, y + 62), "25 KILLED, 90+ INJURED",
              font=font(FS, 26), fill=(255, 210, 90))
    f_b = font(F, 12)
    draw.text((x + 14, y + h - 52),
              "10 killed in Kyiv, 6 at a Kharkiv bus terminal, 4 Zaporizhzhia,",
              font=f_b, fill=(235, 235, 235))
    draw.text((x + 14, y + h - 36),
              "3 Odesa region, 1 Poltava, 1 Slovyansk. German embassy and",
              font=f_b, fill=(235, 235, 235))
    draw.text((x + 14, y + h - 20),
              "Opera House damaged; double-bassist Oleksandr Melnyk, 80, killed.",
              font=f_b, fill=(235, 235, 235))
    # WHY line removed: it collided with the third body line at this width.
    return y + h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- masthead
    d.text((16, 8), "THE WORLD IN ONE PAGE  •  THURSDAY", font=font(FB, 13),
           fill=GREY)
    d.text((16, 26), "THURSDAY 3 DECEMBER 2026", font=font(FS, 40), fill=INK)
    d.text((W - 16 - d.textlength("14 STORIES  •  10 REGIONS", font=font(FB, 12)),
            14), "14 STORIES  •  10 REGIONS", font=font(FB, 12), fill=RED)
    d.text((W - 16 - d.textlength("Sources: BBC, Reuters, AFP,", font=font(F, 10)),
            32), "Sources: BBC, Reuters, AFP,", font=font(F, 10), fill=GREY)
    d.text((W - 16 - d.textlength("Al Jazeera, S&P Global", font=font(F, 10)),
            45), "Al Jazeera, S&P Global", font=font(F, 10), fill=GREY)
    rule(d, 16, W - 16, 74, width=3)
    # ---- stat strip
    sy, sh = 82, 58
    d.rectangle([16, sy, W - 16, sy + sh], fill=(24, 28, 44))
    cw = (W - 32) / 6
    for i, (num, lab) in enumerate(STATS):
        cx = 16 + i * cw
        d.text((cx + 12, sy + 6), num, font=font(FB, 20), fill=(255, 210, 90))
        d.text((cx + 12, sy + 33), lab, font=font(F, 10), fill=(235, 235, 235))
        if i:
            d.line([(cx, sy + 8), (cx, sy + sh - 8)], fill=(90, 95, 120), width=1)
    # ---- hero + right column (2 stacked leads)
    hero_bottom = draw_hero(d)
    rx, rw = 676, 332
    rh = (hero_bottom - 150 - 8) // 2
    card(d, rx, 150, rw, rh, *LEADS[0])
    card(d, rx, 150 + rh + 8, rw, rh, *LEADS[1])
    # ---- 3-column grid: remaining 11 leads, 4 rows (last slot = music)
    gy = hero_bottom + 10
    cols, rows = 3, 4
    gw = (W - 32 - 2 * 6) // cols
    gh = 112
    rest = LEADS[2:]
    music = ("MUSIC", "3 DEC",
             "Spotify Wrapped: Bad Bunny tops 2026, a record 5th time",
             "Bad Bunny is Spotify's most-streamed artist of 2026 — the "
             "fifth time he has taken the crown.",
             "The year's listening, summed up in one name.")
    grid = rest + [music]
    for i, lead in enumerate(grid):
        r, c = divmod(i, cols)
        card(d, 16 + c * (gw + 6), gy + r * (gh + 6), gw, gh, *lead)
    ty = gy + rows * (gh + 6) + 2
    # ---- day timeline
    d.text((16, ty), "THE DAY IN SIX MOMENTS", font=font(FB, 12), fill=RED)
    rule(d, 16, W - 16, ty + 18, fill=LINE, width=1)
    tw = (W - 32) / 6
    for i, (t, ev) in enumerate(TIMELINE):
        tx = 16 + i * tw
        d.ellipse([tx, ty + 28, tx + 9, ty + 37], fill=RED)
        d.text((tx + 14, ty + 24), t, font=font(FB, 11), fill=INK)
        el = wrap(d, ev, font(F, 10), tw - 18)
        text_block(d, tx, ty + 42, el[:2], font(F, 10), (52, 52, 52), 13)
    ay = ty + 76
    # ---- ALSO strip
    d.rectangle([16, ay, W - 16, ay + 48], fill=(238, 232, 214),
                outline=LINE, width=1)
    al = wrap(d, ALSO, font(F, 11), W - 32 - 18)
    text_block(d, 26, ay + 7, al[:2], font(F, 11), (52, 52, 52), 15)
    # ---- footer
    fy = ay + 56
    rule(d, 16, W - 16, fy, width=2)
    f_f = font(F, 10)
    foot = ("DATE NOTES: Kyiv strikes, NATO talks and the Epstein vote are "
           "2 Dec events whose tolls/results dominated 3 Dec news — dated "
           "honestly above. Mauritania boat: 1 Dec. Chess Game 8 (Gukesh vs "
           "Sindarov, Geneva) still in progress at press time; Sindarov "
           "leads 4.5-2.5.  •  All figures verified 3 Dec 2026: BBC, "
           "Reuters, AFP, Al Jazeera, Hindu BusinessLine, Times of India, "
           "S&P Global, Bloomberg, Just Security, Seoul NIS.")
    fl = wrap(d, foot, f_f, W - 32)
    text_block(d, 16, fy + 8, fl[:3], f_f, GREY, 13)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
