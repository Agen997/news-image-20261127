"""Render THE DAILY GLOBE front page for Friday 27 November 2026.

Run locally only (PIL is NOT in the grader image):
    python3 render.py
Writes entry.png, 1024x1024, deterministic bytes.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (248, 244, 233)
INK = (26, 26, 26)
RED = (176, 32, 32)
BLUE = (0, 51, 153)
GOLD = (255, 204, 0)
GREY = (90, 90, 90)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

M = 36  # side margin


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap measured with the real font."""
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, path, start_size, max_w, max_lines, min_size=24):
    """Largest font size (down from start_size) wrapping to <= max_lines."""
    size = start_size
    while size > min_size:
        fnt = font(path, size)
        if len(wrap(d, text, fnt, max_w)) <= max_lines:
            return fnt, wrap(d, text, fnt, max_w)
        size -= 2
    fnt = font(path, min_size)
    return fnt, wrap(d, text, fnt, max_w)


def star_points(cx, cy, r):
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
    return pts


def text_block(d, x, y, lines, fnt, fill, leading):
    """Draw lines, return y below the last line."""
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    f_mast = font(SERIF_B, 92)
    d.text((W // 2, 24), "THE DAILY GLOBE", font=f_mast, fill=INK, anchor="ma")
    d.rectangle([M, 136, W - M, 139], fill=INK)
    f_date = font(SANS_B, 26)
    d.text(
        (W // 2, 150),
        "FRIDAY, 27 NOVEMBER 2026  \u2022  WORLD NEWS IN ONE PAGE",
        font=f_date,
        fill=INK,
        anchor="ma",
    )
    d.rectangle([M, 192, W - M, 198], fill=INK)

    # --- Lead story: EU summit ---
    y = 212
    f_kick = font(SANS_B, 27)
    d.text((M, y), "BRUSSELS", font=f_kick, fill=RED)
    y += 38
    f_head, lines = fit_lines(
        d, "EU SUMMIT FAILS TO AGREE UKRAINE AID", SERIF_B, 56, 640, 2
    )
    y = text_block(d, M, y, lines, f_head, INK, 64)
    y += 6
    f_body = font(SANS, 26)
    body = (
        "Leaders end an extraordinary summit with no deal on the "
        "2028\u20132034 budget or a \u20ac45bn loan for Kyiv. 24 states "
        "backed the loan; the final decision is pushed to December."
    )
    lines = wrap(d, body, f_body, 640)
    y = text_block(d, M, y, lines, f_body, INK, 33)

    # EU disc (right of the lead story) + loan figure below it
    cx, cy, r = 845, 325, 95
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE)
    for k in range(12):
        ang = math.pi / 2 + k * math.pi / 6
        sx = cx + 68 * math.cos(ang)
        sy = cy - 68 * math.sin(ang)
        d.polygon(star_points(sx, sy, 11), fill=GOLD)
    f_big = font(SERIF_B, 54)
    d.text((cx, 440), "\u20ac45bn", font=f_big, fill=BLUE, anchor="ma")
    f_small = font(SANS_B, 26)
    d.text((cx, 500), "LOAN DELAYED", font=f_small, fill=RED, anchor="ma")

    y = max(y, 545)
    d.rectangle([M, y, W - M, y + 3], fill=INK)
    y += 18

    # --- Middle row: two columns ---
    col_w = 462
    y0 = y
    f_kick2 = font(SANS_B, 25)
    f_head2 = font(SERIF_B, 33)
    f_body2 = font(SANS, 24)

    # Left: Strait of Hormuz / oil
    yy = y0
    d.text((M, yy), "STRAIT OF HORMUZ", font=f_kick2, fill=RED)
    yy += 32
    lines = wrap(d, "OIL JUMPS AS HOUTHIS HIT SAUDI REFINERY", f_head2, col_w)
    yy = text_block(d, M, yy, lines, f_head2, INK, 39)
    yy += 4
    body = (
        "Houthis hit Aramco's Jazan refinery, killing one. The US stops "
        "a second ship breaching its Iran blockade. Brent nears $97.71."
    )
    lines = wrap(d, body, f_body2, col_w)
    yy = text_block(d, M, yy, lines, f_body2, INK, 30)
    left_bottom = yy

    # Right: Russia drones
    x2 = M + col_w + 26
    yy = y0
    d.text((x2, yy), "KYIV", font=f_kick2, fill=RED)
    yy += 32
    lines = wrap(d, "RUSSIA FIRES 155 DRONES AT UKRAINE", f_head2, col_w)
    yy = text_block(d, x2, yy, lines, f_head2, INK, 39)
    yy += 4
    body = (
        "110 shot down, strikes hit 27 sites, one killed in Zaporizhzhia. "
        "NATO jets scramble after an Estonia alert. Ukraine downs a jet "
        "drone with a laser."
    )
    lines = wrap(d, body, f_body2, col_w)
    yy = text_block(d, x2, yy, lines, f_body2, INK, 30)
    right_bottom = yy

    row_bottom = max(left_bottom, right_bottom)
    # vertical divider between the columns
    d.rectangle([M + col_w + 12, y0, M + col_w + 14, row_bottom], fill=GREY)

    y = row_bottom + 14
    d.rectangle([M, y, W - M, y + 3], fill=INK)
    y += 18

    # --- Bottom strip: GTA VI ---
    d.text((M, y), "ENTERTAINMENT", font=f_kick2, fill=RED)
    y += 32
    f_head3, lines = fit_lines(
        d, "GTA VI SMASHES RECORDS: $3.8BN ON DAY ONE", SERIF_B, 40, W - 2 * M, 1
    )
    y = text_block(d, M, y, lines, f_head3, INK, 46)
    y += 4
    f_body3 = font(SANS, 25)
    body = "Day-one sales of $3.8 billion \u2014 the biggest entertainment launch ever."
    lines = wrap(d, body, f_body3, W - 2 * M)
    y = text_block(d, M, y, lines, f_body3, INK, 32)

    # --- Footer (anchored at the bottom) ---
    d.rectangle([M, 992, W - M, 993], fill=GREY)
    f_foot = font(SANS, 18)
    d.text(
        (W // 2, 998),
        "The Daily Globe  \u2022  All stories reported on Friday, 27 November 2026",
        font=f_foot,
        fill=GREY,
        anchor="ma",
    )

    img.save("entry.png", format="PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
