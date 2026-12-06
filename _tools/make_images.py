"""
สร้างโลโก้ตัวอักษร (placeholder) ทั้งหมดของเว็บ — ใช้ตอนยังไม่มีรูปจริง

    pip install pillow
    python _tools/make_images.py <path/to/Kanit-Bold.ttf>

ดาวน์โหลดฟอนต์: https://github.com/google/fonts/raw/main/ofl/kanit/Kanit-Bold.ttf

สร้างไฟล์:
  logo.png                     120x120  โลโก้แบรนด์รวม (ใช้ใน Google consent screen)
  assets/logo-1024.png         1024x1024 (ใช้เป็น App icon ใน Meta App)
  favicon.ico, assets/favicon-32.png, assets/apple-touch-icon.png
  assets/og.png                1200x630 รูปตอนแชร์ลิงก์
  assets/channels/<slug>.png   400x400  โลโก้ placeholder ของแต่ละช่อง (ข้ามไฟล์ที่มีอยู่แล้ว เว้นแต่ใส่ --force)
"""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BRAND_BG = "#1F2A37"
BRAND_TEXT = "PS"
BRAND_NAME = "Pop Studio"
DOTS = ["#2FBF9F", "#5B5BD6", "#F59E0B"]
LEADING_VOWELS = set("เแโใไ")


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def gradient(size, c1, c2):
    w, h = size
    a, b = hex2rgb(c1), hex2rgb(c2)
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x + y) / (w + h - 2)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return img


def draw_centered(draw, box, text, font, fill):
    x0, y0, x1, y1 = box
    l, t, r, b = draw.textbbox((0, 0), text, font=font)
    x = x0 + (x1 - x0 - (r - l)) / 2 - l
    y = y0 + (y1 - y0 - (b - t)) / 2 - t
    draw.text((x, y), text, font=font, fill=fill)


def brand_logo(size, font_path):
    s = size * 4  # supersample
    img = Image.new("RGB", (s, s), BRAND_BG)
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(font_path, int(s * 0.42))
    draw_centered(d, (0, -int(s * 0.06), s, s - int(s * 0.06)), BRAND_TEXT, font, "#FFFFFF")
    r = int(s * 0.035)
    gap = int(s * 0.11)
    cy = int(s * 0.78)
    for i, c in enumerate(DOTS):
        cx = s // 2 + (i - 1) * gap
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
    return img.resize((size, size), Image.LANCZOS)


def parse_channels():
    text = (ROOT / "_data" / "channels.yml").read_text(encoding="utf-8")
    out = []
    for block in re.split(r"^- ", text, flags=re.M)[1:]:
        def get(key):
            m = re.search(rf"^\s*{key}:\s*\"([^\"]*)\"", block, flags=re.M) \
                or re.search(rf"^\s*{key}:\s*([^\s#]+)", block, flags=re.M)
            return m.group(1).strip() if m else ""
        out.append({"slug": get("slug"), "name": get("name"),
                    "primary": get("primary"), "secondary": get("secondary")})
    return out


def channel_logo(ch, font_path, size=400):
    s = size * 2
    img = gradient((s, s), ch["primary"] or "#888888", ch["secondary"] or "#333333")
    d = ImageDraw.Draw(img)
    letter = next((c for c in ch["name"] if c not in LEADING_VOWELS and not c.isspace()), "?")
    font = ImageFont.truetype(font_path, int(s * 0.55))
    draw_centered(d, (0, 0, s, s), letter, font, "#FFFFFF")
    return img.resize((size, size), Image.LANCZOS)


def og_image(font_path):
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), BRAND_BG)
    logo = brand_logo(220, font_path)
    img.paste(logo, (110, (h - 220) // 2))
    d = ImageDraw.Draw(img)
    d.text((380, 220), BRAND_NAME, font=ImageFont.truetype(font_path, 110), fill="#FFFFFF")
    d.text((384, 370), "All channels by Pop · YouTube & Facebook", font=ImageFont.truetype(font_path, 36), fill="#CBD5E1")
    for i, c in enumerate(DOTS):
        d.rectangle((0 + i * 400, h - 14, 400 + i * 400, h), fill=c)
    return img


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    font = sys.argv[1]
    force = "--force" in sys.argv
    (ROOT / "assets" / "channels").mkdir(parents=True, exist_ok=True)

    brand_logo(120, font).save(ROOT / "logo.png", optimize=True)
    brand_logo(1024, font).save(ROOT / "assets" / "logo-1024.png", optimize=True)
    brand_logo(180, font).save(ROOT / "assets" / "apple-touch-icon.png", optimize=True)
    brand_logo(32, font).save(ROOT / "assets" / "favicon-32.png", optimize=True)
    brand_logo(256, font).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    og_image(font).save(ROOT / "assets" / "og.png", optimize=True)

    for ch in parse_channels():
        p = ROOT / "assets" / "channels" / f"{ch['slug']}.png"
        if p.exists() and not force:
            print("skip (exists):", p.relative_to(ROOT))
            continue
        channel_logo(ch, font).save(p, optimize=True)
        print("made:", p.relative_to(ROOT))
    print("done")


if __name__ == "__main__":
    main()
