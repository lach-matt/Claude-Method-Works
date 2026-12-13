# R-PREFLIGHT: a direct fine quadrature of the text's two face integrals of S_F with the evaluator's weight phi(u, v)
# (bilinear interpolation of log(a)+phi/2, max over x first), to arbitrate between PREFLIGHT's pf_sf and SLAB-G's Tuv.
import sys, math, numpy as np
sys.path.insert(0, '.')
import pffuncs as P
from scipy.interpolate import RegularGridInterpolator as RGI
Z = np.load(sys.argv[1]); clamp = len(sys.argv) > 2 and sys.argv[2] == 'clamp'
uu, vv = Z['g_uu'], Z['g_vv']; sh = tuple(int(a) for a in Z['g_sh']); mu = float(Z['g_mu']); ust = float(Z['g_ust']); K = float(Z['g_KAP'])
phi = Z['g_phi']; lef = (phi / 2)[:, :, None]; LN = math.log(10)
A = (np.log(Z['e_ao']).reshape(sh) + lef).max(axis=2); B = (np.log(Z['e_ai']).reshape(sh) + lef).max(axis=2)
def ext(G):   # extend along u to ust: linear in log (PREFLIGHT's strip) or clamped (SLAB-G's)
    if ust <= uu[-1] + 1e-12: return uu, G
    g = G[-1] if clamp else G[-1] + (G[-1] - G[-2]) / (uu[-1] - uu[-2]) * (ust - uu[-1])
    return np.append(uu, ust), np.vstack([G, g[None]])
ue, Ae = ext(A); _, Be = ext(B)
fA = RGI((ue, vv), Ae); fB = RGI((ue, vv), Be)
ev_o = P.logtrap(A.max(axis=1), uu); ev_i = P.logtrap(B.max(axis=0), vv)
vst = vv[-1]
def outer(t, n=4000):   # Sigma_1(t, v*): tau1 = u + K (v - 1/2) = t, tau2 = v + K (u + 10) <= v*, u in [-10, ust]
    v = np.linspace(0.5, vst, n); u = t - K * (v - 0.5); ok = (u >= uu[0]) & (u <= ust) & (v + K * (u + 10) <= vst + 1e-12)
    return fA(np.stack([u[ok], v[ok]], -1)).max() if ok.any() else -np.inf
def inner(t, n=4000):   # Sigma_2(u*, t): tau2 = v + K (u + 10) = t, tau1 <= u*
    u = np.linspace(uu[0], ust, n); v = t - K * (u + 10); ok = (v >= 0.5) & (v <= vst) & (u + K * (v - 0.5) <= ust + 1e-12)
    return fB(np.stack([u[ok], v[ok]], -1)).max() if ok.any() else -np.inf
for nt in (2000, 8000):
    T1 = np.linspace(uu[0], ust, nt); T1 = np.unique(np.concatenate([T1, uu[uu <= ust]]))
    o = np.array([outer(t) for t in T1]); m = np.isfinite(o)
    T2 = np.linspace(0.5, vst, nt); T2 = np.unique(np.concatenate([T2, vv]))
    i = np.array([inner(t) for t in T2]); mi = np.isfinite(i)
    lo = P.logtrap(o[m], T1[m]); li = P.logtrap(i[mi], T2[mi])
    print('%s nt=%d: outer %+.4f inner %+.4f total %+.4f (text face, evaluator weight, vs evaluator trapezoid)' % ('clamp' if clamp else 'linext', nt, (lo - ev_o) / LN, (li - ev_i) / LN, (P.logadd(lo, li) - P.logadd(ev_o, ev_i)) / LN))
# where the evaluator's inner integrand peaks in u, by v
print('argmax_u of B by v (last 6 v):', [(round(float(vv[j]), 3), round(float(uu[np.argmax(B[:, j])]), 4)) for j in range(len(vv) - 6, len(vv))])
print('a_i at last v nodes', Z['g_a_i'][-5:], 'a_o at last u nodes', Z['g_a_o'][-4:])
