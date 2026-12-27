#!/usr/bin/env python3
"""check_eqns_807.py -- second reader's sums for EQNS-807.md (items 807 to 814).  Own code, other roads.
Not a proof of any ruling (441).  Nothing is imported from the page's script.

  exact (sympy, rational points): K1 to K7, K9, K10       computed (floats): K8 (roots, floors), K11
  assumed: Einstein's law, thin planes, classical fields; a clock theta on plane n; long waves where said.
  READ from the record: l = 0.667 nm, 10.607 um; l5 = 5.6e-27, 1.4e-25 m; walls' reach 1.53 to 6 l5; l8 0.88 to 1.75 l5.
  recalled: our sky's gravity is right within 10 %; 1 - k of ours under 3e-15.
Letters: k = their light over gravity's; g = V_P/V_n, the leak at n over ours; la, al = lambda, alpha of the clock;
K = 8 pi G/c^4; A = size of a metre at n along the bulk, ours 1 (still, evenly bent bulk: g = A^2); w = push/weight.
Usage: --selftest (one line a check), --mutants (one a check; every one must fail).
"""
import math
import random
import sys

import numpy as np
import sympy as sp
from scipy.special import exp1, kve

ELL, L5 = (0.667e-9, 10.607e-6), (5.6e-27, 1.4e-25)
R = sp.Rational


def pair(x):
    return "%.2g, %.2g" % tuple(x)


# ---------------------------------------------------------------- K1 one beat, by whose clock?
def k1(m=0):
    """Their gravity from a still ball: 2 lap(phi)/(g K) = k rho (matter's cost per second is k sqrt(q)), phi their own
       potential, rho by their joules and metres.  Then own Planck length, and Planck time by three clocks"""
    g, k, K, rho, N, A = sp.symbols("g k K rho N A", positive=True)
    lap = sp.solve(2 * sp.Symbol("x") / (g * K) - k * rho, sp.Symbol("x"))[0]
    own = sp.simplify(2 * lap / rho)                                           # K as they read it
    l2 = own / K                                                               # l_n^2 / l_P^2 by their own metre
    ok = sp.simplify(l2 - g * k) == 0
    wave = l2 / k ** 2                                                         # clock by which gravity runs at c there
    shared = wave / (g if not m else 1)                                        # the still bulk's one beat: pace^2 = g
    atoms = l2                                                                 # their atoms tick k times the wave's
    ok &= [sp.solve(sp.Eq(t, 1), k) for t in (wave, shared, atoms)] == [[g], [1], [1 / g]]
    ok &= sp.simplify((l2 / g) * shared) == 1                                  # by shared metre and beat: l t = l_P t_P
    # any still bulk, pace N, ruler A (light there N/A by shared marks; l^2 = N A by own metre)
    t_shared = (N * A / A ** 2) / (N / A) ** 2
    ok &= sp.simplify(t_shared - A / N) == 0                                   # one shared beat <=> one light
    t_wave = N * A / (N / A) ** 2                                            # the board's N = A^3 belongs to this clock
    ok &= sp.simplify(t_wave.subs(N, A ** 3)) == 1 and sp.simplify(t_shared.subs(N, A ** 3)) != 1
    return ok, "l_n^2 = g k. t_n = t_P by the still bulk's shared beat gives k = 1; by the wave's clock carried " \
        "to their plane k = g; by their own atoms k = 1/g. By shared marks l_n t_n = l_P t_P always"


# ---------------------------------------------------------------- K2 the three rules, d(n)
def k2(m=0):
    """l, light, t (wave's clock), still gravity, depth in l, what one E counts for there: 1/(k sqrt g)"""
    def row(g, k):
        return [math.sqrt(g * k), k, math.sqrt(g / k), g * k, -.5 * math.log(g), 1 / (k * math.sqrt(g if not m else 1))]
    h = math.sqrt(.5)
    rows = [row(.5, 1.), row(1., .5), row(h, h), row(.5, .5)]
    want = [[.7071, 1, .7071, .5, .3466, 1.4142], [.7071, .5, 1.4142, .5, 0, 2], [.7071, .7071, 1, .5, .1733, 1.6818],
            [.5, .5, 1, .25, .3466, 2.8284]]
    ok = all(abs(x - y) < 2e-4 for a, b in zip(rows, want) for x, y in zip(a, b))
    wall = 1 / math.sqrt(h) - 1                                                # A = 1/(1 + w/a) = sqrt(g)
    ruler = math.log(1 + wall)
    ok &= abs(wall - .1892) < 1e-3 and abs(ruler - .1733) < 1e-3
    return ok, "E counts for 1.41 (wave alone), 2 (product), 1.68 (one beat, still half), 2.83 (one beat, leak " \
        "half). " \
        "Along a wall one beat's d(n) lies %.2f a off, %.2f to %.2f l5" % (ruler, 1.53 * ruler, 6 * ruler)


