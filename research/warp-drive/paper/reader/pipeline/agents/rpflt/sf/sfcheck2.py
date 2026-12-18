# R-PREFLIGHT: the pf7c pf_sf (switches 'corner' and 'tauw') on SLAB-G's dump, against the evaluator's trapezoid (decades).
import sys, math, numpy as np
sys.path.insert(0, '.')
import pffuncs as P
Z = np.load(sys.argv[1])
uu, vv = Z['g_uu'], Z['g_vv']; sh = tuple(int(a) for a in Z['g_sh']); mu = float(Z['g_mu']); ust = float(Z['g_ust']); KAP = float(Z['g_KAP'])
phi = Z['g_phi']; lef = (phi / 2)[:, :, None]; ao, ai = Z['e_ao'], Z['e_ai']; LN = math.log(10)
Po, Pi = phi[:, 0] - phi[0, 0], phi[0, :] - phi[0, 0]
ao_r = np.gradient(Po, uu); ai_r = np.gradient(Pi, vv)
def pf_sf(L3o, L3i, PF_TAU, m=4):
    A_ = L3o.max(axis=2); B_ = L3i.max(axis=2)
    tau_ = 'tau' in PF_TAU; u_end = ust if 'strip' in PF_TAU else uu[-1]; vst_ = vv[-1]
    if 'tauw' in PF_TAU:
        T1_ = uu[:, None] + KAP * (vv[None, :] - 0.5); T2_ = vv[None, :] + KAP * (uu[:, None] + 10)
        ex_ = lambda xs, F, a, T: np.where(T <= xs[-1], np.interp(T, xs, F), F[-1] + a[-1] * (T - xs[-1]))
        dph_ = (ex_(uu, Po, ao_r, T1_) + ex_(vv, Pi, ai_r, T2_) - (Po[:, None] + Pi[None, :])) / 2
        A_ = A_ + dph_; B_ = B_ + dph_
    xs_, Ae_ = P.pf_ext(uu, A_.T, u_end)
    sho_ = KAP * (vv - 0.5); xmo_ = np.minimum(u_end, (vst_ - vv) / KAP - 10)
    edo_ = P.pf_edges(xs_, m); Mo_ = P.pf_taumax(xs_, Ae_, sho_, xmo_, edo_)
    us_, Bu_ = P.pf_ext(uu, B_.T, u_end)
    if 'corner' in PF_TAU:
        i0_ = max(int(np.searchsorted(us_, ust - KAP * (vst_ - 0.5))) - 1, 0)
        nus_ = np.unique(np.concatenate([us_, np.arange(us_[i0_], us_[-1], 5e-4)])); Bu_ = P.pf_interp(us_, Bu_, nus_); us_ = nus_
    Bc_ = Bu_.T
    shi_ = KAP * (us_ + 10); xmi_ = np.minimum(vst_, 0.5 + (ust - us_) / KAP)
    edi_ = P.pf_edges(vv, m); Mi_ = P.pf_taumax(vv, Bc_, shi_, xmi_, edi_)
    return P.pf_logsum(Mo_, np.diff(edo_)), P.pf_logsum(Mi_, np.diff(edi_))
L3o = np.log(ao).reshape(sh) + lef; L3i = np.log(ai).reshape(sh) + lef
lo = -1.5 * math.log(mu) + P.logtrap(L3o.max(axis=(1, 2)), uu); li = -1.5 * math.log(mu) + P.logtrap(L3i.max(axis=(0, 2)), vv); tot = P.logadd(lo, li)
print(sys.argv[1].split('/')[-1][:40], 'phi check', float(np.abs(Po[:, None] + Pi[None, :] + phi[0, 0] - phi).max()))
for sw in ('step,tau,strip', 'step,tau,strip,corner', 'step,tau,strip,tauw', 'step,tau,strip,corner,tauw'):
    for m in (4, 16):
        a, b = pf_sf(L3o, L3i, set(sw.split(',')), m); a -= 1.5 * math.log(mu); b -= 1.5 * math.log(mu); t = P.logadd(a, b)
        print('  %-28s m=%2d  outer %+.4f inner %+.4f S_F %+.4f' % (sw, m, (a - lo) / LN, (b - li) / LN, (t - tot) / LN))
