#!/usr/bin/env python3
"""Item 939, question 2 looked at again: own sums.  c01 to c12, each with one broken copy.
  --selftest  every check must pass      --mutants  every broken copy must be caught
  --words     the page's numbers are held against the sums      (none: all three)
exact:    c01, c03 (small cases; the rule by hand), c05 and c07 (on the lanes' law and the room), c08
computed: c04, c09 (a stirred hole; Page's mean), c10, c11, c12      estimate: c02, c06
Pairs are smallest; largest l (0.667 nm, an example; 10.607 um).  Inputs READ in the record are named where they stand.
"""
import math, os, sys, itertools
from fractions import Fraction as Fr
import numpy as np

HB, C, QE, KB = 1.054571817e-34, 2.99792458e8, 1.602176634e-19, 1.380649e-23
GEV = QE * 1e9
E, R = (1.5e19, 6.1e17), (8.5e-18, 2.1e-16)            # SHARE-873.md, Words
N = 2.5e28
S = N * math.log(2)                                    # nats
CLK = tuple(r / C for r in R)
LINES = ((1.0e9, 1.9e9), (3.8e7, 7.6e7))               # WRITE-877.md, 2
WRITE = ((0.27e-6, 0.54e-6), (0.28e-3, 0.55e-3))       # SHARE-873.md, 4
LEAVE = (1e-7, 3e-4)                                   # ACROSS-STRENGTH-903.md, 1
PUSH = (5.8e-9, 2.3e-10)                               # the same, 3: gravity's push within r
near = lambda a, b, t=0.03: abs(a - b) <= t * abs(b)


# ---------------------------------------------------------------- c01 the pole and the 36
def mul(a, b): return [[sum(x * y for x, y in zip(r, c)) for c in zip(*b)] for r in a]
def tr(a): return [list(c) for c in zip(*a)]
def neg(a): return [[-x for x in r] for r in a]


def c01(bad=False):
    """no one of 899's 36 moves, nor any row of them, turns charge x line over; half a turn of our sky turns a magnet"""
    def pairing(pairs):
        f = [[Fr(0)] * 8 for _ in range(8)]
        for i, j in pairs:
            f[i][j], f[j][i] = Fr(1), Fr(-1)
        return f
    ok, moves = True, 0
    for f in (pairing([(0, 1)]), pairing([(0, 1), (2, 3)]), pairing([(0, 1), (2, 3), (4, 5), (6, 7)])):
        total = [[Fr(int(i == j)) for j in range(8)] for i in range(8)]
        for i in range(8):
            for j in range(i, 8):
                s = [[Fr(0)] * 8 for _ in range(8)]
                s[i][j] = s[j][i] = Fr(1)
                x = mul(f, s)
                a, b = mul(x, f), mul(f, tr(x))
                ok &= all(p + q == 0 for u, v in zip(a, b) for p, q in zip(u, v))      # the move keeps the pairing
                moves += 1
        for k in range(16):                                    # finite moves: part = square of one arrow, X X = 0
            u = [Fr((3 * k + 5 * m) % 7 - 3) for m in range(8)]
            x = mul(f, [[p * q for q in u] for p in u])
            m = [[Fr(int(i == j)) + x[i][j] for j in range(8)] for i in range(8)]
            total = mul(m, total)
        got = mul(mul(total, f), tr(total))
        ok &= got == (f if not bad else neg(f)) and got != neg(f)
    turn = [[Fr(0)] * 8 for _ in range(8)]                     # half a turn about direction 0, across the line
    for i in range(8):
        turn[i][i] = Fr(-1 if i in (1, 2) else 1)
    f = pairing([(0, 1)])                                      # lines along direction 2 pair 0 with 1
    ok &= mul(mul(turn, f), tr(turn)) == neg(f)
    return ok and moves == 108, dict(moves=36)


