import re
src='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-APPCPEND.md'
T=open(src,encoding='utf-8').read()
BAD=re.compile(r'^(\+ |- |\* |> |#|=|\|)')
def wrap(text,width=120,first=''):
    words=text.split(' '); lines=[[]]
    for w in words:
        cur=' '.join(lines[-1]+[w])
        if len(cur)<=width or not lines[-1]: lines[-1].append(w); continue
        nxt=[w]
        while BAD.match(' '.join(nxt)) and len(lines[-1])>1:
            nxt.insert(0,lines[-1].pop())
        lines.append(nxt)
    out=[' '.join(l) for l in lines]
    for i,l in enumerate(out):
        assert len(l)<=121,(len(l),l)
        if i: assert not BAD.match(l), l
    return '\n'.join(out)
def rep(old,new):
    global T
    assert T.count(old)==1,(T.count(old),old[:70]); T=T.replace(old,new)
# Fix A: lem:tl5-cip-fields, nondegeneracy before citing lem:tl5-cip-form (a)
oldA="""that γ extends to a smooth field of positive definite metrics on the leaves of 𝒪 × S³ and b to a smooth vector field
tangent to them. Then the right side of [[eq:tl5-cip-form]], formed with W and these extensions in any chart y of S³, is
a smooth symmetric tensor field on 𝒪 × S³ that does not depend on the chart and equals g where |x| < 1; by
[[lem:tl5-cip-form]] (a) it is Lorentzian and in double-null form."""
pA=("that γ extends to a smooth field of positive definite metrics on the leaves of 𝒪 × S³ and b to a smooth vector field "
    "tangent to them. Then the right side of [[eq:tl5-cip-form]], formed with W and these extensions in any chart y of S³, is "
    "a smooth symmetric tensor field on 𝒪 × S³ that does not depend on the chart and equals g where |x| < 1. In the coframe "
    "(du, dv, dy^A − b^A du) it is block diagonal, with the block ((0, −2e^(2W)), (−2e^(2W), 0)) and the positive definite "
    "γ, so it is a metric; by [[lem:tl5-cip-form]] (a) it is Lorentzian and in double-null form.")
rep(oldA,wrap(pA))
# Fix C: (e) states the replaced supremum explicitly
oldC_start=T.index('(e) Let V ⊂ 𝒪 and let J have length k.')
oldC_end=T.index('most |α| of e^(2P), e^(2Q), e^(−2S), f̃_11, f̃_22 and f̃_xx.')+len('most |α| of e^(2P), e^(2Q), e^(−2S), f̃_11, f̃_22 and f̃_xx.')
oldC=T[oldC_start:oldC_end]
pC=' '.join(oldC.split('\n'))
pC=pC.replace("the latter supremum is replaced by the bound of the first inequality of (d), and each term",
              "the latter supremum is replaced by (α₃ + 1)⁻¹ times the supremum of |∂^α∂_xΔ₁| over V × (−1, 1), by the first "
              "inequality of (d), and each term")
assert pC!=' '.join(oldC.split('\n'))
rep(oldC,wrap(pC))
# Fix B: the level-four form of ϱ
oldB_start=T.index('So the quantities |ℒ^J(2R̂ic)|, |J| ≤ N,')
oldB_end=T.index('through Δ₁ and Δ₂.\n',oldB_start)+len('through Δ₁ and Δ₂.')
oldB=T[oldB_start:oldB_end]
pB=' '.join(oldB.split('\n')).replace("enters ϱ ([[lem:tl5-hf-linfty]]) and","enters ϱ ([[lem:tl5-hf-linfty]], and at level four [[lem:tl5-hf4-linfty]]) and")
assert pB!=' '.join(oldB.split('\n'))
rep(oldB,wrap(pB))
# Fix D: Placement item 4
oldD="""the expressions of [[lem:appc-regular]], polynomials in x and the jets of the approximant's fields, which are smooth on
{ξ < 0} × ℝ."""
newD="""the expressions of [[lem:appc-regular]], polynomials in x and the jets of the approximant's fields divided by powers of
R, Ω² and e^S, which are smooth on an open set that contains 𝒪 × [−1, 1], R being positive there."""
rep(oldD,newD)
# crosswalk line numbers
L=T.split('\n')
def line(pat):
    if pat.startswith('**'): k=[i+1 for i,l in enumerate(L) if l.startswith(pat)]
    else: k=[i+1 for i,l in enumerate(L) if l.rstrip().endswith(pat)]
    assert len(k)==1,(pat,k); return k[0]
lab={'lem:tl5-cip-fields':line('**Lemma {#lem:tl5-cip-fields}**'),'lem:tl5-hf-residual':line('**Lemma {#lem:tl5-hf-residual}**'),
     'eq:tl5-hf-residual':line('{#eq:tl5-hf-residual}'),'eq:tl5-hf-residual-lie':line('{#eq:tl5-hf-residual-lie}')}
print(lab)
for k,n in lab.items():
    T=re.sub(r'(    %s\tpaper/reader/proofs/P-APPCPEND\.md@PENDING:)\d+'%re.escape(k), lambda m: m.group(1)+str(n), T)
out='/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rappcpend/P-APPCPEND.fixed.md'
open(out,'w',encoding='utf-8').write(T)
# report widths of chapter-text lines (before Placement)
pl=T.index('### Placement')
for i,l in enumerate(T[:pl].split('\n'),1):
    if len(l)>121: print('LONG',i,len(l))
print('lines',T.count('\n')+ (0 if T.endswith('\n') else 1))
