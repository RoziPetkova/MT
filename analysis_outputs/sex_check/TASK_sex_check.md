# Task: exploratory check of participant sex in the gaze-cueing data

Self-contained task for an AI coding agent. Everything needed is in this file. **Do not ask the user
questions; if something is ambiguous, follow the defaults below and state the choice in the report.**

## 0. Context (read first)

- Repo root: `C:\Users\Kaloyan Zdravkov\Desktop\Congitive Science\MasterThesis\GC + agency\`
  (Windows; use Python from the shell; paths contain spaces, so quote them).
- Read `AGENTS.md` in the repo root before starting. Its statistical rules apply here
  (Bonferroni post-hocs, Greenhouse-Geisser on within effects with df > 1, verify every number
  against the source, no naive per-cell CIs for repeated measures).
- Master's thesis on gaze cueing and sense of agency. Three experiments, same 2 × 3 within-subject
  design; they differ only in the direction-selection response (Exp 1 keypress, Exp 2 mouse click,
  Exp 3 touchscreen tap).
  - **Gaze congruency**: congruent / incongruent (target where the face looked, or opposite).
  - **Action-outcome consistency (AOC)**: consistent / inconsistent / control.
- Why this task: the literature review says women tend to show a larger gaze-cueing effect (GCE)
  than men (Bayliss et al., 2005, cited in the thesis). The user wants to know, **out of personal
  interest**, whether sex shows any influence in their own data. This is **exploratory**, not a
  planned analysis. Nothing from it goes into the thesis text unless the user decides so later.
- Writing rule: never describe the GCE as a measure of sense of agency. The only SoA measure is the
  explicit Likert ratings.

## 1. Rules

- **Read-only on everything that exists.** Do not modify, re-save or re-run: the notebooks/pipelines,
  any `analysis.csv`, any `.jasp` file, anything in `texts/`.
- Write **only** inside `analysis_outputs/sex_check/` (this folder).
- Do **not** commit or push. Do not install anything unless an import fails; if it does,
  `pip install pingouin statsmodels` (already installed on the user's machine: pandas 3.0.3,
  scipy 1.17.1, statsmodels 0.14.6, pingouin 0.6.1).
- Look up columns by name, never by position.

## 2. Data

Use the combined file (one row per participant, N = 138):

`analysis_outputs/mixed_anova_all_experiments.csv`

Relevant columns (verified 2026-12-15):

| Column | Meaning |
|---|---|
| `Experiment` | 1, 2 or 3 (Exp 1 n = 41, Exp 2 n = 48, Exp 3 n = 49) |
| `subject_id` | unique across experiments, e.g. `1_4` (use this as the subject ID, not `sub`) |
| `Sex` | `female` / `male` (totals: 107 female, 31 male; Exp 1 32/9, Exp 2 38/10, Exp 3 37/12) |
| `Age`, `Handedness` | descriptives only |
| `cong_cons`, `cong_incons`, `cong_ctrl`, `incong_cons`, `incong_incons`, `incong_ctrl` | mean correct RT (ms) per cell, after trimming |
| `gaze_effect_cons`, `gaze_effect_incons`, `gaze_effect_ctrl` | GCE in ms = incongruent − congruent RT, per AOC condition (rounded, so it differs from the cell difference by < 0.5 ms) |
| `d_cons`, `d_incons`, `d_ctrl` | GCE standardized per subject (Cohen's d) per AOC condition |
| `consistent_composite`, `inconsistent_composite`, `control_composite` | explicit SoA composite (mean of 3 Likert items) per condition |
| `consistent_composite_ipsat`, `inconsistent_composite_ipsat`, `control_composite_ipsat` | the same, ipsatized (within-person mean-centred) |

**Sanity checks before analysing** (stop and report if any fails):
1. 138 rows; the per-experiment and per-sex counts match the table above.
2. Cross-check against the per-experiment files `experiment1/data_processing3/exp_data/jasp/analysis.csv`
   (41 rows), `experiment2/data_processing/exp_data/jasp/analysis.csv` (48),
   `experiment3/data_processing/exp_data/jasp/analysis.csv` (49): same Sex counts per experiment.
3. No missing values in the columns used.

## 3. Analyses

Use α = .05. Report exact *p*, test statistic, df and effect size for everything. Label everything
"exploratory".

**A. Descriptives.** Per experiment and pooled: n, age M/SD by sex; GCE (ms) M/SD per AOC condition
by sex; overall GCE per subject = mean of the three `gaze_effect_*` columns, M/SD by sex.

**B. Does sex modulate the GCE?** (main question)
1. Per experiment and pooled: Welch *t*-test on the overall GCE (female vs male), with Hedges' *g*
   and 95% CI of the mean difference.
2. Per experiment and pooled: mixed ANOVA with `pingouin.mixed_anova`, dv = GCE (ms, long format
   from `gaze_effect_cons/incons/ctrl`), within = AOC (3 levels), between = Sex, subject =
   `subject_id`, `correction=True` (report the Greenhouse-Geisser corrected *p* for AOC and
   AOC × Sex, plus Mauchly's test). Effect size: partial eta squared (`np2`).
3. Pooled, with Experiment as a second between factor: pingouin cannot do two between factors in a
   mixed ANOVA, so run an OLS Type III ANOVA (statsmodels, sum-to-zero contrasts
   `C(Sex, Sum) * C(Experiment, Sum)`) on the **overall** GCE. Report Sex, Experiment and
   Sex × Experiment. The within factor is already tested in step 2, so this step only adds
   Experiment.
4. Post-hocs only if an effect involving Sex is significant: pairwise tests with **Bonferroni**
   correction (`pingouin.pairwise_tests`, `padjust="bonf"`), reported with the paired/independent
   difference and its CI, never naive per-cell CIs.
5. Robustness: repeat steps 1 and 2 with `d_cons/d_incons/d_ctrl` instead of ms. Say whether the
   conclusion changes.

**C. Is the GCE present in each sex?** One-sample *t*-tests of the overall GCE against 0, per sex,
per experiment and pooled (Cohen's *d*). This is only to describe the effect, not to compare the sexes.

**D. Secondary: explicit SoA ratings.** Mixed ANOVA (pingouin), dv = `*_composite_ipsat` (long
format), within = AOC, between = Sex, `correction=True`, pooled and per experiment. Ipsatized scores
remove each person's overall level, so this tests whether the **pattern** across AOC conditions
differs by sex. Also a Welch *t*-test by sex on each person's mean raw composite (mean of the three
raw `*_composite` columns), which tests overall rating level.

**E. Power caveat (must be in the report).** Men are 9–12 per experiment (31 pooled), so per-experiment
tests have very low power. Compute the minimal detectable effect for the pooled Welch test (80% power,
α = .05, n1 = 107, n2 = 31) with `statsmodels.stats.power.TTestIndPower` and state it. Interpret null
results as "no evidence", never as "no difference".

**F. Literature check (one paragraph).** The thesis cites Bayliss et al. (2005) for larger GCE in
women. Verify what that paper found before comparing:
`python literature/search_corpus.py --key bayliss "female" "male" "sex"` (run from the repo root with
`PYTHONIOENCODING=utf-8` set). Quote the relevant finding with its PDF page. If the corpus folder
`literature/_corpus/` is missing, say so and skip this step; do not describe the paper from memory.

## 4. Outputs (all in `analysis_outputs/sex_check/`)

1. `sex_check.py`: one script that runs everything from the CSV and writes the files below.
   It must run with `python analysis_outputs/sex_check/sex_check.py` from the repo root.
2. `sex_check_results.csv`: one row per test (analysis, experiment, dv, effect, statistic, df,
   p, p_corrected, effect size, CI).
3. `sex_check_report.md`: short report in plain English for the user (a cognitive science master's
   student who knows ANOVA, JASP, pandas):
   - 3–5 sentence summary at the top: is there any sign that sex modulates the GCE, and how
     trustworthy is that given the group sizes.
   - Tables for A–D, the power caveat (E) and the literature paragraph (F).
   - All numbers copied from the script output, not retyped.
   - Do not use "we"; use "I" or passive.

## 5. Done when

- The script runs without errors from a clean start and reproduces the report's numbers.
- The sanity checks in section 2 passed (or a failure is reported and the analysis stopped).
- No file outside `analysis_outputs/sex_check/` was changed (`git status` shows only this folder).
- The final message to the user gives the 3–5 sentence summary and the path to the report.
