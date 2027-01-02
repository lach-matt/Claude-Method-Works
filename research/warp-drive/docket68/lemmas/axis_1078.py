#!/usr/bin/env python3.11
"""axis_1078.py -- item 1078: the wide axis as the axis of size; its identities, its algebra, and what the hierarchy of
the twenty-six constants does and doesn't say of it.  Own code; numpy, scipy, sympy, mpmath.
  --selftest   all checks (a01 to a30; a27 to a30 from the second reader)        --mutants   one broken copy a check; each has to fail
Lengths in l (the bend), unless told.  Labels in AXIS-1078.md."""
import sys, itertools, math
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy import integrate, special

MUT = None
def m(k): return MUT == k

LP = 1.616255e-35; HBARC = 1.973269804e-7          # m ; eV m
ELL = (0.667e-9, 10.607e-6)
# Table 1 of the constants paper: slot, name, value, size-power (how many units of weight it is counted in)
T26 = [("1.1","g1",4.612e-1,0),("1.2","g2",6.510e-1,0),("1.3","g3",1.210,0),("1.4","dark energy",2.845e-122,2),
 ("2.1","m_H",1.025e-17,1),("2.2","v",2.017e-17,1),("2.3","q12",2.252e-1,0),("2.4","q23",4.189e-2,0),
 ("2.5","q13",3.763e-3,0),("2.6","dq",1.154,0),("2.7","l12",3.070e-1,0),("2.8","l23",5.330e-1,0),
 ("2.9","l13",2.170e-2,0),("2.10","dl",3.801,0),("3.1","u",1.769e-22,1),("3.2","d",3.850e-22,1),
 ("3.3","c",1.043e-19,1),("3.4","s",7.609e-21,1),("3.5","t",1.414e-17,1),("3.6","b",3.429e-19,1),
 ("4.1","e",4.185e-23,1),("4.2","nu1",8.191e-32,1),("4.3","mu",8.654e-21,1),("4.4","nu2",7.187e-31,1),
 ("4.5","tau",1.455e-19,1),("4.6","nu3",4.113e-30,1)]

# ------------------------------------------------------------------------------------------- 1. the name of the axis
def a01():
    """a small step off a plane keeps light's cone just if its bend is alike in every direction: K = H g"""
    eta = sp.diag(-1, 1, 1, 1)
    K = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"k{min(i,j)}{max(i,j)}"))
    rows = []
    for v in [(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1),(Fr(3,5),Fr(4,5),0),(0,Fr(3,5),Fr(4,5)),(Fr(4,5),0,Fr(3,5))]:
        n = sp.Matrix([1, *[sp.Rational(x) for x in v]])
        rows.append((n.T*K*n)[0])
    if m("a01"): rows = rows[:5]
    sol = sp.solve(rows, list(K.free_symbols), dict=True)[0]
    left = K.subs(sol)
    free = left.free_symbols
    ok = len(free) == 1 and sp.simplify(left - left[1, 1]*eta) == sp.zeros(4)
    return ok, "K that keeps every ray a ray: one number times the plane's own measure"

def a02():
    """stuff on the plane: beside the size comes a shear.  Push s, dust r (like sides, Einstein's law):
    K_ab = -(k/2)(S_ab - S h_ab/3)"""
    s, r, k = sp.symbols("s r k", positive=True)
    h = sp.diag(-1, 1, 1, 1); S = -s*h + sp.diag(r, 0, 0, 0)
    tr = sum(h[i, i]*S[i, i] for i in range(4))
    K = -(k/2)*(S - tr*h/(4 if m("a02") else 3))
    clock, ruler = sp.simplify(K[0, 0]/h[0, 0]), sp.simplify(K[1, 1])
    part = sp.simplify((clock - ruler)/(-k*s/6))
    sig = [3*(2.99792458e8)**4/(4*math.pi*6.6743e-11*l*l) for l in ELL]
    num = [3*1000*(2.99792458e8)**2/x for x in sig]
    return sp.simplify(part + 3*r/s) == 0 and sp.simplify(K.subs(r, 0) + k*s*h/6) == sp.zeros(4), \
        f"clocks and rulers part by 3 x (stuff over push) of a step: water {num[0]:.1e}; {num[1]:.1e}"

def killing(g, X, xi):
    n = len(X)
    return sp.Matrix(n, n, lambda a, b: sp.simplify(sum(xi[c]*sp.diff(g[a, b], X[c]) + g[c, b]*sp.diff(xi[c], X[a])
                                                       + g[a, c]*sp.diff(xi[c], X[b]) for c in range(n))))
