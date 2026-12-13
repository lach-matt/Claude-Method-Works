"""G0x: levelX.py (md5 44a5c1e8) -> levelX2.py. Adds G0X_MULTI, inert when unset (then levelX2.py runs levelX.py's path):
G0X_MULTI=v,sf,cv,...  besides the run's own rule (row['rule'], from the run's switches), the rule is evaluated again on the
same constants in further modes, each kept apart (row['rule_<mode>'], row['rule_th_<mode>']):
  v   s1 = s1^v = min(s0/2, c_* kappa/2, the run's cap), the old threshold path (x^z clamped at 1/4 as in levelG.py); with P23FREE
      off this is the run's own rule again;
  sf  the run's own s1 choice with S_F halved in the closing (the price G0U_SFS = 0.5, which acts only in the rule);
  cv  the run's own s1 choice with eps's rho coefficient halved (the price G0V_CVRS = 0.5, which acts only in the rule).
Only the rule loop reads these: every constant is formed once, before it, so a mode gives what a run with that one switch
changed would give, provided that switch acts only in the rule (P23FREE, P23SB, G0U_SFS, G0V_CVRS do; checked by reading).
Written atomically and ast-checked."""
import ast, hashlib, os
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'levelX.py'); DST = os.path.join(D, 'levelX2.py')
s = open(SRC).read()
assert hashlib.md5(s.encode()).hexdigest().startswith('44a5c1e8'), 'source md5'
def rep(old, new, n=1):
    global s
    k = s.count(old)
    assert k == n, (k, old[:90])
    s = s.replace(old, new)
rep("    RBEST, RBEST2 = {}, {}\n",
    "    RBEST, RBEST2 = {}, {}\n"
    "    G0XM = [m_ for m_ in os.environ.get('G0X_MULTI', '').split(',') if m_]                    # G0x: further rule modes\n"
    "    assert all(m_ in ('v', 'sf', 'cv') for m_ in G0XM), G0XM\n"
    "    MRB = {m_: ({}, {}) for m_ in G0XM}\n")
# the loop over (P, s1) becomes a loop over (P, s1, mode)
old_it = """                        for s_v in sorted(cs_):
                            yield P_, S_S1M * s_v
                for P, s1 in _p23it():
"""
new_it = """                        for s_v in sorted(cs_):
                            yield P_, S_S1M * s_v
                MD_ = [('', P23FREE, U_SFS, CVRS)] + [(m_, (False if m_ == 'v' else P23FREE), (0.5 if m_ == 'sf' else U_SFS), (0.5 if m_ == 'cv' else CVRS)) for m_ in G0XM]
                def _g0xit():
                    for md_ in MD_:
                        for P_, s1_ in (_p23it() if md_[1] == P23FREE else ((P__, S_S1M * min(P__['s0'] / 2, cstar * KAP / 2, capv)) for P__ in PRE)):
                            yield P_, s1_, md_
                for P, s1, MDX in _g0xit():
                    P23FREE_, U_SFS_, CVRS_ = MDX[1], MDX[2], MDX[3]
                    RB_, RB2_ = (RBEST, RBEST2) if MDX[0] == '' else MRB[MDX[0]]
"""
rep(old_it, new_it)
# within the body: the mode's switches and dicts
i0 = s.index(new_it) + len(new_it); i1 = s.index("            kb = RBEST.get((1.0, '-'))")
body = s[i0:i1]
for a, b, n in (("                    if P23FREE:\n", "                    if P23FREE_:\n", 1),
                ("math.log(U_SFS)", "math.log(U_SFS_)", 1),
                ("* CVRS          #", "* CVRS_         #", 1),
                ("RBEST2", "RB2_", 3),
                ("RBEST", "RB_", 9)):
    assert body.count(a) == n, (a, body.count(a))
    body = body.replace(a, b)
s = s[:i0] + body + s[i1:]
rep("        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}\n",
    "        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}\n"
    "        for m_, (rb_, rb2_) in MRB.items():                                                    # G0x: the further modes\n"
    "            row['rule_' + m_] = {'%g|%s' % k: v for k, v in rb_.items()}\n"
    "            row['rule_th_' + m_] = {'%g|%s|%g|%g' % k: v for k, v in rb2_.items()}\n")
ast.parse(s)
tmp = DST + '.tmp'
open(tmp, 'w').write(s); os.replace(tmp, DST)
print('wrote', DST, hashlib.md5(s.encode()).hexdigest())
