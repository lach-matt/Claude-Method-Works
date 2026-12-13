import textwrap,re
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
rep('## Work in progress (2026-12-06, 05:20 UTC)','## Work in progress (2026-12-06, 06:10 UTC)')
# replace SCOPE-R running bullet
i=t.index('- SCOPE-R, since 05:15 UTC'); j=t.index('- The reference rerun s1C_r',i)
t=t[:i]+bullet('PREFLIGHT (work package A of SCOPE-R), since 06:05 UTC: in floating point, the targets the proved route '
 'can reach, before anything is proved: K₃ in (2, ·) and its sensitivity in every case, f re-formed with the numbers '
 '𝒢^Φ, the options fixed per τ-slab, a finer grid of x, the offset SCOPE-R could not trace, and the production\'s margin '
 'against the provisional targets.')+bullet('PORT-B (work package B), since 06:05 UTC: the ports from index Π to ℵ that '
 'need no letters, proved in Ball arithmetic per cell: 𝔨_dir^Λ and its use in C₁, the counts by kind, the third way of '
 'C_S^Ω with |D̂T| enclosed, ϰ₀, the transport pairs, and seed 1\'s order-2 table.')+t[j:]
# Done paragraph: prepend SCOPE-R
done=('**Done since 13:35.** SCOPE-R (notes/reports/SCOPE-R.md): what it takes to prove Appendix C\'s targets after '
 'round 27. Of 40 rows of constants 8 are proved, 2 proved apart from float letters, 5 built for round 24\'s index Π and '
 'needing a port, 16 float only and 8 not built. Two findings: the evaluator\'s K₃ is the growth model\'s float, below '
 'RIG-LIE2\'s proved lower bounds in (1, D_A) and (1, D*) (×1.38 and ×1.24), and floored there it costs ϱ about 0.09 and '
 '0.15 decades; and f is still formed with 7^(j′/2) √15 ρ⁻¹ (as the appendix says), where the numbers 𝒢^Φ raise 𝒞_f by '
 '0.43 to 0.62 decades (P-RES2\'s figures). So the printed pins cannot be proved as they stand; they move once, to the '
 'proved figures. The letters, the couplings and a proved 𝒢^Φ need the same order-five jets on the same cells; the '
 'letter-free ports can be built now; only S5 needs the production. About 110 to 620 core-hours in all, 80 to 520 of '
 'them the jets pass. The certificates\' known margin is large: in (1, D_A) B₃ = 1.13 × 10⁻²³ against ϱ_t = 3.4 × '
 '10⁻²¹, so the production is not expected to change. Adopted as the working plan (coordinator, 2026-12-06; the author '
 'may overrule it): the targets are proved as they will be and re-pinned once from the proved figures by the same rule '
 '(bound/10, rounded down), with a provisional re-pin from PREFLIGHT only if the certificates must start first; the K₃ '
 'cover becomes one jets pass for the letters, the couplings and 𝒢^Φ together; for D* a fallback through the Π bounds '
 'exists (about 0.15 and 0.05 decades lost), none for D_A. ')
rep('**Done since 13:35.** ',done)
# rewrap Done paragraph
i=t.index('**Done since 13:35.**'); j=t.index('\n\n',i)
t=t[:i]+para(' '.join(t[i:j].split())).rstrip('\n')+t[j:]
nxt=('**Next, in order.** PREFLIGHT and PORT-B beside production; then, still beside it, the slab machinery for the face '
 'integrals and the first-order code with stub letters. Production segments 1 to 5, then the jets pass (the K₃ cover with '
 'the couplings and 𝒢^Φ); the rates on τ, the first order, the products and face integrals with proved inputs, the '
 'aggregate and the one re-pin; S5 on the production\'s elements; the post-processing of s1C_r and the v-strip against '
 'the target; the D* pilots; the merge of Appendix C; then the rebuild of PAPER.md and the PDF.')
i=t.index('**Next, in order.**'); j=t.index('\n\n',i)
t=t[:i]+para(nxt).rstrip('\n')+t[j:]
open(p,'w').write(t)
