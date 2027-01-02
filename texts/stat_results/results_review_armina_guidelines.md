# Review of the results chapters against Armina's comments and the guidelines

Date: 2027-01-02. **Applied so far (2027-01-02): all of section 1 (power analysis, Experiment 2 heading, rounding errors). Section 2: all 28 changes are in the files. Section 4: all decided except F (touchscreen details, to ask Armina). The JASP checks below are optional (user decision).**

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

### [x] Power analysis (all four files and supplements): done 2027-01-02

All smallest detectable f values below were confirmed by Rozalina in G\*Power and are in the files. **Later the same day (user decision):** the main text of the three experiments now has a short post-hoc analysis in the pilot's style (power for f = 0.20: 0.94 / 0.97 / 0.98, confirmed in G\*Power); the sensitivity analysis is in the supplements; retrospective power was removed. The combined chapter has the same style (power > 0.99), with its sensitivity analysis in the supplement. All settings: `gpower_settings_and_results.md`. The explanation below is kept as a record.

The smallest detectable f and the observed f are on two different scales:

- The detectable values (Experiment 1: 0.11, 0.12, 0.10) use G\*Power's default scale, which includes the correlation between the measures (ρ).
- The observed values are computed from partial eta-squared, which is the "as in SPSS" scale.

They cannot be compared, so "All observed effects were larger" is wrong. A sign of the problem: the Experiment 1 supplement gives a retrospective power of about 0.99 for an interaction with p = 0.341. On the matching scale it is about 0.23.

**Fix:** in G\*Power, Options → "as in SPSS", then rerun the sensitivity analyses. ρ is then not needed, and the XXX values can be filled in. The supplements (ρ, detectable f, retrospective power) need the same correction.

Confirmed in G\*Power (α = 0.05, power = 0.80):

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

### [x] Experiment 2: missing heading (fixed 2027-01-02)

"## Results and Discussion" disappears in Word, because there is no blank line before it.

### [x] Three rounding errors (fixed 2027-01-02)

- Experiment 1, SD of the gaze-cueing effect in the inconsistent condition: 35, not 34 (34.52; the combined chapter already has 35).
- Experiment 3, SD of the gaze-cueing effect in the control condition: 31, not 32 (31.497; the combined chapter already has 31).
- Experiment 3, observed f for Gaze Congruency: 0.53, not 0.54 (0.5346; the supplement has 0.535).

## 2. Proposed changes, to go through one by one

Listed on 2027-01-02. They replace the earlier lists of strong claims and style points. Each change goes into the existing file only after Rozalina approves it; then tick it off. "Calculated from the CSV" means: confirm in JASP.

### Experiment 1 (`exp1_results_v1.2.md`)

**[x] 1. Too strong: approved and applied 2027-01-02**

- **Now:** Responses were thus fastest when the gaze followed the participant's own choice, and slowest when no choice had been made at all.
- **Proposed:** Responses were thus significantly faster when the gaze followed the participant's own choice than when no choice had been made at all.
- **Why:** “Fastest” also claims a difference from the inconsistent condition, which is not significant (p = 0.481).

**[x] 2. Too strong: approved and applied 2027-01-02**

- **Now:** In other words, the direction of the gaze and the participant's own action influenced reaction times independently: whether the gaze followed or contradicted the participant's choice did not change how strongly it oriented attention.
- **Proposed:** In other words, there was no evidence that the gaze oriented attention more or less strongly depending on whether it followed or contradicted the participant's choice, although the effect was numerically smallest in the inconsistent condition.
- **Why:** A non-significant interaction does not show independence. The Discussion also says that the effect was “again smallest in the inconsistent condition”.

**[x] 3. Too strong: approved and applied 2027-01-02**

- **Now:** In other words, the caused and predicted questions swapped ranks: when participants had made a choice, they agreed most that they had caused the gaze movement, whereas when they had made no choice, they agreed most that they had predicted its direction. The controlled question was rated lowest in all three conditions.
- **Proposed (second version):** In other words, which question received the highest rating depended on whether participants had made a choice. When they had made a choice, it was the caused question, although in the consistent condition it was not rated significantly higher than the predicted question. When they had made no choice, it was the predicted question.
- **Why:** Caused vs. predicted in the consistent condition is not significant (p = 0.051). The sentence about the controlled question is removed: most of these differences are not significant, and the summary paragraph of the section already compares it with the caused question.

