#!/usr/bin/env python3
"""restprint_921: numbers and steps taken from print, redone with own code (item 921, print).
Stdlib only.  python3 restprint_921.py [--selftest | --mutants].  Units c = 1 unless said.
READ = the number or equation stands in the work named; OWN = not in print as far as this page looked."""
import sys, math, random
from fractions import Fraction as F

G, C, H, ME, U, EV = 6.67430e-11, 299792458.0, 6.62607015e-34, 9.1093837e-31, 1.66053907e-27, 1.602176634e-19
MPC, YR = 3.0856775814913673e22, 365.25 * 86400
random.seed(921)
Q = {}                                       # the mutant switch: Q[name] = True breaks that check's own step


def rnd(a=1, b=9):
    return F(random.randint(a, b), random.randint(1, 9))


def p01():
    """READ (Einstein, written 1932, eq 4, 4a, 5; 1917): a resting sky of one bend x = 1/P^2 full of dust.
    Along room: x = lam.  Along time: 3 x = lam + kr (kr = coupling x weight).  No constant: kr = 0.
    With it: lam = kr/2 = x, so P^2 = 2/kr (1917, 1931).  The print of 1933 has -lam and gets P^2 = 4/kr."""
    def rest(kr, sign=1):                    # solve x = lam, 3x = sign*lam + kr
        x = F(kr) / (3 - sign)
        return x
    kr = rnd()
    def dust(lam):                           # along room x = lam, along time kr = 3x - lam
        x = F(lam)
        return 3 * x - lam + (1 if Q.get('p01') else 0)
    return dust(0) == 0 and dust(rest(kr)) == kr and rest(kr) == kr / 2 and 1 / rest(kr) == 2 / kr \
        and 1 / rest(kr, -1) == 4 / kr


def p02():
    """READ (Einstein 1945, App. I, p. 122): "there is no solution for which G is constant".  Dust, no constant, bend z:
    3 (G'^2 + z)/G^2 = kr, 2 G G'' + G'^2 + z = 0, so G''/G = -kr/6 below nought for each z and each pace.
    READ (1931, note 2): at the turning point P = P0 the pace is nought and it still can't stay there"""
    for _ in range(200):
        g, kr, z = rnd(), rnd(), random.choice((-1, 0, 1))
        v2 = kr * g * g / 3 - z              # the pace squared, from the first equation
        acc = -(v2 + z) / (2 * g)
        if acc / g != -kr / (3 if Q.get('p02') else 6) or acc >= 0:
            return False
    p0 = rnd()                               # 1931: P'^2 = (P0 - P)/P, so 2 P'' = -P0/P^2; at P0: P'' = -1/(2 P0)
    return -p0 / (2 * p0 * p0) == -1 / (2 * p0)


def p03():
    """READ (Einstein, de Sitter 1932: 500 km/s/Mpc gives 4e-28 g/cm3; 1933: 2/(3h) "approximately 1e10 years";
    1945: h = 4.71e-28 /cm, kappa 1.86e-27 gives 3.5e-28): pace squared = energy, in his own numbers"""
    h = 5e5 / MPC
    rho = 3 * h * h / (8 * math.pi * G) * 1e-3           # g/cm^3
    age = 2 / (3 * h) / YR
    r45 = 3 * (4.71e-28) ** 2 / 1.86e-27
    ok = 4e-28 < rho < 5e-28 and abs(r45 / 3.5e-28 - 1) < 0.03
    return ok and abs(age / (1e10 if Q.get('p03') else 1.3e9) - 1) < 0.02        # his 1e10 is off; 1.3e9 is right


