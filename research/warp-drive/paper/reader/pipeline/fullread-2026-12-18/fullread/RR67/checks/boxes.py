"""Recompute the numbers of the boxes (sec:tab-d-boxes) by def:tl5-certificate, lem:tl5-field-box and
lem:tl5-jet-enclosure, from the printed coefficients alone.
Usage: python3 boxes.py work/tables.pkl REGION OUT.pkl [sample.npy]
REGION in {star, 1, 2, 3, 4}; an optional .npy file of (i, j, k) rows restricts the boxes evaluated."""
import sys, os, pickle, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import flint
from flint import arb
from fractions import Fraction as Fr
from centre import Grid, J_intervals, arb2iv, dn, up
from cheb import gfact, multi_indices
from jets import Ctx, Jet, iv_mul
from rules import residual, xi_bounds

flint.ctx.prec = 200
T = pickle.load(open(sys.argv[1], 'rb'))
region = sys.argv[2]; outp = sys.argv[3]
sample = np.load(sys.argv[4]) if len(sys.argv) > 4 else None

c0 = 1 - (arb.pi() / 32).cos()
d = [c0 * (arb(3) / 2) ** k for k in range(10)] + [arb(1) / 4]
A = lambda p, q: arb(p) / q
if region == 'star':
    kind = 1; n = 32
    ts = [A(-1, 2) + A(2 * i + 1, 128) for i in range(n)]; ss = list(ts)
    xs = [A(2 * k + 1, 256) for k in range(n)]
    h = (A(1, 128), A(1, 128), A(1, 256))
elif region == '1':
    kind = 2; n = 8
    ts = [A(-31, 32) + A(2 * i + 1, 512) for i in range(n)]
    ss = [A(15, 16) + A(2 * j + 1, 512) for j in range(n)]
    xs = [A(-21, 32) + A(2 * k + 1, 1024) for k in range(n)]
    h = (A(1, 512), A(1, 512), A(1, 1024))
elif region in ('2', '3'):
    kind = 2; n = 4; kk = 9 if region == '2' else 8
    ts = [A(-31, 32) + A(2 * i + 1, 256) for i in range(n)]
    ss = [A(15, 16) + A(2 * j + 1, 256) for j in range(n)]
    L = d[kk + 1] - d[kk]
    xs = [-1 + d[kk] + 7 * L / 16 + (2 * k + 1) * L / 128 for k in range(n)]
    h = (A(1, 256), A(1, 256), L / 128)
elif region == '4':
    kind = 2; n = 16
    ts = [A(-1, 2) + A(2 * i + 1, 256) for i in range(n)]
    ss = [A(3, 8) + A(2 * j + 1, 256) for j in range(n)]
    xs = [A(5, 8) + A(2 * k + 1, 512) for k in range(n)]
    h = (A(1, 256), A(1, 256), A(1, 512))
printed = T['bstar'] if region == 'star' else T['bsec'][int(region)]

t0 = time.time()
grid = Grid(ts, ss, xs)
G6 = multi_indices(0, 6); G5 = multi_indices(0, 5)
gidx = {g: i for i, g in enumerate(multi_indices(0, 7))}
# printed constants Lambda^F_gamma (2 <= |gamma| <= 7), as upper floats
LAM = {}
order = multi_indices(2, 7)
for F in 'RmnWs':
    for g, s in zip(order, T['const_s'][(kind, F)]):
        LAM[(F, g)] = float(up(np.float64(float(s)), 1))
hlo = np.array([float(x.lower()) for x in h]); hhi = up(np.array([float(x.upper()) for x in h]), 2)
hlo = dn(hlo, 2)
Jc = {}
for F in 'RmnWs':
    Jc[F] = J_intervals(grid, T['coef'][(kind, F)], G6)
    print(F, 'centre intervals', round(time.time() - t0, 1), 's', flush=True)

def flat(a):
    return a.reshape(-1)
NB = n ** 3
sel = np.arange(NB) if sample is None else np.array([(i * n + j) * n + k for i, j, k in sample])
# field enclosures on the boxes (lem:tl5-field-box), |gamma| <= 5
E = {}
for F in 'RmnWs':
    for g in G5:
        lo, hi = Jc[F][g]
        lo = flat(lo)[sel]; hi = flat(hi)[sel]
        enl = np.zeros(len(sel))
        for dd in range(3):
            g1 = list(g); g1[dd] += 1; g1 = tuple(g1)
            l1, h1 = Jc[F][g1]
            mx = np.maximum(np.abs(flat(l1)[sel]), np.abs(flat(h1)[sel]))
            enl = up(enl + up((g[dd] + 1) * up(mx * hhi[dd])))
        for dd in range(3):
            for dp in range(3):
                g2 = list(g); g2[dd] += 1; g2[dp] += 1; g2 = tuple(g2)
                coef = Fr((g[dd] + 1) * (g[dp] + (1 if dd == dp else 0) + 1), 2)
                term = up(up(float(coef) * LAM[(F, g2)]) * up(hhi[dd] * hhi[dp]))   # coef is a half-integer: exact
                enl = up(enl + term)
        E[(F, g)] = (dn(lo - enl), up(hi + enl))
