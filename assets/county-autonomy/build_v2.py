"""Version 2 of the county autonomy and control indices.

Builds on build_map.py (run it first: this script reads its CSV) and adds indicators drawn from
the measurement literature:

Autonomy, after the Local Autonomy Index 2.0 (Ladner, Keuffer et al. 2023) and the RAI self-rule
dimensions (Hooghe, Marks, Schakel et al. 2016):
  county  fiscal_self    own-source share of local general revenue          (financial self-reliance)
  county  tax_mix        non-property share of local taxes                   (tax-setting power)
  county  borrowing      local long-term debt / local general revenue        (borrowing autonomy)
  state   state_dec      local share of state + local own-source revenue     (fiscal decentralization)
  state   spend_dec      local share of state + local direct expenditure     (policy scope)
  state   no_dillon      1 if Dillon's rule does not bind counties           (legal autonomy)
  state   acir_county    ACIR 1980 county discretionary authority rank       (legal autonomy)
  state   no_preempt     minus the number of policy areas the state preempts (non-interference)
  state   no_tel         minus the number of tax and expenditure limits      (fiscal non-interference)

Control, after Hanson & Sigman (2021) on extractive, coercive and administrative capacity,
Brambor et al. (2020) on information capacity, and Acemoglu et al. (2015) on local state presence:
  county  nearness       minus log km to the state capital                   (reach)
  county  response_2020  2020 Census self-response rate                      (information)
  county  response_acs   ACS 2016-20 self-response, from tracts              (information)
  county  state_admin    log state public-administration jobs per 1,000      (administrative presence)
  county  state_police   log state police jobs per 1,000                     (coercive presence)
  county  irs_returns    federal tax returns per resident                    (extractive reach; tested, dropped)

Each axis averages two sub-indices (fiscal + legal autonomy; legibility + physical presence),
each the mean of its standardized indicators. Two-factor models are reported as a diagnostic.
Tax mix, borrowing and IRS returns per resident were tested and left out (see comments below).

Usage: python build_v2.py DATA_DIR OUT_DIR
"""
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.decomposition import FactorAnalysis

from maplib import INK, MUTED, load_geometry, make_draw, bivariate, biv_legend, style

DATA = Path(sys.argv[1])
OUT = Path(sys.argv[2])
v1 = pd.read_csv(OUT / "county_autonomy_control.csv", dtype={"fips": str})
df = v1[["fips", "COUNAME", "STNAME", "POPULATION", "dist_km", "response", "fiscal_self",
         "state_dec", "autonomy", "control", "quadrant"]].copy()
df["st"] = df.fips.str[:2]
pop = df.set_index("fips").POPULATION

# =============================================================================================
# Tier 1: county-level indicators
# =============================================================================================

# --- Census of Governments 2022: tax mix and borrowing ---------------------------------------
def own_source(code):
    if code[0] in "TU":
        return True
    return code[0] == "A" and code not in {"A90", "A91", "A92", "A93", "A94"}


cog = DATA / "cog" / "2022_Individual_Unit_files"
tax_all, tax_prop, debt, revenue = (defaultdict(float) for _ in range(4))
with open(cog / "2022FinEstDAT_07152026modp.txt") as f:
    for line in f:
        gid, code, amt = line[0:12], line[12:15], float(line[15:27])
        if gid[2] == "0":
            continue
        fips = gid[0:2] + gid[3:6]
        if code[0] == "T":
            tax_all[fips] += amt
            if code == "T01":
                tax_prop[fips] += amt
        if code == "49U":
            debt[fips] += amt
        if own_source(code) or code[0] in "BC":
            revenue[fips] += amt

fin = pd.DataFrame({"fips": list(revenue)})
fin["tax_mix"] = [1 - tax_prop[f] / tax_all[f] if tax_all[f] else np.nan for f in fin.fips]
fin["borrowing"] = [debt[f] / revenue[f] if revenue[f] else np.nan for f in fin.fips]
df = df.merge(fin, on="fips", how="left")

