#!/usr/bin/env python3
"""Item 759, a second reader's condition (hidden tension, half the energy density): does 638's shape ask for it?

Metric: Om(y)^-2 (eta + dy^2), n hidden directions, Om any valley, held by fields as in cross_757.py (X1). A still body
at the bottom of the valley. h_mn = 2 k G (T_mn - eta T/3) + eta N on us, S_ij/Om^2 outside, x = how far the walls'
fields
move; k = 8 pi G_D, G the answer of the spin-2 waves to a source at our place, p the wave number along us.
First order, all of gravity's rules kept:
    2 N + S = -(2 k T/3) G ;   d_j S_ij - d_i(N - (2 k T/3) G) - (n+2) S_ij Om_j/Om = 2 (n+2) Om_ij x_j/Om ;
    a wave equation for S_ij, and one for N that isn't used but checked.  The body's hidden stress may be anything: the
    walls then hold it.
Assumed: Einstein's law, small fields, no quantum terms, the body stays where it is.
  T1 (exact) flat closed directions: b = -(rho - 3p)/2 for any n; without it gamma = 1/(n + 1); for motion all hidden, 0.
  T2 (exact) one thin plane: gamma at every distance; 1 far off, 1/2 close by.
  T3 (exact in form, computed) averaged over the hidden directions, a valley's own answer counts as just that tension.
  T4 (computed) a round valley: far off gamma = 1 and G = G_D/n0; the first correction is a spin-2 one alone.
  T5 (computed) close by gamma falls to 1/(n + 1).
  T6 (computed) hidden push or hidden tension: the same far off, another field near by.
  T7 (exact, computed) thin crossing walls: G/(1/n0 p^2) - 1 gives (sum of reaches^2)/(2 r^2); two walls by a grid.
  T8 (computed) gamma against distance for three kinds of matter in the round valley.
  T9 (computed) the thick variant of CROSSING-757.md: what stands for 3 a^2.
Usage: tension.py --selftest | --mutants.   Needs numpy, scipy, sympy.
"""
import math
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

MUT = set()
BALL = {1: 2, 2: 2 * math.pi, 3: 4 * math.pi, 4: 2 * math.pi ** 2}


def valley(r, d):
    """a round valley with reach 1: Om = 1 + sqrt(r^2 + d^2) - d (d > 0) or sqrt(1 + r^2) (d = 0), and its slopes"""
    e = d if d else 1.
    q = np.sqrt(r * r + e * e)
    return (1 + q - d if d else q), r / q, e * e / q ** 3, -3 * e * e * r / q ** 5, 1 / q, -r / q ** 3


def slopes(r):
    """first and second slopes on an uneven grid"""
    a, b = r[1:-1] - r[:-2], r[2:] - r[1:-1]
    z, m = [0.], len(r)

    def tri(lo, mid, up):
        return sp.diags([np.r_[lo, z], np.r_[z, mid, z], np.r_[z, up]], [-1, 0, 1], shape=(m, m), format="csr")
    return tri(-b / (a * (a + b)), (b - a) / (a * b), a / (b * (a + b))), \
        tri(2 / (a * (a + b)), -2 / (a * b), 2 / (b * (a + b)))


