"""Figures for the cross-experiment chapter (texts/stat_results/cross_exp_results_v1.md).

Run from the repo root:  python analysis_outputs/plots/make_cross_exp_figures.py
Data: analysis_outputs/mixed_anova_all_experiments.csv (N = 138: 41 / 48 / 49)
Output: texts/stat_results/cross_exp_v1_media/media/fig*.png

Gaze-cueing effect per action condition and experiment, (a) in ms, (b) as Cohen's d.
Experiments are independent samples, so error bars are ordinary 95% CIs of each mean (not within-subject CIs).
Colours: ordinal blue ramp (keypress -> mouse click -> touchscreen tap = increasing range of motion), same RAMP
as the experiment figure scripts.
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
import itertools

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "analysis_outputs/mixed_anova_all_experiments.csv")
OUT = os.path.join(ROOT, "texts/stat_results/cross_exp_v1_media/media")
os.makedirs(OUT, exist_ok=True)

RAMP = ["#86b6ef", "#2a78d6", "#104281"]
GRID = "#e5e5e2"
ACTIONS = {"cons": "Consistent", "incons": "Inconsistent", "ctrl": "Control"}
EXPS = {1: "Experiment 1 (keypress)", 2: "Experiment 2 (mouse click)", 3: "Experiment 3 (touchscreen tap)"}
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False})

d = pd.read_csv(DATA)
assert len(d) == 138, len(d)
for a in ACTIONS:
    d[f"gce_{a}"] = d[f"incong_{a}"] - d[f"cong_{a}"]

def ci95(x):
    x = np.asarray(x, float)
    return stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))

fig, axes = plt.subplots(1, 2, figsize=(10, 4.3), dpi=300)
w = 0.25
for ax, (prefix, ylabel, title) in zip(axes, [("gce", "Gaze-cueing effect (ms)", "(a) Milliseconds"),
                                              ("d", "Gaze-cueing effect (Cohen's d)", "(b) Cohen's d")]):
    for k, (e, lab) in enumerate(EXPS.items()):
        g = d[d.Experiment == e]
        means = [g[f"{prefix}_{a}"].mean() for a in ACTIONS]
        errs = [ci95(g[f"{prefix}_{a}"]) for a in ACTIONS]
        xs = np.arange(3) + (k - 1) * (w + 0.02)
        ax.bar(xs, means, w, color=RAMP[k], edgecolor="white", lw=0.8, label=lab, zorder=2)
        ax.errorbar(xs, means, yerr=errs, color="#333333", lw=0, elinewidth=1, capsize=2.5, zorder=3)
        # Stars: significant gaze-cueing effect (one-sample t against 0 on the per-participant effect).
        # (a) ms: Bonferroni x15 = the interaction post-hocs of each chapter (paired t on the two cells = one-sample t
        #     on their difference); (b) d: Bonferroni x3, as in each experiment's supplementary.
        k_corr = 15 if prefix == "gce" else 3
        for x, a, mval, err in zip(xs, ACTIONS, means, errs):
            pv = min(stats.ttest_1samp(g[f"{prefix}_{a}"], 0).pvalue * k_corr, 1)
            st = "***" if pv < .001 else "**" if pv < .01 else "*" if pv < .05 else ""
            if st:
                off = 1.5 if prefix == "gce" else 0.015
                y = mval + err + off if mval >= 0 else mval - err - off
                ax.text(x, y, st, ha="center", va="bottom" if mval >= 0 else "top", fontsize=10)
    # Brackets BELOW: action conditions compared, averaged over the experiments (unweighted mean of the three
    # experiments' differences, pooled within-experiment error, df = 135, Bonferroni x3) - reproduces the JASP
    # post-hocs of the d analysis exactly (t = 6.906 / 2.669 / 5.306). Brackets ABOVE: simple effect of Experiment
    # within a condition (one-way ANOVA between the experiments); no pair of experiments differed in any condition.
    lo, hi = ax.get_ylim(); span = hi - lo
    star = lambda p: "***" if p < .001 else "**" if p < .01 else "*" if p < .05 else ""
    lowest = min(min(d[d.Experiment == e][f"{prefix}_{a}"].mean() - ci95(d[d.Experiment == e][f"{prefix}_{a}"]), 0)
                 for e in EXPS for a in ACTIONS)
    yb = lowest - 0.12 * span   # below the lowest error bar and its star
    acts = list(ACTIONS)
    for i1, i2 in sorted(itertools.combinations(range(3), 2), key=lambda t: t[1] - t[0]):
        diff = d[f"{prefix}_{acts[i1]}"] - d[f"{prefix}_{acts[i2]}"]
        gg = [diff[d.Experiment == e].to_numpy() for e in EXPS]
        mse = sum(((v - v.mean()) ** 2).sum() for v in gg) / (len(d) - 3)
        t = np.mean([v.mean() for v in gg]) / (np.sqrt(mse * sum(1 / len(v) for v in gg)) / 3)
        st = star(min(2 * stats.t.sf(abs(t), len(d) - 3) * 3, 1))
        if st:
            ax.plot([i1, i1, i2, i2], [yb + 0.025 * span, yb, yb, yb + 0.025 * span], color="black", lw=0.9)
            ax.text((i1 + i2) / 2, yb - 0.005 * span, st, ha="center", va="top", fontsize=10)
            yb -= 0.09 * span
    for i, a in enumerate(acts):
        st = star(stats.f_oneway(*[d[d.Experiment == e][f"{prefix}_{a}"] for e in EXPS]).pvalue)
        if st:
            x0, x1 = i - (w + 0.02), i + (w + 0.02)
            top = max(d[d.Experiment == e][f"{prefix}_{a}"].mean() + ci95(d[d.Experiment == e][f"{prefix}_{a}"]) for e in EXPS)
            yt = max(top, 0) + 0.12 * span
            ax.plot([x0, x0, x1, x1], [yt - 0.025 * span, yt, yt, yt - 0.025 * span], color="black", lw=0.9)
            ax.text(i, yt + 0.005 * span, st, ha="center", va="bottom", fontsize=10)
    ax.set_ylim(yb - 0.03 * span, hi + 0.12 * span)
    ax.axhline(0, color="black", lw=0.9, zorder=1)
    ax.set_xticks(range(3), list(ACTIONS.values()))
    ax.set_xlabel("Action Consistency")
    ax.set_ylabel(ylabel)
    ax.set_title(title, loc="left", fontsize=11)
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
    ax.spines["bottom"].set_visible(False); ax.tick_params(axis="x", length=0)
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, frameon=False, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig(os.path.join(OUT, "fig1_gce_by_experiment.png"))
print("saved to", OUT)


# ---- Figure 2: ratings per action condition and experiment, per question and overall ----------------
# Brackets: differences between experiments (pooled-variance t over the three samples, df = 135, which
# reproduces the JASP between-experiment post-hocs), Bonferroni x27 for the question panels (3 pairs x 9 cells)
# and x9 for the overall panel (3 pairs x 3 conditions). Error bars: ordinary 95% CIs (independent samples).
import itertools
FILES = {1: "experiment1/data_processing3/exp_data/jasp/analysis.csv",
         2: "experiment2/data_processing/exp_data/jasp/analysis.csv",
         3: "experiment3/data_processing/exp_data/jasp/analysis.csv"}
R = pd.concat([pd.read_csv(os.path.join(ROOT, f)).assign(Experiment=e) for e, f in FILES.items()])
CONDS = ["consistent", "inconsistent", "control"]
QS = {"Caused": "caused", "Controlled": "control", "Predicted": "predict"}
for c in CONDS:
    R[f"{c}_overall"] = R[[f"{c}_{q}" for q in QS.values()]].mean(axis=1)

def p_between(col, e1, e2):
    g = {e: x[col].to_numpy(float) for e, x in R.groupby("Experiment")}
    mse = sum(((v - v.mean()) ** 2).sum() for v in g.values()) / (len(R) - 3)
    t = (g[e1].mean() - g[e2].mean()) / np.sqrt(mse * (1 / len(g[e1]) + 1 / len(g[e2])))
    return 2 * stats.t.sf(abs(t), len(R) - 3)

fig, axes = plt.subplots(2, 2, figsize=(10, 7.6), dpi=300, sharey=True)
panels = [(f"({l}) {name}", key, 27) for l, (name, key) in zip("abc", QS.items())] + [("(d) Mean of the three questions", "overall", 9)]
for ax, (title, key, kcorr) in zip(axes.flat, panels):
    tops = np.zeros((3, 3))
    for k, e in enumerate(EXPS):
        g = R[R.Experiment == e]
        means = [g[f"{c}_{key}"].mean() for c in CONDS]; errs = [ci95(g[f"{c}_{key}"]) for c in CONDS]
        xs = np.arange(3) + (k - 1) * (w + 0.02)
        ax.bar(xs, np.array(means) - 1, w, bottom=1, color=RAMP[k], edgecolor="white", lw=0.8,
               label=EXPS[e], zorder=2)
        ax.errorbar(xs, means, yerr=errs, color="#333333", lw=0, elinewidth=1, capsize=2.5, zorder=3)
        tops[:, k] = np.array(means) + np.array(errs)
    for i, c in enumerate(CONDS):
        y = tops[i].max() + 0.25
        for (k1, e1), (k2, e2) in sorted(itertools.combinations(enumerate(EXPS), 2), key=lambda t: t[1][0] - t[0][0]):
            pv = min(p_between(f"{c}_{key}", e1, e2) * kcorr, 1)
            st = "***" if pv < .001 else "**" if pv < .01 else "*" if pv < .05 else ""
            if st:
                x0, x1 = i + (k1 - 1) * (w + 0.02), i + (k2 - 1) * (w + 0.02)
                ax.plot([x0, x0, x1, x1], [y - 0.1, y, y, y - 0.1], color="black", lw=0.9, zorder=4)
                ax.text((x0 + x1) / 2, y - 0.02, st, ha="center", va="bottom", fontsize=10); y += 0.45
    ax.set_title(title, loc="left", fontsize=11)
    ax.set_xticks(range(3), ["Consistent", "Inconsistent", "Control"])
    ax.set_ylim(1, 7.6); ax.set_yticks(range(1, 8)); ax.spines["left"].set_bounds(1, 7)
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
for ax in axes[:, 0]: ax.set_ylabel("Mean rating (1–7)")
for ax in axes[1, :]: ax.set_xlabel("Action Consistency")
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, frameon=False, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(os.path.join(OUT, "fig2_ratings_by_experiment.png"))
print("saved fig2")