def a03():
    """SIZE in five directions: ten moves, and the change of size a motion, leave one shape; four moves come for nothing"""
    t, x, y, z, u = X = sp.symbols("t x y z u", real=True); l = sp.Symbol("l", positive=True)
    f = sp.Function("f")(u)
    eta = [-1, 1, 1, 1]
    g = sp.diag(*[f*e for e in eta], l**2)                      # the shape the ten leave (cross terms: a04)
    D = [X[0], X[1], X[2], X[3], (1 if m("a03") else -1)]        # change of size, steps u by one e-fold
    eq = killing(g, X, D)[1, 1]
    sol = sp.dsolve(eq, f).rhs
    c = [s for s in sol.free_symbols if s.name.startswith("C")][0]
    gg = g.subs(f, sol.subs(c, 1)).doit()
    even = sp.simplify(sol.subs(c, 1) - sp.exp(2*u)) == 0
    ks = []
    for mu in range(4):                                          # the four that weren't asked for
        x2 = sum(e*X[i]**2 for i, e in enumerate(eta))
        xi = [2*eta[mu]*X[mu]*X[i] - (1 if i == mu else 0)*(x2 + l**2*sp.exp(-2*u)) for i in range(4)] + [-2*eta[mu]*X[mu]]
        ks.append(killing(gg, X, xi) == sp.zeros(5))
    return even and all(ks), "one shape: lengths grow by e for each step l; 10 + 1 asked, 15 there"

def a04():
    """the turns of our sky leave no mixed term between us and a hidden way; and four directions alone can't have SIZE"""
    A = sp.symbols("A0:4")
    eta = sp.diag(-1, 1, 1, 1); rows = []
    for a, b in itertools.combinations(range(4), 2):
        L = sp.zeros(4); L[a, b] = eta[b, b]; L[b, a] = -eta[a, a]
        rows += list(L.T*sp.Matrix(A))
    none = sp.solve(rows, A, dict=True) == [{a: 0 for a in A}]
    X = sp.symbols("t x y z"); D = list(X)
    k4 = killing(eta, X, D)                                      # = 2 eta: a change of size isn't a motion of four
    return none and (k4 == sp.zeros(4) if m("a04") else k4 == 2*eta), "in four directions alone it is no motion: 2 x the measure is left over"

def a05():
    """several hidden ways: if SIZE is a motion, hidden room = a line of sizes x the rest; unlike step lengths allowed"""
    t, x, s, th, ph = X = sp.symbols("t x s th ph", real=True)
    N = 2 + sp.cos(th); A1, A2 = sp.sin(th)/3, sp.Rational(1, 5)*sp.cos(th)
    W2 = sp.exp(2*s)*(1 + sp.sin(th)**2/4)
    if m("a05"): N = N + s/7
    g = sp.zeros(5)
    g[0, 0], g[1, 1] = -W2, W2
    w = [0, 0, 1, A1, A2]
    for i in range(5):
        for j in range(5): g[i, j] += N**2*w[i]*w[j]
    g[3, 3] += 1 + sp.cos(th)**2/9; g[4, 4] += sp.Rational(1, 4)
    D = [-t, -x, 1, 0, 0]
    return killing(g, X, D) == sp.zeros(5), "an uneven, leaning example with three hidden ways keeps SIZE; ln(size) is a mark along it"

def a06():
    """its paths never close, and its room has no end: SIZE whole and a gravity that reaches far shut each other out"""
    k = Fr(3, 2) if not m("a06") else Fr(1)
    size = [k**n for n in range(8)]
    never = all(size[n] != size[0] for n in range(1, 8))
    u = sp.Symbol("u"); S = sp.Symbol("S", positive=True)
    grows = sp.integrate(sp.exp(2*u), (u, 0, S))
    inward = 2*sp.integrate(sp.exp(-2*u), (u, 0, sp.oo))         # both sides of a plane, in l
    return never and sp.limit(grows, S, sp.oo) == sp.oo and inward == 1, "outward without end; inward from a plane, both sides: room = l"

# ------------------------------------------------------------------------------------------- 2. the twenty-six
def depth(v, p, l):
    """how many bends below our plane a thing of this weight has its size: ln(length / l); length = l_P / weight"""
    return math.log(LP/(v if p == 1 else v**0.5)/l)
def a07():
    """fourteen carry one unit of size, dark energy two, eleven none"""
    c = {p: sum(1 for r in T26 if r[3] == p) for p in (0, 1, 2)}
    lam = [r for r in T26 if r[1] == "dark energy"][0][2]
    rho = (lam/(8*math.pi))**0.25                                # its density's fourth root, in Planck weights
    mev = rho*1.220890e28*1e3
    e = math.log(1/[r for r in T26 if r[1] == "e"][0][2])
    hv = math.log(1/2.017e-17); vd = math.log(2.017e-17/rho)
    ok = c == {0: 11, 1: 14, 2: 1} and len(T26) == 26 and abs(mev - 2.24) < 0.01 and abs(e - (51.5 if not m("a07") else 50)) < 0.05
    return ok, f"14 + 1 + 11; electron {e:.2f}; Planck to Higgs {hv:.1f}, Higgs to dark energy {vd:.1f} (x l)"

