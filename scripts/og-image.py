#!/usr/bin/env python3
"""生成 alickx.dev 的社交分享图（1200×630）。

用法：python3 scripts/og-image.py
输出：site/assets/og.png
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "assets" / "og.png"

W, H = 1200, 630
BG = "#f5f5f7"
INK = "#1d1d1f"
MUTED = "#5b5d65"
LINE = "#dddfe5"
PANEL = "#ffffff"
ACCENT = "#0071e3"

CJK = "/System/Library/Fonts/Hiragino Sans GB.ttc"
LATIN = "/System/Library/Fonts/HelveticaNeue.ttc"


def cjk(size: int, weight: int = 6) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(CJK, size, index=2 if weight >= 6 else 0)


def latin(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(LATIN, size, index=1 if bold else 0)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# 背景柔光
glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse((520, -320, 1420, 420), fill=70)
img.paste(Image.new("RGB", (W, H), "#e6eefa"), (0, 0), glow)

# 顶部品牌
d.rounded_rectangle((72, 62, 116, 102), radius=10, fill="#2b3040")
d.text((79, 70), ">_", font=latin(18, True), fill="#dbeaff")
d.text((132, 64), "Alickx.dev", font=latin(32, True), fill=INK)

# 标题
d.text((72, 168), "开源软件目录", font=cjk(84), fill=INK)
d.text((72, 286), "Open-source apps · Pinweld & FundBar", font=latin(34), fill=MUTED)

d.line((72, 360, W - 72, 360), fill=LINE, width=2)

# 项目卡片
cards = [
    ("assets/pinweld-icon.webp", "Pinweld", "截图 · 标注 · 桌面贴图 · 离线 OCR"),
    ("assets/fundbar-icon.webp", "FundBar", "macOS 菜单栏基金估值与持仓收益"),
]
card_w, card_h, gap = 520, 148, 32
for i, (icon_path, name, desc) in enumerate(cards):
    x = 72 + i * (card_w + gap)
    y = 408
    d.rounded_rectangle((x, y, x + card_w, y + card_h), radius=20, fill=PANEL, outline=LINE, width=2)
    icon = Image.open(ROOT / "site" / icon_path).convert("RGBA").resize((72, 72), Image.LANCZOS)
    img.paste(icon, (x + 28, y + 38), icon)
    d.text((x + 120, y + 32), name, font=latin(38, True), fill=INK)
    d.text((x + 120, y + 86), desc, font=cjk(21, 3), fill=MUTED)

d.text((W - 72 - d.textlength("alickx.dev", font=latin(22)), H - 62), "alickx.dev", font=latin(22), fill=MUTED)

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT, optimize=True)
print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")
