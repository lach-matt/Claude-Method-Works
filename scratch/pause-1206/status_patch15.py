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
rep('## Work in progress (2026-12-06, 15:55 UTC)','## Work in progress (2026-12-06, 17:05 UTC)')
i=t.index('- R-SLAB-G, since 14:05 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('P-SLABTXT, since 17:05 UTC: the two narrow gaps R-SLAB-G found in chapter 87, closed in the text as a patch for a '
 'reader and a merge: the weight 𝔲_M fixed per τ₁-slab, which the text, asking it to be continuous, does not admit; and '
 'the measurability in t of the face brackets, which the free choice of the face forms per face leaves open.')+t[j:]
rep('- The reference rerun s1C_r (layout B, M = 184): 13 of 30 columns done, about 4.7 h per column.',
    '- The reference rerun s1C_r (layout B, M = 184): 13 of 30 columns done, the 14th near its end, about 4.7 h per column.')
add=('R-SLAB-G (notes/reviews/R-SLAB-G.md): confirmed with the fixed copy, adopted. Every number the machinery returns is an '
 'upper bound once three one-ulp roundings are made outward (fixed in the code copy); 𝔯, ε and ε_M, which SLAB-G had not '
 'validated, read exactly against the evaluator at (1, D_A) and (1, D*), 𝔯 totalling 5.4 to 5.8 × 10⁻⁴ and ε_M '
 'negligible. One major finding is against the evaluator\'s record, not the machinery: in D_A, where the closing binds, '
 'the record understates the text\'s integrals of the same letters by up to 0.040 decades in log₁₀(S_F + S_M), so the '
 'f pins there are 1/8.8 to 1/9.6 of what the text needs rather than one tenth; they still close, and the proved run forms '
 'the targets from the text\'s integrals. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
