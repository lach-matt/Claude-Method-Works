# P-GRD23 notes
- started 2026-12-04; brief read. HEAD 53c235fc.
- Brief's G0w section refs off by one: threshold table is §G0w.1 (G0w.md:185-197), prices §G0w.3 (269-348). Cite exactly.
- Reference solver PID 351 (solver_qd_fix s1C.cfg, nice 5). Do not touch.
- 𝔰_θ now = 𝔰_(θ,v) of lem:tl5-hfv-close (87:6155-6185, eq:tl5-hfv-cap), pair ϑ₁,ϑ₂∈(0,1), from lem:tl5-hf-quasilinear (b) (87:4373-4392).
- thm:tl5-hfy (87:6377) Step 1 already uses Σ_* with 𝔰₁^v, not 𝔰₀. 𝔰₀ now serves only via 𝔰₁^v ≤ 𝔰₀/2: 𝔰≤𝔰_♭, |H|≤1/8, 𝔵≤1/4.
- IDEA 1: every second-derivative factor in the nonlinear part of word C is of a strictly shorter word -> absorption is a
  recursion over lengths; needs no bound on 𝔵 (geometric sum). Check every absorption site.
- IDEA 2 (𝔰_θ): exact quadratic form of dτ₂(𝔟) on pure-w₊ direction: coefficient ≈ |H|/4 vs bound giving (√2+1/2)(1+κc)/(κc).
  Potential factor up to ~3.8 when κc small. Needs explicit constant valid for all κc. Check |H| norm (Frobenius?).
- k₃-term of 𝔰₀ serves (current chain): absorptions M (lem:tl5-hfs-linfty induction, hfq-theta induction), 𝔰_g at point,
  t-argument (hfq-theta), all via lem:tl5-hfy-abs/hfz-abs with 𝔵^z; need only 𝔵^z<1. Comparisons (hfz-abs 6487-6488,
  hfz-c1 6552) use 𝔵≤1/4 only for "new ≤ old". P(4) of lem:tl5-hf4-persistence (4897-4899) uses eq:tl5-hf4-m2 (needs
  some linear bound of D̂²Ψ_B, |B|≤3, by 𝒥₁, ϱ; hfz-abs supplies it). N≥6 persistence already recursion, no k₃.
- 1/16 uses: comparisons/remarks only (5372 etc. use only |H|≤1/8). 𝔰_♭/2 vs 𝔰_♭: check.
- program: κ=κ′=0.01; c1coef/c2coef at levelG.py:446-447; s1 at 1946; xa cap 1949 (XCAP caps x, NOT s1 -> must patch for honesty).
- lever2 unified: d=(p+q,q−p), P=p|w₊|²+q|w₋|²+(p+q)|∇̸|²; Σ₁:(p,q)=(c,κ′), Σ₂:(κc,1). B_{0j}=0. pure weak dir gives (1/2)(p+q)/min.
- LEVER 2 FOUND (numerics p23n/theta.py): sharp θ = |H|(p²+q²)/(2pq) [Σ₁: (c²+κ′²)/(2cκ′); Σ₂: (1+κ²c²)/(2κc)],
  vs (√2+1/2)(p+q)/min(p,q): factor ≥ 2√2+1 = 3.83. Rank-one reduction valid (triangle ineq over Gram decomposition).
  F_η = −P/2 exactly (energy flux). Dominant-energy route: η+Γ keeps −F≥0 for ‖Γ‖≤2pq/(p²+q²). Need clean proof.