**[x] 4. Too strong: approved and applied 2027-01-02**

- **Now:** participants felt they had predicted the direction of the gaze movement no more than when they had made no choice at all.
- **Proposed:** participants did not report significantly more that they had predicted the direction of the gaze movement than when they had made no choice at all.
- **Why:** A non-significant difference (p = 1.000) is not proof of equality.

**[x] 5. Too strong: approved and applied 2027-01-02**

- **Now:** in other words, the action manipulation affected the caused question most strongly.
- **Proposed:** the change from the consistent to the control condition differed significantly between all three questions (paired t-tests, Bonferroni-corrected, all p ≤ 0.009), so the action manipulation affected the caused question most strongly.
- **Why:** The claim is correct, but the test was missing. Calculated from the CSV; please confirm in JASP.

**[x] 6. Too strong: approved and applied 2027-01-02**

- **Now:** However, the two factors did not interact, so action-outcome consistency did not modulate gaze cueing, and this remained true when initiation time was controlled.
- **Proposed:** However, the interaction of the two factors was not significant, so there was no evidence that action-outcome consistency modulated gaze cueing, and this remained true when initiation time was controlled.
- **Why:** Same point in the summary of Experiment 1.

### Experiment 2 (`exp2_results_v1.md`)

**[x] 7. Armina's style: approved and applied 2027-01-02**

- **Now:** In addition, the CONS-CONGR condition was 15 ms faster than the INCONS-CONGR condition (p = 0.039, d = 0.16) and 28 ms faster than the CTRL-CONGR condition (p = 0.006, d = 0.29), and the INCONS-INCONGR condition was 23 ms faster than the CONS-INCONGR condition (p \< 0.001, d = 0.25) and 36 ms faster than the CTRL-INCONGR condition (p \< 0.001, d = 0.38). The remaining differences within congruent and within incongruent trials were not significant (both p ≥ 0.842).
- **Proposed:** In addition, the CONS-CONGR condition was 28 ms faster than the CTRL-CONGR condition (p = 0.006, d = 0.29), and the INCONS-INCONGR condition was 36 ms faster than the CTRL-INCONGR condition (p \< 0.001, d = 0.38). The comparisons between the two action conditions are reported below by target location. The remaining differences within congruent and within incongruent trials were not significant (both p ≥ 0.842).
- **Why:** Two comparisons (15 ms and 23 ms) are repeated in the next paragraph. Each result should be reported once.

**[x] 8. Too strong: approved and applied 2027-01-02**

- **Now:** In other words, in Experiment 2 the participant's own action choice directed attention as much as the gaze did: adding the gaze to the action choice did not speed responses further, whereas adding the action choice to the gaze did.
- **Proposed:** In other words, in Experiment 2 both the participant's own action choice and the gaze speeded responses on their own, and there was no significant difference between them. Adding the action choice to the gaze speeded responses further, whereas adding the gaze to the action choice did not do so significantly.
- **Why:** “As much as” claims equality. It also clashed with the Discussion, where the gaze does add to the choice in the combined analysis (8 ms, p = 0.012).

**[x] 9. Too strong: approved and applied 2027-01-02**

- **Now:** their ratings did not depend on whether the gaze then followed their action choice.
- **Proposed:** their ratings did not differ significantly depending on whether the gaze then followed their action choice.
- **Why:** The difference is not significant (p = 0.267), which does not prove that there is none.

**[x] 10. Too strong: approved and applied 2027-01-02**

- **Now:** The caused question changed most across conditions (from 3.88 to 2.18) and the predicted question least (from 3.69 to 2.98), so the caused question responded most to the action manipulation.
- **Proposed:** The caused question changed most across conditions (from 3.88 to 2.18): its change from the consistent to the control condition was significantly larger than that of the controlled (p = 0.019) and the predicted question (p = 0.001; paired t-tests, Bonferroni-corrected). The predicted question changed numerically least (from 3.69 to 2.98), but not significantly less than the controlled question (p = 0.209).
- **Why:** Adds the missing test. Controlled vs. predicted is not significant. Calculated from the CSV; please confirm in JASP.

**[x] 11. Too strong: approved and applied 2027-01-02**

- **Now:** In the action conditions, the gaze did not add to the effect of the action choice, whereas the action choice added to the effect of the gaze.
- **Proposed:** In the action conditions, the action choice added to the effect of the gaze, whereas the gaze did not significantly add to the effect of the action choice.
- **Why:** Same point in the summary of Experiment 2.

