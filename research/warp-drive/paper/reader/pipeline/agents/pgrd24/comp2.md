1. Scoped first as mathematics (notes/reports/SCOPE-D.md; sites in chapter 87 at HEAD dc40126f, whose lines 1–9641 are
   those of 2a368a83 and 56924576, which SCOPE-D cites). The draft follows SCOPE-D §1 (d) and (e) and its §3 plan of
   five lemmas, a definition, two theorems and a remark, with these differences.
   - The transport. lem:tl5-hfa-face (b) (87:8820–8822) and lem:tl5-hfj-forms (b) (87:9141–9143) keep D̂_(∂_γ)B for
     symmetric 2-tensors; lem:tl5-hfpi-transport is the same for rank r, as the torsion-free identity for ℒ_(∂_γ)B holds
     in every rank. The first-order step applies it with r = 3 to A_B = D̂Ψ_B (87:8870, 87:9176–9177), where ℒ^J A_B =
     D̂Ψ_(JB) + R′_(J,B) (87:6948), and the first slot of D̂²Ψ is the outer derivative (87:4230).
   - The column identity (SCOPE-D §1 (d)(ii); lem:tl5-hf-recovery, 87:4227–4243; lem:tl5-hf-fields (a), 87:3985–4004;
     eq:tl5-hf-null-pair, 87:3688; ∂_γ = ê₄ − κ′ê₃ + κ′b̂∂_x, 87:4362). As in SCOPE-D, spot-checked there on 3,000
     random frames to 1.6 × 10⁻¹³ (record).
   - The bookkeeping of the column of E₁ is exact here. SCOPE-D counted the nonlinear and H parts as 𝔵^ψ + 𝔥 over 1 −
     𝔵^z and kept (1 − 𝔰₁^v)⁻¹ on 𝔞_𝔄 and 𝔯_♯. In fact eq:tl5-hfpsi-nl bounds (1 − 𝔰₁)⁻¹|𝔑′_C|, the residual enters as
     (1 − 𝔰₁)⁻¹|Σ_K 𝔔_CK ℒ^K(2R̂ic)| ≤ k₂^z ϱ(p) (87:6923–6924 and their forms), and the term H^MN D̂²Ψ(M, N), bounded
     by 𝔰₁ times the step's bound of |D̂²Ψ_C| (lem:tl5-hftheta-rec with k₁^(D,r), k₁^r), is not moved to the left. So
     the parts with ϱ add up to exactly P_C, as (1 − 𝔰₁)(1 − 𝔵^z) + (1 − 𝔰₁) 𝔵^z + 𝔰₁ = 1, which proves C_(1,ϱ) with
     ∂_γ^1; the parts with 𝒟_g and 𝒥_g are (𝔵^Π k₁^(D,r) 𝒟_g + (𝔵^Π (k₁^r − k₁^(D,r)) + 2𝔵^ψ) 𝒥_g)/(1 − 𝔵^ψ), with
     𝔵^Π := 𝔵^ψ + 𝔰₁ (1 − 𝔵^ψ) ≤ 𝔵^ψ + 𝔰₁ and the denominators of round 23 (X^Θ, eq:tl5-hftheta-rec); and no factor (1 −
     𝔰₁)⁻¹ is needed. The evaluator keeps SCOPE-D's larger form, with round 23's 1 − 𝔵^ψ and 2𝔵^ψ in its nonlinear and H
     parts, HMAX ≥ 𝔰₁ for 𝔥 and (1 − HMAX)⁻¹ on 𝔞_𝔄 and 𝔯_♯; it bounds the text's bracket from above, so its targets are
     attained by the theorems.
   - 𝔨_dir. SCOPE-D's min over θ of max(κ_T, κ_R), found by bisection, is given here in closed form (eq:tl5-hfpi-kdir):
     the larger eigenvalue of the 2 × 2 matrix with the diagonal 𝔨_T^γ, 𝔨_R^γ and the off-diagonal entry (|T|⁻² 𝔨̃_γ
     𝔨_ℓ)^(1/2), which is that minimum (proof of lem:tl5-hfpi-column (c)). (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ is bounded by
     λ_M⁻¹ |∂_γ^∥|² in 𝔨_v and 𝔨_ℓ, as the evaluator does.
   - SCOPE-D's 𝔏_γ is 𝔨_𝒳 here: 𝔏_W is taken by the operators of 87:4189–4207. Its map is named 𝒳_γ after 𝒳_p of
     lem:tl5-hfk-rec, a map of the seven fields of the same kind.
   - The selection. SCOPE-D's "pointwise smaller bracket, with the ϱ part of the bound chosen" is made precise by the
     set Σ^Π, on which the new bracket is the smaller for every family, and the function s_Π: the parts with ϱ need one
     function for all the families, as C_(1,ϱ) is one constant. The evaluator's uniform scale of C_(1,ϱ) by sup
     ∂_γ^1/|∂_γ| = 2^(−1/2) bounds C_(1,ϱ)^Π from above when Σ^Π is the whole face, which the runs check (§3).
   - 𝔨_γ (SCOPE-D §1 (e)). 𝔨₁ := 3 max(1, κ′/c, κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²)) (87:4349–4350) comes from (x + y + z)² ≤
     3(x² + y² + z²) at 87:4363; the Cauchy–Schwarz inequality with the weights of P₁ (87:8824–8825) gives the sum 𝔨_γ,
     attained (lem:tl5-hfpi-dir (b)). 𝔨_γ/𝔨₁ is 0.340–0.342 on the D_A grids and 0.340–0.373 in D* (SCOPE-D, record).
   - (c) of P-GRD21's list, the separation of the diagonal entries, is obtained inside the step (SCOPE-D §1 (c) reduces
     to (d)): the diagonal entries enter the column of ∂_γ only as ∂_γ^1 (D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j)), which
     lem:tl5-hfpi-column absorbs. At p, where 𝒳_p^υ bounds the whole of D̂²h, nothing changes.
