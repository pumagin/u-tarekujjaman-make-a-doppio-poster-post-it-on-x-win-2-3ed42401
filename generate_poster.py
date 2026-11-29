#!/usr/bin/env python3
"""Build the Doppio poster (1600x900 PNG) for the make.fun bounty
u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

Everything is drawn programmatically with Pillow: no downloaded images,
no copied artwork. The official Doppio logo is rendered from the SVG in
the brief, with its exact geometry (circles + Outfit 700 wordmark).
On this dark background every #3B2C56 becomes #F3EEE9, as the brief
requires. All copy uses only the facts from the brief.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

W, H = 1600, 900

CREAM = (243, 238, 233)      # #F3EEE9 — logo colour on dark backgrounds
ORANGE = (240, 102, 74)      # #F0664A
PEACH = (244, 164, 126)      # #F4A47E
INK = (30, 20, 46)           # deep plum background
INK2 = (46, 33, 68)
MUTED = (196, 186, 210)
CARD = (243, 238, 233)
CARD_INK = (43, 30, 66)
GREEN = (74, 190, 130)

def font(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size)

BOLD = lambda s: font("Outfit-Bold.ttf", s)
SEMI = lambda s: font("Outfit-SemiBold.ttf", s)
MED = lambda s: font("Outfit-Medium.ttf", s)
REG = lambda s: font("Outfit-Regular.ttf", s)
BENG = lambda s: ImageFont.truetype(
    "/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf", s)

# ---------------------------------------------------------------- background
img = Image.new("RGB", (W, H), INK)
# vertical gradient
grad = Image.new("RGB", (1, H))
for y in range(H):
    t = y / H
    grad.putpixel((0, y), tuple(
        int(INK[i] + (INK2[i] - INK[i]) * t) for i in range(3)))
img = grad.resize((W, H))
d = ImageDraw.Draw(img, "RGBA")

# soft glows
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([1150, -260, 1850, 340], fill=(240, 102, 74, 46))
gd.ellipse([-320, 620, 420, 1150], fill=(124, 92, 190, 60))
gd.ellipse([620, 780, 1100, 1080], fill=(240, 102, 74, 26))
glow = glow.filter(ImageFilter.GaussianBlur(90))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# faint dot grid, top-right corner
for gx in range(1240, 1560, 34):
    for gy in range(120, 300, 34):
        d.ellipse([gx, gy, gx + 5, gy + 5], fill=(243, 238, 233, 34))

# ---------------------------------------------------------------- logo
# Official logo SVG, viewBox 0 0 330 100, rendered at scale 1.5.
# Dark-background variant: every #3B2C56 -> #F3EEE9.
def draw_logo(base, x, y, s=1.5):
    layer = Image.new("RGBA", (int(330 * s) + 4, int(100 * s) + 4), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    def C(cx, cy, r):
        return [ (cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s ]
    ld.ellipse(C(42, 46, 26), fill=CREAM + (255,))
    ld.ellipse(C(62, 58, 22), fill=ORANGE + (255,))
    # peach circle clipped to the cream circle
    mask = Image.new("L", layer.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse(C(42, 46, 26), fill=255)
    peach = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(peach)
    pd.ellipse(C(62, 58, 22), fill=PEACH + (255,))
    layer.paste(peach, (0, 0), Image.composite(peach, Image.new("RGBA", layer.size, (0, 0, 0, 0)), mask))
    # wordmark, Outfit 700, 50px in SVG units
    f = font("Outfit-Bold.ttf", int(50 * s))
    lx, baseline = 100 * s, 68 * s
    for text, color in [("Dop", CREAM), ("p", ORANGE), ("io", CREAM)]:
        ld.text((lx, baseline), text, font=f, fill=color + (255,), anchor="ls")
        lx += ld.textlength(text, font=f)
    base.alpha_composite(layer, (x, y))

canvas = img.convert("RGBA")
draw_logo(canvas, 78, 58, 1.5)
d = ImageDraw.Draw(canvas, "RGBA")

# ---------------------------------------------------------------- top-right pill
pill = "FREE  ·  2 HOURS A MONTH  ·  NO CARD"
pw = d.textlength(pill, font=SEMI(30)) + 56
px0, py0 = W - 80 - pw, 78
d.rounded_rectangle([px0, py0, px0 + pw, py0 + 62], radius=31,
                    outline=ORANGE, width=3)
d.text((px0 + 28, py0 + 31), pill, font=SEMI(30), fill=CREAM, anchor="lm")

# ---------------------------------------------------------------- headline
hx, hy = 80, 252
d.text((hx, hy), "Your meetings,", font=BOLD(84), fill=CREAM)
d.text((hx, hy + 92), "noted in 60+", font=BOLD(84), fill=CREAM)
d.text((hx, hy + 184), "languages.", font=BOLD(84), fill=CREAM)
# orange underline under "60+"
ux0 = hx + d.textlength("noted in ", font=BOLD(84))
d.rounded_rectangle([ux0, hy + 92 + 78, ux0 + d.textlength("60+", font=BOLD(84)), hy + 92 + 89],
                    radius=6, fill=ORANGE)

sub = "AI note taker for meetings, classes & calls."
d.text((hx, hy + 300), sub, font=MED(38), fill=(232, 226, 238))
sub2 = "Even Bangla + English — mid-sentence."
d.text((hx, hy + 352), sub2, font=MED(38), fill=MUTED)

# ---------------------------------------------------------------- transcript card (right)
cx0, cy0, cx1, cy1 = 880, 250, 1520, 660
d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=28, fill=CARD + (255,))
# header
d.ellipse([cx0 + 32, cy0 + 30, cx0 + 46, cy0 + 44], fill=(220, 60, 60))
d.text((cx0 + 58, cy0 + 37), "LIVE TRANSCRIPT", font=BOLD(26), fill=CARD_INK)
d.text((cx1 - 32, cy0 + 37), "Speaker labels", font=MED(24), fill=(110, 96, 130), anchor="ra")
d.line([cx0 + 32, cy0 + 66, cx1 - 32, cy0 + 66], fill=(214, 206, 196), width=2)

# transcript lines — Bangla + English code-switch, mid-sentence.
# Bengali font has no Latin glyphs, so draw each script with its own font.
ly = cy0 + 96
d.text((cx0 + 32, ly), "Ayesha", font=BOLD(30), fill=ORANGE)
bx = cx0 + 32
for text, fnt, lang in [("আমি ", BENG(30), "bn"),
                        ("slides", MED(30), "en"),
                        (" গুলো ", BENG(30), "bn"),
                        ("share", MED(30), "en"),
                        (" করছি,", BENG(30), "bn")]:
    d.text((bx, ly + 40), text, font=fnt, fill=CARD_INK, language=lang)
    bx += d.textlength(text, font=fnt)
d.text((cx0 + 32, ly + 82), "can everyone see them?", font=MED(30), fill=CARD_INK)
ly += 150
d.text((cx0 + 32, ly), "Rahim", font=BOLD(30), fill=(90, 70, 140))
d.text((cx0 + 32, ly + 40), "Yes — let's start with the budget.", font=MED(30), fill=CARD_INK)

# summary strip inside card
sy = cy1 - 92
d.rounded_rectangle([cx0 + 32, sy, cx1 - 32, sy + 60], radius=16, fill=(43, 30, 66, 255))
d.text((cx0 + 56, sy + 30), "✓  Summary · 3 action items", font=SEMI(24), fill=CREAM, anchor="lm")
d.text((cx1 - 56, sy + 30), "Ask Doppio →", font=SEMI(24), fill=PEACH, anchor="rm")

# ---------------------------------------------------------------- feature chips
chips = ["No bot joins", "Audio never stored", "Timestamped answers"]
chx = 80
chy = 700
for c in chips:
    wch = d.textlength(c, font=SEMI(32)) + 64
    d.rounded_rectangle([chx, chy, chx + wch, chy + 64], radius=32,
                        fill=CREAM + (255,))
    d.text((chx + 32, chy + 32), c, font=SEMI(32), fill=CARD_INK, anchor="lm")
    chx += wch + 22

# ---------------------------------------------------------------- footer
d.line([80, 800, 1520, 800], fill=(243, 238, 233, 60), width=2)
d.text((80, 828), "Try free:  heydoppio.com", font=BOLD(38), fill=CREAM)
d.text((1520, 828), "MCP for Claude, ChatGPT & Gemini — Pro and up",
       font=MED(26), fill=MUTED, anchor="ra")

out = os.path.join(HERE, "poster.png")
canvas.convert("RGB").save(out, "PNG")
print("wrote", out, os.path.getsize(out), "bytes")
