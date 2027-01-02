#!/usr/bin/env python3.11
"""ties_1096.py: the old ties of a found hole: what they cost if left, ended or moved (item 1096). Own code; counts only.
  [second reader: bill() adds a hundredth of the first hole for a flash, which a found hole has not: 1.403; 1.854; 1.323 E in
  place of 1.405; 1.864; 1.326; and k13 counts «half the room», where print means the whole. See check_ties_1096.py]
  --selftest (k01 to k16) | --mutants (each check's broken copy has to fail) | --table | no flag: --selftest
N: the README's bits, 1.4e28. s: old ties, in bits of room (k01) or in N. p: full pairs laid with n. g: glow. h: room.
Law tried here: n, with the hole and its own halves, can use N - max(0, N + g + s - h - p).
exact: k03 k04 k05 k06 k08 k10 k11 k13 k14   computed: k01 k02 k07 k09 k12 k15 k16"""
import math, os, sys
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
PI, LN2 = math.pi, math.log(2); c, hb, G, kB = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.380649e-23
LP2 = hb*G/c**3; ELL = (0.667e-9, 10.607e-6); N = 1.4e28; YEAR = 3.156e7
near = lambda a, b, t=.01: abs(a-b) <= t*max(abs(a), abs(b), 1e-300)
bits = lambda r, l: 2*PI**2*r**3/(4*LN2*LP2*l)                      # room of a small round hole, by its face in four widths
Rn = [(4*N*LN2*LP2*l/(2*PI**2))**(1/3) for l in ELL]; E = [3*PI*c**4*r*r/(8*G*l) for r, l in zip(Rn, ELL)]
LINE = (2.0e-22, 2.4e-20)                                            # record, GROW-940: the least hole with one magnetic line

# ---- whole states. Legs: R (who knows the README), O (the other place's halves), P (n's halves), G (glow), H (hole)
def iso(a, b, rng): return np.linalg.qr(rng.normal(size=(2**b, 2**a))+1j*rng.normal(size=(2**b, 2**a)))[0]
def S(t, keep):
    r = [i for i in range(t.ndim) if i not in keep]; m = t.transpose(list(keep)+r).reshape(math.prod(t.shape[i] for i in keep), -1)
    m = m if m.shape[0] <= m.shape[1] else m.T; z = np.linalg.eigvalsh(m@m.conj().T); z = z[z > 1e-14]; return float(-(z*np.log2(z)).sum())
def run(s, plan, rng):
    """a hole that begins with s old ties; at each step k bits of README and j halves of pairs come in, o bits glow out, room h2"""
    h = s; t = np.zeros((1, 2**s, 1, 1, 2**h), complex); t[0, range(2**s), 0, 0, range(2**s)] = 2**(-s/2)
    for k, j, o, h2 in plan:
        V = iso(h+k+j, h2+o, rng).reshape(2**h2, 2**o, 2**h, 2**k, 2**j)/2**((k+j)/2)
        n = np.einsum('ropgh,xyhkj->rkopjgyx', t, V, optimize=True); a = n.shape; t = n.reshape(a[0]*a[1], a[2], a[3]*a[4], a[5]*a[6], a[7]); h = h2
    return t
use = lambda t, K: S(t, K)-S(t, [0]+K)                               # what K can use of the README, in bits
both = lambda t, A, B: S(t, A)+S(t, B)-S(t, A+B)                       # all that A and B have in common

def warm(s, q=1., p=0., kind=-1):
    """the law of 1073 with one word more. kind: +1 blank room s; 0: the room s is full of old ties; +2: tied with n instead"""
    a = 1-p-{1: s, 0: 0., -1: 0., 2: 2*s}[kind]; return a+math.sqrt(a*a+3/q)
def end(s, q=1., p=0., kind=0): w = warm(s, q, p, kind); return s+(q*w*w-1)/(2*q*w)
def file_(s, x, q, w): return x**(-1/3)/(3*q*w) if near(q*w*w, 1, 1e-9) else q*w*w/(q*w*w-1)*(x**(2/3)-s**(2/3))
def bill(s, q=1., p=0., kind=0): return 1.01*s**(2/3)+file_(s, end(s, q, p, kind), q, warm(s, q, p, kind))

