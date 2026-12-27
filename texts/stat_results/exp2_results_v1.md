# Experiment 2

## Method

Experiment 2 followed the general methodology and procedure described in the General Method (Section 4.1) and differed from Experiment 1 only in the direction-selection response: instead of pressing a keyboard button, participants indicated their directional choice with a mouse click.

In Experiment 2, in active trials, the mouse cursor became visible on the screen together with the fixation symbol, positioned just below it. In contrast, it remained hidden throughout control trials. In the active conditions participants selected the gaze direction they wished to induce by moving the cursor into one of the two rectangles and clicking; the direction was scored according to which rectangle contained the cursor at the moment of the click. Clicks falling outside both rectangles were not registered and had no effect, such that only a click inside one of the two rectangles ended the response window. Only the click itself was recorded; the path of the cursor was not. Unlike Experiment 1, due to the nature of the direction-selection action, hand usage was not counterbalanced between tasks.
## Results and Discussion

### Participants and data exclusion

The initial sample consisted of 61 participants. Thirteen participants were excluded. One participant was excluded because of a technical issue during data collection and was not present in the dataset. Four participants were excluded because their accuracy in the main experimental phase was below 85%. Seven other participants were excluded based on predefined questionnaire data-quality criteria; as in Experiment 1, the criterion was invariant responding, defined as 75% or more identical responses combined with a low condition-level response range, and was treated as evidence of non-engaged or automated responding (Meade & Craig, 2012). One further participant was excluded because their overall mean reaction time (715 ms) exceeded the group mean by more than 2 standard deviations (group *M* = 519 ms, *SD* = 95 ms; cutoff = 709 ms), the same criterion as in Experiment 1 and the pilot study (Petkova & Janyan, 2026). This left a final sample of 48 participants ($M_{age}$ = 22.83, *SD* = 7.79, 10 male, 38 female).

At the trial level, 3.88% of trials were error trials and were removed. Of the remaining trials, 0.54% (coming from 14 participants) had reaction times below 200 ms and were excluded, using the same cutoff as in all three experiments (see Experiment 1). Finally, 4.40% of the remaining trials were trimmed as reaction-time outliers, defined, as in the pilot study, as RTs deviating by more than 2 *SD* from the participant's mean in that condition. In total, 8.60% of all trials were excluded.

### Power analysis

<!-- TO RUN IN G*POWER before final: sensitivity values (the XXX below). Use the same procedure and the same way of estimating rho as Horea did for Exp1 (N = 48; epsilon = 0.644 for Action Consistency and 0.951 for the interaction, from analysis_exp2.jasp). I could not reproduce Horea's rho for the main effects from the Exp1 data, so I did not fill in my own values. The observed f values are computed from the JASP partial eta-squared and are final. -->

A sensitivity analysis conducted in G\*Power 3.1.9.6 (Faul et al., 2007) indicated that with the final sample size (48 participants, α = 0.05, power = 0.80) the experiment could detect effects of f = XXX for Gaze Congruency, f = XXX for Action Consistency, and f = XXX for their interaction. All observed effects were larger (f = 0.61, 0.53, and 0.51, respectively). Details of the analysis are reported in the Supplementary materials.

### Assumption checks

Shapiro-Wilk tests on the reaction times in each of the six conditions showed small but significant deviations from normality in three conditions (congruent–consistent, incongruent–inconsistent and incongruent–control; W = 0.941–0.947, p = 0.017–0.030), but not in the other three (all W ≥ 0.959, all p ≥ 0.089; see also the Q-Q plots in Figure S1 in the Supplementary materials). A repeated-measures ANOVA on log-transformed reaction times gave the same pattern of significant and non-significant results, so the untransformed reaction times are reported. After the exclusion of the participant with an extreme overall mean RT (\> 2 *SD*), no univariate outliers remained in the final sample (all |z| \< 3.29). The Greenhouse-Geisser correction was applied to all effects with more than two levels. Sphericity is not defined for Gaze Congruency, which has only two levels.

### Reaction times

