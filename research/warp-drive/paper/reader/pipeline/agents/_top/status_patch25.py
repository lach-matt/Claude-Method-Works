import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
a='PHI-F is measuring them with the code frozen.'
assert s.count(a)==1
s=s.replace(a,a+""" WPH (notes/reports/WPH.md; its reader R-WPH running): H, the aggregate, the closing chain and the re-pin in
exact interval arithmetic, reproduces COMB27's rule rows, same-floor rows and pins exactly in all four cases and at both
c_r, with 61 selftests passing. Its finding that matters: in D_A the closing binds by only 0.011 decades, so a rise in W
passes almost wholly into the targets. With WPF's proved letter-free W (+0.6314 decades over the record) the (1, D_A)
pins fall from (−20.47, −20.62) to (−21.09, −21.24), A1 still holding (FLOAT: letters stub, other inputs the
evaluator's); against the pre-flight's margin of 0.78 decades on ϱ at the production's element (2,1) at the rule row
(less up to 0.27 for an allowance), little or nothing would remain. Since the rise appears already at the nodes, where
there is no cell width (0.08 to 0.59 decades per quantity), it comes chiefly from the proved code's choices against the
evaluator's per-node optima (𝔲₀, the face form, 𝔶₀^h, 𝔥, 𝔰₁), and so may be partly recoverable; W-DEC was launched to
decompose it, to check each choice's admissibility under the text, and to find the lowest proved W. Smaller findings:
the evaluator's float 𝔰₁ misses the 𝔵 condition by up to 1.3 × 10⁻¹⁶ on 18 recorded entries (no pin moves); the
pre-flight's rounding of a pin could round up by 10⁻¹¹ decades (none affected); the appendix does not state how the
closing's budget is split, so H takes it as an explicit policy.""")
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
k='**Running (2026-12-11, 05:42 UTC).** Five builders: WPF, WPP, WPE, WPH and PHI-F (SCOPE-R packages F, P, E, H\nand the 𝒢^Φ speed-up), with stub inputs where WP-D will supply them. The two runs:'
assert t.count(k)==1
t=t.replace(k,'**Running (2026-12-11, 06:25 UTC).** Builders WPF, WPP, WPE and PHI-F (its remaining sites; SCOPE-R packages F, P,\nE and the 𝒢^Φ speed-up), with stub inputs where WP-D will supply them; W-DEC; readers R-PHI-F and R-WPH. The two runs:')
open(p,'w').write(t)
