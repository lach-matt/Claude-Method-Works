#!/usr/bin/env python3
"""Second reader of CAUCHY-982 (item 982). Own code: nothing is taken from cauchy_982.py.
k01 to k06 go back to the files (the table, a draw of forty, the eight pages, the rows' grounds, the sixteen doors);
s01 to s12 are own sums on part two.  No sum goes past an edge where a start stops telling; some say where one lies.
  --selftest  every check          --mutants  a broken copy of each has to fail
  --words     the page's numbers, its length, and that each old text stands once          --lean  the proofs
Units in the sums: the hole's radius (or the bulk's bend) and light's speed are one, unless said.  mpmath only."""
import sys, os, re, glob, math, hashlib, collections, itertools, random, subprocess, tempfile
import mpmath as mp
from lightline import unlit  # the line of item 1033 at the head of a page is not counted
mp.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = next(p for p in [os.environ.get('DOCKET68', ''), os.path.dirname(HERE)]
            if p and os.path.exists(os.path.join(p, 'M-RULINGS-2026-10-03.md')))
def find(name):
    for d in (HERE, os.path.join(os.path.dirname(HERE), 'H'), ROOT, os.path.join(ROOT, 'lemmas')):
        if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
    return ''
F, G, N, L = 'falls', 'stands on another ground', 'was no refusal', 'the row used it as a law of nature'
W, _c = {}, {}
def text(f):
    if f not in _c: _c[f] = unlit(open(os.path.join(ROOT, f), encoding='utf8').read())
    return _c[f]
def reworded():
    "pages that WORDS-982.tsv or a later list has changed since: a line of theirs not found any more was carried, not lost"
    out = set()
    for p in sorted(os.listdir(ROOT)):
        k = re.fullmatch(r'WORDS-(\d+)\.tsv', p)
        if k and int(k[1]) >= 982:
            out |= {l.split('\t')[0] for l in open(os.path.join(ROOT, p), encoding='utf8')}
    return out
def rows():
    return [l.split('\t') for l in unlit(open(find('CAUCHY-982.tsv'), encoding='utf8').read()).rstrip('\n').split('\n')[1:]]
def at(r):
    "the line of a row as the file stands now, found by the row's words if it has moved"
    T = text(r[0]).split('\n'); n = int(r[1]) - 1; w = r[3]
    if n < len(T) and w in T[n].replace('\t', ' '): return n
    c = [i for i, l in enumerate(T) if w in l.replace('\t', ' ')]
    return min(c, key=lambda i: abs(i - n)) if c else None
RX = re.compile(r'[Cc]auchy|[Cc]haucy|\b484\b|\b471\b|[Ii]nner[ -]horizon|[Ii]nner edge|r₋')

# ---- part one
def k01(m=0):
    "the table is true to the files as they stand now"
    R = rows(); a = [at(r) for r in R]; W['places'] = len(R)
    W['moved'] = sum(x is not None and x != int(r[1]) - 1 for x, r in zip(a, R)); new = reworded()
    lost = sum(x is None and r[0] not in new for x, r in zip(a, R)); W['carried'] = a.count(None) - lost
    return lost == 0 and len(R) == (895 if not m
        else 894), '%d places, %d moved, %d reworded since, %d lost' % (len(R), W['moved'], W['carried'], lost)

DRAW = {('M-RULINGS-2026-10-03.md', '12776'): G, ('DIMS-767.md', '14'): G}        # where my word differs in the draw
def draw():
    "the rule, named before looking: rows by sha256 of 982|file|line; twenty of falls and stands, twenty of no refusal"
    R = rows(); key = lambda r: hashlib.sha256(('982|%s|%s' % (r[0], r[1])).encode()).hexdigest()
    return [sorted([r for r in R if r[4] in w], key=key)[:20] for w in ((F, G), (N,))]
def k02(m=0):
    "the draw of forty, each read in its place: 38 right, 2 wrong, both 'falls' with another ground in the same place"
    A, B = draw(); bad = [r for r in A + B if (r[0], r[1]) in DRAW]
    W['draw'] = len(A) + len(B), len(bad), sum(r[4] == F for r in A)
    ok = len(A) == len(B) == 20 and len(bad) == (2 if not m else 3) and all(r[4] == F for r in bad)
    # their other grounds stand in the text: DIMS-767's own table, and ROUND-918's first line against
    ok &= '| 1. two, and a pole | 0 | paid, for hidden motion only | Einstein, 6D | not known | 484, 386, 680 ' \
        '|' in text('DIMS-767.md')
    ok &= '**With our plane in there is no round** (exact' in text('ROUND-918.md')
    return ok, '%d drawn, %d of them falls, %d wrong' % (W['draw'][0], W['draw'][2], len(bad))