# State-level spending decentralization: local share of direct expenditure (E, F, G codes)
spend = defaultdict(lambda: defaultdict(float))
with open(cog / "22statetypepu.txt") as f:
    for line in f:
        st, level, code, amt = line[0:2], line[2], line[4:7], line[8:20]
        if level in "13" and code[0] in "EFG":
            spend[st][level] += float(amt)
df["spend_dec"] = df.st.map({st: v["3"] / v["1"] for st, v in spend.items() if v.get("1")})

# --- BLS QCEW 2023: state government presence ------------------------------------------------
def qcew_state_jobs(path, county_level, state_level):
    """State-government jobs per county. Suppressed county figures are filled by spreading the
    state's undisclosed remainder over the suppressed counties in proportion to population.
    Counties with no row have no state establishment in that industry and get zero."""
    q = pd.read_csv(path, dtype=str)
    q = q[q.own_code == "2"]
    q["jobs"] = q.annual_avg_emplvl.astype(float)
    q["st"] = q.area_fips.str[:2]
    totals = q[q.agglvl_code == state_level].set_index("st").jobs
    cty = q[(q.agglvl_code == county_level) & ~q.area_fips.str.endswith("999")]
    unknown = q[(q.agglvl_code == county_level) & q.area_fips.str.endswith("999")
                & (q.disclosure_code != "N")].set_index("st").jobs
    jobs = pd.Series(0.0, index=df.fips)
    shown = cty[cty.disclosure_code != "N"].set_index("area_fips").jobs
    jobs.loc[jobs.index.intersection(shown.index)] = shown
    hidden = cty[cty.disclosure_code == "N"].area_fips
    hidden = hidden[hidden.isin(df.fips)]
    for st, fips in hidden.groupby(hidden.str[:2]):
        left = totals.get(st, 0) - shown[shown.index.str[:2] == st].sum() - unknown.get(st, 0)
        w = pop.reindex(fips.values)
        jobs.loc[fips.values] = max(left, 0) * w / w.sum()
    return jobs, len(hidden)


admin_jobs, admin_hidden = qcew_state_jobs(DATA / "qcew_92.csv", "74", "54")
police_jobs, police_hidden = qcew_state_jobs(DATA / "qcew_922120.csv", "78", "58")
per_k = lambda s: s.values / pop.reindex(s.index).values * 1000
df["state_admin_per_k"] = per_k(admin_jobs)
df["state_police_per_k"] = per_k(police_jobs)

# --- Census Planning Database 2022: ACS self-response, from tracts ---------------------------
pdb = pd.read_csv(DATA / "pdb2022tr.csv", encoding="latin-1", dtype={"State": str, "County": str},
                  usecols=["State", "County", "Tot_Population_ACS_16_20", "Self_Response_Rate_ACS_16_20",
                           "Self_Response_Rate_ACSMOE_16_20"])
pdb = pdb.dropna(subset=["Self_Response_Rate_ACS_16_20"])
# 234 tracts report exactly 100% with a zero margin of error: a placeholder, not a measurement.
placeholder = (pdb.Self_Response_Rate_ACS_16_20 == 100) & (pdb.Self_Response_Rate_ACSMOE_16_20 == 0)
pdb = pdb[~placeholder]
pdb["fips"] = pdb.State.str.zfill(2) + pdb.County.str.zfill(3)
pdb["w"] = pdb.Tot_Population_ACS_16_20 * pdb.Self_Response_Rate_ACS_16_20
g = pdb.groupby("fips")[["w", "Tot_Population_ACS_16_20"]].sum()
df["response_acs"] = df.fips.map(g.w / g.Tot_Population_ACS_16_20)

# --- IRS county income data, tax year 2021: returns per resident -----------------------------
irs = pd.read_csv(DATA / "irs_21incyallnoagi.csv", encoding="latin-1")
irs["fips"] = irs.STATEFIPS.astype(str).str.zfill(2) + irs.COUNTYFIPS.astype(str).str.zfill(3)
df["irs_returns"] = df.fips.map(irs.set_index("fips").N1) / df.POPULATION
# Connecticut's IRS file uses the new planning regions; give its counties the statewide rate.
ct_rate = irs[(irs.STATEFIPS == 9) & (irs.COUNTYFIPS == 0)].N1.iloc[0] / pop[df.st.eq("09").values].sum()
df.loc[df.st.eq("09") & df.irs_returns.isna(), "irs_returns"] = ct_rate

