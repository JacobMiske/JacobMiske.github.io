"""Shared drawing code for the county autonomy and control maps.

Used by build_map.py (version 1 indices) and build_v2.py (version 2 indices).
"""
import io
import math
import zipfile
from pathlib import Path

import numpy as np
import shapefile  # pyshp
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

# Serif type for every figure. DejaVu Serif ships with matplotlib, so the figures look the same on
# any machine; it has a real bold face, lining numerals and the arrow glyphs the labels use.
# (Charter and Palatino on macOS load in regular weight only; Georgia's numerals are old-style.)
matplotlib.rcParams["font.family"] = "serif"
matplotlib.rcParams["font.serif"] = ["DejaVu Serif"]

INK, MUTED, EDGE = "#191919", "#666666", "#ffffff"
INSET = {"02": (0.01, 0.05, 0.20, 0.22), "15": (0.22, 0.06, 0.09, 0.09)}
PROJ = {"02": (-154, 50, 55, 65), "15": (-157, 3, 8, 18), None: (-96, 23, 29.5, 45.5)}
SOURCE_V1 = ("Data: 2022 Census of Governments, 2020 Census self-response and population "
             "centers. jacobmiske.github.io")


# --- Projection (Albers equal-area, with Alaska and Hawaii insets) ----------------------------
def albers(lon, lat, lon0, lat0, p1, p2):
    lon, lat = np.radians(lon), np.radians(lat)
    lon0, lat0, p1, p2 = map(math.radians, (lon0, lat0, p1, p2))
    n = (math.sin(p1) + math.sin(p2)) / 2
    c = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    rho0 = math.sqrt(c - 2 * n * math.sin(lat0)) / n
    rho = np.sqrt(c - 2 * n * np.sin(lat)) / n
    theta = n * (lon - lon0)
    return rho * np.sin(theta), rho0 - rho * np.cos(theta)


def project(st, ring):
    lon, lat = ring[:, 0].copy(), ring[:, 1]
    if st == "02":
        lon[lon > 0] -= 360
    x, y = albers(lon, lat, *PROJ.get(st, PROJ[None]))
    return np.column_stack([x, y])


def shapes(data_dir, zip_name, key_field):
    with zipfile.ZipFile(Path(data_dir) / zip_name) as z:
        stem = zip_name.replace(".zip", "")
        r = shapefile.Reader(shp=io.BytesIO(z.read(stem + ".shp")),
                             dbf=io.BytesIO(z.read(stem + ".dbf")))
        for sr in r.iterShapeRecords():
            rec = sr.record.as_dict()
            pts, parts = sr.shape.points, list(sr.shape.parts) + [len(sr.shape.points)]
            rings = [np.array(pts[a:b]) for a, b in zip(parts[:-1], parts[1:])]
            yield rec[key_field], rec["STATEFP"], rings


def load_geometry(data_dir, state_fips):
    """Projected county and state outlines for the given states (DC counties left out)."""
    counties = [(g, st, [project(st, r) for r in rings])
                for g, st, rings in shapes(data_dir, "cb_2020_us_county_20m.zip", "GEOID")
                if st in state_fips and st != "11"]
    states = [(st, [project(st, r) for r in rings])
              for _, st, rings in shapes(data_dir, "cb_2020_us_state_20m.zip", "GEOID")
              if st in state_fips]
    return counties, states


