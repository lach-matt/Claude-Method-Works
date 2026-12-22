import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
W=lambda s,**k: '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False,**k))
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
R=[('W-DEC (notes/reports/W-DEC.md; its reader R-W-DEC running):',
    'W-DEC (notes/reports/W-DEC.md, adopted from the fixed copy of R-W-DEC, notes/reviews/R-W-DEC.md: CONFIRMED WITH THE FIXED COPY):'),
   ('2,256 CPU-s from nothing and 673 more for a second, at most 1.04 GB.',
    '2,256 CPU-s from nothing and 673 more for a second, at most 1.04 GB. The reader reran the selftests, the final stage of the lowest W (equal to the last bit) and the targets, and checked every choice against the text: all admitted. Its two major findings: the ζ₁ bounds on 𝔲₁ were rounded to nearest rather than outward (fixed, adopted; W unchanged to the last bit), and the report called the lowest W a proved bound with every factor enclosed, when the letters, couplings, rates and leaf scalars in it are still FLOAT, so it is proved only in WPF\'s sense. Among its minor findings: the split of the node part depends on the order of the switches (switched first order first, the zeroth-order choices take 0.219 of the 0.358 and the first-order family only 0.009), so "all of the node part is first order" holds in W-DEC\'s order only; and with every cost counted at the rule row\'s leaf (the lowest W, R-PHI-C\'s full allowance and WPE\'s depth-2 rate cost, added as separate shifts) the margin there is −0.10 decades, +0.17 without the allowance (FLOAT throughout). A joint run through H, with the lowest W and the rates together, is what would settle the sign.')]
for a,b in R:
    assert s.count(a)==1, a[:50]
    s=s.replace(a,b)
t=t[:i]+W(s)+t[j:]
k=t.index('**Running (2026-12-11, '); e=t.index(' The two runs:',k)
t=t[:k]+'**Running (2026-12-11, 14:50 UTC).** WPE-K, which looks for rates admissible between the nodes at less cost in φ than the fit on cells, and measures κ and κ′ (the text leaves them in (0, 1/4]).'+t[e:]
# rewrap the running header paragraph line (it ends at the first bullet)
k=t.index('**Running (2026-12-11, '); e=t.index('\n- ',k)
t=t[:k]+W(t[k:e])+t[e:]
open(p,'w').write(t)
