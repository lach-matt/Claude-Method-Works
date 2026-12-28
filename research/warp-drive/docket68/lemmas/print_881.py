#!/usr/bin/env python3
"""PRINT-881: own sums that test what print says on c(n) as the other half. Stdlib only.
   python3 print_881.py            the numbers
   python3 print_881.py --selftest p1 to p9 must hold
   python3 print_881.py --mutants  nine broken copies, each must be caught"""
import math, random, sys

GAMMA = 410.7          # grains of old light per cm3 (recalled)
ETA = 6.1e-10          # atoms' cores per grain of light (recalled; READ hep-ph/0511213 eq. 4: 6e-10)
R_SKY = 1.4e10 * 3.0857e18   # cm, comoving radius of the visible sky (READ 2505.02807: 13.8 Gpc to the old light)
YP = 0.245             # helium by weight (recalled)

def p1(bad=False):
    "A closed line cuts every moment as often up as down, wherever its two halves lie (exact)."
    rnd = random.Random(1); ok = True
    for _ in range(300):
        t = [rnd.random() for _ in range(41)]
        if not bad: t.append(t[0])                       # closed; the broken copy leaves it open
        for cut in (0.21, 0.5, 0.83):
            up = sum(a < cut < b for a, b in zip(t, t[1:])); dn = sum(b < cut < a for a, b in zip(t, t[1:]))
            ok &= up == dn
    return ok, "closed lines: up = down at every cut"

def p2(bad=False):
    "With no charge over: (cores less light kinds) = neutrons less neutrinos left over (exact)."
    ok = True
    for p in range(6):
        for n in range(6):
            for nu in range(-5, 6):
                e = p + (1 if bad else 0)                # neutral: as many electrons as protons
                ok &= (p + n) - (e + nu) == n - nu
    return ok, "B - L = neutrons - net neutrinos"

def p3(bad=False):
    "Neutrinos left over that would bring our own kept count to nought, per grain of light and per neutrino."
    share = YP / 2 if not bad else YP * 50
    per_light = share * ETA
    per_nu = per_light / (3 * 3 / 11)
    return 6e-11 < per_light < 9e-11 and per_nu < 1e-9, \
        f"{share:.3f} neutrons a core; {per_light:.1e} per grain; {per_nu:.1e} per neutrino"

def p4(bad=False):
    "Warmth a twin beside us may have: extra kinds of neutrino = 7.45 x^4 (6.14 in READ hep-ph/0508233 eq. 35)."
    full = 3.044 + (8 / 7) * (11 / 4) ** (4 / 3)
    x = (0.107 / full) ** (0.25 if not bad else 0.5)
    return abs(full - 7.45) < 0.01 and 0.33 < x < 0.36, \
        f"as warm: {full:.2f} kinds; allowed warmth {x:.3f}; same number: {x**-3:.0f} times our cores a grain"

def sky():
    v = 4 / 3 * math.pi * R_SKY ** 3
    return v * GAMMA, v * GAMMA * ETA

def p5(bad=False):
    "Parting by blind chance alone: the surplus is the root of the number of pairs."
    light, cores = sky()
    got = math.sqrt(light) if not bad else light
    return got / cores < 1e-30, f"light {light:.1e}, cores {cores:.1e}; by chance {got:.1e}, short by {cores/got:.0e}"

def p6(bad=False):
    "Thinning of whatever went through the start by 60 folds of swelling."
    f = math.exp(3 * (60 if not bad else 5))
    return f > 1e78, f"e^180 = {f:.1e}"

def p7(bad=False):
    "Pieces kept and a sum of nought: two planes that trade pieces can't both end as matter (exact)."
    rnd = random.Random(7); ok = True
    for _ in range(200):
        a = [500, 500]; b = [500, 500]                   # [cores, opposites] here; there
        for _ in range(400):
            k = rnd.randrange(2); s, d = (a, b) if rnd.random() < .5 else (b, a)
            if s[k]: s[k] -= 1; d[k] += 1 if not bad else 2 * (k == 0)
            q = rnd.choice((a, b))
            if min(q): q[0] -= 1; q[1] -= 1              # a pair goes out
        ok &= (a[0] - a[1]) + (b[0] - b[1]) == 0
    return ok, "surplus here = - surplus there, always"

def p8(bad=False):
    "Sum of neutrinos' weights if the lightest has none (splittings recalled: 7.5e-5, 2.5e-3 eV2)."
    s, a = 7.5e-5, 2.5e-3
    no = math.sqrt(s) + math.sqrt(a + (s if not bad else 1e-2)); io = math.sqrt(a) + math.sqrt(a + s)
    return abs(no - 0.059) < 0.001 and io > 0.082, f"light order {no:.4f} eV, turned order {io:.4f} eV; most 0.082"

def p9(bad=False):
    "Most that 'the two numbers must match' can share: the bits of one number, against a README."
    _, cores = sky()
    bits = math.log2(cores) if not bad else cores
    return bits < 300, f"{bits:.0f} bits of 2.5e28"

ALL = [p1, p2, p3, p4, p5, p6, p7, p8, p9]
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        r = [not f(True)[0] for f in ALL]
        for f, c in zip(ALL, r): print(f.__name__, "caught" if c else "MISSED")
        sys.exit(0 if all(r) else 1)
    r = [f() for f in ALL]
    for f, (ok, s) in zip(ALL, r): print(f.__name__, "ok " if ok else "BAD", s)
    if "--selftest" in sys.argv: print(sum(o for o, _ in r), "of", len(r))
    sys.exit(0 if all(o for o, _ in r) else 1)
