#!/usr/bin/env python3.11
"""check_ties_1096.py: second reader's own code on TIES-1096.md (item 1096). Counts only. Nothing is taken from ties_1096.py.
  --selftest (c01 to c19) | --mutants (each check's broken copy has to fail) | --table | no flag: --selftest
N: README, bits. s: old ties. p: full pairs with n. g: glow. h: room. Legs: R (README), O (old halves), P (n's halves), G, H.
Law: n can use min(N, max(0, h + p - g - s)) at each moment, for a hole that stirs."""
import math, os, sys
os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); N0 = 1.4e28; E0 = (1.05e19, 4.17e17); L2 = math.log(2)
near = lambda a, b, t=.005: abs(a-b) <= t*max(abs(a), abs(b), 1e-300)
law = lambda n, g, s, h, p: max(0, min(n, h+p-g-s))
def haar(n, rng):
    q, r = np.linalg.qr(rng.normal(size=(2**n, 2**n))+1j*rng.normal(size=(2**n, 2**n))); d = np.diag(r); return q*(d/abs(d))
def ent(w): w = w[w > 1e-14]; return float(-(w*np.log2(w)).sum())
def S(t, keep):
    rest = [i for i in range(t.ndim) if i not in keep]; m = np.transpose(t, list(keep)+rest).reshape(math.prod(t.shape[i] for i in keep), -1)
    return ent(np.linalg.svd(m, compute_uv=False)**2)
def start(s): return np.eye(2**s).reshape(1, 2**s, 1, 1, 2**s)/2**(s/2)
def step(t, k, j, o, h2, rng, U=None):
    """k bits of README (each tied to R) and j halves of n's pairs run in, blank room fills up, o bits glow out, room h2 is left"""
    h = round(math.log2(t.shape[4])); b = h2+o-h-k-j; assert b >= 0; U = haar(h2+o, rng) if U is None else U
    V = U[:, ::2**b].reshape(2**h2, 2**o, 2**h, 2**k, 2**j)/2**((k+j)/2); R, O, P, G, _ = t.shape
    return np.einsum('ropgh,xyhkj->rkopjgyx', t, V, optimize=True).reshape(R*2**k, O, P*2**j, G*2**o, 2**h2)
def use(t, K): return S(t, K)-S(t, [0]+K)
def common(t, K): return S(t, [0])+S(t, K)-S(t, [0]+K)
def tells(t, K):
    """README as a plain list: what K can read of it (most of it, by Holevo's count)"""
    n = len(t); w = [x[None]*n**.5 for x in t]; rho = 0
    rest = [i for i in range(5) if i not in K]
    for x in w: m = np.transpose(x, K+rest).reshape(math.prod(x.shape[i] for i in K), -1); rho = rho+m@m.conj().T/n
    return ent(np.linalg.eigvalsh(rho))-sum(S(x, K) for x in w)/n
def borne(n, s, h0, h, g, rng):
    """list of n bits written on the halves of n full pairs, run into a hole with room h0, s of it tied to the other place"""
    t = np.zeros((2**n, 2**s, 2**n, 2**s, 2**n)); i = np.arange(2**n)
    for r in i:
        for o in range(2**s): t[r, o, i, o, i] = [(-1)**bin(r & q).count("1") for q in i]
    V = haar(h+g, rng)[:, ::2**(h+g-h0-n)].reshape(2**h, 2**g, 2**s, 2**(h0-s), 2**n)[:, :, :, 0]; return np.einsum('ropab,xyab->ropyx', t/np.linalg.norm(t), V, optimize=True)

# ---- the growing hole, in N and E; weight goes as room^(2/3); in: w bits and w^2 of energy for each bit, and energy, that glows out
def warm(a, q=1.): return a+math.sqrt(a*a+3/q)
def feed(x, d, w, n=40000):
    """bit by bit: d of README in at w times the hole's warmth; gives room, energy brought"""
    U = 0.; e = d/n
    for _ in range(n): up = (w-1/w)/2*e; U += w*w*.5*(2/3)*(x+up/2)**(-1/3)*e/w; x += up
    return x, U
