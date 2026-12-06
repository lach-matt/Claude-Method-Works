# PREFLIGHT patch 7: record the (f, rho) Pareto front over EVERY row the rule evaluates at cr = 1 (inert: adds row['pfront'] only).
# usage: python3 patch7.py levelM_pf5.py levelM_pf7.py
import sys
src = open(sys.argv[1]).read()
def rep(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a[:60]); src = src.replace(a, b)
rep("    RBEST, RBEST2 = {}, {}\n",
    "    RBEST, RBEST2 = {}, {}\n    PFRONT = []                                                   # PREFLIGHT patch 7\n"
    "    def _pf_prune(L_):\n        L_.sort(key=lambda p: (-p[0], -p[1])); o_ = []; b_ = -1e300\n"
    "        for p in L_:\n            if p[1] > b_ + 1e-12: o_.append(p); b_ = p[1]\n        return o_\n")
rep("                                  if kk2 not in RBEST2 or mm > RBEST2[kk2][0]:\n                                      RBEST2[kk2] = rec\n",
    "                                  if kk2 not in RBEST2 or mm > RBEST2[kk2][0]:\n                                      RBEST2[kk2] = rec\n"
    "                                  if kk == (1.0, '-'):                     # PREFLIGHT patch 7\n"
    "                                      PFRONT.append((rec[1], rec[2], rec[5], rec[7], rec[9], rec[11], rec[22], rec[13], rec[21]))\n"
    "                                      if len(PFRONT) > 40000: PFRONT[:] = _pf_prune(PFRONT)\n")
rep("        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}\n",
    "        row['rule_th'] = {'%g|%s|%g|%g' % k: v for k, v in RBEST2.items()}\n"
    "        row['pfront'] = _pf_prune(PFRONT)                         # PREFLIGHT patch 7: (lf, lr, th, t2, sb, split, x, s1, xa), log10\n")
open(sys.argv[2], 'w').write(src)
