"""Partisan lean vs. the version 2 autonomy and control indices.

Cook's Partisan Voting Index (PVI) is published for states and congressional districts only. This
script computes a PVI-style lean for each county the same basic way: the county's Republican share
of the two-party presidential vote minus the national share, averaged over 2020 and 2024.
Positive = more Republican than the nation (R+), negative = more Democratic (D+). Cook's own
method may weight the two elections differently.

Reads county_autonomy_control_v2.csv (from build_v2.py) and county presidential results compiled by
Tony McGovern (github.com/tonmcg/US_County_Level_Election_Results_08-24).

Usage: python build_partisan.py DATA_DIR OUT_DIR
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

from maplib import INK, MUTED, style

DATA = Path(sys.argv[1])
OUT = Path(sys.argv[2])
df = pd.read_csv(OUT / "county_autonomy_control_v2.csv", dtype={"fips": str})
df["st"] = df.fips.str[:2]

# --- PVI-style lean ---------------------------------------------------------------------------
lean_by_year, state_share, national = {}, {}, {}
for year in (2020, 2024):
    e = pd.read_csv(DATA / f"pres_{year}.csv", dtype={"county_fips": str})
    e["st"] = e.county_fips.str[:2]
    national[year] = e.votes_gop.sum() / (e.votes_gop.sum() + e.votes_dem.sum())
    st = e.groupby("st")[["votes_gop", "votes_dem"]].sum()
    state_share[year] = st.votes_gop / (st.votes_gop + st.votes_dem)
    share = e.set_index("county_fips")
    lean_by_year[year] = 100 * (share.votes_gop / (share.votes_gop + share.votes_dem) - national[year])

df["lean_2020"] = df.fips.map(lean_by_year[2020])
df["lean_2024"] = df.fips.map(lean_by_year[2024])
df["lean_note"] = ""

# Gaps, filled and flagged:
#  - Alaska reports by state house district, not borough: every borough gets the statewide lean.
#  - Connecticut's 2024 results use the new planning regions: each county gets its 2020 lean plus
#    the statewide 2020-to-2024 shift.
#  - Kalawao, Hawaii votes with Maui County.
for year in (2020, 2024):
    ak = 100 * (state_share[year]["02"] - national[year])
    df.loc[df.st == "02", f"lean_{year}"] = ak
df.loc[df.st == "02", "lean_note"] = "Alaska statewide value"
ct_shift = 100 * ((state_share[2024]["09"] - national[2024]) - (state_share[2020]["09"] - national[2020]))
ct = df.st.eq("09") & df.lean_2024.isna()
df.loc[ct, "lean_2024"] = df.loc[ct, "lean_2020"] + ct_shift
df.loc[ct, "lean_note"] = "2024 estimated from 2020 plus statewide shift"
for year in (2020, 2024):
    df.loc[df.fips == "15005", f"lean_{year}"] = lean_by_year[year].get("15009")
df.loc[df.fips == "15005", "lean_note"] = "votes with Maui"
df["lean"] = df[["lean_2020", "lean_2024"]].mean(axis=1)

# --- Correlations -----------------------------------------------------------------------------
INDICES = ["autonomy_v2", "control_v2", "fiscal_autonomy", "legal_autonomy", "legibility", "presence"]


def wcorr(x, y, w):
    mx, my = np.average(x, weights=w), np.average(y, weights=w)
    cov = np.average((x - mx) * (y - my), weights=w)
    return cov / np.sqrt(np.average((x - mx) ** 2, weights=w) * np.average((y - my) ** 2, weights=w))


demean = lambda col: df[col] - df.groupby("st")[col].transform("mean")
table = pd.DataFrame({
    "r (counties)": [df[c].corr(df.lean) for c in INDICES],
    "r (people)": [wcorr(df[c], df.lean, df.POPULATION) for c in INDICES],
    "r (within states)": [demean(c).corr(demean("lean")) for c in INDICES],
}, index=INDICES)


def r2(cols, fixed_effects=False):
    X = df[cols].values
    if fixed_effects:
        X = np.column_stack([X, pd.get_dummies(df.st, drop_first=True).values.astype(float)])
    X = np.column_stack([np.ones(len(df)), X])
    beta, *_ = np.linalg.lstsq(X, df.lean.values, rcond=None)
    resid = df.lean.values - X @ beta
    return 1 - resid.var() / df.lean.var(), beta[1:1 + len(cols)]


r2_axes, beta_axes = r2(["autonomy_v2", "control_v2"])
r2_subs, beta_subs = r2(["fiscal_autonomy", "legal_autonomy", "legibility", "presence"])
r2_state, _ = r2([], fixed_effects=True)
r2_state_subs, _ = r2(["fiscal_autonomy", "legal_autonomy", "legibility", "presence"], fixed_effects=True)

quad = df.groupby("quadrant_v2").apply(
    lambda g: pd.Series({"counties": len(g), "lean (people-weighted)": np.average(g.lean, weights=g.POPULATION),
                         "lean (median county)": g.lean.median()}), include_groups=False)

df[["fips", "COUNAME", "STNAME", "POPULATION", "lean_2020", "lean_2024", "lean", "lean_note"]].round(2) \
    .to_csv(OUT / "county_partisan_lean.csv", index=False)

# --- Figure: lean over the two-dimensional plot ------------------------------------------------
# Diverging blue (Democratic) - gray - red (Republican), the usual US convention.
cmap = LinearSegmentedColormap.from_list("lean", ["#1757ac", "#6aabf1", "#efefef", "#f08a7e", "#b3262a"])
norm = TwoSlopeNorm(vmin=-40, vcenter=0, vmax=40)

fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.4), dpi=150, gridspec_kw={"wspace": 0.28})
ax = axes[0]
order = df.sort_values("POPULATION")
size = 3 + 120 * np.sqrt(order.POPULATION / df.POPULATION.max())
ax.scatter(order.control_v2_pct, order.autonomy_v2_pct, c=order.lean.clip(-40, 40), cmap=cmap, norm=norm,
           s=size, edgecolors="white", linewidths=0.3)
ax.axhline(0.5, color="#c2c2c2", lw=1)
ax.axvline(0.5, color="#c2c2c2", lw=1)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xlabel("Control percentile →", color=INK, fontsize=9.5)
ax.set_ylabel("Autonomy percentile →", color=INK, fontsize=9.5)
ax.set_title("Every county, colored by partisan lean", loc="left", color=INK, weight="bold", fontsize=11)
style(ax)

# Right: people-weighted mean lean in a 5 x 5 grid over the same plot, with values written in
ax = axes[1]
bins = np.linspace(0, 1, 6)
df["cbin"] = np.clip(np.digitize(df.control_v2_pct, bins) - 1, 0, 4)
df["abin"] = np.clip(np.digitize(df.autonomy_v2_pct, bins) - 1, 0, 4)
grid = np.full((5, 5), np.nan)
for (a, c), g in df.groupby(["abin", "cbin"]):
    grid[a, c] = np.average(g.lean, weights=g.POPULATION)
ax.imshow(grid, origin="lower", extent=(0, 1, 0, 1), cmap=cmap, norm=norm)
for a in range(5):
    for c in range(5):
        v = grid[a, c]
        if not np.isnan(v):
            label = f"R+{v:.0f}" if v >= 0.5 else (f"D+{-v:.0f}" if v <= -0.5 else "EVEN")
            ax.text((c + 0.5) / 5, (a + 0.5) / 5, label, ha="center", va="center", fontsize=8.5,
                    color="white" if abs(v) > 22 else INK)
ax.set_xlabel("Control percentile →", color=INK, fontsize=9.5)
ax.set_ylabel("Autonomy percentile →", color=INK, fontsize=9.5)
ax.set_title("Average lean in each fifth (weighted by people)", loc="left", color=INK, weight="bold", fontsize=11)
ax.tick_params(colors=MUTED, labelsize=9)
for sp in ax.spines.values():
    sp.set_visible(False)

cax = fig.add_axes([0.30, 0.085, 0.4, 0.025])
cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax, orientation="horizontal")
cb.set_ticks([-40, -20, 0, 20, 40], labels=["D+40", "D+20", "EVEN", "R+20", "R+40"])
cb.ax.tick_params(labelsize=8.5, colors=MUTED)
cb.outline.set_visible(False)
fig.text(0.01, 0.005, "Lean: county two-party Republican share minus national, averaged over 2020 and 2024. "
         "Dot area ~ population.", fontsize=7.5, color=MUTED)
fig.subplots_adjust(bottom=0.25, top=0.92, left=0.06, right=0.98)
fig.savefig(OUT / "partisan_overlay.png", facecolor="white")
plt.close(fig)

# --- Summary for the write-up -----------------------------------------------------------------
print(f"national GOP two-party share: 2020 {national[2020]:.4f}, 2024 {national[2024]:.4f}")
print("missing lean:", int(df.lean.isna().sum()), " notes:", df.lean_note.value_counts().to_dict())
print(table.round(2).to_string())
print(f"R2 lean ~ autonomy + control: {r2_axes:.3f}  betas {np.round(beta_axes, 2)}")
print(f"R2 lean ~ four sub-indices: {r2_subs:.3f}  betas {np.round(beta_subs, 2)}")
print(f"R2 lean ~ state only: {r2_state:.3f}   state + four sub-indices: {r2_state_subs:.3f}")
print(quad.round(1).to_string())
print("grid (rows = autonomy fifths, bottom first; cols = control fifths):")
print(np.round(grid, 1))