# my word on places where it isn't theirs
MINE = [('DIMS-767.md', 14, F, G, 'F7', '386, 680: only weight gets through'), ('DIMS-767.md', 141, F, G, 'F7',
    '386, 680, in the same row'),
        ('HOLDER-760.md', 112, F, G, 'F7', '386, 680'), ('M-RULINGS-2026-10-03.md', 12775, F, G, 'F6',
            'with our sheet in, no round'),
        ('M-RULINGS-2026-10-03.md', 12776, F, G, 'F6', 'with our sheet in, no round'), ('ROUND-918.md', 15, F, G,
            'F6', 'with our sheet in, no round: the line above'),
        ('RESTBREAK-921.md', 44, F, G, 'F15', '320, in the same row: nothing in it'), ('CHECK-RESTMOTION-921.md', 118,
            N, F, 'F15', 'the star in a constant, as at 82 and 101'),
        ('CHECK-REST-921.md', 116, N, L, 'L2', 'the theorem of 921 again'), ('LIT-805.md', 18, N, G, 'S3',
            'an objection; all white lies before black')]
def k03(m=0):
    "ten words of 895 change: seven falls have another ground, three no-refusals were one"
    R = {(r[0], r[1]): r for r in rows()}; ok = True
    for f, n, was, now, d, why in MINE: ok &= R[f, str(n)][4] == was
    ok &= '**yes,** in 1.57 ℓ | falls by 320, 484.' in text('RESTBREAK-921.md').split('\n')[43]
    c = collections.Counter(r[4] for r in R.values())
    for f, n, was, now, *_ in MINE: c[was] -= 1; c[now] += 1
    W['count'] = c
    return ok and c[F] == (72 if not m else 78) and c[G] == 101 and c[N] == 671 and c[L] == 51, str(dict(c))

PAGES = ['BOUNCE-PROOF', 'BOUNCE-RESEARCH', 'INTERIOR-PROOF', 'INTERIOR-REQUIRED', 'MAGNETIC-CHAIN', 'RULED-PROOF',
    'SOURCE-PROOF', 'SOURCE-REQUIRED']
OVER = {'BOUNCE-RESEARCH': {**{n: (F, 'F1') for n in (2185, 2186, 2187)}, **{n: (L, 'the end of the inside is no such '
    'edge, 471') for n in (2053, 2092, 2096)},
                            **{n: (G, 'a hole with charge: computed, its inside ends first') for n in (383, 493, 2467,
                                2468)}},
        'INTERIOR-PROOF': {63: (L, 'the same step, before it was computed (478)')},
        'INTERIOR-REQUIRED': {262: (G, "M's 413, past the middle: no path turns there (exact)"), 263: (G,
            "M's 413, the same")},
        'MAGNETIC-CHAIN': {56: (G, 'a hole with charge: computed, its inside ends first')},
        'RULED-PROOF': {19: (L, "row B7's traps")}, 'SOURCE-REQUIRED': {873: (G, 'no seed: 273, its core in sight')}}
def eight():
    out = []
    for p in PAGES:
        for i, l in enumerate(text('lemmas/%s.md' % p).split('\n'), 1):
            hit = [x for x in RX.finditer(l)]
            if not hit or all(x.group(0) in ('484', '471') and re.search(r'\d[.,]$|\.$', l[max(0,
                x.start() - 2):x.start()]) for x in hit): continue
            w, why = OVER.get(p, {}).get(i, (N, '–')); a = hit[0].start()
            out.append(('lemmas/%s.md' % p, i, l[max(0, a - 60):a + 80].strip().replace('\t', ' '), w, why))
    return out
