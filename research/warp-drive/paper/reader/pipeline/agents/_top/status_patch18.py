import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a))
    t=t.replace(a,b)
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
rep('## Work in progress (2026-12-06, 18:35 UTC)','## Work in progress (2026-12-06, 18:50 UTC)')
rep('- R-PHI-G, since 15:50 UTC: the independent reader of PHI-G (below).\n','')
add=('R-PHI-G (notes/reviews/R-PHI-G.md): confirmed with the fixed copy, no major finding, adopted as notes/reports/PHI-G.md. '
 'The reader derived ĝ independently and checked it with an evaluator of its own sharing no code (0 outside in 1,520 '
 'values and 17,600 jets), and read segment 0\'s element file with a reader of its own. Three code fixes go into the '
 'module the 𝒢^ϱ run will use: a NaN now gives no bound rather than being dropped by a maximum; the bound is printed '
 'rounded up; and the case file is bound to the hand-off digests. Costs are about 1.3 times the background-free rate, '
 'not 2; corner batches of 12 reach 1.97 GB, so D* runs in batches of 8. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
