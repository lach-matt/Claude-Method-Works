#!/usr/bin/env python3
"""check_onewhole_960.py -- second reader of ONEWHOLE-960 (item 960). Own code; the page's script was opened after it
ran.
usage: --selftest | --mutants | --words | --lean"""
import math, os, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE) + '/'
HB, C = 1.054571817e-34, 2.99792458e8
NB = 2.5e28; LN2 = math.log(2); S = NB * LN2
PAIR = ((1.5e19, '667'), (6.1e17, '10607'))
MUT = set()
def near(a, b, t=0.06): return abs(a - b) <= t * abs(b)
def r_of(E): return 3 * S * HB * C / (4 * math.pi * E)      # round empty hole of the bulk: M = (3/2) T S
# ---- counts for stirred states: R holds L (units N), n holds x, all others y; pure in all
def bits(x, y, L=1.0):
    D = x + y
    Sx, Srx = min(x, L + y), min(x + L, y)
    coh = max(0.0, min(L, Sx - Srx)); mut = (L + Sx - Srx) / 2
    return coh, mut
def outlets(k, grown):
    if 'glow' in MUT: return math.sqrt(k) / 2
    return k / (1 + math.sqrt(1 + k)) if grown else math.sqrt(k)
def table(k, mode, grown=False):
    g = outlets(k, grown)
    if mode == 'pieces': t = 1 + g; return bits(t / k, t * (k - 1) / k)
    return bits(1 + g / k, g * (k - 1) / k)
def root(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        if (f(a) > 0) == (f(m) > 0): a = m
        else: b = m
    return a
# ---- k01 .. k16
def k01():
    "one hole: halves hold 0.707; every split loses room, in the bulk (3/2) and on our plane (2); halves 0.5 there"
    p = 1.0 if 'split' in MUT else 1.5
    f = lambda x, q: x**q + (1 - x)**q
    xs = np.linspace(1e-6, .5, 4001)
    return near(f(.5, p), .70711, 1e-4) and all(f(x, p) < 1 for x in xs) and near(f(.5, 2), .5, 1e-9) \
        and f(1e-6, p) > .99999          # a crumb loses next to nothing: 0.29 is for halves only
def k02():
    "one-to-one law: m given ends of d, odds m/d on the mean, exact for every unitary"
    rng = np.random.default_rng(960); d, m = 64, 5
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); U, _ = np.linalg.qr(z)
    q = (abs(U[:m, :])**2).sum() / d
    return near(q, (m + (1 if 'count' in MUT else 0)) / d, 1e-9)
def k03():
    ("'one in 2^x at the most' is for one given state of the piece: with four states and x = 2 a one-to-one law "
     "does it surely")
    hole, left, piece = 2**6, 2**4, (1 if 'onestate' in MUT else 4)
    return min(1.0, left * piece / hole) == 1.0 and left * 1 / hole == 2.0**-2
def loose(kinds=1.0):
    x = 3 * S / (4 * math.pi)                                  # E r / hc-bar
    return (4 / 3) * x**.75 * (kinds * math.pi**2 / 15 * 4 * math.pi / 3)**.25 / S
def lanes_in(clocks, lanes): return math.sqrt(lanes * clocks / (4 * S))
def k04():
    "within a clock or so, as many pieces as you like: 5e-8 N (light), 1.4e-7 N (every kind), 7e-10 N on the lines"
    g = 1.0 if 'kinds' in MUT else 106.75 / 2
    a, b = loose(), loose(g); c = lanes_in(1, 1.9e9 * 8 * 2)
    return near(a, 5.1e-8) and near(b, 1.4e-7) and 4e-10 < c < 9e-10
def k05():
    "tries since the sky began: 143; 139 off N"
    yr = 3.156e7; age = 13.8e9 * yr
    v = [math.log2(age / (r_of(E) / C)) for E, _ in PAIR]
    if 'age' in MUT: v = [x + 5 for x in v]
    return abs(v[0] - 143) < 1 and abs(v[1] - 139) < 1
def k06():
    "pieces on the lanes: 0.292 a bit full (7.3e27), 0.584 from a hole left alone (1.46e28); 3.4 and 1.7 bits each"
    n_per_nat = (LN2 / math.pi) / (math.pi / 6); a = n_per_nat * LN2; b = 2 * a
    if 'pieces' in MUT: b = a
    return near(a, .2921, 1e-3) and near(a * NB, 7.3e27, .01) and near(b * NB, 1.46e28, .01) and near(1 / a, 3.42,
        .01) and near(1 / b, 1.71, .01)
