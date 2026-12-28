#!/usr/bin/env python3
"""check_axis_866.py -- the second reader's own sums on AXIS-866 (item 866, 2).  Own code; nothing taken from
       axis_866.py.

  k1   exact: one filling of the least pole holds 8 (arms alike), 7 (one arm), 10 (arms unlike); a law up to the sixth
       power never leaves the arms unlike, an eighth power can
  k2   exact: the fields that such a filling holds don't close among themselves: no whole colour, no whole weak force
  k3   computed: light's share held, 0.85; 0.89 and 0.83; 0.87; then what becomes of light: past a few of our plane's
       thicknesses it is the bulk's, by the law of hep-th/0010071 (READ)
  k4   computed: two fillings of the least pole hold all 12, but colour's eight unlike; if the second is the looser one,
       light goes with it: so "the strong force 200 to 280 times deeper" can't be had that way; poles of 3 and 6 steps
              can
  k5  computed: one thickness for all: strong scale, light 0.31 at the plane or 0.31 far off (what atoms and nuclei feel)
  k6   estimate: how far the strong force's strength may move: as ours to 10 in 100; heavy nuclei at all; hydrogen
  k7   computed: the neutrino's hand: sizes, and its rest energy in the bulk at z(n) against ours
  k8   exact: 633's masses that stop gravity's running, one hand or three alike; 1/l isn't among them; where l lands
  k9   computed: nuclei that last, own drop (linear, 6 numbers), Royer's rule for alpha, own decay sum
  k10  computed: of 120 elements, with N as ours and with twice N
  k11  exact: the 81 regions by forces; right hands alone: no rest energy, and the sums of the charges don't come to
         nought
  k12  exact: print's five sheets fix light by the other two forces: 73; 78 where ours is 125; 122; own sheet 4 to 9
         times
  k13  estimate: a proton, if one field makes all five sheets; print's sheets push apart when close, draw together
         when far
  k14  exact: the table's count: 26, 2, 1, 23; ten that touch; the eight positions on the two rulers
python3 check_axis_866.py [--selftest | --mutants | --long]   (--long: 633's own functions for three hands, 45 s)
"""
import csv, itertools, math, os, sys, time
import numpy as np
import sympy as sp

ROOT = os.environ.get("REPO", "/home/user/Claude-Method-Works/")
PAGE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MUT = ""
HC = 1.973270e-16                                                          # GeV m
MU = {"small": 1.33e6, "large": 1.05e4}                                    # GeV, our push's own scale (778, READ)
HEAVY = {"small": (1.1e6, 5.8e6), "large": (8.9e3, 4.6e4)}                 # GeV (659, READ)
ELL = {"small": .667e-9, "large": 10.607e-6}
L5 = {"small": 5.6e-27, "large": 1.4e-25}


# ------------------------------------------------------------------------------------------ the filling, as 5 x 5 blocks
def gens():
    out = []
    for blk, nm in (((0, 1, 2), "c"), ((3, 4), "w")):
        for i, j in itertools.combinations(blk, 2):
            for c in (.5, -.5j):
                m = np.zeros((5, 5), complex); m[i, j] = c; m[j, i] = np.conj(c); out.append((nm, m))
    out += [("c", np.diag([.5, -.5, 0, 0, 0])), ("c", np.diag([1, 1, -2, 0, 0]) / math.sqrt(12))]
    return out + [("w", np.diag([0, 0, 0, .5, -.5])), ("y", np.diag([.2, .2, .2, -.3, -.3]))]


GEN = gens()
NAME = [g[0] for g in GEN]
IW, IY = 10, 11


def shift(k, n, p):
    """what field k does to a pole filling of n steps: colour by n mod 3, weak pair if n is odd, half a unit of y"""
    nm, m = GEN[k]
    if nm == "y":
        return n * .5 * p
    if nm == "c":
        c = m[:3, :3]
        return c @ p if n % 3 == 1 else -c.conj() @ p if n % 3 == 2 else 0 * p
    return -(p @ m[3:, 3:]) if n % 2 else 0 * p


