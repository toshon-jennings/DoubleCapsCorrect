#!/usr/bin/env python3
"""Render the caps GitHub social preview (1280x640 PNG).

Editable source for assets/og-image.png. Re-run after changing copy or colours:
    python3 assets/og-image/render.py
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 640
OUT = Path(__file__).resolve().parent.parent / "og-image.png"
ROOT = Path(__file__).resolve().parents[2]
MONO = "/System/Library/Fonts/SFNSMono.ttf"
SANS = "/System/Library/Fonts/SFNS.ttf"
SERIF = "/System/Library/Fonts/NewYork.ttf"
COND = "/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf"
DIN = "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf"
EMOJI = "/System/Library/Fonts/Apple Color Emoji.ttc"


def font(size, weight="Regular", path=MONO):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
    return f


def tint(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def tw(d, s, f):
    return d.textlength(s, font=f)


def rr(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(d, trial, f) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def paste_rgba(img, path, box, mode="fit", radius=0):
    im = Image.open(path).convert("RGBA")
    bx1, by1, bx2, by2 = box
    bw, bh = bx2 - bx1, by2 - by1
    if mode == "stretch":
        im = im.resize((bw, bh), Image.LANCZOS)
    else:
        s = min(bw / im.width, bh / im.height)
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
        bx1 += (bw - im.width) // 2
        by1 += (bh - im.height) // 2
    if radius:
        mask = Image.new("L", im.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=radius, fill=255)
        im.putalpha(mask)
    img.paste(im, (int(bx1), int(by1)), im)
    return (int(bx1), int(by1), int(bx1 + im.width), int(by1 + im.height))


def save(img):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes, {W}x{H})")


_TMP = ImageDraw.Draw(Image.new("RGB", (1, 1)))


def fit_font(text, maxw, size, weight="Heavy", path=MONO):
    while size > 12:
        f = font(size, weight, path)
        if _TMP.textlength(text, font=f) <= maxw:
            return f
        size -= 2
    return font(size, weight, path)


def shade(c, factor):
    r, g, b = tint(c)
    return tuple(max(0, min(255, round(v * factor))) for v in (r, g, b))


def tracked(d, xy, text, f, fill, spacing=2):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + spacing
    return x


def bez(p0, p1, p2, n=28):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((
            (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1],
        ))
    return pts


def dashed(d, pts, fill, width=2, dash=10, gap=7):
    dist = 0.0
    on = True
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = math.hypot(x2 - x1, y2 - y1)
        if seg == 0:
            continue
        ux, uy = (x2 - x1) / seg, (y2 - y1) / seg
        pos = 0.0
        while pos < seg:
            step = min((dash if on else gap) - dist, seg - pos)
            if on:
                d.line((x1 + ux * pos, y1 + uy * pos, x1 + ux * (pos + step), y1 + uy * (pos + step)), fill=fill, width=width)
            pos += step
            dist += step
            if dist >= (dash if on else gap):
                dist = 0.0
                on = not on
def main():
    import math as _m
    BG, CARD, INK, MUTED, LINE = "#F3EFE4", "#FBF8F1", "#1A241E", "#7C7264", "#DDD5C4"
    GREEN, GREEN_DARK, RED = "#1B7A43", "#145C33", "#B8473A"
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # faint keycap grid in the background
    for gy in range(40, H, 96):
        for gx in range(40, W, 96):
            rr(d, (gx, gy, gx + 78, gy + 78), 16, outline="#EAE3D4", width=2)

    # ---------------- left column ----------------
    logo = Image.open(ROOT / "images/caps-logo.png").convert("RGBA")
    lh = 112
    lw = round(logo.width * lh / logo.height)
    logos = logo.resize((lw, lh), Image.LANCZOS)
    img.paste(logos, (64, 58), logos)
    d = ImageDraw.Draw(img)

    d.text((64 + lw + 22, 60), "CAps", font=font(74, "Heavy", SANS), fill=INK)
    d.text((64 + lw + 26, 142), "DoubleCapsCorrect", font=font(25, "Bold"), fill=GREEN_DARK)
    tracked(d, (68, 202), "TRUST-FIRST BACKGROUND UTILITY", font(16, "Semibold"), MUTED, 1.8)

    serif = font(36, "Medium", SERIF)
    d.text((64, 246), "Fixes accidental", font=serif, fill=INK)
    d.text((64, 290), "double-capitalization", font=serif, fill=INK)
    d.text((64, 334), "in any app.", font=serif, fill=INK)

    sub = font(21, "Regular", SANS)
    d.text((66, 400), "Press one hotkey and every double-caps typo in the", font=sub, fill="#5C5448")
    d.text((66, 428), "active document is fixed instantly.", font=sub, fill="#5C5448")

    for k, label in enumerate(("FULLY OFFLINE", "NO TELEMETRY", "GPG-SIGNED", "OPEN SOURCE")):
        px = 64 + (k % 2) * 236
        py = 486 + (k // 2) * 44
        rr(d, (px, py, px + 222, py + 34), 17, fill="#E8F2E9", outline="#B9D8C0", width=1)
        d.ellipse((px + 13, py + 12, px + 23, py + 22), fill=GREEN)
        d.text((px + 32, py + 6), label, font=font(16, "Bold"), fill=GREEN_DARK)

    d.text((64, 596), "github.com/toshon-jennings/DoubleCapsCorrect", font=font(16), fill="#8B8273")

    # ---------------- right demo card ----------------
    x1, y1, x2, y2 = 600, 48, 1218, 592
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((x1 + 4, y1 + 10, x2 - 4, y2 + 8), radius=26, fill=(60, 50, 35, 42))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")
    d = ImageDraw.Draw(img)
    rr(d, (x1, y1, x2, y2), 26, fill=CARD, outline=LINE, width=2)

    # top: the glitch
    d.ellipse((x1 + 36, y1 + 38, x1 + 48, y1 + 50), fill=RED)
    tracked(d, (x1 + 58, y1 + 32), "THE GLITCH", font(16, "Bold"), RED, 1.8)
    d.text((x2 - 34, y1 + 32), "accidental double-cap", font=font(16), fill=MUTED, anchor="ra")
    fbig = font(96, "Heavy")
    gx = x1 + 36
    gy = y1 + 56
    d.text((gx, gy), "FAster", font=fbig, fill="#3A342C")
    gw = tw(d, "FAster", fbig)
    d.line((gx - 8, gy + 66, gx + gw + 8, gy + 66), fill=RED, width=7)
    # caret marker under wrong capitals
    d.polygon([(gx + 66, gy + 122), (gx + 80, gy + 108), (gx + 94, gy + 122)], fill=RED)

    # middle: hotkey row
    hy = y1 + 190
    d.line((x1 + 36, hy, x2 - 36, hy), fill="#EAE2D3", width=2)
    d.text((x1 + 36, hy + 20), "press the hotkey anywhere:", font=font(18, "Medium", SANS), fill="#5C5448")
    kx = x1 + 36
    for label, wkey in (("Win", 74), ("+", 26), ("`", 62)):
        if label == "+":
            d.text((kx + 6, hy + 62), "+", font=font(28, "Bold"), fill=MUTED)
            kx += wkey
            continue
        rr(d, (kx, hy + 50, kx + wkey, hy + 106), 12, fill="#FFFFFF", outline="#CFC6B4", width=2)
        d.line((kx + 8, hy + 103, kx + wkey - 8, hy + 103), fill="#CFC6B4", width=4)
        d.text((kx + wkey // 2, hy + 74), label, font=font(28, "Bold", SANS if label == "Win" else MONO), fill=INK, anchor="mm")
        kx += wkey + 10
    d.text((x2 - 36, hy + 58), "also  Ctrl + Shift", font=font(16), fill=MUTED, anchor="ra")
    d.text((x2 - 36, hy + 80), "+ Alt + C", font=font(16), fill=MUTED, anchor="ra")

    # bottom: fixed
    fy = y1 + 312
    d.ellipse((x1 + 36, fy + 4, x1 + 54, fy + 22), fill=GREEN)
    d.line((x1 + 41, fy + 13, x1 + 45, fy + 17, x1 + 50, fy + 9), fill="#FFFFFF", width=3)
    tracked(d, (x1 + 64, fy), "FIXED INSTANTLY", font(16, "Bold"), GREEN, 1.8)
    ffix = font(98, "Heavy")
    d.text((x1 + 34, fy + 28), "Faster", font=ffix, fill=GREEN)
    d.text((x2 - 36, y2 - 30), "Windows v2.1.1  \u00b7  macOS + Linux in progress", font=font(15), fill=MUTED, anchor="ra")
    save(img)


if __name__ == "__main__":
    main()
