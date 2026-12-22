"""W-RW49M2: exact checks, in rational arithmetic, of the claims REPAIR.md rests on. Stdlib only.

Part 1  the gap is real. On a model edge (v, θ) with the sup distance, 𝒦′ is a roof over [0, 1] of depth
        h(θ) = min(θ, 1 − θ) beyond v_1 = 1. Data of C^m size at most ε: a fixed bump at θ = 1/2 and a tiny bump whose
        support reaches the angle t. Requiring the extended support (β of length ℓ, the same for all angles) to lie in the
        interior of 𝒦′ forces ℓ < t; then the extended data have C^1 size at least (15/8) a/ℓ > (15/8) a/t, a the value
        of the fixed bump, so no constant depending on 𝒦′ alone bounds them as t → 0. Controls: ℓ = t is refused (the
        support's end point lies on the boundary of 𝒦′); with δ_𝒦 fixed, ℓ = min(δ_1, δ_𝒦/2) is admitted for every
        datum whose support is at distance at least δ_𝒦 from N ∖ 𝒦′ (exact distance), the extension keeps distance
        at least δ_𝒦/2, and max |β'| is fixed by δ_𝒦; in a box of height δ_𝒦, ℓ = δ_𝒦 is refused (the bound is sharp).
Part 2  F2, the uniqueness margin. Transport along x' = κ_1 and x' = κ_2, |κ_1 − κ_2| ≤ 2κ, for a time T, from
        𝒦 = [−a, a], against the tube of the second field from 𝒦″ = [−a − η, a + η] ⊂ interior of 𝒦′ = [−a − d, a + d]:
        an η that works exists exactly when 2κT < d. Control: 2κT = d fails.
Part 3  F3, the weight κ̄_A. With 𝒦^♯ = 𝒦′ and 𝒦″ ⊃ 𝒦′ no function is 1 on 𝒦″ and supported in the interior of 𝒦^♯
        (the end point of 𝒦′ is a witness); with 𝒦^♯ the closed η_2-neighbourhood of 𝒦′ and 𝒦″ within η_2/3 of 𝒦′, a
        smoothstep weight satisfies both, checked exactly at its break points.
Part 4  n: on N (u = 0 or v = 0) the union {u ≤ u_1 + ℓ} ∪ {v ≤ v_1 + ℓ} is all of N; the intersection is the
        support's set and lies in [0, l_u) × [0, l_v) for ℓ < δ_1. Control: (0, v_1 + 2δ_1) separates them.
Part 5  the exact distance used in Part 1 against a brute-force minimum over a rational grid of the complement, and the
        fact that it is θ/2, not the depth θ along the generator, at v = v_1: the margin of the theorem is a distance.

Run: python3 check_dependence.py      (exit 0 iff every check and every control comes out as stated)
"""
from fractions import Fraction as Fr
import sys

OK = []


def rep(name, cond):
    OK.append(bool(cond))
    print(f"  {'PASS' if cond else 'FAIL'}  {name}")


