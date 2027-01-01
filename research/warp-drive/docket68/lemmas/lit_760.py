#!/usr/bin/env python3
"""lit_760.py: item 760, literature. Checks the table LITERATURE-760.tsv and
  recomputes the sums of ours that LITERATURE-760.md sets beside print.

COMPUTED here: the round shake of a thin holder in five dimensions with lines through it (alike sides in closed form,
  unlike sides by finite differences); light's rings; the band of Q; the printed sums we lean on, done again.
READ (from print, see LITERATURE-760.tsv): 1411.5454 eq. 3.26 (window 1/2 < q < q_c), 2502.07848 eqs 19-24,
  1704.02747 p. 23
  (0.0785026 M_w), 1807.04726 p. 15 (binding), 2008.06618 (5e9 kg).
ASSUMED: general relativity in the space round the holder; an infinitely thin round holder with dp = eta dsigma; the same
  lines on both sides; nothing here tests shakes that are not round, or quantum laws.
Units: a = 1, m = M/a^2, Q = c/a^4, f = 1 - m/r^2 + Q/r^4. Steady (round shakes) means V'' > 0.
Run: python3 lit_760.py ; python3 lit_760.py --selftest (one mutant per check, each must fail). One process, about 11 s.
"""
import math
import os
import re
import sys
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

HERE = os.path.dirname(os.path.abspath(__file__))


def f(r, m, Q):
    return 1 - m / r**2 + Q / r**4


def vpp_alike(m, Q, eta, k=20.0):
    """closed form, both sides alike: V'' = f'' - f'^2/(2f) + (2+3 eta)(f' - 2f), at r = 1."""
    f0, f1, f2 = 1 - m + Q, 2 * m - 4 * Q, -6 * m + k * Q
    return f2 - f1**2 / (2 * f0) + (2 + 3 * eta) * (f1 - 2 * f0)


def shell(m1, m2, Q):
    q1, q2 = math.sqrt(f(1, m1, Q)), math.sqrt(f(1, m2, Q))
    S = -(q1 + q2)
    sp = (2 * m1 - 4 * Q) / (2 * q1) + (2 * m2 - 4 * Q) / (2 * q2)
    return S, sp, (sp - 2 * S) / 3          # density (times 8 pi G/3), slope of s = -r S, push


def vpp_unlike(m1, m2, Q, eta, h=1e-3):
    """any two sides, by finite differences of V = f1 - ((s + (f1-f2)/s)/2)^2."""
    S, sp, P = shell(m1, m2, Q)
    spp = -3 * (2 + 3 * eta) * (S + P)

    def V(r):
        d = r - 1
        s = -S + sp * d + spp * d * d / 2
        F = (s + (f(r, m1, Q) - f(r, m2, Q)) / s) / 2
        return f(r, m1, Q) - F * F
    return (V(1 + h) - 2 * V(1) + V(1 - h)) / h**2


def c1_closed_form(bad=False):
    """closed form (the content of 1008.3376 eqs 36-38 at d = 5) against the direct shell sum."""
    worst = 0.0
    for m in (-1.0, 0.2, 0.9, 1.4, 1.9):
        for Q in (0.0, 0.5, 1.1, 1.6):
            if 1 - m + Q <= 0.05:
                continue
            for eta in (0.0, 0.4, 1.0):
                worst = max(worst, abs(vpp_alike(m, Q, eta, 12.0 if bad else 20.0) - vpp_unlike(m, m, Q, eta)))
    return worst < 2e-2, 'closed form against direct sum: worst gap %.1e' % worst


