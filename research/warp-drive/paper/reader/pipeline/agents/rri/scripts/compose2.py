import json, sys
S = sys.argv[1]; order = sys.argv[2].split(','); out = sys.argv[3]
ch = open(S + '/rri/now/chapters/33-s14-constraint-damping.md', encoding='utf-8').read()
pri = json.load(open(S + '/rri/blocks.json'))
pg = json.load(open(S + '/rri/pg24b_now.json'))
def rep(txt, old, new, name):
    n = txt.count(old)
    if n != 1: raise SystemExit('FAIL %s: %d occurrences' % (name, n))
    return txt.replace(old, new)
for o in order:
    if o == 'pri':
        ch = rep(ch, pri[1], pri[2], 'P-RI-1'); ch = rep(ch, pri[3], pri[4], 'P-RI-2')
    else:
        for s in pg:
            b = s['blocks']
            old, new = (b[2], b[3]) if s['name'] == 'T41' else (b[0], b[1])
            ch = rep(ch, old, new, s['name'])
    print('applied', o)
open(out, 'w', encoding='utf-8').write(ch)
