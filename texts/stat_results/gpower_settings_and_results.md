# G\*Power: settings and results

All power analyses for the three experiments and the combined analysis, in G\*Power 3.1.9.6.

- **Part A, post-hoc power (as in the pilot):** in the main text of Experiments 1 to 3 and of the combined analysis.
- **Part B, sensitivity:** in the Supplementary materials of all four chapters.

# Part A: Post-hoc power, as in the pilot

| Field in G\*Power | Value |
|---|---|
| Test family | F tests |
| Statistical test | Experiments: ANOVA: Repeated measures, within factors. Combined: ANOVA: Repeated measures, within-between interaction |
| Type of power analysis | Post hoc: Compute achieved power |
| Options → effect size specification | as in G\*Power 3.0 (the default) |
| Effect size f | 0.20 |
| α err prob | 0.05 |
| Number of groups | Experiments: 1. Combined: 3 |
| Number of measurements | 6 (the six conditions) |
| Corr among rep measures | 0.5 |
| Nonsphericity correction ε | 1 |

| Experiment | Total sample size | Power |
|---|---|---|
| 1 (keypress) | 41 | 0.94 |
| 2 (mouse click) | 48 | 0.97 |
| 3 (touchscreen tap) | 49 | 0.98 |
| Combined | 138 | > 0.99 (G\*Power: 0.99999) |

All four values were confirmed in G\*Power on 2027-01-02. Experiment 1 had the same value (0.942) in the August 2026 version. The pilot's value (0.91 for f = 0.25, 24 participants) is reproduced with these settings, so they are probably the ones used there.

**Check the option before each run:** if "as in SPSS" is still selected, the power comes out too low (for example 0.967 instead of > 0.99 for the combined analysis).

**Limits:** this analysis treats the six conditions as one factor, so it says nothing specific about the interaction of Gaze Congruency and Action Consistency. Its f is not on the same scale as the observed f from JASP, so the two must not be compared.

# Part B: Sensitivity analyses

Run in G\*Power on 2027-01-02.

A sensitivity analysis shows the smallest effect that could be detected with the given sample size, α and power.

## Settings that are the same in every test

| Field in G\*Power | Value |
|---|---|
| Test family | F tests |
| Type of power analysis | Sensitivity: Compute required effect size |
| Options → effect size specification | as in SPSS |
| α err prob | 0.05 |
| Power (1 − β err prob) | 0.80 |
| Corr among rep measures | not used with the option "as in SPSS"; where the field is shown, it stays at the default (0.5) |

## Single experiments

Statistical test: **ANOVA: Repeated measures, within factors**. Number of groups: **1**.

| Experiment | Effect | Total sample size | Number of measurements | Nonsphericity correction ε | Smallest detectable f | Observed f | Observed ηp² | Observed effect |
|---|---|---|---|---|---|---|---|---|
| 1 (keypress) | Gaze Congruency | 41 | 2 | 1 | 0.45 | 0.60 | 0.263 | larger |
| 1 (keypress) | Action Consistency | 41 | 3 | 0.727 | 0.40 | 0.37 | 0.118 | slightly smaller |
| 1 (keypress) | Interaction | 41 | 3 | 0.992 | 0.35 | 0.17 | 0.027 | considerably smaller |
| 2 (mouse click) | Gaze Congruency | 48 | 2 | 1 | 0.42 | 0.61 | 0.270 | larger |
| 2 (mouse click) | Action Consistency | 48 | 3 | 0.644 | 0.38 | 0.53 | 0.220 | larger |
| 2 (mouse click) | Interaction | 48 | 3 | 0.951 | 0.33 | 0.51 | 0.206 | larger |
| 3 (touchscreen tap) | Gaze Congruency | 49 | 2 | 1 | 0.41 | 0.53 | 0.222 | larger |
| 3 (touchscreen tap) | Action Consistency | 49 | 3 | 0.744 | 0.36 | 0.29 | 0.076 | smaller |
| 3 (touchscreen tap) | Interaction | 49 | 3 | 0.857 | 0.34 | 0.53 | 0.219 | larger |

"Interaction" is Gaze Congruency × Action Consistency.

## Combined analysis

Statistical test: **ANOVA: Repeated measures, within-between interaction**. Number of groups: **3** (the three experiments).

| Effect | Total sample size | Number of measurements | Nonsphericity correction ε | Smallest detectable f | Observed f | Observed ηp² | Observed effect |
|---|---|---|---|---|---|---|---|
| Gaze Congruency × Action Consistency × Experiment (ms) | 138 | 3 | 0.941 | 0.22 | 0.19 | 0.033 | slightly smaller |
| Action Consistency × Experiment (gaze-cueing effect as Cohen's d) | 138 | 3 | 0.918 | 0.22 | 0.22 | 0.046 | about the same |

## Where the numbers come from

- **Sample size:** the final sample of each experiment, after exclusions.
- **Number of measurements:** the number of levels of the factor: 2 for Gaze Congruency, 3 for Action Consistency.
- **Nonsphericity correction ε:** the Greenhouse-Geisser estimate for that effect in the JASP ANOVA. It is 1 for Gaze Congruency, because a factor with two levels has no sphericity.
- **Observed f:** calculated from the partial eta-squared in JASP: f = √(ηp² / (1 − ηp²)).

## Questions that may come up

**Why "as in SPSS" if the analysis was done in JASP?**
JASP and SPSS calculate partial eta-squared in the same way. By default, G\*Power uses another definition of f, which also depends on the correlation between the measures. That f cannot be compared with an f calculated from partial eta-squared. With "as in SPSS", both values are on the same scale.

**Why 3 measurements for the interaction, when there are 6 conditions?**
This G\*Power test has no option for two within-subject factors. Gaze Congruency has only two levels, so the interaction is the same test as comparing the gaze-cueing effect (incongruent minus congruent) between the three action conditions. That gives 3 measurements. The same applies to the three-way interaction in the combined analysis.

**Why a power of 0.80?**
It is the usual convention (Cohen, 1988).

**What is the difference between Part A and Part B?**
In the post-hoc analysis (Part A, as in the pilot), the effect size is entered and the power is calculated. In the sensitivity analysis (Part B), the power is entered and the smallest detectable effect is calculated.

**Why did the values for Experiment 1 change?**
The earlier values (0.11, 0.12 and 0.10) were calculated with G\*Power's default definition of f, so they could not be compared with the observed effects.

## What the results mean

- **Gaze Congruency** was larger than the smallest detectable effect in all three experiments.
- **Experiment 2:** all observed effects were larger.
- **Experiment 1, interaction:** the experiment could only detect a fairly large interaction. The non-significant result (p = 0.341) is therefore not evidence that there was no interaction.
- **Action Consistency in Experiments 1 and 3** was below the smallest detectable effect, but still significant (p = 0.014 and p = 0.034). This is possible: an effect of that size is found with less than 80% power.
- **Three-way interaction in ms** (p = 0.061): a smaller difference between the experiments could have been missed.