def a08():
    """places on our axis: it starts at our plane, at size l; what weighs more than hbar/(l c) has none"""
    rho = (2.845e-122/(8*math.pi))**0.25
    out = []
    for l in ELL:
        on = [r[1] for r in T26 if r[3] == 1 and depth(r[2], 1, l) > 0]
        out.append((on, math.log(LP/rho/l), HBARC/l, depth(2.845e-122/3, 2, l)))
    a, b = out
    want_a = ["nu1", "nu2", "nu3"]; want_b = ["nu1", "nu2"] if not m("a08") else ["nu1", "nu2", "nu3"]
    return a[0] == want_a and b[0] == want_b, \
        f"lighter than {a[2]:.0f} eV: {a[0]}; than {b[2]:.4f} eV: {b[0]}; dark energy {a[1]:.1f}, {b[1]:.1f} l in; our sky's edge {a[3]:.0f}, {b[3]:.0f}"

def a09():
    """26 = 24 that know no size + 2 that do: the Higgs's value and dark energy, each beside the Planck length"""
    lam = 0.5*(1.025/2.017)**2
    yt = math.sqrt(2)*1.414/2.017
    pure = 3 + 8 + 12 + 1
    f2 = 4 - (4 if not m("a09") else 5)                          # power of a change of size left in light's own law, sqrt(g) g g F F
    return pure == 24 and pure + 2 == 26 and f2 == 0 and abs(lam - 0.129) < 0.002 and abs(yt - 0.991) < 0.002, \
        f"13 weights are the Higgs's value times a plain number (Higgs {lam:.3f}, top {yt:.3f}); light's law has power 0 in four directions"

def a10():
    """a place at pace x on gravity's one wave, same kit: 14 of the 26 times x, twelve times 1; l_P x, reach 1/x^2"""
    x = sp.Symbol("x", positive=True)
    G = x**2; lP = sp.sqrt(G); mPl = 1/lP; lam = 1/x**2           # by the place's own clocks and rulers (1047, N3)
    weight = 1/mPl; dark = sp.simplify(lam*lP**2)
    reach = 1/G
    if m("a10"): dark = lam
    half = float(weight.subs(x, sp.sqrt(sp.Rational(1, 2))))
    return weight == x and dark == 1 and sp.simplify(reach*lP**2) == 1 and abs(half - .7071) < 1e-4, \
        "weights x, dark energy's number 1, couplings and angles 1; reach x (Planck length)^2 stays; at half our gravity 0.707"

# ------------------------------------------------------------------------------------------- the identity of an even axis
def rho(x):                                                      # strength of loose waves of weight x/l on our plane, per d x
    return 2/(math.pi**2*x*(special.j1(x)**2 + special.y1(x)**2))
def extra(r):
    """extra pull (potential) between still bodies r apart, r in l: (4/3) sum of strength x e^(-m r)"""
    f = lambda w: rho(w/r)*math.exp(-w)/r
    return 4/3*(integrate.quad(f, 1e-9, 1, limit=200)[0] + integrate.quad(f, 1, 40, limit=200)[0])
def a11():
    """far 2 l2/3r2, near 4 l/3 pi r; (far number) / (near number)^2 = 3 pi^2/8 whatever l is"""
    far = extra(300.)*300**2; near = extra(1e-3)*1e-3
    want = 3*math.pi**2/8 if not m("a11") else 3.0
    exact = sp.Rational(2, 3)/(sp.Rational(4, 3)/sp.pi)**2
    return abs(far - 2/3) < 2e-3 and abs(near*3*math.pi/4 - 1) < 1e-2 and sp.simplify(exact - 3*sp.pi**2/8) == 0 and abs(float(exact) - want) < 1e-9, \
        f"far {far:.4f}, near {near:.4f}, 3 pi^2/8 = {want:.4f}"

