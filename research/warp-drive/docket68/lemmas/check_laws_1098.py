#!/usr/bin/env python3.11
"""Second reader's own check of LAWS-NOW-1098.md (item 1098, the equations' half). Own code, nothing taken from
laws_1098.py. Run: python3.11 -B check_laws_1098.py [--selftest]. Reads the record, writes nothing.
s..: sums. q..: quotes held to their lines. t..: the tables and the pages themselves."""
import math, os, random, re, sys
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(os.path.dirname(HERE), '')
C, G, H, E, HBAR, MU0 = 299792458.0, 6.67430e-11, 6.62607015e-34, 1.602176634e-19, 1.054571817e-34, 1.25663706212e-6
LP2 = HBAR * G / C**3
ELL = (0.667e-9, 10.607e-6)
CHECKS = []


def check(nbad):
    def put(f):
        CHECKS.append((f, nbad))
        return f
    return put


def near(x, y, tol=0.02):
    return abs(x / y - 1) < tol


# ---------------------------------------------------------------- the filling's line, B3'
def anti(rng, d, p):
    t = rng.normal(size=(d,) * p)
    if p == 2:
        return t - t.T
    out = np.zeros_like(t)
    for perm, s in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((1, 0, 2), -1), ((0, 2, 1), -1), ((2, 1, 0), -1)):
        out += s * np.transpose(t, perm)
    return out


@check(3)
def s01_weight_of_light_and_filling(bad):
    """-f F2/4 - (f/12m2) H2 varied by the shape: R_AB gets k f(FF - F2 G/12) + k(f/m2)(HH/2 - H2 G/18) in eight"""
    rng = np.random.default_rng(1098)
    a = {1: 1 / 8}.get(bad, 1 / 12)
    b = {2: 1 / 12}.get(bad, 1 / 18)
    half = {3: 1 / 4}.get(bad, 1 / 2)
    worst = 0
    for _ in range(3):
        d = 8
        g = np.diag([-1.0] + [1.0] * 7) + (lambda x: 0.1 * (x + x.T))(rng.normal(size=(d, d)))
        gi = np.linalg.inv(g)
        F, K, f, m2 = anti(rng, d, 2), anti(rng, d, 3), 1.7, 0.6

        def lag(u):
            F2 = np.einsum('ac,bd,ab,cd', u, u, F, F)
            H2 = np.einsum('ad,be,cf,abc,def', u, u, u, K, K, optimize=True)
            return -f * F2 / 4 - f * H2 / (12 * m2)
        T = np.zeros((d, d))
        for i in range(d):
            for j in range(d):
                e = np.zeros((d, d), complex)
                e[i, j] += 0.5
                e[j, i] += 0.5
                T[i, j] = -2 * (lag(gi + 1e-30j * e)).imag / 1e-30
        T += g * lag(gi).real
        S = T - g * np.einsum('ab,ab', gi, T) / (d - 2)
        F2 = np.einsum('ac,bd,ab,cd', gi, gi, F, F)
        H2 = np.einsum('ad,be,cf,abc,def', gi, gi, gi, K, K, optimize=True)
        FF = np.einsum('ac,bd,cd->ab', F, F, gi)
        HH = np.einsum('acd,bef,ce,df->ab', K, K, gi, gi, optimize=True)
        mine = f * (FF - a * F2 * g) + f / m2 * (half * HH - b * H2 * g)
        worst = max(worst, abs(S - mine).max() / abs(S).max())
    return worst < 1e-12, 'worst %.0e' % worst


