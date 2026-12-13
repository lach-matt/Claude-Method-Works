"""R-W-DEC selftest of the ZETA1 scaling in wdproved.EntryW._u1: the returned upper bounds of u1 and 1/u1 must be at
least the exact products u1_up * zeta_hi and u1i_up / zeta_lo (exact rational arithmetic, fractions.Fraction) at every
sample.  The method itself is called on a bare EntryW with the base class's _u1 and _z1range replaced by fixed arrays.
Negative control: the same check on plain round-to-nearest products (no outward rounding) must find violations, which
shows the check can see a half-ulp shortfall.
usage: wdself3.py CODE_DIR   (S/rwdec/code = W-DEC's wdproved.py; S/rwdec/code_fix = with rup(., 2))"""
import sys, os, json, time
from fractions import Fraction as Fr
D = os.path.abspath(sys.argv[1]); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, 'pb'))
import numpy as np
import wpfrun as WR, wdproved as WP
assert os.path.dirname(os.path.abspath(WP.__file__)) == D, WP.__file__
c0 = time.process_time()
rng = np.random.default_rng(17)
n = 20000
u1 = np.exp(rng.uniform(-8, 8, n)); u1i = np.exp(rng.uniform(-8, 8, n))
zl = np.exp(rng.uniform(np.log(0.45), np.log(0.90), n)); zh = zl * np.exp(rng.uniform(0, 0.3, n))
E = object.__new__(WP.EntryW)
E.zeta1 = object()
E._z1range = lambda I: (zl, zh)
orig = WR.EntryAleph._u1
WR.EntryAleph._u1 = lambda self, I, kd, su: (u1, u1i)
try:
    a, b = WP.EntryW._u1(E, {'_bx': None}, None, None)
finally:
    WR.EntryAleph._u1 = orig
def viol(up, x, y, div):
    k = 0
    for p, q, r in zip(up.tolist(), x.tolist(), y.tolist()):
        ex = Fr(q) / Fr(r) if div else Fr(q) * Fr(r)
        k += Fr(p) < ex
    return k
res = dict(samples=n, u1_up_violations=viol(a, u1, zh, False), u1i_up_violations=viol(b, u1i, zl, True),
           control_nearest_u1=viol(u1 * zh, u1, zh, False), control_nearest_u1i=viol(u1i / zl, u1i, zl, True),
           rup1_is_identity=bool(np.all(WR.rup(u1 * zh, 1) == u1 * zh)), code=D)
res['ok'] = bool(res['u1_up_violations'] == 0 and res['u1i_up_violations'] == 0 and res['control_nearest_u1'] > 0
                 and res['control_nearest_u1i'] > 0)
res['cpu_s'] = time.process_time() - c0
print(json.dumps(res), flush=True)
print('OK' if res['ok'] else 'FAIL', flush=True)
