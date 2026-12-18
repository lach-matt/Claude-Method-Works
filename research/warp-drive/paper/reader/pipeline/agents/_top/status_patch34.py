import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
W=lambda s,**k: '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False,**k))
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
b='with the store at 0.2 to 1.1 GB.'
assert s.count(b)==1 and s.endswith(b)
s=s+""" WPE (notes/reports/WPE.md; its reader R-WPE running): the rate test of def:tl5-hf-rates for (𝔅_N, E_o^N, E_i^N),
measured in float on the stub, and the proved per-cell test built. Every figure is FLOAT and none is a bound. Read as the
text reads the rates (at τ, with the tilt, on D^κ), the evaluator's own rates fail at the nodes in three cases of four
(λ_max 1.067, 1.110, 0.999, 1.112), because a_i is not monotone and the remark on nondecreasing rates does not apply;
re-solved as piecewise-linear functions of τ they pass at the nodes in all four, with almost no slack (λ_max 0.99878,
0.99540, 0.99635, 0.99909). The finding that matters: rates fitted at the nodes fail between them in every case (sup λ
1.049, 1.093, 1.146, 1.176), so rates taken at the nodes and tested on cells, as SCOPE-R planned, cannot pass at any
refinement. Fitting the rates on the cells of the cover instead passes the per-cell test on every cell by construction
(0 failures over 3,233 to 22,656 cells, at depths 1 and 2, in all four cases), at a cost in φ of 12 to 15 % over the node
rates at depth 1 and 6 to 8 % at depth 2, roughly halving as the cell side halves. Through the evaluator, the depth-2
rates move f by −0.195, −0.165, +0.122 and −0.159 decades and ϱ by −0.320, −0.274, +0.122 and −0.159 (in D_A the rule
raises x one level), and a 1 % rate margin costs 0.031 to 0.086 decades more; depth 3 would recover about 0.08 to 0.29
decades of f (estimated). So the proved rate test turns on how small WP-D's cells are and how tight its enclosures are,
and at (1, D_A) its cost adds to the rise in W. WP-D must hand over, per cell and leaf piece, 43 upper ends (27 in the
reduced form) and 6 lower ends, the m = 0 ones tight, on a cover that reaches u* (the evaluator's grid stops 0.023 short
in D_A). Costs: 105 to 229 CPU-s an evaluator run (at most 1.85 GB), 1.3 ms a cell for the per-cell test, and about
40,000 cells per 2.5 GB job for the fit (estimated), so a uniform depth-3 cover needs several jobs or an adaptive one."""
t=t[:i]+W(s)+t[j:]
old='**Running (2026-12-11, 11:45 UTC).** WPE (SCOPE-R package E, with stub inputs where WP-D will supply them) and W-DEC.\nThe two runs:'
assert t.count(old)==1
t=t.replace(old,'**Running (2026-12-11, 12:10 UTC).** W-DEC and the reader R-WPE. The two runs:')
open(p,'w').write(t)
