#!/usr/bin/env python3
"""rows_f_B.py -- part B of the 99 rows written twice (items 998, 1003, 1004): checks on ROWS-F-B.tsv, RowsF_B.lean and
NOTE-F-B.md, and each number of a plain sentence done again where a line or two will do.

t01 to t08  the table: rows, words, premises, standing, grounds, letters, Lean, the note
n01 to n13  the numbers and the short sums
python3 rows_f_B.py [--selftest | --mutants]      no argument: as --selftest.  A broken copy of each has to fail.
"""
import collections, csv, math, os, re, subprocess, sys, tempfile
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.dirname(HERE); S = os.path.dirname(os.path.dirname(F))
D68 = '/home/user/Claude-Method-Works/research/warp-drive/docket68'
LEAN = '/root/sci/bin/lean/lean'
ORDER = ("B1 B2 B2ts B2t B3s B3 B4a B4ds B4d B5a B5cs B5c B5pu B5px B5b B6 B6' B8 B9 B10 B7 I1 I2 I3s I3 E1us E1u E2us E2u "
         "E1xs E1x E2xs E2x E3 E4rs E4r").split()
NEW = []                                                   # premises this part wants added: none
STANDS = ('stands', 'on named premises', 'computed and theorized', 'a name')
C, G, HB, LN2, PI = 299792458.0, 6.6743e-11, 1.054571817e-34, math.log(2), math.pi
ELL, BODY = (0.667e-9, 10.607e-6), 2.5e28
COL = 'row plain formal premises stands ground old second note'.split()
CHECKS = []


def check(f):
    CHECKS.append(f); return f


def read(p):
    with open(p, encoding='utf8') as h: return h.read()


