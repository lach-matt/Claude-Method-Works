"""Apply the other readers' patch sets to copies of the four chapters, then W-NS04's, and check
that each W-NS04 old string occurs exactly once at its turn, that no resulting line of a W-NS04 patch
exceeds 120 characters, and that no wrapped line starts with a forbidden character.
Reads the chapters; writes nothing. Run with python3 -I."""
import json, re, sys, os
FR = '/tmp/claude-0/s/973586964190/scratchpad/fullread/'
CH = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/'
mine = json.load(open(FR + 'W-NS04/patches.json'))
files = sorted(set(p['file'] for p in mine))
OTHERS = ['C-C/patches.final.json', 'RR08/patches.final.json', 'RR10/patches.json', 'RR11/patches.final.json',
          'RR14/patches.final.json', 'N-S04/patches.final.json', 'RR39/patches.final.json', 'RR42/patches.final.json']
npass = nfail = 0
def check(ok, msg):
    global npass, nfail
    print(('PASS ' if ok else 'FAIL ') + msg)
    if ok: npass += 1
    else: nfail += 1
def run(order, patches):
    T = {f: open(CH + f).read() for f in files}
    skipped = []
    for fn in order:
        for p in json.load(open(FR + fn)):
            if p['file'] in T:
                if T[p['file']].count(p['old']) == 1: T[p['file']] = T[p['file']].replace(p['old'], p['new'])
                else: skipped.append((fn, p['id']))
    res = []
    for p in patches:
        c = T[p['file']].count(p['old'])
        res.append((p['id'], c))
        if c == 1:
            t = T[p['file']]; i = t.index(p['old'])
            a = t.rfind('\n', 0, i) + 1; b = t.find('\n', i + len(p['old'])); b = len(t) if b < 0 else b
            seg = t[a:i] + p['new'] + t[i + len(p['old']):b]
            res.append((p['id'] + ':maxlen', max(len(l) for l in seg.split('\n'))))
            prev = ''
            for l in p['new'].split('\n')[1:]:
                if l and not l.startswith('    ') and (l[0] in '|=-+*>' or re.match(r'\d+\.', l)):
                    if not l.startswith('*The second form.*'): res.append((p['id'] + ':badstart', l[:30]))
            T[p['file']] = t.replace(p['old'], p['new'])
    return skipped, res
for label, order in [('after C-C', OTHERS), ('after RR07 final', ['RR07/patches.final.json'] + OTHERS[1:])]:
    skipped, res = run(order, mine)
    check(not skipped, f'{label}: every other patch applies once ({len(skipped)} skipped)')
    occ = [r for r in res if not r[0].endswith((':maxlen', ':badstart'))]
    check(all(c == 1 for _, c in occ), f'{label}: all {len(occ)} W-NS04 old strings occur exactly once')
    ml = max(c for k, c in res if k.endswith(':maxlen'))
    check(ml <= 120, f'{label}: longest line made by a W-NS04 patch is {ml} <= 120')
    check(not [r for r in res if r[0].endswith(':badstart')], f'{label}: no wrapped line starts with | = - + * > or N.')
# negative control: an old string that occurs twice must be caught
dup = dict(mine[0]); dup['old'] = 'prop:ii-a1-5-3'
_, res = run(OTHERS, [dup])
check(res[0][1] > 1, f'control: a non-unique old string is detected (occurs {res[0][1]} times)')
# negative control: a too-long line must be caught
lng = dict(mine[3]); lng['new'] = lng['old'] + ' ' + 'x' * 130
_, res = run(OTHERS, [lng])
check(dict(res).get(lng['id'] + ':maxlen', 0) > 120, 'control: a line over 120 characters is detected')
print(f'{npass} PASS, {nfail} FAIL')
sys.exit(1 if nfail else 0)
