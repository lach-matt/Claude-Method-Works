"""S-APP (computed): the four cases of G0b section 6 (targets f with margin 10, mu at the M_w optimum, G0b's level-3
log10 F^2 for the phi allocation) on candidate element layouts, plus the generic f grid; conservative rounding rule.
usage: cases.py case layout   (case in s1D, s2D, s1A, s2A; layout like 3_3)"""
import sys, json, math
import model as M
CASES = {  # f target, mu, umax, G0b L3 at that mu, run file, rates prefix
    's1D': (10 ** -21.9, 1e-4, -1.1, 18.37, 'd1_M24_264.npz', 'rates_'),
    's2D': (10 ** -19.1, 1e-3, -1.1, 15.58, 'd2_M24_264.npz', 'rates_s2_'),
    's1A': (10 ** -16.5, 1e-3, -2.0, 10.07, 'd1_M24_264.npz', 'rates_'),
    's2A': (10 ** -15.6, 1e-3, -2.0, 8.06, 'd2_M24_264.npz', 'rates_s2_'),
}
if __name__ == "__main__":
    case, lay = sys.argv[1], sys.argv[2]
    f0, mu, umax, L3, run, pre = CASES[case]
    rj = '%s%s_%s.json' % (pre, lay, '-1.1' if umax == -1.1 else '-2')
    out = {}
    for alloc in (False, True):
        r = M.run(rj, mu, umax, 'meas', 'cons', alloc, targets=(f0, 1e-15, 1e-20, 1e-25, 1e-30), L3=L3, runfile=run)
        for f, d in r.items():
            ch, pg = M.pages(d['entries'], d['digits'], 79 * 121)
            key = '%s %s alloc=%d f=%.1e' % (case, lay, alloc, f)
            out[key] = dict(entries=d['entries'], digits=d['digits'], maxdeg=d['maxdeg'], chars=ch, pages79=pg,
                            pages46=ch / (46 * 119), per=[[e[0], e[1], e[2], e[3]] for e in d['per']])
            print('%-32s entries %9d digits %11.0f (%.1f/entry) maxdeg %s pages %6.0f (79x121) %6.0f (46x119)'
                  % (key, d['entries'], d['digits'], d['digits'] / max(1, d['entries']), d['maxdeg'], pg, ch / (46 * 119)), flush=True)
    json.dump(out, open('case_%s_%s.json' % (case, lay), 'w'), indent=1)