def farnear(k1, k2, d):
    """a way in with bend k1 up to d, then k2: (far number)/(near number)^2, by matched waves, 40 digits"""
    mp.mp.dps = 50
    R = (1 - mp.e**(-2*k1*d))/(2*k1) + mp.e**(-2*k1*d)/(2*k2)     # room of one side
    Wd = mp.e**(-k1*d)
    def G(p):
        z2 = 1/(k2*Wd)
        h, F = z2**2*mp.besselk(2, p*z2), -p*z2**2*mp.besselk(1, p*z2)/(k2**3*z2**3)
        z1 = 1/(k1*Wd)
        M = mp.matrix([[z1**2*mp.besselk(2, p*z1), z1**2*mp.besseli(2, p*z1)],
                       [-p*z1**2*mp.besselk(1, p*z1)/(k1*z1)**3, p*z1**2*mp.besseli(1, p*z1)/(k1*z1)**3]])
        a, b = mp.lu_solve(M, mp.matrix([h, F]))
        z0 = 1/k1
        h0 = z0**2*(a*mp.besselk(2, p*z0) + b*mp.besseli(2, p*z0))
        F0 = p*z0**2*(-a*mp.besselk(1, p*z0) + b*mp.besseli(1, p*z0))
        return -h0/F0
    p1, p2 = mp.mpf("1e-9"), mp.mpf("1e-10")
    g = lambda p: G(p) - 1/(R*p*p)
    c = (g(p2) - g(p1))/mp.log(p1/p2)
    return float(3*mp.pi**2/16*c/R), float(c), float(R)
def a12():
    """the same number for uneven ways in: less where the bend steepens inward, more where it eases (stuff below nought)"""
    e = farnear(mp.mpf(1), mp.mpf(1), mp.mpf("0.5"))[0]
    up = farnear(mp.mpf(1), mp.mpf(2), mp.mpf("0.34657359"))[0]   # slope doubled where gravity is half ours
    dn = farnear(mp.mpf(1), mp.mpf("0.5"), mp.mpf("0.34657359"))[0]
    box = 0.0                                                     # a closed flat way: dies as e^(-r), no far number
    ok = abs(e - 3.7011) < 1e-3 and up < e < dn and box < up
    if m("a12"): ok = ok and up > 3.7
    return ok, f"even {e:.3f}; steeper inward {up:.3f}; easing inward {dn:.3f}; closed flat way 0"

def a13():
    """half the distance: the extra pull of an even axis grows at least 2 and at most 4 times; a closed way's by more"""
    rs = [10**q for q in np.linspace(-2.5, 2.0, 24)]
    ra = [extra(r/2)/extra(r) for r in rs]
    xs = np.logspace(-4, 3, 4000)
    up = np.array([rho(x) for x in xs]); ov = up/xs
    mono = bool(np.all(np.diff(up) > -1e-12) and np.all(np.diff(ov) < 1e-12))
    N = 1.0; boxe = lambda r: 4/3*(1/math.tanh(math.pi*r/N) - 1)
    b = boxe(0.5)/boxe(1.0)
    return mono and min(ra) > 2 and max(ra) < (4 if not m("a13") else 3) and b > 4, \
        f"{min(ra):.3f} to {max(ra):.3f}; closed way at one room's distance {b:.1f} times"

def a14():
    """what shows the axis: the whole curve from one number; the push by its own sum and by the pull's slope"""
    def push(r):
        f = lambda w: rho(w/r)*(1 + w)*math.exp(-w)/r
        return 4/3*(integrate.quad(f, 1e-9, 1, limit=200)[0] + integrate.quad(f, 1, 45, limit=200)[0])
    dr = 1e-4; rs = (0.1, 0.5, 1, 2, 5)
    slope = {r: extra(r) - (extra(r*(1 + dr)) - extra(r*(1 - dr)))/(2*dr) for r in rs}
    force = {r: push(r) for r in rs}
    if m("a14"): force[1] *= 1.01
    at = {u: push(u/10.607) for u in (52, 25, 10, 5)}
    ok = all(abs(force[r]/slope[r] - 1) < 1e-4 for r in rs)
    return ok, "push beside Newton's at r/l " + ", ".join(f"{r}: {1 + force[r]:.3f}" for r in rs) + \
        "; l = 10.607 um, push at " + ", ".join(f"{u} um +{at[u]*100:.1f}%" for u in at)

def a15():
    """light feels 3/4 of what bodies feel of every loose wave, one wide way, any bend: no number free"""
    body0, light0 = Fr(1, 2), Fr(1, 2) + Fr(1, 2)                 # weightless wave: T - T/2; time part, time + length part
    third = Fr(1, 3) if not m("a15") else Fr(1, 2)
    bodym, lightm = 1 - third, (1 - third) + third
    return bodym/body0 == Fr(4, 3) and lightm/light0 == 1, "bodies 4/3, light 1"