def c2_rings(bad=False):
    """light's rings r^2 = M +- sqrt(M^2 - 3c); a throat ON a ring is steady for 1/3 < Q < 1 whatever eta."""
    ok, M = True, 2.0
    for c in (0.3, 0.9, 1.3):
        for sgn in (1, -1):
            r = math.sqrt(M + sgn * math.sqrt(M * M - 3 * c))
            f1 = 2 * M / r**3 - 4 * c / r**5
            ok &= abs(r * f1 - 2 * (1 - M / r**2 + c / r**4)) < 1e-9
    lo = hi = None
    for i in range(1, 2000):
        Q = i / 1000
        m = (1 + 3 * Q) / 2 if not bad else (1 + 2 * Q) / 2
        if 1 - m + Q <= 1e-12:
            break
        v = [vpp_alike(m, Q, e) for e in (0.0, 0.5, 1.0)]
        ok &= max(v) - min(v) < 1e-9 and abs(v[0] - (12 * Q - 4)) < 1e-9
        if min(v) > 1e-9:
            lo = Q if lo is None else lo
            hi = Q
    qa, qb = [math.sqrt(Q) / ((1 + 3 * Q) / 2) for Q in (1.0, 1 / 3)]
    ok &= lo is not None and abs(lo - 1 / 3) < 2e-3 and abs(hi - 1) < 2e-3
    ok &= abs(qa - 0.5) < 1e-12 and abs(qb - 4 / (4 * math.sqrt(3))) < 1e-12
    return ok, 'throat on a ring steady for Q in (%s, %s); as q = sqrt(c)/M: %.3f to %.4f (print: 1/2 to 0.5774)' % (
        lo, hi, qa, qb)


def c3_no_lines(bad=False):
    """claim A: with no lines never still for eta in 0..1, unlike sides too; alike sides need eta above 7/3."""
    Q, top = (0.8 if bad else 0.0), -1e9
    ms = [-6 + 0.25 * i for i in range(28)] + [0.9, 0.97]
    for m1 in ms:
        for m2 in ms:
            for eta in (0.0, 0.25, 0.5, 1.0):
                top = max(top, vpp_unlike(m1, m2, Q, eta))
    edge = [max(vpp_alike(1 - i / 1000, 0.0, e) for i in range(1, 3000)) for e in (7 / 3 - 0.02, 7 / 3 + 0.02)]
    return top < 0 and edge[0] < 0 < edge[1], (
        'no lines: greatest V\'\' over %d cases is %.2f (never still); alike sides open only above eta = 7/3'
        % (len(ms)**2 * 4, top))


def band(Q, etas=(0.0, 1.0)):
    ms = [i / 1000 for i in range(-4000, int(1000 * (1 + Q)))]
    good = [m for m in ms if 1 - m + Q > 1e-6 and all(vpp_alike(m, Q, e) > 0 for e in etas)]
    return (min(good), max(good)) if good else None


def c4_band(bad=False):
    """claim B, both sides alike. By hand: V'' = 2+6Q+6 eta (1-Q) - (4+12 eta) f - 2(1-Q)^2/f, f = 1-m+Q.
    So a weight steady for every eta in 0..1 is there exactly for 1/3 < Q < 1 + 1/sqrt 2."""
    ok = True
    for m, Q, e in ((0.3, 0.2, 0.7), (1.4, 0.9, 0.1), (1.9, 1.6, 1.0)):
        x = 1 - m + Q
        hand = 2 + 6 * Q + 6 * e * (1 - Q) - (4 + 12 * e) * x - 2 * (1 - Q)**2 / x
        ok &= abs(hand - vpp_alike(m, Q, e)) < 1e-9
    etas = (0.0, 0.0) if bad else (0.0, 1.0)
    has = [i / 200 for i in range(0, 500) if band(i / 200, etas)]
    top = 1 + 1 / math.sqrt(2)
    ok &= abs(has[0] - 1 / 3) < 0.01 and abs(has[-1] - top) < 0.01
    rows = ['Q %.1f: M/a^2 %.2f to %.2f' % ((Q,) + band(Q)) for Q in (0.5, 1.0, 1.5)]
    return ok, 'steady for every eta 0..1: Q from %.3f to %.3f (by hand 1/3 to %.3f); %s' % (
        has[0], has[-1], top, '; '.join(rows))


