#!/usr/bin/env python3
"""WP-DN1: tangential derivatives of xi' on N1 from b6's samples (estimated, floating point).
xi' is b6's solution of eq:tl5-wg-transport (frame components, every 0.1 in v, at the production's x-nodes).
- d_x xi': the degree-(n-1) Chebyshev interpolant through the n first-kind nodes, differentiated, maximum over a fine
  x-grid; and the frame derivative (2 sqrt(1-x^2)/r_s) |d_x xi'| (|d_x| = e^{g1/2} >= r_s/(2 sqrt(1-x^2)) on N1, up to
  the factor e^{-(P+Q)} = 1 + O(1e-3)). With n = 17 nodes against g-hat's x-degree 184 this under-reads: also printed
  are Bernstein's interior factor Me/sqrt(1-x^2) and Markov's Me^2 applied to max |xi'| (upper estimates).
- d_v xi': divided differences of the samples (step 0.1) and the transport bound |M||xi'| + e^{2W}|Ups| <= ... is
  left to b6's Y1 (the source term) -- printed here only from the samples.
Usage: xi_tan.py --b6 out/b6_s1A.json --Me 184 --out out/xi_tan_s1A.json"""
import argparse, json, hashlib
import numpy as np
from numpy.polynomial import chebyshev as C


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--b6', required=True)
    ap.add_argument('--Me', type=int, default=184)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    d = json.load(open(a.b6))
    px = sorted(d['per_x'], key=lambda r: r['x'])
    xs = np.array([r['x'] for r in px])
    vs = [s[0] for s in px[0]['xi_samples']]
    rs = 10.247560390
    xf = np.cos(np.linspace(0, np.pi, 2001))
    out = {'input': {'b6': a.b6, 'b6_md5': hashlib.md5(open(a.b6, 'rb').read()).hexdigest(),
                     'code_md5': hashlib.md5(open(__file__, 'rb').read()).hexdigest(), 'nx': len(xs), 'Me': a.Me},
           'per_v': []}
    dxmax = dxfmax = ximax = dvmax = 0.0
    prev = None
    for iv, v in enumerate(vs):
        Y = np.array([[float(c) for c in r['xi_samples'][iv][1]] for r in px])    # nx x 5
        nrm = np.sqrt((Y ** 2).sum(1))
        ximax = max(ximax, nrm.max())
        dmax = dfmax = 0.0
        for j in range(Y.shape[1]):
            if not np.any(Y[:, j]):
                continue
            c = C.chebfit(xs, Y[:, j], len(xs) - 1)
            dy = C.chebval(xf, C.chebder(c))
            dmax = max(dmax, np.abs(dy).max())
            dfmax = max(dfmax, (np.abs(dy) * 2 * np.sqrt(1 - xf ** 2) / rs).max())
        dvm = 0.0
        if prev is not None:
            dvm = (np.sqrt(((Y - prev[1]) ** 2).sum(1)) / (v - prev[0])).max()
        prev = (v, Y)
        dxmax, dxfmax, dvmax = max(dxmax, dmax), max(dxfmax, dfmax), max(dvmax, dvm)
        out['per_v'].append({'v': v, 'xi_max': float(nrm.max()), 'dx_interp': float(dmax), 'dx_frame_interp': float(dfmax),
                             'dv_divdiff': float(dvm)})
    out['max'] = {'xi_samples': ximax, 'dx_interp': dxmax, 'dx_frame_interp': dxfmax, 'dv_divdiff': dvmax,
                  'dx_frame_bernstein_interior_upper_est': ximax * a.Me * 2 / rs,
                  'dx_markov_upper_est': ximax * a.Me ** 2}
    json.dump(out, open(a.out, 'w'), indent=1)
    print(json.dumps(out['max'], indent=1))


if __name__ == '__main__':
    main()
