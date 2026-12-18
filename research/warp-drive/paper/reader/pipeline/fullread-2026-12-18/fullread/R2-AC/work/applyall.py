import json, sys, os
root = sys.argv[1]; F = '83-localised-data.md'
fn = os.path.join(root, 'chapters', F); t = open(fn, encoding='utf-8').read()
files = sys.argv[2:]
for pf in files:
    for p in json.load(open(pf, encoding='utf-8')):
        if not p['file'].endswith(F): continue
        n = t.count(p['old'])
        if n != 1: print('SKIP', pf, p['id'], 'occ', n); continue
        t = t.replace(p['old'], p['new'])
open(fn, 'w', encoding='utf-8').write(t); print('done')
