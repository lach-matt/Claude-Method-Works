# PREFLIGHT item 8: per-element targets rho_ij = rho_t / (2 G^rho_ij) (P-RES2 meas_tables, v4, read) against the production's
# expected B3 (estimated, from B-SOLV 12/12.L/12.M), and in D* the quantum p that B-SOLV's ratio Lambda3/q = 1e27..2e28 needs
# for Lambda3 <= rho_ij / 10.  usage: item8.py CASE RHO_T [RHO_T ...]   (RHO_T as log10, e.g. -20.52)
import sys, math
F = {'1A': {(1, 1): 0.527, (1, 2): 0.324, (2, 1): 2.187, (2, 2): 1.830},
     '2A': {(1, 1): 0.527, (1, 2): 0.296, (2, 1): 2.187, (2, 2): 1.745},
     '1S': {(1, 1): 1.172, (1, 2): 0.907, (2, 1): 2.777, (2, 2): 2.452, (3, 1): 3.492, (3, 2): 3.966},
     '2S': {(1, 1): 2.187, (1, 2): 1.745, (2, 1): 3.492, (2, 2): 3.017}}
case = sys.argv[1]
for a in sys.argv[2:]:
    rt = float(a); out = []
    for ij, g in F[case].items():
        r = rt - g
        if case in ('1A', '2A'):
            out.append('%s %.3f m %.2f' % (ij, r, r - math.log10(1.2e-24)))
        else:
            out.append('%s %.3f p %d-%d' % (ij, r, math.ceil(27 - (r - 1) - 1e-9), math.ceil(math.log10(2e28) - (r - 1) - 1e-9)))
    print(case, 'rho_t %.2f:' % rt, '; '.join(out))