def a16():
    """dark energy's number and gravity's loose waves: in a sky that grows evenly they start at weight^2 : Lambda = 3 : 4"""
    z, H = sp.symbols("z H", positive=True)
    W = H/sp.sinh(H*z); psi = W**sp.Rational(3, 2)
    V = sp.simplify(sp.diff(psi, z, 2)/psi)
    floor = sp.limit(V, z, sp.oo)
    ratio = sp.simplify(floor/(3*H**2))                           # Lambda = 3 H^2
    ev = math.sqrt(0.75*2.845e-122)*1.220890e28
    return ratio == (sp.Rational(3, 4) if not m("a16") else 1), f"{floor}, ratio {ratio}; {ev:.1e} eV"

# ------------------------------------------------------------------------------------------- 3. the algebra
ETA6 = np.diag([-1, 1, 1, 1, 1, -1])
def L(a, b):
    M = np.zeros((6, 6), int); M[a, b] = ETA6[b, b]; M[b, a] = -ETA6[a, a]; return M
def com(a, b): return a@b - b@a
P = [L(i, 4) + L(i, 5) for i in range(4)]; K = [L(i, 4) - L(i, 5) for i in range(4)]
Mv = {(a, b): L(a, b) for a, b in itertools.combinations(range(4), 2)}; D = L(4, 5)
def rank(ms): return int(np.linalg.matrix_rank(np.array([x.ravel() for x in ms], float)))
def close(ms):
    ms = list(ms)
    while True:
        r = rank(ms); new = list(ms)
        for a, b in itertools.combinations(ms, 2):
            c = com(a, b)
            if c.any() and rank(new + [c]) > rank(new): new.append(c)
        ms = new
        if rank(ms) == r: return r, ms
def a17():
    """the brackets: a step in sorts the fifteen by +1 (4 steps along), 0 (6 turns, itself), -1 (4)"""
    sg = 1 if (com(D, P[0]) == P[0]).all() else -1
    DD = sg*D
    ok = all((com(DD, p) == p).all() for p in P) and all((com(DD, k) == -k).all() for k in K)
    ok &= all((com(DD, x) == 0).all() for x in Mv.values())
    ok &= all((com(a, b) == 0).all() for a in P for b in P) and all((com(a, b) == 0).all() for a in K for b in K)
    for i in range(4):
        for j in range(4):
            c = com(K[i], P[j])
            base = [D] if i == j else [Mv[tuple(sorted((i, j)))]]
            ok &= rank(base + [c]) == 1 and c.any()
    all15 = P + K + list(Mv.values()) + [D]
    n = sum(1 for _ in itertools.combinations(all15, 2))
    return ok and rank(all15) == 15 and close(all15)[0] == 15 and n == (105 if not m("a17") else 104), "4 + 7 + 4; 105 brackets, closed"

def a18():
    """with our ten, any mix of the five that touch in/out makes the step in by itself; so held gravity keeps none"""
    rng = np.random.default_rng(1078); ten = P + list(Mv.values()); got = []
    for t in range(12):
        c = rng.integers(-3, 4, 5)
        if t < 5: c = np.eye(5, dtype=int)[t]
        if not c.any(): c[0] = 1
        if m("a18") and t == 3: c = np.zeros(5, int)
        X = c[0]*D + sum(c[i + 1]*K[i] for i in range(4))
        r, ms = close(ten + [X] if X.any() else ten)
        got.append(rank(ms + [D]) == r)
    sizes = (close(ten)[0], close(ten + [D])[0], close(ten + [K[0]])[0])
    return all(got) and sizes == (10, 11, 15), f"ten; with the step eleven; with one of the other four fifteen: {sizes}"

def a19():
    """among the 36 moves of an even, empty eight: 15 touch our four and in/out alone, 18 join them to the three others,
    3 turn those; a plane that holds gravity leaves ten, and at most six more (1069, E01)"""
    idx = list(itertools.combinations(range(9), 2))               # nine marks: six for ours with in/out, three others
    a = sum(1 for i, j in idx if j < 6); b = sum(1 for i, j in idx if i < 6 <= j); c = sum(1 for i, j in idx if i >= 6)
    return (len(idx), a, b, c) == (36, 15, 18, 3 if not m("a19") else 4), f"36 = {a} + {b} + {c}"