Reaction times were analyzed with a 2 (Gaze Congruency: congruent vs. incongruent) × 3 (Action Consistency: consistent, inconsistent, control) repeated-measures ANOVA. Condition-level means, standard deviations, and 95% confidence intervals are reported in Table 1. The gaze-cueing effect, computed per participant as the reaction time in incongruent minus congruent trials, was 28 ms (*SD* = 33) in the consistent, −11 ms (*SD* = 40) in the inconsistent, and 13 ms (*SD* = 33) in the control condition.

Table 1: Mean RTs, standard deviations (SD) in parentheses, and 95% confidence intervals (CI) per condition, ms.

| Action Consistency | Gaze Congruency: Congruent | Gaze Congruency: Incongruent |
|:---|:---:|:---:|
| Consistent | 495 (90), 469–522 | 523 (95), 496–551 |
| Inconsistent | 511 (87), 485–536 | 500 (93), 473–527 |
| Control | 523 (99), 494–552 | 536 (107), 505–567 |

*Note.* N = 48. Values are M (SD), 95% CI, in ms, rounded to the nearest millisecond.

The ANOVA obtained a significant main effect of Gaze Congruency, F(1, 47) = 17.37, p \< 0.001, $\eta_{p}^{2}$ = 0.270: target discrimination was faster in congruent (M = 510 ms) than in incongruent trials (M = 520 ms). As in Experiment 1, this replicates the standard gaze-cueing effect. The main effect of Action Consistency was also significant, F(1.29, 60.56) = 13.28, p \< 0.001, $\eta_{p}^{2}$ = 0.220. Bonferroni post-hoc comparisons showed that the control condition (M = 530 ms) was 20 ms slower than the consistent condition (M = 509 ms; p = 0.004, Cohen's d = 0.21) and 25 ms slower than the inconsistent condition (M = 505 ms; p \< 0.001, d = 0.26), whereas the consistent and inconsistent conditions did not differ (p = 0.349, d = 0.04). Responses were thus faster whenever the participant had chosen a direction before the gaze shift, whether or not the gaze then followed the choice.

Unlike in Experiment 1, the Gaze Congruency × Action Consistency interaction was significant, F(1.90, 89.38) = 12.17, p \< 0.001, $\eta_{p}^{2}$ = 0.206 (Figure 1). Bonferroni post-hoc comparisons of the interaction (corrected for all pairs of the six conditions) showed a reliable gaze-cueing effect only in the consistent condition, where congruent targets (M = 495 ms) were detected 28 ms faster than incongruent targets (M = 523 ms; p \< 0.001, d = 0.29). In the inconsistent condition, the effect was numerically reversed (congruent M = 511 ms, incongruent M = 500 ms; p = 1.000, d = 0.11), and in the control condition it did not reach significance (congruent M = 523 ms, incongruent M = 536 ms; p = 0.158, d = 0.13).

The interaction can also be read across the action conditions. Among congruent trials, responses in the consistent condition (M = 495 ms) were 15 ms faster than in the inconsistent condition (M = 511 ms; p = 0.039, d = 0.16) and 28 ms faster than in the control condition (M = 523 ms; p = 0.006, d = 0.29), while the inconsistent and control conditions did not differ (p = 0.973, d = 0.13). Among incongruent trials, the order changed: responses in the inconsistent condition (M = 500 ms) were 23 ms faster than in the consistent condition (M = 523 ms; p \< 0.001, d = 0.25) and 36 ms faster than in the control condition (M = 536 ms; p \< 0.001, d = 0.38), while the consistent and control conditions did not differ (p = 0.842, d = 0.14). In both cases, the fastest condition was the one in which the target appeared on the side the participant had chosen. In other words, in Experiment 2 the participant's own choice and the gaze direction both influenced where attention was directed: when the gaze followed the choice, the two pointed to the same side and the gaze-cueing effect was large, whereas when the gaze contradicted the choice, the advantage for the gazed-at side disappeared.

![](exp2_v1_media/media/fig1_rt_gaze_action.png)

Figure 1: Mean reaction times by gaze congruency and action consistency. Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008).

### Reaction times controlling for initiation time (ANCOVA)

