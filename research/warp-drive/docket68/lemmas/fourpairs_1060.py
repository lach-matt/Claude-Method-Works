#!/usr/bin/env python3
"""Are the four pairs the ties, one to each of four positions? (item 1060). Own code; q01 to q11. Counts and patterns only.
   --selftest runs every check; --mutants a broken copy of each, which has to fail; --show prints the numbers."""
import sys, json, itertools, time
from math import log2, sqrt
import numpy as np
H = lambda p: float(-sum(x*log2(x) for x in p if x > 1e-14))
def S(rho): return H(np.linalg.eigvalsh(rho))
def part(rho, keep, dims):
    "the state of some of the things alone"
    n = len(dims); R = rho.reshape(dims+dims); out = list(range(n)); inn = [i if i not in keep else n+i for i in range(n)]
    T = np.einsum(R, out+inn, [i for i in keep]+[n+i for i in keep]); d = int(np.prod([dims[i] for i in keep])); return T.reshape(d, d)
def common(rho, A, B, dims):
    "what two parts have in common, in bits; a full pair of two-valued things: 2, a mere copy: 1"
    return S(part(rho, A, dims))+S(part(rho, B, dims))-S(part(rho, sorted(A+B), dims))
pure = lambda v: np.outer(v, v.conj())
ket = lambda *b: np.eye(2**len(b))[int(''.join(map(str, b)), 2)]
ODD = (ket(0, 1)-ket(1, 0))/sqrt(2)
def product(*v):
    out = np.ones(1)
    for x in v: out = np.kron(out, x)
    return out

def q01(mut=False):
    "odd states of two alike things with d values: weights in equal twos, so one bit at the least; at most log2 d (d even), log2 (d-1) (d odd)"
    rng = np.random.default_rng(1); ok = True; top = {}
    for d in range(2, 8):
        m = d//2*2; J = np.zeros((d, d))
        for i in range(0, m, 2): J[i, i+1], J[i+1, i] = 1, -1
        top[d] = H(np.linalg.svd(J/np.linalg.norm(J), compute_uv=False)**2); ok &= abs(top[d]-log2(m)) < 1e-12
        for k in range(200):
            A = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)); A = A-A.T if not mut else A+A.T
            p = np.linalg.svd(A/np.linalg.norm(A), compute_uv=False)**2
            ok &= np.allclose(p[:m:2], p[1:m:2]) and 1-1e-9 <= H(p) <= log2(m)+1e-9
    return bool(ok), dict(most=top)

def q02(mut=False):
    "of the four full pairs of two-valued things one is odd and three are even; each becomes the odd one by a turn on one side"
    P = [(ket(0, 0)+ket(1, 1))/sqrt(2), (ket(0, 0)-ket(1, 1))/sqrt(2), (ket(0, 1)+ket(1, 0))/sqrt(2), ODD]
    SW = np.eye(4)[[0, 2, 1, 3]]; sign = [int(round(v@SW@v)) for v in P]; ok = all(abs(S(part(pure(v), [0], [2, 2]))-1) < 1e-12 for v in P)
    X, Z = np.array([[0, 1], [1, 0]]), np.diag([1, -1]); turns = (Z@X, X, Z, np.eye(2))
    ok &= all(abs(abs(ODD@np.kron(t, np.eye(2))@v)-1) < 1e-12 for t, v in zip(turns, P))
    return bool(ok and sign == ([1, 1, 1, -1] if not mut else [1, 1, -1, -1])), dict(signs=sign)

def q03(mut=False):
    "oddness by labels is no tie between two places; oddness of the values, with the places even, is a full one"
    def places(v):                       # v over (place, spin) x (place, spin); the part with one thing at each place, as spin at L x spin at R
        V = v.reshape(2, 2, 2, 2); w = (V[0, :, 1, :]-V[1, :, 0, :].T)/sqrt(2); n = np.linalg.norm(w); return n**2, (w/n).ravel()
    L, R, u, d = ket(0), ket(1), ket(0), ket(1); anti = lambda a, b: (np.kron(a, b)-np.kron(b, a))/sqrt(2)
    plain = anti(np.kron(L, u), np.kron(R, d))
    spin = (anti(np.kron(L, u), np.kron(R, d))-anti(np.kron(L, d), np.kron(R, u)))/sqrt(2); out = {}
    for name, v in (('labels only', plain), ('values odd', spin)):
        SW = np.einsum('ij->ji', v.reshape(4, 4)).ravel(); assert np.allclose(SW, -v)
        label = H(np.linalg.svd(v.reshape(4, 4), compute_uv=False)**2); n, w = places(v); tie = S(part(pure(w), [0], [2, 2])); out[name] = (round(label, 9), round(n, 9), round(tie, 9))
    return out == {'labels only': (1., 1., 0.), 'values odd': (2., 1., 1.) if not mut else (1., 1., 1.)}, out