def walk(a0, Q, M1, M2, eta, n=40):
    """carry 1 E from side 2 to side 1 in n small steps; at each, solve V = 0, V' = 0 for the size and the other weight.
    The holder keeps ONE law, push = push0 + eta (density - density0). Gives the least a^2 V'', or None if it lets go."""
    c = Q * a0**4
    S0, _, P0 = shell(M1 / a0**2, M2 / a0**2, Q)
    S0, K, p = S0 / a0, (S0 + P0) / a0, 3 * (1 + eta)

    def V(r, A, B):
        s = -r * (S0 + K / (1 + eta) * ((a0 / r)**p - 1))
        fa, fb = 1 - A / r**2 + c / r**4, 1 - B / r**2 + c / r**4
        return fa - ((s + (fa - fb) / s) / 2)**2

    def two(r, A, B, h=1e-4):
        return V(r, A, B), (V(r + h, A, B) - V(r - h, A, B)) / (2 * h)
    a, B, least = a0, M2, 1e9
    for i in range(n + 1):
        A = M1 + i / n
        for _ in range(60):
            v, d = two(a, A, B)
            va, da = two(a + 1e-5, A, B)
            vb, db = two(a, A, B + 1e-5)
            j = [(va - v) / 1e-5, (vb - v) / 1e-5, (da - d) / 1e-5, (db - d) / 1e-5]
            det = j[0] * j[3] - j[1] * j[2]
            if abs(det) < 1e-12:
                return None
            x, y = (v * j[3] - j[1] * d) / det, (j[0] * d - v * j[2]) / det
            a, B = a - x, B - y
            if not 0.5 * a0 < a < 2 * a0:
                return None
            if abs(x) + abs(y) < 1e-10:
                break
        else:
            return None
        h = 1e-3
        least = min(least, a * a * (V(a + h, A, B) - 2 * V(a, A, B) + V(a - h, A, B)) / h**2)
        if least <= 0 or min(1 - A / a**2 + c / a**4, 1 - B / a**2 + c / a**4) <= 0:
            return None
    return least


def c5_claim_c(bad=False):
    """claim C (a = 0.987, Q = 1.107): is it steady all through, up to what stiffness, and does light ring there?
    Beside it a wider throat (a = 1.379, Q = 0.993), walked at both ends of the stiffness 0 to 1."""
    a, Q, M1, M2 = 0.987, (0.8 if bad else 1.107), 0.694, 1.708
    m1, m2 = M1 / a**2, M2 / a**2
    if 1 - m2 + Q <= 0:
        return False, 'a side is closed off'
    v0, v1 = vpp_unlike(m1, m2, Q, 0.0), vpp_unlike(m1, m2, Q, 1.0)
    start = v0 / (v0 - v1)                                      # V'' is a straight line in eta
    S, _, P = shell(m1, m2, Q)
    ring = Q * a**4 / max(M2, M1 + 1)**2                        # a ring needs c/M^2 <= 1/3
    lo, hi = 0.0, 1.0
    if walk(a, Q, M1, M2, lo) is None:
        return False, 'lets go even at stiffness 0'
    for _ in range(9):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if walk(a, Q, M1, M2, mid) else (lo, mid)
    third = walk(a, Q, M1, M2, 1 / 3)
    wide = [walk(1.379, 0.993, 2.434, 3.421, e) for e in (0.0, 0.5, 1.0)]
    ok = bool(third) and all(wide) and ring > 1 / 3 and 0 < P / abs(S) <= 1 and abs(2 * a * a * S + 3.5) < 0.1
    ok &= 0.60 < start < 0.66 and 0.40 < lo < 0.50
    return ok, ('a = 0.987: steady at the start below eta = %.2f, all through the crossing below %.2f (least '
                'V\'\' %.2f at 1/3); c/M^2 >= %.3f (no ring); push/|density| %.2f. a = 1.379: through at 0, 0.5, 1' % (
                    start, lo, third, ring, P / abs(S)))


