import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t; assert t.count(a)==1,a[:60]; t=t.replace(a,b)
def para(s): return '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False))
rep('## Work in progress (2026-12-06, paused at 21:30 UTC for the weekly usage limit)',
    '## Work in progress (2026-12-11, resumed at 05:40 UTC after the weekly pause)')
i=t.index('**Paused (author'); j=t.index('**Running at the pause')
new=para("""**Resumed (author's request, 2026-12-11).** The machine had restarted during the pause, its disk intact and its
clock stopped at 2026-12-06 21:52 UTC, so neither run was alive and nothing was lost. The reference rerun was restarted
from its checkpoint of 19:37 UTC on 2026-12-06 (the end of column 15, 420 cells, RESUME confirmed in its log), and
segment 1 of the production from its 148 finished cell files (the rule resumes from checksummed cells); the watcher
was restarted on it. Columns of the reference done between the checkpoint and the stop are recomputed, about 2 hours.
WPF, WPP, WPE, WPH and PHI-F were relaunched at 05:45 UTC with their briefs, a resume notice and their own notes, each
continuing in its own directory; WPF is to finish the remaining three cases and update its interim report in place,
and WPE to keep every job under 2.5 GB. The pause's record stays on the checkpoint branch (commits 8ef9a58, c506acc,
fb654a7, 567c516) as the restore point.""")
t=t[:i]+new+'\n\n'+t[j:]
rep('**Running at the pause (no agent active; the two runs continue while the container lives).**',
    '**Running (2026-12-11, 05:45 UTC).** Five builders: WPF, WPP, WPE, WPH and PHI-F (SCOPE-R packages F, P, E, H\nand the 𝒢^Φ speed-up), with stub inputs where WP-D will supply them. The two runs:')
rep('- The reference rerun s1C_r (layout B, M = 184): 14 of 30 columns done, about 4.7 h per column.',
    '- The reference rerun s1C_r (layout B, M = 184): 15 of 30 columns done at the checkpoint it resumed from, about 4.7 h\n  per column.')
open(p,'w').write(t)
