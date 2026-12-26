### Participants and data exclusion

The initial sample consisted of 55 participants. Fourteen participants were excluded. Three participants were excluded because of technical issues during data collection and were not present in the dataset. Eight participants were excluded because their accuracy in the main experimental phase was below 85%. Two other participants were excluded based on predefined questionnaire data-quality criteria; the criterion used was invariant responding, defined as low response variance or 75% or more identical responses combined with a low condition-level response range, and was treated as evidence of non-engaged or automated responding (Meade & Craig, 2012). One further participant was excluded because their overall mean reaction time (747 ms) exceeded the group mean by more than 2 standard deviations (group *M* = 523 ms, *SD* = 89 ms; cutoff = 701 ms). This 2 *SD* criterion was the same as in the pilot study (Petkova & Janyan, 2026). This left a final sample of 41 participants ($M_{age}$ = 22.54, *SD* = 5.68, 9 male, 32 female).

At the trial level, 5.85% of trials were error trials and were removed. Of the remaining trials, 0.20% (all coming from six participants) had reaction times below 200 ms and were excluded as implausible for this task. The cutoff was set after inspecting the reaction-time distributions of all three experiments, in which 200 ms emerged as the obvious lower border; the same cutoff was therefore used in all three experiments. Finally, 4.74% of the remaining trials were trimmed as reaction-time outliers, defined, as in the pilot study, as RTs deviating by more than 2 *SD* from the participant's mean in that condition. In total, 10.5% of all trials were excluded.

### Power analysis

A sensitivity analysis conducted in G\*Power 3.1.9.6 (Faul et al., 2007) indicated that with the final sample size (41 participants, α = 0.05, power = 0.80) the experiment could detect even small effects: f = 0.11 for Gaze Congruency, f = 0.12 for Action Consistency, and f = 0.10 for their interaction. All observed effects were larger (f = 0.60, 0.37, and 0.17, respectively). Details of the analysis are reported in the Supplementary materials.

### Assumption checks

Before the main analyses, the assumptions of the repeated-measures ANOVA were checked. Shapiro-Wilk tests on the reaction times in each of the six conditions indicated no significant deviation from normality (all $W \geq 0.963$, all $p \geq 0.203$), and visual inspection of Q-Q plots supported this conclusion; the reaction times were therefore analyzed without transformation (e.g., logarithmic). After the exclusion of the participant with an extreme overall mean RT (\> 2 *SD*), no univariate outliers remained in the final sample (all $\mid z \mid < 3.29$). The Greenhouse-Geisser correction was applied to all effects with more than two levels. Sphericity is not defined for Gaze Congruency, which has only two levels.

### Reaction times

Reaction times were analyzed with a 2 (Gaze Congruency: congruent vs. incongruent) × 3 (Action Consistency: consistent, inconsistent, control) repeated-measures ANOVA. Condition-level means, standard deviations, and 95% confidence intervals are reported in Table 1. The gaze-cueing effect, computed per participant as ${RT}_{incongruent} - {RT}_{congruent}$, is reported in Table 2.

Table 1: Mean RTs, standard deviations (SD) in parentheses, and 95% confidence intervals (CI) per condition, ms.

| Action Consistency | Gaze Congruency: Congruent | Gaze Congruency: Incongruent |
|:---|:---:|:---:|
| Consistent | 501 (85), 474–528 | 516 (83), 490–542 |
| Inconsistent | 512 (89), 484–540 | 517 (80), 491–542 |
| Control | 522 (99), 490–553 | 536 (89), 508–564 |

*Note.* N = 41. Values are M (SD), 95% CI, in ms, rounded to the nearest millisecond.

Table 2: Gaze-cueing effect (GCE), standard deviations (SD) in parentheses, and 95% confidence intervals (CI) by action consistency, ms.

| Action Consistency | GCE |
|:---|:---:|
| Consistent | 15 (28), 6–24 |
| Inconsistent | 5 (34), −6 to 16 |
| Control | 14 (39), 2–26 |

