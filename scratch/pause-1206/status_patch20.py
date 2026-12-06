import textwrap, datetime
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
now=datetime.datetime.utcnow(); hm='%02d:%02d'%(now.hour,now.minute-now.minute%5)
rep('## Work in progress (2026-12-06, 19:00 UTC)','## Work in progress (2026-12-06, %s UTC)'%hm)
i=t.index('- R-PREFLIGHT, since 15:45 UTC'); j=t.index('- PHI-F, since 13:15 UTC',i)
t=t[:i]+t[j:]
i=t.index('- The reference rerun s1C_r')
t=t[:i]+bullet('WPF, WPP, WPE and WPH, since 19:35 UTC: the rest of the proved evaluation that can be built before the jets '
 'pass, with stub letters and couplings through the slab machinery\'s one provider interface, each validated against '
 'the evaluator in all four cases. WPF: the first-order constants, the recovery and W in their round-27 forms. WPP: the '
 'counts and the products of level four. WPE: the rates, first measuring in float whether the evaluator\'s rates pass '
 'the text\'s admissibility test and with what margin (the one package graded high risk, since a failure moves every '
 'target), then the rates on τ and the proved test. WPH: the closing, the targets and the re-pin by the appendix\'s '
 'rule, so that the re-pin is a run.')+t[i:]
rep('- The reference rerun s1C_r (layout B, M = 184): 13 of 30 columns done, the 14th near its end, about 4.7 h per column.',
    '- The reference rerun s1C_r (layout B, M = 184): 14 of 30 columns done, about 4.7 h per column.')
add=('R-PREFLIGHT (notes/reviews/R-PREFLIGHT.md): confirmed with the fixed copy, adopted as notes/reports/PREFLIGHT.md; '
 'three major findings, all on (1, D_A). PREFLIGHT\'s faces on τ-slabs missed the inner face\'s corner and used φ(u, v); '
 'the text\'s faces lower f by 0.071 decades more (rule row −21.20 / −20.95). Its 𝒢^Φ were node floats, so f can fall by '
 'up to 0.16 decades more and an element\'s factor by up to 0.27. The chart factor ×3.8 is already in 2𝒢^ϱ_ij, so the '
 'margin of 0.06 is withdrawn. Against an estimated B₃ ≈ 1.2 × 10⁻²⁴, the production\'s element (2,1) keeps 0.78 decades '
 'at the rule row (0.51 at the worst allowance), and every other option keeps 1.2 or more (the same-floor row 1.47, '
 'the front moved by 0.05 or 0.10 2.36 and 2.50). Decided by the coordinator (the author may overrule it): the re-pin of '
 '(1, D_A) waits for the proved figures and takes the rule row, as decision D1 has it; since the production keeps a '
 'positive margin under every option, nothing needs choosing now. ')
rep('**Done since 13:35.** ','**Done since 13:35.** '+add)
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
open(p,'w').write(t)
print(hm)