Rmin = E[('R', (0, 0, 0))][0].min()
print('lower end of the enclosure of R on the boxes: min', Rmin, flush=True)

DELTAS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
ctx = Ctx(3)
ABS = ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']

def fjets(src, idx):
    """src(F, gamma) -> (lo, hi) arrays over idx; returns dict of jets of d^delta F."""
    fj = {}
    for F in 'RmnWs':
        for dl in DELTAS:
            L = np.zeros((len(ctx.A), len(idx))); H = np.zeros_like(L)
            for ia, a in enumerate(ctx.A):
                g = (a[0] + dl[0], a[1] + dl[1], a[2] + dl[2])
                fac = 1
                for q in range(3):
                    fac *= math.factorial(g[q]) // math.factorial(a[q])
                lo, hi = src(F, g)
                L[ia] = lo[idx] * fac; H[ia] = hi[idx] * fac          # integer factor <= 20: exact in float
            fj[(F, dl)] = Jet(ctx, L, H)
    return fj

# coordinates of centres
ti, si, xi = np.unravel_index(sel, (n, n, n))
tlo_c, thi_c = arb2iv(ts); xlo_c, xhi_c = arb2iv(xs)
xib = [xi_bounds(t, t) for t in ts]
xib_box = [xi_bounds(t - h[0], t + h[0]) for t in ts]
xbox = arb2iv([x - h[2] for x in xs])[0], arb2iv([x + h[2] for x in xs])[1]
kap = np.zeros(len(sel)); kap_lo = np.zeros(len(sel)); arg = np.zeros(len(sel), dtype=int)
CH = 512
for c0_ in range(0, len(sel), CH):
    idx = np.arange(c0_, min(len(sel), c0_ + CH)); m = len(idx)
    # centre jets
    fjc = fjets(lambda F, g: (flat(Jc[F][g][0])[sel], flat(Jc[F][g][1])[sel]), idx)
    XL = np.zeros((20, m)); XH = np.zeros((20, m))
    XL[0] = xlo_c[xi[idx]]; XH[0] = xhi_c[xi[idx]]; XL[ctx.idx[(0, 0, 1)]] = 1; XH[ctx.idx[(0, 0, 1)]] = 1
    from rules import HXI_IV
    QL = np.zeros((20, m)); QH = np.zeros((20, m))
    QL[0] = np.array([xib[t][0] for t in ti[idx]]); QH[0] = np.array([xib[t][1] for t in ti[idx]])
    QL[ctx.idx[(1, 0, 0)]] = HXI_IV[0]; QH[ctx.idx[(1, 0, 0)]] = HXI_IV[1]
    fc, _ = residual(fjc, Jet(ctx, XL, XH), Jet(ctx, QL, QH))
    # box jets
    fjb = fjets(lambda F, g: E[(F, g)], idx)
    XL2 = XL.copy(); XH2 = XH.copy(); XL2[0] = xbox[0][xi[idx]]; XH2[0] = xbox[1][xi[idx]]
    QL2 = QL.copy(); QH2 = QH.copy()
    QL2[0] = np.array([xib_box[t][0] for t in ti[idx]]); QH2[0] = np.array([xib_box[t][1] for t in ti[idx]])
    fb, _ = residual(fjb, Jet(ctx, XL2, XH2), Jet(ctx, QL2, QH2))
    K = np.zeros((8, m)); KL = np.zeros((8, m))
    for iab, ab in enumerate(ABS):
        acc = np.zeros(m); accl = np.zeros(m)
        for ia, a in enumerate(ctx.A):
            ha = up(up(hhi[0] ** a[0]) * up(up(hhi[1] ** a[1]) * up(hhi[2] ** a[2])), 2)
            hal = dn(dn(hlo[0] ** a[0]) * dn(dn(hlo[1] ** a[1]) * dn(hlo[2] ** a[2])), 2)
            J = fc[ab] if sum(a) <= 2 else fb[ab]
            mx = np.maximum(np.abs(J.lo[ia]), np.abs(J.hi[ia]))
            acc = up(acc + up(mx * ha)); accl = dn(accl + dn(mx * hal))
        K[iab] = acc; KL[iab] = accl
    kap[idx] = K.max(axis=0); kap_lo[idx] = KL.max(axis=0); arg[idx] = K.argmax(axis=0)
    print('chunk', c0_, 'done', round(time.time() - t0, 1), 's', flush=True)
vmin = np.ceil(kap * 1e6).astype(int)
pr = printed.reshape(-1)[sel]
res = dict(sel=sel, kap=kap, kap_lo=kap_lo, arg=arg, vmin=vmin, printed=pr, Rmin=Rmin, n=n, region=region)
pickle.dump(res, open(outp, 'wb'))
diff = pr - vmin
print('region', region, 'boxes', len(sel), ': printed - recomputed smallest: min', diff.min(), 'max', diff.max(),
      'nonzero', int((diff != 0).sum()))
rat = kap * 1e6; fr = rat - np.floor(rat); print('closest approach to integer', np.minimum(fr, 1 - fr).min())
print('max recomputed', vmin.max(), 'max printed (over evaluated)', pr.max(), 'component', ABS[arg[vmin.argmax()]])
print('total time', round(time.time() - t0, 1))