def k01(m=0):
    """old ties by room, one full pair a bit at the most: 7.1 at the bulk's own least length; 3.3e14; 3.6e16 with one magnetic line; beside N 5e-28; 2.3e-14; 2.5e-12"""
    l5 = [(LP2*l)**(1/3) for l in ELL]; a = [bits(x, l)*(1+m) for x, l in zip(l5, ELL)]; b = [bits(x, l) for x, l in zip(LINE, ELL)]
    return near(a[0], 7.12) and near(a[1], 7.12) and near(b[0], 3.27e14, .02) and near(b[1], 3.55e16, .02) and near(bits(Rn[0], ELL[0]), N) and near(E[0], 1.05e19, .01) and near(E[1], 4.17e17, .01), \
        "%.2f; %.2e; %.2e; of N %.1e; %.1e; %.1e" % (a[0], *b, a[0]/N, b[0]/N, b[1]/N)
CASES = ((0, [(3, 0, 1, 4), (3, 0, 1, 8)]), (2, [(3, 0, 1, 6), (3, 0, 1, 10)]), (2, [(3, 0, 1, 4), (3, 0, 1, 8)]), (2, [(3, 0, 1, 9)]), (3, [(3, 0, 1, 8)]), (3, [(3, 0, 1, 6)]), (2, [(3, 2, 2, 5)]), (2, [(3, 0, 2, 5)]))
def k02(m=0):
    """whole states of 8 to 20 bits: n can use N - max(0, N + g + s - h - p), to within what Page's law lacks (1.1 bits when just full). Broken copy: leaves the old ties out of the count"""
    rng = np.random.default_rng(1096); o = []
    for s, pl in CASES:
        t = run(s, pl, rng); n, p, g, h = sum(x[0] for x in pl), sum(x[1] for x in pl), sum(x[2] for x in pl), pl[-1][3]; short = max(0, n+g+s*(1-m)-h-p); o.append((n-short, round(use(t, [4, 2]), 2)))
    return all(-.02 <= a-b <= 1.15 for a, b in o), str(o)
def k03(m=0):
    """the other place by itself has nothing of the README, whatever s, however short n falls: 0 to 1e-9. With the glow it has what n lacks. Broken copy: gives it the glow as well"""
    rng = np.random.default_rng(3); o = [both(run(s, pl, rng), [0], [1, 3] if m else [1]) for s, pl in CASES if s]; return max(map(abs, o)) < 1e-9, "%.1e" % max(map(abs, o))
def k04(m=0):
    """growing on a hole full of old ties: three times as warm is enough at every moment, whatever s; a third of N glows out; it ends with room s + 4/3. Bit by bit, in whole numbers (4 in, and for each 3 in 1 out, 4 more room)"""
    ok = True
    for s in (0, 7, 10**6, 10**30):
        x, i, g = s, 0, 0
        for _ in range(1000): i += 3; g += 1; x += 4-m; ok &= x >= i+g+s
    return ok and all(near(end(s), s+4/3, 1e-12) and near(warm(s, kind=0), 3, 1e-12) for s in (1e-3, .1, 1, 10)) and near(end(1, 1/8), 1+7/3, 1e-9), "room at the end for s = 1e-3, .1, 1: %s" % [round(end(s), 4) for s in (1e-3, .1, 1)]
def k05(m=0):
    """in the 1073 plan made for a blank start of s, old ties in its place leave n short by just s: bit for bit, never more"""
    o = []
    for s in (1e-3, .1, .5): w = warm(s, kind=1); x = s+(w*w-1)/(2*w); o.append((1+1/w+s*(1-m)-x)/s)
    return all(near(a, 1, 1e-9) for a in o), str([round(a, 6) for a in o])
def after(kind, V, s, n, h, g):
    d = 2**s; X = np.roll(np.eye(d), 1, 0); Z = np.diag(np.exp(2j*PI*np.arange(d)/d)); i = range(d)
    if kind == "left": y = np.zeros((d, d, 1), complex); y[i, i, 0] = d**-.5
    if kind in ("ended", "told"): y = np.zeros((d, d, d), complex); y[i, i, i] = d**-.5
    if kind == "wiped": y = np.stack([np.linalg.matrix_power(X, a)@np.linalg.matrix_power(Z, b) for a in i for b in i], -1)/math.sqrt(d)/d
    return np.einsum('ohe,yghr->roegy', y, V, optimize=True)