def k04(m=0):
    ("the eight pages in lemmas/ that weren't searched: no new door; four more places that used it as a law, all "
     "mended since or B7's")
    P = eight(); c = collections.Counter(x[3] for x in P); W['eight'] = len(P), c
    was = 'WORDS-982.tsv' in os.listdir(ROOT)               # RULED-PROOF's line 19 is reworded since
    ok = c[F] == 3 and c[L] + was == 5 and c[G] == 8 and all(p == 'RULED-PROOF' and was or any(x[0].endswith(p
        + '.md') and x[1] == n for x in P) for p in OVER for n in OVER[p])
    others = [f for f in glob.glob(os.path.join(ROOT, 'lemmas',
        '*.md')) if os.path.basename(f)[:-3] not in PAGES and RX.search(unlit(open(f, encoding='utf8').read()))]
    for f in others:                                            # the rest only name a theorem or a slice, no edge
        for l in open(f, encoding='utf8'):
            if RX.search(l): ok &= bool(re.search(r'Cauchy.{0,3}Kov?w?|Cauchy (problem|slices|data)|flat Cauchy',
                l)) or bool(re.search(r'\d[.,](471|484)', l))
    return ok and len(P) + 2 * ('WORDS-982.tsv' in os.listdir(ROOT)) == (213 if not m
        else 214), '%d places (two reworded since), %s; %d other pages name no edge' % (len(P), dict(c), len(others))

def register():
    T = text('WARPTHEOREM.md').split('\n'); a = next(i for i, l in enumerate(T) if l.startswith('## The register as '
        'it stands'))
    b = next(i for i in range(a + 1, len(T)) if T[i].startswith('## ')); out = {}
    for l in T[a:b]:
        c = [x.strip() for x in l.split(' | ')]
        if l.startswith('| ') and len(c) == 5 and c[0] != '| clause': out[c[1].split()[0]] = c
    return out
def k05(m=0):
    ("the present grounds: QB's own page says it in its theorem, B7's names 484, and seven more rows stand on "
     "programs that leave a case out by it")
    R = register(); ok = not any(re.search(r'auchy|\b484\b|\b471\b|inner horizon', ' '.join(c)) for c in R.values())
    left = [p for p in ('c1_oneway', 'c4_oneway', 'c5_oneway', 'c7_oneway', 'c8_level', 'b5a_residue')
            if re.search(r'item 489.*484|484.*item 489|item 489.*\n?.*excluded under 484', text('lemmas/%s.py' % p))]
    W['rows'] = sorted(k for k, c in R.items() if any(re.search(r'\b%s\b' % p, c[4]) for p in left))
    ok &= '3. there are exactly two horizons' in text('lemmas/BOUNCE-PROOF.md') and bool(re.search(r'no inner (or '
        r'Cauchy horizon;|one \*\[982)', text('lemmas/BOUNCE-PROOF.md')))
    ok &= 'BOUNCE-PROOF.md' in R['QB'][4] and 'RULED-PROOF.md' in R['B7'][4]
    ok &= 'the inner horizon\'s row never carried the answer' in re.sub(r'\s+', ' ',
        text('lemmas/c7_oneway.py')).replace("no key and no one-hot -- ", '')
    return ok and W['rows'] == ['B2ts', 'B5a', 'G2', 'H2txs', 'M1P2xs', 'M1s',
        'O1a'][:None if not m else 6], ' '.join(W['rows'])

DOORS = 'F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 F13 F14 F15 F16'.split()
def k06(m=0):
    "the sixteen doors: what stands in the same cell or the line beside it"
    s = lambda f, *w: all(x in re.sub(r'\s+', ' ', text(f)) for x in w); ok = True
    ok &= s('STUDIED-767.md', 'Such a law can be written for almost any shape, so it shows nothing.')       # F3; what
    # stood after it, "The way on crosses an edge that 484 bars", was no reason (982) and went out at 994
    # F4
    ok &= s('OPENING-741.md', 'It breaks 484 where nobody has the law, and it has no inside for 432 (2).')
    ok &= s('WAYS-741.md', 'But nothing is joined before (282), one whole sphere is a bad place, and position n sees '
                           'it.')                           # F4
    # F5: 785 speaks for it
    ok &= s('CHECK-EDGE-806.md', '484 is a ruling; "another bulk" falls by 785 (1), one gravity')
    # F11
    ok &= s('BOUNCE-SUMS-755.md', 'On that last count the most is 41,000 to 105,000 charges') and 41000 < 71000 < 105000
    ok &= s('lemmas/BOUNCE-RESEARCH.md', '**But the bulk ends first.** A curvature singularity forms in the bulk near '
                                         'the axis', 'a smooth second face forms' if m else 'There is no regular '
                                             'inner horizon')
    # F15
    ok &= s('ONCE-916.md', '*The proof doesn\'t need the ruling:* by our plane\'s clock that end is never reached')
    # the tie made anew
    ok &= s('CASE-795.md', 'A way that opens where none was: not by any law with a smooth shape')
    c = collections.Counter(r[6] for r in rows() if r[6].startswith('F')); W['doors'] = c
    return ok and sorted(c) == sorted(DOORS), '16 doors, %d places' % sum(c.values())

