"""SCOPE-H: build levelJ.py from levelI_src.py (= p24n/levelI.py, md5 f285cc9d) with switches for the candidates scoped
here. With every SH_* switch off levelJ.py computes what levelI.py computes.

SH_ROT=1  the zeroth-order step's second way, rotation-resolved (candidate Z1):
          sum over the six rotations of |L_Z Psi|^2 <= th^-1 Lam_M |nabla-slash Psi|^2 + (1-th)^-1 4 d^2 |Psi|^2,
          Lam_M = R^2 max(e^-2(P+Q), e^2P, e^2Q) the largest eigenvalue of M (lem:tl5-hf-fields (a)), d^2 = 6 max|DZ|^2,
          |nabla-slash Psi|^2 <= k_par P_1, |Psi|^2 <= k_0^j P_0; for T, |D_T Psi|^2 <= (1 + c/k') P_1;
          the word's own |D_dg Psi|^2 and the leaf part joined in one eigenvalue (lamtop), the parts P_0 and P_1 apart
          (a maximum, not a sum, also in the class of h). th from a grid, pointwise. Kept as a third way beside the two.
SH_JNT=1  (alone, without SH_ROT) only the joint eigenvalue of beta |D_dg Psi|^2 + b |D Psi|^2 against P_1 in place of the
          sum beta k_gamma + b k_2' (candidate Z2), the full gradient kept.
SH_DUMP=1 dump the geometry and the zeroth-order constants (npz) for the pointwise analysis.
"""
import ast, hashlib, os
s = open('levelI_src.py').read()
assert hashlib.md5(s.encode()).hexdigest() == 'f285cc9dd0e9b8f76e7d1aac2aa6c45f', 'source is not p24n/levelI.py'

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:100])
    s = s.replace(old, new)

# 1. the SCOPE-H helpers, after the SD geometry print
rep("""    print('[SD] geometry %s' % SD_GEO, flush=True)
""", """    print('[SD] geometry %s' % SD_GEO, flush=True)
    # ---- SCOPE-H: the zeroth-order step, rotation-resolved (no effect unless an SH_* switch is set) ----
    SH_ROT = os.environ.get('SH_ROT', '0') == '1'; SH_JNT = os.environ.get('SH_JNT', '0') == '1'
    SH_KEEP = os.environ.get('SH_KEEP', '1') == '1'
    SH_THS = [float(a_) for a_ in os.environ.get('SH_THS', '0.3,0.5,0.7,0.8,0.9,0.95,0.98,0.995').split(',')]
    SH_DDF = float(os.environ.get('SH_DDF', '1'))                                  # d^2 = 6 max|DZ|^2 times this (1: the bound)
    SH_STAT = {}
    if SH_ROT or SH_JNT:
        assert os.environ.get('SD_K1', '0') == '1', 'SH_ROT / SH_JNT need k_gamma (SD_K1=1)'
    def sh_lamtop(b_, l_, KL_):
        # largest eigenvalue of b |D_dg Psi|^2 + l |nabla-slash Psi|^2 against P_1 (the weights c, k', c + k' times O^2)
        T_ = b_ * SD_KG + l_ * KL_; D_ = b_ * l_ * (1 + KAP / c) * KL_
        return T_ / 2 + np.sqrt(np.maximum(T_ * T_ / 4 - D_, 0.0))
    def sh_jnt(b_, g_):
        # largest eigenvalue of b |D_dg Psi|^2 + g |D Psi|^2 against P_1: |D Psi|^2 = |w+|^2/2 + |w-|^2/2 + |nabla Psi|^2
        # weighted diag (1/(2c), 1/(2k'), 1/(c+k'))/O^2; dg = (1, -sqrt(k'/c), s e_x) in weighted coordinates (3 x 3 secular)
        d1 = g_ / (2 * c * O2); d2 = g_ / (2 * KAP * O2); d3 = g_ / ((c + KAP) * O2)
        v1 = b_ * 1.0; v2 = b_ * KAP / c; v3 = b_ * KAP ** 2 * bb ** 2 * e2z / ((c + KAP) * O2)
        lo_ = np.maximum.reduce([d1, d2, d3, b_ * SD_KG]); hi_ = np.maximum.reduce([d1, d2, d3]) + b_ * SD_KG
        for _i in range(60):                                                        # root of 1 = sum v_i/(lam - d_i) above max d_i
            m_ = 0.5 * (lo_ + hi_)
            f_ = v1 / np.maximum(m_ - d1, 1e-300) + v2 / np.maximum(m_ - d2, 1e-300) + v3 / np.maximum(m_ - d3, 1e-300)
            up_ = f_ > 1; lo_ = np.where(up_, m_, lo_); hi_ = np.where(up_, hi_, m_)
        return hi_
    def sh_w2(al_, be_, XSv, kmv, mu_, t_, W2f_o, W2h_o):
        LAM_ = Kmax ** 2; KL_ = SD_KPAR; DD2_ = 6 * DZ1 ** 2 * SH_DDF; KT_ = 1 + c / KAP; DT2_ = 4 * ex['DT'] ** 2
        mz_ = mu_ * zfr ** 2
        if SH_JNT and not SH_ROT:
            def W2f_(u_):
                a_ = al_(u_); b_ = be_(u_)
                nw_ = np.maximum(sh_jnt(b_, 6 * mz_ * a_), 7 * mz_ * kmv * a_)
                return np.minimum(nw_, W2f_o(u_))
            def W2h_(u_):
                a_ = al_(u_); b_ = be_(u_)
                nw_ = np.maximum(sh_jnt(b_, 6 * mz_ * a_), np.maximum(6 * mz_ * XSv * a_ + t_ * a_ * XSv, sh_jnt(t_ * b_, 6 * mz_ * a_)))
                return np.minimum(nw_, W2h_o(u_))
            return W2f_, W2h_
        def W2f_(u_):
            a_ = al_(u_); b_ = be_(u_); best_ = None
            for th_ in SH_THS:
                lr_ = mu_ * a_ * LAM_ / th_; z0_ = mu_ * a_ * DD2_ * 4 / (1 - th_) * XSv
                E1_ = np.maximum(sh_lamtop(b_, lr_, KL_), z0_)
                EB_ = mu_ * a_ * np.maximum(np.maximum(LAM_ * KL_, KT_) / th_, (4 * DD2_ + DT2_) / (1 - th_) * XSv)
                m_ = np.maximum(E1_, EB_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
            return np.minimum(best_, W2f_o(u_)) if SH_KEEP else best_
        def W2h_(u_):
            a_ = al_(u_); b_ = be_(u_); best_ = None
            for th_ in SH_THS:
                lr_ = mu_ * a_ * LAM_ / th_; z0_ = mu_ * a_ * DD2_ * 4 / (1 - th_) * XSv
                E1_ = np.maximum(sh_lamtop(b_, lr_, KL_), z0_)
                E0_ = np.maximum(sh_lamtop(t_ * b_, lr_, KL_), t_ * a_ * XSv + z0_)
                m_ = np.maximum(E1_, E0_)
                best_ = m_ if best_ is None else np.minimum(best_, m_)
            return np.minimum(best_, W2h_o(u_)) if SH_KEEP else best_
        return W2f_, W2h_
""")

