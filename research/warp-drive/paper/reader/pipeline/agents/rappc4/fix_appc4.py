import hashlib, sys, re
S='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/'
src=S+'appc4/P-APPC2.new.md'; dst=S+'rappc4/P-APPC2.fixed.md'
t=open(src,encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest()=='891d2aa060e89ff14caf84370793b81b'
R=[
# m-1: the measured excess is against the evaluation's Y' of the circle, which lies above the text's: a lower bound
("""  text's form, by up to 10^0.24, 10^0.26, 10^0.27 and 10^0.21 at some face, in the same order of the cases, which the
  condition asks 𝔛^Λ_(1,t) to make up against 𝔛^u_(1,t) [𝔨₂]_t^(1/2) at the same face. The runs ZSY test it, on the""",
"""  text's form, by at least 10^0.24, 10^0.26, 10^0.27 and 10^0.21 at some face, in the same order of the cases
  (measured against the evaluation's 𝔜′ of ∘, which lies above the text's at every face there), which the condition
  asks 𝔛^Λ_(1,t) to make up against 𝔛^u_(1,t) [𝔨₂]_t^(1/2) at the same face. The runs ZSY test it, on the"""),
# m-2 (ii): the acceptance of the three cells rests on an assumption about the ninth step
("""after that correction (deduced, not measured); and column 16""",
 """after that correction (inferred, not measured); and column 16"""),
# m-2 (i) and n-3
("""  and 1.5 × 10⁻⁷⁷ to 9.6 × 10⁻⁷³, so that (9, 50) leaves it below 10⁻⁷² there. Extrapolated: the gain per step at N_i =
  25 falls with the column (median 9.0 decades in column 0, 7.6 in column 15), so (9, 25) would miss 10⁻⁵⁵ in columns
  16–31, and (9, 50) is taken for all five segments of those columns on that trend; rows 8–29 of column 16 and the
  columns 17–31 were not measured before the choice.""",
"""  and 1.5 × 10⁻⁷⁷ to 9.6 × 10⁻⁷³. Inferred: (9, 50) leaves it near 10⁻⁷² there, not exactly where (11, 50) does, since
  a cell's defects after seven and eight steps move with its predecessors' counts (in column 0 by up to 1.4 decades
  between (9, 25) and (11, 25)). Extrapolated: the gain per step at N_i = 25 falls with the column (median 9.0 decades
  in column 0, 7.6 in column 15), so (9, 25) would miss 10⁻⁵⁵ in the later of the columns 16–31, and (9, 50) is taken
  for all five segments of those columns on that trend; rows 8–29 of column 16 and the columns 17–31 were not measured
  before the choice."""),
# n-1: the point values are formed from proved inputs, not proved
("""a sampled supremum of
  proved point values and not a bound over the whole domain;""",
 """a sampled supremum of
  values formed from those proved inputs, not a bound over the whole domain;"""),
# n-2: ZSY's bounds differ in (1, D_A) by 1.5e-4 decades and round to the same targets
("""tested in the text's forms on the faces of the grid, print the same targets in all four""",
 """tested in the text's forms on the faces of the grid, give the same targets in all four"""),
]
for a,b in R:
    n=t.count(a); assert n==1,(n,a[:60]); t=t.replace(a,b)

# reflow the lines of the standing paragraph from the one before the n-1 change to the end of its sentence on the faces
L=t.split('\n')
i=[k for k,l in enumerate(L) if 'values formed from those proved inputs' in l][0]-1
j=[k for k,l in enumerate(L) if l.startswith('- [[pending:computational-appc-1a]]')][0]-1
words=' '.join(x.strip() for x in L[i:j+1]).split(' ')
out=[];cur='  '
for w in words:
    if len(cur)+len(w)+(0 if cur=='  ' else 1)>120:
        out.append(cur);cur='  '+w
    else:
        cur=cur+('' if cur=='  ' else ' ')+w
out.append(cur)
# the last line must keep its own end so that the next line continues the sentence
assert out[-1].endswith('with the certificates.'), out[-1]
for o in out[1:]:
    assert not re.match(r'(\+ |- |\* |> |#|=|\|)',o.lstrip(' ')), o
L[i:j+1]=out; t='\n'.join(L)

# reflow the end of the parameters bullet after the m-2 change
def reflow(L,i,j,end):
    para=' '.join(x.strip() for x in L[i:j+1])
    para=re.sub(r'\(([^()\s]{1,6}), ([^()\s]{1,6})\)', lambda m: '('+m.group(1)+',\u00a0'+m.group(2)+')', para)
    words=para.split(' ')
    out=[];cur='  '
    for w in words:
        if len(cur)+len(w)+(0 if cur=='  ' else 1)>120: out.append(cur);cur='  '+w
        else: cur=cur+('' if cur=='  ' else ' ')+w
    out.append(cur)
    out=[o.replace('\u00a0',' ') for o in out]
    assert out[-1].endswith(end), out[-1]
    for o in out: assert not re.match(r'(\+ |- |\* |> |#|=|\|)',o.lstrip(' ')), o
    L[i:j+1]=out
L=t.split('\n')
i=[k for k,l in enumerate(L) if l.startswith('  between (9, 25) and (11, 25)). Extrapolated:')][0]
j=[k for k,l in enumerate(L) if l.startswith('- [[pending:computational-appc-targets]]: the targets of')][0]-1
reflow(L,i,j,'until they are measured in the same way.')
t='\n'.join(L)
open(dst,'w',encoding='utf-8').write(t)
print('md5',hashlib.md5(t.encode()).hexdigest(),'lines',t.count('\n'))
