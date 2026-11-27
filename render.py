"""Draw the 27 November 2026 world-news front page as a 1024x1024 PNG.

Layout: a newspaper masthead naming Friday 27 November 2026, two hero
stories side by side with small drawn scenes, then 27 dated wire items
in three columns across seven regions, 29 stories in all. Everything is
drawn with PIL, so the output is fully deterministic: no clock, no random
numbers, no network, and PIL writes no time chunk, so two runs produce
byte-identical files. Every headline was checked live on 27 November
2026 against Reuters, BBC, CNN, the Associated Press, USA Today and the
Wall Street Journal.
"""
import os
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 28
COLOURS = {
    "paper": (248, 244, 233),
    "ink": (22, 26, 40),
    "navy": (18, 36, 68),
    "red": (176, 32, 32),
    "gold": (198, 158, 36),
    "teal": (13, 108, 108),
    "grey": (96, 98, 108),
    "white": (255, 255, 255),
    "green": (18, 118, 58),
    "brown": (118, 72, 22),
    "pale": (224, 228, 238),
    "amber": (242, 196, 58),
    "sea": (38, 92, 140),
    "sky": (150, 196, 228),
    "orange": (232, 116, 24),
}
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = "DejaVuSerif-Bold.ttf"
SERIF_REG = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"

TAG_COLOUR = {
    "MIDDLE EAST": "red",
    "EUROPE": "navy",
    "ASIA": "teal",
    "AMERICAS": "navy",
    "AFRICA": "brown",
    "MARKETS": "green",
    "SPORT": "red",
}

HEROES = [
    {
        "kicker": "STRAIT OF HORMUZ",
        "band": "red",
        "headline": "LNG carrier hits mine and explodes in the Strait of Hormuz",
        "deck": "IRGC says a second tanker hit a mine near Ghanam Island; jets fired warning shots at a US F-16.",
        "art": "tanker",
    },
    {
        "kicker": "UKRAINE  ·  WASHINGTON",
        "band": "navy",
        "headline": "Trump tells Putin to pull back aggression across Europe",
        "deck": "Trump says he asked Putin to end the war quickly and invited him to the G20 in Florida.",
        "art": "flags",
    },
]

# (region, headline) wire items, in reading order, column by column.
WIRE = [
    ("MIDDLE EAST", "Iran denies role in Kuwait drone attack that killed two Italians"),
    ("MIDDLE EAST", "Saudi coalition hits 50 Houthi targets after Jazan refinery strike"),
    ("MIDDLE EAST", "Gaza strikes kill 10 Palestinians, including a senior Hamas official"),
    ("MIDDLE EAST", "Thousands protest in Irbil as Baghdad seizes Kurdish oil fields"),
    ("MIDDLE EAST", "Turkey ratifies Mecca defence pact with Pakistan and Saudi Arabia"),
    ("EUROPE", "Russia fires 155 drones at Ukraine overnight; 110 shot down"),
    ("EUROPE", "Zelensky attacks 'strange' Trump-Putin friendship in BBC interview"),
    ("EUROPE", "EU summit ends with no budget deal; Ukraine loan put off to December"),
    ("EUROPE", "Spain's final election debate turns on housing before Sunday vote"),
    ("EUROPE", "Depardieu ordered to stand trial for rape and sexual assault"),
    ("ASIA", "Karachi building collapse toll rises to 7, with 14 still missing"),
    ("ASIA", "India busts cyberfraud ring and rescues 164 foreigners"),
    ("ASIA", "China and Japan hit back at Trump's new tariff plans"),
    ("ASIA", "Malaysia charges three soldiers over drug trafficking at air base"),
    ("AMERICAS", "Trump calls GDP figures 'fake' and demands Commerce inquiry"),
    ("AMERICAS", "Hundreds of thousands still without power after Thanksgiving storm"),
    ("AMERICAS", "Black Friday shoppers buy necessities as higher costs bite"),
    ("AMERICAS", "Mexico's president blasts DEA over tip lines on fentanyl"),
    ("AMERICAS", "Venezuela to scrap law barring opposition from public office"),
    ("AFRICA", "Congo Ebola outbreak passes 12,000 cases, with 5,904 dead"),
    ("AFRICA", "Guinea-Bissau junta delays return to civilian rule until 2028"),
    ("AFRICA", "Uganda to pull troops from DR Congo town amid diplomatic row"),
    ("AFRICA", "Ex-Kenyan governor jailed 25 years for girlfriend's murder"),
    ("MARKETS", "Oil nears $97 a barrel as Gulf tanker attacks continue"),
    ("MARKETS", "Chinese stocks post biggest daily rise in about two years"),
    ("SPORT", "Clashes mar European games as Macron condemns the violence"),
    ("SPORT", "F1 heads to Qatar amid Ferrari tension and a title rivalry"),
]