def field(p, n=4, d=.5, s=.05, M=4000, push=0.):
    """T_mn trace 1 spread as D over a size s, hidden stress push*D in each hidden direction; k = 1.  p = wave number"""
    w = n + 2
    r = s / 3 * np.sinh(np.linspace(0, math.asinh(135 / p / s), M + 1))
    m, t = M + 1, n - 1
    O, O1, O2, O3, k, k1 = valley(r, d)
    D1, D2 = slopes(r)
    dg, tr = sp.diags, lambda f: float(np.sum((f[1:] + f[:-1]) * np.diff(r)) / 2)
    wt = BALL[n] * r ** t * O ** -float(w)
    D = np.exp(-r * r / (2 * s * s))
    D /= tr(wt * D)
    ri = 1 / np.where(r > 0, r, np.inf)
    base = D2 + dg(t * ri - w * O1 / O) @ D1 - p * p * sp.identity(m)
    even = np.array([-(1 / r[1] + 1 / r[2]), r[2] / (r[1] * (r[2] - r[1])), -r[1] / (r[2] * (r[2] - r[1]))])

    def answer(A, b, cols):
        """smooth at the bottom, nought far out"""
        A = A.tolil()
        for q in range(cols):
            A[q * m], A[(q + 1) * m - 1] = 0, 0
            A[(q + 1) * m - 1, (q + 1) * m - 1] = 1
            b[q * m] = b[(q + 1) * m - 1] = 0
        for j in range(3):
            for q in range(cols):
                A[(cols - 1) * m, q * m + j] = even[j] * (1 if q == 0 else t)
        if cols == 2:
            A[0, 0], A[0, m] = 1, -1
        return sl.spsolve(A.tocsc(), b)
    G = answer(base, -D, 1)
    third = 1 / 3 if "T4" not in MUT else 1 / 2
    g = 2 * third * G
    g1 = D1 @ g
    q = n * push * D
    L, L1 = O2 + t * k, O3 + t * k1
    f = O / (2 * w * O2)                               # x from gravity's rule
    xa, xb, xg = dg(f) @ (D1 * 1.5 + dg(t * ri - w * O1 / O)), dg(f) @ (D1 * (t / 2) - dg(t * ri)), f * 1.5 * g1
    cx = (2 * O1 * O2 - O1 * L - O * L1) / O ** 2
    Xa, Xb = dg(O1 ** 2 / O ** 2 - O2 / O) + dg(cx) @ xa, dg(-t * k / O) + dg(cx) @ xb
    crr, ctt = w * (O3 / O - O2 * O1 / O ** 2), w * (k1 / O + O1 * k / O ** 2)
    src = push * D - (D + q) / w
    A = [[-.5 * (base - dg(2 * t * ri ** 2)) + Xa + dg(w * (O2 / O - O1 ** 2 / O ** 2)) + dg(crr) @ xa,
          -.5 * dg(2 * t * ri ** 2) + Xb + dg(crr) @ xb],
         [-dg(ri ** 2) + Xa + dg(ctt) @ xa, -.5 * (base - dg(2 * ri ** 2)) + Xb + dg(w * k / O) + dg(ctt) @ xb]]
    b = [src - (cx + crr) * xg, src - (cx + ctt) * xg]
    if n == 1:
        al = answer(A[0][0], b[0], 1)
        be = 0 * al
    else:
        z = answer(sp.bmat(A), np.r_[b[0], b[1]], 2)
        al, be = z[:m], z[m:]
    N = -(al + t * be + g) / 2
    X = Xa @ al + Xb @ be + cx * xg
    miss = -.5 * (base @ N) + X - (D * third - (D + q) / w)                           # the equation not used
    on = lambda F: tr(wt * F * D)
    return dict(n0=tr(wt), G=on(G), N=on(N), X=tr(wt * X), miss=np.abs(miss[5:-5]).max() / D.max())


def fine(p, **a):
    """two grids to one better number: G - 1/(n0 p^2), N + 1/(3 n0 p^2), n0"""
    v = []
    for M in (3000, 6000):
        o = field(p, M=M, **a)
        v.append(np.array([o["G"] - 1 / o["n0"] / p ** 2, o["N"] + 1 / (3 * o["n0"] * p * p), o["n0"]]))
    return v[1] + (v[1] - v[0]) / 3


def once(p, **a):
    o = field(p, M=3000, **a)
    return np.array([o["G"] - 1 / o["n0"] / p ** 2, o["N"] + 1 / (3 * o["n0"] * p * p), o["n0"]])


def gam(G, N):
    """a body at rest has T = -rho: h_ij over h_00"""
    return (2 * G / 3 - N) / (4 * G / 3 + N)


