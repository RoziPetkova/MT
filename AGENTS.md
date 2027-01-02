# AGENTS.md — Master's Thesis: Gaze Cueing & Sense of Agency

Read this before doing any work in this repo. It's written for any AI coding/writing agent
(Claude Code, Cursor, Codex, etc.) picking up this project cold, on any machine.

**Supersedes `archive/CONTEXT.md`** (moved out of the root 2026-12-26) — that file is outdated (predates most of the pipeline work
below) and should not be trusted for current status. It may still contain useful historical
detail on E-Prime column meanings / subject-ID mapping quirks if you need to go back to raw data.

## Who's working on this, and how

Researcher (referred to as "Roz" in old filenames) is a Cognitive Science master's student,
supervised by Armina. Comfortable with rANOVA, ANCOVA, JASP, Python/pandas. Runs a full pipeline:
E-Prime → Python (pandas) → JASP for stats.

**Working-style rules — read before editing anything:**
- **Verify every number against the actual source (JASP file or CSV), never from memory or by
  assuming a prior write-up is still correct.** This project has a long history of catching real
  numeric/logical errors this way (stale descriptive tables, wrong post-hoc pairs, Holm-vs-Bonferroni
  mismatches, mislabeled effect sizes). Treat every number in a results file as unverified until
  cross-checked.
- **Don't unilaterally "harmonize" things across experiments.** If asked to make pipelines/results
  consistent, that's scoped to what's functionally necessary (e.g. exclusion thresholds, stats
  method) — NOT license to also unify cosmetic/structural differences that legitimately differ per
  experiment (e.g. Exp2/3 have a mouse/touch-specific column Exp1's keypress design doesn't need).
  Ask before extending "make X consistent" beyond what was literally named.
- **When editing prose the user has drafted/pasted, don't restructure sentences unless asked.** If
  told to "just add the numbers," add them as bracketed insertions into the existing sentence —
  don't rewrite, reorder, or add new explanatory clauses. Flag any typo fixes made along the way
  rather than silently bundling them in.
- **Citations:** verify any citation is real before treating it as usable (a fabricated citation was
  caught once this project). When adding a new citation from a web search, say so explicitly and
  recommend the user verify exact volume/page/author details in Zotero before citing — don't present
  search-result summaries as confirmed bibliographic facts.
- Zotero + Better BibTeX + pandoc is the citation pipeline for the markdown write-up (see below) —
  don't suggest abandoning Zotero.

## Project structure