def grip(fill, inv=None):
    """the 12 fields' stiffness in the bulk; inv: 1/strength of each force, for fields of the usual size"""
    s = [1.] * 12 if inv is None else [math.sqrt(inv[n]) for n in NAME]
    r = np.array([np.concatenate([(s[k] * shift(k, n, p)).ravel() for n, p in fill]) for k in range(12)])
    return (r @ r.conj().T).real


def held(m, tol=1e-9):
    w, v = np.linalg.eigh(m)
    return v[:, w > tol * w.max()], v[:, w <= tol * w.max()]


ALIKE = np.array([[1, 0], [0, 1], [0, 0]], complex)
ONE = np.array([[1, 0], [0, 0], [0, 0]], complex)
UNLIKE = np.array([[1, 0], [0, .6], [0, 0]], complex)


def light(inv):
    e = np.zeros(12); t = math.hypot(math.sqrt(inv["w"]), math.sqrt(inv["y"]))
    e[IW], e[IY] = -math.sqrt(inv["w"]) / t, math.sqrt(inv["y"]) / t
    return e


# ---------------------------------------------------------------------------------------------------- running strengths
MQ = (172.6, 4.19, 1.27, .0929, .0047, .00216)


def slope(i, x):
    n = sum(math.exp(x) > m for m in MQ)
    return (11 - 2 * n / 3) / (2 * math.pi) + (51 - 19 * n / 3) / (4 * math.pi ** 2) / i


def rk(i, x, h):
    a = slope(i, x); b = slope(i + h / 2 * a, x + h / 2); c = slope(i + h / 2 * b, x + h / 2)
    return i + h / 6 * (a + 2 * b + 2 * c + slope(i + h * c, x + h))


def inverse(mu):
    x, n = math.log(mu / 91.1876), 900
    i, y = 1 / .1187, math.log(91.1876)
    for _ in range(n):
        i = rk(i, y, x / n); y += x / n
    return {"c": i, "w": 29.58 + 19 / 12 / math.pi * x, "y": 98.36 - 41 / 12 / math.pi * x}


def gets_strong(i, mu, top=.6):
    x = math.log(mu)
    while i > 1 / top:
        h = -.005 * min(1, .3 * i); i = rk(i, x, h); x += h
    return math.exp(x)


INV = {}


def inv(k):
    if k not in INV:
        INV[k] = inverse(MU[k])
    return INV[k]


# ------------------------------------------------------------------------------------------------------------- checks
def k1():
    n = [held(grip([(1, p)]))[0].shape[1] for p in (ALIKE, ONE, UNLIKE)]
    s, p, a, b, c, d, e = sp.symbols("s p a b c d e", real=True)               # s: sum of the arms' squares, p: product
    six = -a * s + b * s ** 2 + c * (s ** 2 - 2 * p) + d * s ** 3 + e * s * (s ** 2 - 2 * p)
    if MUT:
        six += p ** 2
    straight = sp.simplify(sp.diff(six, p, 2)) == 0                            # so the least lies at p = 0 or p = s^2/4
    eight = [min((x * y - .1) ** 2 for y in (1 - x,)) for x in (0., .5, .1127)]
    return n == [8, 7, 10] and straight and eight[2] < min(eight[:2]), \
        "held %s; law to the sixth power straight in the arms' product: %s; an eighth power can part them" % (n,
            straight)


