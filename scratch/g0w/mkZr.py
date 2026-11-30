"""Build levelZ.py from p21n/levelY.py (P-GRD21's program, unchanged there; switched off it is G0v's program).
P22NL=1 : the nonlinear parts of the l's (the numerators x of (43n)^(1/2) x/(1 - x) in l_D, l_J, and of 7 x (k1 + 2)/(1 - x)
          in [l(V_2)]_t at level four) multiplied by R22[mu] := max over s_flat and theta of sup k3^b / sup k3, where
          k3^b := 1.6 max_j (cb_j + sum_(jj<j) mu^((j-jj)/2) bl[j][jj] (cb_jj + 1)), cb_n := c^nat_n(mu) - (1 - mu^(1/2)) c^nat_n(0),
          and k3 is the absorption constant of the chosen set (k3^nat(nu), nu = mu^theta at level four; k3^nat(mu) or k3^nat at N >= 6).
          So x R22 >= x^b = s1 (5/8)(1 - s1)^-1 sup k3^b whenever x >= x^z.  (P-GRD22, the nonlinear terms at their own orders.)
P22NLS  : a hypothetical extra scaling of the same numerators (a price, not a theorem), default 1."""
import ast
S = open('levelY.py', encoding='utf-8').read()
def rep(old, new, cnt=1):
    global S
    assert S.count(old) == cnt, (S.count(old), old[:80])
    S = S.replace(old, new)

old = "        L2M = {nu: np.maximum(nu * Lk[1], nu ** 1.5 * Lk[2]) for nu in NUS}\n"
new = old + '''        P22NL = os.environ.get('P22NL', '0') == '1'; P22F = os.environ.get('P22F', '1') == '1'; P22NLS = float(os.environ.get('P22NLS', '1'))
        R22 = {}; R22REC = {}; R22Q = {}
        for mu_ in MUS:
            rmax_ = 0.0
            for sb_ in SBLIST:
                Bm_ = C2.Nat(Lk, LR, sb_, mu_); B0_ = C2.Nat(Lk, LR, sb_, 0.0)
                csm_ = [C2.c2(n_, Bm_) + sb_ * C2.c3(n_, Bm_) for n_ in range(N + 1)]
                cs0_ = [C2.c2(n_, B0_) + sb_ * C2.c3(n_, B0_) for n_ in range(N + 1)]
                g1_ = 1 + 2 * sb_
                def bgbar_(k_, B_=Bm_, g1_=g1_):
                    if k_ == 0:
                        return C2.G0C
                    acc_ = 0.0
                    for a_ in C2.compositions(k_):
                        m_ = math.factorial(k_)
                        for ai_ in a_:
                            m_ //= math.factorial(ai_)
                        p_ = 1.0
                        for ai_ in a_:
                            p_ = p_ * B_.L[ai_]
                        acc_ = acc_ + m_ * g1_ ** (len(a_) + 1) * p_
                    return acc_
                cE_ = [(CG.S(n_, 3, [Bm_.lm, Bm_.lm, None]) - 1) + sb_ * (CG.S(n_, 4, [bgbar_, Bm_.lm, Bm_.lm, None]) - C2.G0C) for n_ in range(N + 1)]
                if P22F:
                    cb_ = [math.sqrt(mu_) * csm_[n_] + (1 - math.sqrt(mu_)) * cE_[n_] for n_ in range(N + 1)]
                    partA_ = [1.6 * math.sqrt(mu_) * csm_[j_] for j_ in range(N)]
                    partB_ = [1.6 * (1 - math.sqrt(mu_)) * cE_[j_] for j_ in range(N)]
                else:
                    cb_ = [csm_[n_] - (1 - math.sqrt(mu_)) * cs0_[n_] for n_ in range(N + 1)]
                    partA_ = [1.6 * math.sqrt(mu_) * cs0_[j_] for j_ in range(N)]
                    partB_ = [1.6 * (csm_[j_] - cs0_[j_]) for j_ in range(N)]
                partQ_ = [1.6 * sum(mu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (cb_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]
                k3b_ = np.max(np.array([partA_[j_] + partB_[j_] + partQ_[j_] for j_ in range(N)]), axis=0)
                for th_ in thl:
                    if N == 4:
                        nu_ = mu_ ** th_; Bn_ = C2.Nat(Lk, LR, sb_, nu_)
                        csn_ = [C2.c2(n_, Bn_) + sb_ * C2.c3(n_, Bn_) for n_ in range(N + 1)]
                        k3c_ = 1.6 * np.max(np.array([csn_[j_] + sum(nu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (csn_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                    elif th_ == 0.0:
                        B1_ = C2.Nat(Lk, LR, sb_, 1.0); cs1_ = [C2.c2(n_, B1_) + sb_ * C2.c3(n_, B1_) for n_ in range(N + 1)]
                        k3c_ = 1.6 * np.max(np.array([cs1_[j_] + sum(bl[j_][jj_] * (cs1_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                    else:
                        k3c_ = 1.6 * np.max(np.array([csm_[j_] + sum(mu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (csm_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                    rat_ = float(k3b_.max() / k3c_.max()); rmax_ = max(rmax_, rat_)
                    if N == 4:
                        cEq_ = [(CG.S(n_, 3, [Bn_.lm, Bn_.lm, None]) - 1) + sb_ * (CG.S(n_, 4, [lambda k_, B_=Bn_: bgbar_(k_, B_), Bn_.lm, Bn_.lm, None]) - C2.G0C) for n_ in range(N + 1)]
                        cbq_ = [math.sqrt(nu_) * csn_[n_] + (1 - math.sqrt(nu_)) * cEq_[n_] for n_ in range(N + 1)]
                        k3bq_ = 1.6 * np.max(np.array([cbq_[j_] + sum(nu_ ** ((j_ - jj_) / 2) * bl[j_][jj_] * (cbq_[jj_] + 1) for jj_ in range(j_)) for j_ in range(N)]), axis=0)
                        rq_ = float(k3bq_.max() / k3c_.max()); R22Q[mu_] = max(R22Q.get(mu_, 0.0), rq_)
                    ipb_ = int(np.argmax(k3b_)); jb_ = int(np.argmax(np.array([partA_[j_] + partB_[j_] + partQ_[j_] for j_ in range(N)])[:, ipb_]))
                    R22REC['%g|%g|%g' % (mu_, sb_, th_)] = dict(k3=float(k3c_.max()), k3b=float(k3b_.max()), ratio=rat_, j_at=jb_,
                        A=float(partA_[jb_][ipb_]), B=float(partB_[jb_][ipb_]), Q=float(partQ_[jb_][ipb_]),
                        cs0=[float(np.max(c_)) for c_ in cs0_], cE=[float(np.max(c_)) for c_ in cE_], fine=P22F, csm=[float(np.max(c_)) for c_ in csm_],
                        Qplus1=float(1.6 * sum(mu_ ** ((jb_ - jj_) / 2) * bl[jb_][jj_][ipb_] for jj_ in range(jb_))))
            R22[mu_] = rmax_
        row.setdefault('p22', {})['%d' % N] = dict(R22={'%g' % m_: v_ for m_, v_ in R22.items()}, R22Q={'%g' % m_: v_ for m_, v_ in R22Q.items()}, rec=R22REC, on=P22NL, nls=P22NLS)
        R22T3 = (R22Q if N == 4 else R22)
        print('[%s] P22 R22 %s' % (TAG, {'%g' % m_: round(v_, 5) for m_, v_ in R22.items()}), flush=True)
        R22F = (lambda mu__: P22NLS * (R22[mu__] if P22NL else 1.0))
'''
rep(old, new)
rep("            lD = K_ * (1 + P21NL * s2 * SQ(43 * n) * x / (1 - x))\n",
    "            lD = K_ * (1 + P21NL * R22F(mu) * s2 * SQ(43 * n) * x / (1 - x))\n")