2. What is drafted.
   - lem:tl5-hfpi-transport: the transport along the curves with D̂_(∂_γ) in every rank, with the forms of the leaves.
   - lem:tl5-hfpi-dir: the components of ∂_γ and ∂̃_γ; the directional constants 𝔨_γ, 𝔨̃_γ, 𝔨_(E₁), 𝔨_∥ of the density;
     𝔨_γ attained, 𝔨₁/3 ≤ 𝔨_γ ≤ 𝔨₁, and 𝔨_γ in place of 𝔨₁ in every statement.
   - lem:tl5-hfpi-column: the column of ∂_γ of the recovery at a point, its bound, and the leading terms through 𝔨_dir.
   - lem:tl5-hfpi-words: the column over a family of words, with the third energy 𝒟_γ(𝔚), 𝒟_γ(𝔚)² ≤ 𝔨_dir (1 − κκ′) ε_g,
     and 𝔩_D^Π, 𝔩_J^Π.
   - lem:tl5-hfpi-c1: the first-order step with the bracket min(𝔟_o, 𝔟_Π), the families 𝔚 and ΓB, C_(1,ϱ)^Π with s_Π,
     and the comparison with index Θ.
   - def:tl5-hfpi-constants, thm:tl5-hfpi4 (N = 4, route (𝔰)) and thm:tl5-hfpi (N ≥ 6, either route and option), on
     round 23's thm:tl5-hftheta4 and thm:tl5-hftheta with 𝔰₁ free as there.
   - rem:tl5-hfpi-what, with, at the coordinator's request after lem:tl5-hfxi-theta was merged (dc40126f), how that
     lemma carries over to thm:tl5-hfpi4 and thm:tl5-hfpi: with index Π in place of index Θ, 𝔵^Π formed with 𝔵^(ψ,Ξ) in
     its (a), the proof of lem:tl5-hfpi-words closing with 𝔵^(ψ,Ξ), 𝔵^(z,Ξ) and X^(Θ,Ξ) as its (iii) and (iv) do; one
     change, in its (c), where s_Π is not monotone in the replaced numbers (Σ^Π moves with them) and is replaced by an s
     that lem:tl5-hfpi-c1 (a) allows for each 𝔰₁ considered, |∂_γ| or ∂_γ^1 on a set where 𝔟_Π ≤ 𝔟_o throughout. In the
     runs below Σ^Π is the whole face at every point evaluated, so the distinction costs nothing there.
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the upper figures
     below are bounds for this section's changes at these parameters only;
   - the runs are mine: SCOPE-D's evaluator (scratchpad/scoped/levelD.py, copied to scratchpad/p24n/, md5 22ef6e30) and
     round 23's four switches (the patches of scratchpad/p23n/mkH.py, asserted to rebuild round 23's levelH.py, md5
     20ad723f) built by scratchpad/p24n/mkI.py into scratchpad/p24n/levelI.py (md5 f285cc9d), in which the new bracket's
     nonlinear parts take round 23's 1 − 𝔵^ψ and 2𝔵^ψ when round 23's recovery switch is on; one at a time at nice 19,
     on round 23's headline settings, grids and μ grids (its records _vq_d_w5s: G0w's headline with the four switches of
     P-GRD23's Comparison §3, 𝔫 by the rule w = ½, the 𝔰_♭ grid widened); with SCOPE-D's switches off the program gives
     round 23's headline (computed, level six seed 1 D_A: 10,935 common numeric leaves, 164 differing by at most 3.6 ×
     10⁻¹⁵, no top-level key added or missing, target −26.7902 in both);
   - DK is SCOPE-D's two switches: the direction-resolved bracket (𝔨_dir, the new 𝔩_D, 𝔩_J and the smaller bracket at
     each point, in every first-order constant: the one word, the families 𝔚_b, Γ and ΓB with 𝒳_p^υ; C_(1,ϱ) scaled by
     2^(−1/2)) and 𝔨_γ for 𝔨₁ wherever 𝔨₁ enters; the program's bracket bounds the text's from above (§1), and the
     program's bound HMAX of 𝔰₁ is at least every 𝔰₁ the runs take (R-P-GRD23 §7), so under the assumption above each
     target is a figure of the theorems;
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; gains on round 23's headline (notes/reports/P-GRD23.md §3,
     record): level six −26.790 / −24.598 / −35.891 / −31.132, level four −20.588 / −19.544 / −27.251 / −24.096.

   - Through the theorems (computed):
     - level six, thm:tl5-hfpi (route (𝔯), option (b), as round 23's optima): −26.706 / −24.520 / −35.744 / −30.986,
       gains +0.084 / +0.078 / +0.148 / +0.146 on round 23's headline, +0.838 / +0.792 / +0.729 / +0.918 on G0w's.
       SCOPE-D's DK on G0w's headline gave +0.084 / +0.078 / +0.142 / +0.143 (record), so DK adds to round 23 what it
       added to G0w, to 0.000 / 0.000 / +0.006 / +0.003. The optimum (μ, the pair, 𝔰_♭, the grid level x of 𝔵^z, 𝔰₁, θ,
       the split) is round 23's in all four. 𝔰_* binds, the closing 2.89 / 2.25 / 4.88 / 4.53 decades away (round 23:
       2.86 / 2.17 / 4.86 / 4.52). C_P⁰ now leads 𝔰_*'s θ-weighted supremum in all four, by 0.207 / 0.132 / 0.060 /
       0.028 over the entry 𝔐^(2), C₁ 0.261 / 0.273 / 0.313 / 0.359 below the entry (round 23: C_P⁰ by 0.012 / 0.002 in
       D_A, the entry by 0.048 / 0.049 in D*). At the optimum C_P⁰ falls by 0.083 / 0.078 / 0.099 / 0.097, which is K
       (𝔨_γ/𝔨₁ = 0.340–0.342 in D_A and 0.340–0.373 in D*, the record of each run), and the entry by 0.279 / 0.209 /
       0.207 / 0.174 and C₁ by 0.297 / 0.223 / 0.223 / 0.196, which is D; so the gain is C_P⁰'s fall in D_A, and in D*
       the entry's lead in round 23 plus C_P⁰'s fall.
     - level four, thm:tl5-hfpi4 (route (𝔰)): −20.544 / −19.475 / −27.150 / −23.952, gains +0.044 / +0.069 / +0.101 /
       +0.144 on round 23's headline (SCOPE-D's DK on G0w's: +0.085 / +0.069 / +0.121 / +0.135, record). The closing
       condition at level four takes S_F + S_M (eq:tl5-hfpi-closing4); this section lowers S_F and leaves S_M, so where
       the closing binds the gain is the fall of the sum. In D_A the closing binds, as in round 23, with 𝔰_* 0.010 /
       0.015 decades away (round 23: 0.045 / 0.006); log₁₀ S_F falls 14.572 → 14.466 and 13.550 → 13.377, S_M stays at
       14.671 and 13.640, the larger part before and after, and the sum falls by 0.044 / 0.069 (log₁₀ 14.925 → 14.881
       and 13.898 → 13.829), which is the gain. In seed 1 D* 𝔰_* bound in round 23, the closing 0.012 decades away;
       log₁₀ S_F falls 20.670 → 20.479 and S_M stays at 20.638 (20.637 at the new optimum), now the larger part, so the
       closing binds, 𝔰_* 0.017 away, and the gain is the old slack and the sum's fall, 0.012 + 0.089 (log₁₀ 20.955 →
       20.866). In seed 2 D* 𝔰_* binds, as in round 23, the closing 0.079 decades away (round 23: 0.161); log₁₀ S_F
       falls 17.520 → 17.364 and S_M stays at 17.355, so the sum falls by 0.086 without binding, and the gain comes
       through 𝔰_*'s entries, at a moved optimum. The optimum is round 23's in seed 2 D_A and moves in seed 1 D_A (θ
       0.6875 → 0.75, the grid level x of 𝔵^z 0.12 → 0.08, 𝔰₁ 7.0 × 10⁻⁵ → 5.86 × 10⁻⁵), in seed 1 D* (x 0.65 → 0.60, 𝔰₁
       1.74 × 10⁻⁴ → 1.71 × 10⁻⁴) and in seed 2 D* (x 0.80 → 0.85, 𝔰₁ 4.92 × 10⁻⁵ → 5.21 × 10⁻⁵, 𝔰_♭ 10⁻⁴ → 3 × 10⁻⁴,
       the split 0.95 → 0.9); μ and the pair are round 23's in all four, θ in all but seed 1 D_A, and 𝔰_♭ and the split
       in all but seed 2 D*. C_P⁰ leads 𝔰_*'s supremum by 0.287 / 0.213 / 0.094 / 0.035 over the entry 𝔨_rec, C₁ 0.233 /
       0.241 / 0.297 / 0.348 below 𝔨_rec (round 23: C_P⁰ by 0.061 / 0.057, 𝔨_rec by 0.024 / 0.047).
   - The selection (computed): in every run the new bracket is the smaller at every point of every first-order constant;
     the largest ratio of the new root to the old over all the calls of a run (4,677 at level six; 4,305 at level four,
     5,740 in seed 2 D* with its four values of μ) is 0.43 / 0.47 / 0.42 / 0.45 at level six and 0.237 / 0.329 / 0.239 /
     0.434 at level four. So Σ^Π is the whole face at every point evaluated, s_Π = ∂_γ^1 there, and the program's
     uniform scale 2^(−1/2) of C_(1,ϱ) bounds C_(1,ϱ)^Π from above, as the program's |∂_γ| is at least √2 ∂_γ^1 (SCOPE-D
     §4).
   - The root of the bracket at the optimum μ (each run's record; n = 7, x = 0.05; min / median / max over the points):
     new/old (log₁₀) −0.708 / −0.669 / −0.428, −0.670 / −0.636 / −0.361, −0.800 / −0.711 / −0.363 and −0.783 / −0.699 /
     −0.303 at level six, and −0.708 / −0.674 / −0.452, −0.669 / −0.638 / −0.379, −0.800 / −0.716 / −0.376 and −0.782 /
     −0.700 / −0.311 at level four; of the new root, 𝔨_dir^(1/2)'s share (median) is 0.61 / 0.56 / 0.82 / 0.81, 𝔩_D's
     0.05 / 0.05 / 0.01 / 0.02 and 𝔩_J's 0.34 / 0.39 / 0.16 / 0.18 at level six, and 0.62 / 0.56 / 0.84 / 0.81, 0.05 /
     0.05 / 0.01 / 0.02 and 0.33 / 0.39 / 0.15 / 0.17 at level four. The level-six figures are SCOPE-D's on G0w's
     headline to 0.03 (record: −0.72 / −0.68 / −0.43 … and 0.63 / 0.58 / 0.83 / 0.81).
   - Not run, and deduced (upper figures at these parameters): D alone and K alone. At level six K lowers C_P⁰ alone and
     D leaves it (SCOPE-D §2.2 and §2.4, record), so on round 23's headline K alone gives at most C_P⁰'s lead there,
     +0.012 / +0.002 / 0 / 0, and D alone at most the entry's, 0 / 0 / +0.048 / +0.049: as on G0w's headline, D and K do
     not add, each removing the other's ceiling. At level four, where both lower S_F (D through 𝔨_rec in 𝔎, K through
     C_P⁰; SCOPE-D §2.1, record) and the closing binds in three cases, neither is deduced here.
   - What would pay next (deduced, upper figures): at level six a lower C_P⁰ pays at most its lead over the entry,
     +0.207 / +0.132 / +0.060 / +0.028, the closing being 2–5 decades away; C_S^(h,j) leads C_P⁰ at every point (G0w
     §G0w.3, record), so the next lever on C_P⁰ is C_S^(h,j). At level four the closing binds in both D_A seeds and in
     seed 1 D*, with 𝔰_* 0.010 / 0.015 / 0.017 decades away, so a smaller S_F + S_M pays at most that much at these
     parameters before 𝔰_*, led by C_P⁰, binds as well; there S_M is the larger part, by 0.205 / 0.263 / 0.158 decades,
     and S_F → 0 would lower the sum by at most 0.211 / 0.189 / 0.229 (item 4). In seed 2 D* 𝔰_* binds with the closing
     0.079 away, and C_P⁰ leads 𝔨_rec by 0.035.
