"""Subnormal-range audit of the collaboration's NEC minimiser (PR #9; finding posted on issue #7, 7852880252).

Checks, against `computational/alcubierre_nec_minimization.py` at whatever commit DIR is checked out at:
  1  T00 = b_x = A_ii = k * ulp(0) for k = 1, 3, 7: the exact minimum is 0 at -e_x; a certified nonzero result means
     the input was altered (the symmetrisation 0.5*a + 0.5*a rounds odd subnormals);
  2  a wrong eigensystem (the true one rotated by 1e-3 rad) must not be certified at any scale from 1 to 1e-320.
python3 nec_subnormal.py DIR   (DIR = the collaboration repo's computational/; exits 1 on either defect)"""
import math
import sys

sys.path.insert(0, sys.argv[1])
import alcubierre_nec_minimization as m  # noqa: E402

ok = True
tiny = math.ulp(0.0)
for k in (1, 3, 7):
    x = k*tiny
    r = m.minimize_eulerian_null_contraction(x, (x, 0.0, 0.0), ((x, 0, 0), (0, x, 0), (0, 0, x)))
    good = r["certificate"] and r["minimum"] == 0.0
    print(f"1  k = {k}: minimum {r['minimum']}, certificate {r['certificate']}, eigenvalues {r['eigenvalues']}"
          f"  -> {'ok' if good else 'DEFECT'}")
    ok &= good

orig = m._symmetric_eigensystem


def rotated(matrix, tol):
    lam, v = orig(matrix, tol)
    c, s = math.cos(1e-3), math.sin(1e-3)
    return lam, [[v[r][0]*c - v[r][1]*s, v[r][0]*s + v[r][1]*c, v[r][2]] for r in range(3)]


A = ((1.0, 0.3, 0.0), (0.3, 2.0, 0.1), (0.0, 0.1, 3.5))
b, c0 = (0.4, -0.2, 0.7), -0.5
for sc in (1.0, 1e-200, 1e-300, 1e-305, 1e-310, 1e-315, 1e-320):
    args = (c0*sc, tuple(x*sc for x in b), tuple(tuple(x*sc for x in row) for row in A))
    true = m.minimize_eulerian_null_contraction(*args)
    m._symmetric_eigensystem = rotated
    bad = m.minimize_eulerian_null_contraction(*args)
    m._symmetric_eigensystem = orig
    good = true["certificate"] and not bad["certificate"]
    print(f"2  scale {sc:g}: true certified {true['certificate']}, rotated certified {bad['certificate']}"
          f"  -> {'ok' if good else 'DEFECT'}")
    ok &= good
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
