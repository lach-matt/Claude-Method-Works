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
rep('## Work in progress (2026-12-06, 07:40 UTC)','## Work in progress (2026-12-06, 08:25 UTC)')
i=t.index('- R-PORT-B, since 07:35 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('PHI-C (work package C), since 08:20 UTC: the code that proves the numbers 𝒢^Φ of lem:tl5-hfphi-residual per '
 'cell and per element domain, validated on a few cells against the float computation; 𝒢^ϱ_ij run now if it is cheap.')+bullet(
 'SLAB-G (the machinery of work package G), since 08:20 UTC: the face integrals S_F, S_M, 𝔯, ε and ε_M as sums over '
 'τ-slabs of per-cell bounds, the options fixed per slab, with float stub letters behind an interface that takes the '
 'proved ones later; validated leaf by leaf against the evaluator in all four cases.')+t[j:]
rep('**Done since 13:35.** PORT-B (notes/reports/PORT-B.md):','**Done since 13:35.** PORT-B (notes/reports/PORT-B.md; '
 'reader R-PORT-B, notes/reviews/R-PORT-B.md: confirmed with the fixed copy, adopted; one major finding, a label: the '
 'values of item 2 are formed through the float stub letters and are now marked so, the letter-free parts being proved; '
 'no value changed):')
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
