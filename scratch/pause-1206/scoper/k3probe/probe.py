"""SCOPE-R probe: k3 lower end at RIG-LIE2's final L points (their proved lower letters, finalpts.json),
re-formed with COMB27's (s_b, theta, mu) per case.  k3 is nondecreasing in every letter, and the point is
proved in D^kappa, so the result is a proved lower bound of K3 at COMB27's constants."""
import json, sys
import numpy as np
import k3b as KB
from k3b import dec
F = json.load(open(sys.argv[1]))
def run(key, sb, th, mu):
    lw = F[key]['low']
    sbB = dec(sb); nu = dec(mu).pow(th)
    KB.k3(np.array([lw['L'][0]]), np.array([lw['L'][1]]), np.array([lw['L'][2]]),
          [np.array([v]) for v in lw['LR']], [np.array([v]) for v in lw['H']], sbB, nu)
    return float(KB.k3.lower[0])
# RIG-LIE2's own constants (reproduce L) and COMB27's (A-APPC4 1.2 / NOTES)
rows = [('1A', 'RIG-LIE2', '1e-4', 11/16, '1e-5'), ('1A', 'COMB27', '3e-4', 0.6875, '1e-5'),
        ('2A', 'RIG-LIE2', '1e-4', 11/16, '3e-5'), ('2A', 'COMB27', '1e-4', 0.75, '3e-5'),
        ('1S', 'RIG-LIE2', '3e-4', 3/4, '1e-6'), ('1S', 'COMB27', '1e-3', 0.75, '1e-6'),
        ('2S', 'RIG-LIE2', '1e-4', 13/16, '3e-6'), ('2S', 'COMB27-opt', '1e-4', 0.875, '3e-6'),
        ('2S', 'COMB27-pins', '1e-4', 0.8125, '3e-6')]
out = []
for key, tag, sb, th, mu in rows:
    v = run(key, sb, th, mu)
    out.append(dict(case=key, consts=tag, sb=sb, theta=th, mu=mu, k3_lower=v))
    print('%s %-12s sb=%s th=%.4f mu=%s  k3 >= %.2f' % (key, tag, sb, th, mu, v), flush=True)
json.dump(out, open('probe_out.json', 'w'), indent=1)