@check(2)
def s02_filling_gives_968s_law(bad):
    """lines along our plane, b(y): the new term hands back find_968_f's two laws (its docstring, line 82)"""
    y, be, s = sp.symbols('y beta s', positive=True)
    u, b = sp.Function('u')(y), sp.Function('b')(y)
    m2 = s**2 * sp.sin(u)**2
    sign = -1 if bad == 1 else 1
    share = sp.Rational(1, 4) if bad == 2 else sp.Rational(1, 2)
    # F^2/4 = b^2/2 ; H_y23 = -b', so H^2/12 = b'^2/2 ; f = 1 in this home
    L = -u.diff(y)**2 / 2 - sp.cos(u)**2 / 2 - be * (b**2 / 2 + sign * share * b.diff(y)**2 / m2)
    eb = sp.diff(L, b) - sp.diff(sp.diff(L, b.diff(y)), y)
    eu = sp.diff(L, u) - sp.diff(sp.diff(L, u.diff(y)), y)
    X = b.diff(y) / m2
    one = sp.simplify(eb / be - (X.diff(y) - b))                           # chi' = b, so chi'' = s2 sin2u chi
    two = sp.simplify(eu - (u.diff(y, 2) + sp.sin(u) * sp.cos(u) * (1 + be * s**2 * X**2)))
    return one == 0 and two == 0, 'chi = b\'/m2: chi\' = b, u\'\' = -sin u cos u (1 + beta s2 chi2)'


@check(1)
def s03_filling_reach(bad):
    """where m is even, b'' = m2 b: lines along the sheet die as e^(-my); 3.0 TeV is 6.5e-20 m"""
    y, m = sp.symbols('y m', positive=True)
    b = sp.exp(-m * y * (sp.Rational(1, 2) if bad else 1))
    ok = sp.simplify((b.diff(y) / m**2).diff(y) - b) == 0
    return ok and near(HBAR * C / (3.03e12 * E), 6.5e-20), '%.2e m' % (HBAR * C / (3.03e12 * E))


@check(1)
def s14_each_charge_hangs_on_a_thread(bad):
    """chi = (f/m2)H jumps at our plane's middle by J, all lines along the plane: N = Int b = 2|chi(0)|, as 968 has it.
    Without J (chi even through the middle) no line at all could run along our plane, and no charge be out there"""
    n, top, s = 40000, 20.0, 2.0
    h = top / n
    x, v, tot = math.exp(-s * top), -s * math.exp(-s * top), 0.0
    f = lambda y, x: (s * math.tanh(y))**2 * x
    for i in range(n):                                          # inward from far off
        y = top - i * h
        k1, l1 = v, f(y, x)
        k2, l2 = v - h / 2 * l1, f(y - h / 2, x - h / 2 * k1)
        k3, l3 = v - h / 2 * l2, f(y - h / 2, x - h / 2 * k2)
        k4, l4 = v - h * l3, f(y - h, x - h * k3)
        x1, v1 = x - h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), v - h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        tot += h / 2 * (v + v1)
        x, v = x1, v1
    lines_ = 2 * abs(tot)
    jump = 0 if bad else 2 * abs(x)
    return near(lines_ / abs(v), jump / abs(v) if jump else 9e9, 1e-6), 'N/b(0) = %.4f' % (lines_ / abs(v))


# ---------------------------------------------------------------- the separate field's line, B2'
def rank(M):
    M, r = [list(map(Fr, x)) for x in M], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                q = M[i][c] / M[r][c]
                M[i] = [x - q * z for x, z in zip(M[i], M[r])]
        r += 1
    return r


@check(1)
def s04_a_fifth_field_has_a_law_of_its_own(bad):
    """the shape's law keeps itself only if sum_I E_I d_a Phi^I = 0 in the four hidden ways: four fields all nought
    (B2 follows from B1), five fields leave one free"""
    random.seed(1098)
    left = {}
    for n in (4, 5):
        M = [[random.randint(-9, 9) for _ in range(n)] for _ in range(4)]
        left[n] = n - rank(M)
    want = {4: 0, 5: 0 if bad else 1}
    return left == want, str(left)


@check(2)
def s05_separate_field_at_nought_changes_nothing(bad):
    """V -> V + g m2(u) x2/2: at x = 0 hill, its slopes and the push back on u are as before; own law box x = m2 x"""
    u, x, g, l, t = sp.symbols('u x g l t', positive=True)
    m2 = sp.Rational(258, 100) / (l * t) * sp.cos(u)**2 - sp.Rational(273, 100) / l**2 * sp.sin(u)**2
    add = g * m2 * (x**2 if bad != 1 else x) / 2
    ok = add.subs(x, 0) == 0 and sp.diff(add, u).subs(x, 0) == 0 and sp.diff(add, x).subs(x, 0) == 0
    ok = ok and sp.simplify(sp.diff(add, x) / g - m2 * x * (2 if bad == 2 else 1)) == 0
    return ok, 'm2 of OURPLANE-660.md:40'


