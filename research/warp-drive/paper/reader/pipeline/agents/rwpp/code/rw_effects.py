"""R-WPP: the two effects WPP's section 5.3 names, measured on the grid rectangles of one case (no SLAB-G run).
(1) the reading between nodes: at the centre of each (u, v) grid rectangle and each x node, a_o formed from the
    bilinearly interpolated inputs (WPP over the FLOAT base) against the interpolated a_o (SLAB-G's stub);
(2) the cell bound: a_o formed at the componentwise maximum of the inputs over the rectangle's four corners (WPP's upper
    end on a base cell, whose bilinear maximum is at a corner) against the maximum of a_o over the four corners (the
    stub's exact cell maximum).  FLOAT in, FLOAT out: a measurement of the readings, not a bound.
usage: python3 rw_effects.py WPPDUMP.npz SGDUMP.npz"""
import sys, json
import numpy as np
import wpp as W
import wpp_validate as WV
sys.path.insert(0, 'lib')
import sg_validate as V


def main(wfn, sfn):
    Dw = WV.load(wfn); Ds = V.load(sfn)
    c = WV.CASES[WV.case_of(wfn)]
    st = V.setup(Ds); sh = st['sh']
    assert np.array_equal(np.asarray(Dw['e_ao'], float).ravel(), np.asarray(Ds['e_ao'], float).ravel())
    A = {}
    R = lambda a: np.asarray(np.broadcast_to(np.asarray(a, float).reshape(-1) if np.size(a) > 1 else float(a), (int(np.prod(sh)),)), float).reshape(sh)
    for a in range(1, 5):
        A['Lk%d' % a] = R(Dw['Lk%d' % a])
    for a in range(5):
        A['LR%d' % a] = R(Dw['LR%d' % a])
    for m in range(4):
        A['H%d' % m] = R(Dw['Q11_%d' % m])
    for k, v in WV.inputs_E(Dw, c).items():
        A[k] = R(v)
    corners = lambda X: (X[:-1, :-1], X[1:, :-1], X[:-1, 1:], X[1:, 1:])
    cen = {k: 0.25 * sum(corners(v)) for k, v in A.items()}
    hi = {k: np.maximum.reduce(corners(v)) for k, v in A.items()}
    wp = W.WPPProvider.__new__(W.WPPProvider)
    wp.N = 4; wp.sb, wp.mu, wp.theta = c['sb'], c['mu'], float(c['theta']); wp.zeroth = W.ZEROTH_DIRECT
    oc = wp._forms(lambda k: cen[k].reshape(-1), lean=True)
    oh = wp._forms(lambda k: hi[k].reshape(-1), lean=True)
    on = wp._forms(lambda k: A[k].reshape(-1), lean=True)
    out = dict(case=c['name'], grid=list(sh), rectangles_x_nodes=int(cen['Lk1'].size))
    for nm in ('ao', 'ai'):
        node = on[nm].mid.reshape(sh)
        stub_c = 0.25 * sum(corners(node)).reshape(-1)
        wpp_c = oc[nm].mid
        r1 = wpp_c / stub_c - 1
        stub_max = np.maximum.reduce(corners(node)).reshape(-1)
        r2 = oh[nm].mid / stub_max - 1
        out[nm] = dict(node_vs_eval_maxrel=float(np.max(np.abs(node.reshape(-1) / np.asarray(Dw['e_' + nm], float).reshape(-1) - 1))),
                       centre_wpp_minus_stub=dict(frac_below=float(np.mean(r1 < 0)), below_1e3=float(np.mean(r1 < -1e-3)), above_1e3=float(np.mean(r1 > 1e-3)), mean=float(r1.mean()), min=float(r1.min()), median=float(np.median(r1)), max=float(r1.max())),
                       cellbound_wpp_over_stubmax=dict(frac_above=float(np.mean(r2 > 1e-12)), min=float(r2.min()), median=float(np.median(r2)), p90=float(np.quantile(r2, 0.9)), max=float(r2.max())))
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