def make_draw(counties, states, out_dir, source=SOURCE_V1):
    """Return draw(values, colors_for, title, subtitle, fname, legend=None)."""
    out_dir = Path(out_dir)

    def draw(values, colors_for, title, subtitle, fname, legend=None):
        fig = plt.figure(figsize=(11, 6.1), dpi=150)
        fig.patch.set_facecolor("white")
        main = fig.add_axes([0.0, 0.04, 0.86, 0.83])
        axes = {None: main}
        for st, box in INSET.items():
            axes[st] = fig.add_axes(box)
        for ax in axes.values():
            ax.set_axis_off()
            ax.set_aspect("equal")
        for key, ax in axes.items():
            polys, fills = [], []
            for g, st, rings in counties:
                if (st if st in INSET else None) != key:
                    continue
                c = colors_for(values.get(g))
                for r in rings:
                    polys.append(r)
                    fills.append(c)
            ax.add_collection(PolyCollection(polys, facecolors=fills, edgecolors=EDGE, linewidths=0.15))
            st_polys = [r for st, rings in states if (st if st in INSET else None) == key for r in rings]
            ax.add_collection(PolyCollection(st_polys, facecolors="none", edgecolors=INK, linewidths=0.5))
            ax.autoscale_view()
        main.set_xlim(-0.42, 0.40)
        main.set_ylim(0.03, 0.55)
        fig.text(0.03, 0.95, title, fontsize=17, weight="bold", color=INK)
        fig.text(0.03, 0.91, subtitle, fontsize=10.5, color=MUTED)
        fig.text(0.03, 0.015, source, fontsize=8, color=MUTED)
        if legend:
            legend(fig)
        fig.savefig(out_dir / fname, facecolor="white")
        plt.close(fig)

    return draw


# --- Continuous two-dimensional color map ----------------------------------------------------
# Two independent perceptual channels in OKLCH:
#   autonomy -> lightness (light = low, dark = high)
#   control  -> hue and chroma (orange = low, neutral gray at the median, blue = high)
# This matches the quadrant colors at the corners and shows every in-between value.
def oklch_to_srgb(L, C, h_deg):
    def convert(c):
        a, b = c * math.cos(math.radians(h_deg)), c * math.sin(math.radians(h_deg))
        l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
        m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
        s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
        return np.array([4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_,
                         -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_,
                         -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_])
    rgb = convert(C)
    if rgb.min() < 0 or rgb.max() > 1:  # out of gamut: lower chroma until it fits
        lo, hi = 0.0, C
        for _ in range(25):
            mid = (lo + hi) / 2
            r = convert(mid)
            lo, hi = (mid, hi) if 0 <= r.min() and r.max() <= 1 else (lo, mid)
        rgb = convert(lo)
    rgb = np.clip(rgb, 0, 1)
    return tuple(np.where(rgb <= 0.0031308, 12.92 * rgb, 1.055 * rgb ** (1 / 2.4) - 0.055))


HUE_LOW_CONTROL, HUE_HIGH_CONTROL, C_MAX = 50.0, 255.0, 0.16


def bivariate(autonomy, control):
    """Color for a county with autonomy and control percentiles in [0, 1]."""
    L = 0.89 - 0.46 * autonomy
    t = 2 * control - 1  # -1 .. 1
    hue = HUE_HIGH_CONTROL if t >= 0 else HUE_LOW_CONTROL
    return oklch_to_srgb(L, C_MAX * abs(t) ** 0.8, hue)


def biv_legend(fig):
    ax = fig.add_axes([0.835, 0.12, 0.14, 0.25])
    n = 64
    grid = np.array([[bivariate(a, c) for c in np.linspace(0, 1, n)]
                     for a in np.linspace(0, 1, n)])
    ax.imshow(grid, origin="lower", extent=(0, 1, 0, 1))
    ax.axhline(0.5, color="white", lw=0.8, alpha=0.8)
    ax.axvline(0.5, color="white", lw=0.8, alpha=0.8)
    ax.set_xticks([0, 0.5, 1], ["0", "50", "100"], fontsize=8, color=MUTED)
    ax.set_yticks([0, 0.5, 1], ["0", "50", "100"], fontsize=8, color=MUTED)
    ax.set_xlabel("Control percentile →", fontsize=9, color=INK)
    ax.set_ylabel("Autonomy percentile →", fontsize=9, color=INK)
    ax.tick_params(length=2, color="#c2c2c2")
    for s in ax.spines.values():
        s.set_visible(False)


def style(ax):
    """Recessive axes for scatter and line charts."""
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#c2c2c2")
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.grid(color="#e7e7e7", lw=0.6)
    ax.set_axisbelow(True)
