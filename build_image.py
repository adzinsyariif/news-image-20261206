#!/usr/bin/env python3
"""Draw the Sunday 6 December 2026 front page (v7).

v7 merges the full breadth of the 16-card page with the cleaner craft
of the 8-card page: same sixteen stories plus ticker and sport, but
with a strict hierarchy, larger card headlines, short decks, rounded
cards and one consistent pictogram style, so every headline stays
readable when the page is shrunk to about 300 px.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W = H = 1024
OUT = Path(__file__).resolve().parent / "entry.png"

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def f(path, size):
    return ImageFont.truetype(path, size)

CREAM = (248, 245, 238)
INK = (26, 26, 26)
NAVY = (16, 32, 66)
TEAL = (7, 105, 100)
RED = (178, 24, 28)
GOLD = (255, 201, 77)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
CARD = (255, 253, 248)
BORDER = (196, 188, 172)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def text_w(txt, font):
    return d.textbbox((0, 0), txt, font=font)[2]

def centered(y, txt, font, fill):
    d.text(((W - text_w(txt, font)) // 2, y), txt, font=font, fill=fill)

def wrap(txt, font, max_w):
    words, lines, cur = txt.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

# ---- masthead ----
centered(10, "THE WORLD TODAY", f(SERIF_B, 34), INK)
d.rectangle([24, 52, W - 24, 55], fill=INK)
centered(60, "SUNDAY 6 DECEMBER 2026", f(SERIF_B, 52), RED)
centered(120, "The day's world news in one page — what happened, or was first reported, on 6 December 2026", f(SANS, 13), GREY)
d.rectangle([24, 142, W - 24, 143], fill=INK)

# ---- lead story ----
d.rounded_rectangle([24, 152, W - 24, 284], 10, fill=NAVY)
# target pictogram
cx, cy = 84, 204
for r, col in ((30, WHITE), (20, NAVY), (11, WHITE)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=4)
d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=GOLD)
d.line([cx - 38, cy, cx - 32, cy], fill=WHITE, width=3)
d.line([cx + 32, cy, cx + 38, cy], fill=WHITE, width=3)
d.text((46, 252), "GAZA CITY", font=f(SANS_B, 11), fill=WHITE)
d.text((138, 164), "LEAD STORY  ·  MIDDLE EAST — EARLY SUNDAY", font=f(SANS_B, 12), fill=GOLD)
lead_f = f(SERIF_B, 29)
for i, ln in enumerate(["Israel says it killed Hamas's military chief", "in an overnight Gaza strike"]):
    d.text((138, 186 + i * 34), ln, font=lead_f, fill=WHITE)
deck_f = f(SANS, 12)
for i, ln in enumerate(wrap("Nafez Sbeih, the fifth head of Hamas's armed wing since 2023, was killed in a strike on an apartment building, Israel said; Hamas confirmed his death on Sunday. Medics said six people died, including two children.", deck_f, 838)):
    d.text((138, 258 + i * 14), ln, font=deck_f, fill=(205, 214, 230))

# ---- day in numbers ----
d.rounded_rectangle([24, 292, W - 24, 346], 8, fill=TEAL)
nums = [("5", "tankers ablaze at\nHormuz — Iran says"),
        ("12", "killed in Russian\nstrikes on Ukraine"),
        ("26", "dead in China\ntunnel fire"),
        ("8", "hostages killed at\nPakistan mine"),
        ("11,130", "more Gaza tents\nflooded in storm"),
        ("1.53M", "teen accounts cut\nin Australia — Meta")]
col_w = (W - 48) // 6
for i, (n, lab) in enumerate(nums):
    x = 24 + i * col_w + 12
    d.text((x, 298), n, font=f(SERIF_B, 24), fill=WHITE)
    for j, ln in enumerate(lab.split("\n")):
        d.text((x, 326 + j * 11), ln, font=f(SANS, 9), fill=(180, 225, 218))
    if i:
        d.line([24 + i * col_w, 300, 24 + i * col_w, 338], fill=(60, 140, 132), width=1)

# ---- 16 cards ----
# (kicker, headline, deck, accent colour)
cards = [
 ("IRAN WAR — HORMUZ", "Iran: five tankers ablaze in the strait",
  "Tehran said tankers exploded during ship-to-ship transfers. Claims unverified; UKMTO reported vessels struck near Fujairah.", RED),
 ("UKRAINE", "Strikes kill 12; Dnipro dam targeted",
  "Missiles hit Kyiv and the Kaniv hydro plant; its road closed. Pope Leo condemned attacks on civilians on Sunday.", (30, 58, 120)),
 ("PAKISTAN", "Mine siege ends: 8 hostages killed",
  "Militants seized Barrick's Reko Diq gold mine in Balochistan. The dead include an Australian and two South Africans.", (170, 120, 20)),
 ("CHINA", "Tunnel fire kills 26",
  "A truck burned in Fujian's Jikeng tunnel on the Shenyang–Haikou expressway; most of the dead were bus passengers, CCTV said.", RED),
 ("ISRAEL — POLITICS", "Eisenkot races midnight deadline",
  "He must tell the president by midnight Sunday if he can form a government to replace Netanyahu. His bloc held 47–48 of 61 seats needed.", (52, 48, 120)),
 ("USA — POLITICS", "Schumer to retire in 2028",
  "\"It's time to pass the torch,\" the 76-year-old Senate Democratic leader told the NYT, days after winning re-election as leader.", (22, 110, 60)),
 ("THE GAMBIA", "Barrow leads marble count",
  "With 64% of results in by Sunday morning, President Barrow held 49.9% seeking a third term. No winner declared yet.", (170, 120, 20)),
 ("GAZA — HUMANITARIAN", "Rain floods displaced camps",
  "Storms flooded tents across Gaza; officials said 11,130 more tents were hit overnight. Pope Leo appealed for urgent relief.", TEAL),
 ("USA — JUSTICE", "First military execution since 1961",
  "Fort Hood shooter Nidal Hasan was executed by firing squad on Saturday at the base where he killed 13 in 2009. The Supreme Court refused a halt.", NAVY),
 ("ARTIFICIAL INTELLIGENCE", "AI found flaws in internet encryption",
  "OpenAI and Anthropic said unreleased models found weaknesses in the maths behind online encryption, and told Washington.", TEAL),
 ("AUSTRALIA — TECH POLICY", "Meta cut 1.53M teen accounts",
  "Meta said Sunday it had barred 1,536,000 under-16 accounts in the first year of Australia's world-first social media ban.", RED),
 ("MONEY", "Bitcoin down ~27% in a week",
  "Bitcoin traded near $43,800 on Sunday after a quantum-scare sell-off. US employers cut 6,000 jobs in November, AP reported.", (170, 120, 20)),
 ("WEATHER — USA", "Tornado outbreak hits the South",
  "Storms tore through southern states overnight; by Sunday morning 77 tornado warnings had been issued, with more strong tornadoes forecast east.", TEAL),
 ("HEALTH — USA", "Measles deaths reach 17",
  "Indiana on Friday announced its first measles death in decades, a baby born with the virus; the CDC issued its first measles alert in over a year.", RED),
 ("DIPLOMACY — DOHA", "UN chief: Hormuz could reopen",
  "At the Doha Forum on Saturday, Guterres said the strait could reopen if the US accepts Iran's capped civilian enrichment under inspection.", NAVY),
 ("US COURTS", "Bolton jailed; Mangione seeks cap",
  "Ex-aide John Bolton got six months on Friday over classified diaries. On Saturday Luigi Mangione asked for at most 25 years; prosecutors seek life.", NAVY),
]

def icon(kind, x, y, col):
    """Tiny pictograms, drawn per card index."""
    if kind == 0:  # flame
        d.polygon([(x+9,y+1),(x+15,y+12),(x+13,y+18),(x+5,y+18),(x+3,y+12)], fill=col)
    elif kind == 1:  # waves/dam
        d.rectangle([x+2,y+3,x+16,y+9], fill=col)
        d.arc([x+2,y+8,x+10,y+16], 180, 360, fill=col, width=2)
        d.arc([x+9,y+8,x+17,y+16], 180, 360, fill=col, width=2)
    elif kind == 2:  # pick
        d.line([x+4,y+15,x+13,y+6], fill=col, width=3)
        d.arc([x+6,y+1,x+18,y+11], 300, 130, fill=col, width=3)
    elif kind == 3:  # tunnel arch
        d.arc([x+2,y+3,x+16,y+17], 180, 360, fill=col, width=3)
        d.line([x+2,y+10,x+2,y+17], fill=col, width=3)
        d.line([x+16,y+10,x+16,y+17], fill=col, width=3)
    elif kind == 4:  # clock
        d.ellipse([x+2,y+2,x+16,y+16], outline=col, width=2)
        d.line([x+9,y+9,x+9,y+4], fill=col, width=2)
        d.line([x+9,y+9,x+13,y+11], fill=col, width=2)
    elif kind == 5:  # star
        pts=[(9,1),(11,7),(17,7),(12,11),(14,17),(9,13),(4,17),(6,11),(1,7),(7,7)]
        d.polygon([(x+a,y+b) for a,b in pts], fill=col)
    elif kind == 6:  # marbles
        for a,b in ((5,5),(12,5),(8,12)):
            d.ellipse([x+a,y+b,x+a+5,y+b+5], fill=col)
    elif kind == 7:  # tent
        d.polygon([(x+9,y+2),(x+17,y+16),(x+1,y+16)], outline=col, width=2)
        d.polygon([(x+9,y+8),(x+12,y+16),(x+6,y+16)], fill=col)
    elif kind == 8:  # scales
        d.line([x+9,y+2,x+9,y+13], fill=col, width=2)
        d.line([x+2,y+4,x+16,y+4], fill=col, width=2)
        d.polygon([(x+2,y+4),(x+5,y+4),(x+3,y+9)], fill=col)
        d.polygon([(x+13,y+4),(x+16,y+4),(x+15,y+9)], fill=col)
        d.line([x+5,y+16,x+13,y+16], fill=col, width=2)
    elif kind == 9:  # lock
        d.rectangle([x+3,y+8,x+15,y+17], fill=col)
        d.arc([x+5,y+2,x+13,y+10], 180, 360, fill=col, width=2)
        d.ellipse([x+8,y+11,x+11,y+14], fill=WHITE)
    elif kind == 10:  # slash badge
        d.ellipse([x+2,y+2,x+16,y+16], outline=col, width=2)
        d.line([x+5,y+14,x+14,y+4], fill=col, width=2)
    elif kind == 11:  # down arrow
        d.polygon([(x+3,y+3),(x+10,y+3),(x+10,y+8),(x+14,y+8),(x+7,y+16),(x+1,y+8),(x+3,y+8)], fill=col)
    elif kind == 12:  # tornado
        for i,w_ in enumerate((14,11,8,5)):
            d.line([x+9-w_//2, y+2+i*4, x+9+w_//2, y+2+i*4], fill=col, width=3)
    elif kind == 13:  # cross
        d.rectangle([x+7,y+2,x+11,y+16], fill=col)
        d.rectangle([x+2,y+7,x+16,y+11], fill=col)
    elif kind == 14:  # globe-ish
        d.ellipse([x+2,y+2,x+16,y+16], outline=col, width=2)
        d.line([x+2,y+9,x+16,y+9], fill=col, width=1)
        d.arc([x+6,y+2,x+12,y+16], 90, 270, fill=col, width=1)
    else:  # gavel
        d.line([x+3,y+15,x+10,y+8], fill=col, width=3)
        d.rectangle([x+8,y+2,x+15,y+7], fill=col)

gx, gy, gw, gh, gap = 24, 354, 238, 134, 7
kick_f, head_f, deck2_f = f(SANS_B, 9), f(SERIF_B, 16), f(SANS, 10)
for i, (kick, head, deck, accent) in enumerate(cards):
    r, c = divmod(i, 4)
    x = gx + c * (gw + gap)
    y = gy + r * (gh + gap)
    d.rounded_rectangle([x, y, x + gw, y + gh], 6, fill=CARD, outline=BORDER, width=1)
    d.rectangle([x + 6, y, x + gw - 6, y + 3], fill=accent)
    d.rounded_rectangle([x + 8, y + 9, x + 30, y + 31], 4, fill=accent)
    icon(i, x + 10, y + 11, WHITE)
    d.text((x + 36, y + 14), kick, font=kick_f, fill=accent)
    hy = y + 36
    for ln in wrap(head, head_f, gw - 16)[:2]:
        d.text((x + 8, hy), ln, font=head_f, fill=INK)
        hy += 19
    for ln in wrap(deck, deck2_f, gw - 16)[:4]:
        d.text((x + 8, hy + 2), ln, font=deck2_f, fill=(60, 60, 60))
        hy += 12

# ---- also today ticker ----
ty = gy + 4 * (gh + gap) + 2
d.line([24, ty, W - 24, ty], fill=INK, width=1)
tick = ("Yemen: Houthis threaten Riyadh tower and Aramco HQ · Lebanon: Hezbollah launches political campaign · "
        "Europe: France to halve tourist visas for Russians · Ecuador: El Niño rains flood, 1 dead, 3 missing · "
        "USA: Waltz named press secretary from 1 January (Friday) · Asia: Malaysia–Singapore leaders back RTS Link for Feb 2027 (Saturday)")
d.text((24, ty + 5), "ALSO TODAY", font=f(SANS_B, 10), fill=RED)
for i, ln in enumerate(wrap(tick, f(SANS, 10), W - 130)[:2]):
    d.text((108, ty + 5 + i * 13), ln, font=f(SANS, 10), fill=INK)

# ---- sport ----
sy = ty + 34
d.rounded_rectangle([24, sy, W - 24, sy + 40], 8, fill=(20, 20, 20))
d.text((38, sy + 5), "SPORT — FORMULA 1 FINALE, ABU DHABI", font=f(SANS_B, 11), fill=GOLD)
sport = "Verstappen passed Piastri on the penultimate lap to win; champion Antonelli third, polesitter Hadjar eighth."
d.text((38, sy + 21), sport, font=f(SANS, 11), fill=WHITE)

d.text((24, H - 22), "Sources: Reuters, AP, CNN, BBC, CCTV, UKMTO, Meta, CDC, Fox Weather, Autosport — happened or first reported 6 Dec 2026 (Hasan Sat 5 Dec). Drawn for make.fun news-image-20261206.", font=f(SANS, 8), fill=GREY)

img.save(OUT, optimize=True)
print("wrote", OUT)