def load(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def wrap_text(draw, text, face, width):
    """Split text into as few lines as fit inside width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, face, colour, width, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    if leading is None:
        leading = face.size + 4
    for line in wrap_text(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=colour)
        y += leading
    return y


def draw_tanker_scene(draw, x, y, w, h):
    """A tanker on a dark sea with an explosion starburst and a mine."""
    sea = COLOURS["sea"]
    draw.rectangle([x, y, x + w, y + h], fill=(216, 228, 240))
    draw.rectangle([x, y + h * 0.55, x + w, y + h], fill=sea)
    for i in range(5):
        wx = x + 12 + i * (w - 24) // 4
        draw.arc([wx, y + h * 0.62, wx + 34, y + h * 0.78],
                 200, 340, fill=COLOURS["sky"], width=3)
    # Hull and deck.
    hx, hy = x + 18, y + h * 0.42
    draw.rectangle([hx, hy, hx + w * 0.52, hy + 22], fill=COLOURS["ink"])
    draw.polygon([(hx + w * 0.52, hy), (hx + w * 0.62, hy + 11),
                  (hx + w * 0.52, hy + 22)], fill=COLOURS["ink"])
    draw.rectangle([hx + 14, hy - 16, hx + 30, hy], fill=COLOURS["red"])
    draw.rectangle([hx + 44, hy - 10, hx + 58, hy], fill=COLOURS["white"])
    # Explosion starburst above the bow.
    ex, ey = x + w * 0.72, y + h * 0.30
    for r, col in ((30, COLOURS["orange"]), (20, COLOURS["amber"]),
                   (11, COLOURS["white"])):
        pts = []
        for k in range(16):
            ang = 3.14159 * k / 8.0
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((ex + rr * __import__("math").cos(ang),
                        ey + rr * __import__("math").sin(ang)))
        draw.polygon(pts, fill=col)
    # A spiked mine low in the water.
    mx, my = x + w * 0.82, y + h * 0.78
    draw.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=COLOURS["ink"])
    for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12), (-8, -8), (8, -8)):
        draw.line([mx, my, mx + dx, my + dy], fill=COLOURS["ink"], width=2)


def draw_flags_scene(draw, x, y, w, h):
    """Two simplified flags, US stripes and Russian tricolour, side by side."""
    draw.rectangle([x, y, x + w, y + h], fill=(216, 228, 240))
    fw, fh = w * 0.40, h * 0.52
    fx, fy = x + 14, y + h * 0.24
    for i in range(7):
        col = COLOURS["red"] if i % 2 == 0 else COLOURS["white"]
        draw.rectangle([fx, fy + i * fh / 7, fx + fw, fy + (i + 1) * fh / 7],
                       fill=col)
    draw.rectangle([fx, fy, fx + fw * 0.42, fy + fh * 4 / 7],
                   fill=COLOURS["navy"])
    for r in range(3):
        for c in range(4):
            sx = fx + 6 + c * (fw * 0.42 - 12) / 3
            sy = fy + 5 + r * (fh * 4 / 7 - 10) / 2
            draw.ellipse([sx, sy, sx + 4, sy + 4], fill=COLOURS["white"])
    rx = x + w - 14 - fw
    for i, col in enumerate((COLOURS["white"], (0, 90, 180), COLOURS["red"])):
        draw.rectangle([rx, fy + i * fh / 3, rx + fw, fy + (i + 1) * fh / 3],
                       fill=col)
    draw.rectangle([rx - 2, fy - 2, rx + fw + 2, fy + fh + 2],
                   outline=COLOURS["ink"], width=2)
    draw.rectangle([fx - 2, fy - 2, fx + fw + 2, fy + fh + 2],
                   outline=COLOURS["ink"], width=2)


def build():
    img = Image.new("RGB", (PAGE, PAGE), COLOURS["paper"])
    draw = ImageDraw.Draw(img)

    # Masthead.
    title = load(SERIF, 60)
    tw = draw.textlength("THE WORLD TODAY", font=title)
    draw.text(((PAGE - tw) / 2, 18), "THE WORLD TODAY",
              font=title, fill=COLOURS["ink"])
    draw.rectangle([MARGIN, 92, PAGE - MARGIN, 95], fill=COLOURS["ink"])
    draw.rectangle([MARGIN, 98, PAGE - MARGIN, 99], fill=COLOURS["ink"])
    date_face = load(SANS_BOLD, 21)
    dateline = "FRIDAY 27 NOVEMBER 2026  ·  29 STORIES  ·  7 REGIONS"
    dw = draw.textlength(dateline, font=date_face)
    draw.text(((PAGE - dw) / 2, 104), dateline, font=date_face,
              fill=COLOURS["red"])

    # Two hero panels.
    hero_y = 136
    hero_h = 272
    panel_w = (PAGE - 2 * MARGIN - 16) // 2
    for i, hero in enumerate(HEROES):
        px = MARGIN + i * (panel_w + 16)
        draw.rectangle([px, hero_y, px + panel_w, hero_y + hero_h],
                       fill=COLOURS["white"],
                       outline=COLOURS["ink"], width=2)
        band = COLOURS[hero["band"]]
        draw.rectangle([px, hero_y, px + panel_w, hero_y + 34], fill=band)
        kick = load(SANS_BOLD, 17)
        draw.text((px + 12, hero_y + 8), hero["kicker"], font=kick,
                  fill=COLOURS["white"])
        head = load(SERIF, 28)
        y = draw_wrapped(draw, px + 12, hero_y + 46, hero["headline"],
                         head, COLOURS["ink"], panel_w - 24, leading=34)
        deck = load(SANS, 16)
        y = draw_wrapped(draw, px + 12, y + 6, hero["deck"], deck,
                         COLOURS["grey"], panel_w - 24, leading=21)
        art_y = y + 6
        art_h = hero_y + hero_h - 8 - art_y
        if hero["art"] == "tanker":
            draw_tanker_scene(draw, px + 12, art_y, panel_w - 24, art_h)
        else:
            draw_flags_scene(draw, px + 12, art_y, panel_w - 24, art_h)

    # Wire section.
    wire_y = hero_y + hero_h + 18
    section = load(SANS_BOLD, 19)
    draw.text((MARGIN, wire_y), "THE WIRE", font=section,
              fill=COLOURS["ink"])
    draw.rectangle([MARGIN + 110, wire_y + 10, PAGE - MARGIN, wire_y + 12],
                   fill=COLOURS["gold"])
    col_w = (PAGE - 2 * MARGIN - 32) // 3
    items_y = wire_y + 30
    per_col = 9
    tag_face = load(SANS_BOLD, 12)
    head_face = load(SANS, 14)
    for col in range(3):
        cx = MARGIN + col * (col_w + 16)
        y = items_y
        for region, headline in WIRE[col * per_col:(col + 1) * per_col]:
            draw.text((cx, y), region, font=tag_face,
                      fill=COLOURS[TAG_COLOUR[region]])
            y += 14
            y = draw_wrapped(draw, cx, y, headline, head_face,
                             COLOURS["ink"], col_w, leading=18)
            y += 3
            draw.line([cx, y, cx + col_w, y], fill=COLOURS["pale"], width=1)
            y += 6

    # Footer.
    foot = load(SANS, 13)
    note = ("Sources: Reuters, BBC, CNN, Associated Press, USA Today, "
            "Wall Street Journal. Headlines checked live on 27 Nov 2026.")
    fw = draw.textlength(note, font=foot)
    draw.text(((PAGE - fw) / 2, PAGE - 24), note, font=foot,
              fill=COLOURS["grey"])
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    build().save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
