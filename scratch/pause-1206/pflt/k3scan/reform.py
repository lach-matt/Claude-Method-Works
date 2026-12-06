"""PREFLIGHT: re-form k3's proved lower end (k3b.k3 in Ball arithmetic, RIG-LIE2's, imported read-only) from the stored
T-word lower letters of scan_<case>_<tag>.npz at any (s_b, theta, mu).  Only points proved in D^kappa (sure) count.
usage: reform.py CASE MU TAG[,TAG..] [table|SB:THnum/THden ...]"""
import sys, os, json, numpy as np
from fractions import Fraction
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1'
sys.path.insert(0, S + '/rig4l2')
import k3b as KB
D = os.path.dirname(os.path.abspath(__file__))
def load(case, tags):
    Ps, L, LR, H, sure = [], [], [], [], []
    for t in tags:
        z = np.load(os.path.join(D, 'scan_%s_%s.npz' % (case, t)))
        Ps.append(z['P']); L.append(z['L']); LR.append(z['LR']); H.append(z['H']); sure.append(z['sure'])
    return (np.concatenate(Ps), np.concatenate(L, axis=1), np.concatenate(LR, axis=1), np.concatenate(H, axis=1),
            np.concatenate(sure))
def klow(Z, sb, th, mu):
    P, L, LR, H, sure = Z
    fr = Fraction(th).limit_denominator(64)
    nu = KB.dec(mu).pow(fr.numerator / fr.denominator)
    KB.k3(L[0], L[1], L[2], LR, H, KB.dec(sb), nu)
    k = np.where(sure, KB.k3.lower, -np.inf)
    i = int(np.argmax(k))
    return float(k[i]), P[i].tolist()
THL = [0.5, 0.625, 0.6875, 0.75, 0.8125, 0.875, 1.0]
SBL = [0.01, 1e-3, 3e-4, 1e-4, 1e-6]
if __name__ == '__main__':
    case, mu, tags = sys.argv[1], float(sys.argv[2]), sys.argv[3].split(',')
    Z = load(case, tags)
    print('%s mu %g: %d points, %d sure' % (case, mu, len(Z[0]), int(Z[4].sum())))
    for a in sys.argv[4:]:
        if a == 'table':
            tab = {}
            for th in THL:
                row = []
                for sb in SBL:
                    v, p = klow(Z, sb, th, mu); row.append(v); tab['%g|%g' % (th, sb)] = v
                print('  th %-7g ' % th + ' '.join('%10.2f' % v for v in row))
            json.dump(dict(case=case, mu=mu, tags=tags, table=tab), open(os.path.join(D, 'L_%s.json' % case), 'w'), indent=1)
        else:
            sb, th = a.split(':'); sb = float(sb); th = float(Fraction(th))
            v, p = klow(Z, sb, th, mu)
            print('  sb %g th %g: L = %.2f at %s' % (sb, th, v, p))
