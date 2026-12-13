import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
rep('## Work in progress (2026-12-05, 21:00 UTC)','## Work in progress (2026-12-05, 21:15 UTC)')
i=t.index('- DZ-FIX: the pinned targets recomputed'); j=t.index('- The reference rerun s1C_r')
t=t[:i]+'''- DZ-FIX2, the follow-up of DZ-FIX: over which set the text needs the first derivatives of the fields (the evaluation
  looks at points outside D^κ in the D* cases, where the proved suprema over D^κ do not apply), the D* targets rerun
  with inputs valid at every point the evaluation looks at, the Gram constant alone, and a port of the proved inputs to
  round 27's program.
'''+t[j:]
rep('''**Done since 13:35.** SCOPE-L''','''**Done since 13:35.** DZ-FIX (notes/reports/DZ-FIX.md): with the proved DZ1, ZT, DZ2 and Gram 𝔷 every pinned target of
Appendix C holds, looser by +0.26, +0.13, +0.14 and +0.12 decades for (1, D_A), (2, D*), (1, D*), (2, D_A); round 24's
(2, D*) pair holds at its own choice of options. The margin is the proved DZ2, about half the old estimate; the
corrections alone would have broken six pins. SCOPE-L''')
rep('''**Next, in order.** Appendix C re-pinned once DZ-FIX reports (round 26 moves the level-four targets of (1, D_A) by
0.01–0.02, of the D* cases by at most 0.01); round 27's reader and merge;''','''**Next, in order.** Round 27's reader and merge; the level-four targets evaluated with rounds 26 and 27 and the proved
inputs together, then one re-pin of Appendix C (the present pins hold meanwhile);''')
L=t.split('\n')
for pre in ('**Done since 13:35.**','**Next, in order.**'):
    i=[k for k,l in enumerate(L) if l.startswith(pre)][0]; j=i
    while L[j+1].strip()!='': j+=1
    L[i:j+1]=textwrap.wrap(' '.join(x.strip() for x in L[i:j+1]),width=120,break_long_words=False,break_on_hyphens=False)
open(p,'w',encoding='utf-8').write('\n'.join(L))
print('ok')