def tangle(r):
    Y = np.array([[0, -1j], [1j, 0]]); YY = np.kron(Y, Y); w = np.sort(np.sqrt(np.abs(np.linalg.eigvals(r@YY@r.conj()@YY))))[::-1]
    return max(0., w[0]-w[1]-w[2]-w[3])**2
def q04(mut=False):
    "what a thing gives to one it can't give to another: tie with b + tie with c <= tie with both; full with b leaves nought for c"
    rng = np.random.default_rng(4); worst = 9.; d = [2, 2, 2]
    for k in range(400):
        v = rng.normal(size=8)+1j*rng.normal(size=8); r = pure(v/np.linalg.norm(v)); a = part(r, [0], d)
        whole = 4*float(np.real(np.linalg.det(a))); two = tangle(part(r, [0, 1], d))+tangle(part(r, [0, 2], d)); worst = min(worst, whole*(1 if not mut else .5)-two)
    full = []
    for k in range(20):
        c = rng.normal(size=2); r = pure(np.kron(ODD, c/np.linalg.norm(c))); full.append(common(r, [0], [2], d))
    return bool(worst > -1e-9 and max(full) < 1e-9), dict(least_slack=float(worst), left_for_third=max(full))

def q05(mut=False):
    "k positions with N full pairs each: k N bits of room here; energy of a small hole in the bulk as room^(2/3), width as room^(1/3)"
    N = 1.4e28; rows = {k: dict(pairs=k*N, room_in_N=k, width=k**(1/3), energy=k**(2/3), each_in_own_size=N/k) for k in (1, 2, 3, 4)}
    # exact in small: k things here, one a position; the state here alone is even over 2^k values, so it needs them all
    ok = True
    for k in (1, 2, 3, 4):
        r = part(pure(product(*[ODD]*k)), list(range(0, 2*k, 2)), [2]*(2*k)) if k < 4 else None
        if r is not None: ok &= np.linalg.matrix_rank(r) == 2**k and abs(S(r)-k) < 1e-9
    return bool(ok and abs(rows[4]['energy']-2.52) < .001 and abs(rows[2]['energy']-1.587) < .001 and abs(rows[4]['pairs']-(5.6e28 if not mut else N)) < 1e20), rows

ROOMS = list(itertools.product((1, -1), repeat=4)); G = np.array([a*b*c*d for a, b, c, d in ROOMS], float); D4 = [2]*4
def q06(mut=False):
    "the g as a wave over four two-valued things: four apart, no tie whatever"
    r = pure(G/4) if not mut else pure((1+G)/np.linalg.norm(1+G)); ok = True
    for k in (1, 2):
        for A in itertools.combinations(range(4), k): ok &= S(part(r, list(A), D4)) < 1e-9
    return bool(ok), dict(one_alone=S(part(r, [0], D4)))

def q07(mut=False):
    "the g as a pattern of chances: two share nought, three nought, four one bit; any one against the other three a mere copy of one bit"
    r = np.diag((1+(G if not mut else np.array([a*b for a, b, c, d in ROOMS])))/16)
    two = max(common(r, [i], [j], D4) for i, j in itertools.combinations(range(4), 2)); three = max(3-S(part(r, list(A), D4)) for A in itertools.combinations(range(4), 3))
    return bool(two < 1e-9 and three < 1e-9 and abs(4-S(r)-1) < 1e-9 and abs(common(r, [0], [1, 2, 3], D4)-1) < 1e-9), dict(two=two, three=three, four=4-S(r))