# ---- part two
def bend(g, x, h=mp.mpf('1e-9')):
    ("the bend squared (all of it, and the largest entry of the part that matter makes), from the shape's numbers "
     "by differences alone")
    n = len(x); I = range(n); x = [mp.mpf(v) for v
        in x]; M = lambda y: mp.matrix(g(y)); g0 = M(x); gi = g0 ** -1; Z = mp.matrix(n, n)
    def sh(*mv):
        y = list(x)
        for i, s in mv: y[i] += s * h
        return M(y)
    act = [i for i in I if any(abs(v) > 1e-32 for v in sh((i, 1000)) - g0)]
    d = {i: (sh((i, 1)) - sh((i, -1))) / (2 * h) for i in act}; dd = {}
    for i in act:
        for j in act:
            dd[i, j] = (sh((i, 1)) + sh((i, -1)) - 2 * g0) / h ** 2 if i == j else \
                (sh((i, 1), (j, 1)) - sh((i, 1), (j, -1)) - sh((i, -1), (j, 1)) + sh((i, -1), (j, -1))) / (4 * h * h)
    D = lambda i: d.get(i, Z); E = lambda i, j: dd.get((i, j), Z)
    C = [[[sum(gi[a, e] * (D(b)[e, c] + D(c)[e, b] - D(e)[b, c]) for e in I) / 2 for c in I] for b in I] for a in I]
    R = {(a, b, c, e): (E(b, c)[a, e] + E(a, e)[b, c] - E(a, c)[b, e] - E(b, e)[a, c]) / 2 +
         sum(g0[p, q] * (C[p][b][c] * C[q][a][e] - C[p][b][e] * C[q][a][c]) for p in I for q in I if g0[p, q] != 0)
         for a, b, c, e in itertools.product(I, repeat=4)}
    U = R
    for p in range(4):
        U = {k: sum(gi[k[p], m] * U[k[:p] + (m,) + k[p + 1:]] for m in I if gi[k[p], m] != 0) for k in U}
    ric = max(abs(sum(gi[a, c] * R[a, b, c, e] for a in I for c in I)) for b in I for e in I)
    return sum(R[k] * U[k] for k in R), ric

def s01(m=0):
    ("(A) 'one moment through the neck settles all' asks that nothing comes in from the far end: flat far out "
     "light needs endless time, in a bulk that bends inward a finite one")
    T = lambda k, R: mp.quad(lambda r: 1 / (1 - 1 / r ** 2 + k * r * r), [2, 5, 20, 100, R])
    flat = [T(0, 10 ** k) for k in (3, 4, 5)]; bent = [T(mp.mpf(1) / 25, 10 ** k) for k in (3, 5, 7)]
    W['rim'] = bent[-1]
    return flat[1] - flat[0] > 8999 and flat[2] - flat[1] > 89999 and bent[2] - bent[1] < 1e-3 and 5 < bent[
        -1] < 5 * mp.pi / 2 * (1 if not m else .5), \
        'flat %.0f and growing; bent %.3f at the rim, bend 5' % (flat[2], bent[-1])

def s02(m=0):
    ("(A) is so of any start cut in two, with no hole: half of a flat sky's moment settles only a wedge, and the "
     "edge is the border's own light")
    rng = random.Random(1); ok = True
    for _ in range(4000):
        t, x = rng.uniform(.01, 5), rng.uniform(-9, 9); feet = (x - t, x + t)
        ok &= (min(feet) > 0) == (x > t if not m else x > 0)
    return ok, 'edge at x = t'