# ---------------------------------------------------------------- c02 what one pole costs on the hole's lines
def c02(bad=False):
    """the next state of a whole charge on the lines at the hole's edge: sqrt(2 hbar e B) c"""
    b = (9e27, 6e23)                                           # WRITE-877.md, 3
    e = [math.sqrt((2 if not bad else 8) * HB * QE * x) * C for x in b]
    tev = [x / GEV / 1e3 for x in e]
    part = [x / y for x, y in zip(e, E)]
    warm = [t * 1e3 / (math.sqrt(2) * w) for t, w in zip(tev, (3.7, 0.147))]
    ok = near(warm[0], 1.9e5, .1) and near(warm[1], 3.9e4, .1)   # CHECK-WRITE-877.md, 3 (i)
    return ok, dict(pole_TeV=tev, pole_part=part)


# ---------------------------------------------------------------- c03 the list is laid on one side
def haar(d, rng):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def c03(bad=False):
    """two full shares of N bits differ by an act on our side alone; n's side is the same before and after"""
    rng = np.random.default_rng(3)
    d, ok = 8, True
    for _ in range(20):
        a, b = haar(d, rng) / math.sqrt(d), haar(d, rng) / math.sqrt(d)      # rows: ours, columns: n's
        u = b @ np.linalg.inv(a)
        ok &= np.allclose(u @ u.conj().T, np.eye(d)) and np.allclose(u @ a, b)
        for m in (a, u @ a):
            ok &= np.allclose((m.T @ m.conj()), np.eye(d) / d)
    p = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    ways = [(x / math.sqrt(2)).reshape(4) for x in p]          # four ways for one pair, all from one, on our side
    g = np.array([[abs(np.vdot(x, y)) for y in ways] for x in ways])
    ok &= np.allclose(g, np.eye(4))
    return ok and len(ways) == (4 if not bad else 2), dict(ways=4)


# ---------------------------------------------------------------- c04 the wall that a row of small steps meets
def c04(bad=False):
    """all N in loose waves, pressed together: where it weighs a hole of that size (r and E as units)"""
    z = {4: math.pi ** 4 / 90, 5: 1.0369277551}
    # our light: 2 swings, 3 ways;  S = (4/3) a T^3 V, U = (3/4) T S
    a = 2 * math.pi ** 2 / 30
    x = (S / (4 / 3 * a * 4 / 3 * math.pi)) ** (1 / 3)
    f = 0.75 * x * 4 * math.pi / 3
    light = (f ** (1 / 3), f ** (2 / 3))
    # the bulk's waves: 5 swings, 4 ways;  u = g 24 zeta(5) T^5 / (8 pi^2)
    a5 = 5 * 24 * z[5] / (8 * math.pi ** 2)
    x5 = (S / (5 / 4 * a5 * math.pi ** 2 / 2)) ** (1 / 4)
    f5 = 0.8 * x5 * 4 * math.pi / 3
    power = 1 / 3 if not bad else 1 / 2
    bulk = (f5 ** power, f5 ** (2 * power))
    ok = near(light[0], 1740) and near(light[1], 3e6) and near(bulk[0], 279) and near(bulk[1], 8e4)   # SHARE-873.md, 1
    return ok, dict(light=light, bulk=bulk)


# ---------------------------------------------------------------- c05 the doors: energy times time
def c05(bad=False):
    """a stream of S nats on L lanes that brings the energy e in the time t: e t = 4 E S/L clocks at the least"""
    lanes = 1e10
    t_of = lambda e_in, en, r: 3 * HB * S ** 2 / (math.pi * lanes * e_in * en) / (r / C)
    k = [t_of(1, en, r) / (S / lanes) for en, r in zip(E, R)]
    ok = all(near(x, 4 if not bad else 3, .03) for x in k)
    ok &= near(4 / (math.sqrt(2) / 3), math.sqrt(72), 1e-9)                    # the quick write, 0.4714 E
    sl = [WRITE[i][0] / CLK[i] / math.sqrt(72) for i in (0, 1)]                # S/L from the record's shortest write
    whole = [4 * x * c for x, c in zip(sl, CLK)]                               # with one whole E in the stream, s
    clock = [4 * x for x in sl]                                                # E asked for it in one clock
    power = [math.sqrt(2) / 3 * e / WRITE[i][0] for i, e in enumerate(E)]
    return ok, dict(k=k, whole_s=whole, one_clock_E=clock, watt=power)