def p04():
    """READ (Barrow and others 2003, eq 15 to 17, 43, 44): ripples n = 2, 3.. have k^2 = n(n+2);
    growth 1 + (3 - k^2) s, s = sound^2: all still if s > 1/5; the even one (k = 0) always grows"""
    def grow(n, s):
        return 1 + (3 - n * (n + 2)) * s
    lim = F(1, 4 if Q.get('p04') else 5)
    ok = grow(2, lim) == 0 and all(grow(n, lim) < 0 for n in range(3, 40)) and grow(2, lim - F(1, 99)) > 0
    ok = ok and all(grow(0, F(i, 10)) > 0 for i in range(11))
    for i in range(11):                      # eq 43: 4 - (1-w)(Lam + 8 pi G rho) a^2 = 1 + 3w
        w = F(i, 10)
        lam, kr = (1 + 3 * w) / (1 + w), 2 / (1 + w)
        ok = ok and 4 - (1 - w) * (lam + kr) == 1 + 3 * w
    return ok and abs(math.sqrt(12) - 2 * math.sqrt(3)) < 1e-12


def p05():
    """OWN (rate READ: growth^2 = 4 pi G rho for dust, same, after eq 17): with our matter, and from a least motion
    1e-61"""
    rho = 0.315 * 3 * (67.4e3 / MPC) ** 2 / (8 * math.pi * G)
    efold = 1 / math.sqrt((8 if Q.get('p05') else 4) * math.pi * G * rho) / YR
    return abs(efold / 2.1e10 - 1) < 0.03 and abs(efold * math.log(1e61) / 3.0e12 - 1) < 0.03


def simpson(f, a, b, n=20000):
    s = (b - a) / n
    return s / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * s) for i in range(1, n)))


def p06():
    """READ (Mithani, Vilenkin 2011, eq 19 to 25): the sum under the hill, times lambda: closed form, and 1/6 at rest;
    3/(32 G^2 |Lam|) (2012, eq 13; 2014) is the same number"""
    def closed(g):
        lg = 0.0 if g == 1 else g / 4 * (g * g - 1) * math.log((g - 1) / (g + 1))
        return g * g / 2 + lg - 1 / 3
    for g in (1.0, 1.05, 1.3, 2.0, 5.0):
        end = g - math.sqrt(g * g - 1)
        # x = end (1 - u^2) takes the root's sharp end out
        f = lambda u: (lambda x: x * math.sqrt(max(1 - 2 * g * x + x * x, 0)))(end * (1 - u * u)) * 2 * end * u
        if abs(simpson(f, 0, 1) - closed(g)) > 1e-7:
            return False
    lam = F(16, 9)                           # x G^2 |Lam|
    return abs(closed(1.0) - 1 / 6) < 1e-15 and 1 / (6 * lam) == F(3, 16 if Q.get('p06') else 32)


def p07():
    """READ (Graham and others 2014, eq 4.6; Mithani, Vilenkin 2012, 3): what the way out does.  OWN: fields' least
    energy (n = 4) leaves the sum under the hill finite; only weight below nought with n of 6 or more makes it endless"""
    def under(n, lo):                        # sum from lo to 1 of a sqrt(1 + b/a^(n-2)), in log a
        f = lambda t: math.exp(2 * t) * math.sqrt(1 + 0.1 * math.exp(-(n - 2) * t))
        return simpson(f, math.log(lo), 0, 4000)
    four = under(6 if Q.get('p07') else 4, 1e-6) - under(4, 1e-3)
    six = under(6, 1e-6) - under(6, 1e-3)
    return four < 1e-3 and abs(six / (math.sqrt(0.1) * math.log(1e3)) - 1) < 1e-3


