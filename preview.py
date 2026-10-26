"""Vista previa de todas las miras: images/catalogo.png"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

from build import SHAPES, shape_image

ROOT = pathlib.Path(__file__).parent
FONT = "C:/Windows/Fonts/segoeuib.ttf"
FONT_R = "C:/Windows/Fonts/segoeui.ttf"

if __name__ == "__main__":
    (ROOT / "images").mkdir(exist_ok=True)
    cols, cell = 5, 220
    rows = (len(SHAPES) + cols - 1) // cols
    W, H = cols * cell + 60, rows * cell + 170
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(120 + 60 * t), int(170 + 30 * t), int(220 + 20 * t)))
    d.text((W // 2, 60), "Cozy Crosshairs", font=ImageFont.truetype(FONT, 56), fill="white", anchor="mm",
           stroke_width=3, stroke_fill=(60, 80, 140))
    d.text((W // 2, 112), f"{len(SHAPES)} small crosshairs · 1.20.1 to 26.3", font=ImageFont.truetype(FONT_R, 26),
           fill="white", anchor="mm")
    f = ImageFont.truetype(FONT, 24)
    for i, (sid, (name, art)) in enumerate(SHAPES.items()):
        x0 = 30 + (i % cols) * cell
        y0 = 150 + (i // cols) * cell
        d.rounded_rectangle((x0 + 10, y0 + 10, x0 + cell - 10, y0 + cell - 10), 24, fill=(70, 96, 150))
        big = shape_image(art).resize((150, 150), Image.NEAREST)
        im.paste(big, (x0 + (cell - 150) // 2, y0 + 18), big)
        d.text((x0 + cell // 2, y0 + cell - 32), name, font=f, fill="white", anchor="mm")
    im.save(ROOT / "images/catalogo.png", optimize=True)
    print("ok")
