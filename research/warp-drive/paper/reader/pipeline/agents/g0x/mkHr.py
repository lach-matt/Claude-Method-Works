# P-GRD23 writer: patch levelG.py (G0w) into levelH.py. Switches (all off by default -> levelH == levelG behaviour):
#  P23TH=1   new caps of the quasilinear term: per unit theta_1 inf 2 c k'/(c^2+k'^2), per unit theta_2 inf 2 k c/(1+k^2 c^2)
#  P23FREE=1 s_1 free: candidates s_1 = min(cap, x/(5/8 k3 + x)) for x in the x grid; true x^z(s_1) used (must be < 1)
#  P23SB=1   cap s_flat in place of s_flat/2 (with P23FREE)
#  P23REC=1  x^psi in the J-parts of the bound of the second derivatives (denominators and 2x), rho parts keep x^z
import ast, sys
src = open('levelG_copy.py').read()
def rep(old, new, cnt=1):
    global src
    n = src.count(old)
    assert n == cnt, (old[:80], n)
    src = src.replace(old, new)
rep("""    c2coef = float((KAP * c / (1 + KAP * c)).min()) / SQ2h                # cap on Sigma_2 per unit vartheta_2
""", """    c2coef = float((KAP * c / (1 + KAP * c)).min()) / SQ2h                # cap on Sigma_2 per unit vartheta_2
    if os.environ.get('P23TH', '0') == '1':                                # P-GRD23: the sharp constant of the quasilinear term
        c1coef = float((2 * c * KAP / (c ** 2 + KAP ** 2)).min()); c2coef = float((2 * KAP * c / (1 + (KAP * c) ** 2)).min())
""")
rep("""                for P in PRE:
                    s1 = S_S1M * min(P['s0'] / 2, cstar * KAP / 2, capv)
""", """                P23FREE = os.environ.get('P23FREE', '0') == '1'; P23SB = os.environ.get('P23SB', '0') == '1'
                def _p23it():
                    for P_ in PRE:
                        if not P23FREE:
                            yield P_, S_S1M * min(P_['s0'] / 2, cstar * KAP / 2, capv); continue
                        smax_ = min(P_['sb'] if P23SB else P_['sb'] / 2, cstar * KAP / 2, capv)
                        cs_ = set()
                        for xg_ in XL:
                            if xg_ <= 0 or xg_ >= 1: continue
                            sx_ = xg_ / (0.625 * P_['k3'] + xg_) if ZON else xg_ / P_['k3']
                            cs_.add(min(smax_, sx_))
                        for s_v in sorted(cs_):
                            yield P_, S_S1M * s_v
                for P, s1 in _p23it():
""")
rep("""                    xa = min(s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0), 0.25 if XCAP_ is None else float(XCAP_))
""", """                    xa = min(s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0), 0.25 if XCAP_ is None else float(XCAP_))
                    if P23FREE:
                        xa = s1 * P['k3'] * (0.625 / (1 - s1) if ZON else 1.0)
                        if xa >= 1 or xa > max(XL) + 1e-12:
                            continue
""")
# P23REC: J-part denominators with x^psi = x R22[mu]
rep("""            lD = K_ * (1 + P21NL * R22F(mu) * s2 * SQ(43 * n) * x / (1 - x))
            lJ = math.sqrt(mu) * (K_ * DZP + RS) + s3 * FA * SQ(43 * n / 2) * ALM[mu] + P21NL * R22F(mu) * s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - x)
""", """            xd_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x      # P-GRD23: 1 - x^psi in the J-parts
            lD = K_ * (1 + P21NL * R22F(mu) * s2 * SQ(43 * n) * x / (1 - xd_))
            lJ = math.sqrt(mu) * (K_ * DZP + RS) + s3 * FA * SQ(43 * n / 2) * ALM[mu] + P21NL * R22F(mu) * s2 * SQ(43 * n) * x * (kp - K_ + 2) / (1 - xd_)
""")
rep("""7 * x * R22F(mu) * (k1m[2] + 2) / (1 - x))   # [l(V_2)]_t""", """7 * x * R22F(mu) * (k1m[2] + 2) / (1 - (x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x)))   # [l(V_2)]_t""")
rep("""xT2_ = x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else 1.0)""", """xT2_ = x * (R22[mu] if (os.environ.get('P22T2', '0') == '1' or os.environ.get('P23REC', '0') == '1') else 1.0)""")
rep("""d['kA'] = (k1mu + 2 * x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else 1.0)) / (1 - x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else 1.0))""",
    """_t2 = (os.environ.get('P22T2', '0') == '1' or os.environ.get('P23REC', '0') == '1'); d['kA'] = (k1mu + 2 * x * (R22[mu] if _t2 else 1.0)) / (1 - x * (R22[mu] if _t2 else 1.0))""")
ast.parse(src)
open('levelH_rebuilt.py.tmp', 'w').write(src)
import os; os.replace('levelH_rebuilt.py.tmp', 'levelH_rebuilt.py')
print('ok')