# ---------- polynomials with rational coefficients (list, lowest degree first)
def pmul(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def ppow(p, n):
    r = [Fr(1)]
    for _ in range(n):
        r = pmul(r, p)
    return r


def pder(p):
    return [i * p[i] for i in range(1, len(p))] or [Fr(0)]


def pev(p, x):
    return sum(c * x ** i for i, c in enumerate(p))


def sup_bound(p):
    """an upper bound of |p| on [-1, 1]: the sum of the absolute coefficients (exact)"""
    return sum(abs(c) for c in p)


# ---------- Part 1
def part1(m=4):
    print('Part 1: under RR49-r2-2 the constant C of the extended data depends on the depth of 𝒦_A in 𝒦_A′')
    v1 = Fr(1)
    h = lambda th: min(th, 1 - th)                       # depth of the roof beyond v_1
    interior = lambda v, th: 0 < th < 1 and v < v1 + h(th)
    bump = ppow([Fr(1), Fr(0), Fr(-1)], m + 1)           # (1 - x^2)^(m+1), C^m on R when extended by 0
    ders, p = [], bump
    for j in range(m + 1):
        ders.append(sup_bound(p))
        p = pder(p)
    Mm = max(ders)                                       # bounds sup |D^j bump|, j <= m, on [-1, 1]
    # main bump: eps * bump(4(θ - 1/2)) / (Mm 4^m): C^m size <= eps; value at 1/2: a = eps / (Mm 4^m)
    eps = Fr(1)
    a = eps / (Mm * 4 ** m)
    # tiny bump: eps t^m bump((θ - 2t)/t) / Mm on [t, 3t]: its j-th derivatives are at most eps t^(m-j) <= eps
    rows = []
    for k in list(range(2, 11)) + [40]:
        t = Fr(1, 2 ** k)
        tiny_size = max(eps * t ** m * t ** (-j) * ders[j] / Mm for j in range(m + 1))
        # the closed extended support contains (v_1 + ℓ, t), the left end of the tiny bump's support
        admit = lambda l: interior(v1 + l, t) and interior(v1 + l, Fr(1, 2))
        lmax_ok = admit(t / 2) and not admit(t)
        # smoothstep cut-off β(s) = 1 - S(s/ℓ), S = 6x^5 - 15x^4 + 10x^3: max |β'| = (15/8)/ℓ at s = ℓ/2
        S = [Fr(0), Fr(0), Fr(0), Fr(10), Fr(-15), Fr(6)]
        dS = pder(S)
        top = pev(dS, Fr(1, 2))
        grid_max = max(pev(dS, Fr(i, 64)) for i in range(65))
        # the extended main bump is a * β(v - v_1) at θ = 1/2 (its v-jet at v_1 being that of a constant),
        # so its C^1 size is at least a * max|β'|, and ℓ < t gives more than (15/8) a / t
        lower = a * top / t
        rows.append((t, tiny_size <= eps, lmax_ok, top == Fr(15, 8) and grid_max == top, lower / eps))
    for t, s_ok, l_ok, b_ok, ratio in rows:
        print(f'    t = {str(t):7}  data size <= eps: {s_ok}  ℓ = t/2 admitted, ℓ = t refused: {l_ok}  '
              f'max S\' = 15/8: {b_ok}  C^1 size / eps > {float(ratio):.4g}')
    rep('every datum has C^m size at most eps (m = %d)' % m, all(r[1] for r in rows))
    rep('the interior clause admits ℓ = t/2 and refuses ℓ = t, for every t (control)', all(r[2] for r in rows))
    rep('max |S\'| = 15/8 exactly (and no grid point exceeds it)', all(r[3] for r in rows))
    ratios = [r[4] for r in rows]
    rep('the lower bound for C is (15/8)(a/eps)/t: it doubles as t halves and exceeds 1000 at t = 2^-40 '
        '(C is not bounded in terms of 𝒦′ alone)',
        all(ratios[i + 1] == 2 * ratios[i] for i in range(len(ratios) - 2)) and ratios[-1] > 1000
        and ratios[-1] == ratios[0] * 2 ** 38)
    # route 2: δ_𝒦 fixed; a datum is admissible when its support is at distance >= δ_𝒦 from N ∖ 𝒦′
    d1 = Fr(1, 4)
    for dK in (Fr(1, 8), Fr(1, 64)):
        l = min(d1, dK / 2)
        angles = [Fr(i, 512) for i in range(513)]
        adm = [th for th in angles if roof_dist(v1, th) >= dK]
        rep(f'route 2, δ_𝒦 = {dK}: ℓ = min(δ_1, δ_𝒦/2) = {l} is admitted at all {len(adm)} admissible angles, '
            f'with max|β\'| = {Fr(15, 8) / l} fixed by δ_𝒦', adm and all(interior(v1 + l, th) for th in adm))
        rep(f'route 2, δ_𝒦 = {dK}: the extension keeps distance >= δ_𝒦/2 from N ∖ 𝒦′ (exact distance)',
            all(roof_dist(v1 + s_, th) >= dK / 2 for th in adm for s_ in (Fr(k, 16) * l for k in range(17))))
        # control, box geometry: 𝒦′ = [0, 1] x [0, v_1 + D], D = δ_𝒦; ℓ = δ_𝒦 puts the end point on the top face
        box_int = lambda v, th: 0 < th < 1 and v < v1 + dK
        rep(f'route 2 control, box of height δ_𝒦 = {dK}: ℓ = δ_𝒦/2 admitted, ℓ = δ_𝒦 refused',
            box_int(v1 + dK / 2, Fr(1, 2)) and not box_int(v1 + dK, Fr(1, 2)))


def roof_dist(v, th, v1=Fr(1)):
    """exact sup distance from a point (v, θ) of the roof 𝒦′ = {0 <= θ <= 1, v <= v_1 + min(θ, 1 - θ)} to its
    complement (in θ ∈ R, 0 <= v <= v_1 + 1): the minimum of a piecewise linear function, taken at its break points"""
    h = lambda x: min(x, 1 - x)
    c = v1 - v
    cands = {Fr(0), Fr(1), Fr(1, 2), th, (c + 1 + th) / 2, (th - c) / 2}
    roof = min(max(abs(x - th), c + h(x)) for x in cands if 0 <= x <= 1)
    return min(th, 1 - th, roof)


# ---------- Part 2
def part2():
    print('Part 2 (F2): the uniqueness argument needs (ε + ε_2) small against the depth d')
    a, T = Fr(1), Fr(3)

    def works(kappa, d):
        # need eta with 2 kappa T <= eta (worst curve) and eta < d (𝒦″ inside the interior of 𝒦′)
        need = 2 * kappa * T
        if not need < d:
            return False
        eta = need
        # verify on the worst and on sample curves: x0 + (k1 - k2) T in [-a - eta, a + eta]
        for x0 in (-a, -a / 2, Fr(0), a / 2, a):
            for dk in (-2 * kappa, Fr(0), 2 * kappa):
                if not (-a - eta <= x0 + dk * T <= a + eta):
                    return False
        return True

    for d in (Fr(1, 2), Fr(1, 20), Fr(1, 200)):
        k_edge = d / (2 * T)
        rep(f'd = {d}: κ = d/(4T) works', works(k_edge / 2, d))
        rep(f'd = {d}: κ = d/(2T) fails (control)', not works(k_edge, d))


# ---------- Part 3
def part3():
    print('Part 3 (F3): the weight κ̄_A needs 𝒦_A^♯ to contain a neighbourhood of 𝒦_A′')
    K1 = Fr(1)                                           # 𝒦′ = [-1, 1]
    # old: 𝒦^♯ = 𝒦′, 𝒦″ ⊃ 𝒦′. κ̄ = 1 on 𝒦″ forces κ̄(1) = 1; supp κ̄ ⊂ int 𝒦^♯ = (-1, 1) forces κ̄(1) = 0.
    in_int_old = lambda x: -K1 < x < K1
    rep('old 𝒦^♯: the point 1 lies in 𝒦″ and not in the interior of 𝒦^♯, so no κ̄ exists', not in_int_old(K1))
    eta2 = Fr(3, 10)
    lo = K1 + eta2 / 3                                   # 𝒦″ ⊂ [-lo, lo]
    hi = K1 + 2 * eta2 / 3                               # κ̄ vanishes for |x| >= hi
    S = lambda x: 6 * x ** 5 - 15 * x ** 4 + 10 * x ** 3

    def kbar(x):
        y = abs(x)
        if y <= lo:
            return Fr(1)
        if y >= hi:
            return Fr(0)
        return 1 - S((y - lo) / (hi - lo))

    pts = [Fr(i, 300) * (K1 + eta2) for i in range(-300, 301)]
    rep('new 𝒦^♯ = [-1 - η_2, 1 + η_2]: κ̄ = 1 on 𝒦″', all(kbar(x) == 1 for x in pts if abs(x) <= lo))
    rep('new: κ̄ vanishes outside [-1 - 2η_2/3, 1 + 2η_2/3], inside the interior of 𝒦^♯',
        all(kbar(x) == 0 for x in pts if abs(x) >= hi) and hi < K1 + eta2)
    rep('new: κ̄ takes values in [0, 1] and is continuous with its first two derivatives at the break points',
        all(0 <= kbar(x) <= 1 for x in pts) and S(Fr(0)) == 0 and S(Fr(1)) == 1
        and (lambda d: d(Fr(0)) == 0 and d(Fr(1)) == 0)(lambda x: 30 * x ** 4 - 60 * x ** 3 + 30 * x ** 2)
        and (lambda d: d(Fr(0)) == 0 and d(Fr(1)) == 0)(lambda x: 120 * x ** 3 - 180 * x ** 2 + 60 * x))


# ---------- Part 4
def part4():
    print('Part 4 (n): the union of the two half-spaces is vacuous on N; the intersection is meant')
    u1, v1, d1 = Fr(2), Fr(3), Fr(1, 2)
    l = d1 / 2
    lu, lv = u1 + d1, v1 + d1
    N = [(Fr(0), v1 * 0 + Fr(i, 40) * (v1 + 2 * d1)) for i in range(41)] + \
        [(Fr(i, 40) * (u1 + 2 * d1), Fr(0)) for i in range(41)]
    union = lambda p: p[0] <= u1 + l or p[1] <= v1 + l
    inter = lambda p: p[0] <= u1 + l and p[1] <= v1 + l
    rep('every point of N (u = 0 or v = 0) lies in the union', all(union(p) for p in N))
    rep('the intersection lies in [0, l_u) × [0, l_v) for ℓ < δ_1', all(p[0] < lu and p[1] < lv for p in N if inter(p)))
    far = (Fr(0), v1 + 2 * d1)
    rep('control: (0, v_1 + 2δ_1) is in the union and not in the intersection', union(far) and not inter(far))


# ---------- Part 5
def part5():
    print('Part 5: the exact distance of Part 1 against a brute-force minimum over a rational grid of the complement')
    v1 = Fr(1)
    h = lambda th: min(th, 1 - th)
    n = 96
    outside = [(Fr(i, n) * 2, Fr(j, n) * Fr(3, 2) - Fr(1, 4)) for i in range(n + 1) for j in range(n + 1)]
    outside = [(v, th) for v, th in outside if not (0 <= th <= 1 and v <= v1 + h(th))]
    dist = lambda p, q: max(abs(p[0] - q[0]), abs(p[1] - q[1]))
    pts = [(v1 - Fr(1, 4), Fr(1, 3)), (v1, Fr(1, 8)), (v1, Fr(1, 2)), (v1 + Fr(1, 16), Fr(1, 5)), (v1, Fr(7, 8))]
    good = True
    for p in pts:
        ex = roof_dist(*p)
        brute = min(dist(p, z) for z in outside)
        ok = ex <= brute <= ex + Fr(2, n)
        good = good and ok
        print(f'    point {tuple(str(x) for x in p)}: exact {ex}, grid minimum {brute}  {"agree" if ok else "DISAGREE"}')
    rep('the exact distance is never above the grid minimum and within the grid step of it', good)
    rep('at v = v_1 the distance is θ/2 for θ <= 1/2 (the depth along the generator is θ): the margin is metric, '
        'not the depth', all(roof_dist(v1, Fr(k, 64)) == Fr(k, 128) for k in range(33)))


if __name__ == '__main__':
    part1()
    part2()
    part3()
    part4()
    part5()
    n = len(OK)
    print(f'{sum(OK)} of {n} checks pass')
    sys.exit(0 if all(OK) else 1)