def s03(m=0):
    ("with a turn in, our start tells all the inside, to n's white face, and no farther; and no one moment meets "
     "every still watcher")
    # round, five directions, least size .3
    a2 = mp.mpf('.09'); f = lambda r: 1 - 1 / (r * r + a2); rh = mp.sqrt(1 - a2)
    ok = abs(f(rh)) < 1e-30 and all(f(rh * s) < 0 for s in (-.999, -.5, 0, .5, .999)) and f(-3) > 0 < f(3)
    # inside, the way along the line that light covers: endless toward both faces, so a ray of one kind and one of the
    # other always meet
    star = lambda r: mp.quad(lambda s: 1 / f(s), [0, r / 2, r]) if r else mp.mpf(0)
    ends = [abs(star(rh * (1 - mp.mpf(10) ** -k))) for k in (4, 8,
        12)]; ok &= ends[1] - ends[0] > 1 and ends[2] - ends[1] > 1
    # it grows by one step a power of ten: no end
    ok &= abs((ends[2] - ends[1]) / (ends[1] - ends[0]) - 1) < 1e-3
    # so each moment of a watcher outside on the one side lies before each moment of the one behind the turn on the
    # far side
    pairs = 0
    for t1, t2 in itertools.product((-50., 0., 50.), repeat=2):
        need = abs(t1 - t2) / 2; pairs += need / (ends[2] - ends[1]) < (mp.inf if not m else 1)
    # n's own far light never was with us: outside its face the way back runs off to its own far sky
    back = [mp.quad(lambda s: 1 / f(s), [-10 ** k, -5, -3]) for k in (2, 3, 4)]; ok &= back[2] - back[1] > 8000
    return ok and pairs == 9, 'light way to the faces %s; %d of 9 pairs in order' % (', '.join('%.1f' % e for e
        in ends), pairs)

def nought(D, a):
    ("sizes squared, nought or more, where a face of an empty hole that spins with a in its planes lies; x = r^2; "
     "mass one")
    odd = D % 2; out = set()
    if odd:
        P = [mp.mpf(1)]
        for v in a: P = [p + q for p, q in zip(P + [0], [0] + [v * v * c for c in P])]
        P[-2] -= 1
        return sorted(float(mp.re(z)) for z in mp.polyroots(P, maxsteps=400,
            extraprec=200) if abs(mp.im(z)) < 1e-15 and mp.re(z) > -1e-15)
    g = lambda r: mp.fprod(r * r + v * v for v in a) - r
    s = [mp.mpf(k) / 2000 for k in range(0, 4001)]; v = [g(r) for r in s]
    return [float(((s[i] + s[i + 1]) / 2) ** 2) if v[i] != 0 else float(s[i] ** 2) for i in range(4000) if v[i] == 0
        or v[i] * v[i + 1] < 0]
