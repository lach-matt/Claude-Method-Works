import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
W=lambda s,**k: '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False,**k))
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='WPP (notes/reports/WPP.md; its reader R-WPP running):'
assert s.count(a)==1
s=s.replace(a,'WPP (notes/reports/WPP.md, adopted from the fixed copy of R-WPP, notes/reviews/R-WPP.md: CONFIRMED WITH THE FIXED COPY):')
b='projected to 0.3 to 0.7 CPU-h at K = 200.'
assert s.count(b)==1 and s.endswith(b)
s=s.replace(b,b+""" The reader reran the selftest, the validation in all four cases and the end-to-end S_F at (2, D_A), every
figure equal, and found nothing FLOAT labelled PROVED. Its one major finding: the provider's per-request path cached
builds under the address of a cell set it did not keep, so a new set at a reused address could get the old set's values
(43 wrong answers in a test of 60 short-lived sets); no reported figure is affected, and the fix, adopted, gives none and
leaves the selftest unchanged. Its minor findings: the sign of the 𝔵^ψ difference is certain, not likely, since the run's
maximum includes the chosen point; the reading of 𝔨_B also needs 𝔨_B ≥ 𝔤₁, which holds at every node (𝔷 ≥ 2.83) but
wants one sentence in def:tl5-hfaleph-constants, and forming 𝔮 by 𝔮^Ξ wants a clause at the end of (a) of its lemma,
both noted for the text; and the cost projection, scaled by new cells rather than refinements, gives about 0.3 to 1.4
CPU-h at K = 800 against 1.1 to 3.6, with the store at 0.2 to 1.1 GB.""")
t=t[:i]+W(s)+t[j:]
old='**Running (2026-12-11, 09:50 UTC).** WPE (SCOPE-R package E, with stub inputs where WP-D will supply them), W-DEC and the\nreader R-WPP. The two runs:'
assert t.count(old)==1
t=t.replace(old,'**Running (2026-12-11, 10:20 UTC).** WPE (SCOPE-R package E, with stub inputs where WP-D will supply them) and W-DEC.\nThe two runs:')
def bullet(t,start,a,b):
    i=t.index(start); j=t.find('\n- ',i+1); k=t.find('\n\n',i)
    j=min(x for x in (j,k) if x!=-1)
    s=' '.join(t[i+2:j].split()); assert s.count(a)==1, a
    s=s.replace(a,b)
    return t[:i]+W(s,initial_indent='- ',subsequent_indent='  ')+t[j:]
t=bullet(t,'- The reference rerun s1C_r','15 of 30 columns done at the checkpoint it resumed from','16 of 30 columns done (the sixteenth at 10:12 UTC, with its checkpoint)')
t=bullet(t,'- Production of (1, D_A).','Segment 1 had 124 of its 240 cells at 19:35 UTC.','Segment 1 had 223 of its 240 cells at 10:12 UTC.')
open(p,'w').write(t)