def t1():
    import sympy as sy
    n, r, p, b = sy.symbols("n rho p b", positive=True)
    D2 = n + (2 if "T1" not in MUT else 3)
    T = -r + 3 * p + n * b
    need = sy.solve(b - T / D2, b)[0]
    g = lambda q: sy.simplify((-T / D2 / (r + T / D2)).subs(p, 0).subs(b, q))
    ok = sy.simplify(need + (r - 3 * p) / 2) == 0 and sy.simplify(g(0) - 1 / (n + 1)) == 0 and g(-r / 2) == 1
    return ok and g(r / n) == 0, "b = -(rho - 3 p)/2 for any n; gamma = 1/(n + 1) without it, 1/5 for four; and 0 if " \
        "all the energy is hidden motion"


def spread(r):
    """spin-2 waves of one thin plane, over the one held wave, at distance r (in ell)"""
    from scipy.integrate import quad
    from scipy.special import j1, y1

    def f(q):
        x = math.exp(q)
        return 2 / math.pi ** 2 * math.exp(-x * r) / (j1(x) ** 2 + y1(x) ** 2)
    return 1 + quad(f, -25, math.log(60 / r), limit=400)[0]


def plane(r):
    """h_00 and h_ij over 2GM/r: (T_mn - eta T/3) on all waves, and the plane's bend, a massless -eta T/6"""
    F, c = spread(r), 1 / 6 if "T2" not in MUT else 0
    return 2 * (2 * F / 3 - c), 2 * (F / 3 + c)


def t2():
    from scipy.special import kn
    ok = True
    for p in (.3, 1., 4.):                             # G = K2(p Z)/(2 p K1(p)) Z^2, Z = 1 + |z|: law and jump
        g = lambda z: z * z * kn(2, p * z) / (2 * p * kn(1, p))
        h, z = 1e-3, 1.7
        bend = (g(z + h) + g(z - h) - 2 * g(z)) / h ** 2 - 3 / z * (g(z + h) - g(z - h)) / 2 / h
        ok = ok and abs(bend - p * p * g(z)) < 1e-5
        ok = ok and abs((g(1 + h) - g(1)) / h - h / 2 * (3 * -.5 + p * p * g(1)) + .5) < 1e-4
    far, near = plane(20.), plane(.002)
    ok = ok and abs((far[0] - 1) * 400 - 2 / 3) < .03 and abs((far[1] - 1) * 400 - 1 / 3) < .015
    ok = ok and abs(near[1] / near[0] - .5) < .01
    o = field(.5, n=1, d=.01, s=.0005, M=6000)         # the same out of the full set of equations, plane made thin
    ok = ok and abs(gam(o["G"], o["N"]) / gam(kn(2, .5) / kn(1, .5), -4 / 3) - 1) < .01
    return ok, "one plane: 1 + 2/3 (ell/r)^2 in h_00, 1 + 1/3 (ell/r)^2 in h_ij; gamma at r/ell = .1, 1, 5, 50: " \
        + ", ".join("%.4f" % (plane(r)[1] / plane(r)[0]) for r in (.1, 1., 5., 50.))


def t3():
    got = {}
    for n in (1, 2, 4):
        for d in (.5, 0.):
            v = [field(p, n=n, d=d, M=6000)["X"] for p in (.02, .01)]
            got[n, d] = (n + 2) / n * (v[1] + (v[1] - v[0]) / 3)     # n b/(n + 2) = what the shape answers with, T = 1
    aim = .5 if "T3" not in MUT else .25
    return all(abs(v - aim) < .01 for v in got.values()), "the shape's own answer, averaged, is b = T/2 = " \
        "-(rho - 3p)/2 in each direction: " + ", ".join("%.3f" % v for v in got.values()) + (
            " for n = 1, 2, 4 in two valleys")