def k06(m=0):
    """one and the same hole, its two old ties left, ended by noise at the other place, wiped out there: n's use is the same to 1e-9 (exact: nothing done there without word moves what the hole is). Broken copy: looks at 'ended, and n has the word of it'"""
    s, n, g, h = 2, 3, 1, 5; V = iso(s+n, h+g, np.random.default_rng(6)).reshape(2**h, 2**g, 2**s, 2**n)/2**(n/2); t = {k: after(k, V, s, n, h, g) for k in ("left", "ended", "wiped", "told")}
    o = [use(t["left"], [4]), use(t["told"], [2, 4]) if m else use(t["ended"], [4]), use(t["wiped"], [4])]; return max(o)-min(o) < 1e-9, str(np.round(o, 9).tolist())
def k07(m=0):
    """worth of one old tie to n, in bits of room: left or merely ended -1; ended and the outcome told to n (one bit of word) 0; moved to n +1. Tried with two ties, N = 3, g = 2, room 3, mean of 20 stirs: counts -1, 1, 3 (under nought: n has nothing of use)"""
    s, n, g, h = 2, 3, 2, 3; rng = np.random.default_rng(7); o = np.zeros(3)
    for _ in range(20):
        V = iso(s+n, h+g, rng).reshape(2**h, 2**g, 2**s, 2**n)/2**(n/2); t, u = after("left", V, s, n, h, g), after("told", V, s, n, h, g); o += [use(t, [4])/20, use(u, [2, 4])/20, use(t, [1, 4])/20]
    want = [n-(n+g+e*s-h) for e in (1, 0, -1+m)]; return all(abs(a-b) < .8 for a, b in zip(want, o)), "count %s, states %s" % (want, np.round(o, 2).tolist())
def k08(m=0):
    """noise that ends one full tie: with one yes or no of noise, even odds, nothing entangled is left and one bit of likeness; with two nothing at all. At odds 4 in 10 some of the tie is left (0.2 of 1)"""
    b = np.array([1, 0, 0, 1])/2**.5; r = np.outer(b, b); Z = np.kron(np.diag([1, -1]), np.eye(2)); X = np.kron(np.array([[0, 1], [1, 0]]), np.eye(2)); f = .4 if m else .5
    a = (1-f)*r+f*Z@r@Z; d = (a+X@a@X)/2; pt = lambda r: r.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4); neg = lambda r: float(abs(np.linalg.eigvalsh(pt(r))).sum()-1); H = lambda r: float(-sum(x*math.log2(x) for x in np.linalg.eigvalsh(r) if x > 1e-14))
    return neg(a) < 1e-12 and near(2-H(a), 1, 1e-9) and abs(2-H(d)) < 1e-9, "left of the tie %.3f, likeness %.3f, after both %.1e" % (neg(a), 2-H(a), 2-H(d))
def k09(m=0):
    """energy to end ties, at the least: kT ln 2 a bit of noise. At the hole's own warmth its room's worth is 2/3 of its weight a bit, 4/3 for two; in the 2.7 K sky 3.7e5 J for 1.4e28 ties, 7.3e5 J for two bits each. One bit more of room in the end costs 0.68 E/N: 5e-10; 2e-11 J"""
    T = [hb*c/(2*PI*r) for r in Rn]; a = [N*LN2*t/e*(1+m) for t, e in zip(T, E)]; cold = N*kB*2.725*LN2; d = (bill(1e-3)-1.01*1e-2-(bill(0)-9/8*1e-2))/1e-3; e1 = 9/8*2/3*(4/3)**(-1/3)
    return near(a[0], 2/3) and near(a[1], 2/3) and near(cold, 3.65e5, .01) and near(e1, .681, .002) and near(d, e1, .01), "%.3f %.3f E; %.2e J; a bit of room %.3f E/N = %.1e; %.1e J" % (*a, cold, e1, e1*E[0]/N, e1*E[1]/N)
def k10(m=0):
    """moving a tie by one fresh pair: of the four answers each has one chance in four; told (two bits), hole and n are in a full pair; untold they have nothing in common. So one fresh pair and two bits a tie. Broken copy: only one of the two bits is told"""
    b = np.array([1, 0, 0, 1])/2**.5; X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); psi = np.einsum('ho,an->hnoa', b.reshape(2, 2), b.reshape(2, 2)).reshape(4, 4); P = []; out = []
    for i in range(2):
        for j in range(2): v = np.kron(np.linalg.matrix_power(Z, i)@np.linalg.matrix_power(X, j), np.eye(2))@b; y = psi@v.conj(); P.append(float(y@y)); out.append(np.outer(y, y)/P[-1])
    fix = [np.kron(np.eye(2), np.linalg.matrix_power(Z, 0 if m else i)@np.linalg.matrix_power(X, j)) for i in range(2) for j in range(2)]; good = sum(p*f@r@f.T for p, f, r in zip(P, fix, out)); raw = sum(p*r for p, r in zip(P, out))
    return all(near(p, .25, 1e-9) for p in P) and near(float(b@good@b), 1, 1e-9) and np.allclose(raw, np.eye(4)/4), "right %.3f" % float(b@good@b)