def k2():
    def open_by(p):
        h = held(grip([(1, p)]))[0]
        ms = [sum(h[k, j] * GEN[k][1] for k in range(12)) for j in range(h.shape[1])]
        base = np.array([m.ravel() for m in ms]).T
        worst = 0
        for a, b in itertools.combinations(ms, 2):
            c = 1j * (a @ b - b @ a).ravel()
            worst = max(worst, float(np.abs(base @ np.linalg.lstsq(base, c, rcond=None)[0] - c).max()))
        eye = h @ h.T
        whole = [all(abs(eye[k, k] - 1) < 1e-9 for k in range(12) if NAME[k] == f) for f in "cwy"]
        return worst, whole
    out = [open_by(p) for p in (ALIKE, ONE, UNLIKE)]
    if MUT:
        out[0] = (0., out[0][1])
    return all(o[0] > .01 for o in out) and not any(o[1][0] or o[1][1] for o in out), \
        "two held fields make a loose one (misses %s); colour, weak, y held whole: %s" % (
            ["%.2f" % o[0] for o in out], [o[1] for o in out])


def k3():
    out = {}
    for k in MU:
        e = light(inv(k)); r = []
        for p in (ALIKE, ONE):
            h = held(grip([(1, p)], inv(k)))[0]
            r.append(float(((h.T @ e) ** 2).sum()))
        q = r[0]; m = HEAVY[k][0]
        cross = q / (1 - q) * HC / m                                       # held: 2/M thick; loose: 2/|momentum|
        green = 2 * math.pi / 5.5e-7 * cross ** 2                          # r = omega r_c^2, READ hep-th/0010071, (41)
        faint = (1 - q) / q * ELL[k] * m / HC                              # past l, in a bent depth: times a log
        out[k] = (r[0], r[1], cross, green, faint)
    if MUT:
        out["large"] = (1.,) + out["large"][1:]
    ok = all(.84 < v[0] < .90 and .82 < v[1] < .88 and v[2] < 1e-18 and v[4] > 1e11 for v in out.values())
    return ok, "light's share held, arms alike; one arm: %s; r_c %s m (needs 1e13 m, READ); green light gone in %s m; " \
        "or, past l, fainter by %s and more" % (
            {k: "%.2f; %.2f" % v[:2] for k, v in out.items()}, {k: "%.0e" % v[2] for k, v in out.items()},
            {k: "%.0e" % v[3] for k, v in out.items()}, {k: "%.0e" % v[4] for k, v in out.items()})


def rest(c, seed):
    """two fillings of the least pole, alike in kind, let come to rest: plain descent"""
    rng = np.random.default_rng(seed); f = (rng.normal(size=(3, 2, 2)) + 1j * rng.normal(size=(3, 2, 2))) * .3
    for _ in range(6000):
        r = np.einsum("iaf,jaf->ij", f, f.conj()); w = np.einsum("iaf,ibf->ab", f, f.conj())
        g = np.einsum("iaf,iag->fg", f, f.conj()); n = np.trace(r).real
        d = -f + 2 * n * f + 2 * (c[0] * np.einsum("ij,jaf->iaf", r, f) + c[1] * np.einsum("ab,ibf->iaf", w, f)
                                  + c[2] * np.einsum("fg,iag->iaf", g, f))
        f = f - .1 * d
    return [(1, f[:, :, 0]), (1, f[:, :, 1])]


