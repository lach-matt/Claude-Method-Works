#!/usr/bin/env python3
"""onelength_935.py -- items 935, 936: are the Planck length and l (ell) the same thing?  Own code, stdlib.
Units: SI, or our Planck length l_P = 1.  l5^3 = l_P^2 l (five directions); 638's shape: l_P^2 = 15 l8^6/(2 l a^3),
kappa^2 = 1/l^2 + 3/a^2; walls a = x l5, x = 1.53 to 6 (READ: ORIGIN-807, EDGES-845; the brief's "l8" is a slip).
  c01 the room of 638's shape, 2/15                   c02 unlike walls: our l, 5/27 of our gravity (exact)
  c03 two of the three lengths alike -> all alike     c04 nowhere one in the bulk as drawn (scan, unlike walls too)
  c05 one length can't slide while the grain is held  c06 the ladder: powers of D = l/l5
  c07 our plane's thickness against 660's figures     c08 kinds: l = 0.80 root(kinds) l_P; known kinds ask 10 l_P
  c09 bits in a pixel                                 c10 the bulk's bend, M1's count, five and eight directions
  c11 what the walls leave; the strongest universe    c12 the push's misfit; the same against the bulk's own scale
  c13 the 99 rows by k                                c14 which rows lean on MB, and MB's room
  c15 no README of the domain is at the small end     c16 a body's hole at the large end
  c17 57's length, and print's own Planck length      c18 a last flash and the l it leaves
  c19 the bulk's own two lengths made one             c20 how open l is to one look, for l = k l_P
  c21 where l = k l_P puts us, in pixels              c22 the map's depth in l
python3 onelength_935.py [--selftest | --mutants | --words | --lean | --table]
"""
import csv
import math
import os
import random
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.join(HERE, "..")
PAGE = os.path.join(HERE, "..", "ONELENGTH-935.md")
LEAN = os.path.join(HERE, "OneLength935.lean")
HB, C, G, EV = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.602176634e-19      # CODATA 2022
PI, LN2 = math.pi, math.log(2)
LP = math.sqrt(HB * G / C ** 3)
LOW, TOP = 0.667e-9, 10.607e-6
BODY, EXAMPLE, LEAST = 2.5e28, 2742570311524972, 7.12e9                          # bits (706; the example; scope C2)
RHO = 5.25e-10                                                                 # dark energy, J/m^3 (201)
SKY = 1.659e26                                                                 # m (WARPTHEOREM, 379)
X = (1.53, 6.0)
KS = (1.0, 2 * math.sqrt(LN2), 6.0, 22.4, 100.0)
MUT = set()


def near(a, b, tol=0.01):
    return abs(a / b - 1) < tol


# ---------------------------------------------------------------- 638's shape, l_P = 1
def l5(k):
    return k ** (1 / 3)


def D(k):
    """the depth in the bulk's five-direction grains; also how many times weaker gravity is than with no depth"""
    return k ** (2 / 3)


def l8(k, x):
    """from 1 = 15 l8^6/(2 k a^3), a = x l5"""
    return (2 * k * (x * l5(k)) ** 3 / (7 if "room" in MUT else 15)) ** (1 / 6)


def kap8(k, x):
    """kappa times a grain"""
    return l8(k, x) * math.sqrt(1 / k ** 2 + 3 / (x * l5(k)) ** 2)


def left(k, x):
    """what the walls leave: (1/l^2)/kappa^2"""
    y = D(k) / x
    return 1 / (1 + 3 * y * y)


def strongest(k, x):
    """the strongest universe of our bulk over ours: kappa^4 l a^3/16"""
    y = D(k) / x
    return 9 * y / 16 if "limit" in MUT else (1 + 3 * y * y) ** 2 / (16 * y ** 3)


def pixels(k, x):
    """our l in pixels of 2/kappa (SCALE-932)"""
    return k * kap8(k, x) / l8(k, x) / 2


def ratio(b):
    """l over the own Planck length, four bends b in 1/l8, b[0] our plane's: root(2/(15 l^-3 a^-1 a^-1 a^-1))"""
    return math.sqrt((2 / 15) / (b[0] ** 3 * b[1] * b[2] * b[3]))