rep("P21NL * s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - x)\n", "P21NL * R22F(mu) * s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - x)\n")
rep("FA * SQ(49 / 2) * ALM2[mu] + 7 * x * (k1m[2] + 2) / (1 - x))", "FA * SQ(49 / 2) * ALM2[mu] + 7 * x * R22F(mu) * (k1m[2] + 2) / (1 - x))")

# 3. prices, not theorems: P22T3=1 the absorption of the low quantities at a point (1/(1 - x) of the entries of C_P, C_inf)
#    with x R22 in place of x; P22T2=1 the recovery of one word ((k1 + 2x)/(1 - x) in kA, lambda_t, lambda_t2) likewise.
rep("                fx = 1 / (1 - x); C1 = C1W", "                fx = 1 / (1 - x * (R22T3[mu] if os.environ.get('P22T3', '0') == '1' else 1.0)); C1 = C1W")
rep("                    lamt = (face(k1mu) + 2 * x) / (1 - x); lamt2 = (face(k1m[2]) + 2 * x) / (1 - x)\n",
    "                    xT2_ = x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else 1.0)\n                    lamt = (face(k1mu) + 2 * xT2_) / (1 - xT2_); lamt2 = (face(k1m[2]) + 2 * xT2_) / (1 - xT2_)\n")
rep("                d['kA'] = (k1mu + 2 * x) / (1 - x)\n", "                d['kA'] = (k1mu + 2 * x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else 1.0)) / (1 - x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else 1.0))\n")
ast.parse(S)
open('levelZ_rebuilt.py', 'w', encoding='utf-8').write(S)
print('levelZ.py written', len(S))
