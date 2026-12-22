"""Build a county-level autonomy vs. control map of the United States.

Autonomy (what local government is allowed and able to do on its own):
  1. Fiscal self-reliance: own-source general revenue / (own-source + federal + state aid)
     for all local governments located in the county. 2022 Census of Governments.
  2. State decentralization: local governments' share of all state + local own-source
     general revenue in the state. Same source. A fiscal stand-in for the RAI.

Control (how far the state capital's reach extends):
  1. Distance: great-circle km from the county's 2020 population center to the state capital.
  2. Legibility: final 2020 Census self-response rate.

Each input becomes a 0-1 percentile rank across counties; each axis is the mean of its two
ranks. Quadrants split each axis at its median. A second version keeps the raw values as
z-scores, and k-means clustering on the four standardized inputs looks for natural groups.

Usage: python build_map.py DATA_DIR OUT_DIR
DATA_DIR holds the downloaded Census files (see the README section of the blog post).
"""
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

from maplib import INK, MUTED, load_geometry, make_draw, bivariate, biv_legend, style

DATA = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

# --- State capitals (lat, lon) keyed by state FIPS -----------------------------------------
CAPITALS = {
    "01": ("Montgomery", 32.377, -86.300), "02": ("Juneau", 58.301, -134.420),
    "04": ("Phoenix", 33.448, -112.097), "05": ("Little Rock", 34.747, -92.289),
    "06": ("Sacramento", 38.577, -121.494), "08": ("Denver", 39.739, -104.985),
    "09": ("Hartford", 41.764, -72.682), "10": ("Dover", 39.157, -75.520),
    "11": ("Washington", 38.895, -77.036), "12": ("Tallahassee", 30.438, -84.281),
    "13": ("Atlanta", 33.749, -84.388), "15": ("Honolulu", 21.307, -157.857),
    "16": ("Boise", 43.618, -116.200), "17": ("Springfield", 39.798, -89.654),
    "18": ("Indianapolis", 39.768, -86.163), "19": ("Des Moines", 41.591, -93.604),
    "20": ("Topeka", 39.048, -95.678), "21": ("Frankfort", 38.187, -84.875),
    "22": ("Baton Rouge", 30.457, -91.187), "23": ("Augusta", 44.307, -69.782),
    "24": ("Annapolis", 38.979, -76.491), "25": ("Boston", 42.358, -71.064),
    "26": ("Lansing", 42.734, -84.555), "27": ("St. Paul", 44.955, -93.102),
    "28": ("Jackson", 32.298, -90.184), "29": ("Jefferson City", 38.579, -92.173),
    "30": ("Helena", 46.586, -112.018), "31": ("Lincoln", 40.808, -96.700),
    "32": ("Carson City", 39.164, -119.766), "33": ("Concord", 43.207, -71.538),
    "34": ("Trenton", 40.220, -74.770), "35": ("Santa Fe", 35.682, -105.940),
    "36": ("Albany", 42.653, -73.757), "37": ("Raleigh", 35.780, -78.639),
    "38": ("Bismarck", 46.821, -100.783), "39": ("Columbus", 39.961, -82.999),
    "40": ("Oklahoma City", 35.492, -97.503), "41": ("Salem", 44.938, -123.030),
    "42": ("Harrisburg", 40.264, -76.884), "44": ("Providence", 41.831, -71.415),
    "45": ("Columbia", 34.000, -81.033), "46": ("Pierre", 44.367, -100.346),
    "47": ("Nashville", 36.166, -86.784), "48": ("Austin", 30.275, -97.740),
    "49": ("Salt Lake City", 40.777, -111.888), "50": ("Montpelier", 44.262, -72.581),
    "51": ("Richmond", 37.539, -77.434), "53": ("Olympia", 47.035, -122.905),
    "54": ("Charleston", 38.336, -81.612), "55": ("Madison", 43.075, -89.384),
    "56": ("Cheyenne", 41.140, -104.820),
}


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