As in Experiment 1, a repeated-measures ANCOVA was conducted with each participant's mean initiation time (M = 649 ms, SD = 246 ms) as a covariate, because initiation time reflects the prediction of the movement start and preceded the gaze shift and the target. Initiation time was again centered (each participant's value minus the sample mean), so that the effects of Gaze Congruency and Action Consistency refer to a participant with an average initiation time rather than to an initiation time of 0 ms (Kraemer & Blasey, 2004; Schneider et al., 2015).

Controlling for initiation time did not change the pattern of results. The main effect of Gaze Congruency remained significant, F(1, 46) = 17.94, p \< 0.001, $\eta_{p}^{2}$ = 0.281, and so did the main effect of Action Consistency, F(1.36, 62.64) = 16.29, p \< 0.001, $\eta_{p}^{2}$ = 0.262, and the Gaze Congruency × Action Consistency interaction, F(1.90, 87.46) = 11.92, p \< 0.001, $\eta_{p}^{2}$ = 0.206. Removing this possible confound slightly strengthened the Action Consistency effect ($\eta_{p}^{2}$ = 0.262 vs. 0.220 in the ANOVA) and left the interaction unchanged. The interaction is therefore not explained by differences in how long participants took to make their direction selection.

As in Experiment 1, the Action Consistency × initiation time interaction was significant, F(1.36, 62.64) = 11.65, p \< 0.001, $\eta_{p}^{2}$ = 0.202, which violates the assumption of homogeneous regression slopes: the effect of Action Consistency depended on initiation time (Figure 2). When the participants were split at the median initiation time (623 ms), the control condition was 38 ms slower than the consistent condition among the slower initiators (586 vs. 548 ms), but only 3 ms slower among the faster initiators (473 vs. 470 ms). As in Experiment 1, the interval before the gaze shift in the control condition was a randomly generated delay rather than an initiation time, so the ANCOVA is reported as a robustness check and the main conclusions are based on the ANOVA. Unlike in Experiment 1, where it correlated only with the reaction times in the control conditions, initiation time correlated positively with the reaction times in all six conditions (r = 0.50–0.65, all p \< 0.001): participants who took longer to click also responded more slowly to the target (Table S1 in the Supplementary materials).

![](exp2_v1_media/media/fig2_ancova_median_split.png)

Figure 2: Mean reaction time (averaged over gaze congruency) by action consistency for participants with faster and slower initiation times (median split at 623 ms; n = 24 and 24). The split is used for illustration only; the ANCOVA treated initiation time as a continuous covariate. Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008).

### Explicit sense of agency

The three sense-of-agency questions (caused, controlled, predicted) were rated on the same 7-point Likert scale as in Experiment 1 (1 = \"I completely disagree\", 7 = \"I completely agree\") and analyzed with a 3 (Question: caused, controlled, predicted) × 3 (Action Consistency: consistent, inconsistent, control) repeated-measures ANOVA. Means, standard deviations, and 95% confidence intervals are reported in Table 2 and Figure 3. Shapiro-Wilk tests showed that the ratings deviated from normality in the three control conditions (all p ≤ 0.034), but not in the six conditions with an action (all p ≥ 0.131; see also the Q-Q plots in Figure S1 in the Supplementary materials). The analysis was therefore repeated with non-parametric tests (Friedman tests: Action Consistency, χ²(2) = 23.28, p \< 0.001; Question, χ²(2) = 26.48, p \< 0.001; and Bonferroni-corrected Wilcoxon signed-rank tests for all comparisons), which yielded the same pattern of significant and non-significant results, with two exceptions. First, the caused question was rated significantly higher than the controlled question in the non-parametric test (p = 0.004), but not in the ANOVA post-hoc comparison (p = 0.285). Second, the predicted question was rated significantly higher in the consistent than in the control condition in the ANOVA post-hoc comparison (p = 0.018), but not in the non-parametric test (p = 0.072). The parametric results are reported below. The Greenhouse-Geisser correction was applied to all effects.

Table 2: Mean ratings, standard deviations (SD) in parentheses, and 95% confidence intervals (CI) for the three sense-of-agency questions by action consistency.

| Question | Consistent | Inconsistent | Control |
|:---|:---:|:---:|:---:|
| Caused | 3.88 (1.59), 3.41–4.34 | 3.76 (1.53), 3.31–4.20 | 2.18 (1.07), 1.87–2.49 |
| Controlled | 3.32 (1.35), 2.92–3.71 | 3.07 (1.27), 2.70–3.44 | 2.30 (1.33), 1.91–2.69 |
| Predicted | 3.69 (1.14), 3.36–4.02 | 3.40 (1.04), 3.10–3.70 | 2.98 (1.24), 2.62–3.34 |

*Note.* N = 48. Values are M (SD), 95% CI. Ratings were made on a 7-point Likert scale (1 = "I completely disagree", 7 = "I completely agree").

![](exp2_v1_media/media/fig3_soa_ratings.png)

Figure 3: Mean ratings by question and action consistency. Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008).

