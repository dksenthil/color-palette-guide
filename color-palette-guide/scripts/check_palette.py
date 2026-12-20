"""Classify palettes by CIELAB lightness profile and check text contrast.

Usage:
    python -I check_palette.py NAME [NAME ...]        # palette/colormap names
    python -I check_palette.py --hex "#fff,#888,#000"  # explicit colours
    python -I check_palette.py --contrast FG BG        # WCAG contrast ratio

Names are looked up in pypalettes first, then matplotlib.
"""
import argparse
import sys

import numpy as np

N_SAMPLES = 64


def hex_to_rgb(h: str) -> np.ndarray:
    h = h.lstrip("#")
    return np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)]) / 255.0


def srgb_to_linear(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lightness(rgb: np.ndarray) -> np.ndarray:
    """CIELAB L* (0-100) from sRGB rows in [0, 1]."""
    lin = srgb_to_linear(rgb)
    y = lin @ np.array([0.2126, 0.7152, 0.0722])
    return np.where(y > 0.008856, 116 * np.cbrt(y) - 16, 903.3 * y)


def contrast(fg: str, bg: str) -> float:
    def lum(h: str) -> float:
        return float(srgb_to_linear(hex_to_rgb(h)) @ np.array([0.2126, 0.7152, 0.0722]))

    a, b = sorted((lum(fg), lum(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def load_colors(name: str) -> np.ndarray:
    try:
        from pypalettes import load_cmap

        cmap = load_cmap(name, cmap_type="continuous")
    except Exception:
        import matplotlib

        cmap = matplotlib.colormaps[name]  # KeyError if unknown
    return np.asarray(cmap(np.linspace(0, 1, N_SAMPLES)))[:, :3]


def classify(L: np.ndarray, rgb: np.ndarray) -> str:
    """Label by lightness extrema count and end-colour distance."""
    span = L.max() - L.min()
    if span < 15:
        return "low lightness range: unsuitable for ordered data"
    tol = 0.5
    d = np.diff(L)
    d = d[np.abs(d) > tol]  # ignore flat noise
    turns = int((np.diff(np.sign(d)) != 0).sum()) if len(d) else 0
    ends_same = float(np.linalg.norm(rgb[0] - rgb[-1])) < 0.15
    if turns == 0:
        direction = "dark -> light" if L[0] < L[-1] else "light -> dark"
        return f"sequential, {direction}; guide wants dark = high on a light background"
    if turns == 1 and ends_same:
        return "cyclic (one extremum, start ~ end colour)"
    if turns == 1:
        kind = "light" if L[N_SAMPLES // 2] > max(L[0], L[-1]) else "dark"
        return f"diverging ({kind} centre; guide wants light centre on light background)"
    return f"NOT lightness-ordered ({turns} lightness reversals): categorical/artistic use only"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--hex", help="comma-separated hex colours")
    ap.add_argument("--contrast", nargs=2, metavar=("FG", "BG"))
    a = ap.parse_args()

    if a.contrast:
        r = contrast(*a.contrast)
        print(f"{a.contrast[0]} on {a.contrast[1]}: {r:.2f}:1  "
              f"{'PASS AA' if r >= 4.5 else 'large text only' if r >= 3 else 'FAIL'}")
    if a.hex:
        rgb = np.array([hex_to_rgb(h) for h in a.hex.split(",")])
        L = lightness(rgb)
        print(f"hex list: L* = {np.round(L, 1).tolist()}")
    for n in a.names:
        try:
            rgb = load_colors(n)
            L = lightness(rgb)
        except Exception as e:
            print(f"{n}: not found ({type(e).__name__}); check spelling or install pypalettes")
            continue
        print(f"{n}: L* {L.min():.0f}-{L.max():.0f}, {classify(L, rgb)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
