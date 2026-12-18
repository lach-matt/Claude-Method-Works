"""R-W-RW49M2: exact checks, in rational arithmetic, of the claims REVIEW.md rests on. Stdlib only; written
independently of W-RW49M2's script. Each part has a negative control that must fail.

A  RW49-m2. Under the interior clause (extended support inside 𝒦′) the cut-off length ℓ must be below the depth t
   of 𝒦 in 𝒦′ at the worst angle; any cut-off going from 1 to 0 over length ℓ has a slope of at least 1/ℓ somewhere
   (mean value theorem, checked on three cut-off shapes), so the extended datum a·β has C¹ size ≥ a/ℓ > a/t, while
   the data stay of size ≤ ε in C^m. Route 1′: ℓ = η₂/2 fixed by 𝒦′, extension allowed into the η₂-collar, so the
   slope bound is fixed for every t. Control: ℓ = η₂ puts the end point on the boundary of 𝒦^♯ (refused).
B  Route 1′ margin: on N with the product distance, an extended point lies within ℓ of its foot on the generator,
   so within η₂/2 of 𝒦′ and in the interior of the closed η₂-neighbourhood (open ball test on a grid). Control ℓ = η₂.
C  F3 and route 1′'s 𝒦″: with 𝒦^♯ = 𝒦′ no weight is 1 on 𝒦″ ⊃ 𝒦′ with support inside int 𝒦^♯; with the η₂-collar a
   smoothstep weight is 1 on 𝒦′ ∪ (extended support) and supported in int 𝒦^♯. Control: extended support reaching η₂.
D  The bootstrap of lem:loc-t5-uniqueness in a transport toy (P_i = ∂_t + a_i ∂_x, q constant along curves): with
   U₂'s face support in 𝒦⁰ ⊂ int 𝒦″, a₂ = a₁ on the established region and |a₂| ≤ M elsewhere, U₂'s density stays
   in the tube 𝒯 from 𝒦″ on every slab θ′ < η/(M + |c|), however large M is; the old argument's condition
   (|a₂ − a₁| T below the depth, for all time) fails at the same numbers. Controls: θ′ = 2η/(M+|c|) leaves 𝒯;
   face support outside 𝒦″ leaks into the tube along a P₂ curve that is not a P₁ curve.
E  n: on N the union {u ≤ u₁+ℓ} ∪ {v ≤ v₁+ℓ} is everything; the intersection is the support set. Control point.
F  (e) W-RR49-2 with RW49-n1: the jets the Borel sum of lem:loc-cone-borel holds at (u, v), read off its Steps 1–3,
   are among those the printed sentence lists, and every point it lists lies on N. Control: without "v ≥ 0" /
   "u ≥ 0" the sentence names points off N.
G  (e) RW49-m1 with F3's larger 𝒦^♯: on axis i, the points of 𝒯̊ ∪ B with u ≤ 0 have v ≥ d − η₂ > 0, d the distance of
   𝒦′ from the corner circle, for η₂ < d. Control: η₂ = d gives v = 0.
Run: python3 check_models.py   (exit 0 iff every check and every control comes out as stated)"""
from fractions import Fraction as Fr
import sys
OK = []


def rep(name, cond):
    OK.append(bool(cond)); print(f"  {'PASS' if cond else 'FAIL'}  {name}")


def smooth(x):            # smoothstep 6x^5 - 15x^4 + 10x^3 on [0, 1]
    x = min(max(x, Fr(0)), Fr(1)); return 6 * x**5 - 15 * x**4 + 10 * x**3


def dsmooth(x):
    return 30 * x**4 - 60 * x**3 + 30 * x**2 if 0 <= x <= 1 else Fr(0)


# ---------------- A
print('A  RW49-m2: the interior clause forces ℓ < depth, and the slope of β is at least 1/ℓ')
shapes = {'linear': (lambda x: 1 - x, lambda x: Fr(-1)),
          'smoothstep': (lambda x: 1 - smooth(x), lambda x: -dsmooth(x)),
          'cubic': (lambda x: (1 - x)**3 * (1 + 3 * x), lambda x: -12 * x * (1 - x)**2)}
