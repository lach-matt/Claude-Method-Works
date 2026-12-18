"""RR61 check 4: lem:tl5-hfaleph-kinds and lem:tl5-hfaleph-level (c).

Exact (sympy), from eq:tl5-hfs-cn and def:tl5-hfs-bounds with free symbols for Lambda_a, Lambda^R_a, lambda^nat_k
(k >= 1) and for c^(3nat)_n (which cancels):
  * c^(beta)_n = 0 (n <= 2), 1 (n = 3), 1 + 8 lambda_1 (n = 4), and 1 + 8 nu^(1/2) lambda_1 in the nu-form;
  * identity (b): c^(beta) + c^(o) + c^(v) + c^(delta) + c^(z) = c^nat_n - c^D_n for n = 0..4, also in the nu-form;
  * beta_1^nat(b) = 1 + beta^<=(a, b) + beta^>(a, b).
Enumeration (exact integers): the counts of lem:tl5-hfaleph-level (c): 43 rotation words of length <= 2; for every
word K' the number of pairs (C, k) with C minus its k-th letter = K' is at most 12 + |B| for the rows JB, at most
12 + b min(n, 7) for families of n words of length b, and at most j min(n, 7) for families of words of lengths <= j.
"""
import itertools
import random
import sympy as sp

N = 4
Lam = {0: sp.Integer(0)}
Lam.update({a: sp.Symbol('L%d' % a, positive=True) for a in range(1, N + 1)})
LamR = {a: sp.Symbol('R%d' % a, positive=True) for a in range(0, N + 1)}
lam = {0: sp.Integer(1)}
lam.update({k: sp.Symbol('l%d' % k, positive=True) for k in range(1, N + 1)})
tnu = sp.Symbol('t', positive=True)   # t = nu^(1/2)
nu = tnu**2
c3 = sp.Symbol('c3nat', positive=True)
sb = sp.Symbol('s_flat', positive=True)


def forms(scale):
    """Return Lambda, Lambda^R, lambda^nat, lambda-hat with the nu-scaling applied if scale."""
    s = (lambda a: nu**sp.Rational(a, 2)) if scale else (lambda a: 1)
    L = {a: s(a)*Lam[a] for a in Lam}
    R = {a: s(a)*LamR[a] for a in LamR}
    l_ = {k: s(k)*lam[k] for k in lam}
    lh = dict(l_); lh[0] = sp.sqrt(5)
    return L, R, l_, lh


def compositions(n, m):
    for k in itertools.product(range(n + 1), repeat=m):
        if sum(k) == n:
            yield k


def multinom(k):
    r = sp.factorial(sum(k))
    for x in k:
        r /= sp.factorial(x)
    return r


def Sigma(m, n, f):
    return sp.expand(sum(multinom(k)*f(k) for k in compositions(n, m)))


