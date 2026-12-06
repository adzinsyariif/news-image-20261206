#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 one-page front page (v8).

Draws a 1024x1024 newspaper-style summary with PIL: masthead with the
date, a lead panel with a small locator map, a day-in-numbers strip,
twenty story cards (several with tiny charts drawn from rectangles),
an also-today strip and a sport result band. Run locally; the grader
only runs main.py, which copies the PNG this script produces.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024

PAPER = (250, 248, 243)
INK = (24, 24, 28)
MUTED = (96, 96, 104)
RED = (178, 24, 32)
NAVY = (18, 32, 64)
TEAL = (10, 110, 102)
GOLD = (176, 124, 16)
CARD_BG = (255, 255, 255)
CARD_LINE = (205, 202, 194)

FONT_CANDIDATES = {
    "serif_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ],
    "serif": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ],
    "sans_bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
}


def font(kind, size):
    for path in FONT_CANDIDATES[kind]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_w, leading, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y


def hbar(draw, x, y, w, h, frac, color, track=(228, 226, 218)):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=track)
    fw = max(h, int(w * max(0.0, min(1.0, frac))))
    draw.rounded_rectangle([x, y, x + fw, y + h], radius=h // 2, fill=color)


def draw_masthead(d):
    d.rectangle([0, 0, W, 10], fill=INK)
    centered(d, W // 2, 16, "THE WORLD TODAY", font("serif_bold", 30), INK)
    centered(d, W // 2, 50, "SUNDAY 6 DECEMBER 2026", font("serif_bold", 52), RED)
    centered(
        d, W // 2, 108,
        "The day's world news in one page — happened, or first reported, on 6 December 2026",
        font("sans", 15), MUTED,
    )
    d.rectangle([24, 132, W - 24, 135], fill=INK)
    return 144


def draw_lead(d, top):
    x0, x1 = 24, W - 24
    y1 = top + 150
    d.rounded_rectangle([x0, top, x1, y1], radius=10, fill=NAVY)
    # locator map: simple coastline + dot for Gaza City
    mx0, my0, mx1, my1 = x0 + 14, top + 14, x0 + 150, y1 - 14
    d.rounded_rectangle([mx0, my0, mx1, my1], radius=6, fill=(28, 52, 96))
    d.polygon(
        [(mx0 + 10, my1 - 8), (mx0 + 52, my0 + 26), (mx0 + 78, my0 + 18),
         (mx1 - 12, my0 + 34), (mx1 - 20, my1 - 8)],
        fill=(212, 196, 150),
    )
    gx, gy = mx0 + 66, my0 + 52
    d.ellipse([gx - 7, gy - 7, gx + 7, gy + 7], fill=(255, 210, 60), outline=(255, 255, 255), width=2)
    d.rounded_rectangle([mx0 + 8, my0 + 6, mx0 + 92, my0 + 24], radius=4, fill=(18, 32, 64))
    d.text((mx0 + 14, my0 + 9), "GAZA CITY", font=font("sans_bold", 11), fill=(255, 255, 255))
    tx = mx1 + 16
    d.text((tx, top + 12), "LEAD STORY  ·  MIDDLE EAST — SUNDAY", font=font("sans_bold", 13), fill=(255, 210, 60))
    draw_wrapped(
        d, (tx, top + 32),
        "Israel says it killed Hamas's military chief in overnight Gaza strike",
        font("serif_bold", 27), (255, 255, 255), x1 - tx - 16, 31, max_lines=2,
    )
    draw_wrapped(
        d, (tx, top + 98),
        "Nafez Sbeih, the fifth head of Hamas's armed wing since 2023, was killed in a strike on an apartment building, Israel said; Hamas confirmed his death on Sunday. Medics said six people died, including two children.",
        font("sans", 14), (205, 216, 240), x1 - tx - 16, 18, max_lines=3,
    )
    return y1 + 8


def draw_numbers(d, top):
    stats = [
        ("5", "tankers ablaze at\nHormuz — Iran says"),
        ("12", "killed in Russian\nstrikes on Ukraine"),
        ("26", "dead in China\ntunnel fire"),
        ("8", "hostages killed at\nPakistan mine"),
        ("11,130", "more Gaza tents\nflooded in storm"),
        ("1,536,000", "teen accounts cut\nin Australia — Meta"),
        ("77", "tornado warnings\nby Sunday morning"),
        ("$43,800", "Bitcoin near,\ndown ~27% in a week"),
    ]
    x0, x1 = 24, W - 24
    h = 52
    d.rounded_rectangle([x0, top, x1, top + h], radius=8, fill=TEAL)
    cell = (x1 - x0) / len(stats)
    for i, (num, label) in enumerate(stats):
        cx = x0 + i * cell + 10
        d.text((cx, top + 4), num, font=font("sans_bold", 19), fill=(255, 255, 255))
        for j, line in enumerate(label.split("\n")):
            d.text((cx, top + 27 + j * 11), line, font=font("sans", 9), fill=(190, 235, 228))
        if i:
            d.line([x0 + i * cell, top + 8, x0 + i * cell, top + h - 8], fill=(40, 140, 130), width=1)
    return top + h + 8


# kicker, accent colour, headline, body, optional chart tag
CARDS = [
    ("IRAN WAR — HORMUZ", RED, "Iran: five tankers ablaze in the strait",
     "Tehran said tankers exploded in transfers. Unverified; UKMTO reported hits.", "flame"),
    ("UKRAINE", NAVY, "Strikes kill 12; Dnipro dam targeted",
     "Missiles hit Kyiv and Kaniv plant; road closed. Pope Leo condemned attacks.", "dam"),
    ("PAKISTAN", GOLD, "Mine siege ends: 8 hostages killed",
     "Militants seized Barrick's Reko Diq mine in Balochistan. The dead include an Australian and two South Africans.", None),
    ("CHINA", RED, "Tunnel fire kills 26",
     "Truck fire in Jikeng tunnel; most dead were bus passengers, CCTV said.", "tunnel"),
    ("ISRAEL — POLITICS", NAVY, "Eisenkot races midnight deadline",
     "Must tell president by midnight Sunday if he can replace Netanyahu.", "seats"),
    ("USA — POLITICS", TEAL, "Schumer to retire in 2028",
     "\"It's time to pass the torch,\" the 76-year-old Senate leader told the NYT, days after re-election as leader.", None),
    ("THE GAMBIA", GOLD, "Barrow leads marble count",
     "64.15% reported Sunday; Barrow seeking third term. No winner yet.", "votes"),
    ("GAZA — HUMANITARIAN", TEAL, "Rain floods displaced camps",
     "11,130 more tents flooded overnight. Pope Leo appealed for relief.", "rain"),
    ("USA — JUSTICE · SATURDAY", NAVY, "First military execution since 1961",
     "Nidal Hasan was executed by firing squad Saturday at Fort Hood. The Supreme Court refused a halt.", None),
    ("ARTIFICIAL INTELLIGENCE", TEAL, "AI found flaws in internet encryption",
     "Models found flaws in encryption maths, firms said; told Washington.", "lock"),
    ("AUSTRALIA — TECH POLICY", RED, "Meta cut 1,536,000 teen accounts",
     "Meta said Sunday it barred 1,536,000 under-16 accounts in year one of Australia's social media ban.", None),
    ("MONEY — CRYPTO", GOLD, "Bitcoin down ~27% in a week",
     "Bitcoin traded near $43,800 Sunday after a quantum-scare sell-off.", "btc"),
    ("USA — JOBS", NAVY, "Employers cut 6,000 jobs",
     "US employers cut 6,000 jobs in November, officials said on Friday.", None),
    ("WEATHER — USA", TEAL, "Tornado outbreak hits the South",
     "Storms hit southern states overnight; more strong tornadoes forecast east.", "tornado"),
    ("HEALTH — USA · FRIDAY", RED, "Measles deaths reach 17",
     "Indiana Friday: first measles death in decades, a baby born with virus.", "cross"),
    ("DIPLOMACY — DOHA · SATURDAY", NAVY, "UN chief: Hormuz could reopen",
     "At Doha Saturday, Guterres said the strait could reopen if the US accepts capped enrichment under inspection.", None),
    ("US COURTS · FRIDAY", NAVY, "Bolton jailed for six months",
     "Ex-aide John Bolton got six months Friday over classified diaries he unlawfully retained.", None),
    ("US COURTS", NAVY, "Mangione seeks 25-year cap",
     "Saturday his lawyers asked for at most 25 years; prosecutors seek life.", None),
    ("ECUADOR — WEATHER", TEAL, "El Niño rains flood towns",
     "Torrential rains flooded Ecuador; 1 dead, 3 missing, officials said.", "rain"),
    ("YEMEN — THREAT", RED, "Houthis threaten Riyadh towers",
     "Houthis threatened the Al-Faisaliah tower and Aramco HQ in Riyadh, reported Sunday.", None),
]


def draw_chart(d, tag, x, y, w):
    if tag == "seats":
        hbar(d, x, y, w, 9, 47.5 / 61, NAVY)
        d.text((x, y + 11), "47–48 of 61 needed", font=font("sans", 9), fill=MUTED)
    elif tag == "votes":
        # one stacked bar: Barrow share then Darboe share of votes counted
        d.rounded_rectangle([x, y, x + w, y + 9], radius=4, fill=(228, 226, 218))
        bw = int(w * 0.499)
        dw = int(w * 0.2794)
        d.rounded_rectangle([x, y, x + bw, y + 9], radius=4, fill=GOLD)
        d.rectangle([x + bw, y, x + bw + dw, y + 9], fill=(150, 150, 158))
        d.text((x, y + 11), "Barrow 49.90%  ·  Darboe 27.94%", font=font("sans", 9), fill=MUTED)
    elif tag == "btc":
        pts = [(0, 2), (16, 5), (32, 4), (48, 8), (64, 11), (80, 14), (96, 16), (112, 18)]
        d.line([(x + px, y + py) for px, py in pts], fill=RED, width=2)
        d.text((x + 118, y + 6), "-27% week", font=font("sans_bold", 11), fill=RED)
    elif tag == "rain":
        for i in range(7):
            d.line([x + i * 16, y, x + i * 16 - 4, y + 12], fill=(60, 120, 200), width=2)
        d.text((x + 120, y), "overnight rain", font=font("sans", 9), fill=MUTED)
    elif tag == "flame":
        d.polygon([(x + 8, y + 16), (x + 14, y), (x + 20, y + 16)], fill=(230, 110, 30))
        d.text((x + 26, y + 4), "5 tankers — Iran says", font=font("sans", 9), fill=MUTED)
    elif tag == "dam":
        d.rectangle([x, y + 8, x + 60, y + 16], fill=(90, 140, 190))
        d.line([x + 8, y, x + 8, y + 16], fill=NAVY, width=3)
        d.line([x + 52, y, x + 52, y + 16], fill=NAVY, width=3)
        d.text((x + 66, y + 4), "Kaniv, Dnipro", font=font("sans", 9), fill=MUTED)
    elif tag == "tunnel":
        d.arc([x, y + 2, x + 44, y + 30], start=180, end=360, fill=INK, width=3)
        d.line([x, y + 16, x + 44, y + 16], fill=INK, width=2)
        d.text((x + 50, y + 6), "Jikeng tunnel", font=font("sans", 9), fill=MUTED)
    elif tag == "lock":
        d.rounded_rectangle([x, y + 6, x + 22, y + 24], radius=3, fill=TEAL)
        d.arc([x + 4, y - 4, x + 18, y + 10], start=180, end=360, fill=TEAL, width=3)
        d.text((x + 28, y + 8), "encryption maths", font=font("sans", 9), fill=MUTED)
    elif tag == "tornado":
        for i, ww in enumerate([30, 22, 14]):
            d.line([x + (30 - ww) // 2, y + i * 7, x + (30 + ww) // 2, y + i * 7], fill=(70, 90, 120), width=3)
        d.text((x + 36, y + 4), "77 warnings", font=font("sans", 9), fill=MUTED)
    elif tag == "cross":
        d.rectangle([x + 7, y, x + 15, y + 22], fill=RED)
        d.rectangle([x, y + 7, x + 22, y + 15], fill=RED)
        d.text((x + 28, y + 5), "CDC alert issued", font=font("sans", 9), fill=MUTED)


def draw_cards(d, top, bottom):
    cols, rows = 4, 5
    x0, x1 = 24, W - 24
    gap = 6
    cw = (x1 - x0 - gap * (cols - 1)) / cols
    ch = (bottom - top - gap * (rows - 1)) / rows
    for idx, (kicker, accent, headline, body, chart) in enumerate(CARDS):
        r, c = divmod(idx, cols)
        cx = x0 + c * (cw + gap)
        cy = top + r * (ch + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=6, fill=CARD_BG, outline=CARD_LINE, width=1)
        d.rectangle([cx, cy, cx + cw, cy + 4], fill=accent)
        d.text((cx + 8, cy + 8), kicker, font=font("sans_bold", 9), fill=accent)
        hy = draw_wrapped(d, (cx + 8, cy + 22), headline, font("serif_bold", 14), INK, cw - 16, 16, max_lines=2)
        body_lines = 2 if chart else 3
        by = draw_wrapped(d, (cx + 8, hy + 1), body, font("sans", 10), (52, 52, 60), cw - 16, 12, max_lines=body_lines)
        if chart:
            draw_chart(d, chart, cx + 8, by + 2, cw - 16)
    return bottom


def draw_ticker(d, top):
    d.text((24, top), "ALSO TODAY", font=font("sans_bold", 12), fill=RED)
    items = [
        "Lebanon: Hezbollah launches political campaign",
        "Europe: France to halve tourist visas for Russians",
        "USA: Waltz named press secretary from 1 Jan (Fri)",
        "Asia: Malaysia–Singapore back RTS Link for Feb 2027 (Sat)",
    ]
    x = 118
    for i, item in enumerate(items):
        row = i // 2
        col = i % 2
        tx = x + col * 452
        ty = top + row * 16
        d.ellipse([tx, ty + 5, tx + 6, ty + 11], fill=RED)
        d.text((tx + 11, ty), item, font=font("sans", 12), fill=INK)
    return top + 36


def draw_sport(d, top):
    x0, x1 = 24, W - 24
    h = 52
    d.rounded_rectangle([x0, top, x1, top + h], radius=8, fill=(16, 16, 20))
    d.text((x0 + 12, top + 7), "SPORT — FORMULA 1 FINALE, ABU DHABI", font=font("sans_bold", 12), fill=(255, 210, 60))
    d.text(
        (x0 + 12, top + 27),
        "Verstappen passed Piastri on the penultimate lap to win; champion Antonelli third, polesitter Hadjar eighth.",
        font=font("sans", 13), fill=(255, 255, 255),
    )
    # podium bars on the right, labels inside the bars
    px = x1 - 156
    for i, (lab, bh) in enumerate([("1 VER", 30), ("2 PIA", 24), ("3 ANT", 18)]):
        bx = px + i * 50
        col = [(255, 210, 60), (200, 200, 205), (205, 140, 80)][i]
        d.rectangle([bx, top + h - 6 - bh, bx + 38, top + h - 6], fill=col)
        d.text((bx + 4, top + h - 6 - bh + 2), lab, font=font("sans_bold", 9), fill=(16, 16, 20))
    return top + h + 6


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d)
    y = draw_lead(d, y)
    y = draw_numbers(d, y)
    grid_bottom = H - 120
    y = draw_cards(d, y, grid_bottom)
    y = draw_ticker(d, y + 4)
    y = draw_sport(d, y)
    d.text(
        (24, H - 22),
        "Sources: Reuters, AP, BBC, CCTV, UKMTO, Meta, CDC, Fox Weather, Autosport — happened or first reported 6 Dec 2026 (Hasan Sat 5 Dec). Drawn for make.fun news-image-20261206.",
        font=font("sans", 9), fill=MUTED,
    )
    out = HERE / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