*Note.* N = 41. Values are M (SD), 95% CI, in ms, rounded to the nearest millisecond. The gaze-cueing effect was computed per participant as $RT_{\text{incongruent}} - RT_{\text{congruent}}$. Positive values indicate slower responses in incongruent than in congruent trials.

The ANOVA obtained a significant main effect of Gaze Congruency, F(1, 40) = 14.25, p \< 0.001, $\eta_{p}^{2}$ = 0.263, which suggests that target discrimination was faster in congruent (M = 511 ms) than in incongruent trials (M = 523 ms). The main effect of Action Consistency was also significant, F(1.45, 58.15) = 5.38, p = 0.014, $\eta_{p}^{2}$ = 0.118. Bonferroni post-hoc comparisons showed that the control condition (M = 529 ms) was 20 ms slower than the consistent condition (M = 508 ms; p = 0.018, Cohen's d = 0.23). The inconsistent condition (M = 514 ms) did not differ significantly from either the control (p = 0.183, d = 0.17) or the consistent condition (p = 0.481, d = 0.07). The Gaze Congruency × Action Consistency interaction was not significant, F(1.98, 79.38) = 1.09, p = 0.341, $\eta_{p}^{2}$ = 0.027 (Figure 1), indicating that the gaze-cueing effect did not differ significantly across the Action Consistency conditions.

![](exp1_v1.2_media/media/fig1_rt_gaze_action.png)

Figure 1: Mean reaction times by gaze congruency and action consistency. Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008).

### Reaction times controlling for initiation time (ANCOVA)

Initiation time, the interval between the onset of the face and the participant's direction-selection response, reflects the prediction of the movement start. Because this timing preceded the gaze shift and the target, it could affect the subsequent reaction times. A repeated-measures ANCOVA was therefore conducted with each participant's mean initiation time as a covariate. Initiation time was centered (each participant's value minus the sample mean), as required for an ANCOVA with within-subject factors (Schneider et al., 2015): otherwise, the effects of Gaze Congruency and Action Consistency would be estimated for an initiation time of 0 ms, which is impossible; after centering, they refer to a participant with an average initiation time (Kraemer & Blasey, 2004).

The main effect of Gaze Congruency remained significant, $F\left( 1,39 \right) = 13.91$, $p < 0.001$, $\eta_{p}^{2} = 0.263$, and so did the main effect of Action Consistency, $F\left( 1.55,60.33 \right) = 6.22$, $p = 0.007$, $\eta_{p}^{2} = 0.137$. The Gaze Congruency × Action Consistency interaction remained non-significant, $F\left( 2,77.90 \right) = 1.12$, $p = 0.330$, $\eta_{p}^{2} = 0.028$. Controlling for initiation time thus removed a possible confound and slightly strengthened the Action Consistency effect ($\eta_{p}^{2}$ = 0.137 vs. 0.118 in the ANOVA), without revealing a modulation of the gaze-cueing effect by Action Consistency.

The Action Consistency × initiation time interaction was significant, $F\left( 1.55,60.33 \right) = 7.24$, $p = 0.003$, $\eta_{p}^{2} = 0.157$: the effect of Action Consistency depended on initiation time (Figure 2). When the participants were split at the median initiation time (423 ms), the control condition was 25 ms slower than the consistent condition among the slower initiators (565 vs. 540 ms), but only 16 ms slower among the faster initiators (494 vs. 478 ms). This violates the assumption of homogeneous regression slopes. In the control condition, however, no direction-selection response was made, and the interval before the gaze shift was a randomly generated delay rather than an initiation time. The ANCOVA is therefore reported as a robustness check, and the main conclusions are based on the ANOVA. Correlations between initiation time and the condition-level reaction times are reported in the Supplementary materials.

![](exp1_v1.2_media/media/fig2_ancova_median_split.png)

Figure 2: Mean reaction time (averaged over gaze congruency) by action consistency for participants with faster and slower initiation times (median split at 423 ms; n = 21 and 20). The split is used for illustration only; the ANCOVA treated initiation time as a continuous covariate. Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008).

### Explicit sense of agency

