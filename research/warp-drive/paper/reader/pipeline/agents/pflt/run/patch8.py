# PREFLIGHT patch 8: PF_K3SET=1 replaces K3 by PF_K3FAC x L(theta, s_b) (the cover's bound) instead of flooring it.
# usage: python3 patch8.py levelM_pf7.py levelM_pf8.py
import sys
src = open(sys.argv[1]).read()
a = "                            k3m_ = max(k3m_, PF_K3FAC * _Lk)\n"
assert src.count(a) == 1
src = src.replace(a, "                            k3m_ = (PF_K3FAC * _Lk) if os.environ.get('PF_K3SET') == '1' else max(k3m_, PF_K3FAC * _Lk)   # patch 8\n")
open(sys.argv[2], 'w').write(src)
