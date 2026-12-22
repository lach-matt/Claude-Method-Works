import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='WPH (notes/reports/WPH.md; its reader R-WPH running):'
assert s.count(a)==1
s=s.replace(a,'WPH (notes/reports/WPH.md, adopted from the fixed copy of R-WPH, notes/reviews/R-WPH.md: CONFIRMED WITH THE FIXED\nCOPY, no major finding):')
b='little or nothing would remain.'
assert s.count(b)==1
s=s.replace(b,"""little or nothing would remain. R-WPH measured it: the element targets move one for one with the ϱ pin, so element
(2,1)'s margin falls from 1.26 to 0.64 decades at the present pin (0.37 after the allowance), and at the rule row's
leaf, if the same fall applies there (W was not measured at that leaf), from 0.78 to 0.15 to 0.17 (−0.10 to −0.12 after
the allowance); the floor set by p = 52 keeps about one decade.""")
c='closing\'s budget is split, so H takes it as an explicit policy.'
assert s.count(c)==1
s=s.replace(c,c+""" R-WPH's three minor findings: the cause of the 𝔰₁ excess is the float 𝔰₁ itself on all 18 rows (the tolerance acts
on 15); the claimed agreement "within 4 ulps" was not established and is restated after a 60-digit comparison (largest
residual 1.07 × 10⁻¹⁴; no row or pin moves); and the selftests' list of what they do not cover was incomplete.""")
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
t=t.replace('W-DEC; readers R-PHI-F and R-WPH. The two runs:','W-DEC; reader R-PHI-F. The two runs:')
open(p,'w').write(t)
