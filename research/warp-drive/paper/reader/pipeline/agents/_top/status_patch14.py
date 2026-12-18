import textwrap
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a))
    t=t.replace(a,b)
def bullet(s):
    l=textwrap.wrap(s,width=118,break_long_words=False,break_on_hyphens=False)
    return '- '+l[0]+'\n'+''.join('  '+x+'\n' for x in l[1:])
def para(s):
    return '\n'.join(textwrap.wrap(s,width=120,break_long_words=False,break_on_hyphens=False))+'\n'
rep('## Work in progress (2026-12-06, 14:10 UTC)','## Work in progress (2026-12-06, 15:55 UTC)')
i=t.index('- PREFLIGHT (work package A of SCOPE-R), since 06:05 UTC'); j=t.index('- PHI-G, since 13:15 UTC',i)
t=t[:i]+bullet('R-PREFLIGHT, since 15:45 UTC: the independent reader of PREFLIGHT (below), re-running a sample of its '
 'evaluator runs and setting out, without choosing, the options for the one re-pin of (1, D_A) with the production\'s '
 'margin at each.')+t[j:]
i=t.index('- PHI-G, since 13:15 UTC'); j=t.index('- PHI-F, since 13:15 UTC',i)
t=t[:i]+bullet('R-PHI-G, since 15:50 UTC: the independent reader of PHI-G (below).')+t[j:]
add=('PREFLIGHT (notes/reports/PREFLIGHT.md): where the targets land once the proved route replaces the floats, measured '
 'in float with COMB27\'s evaluator (64 runs). Every f pin moves down, by 0.43 to 0.61 decades, almost all of it the '
 'numbers 𝒢^Φ in place of the program\'s conversion; K₃ floored at its proved lower bounds costs ϱ 0.10 and 0.15 decades '
 'in (1, D_A) and (1, D*); the faces on τ-slabs, one option per slab and a finer x grid move little. Provisional rule '
 'rows (f/10 / ϱ_t): −21.13 / −21.09, −19.98 / −19.98, −28.31 / −28.05 and −24.98 / −25.00 for (1, D_A), (2, D_A), '
 '(1, D*), (2, D*). The offset SCOPE-R could not trace is four constants the evaluator forms as maxima over its lists '
 'where the text forms them per row; the records are conservative by 0.008 to 0.016 decades. The production keeps about '
 'seven decades on f; on ϱ its worst element in (1, D_A), (2,1), keeps 1.26 decades at the present pin and 0.64 at the '
 'new rule row (0.06 if a chart factor ×3.8 applies in full), 1.2 to 2.5 at the other rows; p = 52 is not what binds, '
 'the element\'s own part at M = 184 is, and it is not yet certified. In D* the present targets would need p of 57–58 '
 'and 60–62, two more than sized. Which row to pin is left open. PHI-G (notes/reports/PHI-G.md): on each U_ij the '
 'approximant is the seed plus (v − ½)⁴ times the element\'s Chebyshev sum, blended with its neighbour\'s on the '
 'transition strips; an adapter encloses it in each element\'s own chart for the 𝒢^Φ code, tested on a small complete '
 'case of the rule (node values to 0.09 of the rounding bound, 4,000 derivative checks, a negative control) and on '
 'segment 0\'s element file (checksum, digest and all 30,414 records). Every element of every case needs targets at the '
 'program\'s tilt. 𝒢^ϱ_ij on the production\'s approximant: 18 to 23 CPU-s per cell, 26 to 33 CPU-hours for (1, D_A), '
 'ready to run once the case file exists. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
