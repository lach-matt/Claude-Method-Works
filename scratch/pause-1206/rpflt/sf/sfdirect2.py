# R-PREFLIGHT: the text's two face integrals of S_F by fine quadrature, with the evaluator's weight phi(u, v) ('uv') and
# with the text's phi = Phi_o(tau1) + Phi_i(tau2) ('tau'); point values bilinear in (u, v) after the max over x; strip clamped.
import sys, math, numpy as np
sys.path.insert(0, '.')
import pffuncs as P
from scipy.interpolate import RegularGridInterpolator as RGI
Z = np.load(sys.argv[1])
uu, vv = Z['g_uu'], Z['g_vv']; sh = tuple(int(a) for a in Z['g_sh']); mu = float(Z['g_mu']); ust = float(Z['g_ust']); K = float(Z['g_KAP'])
phi = Z['g_phi']; a_o, a_i = Z['g_a_o'], Z['g_a_i']; LN = math.log(10)
Po = np.concatenate([[0], np.cumsum(0.5 * (a_o[1:] + a_o[:-1]) * np.diff(uu))]); Pi = np.concatenate([[0], np.cumsum(0.5 * (a_i[1:] + a_i[:-1]) * np.diff(vv))])
print('phi = Phi_o(u) + Phi_i(v)? max abs dev %.2e' % np.abs(phi - (Po[:, None] + Pi[None, :])).max())
# Phi_o beyond the last row: the last rate held (a_o at u* is not on the grid)
def Phio(x): return np.where(x <= uu[-1], np.interp(x, uu, Po), Po[-1] + a_o[-1] * (x - uu[-1]))
def Phii(y): return np.interp(y, vv, Pi)
la = (np.log(Z['e_ao']).reshape(sh)).max(axis=2) * 0; 
LA = np.log(Z['e_ao']).reshape(sh); LB = np.log(Z['e_ai']).reshape(sh)
lef = (phi / 2)[:, :, None]
A = (LA + lef).max(axis=2); B = (LB + lef).max(axis=2)           # evaluator's integrands (max over x of a e^(phi/2))
A0 = LA.max(axis=2); B0 = LB.max(axis=2)                          # the point functions alone (the weight is x-independent)
def ext(G): return np.append(uu, ust) if ust > uu[-1] + 1e-12 else uu, (np.vstack([G, G[-1][None]]) if ust > uu[-1] + 1e-12 else G)
ue, A0e = ext(A0); _, B0e = ext(B0)
fA0 = RGI((ue, vv), A0e); fB0 = RGI((ue, vv), B0e)
ev_o = P.logtrap(A.max(axis=1), uu); ev_i = P.logtrap(B.max(axis=0), vv); ev = P.logadd(ev_o, ev_i)
vst = vv[-1]
def wt(u, v, mode): return (Phio(u) + Phii(v)) / 2 if mode == 'uv' else (Phio(u + K * (v - 0.5)) + Phii(v + K * (u + 10))) / 2
def outer(t, mode, n=3000):
    v = np.linspace(0.5, vst, n); u = t - K * (v - 0.5); ok = (u >= uu[0]) & (u <= ust) & (v + K * (u + 10) <= vst + 1e-12)
    return (fA0(np.stack([u[ok], v[ok]], -1)) + wt(u[ok], v[ok], mode)).max() if ok.any() else -np.inf
def inner(t, mode, n=3000):
    u = np.linspace(uu[0], ust, n); v = t - K * (u + 10); ok = (v >= 0.5) & (v <= vst) & (u + K * (v - 0.5) <= ust + 1e-12)
    return (fB0(np.stack([u[ok], v[ok]], -1)) + wt(u[ok], v[ok], mode)).max() if ok.any() else -np.inf
T1 = np.unique(np.concatenate([np.linspace(uu[0], ust, 3000), uu])); T2 = np.unique(np.concatenate([np.linspace(0.5, vst, 3000), vv]))
for mode in ('uv', 'tau'):
    o = np.array([outer(t, mode) for t in T1]); m = np.isfinite(o); i = np.array([inner(t, mode) for t in T2]); mi = np.isfinite(i)
    lo = P.logtrap(o[m], T1[m]); li = P.logtrap(i[mi], T2[mi])
    print('%-3s: Sigma_1 %+.4f Sigma_2 %+.4f S_F %+.4f decades against the evaluator (record) leaf' % (mode, (lo - ev_o) / LN, (li - ev_i) / LN, (P.logadd(lo, li) - ev) / LN))
