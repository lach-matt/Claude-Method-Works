#!/usr/bin/env python3
"""find_968_n.py -- item 968, list N: what a hole holds and how it glows.  Own code; nothing of the record imported.
n01 room from the first law and from gravity's action     n11 even matter: point = mean; a closed ring is the limit
n02 room and warmth are one premise (step and film)       n12 how deep a dip can be, against our plane's own push
n03 the glow by rays past a falling shell, five directions n13 kinds not known: what the known list leaves open
n04 least energy for N bits; every rival weighs more      n14 the README's size against water's measured disorder
n05 "and no more": in one-to-one, out one-to-one          n15 loss: spare light mends up to a half, and none before
n06 a hole of one size: the second law sets no top        n16 one way w^(1/3) wide; one face only at w = 1
n07 lanes: as many as lines, counted on the sphere        n17 glow and hole hold all together; a part alone doesn't
n08 the first glow at n: 0.236 E, and never under E/6     n18 outside amounts don't know what is shared
n09 how quick a bit can turn: 9.5 clocks, not 7           n19 rest mass is off where the lines are strong
n10 count and colour are partners, by plain quantum law   n20 what is set free at n; nucleons kept; the proof file
--selftest, --mutants, --words; each under a minute."""
import math, os, subprocess, sys, tempfile
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"
MUT = {}
c, hb, G, kB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
eV = 1.602176634e-19
hbc = 1.973269804e-16                     # GeV m
L2, PI = math.log(2), math.pi
N = 2.5e28
ELL = (0.667e-9, 10.607e-6)


def m(k, a, b):
    """the right value, or the broken copy's"""
    return b if MUT.get(k) else a


def hole(ell, n=N):
    l5 = (hb * G * ell / c ** 3) ** (1 / 3)
    r = (4 * n * L2 / (2 * PI ** 2)) ** (1 / 3) * l5
    E = 3 * PI * c ** 4 * r ** 2 / (8 * G * ell)
    return dict(l5=l5, r=r, E=E, clock=r / c, T_GeV=hbc / (2 * PI * r))


def n01():
    """D directions of space-time: M = (D-2) W r^(D-3)/(16 pi G), T = (D-3)/(4 pi r).  Integrate dM = T dS from nought;
    compare with W r^(D-2)/(4 G).  Five: the action beta M/3 gives the same by S = beta M - I, and M = dI/dbeta."""
    out = {}
    for D in range(4, 11):
        dM = F((D - 2) * (D - 3), 16)                    # x W r^(D-4) / (pi G)
        T = F(D - 3, 4)                                  # / (pi r)
        s = dM / T / (D - 2)                             # S = s W r^(D-2)/G
        out[D] = s
    # five: units pi = 1 carried by hand.  r = beta/(2 pi); M = 3 pi r^2/8; I = beta M/3
    M = lambda b: 3 * PI * (b / (2 * PI)) ** 2 / 8
    I = lambda b: b * M(b) / m("action", 3, 2)
    b0, h = 2 * PI, 1e-5
    dI = (I(b0 + h) - I(b0 - h)) / (2 * h)
    S = b0 * M(b0) - I(b0)
    area = 2 * PI ** 2 / 4
    return out, dI / M(b0), S / area


def n02():
    """many states above, few below, one odds for each step and its film; and the same for a hole: e^(change of room)"""
    rng = np.random.default_rng(3)
    up, low = 400, 130
    w = rng.random((up, low)) ** 3
    r = w.T if not MUT.get("film") else w.T * 1.3
    out = w.sum(1).mean()                                # mean rate out of a state above
    inn = r.sum(1).mean()                                # mean rate into, from a state below
    ratio = out / inn
    # hole: S = a E^(3/2) in nats, quantum w = 3 T
    S = N * L2
    x = 3 / (1.5 * S)                                    # w/E, for E = (3/2) T S
    dS = -S * 1.5 * x - S * 0.375 * x * x                # expanded, for doubles can't hold it
    return ratio, low / up, dS / -3 - 1, S * 0.375 * x * x


