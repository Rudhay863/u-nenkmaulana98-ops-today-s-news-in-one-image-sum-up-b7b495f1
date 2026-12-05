#!/usr/bin/env python3
"""The Sunday Globe — one-page newspaper front page.

Sums up the world news of Sunday 6 December 2026 (UTC) in a single
1024x1024 PNG. All stories are embedded in this file; the program runs
with no network. Everything is drawn with PIL shapes and DejaVu fonts.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
# The grader runs with no network on a read-only filesystem and sets
# MAKEFUN_OUTPUT_DIR (to /output); honour it, defaulting to /output.
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

# Fonts are vendored in repo/fonts/ (DejaVu, freely licensed — see
# fonts/LICENSE-DejaVu) so the program does not depend on system fonts,
# which the grader's slim image does not ship. Fall back to the system
# paths only if a bundled file is missing.
_HERE = os.path.dirname(os.path.abspath(__file__))
_SYS_FONTS = "/usr/share/fonts/truetype/dejavu"


def _font_path(name):
    bundled = os.path.join(_HERE, "fonts", name)
    if os.path.exists(bundled):
        return bundled
    return os.path.join(_SYS_FONTS, name)


SERIF = _font_path("DejaVuSerif-Bold.ttf")
SERIF_R = _font_path("DejaVuSerif.ttf")
SANS = _font_path("DejaVuSans.ttf")
SANS_B = _font_path("DejaVuSans-Bold.ttf")
SANS_I = _font_path("DejaVuSans-Oblique.ttf")

PAPER = (250, 244, 230)
INK = (22, 22, 22)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (96, 90, 82)
RULE = (60, 55, 48)
SKY = (168, 205, 225)
SKY2 = (214, 232, 240)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    lh = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene_rescue(draw, x, y, w, h):
    """Mountain rescue: sky, sun, ridges, helicopter, jet silhouette."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY2)
    draw.rectangle([x, y, x + w, y + int(h * 0.45)], fill=SKY)
    cx, cy, r = x + w - 52, y + 42, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 90))
    # far ridge
    draw.polygon([(x, y + h), (x, y + int(h * 0.62)),
                  (x + int(w * 0.3), y + int(h * 0.42)),
                  (x + int(w * 0.55), y + int(h * 0.60)),
                  (x + int(w * 0.8), y + int(h * 0.46)),
                  (x + w, y + int(h * 0.58)), (x + w, y + h)],
                 fill=(110, 138, 122))
    # near ridge
    draw.polygon([(x, y + h), (x, y + int(h * 0.78)),
                  (x + int(w * 0.25), y + int(h * 0.62)),
                  (x + int(w * 0.5), y + int(h * 0.80)),
                  (x + int(w * 0.75), y + int(h * 0.66)),
                  (x + w, y + int(h * 0.76)), (x + w, y + h)],
                 fill=(62, 88, 66))
    # jet silhouette, upper left
    jx, jy = x + 26, y + int(h * 0.30)
    draw.polygon([(jx, jy + 6), (jx + 66, jy), (jx + 96, jy + 5),
                  (jx + 66, jy + 10), (jx + 40, jy + 12), (jx + 12, jy + 12)],
                 fill=(40, 40, 48))
    draw.polygon([(jx + 30, jy + 2), (jx + 44, jy - 12), (jx + 52, jy + 2)],
                 fill=(40, 40, 48))
    # helicopter, centre right — bigger, clearer body, skids, tail fin
    hx, hy = x + int(w * 0.52), y + int(h * 0.28)
    draw.line([(hx - 40, hy - 18), (hx + 48, hy - 18)], fill=INK, width=3)
    draw.line([(hx - 8, hy - 18), (hx, hy - 30)], fill=INK, width=2)
    draw.ellipse([hx - 4, hy - 33, hx + 4, hy - 27], fill=INK)
    draw.ellipse([hx - 30, hy - 16, hx + 20, hy + 10], fill=(178, 34, 34))
    draw.polygon([(hx + 18, hy - 10), (hx + 64, hy - 4), (hx + 18, hy + 2)],
                 fill=(178, 34, 34))
    draw.line([(hx + 58, hy - 12), (hx + 58, hy + 4)], fill=INK, width=2)
    draw.line([(hx - 18, hy + 10), (hx + 12, hy + 10)], fill=INK, width=2)
    draw.line([(hx - 14, hy + 10), (hx - 18, hy + 22)], fill=INK, width=2)
    draw.line([(hx + 8, hy + 10), (hx + 12, hy + 22)], fill=INK, width=2)
    # rescue line + figure in hi-vis orange
    draw.line([(hx - 2, hy + 22), (hx - 2, hy + 50)], fill=INK, width=2)
    draw.ellipse([hx - 8, hy + 50, hx + 4, hy + 62], fill=(232, 120, 20))
    draw.rectangle([hx - 7, hy + 62, hx + 3, hy + 80], fill=(232, 120, 20))
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