def grown(s, tied=True, p=0., moved=False):
    a = 1-p-(0 if tied else s)-(2*s if moved else 0); w = warm(a); x, U = feed(max(s, 1e-9), 1., w); return w, x, s**(2/3), U

def c01(m=0):
    """the law on whole states, cut off at nought and at N: eight cases, to within what Page's law lacks. Broken copy: as the page writes it, with no floor"""
    rng = np.random.default_rng(1); o = []
    for s, k, j, g, h in ((0, 2, 0, 1, 5), (2, 2, 0, 1, 7), (2, 2, 1, 1, 6), (2, 2, 0, 2, 6), (3, 1, 0, 1, 5), (3, 2, 0, 2, 5), (4, 1, 0, 2, 3), (4, 1, 0, 3, 2)):
        v = use(step(start(s), k, j, g, h, rng), [2, 4]); o.append((k-max(0, k+g+s-h-j) if m else law(k, g, s, h, j), round(max(0, v) if not m else max(v, 0), 2)))
    return all(-.05 <= a-b <= 1.15 for a, b in o), str(o)
def c02(m=0):
    """README as a plain list: hole with n's halves reads min(N, max(0, h+p-g-s)); old halves WITH ALL THE GLOW read max(0, g+s-h-p): nothing as long as n has anything, to within a bit where the two counts meet. Broken copy: what n lacks is theirs"""
    rng = np.random.default_rng(2); o = []
    for s, g, h in ((0, 1, 6), (2, 1, 6), (2, 2, 5), (3, 2, 5), (2, 3, 3), (3, 4, 2)):
        t = step(start(s), 3, 0, g, h, rng); w = min(3, 3-law(3, g, s, h, 0) if m else max(0, g+s-h)); o.append((law(3, g, s, h, 0), round(tells(t, [2, 4]), 2), w, round(tells(t, [1, 3]), 2)))
    return all(-.7 <= a-b <= 1.1 and abs(d-c) <= (.7 if a == c == 0 else .35) for a, b, c, d in o), str(o)
def c03(m=0):
    """the old halves by themselves have nothing of the README, whatever s and g. Broken copy: with the glow"""
    rng = np.random.default_rng(3); o = [common(step(start(s), 2, 0, g, h, rng), [1, 3] if m else [1]) for s, g, h in ((2, 1, 5), (3, 2, 3), (4, 3, 3))]; return max(map(abs, o)) < 1e-9, "%.1e" % max(map(abs, o))
def told(t):
    """the other place looks at its halves and n gets the word: bits that n can then use"""
    return sum(use(x[:, None]*t.shape[1]**.5, [2, 4]) for x in np.moveaxis(t, 1, 0))/t.shape[1]
def c04(m=0):
    """'one old tie costs n one bit at the most' is exact for ANY hole (told less untold is never over s); 'just one' is not: a hole that lets its old ties glow out first loses nothing by them. Broken copy: just one a tie, always"""
    rng = np.random.default_rng(4); o = []
    for s, k, g, h in ((2, 2, 2, 2), (2, 2, 1, 4), (1, 3, 2, 3)):
        for kind in ("stirred", "first in, first out", "stirred a little"):
            n = h+g; U = haar(n, rng)
            if kind[0] == "f": U = np.eye(2**n).reshape(2**s, 2**(n-s), 2**n).transpose(1, 0, 2).reshape(2**n, 2**n)
            if kind[-1] == "e": z = np.linalg.eigh(U+U.conj().T); U = z[1]*np.exp(.3j*z[0])@z[1].conj().T
            t = step(start(s), k, 0, g, h, rng, U); o.append((s, round(told(t)-use(t, [2, 4]), 3)))
    return all(-1e-9 <= d <= s+1e-9 and (not m or abs(d-s) < .35) for s, d in o) and min(d for _, d in o) < .01, str(o)
