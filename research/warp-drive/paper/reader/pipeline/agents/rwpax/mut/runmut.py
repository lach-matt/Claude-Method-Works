"""R-WP-AX: run axself's rec and outward tests (and axcheck's per-cell outward logic on synthetic cells) against a mutated
axmod copy.  usage: runmut.py MUT"""
import sys, os, importlib.util, io, contextlib
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(os.path.dirname(D), 'code')
mut = sys.argv[1]
spec = importlib.util.spec_from_file_location('axmod', os.path.join(D, 'axmod_%s.py' % mut)); m = importlib.util.module_from_spec(spec)
sys.modules['axmod'] = m; spec.loader.exec_module(m)
sys.path.insert(0, C)
import axself as AS
AS.t_rec(); AS.t_outward()
# what the store test's axcheck would say: the per-cell outward checks of axcheck on synthetic inputs
from fractions import Fraction as Fr
import axcheck as AXC
rng = np.random.default_rng(5); bad = set()
for _ in range(500):
    M = [np.array([10 ** rng.uniform(-3, 2)]) for _ in range(3)]; H = [np.array([10 ** rng.uniform(-3, 1)]) for _ in range(3)]
    FD = [np.array([10 ** rng.uniform(-2, 3)]) for _ in range(3)]; FY = [np.array([10 ** rng.uniform(-2, 3)]) for _ in range(3)]
    o = {k: float(v[0]) for k, v in m.outputs(M, H, FD, FY).items()}
    for q in range(3):
        if not Fr(o['Mp_%d' % q]) ** 2 >= 7 * Fr(float(M[q][0])) ** 2: bad.add('Mp')
        if not Fr(o['Hp_%d' % q]) >= Fr(float(H[q][0])): bad.add('Hp')
        if not Fr(o['Fp_%d' % q]) ** 2 >= Fr(float(FD[q][0])) ** 2 + Fr(float(FY[q][0])) ** 2: bad.add('Fp')
    if not Fr(o['Maleph']) >= Fr(float(M[0][0])): bad.add('Maleph')
    ex = AXC.exact_rec([Fr(o['Mp_%d' % q]) for q in range(3)], [Fr(o['Fp_%d' % q]) for q in range(3)], [Fr(o['Hp_%d' % q]) for q in range(3)], 4)
    for (j, jp), v in ex.items():
        if j >= 1 and not Fr(o['A_%d_%d' % (j, jp)]) >= v: bad.add('A_%d_%d' % (j, jp))
print('mutation %s: axcheck-style per-cell checks fail on: %s' % (mut, sorted(bad) or 'nothing'))