def thick(k):
    """our plane's thickness by 660 at strength one: 1/M, 1/l = (8 pi l5^3/3) M^4"""
    return (3 / (8 * PI)) ** (-0.25) * k ** (0.25 if "thick" in MUT else 0.5)


def bend5(k):
    return 40 * k ** (-4 / 3 if "bend" in MUT else -8 / 3)


def bend8(kl):
    """2 D (D-1) for eight directions, as M1's 40 for five"""
    return (40 if "eight" in MUT else 2 * 8 * 7) * kl ** 4


def misfit(k):
    """dark energy over our push, 3 c^4/(4 pi G l^2)"""
    return RHO / (3 * C ** 7 / (4 * PI * HB * G ** 2 * k ** 2)) * (k if "misfit" in MUT else 1)


def bits(k):
    return k * k / (4 * LN2)


def kinds(k):
    return PI / 2 * k * k


# ---------------------------------------------------------------- the hole at the large end
def r0(n):
    return LP * math.sqrt(n * LN2 / PI)


def kg(n):
    return C * C * r0(n) / ((1 if "kg" in MUT else 2) * G)


def tev(n):
    return HB * C / (4 * PI * r0(n)) / EV / 1e12


def small_kg(n, ell):
    rh = (2 * n * LN2 / PI ** 2) ** (1 / 3) * (LP * LP * ell) ** (1 / 3)
    return 3 * PI * C * C * rh * rh / (8 * G * ell)


ALPHA = 108 * 108.75 / (491520 * PI)                                           # close_large L3


def life(n):
    return n * LN2 / (4 * PI) / (3 * ALPHA) * r0(n) / (2 * C)


def write(n):
    return 3 * n * LN2 / (32 * PI * ALPHA) * r0(n) / (2 * C)


def flash_ell(t_ev):
    """a hole seen glowing by the plain law at kT = t_ev is not narrower than 0.42 l (OLDHOLES-887's mark)"""
    return HB * C / (4 * PI * t_ev * EV) / 0.42


# ---------------------------------------------------------------- the register
def ends():
    with open(os.path.join(D68, "FLOOR-898.tsv"), encoding="utf-8") as f:
        return {r["row"]: r["end"] for r in csv.DictReader(f, delimiter="\t")}


def verdict(end, k):
    """stands / nobody / unworked for a README of the domain, with l = k l_P"""
    if end in ("every l", "no l", "definition"):
        return "stands"
    if end == "small end":
        return "nobody"
    if end == "middle":
        return "unworked"
    return "stands" if bend5(k) < (1 if "mark" in MUT else 0.0101) else "unworked"


def rows(k):
    out = {"stands": 0, "nobody": 0, "unworked": 0}
    for e in ends().values():
        out[verdict(e, k)] += 1
    return out


def leaners(root="MB"):
    """rows that rest on MB, by any chain (the register's table in WARPTHEOREM.md)"""
    dep, on = {}, False
    kind = ends()
    for line in open(os.path.join(D68, "WARPTHEOREM.md"), encoding="utf-8"):
        m = re.match(r"^\| ([A-Z]) \| (\S+) ", line)
        if m and m.group(2) in kind:
            c = [q.strip() for q in line.strip().strip("|").split(" | ")]
            dep.setdefault(m.group(2), set(c[3].split()))                      # the first, current table
    got, on = {root}, True
    while on:
        on = False
        for r, d in dep.items():
            if r not in got and d & got:
                got.add(r)
                on = "chain" not in MUT
    return len(dep), {r for r in got if kind[r] in ("large end", "both ends")}


