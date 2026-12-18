import hashlib,re,sys
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPC2.md'
t=open(p,encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest()=='abf12a12b0992ba7677d70e32bfb316c'
n0=t.count('\n')
def rep(old,new,cnt=1):
    global t
    assert t.count(old)==cnt,(old[:60],t.count(old))
    t=t.replace(old,new)
M='−'
# 1. the rates (appendix text and placement)
rep('those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpsi4]]),','those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpi4]]),')
rep('[[def:tl5-hf4-constants]] and (b) of\n  [[thm:tl5-hfpsi4]]. [[rem:appc-rhs-origin]]','[[def:tl5-hf4-constants]] and (b) of\n  [[thm:tl5-hfpi4]]. [[rem:appc-rhs-origin]]')
# 2. the table (round 24, rounded down to two decimals)
for case,old,new in [('(1, D_A)    ',('21.67','21.75'),('21.54','21.55')),
                     ('(2, D*)     ',('25.34','25.63'),('24.74','24.96')),
                     ('(1, D*)     ',('28.39','28.81'),('27.92','28.15'))]:
    rep(f'    {case}10^({M}{old[0]})  10^({M}{old[1]})',f'    {case}10^({M}{new[0]})  10^({M}{new[1]})')
# 3. the sentence under the table
rep('The targets are those of the closing conditions of [[thm:tl5-hfpsi4]] at level four',
    'The targets are those of the closing conditions of [[thm:tl5-hfpi4]] at level four')
rep(f'ϱ_t = 10^({M}20.46)\nand f = 10^({M}20.57).',f'ϱ_t = 10^({M}20.23)\nand f = 10^({M}20.48).')
# 4. placement: parameters item
rep(f'10^({M}21.67) = 2.1 × 10⁻²²)',f'10^({M}21.54) = 2.9 × 10⁻²²)')
# 5. placement: targets item
old5='''  [[thm:tl5-hfpsi4]] (chapter 87, sec:tl5-hfpsi, Section 57.36), each the bound divided by ten, as G0w §2 evaluates
  them at the optimum μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and 3 × 10⁻⁵ for (1, D_A), (2, D*), (1, D*) and (2, D_A). f is the
  smaller in all four cases, by 0.08, 0.29, 0.42 and 0.11 decades. Later sharpenings cannot invalidate them: each
  later level-four theorem of the chapter contains the earlier ones, its hypotheses following from theirs, so its
  targets are no stricter and a residual within these meets its closing conditions too. For [[thm:tl5-hfpsi4]] against
  [[thm:tl5-hfj4]] the theorem states it: each constant with index ψ is at most the one with index j it replaces, and
  the hypotheses of [[thm:tl5-hfj4]] imply its own. Which theorem and which figures are settled; what stays open is
  the standing of the evaluation. As for every earlier set, it takes each constant as its supremum over the grid points
  of the evaluation (G0w §6), which is not a bound over the whole domain, and the appendix text does not say so; the'''
new5='''  [[thm:tl5-hfpi4]] (chapter 87, sec:tl5-hfpi, Section 57.40), each the bound divided by ten and rounded down to two
  decimals, as SCOPE-H §2.4 reads them from round 24's records at the optimum μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and 3 × 10⁻⁵ for
  (1, D_A), (2, D*), (1, D*) and (2, D_A), with c_* at u* (RIG-S2). f is the smaller in all four cases, by 0.009,
  0.211, 0.237 and 0.248 decades. Later sharpenings cannot invalidate them: each later level-four theorem of the
  chapter contains the earlier ones, its hypotheses following from theirs, so its targets are no stricter and a
  residual within these meets its closing conditions too. For [[thm:tl5-hfpi4]] against [[thm:tl5-hftheta4]] the
  theorem states it: each constant with index Π is at most the one with index Θ it replaces, and the hypotheses of
  [[thm:tl5-hftheta4]] imply its own. Which theorem and which figures are settled; what stays open is the standing of
  the evaluation. As for every earlier set, it takes each constant as its supremum over the grid points of the
  evaluation (G0w §6; SCOPE-H the same), which is not a bound over the whole domain, and the appendix text does not
  say so; the'''
rep(old5,new5)
# 6. crosswalk row description
rep('per case (G0w rule targets / 10, thm:tl5-hfpsi4);','per case (round-24 rule targets / 10, SCOPE-H §2.4, thm:tl5-hfpi4);')
assert 'hfpsi4' not in t, [m.start() for m in re.finditer('hfpsi4',t)]
# recompute PENDING line numbers of the crosswalk rows from the labels before '### Placement'
lines=t.split('\n'); pi=lines.index('### Placement')
lab={}
for i,l in enumerate(lines[:pi]):
    for m in re.finditer(r'\{#([^}]+)\}',l): lab.setdefault(m.group(1),[]).append(i+1)
out=[]; ch=0
for l in lines:
    m=re.match(r'^    ([^\t]+)\t(paper/reader/proofs/P-APPC2\.md@PENDING:)(\d+)(\t.*)$',l)
    if m:
        k=m.group(1); assert len(lab.get(k,[]))==1,(k,lab.get(k))
        nl=lab[k][0]
        if nl!=int(m.group(3)): ch+=1
        l=f'    {k}\t{m.group(2)}{nl}{m.group(4)}'
    out.append(l)
t='\n'.join(out)
print('lines',n0,'->',t.count('\n'),'pending rows changed',ch)
for i,l in enumerate(t.split('\n')[:pi]):
    if len(l)>121: print('long',i+1,len(l))
open(p,'w',encoding='utf-8').write(t)
print(hashlib.md5(t.encode()).hexdigest())