def c05(m=0):
    """'room in the end' is too little: two ways with the same end sums (N 4, g 2, s 1, h 7); if the room comes late n lacks two bits more. Broken copy: counts the end alone"""
    rng = np.random.default_rng(5); a, b = [step(step(start(1), 2, 0, 1, x, rng), 2, 0, 1, 7, rng) for x in (5, 2)]; u, v = use(a, [4]), use(b, [4]); lack = 0 if m else 2
    return abs(u-4) < 1.15 and abs(v-(4-lack)) < 1.15 and abs((u-v)-lack) < .9, "room in time %.2f, late %.2f of 4" % (u, v)
def c06(m=0):
    """a hole full of old ties grows: 3.00 times as warm whatever s is, room s + 4/3, all energy with the found hole's own weight 1.362; 1.403; 1.854 E. The page's 1.405; 1.864 have a hundredth of the hole's weight more, the loss of a flash that isn't there"""
    o = [grown(s) for s in (1e-3, .1, 1.)]; e = [a*(1.01 if m else 1)+u for _, _, a, u in o]
    return all(near(w, 3, 1e-9) and near(x, s+4/3, 1e-6) for (w, x, _, _), s in zip(o, (1e-3, .1, 1.))) and all(near(a, b, 6e-4) for a, b in zip(e, (1.3623, 1.4032, 1.8541))) and near(o[2][2]*1.01+o[2][3], 1.864, 6e-4), str(np.round(e, 4).tolist())
def c07(m=0):
    """to be brought beside the found hole: 1.363 (next to nothing), 1.352, 1.188, 0.854 E; kept at one size N 0.333; with N pairs all energy 1.049, 1.533; moved first at 0.1 N 1.323"""
    o = [grown(s)[3]+(grown(s)[2] if m else 0) for s in (1e-9, 1e-3, .1, 1.)]; k = feed(1., 1., 1.)[1]; z = [sum(grown(s, p=1.)[2:]) for s in (.1, 1.)]; v = sum(grown(.1, moved=True)[2:])
    return all(near(a, b, 2e-3) for a, b in zip(o+[k]+z+[v], (1.363, 1.3523, 1.1878, .8541, 1/3, 1.0489, 1.5325, 1.3234))), str(np.round(o+[k]+z+[v], 4).tolist())
def c08(m=0):
    """when is a hole old? Room 9, t of it tied elsewhere; how much of the next bit to glow out is tied outside: 2 bits at t = 9, and every blank bit nearly halves it. So old is 'all its room tied', as print has it, not 'half'. Broken copy: half"""
    rng = np.random.default_rng(8); o = []
    for t in (9, 8, 7, 6, 5, 4):
        q = haar(9, rng)[:, ::2**(9-t)].reshape(2, 256, 2**t)/2**(t/2); o.append(S(q, [0])+S(q, [2])-S(q, [0, 2]))
    edge = .5 if m else 1.; f = lambda g, s=1.: (s+g)/(s+4*g)                                       # tied over room, fed at 3.0
    gone = next(3*g for g in np.arange(0, 2, .001) if f(g) < edge)
    return o[0] > 1.99 and all(.4 < v/u < .65 for u, v in zip(o, o[1:])) and gone < .01, "%s; stops being old after %.3f s" % (np.round(o, 3).tolist(), gone)
def c09(m=0):
    """pairs and the edge: README bears p N pairs evenly, hole grown by its own law. Tied elsewhere (glow, n's halves, old ties) fills all the room, from the first bit on, if p is over a half; old ties or none"""
    def over(p, s=.1, x=.3): w = warm(1-p); g = x/w; return (s+g+(0 if m else p)*x)/(s+(w*w-1)/2*g)
    return near(over(.5), 1, 1e-9) and near(over(.5, 0), 1, 1e-9) and over(1.) > 1.5 and over(.414, 0) < .84 and over(0, 0) < .26, str([round(over(p, 0), 3) for p in (0, .414, .5, 1)])
