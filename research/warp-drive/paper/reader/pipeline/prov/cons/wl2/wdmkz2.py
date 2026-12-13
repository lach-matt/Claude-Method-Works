"""W-L2 lever (b): zeta1 made from the order-2 enclosures in use.  At every evaluator node inside D^kappa (wdnodes.py's
12,150 degenerate chart boxes), the proved code's own first-order ingredients (face_terms on the point) with frak z' and
r_sharp lowered to the O2 'cov' enclosure of the source cell that contains the point (o2_contain, the values the cover
cells carry), the letters of the leaf (its s1 and x R22), and the n = 7 bracket's pointwise minimiser of
(u + 6 |D d_gam|) X + min(b_o, b_Pi)/u, u = (min(b_o, b_Pi)/X)^1/2 (wdnm.u1_of 'opt' with these ingredients); zeta1 =
u over PORT-B's rule at the node, clipped to [1/8, 8], filled outside D^kappa along v as wdzeta.make_zeta1 does.
Every number here is a FLOAT choice: any positive continuous zeta1 is admissible (u1 = zeta1 x PORT-B's rule is a
positive continuous function), and the proved code encloses its range on each cell.
usage: wdmkz2.py LEAF OUTNAME   (LEAF wpf | rc7cr | wpe)"""
import os, sys, json, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'pb'))
import numpy as np
import wpfrun as WR, wdproved as WP, wdzeta as WZ
import wdself4 as S4

leaf, outn = sys.argv[1], sys.argv[2]
c0 = time.process_time()
E = S4.load(dict(S4.SW0, SEL1='same', LEAF=leaf))
N = np.load(os.path.join(WR.OUT, 'wdnodes_s1_A_base.npz'))
pts = np.asarray(N['pts'], float); sel = np.asarray(N['sel'])
P = pts[sel]
Ip = E.face_terms(P)
v = WP.o2_contain(*E.o2src, P)
zp0, rs0 = Ip['zp'].copy(), Ip['rs'].copy()
Ip['zp'] = np.minimum(Ip['zp'], v['zp']); Ip['rs'] = np.minimum(Ip['rs'], v['rsharp'])
hit = np.isfinite(v['zp'])
e1, e7 = E._ells(Ip)
kL = Ip['kdirL']; mu = E.mu_up
J = dict(iR3=Ip['iR3'], Ddg=Ip['Ddg'], dgam=Ip['dgam'], varpi=Ip['varpi'], kdir=kL[0], k2p=Ip['k2p'][0], k2j=Ip['k2j'])
lD, lJ, lDd, lJd = e7
X = (np.sqrt(mu * J['k2p']) + np.sqrt(J['varpi'] * J['k2j'])) ** 2
lJp = lJ + np.sqrt(2 * J['varpi']); lJdp = lJd + J['dgam'] * np.sqrt(2 * J['varpi'])
bo = J['dgam'] ** 2 * (lD * np.sqrt(J['k2p']) + lJp * np.sqrt(J['k2j'])) ** 2
bP = (np.sqrt(J['kdir']) + lDd * np.sqrt(J['k2p']) + lJdp * np.sqrt(J['k2j'])) ** 2
uopt = np.sqrt(np.minimum(bo, bP) / X)
E.zeta1 = None
pu, pui = WR.EntryAleph._u1(E, Ip, kL, E.su2)
upb = np.sqrt(pu / pui)
r_in = np.clip(uopt / upb, 0.125, 8.0)
Z1 = WZ.Zeta.load(os.path.join(WR.OUT, 'zeta1_ev_lJ.npz'))
sh = (len(Z1.gu), len(Z1.gv), len(Z1.gx))
r = np.full(int(np.prod(sh)), np.nan); r[sel] = r_in; r = r.reshape(sh)
for a in range(sh[0]):
    for c in range(sh[2]):
        col = r[a, :, c]
        ok = np.nonzero(np.isfinite(col))[0]
        if len(ok) == 0:
            col[:] = 1.0
        else:
            for b in range(len(col)):
                if not np.isfinite(col[b]):
                    col[b] = col[ok[np.argmin(np.abs(ok - b))]]
Z = WZ.Zeta(Z1.gu, Z1.gv, Z1.gx, r, 'zeta1 o2 %s' % leaf)
Z.save(os.path.join(WR.OUT, outn), leaf=leaf, clip=(0.125, 8.0), ratio_quantiles=np.quantile(r, [0, .1, .5, .9, 1]).tolist())
ins = np.zeros(int(np.prod(sh)), bool); ins[sel] = True
res = dict(leaf=leaf, nodes=int(len(sel)), o2_hit=int(hit.sum()),
           zp_median_dec=float(np.median(np.log10(Ip['zp'][hit] / zp0[hit]))), rs_median_dec=float(np.median(np.log10(Ip['rs'][hit] / rs0[hit]))),
           ratio_quantiles=np.quantile(r_in, [0, .1, .5, .9, 1]).tolist(),
           vs_ev_lJ_quantiles=np.quantile(r.ravel()[ins] / Z1.Z.ravel()[ins], [0, .1, .5, .9, 1]).tolist(),
           cpu_s=time.process_time() - c0, VmHWM_MB=WR.vmhwm_mb(), out=outn)
print(json.dumps(res), flush=True)
