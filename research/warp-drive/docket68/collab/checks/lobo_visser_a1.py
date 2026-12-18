"""Lobo & Visser 2004 (arXiv:gr-qc/0406083), Appendix A.1, Eqs. A1-A10, checked independently of the collaboration's
Wolfram source (PR #9, code head 610d0cd, `MovingProfileStressTensorResidual`).

Four parts, sympy only:
  A  their axes, their metric ds^2 = -dt^2 + dx^2 + dy^2 + (dz - v f(x, y, z - v t) dt)^2, constant v, the profile a
     composite function (no chain-rule rules): the ten transcribed formulas must hold exactly;
  B  their axes, v(t) general, z0' = v, chain rule with the vdot term kept: which components acquire vdot terms;
     B2 the same with z0 = a t^2/2 as a composite function, no chain-rule rules: the vdot terms must agree;
  E  our axes, F(x - a t^2/2, y, z) with v = a t, against the .wl table plus the Delta T of c906e3c;
  C  the axis map LV (x, y, z) -> ours (y, z, x) applied to the transcribed formulas, divided by 8 pi, against the
     ten entries of `expectedMovingProfileStress` transcribed from the .wl at 610d0cd;
  D  our axes, f = F(x - v t, y, z) as a composite function, the full frame tensor against the same ten entries.
python3 lobo_visser_a1.py   (exits 1 if A, B2, C, D or E leaves a nonzero residual)"""
import sys
import sympy as sp

t, x, y, z, v0 = sp.symbols("t x y z v0", real=True)
X = [t, x, y, z]
pi = sp.pi


