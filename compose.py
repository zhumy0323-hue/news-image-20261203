#!/usr/bin/env python3
"""Compose the news-image-20261203 front page: a 1024x1024 PNG summing up
Thursday 3 December 2026, drawn with PIL from the generated lead photo and
crisp vector text. Run: python3 compose.py  ->  writes entry.png next to it."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (245, 240, 230)
INK = (20, 20, 20)
RED = (166, 30, 34)
NAVY = (27, 42, 65)
GREY = (90, 86, 78)
AQUA = (126, 196, 188)
RULE = (60, 56, 48)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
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


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # --- top red bar ---
    d.rectangle([0, 0, W, 8], fill=RED)

    # --- masthead ---
    mast = font(SERIF, 68)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 16), title, font=mast, fill=INK)
    d.line([36, 102, W - 36, 102], fill=RULE, width=2)
    d.line([36, 106, W - 36, 106], fill=RULE, width=1)

    # --- dateline row ---
    dl = font(SANS_B, 19)
    d.text((36, 116), "THURSDAY, 3 DECEMBER 2026", font=dl, fill=RED)
    right = "THE DAY'S WORLD NEWS IN ONE IMAGE"
    d.text((W - 36 - d.textlength(right, font=dl), 116), right, font=dl, fill=NAVY)

    # --- lead photo: armoured train crossing a bridge, Beijing at dusk ---
    photo = Image.open("assets/lead-train.png").convert("RGB")
    photo = photo.resize((W, int(photo.height * W / photo.width)), Image.LANCZOS)
    photo = photo.crop((0, 130, W, 130 + 350))
    page.paste(photo, (0, 142))
    d.line([0, 142, W, 142], fill=INK, width=2)
    d.line([0, 492, W, 492], fill=INK, width=2)

    # --- lead story ---
    kick = font(SANS_B, 20)
    d.text((36, 504), "CHINA  ·  NORTH KOREA  —  STATE VISIT ENDS", font=kick, fill=RED)
    head = font(SERIF, 47)
    y = draw_lines(d, ["KIM HEADS HOME AFTER", "HISTORIC BEIJING VISIT"],
                   36, 530, head, INK, 50)
    deck = font(SERIF_IT, 21)
    deck_lines = wrap(d, "First state visit by a North Korean leader since 1982 ends — "
                         "Xi gave a 21-gun salute and a banquet; Seoul expects Kim "
                         "back in Pyongyang today.", deck, W - 72)
    draw_lines(d, deck_lines, 36, y + 2, deck, (50, 48, 44), 27)

    # --- rule above the obituaries ---
    d.line([36, 692, W - 36, 692], fill=RULE, width=2)

    # --- two obituary columns ---
    col_w = 466
    xs = [36, 522]
    obits = [
        ("OBITUARY  ·  BUSINESS", "BUFFETT DIES AT 96",
         "The \u201cOracle of Omaha\u201d built Berkshire Hathaway into a "
         "$1.2 trillion empire. He died peacefully on Tuesday; tributes "
         "pour in."),
        ("OBITUARY  ·  CINEMA", "CAINE DIES AT 93",
         "Two-time Oscar winner, star of \u201cAlfie\u201d, \u201cZulu\u201d and "
         "\u201cThe Dark Knight\u201d, died at home in London, aged 93, "
         "surrounded by his family."),
    ]
    for x, (kicker, headline, body) in zip(xs, obits):
        d.text((x, 704), kicker, font=kick, fill=RED)
        d.text((x, 730), headline, font=font(SERIF, 33), fill=INK)
        body_lines = wrap(d, body, font(SANS, 19), col_w)
        draw_lines(d, body_lines, x, 772, font(SANS, 19), (50, 48, 44), 24)

    # --- rule above the bottom row ---
    d.line([36, 852, W - 36, 852], fill=RULE, width=2)

    # --- three small stories ---
    thirds = [
        ("WASHINGTON", "EPSTEIN FILES BILL\nHEADS TO TRUMP",
         "Senate passes it unanimously; the House voted 419\u20134. It lets "
         "victims and states sue for withheld files."),
        ("UKRAINE", "KYIV HIT IN\nRUSSIAN STRIKES",
         "German embassy damaged; at least 19 killed in strikes on Kyiv "
         "and Kharkiv."),
        ("CULTURE", "PANTONE PICKS\n\u201cAQUA SPLASH\u201d",
         "The 2027 Colour of the Year \u2014 a pale blue-green \u2014 goes on "
         "show in Miami today."),
    ]
    txs = [36, 360, 684]
    for x, (kicker, headline, body) in zip(txs, thirds):
        d.text((x, 860), kicker, font=font(SANS_B, 17), fill=RED)
        hy = draw_lines(d, headline.split("\n"), x, 884,
                        font(SANS_B, 21), INK, 25)
        body_lines = wrap(d, body, font(SANS, 16), 304)
        draw_lines(d, body_lines, x, hy + 4, font(SANS, 16), (50, 48, 44), 20)
    # Aqua Splash colour chip beside the third story's kicker.
    d.rectangle([790, 860, 822, 878], fill=AQUA, outline=INK, width=1)

    # --- footer ---
    d.line([36, 1000, W - 36, 1000], fill=RULE, width=1)
    foot = font(SANS, 11)
    note = "Compiled from Reuters, CNN, Berkshire Hathaway, the U.S. Senate and The Straits Times  ·  3 December 2026"
    d.text(((W - d.textlength(note, font=foot)) / 2, 1004), note, font=foot, fill=GREY)

    page.save("entry.png", optimize=True)
    print("wrote entry.png", page.size)


if __name__ == "__main__":
    main()
