#!/usr/bin/env python3
"""readings_1047.py: one and the same thing read in two universes of one bulk (item 1047, R3).
Own code. Signs: metric (-,+,+,+,+); ds^2 = a(z)^2 (-dt^2 + dx^2 + dz^2), c = 1, our plane at z = L, a = L/z (one example
of a bulk with one light cone; for the sum only). Pace at a place P: alpha(P) = a(P)/a(our far sky).
  --selftest   every check (r01 to r20)        --mutants   broken copies, each has to be caught
  --units      amounts with a unit in the rows   --write F   the dictionary as .tsv   --lean   the Lean file and its false copies
"""
import sys, math, csv, os, re, glob, random, itertools
D68 = os.environ.get("D68") or (glob.glob("/home/user/*/research/warp-drive/docket68") + ["."])[0]
HC = 1.054571817e-34 * 299792458.0; C = 299792458.0; LP = 1.616255e-35; LN2 = math.log(2)
ELL = (0.667e-9, 10.607e-6); N0 = 2.5e28
M = None                       # the broken copy in hand
def mut(k): return M == k
def near(a, b, t=1e-9): return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
def boost(e): c, s = math.cosh(e), math.sinh(e); return [[c, s], [s, c]]
def read(f): return open(os.path.join(D68, f), encoding="utf-8").read()
def tab(f): return list(csv.reader(open(os.path.join(D68, f), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))

# ------------------------------------------------------------------ rules
# exponent d of a reading: amount by the spot = (pace at the spot)^(-d) times what we read through the marks
DIM = {"energy": 1, "weight": 1, "heat": 1, "length": -1, "time": -1, "push (marks)": 2, "power": 2, "pressure": 4,
       "pull": 1, "gravity G": -2, "speed": 0, "charge": 0, "bits": 0, "spin": 0, "shape": 0, "width x weight": 0}
def to_us(d, a_spot): return a_spot ** d if not mut("m01") else a_spot ** d + 0.01
def rule(d, ai, aj): return (ai / aj) ** d                     # what i reads, told by j
def passes(f, pts, tol=1e-9):
    """going i -> j -> k is going i -> k, and i -> i is 1"""
    return all(near(f(i, j) * f(j, k), f(i, k), tol) for i in pts for j in pts for k in pts) and all(near(f(i, i), 1) for i in pts)

def r01():
    "known exact solution in: a = L/z obeys R_ab = -(4/L^2) g_ab in five directions (own Ricci, sympy); a copy with a = (L/z)^p, p not 1, doesn't"
    import sympy as sp
    t, x, y, w, z, L = sp.symbols("t x y w z L", positive=True); X = [t, x, y, w, z]
    p = 1 if not mut("m02") else 2
    a = (L / z) ** p; g = sp.diag(-a**2, a**2, a**2, a**2, a**2); gi = g.inv(); n = 5
    G = [[[sum(gi[i, l] * (sp.diff(g[l, j], X[k]) + sp.diff(g[l, k], X[j]) - sp.diff(g[j, k], X[l])) for l in range(n)) / 2
           for k in range(n)] for j in range(n)] for i in range(n)]
    def ric(j, k): return sp.simplify(sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(G[i][i][l] * G[l][j][k]
                          - G[i][k][l] * G[l][j][i] for l in range(n)) for i in range(n)))
    return all(sp.simplify(ric(j, k) + 4 * g[j, k] / L**2) == 0 for j in range(n) for k in range(j, n))

def fall(z0, t1, steps=4000):
    "free fall down the depth from rest at z0: geodesic by Runge-Kutta in own time; returns t, z, dt, dz by own time"
    def f(s):
        t, z, u, v = s; k = 1 / z                       # a'/a = -1/z
        return [u, v, 2 * k * u * v, k * (u * u + v * v)]  # t'' = -2(a'/a)t'z', z'' = -(a'/a)(t'^2+z'^2)
    s = [0.0, z0, z0, 0.0]; h = 1e-3 / (steps / 4000)
    while s[0] < t1:
        k1 = f(s); k2 = f([a + h/2*b for a, b in zip(s, k1)]); k3 = f([a + h/2*b for a, b in zip(s, k2)]); k4 = f([a + h*b for a, b in zip(s, k3)])
        s = [a + h/6*(p + 2*q + 2*r + w) for a, p, q, r, w in zip(s, k1, k2, k3, k4)]
    return s
def r02():
    "falling freely from rest on our plane: z^2 = z0^2 + t^2, energy by the shared clock kept, and who stands there reads E/alpha, moving at sqrt(1-alpha^2)"
    t, z, u, v = fall(1.0, 1.0)
    al = 1 / z; kept = u * al**2; gam = u * al; sp = v / u
    want = math.sqrt(1 - al**2) if not mut("m03") else 1 - al
    return near(z*z, 1 + t*t, 1e-8) and near(kept, 1, 1e-8) and near(gam, 1/al, 1e-8) and near(sp, want, 1e-7)

