# builds levelW.py = G0l head + G0t mid (faceopt with a tip-leaf switch) + G0u tail (the conversion switch)
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
head = open(S + 'g0l/levelZ_head.py').read()
mid = open(S + 'g0t/levelT_mid.py').read()
tail = open(S + 'g0u/levelU_tail.py').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
pre = ("    P20TIP = os.environ.get('P20TIP', '0') == '1'      # P-GRD20 check: every past face replaced by its last leaf\n"
       "    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)\n")
mid = pre + mid
mid = rep(mid, "lf = np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1)",
          "lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1))")
mid = rep(mid, "lmx2[:, :b + 1, :] + LG[a][None, :b + 1]", "lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1]")
mid = rep(mid, "lmx2[j, :b + 1, :] + LGx[a][:b + 1]", "lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1]")
blk = '''    P20TH = os.environ.get('P20CONV')                     # P-GRD20 check: the conversion through the parts of the densities
    if P20TH is not None:
        th_ = float(P20TH)
        Ao_ = np.maximum(1 / c, th_ / zlb); Ai_ = np.maximum(1.0, (1 - th_) / zl); s_ = np.sqrt(1 / Ao_ + c / Ai_)
        fo_n = SQ(2) * O * Ao_ * s_; fi_n = SQ(2) * O * Ai_ * s_
        dom_ = (fo_n <= f2o) & (fi_n <= f2i)
        print('[p20] conv theta %g: dominated %.4f; log10 fo/f2o med %.3f min %.3f max %.3f; fi/f2i med %.3f min %.3f max %.3f' % (th_, dom_.mean(),
              np.median(np.log10(fo_n / f2o)), np.log10(fo_n / f2o).min(), np.log10(fo_n / f2o).max(), np.median(np.log10(fi_n / f2i)), np.log10(fi_n / f2i).min(), np.log10(fi_n / f2i).max()), flush=True)
        f2o = np.where(dom_, fo_n, f2o); f2i = np.where(dom_, fi_n, f2i)
'''
anchor = "    f2o = np.where(f2mask, SQ(2) * O * np.sqrt(Aco * (1 + c * Aco)), f2old); f2i = np.where(f2mask, SQ(2) * O * np.sqrt(1 / Aco + c), f2old)\n"
tail = rep(tail, anchor, anchor + blk)

K0a = "        k0u_ = 1 / (2 * O2 * zlb); kmu_ = np.maximum(k0u_, k2p_)"
K0b = "        k0u_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); kmu_ = np.maximum(k0u_, k2p_)"
tail = rep(tail, K0a, K0b)
X0a = "                XS_ = 1 / (2 * O2 * zlb); YS_ = 8 * Ddg ** 2 * XS_ + 2 * kk1; U0W = np.sqrt(YS_ / XS_)"
X0b = "                XS_ = 1 / (2 * O2 * (zlb + (KAP * zl if os.environ.get('P20K0', '0') == '1' else 0))); YS_ = 8 * Ddg ** 2 * XS_ + 2 * kk1; U0W = np.sqrt(YS_ / XS_)"
tail = rep(tail, X0a, X0b)

# P20L: a weight along the curves for the first-order faces (k == 6, past): log w = -L (v_b - v), and + L in the
# coefficient of the part with |B|^2 of every new first-order integrand (gNEW's cX)
mid = rep(mid, "    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)\n",
          "    _lo = (lambda b_: b_) if P20TIP else (lambda b_: 0)\n    P20L = float(os.environ.get('P20L', '0'))\n    _wl = lambda k_, b_, sl_: (-(P20L * (vv[b_] - vv[sl_])) if (P20L > 0 and k_ == 6) else 0.0)\n")
mid = rep(mid, "lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2), axis=1))",
          "lf = (((k / 2) * lmx + LG[a][None]).max(axis=2) if P20TIP else (np.maximum.accumulate(((k / 2) * lmx + LG[a][None]).max(axis=2) + (P20L * vv[None, :] if (P20L > 0 and k == 6) else 0.0), axis=1) - (P20L * vv[None, :] if (P20L > 0 and k == 6) else 0.0)))")
mid = rep(mid, "lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1]", "lmx2[:, _lo(b):b + 1, :] + LG[a][None, _lo(b):b + 1] + np.reshape(_wl(k, b, slice(_lo(b), b + 1)), (1, -1, 1))")
mid = rep(mid, "lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1]", "lmx2[j, _lo(b):b + 1, :] + LGx[a][_lo(b):b + 1] + np.reshape(_wl(k, b, slice(_lo(b), b + 1)), (-1, 1))")
tail = rep(tail, "            cX = (u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u); cY = (1 / u) if U_A1 else (2 / u)",
           "            cX = ((u + 6 * Ddg) if U_A1 else (u + 18 * Ddg ** 2 / u)) + float(os.environ.get('P20L', '0')); cY = (1 / u) if U_A1 else (2 / u)")
open('levelW.py', 'w').write(head + mid + tail)
import ast; ast.parse(open('levelW.py').read()); print('ok', len(open('levelW.py').read().split('\n')))
