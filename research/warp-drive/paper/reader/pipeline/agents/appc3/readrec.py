import json, sys, glob, os
d = sys.argv[1]
for fn in sorted(glob.glob(os.path.join(d, 'levelV_*_4_*.json'))):
    r = json.load(open(fn)); k = list(r)[0]; R = r[k]
    env = R.get('env') or {}
    keys = [x for x in R.keys()]
    ru = R['rule']['1|-']
    def find(o, name, path=''):
        out = []
        if isinstance(o, dict):
            for kk, v in o.items():
                if name in str(kk).lower(): out.append((path + '/' + str(kk), v if not isinstance(v, (dict, list)) or len(str(v)) < 300 else '...'))
                out += find(v, name, path + '/' + str(kk))
        elif isinstance(o, list):
            for i, v in enumerate(o[:60]):
                out += find(v, name, path + '[%d]' % i)
        return out
    print('==', os.path.basename(fn), 'key', k)
    print('  top keys', keys[:20])
    print('  f %.5f rho %.5f mu %g' % (ru[1], ru[2], ru[10]))
    for p, v in find(R, 'cstar') + find(R, 'ycon') + find(R, 'shycon'):
        print('  ', p, v)