@check(1)
def s06_823s_run(bad):
    """value x^e, x = e^(y/l), in a room that widens as x^4: mass2 = e(4 + e)/l2, -2.4 to -3.0"""
    y = sp.Symbol('y')
    e = sp.Symbol('e')
    f = sp.exp(e * y)
    n = 3 if bad else 4
    ok = sp.simplify((sp.exp(-n * y) * sp.diff(sp.exp(n * y) * f.diff(y), y)) / f - e * (4 + e)) == 0
    a, b = (-0.75 * 3.25, -0.99 * 3.01)
    return ok and near(a, -2.44) and near(b, -2.98), '%.2f to %.2f' % (a, b)


# ---------------------------------------------------------------- A3, and the trace R
@check(2)
def s07_A3_needs_the_step_of_the_constant(bad):
    """the part of Einstein's law square to the plane: (K2 - K_ab K_ab - R4)/2 = k5 T_ss - L. Any crease, exact"""
    random.seed(7)
    eta = [-1, 1, 1, 1]
    for _ in range(5):
        r = lambda: Fr(random.randint(-9, 9), random.randint(1, 5))
        k5, R4 = Fr(random.randint(1, 5), 3), r()
        sym = lambda: (lambda m: [[m[min(i, j)][max(i, j)] for j in range(4)] for i in range(4)])(
            [[r() for _ in range(4)] for _ in range(4)])
        K1, S = sym(), sym()
        tr = lambda A: sum(eta[i] * A[i][i] for i in range(4))
        dot = lambda A, B: sum(eta[i] * eta[j] * A[i][j] * B[i][j] for i in range(4) for j in range(4))
        K2 = [[K1[i][j] - k5 * (S[i][j] - (tr(S) * eta[i] / 3 if i == j else 0)) for j in range(4)] for i in range(4)]
        Gss = [(tr(K)**2 - dot(K, K) - R4) / 2 for K in (K1, K2)]
        mean = [[(K1[i][j] + K2[i][j]) / 2 for j in range(4)] for i in range(4)]
        L = [r(), r()]
        T = [(Gss[i] + L[i]) / k5 for i in (0, 1)]
        rhs = (T[1] - T[0]) - {1: 0, 2: -1}.get(bad, 1) * (L[1] - L[0]) / k5
        if dot(S, mean) != rhs:
            return False, 'fails'
    return True, 'S<K> = [T_ss] - [L5]/k5 for 5 creases by lot'


@check(1)
def s08_mean_bend(bad):
    """R = k8(slopes2 + 8V/3 + f F2/3 - M/3): eight times each G_AB part"""
    hill, light, crowd = Fr(8, 3), 1 - Fr(8, 12), 1 - Fr(8, 6)
    return (hill, light, crowd) == (Fr(8, 3), Fr(1, 3), Fr(1, 3) if bad else Fr(-1, 3)), 'hill 8/3, light 1/3, crowd -1/3'