def c6_no_push(bad=False):
    """2502.07848 done in 5D: a holder of fixed own weight (no push), M = 2a^2, Q > 1: V = (1-1/r^2)^2."""
    ok = True
    for Q in (1.1, 1.5, 3.0):
        S, _, P = shell(2.0, 2.0, Q)
        ok &= abs(P) < 1e-12 and S < 0
        ok &= abs(vpp_alike(2.0, Q, 0.0) - (2.0 if bad else 8.0)) < 1e-9
        s0 = math.sqrt(Q - 1)
        for r in (0.5, 0.8, 1.7, 6.0):
            ok &= abs(f(r, 2.0, Q) - (s0 / r**2)**2 - (1 - 1 / r**2)**2) < 1e-9
    q, m = 1.0, -1.2                                           # the printed 4D sum: E(a) = -m^2/8a + q^2/2a + a/2
    aeq = 0.5 * math.sqrt(4 * q * q - m * m)

    def E(x):
        return -m * m / (8 * x) + q * q / (2 * x) + x / 2
    ok &= abs(E(aeq) - aeq) < 1e-12 and E(aeq * 1.01) > E(aeq) < E(aeq * 0.99) and aeq < q
    return ok, 'no-push holder, 5D: V\'\' = 8 for every Q > 1; the printed 4D least energy E = a = %.3f' % aeq


def c7_push_sign(bad=False):
    """both sides alike: the holder pushes (P > 0, so short ripples are quiet by 2207.13754) exactly when M < 2a^2."""
    line, ok = (1.5 if bad else 2.0), True
    for i in range(-30, 40):
        m = i / 10 + 0.05
        for Q in (0.5, 1.1, 2.0, 3.2):
            if 1 - m + Q > 0.01:
                ok &= (shell(m, m, Q)[2] > 0) == (m < line)
    return ok, 'alike sides: push above nought exactly when M < 2a^2, whatever Q'


def c8_one_stroke(bad=False):
    """1704.02747's one-stroke limit (4D, pure tension, alike): 0.0785026 of the mouth's weight, beside our crossing."""
    lim, clocks = 0.0785026, (0.5 if bad else 4e25)
    whole = [1 / 1.708, 1 / 0.694]
    bit = max(whole) / clocks
    return min(whole) > lim > bit, 'whole crossing %.2f to %.2f of a side (limit %.4f); a clock at most %.0e' % (
        whole[0], whole[1], lim, bit)


def c9_binding(bad=False):
    """1807.04726: E(l) = r^3/(G l^2) - q/(8 l) has its floor at l = 16 r^3/(G q), E = -g^3/(256 pi^1.5 q l_p)."""
    g, q, lp = 0.3, 40.0, 1.0
    r = math.sqrt(math.pi) * q * lp / g
    G = lp**2

    def E(x):
        return r**3 / (G * x * x) - q / ((4 if bad else 8) * x)
    x0 = 16 * r**3 / (G * q)
    floor = -g**3 / (256 * math.pi**1.5 * q * lp)
    ok = abs(E(x0) / floor - 1) < 1e-9 and E(x0) < min(E(0.98 * x0), E(1.02 * x0))
    share = abs(floor) / (r / G)
    ok &= abs(share / (g**4 / (256 * math.pi**2 * q * q)) - 1) < 1e-9
    return ok, 'floor checked; binding/weight = g^4/(256 pi^2 q^2) = %.1e at best (g = q = 1)' % (1 / (256 * math.pi**2))


