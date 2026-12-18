"""R-WPP m2: the per-request cache of WPPProvider against an id(C) reused by a later cell set.
One provider is asked for 'Kal' (a name the store does not keep, so the per-request path) on 60 short-lived cell sets
in turn, each made, asked and dropped, as a sequence of steps would; where a set has the id of an earlier one, the
answer is compared with a fresh provider's for the same cells.  CPython may give a new cell set the address of the one just dropped, and the cache is keyed on
id(C) and a hash of the ids, so it can return the earlier set's enclosure for different boxes.
usage: python3 rw_idreuse.py CODEDIR   (S/rwpp/code = WPP's code, S/rwpp/code_fix = with the fix)"""
import sys, os, json
sys.path.insert(0, os.path.abspath(sys.argv[1]))
import numpy as np
import wpp as W
import wpp_tests as T

n = 50
fp = T._t6_base()
wp = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875)
ids = np.arange(n)
seen = set(); reused = 0; wrong = 0; below = 0
for t in range(60):
    c = T._Cells(n, np.random.default_rng(1000 + t))
    r = id(c) in seen; seen.add(id(c))
    got = wp.cell('Kal', c, ids)
    if r:
        reused += 1
        ref = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875).cell('Kal', c, ids)
        bad = not (np.array_equal(got.lo, ref.lo) and np.array_equal(got.hi, ref.hi))
        wrong += bad; below += int(np.sum(got.hi < ref.hi))
    del c, got
print(json.dumps(dict(code=sys.argv[1], cell_sets=60, id_reused=int(reused), answers_not_equal_fresh=int(wrong),
                      cells_with_upper_end_below_fresh=int(below))))