def own(s): a = 1-s; w = a+math.sqrt(a*a+1); return 1/w+s
def c10(m=0):
    """pairs to end at the README's own size: 0.4142, 0.4155, 0.5454 N for s = 0, 0.001, 0.1; slope 1.293 a tie; all N at s = 1 - 1/root 3 = 0.4226. Found again by halving, from the count alone"""
    def find(s):
        a, b = 0., 1.
        for _ in range(60):
            p = (a+b)/2; w = warm(1-p); a, b = (p, b) if s+(w*w-1)/(2*w) > 1 else (a, p)
        return p+.01*m
    return all(near(find(s), v, 2e-4) and near(own(s), v, 2e-4) for s, v in ((0, .41421), (1e-3, .41551), (.1, .54536), (1-3**-.5, 1.))) and near((own(1e-5)-own(0))/1e-5, 1.293, 1e-3), str([round(find(s), 4) for s in (0, 1e-3, .1, .42265)])
def c11(m=0):
    """kept at the README's own size, a pair a bit (N = g = h = 2): each old tie costs a bit: states, mean of 12. By the count a hole with room N + s needs no more; one full of ties and kept at ANY one size gives n nothing even with N pairs"""
    rng = np.random.default_rng(11); o = [np.mean([tells(borne(2, s, 2, 2, 2, rng), [2, 4]) for _ in range(12)]) for s in (0, 1, 2)]
    c = all(abs(law(1, 1, s, h, 1)-w) < 1e-9 for s, h, w in ((.3, 1.3, 1), (1, 1, 0), (.5, .5, 0), (3, 3, 0)))
    return c and all(abs(2-s*(1-m)-x) < .8 for s, x in zip((0, 1, 2), o)), str(np.round(o, 2).tolist())
def c12(m=0):
    """an old tie left and one ended without word are the same to n (exact); ended with word 0, moved to n +1. Two ties, N 3, g 2, h 3, mean of 12: counts -1, 1, 3"""
    rng = np.random.default_rng(12); a = np.zeros(4)
    for _ in range(12):
        t = step(start(2), 3, 0, 2, 3, rng); d = [x[:, None] for x in np.moveaxis(t, 1, 0)]
        mix = lambda K: ent(np.linalg.eigvalsh(sum((lambda z: z@z.conj().T)(np.transpose(x, K+[i for i in range(5) if i not in K]).reshape(math.prod(x.shape[i] for i in K), -1)) for x in d)))
        a += np.array([use(t, [4]), mix([4])-mix([0, 4]), told(t), use(t, [1, 4])])/12
    if m: a[1] = a[2]
    return abs(a[0]-a[1]) < 1e-9 and all(abs(x-y) < .8 for x, y in zip(a, (-1, -1, 1, 3))), str(np.round(a, 3).tolist())
def c13(m=0):
    """ending 1.4e28 ties at a yes or no each: 3.7e5 J at 2.725 K, 2/3 E at the hole's own warmth (weight as room^(2/3)); one yes or no leaves one bit of likeness and nothing entangled, two leave nothing"""
    cold = N0*1.380649e-23*2.725*L2; d = 1e-6; hot = (1-(1-d)**(2/3))/d*(1+m); b = np.array([1, 0, 0, 1])/2**.5; z = np.diag([1, 1, -1, -1]); x = np.kron([[0, 1], [1, 0]], np.eye(2)); r = np.outer(b, b)
    one = (r+z@r@z)/2; two = (one+x@one@x)/2; T = lambda r: np.linalg.eigvalsh(r.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4))
    return near(cold, 3.65e5) and near(hot, 2/3) and T(one)[0] > -1e-12 and T(r)[0] < -.4 and near(2-ent(np.linalg.eigvalsh(one)), 1) and abs(2-ent(np.linalg.eigvalsh(two))) < 1e-9, "%.2e J, %.3f E" % (cold, hot)
