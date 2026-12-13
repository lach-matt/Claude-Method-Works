"""per cell: the parts of prodbg's cell_jets (own polynomial, each neighbour's weight and polynomial, the seed) as TMK
value hulls, to see which input's range blows up.  usage: d3_parts.py I J CELL [CELL..]   (diagnostic; reads only)"""
import sys, time
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
from setup import *
import tmk as TK, cells3 as C3, bjet as BJ, prodbg as PB
from bjet import BJet
from che import mul
TK.set_order(3)
i, j = int(sys.argv[1]), int(sys.argv[2])
bg, grid, cells, batches = gcells(i, j)
def H(t):
    rho, lo, hi = t._hull3(); return '[%.6g, %.6g] (spread %.3g, rad %.3g)' % (float(lo.ravel()[0]), float(hi.ravel()[0]), float(rho.ravel()[0]), float(np.asarray(t.rad).ravel()[0]))
qb = PB.qball
def parts(self, cells, N=3, M=(8, 8, 7)):
    cells = np.asarray(cells, float)
    L = PB.LAYOUTS[self.case.lay]; E = self.E
    t, s, x = C3.cell_vars(cells)
    XI = t * qb(E['h']) + qb(E['m'])
    Ut = XI.sinh() * qb(PB.A_Q) + (-1.0)
    Vt = s * qb(E['hv']) + qb(E['mv'])
    print('   xi %s  u %s  v %s' % (H(XI), H(Ut), H(Vt)))
    uj = BJet.var(0, Ut, N); vj = BJet.var(1, Vt, N); xj = BJet.var(2, x, N)
    w = (uj + 1.0) * (-500.0)
    xij = -((w + (w * w + 1.0).sqrt()).log())
    tj, sj = self.chart_jets(self.i, self.j, xij, vj)
    print('   chart jets: t %s  sigma %s' % (H(tj.c[0]), H(sj.c[0])))
    P = self.poly_own(cells, N, M, tj, sj, xj)
    for k in PB.FIELDS:
        print('   own G^%s value %s  max|jet mid| %.3g max jet rad %.3g' % (k, H(P[k].c[0]), float(np.abs(P[k].c.c).max()), float(np.max(P[k].c.rad))))
    G0 = {k: BJet(P[k].c.copy(), N) for k in PB.FIELDS}
    Phx = [None]
    for l in range(1, len(L['c']) + 1):
        cl, d = L['c'][l - 1], L['d']
        sT = (XI + qb(-(cl - d))) * qb(1 / (2 * d)); sJ = (xij + qb(-(cl - d))) * qb(1 / (2 * d))
        Phx.append(PB.phi_jet(sT, sJ, N)); print('   Phi_xi%d: s %s -> Phi value %s' % (l, H(sT), H(Phx[-1].c[0])))
    Phv = [None]
    for l in range(1, len(PB.VLAY['c']) + 1):
        cl, d = PB.VLAY['c'][l - 1], PB.VLAY['d']
        sT = (Vt + qb(-(cl - d))) * qb(1 / (2 * d)); sJ = (vj + qb(-(cl - d))) * qb(1 / (2 * d))
        Phv.append(PB.phi_jet(sT, sJ, N)); print('   Phi_v%d: s %s -> Phi value %s' % (l, H(sT), H(Phv[-1].c[0])))
    nxi, nv = len(L['c']) + 1, len(PB.VLAY['c']) + 1
    def chi(Ph, l, n):
        a = None if l - 1 == 0 else Ph[l - 1]; b = None if l == n else Ph[l]
        if a is None and b is None: return 'one'
        if a is None: return b * (-1.0) + 1.0
        if b is None: return a
        return a - b
    for i2 in range(1, nxi + 1):
        for j2 in range(1, nv + 1):
            if (i2, j2) == (self.i, self.j): continue
            cx, cv = chi(Phx, i2, nxi), chi(Phv, j2, nv)
            wgt = cv if isinstance(cx, str) else (cx if isinstance(cv, str) else cx * cv)
            sel = PB.nz_cells(wgt)
            if len(sel) == 0:
                print('   neighbour', (i2, j2), 'weight identically 0'); continue
            print('   neighbour', (i2, j2), 'weight value %s' % H(wgt.c[0]), 'max|jet| %.3g' % float(np.abs(wgt.c.c).max()))
            t2j, s2j = self.chart_jets(i2, j2, xij, vj, sel)
            print('      its chart: t %s sigma %s' % (H(t2j.c[0]), H(s2j.c[0])))
            G2 = self.poly_other(i2, j2, cells[sel], N, M, t2j, s2j, BJet(xj.c[:, sel], N))
            ws = BJet(wgt.c[:, sel], N)
            for k in PB.FIELDS:
                own = BJet(G0[k].c[:, sel], N); cur = BJet(P[k].c[:, sel], N)
                dlt = ws * (G2[k] - own)
                print('      G2^%s value %s ; w*(G2-own) value %s' % (k, H(G2[k].c[0]), H(dlt.c[0])))
                P[k].c[:, sel] = (cur + dlt).c
    Rs, Ws, info = PB.seed_jets(Ut, Vt, uj, N)
    print('   seed R_s %s  W_s %s  info %s' % (H(Rs.c[0]), H(Ws.c[0]), info))
    e = vj + (-0.5); e2 = e * e; e4 = e2 * e2
    print('   (v-1/2)^4 %s' % H(e4.c[0]))
    F = {'R': Rs + e4 * P['R'], 'W': Ws + e4 * P['W'], 'm': e4 * P['m'], 'n': e4 * P['n'], 's': e4 * P['s']}
    for k in PB.FIELDS:
        print('   F %s value %s ; P value %s' % (k, H(F[k].c[0]), H(P[k].c[0])))
    Rsq = mul(F['R'], F['R']); print('   R^2 value %s' % H(Rsq.c[0]))
    om = x * (-1.0) + 1.0; xp = x + 1.0
    Qh = (F['n'].c[0] * om * 2.0 + F['m'].c[0] * xp * (-1.0)) * (1.0 / 3.0)
    Ph = (F['m'].c[0] * xp * 2.0 + F['n'].c[0] * om * (-1.0)) * (1.0 / 3.0)
    print('   Q value %s ; P value %s ; exp(2Q) overflows in tmk.exp where the hull of 2Q passes 709.78' % (H(Qh), H(Ph)))
    return F
for c in [int(a) for a in sys.argv[3:]]:
    t0 = time.process_time()
    print('cell', c, cells[c].tolist())
    parts(bg, cells[c:c + 1])
    print('   %.1f CPU-s' % (time.process_time() - t0), flush=True)
