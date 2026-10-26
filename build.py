"""Genera Cozy Crosshairs: miras pequeñas con formas bonitas para el centro de la pantalla.

Cada forma es un paquete aparte (Minecraft solo usa una mira a la vez).
Resultado: dist/<versión mc>/cozy-crosshairs-<forma>-<versión>+<mc>.zip
"""
import io
import json
import pathlib
import zipfile

from PIL import Image

VERSION = "1.0.0"
ROOT = pathlib.Path(__file__).parent
DIST = ROOT / "dist"
LOOM = pathlib.Path.home() / ".gradle/caches/fabric-loom"

VERSIONS = {
    "26.3": dict(mcmeta={"min_format": 97, "max_format": 97}, legacy=False),
    "1.21.1": dict(mcmeta={"pack_format": 34}, legacy=False),
    "1.20.1": dict(mcmeta={"pack_format": 15}, legacy=True),
}

# Cada forma en una cuadrícula de 15x15; el centro de la pantalla es la columna/fila 7.
SHAPES = {
    "dot": ("Dot", """
.......
.......
...#...
..###..
...#...
.......
.......
"""),
    "mini-plus": ("Mini Plus", """
.......
...#...
...#...
.##.##.
...#...
...#...
.......
"""),
    "ring": ("Ring", """
.......
..###..
.#...#.
.#...#.
.#...#.
..###..
.......
"""),
    "ring-dot": ("Ring Dot", """
.........
...###...
..#...#..
.#.....#.
.#..#..#.
.#.....#.
..#...#..
...###...
.........
"""),
    "star": ("Star", """
.........
....#....
....#....
.#######.
..#####..
...###...
..##.##..
..#...#..
.........
"""),
    "sparkle": ("Sparkle", """
.........
....#....
....#....
...###...
.###.###.
...###...
....#....
....#....
.........
"""),
    "moon": ("Moon", """
.........
...###...
..##.....
.##......
.##......
.##......
..##.....
...###...
.........
"""),
    "flower": ("Flower", """
.......
.##.##.
.##.##.
...#...
.##.##.
.##.##.
.......
"""),
    "paw": ("Paw", """
.......
.#.#.#.
.......
..###..
.#####.
.##.##.
.......
"""),
    "cloud": ("Cloud", """
...........
...........
....##.....
...#..#....
..#....##..
.#.......#.
.#.......#.
..#######..
...........
...........
...........
"""),
    "diamond": ("Diamond", """
.......
...#...
..#.#..
.#...#.
..#.#..
...#...
.......
"""),
    "snowflake": ("Snowflake", """
#..#..#
.#.#.#.
..###..
###.###
..###..
.#.#.#.
#..#..#
"""),
    "corners": ("Corners", """
.........
.##...##.
.#.....#.
.........
....#....
.........
.#.....#.
.##...##.
.........
"""),
    "chevron": ("Chevron", """
.........
.........
....#....
...#.#...
..#...#..
.#.....#.
.........
.........
.........
"""),
    "butterfly": ("Butterfly", """
.........
.##...##.
.###.###.
..##.##..
....#....
..##.##..
.###.###.
.........
.........
"""),
}


def shape_image(art):
    rows = [r for r in art.strip("\n").split("\n")]
    h, w = len(rows), len(rows[0])
    assert all(len(r) == w for r in rows), art
    im = Image.new("RGBA", (15, 15))
    ox, oy = 7 - w // 2, 7 - h // 2
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "#":
                im.putpixel((ox + x, oy + y), (255, 255, 255, 255))
    return im


def jar_png(mc, path):
    with zipfile.ZipFile(LOOM / mc / "minecraft-client.jar") as z:
        return Image.open(io.BytesIO(z.read(path))).convert("RGBA")


def pack_icon(cross):
    """Icono 64x64: la mira en grande sobre un fondo celeste suave."""
    icon = Image.new("RGBA", (64, 64), (174, 214, 241, 255))
    for y in range(64):
        t = y / 63
        for x in range(64):
            icon.putpixel((x, y), (int(174 + 40 * t), int(214 - 10 * t), int(241), 255))
    big = cross.crop((1, 1, 14, 14)).resize((52, 52), Image.NEAREST)
    shadow = Image.new("RGBA", big.size, (60, 70, 120, 0))
    shadow.putalpha(big.getchannel("A").point(lambda a: 120 if a else 0))
    icon.alpha_composite(shadow, (8, 8))
    icon.alpha_composite(big, (6, 6))
    return icon


def build():
    count = 0
    for mc, cfg in VERSIONS.items():
        out = DIST / mc
        out.mkdir(parents=True, exist_ok=True)
        icons = jar_png(mc, "assets/minecraft/textures/gui/icons.png") if cfg["legacy"] else None
        for sid, (name, art) in SHAPES.items():
            cross = shape_image(art)
            mcmeta = {"pack": dict(cfg["mcmeta"], description=f"§bCozy Crosshairs§r · {name}")}
            path = out / f"cozy-crosshairs-{sid}-{VERSION}+{mc}.zip"
            with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
                z.writestr("pack.mcmeta", json.dumps(mcmeta, indent=2, ensure_ascii=False))
                buf = io.BytesIO()
                pack_icon(cross).save(buf, "PNG")
                z.writestr("pack.png", buf.getvalue())
                buf = io.BytesIO()
                if cfg["legacy"]:
                    sheet = icons.copy()
                    sheet.paste(Image.new("RGBA", (15, 15)), (0, 0))
                    sheet.alpha_composite(cross, (0, 0))
                    sheet.save(buf, "PNG")
                    z.writestr("assets/minecraft/textures/gui/icons.png", buf.getvalue())
                else:
                    cross.save(buf, "PNG")
                    z.writestr("assets/minecraft/textures/gui/sprites/hud/crosshair.png", buf.getvalue())
            count += 1
    print(count, "paquetes en", DIST)


if __name__ == "__main__":
    build()
