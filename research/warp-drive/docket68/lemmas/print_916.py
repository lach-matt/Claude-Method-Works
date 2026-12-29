#!/usr/bin/env python3
"""print_916: numbers taken from print, and three sums of our own, redone with own code (item 916, print).
Stdlib only.  python3 print_916.py [--selftest | --mutants].  Units l = hbar = c = 1 unless said (then G = 1 too).
READ = the number stands in the work named; OWN = not in print as far as this page looked, by hand, powers only."""
import sys, math, random
from fractions import Fraction as F

HB, C, G4, LP = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.616255e-35    # CODATA 2022
random.seed(916)
Q = {}                                   # the mutant switch: Q[name] = True breaks that check's own step


def solve3(rows, rhs):
    """exact 3 x 3 solve; None if the three rows aren't independent"""
    a = [[F(x) for x in r] + [F(b)] for r, b in zip(rows, rhs)]
    for i in range(3):
        p = next((k for k in range(i, 3) if a[k][i] != 0), None)
        if p is None:
            return None
        a[i], a[p] = a[p], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for k in range(3):
            if k != i:
                a[k] = [x - a[k][i] * y for x, y in zip(a[k], a[i])]
    return [r[3] for r in a]


def dims(D):                             # (length, mass, time)
    return {'G': (D - 1, -1, -2), 'h': (2, 1, -1), 'c': (1, 0, -1), 'l': (1, 0, 0), 'G/c4': (D - 5, -1, 2)}


def powers(target, basis, D):
    d = dims(D)
    return solve3([[d[b][i] for b in basis] for i in range(3)], d[target])


def p1():
    """READ (Haug 2017 eq 5, D = 4; extract: Sheykin, Manida 2020 eq 7, any D): c = (G h / l^(D-2))^(1/3), the only
    way"""
    for D in (4, 5, 8):
        want = [F(1, 3), F(1, 3), -F(D - (3 if Q.get('p1') else 2), 3)]
        if powers('c', ('G', 'h', 'l'), D) != want:
            return False
    return True


def p2():
    """the coupling's power of h in the three bases, any D (for (c, l, h): Haug 2024 eq 4, extract; Padmanabhan 2009
    eq 9, READ)"""
    for D in (4, 5, 8):
        a = powers('G/c4', ('c', 'G', 'h'), D)[2]
        b = powers('G/c4', ('c', 'l', 'h'), D)
        g = powers('G/c4', ('G', 'l', 'h'), D)
        if a != 0 or b != [-1, D - 2, -1]:
            return False
        if g != [-F(1, 3), F(4 * (D - 2), 3), -F(1 if Q.get('p2') else 4, 3)]:
            return False
    return True


def p3():
    """READ (Haug 2017, eq 5 and 6): the number comes out, and it would for any c put in: a circle"""
    ok = abs((G4 * HB) ** (1 / 3) / LP ** (2 / 3) / C - 1) < 1e-5
    for c in (1.0, 12345.6, 7e11):
        l = math.sqrt(G4 * HB / c ** 3)
        back = (G4 * HB) ** (1 / 3) / (LP if Q.get('p3') else l) ** (2 / 3)
        ok = ok and abs(back / c - 1) < 1e-12
    return ok