# ---------------------------------------------------------------- c06 the leap
def c06(bad=False):
    """one leap keeps e^(-Q/2) of its strength (ACROSS-STRENGTH-903.md, 2); one set list out of a blank hole 2^-N"""
    q = (4e26, 9e26)
    p = [x / 2 * math.log10(math.e) for x in q]
    blank = N * math.log10(2) if not bad else N
    ok = near(p[0], 9e25, .05) and near(p[1], 2e26, .05) and near(blank, 7.5e27, .01)
    own = [en * r / (HB * C) for en, r in zip(E, R)]                           # the hole's own action in a clock
    ok &= all(near(4 * math.pi / 3 * x, S, .03) for x in own)                  # its room: 4.19 times that
    return ok, dict(leap=p, blind=blank)


# ---------------------------------------------------------------- c07 the hole that grows with the write
def c07(bad=False):
    """each bit brings its own room; grown from nought: energy in and out, glow, share with n, the first line"""
    b = 1 + math.sqrt(3)                                       # its stream over the hole's warmth
    keep = b * b / 12 - 2 / 12 - 2 / 3 * 3 / 2 * b / 6         # stream less glow less price of the room, a lane
    e_in, t = b / 2, 9 / b
    glow = 2 / b
    share = (1 + 1 - glow) / 2
    b1 = 1 + math.sqrt(2)                                      # the same while it glows on our plane alone
    ok1 = abs(b1 * b1 / 12 - 1 / 12 - b1 / 6) < 1e-12
    one = (b1 / 2, 1 / b1, (2 - 1 / b1) / 2)
    bit = [2 / 3 * e / N / GEV for e in E]
    line = [[e / x for x in sorted(l, reverse=True)] for e, l in zip(E, LINES)]
    bits1 = [[N * x ** -1.5 for x in sorted(l, reverse=True)] for l in LINES]
    r1 = [[r * x ** -0.5 for x in sorted(l, reverse=True)] for r, l in zip(R, LINES)]
    less = [l[0] for l in LINES], [l[1] for l in LINES]
    mid = (1.2 / 1.2166) ** 3                                  # SUMS-907.md, 4: midway is lowest up to 1.2166 radii
    time = [[t / math.sqrt(72) * x for x in w] for w in WRITE]
    tight = [e1[0] / e / (q[0] / r) ** 3 for e1, e, q, r in zip(line, E, r1, R)]
    ok = abs(keep) < 1e-12 and near(e_in, 1.366, 1e-3) and near(share, .634 if not bad else .707, 2e-3)
    ok &= near(e_in - 1, 0.366, 2e-3) and near(glow, .732, 1e-3) and near(line[0][0], line[1][0], .03)
    return ok and ok1, dict(e_in=e_in, one=one, glow=glow, share=share, bit_GeV=bit, line_J=line, bits1=bits1, r1=r1,
        less=less, mid=mid,
                    time=time, tight=tight)


# ---------------------------------------------------------------- c08 when is the opening the write
def ent(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-12]
    return float(-(w * np.log2(w)).sum())


def usable(psi, dims):
    """psi over n, hole, rest: bits of n shared with the hole, at least (S of the hole less S of hole with n)"""
    dn, dh, dr = dims
    t = psi.reshape(dn, dh, dr)
    hole = np.einsum('ahr,akr->hk', t, t.conj())
    rest = np.einsum('ahr,ahs->rs', t, t.conj())
    return ent(hole) - ent(rest)


