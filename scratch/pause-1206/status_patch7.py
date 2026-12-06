import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a))
    t=t.replace(a,b)
rep('## Work in progress (2026-12-06, 05:10 UTC)','## Work in progress (2026-12-06, 05:20 UTC)')
new=('- SCOPE-R, since 05:15 UTC: the plan for proving the targets as now pinned (stages S3 to S5 against round 27\'s '
     'constants): which constants the rigorous layer already proves, what must be ported from index Π to ℵ, what needs '
     'the K₃ cover and the letters, and the four open points of Appendix C\'s Placement (grid points to cells, the choice '
     'of options on Borel sets, the approximant\'s own |D̂T|, the faces). Short probes only, beside the two long runs.')
lines=textwrap.wrap(new[2:],width=118,break_long_words=False,break_on_hyphens=False)
blk='- '+lines[0]+'\n'+'\n'.join('  '+l for l in lines[1:])+'\n'
rep('**Running.**\n','**Running.**\n'+blk)
open(p,'w').write(t)
