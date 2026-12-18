import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
W=lambda s,**k: '\n'.join(textwrap.wrap(' '.join(s.split()),width=120,break_long_words=False,break_on_hyphens=False,**k))
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
R=[('WPE (notes/reports/WPE.md; its reader R-WPE running):',
    'WPE (notes/reports/WPE.md, adopted from the fixed copy of R-WPE, notes/reviews/R-WPE.md: CONFIRMED WITH THE FIXED COPY):'),
   ('The finding that matters: rates fitted at the nodes fail between them in every case (sup λ 1.049, 1.093, 1.146, 1.176), so rates taken at the nodes and tested on cells, as SCOPE-R planned, cannot pass at any refinement.',
    'The finding that matters: the rates of that node program fail between the nodes in every case (sup λ 1.049, 1.093, 1.146, 1.176), so rates taken from it and tested on cells, as SCOPE-R planned, cannot pass at any refinement. The cause, as the reader corrected it, is the program\'s knots, not fitting at nodes as such: it puts its knots at the v-nodes but constrains the rates at τ₂ = v_j + κ(u_i + 10), so it pushes knots down that enter only through interpolation weights, and a_i becomes a sawtooth; the evaluator\'s rates in its own reading pass between the nodes on the stub. The direction holds under four models of the data between the nodes, the size does not.'),
   ('so a uniform depth-3 cover needs several jobs or an adaptive one.',
    'so a uniform depth-3 cover needs several jobs or an adaptive one. The reader re-derived the md5s, both node margins, the selftests, the four sup λ with its own code, the cell fits and their costs, and the evaluator run at (1, D_A) with the depth-2 rates, all equal. Its one major finding: the per-cell test took the rates\' minima over binary64 roundings of each cell\'s exact τ-range, so in about a fifth of the cells they exceeded the true minimum by up to 1.3 × 10⁻¹⁵ relative and were not proved lower bounds; the fix (adopted) takes them exactly and changes no figure. Among its minor findings: κ = κ′ = 1/100 is the evaluator\'s choice, the text leaves κ, κ′ in (0, 1/4]; a remark of the text admits the evaluator\'s untilted reading for the linear proposition but not for the rate hypothesis; and the fit on cells has no selftest yet. Since the failure is the knots\', a node program with knots where it constrains might cost less than the fit on cells; that was not measured.')]
for a,b in R:
    assert s.count(a)==1, a[:50]
    s=s.replace(a,b)
t=t[:i]+W(s)+t[j:]
old='**Running (2026-12-11, 13:05 UTC).** the readers R-WPE and R-W-DEC. The two runs:'
assert t.count(old)==1
t=t.replace(old,'**Running (2026-12-11, 13:10 UTC).** The reader R-W-DEC. The two runs:')
open(p,'w').write(t)