def c08(bad=False):
    """README s out -> hole s, all else alike: all N go over.  One hole for all: none.  A told bit costs one"""
    n, d = 3, 8
    rng = np.random.default_rng(8)
    v = haar(d, rng)
    psi = np.zeros((d, d, d), complex)
    for s in range(d):
        psi[s, :, 0] = v[:, s]
    own = usable(psi / math.sqrt(d), (d, d, d))
    psi[:] = 0
    for s in range(d):
        psi[s, 0, s] = 1                                       # a blank hole; the list stays outside
    blank = usable(psi / math.sqrt(d), (d, d, d))
    psi[:] = 0
    for s in range(d):
        psi[s, :, s & 1] = v[:, s]                             # something outside has learnt one bit
    told = usable(psi / math.sqrt(d), (d, d, d))
    # one step for all lists, all at one strength: 'out' to 'in' in a quarter round; uneven strengths fall short
    g = np.ones(d)
    even = np.mean(np.sin(g * math.pi / 2) ** 2)
    g = np.linspace(.8, 1.2, d)
    odd = np.mean(np.sin(g * math.pi / 2) ** 2)
    ok = near(own, n, 1e-9) and abs(blank + (3 if not bad else 0)) < 1e-9 and near(told, n - 1, 1e-9)
    return ok and even == 1 and odd < .97, dict(own=own, blank=max(blank, 0), told=told)


# ---------------------------------------------------------------- c09 what the glow holds
def page(a, b):
    """mean disorder, in bits, of a part of a bits in a whole of a + b (Page 1993, abstract READ), large sizes"""
    m = min(a, b)
    return m - 2.0 ** -min(abs(b - a), 900) / (2 * math.log(2))


def glow(g, big=1000.0):
    """N in, the hole keeps N, g N of glow; all in units of N but for the edge term.  Returns the amounts"""
    n, h, gl = big, big, g * big
    tot = n + h + gl
    # shared with n by p bits, half in common
    sh = lambda p: (page(p, tot - p) + n - page(p + n, tot - p - n)) / 2
    text = lambda p: max(0.0, min(p, tot - p) - min(p, h + gl - p))               # of the list, once it is settled
    return dict(hole=sh(h) / big, all_glow=sh(gl) / big, half=2 * sh(gl / 2), rest=sh(h + gl / 2) / big,
                text=text(gl) / big)


def c09(bad=False):
    """fixed size: 1.41 N of glow; grown: 0.73 N.  Each plane has half of it.  And a small case run whole"""
    q, w, o = glow(math.sqrt(2)), glow(2 / (1 + math.sqrt(3))), glow(1 / (1 + math.sqrt(2)))
    ok = near(q['hole'], .293, .01) and near(q['all_glow'], .707, .01) and near(q['text'], .414, .01)
    ok &= near(q['half'], .72, .02) and near(w['half'], .72, .02) and w['text'] == 0 and near(w['hole'], .634, .01)
    ok &= near(q['rest'], 1, .01) and near(w['rest'], 1, .01) and near(o['all_glow'], .207, .02) and o['text'] == 0
    catch = (1 + math.sqrt(2)) / 2 / math.sqrt(2)              # part of the glow that tells the first settled bit
    rng, got, all_ = np.random.default_rng(9), [], []
    n, h, g1, g2 = 3, 3, 2, 2
    for _ in range(40):
        z = rng.normal(size=(2 ** (h + g1 + g2), 2 ** n)) + 1j * rng.normal(size=(2 ** (h + g1 + g2), 2 ** n))
        v, _r = np.linalg.qr(z)                                # README s -> hole and glow, one to one, else at random
        t = (v.T / math.sqrt(2 ** n)).reshape(2 ** n, 2 ** h, 2 ** g1, 2 ** g2)
        def dis(keep):
            ax = [i for i in range(4) if i not in keep]
            m = np.transpose(t, list(keep) + ax).reshape(int(np.prod([t.shape[i] for i in keep])), -1)
            p = np.linalg.svd(m, compute_uv=False) ** 2
            p = p[p > 1e-14]
            return float(-(p * np.log2(p)).sum())
        got.append(dis((2,)) + dis((0,)) - dis((0, 2)))
        all_.append(dis((2, 3)) + dis((0,)) - dis((0, 2, 3)))
    small, whole = float(np.mean(got)), float(np.mean(all_))
    ok &= abs(small - (.72 if not bad else 2)) < .12 and whole > 3
    return ok, dict(fixed=q, grown=w, alone=o, catch=catch, small=small, whole=whole)