- LEVER 2 PROOF: rank-one; D:=16p²q²(K²P²−(|u|²|v|²+(u·v)²)/2), K=(p²+q²)/(4pq), ±coords a,b, ρ=|v_⊥|²:
  D = (p−q)²(p+q)⁴ρ² + 4ρ(A₁a²+8p³q³ab+C₁b²) + 4(pa−qb)²(A₀a²+2pq(p²+q²)ab+C₀b²),
  A₀=p(p³−pq²+2q³), C₀=q(2p³−p²q+q³), 4A₀C₀−B₀²=8pq(p−q)²(p+q)²(p²−pq+q²);
  A₁=p(p⁵+p⁴q−2p³q²+2p²q³+pq⁴+q⁵), C₁ sym, 4A₁C₁−B₁²=4pq(p−q)²(p+q)⁴(p²+q²)². (p23n/sym4.py)
- LEVER 1: all absorptions need only 𝔵^z<1 (R=(L+2𝔵X)/(1−𝔵) closes inductions). LEVER 3: 𝔰_♭/2 -> 𝔰_♭ valid (uses: 𝔰≤𝔰_♭, |H|≤1/8, 𝔰≤1).
- Version 2 (recursion w/ orders): 𝒥-part denominators 1−𝔵^ψ; ϱ parts keep 𝔵^z. Price with patch P23REC.
- runs ~4 min at L6 (g0w H run 21:45->21:49).
- check_quasi.py: bound with θ̂=(p²+q²)/(2pq) holds on random full-rank V, attained (opt/th=1.0); old/new 3.8–4.6.
- Positivity: A₀ poly = (p+2q)(p−q)²+2pq²; A₁ poly = p²q(p−q)²+p⁵+p²q³+pq⁴+q⁵; C's by symmetry p<->q.
- Index choice: Θ (unused in 87 after 983; only Θ_γ, Θ_n^(a) at 87:969–983). Prefix tl5-hftheta. New cap 𝔰_(θ,Θ).
- p23n runs: levelH.py (mkH.py), runH.sh variants q_a (free s1), q_b (+sb), q_c (+TH), q_d (+REC), q_t (TH only), etc.
- 08:03 first q_d (TH+FREE+SB+REC) L6 s1 D_A: −27.144 (+0.400 vs −27.544), 𝔰₁=𝔰_♭=1e-4 binds, x 0.393, capv 2.27e-4.
  -> widen 𝔰_♭ grid (1e-3,3e-4) in later runs. chain1 (H,q_c,q_d,q_a,q_b) running from 07:59:47.
- Notation for lemma proof: (ℓ₊,ℓ₋)=(c,κ′) | (κc,1); t_M=|T|dτ(F_M); y∈ℝ⁵, ỹ=y₀t−((ℓ₊+ℓ₋)/2)y; y_±; y′; basis (ξ_i).
  identity re-verified in this notation (sympy).
- levelH switches off == G0w H at L6 s1 D_A: 6648 leaves, 0 differ, target −27.5441 (cmpall). Draft lemma in src_lemmas.md.
- 08:10 L6 s1 D_A: q_c (TH+FREE+SB) −27.144 = q_d (+REC) −27.144: REC pays 0 here. 𝔰₁=𝔰_♭=1e-4, x 0.393 (grid 0.4), gain +0.400.
- chain2 (PID 9759) queued: L6 all four cases, q_c,q_d, SB grid 1e-3,3e-4,1e-4,1e-6, suffix _w5s.
- 08:35 chapter text drafted: src_head.md + src_lemmas.md + src_tail.md -> src.md -> chapter.md (198 lines, 13 labels).
  checks on chapter.md: lint 0 hits (5421 labels), assemble 0 problems, in-memory [] 0. Section 57.37, Lemmas 57.289-290,
  Def 57.291, Thms 57.292-293, Rem 57.294, displays (57.207)-(57.212); 0 old numbers change. Merged 87 has 9668 lines,
  section 87:9471-9668. pointer (ptr.txt, 109 chars). tools2/ (merge.py, check.sh adapted), orig/ = git archive 53c235fc.