# =============================================================================================
# Tier 2: state-level legal rules
# =============================================================================================
# Dillon's rule for counties, coded from Richardson, Gough & Puentes (Brookings, 2003), Appendix A:
# 1 = applies to counties, 0.5 = unclear or mixed, 0 = abolished for counties.
# Connecticut and Rhode Island have no county governments; they are coded as the source lists them.
DILLON = {
    "AL": 1, "AK": 0, "AZ": 1, "AR": 1, "CA": 1, "CO": 1, "CT": 1, "DE": 1, "FL": 0.5, "GA": 1,
    "HI": 1, "ID": 1, "IL": 1, "IN": 0, "IA": 0, "KS": 0, "KY": 1, "LA": 0, "ME": 1, "MD": 1,
    "MA": 0, "MI": 1, "MN": 1, "MS": 1, "MO": 1, "MT": 0, "NE": 1, "NV": 1, "NH": 1, "NJ": 0,
    "NM": 0, "NY": 1, "NC": 0.5, "ND": 1, "OH": 0, "OK": 1, "OR": 0, "PA": 1, "RI": 1, "SC": 0,
    "SD": 1, "TN": 1, "TX": 1, "UT": 0, "VT": 1, "VA": 1, "WA": 1, "WV": 1, "WI": 1, "WY": 1,
}
# ACIR (1981), "Measuring Local Discretionary Authority," M-131: states ranked by county
# discretionary authority in 1980, 1 = most. Connecticut and Rhode Island are not ranked.
ACIR_COUNTY_RANK = [
    "Oregon", "Alaska", "North Carolina", "Pennsylvania", "Delaware", "Arkansas", "South Carolina",
    "Louisiana", "Maryland", "Utah", "Kansas", "Minnesota", "Virginia", "Florida", "Wisconsin",
    "Kentucky", "California", "Montana", "Illinois", "Maine", "North Dakota", "Hawaii", "New Mexico",
    "Indiana", "New York", "Wyoming", "Oklahoma", "Michigan", "Washington", "Iowa", "New Jersey",
    "Georgia", "Nevada", "Tennessee", "Mississippi", "New Hampshire", "Alabama", "Arizona",
    "South Dakota", "West Virginia", "Nebraska", "Ohio", "Texas", "Idaho", "Colorado", "Vermont",
    "Missouri", "Massachusetts",
]
ABBR = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
    "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL", "Georgia": "GA",
    "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA", "Kansas": "KS",
    "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD", "Massachusetts": "MA",
    "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO", "Montana": "MT",
    "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM",
    "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK",
    "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
    "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
    "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY",
}
df["no_dillon"] = 1 - df.STNAME.map(ABBR).map(DILLON)
acir = {s: (len(ACIR_COUNTY_RANK) - i) / len(ACIR_COUNTY_RANK) for i, s in enumerate(ACIR_COUNTY_RANK)}
df["acir_county"] = df.STNAME.map(acir).fillna(np.mean(list(acir.values())))

# Temple University CPHLR / National League of Cities, State Preemption Laws, data as of Nov 2022.
pre = pd.read_excel(DATA / "preempt_2022.xlsx", sheet_name="Statistical Data")
pre = pre.sort_values("Effective Date").groupby("Jurisdiction").tail(1).set_index("Jurisdiction")
flags = [c for c in pre.columns if c.startswith("PreemptionThreshold")
         and "No preemption" not in c]
tel_cols = [c for c in flags if "TEL" in c]
policy_cols = [c for c in flags if "TEL" not in c]
num = lambda cols: pre[cols].apply(pd.to_numeric, errors="coerce").fillna(0).clip(0, 1).sum(axis=1)
df["no_preempt"] = -df.STNAME.map(num(policy_cols))
df["no_tel"] = -df.STNAME.map(num(tel_cols))

