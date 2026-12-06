#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 world-news front page (1024x1024).

Version 4 rebuild. Design goals versus v3: the lead is an event of
6 December itself (the overnight Gaza strike), every story carries a
small drawn pictogram and a short label so the page reads at a glance,
type is larger with fewer stories per column, claims are attributed
("Israel says", "Iran says - unverified", "partial count"), and
unverified v3 items are dropped. Pure PIL with fixed local fonts, no
randomness and no timestamps: every render writes identical bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (20, 18, 16)
RED = (170, 28, 28)
NAVY = (22, 38, 72)
TEAL = (10, 100, 100)
GOLD = (176, 124, 20)
GREY = (96, 90, 80)
BODY = (42, 39, 34)
RULE = (120, 112, 100)
WHITE = (255, 255, 255)
PALE = (205, 230, 230)
CARD = (255, 252, 245)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 24


def centered(y, text, fnt, fill=INK):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, fnt, fill, width, leading):
    for line in wrap(text, fnt, width):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ------------------------------------------------------------------ pictograms
def icon_flame(cx, cy, s, col):
    d.polygon([(cx + s * 0.15, cy - s), (cx + s * 0.75, cy + s * 0.35), (cx + s * 0.55, cy + s * 0.85),
               (cx - s * 0.55, cy + s * 0.85), (cx - s * 0.75, cy + s * 0.3)], fill=col)
    d.polygon([(cx, cy - s * 0.25), (cx + s * 0.38, cy + s * 0.45), (cx + s * 0.28, cy + s * 0.82),
               (cx - s * 0.28, cy + s * 0.82), (cx - s * 0.38, cy + s * 0.45)], fill=PAPER)


def icon_waves(cx, cy, s, col):
    for i, dy in enumerate((-0.45, 0.0, 0.45)):
        pts = [(cx - s + j * s / 4, cy + dy * s + (s * 0.22 if j % 2 else -s * 0.22)) for j in range(9)]
        d.line(pts, fill=col, width=3)


def icon_pick(cx, cy, s, col):
    d.line([(cx - s * 0.8, cy + s * 0.8), (cx + s * 0.8, cy - s * 0.8)], fill=col, width=4)
    d.arc([cx - s * 0.2, cy - s * 1.05, cx + s * 1.05, cy + s * 0.2], start=200, end=340, fill=col, width=4)


def icon_tunnel(cx, cy, s, col):
    d.arc([cx - s, cy - s, cx + s, cy + s * 1.1], start=180, end=360, fill=col, width=5)
    d.line([(cx - s, cy), (cx - s, cy + s * 0.8)], fill=col, width=5)
    d.line([(cx + s, cy), (cx + s, cy + s * 0.8)], fill=col, width=5)
    d.line([(cx - s * 0.45, cy + s * 0.8), (cx + s * 0.45, cy + s * 0.8)], fill=col, width=3)


def icon_clock(cx, cy, s, col):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=4)
    d.line([(cx, cy), (cx, cy - s * 0.62)], fill=col, width=4)
    d.line([(cx, cy), (cx + s * 0.5, cy + s * 0.3)], fill=col, width=4)


def icon_ballot(cx, cy, s, col):
    d.rectangle([cx - s * 0.85, cy - s * 0.05, cx + s * 0.85, cy + s * 0.85], outline=col, width=4)
    d.rectangle([cx - s * 0.38, cy - s * 0.9, cx + s * 0.38, cy + s * 0.25], fill=col)
    d.line([(cx - s * 0.55, cy + s * 0.45), (cx + s * 0.55, cy + s * 0.45)], fill=col, width=4)


def icon_marble(cx, cy, s, col):
    d.ellipse([cx - s * 0.32, cy - s * 0.95, cx + s * 0.32, cy - s * 0.31], fill=col)
    d.polygon([(cx - s * 0.75, cy - s * 0.1), (cx + s * 0.75, cy - s * 0.1),
               (cx + s * 0.6, cy + s * 0.85), (cx - s * 0.6, cy + s * 0.85)], outline=col, width=4)
    d.line([(cx - s * 0.35, cy - s * 0.1), (cx + s * 0.35, cy - s * 0.1)], fill=col, width=5)


