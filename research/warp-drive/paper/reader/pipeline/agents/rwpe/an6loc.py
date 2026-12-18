"""R-WPE check 6: where R1's failing points between nodes sit relative to R1's tau-knots (FLOAT).  Reads an6's lattice again
(lin model, R1 tau-rates) to classify each failing point by the a_i knots bracketing its tau2 and the a_o knots bracketing tau1."""
import sys, json, numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m')
from wpelib import load
for case in ['1A', '2A', '1S', '2S']:
    Z = load(case); uu, vv = Z['uu'], Z['vv']; kap = float(Z['KAP'][0])
    r1 = np.load('%s/rwpe/w/r1/phi_%s_t.npz' % (S, case))
    kk = int(np.argmin(np.abs(r1['pairs'][:, 0] - Z['t1']) + np.abs(r1['pairs'][:, 1] - Z['t2'])))
    ao, ai = r1['tao_%d' % kk], r1['tai_%d' % kk]
    lmin_i = np.zeros(len(vv), bool); lmin_i[1:-1] = (ai[1:-1] < ai[:-2]) & (ai[1:-1] < ai[2:])
    lmin_o = np.zeros(len(uu), bool); lmin_o[1:-1] = (ao[1:-1] < ao[:-2]) & (ao[1:-1] < ao[2:])
    ev_i = Z['a_i']; elmin = np.zeros(len(vv), bool); elmin[1:-1] = (ev_i[1:-1] < ev_i[:-2]) & (ev_i[1:-1] < ev_i[2:])
    # depth of each local-minimum knot below the chord of its neighbours
    dip = np.zeros(len(vv))
    for k in range(1, len(vv) - 1):
        w = (vv[k] - vv[k - 1]) / (vv[k + 1] - vv[k - 1]); dip[k] = (ai[k - 1] + w * (ai[k + 1] - ai[k - 1]) - ai[k]) / ai[k]
    J = json.load(open('%s/rwpe/an6_%s_t_sub4.json' % (S, case)))
    top = J['models']['lin/tau']['top'][0]
    u, v = top['u'], top['v']; t1 = u + kap * (v - 0.5); t2 = v + kap * (u + 10)
    k = int(np.searchsorted(vv, t2) - 1)
    near = k if abs(t2 - vv[k]) < abs(t2 - vv[k + 1]) else k + 1
    print('%s top (%.4f, %.4f) lam %.5f on u node %s; tau2 %.4f in knots [%.3f, %.3f] (R1 a_i %.3f, %.3f); nearest knot %.3f a_i %.3f, neighbours %.3f / %.3f, local min %s, dip below neighbours chord %.0f%%' % (
        case, u, v, top['lam'], top['on_u_node'], t2, vv[k], vv[k + 1], ai[k], ai[k + 1], vv[near], ai[near], ai[near - 1], ai[near + 1], lmin_i[near], 100 * dip[near]))
    print('    R1 a_i: %d of %d interior knots are strict local minima (evaluator a_i: %d); R1 a_o: %d (of %d); largest dips %s' % (
        lmin_i.sum(), len(vv) - 2, elmin.sum(), lmin_o.sum(), len(uu) - 2, ['%.3f:%.0f%%' % (vv[q], 100 * dip[q]) for q in np.argsort(dip)[::-1][:4]]))
    print('    tau1 %.4f vs u* %s and last u node %.4f' % (t1, float(Z['ust'][0]), uu[-1]))