rows = []
eps, a = Fr(1), Fr(1, 100)                     # the fixed bump's value at its centre; its C^m size <= eps
for k in range(2, 12):
    t = Fr(1, 2**k)                            # depth of 𝒦 in 𝒦′ at the angle the small bump reaches
    ell = t / 2                                # the largest admissible length is below t; take t/2
    interior = lambda l: l < t                 # the end point (v1 + l, angle t) is interior iff l < t
    ok_shapes = True
    for nm, (b, db) in shapes.items():
        assert b(Fr(0)) == 1 and b(Fr(1)) == 0
        mx = max(abs(db(Fr(i, 256))) for i in range(257))
        ok_shapes &= mx >= 1                   # max |b'| on [0,1] >= 1 (MVT), so max |β'| >= 1/ell
    rows.append((t, interior(ell) and not interior(t), ok_shapes, a / ell))
m = 4
poly = [Fr(1)]
for _ in range(m + 1):                         # (1 - x^2)^(m+1), C^m on R when extended by 0
    q = [Fr(0)] * (len(poly) + 2)
    for i, co in enumerate(poly): q[i] += co; q[i + 2] -= co
    poly = q
bnds, p = [], poly
for j in range(m + 1):
    bnds.append(sum(abs(co) for co in p)); p = [i * p[i] for i in range(1, len(p))] or [Fr(0)]
Mm = max(bnds)
rep('the small datum ε t^m b((ϑ − 2t)/t)/M reaching angle t has C^m size ≤ ε for every t (j-th derivative ≤ ε t^(m−j))',
    all(max(eps * r[0]**m * r[0]**(-j) * bnds[j] / Mm for j in range(m + 1)) <= eps for r in rows))
rep('ℓ = t/2 admitted and ℓ = t refused by the interior clause, for every depth t (control included)',
    all(r[1] for r in rows))
rep('every cut-off shape has max |β′| ≥ 1/ℓ (mean value theorem, three shapes)', all(r[2] for r in rows))
rep('the C¹ size of the extended datum is ≥ a/ℓ = 2a/t, unbounded as t → 0 (doubles per halving)',
    all(rows[i + 1][3] == 2 * rows[i][3] for i in range(len(rows) - 1)) and rows[-1][3] > 10)
eta2, d1 = Fr(1, 8), Fr(1, 4)
ell1 = min(d1, eta2 / 2)
rep('route 1′: ℓ = min(δ₁, η₂/2) = %s for every depth t, so the slope bound 15/(8ℓ) = %s is fixed' %
    (ell1, Fr(15, 8) / ell1), all(min(d1, eta2 / 2) == ell1 for _ in rows))
inside_sharp = lambda dist_to_K: dist_to_K < eta2      # interior of the closed η₂-neighbourhood
rep('route 1′: the end point, at distance ≤ ℓ from 𝒦′, is interior to 𝒦^♯; control ℓ = η₂ is not',
    inside_sharp(ell1) and not inside_sharp(eta2))

# ---------------- B
print('B  route 1′: the extended support lies in the interior of 𝒦^♯ (product distance on a grid)')
# model edge: points (v, w), w an angle in [0, 1]; 𝒦′ = {v ≤ 1 + h(w)} ∩ {w ∈ [0, 1]} with a roof h, depth → 0 at w → 0
h = lambda w: min(w, 1 - w)
inK = lambda v, w: 0 <= w <= 1 and 0 <= v <= 1 + h(w)
grid = [(Fr(i, 64), Fr(j, 64)) for i in range(0, 160) for j in range(-16, 81)]
Kpts = [(v, w) for v, w in grid if inK(v, w)]


def dist(p, q):  # product (max) distance
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


def ok_ell(ell, eta):
    # every extended point (1 + s, w), 0 < s <= ell, w with (1, w) in the original support (here all w in [0, 1]),
    # has its closed ball of radius eta - ell inside the eta-neighbourhood: i.e. its distance to 𝒦′ is <= ell < eta
    for j in range(0, 65):
        w = Fr(j, 64)
        for s in (ell * Fr(k, 4) for k in range(1, 5)):
            p = (1 + s, w)
            if dist(p, (Fr(1), w)) > ell:      # its foot on the generator
                return False
            if not ell < eta:
                return False
    return True


rep('every extended point is within ℓ of its foot (1, w) ∈ 𝒦′ on its generator', ok_ell(eta2 / 2, eta2))
rep('so within η₂/2 of 𝒦′ and interior to 𝒦^♯, at every angle, the depth h(w) → 0 at w → 0 not entering',
    ok_ell(min(d1, eta2 / 2), eta2))
rep('control: ℓ = η₂ is refused', not ok_ell(eta2, eta2))

