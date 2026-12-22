import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='PHI-F (notes/reports/PHI-F.md; its reader R-PHI-F running):'
assert s.count(a)==1
s=s.replace(a,"""PHI-F (notes/reports/PHI-F.md, adopted from the fixed copy of R-PHI-F, notes/reviews/R-PHI-F.md: CONFIRMED WITH THE
FIXED COPY, no major finding; the adopted code is the reader's fixed copy, whose selftest now asserts the fast path
against the full one and rejects a scrambled Ball word, and whose values equal PHI-F's):""")
b='PHI-F is measuring them with the code frozen.'
assert s.count(b)==1
s=s.replace(b,b+""" The reader reran every changed path and figure: the old settings reproduce the adopted code bit for bit (2,856
values), the ρ⁻¹ tables and the t-cliff reproduce, and so do the fit and the 293 and 288 CPU-h; its two minor findings
are a selftest that could not catch a fault in the Ball words (fixed) and a claim of bitwise equality across batch
sizes that holds only to one ulp; and the μ = 1 range's factor of two is the day's load, not the kind of site, so the
lower figure, about 37 CPU-h, stands.""")
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
t=t.replace('W-DEC; reader R-PHI-F. The two runs:','W-DEC. The two runs:')
open(p,'w').write(t)
