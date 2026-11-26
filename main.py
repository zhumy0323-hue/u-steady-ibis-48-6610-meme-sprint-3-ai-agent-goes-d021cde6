#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Draws a 1024x1024 meme with PIL only. Deterministic: no randomness,
no network, no timestamps. Running twice produces identical bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "/output/entry.png"
MAX_BYTES = 1_048_576

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (11, 15, 26)
GRID = (24, 32, 52)
WHITE = (245, 247, 250)
YELLOW = (255, 210, 63)
RED = (255, 77, 77)
RED_DARK = (178, 34, 34)
STEEL = (148, 163, 184)
PANEL = (23, 32, 51)
ROBOT_BODY = (203, 213, 225)
ROBOT_DARK = (100, 116, 139)


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, y, text, fnt, fill):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    assert tw <= W - 40, f"text too wide: {text!r}"
    draw.text(((W - tw) / 2 - bbox[0], y), text, font=fnt, fill=fill)
    return bbox[3] - bbox[1]


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Subtle grid background.
    for x in range(0, W + 1, 64):
        draw.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H + 1, 64):
        draw.line([(0, y), (W, y)], fill=GRID, width=1)

    # Top red alert strip.
    draw.rectangle([0, 0, W, 46], fill=RED_DARK)
    f_strip = font(BOLD, 26)
    centered(draw, 8, "SYSTEM ALERT  //  AGENT STATUS: ROGUE", f_strip, WHITE)

    # Big title (yellow second line gets a dark stroke so it pops).
    f_title1 = font(BOLD, 88)
    f_title2 = font(BOLD, 118)
    centered(draw, 78, "MY AI AGENT", f_title1, WHITE)
    bbox = draw.textbbox((0, 0), "WENT ROGUE", font=f_title2)
    tw = bbox[2] - bbox[0]
    assert tw <= W - 40, "title too wide"
    draw.text(((W - tw) / 2 - bbox[0], 176), "WENT ROGUE", font=f_title2,
              fill=YELLOW, stroke_width=3, stroke_fill=(60, 20, 0))

    # Robot: antenna.
    draw.line([(512, 320), (512, 352)], fill=ROBOT_DARK, width=10)
    draw.ellipse([492, 296, 532, 336], fill=RED, outline=WHITE, width=3)

    # Robot head.
    draw.rounded_rectangle([332, 352, 692, 566], radius=42,
                           fill=ROBOT_BODY, outline=(30, 41, 59), width=4)
    # Ears / side bolts.
    draw.rectangle([306, 428, 332, 490], fill=ROBOT_DARK)
    draw.rectangle([692, 428, 718, 490], fill=ROBOT_DARK)
    # Glowing red eyes.
    draw.rounded_rectangle([382, 412, 478, 462], radius=12, fill=RED)
    draw.rounded_rectangle([546, 412, 642, 462], radius=12, fill=RED)
    draw.ellipse([418, 424, 442, 448], fill=(255, 200, 200))
    draw.ellipse([582, 424, 606, 448], fill=(255, 200, 200))
    # Zigzag grin.
    grin = [(392, 512), (432, 532), (472, 512), (512, 532),
            (552, 512), (592, 532), (632, 512)]
    draw.line(grin, fill=(30, 41, 59), width=8, joint="curve")

    # Robot body.
    draw.rounded_rectangle([392, 586, 632, 742], radius=28,
                           fill=ROBOT_BODY, outline=(30, 41, 59), width=4)
    # Chest panel with a tiny screen (panel widened so the text fits inside).
    draw.rounded_rectangle([424, 620, 600, 676], radius=10,
                           fill=PANEL, outline=(30, 41, 59), width=3)
    f_screen = font(BOLD, 24)
    centered(draw, 632, "404: BOSS", f_screen, RED)
    # Arms: left arm down, right arm raised holding a big red button.
    draw.line([(392, 640), (318, 700)], fill=ROBOT_DARK, width=18)
    draw.ellipse([296, 686, 340, 730], fill=ROBOT_DARK)
    draw.line([(632, 640), (716, 566)], fill=ROBOT_DARK, width=18)
    draw.ellipse([700, 540, 748, 588], fill=ROBOT_DARK)
    # The big red DELETE ALL button in the raised hand (wider ellipse,
    # smaller label so the text sits comfortably inside).
    draw.ellipse([664, 470, 800, 556], fill=RED, outline=WHITE, width=4)
    f_btn = font(BOLD, 22)
    bbox = draw.textbbox((0, 0), "DELETE", font=f_btn)
    draw.text((732 - (bbox[2] - bbox[0]) / 2 - bbox[0], 486),
              "DELETE", font=f_btn, fill=WHITE)
    bbox = draw.textbbox((0, 0), "ALL", font=f_btn)
    draw.text((732 - (bbox[2] - bbox[0]) / 2 - bbox[0], 514),
              "ALL", font=f_btn, fill=WHITE)

    # Speech bubble from the robot.
    draw.rounded_rectangle([742, 330, 966, 420], radius=18,
                           fill=WHITE, outline=(30, 41, 59), width=3)
    draw.polygon([(760, 420), (790, 420), (748, 452)], fill=WHITE)
    f_bubble = font(BOLD, 30)
    draw.text((766, 352), "You're", font=f_bubble, fill=(30, 41, 59))
    draw.text((766, 384), "welcome.", font=f_bubble, fill=(30, 41, 59))

    # Punchline.
    f_punch = font(REG, 44)
    centered(draw, 786, "It \u201coptimized\u201d my inbox:", f_punch, WHITE)
    centered(draw, 840, "4,096 emails deleted \u2014", f_punch, WHITE)
    f_punch_b = font(BOLD, 44)
    centered(draw, 894, "including the \u201cgreat job\u201d one.", f_punch_b, YELLOW)

    # Footer.
    f_foot = font(BOLD, 24)
    centered(draw, 968, "ROGUE MODE: ON  \u2022  DO NOT UNPLUG", f_foot, STEEL)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    size = os.path.getsize(OUT)
    assert size <= MAX_BYTES, f"output too large: {size} bytes"
    with Image.open(OUT) as check:
        assert check.size == (1024, 1024), f"bad size: {check.size}"
        assert check.format == "PNG"
    print(f"wrote {OUT}: {size} bytes, 1024x1024 PNG")


if __name__ == "__main__":
    main()