def r03():
    "every rule of the dictionary goes on to a third and comes back: 16 quantities, 8 places each, paces from 1e-20 to 1e15"
    rnd = random.Random(3); pts = [10 ** rnd.uniform(-20, 15) for _ in range(8)]
    f = (lambda d: (lambda i, j: rule(d, i, j))) if not mut("m04") else (lambda d: (lambda i, j: rule(d, max(i, j), min(i, j))))
    return all(passes(f(d), pts, 1e-6) for d in DIM.values())

def r04():
    "one thing, three sorts of own: E by the spot, by n's far sky, by own atoms; each road to our reading gives one number"
    rnd = random.Random(4)
    for _ in range(200):
        aspot, afar, g = [10 ** rnd.uniform(-9, 3) for _ in range(3)]
        for d in DIM.values():
            us = 7.0; spot = us / to_us(d, aspot); far = us / to_us(d, afar if not mut("m05") else aspot); atoms = spot / g ** d
            if not (near(spot * (aspot / afar) ** d, far, 1e-6) and near(atoms * (g * aspot) ** d, us, 1e-6)): return False
    return True

def r05():
    "the two x's: both are one pace at two places. Chaining 'as heavy there as here' (spot) with 'w/x' (far sky) gives x there and back, not 1"
    x = math.sqrt(0.5); spot_n = 1.0                         # the README's own hole lies on both planes: pace 1 at the spot
    E = 1.0; by_spot = E / spot_n; by_sky = E / x
    mixed = by_spot * x; clean = by_sky * x
    if mut("m06"): mixed = clean
    near_hole = [math.exp(-r_h(N0, l) / l) for l in ELL]     # pace of a plane one hole radius off
    return near(clean, 1) and near(mixed, 0.70710678, 1e-6) and 1 - near_hole[0] < 2.5e-8 and 1 - near_hole[1] < 4e-11

def r_h(N, ell): return (4 * N * LN2 * LP**2 * ell / (2 * math.pi**2)) ** (1/3)
def r06():
    "width x weight of a hole is a count times hbar c: small 3 N ln2/4pi, wide N ln2/2pi; same by the spot, by the far sky, for any pace"
    ok = True
    for l in ELL:
        r = r_h(N0, l); w = 3 * N0 * LN2 * HC / (4 * math.pi) / r
        for x in (1, 0.7071, 2.3e-6, 3.2e7): ok &= near((r * x) * (w / (x if not mut("m07") else x * x)) / HC, 3 * N0 * LN2 / (4 * math.pi))
    return ok and near(r_h(N0, ELL[0]), 8.5e-18, 0.01) and near(r_h(N0, ELL[1]), 2.13e-16, 0.01)

def echo(v, z=1.7):
    "numbers only: our plane stays at z = 1, n's moves; two flashes down, two back; stretch of the time between them"
    h = 1e-6
    def arrive(t):                                         # z_n(s) = z + v (s - 0.7): on the ray s = t + z_n - 1
        return (t + z - 1 - 0.7 * v) / (1 - v)
    s1, s2 = arrive(0.0), arrive(h); zn = z + v * (s1 - 0.7)
    own = math.sqrt(1 - v*v) * (s2 - s1) / zn              # own time at n between the two, a = 1/z
    down = own / h; back = ((s2 + z + v*(s2-0.7) - 1) - (s1 + z + v*(s1-0.7) - 1)) / own
    return down, back, 1 / zn
def r07():
    "flash down, flash back: down = alpha e^eta, back = e^eta/alpha. The product has no pace in it, the quotient no motion"
    ok = True
    for v in (0.0, 0.1, -0.3, 0.6, 0.9):
        d, b, al = echo(v); e2 = (1 + v) / (1 - v)
        if mut("m08"): e2 = 1 / (1 - v*v)
        ok &= near(d * b, e2, 1e-5) and near(math.sqrt(d / b), al, 1e-5)
    return ok

def r08():
    "'each sees the other slow' (gamma) isn't a translation: there and back gives gamma^2; the turns themselves (boosts) go on to a third"
    g = lambda v: 1 / math.sqrt(1 - v*v)
    back = g(0.6) * g(0.6) if not mut("m09") else 1.0
    mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    A, B = boost(0.3), boost(0.9); P = mul(A, B); Q = boost(1.2)
    return near(back, 1.5625) and all(near(P[i][j], Q[i][j]) for i in (0, 1) for j in (0, 1)) and not near(A[0][0] * B[0][0], Q[0][0], 1e-3)

