"""RT checks: correlations between cells (rho), RM ANOVA raw and log-RT (pingouin), and G*Power-formula sensitivity /
retrospective power. Formula reproduces G*Power 3.1 to 7 digits (lambda = f^2 * N * m * eps / (1 - rho)).
Horea's rho: gaze = mean r of cong x incong cell pairs, action = mean r of pairs with different action levels, interaction = all 15.
Usage: python power_rt.py <analysis.csv> '[["gaze",2,rho,1,eta],["action",3,rho,eps,eta],["inter",3,rho,eps,eta]]'"""
import pandas as pd, numpy as np, sys, itertools
from scipy import stats, optimize
import pingouin as pg
d = pd.read_csv(sys.argv[1]); N = len(d)
def power(f, m, rho, eps, N=N, a=.05):
    lam = f**2 * N * m * eps / (1 - rho)
    df1, df2 = (m-1)*eps, (N-1)*(m-1)*eps
    fc = stats.f.ppf(1-a, df1, df2); return 1 - stats.ncf.cdf(fc, df1, df2, lam)
def sens(m, rho, eps): return optimize.brentq(lambda f: power(f,m,rho,eps)-.8, 1e-3, 0.9)
A=['cons','incons','ctrl']
cong = d[[f'cong_{a}' for a in A]].mean(axis=1); inc = d[[f'incong_{a}' for a in A]].mean(axis=1)
act = pd.DataFrame({a:(d[f'cong_{a}']+d[f'incong_{a}'])/2 for a in A})
gce = pd.DataFrame({a:d[f'incong_{a}']-d[f'cong_{a}'] for a in A})
cells = d[[f'{g}_{a}' for g in ['cong','incong'] for a in A]]
mean_r = lambda df: np.mean([df.corr().values[i,j] for i,j in itertools.combinations(range(df.shape[1]),2)])
lab=[c.split('_') for c in cells.columns]; R=cells.corr().values; pr=list(itertools.combinations(range(6),2))
rho_g=np.mean([R[i,j] for i,j in pr if lab[i][0]!=lab[j][0]]); rho_a=np.mean([R[i,j] for i,j in pr if lab[i][1]!=lab[j][1]])
print('N',N,'rho (Horea method): gaze %.3f action %.3f interaction %.3f'%(rho_g,rho_a,mean_r(cells)))
# RM ANOVA via pingouin, raw and log
long = cells.assign(sub=d['sub']).melt(id_vars='sub', var_name='cell', value_name='rt')
long['gaze']=long.cell.str.split('_').str[0]; long['action']=long.cell.str.split('_').str[1]
for lab,dv in [('raw','rt'),('log','logrt')]:
    long['logrt']=np.log(long.rt)
    r = pg.rm_anova(data=long, dv=dv, within=['gaze','action'], subject='sub', correction=True, detailed=True)
    print('\n',lab); print(r[[c for c in r.columns if c in ('Source','F','ddof1','ddof2','p-unc','p-GG-corr','ng2','eps','np2')]].round(4).to_string())
import json; rhos = json.loads(sys.argv[2]) if len(sys.argv)>2 else None
if rhos:
    for name,m,rho,eps,eta in rhos:
        fo = np.sqrt(eta/(1-eta)); print(f'{name}: sens f={sens(m,rho,eps):.3f} (eta={sens(m,rho,eps)**2/(1+sens(m,rho,eps)**2):.3f}); observed f={fo:.3f}; retro power={power(fo,m,rho,eps):.3f}')
