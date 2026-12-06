import json, sys, math
def row(fn):
    d = json.load(open(fn)); e = d[list(d)[0]]; r = e['rule']['1|-']; dd = [y for y in r if isinstance(y, dict)][0]
    return e, r, dd
if __name__ == '__main__':
    for fn in sys.argv[1:]:
        e, r, dd = row(fn)
        sf = 10 ** r[23] / (8 * math.sqrt(2)); sm = 10 ** r[24] if r[24] is not None else 0
        print(fn.split('/')[-1], 'f/10 %.5f rho/10 %.5f th %s sb %s spl %s x %s s1 %s | log10 S_F %.4f S_M %.4f share_M %.3f | closing r[12] %.4f | pft %s' % (
            r[1] - 1, r[2] - 1, r[5], r[9], r[11], r[22], r[13], math.log10(sf), math.log10(sm) if sm else float('nan'), sm / (sf + sm), r[12], {k: (round(v, 4) if isinstance(v, float) else v) for k, v in (dd.get('pft') or {}).items()}))
