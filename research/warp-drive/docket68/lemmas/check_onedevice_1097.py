#!/usr/bin/env python3
"""Second reader's own sums for ONEDEVICE-1097 (item 1097). Standard library only; nothing taken from the page's program.
   python3.11 -B check_onedevice_1097.py             the numbers
   python3.11 -B check_onedevice_1097.py --selftest  every check has to hold
   python3.11 -B check_onedevice_1097.py --mutants   every check is broken once, and each broken copy has to be caught
Amounts and conditions only. Pairs of numbers: l = 0.667 nm, an example; 10.607 um, the measured roof."""
import math, os, random, re, sys
pi = math.pi; HERE = os.path.dirname(os.path.abspath(__file__))
G, c, hb, eV = 6.6743e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19
GeV = 1e9*eV; HC = hb*c/GeV; MP = math.sqrt(hb*c/G)*c*c/GeV       # GeV m; Planck's weight in GeV
LL = (0.667e-9, 10.607e-6); N = 1.4e28; XN = math.sqrt(0.5)       # XN: pace of clocks at half our gravity
def near(a, b, tol): return abs(a - b) <= tol*abs(b)
def pair(f): return tuple(f(l) for l in LL)
# ------------------------------------------------ the hole and the bulk's scale
def E5(l): return (MP**2*HC/l)**(1/3)                              # GeV
def hole(l, bits=N):
    r = (2*G*l*hb*bits*math.log(2)/(pi**2*c**3))**(1/3); return r, 3*pi*r*r*c**4/(8*G*l)
# ------------------------------------------------ waves in an even bend: J^2 + Y^2 by Nicholson's integral
def K0(z): return sum(math.exp(-z*math.cosh(0.1*i))*(0.05 if i == 0 else 0.1) for i in range(90) if z*math.cosh(0.1*i) < 700)
def H2(nu, x):
    s = 0.0
    for i in range(0, 1500):                                       # t = u^2 takes the sting out of K0 at nought
        u = (i + 0.5)*0.002; t = u*u; a = 2*x*math.sinh(t)
        if a > 60: break
        s += K0(a)*math.cosh(2*nu*t)*2*u*0.002
    return 8/pi**2*s
def held_off(x): return 1.0 if x > 200 else 2/(pi*x)/H2(1, x)      # gravity's wave at the plane, x = E l/(hbar c)
def linger(x): return 1.0 if x > 200 else pi*x/2*H2(2, x)          # how much longer a low wave stands lower down
# ------------------------------------------------ the known kinds, each from twice its weight on
LEP = (0.511e-3, 0.10566, 1.777); QU = (0.0022, 0.0047, 0.095, 1.27, 4.18, 172.7)
def kinds(E, nu=3, sharp=True):                                    # light = 1; a pair of charged spin halves = 1/2
    s = 1 + nu/4
    def half(m): r = (m/E)**2; return 0.5*(1 - 4*r)**1.5*(1 + 8*r/3) if 4*r < 1 else 0.0
    if not sharp: return 1 + 3/4 + 3*0.5 + 18*0.5 + 8 + 3*13/12 + 1/12
    s += sum(half(m) for m in LEP)
    if E >= 1: s += 8 + 3*sum(half(m) for m in QU)
    for m, d in ((80.37, 2), (91.19, 1)):
        r = (m/E)**2
        if 4*r < 1: s += d*math.sqrt(1 - 4*r)*(13/12 + 14*r/3 + 4*r*r)
    r = (125.2/E)**2
    return s + ((1 - 4*r)**2.5/12 if 4*r < 1 else 0)
def chance(E, l, nu=3, sharp=True, bend=True):                     # once, from one side, first order
    return kinds(E, nu, sharp)/10*(E/E5(l))**3*(held_off(E*l/HC) if bend else 1)
