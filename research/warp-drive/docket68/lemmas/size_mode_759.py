#!/usr/bin/env python3
"""If the four hidden directions close up into a ball's surface, is their size held?  Check of thread entry 8115532238.

Metric F(y)^-2 [eta + h], h the round four-sphere of radius 1, four fields phi = y whose stiffness is
H = Ric_h + 6 Hess F/F, and U = 3 F Lap F - 21 |dF|^2.  F = 1 + eps g.  m^2 is the square of the size mode's mass.
  Z1 exact     the eight-dimensional equations, built from the metric itself, hold for every F(theta)
  Z2 computed  full linear equations, no trial shape: m^2/(eps^2 <g^2>) = mu (8 - mu) for g = harmonics 1 to 4
  Z3 exact     the note's trial energy: least at B = -1, C = -12/mu, where it is 12 (8 - mu)
  Z4 exact     the note's two examples, -0.339451 and 2.975977, and where the sign turns in A
  Z5 computed  warps that aren't weak (round example): the sign stays, and the size of the change
  Z6 computed  the leftover kinetic bracket 6 n^2 + 12 n div_w Y - |curl Y|^2, in a flat valley with no symmetry
  Z7 computed  how hard the size mode pulls beside gravity: 2/3 and 0 as eps -> 0, and at finite eps
Usage: size_mode_759.py --selftest | --mutants       sympy, numpy, scipy; under a minute each
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "2")
import sys
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import scipy.linalg as la  # noqa: E402
import sympy as sp  # noqa: E402
from numpy.polynomial import legendre as L, polynomial as P  # noqa: E402

REC = os.path.dirname(os.path.abspath(__file__))
MUT = set()
T, TH, EE, M2, Y = sp.symbols("t theta e m2 y")
FN = {n: sp.Function(n) for n in ("F", "N", "a", "b", "xi")}


# ------------------------------------------------------------------ the equations, from the metric
def equations(six=6):
    """rows of R_MN - H dphi dphi - U g/3, order 0 and 1 in the shake; the shake goes as E(t), E'' = -m2 E"""
    E = sp.Function("E")(T)
    F, N, a, b, xi = [FN[n](TH) for n in ("F", "N", "a", "b", "xi")]
    A2, C2 = (1 + EE * E * N) / F ** 2, (1 + EE * E * a) / F ** 2
    D2 = (1 + EE * E * b) / F ** 2 * sp.sin(TH) ** 2
    x, g = [T, TH], sp.diag(-A2, C2)                  # base (t, theta); fibres: flat 3-space A, round 3-sphere D
    gi = g.inv()
    G = [[[sum(gi[i, q] * (sp.diff(g[q, j], x[k]) + sp.diff(g[q, k], x[j]) - sp.diff(g[j, k], x[q]))
               for q in (0, 1)) / 2 for k in (0, 1)] for j in (0, 1)] for i in (0, 1)]
    R2 = sp.Matrix(2, 2, lambda j, k: sum(sp.diff(G[i][j][k], x[i]) - sp.diff(G[i][j][i], x[k]) for i in (0, 1))
                   + sum(G[i][i][q] * G[q][j][k] - G[i][k][q] * G[q][j][i] for i in (0, 1) for q in (0, 1)))
    hs = lambda f: sp.Matrix(2, 2, lambda j, k: sp.diff(f, x[j], x[k]) - sum(
        G[i][j][k] * sp.diff(f, x[i]) for i in (0, 1)) + sp.diff(f, x[j]) * sp.diff(f, x[k]))
    dot = lambda f, h: sum(gi[i, i] * sp.diff(f, x[i]) * sp.diff(h, x[i]) for i in (0, 1))
    tr = lambda M: sum(gi[i, i] * M[i, i] for i in (0, 1))
    LA, LD = sp.log(A2) / 2, sp.log(D2) / 2
    Rb = R2 - 3 * hs(LA) - 3 * hs(LD)
    RB = -(tr(hs(LA)) + 2 * dot(LA, LA) + 3 * dot(LA, LD))
    RD = -(tr(hs(LD)) + 2 * dot(LD, LD) + 3 * dot(LD, LA)) * D2 + 2
    Fy = FN["F"](Y)
    Hr = 3 + six * sp.diff(Fy, Y, 2) / Fy
    Ha = 3 * sp.sin(Y) ** 2 + six * sp.sin(Y) * sp.cos(Y) * sp.diff(Fy, Y) / Fy
    U = 3 * Fy * (sp.diff(Fy, Y, 2) + 3 * sp.cot(Y) * sp.diff(Fy, Y)) - 21 * sp.diff(Fy, Y) ** 2
    at = lambda f: (f + EE * E * xi * sp.diff(f, Y)).subs(Y, TH).doit()
    ph = TH + EE * E * xi
    eq = {"tt": Rb[0, 0] - at(U) / 3 * g[0, 0], "tq": Rb[0, 1] - at(Hr) * sp.diff(ph, T) * sp.diff(ph, TH),
          "qq": Rb[1, 1] - at(Hr) * sp.diff(ph, TH) ** 2 - at(U) / 3 * C2, "xx": RB * A2 - at(U) / 3 * A2,
          "oo": RD - at(Ha) - at(U) / 3 * D2}
    z = {k: sp.simplify(v.subs(EE, 0).doit()) for k, v in eq.items()}
    lin = {k: (sp.diff(v, EE).subs(EE, 0).doit().subs(sp.diff(E, T, 2), -M2 * E)
               / (sp.diff(E, T) if k == "tq" else E)).expand() for k, v in eq.items()}
    return z, lin


class Mode:
    """the size mode of a warp F(z), z = cos theta, by a Galerkin step in polynomials"""
    def __init__(self, lin):
        F, N, a, b, xi = [FN[n](TH) for n in ("F", "N", "a", "b", "xi")]
        Nx = -(a + 3 * b) / 2                          # the t-t row against the x-x row
        xs = sp.solve(lin["tq"].subs(N, Nx).doit(), xi)[0]
        red = {k: lin[k].subs(xi, xs).subs(N, Nx).doit() for k in ("xx", "qq", "oo")}
        red["oo"] = red["oo"] / sp.sin(TH) ** 2
        red["dd"] = red["qq"] - red["oo"]
        self.s = [sp.symbols("F0:6"), sp.symbols("a0:4"), sp.symbols("b0:4")]
        ab = list(self.s[1]) + list(self.s[2])

        def flat(ex):
            for f, s in zip((F, a, b), self.s):
                for k in range(len(s) - 1, 0, -1):
                    ex = ex.subs(sp.Derivative(f, (TH, k)), s[k])
                ex = ex.subs(f, s[0])
            return sp.expand(ex)
        low = lambda c: sp.lambdify([TH, self.s[0]], sp.together(c), "numpy")
        self.co = {}
        for k, v in red.items():
            v = flat(v)
            self.co[k] = [(low(v.coeff(s).subs(M2, 0)), low(v.coeff(s).coeff(M2))) for s in ab]
        self.xi = [low(flat(xs).coeff(s)) for s in ab]

    @staticmethod
    def jets(p, z, n):
        A, B, s, out = np.array(p, float), np.zeros(1), np.sqrt(1 - z * z), []
        for _ in range(n + 1):
            out.append(P.polyval(z, A) + s * P.polyval(z, B))
            A, B = P.polysub(P.polymul([0, 1], B), P.polymul([1, 0, -1], P.polyder(B))), -P.polyder(A)
        return out

    def low(self, F, n=14):
        z, w = L.leggauss(n + 6)
        t, Fj, one = np.arccos(z), self.jets(F, z, 5), np.ones_like(z)
        pl = [L.leg2poly([0] * k + [1]) for k in range(n)]
        basis = [(p, p) for p in pl] + [(P.polymul([1, 0, -1], p), np.zeros(1)) for p in pl[:-2]]
        J = [self.jets(pa, z, 3) + self.jets(pb, z, 3) for pa, pb in basis]

        def rows(key, div):
            return [np.array([sum(c[i](t, Fj) * one * j for c, j in zip(self.co[key], q)) / div for q in J]).T
                    for i in (0, 1)]
        R = [rows("oo", one), rows("dd", 1 - z * z), rows("xx", one)]
        t1 = np.array([w * P.polyval(z, p) for p in pl])
        A, B = [np.vstack([t1 @ R[0][i], t1[:-2] @ R[1][i]]) for i in (0, 1)]
        ev, vec = la.eig(A, -B)
        k = [i for i in range(len(ev)) if np.isfinite(ev[i]) and abs(ev[i].imag) < 1e-6 and abs(ev[i]) < 30]
        i = min(k, key=lambda q: ev[q].real)
        m, v = ev[i].real, vec[:, i].real / np.abs(vec[:, i]).max()
        left = max(np.abs(a @ v + m * (b @ v)).max() for a, b in R)       # x-x wasn't used: Bianchi's check

        def fields(z):
            t, Fj = np.arccos(z), self.jets(F, z, 5)
            j = [sum(x * q for x, q in zip(v, c)) for c in zip(*[
                self.jets(pa, z, 3) + self.jets(pb, z, 3) for pa, pb in basis])]
            return j[0], j[4], sum(c(t, Fj) * q for c, q in zip(self.xi, j)), Fj
        a, b, xi, Fj = fields(z)
        dw = w * (1 - z * z) * Fj[0] ** -6.
        N, h = -(a + 3 * b) / 2, 3 + 6 * Fj[2] / Fj[0]
        K, V = (dw * (a * a + 3 * b * b + 2 * N * N + 4 * h * xi * xi)).sum(), dw.sum()
        a, b, xi, _ = fields(np.array([np.cos(1e-3)]))                  # a body at the north pole
        l0, lm = -(a[0] + 3 * b[0]) / 2, -4 * xi[0] / 1e-3
        return m, left, 2 * V * l0 * l0 / K, 2 * V * lm * lm / K


def stiff(F):
    z = np.linspace(-1, 1, 801)
    f, d, e = [P.polyval(z, P.polyder(F, k)) if k else P.polyval(z, F) for k in (0, 1, 2)]
    return min((3 + 6 * ((1 - z * z) * e - z * d) / f).min(), (3 - 6 * z * d / f).min())


_got = {}


def model():
    key = "Z1" in MUT
    if key not in _got:
        z, lin = equations(5 if key else 6)
        _got[key] = (z, lin)
    return _got[key]


def mode():
    if "mode" not in _got:
        _got["mode"] = Mode(model()[1])
    return _got["mode"]


HARM = {1: [0, 1.], 2: [-1 / 5, 0, 1.], 3: [0, -3 / 7, 0, 1.], 4: [1 / 21, 0, -2 / 3, 0, 1.]}


def ball(f):
    z, w = L.leggauss(40)
    w = w * (1 - z * z)
    return (w * f(z)).sum() / w.sum()


def z1():
    z = model()[0]
    return all(v == 0 for v in z.values()), "rows left over on the still shape: %s" % sorted(
        k for k, v in z.items() if v != 0)


def z2():
    out, top, e = [], 8 if "Z2" not in MUT else 7, .002
    for k, g in HARM.items():
        mu = k * (k + 3)
        m = sum(mode().low(P.polyadd([1.], s * e * np.array(g)))[0] for s in (1, -1)) / 2
        out.append((m / e ** 2 / ball(lambda z: P.polyval(z, g) ** 2), mu * (top - mu)))
    return all(abs(a / b - 1) < 2e-3 for a, b in out), "m2/(eps2 <g2>) against mu (8 - mu): " + ", ".join(
        "%.2f %d" % q for q in out)


def z3():
    mu, B, C = sp.symbols("mu B C")
    d = 3 * mu / 4 - 3
    q = (3 * B - d * C) / 6
    Q = 72 + 12 * B ** 2 + mu * d * C ** 2 + 12 * mu * q ** 2 + (96 if "Z3" not in MUT else 90) * B - 24 * mu * q
    s = sp.solve([sp.diff(Q, B), sp.diff(Q, C)], [B, C], dict=True)[0]
    low = sp.simplify(Q.subs(s) - 12 * (8 - mu))
    det = sp.factor(sp.hessian(Q, (B, C)).det())
    ok = low == 0 and sp.simplify(s[B] + 1) == 0 and sp.simplify(s[C] + 12 / mu) == 0 and det.subs(mu, 10) > 0
    return ok, "least at B = %s, C = %s, off 12 (8 - mu) by %s; bare trial 72" % (s[B], s[C], low)


def turn(c1, dip=2):
    """<8 |dg|^2 - (Lap g)^2> on the unit four-sphere for 2 g = c1 x1^2 + x2^2 + x3^2 + x4^2 + A (1 - z)^2, exact"""
    x, A = sp.symbols("x1:6"), sp.Symbol("A")
    g = sp.expand((c1 * x[0] ** 2 + x[1] ** 2 + x[2] ** 2 + x[3] ** 2 + A * (1 - dip * x[4] + x[4] ** 2)) / 2)

    def av(p):
        tot = 0
        for m, c in sp.Poly(sp.expand(p), *x).terms():
            if not any(k % 2 for k in m):
                up = sp.prod([sp.factorial2(k - 1) for k in m if k])
                tot += c * up / sp.prod([5 + 2 * i for i in range(sum(m) // 2)])
        return tot
    lap = 0
    for m, c in sp.Poly(g, *x).terms():
        h, k = c * sp.prod([a ** b for a, b in zip(x, m)]), sum(m)
        lap += sum(sp.diff(h, a, 2) for a in x) - k * (k + 3) * h
    return A, sp.expand(-8 * av(g * lap) - av(lap ** 2))


def z4():
    A, f = turn(sp.Rational(1, 100), 2 if "Z4" not in MUT else 1)
    v = [float(f.subs(A, q)) for q in (0, 1)]
    r = max(float(q) for q in sp.Poly(f, A).nroots())
    A, f1 = turn(sp.Integer(1))
    r1 = max(float(q) for q in sp.Poly(f1, A).nroots())
    ok = abs(v[0] + .339451) < 1e-6 and abs(v[1] - 2.975977) < 1e-6 and abs(r - .285028) < 1e-5
    return ok, "A = 0: %.6f; A = 1: %.6f; the sign turns at A = %.4f (round example: %.4f)" % (*v, r, r1)


def z5():
    rows, ok = [], True
    for A, eps in ((0., (.1, .2, .4)), (1., (.1, .4, 1., 2.))):
        g = np.array([(1 + A) / 2, -A, (A - 1) / 2]) * (1 if "Z5" not in MUT else np.array([1, 0, 1]))
        q, f = turn(sp.Integer(1))
        k = float(f.subs(q, int(A)))
        for e in eps:
            F = P.polyadd([1.], e * g)
            m, left, *_ = mode().low(F, 26)
            rows.append("A %d eps %.1f: %.4f, %.2f of weak" % (A, e, m, m / k / e ** 2))
            ok &= stiff(F) > 0 and left < 1e-4 and (m > 0) == (A == 1)
    return ok, "; ".join(rows)


def z6():
    sys.path.insert(0, REC)
    import spin0_759 as s
    Yy, W = s.mesh()
    O = s.val(Yy)
    w, off = O[0] ** -6., []
    for sd in (1, 2):
        fn, zf = s.bump((), 50 + sd), s.bump((4,), 60 + sd)
        zero, none = (lambda y: np.zeros((len(y), 4))), (lambda y: np.zeros(len(y)))

        def kin(a, b, p=1.3):
            def f(y):
                N, S, x = s.moved(b)(y)
                return N + a(y), S, x
            j = s.jets(f, Yy)
            return (s.change(j, j, Yy, W, p) - s.change(j, j, Yy, W, 0.)) / p ** 2
        n, Z, dZ = fn(Yy), zf(Yy), s.slope(zf, Yy)
        div = np.einsum("pii->p", dZ) - 6 * (Z * O[1]).sum(1) / O[0]
        c = dZ - s.flip(dZ)
        nn, yy, ny = kin(fn, zero), kin(none, zf), kin(fn, zf)
        big = abs(nn) + abs(yy)
        off += [(nn - W @ (w * 6 * n * n) / 4) / big, (yy + W @ (w * (c * c).sum((1, 2))) / 4) / big,
                (ny - nn - yy - W @ (w * (12 if "Z6" not in MUT else 11) * n * div) / 4) / big]
    return max(map(abs, off)) < 3e-3, "bracket/4 against the action's own second change: off by at most %.0e" % max(
        map(abs, off))


def z7():
    g, out = np.array([1., -1., 0.]), []
    for e in (.003, .03, .1, 1.):
        out.append((e,) + mode().low(P.polyadd([1.], e * g), 18)[2:])
    a = (2 / 3 if "Z7" not in MUT else 1 / 2)
    ok = abs(out[0][1] - a) < 5e-3 and out[0][2] < 1e-4 and out[-1][1] < .33
    return ok, "A = 1, ordinary and tension probes: " + "; ".join("eps %g: %.3f, %.4f" % q for q in out)


CHECKS = (("Z1", z1), ("Z2", z2), ("Z3", z3), ("Z4", z4), ("Z5", z5), ("Z6", z6), ("Z7", z7))


def main():
    if "--selftest" in sys.argv:
        n = 0
        for k, f in CHECKS:
            ok, msg = f()
            n += bool(ok)
            print(k, "ok " if ok else "FAILS", msg)
        print("checks: %d of %d" % (n, len(CHECKS)))
        return 0 if n == len(CHECKS) else 1
    if "--mutants" in sys.argv:
        n = 0
        for k, f in CHECKS:
            MUT.add(k)
            ok = f()[0]
            MUT.discard(k)
            n += not bool(ok)
            print("mutant", k, "MISSED" if ok else "caught")
        print("mutants: %d of %d" % (n, len(CHECKS)))
        return 0 if n == len(CHECKS) else 1
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