def icon_tent(cx, cy, s, col):
    d.polygon([(cx, cy - s * 0.75), (cx + s, cy + s * 0.75), (cx - s, cy + s * 0.75)], outline=col, width=4)
    d.polygon([(cx, cy - s * 0.1), (cx + s * 0.4, cy + s * 0.75), (cx - s * 0.4, cy + s * 0.75)], fill=col)
    for dx in (-0.7, 0.0, 0.7):
        d.line([(cx + dx * s, cy - s * 1.05), (cx + dx * s - 3, cy - s * 0.8)], fill=col, width=3)


def icon_scales(cx, cy, s, col):
    d.line([(cx, cy - s * 0.85), (cx, cy + s * 0.7)], fill=col, width=4)
    d.line([(cx - s * 0.85, cy - s * 0.6), (cx + s * 0.85, cy - s * 0.6)], fill=col, width=4)
    for sx in (-0.85, 0.85):
        d.line([(cx + sx * s, cy - s * 0.6), (cx + sx * s - s * 0.3, cy - s * 0.05)], fill=col, width=3)
        d.line([(cx + sx * s, cy - s * 0.6), (cx + sx * s + s * 0.3, cy - s * 0.05)], fill=col, width=3)
        d.arc([cx + sx * s - s * 0.34, cy - s * 0.25, cx + sx * s + s * 0.34, cy + s * 0.25], start=0, end=180, fill=col, width=3)
    d.line([(cx - s * 0.5, cy + s * 0.85), (cx + s * 0.5, cy + s * 0.85)], fill=col, width=4)


def icon_lock(cx, cy, s, col):
    d.rectangle([cx - s * 0.75, cy - s * 0.1, cx + s * 0.75, cy + s * 0.85], fill=col)
    d.arc([cx - s * 0.5, cy - s * 0.9, cx + s * 0.5, cy + s * 0.1], start=180, end=360, fill=col, width=4)
    d.ellipse([cx - s * 0.16, cy + s * 0.18, cx + s * 0.16, cy + s * 0.5], fill=PAPER)


def icon_phone(cx, cy, s, col):
    d.rounded_rectangle([cx - s * 0.55, cy - s, cx + s * 0.55, cy + s], radius=5, outline=col, width=4)
    d.line([(cx - s * 0.75, cy + s * 0.75), (cx + s * 0.75, cy - s * 0.75)], fill=col, width=4)


def icon_chart(cx, cy, s, col):
    pts = [(cx - s, cy - s * 0.5), (cx - s * 0.35, cy - s * 0.15), (cx + s * 0.25, cy + s * 0.2), (cx + s * 0.85, cy + s * 0.7)]
    d.line(pts, fill=col, width=4)
    d.polygon([(cx + s * 0.85, cy + s * 0.7), (cx + s * 0.45, cy + s * 0.68), (cx + s * 0.82, cy + s * 0.32)], fill=col)
    d.line([(cx - s, cy + s * 0.85), (cx + s, cy + s * 0.85)], fill=col, width=3)


def icon_flag(cx, cy, s, col):
    d.line([(cx - s * 0.7, cy - s), (cx - s * 0.7, cy + s)], fill=col, width=4)
    cell = s * 0.42
    for r in range(3):
        for c in range(4):
            if (r + c) % 2 == 0:
                x0 = cx - s * 0.7 + c * cell
                y0 = cy - s + r * cell
                d.rectangle([x0, y0, x0 + cell, y0 + cell], fill=col)
    d.rectangle([cx - s * 0.7, cy - s, cx - s * 0.7 + 4 * cell, cy - s + 3 * cell], outline=col, width=2)


def icon_target(cx, cy, s, col):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=4)
    d.ellipse([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55], outline=col, width=3)
    d.ellipse([cx - s * 0.18, cy - s * 0.18, cx + s * 0.18, cy + s * 0.18], fill=col)
    for dx, dy in ((0, -1.25), (0, 1.25), (-1.25, 0), (1.25, 0)):
        d.line([(cx + dx * s * 0.82, cy + dy * s * 0.82), (cx + dx * s, cy + dy * s)], fill=col, width=3)


ICONS = {
    "flame": icon_flame, "waves": icon_waves, "pick": icon_pick, "tunnel": icon_tunnel,
    "clock": icon_clock, "ballot": icon_ballot, "marble": icon_marble, "tent": icon_tent,
    "scales": icon_scales, "lock": icon_lock, "phone": icon_phone, "chart": icon_chart,
    "flag": icon_flag, "target": icon_target,
}

