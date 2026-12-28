# Experiment 3: Supplementary materials

## Power analysis

<!-- TO RUN IN G*POWER: everything marked XXX. Same procedure as Exp1 and Exp2 (ANOVA: Repeated measures, within factors; the interaction with 3 measurements as a proxy for its 2 df). Inputs from analysis_exp3.jasp: N = 49, alpha = 0.05, power = 0.80, epsilon = 0.744 (Action Consistency) and 0.857 (interaction). rho by Horea's method (analysis_outputs/checks/power_rt.py): 0.901 (Gaze Congruency), 0.889 (Action Consistency), 0.895 (interaction). The observed f and partial eta-squared values are from the JASP file and are final. -->

Retrospective power and sensitivity analyses were conducted in G\*Power 3.1.9.6 (Faul et al., 2007) for the main effects and the interaction of the 2 × 3 repeated-measures design, as in Experiments 1 and 2. Effect sizes for retrospective power (Cohen's f) were derived from the observed partial eta-squared values using $f = \sqrt{\eta_{p}^{2}/\left( 1 - \eta_{p}^{2} \right)}$. The following parameters were used: $N = 49$, $\alpha = 0.05$, and the correlation between a participant's reaction times in the different conditions (ρ), estimated from the data ($\rho$ = XXX for Gaze Congruency, XXX for Action Consistency and XXX for the interaction). The Greenhouse-Geisser epsilon (ε), also estimated from the data, was entered as the nonsphericity correction ($\varepsilon = 0.744$ for Action Consistency and $\varepsilon = 0.857$ for the interaction).

The sensitivity analysis for the Gaze Congruency main effect (2 measurements, $N = 49$, $\alpha = 0.05$, power = 0.80, $\rho$ = XXX, $\varepsilon = 1$) showed that the smallest detectable effect was $f$ = XXX. The observed effect was considerably larger ($f = 0.535$, $\eta_{p}^{2} = 0.222$), for which retrospective power was XXX.

For Action Consistency (3 measurements, $N = 49$, $\alpha = 0.05$, power = 0.80, $\rho$ = XXX, $\varepsilon = 0.744$), the smallest detectable effect was $f$ = XXX. The observed effect was larger ($f = 0.288$, $\eta_{p}^{2} = 0.076$), for which retrospective power was XXX.

For the Gaze Congruency × Action Consistency interaction (3 measurements as a proxy for the 2-df interaction, $N = 49$, $\alpha = 0.05$, power = 0.80, $\rho$ = XXX, $\varepsilon = 0.857$), the smallest detectable effect was $f$ = XXX. The observed interaction effect was $f = 0.529$ ($\eta_{p}^{2} = 0.219$), for which retrospective power was XXX.

Retrospective power values are reported as supplementary information only. The primary basis for interpretation remains the effect sizes reported in the main text.

## Normality of reaction times and ratings

Figure S1 shows normal Q-Q plots for the mean reaction times in the six conditions and for the ratings of the three sense-of-agency questions in the three action conditions. Points that lie close to the line indicate a normal distribution. The reaction times followed the line closely in most conditions; where they deviated significantly (CONS-CONGR, INCONS-INCONGR and CTRL-INCONGR), the deviation was mainly in the lower tail, where the fastest participants' mean RTs lay above the line, with a slight S-shape in the middle. A repeated-measures ANOVA on log-transformed reaction times gave the same pattern of results as the untransformed ANOVA: Gaze Congruency, F(1, 48) = 12.98, p \< 0.001; Action Consistency, F(1.50, 72.02) = 5.24, p = 0.014; interaction, F(1.76, 84.63) = 15.67, p \< 0.001. The ratings deviated from the line in the three control conditions, mainly because many participants used the lowest point of the scale there, and in the caused and controlled questions of the inconsistent condition, where a few participants gave much higher ratings than the rest.

![](exp3_v1_media/media/fig_s1_qq_plots.png)

Figure S1: Normal Q-Q plots of the mean reaction times (top two rows) and the sense-of-agency ratings (bottom three rows) in each action condition, with the Shapiro-Wilk test for each distribution.

## Gaze-cueing effect as Cohen's d

The gaze-cueing effect was also computed for each participant and action condition as Cohen's d: the difference between the mean reaction times in incongruent and congruent trials, divided by the pooled standard deviation of that participant's trials in the two conditions. This expresses each participant's effect relative to their own trial-to-trial variability. A repeated-measures ANOVA on d across the three action conditions corresponds to the Gaze Congruency × Action Consistency interaction. As in the analysis in milliseconds, it was significant, F(1.68, 80.75) = 18.39, p \< 0.001, $\eta_{p}^{2}$ = 0.277, and the pattern was the same: the effect was positive in the consistent (M = 0.29) and control conditions (M = 0.18) and reversed in the inconsistent condition (M = −0.19). With the same correction (Bonferroni for the three conditions), the only difference from the analysis in milliseconds was that the reversed effect in the inconsistent condition was significant (p = 0.030; in milliseconds p = 0.169).

## Correlations between reaction times and initiation time

Pearson correlations were computed between the six condition-level reaction times and the mean action initiation time (Table S1). The reaction times were strongly correlated across all conditions, reflecting stable individual differences in response speed. As in Experiment 2, and unlike in Experiment 1, initiation time correlated significantly with the reaction times in all six conditions: participants who took longer to tap also responded more slowly to the target.

Table S1: Pearson correlations between condition-level reaction times and mean action initiation time.

| Variable | 1 | 2 | 3 | 4 | 5 | 6 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 1. Consistent – Congruent | — | | | | | |
| 2. Inconsistent – Congruent | 0.92\*\*\* | — | | | | |
| 3. Control – Congruent | 0.88\*\*\* | 0.84\*\*\* | — | | | |
| 4. Consistent – Incongruent | 0.94\*\*\* | 0.92\*\*\* | 0.87\*\*\* | — | | |
| 5. Inconsistent – Incongruent | 0.95\*\*\* | 0.88\*\*\* | 0.88\*\*\* | 0.92\*\*\* | — | |
| 6. Control – Incongruent | 0.88\*\*\* | 0.86\*\*\* | 0.93\*\*\* | 0.89\*\*\* | 0.86\*\*\* | — |
| 7. Initiation time | 0.65\*\*\* | 0.63\*\*\* | 0.51\*\*\* | 0.63\*\*\* | 0.69\*\*\* | 0.53\*\*\* |

*Note.* N = 49. Values are Pearson's r. \*\*\* p < 0.001. In the control condition, no direction-selection response was made; the interval before the gaze shift was a randomly generated delay (350–550 ms) rather than an initiation time.

## Covariate interactions in the ANCOVA

Two terms of the ANCOVA violated the assumption of homogeneous regression slopes. For Action Consistency × initiation time, a median split on initiation time (575 ms; n = 25 and 24) showed that the control condition was slower than the consistent and inconsistent conditions among the faster initiators (487 vs. 465 and 462 ms), but not among the slower initiators (569 vs. 571 and 569 ms). For Gaze Congruency × initiation time, the gaze-cueing effect in milliseconds, averaged over the action conditions, was larger in participants with longer initiation times (r = 0.29, p = 0.040). This relationship was not found when the gaze-cueing effect was computed on log-transformed reaction times (r = 0.22, p = 0.137) or as Cohen's d (r = 0.15, p = 0.289), or when each participant's overall reaction time was controlled (partial r = 0.14, p = 0.347). Because participants with longer initiation times also responded more slowly overall (r = 0.64), the larger effect in milliseconds most likely reflects their slower responses rather than a stronger effect of the gaze.

## Correlations between the sense-of-agency questions

As in the previous experiments, the ratings of the three questions were correlated within each action condition (Table S2), after each participant's rating on a question was expressed relative to their own average rating on that question across the three conditions. The correlations therefore show whether participants who rated a condition above their own average on one question also did so on the others.

As in Experiment 2, all three questions were significantly correlated in all three conditions. The correlations were strongest in the consistent condition (r = 0.69–0.84). In the inconsistent and control conditions, the caused and predicted questions were the least strongly correlated (r = 0.28 and 0.31).

Table S2: Pearson correlations between the three sense-of-agency questions within each action condition.

| Questions | Consistent | Inconsistent | Control |
|:---|:---:|:---:|:---:|
| Caused – Controlled | 0.84\*\*\* | 0.44\*\* | 0.70\*\*\* |
| Caused – Predicted | 0.79\*\*\* | 0.28\* | 0.31\* |
| Controlled – Predicted | 0.69\*\*\* | 0.61\*\*\* | 0.48\*\*\* |

*Note.* N = 49. Values are Pearson's r, computed on ratings expressed relative to each participant's own average rating on that question. \* p < 0.05, \*\* p < 0.01, \*\*\* p < 0.001.

## Relationship between the sense-of-agency ratings and the gaze-cueing effect

As in the previous experiments, it was examined whether participants who reported a stronger sense of agency in a condition also showed a larger gaze-cueing effect in that condition. For each participant and condition, the three ratings were averaged (after the same correction for individual scale use as above), and the gaze-cueing effect was standardized as Cohen's d. The two measures were not related in the consistent (r = 0.09, p = 0.523) or the control condition (r = 0.02, p = 0.878). Unlike in Experiments 1 and 2, they were negatively related in the inconsistent condition (r = −0.29, p = 0.042; p = 0.126 after Bonferroni correction for the three conditions): participants who rated the inconsistent condition higher than their own average showed a more reversed gaze-cueing effect there, that is, relatively faster responses to targets on the side they had chosen than on the side the face looked at. For the single questions, this relationship was found for the controlled (r = −0.41, p = 0.004) and predicted questions (r = −0.31, p = 0.033), but not for the caused question (r = −0.03, p = 0.835). The negative correlation in the inconsistent condition was similar when the gaze-cueing effect was computed in milliseconds (r = −0.26, p = 0.072) or on log-transformed reaction times (r = −0.28, p = 0.051), and when rank correlations were used (Spearman's ρ = −0.33, p = 0.020).