# ---------------------------------------------------------------- F1, and the marks
@check(2)
def s09_roofs_for_light_held_in_the_planes_turn(bad):
    """any hill, any fading, one way: along <= s root(1+b2), strength <= 1/root(1+b2), across below nought (Jensen)"""
    rng = np.random.default_rng(3)
    u = np.linspace(0, 1, 4001)[1:-1]
    for _ in range(12):
        a = rng.uniform(0.2, 3, 3)
        V2 = np.sin(np.pi * u)**2 * (1 + 0.5 * a[0] * np.sin(3 * np.pi * u)**2)          # twice the hill
        g = np.sin(np.pi * u)**(2 * a[1]) * (1 + 0.3 * a[2] * np.cos(2 * np.pi * u)**2)
        w = np.sqrt(V2)
        s0, c = w.sum(), 1 / (g * w).sum()
        for b in (0.1, 0.5, 1, 2, 6):
            S = b * b * s0
            root = np.sqrt(V2 * (1 + c * g * S))
            along, strength = root.sum(), (c * g * V2 / root).sum()
            across = along - S * strength
            p = 0.75 if bad == 1 else 0.5
            if bad == 2:
                across = -across
            if along > s0 * (1 + b * b)**0.5 * (1 + 1e-9) or strength > (1 + b * b)**-p * (1 + 1e-9):
                return False, 'a roof is broken'
            if across <= 0:                                                 # pull across stays a pull
                return False, 'folds'
    return True, '12 hills and fadings by lot, b to 6'


def push(l):
    return 3 * C**4 / (4 * math.pi * G * l * l)


def field(b, l, half=False, weight=1.0):
    return b * math.sqrt(MU0 * push(l) * (0.5 if half else 1) / weight)


@check(3)
def s10_marks(bad):
    """b = 1 and b = root 2 for a lone plane and for half a push, plain light and known charges; 1 in 100 of light"""
    w = (0.66, 0.70) if bad != 1 else (1, 1)
    out, ok = [], True
    want = dict(lone=(9.03e27, 5.68e23), half=(6.39e27, 4.02e23), known=(7.9e27, 4.8e23), fold=(1.28e28, 8.03e23),
                foldhalf=(1.11e28, 6.8e23), dim=(1.29e27, 8.1e22))
    for i, l in enumerate(ELL):
        r2 = 1.418 if bad != 2 else 1
        dim = math.sqrt(1 / 0.99**2 - 1) if bad != 3 else math.sqrt(2 * 0.1)
        got = dict(lone=field(1, l), half=field(1, l, True), known=field(1, l, True, w[i]), fold=field(r2, l),
                   foldhalf=field(r2, l, True, w[i]), dim=field(dim, l))
        ok = ok and all(near(got[k], want[k][i]) for k in want)
        out.append(' '.join('%s %.2e' % kv for kv in got.items()))
    return ok, '; '.join(out)


@check(1)
def s11_how_far_under_the_fold(bad):
    """the hold's field, fewest lines, under the plane's fold beside the hole: 26,000 to 38,000; 5,200 to 7,600 times"""
    f = (1.11e28, 6.8e23) if not bad else (7.9e27, 4.8e23)
    got = (f[0] / 4.2e23, f[0] / 2.9e23, f[1] / 1.3e20, f[1] / 0.9e20)
    return all(near(a, b, 0.03) for a, b in zip(got, (26000, 38000, 5200, 7600))), ' '.join('%.0f' % x for x in got)


@check(2)
def s12_lines_and_field_of_1061(bad):
    """2.5e28 bits: N lines through a hole of five ways make N h/e / (4 pi r2); the page's fields are 1.14; 1.18 low"""
    row = {0.25: (4.9e8, 2.0e7, 2.0e27, 1.2e23), 0.5: (9.9e8, 3.9e7, 4.0e27, 2.4e23), 0.6: (1.2e9, 4.7e7, 4.7e27, 2.9e23),
           0.8: (1.6e9, 6.3e7, 6.3e27, 3.8e23), 1: (2.0e9, 7.9e7, 7.9e27, 4.8e23), 1.1: (2.2e9, 8.7e7, 8.7e27, 5.3e23)}
    new = {0.25: (2.3e27, 1.4e23), 0.5: (4.5e27, 2.8e23), 0.6: (5.4e27, 3.4e23), 0.8: (7.2e27, 4.5e23),
           1: (9.0e27, 5.7e23), 1.1: (9.9e27, 6.2e23)}
    ok, rat = True, []
    for i, l in enumerate(ELL):
        bits = 2.5e28 if bad != 1 else 1.4e28
        r = (bits * 4 * math.log(2) * LP2 * l / (2 * math.pi**2))**(1 / 3)
        for b, v in row.items():
            B = v[i] * (H / E if bad != 2 else H / E / 2) / (4 * math.pi * r * r)
            rat.append(B / v[2 + i])
            ok = ok and near(B, new[b][i], 0.035) and near(field(b, l), new[b][i], 0.035)
    return ok and near(np.mean(rat[:6]), 1.14, 0.02) and near(np.mean(rat[6:]), 1.18, 0.02), \
        'factor %.2f; %.2f' % (np.mean(rat[:6]), np.mean(rat[6:]))


