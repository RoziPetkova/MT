# Guidelines for writing the Results sections

These guidelines are drawn from Armina's comments on two earlier versions of the Experiment 1 results (August and November 2026). They apply to every results text: Experiments 2 and 3 and the cross-experiment analysis.

When in doubt, follow the model paper, **Petkova & Janyan (2026)**. Armina repeatedly asked for the tables and reporting to look like the ones there.

## 1. Voice and style

- **Never use "we" or "us."** The thesis has one author. Use the passive voice ("one participant was excluded"). Use "I" only to stress that something is your own thought or decision.
- **Don't explain statistics to the reader.** Avoid sentences such as "Given the absence of a significant interaction, the main effects were interpretable." Report the result and move on.
- **Avoid jargon where a plain word works.** Armina marked these as unclear:
  - "decompose": write "Bonferroni post-hoc comparisons showed…"
  - "collapsed across…": leave it out, or write "averaged over…"
  - "qualified by": write "In addition, the interaction was significant."
  - "within-condition"
  - "item" for the questionnaire: say **"question"** (the caused, controlled and predicted questions)
  - "ipsatized": if a technique is needed, name it once in plain words and say why (see section 4)
  - shorthand such as "consistent — controlled/predicted r = .75"
- **Every sentence must be understandable on its own.** If Armina has to ask "what does this mean?", rewrite it.
- **Exclusions:** call the removal of RT outliers **trimming**. Give a reason for every exclusion criterion (why 2 SD, why 85 %), briefly or with a citation.
- **Excluded trials: give percentages only, never numbers of trials.** If each step's percentage is taken from the trials left after the previous step, say "of the remaining trials", and don't add the steps up: compute the overall percentage of all trials separately.
- **Fast-RT cutoff:** Armina notes that 200 ms isn't impossible, and that the usual cutoff is ≤ 100 ms. If 200 ms is kept, justify it.

## 2. Structure: sections and subsections

- **Keep the section structure clean and consistent.** All headings at the same level should have the same format; use Word heading styles, not bold text or plain paragraphs.
- **Order:** the power analysis goes at the beginning, before the main analyses.
- **Power analysis, pilot style (changed 2027-01-02):** two sentences in the main text: a post-hoc power analysis, with the software, N, the effect size f = 0.20 and the power. Details and the sensitivity analysis (smallest detectable f, observed f, ε; G\*Power option "as in SPSS") go in the supplementary materials. Don't report retrospective power for the observed effects. The combined analysis follows the same style. Settings: `stat_results/gpower_settings_and_results.md`.
- **Never discuss descriptive statistics.** Report them (table), but don't describe them in a separate "Descriptives" part ("the fastest responses were…"). The descriptive table belongs in the ANOVA section, as in the pilot paper.
- **Don't create a subsection for every step.** Armina rejected separate subsections for "Post-hoc comparisons" and "Simple main effects". Post-hoc results go in the same paragraph as the effect they explain.
- **Say each result once.** Don't report the same post-hoc comparisons both in the main paragraph and again in a later subsection.
- **Secondary analyses go to an appendix.** Examples are the correlation matrix of RTs and initiation time. In the text, summarise in one sentence and refer to the appendix.

## 3. Tables and figures

- **Use the table format from Petkova & Janyan (2026):**
  - one cell per condition, containing `M (SD), CI-lower – CI-upper`
  - Action Consistency in the rows, Gaze Congruency in the columns (or the other way round, but always a crossed table)
  - not a long list of one row per condition with many columns
- **The caption goes on the same line as the table number:** "Table 1: Mean RTs, standard deviations (SD) in parentheses, and 95 % confidence intervals (CI) per condition, ms." Use the same punctuation after the number in every caption.
- **Every table in the thesis has a key in its note** saying what the numbers in a cell are, e.g. "*Note.* N = 41. Values are M (SD), 95% CI, in ms." or "Values are Pearson's r." A reader must understand a cell without reading the caption sentence.
- **The table note should make the table self-explanatory.** For example, give the rating scale (1 = "I completely disagree", 7 = "I completely agree") so the reader doesn't have to look for it in the text.
- **Don't make a table for a few numbers.** Armina asked to remove the table of three pairwise comparisons and the ANCOVA summary table; those values go in the text.
- **If a table is shown, don't repeat all of it in the text.** Summarise the most important results.
- **Figures are made in Python, not exported from JASP**, so they all look the same. The script for Experiment 1 is `analysis_outputs/plots/make_exp1_figures.py`; copy it for Experiments 2 and 3. Error bars for repeated-measures means are 95% within-subject CIs, and the caption says so: "Vertical bars denote 95% within-subject confidence intervals (Cousineau, 2005; Morey, 2008)."
- **Add figures where they help.** Armina asked for a figure of the questionnaire ratings by condition, and one showing how the covariate relates to RT in the ANCOVA. Figure captions follow the model paper: "Figure 1: … Vertical bars denote 95 % CI."
- **Numbering runs through the whole thesis (2027-01-02):** Figure 1 is the trial timeline (`_01.5`); Experiment 1: Figures 2–4, Tables 1–2; Experiment 2: Figures 5–7, Tables 3–4; Experiment 3: Figures 8–9, Tables 5–6; combined analysis: Figures 10–11, Table 7. Supplementary materials: Figures S1–S3; Tables S1–S2, S3–S4, S5–S6, S7–S9. When a table or figure is added or removed, renumber everything after it, including the mentions in the text.

## 4. Reporting statistics