# ---------------------------------------------------------------- the checks
def checks():
    r = []
    f = 2 ** 4 / (5 * 4 * 3 * (3 if "fact" in MUT else 2))
    # the same by a plain sum over s = z1/l + (z2 + z3 + z4)/a: integral s^3/3!/(1+s)^6 ds, times 2^4
    n, tot = 200000, 0.0
    for i in range(n):
        u = (i + 0.5) / n
        s = u / (1 - u)
        tot += s ** 3 / 6 / (1 + s) ** 6 / (1 - u) ** 2 / n
    r.append(("c01", near(f, 2 / 15, 1e-9) and near(16 * tot, f, 1e-6), "room of the shape %.6f l a^3" % f))
    b = (5, 1, 2 if "walls" in MUT else 1)
    r.append(("c02", sum(q * q for q in b) == 3 * 3 ** 2 and b[0] * b[1] * b[2] == 5 and near(math.sqrt(5 / 27), 0.43),
              "bends of the walls 5, 1, 1 for 3, 3, 3: the same pull and l, gravity 5/27, Planck length %.2f of ours"
              % math.sqrt(5 / 27)))
    p = 0.37
    alike = [abs((p * p * p) ** (1 / 3) - p), abs(p ** 3 / p ** 2 - p), abs(math.sqrt(p ** 3 / p) - p)]
    if "alike" in MUT:
        alike[0] = abs((p * p * p) ** (1 / 2) - p)
    r.append(("c03", max(alike) < 1e-12 and near((2 / 15) ** (1 / 6), 0.715, 0.002),
              "l_P = l -> l5 = both; l5 = l_P -> l; l5 = l -> l_P.  With the walls alike as well a grain is %.3f of it"
              % (2 / 15) ** (1 / 6)))
    rnd, best = random.Random(935), 9e9
    for _ in range(60000):
        v = [abs(rnd.gauss(0, 1)) + 1e-9 for _ in range(4)]
        s = math.sqrt(sum(q * q for q in v))
        best = min(best, ratio([q / s for q in v]))
    exact = math.sqrt(2 / 15 * 12 ** (1.5 if "scan" not in MUT else 1))
    klo, khi = math.sqrt(3) / (7.5 ** (1 / 6) * math.sqrt(X[0])), math.sqrt(3) / (7.5 ** (1 / 6) * math.sqrt(X[1]))
    meet = exact ** (1 / 3)
    r.append(("c04", exact <= best < 1.02 * exact and near(exact / klo ** 3, 2.35, 0.01)
              and near(exact / khi ** 3, 18.2, 0.01) and near(meet, 1.33, 0.002)
              and near((math.sqrt(3) / meet) ** 2 / 7.5 ** (1 / 3), 0.866, 0.003),
              "l over its own Planck length is at least %.3f/k^3 (scan %.3f); k = %.3f to %.3f: %.2f to %.1f; they "
              "meet only from k = %.2f, walls under %.2f l5" % (
                  exact, best, klo, khi, exact / klo ** 3, exact / khi ** 3, meet,
                  (math.sqrt(3) / meet) ** 2 / 7.5 ** (1 / 3))))
    g3 = 5.0                                                                   # the grain cubed, held
    slid = [(g3 * k * k) ** (1 / 3) for k in (1, 1)] if "slide" not in MUT else [1.0, 1.01]
    e = 0.01
    r.append(("c05", slid[0] == slid[1] and near((1 + e) ** -0.5 - 1, -0.005, 0.01),
              "l = k l_P with the grain held: l^3 = k^2 l5^3, one value.  As a pair: l 1 %% longer, l_P %.2f %% shorter"
              % (100 * (1 - (1 + e) ** -0.5))))
    k1, k2 = LOW / LP, TOP / LP
    pw = [math.log(h(k2) / h(k1)) / math.log(D(k2) / D(k1)) for h in
          (lambda k: k / l5(k), lambda k: thick(k) / l5(k), lambda k: 1 / l5(k), lambda k: 1 / k / l5(k))]
    r.append(("c06", all(abs(a - q) < 1e-9 for a, q in zip(pw, (1, 0.25, -0.5, -2))) and near(D(k1), 1.19e17)
              and near(D(k2), 7.55e19), "powers of D: l %.2f, thickness %.2f, l_P %.2f, l's partner %.2f; D = %.3g; %.3g"
              % (*pw, D(k1), D(k2))))
    m = [HB * C / (thick(k) * LP) / EV / 1e12 for k in (k1, k2)]
    r.append(("c07", near(m[0], 1100, 0.03) and near(m[1], 8.9, 0.02),
              "our plane's heavy field: %.0f TeV; %.1f TeV (660, 890: 1,100 at the old foot)" % tuple(m)))
    kn = 106.75
    r.append(("c08", near(1 / math.sqrt(PI / 2), 0.798, 0.001) and near(kinds(k1), 2.7e51, 0.01)
              and near(kinds(k2), 6.8e59, 0.01) and near(kn ** (0.5 if "kinds" not in MUT else 0.25), 10.3, 0.01),
              "l = %.2f root(kinds) l_P; ours %.1e; %.1e kinds; the %.0f known alone ask %.1f l_P" % (
                  1 / math.sqrt(PI / 2), kinds(k1), kinds(k2), kn, math.sqrt(kn))))
    want = (0.36, 1.0, 13, 181, 3607)
    bt = [bits(k) * (2 if "bits" in MUT else 1) for k in KS]
    r.append(("c09", all(near(a, q, 0.01) for a, q in zip(bt, want)) and near(bits(k2), 1.55e59, 0.01),
              "bits on a pixel's face: " + ", ".join("%.3g" % q for q in bt) + "; ours %.1e; %.1e" % (bits(k1),
                  bits(k2))))
    b5 = [bend5(k) for k in KS]
    r.append(("c10", near(b5[0], 40) and near(b5[1], 10.3) and near(b5[2], 0.337) and near(b5[3], 0.01, 0.01)
              and near(b5[4], 1.86e-4) and near(bend8(klo), 112, 0.01) and near(bend8(khi), 7.3, 0.01)
              and near((math.sqrt(3) * (112 / 0.01) ** 0.25) ** 2 / 7.5 ** (1 / 3), 162, 0.01),
              "bulk's bend over its Planck scale, five: " + ", ".join("%.2g" % q for q in b5)
              + "; eight, at every l: %.1f to %.0f; 1 %% needs walls of %.0f l5" % (
                  bend8(khi), bend8(klo), (math.sqrt(3) * (112 / 0.01) ** 0.25) ** 2 / 7.5 ** (1 / 3))))
    lf = [[left(k, x) for x in X] for k in KS]
    st = [[strongest(k, x) for x in X] for k in KS]
    r.append(("c11", near(lf[0][0], 0.438) and near(lf[0][1], 0.923) and near(lf[3][0], 0.0122) and near(lf[3][1], 0.16)
              and near(st[0][0], 1.17) and near(st[0][1], 15.8) and near(st[3][0], 2.99) and near(st[3][1], 1.06)
              and min(min(s) for s in st) >= 1 and near(strongest(k2, 1.53), 2.8e19, 0.01),
              "left: " + "; ".join("%.3g to %.3g" % tuple(q) for q in lf) + ".  strongest over ours: "
              + "; ".join("%.3g to %.3g" % tuple(sorted(q)) for q in st)))
    mf = [misfit(k) for k in KS]
    r.append(("c12", near(misfit(k1), 8.1e-72) and near(misfit(k2), 2.04e-63) and near(mf[0], 4.75e-123)
              and near(misfit(k2) / D(k2), 2.7e-83, 0.01) and near(misfit(k1) / D(k1), 6.8e-89, 0.01),
              "push's misfit: " + ", ".join("%.1e" % q for q in mf) + "; today %.1e; %.1e; against the bulk's own scale "
              "%.1e; %.1e, and %.1e at one length" % (misfit(k1), misfit(k2), misfit(k1) / D(k1), misfit(k2) / D(k2),
                                                      mf[0])))
    rw = [rows(k) for k in KS]
    r.append(("c13", [q["stands"] for q in rw] == [31, 31, 31, 70, 70] and [q["nobody"] for q in rw] == [28] * 5
              and [q["unworked"] for q in rw] == [40, 40, 40, 1, 1],
              "rows that stand %s, that speak of nobody %s, not worked %s" % tuple(
                  [q[w] for q in rw] for w in ("stands", "nobody", "unworked"))))
    cnt, ln = leaners()
    r.append(("c14", cnt == 99 and sorted(ln) == sorted("B3 B4d I3 E1u E2u E1x E2x CLOSE SETTLEa".split())
              and near(thick(22.4) / 22.4, 0.36, 0.01) and near((100 * thick(1)) ** 2 * LP, 4.7e-31, 0.01),
              "%d rows read; %d not of the small end lean on MB: %s; our plane's thickness over l: %s; MB has room of "
              "100 "
              "from %.1e l_P = %.1e m" % (cnt, len(ln), " ".join(sorted(ln)),
                  ", ".join("%.2g" % (thick(k) / k) for k in KS),
                                          (100 * thick(1)) ** 2, (100 * thick(1)) ** 2 * LP)))
    most = (100 / 0.1 ** -1.5) ** 2 * PI ** 2 / (2 * LN2)
    r.append(("c15", near(most, 71, 0.01) and r0(LEAST) / LP > (20 if "domain" not in MUT else 1000) * 100,
              "at l = 100 l_P a hole under l/10 holds %.0f bits at most; the least README is %.0f l_P wide, 20 l is "
              "2,000"
              % (most, r0(LEAST) / LP)))
    r.append(("c16", near(r0(BODY), 1.2e-21) and near(kg(BODY), 8.1e5, 0.01) and near(tev(BODY), 13.1, 0.01)
              and near(life(BODY), 0.121, 0.01) and near(write(BODY), 0.136, 0.01) and near(small_kg(BODY, LOW), 171)
              and near(small_kg(BODY, TOP), 6.8, 0.01) and near(kg(EXAMPLE), 0.268, 0.01),
              "a body: %.1e m, %.1e kg (now %.0f; %.1f), %.0f TeV, lives over %.2f s, written in %.2f s at least; the "
              "example %.2f kg" % (r0(BODY), kg(BODY), small_kg(BODY, LOW), small_kg(BODY, TOP), tev(BODY), life(BODY),
                                   write(BODY), kg(EXAMPLE))))
    rs = HB * C / ((2e18 if "rs" not in MUT else 2.4e19) * 1e9 * EV) / LP
    r.append(("c17", near(rs, 6.1) and near(math.sqrt(8 * PI), 5.01, 0.001),
              "57's length %.1f l_P; print's reduced Planck length %.2f l_P" % (rs, math.sqrt(8 * PI))))
    fl = flash_ell(1e13 if "flash" not in MUT else 1e12)
    r.append(("c18", near(fl, 3.7e-21, 0.02) and near(math.log10(TOP / fl), 15.5, 0.01)
              and near(math.log10(fl / LP), 14.4, 0.01),
              "a flash by the plain law to 10 TeV: l under %.1e m, %.1f powers of ten off the roof, %.1f over l_P"
              % (fl, math.log10(TOP / fl), math.log10(fl / LP))))
    one = 1.0 if "own" not in MUT else 1.33
    wall = (math.sqrt(3) / one) ** 2 / 7.5 ** (1 / 3)
    px = ratio([one / 2] * 4)
    r.append(("c19", near(wall, 1.53, 0.003) and near(px, 2.92, 0.002) and near(bits(px), 3.08, 0.01),
              "bulk's bend length = its grain: walls %.2f l5, pixel 2 grains, %.2f own Planck lengths, %.1f bits"
              % (wall, px, bits(px))))
    op = [0.17 / k * (6 if "open" in MUT else 1) for k in KS]
    r.append(("c20", near(op[0], 0.17) and near(op[1], 0.102, 0.01) and near(op[3], 0.0076, 0.01),
              "one look leaves l open by " + ", ".join("%.2g" % q for q in op) + " of itself (912's 0.17 l_P)"))
    px2 = [[pixels(k, x) for x in X] for k in KS]
    gr = [l8(1, x) ** 2 for x in X]
    r.append(("c21", near(px2[0][0], 0.755) and near(px2[0][1], 0.52) and near(px2[3][0], 4.53) and near(px2[3][1], 1.25)
              and near(pixels(k2, 1.53), 4.27e19, 0.02) and near(gr[0], 0.78) and near(gr[1], 3.07),
              "our l in pixels: " + "; ".join("%.2g to %.2g" % tuple(sorted(q)) for q in px2)
              + "; at one length gravity's wave fills %.1f to %.1f grains" % tuple(gr)))
    dp = [math.log(SKY / (k * LP)) / (2 if "depth" in MUT else 1) for k in (k1, k2, 1.0, 22.4)]
    r.append(("c22", near(dp[0], 81.5) and near(dp[1], 71.8) and near(dp[2], 140.5) and near(dp[3], 137.4),
              "the map is %.0f; %.0f l deep today, %.0f at one length, %.0f at 22.4" % tuple(dp)))
    return r


