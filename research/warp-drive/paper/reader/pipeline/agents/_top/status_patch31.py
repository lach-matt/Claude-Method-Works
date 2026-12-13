import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='Seventeen ordinary sites at μ = 1 and four at the case μ remain to be measured, and PHI-F is measuring them with the code frozen.'
assert s.count(a)==1
s=s.replace(a,"""The remaining sites were measured in an addendum, appended to the report after its own confirm read
(notes/reviews/R-PHI-F-addendum.md: CONFIRMED WITH THE FIXED COPY): the minimum was never above the old form over 288
more values, the fast path loosened the 2⁻⁴ cells by at most 0.28 and 0.46 %, and at today's load the μ = 1 run costs 36
to 39 CPU-h and the case-μ run at most about 181 at the default widths; but doubling the t half-width costs a median ×1.13
at μ = 1 and up to ×1.81 at one site, so the default widths stand for both runs.""")
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
t=t.replace('**Running (2026-12-11, 09:20 UTC).** WPE (SCOPE-R package E, with stub inputs where WP-D will supply them), PHI-F (its\nremaining sites), W-DEC and the reader R-WPP. The two runs:',
 '**Running (2026-12-11, 10:00 UTC).** WPE (SCOPE-R package E, with stub inputs where WP-D will supply them), W-DEC and the\nreader R-WPP. The two runs:')
open(p,'w').write(t)