# 2. the new second way in the integrands of C_S^(f,j) and C_S^(h,j) (rfn_u's mk_), and a candidate weight for it
rep("""                            return FW_, (lambda u_: np.minimum(FW_(u_), W2f_(u_))), (lambda u_: np.minimum(FW_(u_), W2h_(u_)))
""", """                            if (SH_ROT or SH_JNT) and U_B0 and U_A0:                     # SCOPE-H
                                W2f_, W2h_ = sh_w2(al_, be_, XSv, kmv, mu_, t_, W2f_, W2h_)
                            return FW_, (lambda u_: np.minimum(FW_(u_), W2f_(u_))), (lambda u_: np.minimum(FW_(u_), W2h_(u_)))
""")
rep("""                        cands_ = [uold_, 0.5 * uold_, c1_, c2_]
""", """                        cands_ = [uold_, 0.5 * uold_, c1_, c2_]
                        if SH_ROT:                                                   # SCOPE-H: the balance of the new class E1
                            cands_ = cands_ + [np.sqrt(kk1 / (mu_ * Kmax ** 2 * SD_KPAR / 0.7)), np.sqrt(kk1 / (mu_ * Kmax ** 2 * SD_KPAR / 0.7)) * 3,
                                               np.sqrt(kk1 / (mu_ * 24 * DZ1 ** 2 * XS_ / 0.3))]
""")

# 3. the dump
rep("""                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}
""", """                row.setdefault('rf', {})['%d' % N] = {'%g' % m_: v_['info'] for m_, v_ in RFS.items()}
                if os.environ.get('SH_DUMP') == '1':                                  # SCOPE-H: the pointwise analysis
                    dd_ = dict(c=c, O2=O2, zlb=zlb, zl=zl, nX=nX, Kmax=Kmax, DT=ex['DT'], Ddg=Ddg, bb=bb, e2z=e2z, R=R, kg=SD_KG, k1=SD_KK1,
                               k2p=k2p_, kmu=kmu_, XS=XS_, zfr=zfr, kpar=SD_KPAR, lamM=q['lamM'], P21LG=np.asarray(P21LG) * np.ones_like(c),
                               KAP=np.array(KAP), DZ1=np.array(DZ1), L0V=np.array(L0V), G1X=np.array(G1X), sh=np.array(sh))
                    for m_, v_ in RFS.items():
                        t__ = v_['info']['t']; dd_['CSh_%g' % m_] = v_['CSh']; dd_['CSf_%g' % m_] = v_['CSf']; dd_['t_%g' % m_] = np.array(t__)
                        dd_['rho_%g' % m_] = np.array(v_['info']['rho'])
                        if 'un' in RFB[(m_, t__)]:
                            dd_['un_%g' % m_] = RFB[(m_, t__)]['un']
                    np.savez_compressed('shdump_%s_%d_%s%s.npz' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), **dd_)
                    if os.environ.get('SH_EXIT') == '1':
                        json.dump(row.get('rf', {}), open('shrf_%s_%d_%s%s.json' % (TAG, N, sys.argv[3], os.environ.get('G0H_TAG', '')), 'w'), default=float)
                        print('[SH] dump written, exit', flush=True); sys.exit(0)
""")
ast.parse(s)
open('levelJ.py.tmp', 'w').write(s)
os.replace('levelJ.py.tmp', 'levelJ.py')
print('levelJ md5', hashlib.md5(s.encode()).hexdigest())