def p08():
    """READ (Carroll, Geddes, Hoffman, Wald 2002, eq 5, 53 to 56, 75 to 82): eight directions at rest: ours flat,
    two round
    twos, a constant and two fields.  It obeys the law, holds energy above nought, and dust in our sky kills it"""
    kf, kh = rnd(), rnd()
    n, k = (3, 2, 2), (F(0), kf, kh)
    rho = sum(F(a * (a - 1), 2) * b for a, b in zip(n, k))               # 8 pi G rho
    p = [(a - 1) * b - rho for a, b in zip(n, k)]                        # 8 pi G p_i
    lam, ff, hh = (kf + kh) / 2, kf / 2, kh / 2                          # the constant and the fields' energies
    fields = lam + ff + hh == rho and p[0] == -rho and p[1] == -lam + ff - hh and p[2] == -lam - ff + hh
    whole = 5 * rho + sum(a * b for a, b in zip(n, p))                   # (D-3) weight + all pushes: nought at rest
    dust = F(1, 7)
    clash = (rho + dust) + p[0] != (0 if not Q.get('p08') else dust)     # along our sky weight + push must be 2 K = 0
    return rho > 0 and fields and whole == 0 and clash


def p09():
    """READ (Cline, Firouzjahi 2001, eq 6): law along our sky less law along time, five directions, is a pure
    slope; it is
    the board's sum (CHECK-HISLAW-916, 1).  Exact, on random numbers for h, a and their slopes"""
    for _ in range(300):
        h, h1, h2, a, a1, a2 = (rnd() * random.choice((1, -1)) for _ in range(6))
        a, k = abs(a), random.choice((-1, 0, 1))
        A1 = -a1 / a
        A2 = -a2 / a + (a1 / a) ** 2
        w = h1 + h * A1
        w1 = h2 + h1 * A1 + h * A2
        printed = w1 - F(3, 2) * A1 * w + 4 * k / a
        # own: 2 (R^i_i - R^t_t) = a^(-3/2) d/dr [ a^(5/2) (h/a)' ] + 4 k/a
        q1 = h1 / a - h * a1 / a ** 2
        q2 = h2 / a - 2 * h1 * a1 / a ** 2 - h * a2 / a ** 2 + 2 * h * a1 ** 2 / a ** 3
        own = F(3 if Q.get('p09') else 5, 2) * a1 * q1 + a * q2 + 4 * k / a
        if printed != own:
            return False
    return True


def p10():
    """READ (Gibbons, Kallosh, Linde 2000, eq 2.22, 3.1, 3.2): the two flat sheets of 1999: strengths add to nought, and
    the constant is -k times the strength at the bend's top.  Checked in the sums for n = 0, 1, 2, 3, 4"""
    k, L, s1 = 0.7, 1.9, 1.3
    s2, V = -s1, -k * s1
    for n in range(5):
        m = 1.0 if n == 0 else math.exp(-n * k * L)
        slab = 2 * L if n == 0 else 2 * (1 - m) / (n * k)
        tot = 2 * n * V * slab + 4 * (s1 + (s2 * 1.01 if Q.get('p10') else s2) * m)
        if abs(tot) > 1e-12:
            return False
    return True


def p11():
    """READ (Einstein 1939): no round path nearer than (2 + sqrt 3) x mu/2; the least energy at 6.7 x mu/2, pace 0.65"""
    R = lambda x: x / 2 * (1 + 1 / x) ** 2                               # usual radius over mu, x = r/(mu/2)
    ring = abs(R(2 + math.sqrt(3)) - (2 if Q.get('p11') else 3)) < 1e-12  # light's own ring
    v = math.sqrt(1 / (R(6.7) - 2))
    return ring and abs(v - 0.65) < 0.01


def p12():
    """READ (Yang and others 2018): 32 + 36 + 23 + 9 in 100.  OWN from its eq 1, 2: with the masses' part b the swinging
    part (quarks' and glue's together) is 3/4 (1 - b), whoever draws the line; only the split hangs on the scheme"""
    b = F(9, 100)
    anomaly, motion = (1 - b) / 4, 1 - b - (1 - b) / 4
    return 32 + 36 + 23 + 9 == 100 and motion == F(3, 4) * (1 - b) and abs(float(anomaly) - 0.23) < 0.005 and \
        abs(float(motion) - (0.60 if Q.get('p12') else 0.68)) < 0.005


