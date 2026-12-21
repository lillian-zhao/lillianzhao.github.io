"""Build the Oizys cover from the app wireframe slide + bracelet drawing.

Full devices + full bracelet, no crop, no letterbox padding.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(r"c:\Users\lilli\Documents\GitHub\lillianzhao.github.io")
WF = ROOT / "tmp" / "oizys-wireframes.png"
BR = ROOT / "tmp" / "oizys-bracelet.png"
OUT = ROOT / "img" / "oizys.png"
OUT_CARD = ROOT / "img" / "oizys-card.png"


def key_white(im: Image.Image) -> Image.Image:
    rgba = im.convert("RGBA")
    arr = np.array(rgba)
    rgb = arr[:, :, :3].astype(np.int16)
    dist = np.max(255 - rgb, axis=2)
    alpha = np.clip((dist.astype(np.float32) - 10) / 22.0, 0, 1)
    arr[:, :, 3] = (alpha * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def crop_slide(im: Image.Image) -> Image.Image:
    w, h = im.size
    top = int(h * 0.085)
    bot = int(h * 0.90)
    return im.crop((0, top, w, bot)).convert("RGB")


def trim_black(im: Image.Image, threshold=16, pad=24) -> Image.Image:
    arr = np.array(im.convert("RGB"))
    mask = arr.max(axis=2) > threshold
    ys, xs = np.where(mask)
    left, right = int(xs.min()), int(xs.max()) + 1
    top, bot = int(ys.min()), int(ys.max()) + 1
    left = max(0, left - pad)
    top = max(0, top - pad)
    right = min(im.width, right + pad)
    bot = min(im.height, bot + pad)
    return im.crop((left, top, right, bot))


def main():
    slide = crop_slide(Image.open(WF))
    slide = slide.resize((slide.width * 3, slide.height * 3), Image.Resampling.LANCZOS)
    sw, sh = slide.size

    bracelet = key_white(Image.open(BR))
    bw = int(sw * 0.40)
    bh = int(bracelet.height * (bw / bracelet.width))
    bracelet = bracelet.resize((bw, bh), Image.Resampling.LANCZOS)
    glow = bracelet.split()[-1].filter(ImageFilter.GaussianBlur(28))
    glow_col = Image.new("RGBA", bracelet.size, (186, 120, 230, 90))
    glow_layer = Image.new("RGBA", bracelet.size, (0, 0, 0, 0))
    glow_layer.paste(glow_col, (0, 0), glow)

    # Fully on-canvas, overlapping the phone and reaching toward the laptop
    x = max(8, int(sw * 0.01) - int(bw * 0.04))
    y = sh - int(bh * 0.70)
    overflow_b = max(0, y + bh - sh) + 16
    overflow_l = max(0, -x) + 12
    overflow_r = max(0, x + bw - sw) + 8
    x += overflow_l
    cw, ch = sw + overflow_l + overflow_r, sh + overflow_b
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 255))
    canvas.paste(slide, (overflow_l, 0))
    canvas.alpha_composite(glow_layer, (x, y))
    canvas.alpha_composite(bracelet, (x, y))

    out = trim_black(canvas.convert("RGB"), pad=20)
    out.save(OUT, "PNG", optimize=True)
    out.save(OUT_CARD, "PNG", optimize=True)
    print("wrote", OUT, out.size)


if __name__ == "__main__":
    main()