def r09():
    "one ray, many readers: -k.u is a quotient for any motions in all four directions of space; gamma alone isn't"
    rnd = random.Random(9); 
    def U():
        b = [rnd.uniform(-0.5, 0.5) for _ in range(4)]; g = 1 / math.sqrt(1 - sum(q*q for q in b)); return [g] + [g*q for q in b]
    def dot(a, b): return -a[0]*b[0] + sum(p*q for p, q in zip(a[1:], b[1:]))
    for _ in range(50):
        al = [10 ** rnd.uniform(-3, 3) for _ in range(3)]; u = [U() for _ in range(3)]
        n = [rnd.gauss(0, 1) for _ in range(4)]; l = math.sqrt(sum(q*q for q in n)); k = [1] + [q / l for q in n]
        E = [-dot(k, u[i]) / al[i] for i in range(3)]; f = lambda i, j: E[i] / E[j]
        if not passes(f, range(3), 1e-8): return False
        gm = lambda i, j: -dot(u[i], u[j])
        if mut("m10"): gm = f
        if passes(gm, range(3), 1e-6): return False
    return True

def r10():
    "no sum of two rules is a rule: the split 'rest E and motion E/x - E' holds as a whole only"
    x = {0: 1.0, 1: 0.7071, 2: 0.3}
    whole = lambda i, j: x[i] / x[j]; motion = lambda i, j: abs(x[i] / x[j] - 1)
    if mut("m11"): motion = whole
    return passes(whole, x) and not passes(motion, x)

def r11():
    "a second wave of gravity: each own = v_i.v_i, across = v_i.v_j; there and back is under 1, and a third place isn't met either"
    v = {0: (1.0, 0.0), 1: (0.9, 0.5), 2: (0.7, -0.6)}
    if mut("m12"): v = {k: (p[0], 0.0) for k, p in v.items()}
    d = lambda p, q: p[0]*q[0] + p[1]*q[1]; f = lambda i, j: d(v[i], v[j]) / d(v[i], v[i])
    return f(0, 1) * f(1, 0) < 1 - 1e-6 and abs(f(0, 1) * f(1, 2) - f(0, 2)) > 1e-3

def r12():
    "which products of energy, time and length are the same for everybody: with free units none; with one cone and one hbar just those with p = q + r"
    good = [(p, q, r) for p in range(-3, 4) for q in range(-3, 4) for r in range(-3, 4)
            if near(2.0 ** p * 0.5 ** q * 0.5 ** r, 1) and near(3.0 ** p * (1/3) ** q * (1/3) ** r, 1)]
    if mut("m13"): good.append((1, 0, 0))
    free = [s for s in itertools.product(range(-3, 4), repeat=3) if near(2.0**s[0] * 3.0**s[1] * 5.0**s[2], 1)]
    return all(p == q + r for p, q, r in good) and len(good) == 37 and free == [(0, 0, 0)]

def r13():
    "order: t > 0 for everybody exactly if |x| <= t; and one plane's own light can be slower than the bulk's (a bent plane: chord under arc)"
    vs = [k / 200 for k in range(-199, 200)]; ok = True
    for t, x in ((1, 0.2), (1, 0.999), (1, 1.0), (1, 1.05), (1, 3.0)):
        ok &= all(t - v * x > 0 for v in vs) == (abs(x) <= t if not mut("m14") else abs(x) <= 2 * t)
    arc, chord = math.pi * 1.0, 2.0
    return ok and chord < arc

def det(r): a, b, c = r; return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(R): return sum((-1)**j * R[0][j] * det([[r[k] for k in range(4) if k != j] for r in R[1:]]) for j in range(4))
def r14():
    "a hand, looked at from off the plane: the other way from the other side; half a turn through the fourth way makes left right; two hands stay alike or unlike"
    A = [[1, 0.2, 0.1], [0.3, 1, -0.2], [0.1, 0.4, 1]]; B = [[r[0], r[1], -r[2]] for r in A]
    side = lambda T, s: math.copysign(1, det4([[0, 0, 0, s]] + [r + [0] for r in T]))
    if mut("m15"): side = lambda T, s: math.copysign(1, det(T))
    turned = [[r[0], r[1], -r[2]] for r in A]                # half a turn in the plane of (third, fourth) way, thing at w = 0
    return side(A, 1) == -side(A, -1) and side(A, 1) * side(B, 1) == side(A, -1) * side(B, -1) == -1 and det(turned) * det(A) < 0

def tilt(v, L=1.7, tau=1.6e-12):
    "share of short-lived joins that his list has otherwise: his now runs v s/c^2 off the body's own, s along it from the middle"
    u = v * L / 2 / C**2 / tau; return 1 - (1 - math.exp(-u)) / u
def r15():
    "a body's water, joined anew each 1.6 to 3.3 ps (the record, READ there): who goes by at 30 km/s has 4 to 8 in 100 of its joins otherwise, at 370 km/s 38 to 59"
    if mut("m16"): return tilt(3e4) < 1e-6
    a, b = tilt(3e4), tilt(3e4, tau=3.3e-12); c, d = tilt(3.7e5), tilt(3.7e5, tau=3.3e-12)
    return 0.07 < a < 0.09 and 0.03 < b < 0.05 and 0.55 < c < 0.62 and 0.35 < d < 0.42 and 5e-9 < 1.7 / C < 6e-9

