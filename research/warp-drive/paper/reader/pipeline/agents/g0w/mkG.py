"""G0w: build levelG.py from levelZ_rebuilt.py (= p22n/levelZ.py byte for byte: P-GRD22's switches on P-GRD21's program, which
with its switches off is G0v's program).  New switches (all off by default; with all of them off levelG.py is levelZ.py):
G0W_XZ=1   : the containment check: with P22NL / P22T3 on, the ratios R22 and R22Q set to 1, i.e. x^z in place of x^psi and
             x^psi_q (the constants must then be exactly those with index j).
G0W_L0G=L,..: the zeroth-order forms with L0 per face from this grid (lem:tl5-hfj-face (b): one family per face for the
             zeroth-order steps; per face and (mu, t) one (form, L0) among the three candidate forms searched at each L0 of
             the grid, by the face maximum of C_P^(0,j)'s integrand, as G0v's one family chooses its form).  u_0 is ONE
             function for all faces: the rule (G0u's 'reb') at L0 = G0V_L0 (which must be set, and belongs to the grid); the
             integrands at every other L0 carry their own cost L0 in u_0^a at that same u_0.  The terms on S_a (C_(0,0)) are
             formed with the chosen family (form and L0) as in G0v.
G0W_SBF=1  : a price, not a theorem: the threshold s_0 = 1/(2 sup k_3) without the cap s_flat (s_flat freed).
G0W_XCAP=c : a price companion: x = s_1 (5/8)(1 - s_1)^-1 sup k_3 capped at c instead of 1/4 (a configuration whose x exceeds
             the largest grid level is skipped); extend the grid with G0L_XL."""
import ast
S = open('levelZ_rebuilt.py', encoding='utf-8').read()
def rep(old, new, cnt=1):
    global S
    assert S.count(old) == cnt, (S.count(old), old[:90])
    S = S.replace(old, new)

# 1. containment: x^z in place of x^psi
old = "        R22T3 = (R22Q if N == 4 else R22)\n"
new = old + """        if os.environ.get('G0W_XZ', '0') == '1':                          # G0w: the containment check (x^z for x^psi, x^psi_q)
            for m__ in list(R22): R22[m__] = 1.0
            for m__ in list(R22Q): R22Q[m__] = 1.0
"""
rep(old, new)

