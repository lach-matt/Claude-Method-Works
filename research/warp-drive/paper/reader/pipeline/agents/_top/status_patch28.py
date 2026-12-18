import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a="""**Done since the resumption.** WPF, (1, D_A) complete (notes/reports/WPF.md, updated in place; held for its reader)."""
assert s.count(a)==1,'a'
s=s.replace(a,"""**Done since the resumption.** WPF, all four cases (notes/reports/WPF.md; its reader R-WPF running): every leaf of
F3–F9 and G6 reproduces the evaluator to 5 × 10⁻¹⁵, 𝔨_rec and W's node maximum reproduce the record exactly, and the
text's W differs from the record by +0.0499, +0.0670, −0.0602 and +0.0036 decades in (1, D_A), (2, D_A), (1, D*) and
(2, D*), each split into three measured terms (in D* two large ones cancel: the text's weight above the evaluator's, and
the record's maximum at nodes outside D^κ). The proved letter-free parts raise W over the stub by +0.58, +0.80, +0.70
and +0.86 decades (upper bounds; the D* queries not converged at six levels). At (1, D_A) first:""")
b='(2, D_A) was mid-run at the hand-back; (1, D*) and (2, D*) follow.'
assert s.count(b)==1,'b'
s=s.replace(b,'')
t=t[:i]+'\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
t=t.replace('**Running (2026-12-11, 06:25 UTC).** Builders WPF, WPP, WPE and PHI-F (its remaining sites; SCOPE-R packages F, P,\nE and the 𝒢^Φ speed-up), with stub inputs where WP-D will supply them; W-DEC. The two runs:',
 '**Running (2026-12-11, 08:00 UTC).** Builders WPP and WPE (SCOPE-R packages P and E, with stub inputs where WP-D will\nsupply them), PHI-F (its remaining sites), W-DEC, and the reader R-WPF. The two runs:')
open(p,'w').write(t)