def own(s): u = 1-s; w = u+math.sqrt(u*u+1); return w, 1/w+s                # to end at just N: warmth, pairs
SMAX = 1-1/math.sqrt(3)
def k11(m=0):
    """by pairs that the README bears (one a bit at the most): to end at the README's own size 0.414 N and 1.29 more for each old tie at first (0.4155, 0.545 N for s = 0.001, 0.1). That goes up to s = 1 - 1/root 3 = 0.423 N, where it takes all N. Beyond it the hole ends larger.
    Kept at one size by a stream as warm as itself, a hole with any old tie lacks it for good: it would take 1 + s pairs a bit. With N pairs any s will do, root 3 times as warm, and the end is s + 0.577 N"""
    o = [own(s)[1] for s in (0, 1e-3, .1, SMAX)]; fits = all(near(s+(own(s)[0]**2-1)/(2*own(s)[0]), 1, 1e-9) for s in (0, .1, SMAX))
    return fits and all(near(a, b+m*.01, 1e-4) for a, b in zip(o, (.41421, .41551, .54536, 1.))) and near((own(1e-6)[1]-own(0)[1])/1e-6, 1.293, .001) and near(SMAX, .42265, 1e-4) and near(warm(.3, p=1, kind=0), 3**.5, 1e-9) and near(end(.3, p=1), .3+3**-.5, 1e-9), str([round(x, 4) for x in o])
def k12(m=0):
    """just full at every step: what n lacks grows as the log of the number of steps, no faster: under log2(1 + steps), so under 94 bits for 1.4e28 steps; with k bits to spare log2(1 + steps/2^k): a hundred bits more make it 0.02. Held against states"""
    rng = np.random.default_rng(12); o = []
    for n in (1, 2, 3): t = run(1, [(2, 0, 1, 1+3*(i+1)) for i in range(n)], rng); o.append((2*n-use(t, [4]), math.log2(1+n)*(1-.7*m)))
    return all(0 < a <= b for a, b in o) and near(math.log2(1+N), 93.5) and math.log2(1+N/2**100) < .02, "%s; %.1f; %.3f" % (np.round(o, 2).tolist(), math.log2(1+N), math.log2(1+N/2**100))
def young(s, w=3.):
    """feed a hole full of s old ties first with stuff whose state is known, three times as warm, till only half its room is tied elsewhere (1.5 s in, room 3 s, 1.5 s blank); then the README. Room at the end, all energy"""
    a = 1-1.5*s; v = a+math.sqrt(a*a+3); x = 3*s+(v*v-1)/(2*v); return x, 1.01*s**(2/3)+file_(s, 3*s, 1, w)+file_(3*s, x, 1, v), v