@check(1)
def s13_where_the_ws_gather(bad):
    """mW2c2/(hbar e)... = 1.09e20 T by the plain sum; 0.68 of it is 7.4e19; the edge at 10.607 um is 1.2 to 1.8 of that"""
    B = (80.377e9 * E / C)**2 / (HBAR * E) if not bad else (91.19e9 * E / C)**2 / (HBAR * E)
    lo, hi = 0.9e20 / 7.4e19, 1.3e20 / 7.4e19
    return near(B, 1.09e20) and near(0.68 * B, 7.4e19) and near(lo, 1.2, 0.03) and near(hi, 1.8, 0.03), \
        '%.3e T; %.2f to %.2f' % (B, lo, hi)


# ---------------------------------------------------------------- quotes
Q = [l.rstrip('\n').split('\t') for l in '''
LIGHT-664.md	59	| the separate field | E | about 0.04 eV |
MAKER-658.md	64	So these are two different fields.
RESTORE-654.md	25	649: a separate field that leaks
OURPLANE-660.md	37	How the two fields fit together
OURPLANE-660.md	40	m² = (2.58/ℓt) cos²u − (2.73/ℓ²) sin²u
CHECK-TIE-908.md	21	M's separate field (649) and the heavy field (660) have weight of their own
CHECK-GSHELL-1055.md	77	then only the sum of hill and lines comes out
WHICHFIELD-1054.md	38	kind never told
BULK649-857.md	80	659's law word for word (b3)
BULK649-857.md	24	keep it as a lead, beside today's bulk, and not adopt it
BULK649-857.md	209	*654's* separate field would be the value itself
BULK649-857.md	210	has to run along with the field: not worked
LAWS-968.tsv	103	still a choice
LAWS-968.tsv	174	derived with one premise
MAGNET-1016.md	73	then × e^(−m(y − d))
MAGNET-1016.md	125	just as the filling does.* With no gap the twin is 675's cos²
TENSION-SUMS-750.md	75	They have no width of their own
HOLE-828.md	86	3.1e17; 1.9e13 N
FIND-968-F.md	34	that the filling follows the heavy field's angle is my step
ROWS-998.md	80	in no row
PREMISES-998.tsv	2	in the bulk, in our four directions and in position n's
PREMISES-998.tsv	29	is tied to light's strength firmly enough
CHARGES-1005.md	134	TIE fails then and 676's fading is back
WARPTHEOREM.md	283	this section and the four after it are the record of how the theorem
WARPTHEOREM.md	878	Is the bulk's law exactly Einstein's?
WARPTHEOREM.md	4672	R_AB = 8πG₈(T_AB − g_AB T/6) − 7(1/ℓ² + 3/a²) g_AB
WARPTHEOREM.md	4677	G = G₈ × 15/(2ℓa³)
BULKLAW-1047.md	43	S^ab ⟨K_ab⟩ = [T_ss]
BULKLAW-1047.md	87	with Λ₅
POSITIONLAW-1047.md	45	−[L5]/κ + [T_nn]
CHECK-STRONG-1098.md	77	that is a lone plane; beside the hole it is 1.1e28; 6.8e23 T.
CHECK-HOME-1061.md	75	2.0e9; 7.9e7 | 0.36 | 0.77 | 32,000; 260 | 7.9e27; 4.8e23
NOTLIGHT-1070.md	64	*By numbers the change begins at 0.68 of that, 7.4e19 T*
ELL-INDEX-890.md	38	greatest magnetism
CROSSING-757.md	28	H = 6 Ωᵢⱼ/Ω and U = 3Ω Σkᵢ²Ωᵢᵢ − 21 Σkᵢ²Ωᵢ²
lemmas/find_968_f.py	82	chi'' = s^2 sin^2 u chi
'''.strip().split('\n')]
# the register of rulings still grows: there a quote is held by its item, not by a number
ITEMS = [(649, 'a separate field that lives in the bulk alongside gravity and it leaks into our own'),
         (654, 'the field that leaks is 649\'s, separate from gravity in the bulk beside it'),
         (657, 'Yes, I accept two leaks'), (659, 'a heavy field separate from the one that leaks'),
         (660, 'Yes, our plane is made by this field'),
         (661, '660 makes the heavy field a second and different one'),
         (663, 'All of this suggests yet another field'), (664, 'A heavy field suggests that the fourth field is likely'),
         (676, 'Yes, the bulk is filled with this field, recheck the rows.'),
         (885, 'the heavy field of 660, the separate field of 649, the light field of 664'),
         (1098, 'So f is the one place where a magnet and the bulk\'s shape touch.'),
         (1098, 'there the lines weigh half of the push that our plane has beside the hole'),
         (1099, 'what the plane bears is 1.41 by the record, at 1.3e28; 8.0e23 T'),
         (1107, 'in 676\'s bulk those aren\'t squeezed into threads')]