# --- Finance: classify item codes ------------------------------------------------------------
def own_source(code):
    """Own-source general revenue: taxes, current charges (not utilities/liquor), misc."""
    if code[0] == "T" or code[0] == "U":
        return True
    return code[0] == "A" and code not in {"A90", "A91", "A92", "A93", "A94"}


def from_above(code):
    """Aid from the federal (B) or state (C) government. Local-to-local aid (D) is left out."""
    return code[0] in "BC"


cog_dir = DATA / "cog" / "2022_Individual_Unit_files"
own = defaultdict(float)
aid = defaultdict(float)
with open(cog_dir / "2022FinEstDAT_07152026modp.txt") as f:
    for line in f:
        gid, code, amt = line[0:12], line[12:15], line[15:27]
        if gid[2] == "0":  # state government itself
            continue
        fips = gid[0:2] + gid[3:6]
        val = float(amt)
        if own_source(code):
            own[fips] += val
        elif from_above(code):
            aid[fips] += val

fiscal = pd.DataFrame({"fips": list(own.keys())})
fiscal["own"] = fiscal.fips.map(own)
fiscal["aid"] = fiscal.fips.map(aid).fillna(0)
fiscal["fiscal_self"] = fiscal.own / (fiscal.own + fiscal.aid)

# State decentralization: level 3 (local) vs level 1 (state + local) own-source revenue
st_own = defaultdict(lambda: defaultdict(float))
with open(cog_dir / "22statetypepu.txt") as f:
    for line in f:
        st, level, code, amt = line[0:2], line[2], line[4:7], line[8:20]
        if level in "13" and own_source(code):
            st_own[st][level] += float(amt)
state_dec = {st: v["3"] / v["1"] for st, v in st_own.items() if v.get("1")}

# --- Population centers and distance to capital ----------------------------------------------
pop = pd.read_csv(DATA / "CenPop2020_Mean_CO.txt", dtype={"STATEFP": str, "COUNTYFP": str},
                  encoding="utf-8-sig")
pop["fips"] = pop.STATEFP + pop.COUNTYFP
pop = pop[pop.STATEFP.isin(CAPITALS)]
pop["capital"] = pop.STATEFP.map(lambda s: CAPITALS[s][0])
pop["dist_km"] = [haversine_km(la, lo, CAPITALS[s][1], CAPITALS[s][2])
                  for la, lo, s in zip(pop.LATITUDE, pop.LONGITUDE, pop.STATEFP)]

# --- 2020 Census self-response ---------------------------------------------------------------
resp = pd.read_csv(DATA / "decennialrr2020.csv", dtype=str)
resp = resp[resp.GEO_ID.str.startswith("0500000US")]
resp = pd.DataFrame({"fips": resp.GEO_ID.str[-5:], "response": resp.CRRALL.astype(float)})

# --- Combine ---------------------------------------------------------------------------------
df = pop[["fips", "STATEFP", "COUNAME", "STNAME", "POPULATION", "capital", "dist_km"]]
df = df.merge(fiscal[["fips", "fiscal_self"]], on="fips", how="left")
df = df.merge(resp, on="fips", how="left")
df["state_dec"] = df.STATEFP.map(state_dec)

# Gaps, filled and flagged:
#  - New York City files as one government located in New York County (36061); the other
#    four boroughs get its value.
#  - Connecticut has no county governments and the 2022 finance file codes towns by the new
#    planning regions, which don't match 2020 counties; all eight counties get the statewide value.
#  - A few Alaska census areas were counted in person, so they have no self-response rate;
#    they get the Alaska median.
df["fiscal_imputed"] = df.fiscal_self.isna()
nyc = df.loc[df.fips == "36061", "fiscal_self"].iloc[0]
df.loc[df.fips.isin(["36005", "36047", "36081", "36085"]), "fiscal_self"] = nyc
fiscal["st"] = fiscal.fips.str[:2]
st_sum = fiscal.groupby("st")[["own", "aid"]].sum()
st_fiscal = st_sum.own / (st_sum.own + st_sum.aid)
df["fiscal_self"] = df.fiscal_self.fillna(df.STATEFP.map(st_fiscal))
df["response_imputed"] = df.response.isna()
df["response"] = df.response.fillna(df.groupby("STATEFP").response.transform("median"))
df = df[df.STATEFP != "11"]  # DC is its own capital; leave it out

