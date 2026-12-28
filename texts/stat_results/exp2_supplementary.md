# Experiment 2: Supplementary materials

## Power analysis

<!-- TO RUN IN G*POWER: everything marked XXX. Same procedure as Exp1 (ANOVA: Repeated measures, within factors; the interaction with 3 measurements as a proxy for its 2 df). Inputs from analysis_exp2.jasp: N = 48, alpha = 0.05, power = 0.80, epsilon = 0.644 (Action Consistency) and 0.951 (interaction). rho: estimate it the same way as Horea did for Exp1 (I could not reproduce Horea's rho values for the main effects from the Exp1 data). The observed f and partial eta-squared values are from the JASP file and are final. -->

Retrospective power and sensitivity analyses were conducted in G\*Power 3.1.9.6 (Faul et al., 2007) for the main effects and the interaction of the 2 × 3 repeated-measures design, as in Experiment 1. Effect sizes for retrospective power (Cohen's f) were derived from the observed partial eta-squared values using $f = \sqrt{\eta_{p}^{2}/\left( 1 - \eta_{p}^{2} \right)}$. The following parameters were used: $N = 48$, $\alpha = 0.05$, and the correlation between a participant's reaction times in the different conditions (ρ), estimated from the data ($\rho$ = XXX for Gaze Congruency, XXX for Action Consistency and XXX for the interaction). The Greenhouse-Geisser epsilon (ε), also estimated from the data, was entered as the nonsphericity correction ($\varepsilon = 0.644$ for Action Consistency and $\varepsilon = 0.951$ for the interaction).

The sensitivity analysis for the Gaze Congruency main effect (2 measurements, $N = 48$, $\alpha = 0.05$, power = 0.80, $\rho$ = XXX, $\varepsilon = 1$) showed that the smallest detectable effect was $f$ = XXX. The observed effect was considerably larger ($f = 0.608$, $\eta_{p}^{2} = 0.270$), for which retrospective power was XXX.

For Action Consistency (3 measurements, $N = 48$, $\alpha = 0.05$, power = 0.80, $\rho$ = XXX, $\varepsilon = 0.644$), the smallest detectable effect was $f$ = XXX. The observed effect was considerably larger ($f = 0.532$, $\eta_{p}^{2} = 0.220$), for which retrospective power was XXX.

For the Gaze Congruency × Action Consistency interaction (3 measurements as a proxy for the 2-df interaction, $N = 48$, $\alpha = 0.05$, power = 0.80, $\rho$ = XXX, $\varepsilon = 0.951$), the smallest detectable effect was $f$ = XXX. The observed interaction effect was $f = 0.509$ ($\eta_{p}^{2} = 0.206$), for which retrospective power was XXX.

Retrospective power values are reported as supplementary information only. The primary basis for interpretation remains the effect sizes reported in the main text.

## Normality of reaction times and ratings

Figure S1 shows normal Q-Q plots for the mean reaction times in the six conditions and for the ratings of the three sense-of-agency questions in the three action conditions. Points that lie close to the line indicate a normal distribution. The reaction times followed the line closely in most conditions; where they deviated (CONS-CONGR, INCONS-INCONGR and CTRL-INCONGR), the deviation was mainly in the lower tail, where the fastest participants' mean RTs lay above the line. A repeated-measures ANOVA on log-transformed reaction times gave the same pattern of results as the untransformed ANOVA: Gaze Congruency, F(1, 47) = 15.38, p \< 0.001; Action Consistency, F(1.38, 64.71) = 13.23, p \< 0.001; interaction, F(1.92, 90.10) = 14.13, p \< 0.001. The ratings deviated from the line only in the control condition, mainly because many participants used the lowest point of the scale there.

![](exp2_v1_media/media/fig_s1_qq_plots.png)

Figure S1: Normal Q-Q plots of the mean reaction times (top two rows) and the sense-of-agency ratings (bottom three rows) in each action condition, with the Shapiro-Wilk test for each distribution.

## Gaze-cueing effect as Cohen's d

The gaze-cueing effect was also computed for each participant and action condition as Cohen's d: the difference between the mean reaction times in incongruent and congruent trials, divided by the pooled standard deviation of that participant's trials in the two conditions. This expresses each participant's effect relative to their own trial-to-trial variability. A repeated-measures ANOVA on d across the three action conditions corresponds to the Gaze Congruency × Action Consistency interaction. As in the analysis in milliseconds, it was significant, F(1.81, 85.20) = 16.36, p \< 0.001, $\eta_{p}^{2}$ = 0.258, and the pattern was the same: the effect was largest in the consistent condition (M = 0.29), smaller in the control condition (M = 0.12) and reversed in the inconsistent condition (M = −0.13). With the same correction (Bonferroni for the three conditions), the only difference from the analysis in milliseconds was that the effect in the consistent condition was also larger than in the control condition (p = 0.027; in milliseconds p = 0.112).

## Correlations between reaction times and initiation time

Pearson correlations were computed between the six condition-level reaction times and the mean action initiation time (Table S1). The reaction times were strongly correlated across all conditions, reflecting stable individual differences in response speed. Unlike in Experiment 1, initiation time correlated significantly with the reaction times in all six conditions: participants who took longer to click also responded more slowly to the target.

Table S1: Pearson correlations between condition-level reaction times and mean action initiation time.

| Variable | 1 | 2 | 3 | 4 | 5 | 6 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 1. Consistent – Congruent | — | | | | | |
| 2. Inconsistent – Congruent | 0.93\*\*\* | — | | | | |
| 3. Control – Congruent | 0.86\*\*\* | 0.88\*\*\* | — | | | |
| 4. Consistent – Incongruent | 0.94\*\*\* | 0.96\*\*\* | 0.88\*\*\* | — | | |
| 5. Inconsistent – Incongruent | 0.95\*\*\* | 0.90\*\*\* | 0.86\*\*\* | 0.93\*\*\* | — | |
| 6. Control – Incongruent | 0.90\*\*\* | 0.91\*\*\* | 0.95\*\*\* | 0.90\*\*\* | 0.87\*\*\* | — |
| 7. Initiation time | 0.50\*\*\* | 0.54\*\*\* | 0.65\*\*\* | 0.51\*\*\* | 0.55\*\*\* | 0.65\*\*\* |

*Note.* N = 48. Values are Pearson's r. \*\*\* p < 0.001. In the control condition, no direction-selection response was made; the interval before the gaze shift was a randomly generated delay (350–550 ms) rather than an initiation time.

## Correlations between the sense-of-agency questions

As in Experiment 1, the ratings of the three questions were correlated within each action condition (Table S2), after each participant's rating on a question was expressed relative to their own average rating on that question across the three conditions. The correlations therefore show whether participants who rated a condition above their own average on one question also did so on the others.

Unlike in Experiment 1, all three questions were significantly correlated in all three conditions, including the control condition. The controlled and predicted questions were the most strongly correlated in every condition, and the caused and predicted questions the least.

Table S2: Pearson correlations between the three sense-of-agency questions within each action condition.

| Questions | Consistent | Inconsistent | Control |
|:---|:---:|:---:|:---:|
| Caused – Controlled | 0.58\*\*\* | 0.47\*\*\* | 0.52\*\*\* |
| Caused – Predicted | 0.50\*\*\* | 0.44\*\* | 0.40\*\* |
| Controlled – Predicted | 0.64\*\*\* | 0.71\*\*\* | 0.60\*\*\* |

*Note.* N = 48. Values are Pearson's r, computed on ratings expressed relative to each participant's own average rating on that question. \*\* p < 0.01, \*\*\* p < 0.001.

## Relationship between the sense-of-agency ratings and the gaze-cueing effect

As in Experiment 1, it was examined whether participants who reported a stronger sense of agency in a condition also showed a larger gaze-cueing effect in that condition. For each participant and condition, the three ratings were averaged (after the same correction for individual scale use as above), and the gaze-cueing effect was standardized as Cohen's d. The two measures were not related in any condition: consistent, r = 0.16, p = 0.288; inconsistent, r = −0.18, p = 0.219; control, r = 0.12, p = 0.430.