def k07():
    "leaving 0.15 to 0.29 us; ms: 5 to 10e18; 2 to 4e20 clocks"
    v = [(t * 1e-6 / (r_of(PAIR[0][0]) / C), t * 1e-3 / (r_of(PAIR[1][0]) / C)) for t in (.15, .29)]
    if 'leave' in MUT: v = [(a * 3, b * 3) for a, b in v]
    return 4.5e18 < v[0][0] < 6e18 and 9e18 < v[1][0] < 1.1e19 and 2e20 < v[0][1] < 2.3e20 and 3.7e20 < v[1][1] < 4.3e20
def ent(psi, dims, keep):
    t = psi.reshape(dims); rest = [i for i in range(len(dims)) if i not in keep]
    M = np.transpose(t, list(keep) + rest).reshape(int(np.prod([dims[i] for i in keep])), -1)
    s = np.linalg.svd(M, compute_uv=False)**2; s = s[s > 1e-14]; return float(-(s * np.log2(s)).sum())
def shared(R, hole, a, b, seed):
    "R qubits shared, stirred into hole + a (n's glow) + b (ours)"
    rng = np.random.default_rng(seed); d = 2**(hole + a + b)
    z = rng.normal(size=(d, 2**R)) + 1j * rng.normal(size=(d, 2**R)); q, _ = np.linalg.qr(z)
    return (q / math.sqrt(2**R)).reshape(-1), [2**hole, 2**a, 2**b, 2**R]
def k08():
    "out and in hold 2N between them, exact, at every step; run on 3 shared bits in 9"
    tot = []
    for a in range(0, 10):
        psi, _ = shared(3, 9, 0, 0, 7); dims = [2**a, 2**(9 - a), 8]
        def I(i): return ent(psi, dims, [2]) + ent(psi, dims, [i]) - ent(psi, dims, [i, 2])
        tot.append(I(0) + (0 if 'sum' in MUT else I(1)))
    return all(abs(t - 6) < 1e-8 for t in tot)
def k09():
    ("not all the pieces have to come: with our half of the glow kept here n has all 2N but a hair; run: hole 6, "
     "glow 2 to n and 1 to us, list 3 (bits)")
    big = []
    for g in (2, 1.5, .732, math.sqrt(2)):
        n = bits(1 + g / 2, g / 2); us = bits(g / 2, 1 + g / 2); big.append(abs(n[0] - 1) < 1e-12 and abs(us[1]) < 1e-12)
    lost = 3 if 'ours' in MUT else 1
    psi, dims = shared(3, 6, 2, lost, 11)
    us = ent(psi, dims, [2]) + ent(psi, dims, [3]) - ent(psi, dims, [2, 3])
    return all(big) and us < .06 and near(outlets(2, False), math.sqrt(2), 1e-9)
T5 = {('pieces', False): {2: (0, .5), 3: (0, .04), 4: (0, 0), 8: (0, 0), 27: (0, 0)},
      ('hole', False): {2: (1, 1), 3: (.42, .71), 4: (0, .5), 8: (0, 0), 27: (0, 0)},
      ('hole', True): {2: (1, 1), 3: (.67, .83), 4: (.38, .69), 8: (0, .25), 27: (0, 0)}}
def k10():
    "the page's table in 5, every number"
    return all(abs(table(k, m, g)[i] - v[i]) < .0051 for (m, g), row in T5.items() for k,
        v in row.items() for i in (0, 1))
def k11():
    ("'from four places on nothing' is the fixed hole's; one that grows gives 0.38 at four, 0.13 at five, nothing "
     "from six")
    v = [table(k, 'hole', True)[0] for k in (4, 5, 6)]
    if 'grown' in MUT: v = [table(k, 'hole', False)[0] for k in (4, 5, 6)]
    return near(v[0], .382, .01) and near(v[1], .130, .02) and v[2] == 0 and table(4, 'hole')[0] < 1e-9 and table(3,
        'hole')[0] < 1