### Experiment 3 (`exp3_results_v1.md`)

**[x] 12. Armina's style: approved and applied 2027-01-02**

- **Now:** In addition, the CONS-CONGR condition was 16 ms faster than the INCONS-CONGR condition (p = 0.043, d = 0.18), and the INCONS-INCONGR condition was 22 ms faster than the CONS-INCONGR condition (p = 0.003, d = 0.24) and 29 ms faster than the CTRL-INCONGR condition (p = 0.002, d = 0.32).
- **Proposed:** In addition, the INCONS-INCONGR condition was 29 ms faster than the CTRL-INCONGR condition (p = 0.002, d = 0.32). The comparisons between the two action conditions are reported below by target location.
- **Why:** The 16 ms and 22 ms comparisons are repeated in the next paragraph.

**[x] 13. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** in that case, the effect was even numerically reversed, although not significantly.
- **Proposed:** in that case, the effect was even numerically reversed, although not significantly in milliseconds. When the effect was expressed as Cohen's d, this reversal was significant (M = −0.19, p = 0.030; see the Supplementary materials).
- **Why:** The Discussion uses this result (step two), but it was only in the Supplementary materials.

**[x] 14. Too strong: approved and applied 2027-01-02**

- **Now:** As in the previous experiments, when participants had made no action choice, they agreed most that they had predicted the direction of the gaze movement.
- **Proposed:** As in the previous experiments, when participants had made no action choice, the predicted question received the numerically highest rating.
- **Why:** Predicted and controlled do not differ here (p = 0.382).

**[x] 15. Too strong: approved and applied 2027-01-02**

- **Now:** as in the previous experiments, the caused question was thus the most sensitive to the action manipulation.
- **Proposed:** the change from the consistent to the control condition was significantly larger for the caused than for the predicted question (p = 0.006; paired t-tests, Bonferroni-corrected), whereas the controlled question did not differ significantly from either of them (caused: p = 0.455; predicted: p = 0.054).
- **Why:** In Experiment 3 the caused question is not significantly more sensitive than the controlled question. Calculated from the CSV; please confirm in JASP.

**[x] 16. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** Interestingly, unlike in Experiments 1 and 2, the ratings were related to the gaze-cueing effect in the inconsistent condition (r = −0.29, p = 0.042): participants who rated this condition higher than their own average showed a more reversed gaze-cueing effect there. However, after Bonferroni correction for the three conditions, this correlation was no longer significant (p = 0.126).
- **Proposed:** As in Experiments 1 and 2, the ratings averaged over the three questions were not significantly related to the gaze-cueing effect in any condition after Bonferroni correction (all p ≥ 0.126). When the questions were examined separately, the controlled question was related to the gaze-cueing effect in the inconsistent condition (r = −0.41, p = 0.034, Bonferroni-corrected for the nine tests): participants who reported more control in this condition showed a more strongly reversed effect.
- **Why:** The Discussion interprets the controlled question, which was only in the Supplementary materials. The averaged correlation is not significant after correction, so it no longer stands out as a finding.

### Combined analysis (`cross_exp_results_v1.md`)

**[x] 17. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** targets were discriminated faster in congruent (M = 512 ms) than in incongruent trials (M = 522 ms).
- **Proposed:** targets were discriminated 11 ms faster in congruent (M = 512 ms) than in incongruent trials (M = 522 ms; the difference was calculated from unrounded means).
- **Why:** The Discussion says 11 ms, but a reader who subtracts the rounded means gets 10.