# =============================================================================================
# Indices
# =============================================================================================
# A one-factor model per axis fits poorly (alpha about 0.5): each axis has two distinct
# dimensions. So, as in the LAI and in Hanson & Sigman, each dimension gets its own sub-index
# (the mean of its standardized indicators), and each axis is the mean of its two sub-indices.
# Two-factor models are kept below as a diagnostic.
df["nearness"] = -np.log10(df.dist_km.clip(lower=1))
df["response_2020"] = df.response
df["state_admin"] = np.log1p(df.state_admin_per_k)
df["state_police"] = np.log1p(df.state_police_per_k)

DIMENSIONS = {
    "fiscal_autonomy": ["fiscal_self", "state_dec", "spend_dec"],
    "legal_autonomy": ["no_dillon", "acir_county", "no_tel", "no_preempt"],
    "legibility": ["response_2020", "response_acs"],
    "presence": ["nearness", "state_admin", "state_police"],
}
AXES = {"autonomy_v2": ["fiscal_autonomy", "legal_autonomy"], "control_v2": ["legibility", "presence"]}
# Tested and left out of the index (kept in the CSV):
#   tax_mix, borrowing: load near zero on every factor; they track which taxes a state allows and
#     how much a place has built, not how much say it has.
#   irs_returns: dominated by age structure and second homes (top counties: Denali AK, McMullen TX,
#     Teton WY), so it fails face validity as a measure of extractive reach.
CANDIDATES = {
    "autonomy": ["fiscal_self", "tax_mix", "borrowing", "state_dec", "spend_dec", "no_dillon",
                 "acir_county", "no_preempt", "no_tel"],
    "control": ["nearness", "response_2020", "response_acs", "state_admin", "state_police", "irs_returns"],
}
LABEL = {
    "fiscal_self": "Own-source revenue share", "tax_mix": "Non-property tax share",
    "borrowing": "Debt relative to revenue", "state_dec": "State leaves revenue to locals",
    "spend_dec": "State leaves spending to locals", "no_dillon": "Dillon's rule abolished",
    "acir_county": "ACIR county authority (1980)", "no_preempt": "Fewer policy preemptions",
    "no_tel": "Fewer tax and spending limits",
    "nearness": "Close to the capital", "response_2020": "2020 Census self-response",
    "response_acs": "ACS self-response", "state_admin": "State admin jobs per capita",
    "state_police": "State police jobs per capita", "irs_returns": "Tax returns per resident",
}

# Fill the few remaining gaps with the state median, then the national median.
filled = {}
for c in CANDIDATES["autonomy"] + CANDIDATES["control"]:
    filled[c] = int(df[c].isna().sum())
    df[c] = df[c].fillna(df.groupby("st")[c].transform("median")).fillna(df[c].median())

zscore = lambda s: (s - s.mean()) / s.std()
for dim, cols in DIMENSIONS.items():
    df[dim] = zscore(df[cols].apply(zscore).mean(axis=1))
for axis, dims in AXES.items():
    df[axis] = zscore(df[dims].mean(axis=1))
    df[axis + "_pct"] = df[axis].rank(pct=True)


def alpha(cols):
    """Standardized Cronbach's alpha."""
    k = len(cols)
    if k < 2:
        return np.nan
    corr = df[cols].corr().values
    rbar = corr[np.triu_indices(k, 1)].mean()
    return k * rbar / (1 + (k - 1) * rbar)


# Diagnostic: two-factor models (varimax) on all candidate indicators for each axis
loadings = {}
for axis, cols in CANDIDATES.items():
    Z = df[cols].apply(zscore)
    fa = FactorAnalysis(n_components=2, rotation="varimax", random_state=0).fit(Z.values)
    loadings[axis] = pd.DataFrame(fa.components_.T, index=cols, columns=["Factor 1", "Factor 2"])
    eig = np.linalg.eigvalsh(Z.corr().values)[::-1]
    loadings[axis + "_eigen"] = eig

hiA, hiC = df.autonomy_v2_pct >= 0.5, df.control_v2_pct >= 0.5
df["quadrant_v2"] = np.select(
    [hiA & hiC, hiA & ~hiC, ~hiA & hiC],
    ["Self-governing, well reached", "Self-governing, far from the capital", "Run from the capital"],
    "Dependent and hard to reach")