# ---------------------------------------------------------------- K3 way (a) in their own metric's dress
def k3(m=0):
    """N sqrt h (R3 + K.K - (1+la) K^2)/2Kn, written with N^ = k N: Einstein's action of q^ with own Planck length, less
       (1-k^2) shear^2, less k^2 (la - edge) swelling^2.  K_ij a random table"""
    rng, ok = random.Random(7), True
    for _ in range(20):
        k, la, Kn, N, R3 = (R(rng.randint(1, 30), rng.randint(5, 40)) for _ in range(5))
        M = sp.Matrix(3, 3, lambda i, j: 0)
        for i in range(3):
            for j in range(i, 3):
                M[i, j] = M[j, i] = R(rng.randint(-9, 9), rng.randint(1, 7))
        q = N * (R3 + (M * M).trace() - (1 + la) * M.trace() ** 2) / (2 * Kn)
        Mh, Nh, Kown = M / k, k * N, k * Kn                                    # slopes by their clock
        s2 = (Mh * Mh).trace() - Mh.trace() ** 2 / 3
        ein = R3 + (Mh * Mh).trace() - Mh.trace() ** 2
        edge = R(2, 3) * (1 / k ** 2 - 1) if not m else (1 / k ** 2 - 1)
        ok &= q == Nh * (ein - (1 - k ** 2) * s2 - k ** 2 * (la - edge) * Mh.trace() ** 2) / (2 * Kown)
    u = sp.Matrix([-1, 0, 0, 0])
    kk = sp.Symbol("k", positive=True)
    eta = sp.diag(-1, 1, 1, 1)
    qh, uh = eta + (1 - kk ** 2) * u * u.T, kk * u                             # and back: q = q^ - (1/k^2 - 1) u^ u^
    ok &= sp.simplify(qh - (1 / kk ** 2 - 1) * uh * uh.T - eta) == sp.zeros(4) and sp.simplify(qh.det() + kk ** 2) == 0
    return ok, "at the edge (a) is Einstein's action of their own metric, own Planck length in front, less (1-k^2) x " \
        "shear squared: nothing else. Each metric can be made from the other and the clock"


# ---------------------------------------------------------------- K4 the sister page's (a')
def k4(m=0):
    """(1/2kKn) sqrt(-q^) R(q^) = (1/2Kn) sqrt(-q) [R + (1/k^2-1)(K.K - K^2)]: is a clock's stiffness in it?"""
    rng, ok = random.Random(8), True
    k, H, Kr, A = sp.symbols("k H Krho A", positive=True)
    for _ in range(20):
        M = sp.Matrix(3, 3, lambda i, j: 0)
        for i in range(3):
            for j in range(i, 3):
                M[i, j] = M[j, i] = R(rng.randint(-9, 9), rng.randint(1, 7))
        s2 = (M * M).trace() - M.trace() ** 2 / 3
        extra = (1 / k ** 2 - 1) * ((M * M).trace() - M.trace() ** 2)
        lam = R(2, 3) * (1 / k ** 2 - 1)
        ok &= sp.simplify(extra - (1 / k ** 2 - 1) * s2 + lam * M.trace() ** 2) == 0      # lambda at the edge, + shear
    # in one bulk with us, gap held: the plane's part weighs (1/Kn) A^2 = 1/K_P at any depth
    lam = R(2, 3) * (1 / k ** 2 - 1)
    weight = (1 / A ** 2) * A ** 4 * A ** -2 if not m else A ** 2
    Hs = sp.solve(3 * H ** 2 * (1 + R(3, 2) * lam * weight) - Kr, H)[0]
    ok &= sp.simplify(3 * Hs ** 2 / Kr - k ** 2) == 0                          # our sky: k^2 G, as with (a) at its edge
    speed2 = 1 / (1 + (1 / k ** 2 - 1) * weight)
    ok &= sp.simplify(speed2 - k ** 2) == 0                                     # and our gravity's waves at k
    return ok, "(a') has lambda = (2/3)(1/k^2 - 1) inside it, and as much stiffness against shear. In one bulk with " \
        "us " \
        "our sky reads k^2 G as before, and our waves run at k besides, at any depth"


