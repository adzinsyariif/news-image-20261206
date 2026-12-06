#!/usr/bin/env python3
"""Draw the Sunday 6 December 2026 world-news front page (1024x1024).

Version 2 layout: masthead with a giant date, a lead story with a
numeral panel, a "day in numbers" band whose figures stay readable
as a thumbnail, three columns of short story cards, an also-today
strip and a sports band. Pure PIL, fixed fonts, no randomness and
no timestamps, so every render produces the same bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (20, 18, 16)
RED = (165, 28, 28)
NAVY = (27, 42, 74)
TEAL = (14, 107, 107)
GOLD = (146, 104, 12)
GREY = (88, 84, 76)
BODY = (42, 39, 34)
RULE = (70, 66, 58)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 24  # outer margin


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


# ---------------------------------------------------------------- masthead
y = 6
y = centered(y, "THE WORLD TODAY", font(SERIF_B, 36))
y += 2
d.line([(M, y), (W - M, y)], fill=INK, width=3)
y += 5
y = centered(y, "SUNDAY 6 DECEMBER 2026", font(SANS_B, 34), fill=RED)
y += 2
y = centered(
    y,
    "The world's news of one day — Sunday 6 December 2026, as first reported on 5–6 December",
    font(SANS, 12),
    fill=GREY,
)
y += 6
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 8

# ---------------------------------------------------------------- lead story
lead_h = 102
d.rectangle([(M, y), (W - M, y + lead_h)], outline=INK, width=2)
d.rectangle([(M, y), (M + 104, y + 21)], fill=RED)
d.text((M + 8, y + 4), "LEAD STORY", font=font(SANS_B, 12), fill=WHITE)
panel_w = 150
panel_x = W - M - panel_w
d.rectangle([(panel_x, y), (W - M, y + lead_h)], fill=NAVY)
d.text((panel_x + 14, y + 10), "FIRST SINCE", font=font(SANS_B, 13), fill=WHITE)
d.text((panel_x + 14, y + 25), "1961", font=font(SERIF_B, 42), fill=WHITE)
d.text((panel_x + 14, y + 72), "65 years ago", font=font(SANS, 12), fill=(190, 200, 220))
ly = y + 25
head_w = panel_x - M - 24
for line in wrap(
    "US executes Fort Hood killer Nidal Hasan by firing squad",
    font(SERIF_B, 25),
    head_w,
):
    d.text((M + 12, ly), line, font=font(SERIF_B, 25), fill=INK)
    ly += 28
for line in wrap(
    "At the Texas base where Hasan killed 13 in 2009. The Supreme Court refused a final halt.",
    font(SANS, 12),
    head_w,
):
    d.text((M + 12, ly + 1), line, font=font(SANS, 12), fill=BODY)
    ly += 14
y += lead_h + 8

# ------------------------------------------------------------ day in numbers
band_h = 64
d.rectangle([(M, y), (W - M, y + band_h)], fill=TEAL)
d.text((M + 10, y + 6), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=WHITE)
numbers = [
    ("26", "dead in China\ntunnel fire"),
    ("8", "killed at\nPakistan mine"),
    ("600,000+", "Russian troops\nkilled, MI6 says"),
    ("$43,195", "Bitcoin, halved\nin a month"),
    ("1.4M", "displaced in\nflooded Gaza camps"),
    ("23", "dead as migrant\nboat sinks"),
]
cell_w = (W - 2 * M) // len(numbers)
for i, (big, small) in enumerate(numbers):
    cx = M + i * cell_w
    if i:
        d.line([(cx, y + 8), (cx, y + band_h - 8)], fill=(60, 140, 140), width=1)
    d.text((cx + 10, y + 20), big, font=font(SERIF_B, 21), fill=WHITE)
    sy = y + 42
    for part in small.split("\n"):
        d.text((cx + 10, sy), part, font=font(SANS, 9), fill=(205, 230, 230))
        sy += 10
y += band_h + 9

# ------------------------------------------------------------------- columns
COLS = 3
gap = 14
col_w = (W - 2 * M - (COLS - 1) * gap) // COLS
col_x = [M + i * (col_w + gap) for i in range(COLS)]


def section(x, yy, title):
    d.rectangle([(x, yy), (x + col_w, yy + 19)], fill=NAVY)
    d.text((x + 6, yy + 4), title, font=font(SANS_B, 12), fill=WHITE)
    return yy + 25


def card(x, yy, kicker, head, deck):
    d.text((x, yy), kicker.upper(), font=font(SANS_B, 10), fill=RED)
    yy += 12
    for line in wrap(head, font(SERIF_B, 15), col_w):
        d.text((x, yy), line, font=font(SERIF_B, 15), fill=INK)
        yy += 15
    for line in wrap(deck, font(SANS, 11), col_w):
        d.text((x, yy), line, font=font(SANS, 11), fill=BODY)
        yy += 12
    yy += 2
    d.line([(x, yy), (x + col_w, yy)], fill=RULE, width=1)
    return yy + 4


cy = [y, y, y]

cy[0] = section(col_x[0], cy[0], "WAR & WORLD")
cy[0] = card(col_x[0], cy[0], "Pakistan", "Mine attack kills 8; gunmen dead",
             "Militants seized Barrick's Reko Diq gold mine in Balochistan. An Australian and two South Africans were among the dead.")
cy[0] = card(col_x[0], cy[0], "China", "Expressway tunnel fire kills 26",
             "A truck burned in Fujian's Jikeng tunnel on the Shenyang–Haikou expressway late Friday, state media said.")
cy[0] = card(col_x[0], cy[0], "Yemen – Saudi Arabia", "Coalition hits back; Riyadh threatened",
             "Saudi-led forces launched a 'decisive military response' after Houthi attacks on Saudi territory.")
cy[0] = card(col_x[0], cy[0], "Iran war", "US F-16 down near Hormuz; pilot saved",
             "The jet crashed Friday near the strait. A drone boat rescued the pilot; friendly fire is being probed.")
cy[0] = card(col_x[0], cy[0], "Ukraine", "MI6: 600,000+ Russian troops killed",
             "Britain's spy chief gave the toll as Russian strikes killed 25 and hit Germany's Kyiv embassy.")
cy[0] = card(col_x[0], cy[0], "Gaza", "Rain floods camps of 1.4m displaced",
             "Winter rain swamped tent camps; aid groups warn of cold and disease as shelter materials stay restricted.")
cy[0] = card(col_x[0], cy[0], "Israel", "Eisenkot races Sunday deadline",
             "His bloc has 48 of the 61 seats needed to replace Netanyahu. He vows to name a government today, no extension.")
cy[0] = card(col_x[0], cy[0], "Lebanon", "Hezbollah launches political movement",
             "After five days of Beirut protests, Hezbollah vowed to defend its existence against the government's case referral.")

cy[1] = section(col_x[1], cy[1], "POWER · TECH · MONEY")
cy[1] = card(col_x[1], cy[1], "Diplomacy", "UN chief: Hormuz could reopen",
             "Guterres told Doha a deal needs Hormuz reopened and Iran's rights accepted. Iran warned US bases are targets.")
cy[1] = card(col_x[1], cy[1], "Washington", "Iran war becomes shutdown leverage",
             "Democrats see leverage to curb Trump's war before a funding deadline. Trump defended the war at the Reagan Defense Forum.")
cy[1] = card(col_x[1], cy[1], "Space", "China tested satellite missile interception",
             "Reuters: the Shiyan-33 satellite fired a projectile at a ground-launched missile in late October.")
cy[1] = card(col_x[1], cy[1], "Artificial intelligence", "AI found flaws in internet cryptography",
             "OpenAI and Anthropic said unreleased models found weaknesses and told Washington. MI6 warned of 'catastrophic' AI risks.")
cy[1] = card(col_x[1], cy[1], "Nvidia", "Nvidia delays filing; Huang probed",
             "The 10-Q slipped over control weaknesses. Huang said 'I don't recall' 138 times in closed-door testimony.")
cy[1] = card(col_x[1], cy[1], "Markets", "Bitcoin halved in a month",
             "$43,195 early Sunday, down 3.6% on the day amid AI-encryption fears. The US lost 6,000 jobs in November.")
cy[1] = card(col_x[1], cy[1], "Chips", "TSMC starts fifth Arizona fab",
             "Total US investment $265 billion with Trump attending. He warned of 300% tariffs on firms building abroad.")
cy[1] = card(col_x[1], cy[1], "Europe", "France halves Russian tourist visas",
             "Paris will halve visas for Russians by 2027. The EU, NATO and Ukraine urged Russia to set a talks date.")

cy[2] = section(col_x[2], cy[2], "PEOPLE · PLANET · PLACES")
cy[2] = card(col_x[2], cy[2], "US courts", "Bolton jailed 6 months; Mangione seeks cap",
             "Bolton got six months over classified diaries. Mangione asks for at most 25 years; he wrote he is 'not a hero'.")
cy[2] = card(col_x[2], cy[2], "White House", "Waltz to press secretary; arch blocked",
             "Mike Waltz starts 1 January. A second judge blocked Trump's giant arch plan.")
cy[2] = card(col_x[2], cy[2], "Weather – USA", "Storms bring tornado risk to the South",
             "A second wave threatened tornadoes and floods through Sunday; 4+ have died in floods since 1 December.")
cy[2] = card(col_x[2], cy[2], "Mediterranean", "Boat sinks off Tunisia; 23 dead",
             "At least 23 people, including four children, died when a migrant boat sank off Tunisia's east coast.")
cy[2] = card(col_x[2], cy[2], "Health – USA", "Second child dies of congenital measles",
             "The CDC issued its first measles alert in over a year as a second US child died.")
cy[2] = card(col_x[2], cy[2], "Greece", "Tax site offline after cyber-attack",
             "Athens took the national tax site down after hackers hit government systems.")
cy[2] = card(col_x[2], cy[2], "Culture", "Billie Holiday pardoned; forest for John Wayne",
             "Trump pardoned Holiday 80 years after her conviction and renamed a California forest for Wayne.")
cy[2] = card(col_x[2], cy[2], "Asia-Pacific", "Anwar–Wong retreat; Woolworths misled",
             "Malaysia–Singapore leaders met in Ipoh; RTS Link due early 2027. Australia's court ruled Woolworths misled shoppers.")

# --------------------------------------------------------------- also strip
ay = max(cy) + 2
d.line([(M, ay), (W - M, ay)], fill=INK, width=2)
ay += 6
d.text((M, ay), "ALSO TODAY", font=font(SANS_B, 12), fill=NAVY)
also = ("Cuba condemns leaflet plane over Havana  ·  Princeton researcher freed from ICE detention  ·  "
        "France deports climate writer Andreas Malm  ·  Syria's president at Doha Forum  ·  "
        "Taiwan premier refuses sign-off an 11th time  ·  Christine Lagarde elected WEF chair")
for line in wrap(also, font(SANS, 11), W - 2 * M - 110):
    d.text((M + 110, ay), line, font=font(SANS, 11), fill=BODY)
    ay += 13
ay += 4

# -------------------------------------------------------------------- sport
d.line([(M, ay), (W - M, ay)], fill=INK, width=2)
ay += 6
d.text((M, ay), "SPORT  ·  SATURDAY'S RESULTS, SUNDAY'S FINALE", font=font(SANS_B, 13), fill=NAVY)
ay += 19
sport = ("F1 Abu Dhabi: Hadjar takes first pole, champion Antonelli 2nd — finale today  ·  "
         "NBA Cup: Wembanyama 40 as Spurs beat Mavericks 129–122; Hawks beat 76ers 107–98  ·  "
         "Football: Chelsea 3–0 Liverpool · Villa 3–3 Palace · Leeds 2–1 Ipswich · Bayern 1–0 Paderborn · Bologna 1–0 Roma · Toulouse 0–2 PSG  ·  "
         "US college: Utah 34–33 Texas Tech wins Big 12 title  ·  Cricket: South Africa beat Bangladesh by 123 runs  ·  "
         "Snooker: O'Sullivan out of UK Championship  ·  Baseball: MLB lockout begins")
for line in wrap(sport, font(SANS, 11), W - 2 * M):
    d.text((M, ay), line, font=font(SANS, 11), fill=INK)
    ay += 13

# ------------------------------------------------------------------- footer
fy = H - 26
d.line([(M, fy - 7), (W - M, fy - 7)], fill=RULE, width=1)
d.text(
    (M, fy),
    "Sources: BBC, Reuters, AP, Al Jazeera, Japan Today, SCMP, WSJ, ACCC, Finnhub — first reported 5–6 Dec 2026.  Drawn 6 Dec 2026 for make.fun news-image-20261206.",
    font=font(SANS, 10),
    fill=GREY,
)

img.save("/home/hatch/workspace/makefun/news1206-v2-build/entry.png", optimize=True)
print("saved; columns end at", cy, "sport ends at", ay, "footer at", fy)