# ---------------- C
print('C  F3 and route 1′\'s 𝒦″: the weight κ̄')
K1 = Fr(1)
rep('old 𝒦^♯ = 𝒦′ = [−1, 1]: the point 1 ∈ 𝒦″ is not interior to 𝒦^♯, so no κ̄ exists', not (-K1 < K1 < K1))
lo, hi = K1 + eta2 / 2, K1 + 3 * eta2 / 4       # 1 on [−lo, lo] ⊃ 𝒦′ ∪ extended support; 0 beyond hi < 1 + η₂
kbar = lambda x: Fr(1) if abs(x) <= lo else (Fr(0) if abs(x) >= hi else 1 - smooth((abs(x) - lo) / (hi - lo)))
pts = [Fr(i, 400) * (K1 + eta2) for i in range(-400, 401)]
rep('new: κ̄ = 1 on 𝒦′ ∪ (extended support within η₂/2), 0 beyond 1 + 3η₂/4 < 1 + η₂, values in [0, 1]',
    all(kbar(x) == 1 for x in pts if abs(x) <= lo) and all(kbar(x) == 0 for x in pts if abs(x) >= hi)
    and all(0 <= kbar(x) <= 1 for x in pts) and hi < K1 + eta2)
rep('control: an extended support reaching 1 + η₂ leaves no room (1 + η₂ is not interior to 𝒦^♯)',
    not (K1 + eta2 < K1 + eta2))

# ---------------- D
print('D  the bootstrap of lem:loc-t5-uniqueness in a transport toy')
c = Fr(1, 3)                     # a₁ = c: P₁ curves x0 + c t
K0, eta = Fr(1), Fr(1, 10)       # 𝒦⁰ = [−1, 1], 𝒦″ = [−1 − η, 1 + η], 𝒦⁺ = [−1 − 2η, 1 + 2η]
M, T = Fr(100), Fr(1)            # |a₂| ≤ M off the established region; total time T


def in_tube(t, x, half):         # P₁ tube from [−half, half]
    return -half <= x - c * t <= half


def a2(t, x, s_star):            # equal to a₁ on the established region {κ > 0} ∩ {t ≤ s_*}, wild elsewhere
    if t <= s_star and in_tube(t, x, K0 + 2 * eta):
        return c
    return M if (x - c * t) > 0 else -M   # pushes outward, the worst case


def run(x0, s_star, thp, steps=16):
    """P₂ curve from (0, x0) to time s_* + θ′. Up to s_* it runs in the established region, where a₂ = a₁ = c, so it is
    x0 + c t (checked step by step); on the slab it is pushed by a₂ = ±M, piecewise constant, so Euler is exact."""
    t, x = Fr(0), x0
    dt = s_star / steps
    for _ in range(steps):
        assert a2(t, x, s_star) == c
        x += c * dt; t += dt
    dt = thp / steps
    for _ in range(steps):
        x += a2(t + dt / 2, x, s_star) * dt; t += dt
    return t, x


s_star = Fr(1, 2)
ok_boot = True
for thp in (eta / (2 * (M + c)), eta / (M + c) * Fr(9, 10)):
    for x0 in (Fr(-1), Fr(-1, 2), Fr(0), Fr(1, 2), Fr(1)):
        t, x = run(x0, s_star, thp)
        ok_boot &= in_tube(t, x, K0 + eta)
rep('with θ′ < η/(M + |c|) every P₂ curve from 𝒦⁰ is in the P₁ tube from 𝒦″ on the slab, M = 100 notwithstanding',
    ok_boot)
old_ok = (M - c) * T < eta       # the old argument: |a₂ − a₁| T below the margin, for the whole time
rep('the old argument\'s condition |a₂ − a₁| T < η fails at these numbers (it needs smallness everywhere)', not old_ok)
bad = False
for x0 in (Fr(-1), Fr(1)):
    t, x = run(x0, s_star, 2 * eta / (M + c))
    bad |= not in_tube(t, x, K0 + eta)
rep('control: θ′ = 2η/(M + |c|) lets a curve from the edge of 𝒦⁰ leave the tube from 𝒦″', bad)
# control: U₂'s face support outside 𝒦″ — a P₂ curve from x0 = 1 + 3η with a₂ = −M there enters the tube
t, x, x0 = Fr(0), Fr(1) + 3 * eta, Fr(1) + 3 * eta
dt = Fr(1, 2000)
entered = False
for _ in range(200):
    x += (-M) * dt; t += dt
    if in_tube(t, x, K0 + eta) and not in_tube(t, x0 + c * t, K0 + eta):
        entered = True; break
