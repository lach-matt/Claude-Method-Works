import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='WPF, all four cases (notes/reports/WPF.md; its reader R-WPF running):'
assert s.count(a)==1
s=s.replace(a,"""WPF, all four cases (notes/reports/WPF.md, adopted from the fixed copy of R-WPF, notes/reviews/R-WPF.md: CONFIRMED
WITH THE FIXED COPY; the reader reran validate, the selftests, the branch and bound and one proved-parts run, every key
equal; one major finding, that the runs took 𝔤₁ = 1.0006, the text's only at (1, D_A), so at (1, D*), where the text's
is 1.002, C_P⁰ was 6 × 10⁻⁴ decades below the text's; fixed in the code and rerun, no W moves by more than 2 × 10⁻¹⁶
decades; and one minor, two validation rows that were consistency checks, relabelled, with a selftest mutant moved to an
independent row):""")
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
t=t.replace('PHI-F (its remaining sites), W-DEC, and the reader R-WPF. The two runs:','PHI-F (its remaining sites) and W-DEC. The two runs:')
open(p,'w').write(t)