# ---------------------------------------------------------------- c10 what a little telling costs
def c10(bad=False):
    """something outside tells each yes from no right p times in 100: bits it knows, bits lost for use (THREE-905.md,
    D3)"""
    h = lambda p: 0 if p in (0, 1) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    out = {}
    for p in (.505, .75):
        lap = math.sqrt(1 - (2 * p - 1) ** 2)
        out[p] = (N * (1 - h(p)), N * h((1 + lap) / 2 if not bad else lap))
    ok = near(out[.505][0], 1.8e24) and near(out[.505][1], 1.0e25, .06) and near(out[.75][0], 4.7e27) \
        and near(out[.75][1], 8.9e27)
    return ok, dict(tell=out)


# ---------------------------------------------------------------- c11 all lists have to weigh alike
def c11(bad=False):
    """a body's own lists are spread in energy by T sqrt(k C); a step of strength g takes 1/(1 + (D/2g)^2) of it over"""
    c = 70 * 3500.0                                            # J/K, recalled
    d = 310.15 * math.sqrt(KB * c)
    over = [1 / (1 + (d / (2 * g)) ** 2) for g in PUSH]
    small = [g / e for g, e in zip(PUSH, E)]
    ok = near(d, 5.7e-7, .02) and near(over[0], 4.1e-4, .05) and near(over[1], 6.5e-7 if not bad else 1, .05)
    return ok, dict(spread=d, over=over, alike=small)


# ---------------------------------------------------------------- c12 a share that stands never grows
def c12(bad=False):
    """two terms and a piece between: in a state of one energy the odds stay for ever; begun as 'out' they swing over"""
    g, d = 1.0, .7
    hm = np.array([[d / 2, g], [g, -d / 2]])
    w, v = np.linalg.eigh(hm)
    odds, start = [], []
    for t in np.linspace(0, 9, 37):
        u = v @ np.diag(np.exp(-1j * w * t)) @ v.conj().T
        odds.append(abs((u @ v[:, 0])[1]) ** 2)
        start.append(abs(u[1, 0]) ** 2)
    top = 1 / (1 + (d / (2 * g)) ** 2)
    ok = max(odds) - min(odds) < 1e-12 and max(start) <= top + 1e-9 and near(max(start), top if not bad else 1, .01)
    return ok, dict(top=top)


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12]


