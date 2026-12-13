# R-PREFLIGHT: PREFLIGHT's pf_sf (patch5, verbatim body) on SLAB-G's dump at a record row; decomposed by switch.
import sys, math, numpy as np
sys.path.insert(0, '.')
import pffuncs as P
fn = sys.argv[1]
Z = np.load(fn)
uu, vv = Z['g_uu'], Z['g_vv']; sh = tuple(int(a) for a in Z['g_sh']); mu = float(Z['g_mu']); ust = float(Z['g_ust']); KAP = float(Z['g_KAP'])
phi = Z['g_phi']; lef = (phi / 2)[:, :, None]
ao, ai = Z['e_ao'], Z['e_ai']
LN = math.log(10)
def pf_sf(L3o, L3i, PF_TAU, m=4):     # copied from levelM_pf5.py pf_sf, PF_TAU passed in
    A_ = L3o.max(axis=2); B_ = L3i.max(axis=2)
    tau_ = 'tau' in PF_TAU; u_end = ust if 'strip' in PF_TAU else uu[-1]; vst_ = vv[-1]
    xs_, Ae_ = P.pf_ext(uu, A_.T, u_end)
    if tau_:
        sho_ = KAP * (vv - 0.5); xmo_ = np.minimum(u_end, (vst_ - vv) / KAP - 10)
    else:
        sho_ = np.zeros(len(vv)); xmo_ = np.full(len(vv), u_end)
    edo_ = P.pf_edges(xs_, m); Mo_ = P.pf_taumax(xs_, Ae_, sho_, xmo_, edo_)
    us_, Bu_ = P.pf_ext(uu, B_.T, u_end); Bc_ = Bu_.T
    if tau_:
        shi_ = KAP * (us_ + 10); xmi_ = np.minimum(vst_, 0.5 + (ust - us_) / KAP)
    else:
        shi_ = np.zeros(len(us_)); xmi_ = np.full(len(us_), vst_)
    edi_ = P.pf_edges(vv, m); Mi_ = P.pf_taumax(vv, Bc_, shi_, xmi_, edi_)
    return P.pf_logsum(Mo_, np.diff(edo_)), P.pf_logsum(Mi_, np.diff(edi_))
L3o = np.log(ao).reshape(sh) + lef; L3i = np.log(ai).reshape(sh) + lef
lo = -1.5 * math.log(mu) + P.logtrap(L3o.max(axis=(1, 2)), uu); li = -1.5 * math.log(mu) + P.logtrap(L3i.max(axis=(0, 2)), vv)
tot = P.logadd(lo, li)
print('grid u', uu[0], uu[-1], 'ust', ust, 'v', vv[0], vv[-1], 'nu nv', len(uu), len(vv))
print('evaluator lSF (log10): outer %.4f inner %.4f total %.4f   g_lSF0 %.4f' % (lo / LN, li / LN, tot / LN, float(Z['g_lSF0']) / LN))
for sw in (set(['step']), set(['step', 'strip']), set(['step', 'tau']), set(['step', 'tau', 'strip'])):
    for m in (4, 16):
        a, b = pf_sf(L3o, L3i, sw, m)
        a -= 1.5 * math.log(mu); b -= 1.5 * math.log(mu); t = P.logadd(a, b)
        print('%-22s m=%2d  outer %+.4f inner %+.4f total %+.4f (vs evaluator, decades)' % (','.join(sorted(sw)), m, (a - lo) / LN, (b - li) / LN, (t - tot) / LN))