def t4():
    ok, out = True, []
    for d in (.5, 0.):
        v = [fine(p, d=d, s=.02) for p in (.04, .02, .01)]
        run = (v[2] - v[1]) / math.log(2)
        ok = ok and abs(run[0] / (2 * math.pi ** 2 / 4 / v[2][2] ** 2) - 1) < .02      # W/(4 n0^2), W = 2 pi^2
        ok = ok and abs(run[1] / run[0]) < .002 and field(.02, d=d)["miss"] < 1e-6
        o = field(.004, d=d, s=.02)
        ok = ok and abs(gam(o["G"], o["N"]) - 1) < 2e-3
        out.append((run[0], run[1]))
    return ok, "round valley: gamma = 1 far off, G = G_D/n0; log parts of G and N: %s; the unused equation holds" % (
        "; ".join("%.3f and %.4f" % q for q in out))


def t5():
    v = {n: gam(*(field(300., n=n, s=.001)[q] for q in "GN")) for n in (1, 2, 4)}
    add = 1 if "T5" not in MUT else 2
    return all(abs(q * (n + add) - 1) < .02 for n, q in v.items()), "close by gamma = %s for n = 1, 2, 4" % (
        ", ".join("%.3f" % q for q in v.values()))


KINDS = (("no hidden stress", 0.), ("all hidden motion", -.25), ("the reader's tension", .5))  # over T = -rho


def t6():
    v = {k: (fine(.02, push=b), fine(.01, push=b)) for k, b in KINDS}
    run = [(q[1] - q[0])[1] for q in v.values()]
    base = v["no hidden stress"][1]
    ok = max(run) - min(run) < 2e-4 * (1 if "T6" not in MUT else 0)
    ok = ok and all(abs(q[1][0] - base[0]) < 1e-9 for q in v.values())
    shift = [q[1][1] - base[1] for q in v.values()]
    return ok and abs(shift[1]) > .5 and abs(shift[2]) > 1, "hidden push or tension leaves the 1/r and 1/r^3 parts " \
        "alone; what changes is local (%.2f and %.2f, no 1/r^3 tail)" % (
            shift[1], shift[2])


def t7():
    import sympy as sy
    s = sy.symbols("s", positive=True)
    ok = True
    for n in (1, 2, 3, 4):                             # Om = 1 + sum |y_i|/L_i: n0 and W over 2^n prod L
        n0 = sy.integrate(s ** (n - 1) / sy.factorial(n - 1) * (1 + s) ** -(n + 2), (s, 0, sy.oo))
        W = sy.Rational(2, n * (n + 1)) / sy.factorial(n - 1)                         # mean of t_i^2 on a simplex
        ok = ok and sy.simplify(W / (4 * n0) - sy.Rational(1, 2)) == 0
        ok = ok and (n != 4 or sy.simplify(16 * n0 - sy.Rational(2, 15)) == 0)
    # one plane and one wall, reaches 2 and 1, on a grid (a quarter of it), the source over the first cells
    L = (2., 1.) if "T7" not in MUT else (2., 2.)

    def G(p, M):
        c = [q * .02 * np.sinh(np.linspace(0, math.asinh(20 / p / .02 / q), M + 1)) for q in (1., 1.)]
        m = [(q[1:] + q[:-1]) / 2 for q in c]
        h = [np.diff(q) for q in c]
        X, Y = np.meshgrid(m[0], m[1], indexing="ij")
        O = lambda x, y: (1 + x / L[0] + y / L[1]) ** -4.
        vol = np.outer(h[0], h[1]) * O(X, Y)
        ex = np.outer(1 / np.diff(m[0]), h[1]) * O(c[0][1:-1, None], m[1][None, :])
        ey = np.outer(h[0], 1 / np.diff(m[1])) * O(m[0][:, None], c[1][None, 1:-1])
        no = np.arange(M * M).reshape(M, M)
        i, j = np.r_[no[:-1].ravel(), no[:, :-1].ravel()], np.r_[no[1:].ravel(), no[:, 1:].ravel()]
        w = np.r_[ex.ravel(), ey.ravel()]
        A = sp.coo_matrix((np.r_[w, w, -w, -w], (np.r_[i, j, i, j], np.r_[i, j, j, i])), shape=(M * M,) * 2)
        D = np.exp(-(X ** 2 + Y ** 2) / (2 * .1 ** 2)) * vol
        D /= 4 * D.sum()
        g = sl.spsolve((A + sp.diags(p * p * vol.ravel())).tocsc(), D.ravel())
        return 4 * float(g @ D.ravel()) - 1 / (4 * vol.sum() * p * p), 4 * vol.sum()
    a, b = G(.03, 170), G(.015, 170)
    got = (b[0] - a[0]) / math.log(2) * b[1]
    return ok and abs(got / 2.5 - 1) < .05, "thin walls: (sum of reaches^2)/2 for n = 1 to 4, so (ell^2 + 3 a^2)/2; " \
        "one plane and one wall with reaches 2 and 1 by a grid: %.2f for 2.50" % got