def r16():
    "off every plane: who hovers needs c^2/ell at every depth; lets go and is a quarter round in (pi/2) ell/c; reads of a wave from us: hovering 1/alpha, falling (1-s)/alpha^2, coming up (1+s)/alpha^2, s^2 = 1 - alpha^2"
    push = [C**2 / l for l in ELL]; t = [math.pi / 2 * l / C for l in ELL]; al = math.sqrt(0.5); s = math.sqrt(1 - al*al)
    h, f, r = 1/al, (1 - s)/al**2, (1 + s)/al**2
    if mut("m17"): f = (1 - s) / al
    tt, z, u, v = fall(1.0, 1.0); num = u - v             # a wave sent after him from our plane, energy 1 by our clock: -k.u = u - v
    al2 = 1 / z; s2 = math.sqrt(1 - al2**2); f2 = (1 - s2) / (al2**2 if not mut("m17") else al2)
    return near(f * r, h * h) and near(num, f2, 1e-7) and near(push[0], 1.35e26, 0.01) and near(push[1], 8.5e21, 0.01) and near(t[0], 3.5e-18, 0.01) and near(t[1], 5.6e-14, 0.01)

def r17():
    "a thing's shape as gravity shows it off the plane: detail of width d is down by about e^(-2 pi h/d) at height h; flat and bent bulk (own ODE check of z^2 K2)"
    from scipy.special import kv
    f = lambda z, k: z*z * kv(2, k*z)
    k, z, h = 3.0, 1.3, 1e-4; d1 = (f(z+h, k) - f(z-h, k)) / (2*h); d2 = (f(z+h, k) - 2*f(z, k) + f(z-h, k)) / h**2
    ode = d2 - 3/z*d1 - k*k*f(z, k) * (1 if not mut("m18") else 2)
    L = ELL[0]; kk = 2*math.pi/1e-10; hh = 1e-10; ratio = f(L + hh, kk) / f(L, kk)
    return abs(ode) < 1e-4 * abs(k*k*f(z, k)) and 0.5 < ratio / math.exp(-kk*hh) < 2.5

def r18():
    "hole and n's plane together: let go from us it runs by a plane at half our gravity within about 2 beats; to share 4e18 beats they may part by less than c/4e18"
    al = math.sqrt(0.5); v = math.sqrt(1 - al*al); g = 1 / al; passby = 2 / (g * v); vmax = C / 4e18
    if mut("m19"): passby *= 1e18
    beats = [r_h(N0, l) / C for l in ELL]
    return 1.9 < passby < 2.1 and near(vmax, 7.5e-11, 0.01) and near(4e18 * beats[0], 1.1e-7, 0.05) and near(4e18 * beats[1], 2.8e-6, 0.05)

# ------------------------------------------------------------------ the record's tables
def num(s):
    m = re.match(r"\s*([0-9.]+(?:e[+-]?[0-9]+)?)", s); return float(m.group(1)) if m else None
YR = 3.15576e7
def secs(s):
    v = num(s); return None if v is None else v * (1e9 * YR if "billion" in s else YR if "year" in s else 1)
def positions():
    t = tab("POSITIONS-1031.tsv"); out = {}
    for r in t[1:]:
        h = r[22].split(";"); q = {"folds": num(r[5]), "G": num(r[6]), "L": num(r[7]), "sky": secs(r[16]), "rad": num(r[17]),
             "hole_r": num(h[0]), "hole_w": num(h[1]) if h[0].endswith(" m") else num(h[2]) if len(h) > 3 else None}
        out[r[0]] = q
    return out
def r19(report=False):
    "POSITIONS-1031: pace out of gravity, Planck length, sky's e-fold, sky's width, folds: any three columns chained over any three places agree; the hole's column doesn't"
    P = positions(); us = P["1.1"]
    X = {k: {"G": math.sqrt(q["G"]), "L": q["L"], "sky": q["sky"] / us["sky"] if q["sky"] else None, "rad": q["rad"] / us["rad"] if q["rad"] else None,
             "folds": math.exp(-q["folds"]) if q["folds"] is not None else None, "hole": us["hole_w"] / q["hole_w"] if q["hole_w"] else None} for k, q in P.items()}
    if mut("m20"): X["7.1"]["sky"] *= 1.5
    cols = ["G", "L", "sky", "rad", "folds"]; bad = tot = 0; kept = [k for k in X if k != "1.1" and X[k]["sky"]]
    for i, j, k in itertools.permutations(kept, 3):
        for a, b, c in (("G", "L", "sky"), ("sky", "rad", "folds"), ("rad", "G", "L")):
            tot += 1; bad += abs(X[i][a] / X[j][a] * X[j][b] / X[k][b] / (X[i][c] / X[k][c]) - 1) > 0.16
    follow = [k for k in X if X[k]["hole"] and X[k]["folds"] and near(X[k]["hole"], X[k]["folds"], 0.06)]
    dont = [k for k in X if X[k]["hole"] and X[k]["folds"] and not near(X[k]["hole"], X[k]["folds"], 0.06)]
    prod = [(k, P[k]["hole_r"] * P[k]["hole_w"] / (N0 * LN2 * HC)) for k in P if P[k]["hole_w"] and P[k]["hole_r"]]
    if report: print("   kept places", len(kept), "chains", tot, "broken", bad); print("   hole column goes with the pace:", follow); print("   and doesn't:", dont); print("   width x weight over N ln2 hbar c, lowest, highest:", min(prod, key=lambda q: q[1]), max(prod, key=lambda q: q[1]), "(small 0.2387, wide 0.1592)")
    small = all(near(p, 3/(4*math.pi), 0.05) for k, p in prod if k != "1.2"); wide = near(dict(prod)["1.2"], 1/(2*math.pi), 0.05)
    return bad == 0 and len(kept) == 21 and {"3.1", "3.2", "4.1", "4.2", "6.2"} <= set(follow) and {"2.1", "2.3", "5.1", "5.3", "7.1", "7.3", "8.1", "8.3"} <= set(dont) and small and wide