def c14(m=0):
    """counts: 7.1; 3.3e14; 3.6e16 bits; doublings 80.1, 80.9, 86.9; 842's 81.8; 2.0 tonnes; 1.4e30; 7e27 and 2.9e30 to 4.1e30; 1.4e28 to 4.8e28 a second; 4.4e8 years; poor pairs 1.11, 5.2, none at 73"""
    lp2 = 1.054571817e-34*6.6743e-11/2.99792458e8**3; room = lambda r, l: 2*math.pi**2*r**3/(4*L2*lp2*l); a = [room((lp2*1e-6)**(1/3), 1e-6), room(2.0e-22, .667e-9), room(2.4e-20, 10.607e-6)]
    d = [math.log2(N0/x) for x in (11000, 6100, 94)]+[math.log2(2.5e28/6100)]; t = N0*86.909*1.66054e-27/1e3; r = [N0/.01, N0/2, .41421*N0/2e-3, .41421*N0/1.4e-3, .41421*N0/.4, .41421*N0/.12, N0/1e12/3.156e7]
    y = [1+f*math.log2(f)+(1-f)*math.log2((1-f)/3) for f in (.99, .86, .73)]; d[0] += m
    return near(a[0], 7.12) and near(a[1], 3.27e14, .01) and near(a[2], 3.55e16, .01) and all(near(u, v, 1e-3) for u, v in zip(d, (80.07, 80.92, 86.94, 81.76))) and near(t, 2.02, .01) and all(near(u, v, .02) for u, v in zip(r, (1.4e30, 7e27, 2.9e30, 4.14e30, 1.45e28, 4.83e28, 4.44e8))) and near(1/y[0], 1.107) and near(1/y[1], 5.16) and y[2] < 0, "%s %s %.2f t" % (["%.2e" % x for x in a], np.round(d, 2).tolist(), t)
def c15(m=0):
    """a full pair a bit: hole, all glow and old halves together have no trace of the list without n's halves (exact); with them all of it. Broken copy: n's halves are with them"""
    t = borne(2, 1, 2, 3, 1, np.random.default_rng(15)); a = tells(t, [1, 2, 3, 4] if m else [1, 3, 4]); return abs(a) < 1e-9 and near(tells(t, [1, 2, 3, 4]), 2, 1e-6), "%.1e" % a
def c16(m=0):
    """just full all the way, the rest that may lack is under log2(1 + steps): 93.5 bits for 1.4e28; a hundred known bits run in first leave a hundredth or two of a bit, whatever s. Mean likeness of the hole with itself: y to y + 1 a step"""
    rng = np.random.default_rng(16); o = []
    for n in (1, 2):
        v = []
        for _ in range(3):
            t = start(1)
            for i in range(n): t = step(t, 2, 0, 1, 4+3*i, rng)
            v.append(2*n-use(t, [4]))
        o.append(np.mean(v))
    y = lambda k: math.log2(1+N0/2.**k); return o[0] <= 1 and o[1] <= math.log2(3)*(1-.5*m) and near(y(0), 93.5) and y(100*(1-m)) < .02, "%s; %.1f; %.3f" % (np.round(o, 2).tolist(), y(0), y(100))
def c17(m=0):
    """late glow, after the last of the README: each bit takes one and a half from n, with old ties or without; the other place with ALL the glow reads nothing till 2/3 N have glowed late, and by then n has nothing left"""
    o = []
    for s in (0, .1, 1.): f = lambda l: (law(1, 1/3+l, 0 if m else s, s+4/3-l/2, 0), max(0, 1/3+l+s-(s+4/3-l/2))); o.append((f(.1)[0], f(.66)[1], f(2/3)[0], f(.7)[1]))
    return all(near(a, .85, 1e-9) and b == 0 and c < 1e-9 and d > 0 for a, b, c, d in o), str(np.round(o, 3).tolist())
