#!/usr/bin/env python3
"""ell_source_890.py -- item 890, l traced back to its source: how many free numbers, which sayings give an equation.
Own code (stdlib).  python3 ell_source_890.py [--selftest | --mutants]
r1 names of l   r2 numbers against equations   r3 M's sayings as rows   r4 other universes   r5 the sayings solved
r6 the bond     r7 the foot      r8 what the walls leave   r9 the strongest universe   r10 light under a pixel
r11 the note    r12 whole pixels r13 plain blends (a trap) r14 the bulk as one scale
r15 under the foot  r16 what an l of 10 to 121 nm would show"""
import math
import sys
from fractions import Fraction as F

HB, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11            # CODATA 2022
RHO = 5.25e-10                                                   # J/m^3, the record's dark energy (201)
LH, LN2, PI = 1.659e26, math.log(2), math.pi                     # L_H: READ, ell_de
LP = math.sqrt(HB * G / C ** 3)
LDE = (HB * C / RHO) ** 0.25
FOOT, TOP, TOP95 = 6.671e-10, 1.0607e-5, 1.46e-5                 # READ: 620; 624 (68 in 100); GRAVITY-853 (95)
GEVM = HB * C / 1.602176634e-10                                  # hbar c in GeV m
EI = 3.533e10                                                    # GeV, the Higgs pull's nought at PDG 2026 (READ, 620)
MUT = {}