# ---------------------------------------------------------------- K5 the brake: gap held or free
def k5(m=0):
    """Long waves, two planes at unlike depth, conformal time: L = -3 al a'^2 + B b'^2 - (weights), B = 3 be - 4.5 ka,
       be = change of the bend's reach over 2 K5, ka = la/Kn.  Checked against the join at plane n (exact, low speed)"""
    t = sp.Symbol("t")
    al, be, ka, Mp, Mn, k, la, A = sp.symbols("al be ka Mp Mn k la A", positive=True)
    a, b = sp.Function("a")(t), sp.Function("b")(t)
    B = 3 * be - R(9, 2) * ka
    ap, bp = a.diff(t), b.diff(t)
    L = -3 * al * ap ** 2 + B * bp ** 2 - a * Mp - k * b * Mn
    ea = L.diff(a) - L.diff(ap).diff(t)
    eb = L.diff(b) - L.diff(bp).diff(t)
    ok = not ea.has(b) and not ea.has(ka) and not eb.has(a)                    # free: neither law knows the other
    app, bpp = sp.solve(ea, a.diff(t, 2))[0], sp.solve(eb, b.diff(t, 2))[0]
    own = B * bp ** 2 + k * b * Mn
    ok &= sp.simplify(own.diff(t).subs(b.diff(t, 2), bpp)) == 0                # their whole share in ours is one number
    ok &= sp.simplify(app - Mp / (6 * al)) == 0                                # our own G, whatever lambda
    # the join at n: sqrt(X+1/l2^2) - sqrt(X+1/l1^2) = (K5/3)(sn + k rho - 4.5 ka X), first order in X
    X, l1, l2, K5, rho, e = sp.symbols("X l1 l2 K5 rho e", positive=True)
    lhs = sp.sqrt(e * X + 1 / l2 ** 2) - sp.sqrt(e * X + 1 / l1 ** 2)
    c1 = sp.simplify(sp.diff(lhs, e).subs(e, 0))
    join = sp.simplify(c1 * 3 / K5 + R(9, 2) * ka * X)                          # = k rho
    ok &= sp.simplify(join - (-X * B).subs(be, (l1 - l2) / (2 * K5))) == 0
    # held: b = A a, total strength 1/K = al - be A^2, ka = la/Kn = la/(K A^2)
    K = sp.Symbol("K", positive=True)
    tot = -3 * al + B * A ** 2
    held = sp.simplify(tot.subs(ka, la / (K * A ** 2)).subs(al, 1 / K + be * A ** 2))
    ok &= sp.simplify(held + 3 * (1 + R(3, 2) * la) / K) == 0
    drift = [math.log(s / (2 * math.sqrt(s) - 1)) if not m else 0 for s in (2, 10)]        # an empty n, set off with us
    ok &= abs(drift[0] - .0900) < 1e-3 and abs(drift[1] - .6309) < 1e-3
    return ok, "gap held: our sky reads G/(1+3la/2), exact, any depth. Gap free: our law has no la in it, theirs " \
        "adds " \
        "one number falling as 1/a^4; but the gap opens, %.2f l while our sky doubles, %.2f l at tenfold" % tuple(drift)


