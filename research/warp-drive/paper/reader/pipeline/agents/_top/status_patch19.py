import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a))
    t=t.replace(a,b)
def bullet(s):
    l=textwrap.wrap(s,width=118,break_long_words=False,break_on_hyphens=False)
    return '- '+l[0]+'\n'+''.join('  '+x+'\n' for x in l[1:])
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
rep('## Work in progress (2026-12-06, 18:50 UTC)','## Work in progress (2026-12-06, 19:05 UTC)')
rep('**Merged since the resumption** (chapter 87: 12,022 lines, 5,511 labels, 661 crosswalk rows; lint 0 hits;',
    '**Merged since the resumption** (chapter 87: 12,077 lines, md5 134adfed, 5,511 labels, 661 crosswalk rows; lint 0 hits;')
i=t.index('- No further round is planned (coordinator, 2026-12-06, from COMB27)')
t=t[:i]+bullet('Upper integrals and 𝔲_M per slab (P-SLABTXT, reader R-P-SLABTXT: 1 M, 2 m, 1 n; confirming reader '
 'R2-P-SLABTXT: 0 M, 2 m, 1 n; its fixed copy merged at df59b2bb): the two gaps R-SLAB-G found, closed. The integrals '
 'over t and over a face are upper integrals, by a paragraph after the proof of lem:tl5-hft-face (pointed to where the '
 'faces are defined) that proves the three properties the proofs use and splits each bootstrap\'s bulk into a measurable '
 'part, a part bounded by Tonelli and the part split by the face weights; this covers both the face numbers and the bounds '
 'at the point Λ, Λ_k, Λ^R_k and λ_k, which the text leaves free. lem:tl5-hfxi-choices admits 𝔲_M as a function of τ₁ '
 'alone, constant on finitely many intervals that cover its values. No statement, constant or pin changes.')+t[i:]
i=t.index('- R2-P-SLABTXT, since 18:35 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+t[j:]
add=('R2-P-SLABTXT (notes/reviews/R2-P-SLABTXT.md): the rewritten paragraph confirmed, with three small changes in its own '
 'copy (a pointer where the faces are defined, the measurability of a_o′(τ₁) from the measure\'s continuous density, the '
 'intervals named); merged into chapter 87 (above). ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
