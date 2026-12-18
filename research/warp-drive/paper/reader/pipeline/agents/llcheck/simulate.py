import sys, os, importlib.util, re
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
def mod(name, path):
    spec=importlib.util.spec_from_file_location(name, path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
A=mod('asm', R+'assemble.py'); L=mod('lnt', R+'lint.py')
P=open(R+'proofs/P-LL.md').read().split('\n')
chs=A.load(); d={f:l for f,l in chs}
def find(lines, s, start=0):
    r=[k for k,l in enumerate(lines) if k>=start and s in l]; return r
pl=lambda a,b: P[a-1:b]   # 1-based inclusive
lemma=pl(7,42); remark=pl(44,107); ds=pl(114,122)
# 84
c=d['84-equality-layer.md']
i=find(c,'**Lemma {#lem:layer-interpolation}**')[0]; j=find(c,'κ = 1 gives the last claim. ∎')[0]
print('84 lemma lines', i+1, j+1)
c=c[:i]+lemma+c[j+1:]
i=find(c,'**Remark {#rem:layer-threshold-size}**')[0]; j=find(c,'λ_L ≤ Λ_4 ≤ 10^(−430).')[0]
print('84 remark lines (post-shift)', i+1, j+1)
c=c[:i]+remark+c[j+1:]
d['84-equality-layer.md']=c
# 90
c=d['90-scope.md']; i=find(c,'threshold that the proof delivers, not the largest λ for which [[thm:layer]] holds')[0]
assert c[i+1].startswith('most 10^(−430)')
new90=[P[178][4:], P[179][4:]]
print('90 new:', new90)
c=c[:i]+new90+c[i+2:]; d['90-scope.md']=c
# 95
c=d['95-standard-results.md']
new95=[l[4:] for l in P[185:190]]
print('95 new first', new95[0][:40], '| last', new95[-1])
c=c[:7]+new95+c[12:]
k=find(c,'…". Here log is the natural logarithm.')[0]
c=c[:k+1]+['']+ds+c[k+1:]
d['95-standard-results.md']=c
# 98
c=d['98-references.md']; k=find(c,'- [Dya16]')[0]
ent=[l[4:] for l in P[198:200]]
print('98 entry', ent)
c=c[:k]+ent+c[k:]; d['98-references.md']=c
new=[(f,d[f]) for f,_ in chs]
numbered, labels, p1 = A.number(new)
final, cnum, order, p2 = A.resolve(numbered, labels)
print('problems', p1+p2)
for key in ['lem:layer-interpolation','eq:layer-interpolation','rem:layer-threshold-size','eq:layer-size-base','eq:layer-size-c','eq:layer-size-taylor','eq:layer-size-edge','thm:std-duffin-schaeffer','thm:layer','eq:layer-threshold','lem:envelope-constant','eq:envelope','sec:layer-window','thm:std-chebyshev','sec:std-chebyshev']:
    print(key, '->', labels.get(key))
# lint the modified chapter sources and the resolved text
for f in ['84-equality-layer.md','90-scope.md','95-standard-results.md','98-references.md']:
    hits=L.scan_text(('references ' if 'references' in f else '')+f, '\n'.join(d[f]), assembled=False)
    print('source lint', f, len(hits)); [print('   ',h) for h in hits[:10]]
text='\n'.join(final)
hits=L.scan_text('PAPER.md', text, assembled=True)
print('assembled lint hits', len(hits)); [print('   ',h) for h in hits[:20]]
# resolved lengths of the inserted lines
res_lines={}
for f,lines in numbered:
    if f in ('84-equality-layer.md','90-scope.md','95-standard-results.md','98-references.md'):
        pass
mx=0
for ln in final:
    if len(ln)>mx: mx=len(ln)
print('max assembled line length', mx)
# lengths of resolved inserted lines
ins=set(lemma+remark+ds+new90+new95+ent)
num_ins=[]
for f,lines in numbered:
    for ln in lines:
        pass
# map inserted source lines to resolved by resolving them directly
def resolve_line(ln):
    ln2=A.RES_RX.sub(lambda m: '**%s %s**'%(m.group(1), labels[m.group(2)+':'+m.group(3)].split(' ',1)[1]), ln)
    m=A.EQ_RX.search(ln2)
    if m: ln2=A.EQ_RX.sub('    '+labels['eq:'+m.group(1)], ln2)
    return A.REF_RX.sub(lambda m: labels.get(m.group(1)+':'+m.group(2), '??'), ln2)
lens=[(len(resolve_line(l)), l[:60]) for l in ins]
lens.sort(reverse=True); print('longest resolved inserted lines', lens[:6])
srcl=[(len(l), l[:60]) for l in open(R+'proofs/P-LL.md').read().split('\n')]; srcl.sort(reverse=True); print('longest source lines in proof file', srcl[:4])