# ------------------------------------------------------------ K6 with the gap free the leak no longer sets their pull
def k6(m=0):
    """Two metrics in one shape, q_n = (size)^2 q_P, strengths c1 > 0, c2 = -be A^2: a still ball on n"""
    c1, c2, rho, p, d, A, el, be = sp.symbols("c1 c2 rho p d A l be")
    # Psi_P = p, Phi_P = 2p (no weight there), Phi_n = 2p + d, Psi_n = p - d; lap = 1
    s = sp.solve([c1 * p + c2 * (p + 2 * d), 2 * (c1 * p + c2 * (p - d)) - rho], [p, d], dict=True)[0]
    phi = sp.simplify((2 * p + d).subs(s))
    ok = sp.simplify(phi - rho * (2 / (3 * (c1 + c2)) - 1 / (6 * c2))) == 0
    # print's case: two planes, second of push below nought: Brans and Dicke's number 2w+3 = 3 e^(-2d/l) on it
    C = el * (1 - A ** 2)
    bd = (1 + 1 / (3 * A ** 2)) / (2 * C)
    ok &= sp.simplify(phi.subs({c1: el, c2: -el * A ** 2, rho: 1}) - bd) == 0
    # their reading over ours (a ball on our plane), push above nought: 0 < be < l/2 (far side's reach above nought)
    ours = 2 / (3 * (c1 + c2)) - 1 / (6 * c1)
    f = sp.lambdify((A, be), sp.simplify((A ** 2 * phi / rho / ours).subs({c1: 1, c2: -be * A ** 2})))
    low = min(f(x, y) for x in np.linspace(.001, 1, 200) for y in np.linspace(.001, .5, 200))
    ok &= low > (2 / 3 - 1e-3 if not m else 1)
    ok &= sp.simplify(ours.subs({c1: 1, c2: -be * A ** 2}) * 2 * (1 - be * A ** 2) - (1 + be * A ** 2 / 3)) == 0
    deep = .5 * math.log(.5 * (2 * 4e4 + 3) / 3)                          # ours: 2w+3 = 3/(be A^2), w > 4e4 (recalled)
    ok &= 4.7 < deep < 4.8
    return ok, "gap free: a second pull, by the gap itself; on a plane of push above nought still things then read " \
        "at least %.2f of our gravity at any depth; half by depth needs the gap held. We'd see that pull here too " \
        "from a plane that pushes much, unless it lies %.1f l down" % (low, deep)


# ---------------------------------------------------------------- K7 one beat (k = g) put into the page's bounds
def k7(m=0):
    top = R(2, 3) * (1 / R(9, 10) - 1)                                          # la that takes a tenth off our sky
    g, w = sp.symbols("g w", positive=True)
    gm = sp.solve(R(2, 3) * (1 / g ** 2 - 1) - top, g)[0]
    share = [float(sp.solve(top * (1 - w + kk ** 2 * w) - R(2, 3) * (1 - kk ** 2) * w * (1 if not m else 2), w)[0])
             for kk in (sp.sqrt(R(1, 2)), R(1, 2))]
    ok = abs(float(gm) - .9487) < 1e-3 and abs(share[0] - .2) < 1e-6 and abs(share[1] - .13333) < 1e-4
    depth = -.5 * math.log(float(gm))
    la = [2 / 3 * (1 / x - 1) for x in (.5, .25)]
    sky = [1 / (1 + 1.5 * x) for x in la]
    ok &= abs(sky[0] - .5) < 1e-12 and abs(sky[1] - .25) < 1e-12
    face = [(math.sqrt((1 + x) / (2 * x)), (2 * x / (1 + x)) ** 1.5) for x in (math.sqrt(.5), .5)]
    ok &= abs(face[0][0] - 1.0987) < 1e-3 and abs(face[0][1] - .7540) < 1e-3
    near = [2 * b / a for a, b in zip(ELL, (8.5e-18, 2.1e-16))]
    return ok, "least la = (2/3)(1/g^2 - 1), our sky reads g^2 G if they fill it. Within a tenth: g over %.3f, %.3f " \
        "l " \
        "deep (%s m), or at still half / leak half under %.2f / %.2f of all weight. Face %.3f, %.3f r_h, heat %.2f, " \
        "%.2f. Beside us 1 - k to %s" % (float(gm), depth, pair(depth * x for x in ELL), share[0], share[1], face[0][0],
                                         face[1][0], face[0][1], face[1][1], pair(near))