def p13():
    """READ (Wolf and others 2010: 3.0e25 Hz as printed for caesium), OWN for the electron: rounds a second, and as
    an angle"""
    cs = 132.905 * U * C * C / H
    e = ME * C * C / H
    return abs(cs / 3.0e25 - 1) < 0.08 and abs(e / 1.2356e20 - 1) < 1e-4 and \
        abs(e * (1 if Q.get('p13') else 2 * math.pi) / 7.763e20 - 1) < 1e-3


def first_zero(n, p):
    """u'' + (n-1) u'/r = -u^p, u(0) = 1: where it gets to nought"""
    s, r, u, v = 1e-3, 1e-6, 1.0, 0.0
    f = lambda r, u, v: (v, -(n - 1) * v / r - max(u, 0.0) ** p)
    while u > 0 and r < 500:
        a = f(r, u, v); b = f(r + s / 2, u + s / 2 * a[0], v + s / 2 * a[1])
        c = f(r + s / 2, u + s / 2 * b[0], v + s / 2 * b[1]); d = f(r + s, u + s * c[0], v + s * c[1])
        u0, u = u, u + s / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        v += s / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1]); r += s
    return r - s * (-u) / (u0 - u) if u <= 0 else None


def p14():
    """READ (Lemos, Zanchin 2008, eq 37): dust held by charge alone, d directions: bend of U = -rho U^((d-1)/(d-3)).
    OWN: that power is n/(n-2), just where no filling of an endless room exists (print, extract); evenly filled, the
    shape ends: at 6.897 for our four (the textbook number), and at a finite place for the eight"""
    ok = all(F(d - 1, d - 3) == F(d - 1, (d - 1) - 2) for d in range(4, 12))
    z4, z8 = first_zero(3, 5.5 if Q.get('p14') else 3.0), first_zero(7, 7 / 5)
    return ok and z4 is not None and abs(z4 - 6.89685) < 1e-3 and z8 is not None and 3 < z8 < 30


def p15():
    """READ (Klein 1918, 7, eq 29, 33): the pull's own energy in the resting sky: nought by Einstein's count,
    twice the matter's by Klein's: K/2 + lam = 4/R^2, coupling x weight = 2/R^2"""
    ein = simpson(lambda t: math.cos(2 * t), 0, math.pi)
    R2 = rnd()
    K, lam, kr = 6 / R2, 1 / R2, 2 / R2
    return abs(ein) < 1e-12 and K / 2 + lam == (1 if Q.get('p15') else 2) * kr


def p16():
    """READ (Buchert 2005, eq 31, 32): a closed sky whose size rests on the mean, no constant: what pays is the unrest
    inside, Q = 4 pi G rho, and bend 12 pi G rho.  From his mean laws, with pace and change of pace nought"""
    r = rnd()                                # 4 pi G rho
    q = r                                    # 3 a''/a = -r + q = 0
    bend = 4 * r - q if not Q.get('p16') else 4 * r + q      # 3 (a'/a)^2 = 2 r - (bend + q)/2 = 0
    return bend == 3 * r and 2 * r - (bend + q) / 2 == 0


def p17():
    """DEDUCED from his law (known): what weighs, S = [(D-3) weight + sum of pushes - 2 lam] / (D-2), coupling 1.
    Dust and light > 0; a constant above nought < 0, below nought > 0; a sheet with n thin ways weighs (n-2)/(D-2)"""
    def S(D, rho, pushes, lam=0):
        return (F(D - 3) * rho + sum(pushes) - 2 * F(lam)) / (D - 2)
    for D in range(4, 12):
        r = rnd()
        ok = S(D, r, [0]) > 0 and S(D, r, [r / (D - 1)] * (D - 1)) == r and S(D, 0, [0], 1) < 0 < S(D, 0, [0], -1)
        for n in range(1, D - 1):            # tension r along D-1-n ways of room, none across the n thin ways
            ok = ok and S(D, r, [-r] * (D - 1 - n)) == r * (n - (1 if Q.get('p17') else 2)) / (D - 2)
        if not ok:
            return False
    return True