def rank(rows):
    m = [[F(x) for x in r] for r in rows]
    r = 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                m[i] = [a - m[i][c] * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


class Sys:
    """Laws as rows of powers (d ln).  free(): numbers left open.  fixed(x): x follows from the rows."""
    def __init__(self):
        self.v, self.rows = [], []

    def add(self, *names):
        self.v += [n for n in names if n not in self.v]
        return self

    def law(self, **p):
        self.add(*p)
        self.rows.append(p)
        return self

    def mat(self, extra=None):
        return [[r.get(n, 0) for n in self.v] for r in self.rows + ([extra] if extra else [])]

    def free(self):
        return len(self.v) - rank(self.mat())

    def fixed(self, x):
        return rank(self.mat({x: 1})) == rank(self.mat())


def copy(s):
    t = Sys()
    t.v, t.rows = list(s.v), list(s.rows)
    return t


def five():
    """Five dimensions: the bulk's own pull L5, its gravity G5, our push s, the offset d.  Measured: G and rho."""
    s = Sys()
    s.law(L5=1, l=2)                                             # L5 = -6/l^2
    s.law(s=1, l=1, G5=1)                                        # push = pull: s l G5 = 3c^4/4pi
    s.law(G5=1, l=-1)                                            # G = G5/l, measured
    s.law(d=1)                                                   # d = rho, measured
    return s


def eight():
    """638's shape: G8, K8 = 1/l^2 + 3/a^2, a wall's push w (three alike), our push."""
    s = five()
    q = F(7)                                                     # l/a at a point of no meaning
    kl, ka = F(1) / (1 + 3 * q * q), 3 * q * q / (1 + 3 * q * q)
    s.law(K8=1, l=2 * kl, a=2 * ka)
    s.law(G5=1, G8=-1, a=3)                                      # G5 = 15 G8/2a^3
    s.law(w=1, G8=1, a=1)                                        # each wall: w a G8 = number
    s.law(l8=6, G8=-1)                                           # l8^6 = hbar G8/c^3
    return s


def makers(s):
    s = copy(s)
    s.law(s=1, f=-2, M=-1)                                       # push = 2 f^2 M (659)
    s.law(g=1, M=-3, f=2)                                        # strength g = M^3/f^2
    s.law(t=1, M=1)                                              # thickness
    return s


def lightfield(s):
    s = copy(s)
    s.law(m=1, l=1)                                              # balance fixes m l (654, 662)
    s.law(b=1)                                                   # and the leak
    s.law(c4=1, d=-1, l=-4)                                      # c4 = 16 pi^2 rho l^4
    s.law(c4=1, A=-3, th=-2)                                     # c4 = D(A)(1 - cos th)/2, powers of no meaning
    return s


def counts():
    a = five()
    if MUT.get("extra_eq"):
        a.law(s=1)
    b = eight() if not MUT.get("extra_eq") else a
    c = makers(b)
    d = lightfield(c)
    return a, b, c, d


def sayings():
    base = eight()
    o = {"base": (base.free(), base.fixed("l"))}
    s = copy(base).law(lP=1).law(lP=2, l8=-6, l=1, a=3)          # 811, 812, 656, 785: l_P^2 = l8^6/V
    if MUT.get("wave_new"):
        s.law(l8=1)
    o["811 full wave"] = (s.free(), s.fixed("l"))
    s = copy(base).law(ln=1, x=-1).law(cn=1, x=-1).law(tn=1, ln=-1, cn=1)   # 814: beat one, ours, theirs by x
    o["814 one beat"] = (s.free() - 1, s.fixed("l"))              # x is that universe's own
    s = copy(base).law(K8=1, l8=2)                               # 380 + 641 + 811: the bulk has one scale
    o["380+641+811 one scale"] = (s.free(), s.fixed("l"))
    o["and 606 a bit"] = (copy(s).law(l=1).free(), copy(s).law(l=1).fixed("l"))
    s = copy(base).law(l=1, lam=-1)                              # 606, 823: l is a wave's length, its colour open
    o["606 wave"] = (s.free(), s.fixed("l"))
    o["606 wave, colour seen"] = (copy(s).law(lam=1).free(), copy(s).law(lam=1).fixed("l"))
    return o


def others():
    """Add universes, each told by its ratios to ours; then one thing told in metres; then the strongest."""
    s = copy(eight()).law(K8=1, l8=2)
    start = s.free()
    for n in range(1, 6):                                        # by depth z: g_n = exp(-2z/l), y = z/l is seen
        s.law(**{"z%d" % n: 1, "l": -1, "y%d" % n: -1}).law(**{"y%d" % n: 1})
    r = {"ratios": (start, s.free(), s.fixed("l"))}
    own = copy(s)
    for n in (6, 7):                                             # by own bend (656, 691, 729): l_n, a_n, push; g seen
        own.law(**{"l%d" % n: 1, "l": -1, "g%d" % n: 1}).law(**{"g%d" % n: 1}).add("push%d" % n)
    r["own bend"] = (start, own.free(), own.fixed("l"))
    m = copy(s).law(z1=1)
    if MUT.get("metre"):
        m = s
    r["one depth in metres"] = (start, m.free(), m.fixed("l"))
    t = copy(s).law(gmax=1, l=-1, a=1).law(gmax=1)
    r["the strongest"] = (start, t.free(), t.fixed("l"))
    return r


def names(l):
    G5 = G * l
    s = 3 * C ** 4 / (4 * PI * G * l * l) * (1.01 if MUT.get("push") else 1)
    return dict(k=1 / l, L5=-6 / l ** 2, G5=G5, l5=(LP ** 2 * l) ** (1 / 3), sigma=s,
                rankN=math.sqrt(PI / 2) * l / LP, lam=l / LDE, c4=16 * PI ** 2 * RHO * l ** 4 / (HB * C), leak=1 / l,
                Bstar=math.sqrt(4e-7 * PI * s), M=(s * (HB * C) ** 3) ** 0.25 / 1.602176634e-7)


def powers():
    a, b = names(1e-8), names(2e-8)
    return {k: math.log(b[k] / a[k]) / math.log(2) for k in a}


def bit():
    """606's qubit counted as one bit: a square of side l on the plane; a cube of side l in the bulk."""
    f = 4 * LN2 * (2 if MUT.get("bit") else 1)
    plane = math.sqrt(4 * LN2) * LP
    bulk = math.sqrt(f) * LP                                     # l^3 = 4 ln2 l5^3 = 4 ln2 l_P^2 l
    return plane, bulk


def quantum(x=PI):
    """606 + 608: energy x hbar c/l in each pixel l^3, and that is the dark energy.  Half a wave of length l: x = pi."""
    return (x * (0.01 if MUT.get("half") else 1)) ** 0.25 * LDE


def whole(k, s, q):
    """640: 607 + 611 + 639, a share k pixels wide; c4 = 16 pi^3/k^4 - 0.1385 - (135/128) ln(q l/a) = 0; a = s l5."""
    x = (16 * PI ** 3 / k ** (3 if MUT.get("share") else 4) - 0.1385) * 128 / 135
    return LP * (math.exp(x) * s / q) ** 1.5


def foot(ei=EI):
    l5 = GEVM / ei
    l = l5 ** 3 / LP ** 2
    sig = 3 / (4 * PI * LP ** 2 * l ** 2)                        # 1/m^4
    M = (sig / 2) ** 0.25 * GEVM * (1e5 if MUT.get("heavy") else 1)   # 659 at strength one, GeV
    return l, M


def thin_until():
    """l under which the plane is thinner than 1/E_I, strength one: M(l) = E_I."""
    return math.sqrt(3 / (8 * PI)) * (GEVM / EI) ** 2 / LP


def miss(l, s):
    a = s * (LP ** 2 * l) ** (1 / 3)
    return 1 / l ** 2 / (1 / l ** 2 + (30 if MUT.get("walls") else 3) / a ** 2)


def room(l, a, n=4):
    """integral of Omega^6 over the hidden room, Omega = 1/(1 + y/l + sum x/a), done as a sum in s = y/l + ..."""
    N, tot = 4000, 0.0
    for i in range(N):
        u = (i + 0.5) / N
        s = u / (1 - u)
        tot += s ** 3 / 6 / (1 + s) ** (5 if MUT.get("room") else 6) / (1 - u) ** 2 / N
    return 16 * l * a ** 3 * tot


def strongest(l, a):
    k = 1 / l ** 2 + 3 / a ** 2
    return room(l, a) / room(2 / math.sqrt(k), 2 / math.sqrt(k))


def bond(l):
    """189 + 607: our push in one pixel l^3, for each bit on its face l^2; in hbar c/l."""
    n = l * l / (4 * LN2 * LP ** 2)
    return 3 * C ** 4 / (4 * PI * G * l * l) * l ** (2.5 if MUT.get("bond") else 3) / n / (HB * C / l)


def note(l):
    return 9.37e-5 * (1e-3 / l) ** (1.0 if MUT.get("note") else 0.5) * 106.75 ** (-1 / 12)


def blends(qmax=12):
    out = []
    for q in range(2, qmax + 1):
        for p in range(1, q):
            if math.gcd(p, q) == 1:
                l = LP ** (p / q) * LDE ** (1 - p / q)
                out.append((F(p, q), l, FOOT * (1e-3 if MUT.get("blend") else 0.99) <= l <= TOP))
    return out


def one_scale(kap=1.0):
    """K8 l8^2 = kap with a << l: a in units of l5."""
    p = 2 / 15 if not MUT.get("scale") else 1.0
    return p ** (1 / 3) * 3 / kap


def near(x, y, tol=0.02):
    return abs(x / y - 1) <= tol


def checks():
    r = []
    p = powers()
    want = dict(k=-1, L5=-2, G5=1, l5=1 / 3, sigma=-2, rankN=1, lam=1, c4=4, leak=-1, Bstar=-1, M=-0.5)
    n = names(TOP)
    ok = all(abs(p[k] - want[k]) < 1e-9 for k in want) and near(n["sigma"], 2.568e53, 3e-3) \
        and near(n["Bstar"] * TOP, 6.026e18, 3e-3) and near(n["M"], 10.5, 0.01)
    r.append(("r1", ok, "eleven names, one number: powers of l " + ", ".join("%s %+.3g" % (k, p[k]) for k in want)))
    a, b, c, d = counts()
    ok = [x.free() for x in (a, b, c, d)] == [1, 2, 3, 4] and not any(x.fixed("l") for x in (a, b, c, d))
    r.append(("r2", ok, "left open: five dims %d; eight %d; plane's maker %d; light field %d"
              % tuple(x.free() for x in (a, b, c, d))))
    s = sayings()
    ok = s["base"] == (2, False) and s["811 full wave"] == (2, False) and s["814 one beat"] == (2, False) \
        and s["380+641+811 one scale"] == (1, False) and s["and 606 a bit"] == (0, True) \
        and s["606 wave"] == (2, False) and s["606 wave, colour seen"][1]
    r.append(("r3", ok, "sayings (left open, l fixed): "
              + "; ".join("%s %d %s" % (k, v[0], v[1]) for k, v in s.items())))
    o = others()
    ok = o["ratios"] == (1, 1, False) and o["own bend"][1] == 3 and not o["own bend"][2] \
        and o["one depth in metres"][1:] == (0, True) and o["the strongest"][1:] == (0, True)
    r.append(("r4", ok, "others: " + "; ".join("%s %d>%d %s" % (k, *v) for k, v in o.items())))
    x, y = bit()
    q = quantum()
    ok = near(x, y, 1e-12) and near(x / LP, 1.6651, 1e-3) and near(q, 117.3e-6, 2e-3) and q > TOP95
    xm = (TOP / LDE) ** 4
    r.append(("r5", ok, "a pixel as one bit: %.3g m (plane and bulk alike); as half a wave's energy: %.4g m, %.1f x the "
              "top; a pixel may hold %.2g hbar c/l at most (%.2g at 95)" % (x, q, q / TOP, xm, (TOP95 / LDE) ** 4)))
    v = [bond(l) for l in (1e-12, FOOT, TOP, 1.0)]
    r.append(("r6", max(v) / min(v) - 1 < 1e-9 and near(v[0], 3 * LN2 / PI, 1e-9),
              "push in a pixel for each bit on its face: %.4f hbar c/l at every l (3 ln2/pi)" % v[1]))
    l, M = foot()
    hi = 5.8e6                                                   # GeV, READ 659, the heaviest at the foot
    ok = near(l, FOOT, 2e-3) and near(M, 1.11e6, 0.02) and M < EI / 1e4 and hi < EI / 5e3 and thin_until() < 1e-18
    r.append(("r7", ok, "foot %.4g m; there our plane's own mass is %.3g GeV, %.0f x under the %.3g GeV its sum runs to "
              "(%.0f x at the heaviest); thin enough only for l under %.2g m"
              % (l, M, EI / M, EI, EI / hi, thin_until())))
    m = [miss(l, s) for l in (FOOT, TOP) for s in (1.533, 6)]
    ok = near(m[0], 5.5e-35, 0.03) and near(m[3], 2.1e-39, 0.03)
    r.append(("r8", ok, "what three walls leave of the pull: %.2g to %.2g; %.2g to %.2g" % tuple(m)))
    a5 = 1.533 * (LP ** 2 * FOOT) ** (1 / 3)
    g = strongest(FOOT, a5)
    ok = near(room(1, 1), 2 / 15, 1e-3) and near(g / (FOOT / a5), 9 / 16, 1e-3)
    r.append(("r9", ok, "strongest universe over ours: %.4f l/a = %.2g (foot, a = 1.53 l5)" % (g * a5 / FOOT, g)))
    xr = GEVM * 2 * PI / 1e-5
    lhc = GEVM * 2 * PI / 1e3 * (1e12 if MUT.get("ray") else 1)
    r.append(("r10", xr < FOOT and lhc < FOOT, "a 10 keV ray is %.2g m long, 1 TeV %.2g m: both under every l of the "
              "window" % (xr, lhc)))
    r.append(("r11", near(note(TOP), 0.62e-3, 0.02) and near(note(FOOT), 78e-3, 0.02),
              "the note: %.2f mHz at the top, %.0f at the foot" % (note(TOP) * 1e3, note(FOOT) * 1e3)))
    w = [whole(2, 1.533, 1), whole(2, 1.5, 10), whole(2, 6, .1), whole(3, 1.533, 1)]
    ok = near(w[0], 3.6e-16, 0.05) and near(w[1], 1.1e-17, 0.1) and near(w[2], 8.8e-14, 0.1) and w[3] < 1e-30
    r.append(("r12", ok, "two whole pixels (640): %.2g m, %.1g to %.1g; three: %.1g m" % tuple(w)))
    bl = blends()
    hit = [str(b[0]) for b in bl if b[2]]
    sixth = LP ** (1 / 6) * LDE ** (5 / 6)
    lo, hi_ = (math.log(LDE / x) / math.log(LDE / LP) for x in (TOP, FOOT))
    ok = near(sixth, 6.65e-10, 5e-3) and len(hit) == 7 and near(lo, 0.0299, 0.01) and near(hi_, 0.1666, 0.002)
    r.append(("r13", ok, "blends l_P^p L^(1-p): window is p %.4f to %.4f; %d of %d plain ones hit (%s); 1/6 gives %.4g m"
              % (lo, hi_, len(hit), len(bl), " ".join(hit), sixth)))
    s1 = one_scale()
    l_end = math.sqrt(15 / (2 * s1 ** 3)) * LP
    ok = near(s1, 1.5325, 1e-3) and near(l_end / LP, 1.443, 2e-3)
    r.append(("r14", ok, "one scale for the bulk: a = %.4f l5; and if its own beat were ours too, l = %.3f l_P"
              % (s1, l_end / LP)))
    cr = LP * math.sqrt(2 * LN2 * 2.5e28 / PI ** 2) * (1e9 if MUT.get("cross") else 1)
    r.append(("r15", near(cr, 9.58e-22, 0.01) and cr < FOOT / 1e11,
              "a body's hole (2.5e28 bits) stays narrower than l down to %.2g m" % cr))
    gl = [7.5 * (FOOT / l) ** (1 / 3 if MUT.get("glow") else 2 / 3) for l in (TOP, 1e-8, 1.21e-7)]
    ok = near(gl[0], 0.0119, 0.03) and near(gl[1], 1.23, 0.02) and near(gl[2], 0.234, 0.02)
    r.append(("r16", ok, "l of 10; 121 nm: an old hole's glow breaks off at %.2f; %.2f GeV (law of OLDHOLES-887), the "
              "note is %.0f; %.1f mHz" % (gl[1], gl[2], note(1e-8) * 1e3, note(1.21e-7) * 1e3)))
    return r


MUTANTS = ("push", "extra_eq", "wave_new", "metre", "bit", "half", "bond", "heavy", "walls", "room", "ray", "note",
           "share", "blend", "scale", "cross", "glow")


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for m in MUTANTS:
            MUT.clear()
            MUT[m] = True
            try:
                got = [k for k, ok, _ in checks() if not ok]
            except (ZeroDivisionError, ValueError, OverflowError) as e:
                got = [type(e).__name__]
            bad += not got
            print("%-9s %s" % (m, "caught by " + " ".join(got) if got else "MISSED"))
        print("mutants: %d of %d caught" % (len(MUTANTS) - bad, len(MUTANTS)))
        return bad
    r = checks()
    for k, ok, t in r:
        print("%-4s %s  %s" % (k, "ok " if ok else "BAD", t))
    bad = sum(not ok for _, ok, _ in r)
    print("checks: %d of %d" % (len(r) - bad, len(r)))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
