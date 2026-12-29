"""Makes OpenFS's own textures for runways in assets/textures.

The left half of each is for the ends of a runway, darkened by tyres, and the
right half for its middle. The height is two runway widths and repeats.
"""
import pathlib

import numpy as np
from PIL import Image

SIDE = 512
target = pathlib.Path(__file__).resolve().parent.parent / "assets" / "textures"
random = np.random.default_rng(9)


def noise(width, coarse, stretch=1.0):
    """Repeating noise from -1 to 1. Larger `coarse` gives larger spots."""
    fy, fx = np.meshgrid(np.fft.fftfreq(SIDE) * SIDE * stretch, np.fft.fftfreq(width) * SIDE, indexing="ij")
    keep = np.exp(-((np.hypot(fx, fy) * coarse / SIDE) ** 2))
    spots = np.fft.ifft2(np.fft.fft2(random.standard_normal((SIDE, width))) * keep).real
    return spots / np.abs(spots).max()


def half(base, grain, worn, slabs):
    width = SIDE // 2
    shade = base + grain * noise(width, 1.2) + grain * 0.8 * noise(width, 9) + grain * 0.7 * noise(width, 50)
    shade += grain * 0.6 * noise(width, 5, stretch=14)
    if slabs:
        for i in range(0, SIDE, 64):
            shade[i, :] -= 14
        for i in range(0, width, 43):
            shade[:, i] -= 14
    if worn:
        x = np.linspace(-1, 1, width)
        tracks = np.exp(-(((np.abs(x) - 0.2) / 0.13) ** 2)) * 0.8 + np.exp(-((x / 0.5) ** 2)) * 0.35
        streaks = 0.75 + 0.45 * noise(width, 3, stretch=40)
        shade -= tracks[None, :] * streaks * base * 0.38
    return shade


def save(name, tint, base, grain, slabs):
    shade = np.concatenate([half(base, grain, True, slabs), half(base, grain, False, slabs)], axis=1)
    picture = shade[..., None] * np.array(tint)
    Image.fromarray(picture.clip(0, 255).astype("uint8")).save(target / name)


target.mkdir(parents=True, exist_ok=True)
save("runway11.bmp", (1.0, 0.98, 0.93), 158, 13, True)
save("runway12.bmp", (1.0, 1.0, 1.02), 88, 13, False)
save("taxi_asphalt.bmp", (1.0, 1.0, 1.02), 96, 12, False)
