import sys
p='g1/section_f1.md'; t=open(p,encoding='utf-8').read()
old="""On my B runs e_Mc·η₀^♯ is 1.5·10⁻¹⁰ (RB)
and 6·10⁻¹³ (RBG) against c_r·cvr = 8.8, so η₀^♯ moves rt1 by less than one part in 10¹⁰."""
new="""In the rule records of my B runs e_Mc·η₀^♯ is 5·10⁻¹² of
c_r·cvr (RB, x 0.95), 1·10⁻¹² (RBS, x 0.95) and 7·10⁻¹⁴ (RBG, x 0.3), so η₀^♯ moves rt1 by about one part in 10¹¹."""
assert t.count(old)==1; t=t.replace(old,new)
rbs="""**Measured (run RBS).** To test this rather than argue it, I reran the B line (θ 0.6875, split 0.8, K₃ 21,380.24) with
s_ρ multiplied by 8.7 (R-WP-F1's (a)) and s_η0 by 10⁵, through code_fix/levelM_pf7c_rs.py (d00b16d0). It is
levelM_pf7c_rrow.py with two factors, PF_SRHO and PF_SETA0, added to the evaluator's log s_ρ and log s_η0 terms (lrs_ and
les_) and nothing else; driver eval/scrS.sh (1d990693). Output eval/levelV_s1_4_-2.0_vq_dDK_RBS.json (c1f997a5),
compared with RB in eval/xm_RB_RBS.txt (ca4316ba); about 4 CPU-min, 26.2 min wall. f and ϱ_t are identical to RB's at
all twelve x (difference 0.0000). In the rule record (x 0.95) the third term of η₀^♯ now binds: log₁₀ η₀^♯ falls from
−17.66 to −18.29, and rt1 stays at −19.4310 to the last digit printed. rt3 falls from −15.586 to −16.526, still 3.18
decades above ϱ there (it was 4.12)."""
assert t.count('@@RBS@@')==1; t=t.replace('@@RBS@@',rbs)
rho="""RBS settles it for the B line at θ 11/16: with s_ρ ×8.7, ϱ_t and f are unchanged at all
twelve x, the front maximum included, so rt3 stays above ϱ everywhere on the line (by 3.18 decades at x 0.95; at the
front maximum by an amount the evaluator does not print). It is not settled for the θ 5/8 rows, where K₃ reaches 60,750
and 𝔰₁ is about 2.8 times smaller, which puts rt3 about 0.45 decade lower (estimated, not run)."""
assert t.count('@@RBSRHO@@')==1; t=t.replace('@@RBSRHO@@',rho)
open(p,'w',encoding='utf-8').write(t)
r='review_draft.md'; d=open(r,encoding='utf-8').read()
anc='## The decision rule at DONE.json (for the coordinator)'
assert d.count(anc)==1 and '## s_η0, s_ρ and the Σ^Π clamp' not in d
d=d.replace(anc, t.rstrip('\n')+'\n\n'+anc)
open(r,'w',encoding='utf-8').write(d)
print('ok')