def a20():
    """a step takes a wave of weight w to one of weight e^s w; the one wave that it keeps (but for a factor) has none"""
    z, w, s = sp.symbols("z w s", positive=True); n = sp.Symbol("n")
    f = z**n
    deg = sp.solve(sp.simplify((-sp.diff(f, z, 2) + sp.Rational(15, 4)/z**2*f)/f*z**2), n)
    g = sp.sqrt(z)*sp.besselj(2, w*z)
    op = lambda h, W: sp.diff(h, z, 2) - sp.Rational(15, 4)/z**2*h + W**2*h
    moved = g.subs(z, s*z)
    test = [abs(complex(op(moved, s*w).subs({z: 1.3, w: 0.7, s: 1.9}).evalf())) < 1e-9]
    if m("a20"): test = [abs(complex(op(moved, w).subs({z: 1.3, w: 0.7, s: 1.9}).evalf())) < 1e-9]
    norm = sp.integrate(z**(2*min(deg)), (z, 1, sp.oo))
    return sorted(deg) == [-sp.Rational(3, 2), sp.Rational(5, 2)] and all(test) and norm == sp.Rational(1, 2), \
        f"powers of the kept wave {sorted(deg)}; its whole from our plane in: {norm} l a side"

# ------------------------------------------------------------------------------------------- 4. running
def a21():
    """a light that ran along the axis would have 1/strength a straight line in depth; ours runs by our plane's charges"""
    mp.mp.dps = 30
    inv = lambda p: p*mp.besselk(0, p)/mp.besselk(1, p)/p**2       # 1/g^2 at push p, in l/g5^2
    sl = [float((inv(mp.mpf(10)**-(q + 1)) - inv(mp.mpf(10)**-q))/mp.log(10)) for q in (4, 8, 12)]
    b = [Fr(41, 10), Fr(-19, 6), Fr(-7)]
    paper = [float(x)/(2*math.pi) for x in b]
    return all(abs(x - (1 if not m("a21") else 2)) < 1e-4 for x in sl), \
        f"slope {sl[0]:.5f} per step l (bulk light); the paper's three on our plane {', '.join(f'{x:+.2f}' for x in paper)} per e-fold"

# ------------------------------------------------------------------------------------------- 5. does the order force a line
def a22():
    """the index: its closure always has a height (t + j), but many share one; and its order knows no value"""
    n = (4, 10, 6, 6); X = [(t, j) for t in range(1, 5) for j in range(1, n[t-1] + 1)]
    le = lambda a, b: a[0] <= b[0] and a[1] <= b[1]
    C = set(X)
    while True:
        new = {(max(a[0], b[0]), max(a[1], b[1])) for a in C for b in C} | {(min(a[0], b[0]), min(a[1], b[1])) for a in C for b in C}
        if new <= C: break
        C |= new
    cov = [(a, b) for a in C for b in C if a != b and le(a, b) and not any(c not in (a, b) and le(a, c) and le(c, b) for c in C)]
    graded = all(sum(b) - sum(a) == 1 for a, b in cov)
    lev = {}
    for a in X: lev.setdefault(sum(a), []).append(a)
    most = max(len(v) for v in lev.values())
    unc = sum(1 for a, b in itertools.combinations(X, 2) if not le(a, b) and not le(b, a))
    wt = {(int(s.split(".")[0]), int(s.split(".")[1])): v for s, _, v, p in T26 if p == 1}
    pr = [(a, b) for a in wt for b in wt if a != b and le(a, b)]
    agree = sum(1 for a, b in pr if wt[b] > wt[a])
    return len(C) == 34 and graded and most == (4 if not m("a22") else 1) and unc > 0, \
        f"{len(C)} cells, every way up alike long, {len(lev)} heights for 26, up to {most} at one; {unc} of 325 couples unordered; " \
        f"up in the index is heavier in {agree} of {len(pr)} ordered couples of weights"

def a23():
    """ratios: 'round every loop the product is 1' (the paper's Theorem 1) holds just if they are steps between heights"""
    rng = np.random.default_rng(26); n = 7
    h = rng.integers(-9, 10, n); r = h[None, :] - h[:, None]
    loops = lambda r: all(r[i, j] + r[j, k] + r[k, i] == 0 for i, j, k in itertools.permutations(range(n), 3))
    back = r[0, :] - r[0, 0]
    ok = loops(r) and (back[None, :] - back[:, None] == r).all()
    bad = r.copy(); bad[1, 2] += 1; bad[2, 1] -= 1
    if m("a23"): bad = r
    return ok and not loops(bad), "a table of ratios with every loop 1 comes from one line of heights, and only such a table"

def a24():
    """SIZE and WORLD: neither holds the other.  Bare even bulk: SIZE, no far-reaching gravity.  Pace 1/(1+y^2): a wide
    way, gravity held, no SIZE.  Even inward from our plane: both"""
    y = sp.Symbol("y", real=True); s = sp.Symbol("s", real=True)
    W = 1/(1 + y**2)
    room = sp.integrate(W**2, (y, -sp.oo, sp.oo))
    q = sp.simplify(W.subs(y, y + 1)/W)
    nosize = sp.simplify(sp.diff(q, y)) != 0
    e = sp.exp(-s); size = sp.simplify(sp.diff(e.subs(s, s + 1)/e, s)) == 0
    bare = sp.integrate(sp.exp(-2*s), (s, -sp.oo, sp.oo)) == sp.oo
    if m("a24"): nosize = not nosize
    return room == sp.pi/2 and nosize and size and bare, "three worlds tried"

