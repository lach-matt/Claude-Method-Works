"""Applies RR12/patches.final.json and W-RR12/patches.json, in that order, to a copy of the chapters and reports
whether each old string occurs exactly once at its turn (so that the two sets do not overlap)."""
import json, os, sys
root = sys.argv[1]
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
sets = [os.path.join(S, 'RR12/patches.final.json'), os.path.join(S, 'W-RR12/patches.json')]
bad = 0
for f in sets:
    for p in json.load(open(f, encoding='utf-8')):
        fn = os.path.join(root, 'chapters', p['file'])
        t = open(fn, encoding='utf-8').read()
        n = t.count(p['old'])
        print(p['id'], 'occ', n)
        if n != 1:
            bad += 1
            continue
        t = t.replace(p['old'], p['new'])
        open(fn, 'w', encoding='utf-8').write(t)
print('bad', bad)