Root: `C:\Users\Kaloyan Zdravkov\Desktop\Congitive Science\MasterThesis\GC + agency\`
Git remote: `github.com/RoziPetkova/MT` (branch `main`). Repo history was rebuilt once (2026-07-17)
to strip oversized files — `.gitignore` excludes recordings, raw E-Prime merge exports (`.edat2`,
`.emrg*`, `Untitled.txt`), and raw pipeline checkpoints. **These exist ONLY on the original local
machine, with no other backup** — if working from a different machine, raw data may not be present.

Each experiment folder (`experiment1/`, `experiment2/`, `experiment3/`) has a Python pipeline
(`data_processing*/exp_data/pipeline.ipynb` + a parallel `questions/pipeline.ipynb`) that produces
a canonical `jasp/analysis.csv` and a `.jasp` file with the actual ANOVA/ANCOVA/correlation
analyses. `analysis_outputs/` holds the cross-experiment combined JASP files and CSVs
(`mixed_anova_all_experiments.jasp/csv` for RT, `Q-data_mixed_anova_all_experiments.jasp/csv` for
questionnaire data).

## The design, in brief

Gaze-cueing paradigm crossed with an action-outcome-consistency manipulation, to test whether
sense of agency (SoA) modulates the gaze-cueing effect. Two factors: **Gaze Congruency**
(congruent/incongruent — does the target appear where the gaze pointed) × **Action Consistency**
(consistent/inconsistent/control — did the gaze end up matching the participant's own chosen
direction). Explicit SoA measured via 3 post-trial Likert items (caused/controlled/predicted,
Bulgarian). Implicit SoA proxy = the gaze-congruency RT effect itself, standardized per subject as
Cohen's *d* per condition. Three experiments differ only in the direction-selection response
modality: **Exp1 = keypress, Exp2 = mouse click, Exp3 = touchscreen tap.**

**Writing rule (user, 2026-12-01):** "implicit SoA proxy" above describes how the *d* variable is
used in the analysis. It is not a claim the thesis text may make. Never present the gaze-cueing
effect (RT, or its *d*) as an implicit measure or indicator of SoA in the write-up. At most, mention
vaguely that it may reflect agency-related processes. The only SoA measure is the explicit Likert
ratings.

**Spelling rule (user, 2026-12-26):** the whole thesis uses **American English** (analyzed, centered,
color, behavior, -ize/-ization, judgment, labeled). It was chosen because it required the fewest changes:
a count across the chapters found American forms in the majority. Quotations and reference titles keep
their original spelling.

**Factor names (user, 2026-12-26):** in the results, the two RT factors are always **Gaze Congruency**
and **Action Consistency** (capitalized as factor names). Action–outcome consistency (AOC) is the concept
introduced in the Introduction. Don't switch between "gaze cueing", "action-outcome consistency",
"Gaze" and "Action" for the factors. "Gaze-cueing effect" (GCE) is the effect, not the factor.

**Table notes (user, 2026-12-26):** every table in the thesis has a key in its note saying what the
numbers in a cell are, e.g. "*Note.* N = 41. Values are M (SD), 95% CI, in ms."

Results sections also follow `texts/guidelines_results_writing.md` (Armina's reporting rules).

Exp2's direction-selection response is a **single discrete mouse click**, hit-tested against two
static zones at click time — there is no continuous cursor-trajectory data in the export, despite
the "richer/continuous movement" framing used in some theoretical discussion (that framing is about
click *initiation time* being a more extended, richer-sampled measure than a keypress, not about
having actual trajectory data).

## Current final N's (verify against `jasp/analysis.csv` row count if in doubt — these have moved before)

- **Exp1: 41** (not 40 — an earlier pipeline run excluded a subject for borderline RT-outlier status;
  a later re-run's trimming shifted slightly and that subject was retained; 41 is current and
  matches both `analysis.csv` and the written-up text)
- **Exp2: 48**
- **Exp3: 49**
- **Combined cross-experiment N: 138**

Questions-pipeline N's are larger and NOT the analysis-relevant number (accuracy exclusion was
removed from the questions pipeline since exp_data already filters those subjects out via merge).

## Statistical methodology — current, settled decisions

- **Post-hoc correction: Bonferroni, everywhere.** (An earlier phase of this project briefly used
  Holm — if you see a memory or old note saying "Holm, not Bonferroni," that has been **explicitly
  superseded**; a full pass was done across all four results files converting every post-hoc p-value
  to the `bonferroni` column of the corresponding JASP table. Bonferroni is also what the RT sections
  always used, so this made things consistent.)
- **Greenhouse-Geisser correction on every within-subject term with df > 1**, including interactions
  — not just 3-level main effects. Check Mauchly on interaction rows too.
- Composite explicit-SoA score = **unweighted mean** of the three ipsatized items per condition
  (justified via PCA showing single-component loading).
- **Ipsatization = within-person mean-centering only** (subtract each participant's own mean across
  their conditions), NOT dividing by personal SD. Cite Cattell (1944), Hicks (1970); a related
  "within-person centering across experiments" claim should cite Rudnev (2021) — NOT any
  "Villa et al." citation, which was fabricated in an earlier draft and removed.
- Individual-experiment regressions of composite-on-*d* are mathematically redundant with the
  equivalent correlation (one predictor = same test) — don't double-report both. Only the
  combined/cross-experiment regression (Experiment entered as an additional factor) is a genuinely
  different test worth reporting separately from its correlation.
- ANCOVA covariate = `mean_initiation_time`, computed from **action trials only** (consistent +
  inconsistent; excludes control, since control's "pre-gaze interval" is an externally-imposed
  random delay, not a real behavioral initiation measure) — same for all 3 experiments, one
  covariate, no per-experiment asymmetry. Centered (grand-mean, not within-person) before entry
  purely so lower-order effects are evaluated at a realistic covariate value, not zero — cite
  Aiken & West (1991) and/or Kraemer & Blasey (2004) for this, not a within-person-centering
  citation (that's a different technique, see ipsatization above).
- A significant Factor × covariate interaction in an ANCOVA = a homogeneity-of-regression-slopes
  violation, i.e. a caveat on that model's validity — not a substantive finding. Both Exp1 and Exp2
  show this for the Action × initiation-time term; text should flag it as a likely artefact (control
  condition's "initiation time" isn't measuring the same construct as active trials) rather than
  interpret it theoretically.
- Naive per-cell CIs are invalid for repeated-measures data (ignore shared-subject structure); use
  paired-difference CIs from post-hoc tests, or JASP's Morey-corrected within-subject CI option.

## Write-up status (as of this session)

**Experiment 1 (2026-12-26):** the current chapter is `texts/stat_results/exp1_results_v1.2.md` (Method + Results
and Discussion, rewritten to Armina's rules; in the build as Section 4.2), with `exp1_supplementary.md` beside it.
The old `_02.1.exp1_full.md` is archived in `texts/archive/` — don't edit it.

**Experiment 2 (2026-12-27):** v1 chapter `texts/stat_results/exp2_results_v1.md` (+ `exp2_supplementary.md`,
figures from `analysis_outputs/plots/make_exp2_figures.py`), built from the RAW draft and checked against JASP/CSV; in the
build as Section 4.3. The old `_02.2.exp2_full_RAW.md` is archived in `texts/archive/`. G*Power sensitivity values still
open (marked XXX).

**Experiment 3 and cross-experiment (2026-12-28):** `texts/stat_results/exp3_results_v1.md` (+ supplementary; Section 4.4) and
`texts/stat_results/cross_exp_results_v1.md` (+ supplementary; Section 4.5), checked against JASP/CSV. Exp3 RAW archived; the `_02.4.*_RAW.md`
cross-experiment drafts are superseded by the new chapter and are in `texts/archive/` (since 2027-01-02). Status and open items: `texts/0.thesis_knowledge_base.md` §2 (Current files) and §6 (What is left to do).

**General Discussion (2027-01-02):** current draft `texts/_03.1.general_discussion_v2.md` (+ Conclusion) with summary `texts/general_discussion_v2_summary.md`;
the older v1, the plan and the early RT discussion draft are archived (`texts/archive/_03.1.general_discussion_v1.md`,
`texts/archive/_03.0.general_discussion_PLAN.md`, `texts/archive/_03.1.general_discussion_RT_RAW.md`). The analysis plan
`1.analysis_plan.md` is also in `texts/archive/`. Not yet in the build. Status, structure and open points: `texts/0.thesis_knowledge_base.md` §9 (General Discussion v2).

The current results chapters (`texts/stat_results/exp1_results_v1.2.md`, `exp2_results_v1.md`, `exp3_results_v1.md`,
`cross_exp_results_v1.md`) and their supplementaries (`exp1_supplementary.md`, `exp2_supplementary.md`,
`exp3_supplementary.md`, `cross_exp_supplementary.md`) have been checked number by number against their
JASP/CSV sources and had every discrepancy found fixed.
Treat them as currently accurate, but **any future edit should still be re-verified against
source** rather than assumed correct indefinitely — this is a living document, not a one-time
guarantee. Files in `texts/archive` are old. Never take numbers or claims from them.

The results chapters report only results, with short plain-language explanations.
Theoretical interpretation belongs in `texts/_03.1.general_discussion_v2.md`. Ideas that
are not used there are in `texts/0.thesis_knowledge_base.md`, section 8. Before using one of those ideas, check in
the corpus that each cited paper says what the idea claims.

`texts/2.structure.md` is the authoritative thesis outline (chapter/section numbering) — read it
before restructuring any write-up content.

## Literature & citation checking

- `texts/0.thesis_knowledge_base.md` maps every draft to its thesis section, summarizes the argument and the
  results, and lists open issues and suspect citations. Read it first when working on the write-up.
- `literature/_corpus/` is a searchable full-text corpus of the Zotero library (see `literature/README.md`).
  **Before asserting what a paper says, search it** (`python literature/search_corpus.py --key <author> "<terms>"`)
  and quote the passage with its PDF page. Never describe a paper's content from memory.
- `literature/_corpus/citation_report.md` (from `check_citations.py`) lists every in-text citation in the drafts with
  its corpus status. A MISSING or YEAR? citation is unverified until the user confirms it in Zotero.
- `_corpus/` is git-ignored and regenerated from the local Zotero library (`python literature/build_corpus.py`).
- The full check procedure (verify citations, scan for other sources, citation plan) is the `lit-check` skill
  in `.claude/skills/lit-check/SKILL.md`. Other agents without skill support should follow that file directly.
- "Where to use which paper" reminders live in `texts/0.thesis_knowledge_base.md` §5 (Citation map),
  not in a separate tag file. Zotero `MT_` tags are the user's topic tags; don't duplicate them.

## JASP file extraction — pitfalls if you script against `.jasp` files directly

`.jasp` files are zip archives: `analyses.json` has the analysis list/options,
`resources/{id}/jaspResults.json` has cached results (readable via Python `zipfile` + `json`).
- **Always look up table columns by name** (`colNames`/`rowNames` lists), never by fixed position —
  position-based extraction has produced silently-wrong output before (impossible eta-squared
  values, F=0.000).
- **`JaspExtraOptions_N_Encoded` factor-level codes are NOT consistent across different analyses or
  files**, even within the same thesis. Before trusting any decode of which code means "consistent"
  vs. "inconsistent" vs. "control" (or which experiment number), verify empirically against a table
  with a known expected direction (e.g. consistent > inconsistent > control ordering) — don't assume
  the same mapping carries over from a different JASP file.
- I (an AI agent) can read/rename cached JASP analyses but cannot run JASP's own R computation
  engine to produce new results from scratch — new analyses have to be run in the JASP GUI by the
  user, or recomputed directly from the flat CSV in Python/pandas/scipy (generally the safer
  ground-truth method anyway for correlations, t-tests, and descriptives).
