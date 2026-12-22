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
rep('## Work in progress (2026-12-06, 17:05 UTC)','## Work in progress (2026-12-06, 18:10 UTC)')
i=t.index('- P-SLABTXT, since 17:05 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('R-P-SLABTXT, since 18:05 UTC: the independent reader of P-SLABTXT\'s patch to chapter 87 (below), in '
 'particular the claim that every proof uses the integrals over t only in the ways the new paragraph proves sound.')+t[j:]
add=('P-SLABTXT (notes/reports/P-SLABTXT.md; saved by the coordinator, the writer\'s own write having been refused): both '
 'gaps closed as a patch to chapter 87 (40 lines added, 6 removed; lint 0 hits), held for its reader. The weight 𝔲_M may '
 'be a function of τ₁ alone, constant on finitely many intervals, since every step that uses it takes it only on a face '
 'Σ₁(t, v*), where it is constant; and the integrals over t and over a face are upper integrals, by one paragraph after '
 'lem:tl5-hft-face that proves the three properties the text uses and the one measurable split route (𝔯) needs. No '
 'constant or pin changes, and the appendix needs no change. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
