import json, sys, os
root, pf = sys.argv[1], sys.argv[2]
for p in json.load(open(pf, encoding='utf-8')):
    fn = os.path.join(root, 'chapters', p['file'])
    t = open(fn, encoding='utf-8').read()
    n = t.count(p['old']); assert n == 1, (p['id'], n)
    t = t.replace(p['old'], p['new'])
    open(fn, 'w', encoding='utf-8').write(t)
    print('applied', p['id'])