# ---------------------------------------------------------------- K8 the clock on a thin and a thick plane
def sector():
    """(phi, psi, zeta) on a flat plane from gravity's own projectors: s P2 - 2 P0, s the bulk's share for spin 2;
       checked against the plain action at s = 1; then the clock's terms; mu: (a')'s motion part"""
    om, q, s, al, la, mu = sp.symbols("omega q s alpha lambda mu", real=True)
    eta, pm, p2 = sp.diag(-1, 1, 1, 1), sp.Matrix([-om, q, 0, 0]), q ** 2 - om ** 2
    th = eta - (eta * pm) * (eta * pm).T / p2
    H = [sp.zeros(4) for _ in range(3)]
    H[0][0, 0] = -2
    H[1][0, 1] = H[1][1, 0] = sp.I * q
    for i in (1, 2, 3):
        H[2][i, i] = 2

    def tr(h):
        return (th * h).trace()
    P0 = sp.Matrix(3, 3, lambda i, j: sp.simplify(tr(H[i].conjugate()) * tr(H[j]) / 3))
    P2 = sp.Matrix(3, 3, lambda i, j: sp.simplify((th * H[i].conjugate() * th * H[j]).trace())) - P0
    zt, dp = sp.Matrix([[0, 0, -sp.I * om]]), sp.Matrix([[0, -q ** 2, 0]])
    ph, z = sp.Matrix([[1, 0, 0]]), sp.Matrix([[0, 0, 1]])

    def her(x, y):
        n = x.H * y
        return (n + n.H) / 2
    mot = (-6 * her(zt, zt) + 4 * her(zt, dp)) / 2
    adm = mot + q ** 2 * her(z, z) + 2 * q ** 2 * her(ph, z)
    same = sp.simplify(-p2 / 8 * (P2 - 2 * P0) - adm) == sp.zeros(3)
    S = -p2 / 8 * (s * P2 - 2 * P0) - la / 2 * her(3 * zt - dp, 3 * zt - dp) + al / 2 * q ** 2 * her(ph, ph) + mu * mot
    D = sp.factor(sp.simplify(S.det()) * 12 * p2 / q ** 6)
    return same, sp.expand(D), (om, q, s, al, la, mu)


def k8(m=0):
    ok, D, (om, q, s, al, la, mu) = sector()
    W = sp.Symbol("W", positive=True)                                          # om^2 = -W: a runaway of rate sqrt W
    F = sp.expand(D.subs(om, sp.I * sp.sqrt(W)).subs(q, 1))
    P = sp.Poly(F.subs(mu, 0), W)
    ok &= sp.simplify(P.nth(0) - la * ((6 + al) * s - 4 * al) * (1 if not m else 2)) == 0
    ok &= all(sp.expand(c).subs({al: 1, la: 1, s: 1}) > 0 for c in P.all_coeffs()[:-1])
    ok &= sp.simplify(F.subs({al: 0, mu: 0}) - 6 * la * s * (1 + W)) == 0       # al = 0: no wave of its own
    ok &= sp.simplify(F.subs({al: 0, la: 0}) - 4 * mu ** 2 * W * (1 - s)) == 0  # (a'): no runaway, weight, no spring
    f = sp.lambdify((W, s, al, la), F.subs(mu, 0))

    def runs(a, L, floor):
        """thin plane: s = 2 K1/(x K2); a plane of thickness T l keeps s >= T"""
        x0 = 6 / a
        for y in (.3 * x0, 3 * x0, 30 * x0):
            for w in np.logspace(-4, 3, 300):
                x = y * math.sqrt(1 + w)
                if f(w, max(2 * kve(1, x) / (x * kve(2, x)), floor), a, L) < 0:
                    return True
        return False
    ok &= runs(.01, 2., 0) and not runs(.01, 2., .0068)                         # s >= 4al/(6+al) = 0.00666 mends it
    flat = [1.5 * b / a for a, b in zip(ELL, L5)]                               # plane as thick as l5: s >= l5/l

    def walls(T, reach, i):                                                   # four hidden ways, a smooth plane T thick
        V = 2 * ELL[i] * (reach * L5[i]) ** 3 / 15
        qs = np.logspace(-3, 1.2, 400) / T
        d = [(1 / T ** 2 - x * x * math.exp(x * x * T * T) * exp1(x * x * T * T)) / (16 * math.pi ** 2) for x in qs]
        return 1.5 * min(1 / (V * x * x * y) for x, y in zip(qs, d))
    wl = [(walls(L5[i], 6, i), walls(L5[i], 1.53, i)) for i in (0, 1)]
    ok &= all(1e-20 < y < 1e-13 for x in wl for y in x)
    sky = 1.4e10
    yrs = [sky / math.sqrt(1.5 * 1.5 / x) for x in flat]                     # CHECK-LIT: rate = sqrt(3 D/2al) H, la = 0
    return ok, "al > 0 runs away only where the bulk's share s < 4al/(6+al). A plane as thick as l5 keeps s >= l5/l: " \
        "sound at every length for al < %s; with the walls %.0e to %.0e, %.0e to %.0e. (a'): no runaway, but no " \
        "spring. " \
        "Below the edge such an al runs off in some %s of their years" % (pair(flat), *wl[0], *wl[1], pair(yrs))