cols = (["fips", "COUNAME", "STNAME", "POPULATION"] + CANDIDATES["autonomy"] + CANDIDATES["control"]
        + ["state_admin_per_k", "state_police_per_k"] + list(DIMENSIONS)
        + ["autonomy_v2", "control_v2", "autonomy_v2_pct", "control_v2_pct", "quadrant_v2"])
df[cols].round(4).sort_values("fips").to_csv(OUT / "county_autonomy_control_v2.csv", index=False)

# =============================================================================================
# Figures
# =============================================================================================
BLUE, ORANGE = "#257de0", "#f47230"

# Two-factor loadings for every candidate indicator: which ones group together
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.8), dpi=150,
                         gridspec_kw={"width_ratios": [1, 1], "wspace": 0.95})
names = {"autonomy": ("Autonomy candidates", "Fiscal", "Legal"),
         "control": ("Control candidates", "Legibility", "Presence")}
for ax, axis in zip(axes, ["autonomy", "control"]):
    L = loadings[axis].copy()
    # orient and order factors so factor 1 matches the first named dimension
    first = DIMENSIONS["fiscal_autonomy" if axis == "autonomy" else "legibility"]
    if L.loc[first, "Factor 1"].abs().mean() < L.loc[first, "Factor 2"].abs().mean():
        L = L[["Factor 2", "Factor 1"]]
        L.columns = ["Factor 1", "Factor 2"]
    for col, dims in zip(L.columns, [first, DIMENSIONS["legal_autonomy" if axis == "autonomy" else "presence"]]):
        if L.loc[dims, col].mean() < 0:
            L[col] = -L[col]
    im = ax.imshow(L.values, cmap="RdBu", vmin=-1, vmax=1, aspect="auto")
    ax.set_yticks(range(len(L)), [LABEL[c] for c in L.index], fontsize=8.5, color=INK)
    title, f1, f2 = names[axis]
    ax.set_xticks([0, 1], [f1, f2], fontsize=9, color=INK)
    ax.set_title(title, loc="left", fontsize=11, color=INK, weight="bold")
    for (r, c), v in np.ndenumerate(L.values):
        ax.text(c, r, f"{v:.2f}", ha="center", va="center", fontsize=8,
                color="white" if abs(v) > 0.55 else INK)
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
fig.colorbar(im, ax=axes, shrink=0.7, label="Loading")
fig.savefig(OUT / "v2_loadings.png", facecolor="white", bbox_inches="tight")
plt.close(fig)

# Version 1 vs version 2 ranks
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), dpi=150)
for ax, a, b, color, name in [(axes[0], "autonomy", "autonomy_v2_pct", BLUE, "Autonomy"),
                              (axes[1], "control", "control_v2_pct", ORANGE, "Control")]:
    rho = df[a].corr(df[b], method="spearman")
    ax.scatter(df[a], df[b], s=5, color=color, alpha=0.5, edgecolors="none")
    ax.plot([0, 1], [0, 1], color="#c2c2c2", lw=1)
    ax.set_title(f"{name}: rank correlation {rho:.2f}", loc="left", fontsize=11, color=INK, weight="bold")
    ax.set_xlabel("Version 1 percentile", fontsize=9, color=INK)
    ax.set_ylabel("Version 2 percentile", fontsize=9, color=INK)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    style(ax)
fig.tight_layout()
fig.savefig(OUT / "v2_vs_v1.png", facecolor="white")
plt.close(fig)

# Maps
counties, states = load_geometry(DATA, set(df.st))
draw = make_draw(counties, states, OUT, source=(
    "Data: Census of Governments 2022, 2020 Census, ACS 2016-20, BLS QCEW 2023, "
    "CPHLR/NLC preemption 2022, ACIR 1981, Brookings 2003. jacobmiske.github.io"))
biv = {f: bivariate(a, c) for f, a, c in zip(df.fips, df.autonomy_v2_pct, df.control_v2_pct)}
draw(biv, lambda c: c if c is not None else "#d9d9d9", "Autonomy and control, version 2",
     "Autonomy = fiscal + legal sub-indices; control = legibility + physical presence",
     "v2_bivariate_map.png", biv_legend)


