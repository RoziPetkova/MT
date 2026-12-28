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

# ---- Ratings figure: bars per action condition (3 questions + overall) ------
# Overall = mean of the three questions (the Action Consistency main effect).
# Stars: paired t-tests with Bonferroni, which reproduce the JASP post-hocs exactly:
#   overall bars between conditions x3 (main-effect table); questions within a condition x36 (all pairs of the 9 cells).
# * p < .05, ** p < .01, *** p < .001 (as in the pilot). Y axis starts at 1 = lowest scale point.
import itertools
GREY = "#8c8c88"
qs = {"Caused": "caused", "Controlled": "control", "Predicted": "predict"}
conds = ["consistent", "inconsistent", "control"]
cell = lambda c, q: d[f"{c}_{q}"]
overall = pd.DataFrame({c: d[[f"{c}_{q}" for q in qs.values()]].mean(axis=1) for c in conds})
ci_q = morey_ci(d[[f"{c}_{q}" for c in conds for q in qs.values()]]).reshape(3, 3)   # rows = condition
ci_o = morey_ci(overall)
stars = lambda p: "***" if p < .001 else "**" if p < .01 else "*" if p < .05 else ""
pb = lambda x, y, k: min(stats.ttest_rel(x, y).pvalue * k, 1)

w = 0.19
offs = (np.arange(4) - 1.5) * (w + 0.015)
fig, ax = plt.subplots(figsize=(6.4, 5.0), dpi=300)
cols = [BLUE, ORANGE, AQUA, GREY]
labels = list(qs) + ["Overall (mean of the three questions)"]
top = np.zeros((3, 4))
for i, c in enumerate(conds):
    vals = [cell(c, q).mean() for q in qs.values()] + [overall[c].mean()]
    errs = list(ci_q[i]) + [ci_o[i]]
    for j in range(4):
        x = i + offs[j]
        ax.bar(x, vals[j] - 1, w, bottom=1, color=cols[j], edgecolor="white", lw=0.8,
               hatch="///" if j == 3 else None, label=labels[j] if i == 0 else None, zorder=2)
        ax.errorbar(x, vals[j], yerr=errs[j], color="#333333", lw=0, elinewidth=1, capsize=2.5, zorder=3)
        top[i, j] = vals[j] + errs[j]

def bracket(x0, x1, y, txt, h=0.08):
    ax.plot([x0, x0, x1, x1], [y - h, y, y, y - h], color="black", lw=0.9, zorder=4)
    ax.text((x0 + x1) / 2, y - 0.02, txt, ha="center", va="bottom", fontsize=11)

# questions within each condition (x36)
ymax = top.max()
for i, c in enumerate(conds):
    y = top[i, :3].max() + 0.2
    pairs = sorted(itertools.combinations(enumerate(qs.values()), 2), key=lambda t: t[1][0] - t[0][0])
    for (j1, q1), (j2, q2) in pairs:
        s_ = stars(pb(cell(c, q1), cell(c, q2), 36))
        if s_:
            bracket(i + offs[j1], i + offs[j2], y, s_); ymax = max(ymax, y); y += 0.5
# overall bars between conditions (x3), stacked above everything
y = ymax + 0.6
for (i1, c1), (i2, c2) in sorted(itertools.combinations(enumerate(conds), 2), key=lambda t: t[1][0] - t[0][0]):
    s_ = stars(pb(overall[c1], overall[c2], 3))
    if s_:
        bracket(i1 + offs[3], i2 + offs[3], y, s_); ymax = max(ymax, y); y += 0.5
ax.set_xticks(range(3), ACTIONS)
ax.set_xlabel("Action Consistency")
ax.set_ylim(1, max(7, ymax + 0.4))
ax.set_yticks(range(1, 8))
ax.spines["left"].set_bounds(1, 7)   # axis drawn only over the scale (1–7); brackets may sit above it
style(ax, "Mean rating (1–7)")
ax.grid(False)
for t in range(2, 8): ax.axhline(t, color=GRID, lw=0.6, zorder=0)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2)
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