# 2. the zeroth-order forms with L0 per face
old = "                ONE0 = os.environ.get('G0V_ONE', '0') == '1'; ONE0REC = {}\n"
new = old + """                L0G = [float(s__) for s__ in os.environ.get('G0W_L0G', '').split(',') if s__]        # G0w: L0 per face from this grid
                if L0G:
                    assert ONE0 and any(abs(L__ - L0V) < 1e-12 for L__ in L0G), 'G0W_L0G needs G0V_ONE=1 and G0V_L0 in the grid'
                L0X = [L__ for L__ in L0G if abs(L__ - L0V) > 1e-12]; RFLNL = {L__: [] for L__ in L0X}; G0W_EX = [[]]
                L0ORD = [L0V] + L0X                                              # the candidate blocks: 3 forms at each L0, in this order
"""
rep(old, new)
rep("""                def fam00(TS_):
                    LM_, LWp_ = famLM(TS_, 4)
                    lF_ = LM_[:, :, 0, :].max(axis=2) - L0V * (vv[None, :] - vv[0])
""", """                def fam00(TS_, L_=None):
                    L_ = L0V if L_ is None else L_
                    LM_, LWp_ = famLM(TS_, 4)
                    lF_ = LM_[:, :, 0, :].max(axis=2) - L_ * (vv[None, :] - vv[0])
""")
rep("""                        if U_W0F is not None:
                            u_ = U_W0F * uold_
                            return u_, gf_(u_), gh_(u_), FW_(u_)
""", """                        if U_W0F is not None:
                            assert not L0X
                            u_ = U_W0F * uold_
                            return u_, gf_(u_), gh_(u_), FW_(u_)
""")
rep("""                        u_ = np.exp(bl)
                        return u_, gf_(u_), gh_(u_), FW_(u_)
""", """                        u_ = np.exp(bl)
                        G0W_EX[0] = [(lambda m__: (m__[1](u_), m__[2](u_)))(mk_(XS_, kmu_, L__ + 4 * P21LG)) for L__ in L0X]   # G0w: the other L0 at this u_0
                        return u_, gf_(u_), gh_(u_), FW_(u_)
""")
rep("""                                RFIN[(mu_, t_, 'h')] = len(RFLN); RFLN.append(RSr(np.log(R ** -3 * ghn_)))
""", """                                RFIN[(mu_, t_, 'h')] = len(RFLN); RFLN.append(RSr(np.log(R ** -3 * ghn_)))
                                for L__, (gfL__, ghL__) in zip(L0X, G0W_EX[0]):
                                    RFLNL[L__].append(RSr(np.log(R ** -3 * gfL__))); RFLNL[L__].append(RSr(np.log(R ** -3 * ghL__)))
""")
old = "                lWn_, lFn_, lFnx_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', ((RFL + ([] if U_EXACT0 else RFLN)) if RFB is not None else []), wL=L0V); TSn0_ = FACE_LAST[0]\n"
new = old + """                FOL = {}
                for L__ in L0X:                                                  # G0w: the candidate forms searched at each other L0
                    lWaL_, _, lFaL_, _, _ = faceopt(4, RSr(np.log(gSo)), 'past', RFLNL[L__], wL=L__); TSaL_ = FACE_LAST[0]
                    lWnL_, _, lFnxL_, _, _ = faceopt(4, RSr(np.log(gSl)), 'past', RFLNL[L__], wL=L__); TSnL_ = FACE_LAST[0]
                    FOL[L__] = (lWaL_, lFaL_, TSaL_, lWnL_, lFnxL_, TSnL_)
"""
rep(old, new)
old = """                    if ONE0:                                                     # G0v: C_(0,0) on S_a at each candidate form of the zeroth-order family
                        C00c_ = [fam00(T_) for T_ in (TSa0_, TSn0_, TSr0_)]
"""
new = """                    FOLR = {}
                    for L__ in L0X:
                        lWrL_, _, lFxrL_, _, _ = faceopt(4, RFL[RFI[(mu_, tr_, 'f')]], 'past', [RFLNL[L__][RFIN[k_]] for k_ in keys_], wL=L__); FOLR[L__] = (lWrL_, lFxrL_, FACE_LAST[0])
                    if ONE0:                                                     # G0v: C_(0,0) on S_a at each candidate form of the zeroth-order family
                        C00c_ = [fam00(T_) for T_ in (TSa0_, TSn0_, TSr0_)] + [fam00(T_, L__) for L__ in L0X for T_ in (FOL[L__][2], FOL[L__][5], FOLR[L__][2])]
"""
rep(old, new)
old = "                            cands0_[k_] = [cnd(lWa_, lFa_[1 + i_]), cnd(lWn_, lFnx_[i_]), cnd(lWr_, lFxr_[j_])]\n"
new = old + """                            for L__ in L0X:
                                iL__ = RFIN[(mu_, t_, k_)]; jL__ = keys_.index((mu_, t_, k_))
                                cands0_[k_] = cands0_[k_] + [cnd(FOL[L__][0], FOL[L__][1][iL__]), cnd(FOL[L__][3], FOL[L__][4][iL__]), cnd(FOLR[L__][0], FOLR[L__][1][jL__])]
"""
rep(old, new)
old = "                                                      C00_sup=float(np.log10(C00o_.max() / C00x.max())), csel=[float(z_) for z_ in out_['f'][1]])\n"
new = old + """                            if L0X:
                                ONE0REC[(mu_, t_)]['L0frac'] = {'%g' % L__: float((ks_ // 3 == i__).mean()) for i__, L__ in enumerate(L0ORD)}
"""
rep(old, new)

# 3. prices: s_flat freed from the threshold; x capped elsewhere than 1/4
rep("                        s0 = min(sb, 1 / (2 * S_K3S * k3n.max()))\n",
    "                        s0 = (1 / (2 * S_K3S * k3n.max())) if os.environ.get('G0W_SBF', '0') == '1' else min(sb, 1 / (2 * S_K3S * k3n.max()))\n")
old = """                    xa = min(s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0), 0.25)
                    assert xa <= max(XL) + 1e-12
"""
new = """                    XCAP_ = os.environ.get('G0W_XCAP')
                    xa = min(s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0), 0.25 if XCAP_ is None else float(XCAP_))
                    if XCAP_ is not None and xa > max(XL) + 1e-12:
                        continue
                    assert xa <= max(XL) + 1e-12
"""
rep(old, new)
ast.parse(S)
open('levelG.py.tmp', 'w', encoding='utf-8').write(S)
import os
os.replace('levelG.py.tmp', 'levelG.py')
print('levelG.py written', len(S))
