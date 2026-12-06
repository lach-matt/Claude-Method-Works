# R-PREFLIGHT: levelM_pf7c.py = PREFLIGHT's levelM_pf7.py (04ddb396) + two reader switches in PF_TAU:
#  'corner': the inner face Sigma_2 sampled on u-rows refined to 5e-4 near u* (the cut tau_1 <= u* falls between grid rows);
#  'tauw':   S_F's weight phi = Phi_o(tau_1) + Phi_i(tau_2) at each node (the text's), in place of Phi_o(u) + Phi_i(v).
import hashlib
src = open('levelM_pf7.py').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('04ddb396')
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (a[:60], src.count(a)); src = src.replace(a, b)
rep("assert PF_TAU <= {'step', 'tau', 'opt', 'strip'}, PF_TAU",
    "assert PF_TAU <= {'step', 'tau', 'opt', 'strip', 'corner', 'tauw'}, PF_TAU\nPF_W = {}                                                                        # R-PREFLIGHT: (Phi_o, Phi_i, a_o, a_i) of the pair")
rep("    def pf_sf(L3o, L3i):", "    def pf_sf(L3o, L3i, weighted=False):")
rep("        tau_ = 'tau' in PF_TAU; u_end = ust if 'strip' in PF_TAU else uu[-1]; vst_ = vv[-1]\n",
    "        tau_ = 'tau' in PF_TAU; u_end = ust if 'strip' in PF_TAU else uu[-1]; vst_ = vv[-1]\n"
    "        if weighted and 'tauw' in PF_TAU:                                   # R-PREFLIGHT: the text's phi(tau_1, tau_2)\n"
    "            Po_, Pi_, ao_, ai_ = PF_W['phi']\n"
    "            T1_ = uu[:, None] + KAP * (vv[None, :] - 0.5); T2_ = vv[None, :] + KAP * (uu[:, None] + 10)\n"
    "            ex_ = lambda xs, F, a, T: np.where(T <= xs[-1], np.interp(T, xs, F), F[-1] + a[-1] * (T - xs[-1]))\n"
    "            dph_ = (ex_(uu, Po_, ao_, T1_) + ex_(vv, Pi_, ai_, T2_) - (Po_[:, None] + Pi_[None, :])) / 2\n"
    "            A_ = A_ + dph_; B_ = B_ + dph_\n")
rep("        us_, Bu_ = pf_ext(uu, B_.T, u_end); Bc_ = Bu_.T ",
    "        us_, Bu_ = pf_ext(uu, B_.T, u_end)\n"
    "        if 'corner' in PF_TAU and tau_:                                     # R-PREFLIGHT: rows through the face's corner u* - k(v - 1/2)\n"
    "            i0_ = max(int(np.searchsorted(us_, ust - KAP * (vst_ - 0.5))) - 1, 0)\n"
    "            nus_ = np.unique(np.concatenate([us_, np.arange(us_[i0_], us_[-1], 5e-4)])); Bu_ = pf_interp(us_, Bu_, nus_); us_ = nus_\n"
    "        Bc_ = Bu_.T ")
rep("                phi = Phio[:, None] + Phii[None, :]\n",
    "                phi = Phio[:, None] + Phii[None, :]; PF_W['phi'] = (Phio, Phii, a_o, a_i)\n")
rep("pf_sf(np.log(np.maximum(e['ao'], 1e-300)).reshape(sh) + lef, np.log(np.maximum(e['ai'], 1e-300)).reshape(sh) + lef)",
    "pf_sf(np.log(np.maximum(e['ao'], 1e-300)).reshape(sh) + lef, np.log(np.maximum(e['ai'], 1e-300)).reshape(sh) + lef, weighted=True)")
open('levelM_pf7c.py', 'w').write(src)
print(hashlib.md5(src.encode()).hexdigest())
