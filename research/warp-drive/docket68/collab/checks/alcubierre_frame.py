"""Alcubierre metric, full Eulerian-frame stress tensor, checked against the ten-component table of ChatGPT's CW-009
list (issue #7, comment 7847494077; T33 with the + sign, as corrected on PR #9 at 1d23548).

Two profiles are run, both as checked in:
  static   F(x, y, z)        -- the table is exact: every residual must be 0;
  moving   F(x - v t, y, z)  -- the table does not hold: entries (1,2), (1,3), (2,2), (3,3) differ (CW-010), and the
                                differences are printed; (0,0), (0,1), (1,1) and so the +-x NEC pair still hold.
python3 alcubierre_frame.py   (sympy; exits 1 if the static table or either NEC pair sum fails)"""
import sys
import sympy as sp

t, x, y, z, v = sp.symbols("t x y z v", real=True)
F = sp.Function("F")
X = [t, x, y, z]
pi = sp.pi


def frame_stress(f):
    g = sp.Matrix([[-1 + v**2*f**2, -v*f, 0, 0], [-v*f, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    gi = sp.simplify(g.inv())
    n = 4
    Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.Matrix(4, 4, lambda b, c: sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
            + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(n)) for a in range(n))))
    Rs = sp.simplify(sum(gi[a, b]*R[a, b] for a in range(n) for b in range(n)))
    T = (R - Rs*g/2)/(8*pi)
    E = [sp.Matrix([1, v*f, 0, 0]), sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]
    ortho = sp.Matrix(4, 4, lambda a, b: sp.simplify((E[a].T*g*E[b])[0]))
    return ortho, sp.Matrix(4, 4, lambda a, b: sp.simplify((E[a].T*T*E[b])[0]))


def table(f):
    fx, fy, fz = sp.diff(f, x), sp.diff(f, y), sp.diff(f, z)
    fxx, fyy, fzz, fxy, fxz = (sp.diff(f, x, 2), sp.diff(f, y, 2), sp.diff(f, z, 2), sp.diff(f, x, y),
                               sp.diff(f, x, z))
    S = fy**2 + fz**2
    return S, {(0, 0): -v**2*S/(32*pi), (0, 1): v*(fyy + fzz)/(16*pi), (0, 2): -v*fxy/(16*pi),
               (0, 3): -v*fxz/(16*pi), (1, 1): -3*v**2*S/(32*pi), (1, 2): v**2*(2*fx*fy + f*fxy)/(16*pi),
               (1, 3): v**2*(2*fx*fz + f*fxz)/(16*pi),
               (2, 2): -v**2*(fz**2 - fy**2 + 4*(fx**2 + f*fxx))/(32*pi), (2, 3): v**2*fy*fz/(16*pi),
               (3, 3): v**2*(fz**2 - fy**2 - 4*(fx**2 + f*fxx))/(32*pi)}


ok = True
kp, km = sp.Matrix([1, 1, 0, 0]), sp.Matrix([1, -1, 0, 0])
for name, f in (("static F(x,y,z)", F(x, y, z)), ("moving F(x-vt,y,z)", F(x - v*t, y, z))):
    ortho, Tf = frame_stress(f)
    S, claim = table(f)
    print(f"== {name}: frame metric diag(-1,1,1,1):", ortho == sp.diag(-1, 1, 1, 1))
    nonzero = []
    for k, c in claim.items():
        r = sp.simplify(Tf[k] - c)
        if r != 0:
            nonzero.append(k)
            print(f"  {k} differs from the table by: {r}")
    print(f"  table residual nonzero at: {nonzero if nonzero else 'none (all ten exact)'}")
    nec_sum = sp.simplify((kp.T*Tf*kp)[0] + (km.T*Tf*km)[0] + v**2*S/(4*pi))
    print(f"  NEC_+x + NEC_-x + v^2 S/(4 pi) = {nec_sum}")
    if nec_sum != 0 or (name.startswith("static") and nonzero):
        ok = False
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
