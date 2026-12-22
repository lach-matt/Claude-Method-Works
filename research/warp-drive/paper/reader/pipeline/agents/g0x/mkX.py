"""G0x: levelH_rebuilt.py (the writer's levelH.py, rebuilt here from levelG.py by the writer's mkH.py; md5 20ad723f) -> levelX.py.
Adds, all inert unless their switch is set (so with every switch off levelX.py runs G0w's levelG.py path):
  G0X_CZ=1   containment: the old quasilinear factor (c1coef, c2coef as before P23TH), the single step s1 = s1^v through the
             P23FREE path (x^z computed exactly, no 0.25 clamp), and x^z in place of x^psi at every P23REC site (R22 := 1 there).
             The new least factors are still computed and recorded (caps c1new/c2new; per row capvn, sbv) so that one can check
             s1^v <= min(s_flat, c_* kappa/2, s_(theta,Theta)) and x^z < 1, i.e. that the old choice is admissible in the new theorem.
  G0N_CAPF   (existing price) now also scales HMAX, the bound on s1 used in k_sharp, (1-h)^-1 and k_tr: max(1, CAPF) * old HMAX,
             still capped at c_* kappa/2; with CAPF = 1 the product is exact and nothing changes.
Written atomically and ast-checked."""
import ast, hashlib, os, sys
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'levelH_rebuilt.py'); DST = os.path.join(D, 'levelX.py')
s = open(SRC).read()
assert hashlib.md5(s.encode()).hexdigest().startswith('20ad723f'), 'source md5'
def rep(old, new, n=1):
    global s
    k = s.count(old)
    assert k == n, (k, old[:90])
    s = s.replace(old, new)
# 0. helper
rep('def frakc(n, Lam, Lk=None):',
    "def _g0x_r22(v):                                                   # G0x containment: x^z in place of x^psi\n"
    "    return 1.0 if os.environ.get('G0X_CZ', '0') == '1' else v\n\n\n"
    'def frakc(n, Lam, Lk=None):')
# 1. both factors computed; the old one restored under G0X_CZ
old1 = "        c1coef = float((2 * c * KAP / (c ** 2 + KAP ** 2)).min()); c2coef = float((2 * KAP * c / (1 + (KAP * c) ** 2)).min())\n"
rep(old1, old1 +
    "    c1coef_new = float((2 * c * KAP / (c ** 2 + KAP ** 2)).min()); c2coef_new = float((2 * KAP * c / (1 + (KAP * c) ** 2)).min())   # G0x\n"
    "    c1coef_old = float((np.minimum(c, KAP) / (c + KAP)).min()) / SQ2h; c2coef_old = float((KAP * c / (1 + KAP * c)).min()) / SQ2h\n"
    "    if os.environ.get('G0X_CZ', '0') == '1':                               # G0x containment: the old quasilinear factor\n"
    "        c1coef, c2coef = c1coef_old, c2coef_old\n")
# 2. record both
old2 = "    print('[%s] u* %.2f: cap per unit vartheta: Sigma_1 %.3e Sigma_2 %.3e;"
rep(old2, "    row['caps'].update(c1new=c1coef_new, c2new=c2coef_new, c1old=c1coef_old, c2old=c2coef_old)   # G0x\n" + old2)
# 3. HMAX under the CAPF price
rep("        HMAX = min(float(cstar * KAP / 2), max(min(t1_ * c1coef, t2_ * c2coef) for (t1_, t2_) in PAIRS))",
    "        HMAX = min(float(cstar * KAP / 2), max(1.0, float(os.environ.get('G0N_CAPF', '1'))) * max(min(t1_ * c1coef, t2_ * c2coef) for (t1_, t2_) in PAIRS))")
# 4. the P23REC sites under containment
rep("xd_ = x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x",
    "xd_ = x * _g0x_r22(R22[mu]) if os.environ.get('P23REC', '0') == '1' else x")
rep("xT2_ = x * (R22[mu] if (os.environ.get('P22T2', '0') == '1' or os.environ.get('P23REC', '0') == '1') else 1.0)",
    "xT2_ = x * (R22[mu] if os.environ.get('P22T2', '0') == '1' else (_g0x_r22(R22[mu]) if os.environ.get('P23REC', '0') == '1' else 1.0))")
rep("(1 - (x * R22[mu] if os.environ.get('P23REC', '0') == '1' else x))",
    "(1 - (x * _g0x_r22(R22[mu]) if os.environ.get('P23REC', '0') == '1' else x))")
rep("d['kA'] = (k1mu + 2 * x * (R22[mu] if _t2 else 1.0)) / (1 - x * (R22[mu] if _t2 else 1.0))",
    "_r_ = R22[mu] if os.environ.get('P22T2', '0') == '1' else _g0x_r22(R22[mu]); d['kA'] = (k1mu + 2 * x * (_r_ if _t2 else 1.0)) / (1 - x * (_r_ if _t2 else 1.0))")
# 5. the single step s1^v through the FREE path under containment
rep("                        if not P23FREE:\n",
    "                        if not P23FREE or os.environ.get('G0X_CZ', '0') == '1':\n")
# 6. per row: the new cap and s_flat
rep("cK=cstar * KAP / 2, capv=capv, k3=P['k3'])",
    "cK=cstar * KAP / 2, capv=capv, k3=P['k3'], capvn=CAPF * min(t1 * c1coef_new, t2 * c2coef_new), sbv=P['sb'])")
ast.parse(s)
tmp = DST + '.tmp'
open(tmp, 'w').write(s); os.replace(tmp, DST)
print('wrote', DST, hashlib.md5(s.encode()).hexdigest())
