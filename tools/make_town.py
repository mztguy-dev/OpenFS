"""Makes OpenFS's own pictures of walls, roofs, taxiways and trees for the
satellite world in assets/textures.

Walls show four floors with four windows each and repeat both ways.
"""
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

target = pathlib.Path(__file__).resolve().parent.parent / "assets" / "textures"
random = np.random.default_rng(12)
SIDE = 256
BAY = SIDE // 4


def grain(height, width, strength, blur=0.0):
    spots = random.standard_normal((height, width))
    if blur:
        image = Image.fromarray((spots * 40 + 128).clip(0, 255).astype("uint8"))
        spots = (np.asarray(image.filter(ImageFilter.GaussianBlur(blur)), dtype=float) - 128) / 40 * blur * 2
    return spots * strength


def save(name, picture):
    Image.fromarray(np.asarray(picture).clip(0, 255).astype("uint8")).save(target / f"{name}.bmp")


def wall(name, color, window, glass, frame=None, line=None, streak=0.0, courses=0, sill=True):
    """`window` is left, top, right and bottom in a bay of 64 pixels."""
    base = np.ones((SIDE, SIDE, 3)) * np.array(color)
    base += (grain(SIDE, SIDE, 3.0) + grain(SIDE, SIDE, 4.0, 6.0))[..., None]
    if streak:
        base += np.repeat(grain(1, SIDE, streak), SIDE, 0)[..., None]
    if courses:
        for y in range(0, SIDE, courses):
            base[y, :] *= 0.86
    image = Image.fromarray(base.clip(0, 255).astype("uint8"))
    draw = ImageDraw.Draw(image)
    for floor in range(4):
        if line:
            draw.rectangle([0, floor * BAY + BAY - 5, SIDE, floor * BAY + BAY - 1], fill=line)
        for bay in range(4):
            x, y = bay * BAY, floor * BAY
            left, top, right, bottom = window
            if frame:
                draw.rectangle([x + left - 3, y + top - 3, x + right + 3, y + bottom + 3], fill=frame)
            shade = random.uniform(0.55, 1.35)
            pane = tuple(int(min(c * shade, 255)) for c in glass)
            draw.rectangle([x + left, y + top, x + right, y + bottom], fill=pane)
            # The sky is brighter in the upper part of a pane.
            bright = tuple(min(int(c * 1.25 + 14), 255) for c in pane)
            draw.rectangle([x + left, y + top, x + right, y + top + (bottom - top) // 3], fill=bright)
            if random.random() < 0.35:
                draw.rectangle([x + left, y + top, x + right, y + top + (bottom - top) // 2], fill=tuple(int(c * 0.8 + 36) for c in color))
            if right - left > 24 and frame:
                middle = x + (left + right) // 2
                draw.line([middle, y + top, middle, y + bottom], fill=frame, width=2)
            if sill and frame:
                draw.rectangle([x + left - 4, y + bottom + 3, x + right + 4, y + bottom + 5], fill=tuple(int(c * 0.7) for c in color))
    save(name, image)


target.mkdir(parents=True, exist_ok=True)
wall("town_plaster", (205, 194, 172), (20, 18, 44, 44), (62, 72, 84), (232, 230, 224))
wall("town_brick", (146, 92, 74), (20, 16, 43, 45), (52, 60, 72), (214, 208, 198), courses=5)
wall("town_white", (214, 214, 210), (12, 16, 52, 46), (70, 84, 98), (240, 240, 238), line=(184, 184, 182))
wall("town_grey", (158, 156, 150), (15, 17, 49, 45), (58, 68, 80), (126, 126, 124), line=(138, 136, 132), streak=3)
wall("town_strip", (178, 172, 160), (0, 18, 63, 46), (56, 74, 92), None, line=(150, 146, 138))
wall("town_glass", (96, 112, 124), (2, 3, 61, 58), (84, 112, 134), None, line=(70, 82, 92))
wall("town_stone", (172, 160, 136), (21, 14, 43, 47), (48, 54, 62), (196, 186, 164), line=(150, 138, 116), courses=16)
# Sheds have hardly any windows.
metal = np.ones((SIDE, SIDE, 3)) * np.array((176, 180, 182))
metal *= (0.93 + 0.07 * np.sign(np.sin(np.arange(SIDE) / SIDE * 2 * np.pi * 32)))[None, :, None]
metal += (grain(SIDE, SIDE, 2.0) + np.repeat(grain(1, SIDE, 3.0), SIDE, 0))[..., None]
metal[::BAY, :] *= 0.8
save("town_metal", metal)
wall("town_hall", (188, 192, 196), (3, 6, 60, 52), (76, 104, 128), (222, 226, 230), sill=False)

# Every colour that a roof can have, in blocks so that they stay apart when packed.
red, green, blue = np.meshgrid(np.arange(16), np.arange(16), np.arange(16), indexing="ij")
roofs = np.zeros((64, 64, 3))
roofs[(green % 4 * 16 + blue), (red * 4 + green // 4)] = np.stack([red, green, blue], -1) * 17
save("town_roofs", np.repeat(np.repeat(roofs, 4, 0), 4, 1)[::-1])

pavement = np.ones((SIDE, SIDE, 3)) * np.array((112, 112, 114)) + (grain(SIDE, SIDE, 5) + grain(SIDE, SIDE, 6, 5))[..., None]
save("town_asphalt", pavement)
slabs = np.ones((SIDE, SIDE, 3)) * np.array((164, 162, 154)) + (grain(SIDE, SIDE, 4) + grain(SIDE, SIDE, 7, 7))[..., None]
slabs[::64, :] *= 0.84
slabs[:, ::64] *= 0.84
save("town_concrete", slabs)
save("town_yellow", np.ones((8, 8, 3)) * np.array((222, 176, 40)) )

# Trees: four rows of four pictures from the bottom, which are bushes, firs,
# palms, and trees with leaves.
CELL = 128
BIG = 3
sheet = np.zeros((CELL * 4, CELL * 4, 4), dtype="uint8")


def leaves(draw, spots, radius, color, spread):
    for x, y, light in spots:
        shade = light * random.uniform(1 - spread, 1 + spread)
        r = radius * random.uniform(0.6, 1.2)
        draw.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=tuple(int(min(c * shade, 255)) for c in color) + (255,))


def leafy(color, wide, trunk):
    size = CELL * BIG
    image = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(image)
    middle = size / 2
    draw.polygon([(middle - 11, size), (middle + 11, size), (middle + 5, size * 0.4), (middle - 5, size * 0.4)], fill=(86, 72, 58, 255))
    spots = []
    clumps = [(random.uniform(-0.62, 0.62) * wide, random.uniform(-0.75, 0.8), random.uniform(0.22, 0.38)) for _ in range(26)]
    top, bottom = 0.03, trunk
    for cx, cy, r in clumps:
        if cx * cx / (wide * wide) + cy * cy > 0.9:
            continue
        for _ in range(85):
            angle, far = random.uniform(0, 6.283), random.uniform(0, 1) ** 0.5 * r
            x, y = cx * 0.46 + np.cos(angle) * far * 0.46, cy + np.sin(angle) * far
            px, py = middle + x * size, (top + (y + 1.1) / 2.2 * (bottom - top)) * size
            spots.append((px, py, 0.62 + 0.5 * (-np.sin(angle) * far / r * 0.5 + 0.5 - y * 0.35)))
    random.shuffle(spots)
    leaves(draw, spots, 5.5, color, 0.22)
    return image


def fir(color, wide):
    size = CELL * BIG
    image = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(image)
    middle = size / 2
    draw.rectangle([middle - 5, size * 0.8, middle + 5, size], fill=(78, 62, 48, 255))
    spots = []
    for _ in range(3200):
        y = random.uniform(0, 1) ** 0.62
        layer = 0.72 + 0.28 * ((y * 11) % 1.0)
        x = random.uniform(-1, 1)
        spots.append((middle + x * wide * y * layer * size * 0.5, (0.02 + y * 0.9) * size, 0.55 + 0.4 * (1 - abs(x)) + 0.25 * (1 - (y * 11) % 1.0)))
    spots.sort(key=lambda s: s[2])
    leaves(draw, spots, 4.0, color, 0.2)
    return image


def palm(color, lean):
    size = CELL * BIG
    image = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(image)
    top = (size * (0.5 + lean), size * 0.26)
    foot = (size * 0.5, size)
    for i in range(60):
        t = i / 60
        x = foot[0] + (top[0] - foot[0]) * t * t
        y = foot[1] + (top[1] - foot[1]) * t
        shade = 0.9 + 0.12 * (i % 2)
        draw.rectangle([x - 6 + 2 * t, y - 6, x + 6 - 2 * t, y + 1], fill=tuple(int(c * shade) for c in (122, 104, 84)) + (255,))
    for i in range(19):
        angle = -np.pi * (i + 0.5) / 19 + random.uniform(-0.12, 0.12)
        length = size * random.uniform(0.30, 0.38)
        shade = random.uniform(0.7, 1.25)
        for t in np.linspace(0, 1, 46):
            x = top[0] + np.cos(angle) * length * t
            y = top[1] + np.sin(angle) * length * t * 0.75 + t * t * size * 0.24
            hang = size * 0.055 * np.sin(np.pi * min(t * 1.05 + 0.08, 1))
            draw.line([x, y - hang * 0.25, x + np.cos(angle) * hang * 0.6, y + hang], fill=tuple(int(min(c * shade, 255)) for c in color) + (255,), width=4)
    return image


def bush(color):
    size = CELL * BIG
    image = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(image)
    # Eight small ones by eight, of which the lowest four on the left are used.
    step = size // 4
    for i in range(4):
        spots = []
        for _ in range(260):
            angle, far = random.uniform(0, np.pi), random.uniform(0, 1) ** 0.5
            spots.append((step * (i + 0.5) + np.cos(angle) * far * step * 0.42, size - np.sin(angle) * far * step * 0.8, 0.6 + 0.6 * np.sin(angle) * far))
        leaves(draw, spots, 6, color, 0.25)
    return image


def put(row, column, image):
    small = image.resize((CELL, CELL), Image.LANCZOS)
    top = (3 - row) * CELL
    sheet[top:top + CELL, column * CELL:(column + 1) * CELL] = np.asarray(small)


put(0, 0, bush((92, 112, 58)))
for i, (color, wide) in enumerate([((58, 84, 52), 0.62), ((50, 74, 50), 0.5), ((66, 90, 56), 0.7), ((54, 78, 60), 0.56)]):
    put(1, i, fir(color, wide))
for i, (color, lean) in enumerate([((94, 122, 56), 0.05), ((84, 114, 52), -0.07), ((104, 126, 62), 0.0), ((88, 112, 50), 0.1)]):
    put(2, i, palm(color, lean))
for i, (color, wide, trunk) in enumerate([((88, 112, 54), 0.95, 0.84), ((74, 102, 50), 0.8, 0.88), ((104, 120, 60), 1.0, 0.8), ((82, 104, 58), 0.7, 0.9)]):
    put(3, i, leafy(color, wide, trunk))

# Four bytes for each pixel, from the bottom, with how solid it is.
height, width = sheet.shape[:2]
pixels = sheet[::-1][..., [2, 1, 0, 3]].tobytes()
header = b"BM" + (54 + len(pixels)).to_bytes(4, "little") + bytes(4) + (54).to_bytes(4, "little")
about = (40).to_bytes(4, "little") + width.to_bytes(4, "little") + height.to_bytes(4, "little")
about += (1).to_bytes(2, "little") + (32).to_bytes(2, "little") + bytes(4) + len(pixels).to_bytes(4, "little") + bytes(16)
(target / "trees_town.bmp").write_bytes(header + about + pixels)