4. Found on the way, not drafted (what would be needed).
   - C_P⁰ after this section. SCOPE-D found it the leading entry of 𝔰_*'s supremum after DK on G0w's headline in all
     eight cases (record), with C_S^(h,j) leading C_P⁰ at every point (G0w §G0w.3, record); the next lever on the
     entries is C_S^(h,j), the zeroth-order step of the word h. Not scoped here.
   - The products with no factor at a point at level four (lem:tl5-hfe-face (c), 𝔜^l_(1,t), 𝔛^u_(2,t)) bound the
     derivative along the curves through D̂ℒ^J A as well, and the same column step would apply to them; kept, as in
     SCOPE-D's plan (its §3), which relied on G0w's finding that S_M leads nowhere on G0w's headline (§G0w.6, record).
     That no longer holds here: the closing at level four takes S_F + S_M, S_M is already the larger part on round 23's
     headline in both D_A seeds (log₁₀ 14.671 against 14.572 and 13.640 against 13.550, record), and after this section
     it is the larger part in three of the four cases, the three in which the closing binds (§3). So at level four the
     step on these products is the lever on the closing, beside C_P⁰ on 𝔰_*, which is 0.010–0.017 decades away there
     (§3). Not drafted.
   - The joint form of 𝔨_dir. The proof of lem:tl5-hfpi-column (c) bounds the three columns apart and joins them with
     one parameter t; the joint largest eigenvalue of the quadratic form in (D̂Φ_T, (D̂Φ_(K_ab))) would be smaller by at
     most κ′/c relative (SCOPE-D §4, deduced there: at most 0.01 decade in C₁). Not drafted.
   - The exact bookkeeping of the column of E₁ (𝔵^Π, no factor (1 − 𝔰₁)⁻¹) is in the text but not in the evaluator,
     which keeps SCOPE-D's larger form with HMAX ≥ 𝔰₁ for 𝔥; its price is not computed. SCOPE-D's split of the new root
     bounds it (record: 𝔩_D^γ 0.01–0.03 of the root, 𝔩_J^γ 0.2–0.4, the latter mostly the couplings, the terms with 𝔷
     and 𝔯_♯; (1 − HMAX)⁻¹ ≤ 1.002 on the last two).