flat = lambda s: ' '.join(re.sub(r'(?m)^\s*>\s?', '', s).split())
_T = {}


def lines(p):
    if p not in _T:
        for base in (D,):
            if os.path.exists(base + p):
                _T[p] = open(base + p, encoding='utf8').read().split('\n')
                break
        else:
            raise FileNotFoundError(p)
    return _T[p]


@check(1)
def q01_quotes_on_their_lines(bad):
    miss = []
    for p, n, q in Q:
        n = int(n) + bad
        if flat(q) not in flat(' '.join(lines(p)[n - 1:n + 1])) or flat(q)[:12] not in flat(lines(p)[n - 1]):
            miss.append('%s:%d' % (p, n))
    return not miss, '%d quotes' % len(Q) + (' MISSING ' + ', '.join(miss[:6]) if miss else '')


@check(1)
def q02_ms_words_in_their_items(bad):
    L, miss = lines('M-RULINGS-2026-10-03.md'), []
    start = {}
    for i, x in enumerate(L):
        m = re.match(r'(\d{1,4})\. ', x)
        if m:
            start.setdefault(int(m.group(1)), i)
    order = sorted(start.values()) + [len(L)]
    for n, q in ITEMS:
        a = start[n + bad]
        b = order[order.index(a) + 1]
        if flat(q) not in flat(' '.join(L[a:b])):
            miss.append(str(n))
    return not miss, '%d quotes in %d items' % (len(ITEMS), len({n for n, _ in ITEMS})) + (
        ' MISSING ' + ', '.join(miss) if miss else '')


@check(1)
def q03_clash_rows(bad):
    """every «quote» with a page and a line in LAWS-CONTRADICTIONS.tsv; rulings may have moved by up to 400 lines"""
    n, miss = 0, []
    for row in lines('LAWS-CONTRADICTIONS.tsv')[1:]:
        c = row.split('\t')
        for cell in c[3:5]:
            for m in re.finditer(r'([\w./-]+\.(?:md|tsv|html)):(\d+)(?:-(\d+))? «(.+?)»(?= //|$)', cell):
                p, a, b, q = m.groups()
                a, b = int(a) + bad, int(b or a) + bad
                n += 1
                far = 400 if p.startswith('M-RULINGS') else 0
                T = lines(p)[max(0, a - 1 - far):b + far]
                if re.sub(r'\*', '', flat(q)) not in re.sub(r'\*', '', flat('\n'.join(T))):
                    miss.append('%s %s:%d' % (c[0], p, a))
    return not miss and n > 50, '%d quotes' % n + (' MISSING ' + ', '.join(miss[:8]) if miss else '')


# ---------------------------------------------------------------- tables and pages
STATES = {'stands', 'in part', 'superseded', 'contradicts'}