def p18():
    """READ (Garfinkle, Harris 1995, Th. 6; four directions): the least S within reach r is at most 3 pi^2/(4 r^2).
    Melvin's bundle: S = b^2/F^4, F = 1 + (b r/2)^2 (redone from the clock rate); it obeys the bound at each r"""
    b, h = 0.7, 1e-4
    f = lambda x: 1 + (b * x / 2) ** 2       # the clock rate; room is F^2 (dx^2 + dz^2) + x^2 dphi^2 / F^2
    flux = lambda y: y * (f(y + h) - f(y - h)) / (2 * h) / f(y)
    for x in (0.3, 1.0, 2.7, 6.0):           # S = (bend of the clock rate) / (clock rate)
        s = (flux(x + h) - flux(x - h)) / (2 * h) / (f(x) * x) / f(x)
        if abs(s / (b * b / f(x) ** (3 if Q.get('p18') else 4)) - 1) > 1e-4:
            return False
    return all(b * b / f(r) ** 4 <= 3 * math.pi ** 2 / (4 * r * r) for r in [0.01 * k for k in range(1, 5000)])


def p19():
    """READ (Bertotti 1959; 2604.19168, eq 6.4 to 6.7): even field q, line's bend K = lam - q, ball 1/r^2 = lam + q.
    lam = 0: K = -q, S = q, light is at the end within pi/2.  K = 0: lam = q = 1/(2 r^2), and S = 0"""
    q = rnd()
    S = lambda lam: (q + (-q + q + q)) / 2 - lam         # weight q, pushes -q along the line, q and q round the ball
    lam = q * (2 if Q.get('p19') else 1)                 # the choice that makes the line straight
    n = 1000                                             # light's time to the end: int 0..oo dx/(1+x^2) = 2 int 0..1
    g = lambda x: 1 / (1 + x * x)
    t = 2 * sum(g(i / n) + 4 * g((i + .5) / n) + g((i + 1) / n) for i in range(n)) / (6 * n)
    return S(0) == q and lam - q == 0 and S(lam) == 0 and lam + q == 2 * lam and abs(t - math.pi / 2) < 1e-9


def p20():
    """OWN: p19's straight line, its ball let free: b b'^2 + V(b) = const, V = b - lam b^3/3 + w/(2 b), w = 2 lam b0^4.
    At b0^2 = 1/(2 lam) V has slope nought, bend nought, third slope -8 lam: no valley; the least even shake runs off"""
    lam, b0 = F(1, 2), F(1)
    w = 2 * lam * b0 ** 4
    v1 = 1 - lam * b0 ** 2 - w / (2 * b0 ** 2)
    v2 = -2 * lam * b0 + w / b0 ** 3
    v3 = -2 * lam - 3 * w / b0 ** 4
    b, v, dt = 1.0, 1e-3, 1e-3               # run it: 2 b''/b + (b'^2 + 1)/b^2 = lam + w/(2 b^4)
    for _ in range(200000):
        v += b / 2 * (0.5 + 1 / (2 * b ** 4) - (1 + v * v) / (b * b)) * dt
        b += v * dt
        if b > 10:
            break
    return v1 == 0 and v2 == 0 and v3 == -(6 if Q.get('p20') else 8) * lam and b > 10


def p21():
    """READ (McVittie 1933; 0810.2712, eq 78): a lump in an even flat sky: weight = 3 H^2, push = -3 H^2 - 2 H' g(place).
    At rest (H = H' = 0) both are nought.  READ (Einstein, Straus 1945): the still ball's edge goes with the dust"""
    def fill(H, dH, g):
        return 3 * H * H, -3 * H * H - 2 * dH * g + (1 if Q.get('p21') else 0)
    m, rho0 = 2.0, 0.3                       # edge: m = (4 pi/3) weight x edge^3; in the dust's own marks it stays
    marks = [(m / (4 * math.pi / 3 * rho0 / x ** 3)) ** (1 / 3) / x for x in (1.0, 1.7, 5.0)]
    return fill(0, 0, 1.3) == (0, 0) and max(marks) - min(marks) < 1e-12