MUTANTS = {"fact": "c01", "walls": "c02", "alike": "c03", "scan": "c04", "slide": "c05", "thick": "c06", "kinds": "c08",
           "bits": "c09", "bend": "c10", "eight": "c10", "limit": "c11", "room": "c21", "misfit": "c12", "mark": "c13",
           "chain": "c14", "domain": "c15", "kg": "c16", "rs": "c17", "flash": "c18", "own": "c19", "open": "c20",
           "depth": "c22"}


def selftest(show=True):
    out = checks()
    for n, ok, t in out:
        if show:
            print(n, "ok " if ok else "BAD", t)
    bad = [n for n, ok, _ in out if not ok]
    if show:
        print("%d checks, %d bad" % (len(out), len(bad)))
    return bad


def mutants():
    missed = []
    for m, c in MUTANTS.items():
        MUT.clear()
        MUT.add(m)
        bad = selftest(False)
        if c not in bad:
            missed.append(m)
        print("%-8s breaks %s" % (m, " ".join(bad) or "NOTHING"))
    MUT.clear()
    print("%d broken copies, %d missed" % (len(MUTANTS), len(missed)))
    return missed


# ---------------------------------------------------------------- the page
def sci(v, d=1):
    s = "%.*e" % (d, v)
    a, b = s.split("e")
    a = a.rstrip("0").rstrip(".") if d else a
    return a + "e" + str(int(b))