# ---------------------------------------------------------------- K9 below the edge at al = 0, any matter
def k9(m=0):
    """In THEIR metric (matter plain, gravity R3 + k^2 K.K - k^2 (1+la) K^2): the two rules on the start, stepped
       twice, give phi a factor that is nought at some wave length only if la is under the edge"""
    k, la, w, H, Q = sp.symbols("k lambda w H Q", positive=True)
    ph, ps, z, d, v = sp.symbols("phi psi zeta delta v")

    def chain(A_, B_):
        rho = 3 * (3 * B_ - A_) * H ** 2 / 2
        P = (1 + w) * rho
        X = (-P * v + (B_ - A_) * Q * ps) / (A_ - 3 * B_)                      # zeta' - H phi, from the flow's rule
        ham = 4 * Q * z + 2 * (3 * B_ - A_) * H * (3 * X + Q * ps) - 2 * rho * d
        fl = ((z, X + H * ph), (ps, -H * ps - (ph + z) / A_), (Q, -2 * H * Q), (H, -P / (3 * B_ - A_)),
              (d, -(1 + w) * (3 * (X + H * ph) - Q * v + Q * ps)), (v, -ph + 3 * w * H * v - w * d / (1 + w)))
        ds = sp.solve(ham, d)[0]

        def step(f):
            return sp.expand(sp.simplify(sum(sp.diff(f, x) * y for x, y in fl).subs(d, ds)))
        c = step(ham)
        return c, step
    ok = chain(sp.Integer(1), sp.Integer(1))[0] == 0                            # Einstein: nothing left over
    c, step = chain(k ** 2, k ** 2 * (1 + la))
    ok &= c.coeff(ph) == 0
    root = [r for r in sp.solve(sp.factor(step(c).coeff(ph)), Q) if r != 0][0]
    th = 2 + 3 * la
    want = 3 * k ** 2 * (1 + w) * th * (2 - k ** 2 * th * (1 if not m else 2)) / (4 * la) * H ** 2
    ok &= sp.simplify(root - want) == 0
    x = float((root / H ** 2).subs({k: R(1, 2), la: 1, w: 0}))
    return ok, "al = 0: a wave blows up once, when (wave number/growth)^2 reaches 3k^2(1+w)(2+3la)(2-k^2(2+3la))/(4 " \
        "la): " \
        "%.2f at half light, la = 1. Dust, light, any w over -1: one edge, la = (2/3)(1/k^2-1); at w = -1 none" % x


# ---------------------------------------------------------------- K10 what can hold a rest
def k10(m=0):
    """A tie of two metrics alone can't: slide one rest against the other and every pure number of the pair stays"""
    b, k, c = R(3, 5), R(1, 2), sp.Symbol("c")
    ga = 1 / sp.sqrt(1 - b ** 2)
    Lb = sp.eye(4)
    Lb[0, 0] = Lb[1, 1] = ga
    Lb[0, 1] = Lb[1, 0] = ga * b
    eta, gh = sp.diag(-1, 1, 1, 1), sp.diag(-k ** 2, 1, 1, 1)
    x = sp.Symbol("x")
    slid = Lb.T * gh * Lb
    ok = sp.expand((eta * slid - x * sp.eye(4)).det() - (eta * gh - x * sp.eye(4)).det()) == 0 and slid != gh
    om = sp.Symbol("Omega", positive=True)
    ok &= Lb.T * (om ** 2 * eta) * Lb == om ** 2 * eta                          # the still empty bulk has no rest
    fN = sp.Symbol("f", positive=True)                                          # with weight in it, it has one
    heavy = sp.diag(-fN, 1, 1, 1)
    ok &= Lb.T * heavy * Lb != heavy
    ub = sp.Matrix([1, 0, 0, 0]) if not m else sp.zeros(4, 1)                   # a rest lent by the bulk feels a slide
    ok &= sp.simplify((ub.T * slid * ub)[0] - (ub.T * gh * ub)[0]) != 0
    t = sp.Symbol("t")                                                          # a spring with its zero elsewhere:
    a = sp.Function("a")(t)                                                     # (D.u - c)^2 = (D.u)^2 - 2c D.u + c^2,
    ok &= sp.simplify(a ** 3 * 3 * a.diff(t) / a - (a ** 3).diff(t)) == 0       # and sqrt(q) D.u is a whole slope
    ok &= sp.expand((x - c) ** 2 - x ** 2 + 2 * c * x - c ** 2) == 0
    return ok, "no tie made of two metrics alone, with or without slopes, feels an even slide of the rests; a still " \
        "empty bulk lends no rest, one with weight does. A spring set to our growth is the old spring plus a constant"


