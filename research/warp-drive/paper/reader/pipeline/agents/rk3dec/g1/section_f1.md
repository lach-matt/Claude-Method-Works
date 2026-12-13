## s_η0, s_ρ and the Σ^Π clamp (the coordinator's third added question)

The question: R-WP-F1 (notes/reviews/R-WP-F1.md, 3e10ab79) finds (a) s_ρ = 3.586·10¹⁰ with the text's k₁, 8.7 times the
evaluator's stub 4.109·10⁹ (FLOAT); (b) no producer for s_η0, so η₀^♯ has no proved lower bound (WP-F2 has started on
it); (c) Σ^Π failing closed on store-served cells, a NaN that a clamp at 0 removes. Does the rule at DONE.json, B or a
retol, depend on s_η0, through η₀^♯ or otherwise; and if so, must it wait for WP-F2?

**Where s_η0 enters the evaluator.** Once: η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/e^les) with e^les = 4 s_η0
(levelM_pf7c.py 265be42a l.2767; les from the C_s0 tables, l.2416–2422). η₀^♯ then enters one place:
rt1 = log(1 − split) + log ε − log(c_r·cvr + e_Mc·η₀^♯) (l.2780), in a denominator, so a larger s_η0 can only raise rt1.
f = log split + log ε − log conv (l.2778) has no η₀^♯, nor have rt2 and rt3. In the rule records of my B runs e_Mc·η₀^♯ is 5·10⁻¹² of
c_r·cvr (RB, x 0.95), 1·10⁻¹² (RBS, x 0.95) and 7·10⁻¹⁴ (RBG, x 0.3), so η₀^♯ moves rt1 by about one part in 10¹¹.

**Measured (run RBS).** To test this rather than argue it, I reran the B line (θ 0.6875, split 0.8, K₃ 21,380.24) with
s_ρ multiplied by 8.7 (R-WP-F1's (a)) and s_η0 by 10⁵, through code_fix/levelM_pf7c_rs.py (d00b16d0). It is
levelM_pf7c_rrow.py with two factors, PF_SRHO and PF_SETA0, added to the evaluator's log s_ρ and log s_η0 terms (lrs_ and
les_) and nothing else; driver eval/scrS.sh (1d990693). Output eval/levelV_s1_4_-2.0_vq_dDK_RBS.json (c1f997a5),
compared with RB in eval/xm_RB_RBS.txt (ca4316ba); about 4 CPU-min, 26.2 min wall. f and ϱ_t are identical to RB's at
all twelve x (difference 0.0000). In the rule record (x 0.95) the third term of η₀^♯ now binds: log₁₀ η₀^♯ falls from
−17.66 to −18.29, and rt1 stays at −19.4310 to the last digit printed. rt3 falls from −15.586 to −16.526, still 3.18
decades above ϱ there (it was 4.12).

**Answer on s_η0.** The rule's decision between B and a retol, items 1 and 2, does not depend on s_η0: ϱ_t and f do not
contain it (beyond the negligible and favourable term above). s_η0 enters only item 2a, the data condition η₀ ≤ η₀^♯
(lem:appc-data), and there it can couple to K₃. Once the third term binds, η₀^♯ = 𝔰₁/(4 s_η0), and 𝔰₁ is proportional to
1/K₃ at fixed x (l.2671–2680), so B's η₀^♯ is then 0.72–0.75 decade below A's. The third term binds when
s_η0 > 𝔰₁/(4 · 2.13·10⁻¹⁸) with the case file's R₀: on the B line's own 𝔰₁ that is 4.4·10¹⁰ at the front maximum
(x 0.005, 𝔰₁ 3.74·10⁻⁷) and 2.6·10¹² at the floor row (x 0.3, 2.25·10⁻⁵), 130 and 7,900 times the stub's 3.33·10⁸.
R-WP-F1's 2.71·10⁹ uses R-SCOPE-W's maxlev 𝔰₁, 5,040 times below the model's and below any 𝔰₁ on the B line. With G's
larger R₀ the middle term is smaller and the third binds later.

Binding is not failing. 2a fails only if 𝔰₁/(4 s_η0) < 10^0.5·η₀, that is s_η0 > 𝔰₁/(4·10^0.5·η₀). With S-DATA's
η₀ ≈ 10⁻³¹ (estimated), that bound is 3·10²³ at the front maximum and 1.8·10²² even at R-SCOPE-W's maxlev 𝔰₁: 13 to 15
decades above the stub.

So the rule need not wait for WP-F2. It can be applied at DONE with 2a in conditional form: keep B (or the chosen
tolerance) subject to s_η0 ≤ 𝔰₁(r)/(4·10^0.5·η₀), and check that one inequality when WP-F2 gives s_η0. If WP-F2's s_η0
were above it, 2a would become a K₃ criterion. A retol to tol then raises η₀^♯ by log₁₀(K₃_B/K₃_tol), and item 3 takes
the loosest tolerance at which 2a holds too. Before 2a is a proof, it also needs lem:appc-data's enclosure of η₀ in place
of S-DATA's estimate; that is pending:computational-appc-data-1a, not WP-F2.

**s_ρ (R-WP-F1's (a)).** s_ρ does enter the decision. rt3 = log(𝔰₁/(4 s_ρ)) (l.2768) is one of ϱ's three terms, and it
falls with K₃ through 𝔰₁. On the B line rt3 stands 4.12 decades above ϱ at x 0.95 (RB's rule record) and 3.30 at x 0.3
(RBG's); the evaluator does not record it at the front maximum. RBS settles it for the B line at θ 11/16: with s_ρ ×8.7, ϱ_t and f are unchanged at all
twelve x, the front maximum included, so rt3 stays above ϱ everywhere on the line (by 3.18 decades at x 0.95; at the
front maximum by an amount the evaluator does not print). It is not settled for the θ 5/8 rows, where K₃ reaches 60,750
and 𝔰₁ is about 2.8 times smaller, which puts rt3 about 0.45 decade lower (estimated, not run). So item 1 reads ϱ_t with s_ρ as H will take it
(H takes s_ρ from F1c's cinf_k.json, R-WP-F1 l.463): q_s = s_ρ/4.109·10⁹, through PF_SRHO in
code_fix/levelM_pf7c_rs.py (d00b16d0) and eval/scrS.sh (1d990693). R-WP-F1's cheapest sound narrowing, an upper end of
R per cell in PORT-B (about 175 CPU-s), lowers q_s if it is run before DONE.

**Σ^Π (R-WP-F1's (c)).** Not an input of the rule. It matters to the runs that feed the rule's inputs on store cells,
F's at step 5.9 and anything else that evaluates Σ^Π there. They need the clamped provider once R-WP-PROV2 has installed
it, or they fail closed.