@check(1)
def t01_audit(bad):
    rows = [r.split('\t') for r in lines('LAWS-AUDIT-1098.tsv')[1:] if r]
    ok = all(len(r) == 6 for r in rows)
    read = {r[0] for r in rows if r[5] != 'not read'}
    unread = {r[0] for r in rows if r[5] == 'not read'}
    nine = 'CHECK-REST-921 CHECK-GSHELL-1055 SELF-916 PRINT-916 CROSSING-757 PLANES-MEET-742 ONELENGTH-935 GIVENS-1044 ' \
           'CHECK-743 BULK649-857'.split()
    ok = ok and not read & unread and all(n + '.md' in (unread if bad else read) for n in nine)
    for r in rows:
        name = r[0].replace('lemmas/', 'lemmas/')
        size = len(lines(name))
        ok = ok and (r[2] in STATES if r[5] != 'not read' else r[1].startswith('not read'))
        ok = ok and all(int(x) <= size for x in re.findall(r'\d+', r[4]))
    k = {s: sum(r[2] == s for r in rows if r[5] != 'not read') for s in sorted(STATES)}
    return ok, '%d rows, %d pages; %s; %d not read' % (len(rows), len(read | unread), k, len(unread))


@check(1)
def t02_pages(bad):
    """line lengths (tables, code and quotes of tables apart), the page's length, no maker's name of a program"""
    names = '|'.join(['cl' + 'aude', 'anth' + 'ropic', 'op' + 'us', 'son' + 'net', 'gp' + 't-', 'gem' + 'ini', 'fa' + 'ble'])
    ok, out = True, []
    for p in ('CHECK-LAWS-1098.md', 'LAWS-NOW-1098.md', 'LAWS-AUDIT-1098.tsv', 'LAWS-CONTRADICTIONS.tsv',
              'check_laws_1098.py'):
        T = open(os.path.join(HERE if p.endswith('.py') else D, p), encoding='utf8').read().rstrip('\n').split('\n')
        if p.endswith('.md') and p != 'own0.md':
            long = [i + 1 for i, x in enumerate(T) if len(x) > (121 if not bad else 60) and not x.startswith('|')]
            ok = ok and not long
            out.append('%s %d lines%s' % (p, len(T), ' LONG %s' % long[:5] if long else ''))
        if p.startswith('CHECK'):
            ok = ok and len(T) <= 100
        ok = ok and not re.search(names, '\n'.join(T).replace('/claude-method-works', '').replace('/tmp/claude-0', ''), re.I)
    return ok, '; '.join(out)


@check(1)
def t03_the_mended_page(bad):
    """the corrected page has the lines that were missing, and no question to M that the record answers"""
    t, c = '\n'.join(lines('LAWS-NOW-1098.md')), '\n'.join(lines('LAWS-CONTRADICTIONS.tsv'))
    must = ['| B2′ |', '| B3′ |', '− H²G_AB/18)', '(f/m²)H²/12', 'J^AB − f F̂^AB', '− [Λ₅]/κ₅', '½γ_χ m_χ²(Φ)χ²', 'M\'s separate field']
    must += ['ask M whether'] if bad else []
    return all(m in t for m in must) and 'nobody has said if' not in t and 'To mend: ask M whether' not in c, \
        '%d strings' % len(must)


def main():
    self_ = '--selftest' in sys.argv
    good = caught = nb = 0
    for f, nbad in CHECKS:
        ok, txt = f(0)
        good += bool(ok)
        line = '%-4s %s: %s' % ('ok' if ok else 'FAIL', f.__name__, txt)
        if self_:
            c = 0
            for i in range(1, nbad + 1):
                try:
                    c += not f(i)[0]
                except Exception:
                    c += 1
            caught, nb = caught + c, nb + nbad
            line += '  [broken %d/%d]' % (c, nbad)
        print(line)
    print('%d of %d hold%s' % (good, len(CHECKS), '; %d of %d broken copies caught' % (caught, nb) if self_ else ''))
    return 0 if good == len(CHECKS) and caught == nb else 1


if __name__ == '__main__':
    sys.exit(main())