def phrases():
    k1, k2 = LOW / LP, TOP / LP
    pc = lambda v: "%.2g" % v

    def two(h, k):
        v = [h(k, X[0] + (X[1] - X[0]) * i / 4500) for i in range(4501)]
        return pc(min(v)) + " to " + pc(max(v))
    return [
        "| the bulk's bend over its Planck scale (M1 allows 0.01) | " + " | ".join(
            "%.2g" % bend5(k) for k in KS) + " | " + sci(bend5(k1), 0) + "; " + sci(bend5(k2), 0) + " |",
        "| how deep, in grains of five (D) | " + " | ".join("%.2g" % D(k) for k in KS) + " | %s; %s |" % (
            sci(D(k1)), sci(D(k2))),
        "| what the walls leave of the pull | " + " | ".join(two(left, k) for k in KS),
        "| the strongest universe there can be, over ours | " + " | ".join(two(strongest, k) for k in KS),
        "| our push misses its fit by | " + " | ".join(sci(misfit(k), 0) for k in KS) + " | %s; %s |" % (
            sci(misfit(k1), 0), sci(misfit(k2), 0)),
        "| bits on a pixel's face | " + " | ".join("%.2g" % bits(k) if bits(k) < 100 else format(int(round(
            bits(k), -1 if bits(k) < 1000 else -2)), ",") for k in KS) + " | %s; %s |" % (
            sci(bits(k1), 0), sci(bits(k2), 0)),
        "open by %.0f in 100" % 17.0,
        "our ℓ %s pixels" % two(pixels, 1.0),
        "| rows: stand; speak of nobody; not worked | " + " | ".join(
            "%(stands)d; %(nobody)d; %(unworked)d" % rows(k) for k in KS),
        "%s m, %d tonnes" % (sci(r0(BODY)), round(kg(BODY) / 1e4) * 10),
        "now %.0f; %.1f kg" % (small_kg(BODY, LOW), small_kg(BODY, TOP)),
        "%.0f TeV" % tev(BODY),
        "%.2f s" % life(BODY),
        "%.2f s" % write(BODY),
        "%.2f kg" % kg(EXAMPLE),
        "%.1f Planck lengths" % (HB * C / (2e27 * EV) / LP),
        "%.1f of ours" % math.sqrt(8 * PI),
        sci(flash_ell(1e13)) + " m",
        "%s sets of kinds" % ("; ".join(sci(kinds(k)) for k in (k1, k2))),
        "%.0f Planck lengths" % math.sqrt(106.75),
        "%s; %s" % (sci(misfit(k1) / D(k1), 0), sci(misfit(k2) / D(k2), 0)),
        "%.0f ℓ deep" % math.log(SKY / LP),
        "%s m" % sci((100 * thick(1)) ** 2 * LP),
        "| **ℓ** | D | 1 | %s | %s |" % (sci(D(k1)), sci(D(k2))),
        "| our plane's thickness (660, strength one) | 1.7 D^¼ | 1.7 | %s | %s |" % (
            sci(thick(k1) / l5(k1)), sci(thick(k2) / l5(k2))),
        "| **our Planck length** | D^−½ | 1 | %s | %s |" % (sci(1 / l5(k1)), sci(1 / l5(k2))),
        "%.1f to %.1f grains" % tuple(l8(1, x) ** 2 for x in X), "7 to 112 times", "5/27", "walls of 162 l5",
            "Walls of 1.53 l5", "2.9 of its own Planck lengths, 3.1 bits",
    ]