The three questions measuring explicit sense of agency (caused, controlled, predicted) were rated on a 7-point Likert scale (1 = \"I completely disagree\", 7 = \"I completely agree\"). The ratings were analyzed with a 3 (Question: caused, controlled, predicted) × 3 (Action Consistency: consistent, inconsistent, control) repeated-measures ANOVA. Means, standard deviations, and 95% confidence intervals are reported in Table 3 and Figure 3. Shapiro-Wilk tests showed that the ratings deviated from normality in eight of the nine conditions. The analysis was therefore repeated with non-parametric tests (Friedman tests: Action Consistency, χ²(2) = 60.01, p \< 0.001; Question, χ²(2) = 27.55, p \< 0.001; and Bonferroni-corrected Wilcoxon signed-rank tests for all comparisons), which yielded the same pattern of significant and non-significant results. The parametric results are reported below. The Greenhouse-Geisser correction was applied to all effects.

Table 3: Mean ratings, standard deviations (SD) in parentheses, and 95% confidence intervals (CI) for the three sense-of-agency questions by action consistency.

| Question | Consistent | Inconsistent | Control |
|:---|:---:|:---:|:---:|
| Caused | 5.70 (1.20), 5.32–6.08 | 4.45 (1.94), 3.84–5.06 | 1.74 (1.08), 1.40–2.08 |
| Controlled | 4.39 (1.76), 3.83–4.95 | 2.40 (1.34), 1.98–2.82 | 1.52 (0.88), 1.24–1.80 |
| Predicted | 4.84 (1.47), 4.38–5.30 | 2.75 (1.38), 2.31–3.19 | 2.60 (1.29), 2.19–3.01 |

*Note.* N = 41. Values are M (SD), 95% CI. Ratings were made on a 7-point Likert scale (1 = "I completely disagree", 7 = "I completely agree").

![](exp1_v1.2_media/media/fig3_soa_ratings.png)

Figure 3: Mean ratings by question and action consistency. Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008).

The ANOVA revealed a significant main effect of Action Consistency, $F\left( 1.84,73.74 \right) = 82.56$, $p < 0.001$, $\eta_{p}^{2} = 0.674$, and a significant main effect of Question, $F\left( 1.70,68.10 \right) = 20.61$, $p < 0.001$, $\eta_{p}^{2} = 0.340$. In addition, the Action Consistency × Question interaction was significant, $F\left( 2.32,92.86 \right) = 26.26$, $p < 0.001$, $\eta_{p}^{2} = 0.396$.

Bonferroni post-hoc comparisons showed that the ratings were highest in the consistent condition (M = 4.98): 1.78 points higher than in the inconsistent condition (M = 3.20; p \< 0.001, Cohen's d = 1.26) and 3.02 points higher than in the control condition (M = 1.95; p \< 0.001, d = 2.15). Ratings in the inconsistent condition were also 1.25 points higher than in the control condition (p \< 0.001, d = 0.89).

The interaction was examined with Bonferroni-corrected comparisons between the three questions within each action condition, and between the three action conditions within each question. In the consistent and inconsistent conditions, the caused question was rated highest: higher than the predicted question (consistent: M = 5.70 vs. 4.84, p = 0.004, d = 0.61; inconsistent: M = 4.45 vs. 2.75, p \< 0.001, d = 1.22) and higher than the controlled question (consistent: M = 5.70 vs. 4.39, p \< 0.001, d = 0.93; inconsistent: M = 4.45 vs. 2.40, p \< 0.001, d = 1.46). The predicted and controlled questions did not differ significantly (consistent: p = 0.105, d = 0.32; inconsistent: p = 0.095, d = 0.25). In the control condition, the pattern reversed: the predicted question (M = 2.60) was rated higher than both the caused question (M = 1.74; p \< 0.001, d = 0.61) and the controlled question (M = 1.52; p \< 0.001, d = 0.76), while the caused and controlled questions did not differ significantly (p = 0.120, d = 0.15).

Within each question, the ratings for the caused and controlled questions differed significantly between all three action conditions (all p \< 0.001). For the predicted question, the consistent condition differed significantly from both the inconsistent and the control condition (both p \< 0.001), whereas the inconsistent (M = 2.75) and control conditions (M = 2.60) did not differ (p = 1.000, d = 0.10).