rank = lambda s: s.rank(pct=True)
df["autonomy"] = rank((rank(df.fiscal_self) + rank(df.state_dec)) / 2)
df["control"] = rank((rank(-np.log1p(df.dist_km)) + rank(df.response)) / 2)

hiA, hiC = df.autonomy >= 0.5, df.control >= 0.5
df["quadrant"] = np.select(
    [hiA & hiC, hiA & ~hiC, ~hiA & hiC],
    ["Self-governing, well reached", "Self-governing, far from the capital",
     "Run from the capital"],
    "Dependent and hard to reach")

QUAD_COLORS = {  # hue = control (blue reached, orange not), shade = autonomy (dark = high)
    "Self-governing, well reached": "#1b64be",
    "Run from the capital": "#84b9f3",
    "Self-governing, far from the capital": "#c4531a",
    "Dependent and hard to reach": "#f59a62",
}

# --- Raw-value indices and clustering --------------------------------------------------------
# Percentile ranks flatten everything into a uniform square. For the scatter and the cluster
# study, use z-scores of the raw inputs instead, so real spread and outliers survive.
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score

feat = pd.DataFrame({
    "fiscal_self": df.fiscal_self,
    "state_dec": df.state_dec,
    "nearness": -np.log10(df.dist_km.clip(lower=1)),  # log km, flipped so near = high
    "response": df.response,
})
Z = (feat - feat.mean()) / feat.std()
df["autonomy_z"] = Z[["fiscal_self", "state_dec"]].mean(axis=1)
df["control_z"] = Z[["nearness", "response"]].mean(axis=1)

# Pick k: silhouette (how well separated) and stability across random starts (adjusted Rand).
k_scores = []
for k in range(2, 9):
    runs = [KMeans(k, n_init=20, random_state=s).fit_predict(Z.values) for s in range(5)]
    k_scores.append((k, silhouette_score(Z.values, runs[0]),
                     np.mean([adjusted_rand_score(runs[0], r) for r in runs[1:]])))
k_scores = pd.DataFrame(k_scores, columns=["k", "silhouette", "stability"])
K = int(k_scores.loc[k_scores.silhouette.idxmax(), "k"])
km = KMeans(K, n_init=50, random_state=0).fit(Z.values)
centers = pd.DataFrame(km.cluster_centers_, columns=Z.columns)

# Name clusters from their centers (written for K = 3, which the data picks).
reach = centers.nearness + centers.response
money = centers.fiscal_self + centers.state_dec
names = {}
names[int(reach.idxmax())] = "Close and counted"
names[int(money.drop(list(names)).idxmin())] = "State-funded"
for i in range(K):
    names.setdefault(i, "Self-funding and far" if len(names) == 2 else f"Cluster {i + 1}")
df["cluster"] = [names[i] for i in km.labels_]
CLUSTER_COLORS = {"Close and counted": "#257de0", "Self-funding and far": "#f47230",
                  "State-funded": "#00b894"}  # first three validated categorical slots

cols = ["fips", "COUNAME", "STNAME", "POPULATION", "capital", "dist_km", "response",
        "fiscal_self", "fiscal_imputed", "response_imputed", "state_dec", "autonomy", "control",
        "quadrant", "autonomy_z", "control_z", "cluster"]
df[cols].round(4).sort_values("fips").to_csv(OUT / "county_autonomy_control.csv", index=False)


# --- Map drawing (shared code in maplib.py) -------------------------------------------------
counties, states = load_geometry(DATA, CAPITALS)
draw = make_draw(counties, states, OUT)