def scene_marble(draw, x, y, w, h):
    """Gambia marble ballot: drums in a row, one marble dropping."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    # sun
    draw.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], fill=(240, 196, 90))
    # ground
    draw.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(196, 158, 104))
    cols = [(178, 34, 34), (28, 68, 128), (34, 120, 70)]
    for i, c in enumerate(cols):
        dx = x + 18 + i * int(w * 0.30)
        dw = int(w * 0.24)
        top = y + int(h * 0.34)
        draw.rectangle([dx, top, dx + dw, y + int(h * 0.86)], fill=c)
        draw.ellipse([dx - 3, top - 10, dx + dw + 3, top + 10], fill=(245, 240, 228))
        draw.ellipse([dx - 3, top - 10, dx + dw + 3, top + 10],
                     outline=(60, 55, 48), width=2)
        draw.rectangle([dx, top, dx + dw, y + int(h * 0.86)],
                       outline=(60, 55, 48), width=2)
    # falling marble + hand hint
    mx, my = x + int(w * 0.30), y + int(h * 0.12)
    draw.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(250, 250, 250),
                 outline=(60, 55, 48), width=2)
    draw.line([(mx, my + 9), (mx, y + int(h * 0.30))], fill=GREY, width=2)
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


def scene_whitehouse(draw, x, y, w, h):
    """White House portico: columns, pediment, flag."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    draw.ellipse([x + w - 36, y + 8, x + w - 12, y + 32], fill=(240, 196, 90))
    bx, by = x + int(w * 0.12), y + int(h * 0.34)
    bw, bh = int(w * 0.76), int(h * 0.52)
    # flag pole + flag
    draw.line([(bx + bw // 2, by - 26), (bx + bw // 2, by)], fill=INK, width=2)
    draw.polygon([(bx + bw // 2, by - 26), (bx + bw // 2 + 22, by - 20),
                  (bx + bw // 2, by - 14)], fill=(178, 34, 34))
    # pediment
    draw.polygon([(bx - 6, by), (bx + bw // 2, by - 18), (bx + bw + 6, by)],
                 fill=(245, 242, 235), outline=RULE)
    # columns
    for i in range(5):
        cx0 = bx + 8 + i * ((bw - 16) // 4)
        draw.rectangle([cx0, by + 2, cx0 + 9, by + bh], fill=(245, 242, 235),
                       outline=RULE)
    draw.rectangle([bx, by + bh, bx + bw, by + bh + 8], fill=(245, 242, 235),
                   outline=RULE)
    draw.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(120, 160, 110))
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


def scene_india(draw, x, y, w, h):
    """India Gate arch: sandstone gate with arched opening, sun, palm."""
    draw.rectangle([x, y, x + w, y + h], fill=(246, 214, 160))
    draw.ellipse([x + 12, y + 10, x + 38, y + 36], fill=(240, 170, 60))
    # gate body
    ax, ay = x + int(w * 0.30), y + int(h * 0.22)
    aw, ah = int(w * 0.40), int(h * 0.64)
    draw.rectangle([ax, ay, ax + aw, ay + ah], fill=(196, 120, 60),
                   outline=RULE, width=2)
    # arched opening cut out of the gate
    ox0, ox1 = ax + int(aw * 0.28), ax + int(aw * 0.72)
    oy0 = ay + int(ah * 0.42)
    draw.rectangle([ox0, oy0, ox1, ay + ah], fill=(246, 214, 160))
    draw.pieslice([ox0, oy0 - (ox1 - ox0) // 2, ox1, oy0 + (ox1 - ox0) // 2],
                  start=180, end=360, fill=(246, 214, 160))
    draw.arc([ox0, oy0 - (ox1 - ox0) // 2, ox1, oy0 + (ox1 - ox0) // 2],
             start=180, end=360, fill=RULE, width=2)
    draw.line([(ox0, oy0), (ox0, ay + ah)], fill=RULE, width=2)
    draw.line([(ox1, oy0), (ox1, ay + ah)], fill=RULE, width=2)
    # small dome on top
    draw.pieslice([ax + aw // 2 - 10, ay - 14, ax + aw // 2 + 10, ay + 6],
                  start=180, end=360, fill=(196, 120, 60), outline=RULE)
    # palm
    px, py = x + w - 26, y + h - 8
    draw.line([(px, py), (px + 4, py - 44)], fill=(90, 70, 40), width=4)
    for dx, dy in [(-18, -8), (-24, 2), (18, -10), (24, 0), (-6, -20), (8, -22)]:
        draw.line([(px + 4, py - 44), (px + 4 + dx, py - 44 + dy)],
                  fill=(46, 110, 60), width=3)
    draw.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(120, 160, 110))
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


def scene_bali(draw, x, y, w, h):
    """Bali temple gate with volcano behind."""
    draw.rectangle([x, y, x + w, y + h], fill=(200, 226, 238))
    # volcano
    draw.polygon([(x + int(w * 0.05), y + int(h * 0.62)),
                  (x + int(w * 0.38), y + int(h * 0.14)),
                  (x + int(w * 0.72), y + int(h * 0.62))], fill=(110, 120, 128))
    draw.polygon([(x + int(w * 0.30), y + int(h * 0.24)),
                  (x + int(w * 0.38), y + int(h * 0.14)),
                  (x + int(w * 0.46), y + int(h * 0.24)),
                  (x + int(w * 0.40), y + int(h * 0.30)),
                  (x + int(w * 0.34), y + int(h * 0.30))], fill=(250, 250, 250))
    # temple gate with tiered roofs
    gx, gy = x + int(w * 0.30), y + int(h * 0.52)
    gw, gh = int(w * 0.40), int(h * 0.34)
    draw.rectangle([gx, gy, gx + int(gw * 0.28), gy + gh], fill=(150, 90, 60),
                   outline=RULE, width=2)
    draw.rectangle([gx + gw - int(gw * 0.28), gy, gx + gw, gy + gh],
                   fill=(150, 90, 60), outline=RULE, width=2)
    # tiered meru roofs above each pillar
    for px0 in (gx - 4, gx + gw - int(gw * 0.28) - 4):
        pw = int(gw * 0.28) + 8
        for t in range(3):
            ty0 = gy - 6 - t * 9
            draw.polygon([(px0 - 2 - t * 2, ty0), (px0 + pw // 2, ty0 - 9),
                          (px0 + pw + 2 + t * 2, ty0)], fill=(120, 70, 45))
    draw.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(120, 160, 110))
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


def scene_chess(draw, x, y, w, h):
    """Chessboard with two kings and a knight block."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    s = int(min(w, h) * 0.62) // 8 * 8
    ox, oy = x + (w - s) // 2, y + (h - s) // 2
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                draw.rectangle([ox + c * s // 8, oy + r * s // 8,
                                ox + (c + 1) * s // 8, oy + (r + 1) * s // 8],
                               fill=(245, 240, 228))
            else:
                draw.rectangle([ox + c * s // 8, oy + r * s // 8,
                                ox + (c + 1) * s // 8, oy + (r + 1) * s // 8],
                               fill=(60, 55, 48))
    # white king on e1-ish, black king on e8-ish
    kx, ky = ox + s // 2 - 8, oy + s - 16
    draw.ellipse([kx, ky, kx + 16, ky + 16], fill=(250, 250, 250),
                 outline=INK, width=2)
    draw.rectangle([kx + 6, ky - 8, kx + 10, ky], fill=(250, 250, 250),
                   outline=INK)
    kx2, ky2 = ox + s // 2 - 8, oy
    draw.ellipse([kx2, ky2, kx2 + 16, ky2 + 16], fill=(30, 30, 30),
                 outline=INK, width=2)
    draw.rectangle([kx2 + 6, ky2 - 8, kx2 + 10, ky2], fill=(30, 30, 30),
                   outline=INK)
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "LEAD STORY  ·  MIDDLE EAST",
    "headline": "Second U.S. airman rescued from Iran as Trump sets Monday deadline on Hormuz",
    "body": ("The United States has rescued the second crew member of an F-15 "
             "fighter jet shot down over Iran on Friday, U.S. officials said, "
             "after the airman evaded capture for more than a day in rugged "
             "mountain terrain. President Donald Trump warned Tehran to reopen "
             "the Strait of Hormuz by Monday or face strikes on its power "
             "infrastructure, as oil prices climbed and Gulf states braced "
             "for further escalation."),
    "source": "Sources: Reuters · CNN — 6 December 2026",
}

CARDS = [
    {
        "kicker": "AFRICA  ·  ELECTION",
        "headline": "Gambia awaits results after marble-ballot vote",
        "body": ("More than 1.1 million Gambians voted on Saturday, dropping "
                 "marbles into drums to choose a president. Incumbent Adama "
                 "Barrow seeks a third term; results are due on Sunday night."),
        "source": "Sources: Reuters · AP — 6 December 2026",
        "scene": scene_marble,
    },
    {
        "kicker": "UNITED STATES  ·  WHITE HOUSE",
        "headline": "Trump names Mike Waltz as his new press secretary",
        "body": ("President Donald Trump has picked UN ambassador Mike Waltz, "
                 "the official at the centre of the Signal chat leak, as White "
                 "House press secretary from 1 January 2027."),
        "source": "Source: Reuters — 6 December 2026",
        "scene": scene_whitehouse,
    },
    {
        "kicker": "INDIA",
        "headline": "Modi opens police chiefs' meet as henna wins UNESCO honour",
        "body": ("PM Narendra Modi attended the police chiefs' conference in "
                 "Tirupati. UNESCO recognised henna as Intangible Cultural "
                 "Heritage, taking India's total to 17."),
        "source": "Source: The Daily Jagran — 6 December 2026",
        "scene": scene_india,
    },
    {
        "kicker": "ASIA  ·  ECONOMY",
        "headline": "Indonesia pitches $194bn pipeline at Bali forum",
        "body": ("Indonesia showcased a $194-billion investment pipeline at "
                 "the first New Asia Forum in Bali, courting global investors "
                 "for its energy, mining and digital projects."),
        "source": "Source: The Daily Jagran — 6 December 2026",
        "scene": scene_bali,
    },
]

BRIEFS = [
    ("SPORT", "Gukesh draws game eight at the World Chess Championship (Daily Jagran, 6 Dec 2026)"),
    ("INDIA", "KL Rahul named India's ODI vice-captain for Sri Lanka series (Daily Jagran, 6 Dec 2026)"),
    ("INDIA", "Top court to hear election-chiefs pleas on 8 December (Daily Jagran, 6 Dec 2026)"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer double frame, newspaper style
    d.rectangle([8, 8, W - 9, H - 9], outline=RULE, width=2)
    d.rectangle([13, 13, W - 14, H - 14], outline=RULE, width=1)
    M = 28  # margin
    X1 = W - M

    # top strip
    f_top = font(SANS_B, 15)
    d.text((M, 14), "SUNDAY 6 DECEMBER 2026", font=f_top, fill=INK)
    right = "WORLD NEWS  ·  No. 340"
    d.text((X1 - d.textlength(right, font=f_top), 14), right, font=f_top, fill=INK)
    rule(d, M, 40, X1, 2)

    # masthead
    f_mast = font(SERIF, 66)
    title = "THE SUNDAY GLOBE"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 48), title,
           font=f_mast, fill=INK)
    f_tag = font(SANS, 16)
    tag = "The world in one page — every story sourced, every story today"
    d.text(((W - d.textlength(tag, font=f_tag)) / 2, 128), tag,
           font=f_tag, fill=GREY)
    rule(d, M, 156, X1, 4)
    rule(d, M, 162, X1, 1)

    # ---- lead story
    ly = 176
    lead_h = 292
    f_kick = font(SANS_B, 14)
    f_head = font(SERIF, 30)
    f_body = font(SERIF_R, 16)
    f_src = font(SANS_B, 13)
    tx = M
    tw = 540
    d.text((tx, ly), LEAD["kicker"], font=f_kick, fill=RED)
    y = ly + 24
    y = para(d, tx, y, LEAD["headline"], f_head, tw, leading=1.12)
    y += 8
    y = para(d, tx, y, LEAD["body"], f_body, tw, leading=1.32)
    y += 10
    d.text((tx, y), LEAD["source"], font=f_src, fill=BLUE)
    # lead illustration, right, with a photo caption beneath it
    ix, iy = M + tw + 18, ly
    iw, ih = X1 - ix, lead_h - 34
    scene_rescue(d, ix, iy, iw, ih)
    f_cap = font(SANS_I, 12)
    cap = ("Rescue helicopters searched the mountains of Kohgiluyeh and "
           "Boyer-Ahmad province for the downed crew. — Illustration")
    para(d, ix, iy + ih + 6, cap, f_cap, iw, fill=GREY, leading=1.25)
    rule(d, M, ly + lead_h + 12, X1, 2)

    # ---- grid of four cards
    gy = ly + lead_h + 26
    gw = (X1 - M - 16) // 2
    gh = 188
    f_ck = font(SANS_B, 12)
    f_ch = font(SERIF, 19)
    f_cb = font(SERIF_R, 13)
    f_cs = font(SANS_B, 11)
    for i, card in enumerate(CARDS):
        cx = M + (i % 2) * (gw + 16)
        cy = gy + (i // 2) * (gh + 14)
        # illustration band
        ih2 = 54
        card["scene"](d, cx, cy, gw, ih2)
        ty = cy + ih2 + 8
        d.text((cx, ty), card["kicker"], font=f_ck, fill=RED)
        ty += 18
        ty = para(d, cx, ty, card["headline"], f_ch, gw, leading=1.1)
        ty += 4
        ty = para(d, cx, ty, card["body"], f_cb, gw, leading=1.25)
        d.text((cx, ty + 6), card["source"], font=f_cs, fill=BLUE)

    # ---- in brief strip
    by = gy + 2 * gh + 14 + 10
    rule(d, M, by, X1, 2)
    f_bh = font(SANS_B, 14)
    d.text((M, by + 8), "IN BRIEF", font=f_bh, fill=RED)
    f_bk = font(SANS_B, 12)
    f_bt = font(SANS, 12)
    bx = M
    bw = (X1 - M - 32) // 3
    for j, (kicker, text) in enumerate(BRIEFS):
        x = M + j * (bw + 16)
        d.text((x, by + 34), kicker, font=f_bk, fill=RED)
        para(d, x, by + 54, text, f_bt, bw, leading=1.25)

    # footer
    fy = H - 30
    rule(d, M, fy - 10, X1, 1)
    f_ft = font(SANS, 12)
    foot = ("All stories reported on Sunday 6 December 2026 (UTC). "
            "Sources named on each story.")
    d.text(((W - d.textlength(foot, font=f_ft)) / 2, fy + 2), foot,
           font=f_ft, fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