def r21(report=False):
    "the README's hole by the clocks of n's far sky: E/x. At 50 folds 8e40 J where the spot reads 1.5e19; spread over all of n's sky some 1e10 K by its own thermometers (estimate)"
    P = positions(); out = {}
    for k in ("2.1", "5.1", "7.1", "2.3"):
        x = math.exp(-P[k]["folds"]) if not mut("m22") else math.exp(P[k]["folds"])
        E = [3 * N0 * LN2 * HC / (4 * math.pi) / r_h(N0, l) / x for l in ELL]
        T = [(e / (4/3 * math.pi * P[k]["rad"]**3) / (106.75 / 2 * 7.5657e-16)) ** 0.25 for e in E]; out[k] = (E, T)
    if report: print("   E by n's far sky, J, and as heat through all of that sky, K (0.667 nm; 10.607 um):", {k: ["%.1e" % q for q in e + t] for k, (e, t) in out.items()})
    return near(out["2.3"][0][0], 8e40, 0.05) and 5e9 < out["2.3"][1][0] < 2e10 and out["2.1"][1][0] < 1e-5

def r22(report=False):
    "THE24-1031: own time so far goes with the folds for each past, but a sheet begun with us has 1.7 times, one laid later up to 3.3 times, what a kept one has: folds give the pace only for a kept sheet"
    t = tab("THE24-1031.tsv"); q = []; tol = 0.06
    for row in t[1:]:
        f = num(row[2]); v = [secs(c) for c in row[18].split(";")]
        if f is not None and len(v) == 3 and all(v) and f > 5: q.append((row[0], v[0] / (13.8e9 * YR * math.exp(-f)), v[1] / v[0], v[2] / v[0]))
    if mut("m23"): q[0] = (q[0][0], 1.5, 1.67, 3.3)
    if report: print("   kept over ours times e^-folds:", "%.2f to %.2f" % (min(a[1] for a in q), max(a[1] for a in q)), "begun, laid over kept: %.2f to %.2f, %.2f to %.2f" % (min(a[2] for a in q), max(a[2] for a in q), min(a[3] for a in q), max(a[3] for a in q)), len(q), "places")
    return len(q) >= 12 and all(abs(a[1] - 1) < tol and 1.5 < a[2] < 1.8 and 3.1 < a[3] < 3.6 for a in q)