# ------------------------------------------------------------------ masthead
y = 10
y = centered(y, "THE WORLD TODAY", F(SERIF_B, 36))
y += 3
d.line([(M, y), (W - M, y)], fill=INK, width=3)
y += 6
y = centered(y, "SUNDAY 6 DECEMBER 2026", F(SANS_B, 50), fill=RED)
y += 3
y = centered(y, "The day's world news in one page - what happened, or was first reported, on 6 December 2026", F(SANS, 13), fill=GREY)
y += 8
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 10

# ---------------------------------------------------------------- lead story
lead_h = 160
d.rectangle([(M, y), (W - M, y + lead_h)], fill=NAVY)
d.rectangle([(M, y), (M + 150, y + 24)], fill=RED)
d.text((M + 10, y + 5), "LEAD STORY", font=F(SANS_B, 13), fill=WHITE)
icon_target(M + 62, y + 94, 30, WHITE)
d.text((M + 24, y + 134), "GAZA CITY", font=F(SANS_B, 12), fill=PALE)
lx = M + 128
lw = W - M - lx - 18
ly = y + 32
d.text((lx, ly), "MIDDLE EAST - EARLY SUNDAY", font=F(SANS_B, 13), fill=(150, 180, 230))
ly += 20
ly = text_block(lx, ly, "Israel says it killed Hamas's military chief in an overnight Gaza strike", F(SERIF_B, 29), WHITE, lw, 32)
ly += 2
ly = text_block(lx, ly, "Nafez Sbeih, the fifth head of Hamas's armed wing since 2023, was killed in a strike on an apartment building, Israel said. Medics said six people died, including two children. Hamas had not confirmed his death.", F(SANS, 14), (215, 224, 240), lw, 17)
y += lead_h + 10

# ------------------------------------------------------------- day in numbers
band_h = 68
d.rectangle([(M, y), (W - M, y + band_h)], fill=TEAL)
d.text((M + 11, y + 6), "THE DAY IN NUMBERS", font=F(SANS_B, 12), fill=WHITE)
numbers = [
    ("5", "tankers ablaze at\nHormuz - Iran says"),
    ("12", "killed in Russian\nstrikes on Ukraine"),
    ("26", "dead in China\ntunnel fire"),
    ("8", "hostages killed at\nPakistan mine"),
    ("49.9%", "Barrow, Gambia count\n(64% in, no winner yet)"),
    ("1.53M", "teen accounts cut\nin Australia - Meta"),
]
cell_w = (W - 2 * M) // len(numbers)
for i, (big, small) in enumerate(numbers):
    cx = M + i * cell_w
    if i:
        d.line([(cx, y + 8), (cx, y + band_h - 8)], fill=(60, 140, 140), width=1)
    d.text((cx + 11, y + 21), big, font=F(SERIF_B, 23), fill=WHITE)
    sy = y + 47
    for part in small.split("\n"):
        d.text((cx + 11, sy), part, font=F(SANS, 10), fill=PALE)
        sy += 11
y += band_h + 10

# ------------------------------------------------------------------- cards
COLS = 3
gap = 12
col_w = (W - 2 * M - (COLS - 1) * gap) // COLS
col_x = [M + i * (col_w + gap) for i in range(COLS)]

CARDS = [
    ("flame", RED, "IRAN WAR - HORMUZ", "Iran: five tankers ablaze in the strait",
     "Tehran said tankers exploded during ship-to-ship transfers. Claims unverified; UKMTO reported vessels struck near Fujairah."),
    ("waves", NAVY, "UKRAINE", "Strikes kill 12; Dnipro dam targeted",
     "Missiles hit Kyiv and the Kaniv hydro plant; its road closed. Pope Leo condemned attacks on civilians on Sunday."),
    ("pick", GOLD, "PAKISTAN", "Mine siege ends: 8 hostages killed",
     "Militants seized Barrick's Reko Diq gold mine in Balochistan. The dead include an Australian and two South Africans."),
    ("tunnel", RED, "CHINA", "Tunnel fire kills 26",
     "A truck burned in Fujian's Jikeng tunnel on the Shenyang-Haikou expressway; most of the dead were bus passengers, CCTV said."),
    ("clock", NAVY, "ISRAEL - POLITICS", "Eisenkot races midnight deadline",
     "He must tell the president by midnight Sunday if he can form a government to replace Netanyahu. His bloc held 47-48 of 61 seats needed."),
    ("ballot", NAVY, "USA - POLITICS", "Schumer to retire in 2028",
     "\"It's time to pass the torch,\" the 76-year-old Senate Democratic leader told the NYT, days after winning re-election as leader."),
    ("marble", GOLD, "THE GAMBIA", "Barrow leads marble count",
     "With 64% of results in by Sunday morning, President Barrow held 49.9% seeking a third term. No winner declared yet."),
    ("tent", TEAL, "GAZA - HUMANITARIAN", "Rain floods displaced camps",
     "Storms flooded tents across Gaza; officials said 11,130 more tents were hit overnight. Pope Leo appealed for urgent relief."),
    ("scales", NAVY, "USA - JUSTICE", "First military execution since 1961",
     "Fort Hood shooter Nidal Hasan was executed by firing squad on Saturday at the base where he killed 13 in 2009. The Supreme Court refused a halt."),
    ("lock", TEAL, "ARTIFICIAL INTELLIGENCE", "AI found flaws in internet encryption",
     "OpenAI and Anthropic said unreleased models found weaknesses in the maths behind online encryption and told Washington. No immediate threat, they said."),
    ("phone", RED, "AUSTRALIA - TECH POLICY", "Meta cut 1.53M teen accounts",
     "Meta said Sunday it had barred 1,536,000 under-16 accounts in the first year of Australia's world-first social media ban."),
    ("chart", GOLD, "MONEY", "Bitcoin down ~27% in a week",
     "Bitcoin traded near $43,800 on Sunday after a quantum-scare sell-off. US employers cut 6,000 jobs in November, AP reported."),
]

