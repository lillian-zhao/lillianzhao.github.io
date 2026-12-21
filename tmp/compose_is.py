"""IS Projects device mockup — clean studio shot, no title behind the laptop."""
from pathlib import Path
from PIL import Image

ROOT = Path(r"c:\Users\lilli\Documents\GitHub\lillianzhao.github.io")
SRC = ROOT / "tmp" / "is-projects-laptop-only.png"

OUT_HERO = ROOT / "img" / "is-projects-laptop.jpg"
OUT_CARD = ROOT / "img" / "is-projects-laptop-card.jpg"
OUT_PCD = ROOT / "img" / "pcd" / "is-projects-laptop.jpg"
OUT_HERO_PNG = ROOT / "img" / "is-projects-laptop.png"
OUT_CARD_PNG = ROOT / "img" / "is-projects-laptop-card.png"

CARD_SIZE = (1200, 900)   # matches open-photos / srts cards
PCD_SIZE = (800, 450)     # carousel
JPG_OPTS = dict(quality=92, optimize=True, subsampling=0)


def sample_bg(im: Image.Image):
    px = im.getpixel((2, 2))
    return px[:3] if isinstance(px, tuple) else (248, 248, 250)


def contain(im: Image.Image, size, bg):
    canvas = Image.new("RGB", size, bg)
    fitted = im.copy()
    fitted.thumbnail(size, Image.Resampling.LANCZOS)
    x = (size[0] - fitted.width) // 2
    y = (size[1] - fitted.height) // 2
    canvas.paste(fitted, (x, y))
    return canvas


def main():
    src = Image.open(SRC).convert("RGB")
    bg = sample_bg(src)

    hero = src  # 16:9 studio shot
    hero.save(OUT_HERO, "JPEG", **JPG_OPTS)
    hero.save(OUT_HERO_PNG, "PNG", optimize=True)

    card = contain(src, CARD_SIZE, bg)
    card.save(OUT_CARD, "JPEG", **JPG_OPTS)
    card.save(OUT_CARD_PNG, "PNG", optimize=True)

    pcd = src.resize(PCD_SIZE, Image.Resampling.LANCZOS)
    pcd.save(OUT_PCD, "JPEG", **JPG_OPTS)
    print("wrote", OUT_HERO, hero.size)
    print("wrote", OUT_CARD, card.size)
    print("wrote", OUT_PCD, pcd.size)


if __name__ == "__main__":
    main()
