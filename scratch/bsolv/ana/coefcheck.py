# soundness of a .coef against its .elem: sizes, finiteness, normalisation of the parts, and the inverse transform
# (coefficients -> values at the element nodes) in float64 against the stored values; a high-precision spot check
import sys, os, struct, numpy as np, mpmath as mp
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import approx, bsio
cf, ef = sys.argv[1], sys.argv[2]
C = approx.read_coef(cf)
with open(cf, 'rb') as f:
    f.read(6); ne, NX, NW = struct.unpack('<iii', f.read(12))
exp = 18 + sum(8 + c.size * 8 for c in C)
print('coef: elements %d, NX %d, NW %d; size %d, expected %d' % (ne, NX, NW, os.path.getsize(cf), exp))
E = bsio.read_elem(ef)
mp.mp.dps = 80
for e, (c, el) in enumerate(zip(C, E)):
    nt, ns = el['Nt'], el['Ns']
    assert c.shape == (5, nt + 1, ns + 1, NX, NW), (c.shape, nt, ns)
    fin = np.isfinite(c).all()
    h = c[..., 0]; l1 = c[..., 1]
    norm = np.all(np.abs(l1) <= np.abs(h) * 1.2e-16 + 1e-320)
    M = NX - 1
    Ct = np.array([[(-1) ** i * np.cos(np.pi * i * a / nt) for i in range(nt + 1)] for a in range(nt + 1)])
    Cs = np.array([[(-1) ** j * np.cos(np.pi * j * b / ns) for j in range(ns + 1)] for b in range(ns + 1)])
    Cx = np.array([[np.cos(np.pi * l * k / M) for l in range(M + 1)] for k in range(M + 1)])
    worst = 0
    for F in range(5):
        v = np.einsum('ai,ijl->ajl', Ct, h[F]); v = np.einsum('bj,ajl->abl', Cs, v); v = np.einsum('kl,abl->abk', Cx, v)
        ref = el['parts'][F][..., 0]
        worst = max(worst, np.abs(v - ref).max() / np.abs(ref).max())
    # spot: one node, all parts, 80 digits (separable sums)
    F, a, b, k = 1, nt // 3, ns // 2, M // 5
    tt = [mp.mpf((-1) ** i) * mp.cos(mp.pi * i * a / nt) for i in range(nt + 1)]
    ss = [mp.mpf((-1) ** j) * mp.cos(mp.pi * j * b / ns) for j in range(ns + 1)]
    xx = [mp.cos(mp.pi * l * k / M) for l in range(M + 1)]
    cc = c[F]
    val = mp.mpf(0)
    for i in range(nt + 1):
        si = mp.mpf(0)
        for j in range(ns + 1):
            row = cc[i, j]
            sx = mp.fsum(xx[l] * (mp.mpf(row[l, 0]) + mp.mpf(row[l, 1]) + mp.mpf(row[l, 2]) + mp.mpf(row[l, 3])) for l in range(M + 1) if row[l, 0] != 0)
            si += ss[j] * sx
        val += tt[i] * si
    ref = sum(mp.mpf(q) for q in el['parts'][F, a, b, k])
    print('element %d: shape ok, finite %s, parts normalised %s, float64 inverse rel. %.1e, 80-digit spot |diff| %.1e (value %.3e)'
          % (e + 1, fin, norm, worst, float(abs(val - ref)), float(ref)))
