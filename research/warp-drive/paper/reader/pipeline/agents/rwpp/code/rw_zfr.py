# R-WPP: range of the dumped zfr (the evaluator's z) per case, against g1 = 1 + 2 sb and 2.
# Decides whether kB = max(z, g1) and max(z, 2) differ at any node.  Usage: python3 rw_zfr.py DUMP sb ...
import sys, json
import numpy as np
out = {}
a = sys.argv[1:]
for dump, sb in zip(a[0::2], a[1::2]):
    D = np.load(dump, allow_pickle=True)
    z = np.asarray(D['zfr'], dtype=float).ravel()
    g1 = 1 + 2 * float(sb)
    out[dump.split('/')[-1]] = dict(n=int(z.size), zmin=float(z.min()), zmax=float(z.max()),
                                    n_below_g1=int((z < g1).sum()), n_below_2=int((z < 2).sum()), g1=g1)
print(json.dumps(out, indent=1))
