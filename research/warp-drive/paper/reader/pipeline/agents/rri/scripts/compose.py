import json, sys
S = sys.argv[1]
order = sys.argv[2].split(',')
t41 = sys.argv[3]  # 'cur' or 'A'
ch = open(S + '/rri/tree/chapters/33-s14-constraint-damping.md', encoding='utf-8').read()
pri = json.load(open(S + '/rri/blocks.json'))
pg = json.load(open(S + '/rri/pg24b.json'))
g1 = json.load(open(S + '/rri/pg1.json'))
log = []
def rep(txt, old, new, name):
    n = txt.count(old)
    if n != 1:
        raise SystemExit('FAIL %s: old text occurs %d times' % (name, n))
    p = txt.find(old)
    if name.startswith('P-RI') and (not (p == 0 or txt[p-1] == '\n') or txt[p+len(old)] != '\n'):
        raise SystemExit('FAIL %s: not whole lines' % name)
    return txt.replace(old, new)
def ins_before(txt, anchor, para, name):
    key = '\n' + anchor + '\n'
    n = txt.count(key)
    if n != 1:
        raise SystemExit('FAIL %s: anchor occurs %d times' % (name, n))
    return txt.replace(key, '\n' + para + '\n\n' + anchor + '\n')
def apply_pri(txt):
    txt = rep(txt, pri[1], pri[2], 'P-RI-1')
    txt = rep(txt, pri[3], pri[4], 'P-RI-2')
    return txt
def apply_pg24b(txt):
    for s in pg:
        b = s['blocks']
        if s['name'] == 'T41':
            old, new = (b[0], b[1]) if t41 == 'cur' else (b[2], b[3])
        else:
            old, new = b[0], b[1]
        txt = rep(txt, old, new, s['name'])
    return txt
def apply_g1(txt):
    t34new = [s for s in pg if s['name'] == 'T34'][0]['blocks'][1]
    for it in g1['items']:
        b = it['blocks']; n = it['name']
        if n == 'C33-3':
            txt = rep(txt, b[0] + '\n', '', n)  # delete with the following blank line
        elif n == 'C33-4':
            txt = ins_before(txt, b[0], g1['sec'], n)
        elif n == 'C33-20':
            anchor = b[1] if ('\n' + b[1] + '\n') in txt else t34new.split('\n')[0]
            txt = ins_before(txt, anchor, b[0], n)
        else:
            txt = rep(txt, b[0], b[1], n)
    return txt
f = {'pri': apply_pri, 'pg24b': apply_pg24b, 'g1': apply_g1}
for o in order:
    ch = f[o](ch)
    print('applied', o)
if 'pri' in order: assert ch.count(pri[4]) == 1 and ch.count(pri[2]) == 1
open(sys.argv[4], 'w', encoding='utf-8').write(ch)
print('ok; P-RI new texts present once')