card_h = 112
rows = (len(CARDS) + COLS - 1) // COLS
for idx, (icon, accent, kicker, head, deck) in enumerate(CARDS):
    r, c = divmod(idx, COLS)
    x = col_x[c]
    yy = y + r * (card_h + gap)
    d.rectangle([(x, yy), (x + col_w, yy + card_h)], fill=CARD, outline=RULE, width=1)
    d.rectangle([(x, yy), (x + col_w, yy + 5)], fill=accent)
    chip = 40
    d.rectangle([(x + 9, yy + 13), (x + 9 + chip, yy + 13 + chip)], fill=accent)
    ICONS[icon](x + 9 + chip / 2, yy + 13 + chip / 2, 11, WHITE)
    tx = x + 9 + chip + 9
    tw = x + col_w - tx - 9
    d.text((tx, yy + 12), kicker, font=F(SANS_B, 10), fill=accent)
    hy = text_block(tx, yy + 25, head, F(SERIF_B, 17), INK, tw, 18)
    text_block(x + 10, yy + 62, deck, F(SANS, 11), BODY, col_w - 20, 13)

y += rows * (card_h + gap) + 2

# --------------------------------------------------------------- also ticker
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 7
d.text((M, y), "ALSO TODAY", font=F(SANS_B, 13), fill=NAVY)
also = ("Yemen: Houthis threaten Riyadh tower and Aramco HQ  -  Lebanon: Hezbollah launches political campaign  -  "
        "Europe: France to halve tourist visas for Russians  -  Ecuador: El Nino rains flood, 1 dead, 3 missing  -  "
        "Doha: Iran and Gulf ministers meet on regional security at Doha Forum")
ty = y
for line in wrap(also, F(SANS, 12), W - 2 * M - 112):
    d.text((M + 112, ty), line, font=F(SANS, 12), fill=BODY)
    ty += 14
y = ty + 5

# --------------------------------------------------------------------- sport
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 7
icon_flag(M + 14, y + 16, 11, INK)
d.text((M + 36, y), "SPORT - FORMULA 1 FINALE TODAY, ABU DHABI", font=F(SANS_B, 14), fill=NAVY)
y += 21
sport = ("Isack Hadjar starts on pole for the first time, with world champion Kimi Antonelli alongside him on the front row "
         "at Yas Marina. The season's last race runs on Sunday evening; Red Bull and McLaren go in level in the fight for third.")
y = text_block(M, y, sport, F(SANS, 12), INK, W - 2 * M, 14)

# -------------------------------------------------------------------- footer
fy = H - 26
d.line([(M, fy - 8), (W - M, fy - 8)], fill=RULE, width=1)
d.text((M, fy), "Sources: Reuters, AP, CNN, BBC, CCTV, UKMTO, Meta, CoinGecko - happened or first reported 6 Dec 2026 (Hasan: Sat 5 Dec). Drawn for make.fun news-image-20261206.", font=F(SANS, 10), fill=GREY)

img.save("/home/hatch/workspace/makefun/news1206-v4-build/entry.png", optimize=True)
print("saved; content ends at", y, "footer at", fy)