def a25():
    """our two sides unlike, each even (bends 1 and k): the number is 3 pi^2/8 x (balance/room)^2, over 3.70; halving the
    distance still never lifts the extra pull more than four times, and may lift it a little less than twice"""
    def side(w, k):
        x = w/k; return -w*special.hankel1(1, x)/special.hankel1(2, x)
    out = []
    for k in (1, 2, 5, 30):
        R = 0.5 + 0.5/k
        dens = lambda w: abs((1/(side(w, 1) + side(w, k))).imag)/math.pi
        f = lambda w, r: 2*(w/r)*dens(w/r)*math.exp(-w)/r*R*4/3
        e = lambda r: integrate.quad(f, 1e-9, 1, args=(r,), limit=300)[0] + integrate.quad(f, 1, 45, args=(r,), limit=300)[0]
        q = e(3000.)*9e6/(e(1e-4)*1e-4)**2
        law = 3*math.pi**2/8*(1 - 1/k + 1/k**2)/R**2
        if m("a25"): law = 3*math.pi**2/8
        ra = [e(r/2)/e(r) for r in 10**np.linspace(-3, 2, 14)]
        out.append((k, q, law, min(ra), max(ra)))
    ok = all(abs(q/law - 1) < 8e-3 and hi < 4 for _, q, law, lo, hi in out)
    return ok, "; ".join(f"1:{k} {q:.2f}, halves {lo:.2f} to {hi:.2f}" for k, q, _, lo, hi in out)

def slope_extra(R):
    """extra pull at a place deep below the top, times x^2; R = own distance over l; even and odd waves, each J2^2"""
    f = lambda w: w*special.jv(2, w)**2*math.exp(-w*R)
    top = min(60/R, 4000.)
    pts = np.linspace(0, top, 60)
    return 4/3*sum(integrate.quad(f, a, b, limit=200)[0] for a, b in zip(pts[:-1], pts[1:]))
def a26():
    """could the Higgs's smallness be our own depth, 38.4 steps below a top?  then l has to be under 0.1 nm for the balance
    and over 1.5 mm for a way ten times wider than a body's hole"""
    far, near = slope_extra(60.)*60**6, slope_extra(0.05)*0.05
    # the same with the top in place, x = 0.02: even waves (top bends them) and odd ones (nought at the top)
    x0 = 0.02
    def both(w):
        a = w*x0
        ev = (special.jv(2, w)*special.y1(a) - special.yn(2, w)*special.j1(a))**2/(special.j1(a)**2 + special.y1(a)**2)
        od = (special.jv(2, w)*special.yn(2, a) - special.yn(2, w)*special.jv(2, a))**2/(special.jv(2, a)**2 + special.yn(2, a)**2)
        return w*(ev + od)/2
    chk = 4/3*integrate.quad(lambda w: both(w)*math.exp(-3*w), 1e-6, 20, limit=300)[0]/slope_extra(3.)
    x = 2.017e-17; N = 2.5e28; gap, allow = 52e-6, 0.4
    roof = gap*(allow*x*x/2.5)**(1/6)
    floor1 = LP*math.sqrt(1000*4*N*math.log(2)/(2*math.pi**2))     # at the top: r = l/10 for a body's README
    floor = floor1/x
    if m("a26"): floor = floor1
    d_bal = 0.75*math.log(gap*(allow/2.5)**(1/6)/floor1)
    d_star = math.log(2e17*7e-15*3*math.pi/4/floor1)/3
    ok = abs(far/2.5 - 1) < 1e-2 and abs(near*3*math.pi/4 - 1) < 2e-2 and abs(chk - 1) < 1e-2 and abs(floor1/3.0e-20 - 1) < 0.02
    return ok and floor > 1e6*roof, f"far {far:.3f}, near {near:.4f}, with the top {chk:.4f}; l under {roof:.1e} m, over {floor:.1e} m; " \
        f"a body's README leaves {d_bal:.0f} steps by the balance, {d_star:.0f} by the star of 1987"

