"""生成 MD 预览器图标：白色折角文档 + 蓝色“MD”标签，配色与预览界面一致。

用法：python tools/make_icon.py
输出：app/mdview.ico（16~256 多尺寸）、app/mdview-preview.png（预览用）
每个尺寸单独按 4 倍大小绘制再缩小，避免小尺寸发糊。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
SS = 4  # 超采样倍数

PAPER = (248, 246, 241, 255)
EDGE = (150, 142, 128, 255)
FOLD = (224, 218, 205, 255)
ACCENT = (91, 127, 166, 255)
LINE = (200, 193, 180, 255)
FONT = "C:/Windows/Fonts/segoeuib.ttf"


def draw(size: int) -> Image.Image:
    s = size * SS
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    u = s / 32  # 以 32 格为单位设计

    left, right, top, bottom = 5 * u, 27 * u, 1.5 * u, 30.5 * u
    fold = 7 * u
    stroke = max(SS, round(1.0 * u))

    # 文档外形（右上角折角）
    body = [(left, top), (right - fold, top), (right, top + fold), (right, bottom), (left, bottom)]
    d.polygon(body, fill=PAPER, outline=EDGE, width=stroke)
    d.polygon([(right - fold, top), (right - fold, top + fold), (right, top + fold)],
              fill=FOLD, outline=EDGE, width=stroke)

    # 正文横线（太小的尺寸省略）
    if size >= 32:
        lw = max(SS, round(1.2 * u))
        for y in (8.5, 11.5):
            d.line([(left + 3 * u, y * u), (right - fold - 1 * u, y * u)], fill=LINE, width=lw)
        d.line([(left + 3 * u, 14.5 * u), (right - 3 * u, 14.5 * u)], fill=LINE, width=lw)

    # 蓝色标签 + “MD”
    band_top, band_bottom = (16.5 if size >= 32 else 13) * u, (27.5 if size >= 32 else 29) * u
    band_left, band_right = 2.5 * u, 29.5 * u
    d.rounded_rectangle([band_left, band_top, band_right, band_bottom], radius=2 * u, fill=ACCENT)
    font = ImageFont.truetype(FONT, int((band_bottom - band_top) * 0.82))
    cx, cy = (band_left + band_right) / 2, (band_top + band_bottom) / 2
    d.text((cx, cy), "MD", font=font, fill=(255, 255, 255, 255), anchor="mm")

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