def seq_colors(hexes):
    cmap = LinearSegmentedColormap.from_list("seq", hexes)
    return lambda v: "#d9d9d9" if v is None or pd.isna(v) else cmap(v)


def seq_legend(hexes, lo, hi):
    def add(fig):
        ax = fig.add_axes([0.66, 0.78, 0.25, 0.022])
        ax.imshow(np.linspace(0, 1, 256)[None, :], aspect="auto",
                  cmap=LinearSegmentedColormap.from_list("l", hexes))
        ax.set_yticks([])
        ax.set_xticks([0, 255], [lo, hi], fontsize=9, color=MUTED)
        for s in ax.spines.values():
            s.set_visible(False)
    return add


BLUE = ["#cce3fd", "#6aabf1", "#2370cd", "#0e3d7e"]
ORANGE = ["#fde3d2", "#f59a62", "#c4531a", "#7a2e08"]
vals = lambda col: dict(zip(df.fips, df[col]))

draw(vals("autonomy"), seq_colors(BLUE), "Local autonomy",
     "Percentile of fiscal self-reliance and state decentralization, by county",
     "autonomy_map.png", seq_legend(BLUE, "Least autonomous", "Most autonomous"))
draw(vals("control"), seq_colors(ORANGE), "State control",
     "Percentile of closeness to the state capital and 2020 Census self-response, by county",
     "control_map.png", seq_legend(ORANGE, "Least reached", "Most reached"))


def quad_legend(fig):
    ax = fig.add_axes([0.855, 0.14, 0.12, 0.20])
    grid = [["Self-governing, far from the capital", "Self-governing, well reached"],
            ["Dependent and hard to reach", "Run from the capital"]]
    for i, row in enumerate(grid):
        for j, q in enumerate(row):
            ax.add_patch(plt.Rectangle((j, 1 - i), 0.96, 0.96, color=QUAD_COLORS[q]))
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([0.48, 1.48], ["Low", "High"], fontsize=8.5, color=MUTED)
    ax.set_yticks([0.48, 1.48], ["Low", "High"], fontsize=8.5, color=MUTED)
    ax.set_xlabel("Control →", fontsize=9.5, color=INK)
    ax.set_ylabel("Autonomy →", fontsize=9.5, color=INK)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)


draw(vals("quadrant"), lambda q: QUAD_COLORS.get(q, "#d9d9d9"), "Autonomy vs. control",
     "Each county placed in a quadrant by splitting both indices at the national median",
     "quadrant_map.png", quad_legend)


# --- Continuous two-dimensional color map (colors defined in maplib.bivariate) ---------------
biv = {f: bivariate(a, c) for f, a, c in zip(df.fips, df.autonomy, df.control)}


draw(biv, lambda c: c if c is not None else "#d9d9d9", "Autonomy and control, continuous",
     "Lightness shows autonomy; hue shows control (orange = far from the state's reach, "
     "gray = median, blue = well reached)", "bivariate_map.png", biv_legend)

# --- Scatter of the raw-value indices, colored by cluster ------------------------------------
r = np.corrcoef(df.control_z, df.autonomy_z)[0, 1]
fig, ax = plt.subplots(figsize=(8.5, 7.2), dpi=150)
size = 6 + 140 * np.sqrt(df.POPULATION / df.POPULATION.max())
for name, c in CLUSTER_COLORS.items():
    m = df.cluster == name
    ax.scatter(df.control_z[m], df.autonomy_z[m], s=size[m], color=c, alpha=0.75,
               edgecolors="white", linewidths=0.5,
               label=f"{name} ({m.sum():,} counties, {df.POPULATION[m].sum() / df.POPULATION.sum():.0%} of people)")
ax.axhline(0, color="#c2c2c2", lw=1)
ax.axvline(0, color="#c2c2c2", lw=1)
LABELS = {"02016": (8, -4), "12119": (6, 6), "50011": (6, -10), "27123": (-60, 8),
          "06037": (8, -10), "17031": (8, 4), "48301": (6, 4), "35031": (6, -8)}