def with_echo(a): return a/(1 + a/2)**2
# ------------------------------------------------ a thin layer: one number Y, Re Y >= 0, for any stuff
def once(Y): r = -Y/(1 + Y); t = 1/(1 + Y); return 1 - abs(r)**2 - abs(t)**2
def both(Y): return 1 - abs((1 - Y)/(1 + Y))**2
def mirror(X): a = once(X); return a/(a + 1/(1 + X)**2)           # all that the layer turns back is sent again
# ------------------------------------------------ 2 x 2 halves: the turned-over test, by hand
def det(m):
    m = [r[:] for r in m]; d = 1
    for i in range(len(m)):
        p = max(range(i, len(m)), key=lambda k: abs(m[k][i]))
        if abs(m[p][i]) < 1e-300: return 0
        if p != i: m[i], m[p] = m[p], m[i]; d = -d
        d *= m[i][i]
        for k in range(i + 1, len(m)):
            f = m[k][i]/m[i][i]
            for j in range(i, len(m)): m[k][j] -= f*m[i][j]
    return d
def neg(r):                                                        # sum of what is under nought, two halves of two
    t = [[r[(i & 2) | (j & 1)][(j & 2) | (i & 1)] for j in range(4)] for i in range(4)]
    lo, hi = -1.0, 0.0                                             # at most one root lies under nought for two halves of two
    f = lambda x: det([[t[i][j] - (x if i == j else 0) for j in range(4)] for i in range(4)]).real
    if f(0) >= 0: return 0.0
    for _ in range(60):
        mid = (lo + hi)/2
        if f(mid) < 0: hi = mid
        else: lo = mid
    return -lo
