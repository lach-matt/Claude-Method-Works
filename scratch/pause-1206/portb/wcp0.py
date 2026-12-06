"""PORT-B: the weighted sup mu^-2 e^(phi_sup/2) X over the query cells of portrun (X = C_P^0 old/new, the entry old/new),
with bnbW3's weight (FLOAT placeholder rates); a relative measure of what Pi1 moves in builder A's W."""
import json, numpy as np
import face as FC, phi as PH, bnbW3 as BW
U53 = 2.0 ** -53
MU = {(1, 'A'): 1e-5, (2, 'A'): 3e-5, (1, 'S'): 1e-6, (2, 'S'): 3e-6}
out = {}
for (s, d), mu in MU.items():
    z = np.load('portrun_s%d_%s_cells.npz' % (s, d)); dom = FC.Domain(d)
    uu, ao, vv, ai, rr = BW.g0c_rates(s, dom.ustar, mu)
    wt = PH.Weight(PH.PLRate(uu, ao, -10.0), PH.PLRate(vv, ai, 0.5), dom.ustar if d == 'A' else -1.1, 3.5)
    if d == 'S': wt.us = PH._fr(dom.US_HI)
    tr = FC.tau_ranges(z['boxes']); w = 1.0 / (mu * mu) * (1 + 6 * U53) * np.exp(0.5 * wt.sup_arr(tr[1], tr[3])) * (1 + 8 * U53)
    r = {k: float(np.max(w * z[k])) for k in ('CP0_old', 'CP0_Pi1', 'CSf', 'CSf3', 'CSh_g1', 'CSh3_g1', 'entry_old', 'entry_Pi1L')}
    r['CP0_move'] = r['CP0_Pi1'] / r['CP0_old'] - 1
    out['%d%s' % (s, d)] = r
    print(s, d, json.dumps(r))
json.dump(out, open('wcp0.json', 'w'), indent=1)