def r20(report=False):
    "the other pages with more than two places: SEEN-945, BEAT-814, PASS-807, ANYN-1001, the plan of 1043, each typed in from the page and tested against one pace"
    ok = True; S = read("SEEN-945.md"); B = read("BEAT-814.md"); Q = read("PASS-807.md"); A = read("ANYN-1001.md"); E = read("EXPERIMENT-1043.md")
    def has(t, s):
        nonlocal ok
        if s not in t: ok = False; print("   not in the page:", s)
    R = (0.03, 0.12, 0.5, 1, 2, 7); rd = lambda a, b, t=0.04: abs(a / b - 1) <= t
    # SEEN: E reads R^-1/2, Earth pulls g R^-1/2, age 13.8 R^1/2, growth 68 R^-1/2
    has(S, "5.8, 2.9, 1.41, 1, 0.71, 0.38 E"); has(S, "57, 28, 13.9, 9.8, 6.9, 3.7 m/s²"); has(S, "| 2.4; 394 | 4.8; 197 | 9.8; 96 | 13.8; 68 | 19.5; 48 | 36.5; 26 |")
    rows = [((5.8, 2.9, 1.41, 1, .71, .38), -0.5, 1), ((57, 28, 13.9, 9.8, 6.9, 3.7), -0.5, 9.81), ((2.4, 4.8, 9.8, 13.8, 19.5, 36.5), 0.5, 13.8), ((394, 197, 96, 68, 48, 26), -0.5, 68)]
    if mut("m21"): rows[0] = ((5.8, 2.9, 1.41, 1, .71, .71), -0.5, 1)
    ok &= all(rd(v, c * r ** p) for vs, p, c in rows for v, r in zip(vs, R))
    # BEAT: length, light, depth, E at ten places, first reading: a = e^-depth, E = 1/a; stronger reading: length g = a^2, E = 1/a^3
    has(B, "length, light 0.71; 0.35 ℓ; E 1.41"); has(B, "0.71; 0.17 ℓ; E 1.68"); has(B, "0.56; 0.45, at 0.59; 0.80 ℓ"); has(B, "½; gravity ¼; 0.35 ℓ; 2.83")
    ok &= rd(math.exp(-0.35), .71) and rd(1/.71, 1.41) and rd(math.exp(-.59), .56) and rd(math.exp(-.80), .45) and rd(math.exp(-.34), .71) and rd(.71 ** -1.5, 1.68) and rd(.5 ** -1.5, 2.83)
    # PASS: same place by own length 0.71, E 2 and not 1.41: the two pages don't go together
    has(Q, "| **own length 0.71** | 1 | **½** | **2** | 0.50 | 2 | 4 | 1 | 9.8 |"); clash = not rd(2, 1.41)
    ok &= clash and rd(2 * 0.5, 1) and rd(2 / 0.5, 4)          # within itself: E x time 1, power = E/time
    # ANYN: wide and small holes: r w = 1, r by sqrt of gravity (wide), cube root of five-way gravity (small)
    has(A, "| **bits** | 0.71; 0.79 | 1.41; 1.26 | 1 |"); ok &= rd(.71 * 1.41, 1) and rd(.79 * 1.26, 1) and rd(.5 ** (1/3), .79) and rd(.5 ** .5, .71)
    # plan of 1043: lengths 1/(light x electron), joins light^2 x electron, by the metre on the spot; through the marks a further 1/pace
    has(E, "lengths 1.54, 0.35, 0.95 of ours; strength of joins 0.42, 3.6, 0.32")
    for (al, me), L, J in (((.65, 1), 1.54, .42), ((1.25, 2.3), .35, 3.6), ((.3, 3.5), .95, .32)): ok &= rd(1 / (al * me), L) and rd(al * al * me, J)
    P = positions(); far = {k: 1 / P[k]["L"] for k in ("2.1", "2.3", "5.1", "7.1")}
    if report: print("   plan of 1043: a length there told through the marks by us is longer than on the spot by", {k: "%.1e" % v for k, v in far.items()})
    return ok and far["2.1"] > 4e5

CHECKS = [r01, r02, r03, r04, r05, r06, r07, r08, r09, r10, r11, r12, r13, r14, r15, r16, r17, r18, r19, r20, r21, r22]
MUTS = {"m01": r04, "m02": r01, "m03": r02, "m04": r03, "m05": r04, "m06": r05, "m07": r06, "m08": r07, "m09": r08, "m10": r09, "m11": r10, "m12": r11,
        "m13": r12, "m14": r13, "m15": r14, "m16": r15, "m17": r16, "m18": r17, "m19": r18, "m20": r19, "m21": r20, "m22": r21, "m23": r22}
def selftest(rep=True):
    ok = True
    for f in CHECKS:
        g = f(report=True) if f in (r19, r20, r21, r22) and rep else f(); ok &= bool(g); print(("pass " if g else "FAIL ") + f.__name__, f.__doc__)
    print("all pass" if ok else "SOMETHING FAILS"); return ok
def mutants():
    global M; caught = 0
    for k, f in MUTS.items():
        whole = bool(f()); M = k; bad = whole and not f(); M = None      # an error isn't a catch, nor is a check that fails unbroken
        caught += bad; print(k, f.__name__, "caught" if bad else "NOT CAUGHT")
    print(caught, "of", len(MUTS), "caught"); return caught == len(MUTS)
def units():
    "which plain sentences of the 100 rows hold an amount with a unit, and do they say whose"
    t = tab("ROWS-998.tsv"); u = re.compile(r"(?<![\w.])(?:[0-9][0-9.,e+×⁻⁰-⁹-]*|ten|a hundred)\s*(?:±[^ ]* )?(J|kg|m|µm|nm|TeV|GeV|MeV|eV|s|light-years|years|kilometres|metres|joules)\b")
    w = re.compile(r"(our|own|n's|far) (clocks?|rulers?|measure|metre)|by the (rulers|clocks)|on the spot|told from far")
    return [(r[0], u.search(r[1]).group(0), bool(w.search(r[1]))) for r in t[1:] if u.search(r[1])]
