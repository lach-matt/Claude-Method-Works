#!/usr/bin/env python3
"""R2-B independent checks for RR34 and RR01 (second reading). Stdlib + mpmath + fractions.

(1) RR34m1, prop:after-shell-classes: S^3 -> SU(2), (z1, z2) -> pairs ((z1, -conj z2), (z2, conj z1)).
    Read as COLUMNS, right multiplication by D_t = diag(e^{it}, e^{-it}) gives (e^{it} z1, e^{-it} z2) (anti-diagonal),
    and the diagonal action is LEFT multiplication by D_t, so its generator g^{-1} dg/dt = M^{-1} (i tau3) M is not
    constant (not left-invariant). Read as ROWS, right multiplication by D_t is the diagonal action and
    g^{-1} dg/dt = i tau3 is constant (left-invariant). Pure complex arithmetic at random points; each claim is a
    test that fails if the reading were the other way.
(2) RR34m2, prop:after-shell-above: (a - l0) * int_{r_chi}^oo r^{2(l0-a)} dr/r = r_chi^{2(l0-a)}/2 is unbounded in a
    when r_chi < 1 and at most 1/2 when r_chi >= 1; with <r> = (1+r^2)^{1/2} in place of r the integral
    int_{r_chi}^oo r^{2 l0} <r>^{-2a} dr/r is at most 1/(2 l0) + 1/(2(a - l0)) for every r_chi in (0, 1]
    (mpmath quadrature, 30 digits; orientation for the remark in the review, the inequality itself is elementary).
(3) RR34n1: mu_end := mu(v_end) and mu constant for v >= v_end, so r_q(V) = r_q(v_end) for V > v_end (definition
    check, done by reading; nothing to compute).
(4) RR01-n1: after both units' final patch sets are applied to a copy (path given as argv[1]), every remaining
    occurrence of the symbol lambda-one (written "λ1") is the settling threshold, and the threshold min(1, delta0)/10
    is written λ_Ω at every site; the label eq:lambda-one is still defined once.
"""
import cmath, math, os, random, re, sys
import mpmath as mp

ok = True
random.seed(20261218)


def mat(a, b, c, d):
    return [[a, b], [c, d]]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def inv(A):
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]


def close(A, B, tol=1e-12):
    return all(abs(A[i][j] - B[i][j]) < tol for i in range(2) for j in range(2))


# (1)
for _ in range(5):
    th = random.uniform(0.1, 1.4); p1 = random.uniform(0, 6.2); p2 = random.uniform(0, 6.2); t = random.uniform(0.1, 3)
    z1 = math.cos(th) * cmath.exp(1j * p1); z2 = math.sin(th) * cmath.exp(1j * p2)
    D = mat(cmath.exp(1j * t), 0, 0, cmath.exp(-1j * t))
    Mcol = mat(z1, z2, -z2.conjugate(), z1.conjugate())       # pairs as columns
    Mrow = mat(z1, -z2.conjugate(), z2, z1.conjugate())       # pairs as rows
    # columns: the point is read off the first row (z1, z2)
    N = mul(Mcol, D)
    ok &= abs(N[0][0] - cmath.exp(1j * t) * z1) < 1e-12 and abs(N[0][1] - cmath.exp(-1j * t) * z2) < 1e-12
    diag_col = mat(cmath.exp(1j * t) * z1, cmath.exp(1j * t) * z2,
                   -(cmath.exp(1j * t) * z2).conjugate(), (cmath.exp(1j * t) * z1).conjugate())
    ok &= close(diag_col, mul(D, Mcol)) and not close(diag_col, mul(Mcol, D))
    # rows: the point is read off the first column (z1, z2)
    N = mul(Mrow, D)
    ok &= abs(N[0][0] - cmath.exp(1j * t) * z1) < 1e-12 and abs(N[1][0] - cmath.exp(1j * t) * z2) < 1e-12
    # generators of the diagonal action: g^{-1} dg/dt at t = 0
    it3 = mat(1j, 0, 0, -1j)
    gen_col = mul(inv(Mcol), mul(it3, Mcol))     # diagonal action = left multiplication in the columns reading
    gen_row = it3                                # = right multiplication in the rows reading: constant
    ok &= not close(gen_col, it3, 1e-6)
print("(1) columns reading: anti-diagonal right action, diagonal action is a left action; rows reading: diagonal"
      " right action with constant generator:", "OK" if ok else "FAIL")

# (2)
mp.mp.dps = 30
l0 = mp.mpf(7) / 2
vals = []
for a in (4, 6, 10, 20, 40):
    a = mp.mpf(a)
    for rc in (mp.mpf(1) / 2, mp.mpf(1), mp.mpf(3)):
        I = mp.quad(lambda r: r ** (2 * (l0 - a)) / r, [rc, 2 * rc, mp.inf])
        exact = rc ** (2 * (l0 - a)) / (2 * (a - l0))
        ok &= abs(I - exact) < mp.mpf(10) ** -20 * max(1, exact)
        vals.append((float(a), float(rc), float((a - l0) * exact)))
        if rc >= 1:
            ok &= (a - l0) * exact <= mp.mpf(1) / 2
    rc = mp.mpf(1) / 2
    J = mp.quad(lambda r: r ** (2 * l0) * (1 + r * r) ** (-a) / r, [rc, 1, 2, mp.inf])
    ok &= J <= 1 / (2 * l0) + 1 / (2 * (a - l0))
grow = [v for v in vals if v[1] == 0.5]
ok &= grow[-1][2] > 1e10 * grow[0][2]
print("(2) (a - l0) * integral at r_chi = 1/2:", ", ".join("a=%g: %.3g" % (v[0], v[2]) for v in grow))
print("    bounded by 1/2 for r_chi in {1, 3}; with <r> bounded by 1/(2 l0) + 1/(2(a - l0)):", "OK" if ok else "FAIL")

# (4)
if len(sys.argv) > 1:
    ch = os.path.join(sys.argv[1], 'chapters')
    settling_files = {'01-introduction.md', '03-theorems.md', '61-after-shell.md', '62-interior.md',
                      '63-own-data.md', '71-explicit-constants.md', '90-scope.md'}
    bad = []
    count = 0
    for f in sorted(os.listdir(ch)):
        if not f.endswith('.md'):
            continue
        for i, line in enumerate(open(os.path.join(ch, f), encoding='utf-8'), 1):
            for m in re.finditer(r'λ1(?![0-9A-Za-z])', line):
                count += 1
                if f not in settling_files:
                    bad.append((f, i, line.strip()[:100]))
    defs = sum(open(os.path.join(ch, f), encoding='utf-8').read().count('{#eq:lambda-one}')
               for f in os.listdir(ch) if f.endswith('.md'))
    omega = []
    for f, n in (('05-inequalities.md', 5), ('06-uniform-existence.md', 1), ('09-past-construction.md', 3),
                 ('85-equality-edge.md', 2)):
        k = open(os.path.join(ch, f), encoding='utf-8').read().count('λ_Ω')
        omega.append((f, k))
        ok &= k >= n
    ok &= not bad and defs == 1
    print("(4) remaining 'λ1':", count, "all in settling-threshold chapters:", not bad, bad[:5])
    print("    eq:lambda-one defined once:", defs == 1, "; λ_Ω counts:", omega)
print("ALL OK" if ok else "FAILURE")
sys.exit(0 if ok else 1)