def k13(m=0):
    """old by print's count (half the room or more is tied elsewhere): a hole full of s old ties is so till 1.5 s have come in at three times its warmth, when it has room 3 s. For s = 2/3 N and more that is the whole README. Fed first with something else, a tenth of N costs 1.48 E in all in place of 1.41"""
    o = []
    for s in (10, 1000, 10**6):
        x, i, g = s, 0, 0
        while 2*(s*(1-m)+g) > x: i += 3; g += 1; x += 4
        o.append((i/s, x/s))
    X, B, v = young(.1); n = 200000; x, U = .1, 1.01*.1**(2/3)                                       # the same bit by bit
    for k, w in ((.15, 3.), (1., v)):
        for _ in range(n//10): d = k/(n//10); up = (w-1/w)/2*d; U += w/2*2/3*(x+up/2)**(-1/3)*d; x += up
    return all(1.5 <= a <= 1.5+.31 and 3 <= b <= 3.41 for a, b in o) and near(o[-1][0], 1.5, 1e-5) and near(x, X, 1e-4) and near(U, B, 1e-3) and near(B, 1.476, .002), "%s; a tenth: room %.3f, %.3f E" % (o, X, B)
def written(s, n, g, h, p, rng):
    """the README as a list written on what runs in: on the halves of p pairs, and plainly on the rest. Legs as above"""
    t = np.zeros((2**n, 2**s, 2**p, 2**s, 2**n), complex)
    for r in range(2**n):
        for o in range(2**s):
            for q in range(2**p): t[r, o, q, o, (q << (n-p)) | (r & (2**(n-p)-1))] = (-1)**bin(q & (r >> (n-p))).count("1")
    V = iso(s+n, h+g, rng).reshape(2**h, 2**g, 2**s, 2**n); return np.einsum('ropab,yxab->ropxy', t/np.linalg.norm(t), V, optimize=True)
def tells(t, K): return S(t, K)-sum(S(x[None]*len(t)**.5, K) for x in t)/len(t)
def k14(m=0):
    """a full pair for each bit: then the hole, the glow and the old halves all together have no trace of the README without n's halves (exact, 1e-9), whoever gets the hole. Without pairs whoever gets the hole has all. Broken copy: one bit goes without its pair"""
    rng = np.random.default_rng(14); a = tells(written(1, 2, 2, 3, 2-m, rng), [1, 3, 4]); b = np.mean([tells(written(1, 2, 1, 5, 0, rng), [1, 4]) for _ in range(5)]); return abs(a) < 1e-9 and b > 1.9, "with pairs %.1e of 2, without %.2f" % (a, b)
def k15(m=0):
    """kept at the README's own size with all N pairs: with no old tie n reads all of it, with one old tie one bit less (N = g = h = 3, mean of 10 stirs, to within Page's last bit)"""
    rng = np.random.default_rng(15); o = [np.mean([tells(written(s, 3, 3, 3, 3, rng), [2, 4]) for _ in range(10)]) for s in (0, 1, 2)]; return all(abs(3-s*(1-m)-x) < .8 for s, x in zip((0, 1, 2), o)), str(np.round(o, 2).tolist())
def k16(m=0):
    """the machine's counts: 1.4e28 is 80.1 doublings over 11,000 atoms (held, not yet qubits), 81.0 over 6,100, 87 over 94 good qubits; 0.414 N is 1.3 doublings less. 842's 82 was for 2.5e28 over 6,100"""
    o = [math.log2(N*(1+m)/x) for x in (11000, 6100, 94)]+[math.log2(1/.41421), math.log2(2.5e28/6100)]; return all(near(a, b, 2e-3) for a, b in zip(o, (80.1, 81.0, 86.9, 1.27, 81.8))), str(np.round(o, 2).tolist())
K = [v for k, v in sorted(globals().items()) if k[0] == "k" and k[1:].isdigit()]
def table():
    print("s/N | left: short if nothing is added | stream, room at the end, all energy (E) | blank start: energy | tied to n: energy | with N pairs: room, energy | pairs to end at own size | README bits that meet an old edge | fed first with something else: room, energy")
    for s in (bits((LP2*ELL[0])**(1/3), ELL[0])/N, bits(LINE[0], ELL[0])/N, bits(LINE[1], ELL[1])/N, 1e-3, .1, 1.):
        t2 = (round(bill(s, kind=2), 4)) if warm(s, kind=2) > 1 else "-"
        print("%.1e | %.1e bits | 3.00, %.4f, %.4f | %.4f | %s | %.4f, %.4f | %s | %.1e | %.4f, %.4f" % (s, s*N, end(s), bill(s), bill(s, kind=1), t2, end(s, p=1), bill(s, p=1), "%.4f" % own(s)[1] if s <= SMAX else "not by them", min(1.5*s, 1)*N, *young(s)[:2]))
    for f in (.99, .86, .73): e = -(f*math.log2(f)+(1-f)*math.log2((1-f)/3)); print("pairs right %.2f: poor ones for one full one, hashing rule: %s" % (f, "none" if e >= 1 else "%.2f" % (1/(1-e))))
    for n, t in ((N, (1e-2, 2.)), (.414*N, (1.4e-3, 2.0e-3, .12, .4))): print("%.2e in %s s: %s a second" % (n, t, ["%.1e" % (n/x) for x in t]))
    print("at 546 a second %.1e years; at 1e12 %.1e years; rubidium, one atom a bit: %.1f tonnes" % (N/546/YEAR, N/1e12/YEAR, N*86.909*1.66054e-27/1e3))
if __name__ == "__main__":
    a = sys.argv[1:]; bad = 0
    if "--table" in a: table(); sys.exit()
    for f in K:
        ok, say = f(1 if "--mutants" in a else 0); good = (not ok) if "--mutants" in a else ok; bad += not good; print(f.__name__, "ok  " if good else "BAD ", say)
    print("%d of %d %s" % (len(K)-bad, len(K), "broken copies caught" if "--mutants" in a else "hold")); sys.exit(bad > 0)
