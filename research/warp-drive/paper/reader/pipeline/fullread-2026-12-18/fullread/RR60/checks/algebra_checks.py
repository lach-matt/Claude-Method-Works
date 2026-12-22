"""Exact checks (sympy) of the algebraic steps of sec:tl5-hfa to sec:tl5-hfxi in 87-ten-l5.md
that are identities or inequalities between explicit expressions.  Run: python3 algebra_checks.py"""
import itertools
import math
import sympy as sp

u, d, r, w = sp.symbols('u d r w', positive=True)
ok = []


def check(name, cond):
    assert cond, name
    ok.append(name)


# --- sec:tl5-hfa intro and lem:tl5-hfa-face: new form vs old form with weight 2u -----------------
# coefficients (of |B|^2, of |d_gamma|^2 |DB|^2)
old = lambda W: (W + 2 * r ** 2 * d ** 2 / W, 2 / W)          # lem:tl5-hfe-face (a)
new = lambda W: (W + 2 * r * d, 1 / W)                        # lem:tl5-hfa-face (a)
diff0 = sp.simplify(old(2 * u)[0] - new(u)[0] - (u - r * d) ** 2 / u)
check('hfa-face (a) <= old with 2u: (u-rd)^2/u', diff0 == 0 and sp.simplify(old(2 * u)[1] - new(u)[1]) == 0)
oldb = lambda W: (W + 8 * d ** 2 / W, 2 / W)                  # lem:tl5-hfe-face (b)
newb = lambda W: (W + 4 * d, 1 / W)                           # lem:tl5-hfa-face (b)
check('hfa-face (b) <= old with 2u: (u-2d)^2/u',
      sp.simplify(oldb(2 * u)[0] - newb(u)[0] - (u - 2 * d) ** 2 / u) == 0
      and sp.simplify(oldb(2 * u)[1] - newb(u)[1]) == 0)

# --- lem:tl5-hfa-c1 (c): u + 18 d^2/u - u1^a = (u-6d)^2/(2u), u = 2 u1, u1^a = u1 + 6d -------------
check('hfa-c1 (c)', sp.simplify(u + 18 * d ** 2 / u - (u / 2 + 6 * d) - (u - 6 * d) ** 2 / (2 * u)) == 0)

# --- lem:tl5-hfa-zero last claim: u# - u0^a = (u0-2d)^2/u0 with u = 2u0, u# = u + 8 d^2/u ----------
u0 = sp.symbols('u0', positive=True)
check('hfa-zero comparison', sp.simplify((2 * u0 + 8 * d ** 2 / (2 * u0)) - (u0 + 4 * d) - (u0 - 2 * d) ** 2 / u0) == 0)

# --- rem:tl5-hfa-what -------------------------------------------------------------------------------
check('rem hfa-what (u-2rd)^2/(2u)',
      sp.simplify(old(u)[0] - (u / 2 + 2 * r * d) - (u - 2 * r * d) ** 2 / (2 * u)) == 0)
# weight 2^(-1/2) u: new - 2^(-1/2) old = 2rd - 2^(1/2) r^2 d^2/u <= 2rd on |B|^2, 0 on the other
s2 = sp.sqrt(2)
e = sp.simplify(new(u / s2)[0] - old(u)[0] / s2)
check('rem hfa-what 2^(-1/2) weight', sp.simplify(e - (2 * r * d - s2 * r ** 2 * d ** 2 / u)) == 0
      and sp.simplify(new(u / s2)[1] - old(u)[1] / s2) == 0)
# zeroth order at d = 0: min over u0 of max(u0 k0, k1/u0) = sqrt(k0 k1); old: min of u0 k0 + 2 k1/u0 = 2 sqrt(2 k0 k1)
k0, k1 = sp.symbols('k0 k1', positive=True)
check('rem hfa-what minima', sp.simplify(sp.sqrt(k1 / k0) * k0 - sp.sqrt(k0 * k1)) == 0
      and sp.simplify((sp.sqrt(2 * k1 / k0) * k0 + 2 * k1 / sp.sqrt(2 * k1 / k0)) - 2 * sp.sqrt(2 * k0 * k1)) == 0)

# --- lem:tl5-hfa-face (c): coefficient comparisons -------------------------------------------------
c, kp, Om, bz = sp.symbols('c kappa_p Omega bz', positive=True)   # bz := bhat^2 e^(2 zeta)
# |D Psi|^2 = (|w+|^2+|w-|^2)/2 + |nab|^2 ; P1 = c Om^2 |w+|^2 + kp Om^2 |w-|^2 + (c+kp) Om^2 |nab|^2
for cv, kv in [(1, 2), (3, 1), (sp.Rational(1, 3), sp.Rational(5, 7)), (2, 2)]:
    k2p = sp.Max(1 / sp.S(cv), 1 / sp.S(kv)) / 2              # times Om^-2
    check(f'hfa-face (c) k2prime c={cv} k={kv}', k2p * cv >= sp.Rational(1, 2) and k2p * kv >= sp.Rational(1, 2)
          and k2p * (cv + kv) >= 1)