def a27():
    """four crossing sheets, pace 1/(1 + y/l + sum z/a): size is a motion along each way in, the other three sheets kept"""
    y, l, a, k = sp.symbols("y l a k", positive=True); z = sp.symbols("z1:4", positive=True)
    W = lambda y, z: 1/(1 + y/l + sum(z)/a)
    one = sp.simplify(k*W(k*(y + l) - l, [(1 if m("a27") else k)*q for q in z]) - W(y, z)) == 0
    two = sp.simplify(k*W(k*y, [k*(z[0] + a) - a, k*z[1], k*z[2]]) - W(y, z)) == 0
    return one and two, "along in/out, and along any other of the four by itself"

def push(r):
    f = lambda w: rho(w/r)*(1 + w)*math.exp(-w)/r
    return 4/3*(integrate.quad(f, 1e-9, 1, limit=200)[0] + integrate.quad(f, 1, 45, limit=200)[0])
def a28():
    """a balance weighs the push: there the even way's number is 9 pi^2/32, three quarters of 3 pi^2/8"""
    q = push(3000.)*9e6/(push(1e-4)*1e-4)**2; want = 3*math.pi**2/(8 if m("a28") else 32/3)
    h = [push(x/2)/push(x) for x in np.logspace(-2.5, 2, 12)]
    return abs(q - want) < .02 and min(h) > 2 and max(h) < 4, f"{q:.3f}; 9 pi^2/32 = {9*math.pi**2/32:.3f}; halves {min(h):.2f} to {max(h):.2f}"

def a29():
    """Theorem 1 backwards round the loops of M's S alone: seven loops, seven free factors; weights in four of them"""
    def S(x):
        t, j = x
        if t == 1: return (1, j % 4 + 1)
        if t == 2: return (2, j) if j < 3 else (2, 3 + (j - 2) % 4) if j < 7 else (2, 7 + (j - 6) % 4)
        return (7 - t, (j + 1) % 6 + 1)
    wt = {tuple(map(int, r[0].split("."))): r[3] for r in T26}; left = set(wt); loops = []
    while left:
        x = min(left); c = []
        while x in left: left.remove(x); c.append(x); x = S(x)
        loops.append(c)
    held = sum(any(wt[x] == 1 for x in c) for c in loops)
    return sorted(map(len, loops)) == [1, 1, 4, 4, 4, 6, 6] and (len(loops), held) == ((1, 1) if m("a29") else (7, 4)), f"{len(loops)} loops, {held} with weights"

def a30():
    """less than SIZE: one change of size (by e) is a step.  Pace e^-(s + 0.1 sin 2 pi s): a further way, endless, uneven"""
    A = lambda s: s + .1*math.sin(2*math.pi*s)
    xs = np.linspace(-3, 3, 41)
    one = max(abs(A(s + 1) - A(s) - 1) for s in xs); half = max(abs(A(s + .5) - A(s) - .5) for s in xs)
    room = integrate.quad(lambda s: math.exp(-2*A(s)), 0, 30, limit=300)[0]
    return one < 1e-12 and (half < .1 if m("a30") else half > .1) and room < 1, f"one e a motion, others off by {half:.2f}; room a side {room:.3f}, so gravity is held"

CH = [globals()[f"a{i:02d}"] for i in range(1, 31)]
def run(quiet=False):
    bad = []
    for f in CH:
        try: ok, txt = f()
        except Exception as e: ok, txt = False, f"{type(e).__name__}: {e}"
        if not ok: bad.append(f.__name__)
        if not quiet: print(f"{f.__name__} {'ok ' if ok else 'BAD'} {txt}")
    return bad
def table():
    """the 26 one by one: slot, name, units of size, steps from the Planck weight, steps in from our plane at both l"""
    for sl, n, v, p in T26:
        kind = {0: "angle" if sl in ("2.3","2.4","2.5","2.6","2.7","2.8","2.9","2.10") else "strength", 1: "weight", 2: "dark energy"}[p]
        if p == 0: print(sl, n, kind, v, 0, "-", "-", "-", "1", sep="\t"); continue
        q = v if p == 1 else (v/(8*math.pi))**0.25
        d = [math.log(LP/q/l) for l in ELL]
        print(sl, n, kind, v, p, f"{-math.log(q):.1f}", *[f"{x:.1f}" + ("" if x > 0 else " (none: on the cut side)") for x in d],
              "x" if p == 1 else "1", sep="\t")
if __name__ == "__main__":
    if "--table" in sys.argv: table(); sys.exit()
    if "--mutants" in sys.argv:
        miss = []
        for f in CH:
            MUT = f.__name__
            try: ok = f()[0]
            except Exception: ok = False
            if ok: miss.append(MUT)
        print(f"{len(CH) - len(miss)} of {len(CH)} broken copies caught; missed {miss}"); sys.exit(bool(miss))
    b = run(); print(f"{len(CH) - len(b)} of {len(CH)} ok; bad: {b}"); sys.exit(bool(b))