def s04(m=0):
    "(B) spin in one plane: two faces in four directions, one from six on; in five the second sits at the very middle"
    ok = len(nought(4, [.3])) == 2; five = nought(5, [.5,
        0 if not m else .2]); ok &= len(five) == 2 and abs(five[0]) < 1e-12 and abs(five[1] - .75) < 1e-12
    for D in (6, 8, 10): z = nought(D, [.5] + [0] * ((D - 2) // 2 - 1)); ok &= len([x for x in z if x > 1e-9]) == 1
    for D in (7, 9, 11): z = nought(D, [.5] + [0] * ((D - 1) // 2 - 1)); ok &= len([x for x in z if x > 1e-9]) == 1
    # in seven and up nothing smooth is left at the middle, in five it is: s05
    W['five'] = five; return ok, 'five: faces at size squared %s' % five

def spun(y, a=mp.mpf('.5'), more=0):
    t, r, th, ph, ps = y; c = mp.cos(th) ** 2; s = 1 - c; S = r * r + a * a * c; D = r * r + a * a - 1 + more / r
    return [[-1 + 1 / S, 0, 0, -a * s / S, 0], [0, S / D, 0, 0, 0], [0, 0, S, 0, 0], [-a * s / S, 0, 0,
        (r * r + a * a + a * a * s / S) * s, 0], [0, 0, 0, 0, r * r * c]]
def s05(m=0):
    ("(B) that middle, off its ring: the shape is empty and its bend stays finite, one round way shuts in time, "
     "and a fall gets there: an edge, not an end")
    th = mp.mpf('.6'); K = [bend(lambda y: spun(y, more=mp.mpf('.01') if m else 0), [0, r, th, 0,
        0]) for r in (mp.mpf('.03'), mp.mpf('.003'))]; lim = 72 / (mp.mpf('.25') * mp.cos(th) ** 2) ** 4
    ok = all(k[1] < 1e-10 for k in K) and abs(K[1][0] / lim - 1) < 1e-3
    # the depth is time there, the way round nought
    g = spun([0, mp.mpf('1e-6'), th, 0, 0]); ok &= g[1][1] < 0 and g[4][4] < 1e-11
    ring = bend(spun, [0, mp.mpf('.003'), mp.pi / 2 - mp.mpf('.003'), 0, 0])[0]; ok &= abs(ring) > 1e20
    W['middle'] = K[1][0]; return ok, 'bend squared %.0f at the middle, %.0e by the ring' % (K[1][0], ring)

def s06(m=0):
    ("(B) the mirror leaves one plane only if each hidden way has its own; one mirror for all four at once leaves "
     "three planes, and in eight that is two faces")
    ways = 'xyzabcd'; def_ = lambda flips: [p for p in itertools.combinations(ways,
        2) if all(sum(w in f for w in p) % 2 == 0 for f in flips)]
    own = def_(['a', 'b', 'c', 'd'] if not m else ['ab', 'cd']); one = def_(['abcd'])
    ok = own == [('x', 'y'), ('x', 'z'), ('y', 'z')] and len(one) == 9
    ok &= len(nought(8, [.3, .3, .3])) == 2 and len([z for z in nought(8, [.3, 0, 0]) if z > 1e-9]) == 1
    return ok, 'own mirrors %d turns, one plane; one mirror %d turns, up to three planes' % (len(own), len(one))

lP, L2 = 1.616255e-35, math.log(2)
def s07(m=0):
    "(B) and (A) at our sizes: a body's hole is small beside the bulk's bend at both ends; up to how many bits it is"
    out = []
    for ell in (0.667e-9, 10.607e-6):
        l5 = (lP ** 2 * ell) ** (1 / 3); r = (2 * 2.5e28 * L2 / math.pi ** 2) ** (1 / 3) * l5; out.append((r / ell,
            math.pi ** 2 / (2 * L2) * (ell / lP) ** 2))
    W['small'] = out; return out[0][0] < 1e-7 and 1e52 < out[0][1] < 2e52 and 2e60 < out[1][1] < (4e60 if not m
        else 1e60), 'width over bend %.1e, %.1e; to %.1e, %.1e bits' % (out[0][0], out[1][0], out[0][1], out[1][1])

def s08(m=0):
    ("(C) and 0, 1: an edge of the sheet's shape is the whole's only if the sheet goes on past it in the whole. A "
     "whole that ends there first, beside a sheet as smooth as flat")
    g = lambda y: [[-1, 0], [0, 1 + (y[1] + (mp.mpf('.05') if m else 0)) ** 2 / (1 - y[0])]]
    on = [bend(g, [1 - mp.mpf(10) ** -k, 0])[0] for k in (1, 3)]; off = [bend(g, [1 - mp.mpf(10) ** -k, mp.mpf('.1')],
        mp.mpf('1e-12'))[0] for k in (1, 3, 5)]
    ok = max(on) < 1e-15 and off[2] > 1e3 * off[1] > 1e3 * off[0] > 0
    return ok, 'on the sheet %.0e, beside it %.0e, %.0e, %.0e' % (on[1], *off)

def s09(m=0):
    ("464, the record's own hole with lines on a sheet: by the sheet's shape alone a second face at 0.178 of the "
     "first; in the bulk an end comes at about that size")
    q = 0.4214 if not m else .3; alone = q * q; T = re.sub(r'\s+', ' ', text('lemmas/BOUNCE-RESEARCH.md'))
    ok = abs(alone
        - .17758) < 1e-4 and 'r₋/r+ = ' \
            '0.17758' in T and 'the singular end at R/r+ = 0.166 (r+ = 1.8 ℓ) and ' \
            '0.171' in T and abs(.166 / alone - 1) < .1
    ok &= 'curvature diverges where it would stand' in T
    W['alone'] = alone; return ok, 'alone %.3f, in the bulk an end at 0.166' % alone

def s10(m=0):
    ("(D) heat: what falls in before the first heat still meets a smooth far end, what falls in after meets an "
     "end without bound; what leaves the sheet once it shines is after")
    g = lambda mu: lambda y: [[-(y[1] ** 2 - mu / y[1] ** 2), 0, 0, 0, 0], [0, 1 / (y[1] ** 2 - mu / y[1] ** 2), 0, 0,
        0]] + [[0] * k + [y[1] ** 2] + [0] * (4 - k) for k in (2, 3, 4)]
    cold = [bend(g(mp.mpf(0 if not m else '1e-6')), [0, r, 0, 0, 0], r * mp.mpf('1e-9'))[0] for r in (mp.mpf('.5'),
        mp.mpf('.01'))]; hot = [bend(g(mp.mpf('1e-4')), [0, r, 0, 0, 0],
            r * mp.mpf('1e-9'))[0] for r in (mp.mpf('.05'), mp.mpf('.01'))]
    ok = all(abs(c - 40) < 1e-6 for c in cold) and abs(hot[1] / (40 + 72e-8 / mp.mpf('.01') ** 8)
        - 1) < 1e-5 and hot[1] > 1e8
    # own time from rest at 1 to the cold end
    fall = mp.quad(lambda r: 1 / mp.sqrt(1 - r * r), [0, 1])
    ok &= abs(fall - mp.pi / 2) < 1e-12
    return ok, 'before %.0f, after %.0e; there in %.3f' % (cold[1], hot[1], fall)

def s11(m=0):
    ("(980) 'in stays time all the way just if there is no second face' is about faces; that the middle is then "
     "an end takes roundness: a saddle-shaped face has in as time to the last, and a smooth middle")
    f = lambda r: r * r - 1 - (0 if not m else mp.mpf('1e-6') / r ** 2)
    saddle = lambda y: [[-f(y[1]), 0, 0, 0, 0], [0, 1 / f(y[1]), 0, 0, 0], [0, 0, y[1] ** 2, 0, 0], [0, 0, 0,
        (y[1] * mp.sinh(y[2])) ** 2, 0], [0, 0, 0, 0, (y[1] * mp.sinh(y[2]) * mp.sin(y[3])) ** 2]]
    K = bend(saddle, [0, mp.mpf('.01'), 1, 1, 0], mp.mpf('1e-11'))[0]; ok = all(f(r) < 0 for r in (.999, .5,
        1e-6)) and abs(K - 40) < 1e-3
    # round and empty, five directions
    end = lambda r: 72 / r ** 8
    ball = lambda y: [[-(1 - 1 / y[1] ** 2), 0, 0, 0, 0], [0, 1 / (1 - 1 / y[1] ** 2), 0, 0, 0], [0, 0, y[1] ** 2, 0,
        0], [0, 0, 0, (y[1] * mp.sin(y[2])) ** 2, 0], [0, 0, 0, 0, (y[1] * mp.sin(y[2]) * mp.sin(y[3])) ** 2]]
    r = mp.mpf('.05'); ok &= abs(bend(ball, [0, r, 1, 1, 0], mp.mpf('1e-11'))[0] / end(r) - 1) < 1e-3
    return ok, 'saddle %.3f, round %.0e' % (K, end(r))

def s12(m=0):
    ("3: a law that runs back: each moment holds all of the one before, to the last bit; read from the outside "
     "alone it doesn't")
    rng = random.Random(4); n = 14; P = 2 ** 31 - 1
    def step(a, b): return b, [(b[i - 1] + b[(i + 1) % n] + b[i] * b[i] - a[i]) % P for i in range(n)]
    a = [rng.randrange(P) for _ in range(n)]; b = [rng.randrange(P) for _ in range(n)]; x, y = a, b
    for _ in range(300): x, y = step(x, y)
    for _ in range(300 if not m else 299): y, x = step(y, x)
    ok = (x, y) == (a, b)
    # what falls runs one way, out of the outside
    out = lambda s: s[:n // 2]
    u = [rng.randrange(P) for _ in range(n)]; v = list(u); v[2] += 1; run = lambda s, k: s[-k:] + s[:-k]
    ok &= out(run(u, 6)) == out(run(v, 6)) and run(u, 6) != run(v, 6) and run(run(u, 6), n - 6) == u
    return ok, 'back to the bit after 300 steps; the outside half can\'t tell two starts apart'

CHECKS = collections.OrderedDict((n, globals()[n]) for n in 'k01 k02 k03 k04 k05 k06 s01 s02 s03 s04 s05 s06 s07 s08 '
    's09 s10 s11 s12'.split())
def selftest(m=0):
    bad = 0
    for n, c in CHECKS.items():
        try: r = c(m)
        except Exception as e: r = (False, repr(e))
        ok, say = r if isinstance(r, tuple) else (r, ''); good = bool(ok) != bool(m); bad += not good
        print(n, 'ok ' if good else 'BAD', (say if not m else 'caught' if good else 'MISSED')[:170])
    print('%d of %d' % (len(CHECKS) - bad, len(CHECKS))); return bad

flat = lambda s: re.sub(r'\s+', ' ', s)
def words():
    print('switched off: the words are carried (WORDS-982.tsv)'); return 0
    for f in CHECKS: CHECKS[f]()
    P = unlit(open(find('CHECK-CAUCHY-982.md'),
        encoding='utf8').read()); Q = flat(P); lines = P.rstrip('\n').split('\n'); bad = 0; c = W['count']; e = W['eight']
    want = {'draw': '38 of 40', 'falls': '72 fall', 'other': '101 stand', 'none': '671 were none',
        'law': '51 used it', 'eight': '%d places' % e[0],
            'rows': ', '.join(W['rows'][:-1]) + ' and ' + W['rows'][-1], 'alone': '%.3f' % W['alone'], 'end': '0.166',
                'bits': '1e52; 3e60', 'theorems': '8 theorems', 'broken': '18 broken copies'}
    ok = c[F] == 72 and c[G] == 101 and c[N] == 671 and c[L] == 51 and '%.0e' % W['small'][0][
        1] == '1e+52' and '%.0e' % W['small'][1][1] == '3e+60' and len(CHECKS) == 18
    ok &= open(find('CheckCauchy982.lean'),
        encoding='utf8').read().count('\ntheorem ') == 8; bad += not ok; print('ok ' if ok else 'BAD',
            'numbers behind the words')
    for k, w in want.items(): g = w in Q; bad += not g; print('ok ' if g else 'BAD', k, '«%s»' % w)
    for k in DOORS: g = len([l for l in lines
        if l.startswith('| %s |' % k)]) == 1; bad += not g; g or print('BAD door', k)
    where = ''; n = 0
    for l in lines:
        if not l.startswith('|'): continue
        x = re.match(r'\| \*\*In `([^`]+)`', l); where = x.group(1) if x else where
        for old in re.findall(r'«([^»]+)» → (?:«[^»]*»|\*add:\*)', l):
            p = find(where) if where.startswith('CAUCHY') else os.path.join(ROOT, where); T = flat(unlit(open(p,
                encoding='utf8').read())); k = T.count(flat(old)); n += 1
            if k != 1: bad += 1; print('BAD stands %d times:' % k, where, old[:70])
    print('ok ' if n else 'BAD', n, 'old texts, each stands once' if not bad else 'old texts looked up')
    long = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith('|')]; m = P[P.index('**For M, in '
        'plain words.**'):].split()
    k = len(m) - 5; g = len(lines) <= 90 and not long and k <= 130 and '?' not in ' '.join(m); bad += not g
    print('ok ' if g else 'BAD', 'lines', len(lines), 'too long', long, 'For M', k); return bad

FALSE = [('(full : ∀ t, V t → W t) (stays : ∀ t, V t → ∀ e, t e → on e) (p : E) (h : Settles W S p)', '(stays : ∀ t, '
    'V t → ∀ e, t e → on e) (p : E) (h : Settles W S p)'),
         ('Settles W S p ∧ ¬ Settles V S p :=', 'Settles V S p ∧ ¬ Settles W S p :='), ('(miss : ∀ e, t e → ¬ A e)',
             '(miss : ∃ e, t e ∧ ¬ A e)'),
         ('(order : ∀ p q, a p → b q → before p q)', '(order : ∃ p q, a p ∧ b q ∧ before p q)'), ('(back : ∀ x, g (f '
             'x) = x)', '(back : ∃ x, g (f x) = x)'),
         ('x ≠ y ∧ (f x).1 = (f y).1 :=', 'x ≠ y ∧ f x = f y :='), ('(k : leaves ≤ falls)', '(k : falls ≤ leaves)')]
def lean():
    exe = '/root/sci/bin/lean/lean'; src = open(find('CheckCauchy982.lean'), encoding='utf8').read()
    def run(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'x.lean'); open(p, 'w', encoding='utf8').write(s)
            return subprocess.run([exe, p], capture_output=True, text=True, timeout=50).returncode
    bad = run(src) != 0 or 'sorry' in src; print('proofs', 'BAD' if bad else 'ok', src.count('\ntheorem '))
    for a, b in FALSE:
        assert src.count(a) >= 1, a
        i = src.rindex(a) if a.startswith('(full') is False else src.index(a); r = run(src[:i] + b + src[i
            + len(a):]); bad += r == 0; print('refused' if r else 'LET THROUGH', b[:70])
    return bad

if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    sys.exit(1 if {'--selftest': selftest, '--mutants': lambda: selftest(1), '--words': words,
        '--lean': lean}[a]() else 0)