def root(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
    return (a + b) / 2


def p4():
    """READ (Klinkhamer 2010 eq 10m to 10r; Sahlmann 2010 eq 2.10 to 2.12): grain against Planck length"""
    k = 2 if Q.get('p4') else 4
    f1 = lambda d: math.log(d) - d / k
    up = root(f1, 4.0, 20.0)
    dn = root(f1, 1.01, 4.0)
    sa = root(lambda d: math.log(d + 1) - d * d / (4 * (d + 1)), 3.0, 30.0)
    l2 = HB * 6.6743e-11 / C ** 3
    ok = abs(up - 8.613169456) < 2e-9 and abs(dn - 1.429611825) < 2e-9 and abs(sa - 10.7811) < 1e-4
    ok = ok and abs(up * l2 / 2.2498e-69 - 1) < 1e-4 and abs(dn * l2 / 3.7343e-70 - 1) < 1e-4
    # f = 1/(average count per atom) = l_P^2/l^2; d there: l^2 = l_P^2 d^2/(d+1)
    return ok and abs(sa * sa / (sa + 1) * l2 / 2.5773e-69 - 1) < 1e-4


def p5():
    """READ (Jacobson 2015 eq 26, 27): 2 pi/(h eta) = 8 pi G; with eta = 1/(4 l^(D-2)) that is our identity"""
    for D in (4, 5, 8):
        l = 0.37
        eta = 1 / ((2 if Q.get('p5') else 4) * l ** (D - 2))
        G = C ** 3 / (4 * HB * eta)
        if abs(G * HB / C ** 3 / l ** (D - 2) - 1) > 1e-12 or abs(2 * math.pi * C ** 3 / (HB * eta) / (8 * math.pi
            * G) - 1) > 1e-12:
            return False
        if abs(C ** 3 / (4 * HB * (eta / 1000)) / G - 1000) > 1e-9:   # less sharing, more G
            return False
    return True


def p6():
    """READ in D = 4 (Calmet, Graesser, Hsu 2004 eq 1), OWN in any D: smallest ball = l of that D"""
    for D in (4, 5, 8):
        hole = lambda E: (E / (8 if Q.get('p6') else 1)) ** (1 / (D - 3))
        best = min(max(1 / E, hole(E)) for E in (math.exp(i / 1000) for i in range(-6000, 6001)))
        if abs(best - 1) > 2e-3:
            return False
    return True


def p7():
    """READ in D = 4 (same, eq 5 to 7): place read twice, t > R, no hole: floor 0.71 l.  OWN: above four, no floor"""
    def floor(D, R):
        M = R if Q.get('p7') else R ** (D - 3)
        return math.sqrt(R / (2 * M))
    ok = all(abs(floor(4, R) - 1 / math.sqrt(2)) < 1e-12 for R in (1, 10, 1e6))
    ok = ok and abs(floor(5, 100.) - 0.1 / math.sqrt(2)) < 1e-12 and abs(floor(8, 10.) - 0.01 / math.sqrt(2)) < 1e-12
    return ok


def p8():
    """OWN, powers only: shape read by the push of a body (mass m, place open by X) in a patch R.
    reading 1/(m X); if gravity answers the body as it is, disturbance (m/R^(D-3)) (X/R).
    Product R^(2-D) whatever m, X; sum >= 2 R^((2-D)/2).  If gravity follows the mean: only no-hole, >= R^(2-D);
    for D = 4 that is READ (Garay 1995, V A: dg l^2 >= l_P^2)."""
    for D in (4, 5, 8):
        for _ in range(400):
            R, m, X = (F(random.randint(1, 400), random.randint(1, 40)) for _ in range(3))
            read = 1 / (m * X)
            dist = m / R ** (D - 3) * (1 if Q.get('p8') else X / R)
            if read * dist != 1 / R ** (D - 2):
                return False
            if (read + dist) ** 2 < 4 / R ** (D - 2):
                return False
            R = 1 + R
            mm, XX = min(m, R ** (D - 3)), min(X, R)
            if 1 / (mm * XX) < 1 / R ** (D - 2):
                return False
    return True


def p9():
    """READ in D = 4 (Hu, Verdaguer 2008, 6.4.3 and after 6.77): pairs l^4/r^4 (plain, driven) and l^2/r^2 (own);
    OWN in any D: driven (l/R)^(D-2), own (l/R)^((D-2)/2): the first is the second squared"""
    for D in (4, 5, 8):
        driven = F(D - (4 if Q.get('p9') else 2))     # G/c^4 x (h c/R^D) x R^2, G = l^(D-2)
        own = F(D - 2, 2)                              # weight R^(D-2) h^2/l^(D-2) = one quantum
        if driven != 2 * own:
            return False
    ok = 2 * F(4 - 2) == 4 and 2 * F(4 - 2, 2) == 2 and F(8 - 2, 2) == 3
    return ok and abs(LP - 1.6e-35) < 1e-36 and abs(LP ** 2 / 2.6e-70 - 1) < 0.01


def p10():
    """Extract (Brendle, Hung 2025, Def 1.1; N = 3 to 7 ways of space): the least-energy shape redone, and OWN check that
    with -b^2 dt^2 it is a world at rest that obeys Einstein's law with a constant, up to N + 1 = 8 directions"""
    for N in range(3, 8):
        e = (1 if Q.get('p10') else 2) / N
        A = lambda x: x + (e - 1) * math.log(1 + math.exp(-N * x) / 4) + math.log(1 - math.exp(-N * x) / 4)
        B = lambda x: x + e * math.log(1 + math.exp(-N * x) / 4)
        d1 = lambda f, x, s=1e-3: (f(x - 2 * s) - 8 * f(x - s) + 8 * f(x + s) - f(x + 2 * s)) / (12 * s)
        d2 = lambda f, x, s=1e-3: (-f(x - 2 * s) + 16 * f(x - s) - 30 * f(x) + 16 * f(x + s) - f(x + 2 * s)) / (12
            * s * s)
        for x in (0.1, 0.4, 1.0):
            a1, a2, b1, b2 = d1(A, x), d2(A, x), d1(B, x), d2(B, x)
            R = -2 * (a2 + a1 * a1 + (N - 2) * (b2 + b1 * b1) + (N - 2) * a1 * b1 + (N - 2) * (N - 3) / 2 * b1 * b1)
            tr = a1 + (N - 1) * b1
            ric = (-(a2 + a1 * tr), -(b2 + b1 * tr), -(a2 + a1 * a1 + (N - 1) * (b2 + b1 * b1)))
            if abs(R + N * (N - 1)) > 1e-5 or any(abs(r + N) > 1e-5 for r in ric):
                return False
    return True


def p11():
    """READ (Hansen and others 2021 eq 3.4): c -> 0 leaves pushes only, K_ij K^ij - K^2.  OWN step: every term has the
    push twice, so any shape without push obeys it: in that limit every shape may lie"""
    n = 7
    h = [F(random.randint(1, 9)) for _ in range(n)]
    def weight(K, bend=0):
        up = [[K[i][j] / h[i] for j in range(n)] for i in range(n)]
        t = sum(up[i][i] for i in range(n))
        return sum(up[i][j] * up[j][i] for i in range(n) for j in range(n)) - t * t + bend
    K = [[F(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            K[i][j] = K[j][i] = F(random.randint(-9, 9))
    s = F(1, 1000)
    small = [[s * x for x in r] for r in K]
    zero = [[F(0)] * n for _ in range(n)]
    b = F(3) if Q.get('p11') else F(0)
    return weight(small, b) == s * s * weight(K) and weight(zero, b) == 0


CHECKS = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11]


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
        print("grain over Planck length: Klinkhamer %.3f, %.3f; Sahlmann %.3f" % (
            math.sqrt(8.613169456), math.sqrt(1.429611825), math.sqrt(2.5773e-69) / LP))
        print("our sky, patch of 1 m: own %.1e, driven %.1e" % (LP, LP ** 2))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
