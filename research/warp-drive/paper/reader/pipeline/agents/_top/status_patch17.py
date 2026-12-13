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
rep('## Work in progress (2026-12-06, 18:10 UTC)','## Work in progress (2026-12-06, 18:50 UTC)')
i=t.index('- R-P-SLABTXT, since 18:05 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('R2-P-SLABTXT, since 18:45 UTC: a confirming reader of the paragraph R-P-SLABTXT rewrote (below), since its '
 'general split of the bulk is new proof text; the merge into chapter 87 waits for it.')+t[j:]
add=('R-P-SLABTXT (notes/reviews/R-P-SLABTXT.md): confirmed with the fixed copy, one major finding. The bounds at the '
 'point Λ, Λ_k, Λ^R_k and λ_k carry, like the face numbers, no condition on how they vary, so the bulk integrands of '
 'the bootstraps need not be measurable either, and the patch\'s paragraph, which claimed the whole text, did not cover '
 'them. The fixed paragraph names them, reaches back to sec:tl5-hf, and splits the bulk into a measurable part, a part '
 'below measurable majorants of the face suprema (by Tonelli) and the part the patch already split; the gap was '
 'inherited from the base text. Two smaller fixes: the intervals on which 𝔲_M is constant must cover the values of τ₁, '
 'and the majorants may take the value +∞. Still no statement, constant or pin changes. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