def c10_five_billion(bad=False):
    """2008.06618: |E| = pi^2 R^2/(16 G r ln(r/R)) with r = 1.5e7 m, R = 5e-5 m, in kilograms."""
    G, cc, r, R = 6.6743e-11, 2.99792458e8, 1.5e7, 5e-5
    kg = math.pi**2 * R**2 / (16 * r * math.log(r / R)) * cc**2 / G
    kg *= 100 if bad else 1
    return 3e9 < kg < 8e9, 'binding of the great throat %.1e kg (print: five times ten to the ninth)' % kg


NAMES = ['edualc', 'ciporhtna', 'tpgtahc', 'ianepo', 'inimeg', 'supo', 'tennos', 'ukiah', 'amall', '-tpg']


def rows():
    with open(os.path.join(HERE, '..', 'LITERATURE-760.tsv'), encoding='utf-8') as h:
        return [x.rstrip('\n').split('\t') for x in h]


def c11_table(bad=False):
    t = rows()
    if bad:
        t = t[:3] + [t[3][:4] + [''] + t[3][5:]] + t[4:]
    head, body = t[0], t[1:]
    ok = head == ['id', 'topic', 'arxiv_or_doi', 'page', 'exact_quote', 'what_it_means_for_us', 'read_how_much']
    ok &= all(len(x) == 7 and all(c.strip() for c in x) for x in body)
    ids = [x[0] for x in body]
    ok &= len(set(ids)) == len(ids) and {x[1] for x in body} == set('123456')
    ok &= all(x[0][0] == 'ABCDEF'[int(x[1]) - 1] for x in body)
    ok &= all(re.search(r'\d{4}\.\d{4,5}|gr-qc/|hep-th/|10\.\d{4}|http', x[2]) for x in body)
    text = '\n'.join('\t'.join(x) for x in t).lower()
    ok &= not any(re.search(r'\b' + re.escape(n[::-1]), text) for n in NAMES)
    return ok, 'LITERATURE-760.tsv: %d rows, seven full columns, topics 1 to 6 all there, no doubles' % len(body)


def c12_page(bad=False):
    with open(os.path.join(HERE, '..', 'LITERATURE-760.md'), encoding='utf-8') as h:
        md = unlit(h.read())
    if bad:
        md = md.replace('"', '" invented ', 1)
    lines = md.rstrip('\n').split('\n')
    body = rows()[1:]
    known = ' | '.join(x[4] for x in body)
    ids = {x[0] for x in body}
    flat = re.sub(r'\s+', ' ', md)
    quotes = re.findall(r'"([^"]+)"', flat)
    used = re.findall(r'\b([A-F]\d{1,2})\b', md)
    strange = [q for q in quotes if q not in known]
    missing = [x for x in used if x not in ids]
    unused = sorted(ids - set(used))
    ok = len(lines) <= 150 and max(map(len, lines)) <= 120 and not strange and not missing and not unused
    ok &= not any(re.search(r'\b' + re.escape(n[::-1]), md.lower()) for n in NAMES)
    return ok, 'LITERATURE-760.md: %d lines, longest %d, %d quotes all in the table; odd %s; missing %s; unused %s' % (
        len(lines), max(map(len, lines)), len(quotes), strange[:2], missing[:3], unused[:9])


CHECKS = [c1_closed_form, c2_rings, c3_no_lines, c4_band, c5_claim_c, c6_no_push, c7_push_sign, c8_one_stroke,
          c9_binding, c10_five_billion, c11_table, c12_page]


def main():
    test, bad = '--selftest' in sys.argv, 0
    for c in CHECKS:
        ok, text = c()
        bad += not ok
        print('%-4s %-17s %s' % ('ok' if ok else 'FAIL', c.__name__, text))
        if test:
            try:
                caught = not c(True)[0]
            except (ValueError, ZeroDivisionError, StopIteration, TypeError):
                caught = True
            bad += not caught
            print('     mutant %s' % ('caught' if caught else 'NOT CAUGHT'))
    print('%d checks, %d faults' % (len(CHECKS), bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
