"""Render Helderberg night vistas with blinking obstruction beacons."""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def find_red_beacons(im: Image.Image, max_points: int = 8) -> list[tuple[int, int]]:
    arr = np.asarray(im.convert("RGB"), dtype=np.float32)
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    score = r - 0.55 * g - 0.55 * b
    score = np.where((r > 120) & (score > 40), score, 0)
    h, w = score.shape
    score[: int(h * 0.06), :] = 0
    points: list[tuple[int, int, float]] = []
    block = 28
    for y in range(0, h - block, block // 2):
        for x in range(0, w - block, block // 2):
            patch = score[y : y + block, x : x + block]
            if patch.max() < 55:
                continue
            iy, ix = np.unravel_index(int(patch.argmax()), patch.shape)
            py, px = y + int(iy), x + int(ix)
            points.append((px, py, float(patch.max())))
    points.sort(key=lambda t: t[2], reverse=True)
    kept: list[tuple[int, int]] = []
    for x, y, _s in points:
        if any((x - kx) ** 2 + (y - ky) ** 2 < 35**2 for kx, ky in kept):
            continue
        kept.append((x, y))
        if len(kept) >= max_points:
            break
    return kept


def radial_glow(size: int, color: tuple[int, int, int], intensity: float) -> Image.Image:
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = glow.load()
    cx = cy = size / 2
    rmax = size / 2
    cr, cg, cb = color
    for y in range(size):
        for x in range(size):
            d = math.hypot(x - cx, y - cy) / rmax
            if d >= 1:
                continue
            a = (1 - d) ** 2.2 * intensity
            if d < 0.18:
                a = min(1.0, a + 0.85 * intensity)
            a = max(0.0, min(1.0, a))
            t = d
            rr = int(cr + (255 - cr) * (1 - t) * 0.25)
            gg = int(cg * (1 - 0.4 * t))
            bb = int(cb * (1 - 0.2 * t))
            px[x, y] = (rr, gg, bb, int(255 * a))
    return glow.filter(ImageFilter.GaussianBlur(radius=size * 0.08))


def star_field(w: int, h: int, seed: int = 7) -> Image.Image:
    rng = np.random.default_rng(seed)
    stars = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(stars)
    n = int(w * h * 0.00012)
    for _ in range(n):
        x = int(rng.integers(0, w))
        y = int(rng.integers(0, int(h * 0.55)))
        bright = int(rng.integers(140, 255))
        r = int(rng.choice([0, 0, 0, 1, 1, 2]))
        a = int(rng.integers(80, 200))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(bright, bright, min(255, bright + 20), a))
    return stars


def beacon_phase(frame: int, n_frames: int, phase_offset: float) -> float:
    t = (frame / n_frames + phase_offset) % 1.0
    if t < 0.08:
        return 0.55 + 0.45 * math.sin(math.pi * t / 0.08)
    if t < 0.14:
        return 0.35 * (1 - (t - 0.08) / 0.06)
    return 0.12 + 0.04 * math.sin(2 * math.pi * t)


def render_night_anim(
    src_path: Path,
    out_gif: Path,
    out_still: Path | None,
    n_frames: int = 40,
    fps: int = 12,
    max_beacons: int = 6,
) -> list[tuple[int, int]]:
    base = Image.open(src_path).convert("RGB")
    base = ImageEnhance.Brightness(base).enhance(0.92)
    base = ImageEnhance.Contrast(base).enhance(1.12)
    base = ImageEnhance.Color(base).enhance(1.08)
    w, h = base.size

    beacons = find_red_beacons(base, max_points=max_beacons)
    if len(beacons) < 2:
        beacons = [
            (int(w * 0.58), int(h * 0.42)),
            (int(w * 0.62), int(h * 0.40)),
            (int(w * 0.66), int(h * 0.43)),
            (int(w * 0.78), int(h * 0.36)),
        ]
        print(f"  fallback beacons for {src_path.name}")
    print(f"  {src_path.name}: beacons={beacons}")

    stars0 = star_field(w, h, seed=hash(src_path.name) % 10000)
    frames: list[Image.Image] = []

    glow_big = [radial_glow(s, (255, 40, 30), 1.0) for s in (90, 140, 200)]
    glow_core = radial_glow(36, (255, 220, 200), 1.0)

    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h * 0.55
    dist = np.sqrt(((xx - cx) / (w * 0.7)) ** 2 + ((yy - cy) / (h * 0.7)) ** 2)

    for fi in range(n_frames):
        canvas = base.convert("RGBA")
        star_a = 0.35 + 0.25 * (0.5 + 0.5 * math.sin(2 * math.pi * fi / n_frames + 0.5))
        stars = ImageEnhance.Brightness(stars0).enhance(0.7 + 0.5 * star_a)
        canvas = Image.alpha_composite(canvas, stars)

        pulse = 0.18 + 0.06 * math.sin(2 * math.pi * fi / n_frames)
        alpha = np.clip((dist - 0.55) / 0.7, 0, 1) * (40 + 30 * pulse)
        vig_arr = np.zeros((h, w, 4), dtype=np.uint8)
        vig_arr[..., 3] = alpha.astype(np.uint8)
        canvas = Image.alpha_composite(canvas, Image.fromarray(vig_arr, "RGBA"))

        light_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        for bi, (bx, by) in enumerate(beacons):
            phase = bi * 0.17
            if bi >= len(beacons) - 1:
                phase += 0.35
            inten = beacon_phase(fi, n_frames, phase)
            t = (fi / n_frames + phase) % 1.0
            if bi == 0 and 0.45 < t < 0.52:
                inten = max(inten, 0.9)

            for gimg, scale in zip(glow_big, (0.55, 0.85, 1.15)):
                s = max(8, int(gimg.size[0] * (0.45 + 0.7 * inten) * scale / 1.15))
                g = gimg.resize((s, s), Image.Resampling.LANCZOS)
                ga = np.asarray(g).astype(np.float32)
                ga[..., 3] *= 0.35 + 0.65 * inten
                g = Image.fromarray(np.clip(ga, 0, 255).astype(np.uint8), "RGBA")
                light_layer.alpha_composite(g, (bx - s // 2, by - s // 2))

            if inten > 0.45:
                cs = max(6, int(18 + 22 * inten))
                core = glow_core.resize((cs, cs), Image.Resampling.LANCZOS)
                ca = np.asarray(core).astype(np.float32)
                ca[..., 3] *= inten
                core = Image.fromarray(np.clip(ca, 0, 255).astype(np.uint8), "RGBA")
                light_layer.alpha_composite(core, (bx - cs // 2, by - cs // 2))

            if inten > 0.65:
                shaft = Image.new("RGBA", (w, h), (0, 0, 0, 0))
                sd = ImageDraw.Draw(shaft)
                shaft_h = int(80 + 100 * inten)
                shaft_w = max(2, int(3 + 5 * inten))
                for dy in range(shaft_h):
                    a = int(90 * inten * (1 - dy / shaft_h) ** 1.5)
                    y0 = by - dy
                    if y0 < 0:
                        break
                    sd.ellipse(
                        (bx - shaft_w, y0 - 1, bx + shaft_w, y0 + 1),
                        fill=(255, 60, 40, a),
                    )
                shaft = shaft.filter(ImageFilter.GaussianBlur(radius=2.5))
                light_layer = Image.alpha_composite(light_layer, shaft)

        canvas = Image.alpha_composite(canvas, light_layer)

        rng = np.random.default_rng(fi + 3)
        rgb = np.asarray(canvas.convert("RGB")).astype(np.int16)
        grain = rng.normal(0, 3.5, rgb.shape).astype(np.int16)
        rgb = np.clip(rgb + grain, 0, 255).astype(np.uint8)
        frames.append(Image.fromarray(rgb, "RGB"))

    if out_still:
        frames[2].save(out_still, quality=92)
        print(f"  still -> {out_still.name}")

    tw = 760
    th = int(h * tw / w)
    frames_r = [f.resize((tw, th), Image.Resampling.LANCZOS) for f in frames]
    duration = int(1000 / fps)
    frames_r[0].save(
        out_gif,
        save_all=True,
        append_images=frames_r[1:],
        duration=duration,
        loop=0,
        optimize=True,
        disposal=2,
    )
    mb = out_gif.stat().st_size / (1024 * 1024)
    print(f"  gif -> {out_gif.name} ({mb:.2f} MB, {n_frames} frames)")
    return beacons


def main() -> None:
    print("Rendering Helderberg night beacon animations...")
    render_night_anim(
        ASSETS / "helderberg_night_ridge.jpg",
        ASSETS / "fig11_helderberg_night.gif",
        ASSETS / "helderberg_night_ridge_lit.jpg",
        n_frames=40,
        fps=12,
        max_beacons=6,
    )
    render_night_anim(
        ASSETS / "helderberg_night_towers.jpg",
        ASSETS / "fig12_tower_beacons_night.gif",
        ASSETS / "helderberg_night_towers_lit.jpg",
        n_frames=40,
        fps=12,
        max_beacons=5,
    )
    print("done")


if __name__ == "__main__":
    main()
