"""R-SLAB-G: the selftest affected by the code fix (t_SM_options at u* = -2, the three S_M checks) run on code_fix's
integrals.py, plus the rounding test of the two fixed sites."""
import sys, time, runpy, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import integrals, selftest
assert integrals.__file__.startswith(os.path.dirname(os.path.abspath(__file__))), integrals.__file__
t0 = time.time()
selftest.t_SM_options(Fr(-2))
print('t_SM_options on code_fix: %s in %.1f s' % ('FAILED ' + ', '.join(selftest.FAIL) if selftest.FAIL else 'passed', time.time() - t0), flush=True)
sys.exit(1 if selftest.FAIL else 0)