def reach(rho):
    """p18's bound turned round: even dust of weight rho (kg/m3) at rest, no constant: it thins out within this reach"""
    s = 4 * math.pi * G * rho / (C * C)
    return math.pi * math.sqrt(3) / (2 * math.sqrt(s)) / (C * YR)


def p22():
    """ESTIMATE: matter as in our sky (2.6e-27 kg/m3), evenly spread, at rest, no constant: thins out within 6e10 ly"""
    return 5.5e10 < reach(2.6e-27 * (4 if Q.get('p22') else 1)) < 6.5e10


def p23():
    """READ (Gibbons, Wiltshire 1987, eq 3.7): D directions, no constant, our sky flat, a field at each place, at rest.
    Redone from its rulers: A = ln F/(D-3), C = ln(x/F), F = 1 + k x^2; field weight w = w0 F^(-2n/(n-1)), n = D - 2.
    OWN: weight + push along our sky is nought there; what weighs is 2 w/n > 0 and thins out with x"""
    h = 1e-3
    for D in range(4, 12):
        n, k = D - 2, 0.37
        w0 = 2 * n * k / (n - 1) * (2 if Q.get('p23') else 1)
        fF = lambda x: 1 + k * x * x
        A = lambda x: math.log(fF(x)) / (n - 1)
        Cc = lambda x: math.log(x / fF(x))
        d1 = lambda f, x: (f(x + h) - f(x - h)) / (2 * h)
        d2 = lambda f, x: (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)
        for x in (0.4, 1.1, 2.9):
            a1, a2, c1, c2, e = d1(A, x), d2(A, x), d1(Cc, x), d2(Cc, x), math.exp(-2 * A(x))
            flat = -e * (a2 + a1 * (n * a1 - a1 + c1))               # bend along our sky and the clock (mixed form)
            ring = -e * (c2 + c1 * (n * a1 - a1 + c1))
            out = -e * (n * a2 + c2 + c1 * c1 - a1 * c1)
            w = w0 * fF(x) ** (-2 * n / (n - 1))
            law = (-2 * w / n, 2 * (n - 1) * w / n, 2 * (n - 1) * w / n)
            if max(abs(p - q) for p, q in zip((flat, ring, out), law)) > 1e-5:
                return False
    return True


CHECKS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16,
          p17, p18, p19, p20, p21, p22, p23]


def main():
    bad = 0
    if '--mutants' in sys.argv:
        for f in CHECKS:
            Q.clear(); Q[f.__name__] = True
            caught = not f()
            bad += not caught
            print(f"{f.__name__:4} broken copy {'caught' if caught else 'NOT CAUGHT'}")
        print(f"{len(CHECKS) - bad} of {len(CHECKS)} broken copies caught")
    else:
        for f in CHECKS:
            ok = f(); bad += not ok
            print(f"{f.__name__:4} {'ok  ' if ok else 'FAIL'} {f.__doc__.splitlines()[0]}")
        print(f"{len(CHECKS) - bad} of {len(CHECKS)} checks hold")
        print("charge-held dust, evenly spread, ends at: %s" % ', '.join(
            "%d ways of room %.3f" % (n, first_zero(n, n / (n - 2))) for n in (3, 4, 7)))
        print("electron: %.4e rounds a second, %.4e as an angle" % (ME * C * C / H, 2 * math.pi * ME * C * C / H))
        h = 5e5 / MPC
        print("1932: %.2e g/cm3, 2/(3h) = %.2e years" % (3 * h * h / (8 * math.pi * G) * 1e-3, 2 / (3 * h) / YR))
        print("even dust like ours, at rest, no constant: thins out within %.2e light years" % reach(2.6e-27))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