def frame_einstein(f, v, shift_axis):
    """Orthonormal Eulerian-frame Einstein tensor of ds^2 = -dt^2 + sum dx_i^2 with dx_a -> dx_a - v f dt."""
    a = shift_axis
    g = sp.eye(4)
    g[0, 0] = -1 + v**2*f**2
    g[0, a] = g[a, 0] = -v*f
    gi = sp.simplify(g.inv())
    n = 4
    Gam = [[[sum(gi[p, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(n))/2 for c in range(n)] for b in range(n)] for p in range(n)]
    R = sp.Matrix(4, 4, lambda b, c: sp.simplify(sum(sp.diff(Gam[p][b][c], X[p]) - sp.diff(Gam[p][b][p], X[c])
            + sum(Gam[p][p][d]*Gam[d][b][c] - Gam[p][c][d]*Gam[d][b][p] for d in range(n)) for p in range(n))))
    Rs = sp.simplify(sum(gi[p, q]*R[p, q] for p in range(n) for q in range(n)))
    G = R - Rs*g/2
    e0 = sp.zeros(4, 1); e0[0] = 1; e0[a] = v*f
    E = [e0] + [sp.Matrix([1 if k == i else 0 for k in range(4)]) for i in (1, 2, 3)]
    ortho = sp.Matrix(4, 4, lambda p, q: sp.simplify((E[p].T*g*E[q])[0]))
    assert ortho == sp.diag(-1, 1, 1, 1), ortho
    return sp.Matrix(4, 4, lambda p, q: sp.expand(sp.simplify((E[p].T*G*E[q])[0])))


def lv_table(v, d1, d2, f):
    """Eqs. A1-A10 as printed (arXiv v2, Appendix A.1), in their axes; d1[i] = df/dx_i, d2[i,j] = d2f/dx_i dx_j."""
    fx, fy, fz = d1
    q = sp.Rational(1, 4)
    return {(0, 0): -q*v**2*(fx**2 + fy**2),                                        # A1
            (0, 1): -v*d2[0, 2]/2,                                                  # A2
            (0, 2): -v*d2[1, 2]/2,                                                  # A3
            (0, 3): v*(d2[0, 0] + d2[1, 1])/2,                                      # A4
            (1, 1): v**2*(q*fx**2 - q*fy**2 - fz**2 + (1 - f)*d2[2, 2]),            # A5
            (1, 2): v**2*fy*fx/2,                                                   # A6
            (1, 3): v**2*(fz*fx - (1 - f)*d2[0, 2]/2),                              # A7
            (2, 3): v**2*(fz*fy - (1 - f)*d2[1, 2]/2),                              # A8
            (2, 2): v**2*(q*fy**2 - q*fx**2 - fz**2 + (1 - f)*d2[2, 2]),            # A9
            (3, 3): -3*q*v**2*(fx**2 + fy**2)}                                      # A10


def derivs(f, axes):
    d1 = [sp.diff(f, a) for a in axes]
    d2 = sp.Matrix(3, 3, lambda i, j: sp.diff(f, axes[i], axes[j]))
    return d1, d2


ok = True

# ---- A: their axes, constant v, composite profile ------------------------------------------------------------------
Fn = sp.Function("F")
fA = Fn(x, y, z - v0*t)
GA = frame_einstein(fA, v0, 3)
d1, d2 = derivs(fA, (x, y, z))
tabA = lv_table(v0, d1, d2, fA)
bad = [k for k, c in tabA.items() if sp.simplify(GA[k] - c) != 0]
print("A  LV axes, v const, F(x,y,z-v t): A1-A10 residual nonzero at:", bad or "none (all ten exact)")
ok &= not bad

# ---- B: their axes, v(t) general, chain rule with vdot -------------------------------------------------------------
V = sp.Function("V")(t)
fB = sp.Function("f")(t, x, y, z)
GB = frame_einstein(fB, V, 3)
vd = sp.Derivative(V, t)
fz, fzz = sp.diff(fB, z), sp.diff(fB, z, 2)
chain = {sp.diff(fB, t, 2): -vd*fz + V**2*fzz,            # f = F(x, y, z - z0(t)), z0' = V
         sp.diff(fB, t, x): -V*sp.diff(fB, x, z), sp.diff(fB, t, y): -V*sp.diff(fB, y, z),
         sp.diff(fB, t, z): -V*fzz}
assert not GB.has(sp.Derivative(V, (t, 2))), "the frame tensor depends on vddot"
print("B  the general-v(t) frame tensor contains no second derivative of v: True")
GBc = GB.subs(chain).subs(sp.diff(fB, t), -V*fz)
assert not GBc.has(sp.Derivative(fB, t)), "a t-derivative of f survived the chain rule"
d1, d2 = derivs(fB, (x, y, z))
tabB = lv_table(V, d1, d2, fB)
print("B  LV axes, v(t) general (f = F(x,y,z-z0(t)), z0' = v): residual G - A_k")
for k, c in tabB.items():
    r = sp.factor(sp.simplify(GBc[k] - c))
    print(f"     {k}: {r}")
    if r != 0 and r.subs(vd, 0) != 0:
        print("     ^ nonzero at vdot = 0"); ok = False

# ---- B2: the same by a route with no chain-rule rules: z0 = a t^2/2, so v = a t and vdot = a --------------------------
a = sp.symbols("a", real=True)
fB2 = Fn(x, y, z - a*t**2/2)
GB2 = frame_einstein(fB2, a*t, 3)
d1, d2 = derivs(fB2, (x, y, z))
pred = {(1, 1): -a*d1[2], (2, 2): -a*d1[2], (1, 3): a*d1[0]/2, (2, 3): a*d1[1]/2}
badB2 = [k for k, c in lv_table(a*t, d1, d2, fB2).items() if sp.simplify(GB2[k] - c - pred.get(k, 0)) != 0]
print("B2 LV axes, z0 = a t^2/2 composite: G - A_k equals the vdot terms of B at:",
      "all ten" if not badB2 else f"all but {badB2}")
ok &= not badB2

# ---- C: axis map LV (x, y, z) -> ours (y, z, x) against the .wl's expected table ------------------------------------
ff = sp.Function("ff")(x, y, z)
ours = (x, y, z)
lv_to_ours = {0: 1, 1: 2, 2: 0}            # LV x -> our y, LV y -> our z, LV z -> our x (a proper rotation)
d1o, d2o = derivs(ff, ours)
d1m = [d1o[lv_to_ours[i]] for i in range(3)]
d2m = sp.Matrix(3, 3, lambda i, j: d2o[lv_to_ours[i], lv_to_ours[j]])
tabC = lv_table(v0, d1m, d2m, ff)
idx = {0: 0, 1: 2, 2: 3, 3: 1}             # frame index: LV t,x,y,z -> ours t,y,z,x
mapped = sp.zeros(4, 4)
for (p, q), c in tabC.items():
    P, Q = idx[p], idx[q]
    mapped[P, Q] = mapped[Q, P] = c/(8*pi)
fx_, fy_, fz_ = d1o
fxx, fyy, fzz, fxy, fxz = d2o[0, 0], d2o[1, 1], d2o[2, 2], d2o[0, 1], d2o[0, 2]
wl = sp.Matrix([   # expectedMovingProfileStress, verify_alcubierre_eulerian_4d.wl @ 610d0cd, transcribed
    [-v0**2*(fy_**2 + fz_**2)/(32*pi), v0*(fyy + fzz)/(16*pi), -v0*fxy/(16*pi), -v0*fxz/(16*pi)],
    [v0*(fyy + fzz)/(16*pi), -3*v0**2*(fy_**2 + fz_**2)/(32*pi),
     v0**2*(2*fx_*fy_ - (1 - ff)*fxy)/(16*pi), v0**2*(2*fx_*fz_ - (1 - ff)*fxz)/(16*pi)],
    [-v0*fxy/(16*pi), v0**2*(2*fx_*fy_ - (1 - ff)*fxy)/(16*pi),
     v0**2*(fy_**2 - fz_**2 - 4*fx_**2 + 4*(1 - ff)*fxx)/(32*pi), v0**2*fy_*fz_/(16*pi)],
    [-v0*fxz/(16*pi), v0**2*(2*fx_*fz_ - (1 - ff)*fxz)/(16*pi), v0**2*fy_*fz_/(16*pi),
     v0**2*(fz_**2 - fy_**2 - 4*fx_**2 + 4*(1 - ff)*fxx)/(32*pi)]])
resC = sp.simplify(mapped - wl)
print("C  LV A1-A10 mapped to our axes /8pi minus the .wl table: zero matrix =", resC == sp.zeros(4, 4))
ok &= resC == sp.zeros(4, 4)
# the other handedness (LV x -> our z, LV y -> our y) gives the same table, since A1-A10 are symmetric under x <-> y
lv_to_ours2, idx2 = {0: 2, 1: 1, 2: 0}, {0: 0, 1: 3, 2: 2, 3: 1}
d1m2 = [d1o[lv_to_ours2[i]] for i in range(3)]
d2m2 = sp.Matrix(3, 3, lambda i, j: d2o[lv_to_ours2[i], lv_to_ours2[j]])
mapped2 = sp.zeros(4, 4)
for (p, q), c in lv_table(v0, d1m2, d2m2, ff).items():
    mapped2[idx2[p], idx2[q]] = mapped2[idx2[q], idx2[p]] = c/(8*pi)
print("   reflected map (x->z, y->y, z->x) gives the same table:", sp.simplify(mapped2 - wl) == sp.zeros(4, 4))

# ---- D: our axes, composite profile, end to end -------------------------------------------------------------------
fD = Fn(x - v0*t, y, z)
TD = frame_einstein(fD, v0, 1)/(8*pi)
d1D, d2D = derivs(fD, (x, y, z))
wlD = wl.subs({fxx: d2D[0, 0], fyy: d2D[1, 1], fzz: d2D[2, 2], fxy: d2D[0, 1], fxz: d2D[0, 2]})
wlD = wlD.subs({fx_: d1D[0], fy_: d1D[1], fz_: d1D[2]}).subs(ff, fD)
resD = sp.simplify(TD - wlD)
print("D  our axes, F(x - v t, y, z) composite, full frame tensor minus the .wl table: zero matrix =",
      resD == sp.zeros(4, 4))
ok &= resD == sp.zeros(4, 4)

# ---- E: our axes, accelerating composite F(x - a t^2/2, y, z), v = a t, against the .wl table plus Delta T -----------
# Delta T as committed at c906e3c (`accelerationCorrection`, verify_alcubierre_eulerian_4d.wl), transcribed
fE = Fn(x - a*t**2/2, y, z)
TE = frame_einstein(fE, a*t, 1)/(8*pi)
d1E, d2E = derivs(fE, (x, y, z))
wlE = wl.subs({fxx: d2E[0, 0], fyy: d2E[1, 1], fzz: d2E[2, 2], fxy: d2E[0, 1], fxz: d2E[0, 2]})
wlE = wlE.subs({fx_: d1E[0], fy_: d1E[1], fz_: d1E[2]}).subs(ff, fE).subs(v0, a*t)
dT = sp.Matrix([[0, 0, 0, 0], [0, 0, a*d1E[1]/(16*pi), a*d1E[2]/(16*pi)],
                [0, a*d1E[1]/(16*pi), -a*d1E[0]/(8*pi), 0], [0, a*d1E[2]/(16*pi), 0, -a*d1E[0]/(8*pi)]])
resE = sp.simplify(TE - wlE - dT)
print("E  our axes, F(x - a t^2/2, y, z), v = a t: frame tensor - (.wl table + Delta T) is zero:",
      resE == sp.zeros(4, 4))
ok &= resE == sp.zeros(4, 4)
resE0 = sp.simplify(TE - wlE)
print("   control, Delta T omitted: residual nonzero at",
      [(i, j) for i in range(4) for j in range(i, 4) if resE0[i, j] != 0])

print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