- REC not in the draft (pays 0 at L6 s1 D_A); revisit after chain2 (widened 𝔰_♭).
- 08:25 chapter.md rebuilt (199 lines) after edits; rest_placement.md written (@PTR@/@PTRLEN@ placeholders).
- comp_src.md drafted (Comparison head; @SCOPE@ placeholder). Θ occurs at 87:969–3046 only (none after 3596);
  𝒫 (1569), 𝒬 (1175), ỹ (1688), θ̂^A (1973) only before 3596 -> noted as near-clashes.
- 08:21 q_a (FREE only) L6 s1 D_A: −27.445 (+0.099), 𝔰₁=𝔰_♭/2=5e-5 (= G0w ×2 price). scope.md drafted (§1,2,4 of Comparison).
- 08:26 q_b (FREE+SB) L6 s1 D_A: −27.373 (+0.171), 𝔰₁=𝔰_θ=5.9e-5 (= G0w's "×2 and 𝔰_♭ freed" price, now a theorem figure).
- edit: lem:tl5-hftheta-small restricted to lemmas of sec:tl5-hfz..hfpsi (lem:tl5-hfy-abs itself uses 𝔵, not 𝔵^z).
- killed my chain3 (PID 10787) to respect the 100-min limit; relaunch chain3.sh after chain2 (PID 9759) ends (~09:20).
- 08:28 pipeline: tools2/mkrest.py (rest_placement + comp_src + scope + numbers.md + subs.txt) -> rest.md; tools2/build.py -> P-GRD23.md.
  sumG.py copied to p23n (works on my records: what binds, lead, closing).
- q_c L6 s1 D_A: s_* binds, closing 3.49; C_P0 leads M^(2) by 0.016.
- 08:31 q_c sbw L6 s1 D_A: −26.884 (+0.660), 𝔰_♭=3e-4, 𝔰₁=2.08e-4 (x 0.85, below cap 2.27e-4: free 𝔰₁ trades), closing 2.28,
  lead M^(2) by 0.057 over C_P0. k3 6523 at 𝔰_♭=3e-4.
- COORDINATOR CPU POLICY (08:33): start every compute job with `echo 10 > /proc/self/autogroup;`, one job at a time.
  chain2 adjusted by coordinator. chain3.sh: add the echo at its top and launch with the prefix.
- 08:38 q_d sbw (REC) L6 s1 D_A: −26.790 (+0.754) vs q_c sbw −26.884 (+0.660): REC pays +0.094, 𝔰₁ -> cap 2.27e-4 (x .924).
  => draft REC as lem:tl5-hftheta-rec + def replacements + containment by inequality.
- 08:50 REC drafted: lem:tl5-hftheta-rec (+eq), def/thm/opening/remark updated, containment by inequality. 15 labels.
  checks pass (lint 0 hits 5423 labels; assemble 0; [] 0). Merged 87: 9718 lines, section 87:9471–9718 = P:1–248.
  Numbers: Lemmas 57.289–291, Def 57.292, Thms 57.293–294, Rem 57.295, displays (57.207)–(57.213).
- 08:50 q_c sbw L6 s2 D_A: −24.711 (+0.601), 𝔰₁=capv 7.56e-5, x .683, closing 2.20. Runs now ~11 min (autogroup nice 10).
- chain3.sh now L4 q_d only (launched automatically by waiter bv3a6ieit when chain2 ends); chain3b.sh = L4 q_c, launch by hand
  after chain3 ends. Remark edited (𝔵^z enters only ϱ-parts and option (a) factor). chapter.md now 251 lines.
- 08:58 COORDINATOR: chapter 87 changed at HEAD 56924576 (9,641 lines, md5 0061f4d3): lem:tl5-cip-fields after old 87:1266
  (+53 after), lem:tl5-hf-residual after old 87:3971 (+171 total after). Rebase line refs; results in ch.57 +2 after second
  insertion. Rebuild orig from 56924576 and rerun checks.
- 09:05 rebased: orig = git archive 56924576; line refs in comp_src/scope shifted (+54 after old 1267, +173 after old 3971,
  per git diff; coordinator said +53/+171 but diff shows 1267a1268,1321 and 3971a4026,4144). Checks on new tree pass:
  lint 0 hits (5427 labels), assemble 0, [] 0; 0 of 5,412 numbers change. Section 57.37, Lemmas 57.291–293, Def 57.294,
  Thms 57.295–296, Rem 57.297, displays (57.209)–(57.215); merged 87: 9,893 lines, section 87:9644–9893 = P:1–250.
- q_d sbw L6 s2 D_A: −24.598 (+0.714), 𝔰₁ 1.03e-4 at x 0.95 = x grid end (deduced ≤ +0.022 more to x<1), pair .0056/.03,
  𝔰_♭ 3e-4, closing 2.17, C_P0 leads by .002.
- 09:13 runs slower (~20 min each, my job ~40% CPU). Background waiter bonz65g8l for end of L6 s1 D* q_d.
- deduced at G0w optimum (L6): s1 D_A lever1 +0.099, 1+3 +0.171, all (𝔰_♭ 1e-4) +0.400, all (cap 2.27e-4) +0.756;
  s2 D_A 1+3 +0.056, all +0.640 (cap 7.56e-5); s1 D* lever2 alone +0.215 (k3 cap 2.23e-5), all ≈ +0.58 (5.2e-5, x .36);
  s2 D* lever2 alone +0.069, all +0.583 (1.74e-5, x .51).
- 09:15 harness refused report_draft.md (report files): write final report only at the end (try reports/P-GRD23.md, else hand-back).
  comp_src/scope updated for REC drafted (containment by inequality).
- 09:24 killed chain2 sh (9759) after s1 D* q_c (−35.894, +0.579, capv 5.21e-5 binds); its q_d (PID 25966) runs on.
  The waiter launched chain3 at 09:22:41: killed chain3 (26078) and its python (26082) after ~12 s (overlap ~12 s; rc 143 run
  discarded). Dropped L6 s2 D* q_c. chain4a (wait 25966; L6 s2 D* q_d; L4 s1 D_A q_d) launched; chain4b (L4 s2 D_A, s1 D*,
  s2 D* q_d) to launch by hand after chain4a.
- 09:44 L6 s1 D* q_d: −35.891 (+0.582) vs q_c −35.894 (+0.579): REC +0.003; q_d moved to pair .0043/.1, 𝔰₁ 1.31e-4, x .95 (grid end).
  chain4a now on L6 s2 D* q_d, then L4 s1 D_A q_d.
- 10:03 L6 s2 D* q_d: −31.132 (+0.772), pair .0013/.03, 𝔰₁ 3.23e-5 at x .95, 𝔰_♭ 1e-4, μ 3e-6, closing 4.52, M2 leads by .049.
  L6 complete (q_d all four; q_c three). chain4a now L4 s1 D_A q_d.
- 10:13 L4 s1 D_A q_d: −20.588 (+0.161), closing binds (𝔰_* 0.04 away), 𝔰₁ 7e-5 x .12, pair .0019/.01, θ 11/16, sp .99.
  chain4b launched (L4 s2 D_A, s1 D*, s2 D* q_d).
- 10:22 L4 s2 D_A q_d: −19.544 (+0.022), closing binds (𝔰_* .01 away), pair .00056/.003 (smaller), 𝔰₁ 1.42e-5, x .12.
- 10:39 L4 s1 D* q_d: −27.251 (+0.561), 𝔰₁ = cap 1.74e-4 (pair .0043/.1), x .61, 𝔰_♭ 3e-4, θ 3/4, sp .95, closing 0.01, k_rec leads .025.
- 10:58 L4 s2 D* q_d: −24.096 (+0.536), 𝔰₁ 4.92e-5 x .80 (free), pair .0013/.03, μ 3e-6, θ 13/16, sp .95, closing .16, k_rec leads .047.
  ALL RUNS DONE. No job of mine running.
- 11:02 copied P-GRD23.md to proofs/ (once).
