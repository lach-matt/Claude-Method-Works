"""Apply a patch list to a copy of the chapters (in place, in the copy) and report.
Usage: python3 -I applycheck.py COPYDIR PATCHES.json [PATCHES2.json ...]
Each old must occur exactly once in the copy at the time it is applied; patches are applied in order."""
import json, os, sys
d = sys.argv[1]
bad = 0
for pf in sys.argv[2:]:
    for p in json.load(open(pf, encoding='utf-8')):
        fn = os.path.join(d, 'chapters', p['file'].split('chapters/')[-1])
        t = open(fn, encoding='utf-8').read()
        n = t.count(p['old'])
        if n != 1:
            print('BAD', p['id'], 'occurrences', n); bad += 1; continue
        t2 = t.replace(p['old'], p['new'])
        open(fn, 'w', encoding='utf-8').write(t2)
        print('applied', p['id'], p['file'])
print('bad', bad)
sys.exit(1 if bad else 0)