The ANOVA revealed a significant main effect of Action Consistency, F(1.73, 81.10) = 30.57, p \< 0.001, $\eta_{p}^{2}$ = 0.394, and a significant main effect of Question, F(1.64, 77.01) = 3.52, p = 0.043, $\eta_{p}^{2}$ = 0.070. In addition, the Action Consistency × Question interaction was significant, F(2.18, 102.31) = 11.14, p \< 0.001, $\eta_{p}^{2}$ = 0.192.

Bonferroni post-hoc comparisons showed that the ratings in the consistent condition (M = 3.63) were 1.14 points higher than in the control condition (M = 2.49; p \< 0.001, Cohen's d = 0.88), and the ratings in the inconsistent condition (M = 3.41) were 0.92 points higher than in the control condition (p \< 0.001, d = 0.71). Unlike in Experiment 1, the consistent and inconsistent conditions did not differ (p = 0.267, d = 0.17). Participants thus reported more agency when they had made a choice than when they had not, but, unlike in Experiment 1, their ratings did not depend on whether the gaze then followed their choice.

For the main effect of Question, Bonferroni post-hoc comparisons showed that the predicted question (M = 3.36) was rated 0.46 points higher than the controlled question (M = 2.89; p = 0.007, d = 0.35). The caused question (M = 3.27) did not differ significantly from either the controlled (p = 0.285, d = 0.29) or the predicted question (p = 1.000, d = 0.07).

Bonferroni post-hoc comparisons of the interaction (corrected for all pairs of the nine conditions) showed that, in the consistent and inconsistent conditions, the three questions did not differ from one another (all p ≥ 0.136). In the control condition, the predicted question (M = 2.98) was rated higher than both the caused question (M = 2.18; p \< 0.001, d = 0.62) and the controlled question (M = 2.30; p = 0.048, d = 0.52), while the caused and controlled questions did not differ (p = 1.000, d = 0.09). As in Experiment 1, when participants had made no choice, they agreed most that they had predicted the direction of the gaze movement.

Within each question, the ratings for the caused and controlled questions were higher in both action conditions than in the control condition (all p \< 0.001), whereas the consistent and inconsistent conditions did not differ (caused: p = 1.000, d = 0.09; controlled: p = 1.000, d = 0.19). For the predicted question, only the consistent condition (M = 3.69) was rated higher than the control condition (M = 2.98; p = 0.018, d = 0.55); the inconsistent condition (M = 3.40) differed from neither the control (p = 0.460, d = 0.32) nor the consistent condition (p = 1.000, d = 0.22).

Taken together, all three questions distinguished the action conditions from the control condition, but none of them distinguished the consistent from the inconsistent condition. The caused question changed most across conditions (from 3.88 to 2.18) and the predicted question least (from 3.69 to 2.98). Correlations between the questions, and between the ratings and the gaze-cueing effect, are reported in the Supplementary materials.


In summary, Experiment 2 replicated the standard gaze-cueing effect and the main effect of Action Consistency: responses were faster when the participant had chosen a direction than when no choice had been made. Unlike in Experiment 1, the two factors interacted. The gaze-cueing effect was reliable only when the gaze followed the participant's choice; when the gaze contradicted the choice, the advantage for the gazed-at side disappeared and was numerically reversed. This interaction remained when initiation time was controlled. The explicit sense-of-agency ratings were higher in both action conditions than in the control condition, but, unlike in Experiment 1, they did not distinguish between the consistent and inconsistent conditions.