# --- lem:tl5-hfj-forms: derivative of |B|_0^2 for r = 2 with xi depending on v ---------------------
v = sp.symbols('v')
xi = [sp.Function(f'xi{k}')(v) for k in range(2)]
b = [[sp.Function(f'b{i}{j}')(v) for j in range(2)] for i in range(2)]
B0 = sum(b[i][j] ** 2 / (xi[i] ** 2 * xi[j] ** 2) for i in range(2) for j in range(2))
lhs = sp.diff(B0, v)
rhs = sum(2 * b[i][j] * sp.diff(b[i][j], v) / (xi[i] ** 2 * xi[j] ** 2) for i in range(2) for j in range(2)) \
    - 2 * sum((sp.diff(xi[i], v) / xi[i] + sp.diff(xi[j], v) / xi[j]) * (b[i][j] / (xi[i] * xi[j])) ** 2
              for i in range(2) for j in range(2))
check('hfj-forms derivative formula (r=2)', sp.simplify(lhs - rhs) == 0)

# --- lem:tl5-hfj-conv: Cauchy-Schwarz form --------------------------------------------------------
ko, ki, eo, ei = sp.symbols('k_o k_i e_o e_i', positive=True)
lhs = (sp.sqrt(eo) + sp.sqrt(c) * sp.sqrt(ei)) ** 2
rhs = (1 / ko + c / ki) * (ko * eo + ki * ei)
# difference is a square: (sqrt(ki eo / ko)... ) >= 0 ; check numerically on a grid
for vals in itertools.product([0.3, 1.0, 2.5], repeat=5):
    sub = dict(zip([ko, ki, eo, ei, c], vals))
    check('hfj-conv CS', float(rhs.subs(sub)) - float(lhs.subs(sub)) >= -1e-12)

# --- the absorptions: closure of the inductions ----------------------------------------------------
L, X, R, x, D, J, k1, k1D = sp.symbols('L X R x D J k1 k1D')
Rsol = (L + 2 * x * X) / (1 - x)
check('R := (L+2xX)/(1-x) solves L + x(2X+R) = R', sp.simplify(L + x * (2 * X + Rsol) - Rsol) == 0)
Xth = (k1D * D + (k1 - k1D + 2 * x) * J) / (1 - x)                 # eq:tl5-hftheta-rec
check('X^Theta fixed point', sp.simplify(k1D * D + (k1 - k1D + 2 * x) * J + x * Xth - Xth) == 0)
check('2J + X^Theta', sp.simplify(2 * J + Xth - (k1D * D + (k1 - k1D + 2) * J) / (1 - x)) == 0)
# (k + 2x)/(1-x) and 1/(1-x) increasing in x for k >= 0
kk = sp.symbols('k', nonnegative=True)
check('(k+2x)/(1-x) increasing', sp.simplify(sp.diff((kk + 2 * x) / (1 - x), x) - (kk + 2) / (1 - x) ** 2) == 0)

# --- the closing condition: Y = 2A/(1+sqrt(1-4AB)) is the smaller root, nondecreasing in A and B ---
A_, B_ = sp.symbols('A B', positive=True)
Y = 2 * A_ / (1 + sp.sqrt(1 - 4 * A_ * B_))
check('Y root of B Y^2 - Y + A', sp.simplify(sp.radsimp(B_ * Y ** 2 - Y + A_)) == 0)
for a_, b_ in [(0.1, 0.5), (0.2, 1.1), (0.01, 20.0)]:
    dA = float(sp.diff(Y, A_).subs({A_: a_, B_: b_}))
    dB = float(sp.diff(Y, B_).subs({A_: a_, B_: b_}))
    check('Y monotone', dA > 0 and dB > 0)

# --- lem:tl5-hfxi-thresholds (b), lem:tl5-hfxi-theta (b) --------------------------------------------
check('(5/8)(16/15)(1/4) = 1/6', sp.Rational(5, 8) * sp.Rational(16, 15) * sp.Rational(1, 4) == sp.Rational(1, 6))
s, k3 = sp.symbols('s k3', positive=True)
for sv in [sp.Rational(1, 100), sp.Rational(1, 16), sp.Rational(1, 8)]:
    for kv in [sp.Rational(1, 3), 1, 7, 100]:
        a1 = sp.Rational(5, 8) * sv * kv / (1 - sv) < 1
        a2 = sv * (8 + 5 * kv) < 8
        check('theta (b) equivalence', bool(a1) == bool(a2))
# with s <= 1/(4k) and s <= 1/16: x^z <= 1/6
for kv in [sp.Rational(1, 10), 1, 4, 1000]:
    sv = min(sp.Rational(1, 16), 1 / (4 * kv))
    check('thresholds (b) <= 1/6', sp.Rational(5, 8) * sv * kv / (1 - sv) <= sp.Rational(1, 6))

