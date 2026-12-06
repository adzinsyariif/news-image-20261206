#!/usr/bin/env python3
"""Draw the Sunday 6 December 2026 world-news front page (1024x1024).

Version 3: fewer, bigger stories than v2. The date and the lead
headline stay readable at thumbnail size; the day-in-numbers band
carries six large figures; three columns hold six short cards each
with larger type; an also-today ticker and a sports band close the
page. Pure PIL, fixed fonts, no randomness, no timestamps, so
every render produces the same bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 234)
INK = (18, 16, 14)
RED = (168, 26, 26)
NAVY = (24, 40, 74)
TEAL = (12, 104, 104)
GREY = (92, 87, 78)
BODY = (40, 37, 32)
RULE = (74, 69, 60)
WHITE = (255, 255, 255)
PALE = (206, 232, 232)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 26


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


# ------------------------------------------------------------------ masthead
y = 8
y = centered(y, "THE WORLD TODAY", font(SERIF_B, 40))
y += 4
d.line([(M, y), (W - M, y)], fill=INK, width=3)
y += 7
y = centered(y, "SUNDAY 6 DECEMBER 2026", font(SANS_B, 46), fill=RED)
y += 4
y = centered(
    y,
    "One day's world news — events that happened, or were first reported, on 6 December 2026",
    font(SANS, 13),
    fill=GREY,
)
y += 7
d.line([(M, y), (W - M, y)], fill=INK, width=2)
y += 10

# ---------------------------------------------------------------- lead story
lead_h = 110
d.rectangle([(M, y), (W - M, y + lead_h)], outline=INK, width=2)
d.rectangle([(M, y), (M + 116, y + 23)], fill=RED)
d.text((M + 9, y + 4), "LEAD STORY", font=font(SANS_B, 13), fill=WHITE)
panel_w = 168
panel_x = W - M - panel_w
d.rectangle([(panel_x, y), (W - M, y + lead_h)], fill=NAVY)
d.text((panel_x + 15, y + 12), "FIRST SINCE", font=font(SANS_B, 14), fill=WHITE)
d.text((panel_x + 15, y + 29), "1961", font=font(SERIF_B, 50), fill=WHITE)
d.text((panel_x + 15, y + 86), "65 years ago", font=font(SANS, 13), fill=(190, 200, 220))
ly = y + 28
head_w = panel_x - M - 26
for line in wrap(
    "US executes Fort Hood killer Nidal Hasan by firing squad",
    font(SERIF_B, 28),
    head_w,
):
    d.text((M + 13, ly), line, font=font(SERIF_B, 28), fill=INK)
    ly += 31
for line in wrap(
    "At the Texas base where Hasan killed 13 in 2009. The Supreme Court refused a final halt.",
    font(SANS, 13),
    head_w,
):
    d.text((M + 13, ly + 1), line, font=font(SANS, 13), fill=BODY)
    ly += 15
y += lead_h + 10

# ------------------------------------------------------------- day in numbers
band_h = 72
d.rectangle([(M, y), (W - M, y + band_h)], fill=TEAL)
d.text((M + 11, y + 7), "THE DAY IN NUMBERS", font=font(SANS_B, 13), fill=WHITE)
numbers = [
    ("26", "dead in China\ntunnel fire"),
    ("5", "tankers ablaze at\nHormuz, Iran says"),
    ("600,000+", "Russian troops\nkilled, MI6 says"),
    ("$43,195", "Bitcoin, halved\nin a month"),
    ("1.4M", "displaced in\nflooded Gaza camps"),
    ("8", "killed at\nPakistan mine"),
]
cell_w = (W - 2 * M) // len(numbers)
for i, (big, small) in enumerate(numbers):
    cx = M + i * cell_w
    if i:
        d.line([(cx, y + 9), (cx, y + band_h - 9)], fill=(62, 142, 142), width=1)
    d.text((cx + 11, y + 24), big, font=font(SERIF_B, 24), fill=WHITE)
    sy = y + 50
    for part in small.split("\n"):
        d.text((cx + 11, sy), part, font=font(SANS, 10), fill=PALE)
        sy += 11
y += band_h + 11

# ------------------------------------------------------------------- columns
COLS = 3
gap = 16
col_w = (W - 2 * M - (COLS - 1) * gap) // COLS
col_x = [M + i * (col_w + gap) for i in range(COLS)]


def section(x, yy, title):
    d.rectangle([(x, yy), (x + col_w, yy + 21)], fill=NAVY)
    d.text((x + 7, yy + 4), title, font=font(SANS_B, 13), fill=WHITE)
    return yy + 28


def card(x, yy, kicker, head, deck):
    d.text((x, yy), kicker.upper(), font=font(SANS_B, 11), fill=RED)
    yy += 13
    for line in wrap(head, font(SERIF_B, 17), col_w):
        d.text((x, yy), line, font=font(SERIF_B, 17), fill=INK)
        yy += 17
    for line in wrap(deck, font(SANS, 12), col_w):
        d.text((x, yy), line, font=font(SANS, 12), fill=BODY)
        yy += 12
    yy += 2
    d.line([(x, yy), (x + col_w, yy)], fill=RULE, width=1)
    return yy + 4


cy = [y, y, y]

cy[0] = section(col_x[0], cy[0], "WAR & WORLD")
cy[0] = card(col_x[0], cy[0], "Iran war · Hormuz", "Iran: five tankers ablaze in the strait",
             "Tehran said tankers hit mines at Hormuz; claims unverified. A US F-16 went down nearby Friday; a drone boat saved the pilot.")
cy[0] = card(col_x[0], cy[0], "Pakistan", "Mine attack kills 8; gunmen dead",
             "Militants seized Barrick's Reko Diq gold mine in Balochistan; an Australian and two South Africans died.")
cy[0] = card(col_x[0], cy[0], "China", "Expressway tunnel fire kills 26",
             "A truck burned in Fujian's Jikeng tunnel on the Shenyang–Haikou expressway late Friday, state media said.")
cy[0] = card(col_x[0], cy[0], "Ukraine", "MI6: 600,000+ Russian troops killed",
             "Britain's spy chief gave the toll as Russian strikes hit Kyiv and damaged Germany's embassy.")
cy[0] = card(col_x[0], cy[0], "Gaza", "Rain floods camps of 1.4M displaced",
             "Winter rain swamped tent camps; aid groups warn of cold and disease as shelter materials stay restricted.")
cy[0] = card(col_x[0], cy[0], "The Gambia", "Barrow seeks third term; results due",
             "Gambians voted Saturday with glass marbles in drums. Early results put President Barrow ahead in Banjul.")

cy[1] = section(col_x[1], cy[1], "POWER · TECH · MONEY")
cy[1] = card(col_x[1], cy[1], "Israel", "Eisenkot races Sunday deadline",
             "He welcomed six Bennett-party defectors as his bloc reached 48 of 61 seats needed to replace Netanyahu; no extension.")
cy[1] = card(col_x[1], cy[1], "Diplomacy · Doha", "UN chief: Hormuz could reopen",
             "Guterres told the Doha Forum a deal needs the strait reopened. Saudi, Egyptian, Pakistani and Turkish ministers met on mediation.")
cy[1] = card(col_x[1], cy[1], "Artificial intelligence", "AI found flaws in internet cryptography",
             "OpenAI and Anthropic said unreleased models found weaknesses and told Washington. MI6 warned of 'catastrophic' AI risks.")
cy[1] = card(col_x[1], cy[1], "Nvidia", "Nvidia delays filing; Huang probed",
             "The 10-Q slipped over control weaknesses. Huang said 'I don't recall' 138 times in closed-door testimony.")
cy[1] = card(col_x[1], cy[1], "Markets", "Bitcoin halved in a month",
             "$43,195 early Sunday, down 3.6% on the day. The US lost 6,000 jobs in November.")
cy[1] = card(col_x[1], cy[1], "Chips", "TSMC starts fifth Arizona fab",
             "Total US investment $265 billion with Trump attending. He warned of 300% tariffs on firms building abroad.")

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
cy[2] = card(col_x[2], cy[2], "Asia-Pacific", "Anwar–Wong retreat; Woolworths misled",
             "Malaysia–Singapore leaders met in Ipoh; RTS Link due early 2027. Australia's court ruled Woolworths misled shoppers.")

# --------------------------------------------------------------- also ticker
ay = max(cy) + 3
d.line([(M, ay), (W - M, ay)], fill=INK, width=2)
ay += 7
d.text((M, ay), "ALSO TODAY", font=font(SANS_B, 13), fill=NAVY)
also = ("Yemen–Saudi: coalition hits back, Riyadh threatened  ·  Lebanon: Hezbollah launches political movement  ·  "
        "Europe: France halves Russian tourist visas  ·  Greece: tax site offline after cyber-attack  ·  "
        "India: quota bill clears Parliament  ·  NASA: Europa Clipper swings by Earth  ·  "
        "Venezuela: Machado's convoy pelted  ·  Cuba condemns leaflet plane")
for line in wrap(also, font(SANS, 12), W - 2 * M - 118):
    d.text((M + 118, ay), line, font=font(SANS, 12), fill=BODY)
    ay += 13
ay += 4

# --------------------------------------------------------------------- sport
d.line([(M, ay), (W - M, ay)], fill=INK, width=2)
ay += 7
d.text((M, ay), "SPORT  ·  SATURDAY'S RESULTS, SUNDAY'S FINALE", font=font(SANS_B, 14), fill=NAVY)
ay += 21
sport = ("F1 Abu Dhabi: Hadjar takes first pole, champion Antonelli 2nd — season finale today  ·  "
         "NBA Cup: Wembanyama 40 as Spurs beat Mavericks 129–122; Hawks beat 76ers 107–98  ·  "
         "Football: Chelsea 3–0 Liverpool · Barcelona 4–1 Celta Vigo · Villa 3–3 Palace · Bayern 1–0 Paderborn · Toulouse 0–2 PSG  ·  "
         "US college: Indiana beats UCLA 31–21 for Big Ten title  ·  Baseball: MLB lockout begins")
for line in wrap(sport, font(SANS, 12), W - 2 * M):
    d.text((M, ay), line, font=font(SANS, 12), fill=INK)
    ay += 13

# -------------------------------------------------------------------- footer
fy = H - 28
d.line([(M, fy - 8), (W - M, fy - 8)], fill=RULE, width=1)
d.text(
    (M, fy),
    "Sources: BBC, Reuters, AP, Al Jazeera, Arab News, Japan Today, SCMP, ACCC, Finnhub — first reported 5–6 Dec 2026.  Drawn 6 Dec 2026 for make.fun news-image-20261206.",
    font=font(SANS, 10),
    fill=GREY,
)

img.save("/home/hatch/workspace/makefun/news1206-v3-build/entry.png", optimize=True)
print("saved; columns end at", cy, "sport ends at", ay, "footer at", fy)
