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
rep('## Work in progress (2026-12-06, 08:25 UTC)','## Work in progress (2026-12-06, 11:35 UTC)')
i=t.index('- PHI-C (work package C), since 08:20 UTC'); j=t.index('- SLAB-G',i)
t=t[:i]+bullet('R-PHI-C, since 11:30 UTC: the independent reader of PHI-C (below), re-running its selftest and a sample of '
 'its validation, and checking its four findings.')+t[j:]
rep('- The reference rerun s1C_r (layout B, M = 184): 11 of 30 columns done, the 12th running, about 4.5 h per column.',
    '- The reference rerun s1C_r (layout B, M = 184): 12 of 30 columns done, about 4.6 h per column.')
done=('**Done since 13:35.** PHI-C (notes/reports/PHI-C.md; the agent\'s write was refused and the coordinator saved its '
 'report): code that encloses the numbers 𝒢^Φ per cell and per element domain, with a selftest and two negative controls; '
 'on 15 cells every enclosure is at or above the float at the cell\'s nodes, ×1.05 to 1.45 at the case μ. Four findings: '
 'the numbers depend on the background, so the real run needs production\'s ĝ; at μ = 1 the float code understates the '
 'text by up to ×5.8, because it takes p\'s supremum over its own x-nodes (at the case μ the gap is about ×1.1); and cells '
 'must be at most 2⁻⁵ wide in t and 2⁻⁴ in σ and x. The per-element numbers 𝒢^ϱ_ij cost about 80 CPU-hours; the inputs '
 'to 𝒞_f about 1,440 as the code stands, so a faster path is needed before that run. ')
rep('**Done since 13:35.** ',done)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
