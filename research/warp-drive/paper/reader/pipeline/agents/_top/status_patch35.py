import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
W=lambda s,**k: '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False,**k))
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
b='so a uniform depth-3 cover needs several jobs or an adaptive one.'
assert s.count(b)==1 and s.endswith(b)
s=s+""" W-DEC (notes/reports/W-DEC.md; its reader R-W-DEC running): the proved W's rise at (1, D_A), +0.6314 decades over
the record, splits exactly into five steps: the record's maximum node outside D^κ (−0.109) and the text's φ in place of
the evaluator's (+0.090), both WPF's findings about the record; PORT-B's choices and letter-free parts at the nodes
(+0.358); PORT-B's face tables (+0.047); and the query's cells (+0.245). All of the node part is first order: PORT-B
reuses its zeroth-order forms with ℓ_γ = 0 where the evaluator has its own forms with L per face (+0.217), a coarse 𝔷′
and 𝔯_♯ table (+0.105), and one s_u for 𝔲₁ (+0.034); 𝔲₀, t, the zeroth-order forms, 𝔥 and 𝔤₁ move W by at most 10⁻⁴,
since 𝔨_rec leads at the W node. Every evaluator choice is admissible under the text. New proved choices, each behind a
switch whose old setting reproduces WPF bit for bit and each selftested with a negative control (order-2 enclosures per
cover cell near u*, interpolant factors on 𝔲₀ and 𝔲₁, 𝔶₀^h = 10⁻⁶μ⁻², a refined cover), bring the lowest proved W to
11.5914 at WPF's leaf (+0.294 over the record, −0.337 against WPF) and 11.5887 at the rule row's leaf (+0.295 over its
record), where it settles: refinement stops lowering it after four rounds, and what remains above the node floor is the
corner's 𝔨_rec, not cell width. With it, by WPH's relation and the evaluator's rates (FLOAT), the (1, D_A) pins are
(−20.76, −20.91), 0.29 decades below the printed ones; element (2,1)'s margin is 0.97 decades at the present pin (0.70
after R-PHI-C's allowance, 0.65 with WPE's depth-2 rate cost, 0.38 with both), and 0.49 at the rule row's leaf (0.22
after the allowance, and below zero if WPE's rate cost applied there in full; it was not measured jointly). The largest
lever left is a first-order family with L per face, worth 0.07 to 0.15 decades at the nodes and not yet in the proved
code. At (2, D_A) the same choices explain the rise (+0.86 over the record) with the same anatomy. A leaf costs about
2,256 CPU-s from nothing and 673 more for a second, at most 1.04 GB."""
t=t[:i]+W(s)+t[j:]
old='W-DEC and the reader R-WPE. The two runs:'
assert t.count(old)==1
t=t.replace(old,'the readers R-WPE and R-W-DEC. The two runs:')
k=t.index('**Running (2026-12-11, '); e=t.index(' UTC).**',k)
t=t[:k]+'**Running (2026-12-11, 13:05'+t[e:]
open(p,'w').write(t)