# ---------------------------------------------------------------- K11 the hole
def k11(m=0):
    """light straight out by q^ in marks that are smooth at gravity's face: where it stands, how fast it parts there"""
    def out(r, k):
        f, c = 1 - 1 / r ** 2, .5 / r ** 2
        E = 1 - .5 / r ** 2                                                     # the resting clock: D.u = 0, last leaf
        F, n = 1 / (E + c), 1 - k * k
        a2, a1, a0 = n * F * F, 2 - 2 * n * E * F, -f + n * E * E
        return 2 * a0 / (-a1 - math.sqrt(a1 * a1 - 4 * a2 * a0)) if a2 > 1e-14 else f / 2

    def face(k):
        lo, hi = .72, 50.
        for _ in range(200):
            mid = .5 * (lo + hi)
            lo, hi = (mid, hi) if out(mid, k) < 0 else (lo, mid)
        h = 1e-6
        return lo, (out(lo + h, k) - out(lo - h, k)) / (2 * h)
    ok, txt = abs(face(1 - 1e-12)[0] - 1) < 1e-6 and abs(face(1 - 1e-12)[1] - 1) < 1e-4, []
    for k in (.5, math.sqrt(.5), .9):
        r, h = face(k)
        want = (2 * k / (1 + k)) ** (1.5 if not m else 1)
        ok &= abs(r - math.sqrt((1 + k) / (2 * k))) < 1e-6 and abs(h - want) < 1e-4
        txt.append("%.3f %.3f" % (r, h))
    # two warm shells, one of gravity's waves, one of their light: the hole colder than the first for it, hotter for
    # the second.  With heats 1 and h there is always a pair h < T_light < T_grav < 1 for which heat climbs
    h = face(.5)[1]
    Tl, Tg = h + .1 * (1 - h), h + .8 * (1 - h)
    ok &= h < Tl < Tg < 1 and (1 / Tl - 1 / Tg) > 0                             # heat out of the colder into the warmer
    s = math.sqrt(.5)                                                           # leaves crowd at a/sqrt2
    e = 1e-5
    rate = (1 / (s + e) ** 2 - 1) * (1 - .5 / (s + e) ** 2) / (.5 / (s + e) ** 2) / e
    ok &= abs(rate - 2 * math.sqrt(2)) < 1e-3
    return ok, "face and heat at k = 0.5, 0.71, 0.9: %s; a machine between the two heats yields up to %.2f, %.2f; " \
        "the " \
        "white face for their light fades e-fold in %.2f r_h/c" % (", ".join(txt), 1 - h, 1 - face(s)[1], 1 / rate)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11]


def main():
    if "--selftest" in sys.argv or "--mutants" in sys.argv:
        mut, bad = "--mutants" in sys.argv, 0
        for f in CHECKS:
            try:
                ok, txt = f(1 if mut else 0)
            except (ValueError, ZeroDivisionError, OverflowError, TypeError, IndexError) as err:
                ok, txt = False, "raised %s %s" % (type(err).__name__, str(err)[:60])
            bad += bool(ok) if mut else not ok
            print("%-4s %s" % (f.__name__.upper(), ("mutant NOT CAUGHT" if ok else "mutant caught") if mut else
                               ("ok    " if ok else "FAIL  ") + txt), flush=True)
        print("%d %s, %d %s" % (len(CHECKS), "mutants" if mut else "checks", bad, "not caught" if mut else "failed"))
        sys.exit(1 if bad else 0)
    print(__doc__)


if __name__ == "__main__":
    main()