def k12():
    ("short list 0.56 N in the old hole: 0.78; 0.56 of what runs out; plane off at 0.36; 0.58 E; others 0.19; "
     "0.43 of our lines; 0.73")
    L = 1.4 / 2.5; a = (1 + L) / 2; b = L
    if 'short' in MUT: L = .7
    d = lambda y: (1 - y) / (1 + y) - y / math.sqrt(2 + y); h = lambda y: 1 - y / math.sqrt(2 + y)
    y1 = root(lambda y: d(y) - L, 0, 1); y2 = root(lambda y: d(y) - (2 * L - 1), 0, 1); y3 = root(lambda y: h(y) - L,
        0, 2)
    return near(a, .78, 1e-6) and near(b, .56, 1e-6) and near(((1 - L) / 2)**(2 / 3), .364,
        .01) and near((1 - L)**(2 / 3), .5785, .01) \
        and near(y1, .19, .03) and near(y2, .43, .02) and near(y3, .73, .02)
def k13():
    ("whole against pieces: neither is the better one. n's part p: whole comes with chance p, pieces with spare 1 "
     "over the line, 0 under; without spare never")
    L = .56; line = (1 + L) / 2
    out = []
    for p in (.125, .5, .7, .9, 1 - 1e-9):
        whole, spare, bare = p, float(p > line), (1.0 if p == 1 else 0.0)
        if 'better' in MUT: whole = 0
        out.append((whole > spare, whole > bare))
    return out[0] == out[1] == out[2] == (True, True) and out[3] == out[4] == (False, True)
def k14():
    ("a law for each piece by itself: all here or all there weighs 2^(1-n) midway; all to one of k alike: "
     "k^(1-n), the glow's law, each its own way")
    n = 12; tot = sum(1 for s in range(2**n) if s in (0, 2**n - 1)) / 2**n
    if 'midway' in MUT: tot *= 2
    e = [m * math.log10(k) for m in (7.3e27, 1.46e28) for k in (2, 8)]
    return tot == 2.0**(1 - n) and near(e[0], 2.2e27) and near(e[2], 4.4e27) and near(e[1], 6.6e27) and near(e[3],
        1.32e28)
def k15():
    ("a place without lines: 4 to 8e-10; 4 to 8e-9 of E (READ, estimate) beside a lined one's 0.236: harmless up "
     "to some 1e8; 1e7")
    lined = .471 / 2; f = [(.43 * lined / p, .19 * lined / p) for p in (6e-10, 6e-9)]
    if 'lines' in MUT: f = [(a * 100, b * 100) for a, b in f]
    return 5e7 < f[0][1] < f[0][0] < 3e8 and 5e6 < f[1][1] < f[1][0] < 3e7
RUL = {21: "It is either at the beginning or end position, never in between them", 57: "with no in between, which "
    "means no travel, no speed",
       68: "There is no in-between", 94: "it is a teleportation that happens instantaneously relative to the object "
                                         "teleporting",
       106: "Three distinct holds in one fluid wave motion", 136: "rebuild is likely instantaneous",
           163: "All together, one whole",
       390: "it closes when there is nothing contained within the corridor", 418: "it is still only every part of the "
           "one README",
       724: "a superposition of its state in one of two positions", 740: "the superposition collapses once the README "
           "witnesses itself in position n",
       752: "it is and it isn't over the hill until it is observe at either face", 755: "Yes, look for what takes the "
           "whole README across",
       788: "the README must complete the journey intact", 795: "a whitehole just dumped a geometric object into our "
           "universe",
       830: "for an instant it collapses and re-emerges", 833: "both are technically the same thing",
           849: "still less than a blink of an eye",
       877: "so one magnetic charge or pole sets all the rest", 940: "162 and 163 can be superseded if the math "
           "demands it",
       960: '"As one whole" is your 163 as I read it'}
def items():
    t = open(D68 + 'M-RULINGS-2026-10-03.md', encoding='utf-8').read(); out = {}
    for m in re.finditer(r'(?ms)^(\d+)\. .*?(?=^\d+\. |\Z)', t): out.setdefault(int(m[1]),
        ''); out[int(m[1])] += ' '.join(m[0].split())
    return out
def k16():
    "M's own words, each in its own item"
    it = items()
    if 'quote' in MUT: it[21] = it[22]
    return all(w in it[n] for n, w in RUL.items())
def k17():
    "a split of any size: (u^2+v^2)^3 - (u^3+v^3)^2 = u^2 v^2 (2u^2 + 2v^2 + (u-v)^2)"
    c = 1 if 'poly' in MUT else 2
    return all((u*u + v*v)**3 - (u**3 + v**3)**2 == u*u*v*v*(2*u*u + c*v*v + (u - v)**2) for u in range(1,
        25) for v in range(1, 25))
