"""Ratings checks for one experiment: Shapiro-Wilk per cell, Friedman (factor means averaged over the other factor),
paired t-tests and Wilcoxon with Bonferroni (x3 main effects, x36 interaction), flags t/Wilcoxon mismatches.
Reproduces the Exp1 chapter exactly (chi2 = 60.01 / 27.55; p = 0.051 vs 0.021). Usage: python q_checks.py <analysis.csv>"""
import pandas as pd, numpy as np, sys, itertools
from scipy import stats
d = pd.read_csv(sys.argv[1]); n = len(d)
A = ['consistent','inconsistent','control']; Q = ['caused','control','predict']
col = lambda a,q: f'{a}_{q}'
print('N', n)
# normality
for a in A:
    for q in Q:
        W,p = stats.shapiro(d[col(a,q)]); print(f'SW {a:12s} {q:8s} M={d[col(a,q)].mean():.2f} SD={d[col(a,q)].std():.2f} W={W:.3f} p={p:.4f}')
am = {a: d[[col(a,q) for q in Q]].mean(axis=1) for a in A}
qm = {q: d[[col(a,q) for a in A]].mean(axis=1) for q in Q}
print('Action means', {a: round(am[a].mean(),2) for a in A}); print('Question means', {q: round(qm[q].mean(),2) for q in Q})
print('Friedman Action', stats.friedmanchisquare(*am.values()))
print('Friedman Question', stats.friedmanchisquare(*qm.values()))
def pair(x,y,k):
    t = stats.ttest_rel(x,y); w = stats.wilcoxon(x,y)
    return t.statistic, min(t.pvalue*k,1), min(w.pvalue*k,1)
print('\nMain Action pairs (x3): t, p_t_bonf, p_w_bonf')
for a,b in itertools.combinations(A,2): print(a,b, ['%.4f'%v for v in pair(am[a],am[b],3)])
print('Main Question pairs (x3)')
for a,b in itertools.combinations(Q,2): print(a,b, ['%.4f'%v for v in pair(qm[a],qm[b],3)])
print('\nInteraction (x36): mean_x mean_y t p_t_bonf p_w_bonf   [* = t and W disagree at .05]')
cells = [(a,q) for a in A for q in Q]
for (a1,q1),(a2,q2) in itertools.combinations(cells,2):
    if a1!=a2 and q1!=q2: continue
    x,y = d[col(a1,q1)], d[col(a2,q2)]
    t,pt,pw = pair(x,y,36)
    flag = '*' if (pt<.05)!=(pw<.05) else ''
    print(f'{a1[:6]}-{q1:7s} vs {a2[:6]}-{q2:7s} {x.mean():.2f} {y.mean():.2f} t={t:6.2f} pt={pt:.4f} pw={pw:.4f} {flag}')
