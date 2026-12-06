"""RIG-LIE task 3: from the proved enclosures of K3 = sup_(D^kappa) k3, sup k3^psi and sup k3^psi(nu) (bnbk3 results), the
largest s1 by lem:tl5-hfxi-theta (b) (which the last remark of sec:tl5-hfpi extends to index Pi) and the absorption
numbers of lem:tl5-hfxi-thresholds (b) formed with that s1, in outward Ball arithmetic.

    k3^Xi := the proved upper bound U of K3 (a valid k3^Xi >= sup k3);  k3^(psi,Xi), k3^(psi,Xi)(nu) likewise;
    s1 := the largest double with s1 <= cap and s1 < 8/(8 + 5 k3^Xi)       (lem:tl5-hfxi-theta (b), the brief's rule;
                                                                          cap = RIG-AUD1's exact caps, rounded down);
    x^z := (5/8)(1 - s1)^-1 s1 k3^Xi,  x^psi := (5/8)(1 - s1)^-1 s1 min(k3^(psi,Xi), k3^Xi),
    x^psi_q := (5/8)(1 - s1)^-1 s1 min(k3^(psi,Xi)(nu), k3^Xi).
Beside them, as a note only, the s1 of the superseded lem:tl5-hfxi-thresholds (b) taken by itself (index psi),
    s1^Xi := min(min(s_flat, 1/(2 k3^Xi))/2, c_* kappa_m/2, s_theta^Xi),
and at G0x's s1 (its floats), for comparison.  The interval printed for each x is [value with the lower end of the
sup, value with k3^Xi]: the first is a proved lower bound of the x formed with the true supremum, the second the number
the theorem uses.
usage: thresh.py RESULT_JSON [RESULT_JSON ...]   (bnbk3_*.json; each carries seed, dom, lower, upper, psi bounds)"""
import sys, json, math
from fractions import Fraction as Fr
import numpy as np
from ball import Ball, U

def _caps_exact():
    """the caps min(s_flat, c_* kappa_m/2, s_theta) in exact rationals, u* = -2 or -11/10 exactly (RIG-AUD1 thr_exact.py's
    formulas; the parameters th1, th2 read from rig2/thresholds.py's CASES as the exact dyadics they are)"""
    import os
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rig2', 'thresholds.py')).read()
    cases = eval(src[src.index('CASES = {') + 8: src.index('}', src.index('CASES = {')) + 1])
    K = Fr(1, 100)
    c = lambda u: (1 - 1 / (u * u)) / 2
    t1 = lambda cc: 2 * cc * K / (cc * cc + K * K)
    t2 = lambda cc: 2 * K * cc / (1 + K * K * cc * cc)
    out = {}
    for (N, seed, usf), (th1, th2, sb, th, mu, s1, xz, k3, capv) in cases.items():
        if N != 4: continue
        us = Fr(-2) if usf == -2.0 else Fr(-11, 10)
        cs, cm = c(us), c(Fr(-10))
        sth = min(Fr(th1) * t1(cm), Fr(th2) * t2(cs))
        out[(str(seed), 'A' if usf == -2.0 else 'S')] = (min(Fr(sb), cs * K / 2, sth), Fr(sb), cs * K / 2, sth)
    return out


CAPS = _caps_exact()
CAP_EXACT = {k: v[0] for k, v in CAPS.items()}
SFLAT = {('1', 'A'): Fr(1, 10**4), ('2', 'A'): Fr(1, 10**4), ('1', 'S'): Fr(3, 10**4), ('2', 'S'): Fr(1, 10**4)}
CSTAR = {'A': Fr(3, 8), 'S': Fr(21, 242)}
KAPPA_M = Fr(1, 100)
G0X = {('1', 'A'): (2741.631440272971, 7.002639089732373e-05, 0.12), ('2', 'A'): (13535.962741845364, 1.418423501073429e-05, 0.12),
       ('1', 'S'): (5620.005956065394, 1.735535883185363e-04, 0.6097134429850607), ('2', 'S'): (26013.316337004268, 4.920314670342486e-05, 0.8)}


def down(fr):
    x = float(fr)
    while Fr(x) > fr:
        x = math.nextafter(x, -math.inf)
    return x


def xnum(s1, k):
    """(5/8) s1 k / (1 - s1) as a Ball, s1 a double (exact), k a Ball"""
    s = Ball(np.array(s1))
    return s * k * 0.625 / (1.0 - s)


def iv(b):
    return [float(b.lower()), float(b.upper())]


def main(paths):
    out = {}
    for p in paths:
        r = json.load(open(p))
        key = (str(r['seed']), r['dom'])
        Lk, Uk = r['lower'], r['upper']
        Kup = Ball(np.array(Uk)); Klo = Ball(np.array(Lk))
        kpU = r.get('psi_upper'); kpL = r.get('psi_lower', 0.0)
        kqU = r.get('psinu_upper'); kqL = r.get('psinu_lower', 0.0)
        cap = down(CAP_EXACT[key])
        # 8/(8 + 5 k3^Xi), lower end; the largest double strictly below it
        b8 = 8.0 / (Kup * 5.0 + 8.0)
        b8lo = float(b8.lower())
        lim = math.nextafter(b8lo, -math.inf)
        s1 = min(cap, lim)
        rec = {'K3': [Lk, Uk], 'cap': cap, 'cap_exact': '%.25e' % CAP_EXACT[key], '8/(8+5K3Xi)_lower': b8lo,
               's1': s1, 's1_bound_by': 'cap' if cap <= lim else '8/(8+5k3Xi)'}
        xz = xnum(s1, Kup); xz_lo = xnum(s1, Klo)
        rec['x^z'] = [float(xz_lo.lower()), float(xz.upper())]
        for nm, kU, kL in (('x^psi', kpU, kpL), ('x^psi_q', kqU, kqL)):
            if kU is None:
                rec[nm] = rec['x^z']; rec[nm + '_k3'] = 'k3^(psi,Xi) := k3^Xi'
            else:
                kb = Ball(np.array(min(kU, Uk))); kl = Ball(np.array(min(kL, Lk)))
                rec[nm] = [float(xnum(s1, kl).lower()), float(xnum(s1, kb).upper())]
                rec[nm + '_k3'] = [kL, kU]
        # note only: the superseded lem:tl5-hfxi-thresholds (b) taken by itself (theorems up to index psi)
        sfl = SFLAT[key]
        s1b = min(down(sfl / 2), float((Ball(np.array(0.25)) / Kup).lower()), down(CAPS[key][2]), down(CAPS[key][3]))
        rec['note_superseded_s1_thresholds_b'] = s1b
        rec['note_superseded_x^z_at_that_s1'] = float(xnum(s1b, Kup).upper())
        k0, s0, x0 = G0X[key]
        rec['G0x'] = {'K3': k0, 's1': s0, 'x^z': x0, 'x^z_with_proved_K3_at_G0x_s1': float(xnum(s0, Kup).upper())}
        out['%s,%s' % key] = rec
        print(key, json.dumps(rec, indent=None))
    return out


if __name__ == '__main__':
    res = main(sys.argv[1:])
    json.dump(res, open('thresh_result.json', 'w'), indent=1)
