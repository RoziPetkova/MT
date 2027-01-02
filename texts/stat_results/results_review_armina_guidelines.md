# Review of the results chapters against Armina's comments and the guidelines

Date: 2027-01-02. **Nothing has been changed in the results files yet.**

Checked files (in `stat_results`): `exp1_results_v1.2.md`, `exp2_results_v1.md`, `exp3_results_v1.md`, `cross_exp_results_v1.md` and the four supplementary files.

Checked against: Armina's comments of August 2026 (`word_exports/arm-Experiment1_Results.docx`) and November 2026 (`stat_results/arm-Results Experiment 1 Version 1.0.docx`), and `guidelines_results_writing.md`.

Recomputed from `analysis_outputs/mixed_anova_all_experiments.csv`: the RT ANOVAs, the ratings ANOVAs and the RT post-hocs of the three experiments. They match the texts, apart from the rounding errors in section 1. Not recomputed in this review: the ANCOVAs, the non-parametric tests, and the ANOVAs of the combined analysis.

## What already fits

- Crossed tables with M (SD) and CI, captions, and a note under each table
- Greenhouse-Geisser everywhere, no Mauchly's test
- Bonferroni over all pairs of cells
- Percentages instead of numbers of trials
- None of the words Armina marked ("we", "items", "ipsatized", "decompose")

## 1. Must fix

### [ ] Power analysis (all four files and supplements)

The smallest detectable f and the observed f are on two different scales:

- The detectable values (Experiment 1: 0.11, 0.12, 0.10) use G\*Power's default scale, which includes the correlation between the measures (ρ).
- The observed values are computed from partial eta-squared, which is the "as in SPSS" scale.

They cannot be compared, so "All observed effects were larger" is wrong. A sign of the problem: the Experiment 1 supplement gives a retrospective power of about 0.99 for an interaction with p = 0.341. On the matching scale it is about 0.23.

**Fix:** in G\*Power, Options → "as in SPSS", then rerun the sensitivity analyses. ρ is then not needed, and the XXX values can be filled in. The supplements (ρ, detectable f, retrospective power) need the same correction.

Calculated in Python, **to be confirmed in G\*Power** (α = 0.05, power = 0.80):

| Smallest detectable f (observed f) | Gaze Congruency | Action Consistency | Interaction |
|---|---|---|---|
| Experiment 1 | 0.45 (0.60) | 0.40 (0.37) | 0.35 (0.17) |
| Experiment 2 | 0.42 (0.61) | 0.38 (0.53) | 0.33 (0.51) |
| Experiment 3 | 0.41 (0.53) | 0.36 (0.29) | 0.34 (0.53) |

| Combined analysis | Smallest detectable f | Observed f |
|---|---|---|
| Three-way interaction (ms) | 0.22 | 0.19 |
| Action Consistency × Experiment (Cohen's d) | 0.22 | 0.22 |

**What it means:** Experiment 1 could only detect a fairly large interaction. Its non-significant interaction is not evidence that there was none. Check whether the General Discussion should say this too.

### [ ] Experiment 2: missing heading

"## Results and Discussion" disappears in Word, because there is no blank line before it.

### [ ] Three rounding errors

- Experiment 1, SD of the gaze-cueing effect in the inconsistent condition: 35, not 34 (34.52; the combined chapter already has 35).
- Experiment 3, SD of the gaze-cueing effect in the control condition: 31, not 32 (31.497; the combined chapter already has 31).
- Experiment 3, observed f for Gaze Congruency: 0.53, not 0.54 (0.5346; the supplement has 0.535).

## 2. Claims that are too strong

- [ ] **Experiment 1, interaction:** "did not change how strongly it oriented attention" and "influenced reaction times independently". Better: "there was no evidence that…". The same applies to "did not modulate gaze cueing" in the summary.
- [ ] **Experiment 1, Table 1 and Figure 1:** an asterisk marks the effect within the consistent condition, although the interaction is not significant. It is Bonferroni-corrected (p = 0.018), but Armina saw no reason for such tests here. Keep it only in the supplement.
- [ ] **Experiments 2 and 3 and combined, most sensitive question:** the caused question is called the most sensitive and the predicted question the least. Use "numerically" where the difference is not significant (change from consistent to control, Bonferroni for three pairs):
  - Experiment 1: all three differ.
  - Experiment 2: caused > controlled (p = 0.019) and caused > predicted (p = 0.002); controlled vs. predicted p = 0.209.
  - Experiment 3: caused vs. controlled p = 0.455; controlled vs. predicted p = 0.054; only caused > predicted (p = 0.006).
  - Combined: all three differ, but "as in each individual experiment" is not correct.
- [ ] **Experiment 3, control condition:** participants "agreed most that they had predicted" the gaze. Predicted and controlled did not differ (p = 0.382).
- [ ] **Experiment 3, correlation** between ratings and gaze cueing (r = −0.29, p = 0.126 after correction): keep it only in the supplement.
- [ ] **Combined, gaze-cueing effect:** "largest in the consistent condition, smaller in the control condition". In milliseconds this needs "numerically" (p = 0.190). It is significant only for Cohen's d (p = 0.026). Also in the chapter summary.
- [ ] **Combined, gazed-only advantage:** "was the same in all three experiments". Better: "did not differ significantly between the experiments".

## 3. Armina's style

- [ ] **Repeated results (Experiments 2 and 3):** the target-location paragraph repeats post-hocs from the paragraph before it. Report each comparison once.
- [ ] **85% accuracy cutoff:** no reason is given (all experiments).
- [ ] **200 ms cutoff:** Armina wrote that 200 ms is not impossible and that the usual cutoff is 100 ms or less. "Obvious lower border" is a weak answer.
- [ ] **Invariant responding:** Experiment 1 says "low response variance or 75% or more identical responses combined with a low condition-level response range". Experiments 2 and 3 leave out "low response variance or". Use one definition.
- [ ] **Initiation time:** Armina suggested discussing that the prediction of the movement start may work better in the consistent condition. No chapter does this. Note: the consistent and inconsistent conditions did not differ in overall RT in any experiment.
- [ ] **Experiment 3, ANCOVA figure:** it exists (`exp3_v1_media/media/fig2_ancova_median_split.png`) but is not in the text.
- [ ] **Experiment 3, Method:** the question to Armina about the touchscreen monitor is still open.
- [ ] **Combined, ratings:** nothing is said about normality. Armina asked for this in Experiment 1.

## Open

- Rozalina had one more point to check but did not remember it on 2027-01-02.