K = "exact on the sum's shape"                              # one wave, clocks and rulers fading alike, sheet kept
def dictionary():
    """one row a quantity: what n's people read by each sort of own, what we read of the same thing, the rules, what all agree on"""
    def w(b, d): return b if d == 0 else b + ("·" if d > 0 else "/") + "p" + ("" if abs(d) == 1 else "^%d" % abs(d))
    H = ["quantity", "power d", "n reads by the spot (clock and metre beside it)", "n reads by clocks far out in its sky", "n reads by its own atoms", "we read of the same thing", "rule, spot at n to us: times p(spot)^d", "rule, n's far sky to us: times x^d", "rule, by atoms at n to by atoms here: times (μ p(spot))^d", "half our gravity, x = 0.71: n's far reading over ours", "goes on to a third, and back", "what everybody agrees on", "how sure", "where it stands in the record"]
    L = [("energy of a thing, a wave or a hole", "energy", "E", "its count of its own ticks (E over the thing's own unit); E over the spot's own Planck energy", "exact: carried whole, needs no choice", "786, 787; E2xs; SEEN-945, 4"),
         ("weight (mass)", "weight", "m", "the ratio of two weights, each read beside the thing at rest; whether it has any", "exact", "E2xs; H2txs by the spot"),
         ("heat (temperature)", "heat", "T", "T beside what joins bear; bits of disorder", "exact: T·p(P) is even all over in balance", "LAW-1031, STAND"),
         ("length along the plane", "length", "L", "the ratio of two lengths of one thing as who goes along with it finds them; L in own atoms", "exact once the marks are chosen: who lies straight across from whom is a choice", "BEAT-814, 2"),
         ("time", "time", "T", "ticks that a named clock makes between two named events on its way", "exact for a named way; which two events are set side by side is a choice", "PLANCK-996, 4; CLOCKS-795"),
         ("push (force), by the marks", "push (marks)", "F", "push beside what a join bears", "exact; by a rope held from far off only once p, not twice: two rules, each good, not to be mixed", "–"),
         ("power", "power", "P", "power over the spot's own greatest, c^5/G", "exact", "BEAT-814, R47"),
         ("pressure; density of energy", "pressure", "u", "pressure beside firmness", "exact", "OWNBODY-1037, 1"),
         ("pull (acceleration)", "pull", "a", "a times light's time across the thing", "exact", "SEEN-945, 4: 13.9 m/s2 for our Earth"),
         ("strength of gravity G, hbar and c held", "gravity G", "G", "G times (own weight)^2: a pure number", "exact", "BEAT-814, 2; PLANCK-996, 2"),
         ("width of a hole", "length", "r", "width over the bulk's own least length there; its room. Least areas of n's plane give 1/x^2 times our count, and both are wrong for a small hole", "as length", "H2; H2txs"),
         ("width times weight of a hole, over hbar c", "width x weight", "rw", "itself: 3N ln2/4pi small, N ln2/2pi wide", "exact (Lean width_times_weight)", "ANYN-1001, 1"),
         ("room of a hole; bits; kinds; grains; lines; charges in whole steps", "bits", "N", "itself, a count, once it is said of which cut and of whom", "exact as a count; quanta of glow are counted otherwise by who falls in (READ 0710.5373, abstract)", "H1, I1, I3s"),
         ("spin, and any action", "spin", "J", "J over hbar", "exact", "–"),
         ("speed", "speed", "v", "speed of one thing past another where they meet, as a part of light", "exact while clocks and rulers fade alike; else one factor more, the fading of clocks over that of rulers; 1 to 1e-15 as measured on the mean (record)", "807, 818, 819; PASS-807"),
         ("light's strength, every pure strength", "charge", "alpha", "itself; n's may be another number than ours", "exact", "LAW-1031, 1"),
         ("shape: angles, ratios, what is joined to what", "shape", "S", "itself, told along the thing at rest, at its own moment", "exact", "ENCODE, TABLE"),
         ]
    out = [H]
    for name, k, b, inv, sure, home in L:
        d = DIM[k]; s_ = "same" if d == 0 else None
        out.append([name, str(d), b, s_ or w(b, d) .replace("p", "p(spot)") + w("", -d).replace("p", "x"), s_ or w(b, -d).replace("p", "μ"), s_ or w(b, d).replace("p", "p(spot)"),
                    s_ or "p(spot)^%d" % d, s_ or "x^%d" % d, s_ or "(μ p(spot))^%d" % d, "%.3g" % (0.5 ** (-d / 2)), "yes", inv, sure, home])
    out += [["which of two events comes first", "–", "by its own slices", "by its own slices", "–", "by our slices", "none", "none", "none", "–", "no rule, so nothing to go on", "before or after if the bulk's light can join them; else neither", "exact (Lean order_for_all); in the bulk's order, not the plane's: READ gr-qc/0103070, abstract", "TIME-992; CHECK-TIME-992"],
            ["a hand", "–", "left or right by n's own naming", "same", "same", "left or right by ours", "one sign, +1 or -1, for the whole list", "same", "same", "–", "yes, as a sign, along a named way; round a way that turns space over, no", "whether two hands are alike", "exact (Lean two_hands_compared)", "ENCODE; BUILDB-1031"],
            ["how slow each finds the other who goes by", "–", "gamma", "gamma", "gamma", "gamma", "gamma both ways", "–", "–", "–", "NO: there and back gives gamma^2", "gamma itself, the two's speed past each other", "exact (Lean each_sees_the_other_slow)", "–"],
            ["a flash sent down and one sent back", "–", "stretch p·e^h", "–", "–", "stretch e^h/p", "down: p·e^h; up: e^h/p (h: the rapidity at which they part)", "–", "–", "–", "each way by itself yes; one down and one up, no", "the product e^2h: motion alone; the quotient p^2: pace alone", "exact (Lean echo, echo_quotient)", "–"],
            ["room inside a hole in cubic metres; how long it is inside", "–", "hangs on the slice", "hangs on the slice", "–", "hangs on the slice", "none", "none", "none", "–", "no rule", "the longest watch from edge to middle, in beats; bits", "recalled", "O1cs"],
            ["energy of one wave sent from our plane, read off every plane (p: pace there; s^2 = 1 - p^2)", "1", "hovering there: E/p", "–", "–", "E", "hovering p; let go from rest on our plane p^2/(1-s); coming up as fast p^2/(1+s)", "–", "–", "0.71: reads 1.41; 0.59; 3.41", "yes, for one wave; falling times rising is hovering squared", "how many swings it has; the ratio of two waves' energies, if both go one way; E times the sender's own beat", "exact (r02, r16)", "610 to 612, 822"],
            ["weight of a thing on a plane, read off every plane", "1", "by its pull, as energy above", "–", "–", "m", "as energy; two who pass each other there differ by their motion, too", "–", "–", "–", "yes, as turns", "its weight told at its own spot by its own beat (a pure number with hbar, c); its bits; whom it meets", "exact", "–"],
            ["shape of a thing on a plane, by its pull, off the plane at height h", "–", "detail of width d is down by about e^(-2 pi h/d)", "–", "–", "–", "–", "–", "–", "h = 1 nm, d = 0.1 nm: 5e-28", "–", "the shape at the thing's own rest; hands but for the one sign", "computed (r17)", "–"]]
    return out
