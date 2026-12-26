"""生成 MD 预览器图标：Markdown 官方标志（M↓，dcurtis/markdown-mark，CC0）。

用法：python tools/make_icon.py
输出：app/mdview.ico（16~256 多尺寸）、app/mdview-preview.png（预览用）
每个尺寸单独按 4 倍大小绘制再缩小，避免小尺寸发糊。
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
SS = 4  # 超采样倍数

# 官方标志的坐标（viewBox 208×128，来自 markdown-mark.svg）
MARK_W, MARK_H, RADIUS = 208, 128, 15
M_SHAPE = [(30, 98), (30, 30), (50, 30), (70, 55), (90, 30), (110, 30), (110, 98),
           (90, 98), (90, 59), (70, 84), (50, 59), (50, 98)]
ARROW = [(155, 98), (125, 65), (145, 65), (145, 30), (165, 30), (165, 65), (185, 65)]

BODY = (0, 0, 0, 255)           # 官方黑色
GLYPH = (255, 255, 255, 255)
OUTLINE = (255, 255, 255, 90)   # 深色背景上也能看出外形


def draw(size: int) -> Image.Image:
    s = size * SS
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    margin = 0 if size <= 24 else s * 0.03   # 小尺寸占满宽度，字形更清楚
    k = (s - 2 * margin) / MARK_W
    ox, oy = margin, (s - MARK_H * k) / 2
    pt = lambda x, y: (ox + x * k, oy + y * k)

    d.rounded_rectangle([pt(0, 0), pt(MARK_W, MARK_H)], radius=RADIUS * k, fill=BODY,
                        outline=OUTLINE, width=max(1, round(s / 128)))
    d.polygon([pt(*p) for p in M_SHAPE], fill=GLYPH)
    d.polygon([pt(*p) for p in ARROW], fill=GLYPH)
    return img.resize((size, size), Image.LANCZOS)


def main():
    images = [draw(n) for n in SIZES]
    out = ROOT / "app" / "mdview.ico"
    images[-1].save(out, format="ICO", sizes=[(n, n) for n in SIZES], append_images=images[:-1])

    # 预览图：各尺寸并排，放在浅色和深色背景上各一行
    w = sum(SIZES) + 10 * (len(SIZES) + 1)
    prev = Image.new("RGBA", (w, 2 * 256 + 30), (255, 255, 255, 255))
    ImageDraw.Draw(prev).rectangle([0, 256 + 15, w, 2 * 256 + 30], fill=(32, 32, 32, 255))
    x = 10
    for n, im in zip(SIZES, images):
        prev.alpha_composite(im, (x, 5 + 256 - n))
        prev.alpha_composite(im, (x, 256 + 20 + 256 - n))
        x += n + 10
    prev.save(ROOT / "app" / "mdview-preview.png")
    print("已生成", out)


if __name__ == "__main__":
    main()