FORBID = (r"bulk (is|lies|stays) (at rest|still|static|quiet|motionless)", r"static bulk", r"still bulk", r"empty bulk")


def words():
    t = open(PAGE, encoding="utf-8").read()
    flat = re.sub(r"\s+", " ", t)
    bad = [p for p in phrases() if re.sub(r"\s+", " ", p) not in flat]
    lines = t.rstrip("\n").split("\n")
    long_ = [i for i, l in enumerate(lines, 1) if len(l) > 121 and not l.startswith("|")]
    last = t[t.index("**For M, in plain words.**"):]
    n = len(last.split()) - 5
    f = [p for p in FORBID if re.search(p, t)]
    print("%d phrases from the sums, %d not on the page%s" % (len(phrases()), len(bad),
        "".join("\n  " + b for b in bad)))
    print("%d lines; too long: %s; words for M: %d; forbidden: %s" % (len(lines), long_, n, f))
    return bad or long_ or len(lines) > 175 or n > 150 or f


LEAN_BREAKS = (("(tie : p * p * l = g * g * g) (one", "(tie : p * p * l = g * g) (one"), ("(pos : 0 < k) (t1",
    "(pos : 0 ≤ k) (t1"), ("5 * 5 + 1 * 1 + 1 * 1 = 3 * (3 * 3)", "5 * 5 + 2 * 1 + "
               "1 * 1 = 3 * (3 * 3)"), ("q < p := by", "p < q := by"), ("12 * (u * w) ≤", "13 * (u * w) ≤"),
               ("n * n * n * n * n * n * u", "n * n * n * n * n * u"), ("5 * 1 * 1 < 3 * 3 * 3", "27 < 3 * 3 * 3"))


def lean():
    exe = "/root/sci/bin/lean/lean"
    src = open(LEAN, encoding="utf-8").read()

    def run(s, name):
        p = os.path.join(tempfile.gettempdir(), name)
        open(p, "w", encoding="utf-8").write(s)
        q = subprocess.run([exe, p], capture_output=True, text=True, timeout=50)
        os.remove(p)
        return q.returncode == 0 and "sorry" not in q.stdout and "error" not in q.stdout, q.stdout[:600]
    ok, msg = run(src, "OneLength935.lean")
    print("Lean:", "accepted" if ok else "REFUSED " + msg)
    kept = 0
    for i, (a, b) in enumerate(LEAN_BREAKS):
        if a not in src:
            print("break %d has no place" % i)
            kept += 1
            continue
        good, _ = run(src.replace(a, b, 1), "Broken%d.lean" % i)
        kept += good
    print("%d broken copies, %d wrongly accepted" % (len(LEAN_BREAKS), kept))
    return not ok or kept


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--table":
        print("\n".join(phrases()))
        sys.exit(0)
    sys.exit(1 if {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}[a]() else 0)
