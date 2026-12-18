import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a)); t=t.replace(a,b)
def bullet(s):
    l=textwrap.wrap(s,width=118,break_long_words=False,break_on_hyphens=False)
    return '- '+l[0]+'\n'+''.join('  '+x+'\n' for x in l[1:])
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
rep('## Work in progress (2026-12-06, 19:35 UTC)','## Work in progress (2026-12-06, paused at 21:30 UTC for the weekly usage limit)')
pause=para('**Paused (author\'s request, 2026-12-06, 21:10 UTC; the weekly usage at 99 %).** No agent is active. WPF, WPP, '
 'WPE, WPH (started 19:35 UTC) and PHI-F were stopped and their jobs killed; their code, notes, briefs and records are on '
 'the checkpoint branch (commit 8ef9a58, scratch/pause-1206/, 6,055 files; the README there lists what is in it and the '
 '99 files over 5 MB left out, all regenerable), and WPF\'s interim report is notes/reports/WPF.md ((1, D_A) validated, '
 'three cases to run). The production and the reference rerun go on while the container lives, the watcher pushing each '
 'segment as it ends; their state at the pause is on the checkpoint branch too: the reference\'s checkpoint (2.03 GB in '
 '95 MB parts, with its md5) and segment 1\'s finished cell files, from which the rule resumes. To give both runs room, '
 'the author approved deleting 5.6 GB of reviewers\' working trees from November in the session scratchpad, all from '
 'finished, merged work.')+'\n'+para('**To resume.** (1) If the container was reclaimed: restore from the checkpoint branch '
 '(the reference: `cat s1C.ckpt.part* > s1C.ckpt`, check the md5, restart the solver from it; the production: segment 0\'s '
 'hand-off from handoffs/s1A/, segment 1\'s cells into run_s1A/out/seg_01/, then the scripts in prodprep/prod/: '
 'seg_launch.sh 1, which resumes from the cells, and the watcher auto_chain.sh); otherwise read auto_chain.log and the '
 'logs. (2) Relaunch WPF, WPP, WPE, WPH and PHI-F with their briefs and the instruction to read their NOTES.md first and '
 'continue in a copy of their directory; WPE\'s jobs must keep under 2.5 GB. (3) Then a reader for each, as before.')+'\n'
rep('**Running.**\n',pause+'**Running at the pause (no agent active; the two runs continue while the container lives).**\n')
i=t.index('- PHI-F, since 13:15 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+t[j:]
open(p,'w').write(t)
