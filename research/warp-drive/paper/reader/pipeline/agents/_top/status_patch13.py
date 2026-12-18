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
rep('## Work in progress (2026-12-06, 13:55 UTC)','## Work in progress (2026-12-06, 14:10 UTC)')
i=t.index('- SLAB-G (the machinery of work package G), since 08:20 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('R-SLAB-G, since 14:05 UTC: the independent reader of SLAB-G (below); it also runs the validation of 𝔯, '
 'ε and ε_M against the evaluator, which SLAB-G prepared and did not run, and decides the two questions SLAB-G raises '
 'about the text (𝔲_M fixed per slab, and the measurability of the brackets in t).')+t[j:]
add=('SLAB-G (notes/reports/SLAB-G.md): the face integrals S_F, S_M, 𝔯, ε and ε_M as sums over τ-slabs of per-cell '
 'bounds, the incidence of cells and slabs exact, every float rounded outward, the options fixed per slab, and every '
 'letter, coupling and rate entering through one interface, here a float stub; 51 selftests with negative controls. '
 'Against the evaluator S_F and S_M were validated in all four cases: every slab sum lies above the text\'s integral of '
 'the stub, by 0.002 to 0.050 decades. Where the text\'s integral exceeds the evaluator\'s record, at (1, D_A) on both '
 'and at (2, D_A) on S_F, the slab sum is 0.024 to 0.077 decades above the record; in D* the record overstates the '
 'text\'s integrals. S_F costs seconds; S_M at K = 200 takes 14 to 20 minutes for a slack of at most 0.015 decades, '
 'with slabs of equal mass. 𝔯, ε and ε_M are built and selftested, not yet validated. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