def k4():
    n, unlike, dim, col = [], [], {}, {}
    for s, c in enumerate(((.3, .3, .3), (.5, .1, .2), (.1, .3, .5))):
        m = grip(rest(c, s)); w = np.linalg.eigvalsh(m)
        n.append(int((w > 1e-6 * w.max()).sum()))
        g = np.linalg.inv(m)[[i for i in range(12) if NAME[i] == "c"]][:, [i for i in range(12) if NAME[i] == "c"]]
        w = 1 / np.linalg.eigvalsh(g); unlike.append(w.max() / w.min())
    rng = np.random.default_rng(1)
    shp = lambda k: (3 if k % 3 else 1, 2 if k % 2 else 1)
    second = {k: held(grip([(1, ALIKE), (k, rng.normal(size=shp(k)) + 1j * rng.normal(size=shp(k)))]))[0].shape[1]
              for k in (2, 3, 4, 5, 6)}
    for k in MU:
        e = light(inv(k)); loose = held(grip([(1, ALIKE)], inv(k)))[1]
        part = float(((loose.T @ e) ** 2).sum())
        dim[k] = 1 / (1 - part + part * 200)                               # those left loose run 200 times as deep
        col[k] = float((loose[[i for i in range(12) if NAME[i] == "c"]] ** 2).sum())
    three = [(3, np.array([[1, 0]], complex)), (6, np.array([[1]], complex))]
    h = held(grip(three))[0]
    keep = [float(((held(grip(three, inv(k)))[0].T @ light(inv(k))) ** 2).sum()) for k in MU]
    if MUT:
        dim["large"] = 1.
    ok = n == [12] * 3 and min(unlike) > 1.05 and second == {2: 11, 3: 11, 4: 12, 5: 12, 6: 9} and \
        all(v < .06 for v in dim.values()) and h.shape[1] == 4 and min(keep) > 1 - 1e-9 and \
        np.abs(h[[i for i in range(12) if NAME[i] == "c"]]).max() < 1e-9
    return ok, "two at rest hold %s, colour's eight unlike by %s times; second of n steps %s; loose " \
        "set 200 times deeper: " \
        "light at %s of ours, colour only %s of its 8; poles of 3 and 6 steps hold %d, light whole, no colour" % (
            n, ["%.1f" % u for u in unlike], second, {k: "%.3f" % v for k, v in dim.items()},
            {k: "%.1f" % v for k, v in col.items()}, h.shape[1])


def k5():
    out = {}
    for k, mu in MU.items():
        v = inv(k); em = v["w"] + v["y"]; run = 137.036 - em
        thick = (137.036 / .31 - run) / em
        s = gets_strong(v["c"], mu)
        out[k] = (gets_strong(v["c"] / .31, mu) / s, thick if not MUT else 1.2,
                  gets_strong(v["c"] * (thick if not MUT else 1.2), mu) / s,
                  gets_strong(v["c"] * (137.036 / .2 - run) / em, mu) / s)
    ok = 1e-11 < out["small"][0] < 4e-11 and 1e-8 < out["large"][0] < 3e-8 \
        and all(3.4 < v[1] < 3.55 for v in out.values()) \
        and out["small"][2] < 2e-12 and 1e-9 < out["large"][2] < 1e-8
    return ok, "strong scale, light 0.31 at the plane; for 0.31 far off our plane is so many times " \
        "as thick; then; b(n): %s" \
        % {k: "%.0e; %.2f; %.0e; %.0e" % v for k, v in out.items()}


def k6():
    out = {}
    for k, mu in MU.items():
        i = inv(k)["c"]; s = gets_strong(i, mu)
        lev = math.log(gets_strong(i / 1.01, mu) / s) / math.log(1.01)
        out[k] = (lev, .1 / lev, (1 / 1.64) ** (1 / lev), (1 / 1.36) ** (1 / lev), 2. ** (1 / lev))
    if MUT:
        out["large"] = (1.,) + out["large"][1:]
    ok = all(8 < v[0] < 14 and .007 < v[1] < .012 and .94 < v[2] < .97 and 1.05 < v[4] < 1.09 for v in out.values())
    return ok, "scale moves %s times as much; 10 in 100 of it is %s of the strength; heavy nuclei go " \
        "under %s (1.64, READ), " \
        "%s (1.36); hydrogen goes over some %s" % tuple({k: "%.3g" % v[j] for k, v in out.items()} for j in range(5))


def k7():
    out = {}
    for k in ELL:
        w = L5[k] * (174.1 / .033) ** 2
        out[k] = (w, HC / 2 / w, HC / 2 / w / 1.3e-6, 174.1e9 * math.sqrt(L5[k] / ELL[k]), HC / (2 * .033))
    if MUT:
        out["small"] = (1e-12,) + out["small"][1:]
    ok = all(v[0] < 5e-18 and 20 < v[1] < 700 and v[2] > 1e7 for v in out.values()) and 490 < out["small"][3] < 510
    return ok, "z(n)'s hand within %s m, so its rest energy in the bulk is %s GeV, %s times the 1.3 " \
        "keV that ours needs at " \
        "least (CHECK-NEUTRON-866); spread over l %s eV; must be under %.0e m" % (
            tuple({k: "%.0e" % v[j] if j in (0, 2) else "%.0f" % v[j] for k, v in out.items()} for j in range(4))
            + (out["small"][4],))