def t8():
    s, ps = .05, np.logspace(-2.3, 2.3, 47)
    from scipy.interpolate import CubicSpline
    p = np.arange(1, 32001) * .005
    rs = (.1, .3, 1., 3., 10.)
    out = {}
    for name, b in KINDS:
        v = np.array([(fine if x < .5 else once)(x, push=b)[:2] for x in ps])
        n0 = field(.02)["n0"]
        # far parts on their own; the body is spread over s along us too
        G, N = (CubicSpline(np.log(ps), v[:, q])(np.log(p)) * np.exp(-(p * s) ** 2 / 2) for q in (0, 1))
        row = []
        for r in rs:
            wave = p * np.sin(p * r) * .005 * 2 / math.pi
            g1, n1 = 1 + n0 * (wave @ G), -1 / 3 + n0 * (wave @ N)
            row.append(gam(g1, n1))
        out[name] = row
    far = [q[-1] for q in out.values()]
    want = 1 - math.pi ** 2 / 3 / n0 / rs[-1] ** 2 if "T8" not in MUT else .5        # 1 - (2/3) W/(4 n0 r^2)
    ok = all(abs(q - want) < .01 for q in far) and abs(out["no hidden stress"][0] - .2) < .06
    return ok, "gamma at r = .1, .3, 1, 3, 10 reaches: " + "; ".join(
        "%s %s" % (k, ", ".join("%.2f" % x for x in q)) for k, q in out.items())


def t9():
    x, wt = np.polynomial.legendre.leggauss(48)
    x, wt = (x + 1) / 2, wt / 2
    uu, ju = x ** 2 / (1 - x), (2 * x * (1 - x) + x ** 2) / (1 - x) ** 2 * wt
    v = np.stack(np.meshgrid(uu, uu, uu, indexing="ij"), -1).reshape(-1, 3)
    W, r2 = np.einsum("i,j,k->ijk", ju, ju, ju).ravel(), (v * v).sum(1)
    out = []
    for d in (0., .25, .5, .77):
        c = 1 / (math.sqrt(1 + d * d) + 2 * d)
        F = 1 + c * sum(np.sqrt(v[:, i] ** 2 + d * d * (1 + r2)) - d for i in range(3))
        out.append((W @ (F ** -6 * r2)) / (W @ F ** -6))
    ok = abs(out[0] - (3 if "T9" not in MUT else 1)) < .03 and all(abs(q / 3 - 1) < .1 for q in out)
    return ok, "3 a^2 becomes %s a^2 at d = 1/4, " \
        "1/2, .77 in the thick variant" % ", ".join("%.1f" % q for q in out[1:])


CHECKS = [("T%d" % (i + 1), f) for i, f in enumerate((t1, t2, t3, t4, t5, t6, t7, t8, t9))]


def main():
    good, mutants = 0, "--mutants" in sys.argv
    for n, f in CHECKS:
        MUT.clear()
        if mutants:
            MUT.add(n)
        ok, txt = f()
        good += bool(ok) != mutants
        print("%-3s %s" % (n, ("NOT caught" if ok else "caught") if mutants else ("ok    " if ok else "FAIL  ") + txt),
              flush=True)
    print("%d of %d%s" % (good, len(CHECKS), " mutants caught" if mutants else ""))
    sys.exit(good != len(CHECKS))


if __name__ == "__main__":
    main()