for f, (dx, dy) in LABELS.items():
    row = df[df.fips == f]
    if len(row):
        row = row.iloc[0]
        ax.annotate(f"{row.COUNAME}, {row.STNAME}", (row.control_z, row.autonomy_z),
                    xytext=(dx, dy), textcoords="offset points", fontsize=8, color=INK)
ax.set_xlabel("Control (standard deviations from the average county)", color=INK)
ax.set_ylabel("Autonomy (standard deviations from the average county)", color=INK)
style(ax)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=1, frameon=False, fontsize=9,
          markerscale=0.8)
ax.set_title(f"Every US county by raw scores, k-means clusters (r = {r:.2f})", loc="left",
             color=INK, weight="bold", fontsize=12)
fig.text(0.01, 0.005, "Dot area is proportional to population. Axes average two standardized inputs each.",
         fontsize=8, color=MUTED)
fig.tight_layout()
fig.savefig(OUT / "cluster_scatter.png", facecolor="white")
plt.close(fig)

# --- How many clusters? ----------------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), dpi=150)
for ax, col, title in [(axes[0], "silhouette", "Silhouette score (higher = better separated)"),
                       (axes[1], "stability", "Stability across 5 random starts (adjusted Rand)")]:
    ax.plot(k_scores.k, k_scores[col], color="#257de0", lw=2, marker="o", ms=6)
    best = k_scores[k_scores.k == K]
    ax.scatter(best.k, best[col], s=80, color="#257de0", edgecolors=INK, zorder=3)
    ax.set_title(title, fontsize=10, color=INK, loc="left")
    ax.set_xlabel("Number of clusters, k", color=INK, fontsize=9)
    ax.set_xticks(k_scores.k)
    style(ax)
axes[0].set_ylim(0, 0.4)
axes[1].set_ylim(0, 1.05)
fig.tight_layout()
fig.savefig(OUT / "cluster_k_choice.png", facecolor="white")
plt.close(fig)


# --- Cluster map -----------------------------------------------------------------------------
def cluster_legend(fig):
    ax = fig.add_axes([0.80, 0.14, 0.19, 0.16])
    ax.set_axis_off()
    for i, (name, c) in enumerate(CLUSTER_COLORS.items()):
        y = 0.8 - i * 0.33
        ax.add_patch(plt.Rectangle((0, y), 0.12, 0.2, color=c))
        n = (df.cluster == name).sum()
        ax.text(0.17, y + 0.1, f"{name}\n{n:,} counties", va="center", fontsize=8.5, color=INK)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)


draw(vals("cluster"), lambda c: CLUSTER_COLORS.get(c, "#d9d9d9"), "Three kinds of county",
     f"k-means clusters (k = {K}) on four standardized inputs: own revenue, state decentralization, "
     "nearness to the capital, Census self-response", "cluster_map.png", cluster_legend)

# --- Summary printed for the write-up --------------------------------------------------------
print("counties:", len(df), " fiscal imputed:", int(df.fiscal_imputed.sum()),
      " response imputed:", int(df.response_imputed.sum()))
print("corr(autonomy_z, control_z) =", round(r, 3),
      " corr(percentile axes) =", round(np.corrcoef(df.control, df.autonomy)[0, 1], 3))
print(k_scores.round(3).to_string(index=False))
print("cluster centers (z):")
print(centers.rename(index=names).round(2))
print(df.groupby("cluster").agg(counties=("fips", "size"), people=("POPULATION", "sum"),
      own_rev=("fiscal_self", "median"), state_dec=("state_dec", "median"),
      km=("dist_km", "median"), resp=("response", "median")).round(3))
print(df.quadrant.value_counts())
print(df.groupby("quadrant").POPULATION.sum().div(df.POPULATION.sum()).round(3))