def k8():
    m = sp.symbols("m")
    L = lambda v: -v * (v - 1) * (v * v - v - 3) / 2
    one = sorted(float(r) for r in sp.Poly(L(m) - sp.Rational(135, 128), m).nroots() if abs(sp.im(r)) < 1e-9)
    three = sorted(float(r) for r in sp.Poly(3 * L(m) - sp.Rational(135, 128), m).nroots() if abs(sp.im(r)) < 1e-9)
    c4 = {1.21152: -1.0322, -.21152: .7843, 2.23024: 11.4709, -1.23024: 9.4330}      # --long; 633's own functions
    um = {a: 21.5 * (v / .5570) ** .25 for a, v in c4.items() if v > 0}
    at_one = L(1) if not MUT else 135 / 128
    ok = np.allclose(one, [-.95774, -.67260, 1.67260, 1.95774], atol=1e-4) and np.allclose(three, sorted(c4),
        atol=1e-4) \
        and at_one == 0 and min(um.values()) > 23 and all(v > .0332 for v in c4.values() if v > 0)
    return ok, "one hand stops gravity's running at %s, three alike at %s; at 1 (spread over one l) " \
        "it adds %s; l for three: " \
        "%s um, or the wrong sign" % (["%.3f" % x for x in one], ["%.3f" % x for x in three], at_one,
                                      {a: round(v, 1) for a, v in um.items()})


# --------------------------------------------------------------------------------------------------------------- nuclei
H, NE, HE, ME = 7.288971, 8.071318, 2.424916, .510999
LT = math.log10(3.15576e17)
ROYER = ((-25.31, -1.1629, 1.5864), (-26.65, -1.0859, 1.5848), (-25.68, -1.1423, 1.592), (-29.48, -1.113, 1.6971))
NUC = {}


def cols(z, n):
    a = z + n
    return np.stack([a, -a ** (2 / 3), -z * (z - 1) / a ** (1 / 3), -(n - z) ** 2 / a, (n - z) ** 2 / a ** (4 / 3),
                     ((z % 2 == 0) * 1. + (n % 2 == 0) - 1) / np.sqrt(a)], -1)