- **Bonferroni correction for all post-hoc comparisons.** Say so once. Don't write "p_bonf" or "p_Bonferroni": the reader already knows.
- **Greenhouse–Geisser correction on all effects with more than two levels**, including interactions, whether or not Mauchly's test is significant. Report the corrected df. This is Armina's comment #11 and the rule for all three experiments.
  - In the assumption checks, write only one sentence: "The Greenhouse-Geisser correction was applied to all effects with more than two levels."
  - Don't report Mauchly's test or ε there (Armina's #147: "report everywhere the greenhouse correction without mentioning anything"). ε appears only where it is an input, e.g. in the G*Power analysis.
  - A 2-level factor has no sphericity: say so once ("Sphericity is not defined for Gaze Congruency, which has only two levels"), so the reader doesn't wonder why it has no correction.
- **Transformations:** a reader may ask why RTs were not log- or inverse-transformed. Answer it in one clause, e.g. "the RTs did not deviate from normality, so no transformation was applied".
- **Number format follows the pilot paper:**
  - leading zeros (p = 0.014, ηp² = 0.118, r = 0.35)
  - corrected df with two decimals, e.g. F(1.45, 58.15); a df that rounds to a whole number is written as one, e.g. F(2, 77.90)
- **Exact values, not thresholds.** Write "p = 0.012", not "p < 0.05" or "p > 0.05". The exception is very small p-values: "p < 0.001".
- **Post-hoc comparisons are reported as in the pilot paper:** the two means, the difference in ms, *p* and Cohen's *d*, e.g. "control (M = 529 ms) was 20 ms slower than consistent (M = 508 ms; p = 0.018, Cohen's d = 0.23)". Report Cohen's d as a positive value and give the direction in words, as in the pilot. JASP's sign depends on its own condition order and will often contradict the sentence. Give no CI for the difference: CIs belong in the descriptive tables. For non-significant comparisons, give only the means, *p* and *d*, without the difference (pilot: "There was no difference between consistent and inconsistent conditions (p = 0.776)"). Never give a bare number without saying what it is.
- **Round milliseconds to whole numbers** in the text and in the tables (e.g. "M = 529 ms"), following the style of the pilot paper. This is not an explicit comment from Armina. Round from the unrounded values, not from already-rounded ones.
- **Always give means, not only differences.** When two conditions are compared, give both means (e.g. "consistent, M = 508.5 ms, vs. control, M = 528.7 ms").
- **Be consistent about what you present.** If the analysis is run on means, present means. If it's run on difference scores, present differences. Don't mix the two, and don't always use ΔM.
- **Every CI must be clear about what it is a CI of.** If it isn't needed, as with post-hoc differences, leave it out.
- **Give the SD wherever you give a mean or a cutoff**, e.g. "cutoff = 701 ms (group M = 523 ms, SD = 89 ms)".
- **Explain every symbol once in words**, e.g. "the correlation among the repeated measures (ρ)" or "ε, the Greenhouse–Geisser estimate". Explain each value you enter in a power analysis, and say why it was used for the main effects and the interaction.
- **Interaction post-hocs: Bonferroni over all pairs of cells**, not JASP's "conditional comparisons" (correction within each level only). Armina rejected the conditional approach. In JASP, leave the conditional post-hoc table switched off, and say in the text "corrected for all pairs of the nine conditions".
- **No simple main effects after a non-significant interaction.** If simple effects or other extra comparisons are run, the p-level must be adjusted (Bonferroni). Effects that are only significant without adjustment must not be reported as significant.
- **Assumptions for every ANOVA**, including the questionnaire ANOVA:
  - Report normality, e.g. Shapiro–Wilk.
  - For Likert ratings, say why a parametric ANOVA was used rather than a non-parametric test. A reader will ask.
- **Covariates:**
  - Explain why the covariate is in the model (Armina asked why initiation time and not something else).
  - Keep the reason short and focused. For initiation time, the main idea is that it reflects the prediction of the movement start. Don't list many possible processes (intention formation, motor readiness, …): that can't be analysed or interpreted.
  - Armina suggests discussing that the main effect of Action Consistency may mean that this prediction "works" better in the consistent condition.
  - If the covariate is centered, center it everywhere it's used and explain why in one plain sentence. Centering is required in an ANCOVA with within-subject factors: otherwise the within-subject effects are estimated for a covariate value of 0 (e.g., an initiation time of 0 ms) and change depending on centering. Cite Schneider, Avivi-Reich & Mozuraitis (2015, p. 7) and Kraemer & Blasey (2004).
  - Comment on what the ANCOVA changes compared with the ANOVA, e.g. "removing a possible confound slightly strengthened the effects".
- **Leave out results you can't explain clearly.** If a result can't be put in plain words, it belongs in the appendix or nowhere.

## 5. Project-wide rules (from the thesis, not only Armina's comments)

- **Spelling: American English** throughout the thesis (analyzed, centered, color, behavior, -ize). Quotations and reference titles keep their original spelling.
- **Factor names:** always **Gaze Congruency** and **Action Consistency** (capitalized). Don't switch to "gaze cueing", "action-outcome consistency", "Gaze" or "Action". Action–outcome consistency (AOC) is the concept from the Introduction. The gaze-cueing effect (GCE) is the effect, not the factor.

- The experiments differ in **range of motion** (keypress → mouse click → touchscreen tap). Never call this "movement modality", and never call Experiment 3 "pointing".
- **The gaze-cueing effect is not a measure of sense of agency.** Don't call it "implicit SoA". The only SoA measure is the questionnaire ratings.
- **Every number must be checked against the JASP file or the data**, not copied from an earlier draft.