def legend(): return "# p(P): pace of a clock standing at the place P over one far out in our sky. x = p(far out in n's sky). μ: weight of n's grains over ours, all in step. At the README's own hole p(spot) is 1 to 2.5e-8; 4e-11. 'n's far reading' has p(spot) = 1. Each power row: what n reads, times the rule, is what we read. ·: times."
def write(f):
    with open(f, "w", encoding="utf-8") as h:
        h.write(legend() + "\n"); [h.write("\t".join(r) + "\n") for r in dictionary()]
FALSE = [("u i / u j * (u j / u k) = u i / u k := by grind", "u i / u j * (u j / u k) = u k / u i := by grind"),
    ("(i j : I) : f i j * f i j = 1 := by", "(i j : I) : f i j = 1 := by"), ("* x = E ↔ x = 1 := by grind", "* x = E ↔ x = 2 := by grind"),
    ("(2 : Rat) - 1) * (1 - 1 / 2) ≠ 1", "(2 : Rat) - 1) * (1 - 1 / 2) = 1"), ("al * e * (e / al) = e * e", "al * e * (e / al) = al * e"),
    ("0 < t ∧ x ≤ t ∧ -x ≤ t", "0 < t ∧ x ≤ 2 * t ∧ -x ≤ 2 * t"), ("d * (-w) = -(d * w)", "d * (-w) = d * w"),
    ("(x * r) * (w / x) = r * w", "(x * r) * (w / x) = x * (r * w)"), ("≠ (1*(7/10)", "= (1*(7/10)"), ("(h : 2 ^ d = 1) : d = 0", "(h : 2 ^ d = 1) : d = 1")]
def lean():
    import subprocess, tempfile
    exe = "/root/sci/bin/lean/lean"; here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, "Readings1047.lean"), encoding="utf-8").read()
    def run(t):
        with tempfile.TemporaryDirectory(dir=here) as d:
            f = os.path.join(d, "t.lean"); open(f, "w", encoding="utf-8").write(t); return subprocess.run([exe, f], capture_output=True, text=True)
    q = run(src + "\n#print axioms Readings1047.only_quotients\n#print axioms Readings1047.told_in_invariants\n#print axioms Readings1047.order_for_all\n")
    print("as it stands:", "clean" if q.returncode == 0 else q.stdout[:600]); print(q.stdout.strip()); n = 0
    for a, b in FALSE:
        assert src.count(a) == 1, a
        bad = run(src.replace(a, b)).returncode != 0; n += bad; print("false copy", "refused:" if bad else "TAKEN:", b[:70])
    print(src.count("\ntheorem"), "theorems;", n, "of", len(FALSE), "false copies refused"); return q.returncode == 0 and n == len(FALSE)
if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(0 if selftest() else 1)
    if "--mutants" in a: sys.exit(0 if mutants() else 1)
    if "--write" in a: write(a[a.index("--write") + 1])
    if "--lean" in a: sys.exit(0 if lean() else 1)
    if "--units" in a: print(*units(), sep="\n")
    if not a: print(__doc__)
