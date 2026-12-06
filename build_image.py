#!/usr/bin/env python3
"""Render the 6 December 2026 world-news broadsheet (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 243, 233)
INK = (18, 16, 14)
RED = (165, 28, 28)
NAVY = (24, 38, 74)
GREY = (90, 86, 78)
RULE = (60, 56, 50)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28  # margin

def center_text(y, text, font, fill=INK):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
    return y + font.size

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

# ---- Masthead ----
y = 10
y = center_text(y, "THE WORLD TODAY", F(SERIF_B, 38))
y += 2
d.line([(M, y), (W - M, y)], fill=INK, width=3); y += 5
y = center_text(y, "SUNDAY 6 DECEMBER 2026", F(SANS_B, 36), fill=RED)
y += 2
y = center_text(y, "One day's world news, as reported on 6 December 2026  ·  All times local to each story", F(SANS, 12), fill=GREY)
y += 6
d.line([(M, y), (W - M, y)], fill=INK, width=2); y += 8

# ---- Lead story ----
lead_h = 98
d.rectangle([(M, y), (W - M, y + lead_h)], outline=INK, width=2)
d.rectangle([(M, y), (M + 96, y + 20)], fill=RED)
d.text((M + 8, y + 3), "LEAD STORY", font=F(SANS_B, 12), fill=(255, 255, 255))
ly = y + 24
for line in wrap("US executes Fort Hood attacker Nidal Hasan by firing squad", F(SERIF_B, 27), W - 2 * M - 24):
    d.text((M + 12, ly), line, font=F(SERIF_B, 27), fill=INK); ly += 30
for line in wrap("First US military execution since 1961 — at Fort Hood, Texas, where Hasan shot dead 13 people in 2009. The Supreme Court refused a final bid to halt it.", F(SANS, 12), W - 2 * M - 24):
    d.text((M + 12, ly + 1), line, font=F(SANS, 12), fill=GREY); ly += 14
y += lead_h + 10

# ---- Story columns ----
COLS = 3
col_w = (W - 2 * M - (COLS - 1) * 14) // COLS
col_x = [M + i * (col_w + 14) for i in range(COLS)]

def story(x, yy, kicker, head, deck):
    d.text((x, yy), kicker.upper(), font=F(SANS_B, 10), fill=RED); yy += 12
    for line in wrap(head, F(SERIF_B, 14), col_w):
        d.text((x, yy), line, font=F(SERIF_B, 14), fill=INK); yy += 15
    for line in wrap(deck, F(SANS, 11), col_w):
        d.text((x, yy), line, font=F(SANS, 11), fill=(45, 42, 38)); yy += 12
    yy += 3
    d.line([(x, yy), (x + col_w, yy)], fill=RULE, width=1)
    return yy + 5

def section(x, yy, title):
    d.rectangle([(x, yy), (x + col_w, yy + 18)], fill=NAVY)
    d.text((x + 6, yy + 3), title, font=F(SANS_B, 12), fill=(255, 255, 255))
    return yy + 24

cy = [y, y, y]
# Column 1 — World & conflict
cy[0] = section(col_x[0], cy[0], "WORLD & CONFLICT")
cy[0] = story(col_x[0], cy[0], "Pakistan", "Mine attack: 8 hostages killed, gunmen dead",
    "Militants stormed Barrick's Reko Diq mine in Balochistan. Three foreigners (an Australian, two South Africans) and five Pakistanis were killed; forces killed all seven gunmen.")
cy[0] = story(col_x[0], cy[0], "China", "Tunnel fire kills 26 in Fujian",
    "A truck caught fire in the Jikeng tunnel on the Shenyang–Haikou expressway late Friday; 26 trapped people died, state media reported Saturday.")
cy[0] = story(col_x[0], cy[0], "Yemen / Saudi Arabia", "Coalition strikes back as Houthis threaten Riyadh",
    "The Saudi-led coalition launched a “decisive military response” to Houthi attacks on Saudi territory; the Houthis threatened Riyadh sites in turn.")
cy[0] = story(col_x[0], cy[0], "Iran war", "US F-16 down near Hormuz; pilot rescued",
    "A US F-16 crashed near the Strait of Hormuz on Friday. The pilot was rescued by an unmanned boat; the US is probing possible friendly fire.")
cy[0] = story(col_x[0], cy[0], "Ukraine", "MI6: 600,000+ Russian troops killed",
    "Britain's spy chief said 600,000+ Russian troops have been killed in Ukraine in nearly five years of war. Russian strikes killed 25 and damaged Germany's Kyiv embassy.")
cy[0] = story(col_x[0], cy[0], "Diplomacy", "UN chief: Hormuz could reopen",
    "Outgoing UN chief António Guterres told a Doha forum the US–Iran conflict could end if Iran reopened Hormuz and the US accepted Iran's enrichment rights.")
cy[0] = story(col_x[0], cy[0], "Lebanon", "Hezbollah launches political movement",
    "After days of supporter protests in Beirut, Hezbollah launched a political movement to defend its existence, deepening tensions with Lebanon's government.")
cy[0] = story(col_x[0], cy[0], "Cuba", "Havana condemns leaflet plane",
    "President Díaz-Canel called a plane dropping “freedom” leaflets over Havana a “counterrevolutionary provocation” violating Cuba's airspace.")

# Column 2 — Politics, tech, business
cy[1] = section(col_x[1], cy[1], "POLITICS · TECH · MONEY")
cy[1] = story(col_x[1], cy[1], "United States", "Democrats use Iran war as shutdown leverage",
    "Democrats believe they have leverage to curb Trump's Iran war in talks before next week's funding deadline, which could shut the government.")
cy[1] = story(col_x[1], cy[1], "Artificial intelligence", "OpenAI and Anthropic: AI found flaws in internet cryptography",
    "Both labs said unreleased models found weaknesses in the maths behind internet security and disclosed them to the US government. Britain's spy chief urged leaders to “act now” on AI risks.")
cy[1] = story(col_x[1], cy[1], "Space / China", "China tested satellite missile interception",
    "Reuters: China used the Shiyan-33 satellite in late October to launch a projectile at a ground-fired missile — the first known test of its kind.")
cy[1] = story(col_x[1], cy[1], "Nvidia", "Nvidia delays filing; Huang under investigation",
    "Nvidia delayed its 10-Q over control weaknesses; CEO Jensen Huang is under independent investigation and said “I don't recall” 138 times in testimony.")
cy[1] = story(col_x[1], cy[1], "Markets", "Bitcoin near $43,000, halved in a month",
    "Bitcoin traded near $43,195 early Sunday (00:07 UTC), down 3.6% on the day amid AI-encryption fears. The US lost 6,000 jobs in November.")
cy[1] = story(col_x[1], cy[1], "Chips", "TSMC breaks ground on fifth Arizona fab",
    "TSMC began its fifth Arizona fab with Trump attending; total US investment $265 billion. Trump warned of 300% tariffs for firms not building in the US.")
cy[1] = story(col_x[1], cy[1], "White House", "Mike Waltz named press secretary",
    "UN Ambassador Mike Waltz, of the “Signalgate” leak, becomes White House press secretary from 1 January, Trump announced Friday.")

# Column 3 — Justice, people, planet
cy[2] = section(col_x[2], cy[2], "JUSTICE · PEOPLE · PLANET")
cy[2] = story(col_x[2], cy[2], "US courts", "Bolton jailed 6 months; Mangione seeks 25-year cap",
    "Ex-Trump adviser John Bolton got six months for mishandling classified material. Luigi Mangione's lawyers seek at most 25 years; he wrote he is “not a hero”.")
cy[2] = story(col_x[2], cy[2], "Weather — USA", "Storm complex: tornado risk across the South",
    "A second storm wave brought tornado and flood risk to the southern US through Sunday; 4+ have died in flash floods since 1 December.")
cy[2] = story(col_x[2], cy[2], "Mediterranean", "Migrant boat capsizes off Tunisia, 23 dead",
    "At least 23 people died when a migrant boat sank off Tunisia's coast, officials and aid groups reported.")
cy[2] = story(col_x[2], cy[2], "Greece", "Tax site taken offline in cyber-attack",
    "Greece took its national tax site offline after a cyber-attack on government systems; the hack's extent is under investigation.")
cy[2] = story(col_x[2], cy[2], "Health — USA", "Second child dies of congenital measles",
    "A second US child died of congenital measles as the CDC issued its first measles alert in over a year.")
cy[2] = story(col_x[2], cy[2], "Culture", "Trump pardons Billie Holiday; forest renamed for John Wayne",
    "Trump posthumously pardoned Billie Holiday, 80 years after her narcotics conviction, and renamed a California forest for John Wayne.")
cy[2] = story(col_x[2], cy[2], "Also today", "Doha Forum opens; Taiwan standoff; Lagarde to WEF",
    "Syria's president arrived for the Doha Forum 2026. Taiwan's premier refused to countersign bills an 11th time. Christine Lagarde was elected WEF chair.")

# ---- Sports ticker ----
ty = max(cy) + 2
d.line([(M, ty), (W - M, ty)], fill=INK, width=2); ty += 6
d.text((M, ty), "SPORT  ·  SATURDAY'S RESULTS", font=F(SANS_B, 13), fill=NAVY); ty += 18
sports = ("Premier League: Chelsea 3–0 Liverpool · Bournemouth 0–2 Hull · Aston Villa 3–3 Crystal Palace · Leeds 2–1 Ipswich    "
          "Bundesliga: Bayern 1–0 Paderborn · Leverkusen 3–1 Gladbach    Serie A: Bologna 1–0 Roma    Ligue 1: Toulouse 0–2 PSG    "
          "US college football: Utah 34–33 Texas Tech (Big 12 title) · Boise State 28–17 San Diego State (Pac-12 title) · New Mexico 30–27 North Dakota State (Mountain West)    "
          "Baseball: MLB lockout begins")
for line in wrap(sports, F(SANS, 11), W - 2 * M):
    d.text((M, ty), line, font=F(SANS, 11), fill=INK); ty += 13

# ---- Footer ----
fy = H - 30
d.line([(M, fy - 8), (W - M, fy - 8)], fill=RULE, width=1)
d.text((M, fy), "Sources: BBC, Reuters, AP, Al Jazeera, Japan Today, SCMP, WSJ, Finnhub — stories first reported 5–6 Dec 2026.  Image drawn 6 Dec 2026 for make.fun news-image-20261206.", font=F(SANS, 10), fill=GREY)

img.save("/home/hatch/workspace/makefun/news1206-1206-build/entry.png", optimize=True)
print("saved, bottom ticker ends at", ty)
