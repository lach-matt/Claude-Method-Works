"""RIG-S3: where the gap of a W_P0 run comes from, at its final argmax cell and point (float diagnostics only).
usage: diagP0.py RESULT.json [extra probe density]"""
import sys, json, math, numpy as np
import cells as CL, tmk as TK, face as FC, entry_p0 as EP, phi as PH
import bnbW as BW
R = json.load(open(sys.argv[1]))
TK.set_order(R['K'])
bg = CL.Background(R['seed']); dom = FC.Domain(R['dom'])
FG = tuple(R['face_grid'])
st = R['entry_status']
rule = 'A' if 'rule A' in st else ('B' if 'rule B' in st else 'C')
Z0 = float(st.split('Z0 = ')[1].split(')')[0]) if 'Z0 = ' in st else None
y0h = float(st.split('y0h = ')[1].split(' mu')[0])
sflat = {('A', 1e-05): 1e-4, ('S', 3e-06): 3e-4, ('S', 1e-06): 3e-4, ('A', 3e-05): 1e-4}[(R['dom'], R['mu'])]
E = EP.EntryP0(bg, dom, FG, R['seed'], repr(R['mu']), sflat, rule=rule, Z0=Z0, y0h_frac=y0h, log=lambda *a: None)
lv = R['levels'][-1]; box = np.array(lv['argmax_box'])
tr = FC.tau_ranges(box[None])
up = E.upper(box[None], tr)[0]
pt, tl, th = BW.point_in_set(box, dom)
lo = E.lower_point(pt, tl, th)
Q = E.cellbounds(box[None])
pcs = E._pieces(tr[0][0], tr[1][0], tr[2][0], tr[3][0])
print('argmax box', box.tolist(), 'pieces', pcs)
print('entry upper %.6e lower %.6e ratio %.4f' % (up, lo, up / lo))
for (k, j) in pcs:
    c = int(E.SEL[k, j]); a1, a2 = E.cands[c]
    w = EP.CS.form_v0w0(Q, a1, a2)
    P = np.array([[[pt[0], pt[0]], [pt[1], pt[1]], [pt[2], pt[2]]]]); Qp = E.cellbounds(P, tier=True)
    wp = EP.CS.form_v0w0(Qp, a1, a2)
    Qr = FC.face_probe_cells(tl[0], th[0], tl[1]); Qq = E.cellbounds(Qr, tier=True); v0l = EP.CS.form_v0w0(Qq, a1, a2)[2]
    pf = float((v0l ** 2 * Qq['If_lo']).max()); ph = float((v0l ** 2 * Qq['Ih_lo']).max())
    print('piece (%d,%d) form %d: w0^4 cell up %.5g, at p lo %.5g (ratio %.4f); FT f %.5g h %.5g vs probes f %.5g h %.5g '
          '(ratios %.4f %.4f); %d probes' % (k, j, c, w[1][0] ** 2, wp[3][0] ** 2, w[1][0] ** 2 / wp[3][0] ** 2,
          E.FTf[c, k, j], E.FTh[c, k, j], pf, ph, E.FTf[c, k, j] / pf, E.FTh[c, k, j] / ph, len(Qr)))
