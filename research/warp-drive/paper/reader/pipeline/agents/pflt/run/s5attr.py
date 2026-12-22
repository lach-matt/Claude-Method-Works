# PREFLIGHT item 5: per-quantity attribution at a run's rule row (deduced from levelM_pf5.py 2700-2775): with the closing
# binding (r[12] < 0), f = log split + log(0.1/Kc) - log(S_F + S_M) - log conv_s, so S_F and S_M move f through their sum;
# rho = min(rt1, rt2, rt3): rt1 carries eps through eMc*eta0 against cr*cvr, rt2 carries r_M^rho, eta0 carries r_M^0.
# The pft deltas compare the slab value with the node trapezoid AT THE SAME ROW, so each quantity's share is exact there.
import json, math, sys
def rr(fn):
    d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']; dd = [y for y in r if isinstance(y, dict)][0]
    return r, dd.get('pft') or {}
for fn in sys.argv[1:]:
    r, p = rr(fn)
    sf = 10 ** r[23] / (8 * math.sqrt(2)); sm = 10 ** r[24] if r[24] is not None else 0.0
    sf0 = sf / 10 ** p.get('dSF', 0); sm0 = sm / 10 ** p.get('dSM', 0)
    l = lambda a, b: math.log10(a + b)
    dF = -(l(sf, sm0) - l(sf0, sm0)); dM = -(l(sf0, sm) - l(sf0, sm0)); dT = -(l(sf, sm) - l(sf0, sm0))
    print('%-34s closing %s by rt%d | f: S_F %+.4f S_M %+.4f both %+.4f (S_M share %.2f) | rt1 %.3f rt2 %.3f rt3 %.3f | cvr %.2f eMc*eta0 %.2f | dSF %+.3f dSM %+.3f drMr %+.3f drM0 %+.3f deMc %+.3f' % (
        fn.split('/')[-1][7:-5], 'binds' if r[12] < 0 else 'slack %.3f' % r[12], r[3] + 1, dF, dM, dT, sm / (sf + sm), r[15], r[16], r[17], r[18], r[19],
        p.get('dSF', 0), p.get('dSM', 0), p.get('drMr', 0), p.get('drM0', 0), p.get('deMc', 0)))