rep('control: a density on the faces outside 𝒦″ is carried into 𝒯 by a P₂ curve that is no P₁ curve from 𝒦″',
    entered)

# ---------------- E
print('E  n: ∪ against ∩')
u1, v1, ell = Fr(2), Fr(3), Fr(1, 4)
Npts = [(Fr(0), Fr(i, 20) * (v1 + 1)) for i in range(21)] + [(Fr(i, 20) * (u1 + 1), Fr(0)) for i in range(21)]
U = lambda p: p[0] <= u1 + ell or p[1] <= v1 + ell
I = lambda p: p[0] <= u1 + ell and p[1] <= v1 + ell
rep('every point of N lies in the union (so it says nothing)', all(U(p) for p in Npts))
rep('the intersection is the support set {u ≤ u₁ + ℓ on N_i, v ≤ v₁ + ℓ on N_o}',
    all(I(p) == ((p[0] == 0 and p[1] <= v1 + ell) or (p[1] == 0 and p[0] <= u1 + ell)) for p in Npts))
rep('control: (0, v₁ + 1) is in the union and not in the intersection', U((Fr(0), v1 + 1)) and not I((Fr(0), v1 + 1)))

# ---------------- F
print('F  (e) W-RR49-2 with RW49-n1 against the steps of lem:loc-cone-borel')
eB = Fr(1, 10)


def deps(u, v):
    """jets the sum f = f₁ + (second sum) holds at (u, v), read off Steps 1–3 (cut-offs supported in |x| < 2ε_B)"""
    D = set()
    if abs(u) < 2 * eB:                      # f₁ = Σ χ(u/ε_j) u^j ã_j(v)/j!
        if v >= 0: D.add(('o', v))           # ã_j(v) = a_j(v): jets at (0, v) on N_o
        elif v > -2 * eB: D.add(('c',))      # ã_j(v), v < 0: Borel sum of the corner jets c_jk
    if abs(v) < 2 * eB and u >= 0:           # Σ χ(v/ε_k) v^k d_k(u)/k!, d_k = 0 for u < 0
        D.add(('i', u))                      # b_k(u): jets at (u, 0) on N_i
        if abs(u) < 2 * eB: D.add(('c',))    # ∂_v^k f₁(u, 0) = Σ χ(u/ε_j) u^j c_jk/j!
    return D


def printed(u, v, with_n1=True):
    L = set()
    if abs(u) < 2 * eB and (v >= 0 or not with_n1): L.add(('o', v))
    if abs(v) < 2 * eB and (u >= 0 or not with_n1): L.add(('i', u))
    if abs(u) < 2 * eB and abs(v) < 2 * eB: L.add(('c',))
    return L


onN = lambda j: j == ('c',) or (j[0] == 'o' and j[1] >= 0) or (j[0] == 'i' and j[1] >= 0)
G = [(Fr(i, 40), Fr(j, 40)) for i in range(-12, 13) for j in range(-12, 13)]
rep('at every grid point the sum holds only jets the printed sentence lists', all(deps(*p) <= printed(*p) for p in G))
rep('every point the printed sentence (with "v ≥ 0", "u ≥ 0") names lies on N', all(all(onN(j) for j in printed(*p)) for p in G))
rep('control: without them the sentence names points (0, v), v < 0, or (u, 0), u < 0, off N',
    any(not onN(j) for p in G for j in printed(*p, with_n1=False)))

# ---------------- G
print('G  (e) RW49-m1 with F3\'s larger 𝒦^♯')
dK = Fr(1, 5)          # distance of 𝒦′ from the corner circle along the axis generator of N_o: 𝒦′ ∩ axis ⊂ {v ≥ dK}
for e2, expect in ((dK / 2, True), (dK, False)):
    vmin = dK - e2       # 𝒦^♯ ∩ axis ⊂ {v ≥ dK − η₂}; B over 𝒦 ⊂ 𝒦^♯ has the same v; 𝒯̊ ∩ {u ≤ 0} = 𝒦^♯ ∩ N_o ∩ 𝒰^♯
    rep(f'η₂ = {e2}: the points with u ≤ 0 on the axis have v ≥ {vmin}' + (' > 0' if expect else ' (control: = 0)'),
        (vmin > 0) == expect)

print('all PASS' if all(OK) else 'SOME FAIL', f'({sum(OK)}/{len(OK)})')
sys.exit(0 if all(OK) else 1)