def seq(hexes):
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("seq", hexes)
    return lambda v: "#d9d9d9" if v is None or pd.isna(v) else cmap(v)


def seq_legend(hexes, lo, hi):
    from matplotlib.colors import LinearSegmentedColormap

    def add(fig):
        ax = fig.add_axes([0.66, 0.78, 0.25, 0.022])
        ax.imshow(np.linspace(0, 1, 256)[None, :], aspect="auto",
                  cmap=LinearSegmentedColormap.from_list("l", hexes))
        ax.set_yticks([])
        ax.set_xticks([0, 255], [lo, hi], fontsize=9, color=MUTED)
        for sp in ax.spines.values():
            sp.set_visible(False)
    return add


BLUES = ["#cce3fd", "#6aabf1", "#2370cd", "#0e3d7e"]
ORANGES = ["#fde3d2", "#f59a62", "#c4531a", "#7a2e08"]
pct = lambda col: dict(zip(df.fips, df[col].rank(pct=True)))
draw(pct("legal_autonomy"), seq(BLUES), "Legal autonomy",
     "Dillon's rule, ACIR county authority, tax and spending limits, and state preemption (state-level)",
     "v2_legal_autonomy_map.png", seq_legend(BLUES, "Least legal room", "Most legal room"))
draw(pct("presence"), seq(ORANGES), "Physical state presence",
     "Nearness to the capital, state public-administration jobs and state police jobs per resident",
     "v2_presence_map.png", seq_legend(ORANGES, "Least present", "Most present"))

# =============================================================================================
# Summary for the write-up
# =============================================================================================
print("QCEW suppressed counties filled: admin", admin_hidden, " police", police_hidden,
      " ACS placeholder tracts dropped:", int(placeholder.sum()))
print("values filled with medians:", {k: v for k, v in filled.items() if v})
for dim, cols_ in DIMENSIONS.items():
    print(f"alpha {dim}: {alpha(cols_):.2f}")
print("eigenvalues autonomy", loadings["autonomy_eigen"].round(2), " control", loadings["control_eigen"].round(2))
print(pd.concat({k: loadings[k] for k in ["autonomy", "control"]}).round(2).to_string())
print("sub-index correlations:")
print(df[list(DIMENSIONS)].corr().round(2).to_string())
print("state-level corr fiscal vs legal autonomy:",
      round(df.groupby("st")[["fiscal_autonomy", "legal_autonomy"]].mean().corr().iloc[0, 1], 2))
print("spearman v1 vs v2: autonomy", round(df.autonomy.corr(df.autonomy_v2_pct, method="spearman"), 3),
      " control", round(df.control.corr(df.control_v2_pct, method="spearman"), 3))
print("corr(autonomy_v2, control_v2) =", round(np.corrcoef(df.autonomy_v2, df.control_v2)[0, 1], 3))
print("quadrant changed:", round((df.quadrant != df.quadrant_v2).mean(), 3))
print(df.quadrant_v2.value_counts().to_string())
print(df.groupby("quadrant_v2").POPULATION.sum().div(df.POPULATION.sum()).round(3).to_string())
show = lambda x: x[["COUNAME", "STNAME"]].agg(", ".join, axis=1).tolist()
big = df[df.POPULATION >= 250000]
for c in list(DIMENSIONS) + ["autonomy_v2", "control_v2"]:
    print(f"\n{c} most:", show(df.nlargest(6, c)), "\n   least:", show(df.nsmallest(6, c)))
    print(f"  big most:", show(big.nlargest(4, c)), "\n  big least:", show(big.nsmallest(4, c)))
st = df.groupby("STNAME")[["fiscal_autonomy", "legal_autonomy"]].mean()
print("\nstates high fiscal, low legal:", st[(st.fiscal_autonomy > 0.5) & (st.legal_autonomy < -0.3)].round(2).to_string())
print("states low fiscal, high legal:", st[(st.fiscal_autonomy < -0.5) & (st.legal_autonomy > 0.3)].round(2).to_string())