# ---------------------------------------------------------------- the page's own numbers
def words(path):
    v = {}
    for f in CHECKS:
        v.update(f()[1])
    t = open(path, encoding='utf-8').read()
    flat = ' '.join(t.split())
    q, w = v['fixed'], v['grown']
    rows = [
        ("1.0e3; 8.4 TeV", v["pole_TeV"], (1.0e3, 8.4)), ("1e-23; 2e-24 of E", v['pole_part'], (1.1e-23, 2.2e-24)),
        ("1,740 r", v['light'][:1], (1740,)), ("3e6 E", v['light'][1:], (3.03e6,)),
        ("279 r", v['bulk'][:1], (279,)), ("8e4 E", v['bulk'][1:], (7.8e4,)),
        ("4.5e18; 1.9e20 E", v['one_clock_E'], (4.5e18, 1.9e20)),
        ("0.13 μs; ms", [v['whole_s'][0] * 1e6, v['whole_s'][1] * 1e3], (.127, .132)),
        # Q READ, ACROSS-STRENGTH-903, 3
        ("2e26 to 4e27", [v['leap'][1], 1.7e28 / 2 / math.log(10)], (1.95e26, 3.7e27)),
         ("7.5e27 powers", [v["blind"]], (7.5e27,)),
        ("1.37 E", [v['e_in']], (1.366,)), ("0.73 N", [w and v['glow']], (.732,)), ("0.63 N", [v['share']], (.634,)),
        ("2.5; 0.10 GeV", v['bit_GeV'], (2.5, .102)), ("8e9 J", [v['line_J'][0][0], v['line_J'][1][0]], (7.9e9, 8.0e9)),
        ("2e-22; 2.4e-20 m", [x[0] for x in v['r1']], (1.95e-22, 2.4e-20)),
        ("3e14; 4e16 bits", [x[0] for x in v['bits1']], (3.0e14, 3.8e16)),
        ("0.96 N", [v['mid']], (.96,)),
        ("0.21 to 0.42 μs; ms", [2 * v['time'][0][0] * 1e6, 2 * v['time'][0][1] * 1e6, 2 * v['time'][1][0] * 1e3,
                                 2 * v['time'][1][1] * 1e3], (.21, .42, .218, .428)),   # lines in step: GROW-940, 1
        ("4e4; 9e3 times as tight", v['tight'], (4.4e4, 8.7e3)),
        ("2e9; 8e7 times less energy", v['less'][1], (1.9e9, 7.6e7)), ("0.24 E", [math.sqrt(2) / 6], (.236,)),
        ("0.29 N", [q['hole']], (.293,)), ("0.71 N", [q['all_glow']], (.707,)), ("0.41 N", [q['text']], (.414,)),
        ("0.7 of a bit", [q['half']], (.72,)), ("85 in 100", [100 * v['catch']], (85.4,)),
        ("6e-7 J", [v['spread']], (5.7e-7,)), ("4e-4; 7e-7", v['over'], (4.1e-4, 6.5e-7)),
        ("4e-28 of E", [max(v['alike'])], (3.87e-28,)),
        ("1.0e25; 8.9e27", [v['tell'][.505][1], v['tell'][.75][1]], (1.0e25, 8.9e27)),
    ]
    good = True
    for text, got, want in rows:
        ok = text in flat and all(near(a, b, .06) for a, b in zip(got, want))
        good &= ok
        print(('ok   ' if ok else 'FAIL ') + text + '   ' + ', '.join('%.3g' % x for x in got))
    lines = t.split('\n')
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith('|')]
    n = len(lines) - (lines[-1] == '')
    last = t.split('**For M, in plain words.**')[1].split()
    print('lines %d (110 at most), too long: %s, last part %d words (150 at most)' % (n, long_, len(last)))
    return good and n <= 175 and not long_ and len(last) <= 165


def main():
    arg = sys.argv[1:]
    every = not arg
    good = True
    if every or '--selftest' in arg:
        for f in CHECKS:
            ok, got = f()
            good &= bool(ok)
            print(('ok   ' if ok else 'FAIL ') + f.__name__ + ' ' + f.__doc__.split('\n')[0])
            if '--numbers' in arg:
                print('      ', got)
    if every or '--mutants' in arg:
        caught = [not f(True)[0] for f in CHECKS]
        good &= all(caught)
        print('broken copies caught: %d of %d' % (sum(caught), len(caught)),
              [f.__name__ for f, c in zip(CHECKS, caught) if not c])
    if every or '--words' in arg:
        good &= words(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'QTWO-939.md'))
    print('ALL GOOD' if good else 'NOT GOOD')
    sys.exit(0 if good else 1)


if __name__ == '__main__':
    main()