def q08(mut=False):
    "its kin with both readings: an even mixture of four double pairs: two nought, three nought, one against three as much as a full pair"
    P = [(ket(0, 0)+ket(1, 1))/sqrt(2), (ket(0, 0)-ket(1, 1))/sqrt(2), (ket(0, 1)+ket(1, 0))/sqrt(2), ODD]
    r = sum(pure(np.kron(p, p)) for p in P[:4 if not mut else 1])/(4 if not mut else 1)
    two = [common(r, [i], [j], D4) for i, j in itertools.combinations(range(4), 2)]; three = [3-S(part(r, list(A), D4)) for A in itertools.combinations(range(4), 3)]
    one = [common(r, [i], [j for j in range(4) if j != i], D4) for i in range(4)]; half = common(r, [0, 1], [2, 3], D4)
    return bool(max(two) < 1e-9 and max(three) < 1e-9 and np.allclose(one, 2) and abs(half-2) < 1e-9), dict(two=max(two), three=max(three), one_to_three=one[0], two_to_two=half)

def q09(mut=False):
    "the uncut wave and the g, each by itself no tie; their even sum is «all this or all that» for all four; a small g ties a little"
    one = np.ones(16)/4; s = (one+G/4)/sqrt(2); plus, minus = np.array([1, 1])/sqrt(2), np.array([1, -1])/sqrt(2)
    ok = np.allclose(s, (product(*[plus]*4)+product(*[minus]*4))/sqrt(2)); r = pure(s)
    each = S(part(r, [0], D4)); two = common(r, [0], [1], D4); rooms = np.diag(np.diag(r)); parity = (4-S(rooms), common(rooms, [0], [1], D4))
    small = {}
    for e in (.3, .1, .01):
        v = one+e*G/4; v /= np.linalg.norm(v); small[e] = S(part(pure(v), [0], D4)); ok &= abs(small[e]-H([1/(1+e*e), e*e/(1+e*e)])) < 1e-9
    ok &= abs(each-1) < 1e-9 and abs(two-1) < 1e-9 and abs(parity[0]-1) < 1e-9 and abs(parity[1]) < 1e-9
    return bool(ok and abs(small[.1]-(.0801 if not mut else 0)) < 1e-3), dict(each_to_rest=each, two_alone=two, told_by_rooms=parity, small=small)

def q10(mut=False):
    "three full pairs with three positions: each thing here has its own, and no two positions have anything of each other (four alike)"
    d = [2]*6; r = pure(product(ODD, ODD, ODD)); own = common(r, [0], [1], d); cross = max(common(r, [0], [3], d), common(r, [1], [3], d), common(r, [1, 3], [5], d), common(r, [2], [1, 5], d))
    # two-valued things in four, all six twos full: none; the best known has 1.7925 a two on the mean
    w = np.exp(2j*np.pi/3); v = ket(0, 0, 1, 1)+ket(1, 1, 0, 0)+w*(ket(1, 0, 1, 0)+ket(0, 1, 0, 1))+w*w*(ket(1, 0, 0, 1)+ket(0, 1, 1, 0)); v = v/np.linalg.norm(v)
    best = np.mean([S(part(pure(v), [0, j], D4)) for j in (1, 2, 3)])
    return bool(abs(own-2) < 1e-9 and cross < 1e-9 and abs(best-(1+.5*log2(3))) < 1e-9 and best < (2 if not mut else 1.7)), dict(own=own, cross=cross, best_mean=float(best))

def q11(mut=False):
    "ways and positions: one step along one way leads to eight places, two a way; of the seven kinds of region beside ours they are two"
    P = [p for p in itertools.product((-1, 0, 1), repeat=4) if any(p)]; kind = lambda p: (p[3] != 0, sum(x != 0 for x in p[:3]))   # last way: the depth
    near = [p for p in P if sum(x != 0 for x in p) == 1]; kinds = {kind(p) for p in P}; nk = {kind(p) for p in near}
    return len(P) == 80 and len(near) == 8 and len(kinds) == 7 and nk == ({(True, 0), (False, 1)} if not mut else kinds), dict(places=len(P), one_way=len(near), kinds=len(kinds), one_way_kinds=len(nk))

ALL = [q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11]
if __name__ == '__main__':
    t0 = time.time(); mode = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; bad = 0
    for f in ALL:
        ok, d = f(mode == '--mutants'); good = ok if mode != '--mutants' else not ok; bad += not good
        print(f.__name__, ('ok' if good else 'FAIL') if mode != '--mutants' else ('caught' if good else 'SLIPPED'), f.__doc__)
        if mode == '--show': print('    ', json.dumps(d, default=str))
    print(f'{len(ALL)} run, {bad} wrong, {time.time()-t0:.1f} s'); sys.exit(bad > 0)
