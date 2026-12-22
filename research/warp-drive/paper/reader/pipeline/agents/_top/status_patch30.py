import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
i=t.index('**Done since the resumption.**'); j=t.index('\n\n',i)
s=' '.join(t[i:j].split())
s=s+""" WPP (notes/reports/WPP.md; its reader R-WPP running): the products P1–P4 and the coefficients M4 (𝔞_o, 𝔞_i and the
four 𝔟's) in Ball arithmetic behind SLAB-G's provider interface; with the evaluator's own inputs all 119 quantities
contain the evaluator's value at every node in all four cases (worst relative difference 3.7 × 10⁻¹⁴), and every
difference left is the evaluator's choice, each on the safe side: its 𝔤₁ = 1.02 where the text has 1 + 2𝔰_♭ (the
text's lowers C_P⁰ by about 1.9 %), and 𝔵^ψ and 𝔵^ψ_q taken as maxima over the run rather than at the chosen point.
Three of its forms are readings rather than quotations (𝔨_B as max(𝔷, 𝔤₁), 𝔮_(jj′) by its bound 𝔮^Ξ, the P3 items as
the coefficient triples of the proof of thm:tl5-hfaleph4), which the evaluator shares, so the reader judges them against
the text. Decided by the coordinator (the author may overrule it): the proved evaluation uses the text's 𝔤₁ = 1 + 2𝔰_♭
in every case. The proved S_F at K = 50 with WPP in the loop takes 210 to 400 CPU-s a case, projected to 0.3 to 0.7
CPU-h at K = 200."""
t=t[:i]+'\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+t[j:]
t=t.replace('**Running (2026-12-11, 08:25 UTC).** Builders WPP and WPE (SCOPE-R packages P and E, with stub inputs where WP-D will\nsupply them), PHI-F (its remaining sites) and W-DEC. The two runs:',
 '**Running (2026-12-11, 09:45 UTC).** WPE (SCOPE-R package E, with stub inputs where WP-D will supply them), PHI-F (its\nremaining sites), W-DEC and the reader R-WPP. The two runs:')
open(p,'w').write(t)