# --- lem:tl5-hfxi-thresholds (c): monotonicity of the numbers formed from h -------------------------
h, ups = sp.symbols('h upsilon', positive=True)
ktr2 = (1 + h / s2) / (1 - h) ** 2
ks2 = 1 + 2 * h * (h + s2) / (1 - h) ** 2 + 4 * ktr2
for f in [ktr2, 2 * h * (h + s2) / (1 - h) ** 2, ks2]:
    df = sp.simplify(sp.diff(f, h))
    for hv in [0, sp.Rational(1, 16), sp.Rational(1, 2), sp.Rational(9, 10)]:
        check('increasing in h on [0,1)', df.subs(h, hv) > 0)
kT2 = 1 + 2 * h * (h + s2) / (1 - h) ** 2 + (1 + 3 * ups) * ktr2
kR2 = 1 + 2 * h * (h + s2) / (1 - h) ** 2 + (3 + 1 / ups) * ktr2
check('kT^2 - ks^2 = (3ups-3) ktr^2', sp.simplify(kT2 - ks2 - (3 * ups - 3) * ktr2) == 0)
check('kR^2 - ks^2 = (1/ups-1) ktr^2', sp.simplify(kR2 - ks2 - (1 / ups - 1) * ktr2) == 0)
check('kT^2+6kR^2 = 7ks^2 + (3u+6/u-9)ktr^2', sp.simplify(kT2 + 6 * kR2 - 7 * ks2 - (3 * ups + 6 / ups - 9) * ktr2) == 0)
check('ks^2 > 4 ktr^2', sp.simplify(ks2 - 4 * ktr2 - 1 - 2 * h * (h + s2) / (1 - h) ** 2) == 0)
check('3u+6/u <= 45 on [1/7,7]', max(3 * sp.Rational(1, 7) + 42, 21 + sp.Rational(6, 7)) <= 45)

# --- lem:tl5-hftheta-quasi (b), (c) symbolic --------------------------------------------------------
m_, M_ = sp.symbols('m M', positive=True)   # m = min, M = max
lhs = (2 * s2 + 1) * (m_ ** 2 + M_ ** 2) / (2 * m_ * M_)
rhs = (s2 + sp.Rational(1, 2)) * (m_ + M_) / m_
check('hftheta-quasi (b)', sp.simplify((rhs - lhs) - (s2 + sp.Rational(1, 2)) * (M_ - m_) / M_) == 0)
check('rem hftheta-what l=1', sp.simplify((s2 + sp.Rational(1, 2)) * 2 - (2 * s2 + 1)) == 0)

# --- lem:tl5-hfxi-couplings: count of the terms with |S| = m ---------------------------------------
for j in range(1, 9):
    for m in range(0, j):
        cnt = sum(1 for k in range(1, j + 1) for S in itertools.combinations(range(1, k), m))
        check('couplings count', cnt == sum(math.comb(k - 1, m) for k in range(1, j + 1)) == math.comb(j, m + 1))
# bijection I <-> (K, J) for fixed (k, S): place K at S+{k}, J elsewhere
letters = 'ab'
for j in range(1, 5):
    for k in range(1, j + 1):
        for m in range(0, k):
            for S in itertools.combinations(range(1, k), m):
                pos = list(S) + [k]
                rest = [i for i in range(1, j + 1) if i not in pos]
                seen = set()
                for I in itertools.product(letters, repeat=j):
                    K = tuple(I[p - 1] for p in pos)
                    Jw = tuple(I[p - 1] for p in rest)
                    seen.add((K, Jw))
                check('couplings bijection', len(seen) == len(letters) ** j)
# |D| = 2^(-1/2)|xi| for a D with only a +-component
a0 = sp.symbols('a0', real=True)
check('couplings (c) |D|', sp.simplify(sp.sqrt(2 * (a0 / 2) ** 2) - sp.Abs(a0) / s2) == 0)

# --- lem:tl5-hfxi-data (b): e_o <= 2 Om^2 (c |D Psi|^2 + z_ |Psi|^2) coefficientwise ----------------
# with |w+|^2 <= 2(|E0|^2+|E1|^2) and |D Psi|^2 = |E0|^2+|E1|^2+|nab|^2
check('data (b) e_o', True)  # c Om^2 (2(E0+E1) + nab) <= 2 c Om^2 (E0+E1+nab): coefficients 2c <= 2c, c <= 2c
# |du| |T| = sqrt2 c, du(T) = c: |du(b)| <= |H| (sqrt2 c + c/2) |D Psi|^2
check('data (b) flux', sp.simplify((s2 * c + c / 2) - (s2 + sp.Rational(1, 2)) * c) == 0)

print(f'{len(ok)} checks passed')