**[x] 18. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** neither the gaze-cueing effect nor the effect of Action Consistency depended on the experiment (Gaze Congruency × Experiment, F(2, 135) = 0.06, p = 0.939;
- **Proposed:** neither the overall gaze-cueing effect (11, 10 and 10 ms in Experiments 1, 2 and 3) nor the effect of Action Consistency differed significantly between the experiments (Gaze Congruency × Experiment, F(2, 135) = 0.06, p = 0.939;
- **Why:** The Discussion gives “11, 10 and 10 ms”, but these numbers were not in any results chapter.

**[x] 19. Too strong: approved and applied 2027-01-02**

- **Now:** the gaze-cueing effect was largest in the consistent condition, smaller in the control condition and absent or reversed in the inconsistent condition (Table 1).
- **Proposed:** the gaze-cueing effect was numerically largest in the consistent condition, followed by the control condition, and was absent in the inconsistent condition (Table 1).
- **Why:** In milliseconds, consistent and control do not differ (p = 0.190). The Discussion already says “numerically” and “absent”.

**[x] 20. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** whereas chosen-only and gazed-only targets did not differ (p = 0.467, d = 0.07).
- **Proposed:** whereas chosen-only and gazed-only targets did not differ (p = 0.467, d = 0.07). The gaze thus speeded responses by a similar amount when it matched the choice (double-cued vs. chosen-only: 8 ms) and when it did not (gazed-only vs. uncued: 9 ms). This pattern is consistent with two separate benefits that add up.
- **Why:** The Discussion's main argument in step two (the two benefits add up) was not stated in the results. Changed 2027-01-02 (user decision): no separate test, because the consistent vs. inconsistent comparison in the main ANOVA (512 vs. 511 ms, p = 1.000) is the same comparison.

**[x] 21. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** so the advantage of acting was present even for targets on neither the chosen nor the gazed-at side.
- **Proposed:** so the advantage of acting was present even for targets on neither the chosen nor the gazed-at side. The length of the random interval before the gaze shift in control trials did not predict reaction times in any experiment (all p ≥ 0.298; see the Supplementary materials).
- **Why:** The Discussion uses this to rule out waiting time, but the chapter never mentioned it.

**[x] 22. Too strong: approved and applied 2027-01-02**

- **Now:** whereas the advantage of gazed-only targets was the same in all three experiments.
- **Proposed:** whereas the advantage of gazed-only targets did not differ significantly between the experiments.
- **Why:** p = 0.492 does not show that the advantage was the same.

**[x] 23. Too strong: approved and applied 2027-01-02**

- **Now:** Third, as in each individual experiment, the caused question was the most sensitive to the action manipulation and the predicted question the least.
- **Proposed:** Third, the caused question was the most sensitive to the action manipulation and the predicted question the least.
- **Why:** True for the combined data, but not significant for every pair in Experiments 2 and 3.

**[x] 24. Armina's style: approved and applied 2027-01-02**

- **Now:** Mann-Whitney U tests gave the same results,
- **Proposed:** Because some of the ratings deviated from normality (see the individual experiments) and the variances of two of the nine conditions differed between the experiments, these comparisons were repeated with Mann-Whitney U tests, which gave the same results,
- **Why:** Armina asked about normality in Experiment 1. The combined chapter did not mention it for the ratings.

**[x] 25. Too strong: approved and applied 2027-01-02**

- **Now:** the gaze-cueing effect was largest when the gaze followed the action choice, smaller when no action choice had been made, and absent or reversed when the gaze contradicted the action choice.
- **Proposed:** the gaze-cueing effect was present when the gaze followed the action choice and when no action choice had been made, and absent when the gaze contradicted the action choice.
- **Why:** Same point in the summary. This is now also the wording of your Conclusion.

### Experiment 1, Supplementary (`exp1_supplementary.md`)

**[x] 26. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** control, r = 0.14, p = 0.373.
- **Proposed:** control, r = 0.14, p = 0.373. The single questions were not related to the gaze-cueing effect in any condition either (all |r| ≤ 0.19, all p ≥ 0.246); for the controlled question in the inconsistent condition, r = 0.08, p = 0.639.
- **Why:** The Discussion says that the relationship in Experiment 3 “was not found in the other two experiments”. This was not reported anywhere. Calculated from the CSV.

### Experiment 2, Supplementary (`exp2_supplementary.md`)

**[x] 27. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** control, r = 0.12, p = 0.430.
- **Proposed:** control, r = 0.12, p = 0.430. The single questions were not related to the gaze-cueing effect in any condition either (all |r| ≤ 0.23, all p ≥ 0.119); for the controlled question in the inconsistent condition, r = −0.06, p = 0.663.
- **Why:** Same point for Experiment 2.

### Experiment 3, Supplementary (`exp3_supplementary.md`)

**[x] 28. Needed for the Discussion: approved and applied 2027-01-02**

- **Now:** For the single questions, this relationship was found for the controlled (r = −0.41, p = 0.004) and predicted questions (r = −0.31, p = 0.033), but not for the caused question (r = −0.03, p = 0.835).
- **Proposed:** For the single questions, this relationship was significant for the controlled question (r = −0.41, p = 0.004; p = 0.034 after Bonferroni correction for the nine tests). For the predicted question, it did not remain significant after correction (r = −0.30, p = 0.033; corrected p = 0.300), and it was not found for the caused question (r = −0.03, p = 0.835).
- **Why:** The single-question tests had no correction for multiple comparisons. The predicted question is not significant with it. Its r is also −0.30, not −0.31 (rounding).

### To confirm in JASP (calculated in Python from the CSV)

Rozalina decided on 2027-01-02 not to run the remaining checks now. If Armina asks for the output, these are the values to expect.

- [ ] **Changes 5, 10, 15:** for each question, compute consistent minus control; paired t-tests between the three new columns, separately per experiment. Uncorrected p (x 3 = value in the text), caused-controlled / caused-predicted / controlled-predicted: Experiment 1: 0.0003 / < 0.0001 / 0.0029; Experiment 2: 0.0063 / 0.0005 / 0.0698; Experiment 3: 0.1515 / 0.0019 / 0.0180.
- [x] **Change 20:** no check needed; the separate test was removed (see above).
- [ ] **Changes 26, 27:** controlled question (relative to own average) with Cohen's d, inconsistent condition: Experiment 1 r = 0.08, p = 0.639; Experiment 2 r = -0.06, p = 0.663.

## 3. Results used in the Discussion (v2)

Checked on 2027-01-02. All results in the Discussion are reported in the results chapters, except:

- The gaze speeded responses by 11 ms overall; 11, 10 and 10 ms in the experiments. Now: Combined, Reaction times. Change 17, 18.
- The random interval does not predict response times. Now: Combined, Supplementary only. Change 21.
- The two benefits add up; 8 ms vs. 9 ms, no extra benefit. Now: The test was missing. Change 20.
- The reversed effect is significant as Cohen's d in Experiment 3. Now: Experiment 3, Supplementary only. Change 13.
- The controlled question is related to gaze cueing in Experiment 3. Now: Experiment 3, Supplementary only. Change 16, 28.
- That relationship is not found in Experiments 1 and 2. Now: Not reported anywhere. Change 26, 27.

## 4. Decisions for Rozalina (no wording proposed yet)

- [x] **A. Experiment 1, Table 1 and Figure 1: the asterisk.** Decided 2027-01-02: it stays for now. The test is Bonferroni-corrected (p = 0.018), which was Armina's main objection in November. Possible question from a reader: the interaction is not significant, and the effect is almost the same size in the control condition (15 vs. 14 ms).
- [x] **B. 85% accuracy cutoff.** Done 2027-01-02. The cutoff was agreed with Armina (procedure_notes.txt). It does not come from a natural gap in the data (Experiment 1: 84.5% excluded, 85.7% included; Experiment 3: 83.9% and 85.1%). Sentence added in Experiment 1.
- [x] **C. 200 ms cutoff.** Done 2027-01-02. The existing sentences stay; evidence added after them in Experiment 1. Counts: 83 correct trials excluded in the three experiments (70 with 0 ms, 3 with 1 to 99 ms, 10 with 100 to 199 ms, out of 22,696); before error removal, 13 of 37 responses between 1 and 199 ms were correct. Not in the text (user decision): with a 100 ms cutoff only 10 more trials would have been kept. Use this if Armina asks.
- [x] **D. Invariant responding.** Done 2027-01-02. The same rule was used in all three experiments (procedure_notes.txt): more than 75% identical responses and a range of 0.5 or less between the condition means. Now written the same way in all three chapters.
- [x] **E. Experiment 3, ANCOVA figure.** Decided 2027-01-02: the figure stays out, because the analysis is only a robustness check. Half a sentence added instead: the control condition was slower among the faster rather than the slower initiators, unlike in Experiments 1 and 2.
- [ ] **F. Experiment 3, Method: the touchscreen.** Your question to Armina about the technical details of the monitor is still in the text.
- [x] **G. Initiation time in the Discussion.** Done 2027-01-02: two sentences added in step one (timing paragraph).
- [x] **H. Gaze on its own after a choice vs. in the control condition.** Done 2027-01-02: one sentence added to the Discussion, step three (9 vs. 15 ms, p = 0.105).

## Open

- Rozalina had one more point to check but did not remember it on 2027-01-02.