CH = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17]
MS = {'split': k01, 'count': k02, 'onestate': k03, 'kinds': k04, 'age': k05, 'pieces': k06, 'leave': k07, 'sum': k08,
    'ours': k09, 'glow': k10,
      'grown': k11, 'short': k12, 'better': k13, 'midway': k14, 'lines': k15, 'quote': k16, 'poly': k17}
def selftest():
    ok = 0
    for f in CH:
        r = bool(f()); ok += r; print('ok  ' if r else 'FAIL', f.__name__, f.__doc__)
    print(ok, 'of', len(CH)); return ok == len(CH)
def mutants():
    c = 0
    for m, f in MS.items():
        MUT.clear(); MUT.add(m); r = bool(f()); MUT.clear(); c += not r; print('caught' if not r else 'MISSED', m)
    print(c, 'of', len(MS)); return c == len(MS)
def rows(page):
    out = []
    for l in open(page, encoding='utf-8'):
        m = re.match(r'\| \*\*In `([^`]+)`:\*\* \| (.*) \|\s*$', l)
        if m: out += [(m[1], a.replace('¦', '|'), b.replace('¦', '|')) for a, b in re.findall(r'«(.*?)» → «(.*?)»(?= '
            r'· «| \| *$|$)', m[2])]
    return out
def words():
    p = D68 + 'CHECK-ONEWHOLE-960.md'; t = open(p, encoding='utf-8').read(); L = t.rstrip('\n').split('\n'); bad = 0
    long = [i for i, l in enumerate(L, 1) if len(l) > 121 and not l.startswith('|')]
    print('lines', len(L), 'too long', long); bad += len(L) > 100 or bool(long)
    fm = t[t.rindex('**For M, in plain words.**'):].split(); print('for M', len(fm),
        'words with the heading'); bad += len(fm) > 130
    flat = lambda s: ' '.join(re.sub(r'\n(> ?|\|)', '\n', s).split()); n = 0
    for f, a, b in rows(p):                    # the new words stand once each in the pages they name
        if f.startswith(('M-RULINGS', 'WARPTHEOREM')) or f.endswith('.html'): continue
        b = b.replace('| |', '|'); b = re.sub(r'^[|>] ', '', b); s = flat(open(D68 + f, encoding='utf-8').read())
        n += 1; c = s.replace('| |', '|').count(flat(b))
        if c != 1: bad += 1; print('BAD', f, c, b[:90])
    print(n, 'new texts;', 'fine' if not bad else 'NOT fine'); return not bad
def lean():
    exe = next((p for p in (os.environ.get('LEAN', ''), '/root/sci/bin/lean/lean') if p and os.path.exists(p)), None)
    if not exe:
        import shutil; exe = shutil.which('lean')
    if not exe: print('no lean here'); return False
    src = open(HERE + '/CheckOneWhole960.lean', encoding='utf-8').read()
    def run(s):
        f = HERE + '/_t.lean'; open(f, 'w', encoding='utf-8').write(s); r = subprocess.run([exe, f],
            capture_output=True, text=True, timeout=50); os.remove(f)
        return r.returncode == 0 and 'sorry' not in r.stdout + r.stderr, r.stdout[:600]
    names = re.findall(r'^theorem (\w+)', src, re.M)
    g = run(src.replace('end CheckOneWhole960',
        ''.join('#print axioms %s\n' % n for n in names) + 'end CheckOneWhole960'))
    print(len(names), 'theorems', 'accepted' if g[0] else 'REFUSED', '' if g[0] else g[1])
    FALSE = [('(2 * u ^ 2 + 2 * v ^ 2', '(2 * u ^ 2 + 3 * v ^ 2'), ('2 * y ≤ g → n + y', '2 * y ≤ g + 2 → n + y'),
             ('g - y) : 2 * y ≤ g', 'g - y) : 2 * y < g'), ('atn = 2 * N - els', 'atn = 2 * N')]
    c = 0
    for a, b in FALSE:
        assert src.count(a) == 1, a
        c += not run(src.replace(a, b, 1))[0]
    print('broken copies refused', c, 'of', len(FALSE)); return g[0] and c == len(FALSE)
if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    sys.exit(0 if {'--selftest': selftest, '--mutants': mutants, '--words': words, '--lean': lean}[a]() else 1)