def nuclei():
    if NUC:
        return NUC
    ex, meas = {}, []
    for l in open(ROOT + "extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv", encoding="utf-8"):
        if l[0] != "#":
            c = l.rstrip("\n").split("\t"); k = (int(c[0]), int(c[1])); ex[k] = float(c[4]) / 1e3
            if c[6].strip() == "M" and sum(k) >= 16:
                meas.append(k)
    z, n = np.array(meas, float).T
    b = np.array([k[0] * H + k[1] * NE - ex[k] for k in meas])
    p = np.linalg.lstsq(cols(z, n), b, rcond=None)[0]
    zz, nn = np.meshgrid(np.arange(126.), np.arange(470.), indexing="ij")
    with np.errstate(all="ignore"):
        cc = cols(zz, nn); drop = zz * H + nn * NE - cc @ p
        cheap = drop - .23 * (-(cc[..., 3] * p[3] + cc[..., 4] * p[4]))
    for m in (drop, cheap):
        m[0, 0], m[1, 0], m[0, 1] = 0, H, NE
    tab, tabc = drop.copy(), cheap.copy()
    for (i, j), v in ex.items():
        if i < 126:
            tab[i, j] = v; tabc[i, j] = v + (cheap - drop)[i, j]
    tab[1, 0] = tabc[1, 0] = H; tab[0, 1] = tabc[0, 1] = NE
    n0 = {}
    for l in open(ROOT + "tables/ciaaw/ISOTOPIC-COMPOSITIONS.tsv", encoding="utf-8"):
        c = l.rstrip("\n").split("\t")
        if c[0].isdigit():
            f = float(c[3] or c[7] or 0)
            if f >= n0.get(int(c[0]), (0, 0))[0]:
                n0[int(c[0])] = (f, int(c[2]) - int(c[0]))
    n0 = {i: v[1] for i, v in n0.items()}
    for i in range(1, 121):
        if i not in n0:
            ok = [j for j in range(int(.8 * i), int(2.2 * i)) if drop[i, j] <= min(drop[i + 1, j - 1], drop[i - 1,
                j + 1])]
            n0[i] = ok[len(ok) // 2]
    NUC.update(ex=ex, drop=drop, tab=tab, tabc=tabc, n0=n0, rms=float(np.sqrt(np.mean((cols(z, n) @ p - b) ** 2))))
    return NUC


def room(q, z, mv):
    if q <= mv:
        return 0.
    t = np.linspace(0, q - mv, 141)[1:-1]; e = t + ME; p = np.sqrt(e * e - ME * ME); left = q - t
    y = np.clip(2 * np.pi * z * e / p / 137.036, -500, 500)
    f = np.where(np.abs(y) > 1e-9, y / -np.expm1(-y), 1)
    return float((f * p * e * left * np.sqrt(np.clip(left ** 2 - mv ** 2, 0, None))).sum() * (t[1] - t[0])) / ME ** 5


def lasts(m, i, j, mv):
    if i + j == 1:
        return True
    g = lambda a, b: m[a, b] if a >= 0 and b >= 0 else 1e9
    out = [g(i, j - 1) + NE, g(i, j - 2) + 2 * NE] + ([g(i - 1, j) + H, g(i - 2, j) + 2 * H] if i > 1 else [])
    if min(out) <= m[i, j] or i * i / (i + j) > 92 ** 2 / 238:
        return False
    if i > 2 and j > 1 and i + j > 5 and m[i, j] - g(i - 2, j - 2) > HE:
        a, b, c = ROYER[2 * (i % 2) + j % 2]
        if a + b * (i + j) ** (1 / 6) * math.sqrt(i) + c * i / math.sqrt(m[i, j] - g(i - 2, j - 2) - HE) < LT:
            return False
    r, q = 0., (m[i, j] - g(i + 1, j - 1) if j else -1)
    r += room(q, i + 1, mv)
    if i > 1:
        q = m[i, j] - g(i - 1, j + 1)
        if q > mv:
            r += 2 * math.pi * (i / 137.036) ** 3 * q * math.sqrt(q * q - mv * mv) / ME ** 2
        r += room(q - 2 * ME, 1 - i, mv)
    return r <= 0 or 5 - math.log10(r) > LT


def k9():
    d = nuclei(); t = d["tab"]; w = d["drop"]
    box = [(i, j) for i in range(1, 121) for j in range(int(.6 * i), int(2.75 * i) + 4)]
    v = (0, 10, 33, 60) if not MUT else (0, 0, 0, 0)
    a = [{k for k in d["ex"] if 1 <= k[0] <= 120 and lasts(t, *k, x)} for x in v]
    b = [{k for k in box if lasts(w, *k, x)} for x in v]
    new = a[2] - a[0]
    poor = sum(k[0] > 1 and t[k] > t[k[0] - 1, k[1] + 1] and t[k] <= t[k[0] + 1, k[1] - 1] for k in new)
    na, nb = [len(x) for x in a], [len(x) for x in b]
    ok = 2.7 < d["rms"] < 2.9 and 255 < na[0] < 295 and 2150 < na[2] < 2350 and 4300 < nb[2] < 4900 and na[2] == na[3] \
        and 14 < nb[2] / nb[0] < 20 and 6 < na[2] / na[0] < 10
    return ok, "own drop right to %.2f MeV; neutrino 0, 10, 33, 60 MeV: table %s (%.1f times), drop " \
        "%s (%.0f times); of the " \
        "table's %d new ones %d would turn a proton, not a neutron" % (d["rms"], na, na[2] / na[0], nb, nb[2] / nb[0],
                                                                      len(new), poor)


def k10():
    d = nuclei(); c = lambda m, f, v: sum(lasts(m, i, round(f * d["n0"][i]), v) for i in range(1, 121))
    got = [c(d["tab"], 1, 0), c(d["tab"], 1, 33), c(d["tab"], 2, 0), c(d["tab"], 2, 33), c(d["tabc"], 2, 33)]
    if MUT:
        got[3] = 120
    return 78 <= got[0] <= 85 and got[2] == 1 and 15 <= got[3] <= 24 and 105 <= got[4] <= 120, \
        "of 120: as ours %d, with a heavy neutrino %d; twice N %d, %d; with spare neutrons at 0.77 %d" % tuple(got)


def k11():
    t = {}
    for p in itertools.product((-1, 0, 1), repeat=4):
        f = "".join(n for n, x in zip("SWL", p[1:]) if x == 0); t[f] = t.get(f, 0) + 1
    F = sp.Rational
    right = [(3, 1, F(2, 3)), (3, 1, F(-1, 3)), (1, 1, F(-1))]                       # colours, weak, light's charge
    left = [(3, 2, F(1, 6)), (1, 2, F(-1, 2))]
    if MUT:
        right.append((3, 1, F(-2, 3)))
    s = lambda f: (sum(f(*x) for x in right), sum(f(*x) for x in left))
    cube = s(lambda c, w, y: c * w * y ** 3); col = s(lambda c, w, y: w if c == 3 else 0)
    mix = s(lambda c, w, y: w * y if c == 3 else 0); grav = s(lambda c, w, y: c * w * y)
    whole = [a[1] - a[0] for a in (cube, col, mix, grav)]
    alone = [a[0] for a in (cube, col, mix, grav)]
    q = [("u", 3, F(2, 3)), ("d", 3, F(-1, 3)), ("e", 1, F(-1))]
    rest_ = [a[0] + b[0] for a, b in itertools.combinations_with_replacement(q, 2) if a[2] + b[2] == 0 and a[1] == b[1]]
    ok = t == {"SWL": 3, "SW": 6, "SL": 6, "WL": 6, "S": 12, "W": 12, "L": 12, "": 24} and whole == [0, 0, 0, 0] and \
        alone == [F(-2, 9), 2, F(1, 3), 0] and rest_ == []
    return ok, "regions %s; sums (light cubed, colour cubed, colour twice, gravity): whole family " \
        "%s, right hands alone %s; " \
        "pairs of right hands that allow a rest energy: %s" % (t, whole, alone, rest_ or "none")


def k12():
    out = {}
    for k in MU:
        v = inv(k); five = 2 * v["w"] + F23 * v["c"]; em = v["w"] + v["y"]                # READ 2604.22311, (5.7)
        own = (em - five, em - v["w"] - v["c"] / 6)                                     # the rest; hep-th/0105155, (8.9)
        out[k] = (five, em, *(1 + (1 / .31 - 1) * 137.036 / x for x in own))
    if MUT:
        out["large"] = (125.,) + out["large"][1:]
    ok = all(v[0] < .7 * v[1] and 6 < v[2] < 9 and 4 < v[3] < 5 for v in out.values())
    return ok, "light's 1/strength by five sheets, as measured; own sheet so many times as thick for " \
        "0.31, two ways: %s" % {
        k: "%.0f, %.0f; %.1f, %.1f" % v for k, v in out.items()}


F23 = 2 / 3


def k13():
    life = {k: HEAVY[k][1] ** 4 * 40 ** 2 / .938272 ** 5 * 6.582e-25 / 86400 for k in MU}
    x = np.linspace(-40, 40, 40001); a, m2 = 1.2, 1.                                # print's extra law, (3.10)
    def v(r, split=(3, 2)):
        t = np.concatenate([np.tile(np.tanh(x), (split[0], 1)), np.tile(np.tanh(x - r), (split[1], 1))])
        h = t - t.mean(0)
        return float((-m2 * (h ** 2).sum(0) + a * (h ** 4).sum(0)).sum() * (x[1] - x[0]))
    r = [v(s) for s in (0, .3, 1, 3, 8, 12)]
    if MUT:
        r[1] = 1.
    ok = 10 < life["small"] < 30 and life["large"] < 1e-6 and r[1] < r[0] and r[5] > r[4] > r[3] and min(r[1:4]) < 0
    return ok, "a proton: at most %s days; print's sheets at 0, 0.3, 1, 3, 8, 12 thicknesses: %s: apart when close, " \
        "together when far" % ({k: "%.0e" % d for k, d in life.items()}, ["%.2f" % y for y in r])


def k14():
    with open(os.path.join(PAGE, "AXIS-866.tsv"), encoding="utf-8") as f:
        r = list(csv.DictReader((x for x in f if x[0] != "#"), delimiter="\t"))
    k = [x for x in r if x["of the 26"] == "yes"]
    n = [sum(x["ruler now"].startswith(w) for x in k) for w in ("yes", "switch", "none")]
    t = sum(x["touches"] != "neither" for x in k if not x["ruler now"].startswith("yes"))
    first = dict.fromkeys("xyzabcde", "ours"); first["z"] = "over 33 MeV"
    # what the positions ask, page's section 7
    second = dict.fromkeys("xyzabcde", 1.0); second["z"] = 1.01
    leave = ([p for p in first if first[p] != "ours"], [p for p in second if second[p] != 1])
    if MUT:
        t += 1
    return len(k) == 26 and n == [2, 1, 23] and t == 10 and leave == (["z"], ["z"]), \
        "%d amounts, %s; %d touch; leave our line at the first ruler %s, at the second %s: y, e, b, a(n) sit at ours" % (
            len(k), n, t, *leave)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def long_():
    sys.dont_write_bytecode = True
    sys.path.insert(0, ROOT + "research/warp-drive/docket68/lemmas")
    import ell_fermion as ef
    hf = ef.heat_fermion(); lam = [sp.lambdify(ef.MS, hf[sp.Rational(j, 2)]) for j in range(6)]
    ms = (1.6726, 1.21152, -.21152, 2.23024, -1.23024, 1., .5000001)
    col = np.array([ef._roots((k, ms)) for k in ef.KAP]) / (32 * math.pi ** 2)
    for i, m in enumerate(ms):
        l, n, w = m * m + ef.KAP ** 2, 2 * col[:, i], 2 * ef.KAP * ef.WK
        if m > 0:
            a = np.concatenate([m * (ef.X16 + 1) / 4, m * (ef.X16 + 1) / 4 + m / 2])
            l = np.r_[m * m - a ** 2, l]; n = np.r_[[2 * ef.zero_branch(m, v) * ef.P4 / 2 for v in a], n]
            w = np.r_[2 * a * np.r_[ef.W16, ef.W16] * m / 4, w]
        c = ef.constant(l, n, w, {j / 2: float(lam[j](m)) for j in range(6)})
        print("m %8.5f  L %7.4f  c4 %8.4f  with gravity: one %8.4f, three %8.4f" % (
            m, ef.running(m), c, ef.G_CONST + c, ef.G_CONST + 3 * c))


def main():
    global MUT
    t0, good = time.time(), True
    if "--long" in sys.argv:
        return long_() or 0
    for c in CHECKS:
        MUT = c.__name__ if "--mutants" in sys.argv else ""
        ok, say = c()
        if MUT:
            good &= not ok; print("%-4s %s" % (c.__name__, "NOT CAUGHT" if ok else "caught"))
        else:
            good &= bool(ok); print("%-4s %s  %s" % (c.__name__, "pass" if ok else "FAIL", say))
    print("%s, %.0f s" % ("all good" if good else "SOMETHING FAILS", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