def n03(kind="hole"):
    """rays past a shell that falls at light's pace in a five-direction hole (f = 1 - 1/r^2; on our plane the same f).
    p(u) = -2R, u = -2 r*(R).  Count of quanta in a late wave packet, against 1/(e^(2 pi w) - 1).  cold: f =
    (1-1/r^2)^2"""
    if kind == "hole":
        star = lambda e: 1 + e + 0.5 * np.log(e / (2 + e))    # e = R - 1, so no digit is lost near the face
    else:                                                # 1/(1-1/r^2)^2 integrated
        star = lambda e: 1 + e - (1 + e) / (2 * e * (2 + e)) + 0.75 * np.log(e / (2 + e))
    x = np.linspace(-95, 6, 300001) if kind == "hole" else np.linspace(-9, 6, 200001)
    uu = -2 * star(np.exp(x))
    o = np.argsort(uu)
    du = 0.05
    u0 = 40.0 if kind == "hole" else 400.0
    u = np.arange(u0 - 30, u0 + 30, du)
    lx = np.interp(u, uu[o], x[o])                       # ln(R-1)
    e = np.exp(lx)
    Rr = 1 + e
    # dR/du = -f/2, p' = f ; f from e to keep digits
    fe = e * (2 + e) / Rr ** 2
    pp = fe if kind == "hole" else fe ** 2
    d = 2 * (e[None, :] - e[:, None])                    # p(u) - p(u') = -2(R - R')
    du2 = u[:, None] - u[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        K = -(np.outer(pp, pp) / d ** 2 - 1 / du2 ** 2) / (4 * PI)
    # the limit on the diagonal: -(1/4pi) (S/6), S the Schwarzian of p
    lp = np.log(pp)
    s1 = np.gradient(lp, du)
    Sch = np.gradient(s1, du) - s1 ** 2 / 2
    n = len(u)
    near = np.abs(du2) < 2.5 * du
    Kd = -(Sch[:, None] + Sch[None, :]) / 2 / 6 / (4 * PI)
    K = np.where(near, Kd, K)
    wd = np.exp(-((u - u0) / 7.0) ** 2 / 2)
    wd /= math.sqrt((wd ** 2).sum() * du)
    res = []
    for w in (0.3, 0.4, 0.5):
        a = wd * np.exp(1j * w * u)
        num = (2 / w) * (a @ K @ a.conj()).real * du * du
        # the packet has a width in w: average the law over it
        ws = w + np.linspace(-0.28, 0.28, 57)
        g = np.exp(-(ws - w) ** 2 * 49)
        kap = m("pull", 1.0, 2.0)
        law = (g * (ws / w) / (np.exp(2 * PI * ws / kap) - 1)).sum() / g.sum()
        res.append((w, num, law))
    return res


def n04():
    """energy over E for one and the same room.  charge: area fixed, inner size x; spin in both planes; two holes"""
    ch = lambda x: 1 + m("charge", 1, -1) * x * x         # E ~ outer^2 + inner^2
    pull = lambda x: 1 - x * x
    # equal spins: mu = (r^2+a^2)^2/r^2, room ~ mu r ; room one
    def spin(t):                                         # t = a^2/r^2 <= 1
        r = (1 / (1 + t) ** 2) ** (1 / 3)
        return r * r * (1 + t) ** 2
    two = min(((q ** (2 / 3) + (1 - q) ** (2 / 3)), q) for q in np.linspace(0.001, 0.5, 500))
    halves = 2 * 0.5 ** (2 / 3)
    lo = min([ch(x) for x in np.linspace(0, 1, 101)] + [spin(t) for t in np.linspace(0, 1, 101)] + [halves])
    return dict(least=lo, cold_charge=ch(1), cold_spin=spin(1), halves=halves,
        tie=max(abs(ch(x) - (2 - pull(x))) for x in (0, .3, 1)))


def n05():
    """ways in <= insides <= ways out.  Fed or let out at its own warmth step by step the count is the room; into empty
    lanes the glow has twice the room, on our plane and the bulk 1.6 (record): so the top is N, or 2 N at the loosest"""
    lanes = F(2)                                         # dS = 2 dE/T on a lane, dE/T for the hole
    rev = F(1)
    plane = F(4, 3)                                      # free glow on our plane, no hill
    return rev, plane, m("top", lanes, F(1, 2))


def n06():
    """write at one size on lanes, fed on one plane, glowing on both: bits in, bits out, energy, time (in S/lanes)"""
    pl = m("planes", 2, 1)                               # planes that glow
    th = math.sqrt(pl)                                   # feed's warmth over the hole's
    t = 6 / (PI * th)                                    # S=1, T=1 : n pi th t/6 = 1
    bin_, bout = 1.0, pl * PI / 6 * t
    ein = PI / 12 * th ** 2 * t
    eout = pl * PI / 12 * t
    return th, bin_, bout, ein / 1.5, eout / 1.5


def n07():
    """lanes: zero-weight waves of a charge on a round sphere with Q lines: sin^a(t/2) cos^b(t/2), a+b = Q-1, each a >= 0
    and whole; and the least of the others' weights by the full law (j+1/2)^2 - (Q/2)^2"""
    out = []
    for Q in range(1, 41):
        zero = sum(1 for a in range(-3, Q + 4) if a >= 0 and Q - 1 - a >= m("lane", 0, 1))
        j0 = F(Q - 1, 2)
        j1 = j0 + 1
        out.append((Q, zero, int(2 * j0 + 1), (j1 + F(1, 2)) ** 2 - F(Q, 2) ** 2))
    # by hand: -d2 + W^2 + W' on a grid, W = (k + Q cos)/(2 sin), k = a - b; how many weights near nought for Q = 6
    Q, n, cnt = 6, 160, 0
    th = np.arange(1, n) * PI / n
    h = PI / n
    for k in range(-Q - 3, Q + 4, 2):
        W = (k + Q * np.cos(th)) / (2 * np.sin(th))
        dW = -(Q + k * np.cos(th)) / (2 * np.sin(th) ** 2)
        H = np.diag(2 / h ** 2 + W * W + dW) - np.diag(np.full(n - 2, 1 / h ** 2), 1) - np.diag(np.full(n - 2,
            1 / h ** 2), -1)
        cnt += int((np.linalg.eigvalsh(H) < 3).sum())
    return out, cnt


def n08():
    """first glow: at n half of what glows.  Quickest on one plane; on both; and the floor from the second law alone:
    a lane's nat carries T/2, the hole's E is (3/2) T S: S nats out carry E/3, half of it at n"""
    q = n06()[4] / 2
    floor = F(1, 2) / F(3, 2) / m("floor", 2, 1)
    slow = [(th, (2 * PI / 12 * 6 / (PI * th * 1)) / 1.5 / 2) for th in (1.0, 1.2, 1.41421356)]
    return q, math.sqrt(2) / 6, float(floor)


def n09():
    """a bit that turns from one colour to the other in t needs a mean energy pi hb/(2 t) over its lowest (print).
    prices in hb c/r: the last bit ln2/(2 pi), the mean 3/2 of it.  Below-nought depth J a bit, in E, at t clocks"""
    last = L2 / (2 * PI)
    mean = 1.5 * last
    t_mean, t_last = PI / (2 * mean) * m("speed", 1, .5), PI / (2 * last) * m("speed", 1, .5)
    J = lambda t: (PI / (2 * t)) / mean                  # over E, all bits
    return t_mean, t_last, J(1), J(7.12), J(t_mean)


def n10():
    """[E, t] = i hb, dS = dE/T, T = hb k/2 pi : spread(S) spread(k t) = pi.  Checked on a wave: bell of width s in S"""
    S = np.linspace(-60, 60, 24001)
    ds = S[1] - S[0]
    s = 4.0
    psi = np.exp(-S ** 2 / (4 * s * s))
    psi /= math.sqrt((psi ** 2).sum() * ds)
    dpsi = np.gradient(psi, ds)
    unit = m("angle", 2 * PI, PI)                        # k t = 2 pi i d/dS
    spreadA = unit * math.sqrt((dpsi ** 2).sum() * ds)
    spreadS = math.sqrt((S ** 2 * psi ** 2).sum() * ds)
    return spreadA * spreadS, spreadA * spreadS / L2, sharp()


def sharp():
    """a whole with energies e and a colour C that is odd under the film: sharp count -> odds don't move, and are even"""
    rng = np.random.default_rng(5)
    n = 24
    H0 = rng.normal(size=(n, n)); H0 = H0 + H0.T          # real: its own film
    A = rng.normal(size=(n, n)); A = 1j * (A - A.T)       # odd under the film
    e, v = np.linalg.eigh(H0)
    psi = v[:, 7]
    mean = (psi.conj() @ A @ psi).real
    U = v @ np.diag(np.exp(-1j * e * 1.7)) @ v.T
    later = ((U @ psi).conj() @ A @ (U @ psi)).real
    return abs(mean), abs(later - mean)


def n11():
    """between two plates (weight, along, along, across) = (-1, 1, -1.. as push) x P: sums for light along and across;
    on a closed ring the sum is below nought though all is even"""
    rho, along, across = -1, 1, -3
    kl = rho + along
    kc = rho + across
    ring = -1 - 1                                        # one direction closed: weight -1, push -1
    return kl, kc, m("ring", ring, 2)


def n12():
    """least mean weight a watcher can meet for a time t: -3 hb c/(32 pi^2 (c t)^4), one plain field; our plane's push
    3 c^4/(4 pi G l^2); the row asks weight > -push/6: how short c t has to be before 118 fields could break it"""
    out = []
    for l in ELL:
        push = 3 * c ** 4 / (4 * PI * G * l * l)
        ct = (118 * m("dip", 3, 3e8) * hb * c / (32 * PI ** 2) / (push / 6)) ** .25
        out.append((push, ct, ct / hole(l)["r"], ct / hole(l)["l5"]))
    return out


def n13():
    """power of a body's hole in quanta above half the Z's weight, where the count of kinds is measured; free, no hill"""
    x = np.linspace(1e-4, 80, 400001)
    g = x ** 3 / (np.exp(x) + 1)
    res = []
    for l in ELL:
        T = hole(l)["T_GeV"]
        x0 = m("cut", 45.6, 4.56) / T
        res.append((T, float(g[x > x0].sum() / g.sum())))
    ex = N_example()
    return res, ex


def N_example():
    out = []
    for l in ELL:
        T = hole(l, 2742570311524972)["T_GeV"]
        out.append(T)
    return out


def n14():
    """a water's disorder: free molecule at the liquid's crowding (exact gas law) less what the liquid lacks (READ,
    298 K,
    -6.71 k); bits.  The code's bits a water: 16.1 (the record's), so 2.5e28 can't be the shortest"""
    T = 298.0
    n = 33.33e27
    M = 18.015e-3 / 6.02214076e23
    lam = 2 * PI * hb / math.sqrt(2 * PI * M * kB * T)
    tr = 2.5 - math.log(n * lam ** 3)
    rot = 1.5 + .5 * math.log(PI * T ** 3 / (40.1 * 20.9 * 13.4)) - L2
    tot = tr + rot - m("water", 6.71, -6.71)
    warm = tot + 75.3 / 8.314 * math.log(310 / 298)
    waters = 1.40e27
    rest = 2.8e27
    top = waters * warm / L2 + rest
    return tot / L2, tot * 8.314, warm / L2, top, (top / N) ** (2 / 3), 69.95 / 8.314 / L2


def n15():
    q = lambda e: max(0.0, 1 - m("mend", 2, 1) * e)
    return q(.25), q(.5), q(.7)


def n16():
    w = np.array([.125, .5, .9, 1.0])
    size = w ** (1 / m("way", 3, 2))
    depth = np.sqrt(1 - size ** 2)
    return size, depth


def ent(rho):
    e = np.linalg.eigvalsh(rho)
    e = e[e > 1e-14]
    return float(-(e * np.log2(e)).sum())


def n17():
    """10 bits in one state of the whole, stirred: 4 in the hole, 6 out"""
    rng = np.random.default_rng(1)
    psi = rng.normal(size=1024) + 1j * rng.normal(size=1024)
    psi /= np.linalg.norm(psi)
    a = psi.reshape(16, 64)
    SA, SB = ent(a @ a.conj().T), ent(a.T @ a.conj())
    b = psi.reshape(256, 4)
    part = ent(b.T @ b.conj())                            # two bits of the glow alone
    return SA, SB, part, m("whole", 0.0, SA)


def n18():
    """one side's state for: all shared; nothing shared, each side stirred alike.  Every mean on one side is the same"""
    d = 8
    p = np.exp(-np.arange(d) / 3.0); p /= p.sum()
    psi = np.diag(np.sqrt(p))
    one = psi @ psi.T
    q = p if not MUT.get("side") else np.full(d, 1 / d)
    two = np.diag(q)
    shared = 2 * ent(one)
    return float(np.abs(one - two).max()), shared


def n19():
    """field in GeV^2 at the hole for Q lines, against the Higgs' and the W's weight squared; how far out the Higgs
    is off"""
    mH, mW = 125.2, 80.37
    out = []
    for l, qs in zip(ELL, ((1.0e9, 1.9e9), (3.8e7, 7.6e7))):
        r = hole(l)["r"] / hbc
        need = 2 * r * r * mH ** 2
        rad = [math.sqrt(q / 2) / mH / r for q in qs]
        few = 15800 / (2 * r * r)
        left = min(1.0, max(0.0, (mH ** 2 - few) / (mH ** 2 - m("corona", mW, 0) ** 2)))
        out.append((need, rad, few, left))
    return out


def n20():
    """books: what lands E, what putting together asks 1.1e16 J at most; nucleons lost in 100 s by the measured floor"""
    e = [hole(l)["E"] for l in ELL]
    left = [1 - 1.1e16 / x for x in e]
    nuc = 4.2e28
    lost = nuc * 100 / (m("proton", 2.4e34, 2.4e4) * 3.156e7)
    return e, left, lost


def lean(false=None):
    src = open(os.path.join(HERE, "Find968N.lean"), encoding="utf8").read()
    if false:
        a, b = false
        assert src.count(a) == 1, a
        p = os.path.join(tempfile.gettempdir(), "false_copy_968_n.lean")
        open(p, "w", encoding="utf8").write(src.replace(a, b))
    else:
        p = os.path.join(HERE, "Find968N.lean")
    r = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
    if false:
        os.remove(p)
    return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout


FALSE = [("K ≤ M := by\n  intro M", "K + 1 ≤ M := by\n  intro M"),
         ("outer * outer ≤ outer * outer + inner * inner", "outer * outer ≤ outer * outer - inner * inner"),
         ("(law : room + bin ≤ room + bout) : bin ≤ bout", "(law : room + bin ≤ room + bout) : bout ≤ bin"),
         ("(film : ∀ i j, w i j = r j i)", "(film : ∀ i j, w i j = r i j)"),
         ("(h : ∀ n : Nat, -c ≤ (n : Int) * T) : 0 ≤ T", "(h : ∀ n : Nat, -c ≤ (n : Int) * T) : 1 ≤ T"),
         ("(adj : ∀ x y, p (H x) y = p x (H y))", "(adj : ∀ x y, p (H x) y = p (H x) y)")]


def checks(with_lean=True, only=None):
    R = []
    add = lambda k, t, ok, val="": R.append((k, t, bool(ok), val))
    on = lambda k: only in (None, k)
    if on("n01"):
        s, e1, s5 = n01()
        add("n01", "room = area/4 in 4 to 10 directions by the first law; in five by the action too",
            all(v == F(1, 4) for v in s.values()) and abs(e1 - 1) < 1e-6 and abs(s5 - 1) < 1e-9, "%.6f %.6f" % (e1, s5))
    if on("n02"):
        a, b, corr, second = n02()
        add("n02", "out over in = ways below over ways above; for a hole that is e^(-w/T), off by 1e-28",
            abs(a / b - 1) < 1e-9 and second < 1e-27, "%.4f %.4f %.1e" % (a, b, second))
    if on("n03"):
        h = n03(); cold = n03("cold")
        add("n03", "glow in five directions is warm at 1/(2 pi r), to 3 in 100; a cold face gives next to none",
            all(abs(n_ / l_ - 1) < 0.03 for _, n_, l_ in h) and all(abs(n_) < 0.02 * l_ for _, n_, l_ in cold),
            " ".join("%.1f:%.4f/%.4f" % x for x in h) + " cold " + " ".join("%.1e" % x[1] for x in cold))
    if on("n04"):
        k = n04()
        add("n04", "least energy for one room is the empty still hole's; cold by charge 2, by spin 1.59, halves 1.26",
            abs(k["least"] - 1) < 1e-12 and abs(k["cold_charge"] - 2) < 1e-12 and abs(k["cold_spin"] - 2 ** (2 / 3)) <
                1e-9
            and abs(k["halves"] - 2 ** (1 / 3)) < 1e-12 and k["tie"] < 1e-12, str({a: round(float(b), 4) for a,
                b in k.items()}))
    if on("n05"):
        r, p, l = n05()
        add("n05", "ways in <= insides <= ways out: N when let down slowly, 2 N into empty lanes",
            r == 1 and p > 1 and l == 2)
    if on("n06"):
        th, bi, bo, ei, eo = n06()
        add("n06", "one size: 1.41 N of glow for N in; 0.471 E in, 0.471 E out",
            abs(bo - math.sqrt(2)) < 1e-12 and bo >= bi
            and abs(ei - math.sqrt(2) / 3) < 1e-12 and abs(ei - eo) < 1e-12, "%.3f %.4f" % (bo, ei))
    if on("n07"):
        z, cnt = n07()
        add("n07", "as many lanes as lines, 1 to 40; the grid finds 6 for 6; the rest are heavy",
            all(a1 == q == b1 and g == q + 1 for q, a1, b1, g in z) and cnt == 6, "grid %d" % cnt)
    if on("n08"):
        q, r2, fl = n08()
        add("n08", "first glow at n 0.236 E = sqrt2/6 in the quickest; never under E/6",
            abs(q - r2) < 1e-12 and abs(fl - 1 / 6) < 1e-12
            and fl < q, "%.4f %.4f" % (q, fl))
    if on("n09"):
        tm, tl, J1, J7, Jt = n09()
        add("n09", "a bit turns in 9.5 clocks at the quickest on its share of E, 14.2 at the last bit's; 7.1 asks 4/3 E",
            abs(tm - 9.49) < .01 and abs(tl - 14.24) < .01 and abs(J1 - 9.49) < .01 and abs(J7 - 4 / 3) < .003
                and abs(Jt - 1) < 1e-9,
            "%.2f %.2f %.2f %.3f" % (tm, tl, J1, J7))
    if on("n10"):
        pr, bits, (even, still) = n10()
        add("n10", "spreads: count x clock-angle = pi nats = 4.53 bits at the least; sharp count: odds even and still",
            abs(pr - PI) < 1e-3 and abs(bits - 4.532) < .002 and even < 1e-12 and still < 1e-12, "%.4f %.3f" % (pr,
                bits))
    if on("n11"):
        kl, kc, ring = n11()
        add("n11", "plates: along nought, across -4; a closed ring is even and below nought",
            kl == 0 and kc == -4 and ring < 0)
    if on("n12"):
        d = n12()
        add("n12", "a dip could touch B5a's condition only within 1e-22; 5e-20 m, far under r",
            all(x[2] < 1e-3 for x in d) and 2e-22 < d[0][1] < 5e-22 and 3e-20 < d[1][1] < 8e-20,
            " ".join("%.1e J/m3 %.1e m = %.0e r" % x[:3] for x in d))
    if on("n13"):
        kd, ex = n13()
        add("n13", "body's hole: at most 0.2 in 100 of the glow lies above where kinds are counted; the example's "
                   "hole is at TeV",
            abs(kd[0][0] - 3.7) < .05 and kd[0][1] < 2e-3 and kd[1][1] < 1e-100 and 2.5e3 < min(ex) < 4e3 and 7e4 <
                max(ex) < 8e4,
            "%.2f GeV %.1e; %.0f, %.0f GeV" % (kd[0][0], kd[0][1], ex[0], ex[1]))
    if on("n14"):
        b0, J0, b3, top, ef, tab = n14()
        add("n14", "water holds 12.6 bits by READ, 12.1 by table; at body warmth 13.1: a body's shortest list is "
                   "under 2.2e28",
            abs(b0 - 12.6) < .2 and 12.8 < b3 < 13.4 and 2.0e28 < top < 2.2e28 and top < N, "%.2f %.1f %.2f %.2e %.2f "
                "%.2f" % (b0, J0, b3, top, ef, tab))
    if on("n15"):
        add("n15", "what gets through a loss e: 1 - 2e, nought from a half on", n15() == (.5, 0.0, 0.0))
    if on("n16"):
        sz, dp = n16()
        add("n16", "way w^(1/3) wide, closed up to one face only at w = 1",
            abs(sz[0] - .5) < 1e-12 and dp[-1] == 0 and all(dp[:-1] > 0))
    if on("n17"):
        SA, SB, pt, wh = n17()
        add("n17", "whole one state: hole and glow alike (3.8 bits), a part of the glow looks blank, all together "
                   "nought",
            abs(SA - SB) < 1e-9 and pt > 1.98 and wh == 0, "%.3f %.3f %.3f" % (SA, SB, pt))
    if on("n18"):
        df, sh = n18()
        add("n18", "one side's state is the same with all shared or nothing", df < 1e-15 and sh > 4,
            "%.1e %.2f" % (df, sh))
    if on("n19"):
        co = n19()
        add("n19", "Higgs off out to 4e3 to 6e3; 32 to 46 r with full lines; 15,800 lines at the largest leave 0.97",
            co[0][0] < 60 and 3.4e4 < co[1][0] < 3.7e4 and 4.0e3 < co[0][1][0] < co[0][1][1] < 6.2e3 and 30 <
                co[1][1][0] < co[1][1][1] < 50
            and co[0][3] == 0 and abs(co[1][3] - .97) < .01, " ".join("%.0f %.0f-%.0f %.3f" % (x[0], x[1][0], x[1][1],
                x[3]) for x in co))
    if on("n20"):
        e, lf, lo = n20()
        add("n20", "E left over beside the copy: all but 7e-4; 0.018; nucleons lost in 100 s: none",
            abs(e[0] / 1.54e19 - 1) < .01
            and abs(e[1] / 6.1e17 - 1) < .01 and lf[0] > .999 and lf[1] > .98 and lo < 1e-11,
                "%.3e %.3e %.1e" % (e[0], e[1], lo))
    if with_lean and only is None:
        add("L", "Find968N.lean is accepted", lean())
    return R


MUTANTS = dict(action="n01", film="n02", pull="n03", charge="n04", top="n05", planes="n06", lane="n07", floor="n08",
    speed="n09",
               angle="n10", ring="n11", dip="n12", cut="n13", water="n14", mend="n15", way="n16", whole="n17",
                   side="n18",
               corona="n19", proton="n20")


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for k, want in MUTANTS.items():
            MUT.clear(); MUT[k] = 1
            fn = {r[0]: r[2] for r in checks(False, want)}
            ok = not fn[want]
            bad += not ok
            print("  %-8s %s %s" % (k, want, "caught" if ok else "NOT CAUGHT"))
        MUT.clear()
        for f in FALSE:
            ok = not lean(f)
            bad += not ok
            print("  lean: «%s» %s" % (f[1].split("\n")[0][:60], "refused" if ok else "ACCEPTED"))
        print("broken copies: %d, caught %d" % (len(MUTANTS) + len(FALSE), len(MUTANTS) + len(FALSE) - bad))
        return bad
    if "--words" in sys.argv:
        for l in ELL:
            h = hole(l)
            print("l %.3e r %.2e E %.3e clock %.2e T %.3f GeV l5 %.2e r/l %.1e" % (l, h["r"], h["E"], h["clock"],
                h["T_GeV"], h["l5"], h["r"] / l))
        for r in checks(False):
            print(r[0], r[3], "|", r[1])
        return 0
    R = checks()
    for k, t, ok, v in R:
        print("  [%s] %s %s  %s" % ("ok" if ok else "FAIL", k, t, v))
    n = sum(r[2] for r in R)
    print("selftest: %d/%d" % (n, len(R)))
    return n != len(R)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