def run(scale):
    L, R, l_, lh = forms(scale)
    beta1 = lambda k: 1 + 2*sum(sp.binomial(k, j)*L[j] for j in range(1, k + 1))
    beta2 = lambda k: 1 + sum(sp.binomial(l - 1, j - 1)*L[j]*(7 + 10*sum(sp.binomial(l - j, i)*L[i]
                                                                       for i in range(1, l - j + 1)))
                              for l in range(1, k + 1) for j in range(1, l + 1))
    ble = lambda a, b_: 2*sum(sp.binomial(b_, j)*L[j] for j in range(1, b_ + 1) if b_ - j <= a + 1)
    bgt = lambda a, b_: 2*sum(sp.binomial(b_, j)*L[j] for j in range(1, b_ + 1) if b_ - j > a + 1)
    for a in range(N + 1):
        for b_ in range(N + 1):
            assert sp.expand(beta1(b_) - 1 - ble(a, b_) - bgt(a, b_)) == 0
    out = {}
    for n in range(N + 1):
        first = Sigma(4, n, lambda k: l_[k[0]]*l_[k[2]]*beta2(k[3]))
        second = 5*Sigma(5, n, lambda k: l_[k[0]]*l_[k[2]]*R[k[3]])
        third = 16*Sigma(4, n, lambda k: lh[k[0]]*lh[k[1]]*beta1(k[2])*beta1(k[3]))
        c2 = first - 1 + second + third
        cnat = c2 + sb*c3
        cD = 16*Sigma(4, n, lambda k: lh[k[0]]*lh[k[1]])
        cbeta = Sigma(4, n, lambda k: (l_[k[0]]*l_[k[2]]*beta2(k[3])) if (k[1] >= N - 1 and k[3] == 0) else 0)
        co = first - 1 - cbeta + sb*c3
        cv = second + 16*Sigma(4, n, lambda k: lh[k[0]]*lh[k[1]]*(beta1(k[2]) - 1)*(beta1(k[3]) - 1))
        cd = 16*Sigma(4, n, lambda k: lh[k[0]]*lh[k[1]]*(ble(k[2], k[3]) + ble(k[3], k[2])))
        cz = 16*Sigma(4, n, lambda k: lh[k[0]]*lh[k[1]]*(bgt(k[2], k[3]) + bgt(k[3], k[2])))
        assert sp.expand(cbeta + co + cv + cd + cz - (cnat - cD)) == 0, n
        # nonnegativity of the parts other than c^(o) is evident (sums of products of positive symbols);
        # c^(o) - s_flat c3 = first - 1 - cbeta: check it is a polynomial with nonnegative coefficients
        rest = sp.expand(first - 1 - cbeta)
        if rest.free_symbols:
            p = sp.Poly(rest, *sorted(rest.free_symbols, key=str))
            assert all(cf >= 0 for cf in p.coeffs()), (n, p)
        else:
            assert rest >= 0, (n, rest)
        out[n] = sp.simplify(cbeta)
    return out


cb = run(False)
assert cb[0] == 0 and cb[1] == 0 and cb[2] == 0 and cb[3] == 1 and sp.expand(cb[4] - (1 + 8*lam[1])) == 0
cbn = run(True)
assert sp.expand(cbn[4] - (1 + 8*sp.sqrt(nu)*lam[1])) == 0 and cbn[3] == 1
print('c^(beta)_n =', cb, '; nu-form c^(beta)_4 =', cbn[4])
print('identity (b) for n = 0..4, plain and nu-forms: OK')

# ---- counts of lem:tl5-hfaleph-level (c)
rot = list(range(6)); Gam = list(range(7))                # six rotations 0..5, the field T = 6
Jw = [()] + [(a,) for a in rot] + [(a, b) for a in rot for b in rot]
assert len(Jw) == 43


def max_pairs(rows):
    cnt = {}
    for C in rows:
        for k in range(len(C)):
            K = C[:k] + C[k + 1:]
            cnt[K] = cnt.get(K, 0) + 1
    return max(cnt.values()) if cnt else 0


worst = []
for blen in range(0, 3):
    for B in itertools.product(Gam, repeat=blen):
        m = max_pairs([J + B for J in Jw])
        assert m <= 12 + blen, (B, m)
        worst.append((blen, m))
print('rows JB: max pairs per K\' by |B|:', sorted(set(worst)))
random.seed(61)
allw = {b_: list(itertools.product(Gam, repeat=b_)) for b_ in range(0, 4)}
for trial in range(400):
    b_ = random.randint(1, 3); n = random.randint(1, min(30, len(allw[b_])))
    W = random.sample(allw[b_], n)
    m = max_pairs([J + B for J in Jw for B in W])
    assert m <= 12 + b_*min(n, 7), (b_, n, m)
# adversarial family: all words B' with one letter inserted at each place
for b_ in (1, 2, 3):
    W = allw[b_]; n = len(W)
    m = max_pairs([J + B for J in Jw for B in W])
    assert m <= 12 + b_*min(n, 7), (b_, n, m)
    print('family of all %d words of length %d: max pairs %d <= %d' % (n, b_, m, 12 + b_*min(n, 7)))
for trial in range(400):
    j = random.randint(1, 3); n = random.randint(1, 40)
    pool = [w for L_ in range(0, j + 1) for w in allw[L_]]
    V = random.sample(pool, min(n, len(pool)))
    m = max_pairs(V)
    assert m <= j*min(len(V), 7), (j, len(V), m)
print('families V: max pairs <= j min(n, 7): OK')
print('all checks of c4 passed')