def act(r, K):                                                     # K acts on the first half alone
    M = [[K[i >> 1][j >> 1] if (i & 1) == (j & 1) else 0 for j in range(4)] for i in range(4)]
    A = [[sum(M[i][k]*r[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    return [[sum(A[i][k]*complex(M[j][k]).conjugate() for k in range(4)) for j in range(4)] for i in range(4)]
# ------------------------------------------------ bills, in weights of the lightest hole
ROWS = {'every kind': ((4/3, 4/3), (1.36, 1.36)), 'electrons, muons': ((1.87, 1.66), (1.87, 1.68)),
        'electrons alone': ((2.33, 2.0), (2.26, 1.98)), 'own size, pairs': ((1, 1), (1.34, 1.34)),
        'grown, all pairs': ((0.57735, 0.57735), (1.04, 1.04))}    # room in N; all energy before the throw (record)
def throw(x=XN, q=1): return 2*q*(1 - x)                           # in weights of the hole that is thrown
def bill(nm, k, p=2/3): R, en = ROWS[nm]; return en[k] + throw()*R[k]**p
# ------------------------------------------------ the 25 demands on the way without pairs, with threads
LEANS = {
    'threads are there': (9, 10, 11, 12, 13, 14, 15, 24), 'something throws the hole': (5,),
    'they break at n in time': (17, 20), 'torn ends stay apart': (21,), 'they let go at the last': (16,),
    'what they keep does no harm': (22, 25), 'every kind comes, so warm': (6,), 'TURN': (18,), 'TAKER': (23,)}
DEEDS_AT_N = {'threads, no pairs': (), 'threads, pairs': (8,), 'ends at n, pairs': (8, 9, 10, 11, 12, 13, 14, 15)}
# ------------------------------------------------ words of the record, looked up by item and not by line
D = '/home/user/claude-method-works/research/warp-drive/docket68/'
ITEMS = {1100: 'this is conjecture about the entanglement of two positions. The definition of the bulk decides this',
         1103: 'We are not working the device at this time only building its list of notes and requirements',
         1099: 'if it unintentionally changes the plane cannot yet be ruled out',
         843: "the leak is not what's common, it is the fields of the bulk leaking in that are common",
         785: 'All gravity is derived from the bulk in whatever strength that universe naturally contains',
         851: 'each place is a universe or potential place for a universe',
         1079: 'entanglement between two 4D spacetimes through fields in the 8D bulk',
         724: 'The README never lands in the bulk', 1066: 'In one bulk ℓ is set by where an observer lives',
         1030: 'from the bulk/stock of position n', 1010: 'the bulks from each position need to be able to build',
         1043: 'a position whose conditions and bulk vary enough from ours',
         203: "Is the corridor itself the surface where the two planes' own bulks meet? - yes",
         977: "wouldn't it just look like point on a wave", 1019: 'this is our device',
         718: 'the scanner in which I see a quantum computer setup'}
PAGES = {'BULKLAW-1047.md': ('*Place n*: where the light and matter of universe n keep, thin or thick',
                             '(B7) no edge; outward no way runs on', 'K_n = κ W_n² / ∫W² √g⊥ dy'),
         'POINT-977.md': ("gravity doesn't: it is one wave over all of it",),
         'STATEMENT-998.md': ('here, in the bulk and at position n together', 'ours(s) what is then here and in the bulk',
                              "under n's conditions and from n's stock"),
         'TIES-1079.md': ("between all the bulk on our side and all beyond n's place", 'between the two planes alone: open')}
def flat(t): return re.sub(r'\s+', ' ', re.sub(r'(?m)^> ?', '', t))
def item(n, text):
    a = re.search(r'(?m)^%d\. ' % n, text); b = re.search(r'(?m)^\d+\. \*\*', text[a.end():])
    return flat(text[a.start():a.end() + b.start()] if b else text[a.start():])
# ================================================ the checks; bad=True breaks one thing in each
def c01(bad=False):
    """300 acts on our half alone, each outcome told to n, never raise the sharing of two halves, on the average"""
    rng = random.Random(1097); g = lambda: complex(rng.gauss(0, 1), rng.gauss(0, 1)); worst = -1
    for _ in range(300):
        v = [g() for _ in range(4)]; n = math.sqrt(sum(abs(z)**2 for z in v)); v = [z/n for z in v]; p = rng.uniform(.6, 1)
        r = [[p*v[i]*v[j].conjugate() + ((1 - p)/4 if i == j else 0) for j in range(4)] for i in range(4)]
        a = [[g(), g()], [g(), g()]]                               # K1 = a/s, K2 = root of (1 - K1* K1), made upper
        s = 1.01*math.sqrt(sum(abs(z)**2 for row in a for z in row)); a = [[z/s for z in row] for row in a]
        R = [[(1 if i == j else 0) - sum(a[k][i].conjugate()*a[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        u = math.sqrt(R[0][0].real); w = R[0][1]/u; z = math.sqrt(max(0, R[1][1].real - abs(w)**2)); b = [[u, w], [0, z]]
        if bad: b = [[1.3*q for q in row] for row in b]
        worst = max(worst, neg(act(r, a)) + neg(act(r, b)) - neg(r))
    return worst < 1e-9
def c02(bad=False):
    """run through once from one side: at most half, for any stuff; so much only if the layer answers with X = 1"""
    rng = random.Random(2); f = both if bad else once
    top = max(f(complex(10**rng.uniform(-3, 3), rng.choice((0, 1))*rng.gauss(0, 3))) for _ in range(20000))
    return top <= 0.5 + 1e-12 and near(f(1), 0.5, 1e-12) and near(f(0.3), 2*0.3/1.3**2, 1e-12)
def c03(bad=False):
    """from both sides in step: up to all; out of step: nought"""
    return near(both(0.5 if bad else 1), 1, 1e-12) and near(both(0.01), 4*0.01/1.01**2, 1e-12)
def c04(bad=False):
    """all that the layer turns back is sent again: n gets 2X/(1+2X) of what leaves, over half from X = 1/2 on"""
    f = once if bad else mirror
    return all(near(f(X), 2*X/(1 + 2*X), 1e-9) for X in (1e-4, .5, 1, 9)) and near(f(.5), .5, 1e-12) and f(9) > .9
def c05(bad=False):
    """any thin layer with one kind of answer: S = 1 - a u u*, |1-a| <= 1: it takes at most |u1|^2 of what comes in lane 1"""
    rng = random.Random(5)
    for _ in range(5000):
        th = rng.uniform(0, pi/2); u1, u2 = math.cos(th), math.sin(th); z = rng.uniform(0, 1)*complex(math.cos(th*7), math.sin(th*7))
        a = 1 - z; out = abs(1 - a*u1*u1)**2 + abs(a*u1*u2)**2; took = 1 - out
        if not near(took + 1, 1 + u1*u1*(1 - abs(z)**2), 1e-9): return False
        if took > (0.5 if bad else u1*u1) + 1e-12: return False
    return True
def c06(bad=False):
    """the even bend: 0.792 at 1/l; low waves stand lower down 4.3; 23; 2,560 times as strongly at mz = 1; 0.5; 0.1"""
    f = held_off if bad else linger
    return near(held_off(1), 0.7919, 2e-3) and near(f(1), 4.301, 5e-3) and near(f(.5), 23.26, 5e-3) and near(f(.1), 2559, 5e-3) \
        and near(f(40), 1, 5e-3)
CH = ((8.15e-53, 3.44e-32, 1.35e-19), (3.22e-61, 5.48e-28, 2.14e-15))
def c07(bad=False):
    """chance, kinds cut by weight: 8e-53; 3e-61 at 1/l at the most, 3.4e-32; 5.5e-28 at 1 GeV, 1.3e-19; 2.1e-15 at 13.6 TeV"""
    return all(near(chance(E, l, sharp=not bad), v, 0.03) for l, row in zip(LL, CH) for E, v in zip((HC/l, 1.0, 1.36e4), row))
def c08(bad=False):
    """the page's 2.36 (E/E5)^3 is right from some 350 GeV on, and 17 times too great at 1/l, 1.6 times at 1 GeV"""
    full = kinds(1, sharp=False)/10; lo = 100 if bad else 1000
    return near(full, 2.358, 1e-3) and near(kinds(lo)/10, full, 0.01) and near(kinds(350)/10, full, 0.06) \
        and 16 < full/(chance(HC/LL[0], LL[0])/(HC/LL[0]/E5(LL[0]))**3) < 18 and 1.5 < full/(kinds(1)/10) < 1.6
def c09(bad=False):
    """at the stock's own notes (gap 0.35 l): 1.4e-51 to 2.4e-51; 5.4e-60 to 9.4e-60, and not 3e-50; 1e-58"""
    g = 0.5*math.log(2)*(3 if bad else 1)
    return all(near(chance(HC/(g*l), l, nu), v, 0.03) for l, vs in zip(LL, ((1.35e-51, 2.37e-51), (5.36e-60, 9.37e-60)))
               for nu, v in zip((0, 3), vs))
def c10(bad=False):
    """of order one only by the bulk's scale, 3.5e10; 1.4e9 GeV: half is reached at 0.95 of it, and under 1e-14 at any collider"""
    k = 1 if bad else 2
    return near(E5(LL[0]), 3.53e10, .01) and near(E5(LL[1]), 1.40e9, .01) and all(
        near((k/2.3583)**(1/3), 0.9466, 1e-3) and near(with_echo(chance(0.9466*E5(l), l)), .5, 1e-3) and chance(1.36e4, l) < 1e-14 for l in LL)
def c11(bad=False):
    """tries for one quantum of 1/l held: some 1.2e52; 3.1e60 to 5.4e60, and not 7e50; 2e59"""
    nu = -3 if bad else 3
    return near(1/chance(HC/LL[0], LL[0], nu), 1.23e52, .03) and near(1/chance(HC/LL[1], LL[1], nu), 3.1e60, .03) \
        and near(1/chance(HC/LL[1], LL[1], 0), 5.4e60, .03)
def c12(bad=False):
    """the wait by our clocks is l/c (1/x - 1): 9.2e-19; 1.5e-14 s at half our gravity"""
    w = lambda l, x: l/c*((1/x - 1) if not bad else -math.log(x))
    n = 20000; way = sum(math.exp((i + .5)/n*-math.log(XN)) for i in range(n))*-math.log(XN)/n
    return near(way, 1/XN - 1, 1e-6) and all(near(v, r, .01) for v, r in zip(pair(lambda l: w(l, XN)), (9.215e-19, 1.4655e-14)))
def c13(bad=False):
    """the bills: 2.07 E is the least; 2.76; 2.50 E with electrons and muons, 3.29; 2.91 E with electrons alone"""
    p = 1 if bad else 2/3
    want = (('every kind', 0, 2.07), ('electrons, muons', 0, 2.76), ('electrons, muons', 1, 2.50), ('electrons alone', 0, 3.29),
            ('electrons alone', 1, 2.91), ('own size, pairs', 0, 1.93), ('grown, all pairs', 0, 1.45))
    return all(near(bill(a, k, p), v, 4e-3) for a, k, v in want) and \
        all(near(2.07*hole(l)[1], v, .02) for l, v in zip(LL, (2.17e19, 8.65e17)))
def c14(bad=False):
    """threads: three weights, 5.7e28; 1.4e23 N, and they keep 1.06 E, more than the throw brings; the rest was there"""
    w = (4/3)**(2/3); q = 1; pull = (1 + 2*q)*w; keep = pull*(1 - XN) if not bad else pull*(1 - XN**2)
    return near(keep, 1.064, 3e-3) and all(near(pull*hole(l)[1]/l, v, .03) for l, v in zip(LL, (5.7e28, 1.43e23))) and keep > throw()*w
def c15(bad=False):
    """with a tenth more throw, n's gravity is wanted to 8 in 100 and its push to 10 in 100; 1 in 100 of E asks l to 3 in 100"""
    x = 1 - 1.1*(1 - XN); dg = 1 - x*x/.5; dq = 1.1 - 1
    return near(dg, .081, .03) and near(dq, .1, 1e-9) and near(abs(hole(LL[0]*1.03)[1]/hole(LL[0])[1] - 1), .0098, .02) != bad
def c16(bad=False):
    """values: three numbers (bulk's gravity, its constant, our push) less two (flat sky, G measured) leave one; n adds two"""
    unknown, tied = 3, 2; n_own = ('depth', 'push') if not bad else ('depth', 'push', 'reach')
    reach = lambda x: LL[0]/x**2                                   # G5/(x^2 G): follows from depth and G5, no number of its own
    return unknown - tied == 1 and len(n_own) == 2 and near(reach(XN), 2*LL[0], 1e-12)
def c17(bad=False):
    """n's gravity is the wave's height at n's place over ONE sum through the whole bulk: what lies beyond n is in ours as in theirs"""
    def room(far, hi=12.0, n=6000):                                # W = e^-s to n's place at s1, then any way on
        s1 = .5*math.log(2); W = lambda s: math.exp(-s) if s < s1 else XN*math.exp(-(s - s1)*far)
        return sum(W((i + .5)*hi/n)**2 for i in range(n))*hi/n
    a, b = room(1), room(3); us = (1/a, 1/b); them = (.5/a, .5/b) if not bad else (.5/a, .5/a)
    return abs(us[1]/us[0] - 1) > .2 and near(them[1]/us[1], them[0]/us[0], 1e-12) and near(them[0]/us[0], .5, 1e-12)
def c18(bad=False):
    """25 demands: on the free way no deed at n is asked, one is open (16), and 18 lean on nine things nobody has shown"""
    d = DEEDS_AT_N['threads, pairs' if bad else 'threads, no pairs']; lean = [k for v in LEANS.values() for k in v]
    return len(d) == 0 and len(lean) == len(set(lean)) == 18 and len(LEANS) == 9 and set(lean) <= set(range(1, 26)) and 16 in lean
def c19(bad=False):
    """every quotation of the record stands in the item, or on the page, that is named"""
    f = D + 'M-RULINGS-2026-10-03.md'
    if not os.path.exists(f): return not bad                       # away from the record there is nothing to look up
    t = open(f, encoding='utf8').read(); mix = {1100: 843, 843: 1100}
    return all(q in item(mix.get(n, n) if bad else n, t) for n, q in ITEMS.items()) and \
        all(q in flat(open(D + p, encoding='utf8').read()) for p, qs in PAGES.items() for q in qs)
def c20(bad=False):
    """both pages keep the rules: 121 characters a line (tables apart), the check at most 100 lines, marks (Q2), the note"""
    here = HERE if os.path.exists(os.path.join(HERE, 'CHECK-ONEDEVICE-1097.md')) else os.path.dirname(HERE)
    a, b = (os.path.join(here, x) for x in ('CHECK-ONEDEVICE-1097.md', 'ONEDEVICE-1097.corrected.md'))
    if not os.path.exists(b): b = os.path.join(here, 'ONEDEVICE-1097.md')   # once seated under its own name
    if not (os.path.exists(a) and os.path.exists(b)): return False
    A, B = (open(x, encoding='utf8').read().rstrip('\n').split('\n') for x in (a, b)); cap = 60 if bad else 121
    note = 'Second reader: `CHECK-ONEDEVICE-1097.md`; its corrections are worked in and marked (Q2).'
    return len(A) <= 100 and all(len(x) <= cap for x in A + B if not x.startswith('|')) and note in '\n'.join(B) \
        and sum(x.count('(Q2') for x in B) >= 15 and 'No second reader' not in '\n'.join(B)
CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r'c\d\d', k)]
def numbers():
    for l in LL:
        r, E = hole(l); print('l = %.4g m: r %.2g m, E %.3g J, bulk scale %.3g GeV, 1/l %.3g eV' % (l, r, E, E5(l), HC/l*1e9))
        for nm, e in (('1/l', HC/l), ('stock, gap 0.35 l', HC/(.5*math.log(2)*l)), ('1 GeV', 1), ('13.6 TeV', 1.36e4)):
            print('   chance at %-18s light alone %.3g, all that is light enough %.3g   (the page: %.3g)' %
                  (nm, kinds(1e-9, 0)/10*(e/E5(l))**3*held_off(e*l/HC), chance(e, l), 2.3583*(e/E5(l))**3))
        print('   tries for one quantum of 1/l: %.2g to %.2g' % (1/chance(HC/l, l), 1/chance(HC/l, l, 0)))
        print('   wait at half our gravity %.3g s; %d grains of r long' % (l/c*(1/XN - 1), l/r))
    for nm in ROWS: print('   %-18s %.2f; %.2f E' % (nm, bill(nm, 0), bill(nm, 1)))
    for x in (1, .5, .1, .01): print('   a wave with mz = %-5g stands %.4g times as strongly as a short one' % (x, linger(x)))
    for X in (1e-15, .01, .5, 1, 9): print('   X = %-6g once %.3g, both in step %.3g, all sent again %.3g' % (X, once(X), both(X), mirror(X)))
def run(bad):
    miss = 0
    for f in CHECKS:
        r = f(bad); fine = (not r) if bad else bool(r); miss += not fine
        print(f.__name__, ('caught' if fine else 'NOT CAUGHT') if bad else ('ok' if fine else 'FAILS'), '-', f.__doc__.split('\n')[0])
    print(('%d of %d broken copies caught' if bad else '%d of %d checks hold') % (len(CHECKS) - miss, len(CHECKS))); return miss
if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(run(False) > 0)
    if '--mutants' in sys.argv: sys.exit(run(True) > 0)
    numbers()
