"""per slab and per factor of S_M: the slab bound against the largest sampled value of the same factor at t in the slab
(diagnostic: which factor carries the slab slack)"""
import sys, math, time, numpy as np
from fractions import Fraction as Fr
import validate as V, integrals as IG
from slabg import Domain, Slabs
sys.argv += []
dump = sys.argv[1]; K = int(sys.argv[2])
import diag_T as DT                      # reuses its setup and factors(); runs its own table first unless DIAG_T_SKIP
st, D, us = DT.st, DT.D, DT.us
us_fr = Fr(-2) if abs(us + 2) < 1e-12 else Fr(-11, 10)
t0 = time.time()
A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
import os
MIX = float(os.environ.get('MIX', '1'))
if MIX < 1:
    def _ld(x, mix=MIX, L=us + 10):
        e = 0.5 * DT.V.phi_float(st['ro'], x); e = e - e.max(); w = np.exp(e); w = w / np.trapezoid(w, x)
        return np.log(mix / L + (1 - mix) * w)
    S1 = Slabs.by_density(-10, us_fr, K, _ld)
else:
    S1 = Slabs.uniform(-10, us_fr, K)
rm = IG.S_M(A, S1)
print('S_M %.1f s' % (time.time() - t0), flush=True)
e = np.array([float(x) for x in S1.e])
nt = 4000
t = np.linspace(-10.0, us, nt)
fs = {k: [] for k in ('Om', 'm', 'X1', 'Y1', 'X2', 'Y2')}
for i in range(0, nt, 25):
    f = DT.factors(t[i:i + 25], 400)
    for k in fs:
        fs[k].append(f[k])
f = {k: np.concatenate(v) for k, v in fs.items()}
Bf = dict(Om=rm['M']['Om'], m=rm['M']['m'], X1=rm['X1'], Y1=rm['Y1'], X2=rm['X2'], Y2=rm['Y2'])
kk = np.clip(np.searchsorted(e, t, side='right') - 1, 0, K - 1)
for k in range(K):
    assert np.sum(kk == k) > 1, 'slab %d has too few t samples' % k
for nm in Bf:
    mx = np.array([f[nm][kk == k].max() if np.any(kk == k) else np.nan for k in range(K)])
    r = np.log10(Bf[nm] / mx)
    print('%-3s log10(B_k / max_(t in I_k) T(t)): min %+.4f median %+.4f mean %+.4f max %+.4f' % (nm, np.nanmin(r), np.nanmedian(r), np.nanmean(r), np.nanmax(r)), flush=True)
# the variation of each factor within a slab (what a constant per slab must pay at least)
for nm in Bf:
    mn = np.array([f[nm][kk == k].min() for k in range(K)]); mx = np.array([f[nm][kk == k].max() for k in range(K)])
    print('%-3s log10(max/min within slab): median %.4f mean %.4f' % (nm, np.median(np.log10(mx / mn)), np.mean(np.log10(mx / mn))))
# per slab contributions to the B part (c^Mq_2) and the A part, against the quadrature over the slab
ph = DT.V.phi_float(st['ro'], t) + float(st['ri'].Phi(3.5))
mu = st['mu']; sc = st['sc']
for part, keyB, fac in (('A', 'partA', ('X1', 'Y1')), ('B', 'partB', ('X2', 'Y2'))):
    integ = np.exp(ph / 2) * f['Om'] * f['m'] * (sc['cA'] if part == 'A' else sc['cB']) * f[fac[0]] * f[fac[1]]
    Tk = np.array([np.trapezoid(integ[kk == k], t[kk == k]) * (S1.w[k] / (t[kk == k][-1] - t[kk == k][0])) if np.sum(kk == k) > 1 else np.nan for k in range(K)], dtype=float)
    Bk = np.array([float(rm['W'][k]) * rm[keyB][k] for k in range(K)])
    share = Bk / np.nansum(Bk)
    r = np.log10(Bk / Tk)
    print('part %s: total log10(sum B / sum T) %+.4f; share-weighted mean log10 ratio %+.4f' % (part, np.log10(np.nansum(Bk) / np.nansum(Tk)), np.nansum(share * r)))
    top = np.argsort(-share)[:8]
    for k in sorted(top):
        rr = {nm: float(np.log10(Bf[nm][k] / f[nm][kk == k].max())) for nm in ('Om', 'm') + fac}
        print('  slab %3d [%.3f, %.3f] share %.3f log10(B/T) %+.4f  per factor %s' % (k, float(S1.e[k]), float(S1.e[k + 1]), share[k], r[k], {a: round(b, 4) for a, b in rr.items()}))
