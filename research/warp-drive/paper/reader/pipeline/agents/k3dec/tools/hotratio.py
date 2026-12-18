#!/usr/bin/env python3
"""K3-DEC: does scenario Bhigh's scaling hold?  Bhigh takes the K3 table of the cover's argmax leaf (L0/1791) and scales it
by 21,332.03/6,788.56 at every (theta, s_b) of the rule rows.  Under 'thr' the leaf that carries K3 at DONE is a blend-strip
descendant, not L0/1791.  This compares, from the stored letters (census.npz), the ratio k3(theta, s_b)/k3(11/16, 1e-4) of
L0/1791 with the same ratio over the hot level-0 leaves (the strip cells whose descendants carry K3 under 'thr'), by
element and over the hot leaves nearest the threshold.  A child's letters are min(own, parent), so the ratio at DONE is
the descendant's, which this does not see; the hot parents are the evidence there is.
Labels: per-cell k3 values are upper ends proved about p1A's background; the ratios are computed; their use for the
descendants is ESTIMATED."""
import sys, json
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/wpdp/code/eng'); sys.dont_write_bytecode = True
import numpy as np
import k3b as KB
from fractions import Fraction
Z = np.load(S + '/k3dec/census.npz')
THR = 21332.03333333333
k3run = Z['k3']; leaf = Z['leaf']; may = Z['may']; e = Z['elem']; let = Z['let']; ids = Z['id']; lev = Z['lev']
hot = leaf & may & (k3run >= THR)
i1791 = int(np.where((lev == 0) & (ids == 1791))[0][0])
mu = KB.dec('1e-5')
a = (let[:, 0], let[:, 1], let[:, 2], [let[:, 3 + i] for i in range(4)], [let[:, 7 + i] for i in range(3)])
def k3at(th, sb):
    nu = mu.pow(float(Fraction(th)))
    with np.errstate(invalid='ignore', over='ignore'):
        k = np.asarray(KB.k3(*a, KB.dec(sb), nu)[0], float)
    k[~np.isfinite(k)] = np.inf
    return k
base = k3at('11/16', '1e-4')
near = hot & (base < 10 * THR)          # hot leaves within a factor 10 of the threshold
out = {}
print('theta  s_b    | L0/1791 ratio | hot leaves ratio: median [min, max] (n) | hot < 10 thr: median [min, max] (n) | by element (median)')
for th in ('5/8', '11/16', '3/4'):
    for sb in ('3e-4', '1e-4'):
        k = k3at(th, sb); r = k / base
        rh = r[hot]; rn = r[near]
        pe = {}
        for el in ((1, 1), (1, 2), (2, 1), (2, 2)):
            m = hot & (e[:, 0] == el[0]) & (e[:, 1] == el[1])
            if m.any(): pe['%d%d' % el] = round(float(np.median(r[m])), 4)
        key = '%s|%s' % (th, sb)
        out[key] = dict(r1791=float(r[i1791]), hot_med=float(np.median(rh)), hot_min=float(rh.min()), hot_max=float(rh.max()),
                        n_hot=int(hot.sum()), near_med=float(np.median(rn)) if len(rn) else None,
                        near_min=float(rn.min()) if len(rn) else None, near_max=float(rn.max()) if len(rn) else None,
                        n_near=int(near.sum()), per_elem=pe)
        print('%-6s %-6s | %.4f | %.4f [%.4f, %.4f] (%d) | %s | %s' % (
            th, sb, r[i1791], np.median(rh), rh.min(), rh.max(), len(rh),
            ('%.4f [%.4f, %.4f] (%d)' % (np.median(rn), rn.min(), rn.max(), len(rn))) if len(rn) else '-', pe))
json.dump(out, open(S + '/k3dec/hotratio.json', 'w'), indent=1)
