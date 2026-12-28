"""Figures for the Experiment 1 results (texts/stat_results/exp1_results_v1.2.md).

Run from the repo root:  python analysis_outputs/plots/make_exp1_figures.py
Data: experiment1/data_processing3/exp_data/jasp/analysis.csv (N = 41)
Output: texts/stat_results/exp1_v1.2_media/media/fig*.png

Error bars are 95% within-subject CIs (Cousineau-Morey), as required for
repeated-measures data (AGENTS.md).  Colours: validated categorical palette
(dataviz skill), with marker shapes as a second cue.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "experiment1/data_processing3/exp_data/jasp/analysis.csv")
OUT = os.path.join(ROOT, "texts/stat_results/exp1_v1.2_media/media")

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
RAMP = ["#86b6ef", "#2a78d6", "#104281"]          # ordinal: light -> dark blue
GRID = "#e5e5e2"
ACTIONS = ["Consistent", "Inconsistent", "Control"]

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})


def morey_ci(wide):
    """95% within-subject CI half-widths (Cousineau 2005 + Morey 2008 correction:
    variances multiplied by M/(M - 1), M = number of conditions; Morey 2008, p. 2)."""
    x = wide.to_numpy(float)
    n, j = x.shape
    norm = x - x.mean(axis=1, keepdims=True) + x.mean()
    se = norm.std(axis=0, ddof=1) / np.sqrt(n) * np.sqrt(j / (j - 1))
    return stats.t.ppf(0.975, n - 1) * se


def style(ax, ylabel):
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def line_plot(ax, means, cis, labels, colors, markers, dodge=0.06):
    k = len(labels)
    xs = np.arange(len(ACTIONS))
    for i, (lab, c, m) in enumerate(zip(labels, colors, markers)):
        off = (i - (k - 1) / 2) * dodge
        ax.errorbar(xs + off, means[i], yerr=cis[i], color=c, marker=m, ms=7, lw=2,
                    capsize=3, elinewidth=1.2, markeredgecolor="white",
                    markeredgewidth=0.8, label=lab)
    ax.set_xticks(xs, ACTIONS)
    ax.set_xlabel("Action Consistency")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=k)


d = pd.read_csv(DATA)
assert len(d) == 41, len(d)

# ---- Figure 1: RT by Gaze Congruency x Action Consistency -------------------
cols = {"Congruent": ["cong_cons", "cong_incons", "cong_ctrl"],
        "Incongruent": ["incong_cons", "incong_incons", "incong_ctrl"]}
wide = d[cols["Congruent"] + cols["Incongruent"]]
ci = morey_ci(wide)
means = [d[c].mean().to_numpy() for c in cols.values()]
cis = [ci[:3], ci[3:]]
fig, ax = plt.subplots(figsize=(6, 4.2), dpi=300)
line_plot(ax, means, cis, list(cols), [BLUE, ORANGE], ["o", "s"])
style(ax, "Mean reaction time (ms)")
# Significant gaze-cueing effects (congruent vs. incongruent), Bonferroni over all 15 pairs of the six cells,
# from the JASP interaction post-hoc table (conditional table OFF). * p < .05, ** p < .01, *** p < .001 (as in the pilot).
STARS = {"Consistent": "*"}  # p = 0.018 (exploratory; interaction n.s.)
for j, a in enumerate(ACTIONS):
    if a in STARS:
        y0, y1 = sorted([means[0][j], means[1][j]])
        xb = j + 0.13
        ax.plot([xb - 0.03, xb, xb, xb - 0.03], [y0, y0, y1, y1], color="black", lw=0.9)
        ax.text(xb + 0.03, (y0 + y1) / 2, STARS[a], ha="left", va="center", fontsize=13)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig1_rt_gaze_action.png"))

# ---- Figure 2: predicted RT by Action Consistency at three initiation times --
x = d["mean_initiation_time_centered"]
sd = d["mean_initiation_time"].std()
levels = [(-sd, f"Fast initiation (−1 SD, {d.mean_initiation_time.mean() - sd:.0f} ms)"),
          (0.0, f"Average initiation ({d.mean_initiation_time.mean():.0f} ms)"),
          (sd, f"Slow initiation (+1 SD, {d.mean_initiation_time.mean() + sd:.0f} ms)")]
pairs = [["cong_cons", "incong_cons"], ["cong_incons", "incong_incons"], ["cong_ctrl", "incong_ctrl"]]
n = len(d)
pred = np.zeros((3, 3)); half = np.zeros((3, 3))
for a, pc in enumerate(pairs):
    y = d[pc].mean(axis=1)
    r = stats.linregress(x, y)
    resid = y - (r.intercept + r.slope * x)
    s = np.sqrt((resid ** 2).sum() / (n - 2))
    for li, (x0, _) in enumerate(levels):
        pred[li, a] = r.intercept + r.slope * x0
        se = s * np.sqrt(1 / n + (x0 - x.mean()) ** 2 / ((x - x.mean()) ** 2).sum())
        half[li, a] = stats.t.ppf(0.975, n - 2) * se
fig, ax = plt.subplots(figsize=(6, 4.4), dpi=300)
line_plot(ax, pred, half, [l for _, l in levels], RAMP, ["v", "o", "^"], dodge=0.08)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=1)
style(ax, "Predicted mean reaction time (ms)")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig2_ancova_initiation_levels.png"))   # earlier version, not used in text

# ---- Figure 2 (used): observed RT by Action Consistency, median split on initiation time
med = d["mean_initiation_time"].median()
groups = [("Faster initiators", d[d.mean_initiation_time <= med]),
          ("Slower initiators", d[d.mean_initiation_time > med])]
g_means, g_cis, g_labels = [], [], []
for name, g in groups:
    wide = pd.DataFrame({a: g[pc].mean(axis=1) for a, pc in zip(ACTIONS, pairs)})
    g_means.append(wide.mean().to_numpy())
    g_cis.append(morey_ci(wide))
    g_labels.append(f"{name} (n = {len(g)}, mean initiation time {g.mean_initiation_time.mean():.0f} ms)")
fig, ax = plt.subplots(figsize=(6, 4.4), dpi=300)
line_plot(ax, g_means, g_cis, g_labels, [BLUE, RAMP[2]], ["o", "s"])
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=1)
style(ax, "Mean reaction time (ms)")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig2_ancova_median_split.png"))
print("median split at", round(med), [len(g) for _, g in groups])
print("group means (cons/incons/ctrl):", [m.round(0) for m in g_means])

# ---- Figure 3: SoA ratings by Question x Action Consistency -----------------
qs = {"Caused": "caused", "Controlled": "control", "Predicted": "predict"}
conds = ["consistent", "inconsistent", "control"]
wide = d[[f"{c}_{q}" for q in qs.values() for c in conds]]
ci = morey_ci(wide)
means = [d[[f"{c}_{q}" for c in conds]].mean().to_numpy() for q in qs.values()]
cis = [ci[i * 3:(i + 1) * 3] for i in range(3)]
fig, ax = plt.subplots(figsize=(6, 4.2), dpi=300)
line_plot(ax, means, cis, list(qs), [BLUE, ORANGE, AQUA], ["o", "s", "^"])
ax.set_ylim(1, 7)
style(ax, "Mean rating (1–7)")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig3_soa_ratings.png"))

# ---- Figure S1: normal Q-Q plots for all RT cells and all rating cells ---------
rows = [("RT, congruent", ["cong_cons", "cong_incons", "cong_ctrl"]),
        ("RT, incongruent", ["incong_cons", "incong_incons", "incong_ctrl"]),
        ("Caused", ["consistent_caused", "inconsistent_caused", "control_caused"]),
        ("Controlled", ["consistent_control", "inconsistent_control", "control_control"]),
        ("Predicted", ["consistent_predict", "inconsistent_predict", "control_predict"])]
fig, axes = plt.subplots(len(rows), 3, figsize=(6.5, 9.5), dpi=300)
for r, (rname, cols) in enumerate(rows):
    for c, col in enumerate(cols):
        ax = axes[r, c]
        (osm, osr), (slope, icpt, _) = stats.probplot(d[col], dist="norm")
        ax.plot(osm, slope * osm + icpt, color="#8a8a85", lw=1)
        ax.scatter(osm, osr, s=9, color=BLUE, edgecolor="white", linewidth=0.3, zorder=3)
        w, p = stats.shapiro(d[col])
        ptxt = "p < 0.001" if p < 0.001 else f"p = {p:.3f}"
        ax.text(0.04, 0.96, f"W = {w:.2f}, {ptxt}", transform=ax.transAxes,
                va="top", fontsize=7.5)
        ax.tick_params(labelsize=7.5)
        if r == 0:
            ax.set_title(ACTIONS[c], fontsize=10)
        if c == 0:
            ax.set_ylabel(rname + ("\n(ms)" if rname.startswith("RT") else "\n(rating)"), fontsize=9)
        if r == len(rows) - 1:
            ax.set_xlabel("Theoretical quantiles", fontsize=8.5)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_s1_qq_plots.png"))

print("predicted RT (rows: fast/avg/slow; cols: cons/incons/ctrl)\n", pred.round(0))
print("saved to", OUT)
