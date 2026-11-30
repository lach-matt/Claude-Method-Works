# sigma- and x-spectra of element slices at fixed t-nodes, from the exact four-part values (arb, 256 bits):
# max over x of |c_jk| per sigma-degree j, and max over sigma of |c_jk| per x-degree k
import sys, numpy as np, flint
from flint import arb, arb_mat, fmpq
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import bsio
flint.ctx.prec = 256
def dct(N):
    rows = []
    for n in range(N + 1):
        r = []
        for l in range(N + 1):
            w = arb(1) if 0 < l < N else arb(1) / 2
            c = w * arb(fmpq(n * l, N)).cos_pi() * 2 / N
            if n == 0 or n == N: c = c / 2
            r.append(c)
        rows.append(r)
    return arb_mat(rows)
def run(fn, e, xilo, xihi, xis, F=1):
    el = bsio.read_elem(fn)[e]; P = el['parts'][F]          # (nt+1, ns+1, nx, 4)
    nt, ns, nx = P.shape[0] - 1, P.shape[1] - 1, P.shape[2]
    m, h = (xilo + xihi) / 2, (xihi - xilo) / 2
    tn = [-np.cos(np.pi * a / nt) for a in range(nt + 1)]
    Ds = dct(ns); Dx = dct(nx - 1)
    # sigma nodes ascending (-cos), x nodes cos(pi k/M): the DCT of values at sigma_b = -cos(pi b/ns) gives (-1)^j c_j
    out = []
    for xi in xis:
        a = int(np.argmin([abs(m + h * t - xi) for t in tn]))
        V = arb_mat([[arb(float(P[a, b, k, 0])) + arb(float(P[a, b, k, 1])) + arb(float(P[a, b, k, 2])) + arb(float(P[a, b, k, 3]))
                      for k in range(nx)] for b in range(ns + 1)])
        Cm = Ds * V * Dx.transpose()
        c = np.array([[abs(float(Cm[j, k].mid())) for k in range(nx)] for j in range(ns + 1)])
        sj = c.max(1); sk = c.max(0)
        out.append((m + h * tn[a], sj, sk))
    return out
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/bsolv'
xis = [-8.9, -8.4, -8.0]
for name, fn, e, lo, hi in [('A (1,2), floor 1e-47', S + '/s1A_r/s1A.elem', 1, -9.169, -7.891), ('B (1,2), floor 1e-53', S + '/ana/c16/b12.elem', 1, -9.105, -7.891),
                            ('A (1,1)', S + '/s1A_r/s1A.elem', 0, -9.169, -7.891), ('B (1,1)', S + '/ana/c16/b12.elem', 0, -9.105, -7.891)]:
    for xi, sj, sk in run(fn, e, lo, hi, xis):
        print('%-22s xi %.3f  sigma-degree 60/90/120/140/152: %s | x-degree 80/100/115/124: %s' % (name, xi,
              ' '.join('%.1e' % sj[j] for j in (60, 90, 120, 140, 152)), ' '.join('%.1e' % sk[k] for k in (80, 100, 115, 124))), flush=True)
