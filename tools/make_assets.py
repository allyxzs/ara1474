#!/usr/bin/env python3
"""Generate logo.svg, print.png and demo.gif (PIL only, offline, deterministic).

The artwork mirrors the real UI: a dark premium dashboard, a jewel-box grid
of faceted cluster gems in the #93c5fd accent family, pill language selector
and big-number indicator cards.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#93c5fd"
GEMS = [("M7", "#93c5fd", "80.4"), ("Hyades", "#c4b5fd", "76.3"),
        ("M6", "#fcd34d", "73.4"), ("M45", "#67e8f9", "67.5"),
        ("M44", "#f9a8d4", "61.7"), ("M11", "#a7f3d0", "58.3"),
        ("Jewel Box", "#fca5a5", "53.8"), ("M67", "#a5b4fc", "52.3"),
        ("M35", "#bae6fd", "48.8")]

LOGO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-label="ARA 1474">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#93c5fd"/><stop offset="1" stop-color="#c4b5fd"/></linearGradient></defs>
<rect x="8" y="8" width="224" height="224" rx="52" fill="#050b18"/>
<rect x="8" y="8" width="224" height="224" rx="52" fill="none" stroke="url(#g)" stroke-width="4"/>
<polygon points="120,34 176,84 146,158 94,158 64,84" fill="url(#g)" opacity="0.92"/>
<polygon points="120,34 146,158 94,158" fill="#ffffff" opacity="0.28"/>
<polyline points="64,84 176,84" stroke="#050b18" stroke-width="4" opacity="0.45"/>
<circle cx="52" cy="52" r="4" fill="#93c5fd"/><circle cx="192" cy="46" r="3" fill="#c4b5fd"/>
<circle cx="198" cy="150" r="4" fill="#93c5fd"/><circle cx="44" cy="142" r="3" fill="#fcd34d"/>
<text x="120" y="204" text-anchor="middle" font-family="monospace" font-size="30" font-weight="700" fill="#eff6ff">ARA 1474</text>
</svg>
"""


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def gem(d, cx, cy, r, color, sparkle=0.0):
    pts = [(cx, cy - r), (cx + r, cy - r * 0.35), (cx + r * 0.62, cy + r),
           (cx - r * 0.62, cy + r), (cx - r, cy - r * 0.35)]
    d.polygon(pts, fill=hx(color) + (225,))
    d.polygon([pts[0], pts[2], pts[3]], fill=(255, 255, 255, 70))
    d.line([pts[4], pts[1]], fill=(4, 10, 24, 120), width=3)
    s = 6 + sparkle * 10
    d.line([(cx + r * 0.55 - s, cy - r * 0.75), (cx + r * 0.55 + s, cy - r * 0.75)],
           fill=(255, 255, 255, 220), width=3)
    d.line([(cx + r * 0.55, cy - r * 0.75 - s), (cx + r * 0.55, cy - r * 0.75 + s)],
           fill=(255, 255, 255, 220), width=3)


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (4, 9, 20))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(4 + 8 * y / H), int(9 + 14 * y / H), int(20 + 30 * y / H)))
    d.ellipse([-190, -230, 430, 330], fill=hx(ACCENT) + (52,))
    d.ellipse([830, 430, 1370, 910], fill=(196, 181, 253, 44))
    for i in range(70):  # fixed star field
        x = (i * 173) % W
        y = (i * 97) % H
        r = 1 + (i % 3 == 0)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(219, 234, 254, 150))
    d.rounded_rectangle([48, 36, 580, 92], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1474 · Open Cluster Atlas", font=font(25, True),
           fill=(239, 246, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(10, 22, 48) if i == 0 else (219, 234, 254))
    d.text((52, 116), "The jewel box · latitude -23.5°", font=font(30, True),
           fill=(239, 246, 255))
    # jewel box panel with gem grid; the highlighted gem pulses with t
    d.rounded_rectangle([48, 176, 716, 694], 32, fill=(147, 197, 253, 26),
                        outline=hx(ACCENT) + (150,), width=2)
    hi = int(t * len(GEMS)) % len(GEMS)
    for i, (name, color, score) in enumerate(GEMS):
        x = 84 + (i % 3) * 208
        y = 206 + (i // 3) * 158
        sel = i == hi
        d.rounded_rectangle([x, y, x + 184, y + 140], 20, fill=(4, 10, 24, 150),
                            outline=hx(ACCENT) + (255,) if sel else (255, 255, 255, 40),
                            width=3 if sel else 1)
        gem(d, x + 92, y + 56, 34 + (5 if sel else 0), color,
            sparkle=(0.5 + 0.5 * math.sin(t * 12 + i)) if sel else 0.2)
        tw = d.textlength(name, font=font(19, True))
        d.text((x + (184 - tw) / 2, y + 100), name, font=font(19, True),
               fill=(239, 246, 255))
        d.rounded_rectangle([x + 58, y + 122, x + 126, y + 138], 8,
                            fill=hx(ACCENT) + (60,))
        d.text((x + 72, y + 121), score, font=font(14, True), fill=(191, 219, 254))
    cards = [("CLUSTERS", "12"), ("NEAREST", "153 ly"), ("BEST SCORE", "80.4")]
    for i, (lab, val) in enumerate(cards):
        y = 176 + i * 132
        d.rounded_rectangle([744, y, 1152, y + 112], 28, fill=(255, 255, 255, 18),
                            outline=(255, 255, 255, 45))
        d.text((774, y + 18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((774, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    d.rounded_rectangle([744, 572, 1152, 694], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((774, 592), "JEWEL BOX (NGC 4755)", font=font(18, True), fill=hx(ACCENT))
    d.text((774, 622), "Crux · best Apr", font=font(28, True), fill=(255, 255, 255))
    return img


def main():
    assets = os.path.join(ROOT, "assets")
    os.makedirs(assets, exist_ok=True)
    with open(os.path.join(assets, "logo.svg"), "w", encoding="utf-8") as f:
        f.write(LOGO)
    frame(0.35).save(os.path.join(assets, "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(assets, "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