def rows():
    raw = list(csv.reader(open(os.path.join(HERE, 'ROWS-F-B.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    return [dict(zip(COL, r)) for r in raw[1:] if len(r) == 9], raw


def one(k): return next(r for r in rows()[0] if r['row'] == k)


def near(a, b, t=.01): return abs(a - b) <= t * abs(b)


# ------------------------------------------------------------------------------------------------------- the table
@check
def t01(m=False):
    """36 rows, each once, in the brief's order, nine cells each, none empty; no bar in a cell"""
    r, raw = rows()
    if m: raw = raw[:-1]
    return [x[0] for x in raw[1:]] == ORDER and all(len(x) == 9 and all(c.strip() for c in x) for x in raw) and \
        not any('|' in c for x in raw for c in x)


BAD = [r'position 2\b', r'position two', r'\bdial\b', r'\bdevice', r'Cauchy', r'21/57', r'\bWORLD\b', r'¦', r'\bbrane\b',
       r'\b(he|she|his|her)\b', r'(?<![\d./])\b(?!600\b|100\b)[1-9]\d{2}\b(?!\.)', r'\b1\d{3}\b']


def words_ok(x, most, names=False):
    y = x.replace('hole at rest', 'hole')
    bad = [b for b in BAD if re.search(b, y)]
    if re.search(r'bulk[^.;:,]*\b(at rest|still|static|motionless)\b', y): bad.append('bulk at rest')
    if not names and [w for w in re.findall(r'\b[A-Z]{3,}\b', y) if w != 'README']: bad.append('a premise in the sentence')
    if len(x.split()) > most: bad.append('%d words' % len(x.split()))
    return bad


@check
def t02(m=False):
    """plain sentences: the words' rules, 70 words at most, over 45 only with a reason (note begins «long»); two sentences,
    a third only where two cases are told"""
    out = []
    for r in rows()[0]:
        x = r['plain'] + (' at position 2' if m and r['row'] == 'E3' else '')
        out += [(r['row'], b) for b in words_ok(x, 70)]
        n = len(x.split())
        if (n > 45) != r['note'].startswith('long'): out.append((r['row'], n, 'reason'))
        if len(re.findall(r'[.](?: [A-ZOT]|$)', x)) > 2: out.append((r['row'], 'sentences'))
        for q in re.findall(r'«([^«»]*)»', r['second']): out += [(r['row'], 'second', b) for b in words_ok(q, 70, True)]
    return (not out) or print('  t02', out)


@check
def t03(m=False):
    """premises: each in PREMISES-F.tsv or new here; those in the formal statement are the cell's, and the opening"""
    known = {l.split('\t')[0] for l in read(os.path.join(F, 'PREMISES-F.tsv')).split('\n')[1:] if l} | set(NEW)
    regs = {l.split('\t')[0] for l in read(os.path.join(F, 'ROWS-IN.tsv')).split('\n')[1:]}
    out = []
    for r in rows()[0]:
        cell = [] if r['premises'] == '–' else r['premises'].split()
        if m and r['row'] == 'I1': cell = cell[:-1]
        inside = re.findall(r'\[([A-Z]+)\] →', r['formal'])
        if set(cell) - known or [x for x in inside if x != 'WORLD'] != cell or 'WORLD' in cell: out.append((r['row'], cell, inside))
        if ('WORLD' in inside) != ('Needs the opening' in r['note']): out.append((r['row'], 'opening'))
        for w in re.findall(r'\b[A-Z]{3,}\b', r['second'] + ' ' + r['old'] + ' ' + r['note']):
            if w not in known | regs | {'README', 'READ', 'NOTE', 'SIGN', 'CHECK', 'SHAREDCOUNT', 'FOURFROM', 'POINT'}: out.append((r['row'], w))
    return (not out) or print('  t03', out)


@check
def t04(m=False):
    """how a row stands: one of four; «stands» and «a name» without premises, the others with; a name is a definition"""
    out = []
    for r in rows()[0]:
        st = r['stands'] if not (m and r['row'] == 'E1xs') else 'stands'
        free = r['premises'] == '–'
        if st not in STANDS or (st in ('stands', 'a name')) != free: out.append(r['row'])
        if st == 'a name' and not (':=' in r['formal'] and 'exact old words' in r['old'] and '→' not in r['formal']): out.append((r['row'], 'name'))
    n = collections.Counter(r['stands'] for r in rows()[0])
    return (not out and n == {'stands': 25, 'on named premises': 10, 'a name': 1}) or print('  t04', out, n)


def find(name):
    if name.startswith('S/'): return os.path.join(S, name[2:])
    for d in ('lemmas', '.', 'bulk'):
        p = os.path.join(D68, d, name)
        if os.path.exists(p): return p
    return os.path.join(HERE, name) if os.path.exists(os.path.join(HERE, name)) else None


@check
def t05(m=False):
    """grounds: each program, page and Lean file is there; each check, mark or theorem named in brackets stands in it"""
    lean = read(os.path.join(HERE, 'RowsF_B.lean')); mine = set(re.findall(r'^theorem (\w+)', lean, re.M)); out, used, seen = [], set(), 0
    for r in rows()[0]:
        g = r['ground'] + (', nobody.py (k01)' if m and r['row'] == 'B9' else '')
        for cell in (g, r['second'], r['old'], r['note']):
            for f, ids in re.findall(r"([\w./'-]+\.(?:py|lean|md|tsv))(?:,? \(([^()]*)\))?", cell):
                p = find(f); seen += 1
                if not p or not os.path.exists(p): out.append((r['row'], f)); continue
                if f.endswith(('.py', '.lean')):
                    for i in (re.split(r', ', ids) if ids else []):
                        if not re.search(r"(?<!\w)%s(?!\w)" % re.escape(i), read(p)): out.append((r['row'], f, i))
        for part in re.findall(r'Lean: ([^;]*)', g):
            for i in part.split(', '):
                used.add(i)
                if i not in mine: out.append((r['row'], 'Lean', i))
    spare = mine - used - {'sq'}
    return (not out and not spare and seen > 90) or print('  t05', out, 'never named:', spare, seen)


SIGN = set('s N u n G W ℓ l x D H r A M w β E q b g L I T κ Λ ψ 𝒰'.split())
OWN = set('s N u n D H r T w'.split())                     # signs that may be bound, in their own sense
MATHS = set('c ħ π e d ln R Σ η O ∇ ℝ Ω J C'.split())      # constants, curvature, sums, the round angles


def letters(x):
    """single letters with their marks: K_μν, r₀, z_(i+1), φ_j′, l_P, 𝓑"""
    x = re.sub(r"[⁰¹²³⁴-⁹⁺⁻]", "", re.sub(r"(?<!\w)a (?=[a-z]{2,})", "", x))          # powers; the article
    return re.findall(r"(?<![\w_^])([^\W\d_])(?:[₀-₉′¯\u0304]|[_^](?:\([^)]*\)|[\wμν∥]+))*(?!\w)", x)


@check
def t06(m=False):
    """formal statements: one line, brackets closed, each single letter bound there or a sign of SIGN-F, no sign in another sense"""
    out = []
    for r in rows()[0]:
        x = r['formal'] + (' ∧ ζ = 0' if m and r['row'] == 'B6' else '')
        st = []
        for ch in x:
            if ch in '([{': st.append(ch)
            elif ch in ')]}':
                want = {')': '([', ']': '[(', '}': '{'}[ch]     # half-open spans (a,b]
                if not st or st.pop() not in want: out.append((r['row'], 'bracket')); break
        if st: out.append((r['row'], 'open bracket'))
        bound = set()
        for i, ch in enumerate(x):
            if ch in '∀∃':
                depth, j = 0, i + 1
                while j < len(x):
                    if x[j] in '([{': depth += 1
                    if x[j] in ')]}': depth -= 1
                    if depth < 0 or (depth == 0 and (x[j:j + 2] in (', ', ': ') or x[j] in '→')): break
                    j += 1
                bound |= set(letters(x[i + 1:j]))
        for k in re.finditer(r' :=| : [^,]*↦', x):                                  # what is defined: back to the last «, »
            bound |= set(letters(re.split(r', |; |where |\) \(', x[:k.start()])[-1]))
        bound |= set(letters(' '.join(re.findall(r'↦ [^,;]*|∈ \[[^\]]*\]|∫_\w+|Σ_\w|stays with its [^,]*', x))))
        bound |= {y for s in re.findall(r'[Σ∀] ?_?([ij]|a)(?=[ _<≤])', x) for y in s}
        free = set(letters(x)) - bound - SIGN - MATHS
        if free: out.append((r['row'], 'free', free))
        again = {y for y in set(letters(' '.join(re.findall(r'[∀∃] (\S+)', x)))) & SIGN} - OWN
        if again: out.append((r['row'], 'a sign bound anew', again))
    return (not out) or print('  t06', out)


FALSE = [("(ended : w t = 0) : given w f t = w 0 + fell f t", "(ended : w t = 0) : given w f t = w 0"),
         ("(END : ∀ s, (last s).1 = gone) : ∀ s t, (last s).2", "(_ : True) : ∀ s t, (last s).2"),
         ("(room : told + e ≤ R) : e ≤ s + c ∧ e ≤ R", "(room : told ≤ R) : e ≤ s + c ∧ e ≤ R"),
         ("(weight : 0 ≤ rho) (plain : 0 ≤ rho + p) (crosses : v ≠ 0) :", "(weight : 0 ≤ rho) (plain : 0 ≤ rho) (crosses : v ≠ 0) :"),
         ("(a : S.light p f) (b : S.light n f) : FreeWay S p n", "(a : S.light p f) (b : S.light f n) : FreeWay S p n"),
         ("(Gb ≠ 0 → ∀ n m,", "(∀ n m,"),
         ("(top : taken ≤ most)", "(top : most ≤ taken)")]


@check
def t07(m=False):
    """Lean: the file goes through, core only, no sorry, no axiom; (broken copy: seven false statements, each refused)"""
    x = read(os.path.join(HERE, 'RowsF_B.lean'))

    def runs(y):
        with tempfile.TemporaryDirectory(dir=HERE) as d:
            p = os.path.join(d, 'X.lean'); open(p, 'w', encoding='utf8').write(y)
            q = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=50)
            return q.returncode == 0 and 'sorry' not in q.stdout + q.stderr
    code = re.sub(r'/-.*?-/|--[^\n]*', '', x, flags=re.S)
    if m: return not all(x.count(a) == 1 and not runs(x.replace(a, b)) for a, b in FALSE)
    return not re.search(r'\b(sorry|axiom|import|native_decide|unsafe)\b', code) and runs(x)


@check
def t08(m=False):
    """the note: 60 lines at most, 121 characters at most, six lines at most for M, the counts as in the table"""
    x = read(os.path.join(HERE, 'NOTE-F-B.md')).rstrip('\n').split('\n'); t = '\n'.join(x)
    last = t.split('## What M should be asked or told')[1].strip().split('\n- ')
    return len(x) <= 60 and max(map(len, x)) <= (121 if not m else 60) and len(last) <= 6 and '25 stand, 10 on named premises, 1 is a name' in t


# ------------------------------------------------------------------------------------------------------- the numbers
def ricci(g, X):
    n, gi = len(X), g.inv()
    Ga = [[[sum(gi[a, e] * (sp.diff(g[e, b], X[k]) + sp.diff(g[e, k], X[b]) - sp.diff(g[b, k], X[e])) for e in range(n)) / 2
            for k in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, k: sp.simplify(sum(sp.diff(Ga[a][b][k], X[a]) - sp.diff(Ga[a][b][a], X[k]) + sum(
        Ga[a][a][e] * Ga[e][b][k] - Ga[a][k][e] * Ga[e][b][a] for e in range(n)) for a in range(n))))


t_, R_, th, p1, p2, y_, rr = sp.symbols('t R theta phi1 phi2 y r', positive=True)


@check
def n01(m=False):
    """B2ts: the five-way round hole is empty, its own mirror image, and its middle sheet bends nowhere"""
    f = 1 - rr**2 / R_**2
    g = sp.diag(-f, 1 / f, R_**2, R_**2 * sp.sin(th)**2, R_**2 * sp.sin(th)**2 * sp.sin(p1)**2)
    at = sp.pi / 2 if not m else sp.pi / 3
    return ricci(g, [t_, R_, th, p1, p2]) == sp.zeros(5) and sp.simplify(g.subs(th, sp.pi - th) - g) == sp.zeros(5) and \
        sp.simplify(sp.diff(g, th).subs(th, at)) == sp.zeros(5)


@check
def n02(m=False):
    """B2t: a wide hole's sky set at every depth of any bend: the law along us reads P and nothing of the hole"""
    P, f = sp.Function('P')(y_), 1 - rr / R_ + (0 if not m else R_)
    h = sp.diag(-f, 1 / f, R_**2, R_**2 * sp.sin(th)**2)
    got = ricci(sp.diag(*[P**2 * h[i, i] for i in range(4)], 1), [t_, R_, th, p1, y_])
    k = P * sp.diff(P, y_, 2) + 3 * sp.diff(P, y_)**2
    want = sp.diag(*[-k * h[i, i] for i in range(4)], -4 * sp.diff(P, y_, 2) / P)
    return sp.simplify(got - want) == sp.zeros(5)


@check
def n03(m=False):
    """B3s, B3: 72/r⁴ comes to one over the least length to the fourth at r = 2.91 of them"""
    return '%.2f' % (72 ** (.25 if not m else .5)) == '2.91' and all('2.91' in one(k)['plain'] for k in ('B3s', 'B3'))


@check
def n04(m=False):
    """B4ds: the trap before the light meets is worth 0.665 of the energy and has room for 0.54 of the bits"""
    c3 = (3 * PI / 8)**1.5                                                         # c₀³ over r_h³, with c₀² = G₅w/c⁴
    room = (2 if not m else 1) * 4 * PI / 3 * c3 / (2 * PI**2)
    return near(room, .5427, 1e-3) and near(room**(2 / 3), (3 * PI / 32)**(1 / 3), 1e-12) and '0.66 ' in one('B4ds')['second']


@check
def n05(m=False):
    """B8: with the same room for bits, a next term of 1/600 of r² takes just under 1 in 100 off the energy; less takes less"""
    def off(a):
        lo, hi = .5, 1.5
        for _ in range(80):
            q = (lo + hi) / 2
            if q**3 + 12 * a * q > 1: hi = q
            else: lo = q
        return 1 - (lo * lo + 2 * a)
    v = [off(k / 600 / 50) for k in range(51)]
    return v[-1] < (.01 if not m else .009) and .0099 < v[-1] and all(a <= b + 1e-12 for a, b in zip(v, v[1:]))


@check
def n06(m=False):
    """B9: 8 times the sum of 1/(1 + u + v + w)⁶ is 2/15; and a stretch by one straight line bends evenly, −7 in eight ways"""
    u, v, w = sp.symbols('u v w', positive=True); x = (1 + u + v + w)**(-6 if not m else -5)
    for q in (u, v, w): x = sp.integrate(x, (q, 0, sp.oo))
    a = sp.symbols('a', positive=True); O = 1 + u / a; X = [u, *sp.symbols('b1:4', positive=True)]
    four = ricci(sp.eye(4) / O**2, X)                                              # in k ways −(k−1)/a²: here −3, so −7 in eight
    return 8 * x == sp.Rational(2, 15) and sp.simplify(four + 3 / a**2 * sp.eye(4) / O**2) == sp.zeros(4)


@check
def n07(m=False):
    """B7: light sent now gets 16.7 or 16.4 billion light-years far in our sky (two fits of its growth), and comes back from half"""
    far = [sum(1 / math.sqrt(om * ((i + .5) / 50000)**3 + 1 - om) for i in range(50000)) / 50000 * C / 1e3 / h0 * 3.2615638e-3
           for om, h0 in ((.315, 67.4), (.3027, 68.17))]
    back = [x / (2 if not m else 1) for x in far]
    return near(far[0], 16.68, 1e-3) and near(far[1], 16.38, 1e-3) and all(round(x) == 8 for x in back) and 'some 8 billion' in one('B7')['plain']


@check
def n08(m=False):
    """I2: N over 2πEr/(ħc ln 2) is 2/3 in five directions and 1 in four, with the face at 4N ln 2 least areas"""
    r, g, h, c, L2 = sp.symbols('r g h c L2', positive=True)
    five = 2 * sp.pi**2 * r**3 / (4 * L2 * g * h / c**3) / (2 * sp.pi * (3 * sp.pi * c**4 * r**2 / (8 * g)) * r / (h * c * L2))
    four = 4 * sp.pi * r**2 / (4 * L2 * g * h / c**3) / (2 * sp.pi * (c**4 * r / ((2 if not m else 1) * g)) * r / (h * c * L2))
    return sp.simplify(five) == sp.Rational(2, 3) and sp.simplify(four) == 1


@check
def n09(m=False):
    """I3: in four directions, warm as one over the width, the same kinds: the cube of the energy falls evenly, no other power"""
    r, g = sp.symbols('r g', positive=True)
    dE = -g * r**2 / r**4                                                          # face × warmth⁴; energy goes as r
    even = [k for k in range(1, 6) if sp.diff(k * r**(k - 1) * dE, r) == 0]
    return even == [3 if not m else 2]


def hole(l):
    l5 = (HB * G / C**3 * l)**(1 / 3); r = (2 * BODY * LN2 / PI**2)**(1 / 3) * l5
    return r, 3 * PI * C**4 * r * r / (8 * G * l)


@check
def n10(m=False):
    """E1us: what stays with lines that have no ends, all of P = 0.5 in one leftover: 9e-9 and 1.4e-11 of E (an estimate)"""
    J = math.sqrt(2) * 2**-.25 - 2**-.75 / 3 + 2**.25 / 2
    left = [4 * PI * J * .5**(1.5 if not m else .5) * hole(l)[0] / (PI**2 * l) for l in ELL]
    return near(left[0], 9.1e-9) and near(left[1], 1.44e-11) and '1e-8 of it' in one('E1us')['plain'] and '1e-11' in one('E1us')['plain']


@check
def n11(m=False):
    """E3: 70 kg, 9.2 MeV a nucleon (over the 8.8 that holds any nucleus): 6.2e16 J; 0.4 and 10 in 100 of a body's E"""
    most = 70 / 1.66053907e-27 * (9.2 if not m else 938) * 1.602176634e-13
    return near(most, 6.2e16) and 9.2 > 8.8 and near(most / hole(ELL[0])[1], .004, .02) and near(most / hole(ELL[1])[1], .10, .02)


@check
def n12(m=False):
    """E4rs, E4r: in four and five directions the weight inside each sphere is w, and nothing weighs between spheres"""
    X, r = sp.symbols('X r', positive=True); ok = True
    for D in (4, 5):
        f = 1 - (r / X)**(D - 3 if not m else 1)
        inside = X**(D - 3) * (1 - f)
        ok &= sp.simplify(sp.diff(inside, X)) == 0 and sp.simplify(inside - r**(D - 3)) == 0
    return ok


@check
def n13(m=False):
    """B2ts's second road: a body's hole over ell, 1.3e-8 and 2.0e-11; and every number of a plain sentence is done again here
    or stands in a page that is named"""
    w = [hole(l)[0] / l for l in ELL]
    ok = near(w[0], 1.27e-8) and near(w[1], 2.01e-11)
    again = '2.91 0.99 1/600 (2/15) 8 6.2e16 1e-8 1e-11 70'.split()               # n03 n04 n05 n06 n07 n10 n11; 0.99: below
    page = {'0.99': 'CHECK-SHEETLIGHT-998.md', '19.6': 'SHEETLIGHT-998.md', '0.04': 'SHEETLIGHT-998.md', '0.667': 'CHARGES-1005.md',
            '10.607': 'CHARGES-1005.md'}
    small = {'0', '1', '100', '2', '4', '15'}                                       # «1 in 100», the formulas' own
    out = []
    for r in rows()[0]:
        x = r['plain'].replace('(2/15)', '').replace('1/600', '').replace('B1', '') + (' 7.77' if m and r['row'] == 'B8' else '')
        for v in re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?:e-?\d+)?', x):
            if v not in again and v not in small and not (v in page and v in read(find(page[v]))): out.append((r['row'], v))
    return (ok and not out) or print('  n13', out)


def main():
    mut = '--mutants' in sys.argv; bad = 0
    for f in CHECKS:
        try: r = bool(f(True) if mut else f())
        except Exception as e: r = False; print('   ', f.__name__, type(e).__name__, e) if not mut else None
        good = (not r) if mut else r; bad += not good
        print('%s %-4s %s' % (f.__name__, ('caught' if good else 'MISSED') if mut else ('ok' if good else 'FAIL'), f.__doc__.split('\n')[0]))
    print('%d of %d %s' % (len(CHECKS) - bad, len(CHECKS), 'broken copies caught' if mut else 'pass')); return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
