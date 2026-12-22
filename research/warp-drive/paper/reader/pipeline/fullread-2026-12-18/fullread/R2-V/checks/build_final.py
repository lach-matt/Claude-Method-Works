"""R2-V, unit RR48: build and check the final patch set and the cross-unit patches.

Reads the chapter and the referee's patches; writes nothing in the repository.
Writes RR48/patches.final.json and R2-V/xunit.json, and a report on stdout.
"""
import json, os, re, sys, hashlib

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
CH = os.path.join(P, 'chapters', '83-localised-data.md')
txt = open(CH, encoding='utf-8').read()
L = txt.split('\n')
ln = lambda n: L[n - 1]
assert hashlib.md5(txt.encode()).hexdigest() == '68354adc351ffbe441295f0a5c702c6d'

ref = json.load(open(os.path.join(S, 'RR48', 'patches.json'), encoding='utf-8'))
ref = {p['id']: p for p in ref}
rr47 = json.load(open(os.path.join(S, 'RR47', 'patches.final.json'), encoding='utf-8'))

final = []
# RR48m1, modified: the hypothesis the proof uses, a smooth G-invariant state (which carries p_A(d_z) != 0 on the axis).
old = ref['RR48m1']['old']
assert old == "let ů be a smooth\n" + ln(2784)
new = ("let ů be a smooth\n"
       "G-invariant state near Σ_s, for instance a class solution, and let δ, the balls 𝔅 ⊂ 𝔅′ and C_L be those of\n"
       "[[lem:class-leaf-differences]] and")
final.append({'id': 'RR48m1', 'file': '83-localised-data.md', 'old': old, 'new': new})
for k in ['RR48n1', 'RR48n2', 'RR48n3', 'RR48n4']:
    final.append(dict(ref[k]))
# own: 2145, corner circle -> corner sphere (the set is the corner sphere off the axes, in (u, theta) of N_i)
assert 'starts on the corner circle, so these values are' in ln(2145)
final.append({'id': 'RR48-r2-1', 'file': '83-localised-data.md',
              'old': 'in N_i starts on the corner circle, so these values are',
              'new': 'in N_i starts on the corner sphere, so these values are'})
# own: 3237, the ball about a solution -> about a smooth state (consistent with RR48m1)
assert 'depends only on the ball 𝔅′ about a solution, that is on bounds' in ln(3237)
l3237 = ln(3237).replace('about a solution, that is on bounds', 'about a smooth state, that is on bounds')
if len(l3237) <= 120:
    final.append({'id': 'RR48-r2-2', 'file': '83-localised-data.md',
                  'old': 'depends only on the ball 𝔅′ about a solution, that is on bounds',
                  'new': 'depends only on the ball 𝔅′ about a smooth state, that is on bounds'})
else:
    head, tail = l3237.rsplit(' that is on bounds', 1)
    final.append({'id': 'RR48-r2-2', 'file': '83-localised-data.md',
                  'old': 'depends only on the ball 𝔅′ about a solution, that is on bounds',
                  'new': 'depends only on the ball 𝔅′ about a smooth state,\nthat is on bounds'})

# cross-unit: 1210 and 1213 (case (I)/(II) region U of sec:loc-cone-reduced)
x = []
i0 = ln(1210).index('so these pieces are spacelike, with 𝒰 to their past, for g_e and for every')
old = ln(1210)[i0:] + '\n' + ln(1211)
assert ln(1211).startswith('Lorentzian metric close enough to g_e in C⁰. Every metric of the form [[eq:loc-double-null]]')
new = ('so these pieces are spacelike, with 𝒰 to the future of Σ_init ∩ 𝒰 and to\n'
       'the past of the other pieces, for g_e and for every Lorentzian metric close enough to g_e in C⁰. Every metric of\n'
       'the form [[eq:loc-double-null]] has g^(uu) = g^(vv) = 0 and')
assert ln(1211).endswith('has g^(uu) = g^(vv) = 0 and')
x.append({'id': 'RR48-x1', 'file': '83-localised-data.md', 'old': old, 'new': new})
assert ln(1212).endswith('so these pieces are also spacelike,') and ln(1213).startswith('with 𝒰 to their past, for every')
x.append({'id': 'RR48-x2', 'file': '83-localised-data.md',
          'old': ('so these pieces are also spacelike,\nwith 𝒰 to their past, for every Lorentzian metric close enough in C⁰ '
                  'to Ĝ below, which case (II) uses. On 𝒰, 2C_* e^(τ/2)'),
          'new': ('so these pieces are also spacelike,\nwith 𝒰 on the same sides, for every Lorentzian metric close enough in C⁰ '
                  'to Ĝ below, which case (II) uses.\nOn 𝒰, 2C_* e^(τ/2)')})

# ---- checks
sys.path.insert(0, P)
lint_src = open(os.path.join(P, 'lint.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(P, 'lint.py')}
exec(compile(lint_src.split('RX = [')[0], 'lint-forbidden', 'exec'), ns)
RX = [(re.compile(p), why) for p, why in ns['FORBIDDEN']]
DEF = set(re.findall(r'\{#((?:thm|lem|prop|cor|def|rem|eq|ch|sec|app|part):[a-z0-9][a-z0-9\-]*)\}',
                     ''.join(open(os.path.join(P, 'chapters', f), encoding='utf-8').read()
                             for f in sorted(os.listdir(os.path.join(P, 'chapters'))) if f.endswith('.md'))))

def span(p):
    i = txt.find(p['old'])
    return (i, i + len(p['old']))

def lines_of(p):
    i, j = span(p)
    return (txt[:i].count('\n') + 1, txt[:j].count('\n') + 1)

ok = True
for p in final + x:
    c = txt.count(p['old'])
    mx = max(len(s) for s in p['new'].split('\n'))
    newlines_in_old = [len(s) for s in p['old'].split('\n')]
    hits = [why for s in p['new'].split('\n') for rx, why in RX if rx.search(s)]
    refs = re.findall(r'\[\[([a-zC]+:[a-z0-9_\-]+)\]\]', p['new'])
    unres = [r for r in refs if r not in DEF]
    good = c == 1 and mx <= 120 and not hits and not unres
    ok &= good
    print(p['id'], 'lines %d-%d' % lines_of(p), 'occurrences', c, 'max new line', mx,
          'lint hits', hits, 'refs', refs, 'unresolved', unres, 'OK' if good else 'FAIL')
    for s in p['new'].split('\n'):
        print('    |%3d| %s' % (len(s), s))

# no overlap among RR47 final, RR48 final and the cross-unit patches
allp = [('RR47', p) for p in rr47] + [('RR48', p) for p in final] + [('X', p) for p in x]
sp = sorted((span(p), u, p['id']) for u, p in allp)
for (a, ua, ia), (b, ub, ib) in zip(sp, sp[1:]):
    if a[1] > b[0]:
        print('OVERLAP', ia, ib); ok = False
print('no overlaps among', len(allp), 'patches' if ok else '')

# compose
t = txt
for _, p in allp:
    assert t.count(p['old']) == 1, p['id']
    t = t.replace(p['old'], p['new'])
print('compose RR47 final + RR48 final + cross-unit: OK')

json.dump(final, open(os.path.join(S, 'RR48', 'patches.final.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(x, open(os.path.join(S, 'R2-V', 'xunit.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('written', len(final), 'final and', len(x), 'cross-unit patches')
print('ALL OK' if ok else 'SOME CHECK FAILED')
