# R-PREFLIGHT: independent reading of a record: rule row, and from 'pfront' (or rule_th) the largest rho/10 with f/10 >= a floor.
import json, sys, math
fl2 = lambda v: math.floor(v * 100 + 1e-9) / 100
def load(fn):
    d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']
    pts = [(p[0] - 1, p[1] - 1) + tuple(p[2:]) for p in e['pfront']] if 'pfront' in e else \
          [(v[1] - 1, v[2] - 1, v[5], v[7], v[9], v[11], v[22], v[13]) for k, v in e['rule_th'].items() if k.startswith('1|-|')]
    return e, r, pts, ('pfront' in e)
def best(pts, floor, shift=0.0):
    c = [p for p in pts if p[0] + shift >= floor - 1e-12]
    return max(c, key=lambda p: p[1]) if c else None
if __name__ == '__main__':
    shift = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    fn = sys.argv[1]; e, r, pts, pf = load(fn)
    rf, rr = r[1] - 1 + shift, r[2] - 1
    F = fl2(rf)
    print('%s%s: rule f/10 %.5f rho/10 %.5f [%.2f / %.2f] th %g sb %g spl %g x %g | %d pts (%s)' % (fn.split('/')[-1], ' shifted %+.5f' % shift if shift else '', rf, rr, fl2(rf), fl2(rr), r[5], r[9], r[11], r[22], len(pts), 'pfront' if pf else 'rule_th'))
    for k, lab in ((0, 'same-floor'), (1, 'next-floor'), (5, '-0.05'), (10, '-0.10'), (50, '-0.50')):
        b = best(pts, F - k / 100, shift)
        if b: print('   %-10s f>=%.2f: f/10 %.5f rho/10 %.5f [%.2f / %.2f]  %s' % (lab, F - k / 100, b[0] + shift, b[1], fl2(b[0] + shift), fl2(b[1]), ' '.join('%g' % y for y in b[2:])))