def c19(m=0):
    """the other end gone (1102): what came out of it is stirred, half of it lost, all of it lost, and no word comes: n's use is the same to 1e-9, and the two old ties cost it what they did (by the count, room 4: 3, 2, 1 bits for 0, 1, 2 old ties). Broken copy: the ties go with the door"""
    rng = np.random.default_rng(19); t = step(start(2), 3, 0, 1, 5, rng); u = step(start(0), 3, 0, 1, 5, rng); o = [use(t, [4])]
    W = haar(4, rng)[:, ::4].reshape(4, 2, 2, 4); x = np.einsum('abco,ropgh->raphgbc', W, t).reshape(8, 4, 1, 32, 2, 2, 2)     # kept, lost, lost
    o += [S(x, [3])-S(x, [0, 3]), S(x, [1, 2, 3, 4, 5, 6])-S(x, [0, 1, 2, 3, 4, 5, 6])]; c = [law(3, 1, k, 4, 0) for k in (0, 1, 2)]; own_ = use(u, [4]) if m else o[1]
    return abs(o[0]-own_) < 1e-9 and near(o[2], 3, 1e-9) and c == [3, 2, 1] and use(u, [4])-o[0] > .25, "%s; without old ties %.3f; count, room 4: %s" % (np.round(o[:2], 6).tolist(), use(u, [4]), c)
WORDS = "Each full tie that the README's hole has beforehand with anything but n asks, at each moment, one bit more room or one more full pair with n. Then n lacks nothing by it."
def c18(m=0):
    """the corrected page: first line of its note, lines of 121 at the most (tables apart), corrections marked, the words for PAIRS at most 36, what fell is gone. Broken copy: the same page with its marks taken off"""
    f = os.path.join(HERE, "..", "TIES-1096.md"); x = open(f).read(); x = x.replace("(Q2)", "") if m else x; flat = " ".join(x.replace("> ", " ").split())
    long = [l for g in (f, os.path.join(HERE, "..", "CHECK-TIES-1096.md")) for l in open(g).read().split("\n") if len(l) > 121 and l[:1] != "|"]
    return not long and "Second reader: `CHECK-TIES-1096.md`; its corrections are worked in and marked (Q2)." in flat and x.count("Q2") > 15 and WORDS in flat and len(WORDS.split()) <= 36 and "1.864" not in flat and len(open(os.path.join(HERE, "..", "CHECK-TIES-1096.md")).read().rstrip().split("\n")) <= 90, "%d marks, %d words" % (x.count("Q2"), len(WORDS.split()))
ALL = [v for k, v in sorted(globals().items()) if k[0] == "c" and k[1:].isdigit()]
def table():
    print("s, N | room in the end | all energy, E | of it to be brought | with N pairs: room, all | moved first: all")
    for s in (1e-9, 1e-3, .1, 2/3, 1.):
        a, b = grown(s), grown(s, p=1.); v = sum(grown(s, moved=True)[2:]) if s < 1 else 1+feed(1., 1., 1.)[1]; print("%.3g | %.4f | %.4f | %.4f | %.4f, %.4f | %.4f" % (s, a[1], a[2]+a[3], a[3], b[1], b[2]+b[3], v))
if __name__ == "__main__":
    a = sys.argv[1:]; bad = 0; mut = "--mutants" in a
    if "--table" in a: table(); sys.exit()
    for f in ALL:
        ok, say = f(1 if mut else 0); good = ok != mut; bad += not good; print(f.__name__, "ok " if good else "BAD", say[:230])
    print("%d of %d %s" % (len(ALL)-bad, len(ALL), "broken copies caught" if mut else "hold")); sys.exit(bad > 0)
