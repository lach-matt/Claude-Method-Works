# SCOPE-K: the entry of level six, the recovery of level four and what is left in the products, scoped and priced

Scope only. I drafted no chapter text, edited no repository file and committed nothing. I read nothing under method/,
drive/, extracted/ or recovered/, and only read and copied from pgrd25/. I copied the writer's program (levelJ.py, md5
f8fc0999), its runner and its records into scratchpad/scopek/, patched only the copy (levelK.py), and read logs in
place.
- **Jobs.** One at a time, each started under `nice -n 19` after `echo 10 > /proc/self/autogroup; echo 800 >
  /proc/self/oom_score_adj`. Each chain ran under `timeout 5900` and each run under `timeout 1800`. Every run but the
  restricted-grid check `_KR0` is at the writer's optimal μ for its case, on the writer's full grids; the rule
  re-optimises the rest. 28 runs were started and 26 ran to their end; the other two are the level-six `_KR0`, which I
  stopped, and the K run at L4 s2 D_A lost with chain 4, which ran again (§5). I did not log their memory, so I cannot
  state a peak.
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - chain 1 (26837, 26836 and its running job 28321, 28320, 28319) at 07:56, when the restricted-grid check failed; its
    level-four `_KR0` record is kept and used nowhere, and the level-six run was stopped before it wrote one;
  - chain 2's shell 28448 at 08:01, once the first joint measurement made its remaining three runs unnecessary; its
    running job (28472–28474) finished on its own;
  - chain 5's three waiting processes (12253–12255) at 10:25, before it had started a run, to queue it again with the
    level-six D\* runs added (chain 5′);
  - chain 7's three waiting processes (22402–22404) at 11:40, before it had started a run, to give it a fresh limit
    (chain 7′).

  Two chains were stopped by limits, not by me:
  - chain 4 at 09:34, by the tool's 30-minute default limit on background commands, because I had not given it a longer
    one. Its first run (K at L4 s1 D_A) had finished and its second (K at s2 D_A) was lost; I re-queued the rest with
    the limit set (chain 4b), and they ran to their end;
  - chain 5′ at 12:04, by its own `timeout 5900`, which I had counted from its first run but which ran from 10:25, when
    it began waiting. Its shell died, but its last run (J at L6 s2 D\*) ran on and finished complete at 12:08. Chain 6
    had started its run at 12:04, so for four minutes two of my jobs ran at once; I paused the newer (SIGSTOP to my own
    29318) until the older ended, then resumed it.
- **Chapter 87.** I began at 59f4c703 (11,019 lines). The coordinator's message moved HEAD to b5a3b43b (11,410 lines,
  md5 b6e4459e): round 25 is merged as sec:tl5-hfomega, Section 57.41 (87:11022–11410), and the review is
  notes/reviews/R-P-GRD25.md. The diff between the heads is 391 lines appended after line 11,019, so every earlier line
  is unchanged. Lines are cited at b5a3b43b.
  - I take the review's three changes: thm:tl5-hfomega4 holds for every choice; admissibility enters only containment;
    and at N = 4, (d) of lem:tl5-hfxi-theta carries only for an admissible choice (m1).
  - I take its corrected figures (n2): S_F is 14.272, and Z1's share of the D_A level-four gain is 0.065.
  - I did not work on Appendix C.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopek/ (§5);
- **deduced**: an argument given here;
- **record**: round 25 (the writer's records copied to scopek/p25/, notes/reports/P-GRD25.md, R-P-GRD25) or chapter 87,
  cited.

**Summary.**
- **Level six, the entry 𝔐^(2) (task 1).** At its supremum it is K_♯^υ C₁^r(Γ) to about 3 %, and both factors are at the
  floor of their construction:
  - K_♯^υ is the attained factor of the (1, 1) recovery with T leading (deduced);
  - 𝔨_dir has an exact joint constant: the five columns' Gram matrix in the metric dual to P₁ is block diagonal, and its
    largest eigenvalue is about 1/(1 + κ′/c) of the text's trace. The ratio is 0.968–0.980 over the D_A lattice and
    0.85–0.98 over D\*, and 0.972 / 0.897–0.898 at 𝔐^(2)'s supremum at D_A / D\* (computed).

  J (the joint constant) is worth +0.0014 at L6 s1 D_A and +0.0089 / +0.0060 at L6 s1 / s2 D\* (computed). One more
  slack exists: lem:tl5-hfr-low holds for υ ∈ [9 − √79, 7] = [0.1118, 7], not only [1/7, 7], because 𝔨_♯² ≥ 5𝔨_tr² for
  every 𝔥 (deduced). It acts only at s1 D_A, the one case whose supremum sits at υ = 1/7: U is worth +0.0008 there
  (computed). After both, 𝔐^(2) still binds 𝔰_\*:
  - D_A: it leads C_P⁰ by 0.140 / 0.247;
  - D\*: it leads C₁ by 0.307 / 0.358 (0.308 / 0.359 after J);
  - the closing is 2.2–5.3 decades away.
- **Level four D\*, 𝔨_rec (task 2).** 𝔨_rec is K_♯^υ C₁^(Γ) to 1.6 / 2.3 %. In C₁^(Γ):
  - the lead √𝔨_dir is 0.84 / 0.81 of the transport term;
  - the coupling is 12 % / 5 %;
  - the terms with C_S^h are under 2 × 10⁻⁴.

  K_♯^υ is at its floor and λ̄_M cannot enter it (the recovery inverts the rotations, which needs λ_M⁻¹). 𝔨_γ is already
  in, and 𝔨_(γ∥) is J for one column. J is worth +0.0095 at s1 D\* (computed). The only other part is the coupling:
  halving it would buy 0.027 / 0.011 (record), but that needs a new lemma about 𝔄.
- **Level four D_A, what is left in 𝔛₁𝔜₁ (task 3).** Two things are left:
  - the weight 𝔲: the part of 𝔜₁² it pins is 98.4–99.1 %;
  - 𝔛₁'s remainder: a third of 𝔛₁ on the leading face.

  Two admissible levers take both (computed, at round 25's optimum):
  - **P**: the admissible rule in products, with the 𝔜′ condition in the text's own forms. It is worth +0.122 at s1 and
    +0.124 at s2, 90 % / 93 % of the free choice's 0.136 / 0.134, with nothing new in the theorem.
  - **P′**, most of P, needs no text at all: the program's 𝔜′ test in the text's forms, with the definition as it
    stands, is worth +0.113 at s1 and +0.114 at s2 (92 % / 91 % of P).
  - **X**: 𝔛₁'s remainders are zeroth order, so with the split of lem:tl5-hfj-face (a) they cost (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2)
    under one supremum. X is worth +0.077 alone at s1, and its share of K is 0.030 at s1 and 0.110 at s2, where the
    remainder is a larger part of 𝔛₁.

  **Together (K) they give +0.152 / +0.234, beyond the free choice of round 25** (0.136 / 0.134). Afterwards the
  level-four D_A figure is bound by 𝔰_\* at s1 (closing 0.012 away) and by the closing at s2 (𝔰_\* 0.022 away), with
  𝔨_rec leading 𝔰_\*. Two runs bound what is left (computed):
  - with the S_M family dropped, it rises +0.103 / +0.086 more, the ceiling of every further lever on S_M;
  - with the closing dropped, it rises +0.395 / +0.725 more, the ceiling of S_F and S_M together.

  K makes S_F the larger part of the closing (0.35 / 0.56 decade over S_M at K's optimum). What lies between the two
  ceilings needs S_F lowered, and S_F is the one part of the closing I did not scope.
- **The 𝔜 half is now certified in the text's forms** (computed, P10: the text's old 𝔜^l_(1,t) is at least (μ 𝔲_M [𝔳₀⁶
  R⁻³]_t)^(1/2), lem:tl5-hfe-face (c)):
  - at round 25's own admissible optimum at s1, with 0.048 decade to spare, and at s2 with 0.016;
  - at K's optimum, with 0.371 / 0.299 to spare.

  This removes R-P-GRD25 n3's caveat for the runs measured.
- **The three unpriced items, priced.**
  - 𝔨₀^j in 𝔛₁'s remainders is X, and the pointwise form beats the substitution.
  - A pointwise d_K² is worth at most +0.0007 at L4 s1 D_A (d² = 0, computed).
  - A choice of way per class: θ per transfer is worth 0.0000, the record being the writer's to 10⁻⁹. Mixing way 1 never
    helps. Every other choice acts on C_S only, which is under 0.002 at level six and zero where the recovery entry
    leads.
- **S-RIG's invalid inputs (RIG-S3-A2).** My copy inherits DZ1, DZ2 and 𝔷. Every gain here is a difference between runs
  that share them, so the gains should mostly stand. Three things are exposed (§4):
  - what binds after each lever, and the leads between entries, since 𝔨_rec and 𝔐^(2) carry 𝔷₁′, 𝔷₂′ and the coupling's
    Lie terms;
  - hence K's gain, since after K 𝔰_\* binds (s1) or lies 0.022 away (s2): held at the optima, a rise of 𝔨_rec would cut
    it by at most 0.049 / 0.036 (deduced);
  - the two ceilings after K, which are 𝔰_\*'s;
  - the C_S levers (Θ, D, the per-class way) and the coupling figure.

  J, P, P′ and X act on terms that carry none of the four.
- **Recommendation.** Round 26 should take K (P and X) at level four D_A, and in any case P′, which corrects the program
  alone. J at both levels is small and cheap: +0.0006 to +0.0095 where measured, in five runs. U (+0.0008, one case,
  fourteen statements) is worth taking only alongside other edits of those statements. Θ, D and the per-class way should
  be dropped. So should the integral rule, whose upper figure stood only 0.013 / 0.010 beyond P before X; after K it is
  bounded by S_M's ceiling, +0.103 / +0.086, and how much of that it would take I did not measure.
- **The levers of this scope are running out.** After K every case at both levels is bound by the recovery entry, or (L4
  s2 D_A) within 0.022 of it, and that entry is at the floor of its construction. This scope leaves about 0.15 / 0.23 at
  level four D_A, 0.006–0.010 at D\* (J, at both levels) and 0.001–0.002 at level six D_A. At level four D_A the closing
  still holds room after K, as ceilings rather than levers: at most +0.103 / +0.086 through S_M, and +0.395 / +0.725
  with S_F, the one part of the present construction this scope did not price. Beyond that, every case needs a different
  construction of the recovery, or a lemma on the coupling; a sharper constant in the present one will not do.

## 1. What each part is made of, and what in it is wasted

### 1.1 The joint 𝔨_dir (task 1; deduced, then computed)

**What the text has.** lem:tl5-hfpi-column (c) (87:10733–10734) bounds |𝒳_γ (D̂Φ_Z)_Z|² ≤ 𝔨_dir Σ_Z P₁[Φ_Z] with 𝔨_dir
of eq:tl5-hfpi-kdir (87:10718). Its proof (87:10758–10770) bounds the five columns one at a time and adds:
- the two parts with Φ_T, D̂_(∂_γ)Φ_T in column E₀ and D̂_(∂̃_γ)Φ_T in column E₁, enter as |T|⁻² (𝔨_γ + 𝔨̃_γ) = 𝔨_T^γ,
  as if they were independent;
- the rotation part of column E₁ enters through 𝔨_ℓ, which uses λ_M⁻¹ |∂_γ^∥|² for (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥.

**The exact constant (deduced).** Let k be the metric dual to P₁: on (ê₄, ê₃, leaf) it is diag(1, 1/(cκ′), 𝔨_∥), since
P₁ = |D̂_(ê₄)Ψ|² + cκ′ |D̂_(ê₃)Ψ|² + (c + κ′) Ω̂² |∇̸Ψ|² (lem:tl5-hfpi-dir, 87:10654–10672). Each column of 𝒳_γ is a sum
over Z of D̂_X Φ_Z with fixed vectors X, so the best constant in (c) is the largest eigenvalue of the 5 × 5 Gram matrix
G_rs = Σ_Z k(X_(r,Z), X_(s,Z)), the tensor values being Euclidean. Its entries:
- k(∂_γ, ∂_γ) = 𝔨_γ, k(∂̃_γ, ∂̃_γ) = 𝔨̃_γ, k(E₁, E₁) = 𝔨_(E₁), k(∂_γ, ∂̃_γ) = 1 − κ′/c;
- k(∂_γ, E₁) = 1/(√c Ω̂) = 𝔨_∥ ∂_γ^1, so k(∂_γ, v_ab) = Σ_j c^ab_j (∂_γ^j/(√c Ω̂) − ∂_γ^1 𝔨_∥ ∂_γ^j) = 0; and k(∂̃_γ,
  E₁) = 0;
- Σ_(a<b) k(v_ab, v_ab) = 𝔨_(E₁) (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + 𝔨̃_γ tr M⁻¹ =: 𝔨_ℓ′ ≤ 𝔨_ℓ, using C Cᵀ = M⁻¹ and (∂_γ^1)² 𝔨_∥ =
  𝔨̃_γ (87:10662).

So G is block diagonal, with the block {E₀, E₁} equal to |T|⁻² [[𝔨_γ, 1 − κ′/c], [1 − κ′/c, 𝔨̃_γ + |T|² 𝔨_ℓ′]] and the
block {f_j} equal to 𝔨_γ M⁻¹, and

    𝔨_dir^J := max(λ_max(|T|⁻² [[𝔨_γ, 1 − κ′/c], [1 − κ′/c, 𝔨̃_γ + |T|² 𝔨_ℓ′]]), 𝔨_γ λ_M⁻¹)

is the exact constant of (c): attained, and at most 𝔨_dir. Checked against a brute-force λ_max(L Lᵀ) over 20,000 random
frames to 2 × 10⁻¹⁵ (computed, chkjoint.py).

**Why it is worth so little (deduced).** With b̂ small, 𝔨_γ ≈ 𝔨̃_γ = 1 + κ′/c and the T block has eigenvalues 2 and
2κ′/c, against the text's trace 2(1 + κ′/c). So the ratio is about 1/(1 + κ′/c), and κ′/c is 0.020–0.026 on the D_A
lattice (up to 0.115 on D\*). SCOPE-H's 0.75 and the random frames (median 0.665) do not describe these frames: there
κ′/c is not small.

**Measured (computed).** Over the whole lattice, the ratio 𝔨_dir^J/𝔨_dir is:

| lattice | min | 1 % | 10 % | median | 90 % | max | κ′/c |
|---|---|---|---|---|---|---|---|
| s1 D_A | 0.968 | 0.969 | 0.975 | 0.980 | 0.980 | 0.980 | 0.020–0.026 |
| s2 D_A | 0.968 | 0.969 | 0.975 | 0.980 | 0.980 | 0.980 | 0.020–0.026 |
| s1 D\* | 0.847 | 0.887 | 0.903 | 0.971 | 0.980 | 0.980 | 0.020–0.115 |
| s2 D\* | 0.893 | 0.899 | 0.906 | 0.971 | 0.980 | 0.980 | 0.020–0.115 |

(computed: levelK.py with SK_JNT=1, P21DIAG=1, records _KJ1 and _KD, quantiles 0, 0.01, 0.1, 0.5, 0.9 and 1 over the
nodes). The joint constant is never above the text's (frac_gt1 = 0).

The R block (𝔨_γ λ_M⁻¹) leads nowhere, and 𝔨_ℓ′/𝔨_ℓ ≥ 0.99999 on the D_A lattice and ≥ 0.9989 on D\* (records _KJ1; ∂_x
is M's eigendirection with eigenvalue R² e^(−2(P+Q)), and λ_M⁻¹ is attained along it). At the suprema the ratio is 0.972
for 𝔐^(2) at level six (s1 D_A) and 0.898 / 0.897 at s1 / s2 D\* (record rJ_M2_sup); for 𝔨_rec at level four it is 0.972
at s1 and s2 D_A and 0.898 at s1 D\* (record rJ_krec_sup), in the lower tenth of D\*'s lattice range.

### 1.2 Level six: the entry 𝔐^(2) (record and deduced)

𝔐_r^(2) = max_B 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹ α_𝔄 𝔐_p^(2) (eq:tl5-hfr-low, 87:8593–8594), and at the supremum it is
𝔨_rec^r(∅) to about 1 %, with C_S^h and the couplings in the rest (record; R-P-GRD25 n2: the entry falls only
0.0013–0.0018 when Z1 lowers C_S by 0.35–0.45 decade). 𝔨_rec^r(∅) is C₁^υ(Γ) to about 98 %, and C₁^υ(Γ) is K_♯^υ(p)
times C₁^r(Γ) formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ (lem:tl5-hfr-fam, 87:8546–8562). So the entry is two factors:
- **K_♯^υ** (lem:tl5-hfr-rec, 87:8426–8445). At the supremum T leads in all four cases, and K_♯^υ is 0.697 / 0.702 /
  0.714 / 0.727 of the unsplit factor 𝔨_♯ K_rec of lem:tl5-hfk-rec, at υ = 1/7 / 0.155 / 0.182 / 0.214 (s1 D_A / s2 D_A
  / s1 D\* / s2 D\*, record n18 at x\*). This factor is the price of recovering the (1, 1) entry from the equation
  (D̂²Ψ(1, 1) = D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j) + …, 87:10737–10739). It is at its floor: the bound of lem:tl5-hfr-rec (a)
  is attained by the Hessian diag(a, a + 3|b|, −b, −b, −b) in (E₀, E₁, f_j), and the split υ is optimal at every point
  where υ is interior (deduced).
- **C₁^r(Γ)**, which is (X Y)^(1/4) up to fixed factors, with X the face sup of the first-order density and Y the
  transport term (√𝔨_dir + 𝔩_D √𝔨₂′ + 𝔩_J √𝔨_μ)². The lead √𝔨_dir is a median share 0.61 / 0.56 / 0.82 / 0.81 of √Y at x
  = 0.05 (computed). So d log C₁ ≈ ¼ · share · d log 𝔨_dir.

**What can still move it:**
- the joint 𝔨_dir: ¼ · 0.61 · log₁₀ 0.972 ≈ −0.0019 decade at most at s1 D_A (deduced); measured −0.0014 on 𝔐^(2) and
  +0.0014 on the figure. At D\*, where the ratio at the supremum is 0.898 / 0.897 and the share 0.82 / 0.81, the deduced
  fall is 0.0096 and the measured one 0.0090 / 0.0060 (§2.3);
- the range of υ at N ≥ 6. At level six D_A the rule puts υ at the lower end 1/7 at 94 % of the points (s1, record n18
  ups_lo_frac 0.941), and at the supremum (υ = 1/7 at s1; 0.155 at s2). The range [1/7, 7] comes from lem:tl5-hfr-low's
  proof (87:8619–8622), which uses 𝔨_♯² > 4𝔨_tr². But 𝔨_♯² − 5𝔨_tr² = 𝔥(3𝔥 + 3/√2 − 2)/(1 − 𝔥)² ≥ 0 for every 𝔥 ∈ [0,
  1), with 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)² (87:8430). So (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 9𝔨_♯² holds wherever 3υ + 6υ⁻¹ ≤ 54, that
  is on [9 − √79, 9 + √79] = [0.11181, 17.89]; 𝔨_R(υ)² ≤ 8𝔨_♯² needs only υ ≥ 1/36, and 𝔨_T(υ)² ≤ 8𝔨_♯² needs υ ≤ 38/3.
  So lem:tl5-hfr-low holds for υ ∈ [9 − √79, 7], for every 𝔥, with no other change; [1/8, 7] is a round subset. 1/9 is
  out of reach of this proof: at 𝔥 = 0, 𝔨_♯² = 5𝔨_tr² exactly and 3/9 + 54 > 54 (deduced).

  Measured (U, §2.3): +0.0008 at s1 D_A. The supremum's υ moves from 1/7 to 0.1215, inside the new range, and K_♯^υ
  falls 0.0058 decade there; but C₁^r is formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ, and 𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1) 𝔨_tr² rises as
  υ falls, so the entry nets −0.0008. At s2 D_A and both D\* υ is already interior at the supremum (0.155, 0.182,
  0.214), so U cannot act there (deduced);
- nothing else in the entry: λ̄_M cannot enter K_♯^υ (the recovery inverts the rotations through c^ab_j, which needs
  λ_M⁻¹, the largest eigenvalue of M⁻¹), and 𝔨_(γ∥) of eq:tl5-hfomega-kgp (87:11055) is the joint constant of a
  derivative along ∂_γ and along the leaf, the special case of §1.1 for one column.

### 1.3 Level four, D\*: 𝔨_rec (task 2; record, deduced)

𝔨_rec^r := C₁^υ + 𝔷₁^υ μ^(1/2) C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^h (eq:tl5-hfr-krec, 87:8640–8643), with
C_S^h replaced by C_S^(h,Ω) (def:tl5-hfomega-constants, 87:11297). At its supremum in the writer's records (computed
from the records' krec_sup):

| | s1 D\* | s2 D\* | s1 D_A | s2 D_A |
|---|---|---|---|---|
| 𝔨_rec / (K_♯^υ C₁^(Γ)) | 1.016 | 1.023 | 1.004 | 1.014 |
| K_♯^υ/K_rec, and υ | 1.596, 0.182 | 1.626, 0.214 | 1.559, 0.075 | 1.571, 0.081 |
| terms with C_S^h, share of 𝔨_rec | 5 × 10⁻⁵ | 1.5 × 10⁻⁴ | 3 × 10⁻⁴ | 1.1 × 10⁻³ |
| kinds of C₁^(Γ): lead / 𝔩_D / coupling | 0.874 / 0.004 / 0.123 | 0.948 / 0.004 / 0.048 | 0.897 / 0.017 / 0.086 | 0.908 / 0.018 / 0.074 |
| halving the coupling (decade) | −0.027 | −0.011 | −0.019 | −0.011 |

The first row's excess over 1 is the term with 𝔷₁^υ and the terms with C_S^h; K_♯^υ/K_rec and υ are the records' n18 at
x\*, the kinds are the records' elasticities of C₁^(Γ) (share3 is d log C₁^(Γ)/d log of the coupling term).

**What is wasted, and what is not (deduced).**
- **K_♯^υ is at its floor.** At the supremum T leads (K_rec = |T|⁻¹), and at the optimal υ₀, K_♯^υ = 𝔨_T(υ₀)
  |T|⁻¹ with 𝔨_T(υ)² = 𝔨_♯² − 3(1 − υ) 𝔨_tr² ≈ 2 + 3υ at 𝔥 ≈ 0. Its least value √2 is the T side of the (1, 1)
  entry: D̂²Ψ(0, 0) enters both as itself and in D̂²Ψ(1, 1) = D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j) + …. lem:tl5-hfr-rec (a) is
  attained, so no constant in K_♯^υ can be lowered without changing what the step consumes.
- **C₁^(Γ) is an interpolation on the curves, optimal in its weight**: C₁² ≈ 2 (X Y)^(1/2) after the choice of 𝔲₁, with
  X = 𝔲₁-side (μ^(1/2) 𝔨₂′^(1/2) + ϖ′^(1/2) (𝔨₂^a)^(1/2))² and Y = |∂_γ|²-side (𝔩_D 𝔨₂′^(1/2) + 𝔩_J′ (𝔨₂^a)^(1/2))², or
  in the direction-resolved form (𝔨_dir^(1/2) + 𝔩_D^g 𝔨₂′^(1/2) + 𝔩_J^g (𝔨₂^j)^(1/2))² (eq:tl5-hfa-c1, 87:8836–8840;
  SCOPE-D's column). The lead 𝔨_dir^(1/2) is 0.84 / 0.81 of √Y at D\* (median at x = 0.05, computed).
- **The joint 𝔨_dir** enters as ¼ × 0.84 × log₁₀(ratio at the face supremum of Y). On the D\* lattice the ratio runs
  from 0.85 to 0.98 (§1.1), so the deduced figure is −0.002 to −0.015 decade. Measured at s1 D\* (§2.2): the ratio at
  𝔨_rec's supremum is 0.898, the deduced fall 0.0098, and 𝔨_rec falls 0.0095, the figure rising +0.0095. It is the
  largest single gain of this scope outside level four D_A, because at D\*'s supremum the ratio is far below D_A's
  0.97–0.98.
- **The coupling** (kind 3, the term with 𝔞_𝔄^υ(Γ)) is 12 % / 5 % of C₁^(Γ) at D\*. Halving 𝔞_𝔄 would buy 0.027 / 0.011
  decade (record, half3). Nothing in this scope finds a factor in it: it is the operator norm of the coupling map of
  def:tl5-hfp-constants, weighted as in lem:tl5-hfr-fam (87:8551–8554), and the evaluator forms it as √2 max over the
  levels of the weighted sums α_𝔄 (levelK.py:808–812). A sharper coupling estimate would be a new lemma about 𝔄, not a
  rearrangement; I did not scope it.
- **λ̄_M** cannot enter: K_♯^υ needs λ_M^(−1/2) (the inverse of the rotation map), and C₁ needs 𝔨_dir, whose R block 𝔨_γ
  λ_M⁻¹ leads nowhere. **𝔨_γ** is already in 𝔨_dir and in the transport of C₁; **𝔨_(γ∥)** is the joint constant of one
  column, contained in §1.1.
- **The rest is small**: the term with 𝔷₁^υ is under 2.3 % at D\*, and the terms with C_S^h are below 2 × 10⁻⁴, so the
  third way, d_K² and θ per transfer cannot move 𝔨_rec at D\*.

### 1.4 Level four, D_A: what is left in 𝔛₁𝔜₁, and the admissible rule (task 3)

**What S_M is now (record).** At the writer's admissible optimum, log₁₀ of the two parts of S_M (lem:tl5-hfomega-mixed,
87:11241–11244) and of S_F:

| | 𝔛₁𝔜₁ part | 𝔛₂𝔜₂ part | old 𝔛₁𝔜₁ | old 𝔛₂𝔜₂ | S_F |
|---|---|---|---|---|---|
| s1 D_A | 14.350 | 13.279 | 14.596 | 13.872 | 14.272 |
| s2 D_A | 13.381 | 11.878 | 13.611 | 12.445 | 13.317 |

So round 25 took 0.246 / 0.230 decade off 𝔛₁𝔜₁, and it still leads S_F by 0.078 / 0.064.

**What is in 𝔛₁𝔜₁ (computed, P9, at x = 0.05).**
- 𝔜_(o,t)² = [𝔳₀⁶ R⁻³ (μ c₀ 𝔨₂′ + c₁ L²)]_t (eq:tl5-hfomega-factors, 87:11231): its first part, μ c₀ 𝔨₂′ with c₀ ≈ 𝔲, is
  98.4–99.1 % of it on every face where the new option is taken (median 98.8 %; 98.8 % on the face of largest 𝔛₁𝔜₁,
  which takes the second pair at 𝔲 = 1,075). The column c₁ L², which carries 𝔨_dir, is about 1 %.
- The reason is the admissibility of the part with ϱ: 𝔜′_(o,t) ∝ 𝔲^(−1/2) must not exceed the old one, which pins 𝔲 at
  the grid point at or just above 𝔲_M (𝔲 = 768–1,075 on the faces at s1 and 464–649 at s2, record uY, against 𝔲_M =
  750–1,000 and 422–562, P10). The free optimum balances the two parts at a weight about an order lower (the writer's
  free runs; R-P-GRD25 §7).
- 𝔛^Ω_(1,t) = C_(E,3) 𝔵₃^(1/2) [𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₂^j)^(1/2)]_t (87:11229): the remainder ϖ₁^(1/2) (𝔨₂^j)^(1/2) is
  0.07 / 0.11 / 0.36 of it (min / median / max over faces), 0.33 on the face of largest 𝔛₁𝔜₁.

So what is left is the pinned weight, and a third of 𝔛₁ in the remainder at the faces that matter. The joint 𝔨_dir
reaches only the 1 % column (measured +0.0006, §2.1).

**A better admissible rule (deduced).** Containment needs S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π with the constants formed as
in (a) (R-P-GRD25 m1), and lem:tl5-hfomega-mixed (b) gets them by comparing the integrands term by term
(87:11292–11295). Two relaxations keep that comparison:
- **The text's own forms on both sides of the 𝔜′ condition (SK_YT).** The writer's runs test the evaluator's form 2
  dgam²/𝔲 on both sides, which pins 𝔲 ≥ 𝔲_M. In the text, the new part is c₁ (∂_γ^1)² and the old is 2 |∂_γ|²/𝔲_M under
  the same supremum (R-P-GRD25 §7: "c₁ ≤ 2𝔲⁻¹ ≤ 2𝔲_M⁻¹ and ∂_γ^1 ≤ |∂_γ|"). As (∂_γ^1)² ≈ |∂_γ|²/2 when κ′ ≪ c
  (87:10661–10662), the text's condition admits 𝔲 down to about 𝔲_M/2 for the first pair (c₁ = 2/𝔲) and 𝔲_M/4 for the
  second (c₁ = 1/𝔲). This is the review's "half with ϱ", certified, with nothing new in the text (measured as P′, +0.113
  / +0.114 at s1 / s2, §2.1): the condition is already stated in the text's forms (87:11237–11238); only the evaluator's
  test was coarser.
- **Products per face (SK_YP).** The comparison is between products: 𝔛^Ω_(1,t) 𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2)
  𝔜′^l_(1,t) and 𝔛^Ω_(1,t) 𝔜_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜^l_(1,t) [𝔨₂]_t^(1/2) at every t give the term-by-term
  comparison of (b) just as well, since 𝔛^Ω_(1,t) multiplies exactly 𝔜^Ω_(1,t) in S_M^Ω and 𝔜′^Ω_(1,t) in 𝔯_M^Ω and
  nothing else. As 𝔛^Ω_(1,t) is 0.18 decade below 𝔛^u_(1,t) [𝔨₂]_t^(1/2) (median over faces at s1 and s2, record shsm
  X1), this lets 𝔜′ rise by that factor, so 𝔲 can fall by a further factor of about 10^0.35 (deduced; measured under P,
  𝔲 falls to 87–237 at s1 and 62–143 at s2, §2.1). Drafting: the definition rewritten and one sentence of the proof of
  (b) (§3); the theorem is unchanged, since it holds for every choice.
- **The integral rule** (S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π as integrals, a Lagrangian choice) is the widest rule that
  keeps containment; its upper figure is the free choice, 0.136 / 0.134 (record). I did not implement it: P already
  takes 0.122 of the 0.136 at s1 and 0.124 of the 0.134 at s2 (§2.1), 0.013 / 0.010 short of it. After K, with the S_M
  family dropped altogether, the figure rises +0.103 at s1 and +0.086 at s2 (computed, §2.1); that bounds every further
  lever on S_M, the integral rule included. How much of that ceiling the rule would take I did not measure.

**Certification.** With SK_YT the 𝔜′ condition is tested in the text's forms (new c₁ (∂_γ^1)² against old 2 |∂_γ|²/𝔲_M,
𝔲_M recovered per face from the evaluator's old part). With SK_YP the 𝔛 factors are the evaluator's: the new one bounds
the text's from above (separate suprema: √([𝔨₂′]_t) + [ϖ₁]_t^(1/2) √([𝔨₂^j]_t) against [𝔨₂′^(1/2) + ϖ₁^(1/2)
(𝔨₂^j)^(1/2)]_t), and the old one, C_(E,3) 𝔵₃^(1/2) (1 + [ϖ₁]_t^(1/2)) [𝔨₂]_t^(1/2), is a product of suprema by its
definition (87:11289–11291), which the evaluator forms the same way (levelK.py:382, 1745); so a product that passes in
the evaluator passes in the text, and the whole half with ϱ is certified.

**The 𝔜 half, in the text's forms (computed, P10).** 𝔱_(3,0)(t; 𝔲) := [𝔳₀⁶ R⁻³ (𝔲 + 18𝔲⁻¹ |D̂∂_γ|²)]_t and 𝔱_(3,1)(t; 𝔲)
:= [2𝔲⁻¹ 𝔳₀⁶ R⁻³ |∂_γ|²]_t are separate face suprema (lem:tl5-hfe-face (c), 87:7476–7478), so the text's old 𝔜^l_(1,t)
(87:7581) is at least (μ 𝔲_M [𝔳₀⁶ R⁻³]_t)^(1/2). Where that exceeds the evaluator's new 𝔜_(o,t), which bounds the text's
new from above, the condition 𝔜_(o_t,t) ≤ 𝔜_(∘,t) holds in the text's forms. log₁₀ of the ratio, over the faces at x =
0.05:
- at the writer's own admissible optimum (the Θ run of §2, whose record is the writer's to 10⁻⁹): min 0.048, median
  0.171, max 0.297;
- at K's optimum (§2.1), where 𝔲 has fallen to 87–121: min 0.371, median 0.501;
- at P′'s, where 𝔲 is 200–280: min 0.305.

So round 25's choice, P′'s and K's pass the 𝔜 half in the text's forms too, and R-P-GRD25 n3's caveat is removed for the
runs measured: at s1 as above, and at s2 round 25's own admissible optimum passes with 0.016 (the _KZY run, whose record
is the writer's in all 4,963 numbers), P′'s with 0.258, P's with 0.276 and K's with 0.299. The margin grows under P
because the new 𝔜 falls with 𝔲 while the old one does not move.

## 2. Price (computed, except where marked deduced)

**Setting.** The base of every gain is the writer's round-25 record of its case (p25/, copied to scopek/p25/): _ZSY at
level four (the admissible runs) and _ZC at level six:
- level four: −20.2966 / −19.3050 / −27.0330 / −23.9158 (s1 D_A / s2 D_A / s1 D\* / s2 D\*);
- level six: −26.5006 / −24.3864 / −35.6787 / −30.9567.

The free choice of round 25 (_ZSC, not admissible) is −20.1608 / −19.1713 at level four D_A, the upper figure 0.1358 /
0.1337 that R-P-GRD25 names. Every run is levelK.py on the writer's settings (runJ.sh's q_dDK, its grids and weights,
the record environments of §5) at the writer's optimal μ for its case, and the rule re-optimises everything else. My
copy reproduces both base records to 10⁻⁹ in every number (§2.6). A gain at one μ is a lower figure for the gain with μ
free.

The variants (switches of levelK.py, each off by default, all off = levelJ.py f8fc0999):
- **J** (SK_JNT = 1): the joint 𝔨_dir of §1.1 in place of the text's, everywhere 𝔨_dir enters;
- **P** (SK_YT = 1, SK_YP = 1): the admissible rule in products, with the 𝔜′ condition tested in the text's forms
  (§1.4); **P′** is SK_YT alone, the test in the text's forms with the present definition;
- **X** (SK_X1 = 2): 𝔛^Ω_(1,t) with (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) under one supremum (§3), the smaller with the old;
- **Θ** (SK_THC = 1): the third way with θ chosen apart for its two transfers, the smaller with the old;
- **D** (SH_DDF = 0): d² = 0 in the third way, the upper figure for any pointwise d_K²;
- **U** (SK_ULO = 0.11181): υ ∈ [9 − √79, 7] at level six;
- **K**: P, X, J and Θ together;
- **K, no S_M** (K's switches and SK_NOSM = 1): the S_M family dropped (S_tot = S_F in the closing, 𝔯_M = 𝔯_M⁰ = ε_M = 0
  in the routes), S_F kept; the ceiling of every lever on S_M after K;
- **K, no closing** (K's switches and SK_NOCL = 1): the closing dropped, so the figure is 𝔰_\*'s alone; the ceiling of
  every lever on S_F and S_M together after K.

### 2.1 Level four, D_A

| variant | s1 D_A | gain | s2 D_A | gain | after it (s1; s2) |
|---|---|---|---|---|---|
| J | −20.2960 | +0.0006 | (deduced +0.0006) | | closing binds, 𝔰_\* 0.050 away; 𝔨_rec leads C_P⁰ by 0.060 |
| Θ | −20.2966 | +0.0000 | (deduced 0) | | the record is the writer's to 10⁻⁹ in all 4,963 numbers |
| X | −20.2200 | +0.0767 | not run | K − P = +0.110 at s2 | closing binds, 𝔰_\* 0.046 away; 𝔨_rec leads C_P⁰ by 0.065; s2 not run alone: X's share of K is K − P = 0.110 there, against 0.030 at s1, as 𝔛₁'s remainder is 0.31–0.74 of it at s2 (P9) |
| P′ | −20.1839 | +0.1128 | −19.1914 | +0.1136 | closing binds, 𝔰_\* 0.010 away; 𝔨_rec leads C_P⁰ by 0.065; 𝔲 at 200–280 on the faces; P10 margin 0.305; s2: closing binds, 𝔰_\* 0.047 away; 𝔨_rec leads C_P⁰ by 0.162; 𝔲 at 121–169; P10 margin 0.258 |
| P | −20.1743 | +0.1224 | −19.1808 | +0.1242 | closing and 𝔰_\* tie; 𝔨_rec leads C_P⁰ by 0.065; s2: closing binds, 𝔰_\* 0.037 away; 𝔨_rec leads C_P⁰ by 0.162 |
| K | −20.1442 | +0.1524 | −19.0710 | +0.2340 | 𝔰_\* binds, closing 0.012 away; 𝔨_rec leads C_P⁰ by 0.064; s2: closing binds, 𝔰_\* 0.022 away; 𝔨_rec leads C_P⁰ by 0.166 |
| K, no S_M | −20.0410 | +0.2556 | −18.9849 | +0.3201 | the ceiling of every lever on S_M: +0.103 / +0.086 above K; the optimum moves to x 0.2 / 0.14, t₂ 0.03 / 0.01; the closing, S_F's alone, binds with 𝔰_\* 0.022 / 0.001 away; 𝔨_rec leads C_P⁰ by 0.068 / 0.166 |
| K, no closing | −19.7490 | +0.5477 | −18.3462 | +0.9588 | the ceiling of every lever on S_F and S_M together: +0.395 / +0.725 above K; the optimum moves to x 0.8 / 0.75, t₂ 0.1 / 0.03, where the closing would be 0.849 / 1.025 decade short; 𝔨_rec leads C_P⁰ by 0.103 / 0.204 |
| D | −20.2960 | +0.0007 | | | closing binds, 𝔰_\* 0.049 away; C_P⁰ falls 0.455 decade (13.008 → 12.553), and 𝔨_rec, unchanged, then leads C₁ by 0.233 |

What the runs show:
- **P recovers 90 % / 93 % of the free choice, admissibly** (0.1224 of 0.1358 at s1, 0.1242 of 0.1337 at s2). The weight
  𝔲 falls from 768–1,075 to 87–237 on the faces at s1, and from 464–649 to 62–143 at s2 (record shsm uY), and the first
  part of 𝔜₁² falls from 99 % to 50–82 % (P9): the two parts are nearly balanced, as in the free runs.
- **Most of P needs no text** (P′): the evaluator's test in the text's forms, with the definition as it stands, gives
  +0.1128 at s1 and +0.1136 at s2, 92 % / 91 % of P; the products add +0.0096 / +0.0106. The chapter's definition is
  already in those forms (§3, P item 4), so P′ corrects the program, not the chapter, and the 𝔜 half passes with 0.305 /
  0.258 to spare (P10).
- **X adds a lever round 25 did not have**: 𝔛₁ falls a further 0.03–0.19 decade (median 0.05, record x1), worth +0.0767
  alone.
- **Together they pass the free choice** (+0.1524 against +0.1358 at s1, +0.2340 against +0.1337 at s2), because X
  lowers 𝔛₁ itself and, under P, loosens the condition as well. After K the figure is bound by 𝔰_\* at s1, with the
  closing 0.012 away at K's point, and by the closing at s2, with 𝔰_\* 0.022 away. Neither distance is a bound, since
  the rule re-optimises (at P′'s point 𝔰_\* was 0.010 away, yet K gained 0.040 more than P′). Two runs bound what is
  left, each the best the rule's grid allows:
  - **with the S_M family dropped and S_F kept** (row "K, no S_M"), the figure rises +0.103 / +0.086 above K, so no
    further lever on S_M, the integral rule among them, can give more. At its optimum (x 0.2 / 0.14) the closing, now
    S_F's alone, binds again, with 𝔰_\* 0.022 / 0.001 away.
  - **with the closing dropped** (row "K, no closing"), it rises +0.395 / +0.725, the most any lever on S_F and S_M
    together can give. The optimum moves to x 0.8 / 0.75, where the closing would be 0.849 / 1.025 decade short.

  K turns S_M from the larger part of the closing's S_tot into the smaller: S_M leads S_F by 0.113 / 0.078 decade at the
  writer's optimum, and S_F leads S_M by 0.348 / 0.564 at K's (computed, records SMab and the rule's S_F, S_M). What
  lies between the two ceilings needs S_F lowered, and I did not scope S_F. Beyond the closing, what moves the figure is
  𝔰_\*'s lead entry 𝔨_rec, the same entry as at D\*.
- **The 𝔜 half is certified in the text's forms at both optima measured** (P10, §1.4): log₁₀ of the lower bound of the
  text's old 𝔜^l_(1,t) over the evaluator's new 𝔜_(o,t) is at least 0.048 at the writer's own admissible optimum (the Θ
  run, whose record is theirs) and at least 0.371 at K's. So R-P-GRD25 n3's caveat (the 𝔜 half certified only in the
  evaluator's forms) is removed for s1; at s2 round 25's own admissible optimum passes with 0.016 (the _KZY run, whose
  record is the writer's in all 4,963 numbers), P′'s with 0.258, P's with 0.276 and K's with 0.299.
- Θ is worth nothing: in the third way one transfer dominates at every θ where the third way is taken, so max(min E₁,
  min E_B) = min max(E₁, E_B).

### 2.2 Level four, D\*

| variant | s1 D\* | gain | after it |
|---|---|---|---|
| J | −27.0235 | +0.0095 | 𝔰_\* binds, closing 0.117 away; 𝔨_rec leads C₁ by 0.297 |

At D\* the closing is 0.119 / 0.239 away and 𝔰_\* binds through 𝔨_rec (record), so P, X, Θ and D, which act on S_M or on
C_S, cannot move the figure (deduced; 𝔨_rec's terms with C_S^h are under 2 × 10⁻⁴ of it, §1.3). J is the only candidate
of this scope that reaches 𝔨_rec, through C₁: deduced −0.002 to −0.015 decade on the entry, from the lattice's range of
the ratio and the lead share 0.84 / 0.81; measured, 𝔨_rec falls 0.0095 (20.4106 → 20.4011) against the 0.0098 deduced
from the ratio 0.898 at its supremum (record rJ_krec_sup), and C₁ falls 0.0099 with it, so the lead over C₁ is
unchanged. At s2 D\* I did not run J; the lattice ratio there lies in 0.893–0.980, so the deduced upper figure is ¼ ×
0.81 × log₁₀ 0.893 ≈ −0.010 on 𝔨_rec.

### 2.3 Level six

| variant | case | figure | gain | after it |
|---|---|---|---|---|
| J | s1 D_A | −26.4992 | +0.0014 | 𝔰_\* binds, closing 2.851 away; 𝔐^(2) leads C_P⁰ by 0.139 |
| J | s1 D\* | −35.6698 | +0.0089 | 𝔰_\* binds, closing 5.259 away; 𝔐^(2) leads C₁ by 0.308; ratio at 𝔐^(2)'s supremum 0.898 |
| J | s2 D\* | −30.9507 | +0.0060 | 𝔰_\* binds, closing 4.518 away; 𝔐^(2) leads C₁ by 0.359; ratio at 𝔐^(2)'s supremum 0.897 |
| U | s1 D_A | −26.4997 | +0.0008 | 𝔰_\* binds, closing 2.853 away; 𝔐^(2) leads C_P⁰ by 0.139; υ at the supremum 0.1215 |

- J moves 𝔐^(2) by −0.0014 (20.3254 → 20.3240) and the figure by +0.0014 at s1 D_A; the ratio at 𝔐^(2)'s supremum is
  0.972 (record rJ_M2_sup, the same at every (t₁, t₂, x) of the rule's grid). At s2 D_A the lattice and the ratio are
  the same (§1.1), so the gain is the same to the third decimal (deduced). At D\* J was run (computed): 𝔐^(2) falls
  0.0090 / 0.0060 (27.510 → 27.501, 23.577 → 23.571) against 0.0096 / 0.0096 deduced from the ratio at its supremum
  (0.898 / 0.897, the same at every point of the rule's grid) and the lead share 0.82 / 0.81; C₁ falls 0.010 / 0.007
  with it, so the lead over C₁ stays (0.308 / 0.359).
- U can act only where υ sits at its lower end at the supremum, which is s1 D_A alone (υ = 1/7 there, 0.155 / 0.182 /
  0.214 in the other three, record n18). Its upper figure at the point is 𝔨_T(0.1118)/𝔨_T(1/7) ≈ (2.335/2.429)^(1/2),
  −0.0085 decade on K_♯^υ at 𝔥 ≈ 0 (deduced); measured +0.0008: K_♯^υ at the supremum falls 0.0058 decade, but C₁^r
  rises with 𝔨_R(υ) (§1.2) and the entry nets −0.0008 (20.3254 → 20.3246).
- P, X and Θ do not exist at level six (thm:tl5-hfomega has no products), and D and the other levers on C_S reach 𝔐^(2)
  only through its terms with C_S^h: R-P-GRD25 n2 measured 0.0013–0.0018 for Z1's 0.35–0.45 decade fall in C_S, so any
  further C_S lever is worth under 0.002 at level six (deduced upper figure).

### 2.4 The unpriced items, priced

- **𝔨₀^j in place of 𝔨₂^j in the remainders of 𝔛₁**: this is X. Read with the split of lem:tl5-hfj-face (a), it is
  better than the substitution: (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) under one supremum. +0.0767 alone at s1 D_A; K − P = +0.110 at s2.
  The plain substitution (𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₀^j)^(1/2), SK_X1 = 1) is weaker at every point and I did not run it.
- **A pointwise d_K²**: D is its upper figure, d² = 0: +0.0007 at L4 s1 D_A. Any pointwise d_K² lies between. It does
  not reach the figure, but it lowers C_P⁰ by 0.455 decade at the writer's point, and C_P⁰ is the entry next below 𝔨_rec
  at level four D_A (0.064 / 0.166 after K). So it is the lever that would matter after a new construction of the
  recovery: with C_P⁰ lowered as far as D lowers it, the next entry would be C₁, 0.235 / 0.240 below 𝔨_rec at K's point
  (record _KPK).
- **A choice of way per class**: θ per transfer (Θ) is worth 0.0000; mixing way 1 never helps, since a class kept on its
  own density carries at least max(α 𝔨₀^j, β 𝔨_γ), which is way 1's value (deduced); mixing way 2 with way 3 per
  transfer acts on C_S only, so its upper figure is that of every C_S lever: zero where 𝔨_rec or 𝔐^(2) leads 𝔰_\* and
  the closing is not bound (L4 D\*, L4 D_A after K), under 0.002 at level six.

### 2.5 What is deduced, and the one-point assumption

Every deduced figure in this report reads a ratio at the supremum point of the entry it changes and assumes every
supremum of that entry stays at that point. A supremum can only move to a point where the changed entry is larger than
at the old one, so a deduced fall of an entry is an **upper figure** for the true fall. Where a run exists, it is quoted
instead. The J runs bear this out, each measured fall at or below its deduced one: on 𝔐^(2), s1 D_A deduced ¼ × 0.61 ×
log₁₀ 0.972 = −0.0019, measured −0.0014, and s1 / s2 D\* deduced −0.0096 / −0.0096, measured −0.0090 / −0.0060; on 𝔨_rec
at L4 s1 D\*, deduced −0.0098, measured −0.0095.

### 2.6 Checks (computed)

- Base: levelK.py with every SK switch off reproduces the writer's _ZSY at L4 s1 D_A (4,963 numbers, none differing at
  relative 10⁻⁹) and _ZC at L6 s1 D_A (4,077 numbers; the one difference is the environment key SH_YCON, which the
  writer's older program did not record).
- The joint constant: closed form against a brute-force λ_max(L Lᵀ) over 20,000 random frames, to 2 × 10⁻¹⁵
  (chkjoint.py); over the lattice it is never above the text's.
- P10's lower bound uses only the definition of 𝔱_(3,0)(t; 𝔲_M) (lem:tl5-hfe-face (c)) with its terms dropped; 𝔲_M is
  recovered per face from the evaluator's old 𝔜′, and comes out at points of the evaluator's own grid of weights
  (10^(23/8) = 749.894 and 10³, levelK.py:1751) to 10⁻¹², which checks the recovery.
- Θ's record against the writer's: identical to 10⁻⁹ (leafcmp.py), so it doubles as a third base check; and _KZY (every
  switch off, L4 s2 D_A) is the writer's s2 record in all 4,963 numbers, a fourth.

## 3. What would be needed to draft each candidate

Each candidate below either changes a definition so that every choice admissible before stays admissible, or takes at
each point the smaller of the new bound and the one it replaces; so containment holds and no theorem changes its
statement. The evaluator is `levelK.py` (§5); its switches are named in brackets. Lines are chapter 87 at b5a3b43b.

**P, the admissible rule in products, level four [SK_YP, with SK_YT].** One definition rewritten and one proof sentence:
1. *The definition* (87:11237–11238). A choice is admissible if, for every t, 𝔛^Ω_(1,t) 𝔜_(o_t,t) ≤ 𝔛^u_(1,t)
   [𝔨₂]_t^(1/2) 𝔜_(∘,t) and 𝔛^Ω_(1,t) 𝔜′_(o_t,t) ≤ 𝔛^u_(1,t) [𝔨₂]_t^(1/2) 𝔜′_(∘,t). By (b)'s first inequality every
   choice admissible in the present sense is admissible in this one, so every statement "for an admissible choice"
   (87:11046, 11250, 11324, 11345, 11408) keeps its truth.
2. *The proof of (b)* (87:11293–11295). Replace "𝔜^Ω_(1,t) ≤ 𝔜^l_(1,t) [𝔨₂]_t^(1/2) and 𝔜′^Ω_(1,t) ≤ 𝔜′^l_(1,t)" by the
   two products. 𝔛^Ω_(1,t) multiplies exactly 𝔜^Ω_(1,t) in S_M^Ω and (𝔜′^Ω_(1,t) ϱ + 𝔜″^u_(1,t) η₀) in 𝔯_M^Ω
   (87:11241–11244); the part with η₀ is compared through (b)'s first inequality, as now. The term-by-term comparison
   then goes through unchanged.
3. *rem:tl5-hfomega-what* (87:11397–11398 and 11407–11408): "the containment needs both at most those of ∘" becomes "the
   containment needs both, multiplied by 𝔛^Ω_(1,t), at most those of ∘ multiplied by 𝔛^u_(1,t) [𝔨₂]_t^(1/2)"; for (d),
   𝔛^Ω_(1,t) does not involve 𝔰₁, 𝔵^z or 𝔵^ψ, so its forms with Ξ are itself and the sentence stands with "in products".
4. *Nothing for SK_YT.* The condition is already written in the text's forms (eq:tl5-hfomega-factors, 87:11232, against
   eq:tl5-hfe-constants, 87:7582, with 𝔱_(3,1)(t; 𝔲_M) := [2𝔲_M⁻¹ 𝔳₀⁶ R⁻³ |∂_γ|²]_t, lem:tl5-hfe-face (c),
   87:7476–7478). Only the evaluator's test was coarser: it formed both sides with dgam ≥ |∂_γ|, which pins 𝔲 at 𝔲_M.
   What the writer must change is the program: the test in the text's forms on both sides (P5 of mkK.py does it). Alone,
   with the definition as it stands, this is P′: +0.113 / +0.114 at s1 / s2 (§2.1), most of P, at no cost in text.
5. *The 𝔜 half in the text's forms (checked, P10).* The text's old 𝔜^l_(1,t) is (μ 𝔱_(3,0)(t; 𝔲_M) + 𝔱_(3,1)(t; 𝔲_M)
   [𝔩(𝔙₂)]_t²)^(1/2) with separate face suprema, so 𝔜^l_(1,t) ≥ (μ 𝔲_M [𝔳₀⁶ R⁻³]_t)^(1/2), dropping the term with
   |D̂∂_γ|² and the term with 𝔱_(3,1). The evaluator's new 𝔜_(o,t) bounds the text's from above. Where this lower bound
   exceeds the evaluator's new one, the 𝔜 half holds in the text's forms; P10 records the margin (§2). This answers
   R-P-GRD25 n3 for the runs measured, and needs no text: it is a check of the record.

**X, the zeroth-order remainders of 𝔛₁, level four [SK_X1 = 2].** One clause, one bound, one sentence, one definition:
1. *lem:tl5-hfj-face (a) split* (statement 87:9150–9154, proof 87:9172–9174). Its proof already shows |Ψ|² = 𝔨₀^j P₀[Ψ]
   and |D̂Ψ|² ≤ 𝔨₂′ P₁[Ψ] with P₀ + P₁ ≤ e_o[Ψ] + κ′ e_i[Ψ] at every point (the statement keeps only the maximum). State
   it: "in particular, at every point, for all a, b ≥ 0, (a |D̂Ψ| + b |Ψ|)² ≤ (a² 𝔨₂′ + b² 𝔨₀^j)(e_o[Ψ] + κ′ e_i[Ψ])",
   by Cauchy–Schwarz on the split.
2. *lem:tl5-hfomega-fam (c)* (87:11188, proof 87:11211–11215). Add 𝒵_g := (Σ_C 𝔬_C² |Ψ_C|²)^(1/2), with the words and
   weights of 𝒟_g, and (𝒟_g + b 𝒵_g)² ≤ (𝔨₂′ + b² 𝔨₀^j)(1 − κκ′) ε_g, from 1 by Minkowski over the words.
3. *The proof of lem:tl5-hfomega-mixed (a), μ² X₁* (87:11258–11261). Each monomial of R′_(J,B) is at most Λ_a |Ψ_(σB)|
   (87:7171–7174, the same remainders), zeroth order, so the remainders give at most ϖ₁^(1/2) 𝒵_g, not ϖ₁^(1/2) 𝒥_g;
   then (Σ_(J,B) 𝔶_(|J|) μ⁴ |ℒ^J D̂Ψ_B|²)^(1/2) ≤ (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) ε_Σ^(1/2) at each point.
4. *The definition* (87:11229): 𝔛^Ω_(1,t) := C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [(𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2)]_t. It is at most the present
   one at every point (𝔨₀^j ≤ 𝔨₂^j and √(a + b) ≤ √a + √b), so (b)'s first inequality and its proof stand. With P, this
   lowers the right side of no condition and the left side of both, so admissibility only gets easier.

The words must be checked once: 𝒟_g counts the words JB (lengths 2 to 4) and 𝒵_g the words σB (lengths 2 to 3), both
inside the set over which ε_g sums, each counted once, which is what 2 needs. 𝔛^Ω_(2,t)'s remainders R_(J,Z) carry first
derivatives too and are not touched; 𝔛₂𝔜₂ is 1.07 / 1.50 decade below 𝔛₁𝔜₁ (record), so nothing would be gained there.

**J, the joint 𝔨_dir, both levels [SK_JNT = 1].** One corollary, one constant:
1. *Corollary of lem:tl5-hfpi-column (c)* (87:10733–10734, proof 87:10758–10770): the five columns' Gram matrix in the
   metric dual to P₁ is block diagonal (§1.1), so (c) holds with 𝔨_dir^J := max(λ_max(|T|⁻² [[𝔨_γ, 1 − κ′/c], [1 − κ′/c,
   𝔨̃_γ + |T|² 𝔨_ℓ′]]), 𝔨_γ λ_M⁻¹), 𝔨_ℓ′ := 𝔨_(E₁) (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + 𝔨̃_γ tr M⁻¹. The proof is the five entries of
   §1.1, each one line from the definitions of lem:tl5-hfpi-dir (87:10654–10672); it uses k(∂_γ, v_ab) = 0, which needs
   k(∂_γ, E₁) = 𝔨_∥ ∂_γ^1 (87:10662).
2. *Its use.* 𝔨_dir enters only through (c): in 𝒟_γ(𝔙) of lem:tl5-hfomega-fam (c), in the transport of C₁
   (eq:tl5-hfa-c1, 87:8832–8840) and in 𝔜_(o,t). Put min(𝔨_dir, 𝔨_dir^J) in eq:tl5-hfpi-kdir (87:10718), or define 𝔨_dir
   by it; no other text changes. It is exact (attained by a frame), so nothing more can be had from (c).

**U, the range of υ, level six [SK_ULO = 0.11181].** One fact, one proof sentence and the range at fourteen sites:
1. *The fact* 𝔨_♯² ≥ 5𝔨_tr² for every 𝔥 ∈ [0, 1): from eq:tl5-hfk-rec's 𝔨_♯² = 1 + (2 + √2𝔥)²/(1 − 𝔥)² (87:6584) and
   𝔨_tr² (87:8430), 𝔨_♯² − 5𝔨_tr² = 𝔥 (3𝔥 + 3/√2 − 2)/(1 − 𝔥)² ≥ 0.
2. *The proof of lem:tl5-hfr-low* (87:8619–8622): with 1, (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 9𝔨_♯² wherever 3υ + 6υ⁻¹ ≤ 54, that is
   on [9 − √79, 9 + √79] ⊃ [0.1118, 7]; 𝔨_R(υ)² ≤ 8𝔨_♯² needs υ ≥ 1/36 and 𝔨_T(υ)² ≤ 8𝔨_♯² needs υ ≤ 38/3. So the proof
   holds on [9 − √79, 7]; [1/8, 7] is a round subset (3/8 + 48 = 48.375 ≤ 54).
3. *The range* "[1/7, 7]" at fourteen sites becomes the new one: 87:8590, 8622 (the lemma and its proof), 8633
   (def:tl5-hfr-constants), 8705, 9018, 9284, 9597, 9854, 10969 and 11356 (the hypotheses of the theorems at N ≥ 6),
   8756, 10256, 10263 and 10437 (remarks that restate it). Each of these states the range or cites lem:tl5-hfr-low for
   it; I found no other argument that uses the end 1/7 (grep of "1/7" over chapter 87).

## 4. Obstructions and caveats

- **Some of the evaluator's inputs are not valid bounds** (S-RIG, notes/reports/RIG-S3-A2.md at 8f29e4d3, record).
  - DZ1 = {1: 2.19, 2: 1.78} (levelJ.py:18), used as max_Z |D̂Z|, holds only at (1, D_A): the proved suprema are 2.1399
    / 1.9582 / 2.5162 / 2.1795 at (1, D_A) / (2, D_A) / (1, D\*) / (2, D\*).
  - DZ2 (levelJ.py:90, 736) falls below the proved lower bound at three seed-1 points.
  - zfr (𝔷, levelJ.py:337) is exceeded at 2 of 180 points, by up to 1.022. ZT holds in every case.

  My copy inherits all four unpatched (levelK.py:19, 91, 369, 750, 768). **Every gain in this report is a difference
  between two runs that share these inputs, so the gains should mostly stand.** DZ-FIX is measuring how far the pinned
  targets move; I did not duplicate it. From the code of levelK.py, this is what runs through them:
  - **𝔨_rec and 𝔐^(2).** 𝔷₁′ = 3 (ZT² + 6 DZ1²)^(1/2) and 𝔷₂′ = 2√7 DZ2 (:789–790) enter both entries, and 𝔨₁ = K_♯
    K_rec (1 + 𝔷′) + … (:792). The coupling α_𝔄 is built from the Lie terms 3√7 DZ1 and 2√7 DZ2 of the zeroth-order step
    (:100–103, :124–126). With the proved DZ1 at D\*, 𝔷₁′ rises by 14 % / 22 % (s1 / s2), and the term with 𝔷₁ (1.6 % /
    2.3 % of 𝔨_rec, §1.3) adds about 0.001 / 0.002 decade (deduced). The coupling's DZ1 part rises too, by an amount I
    did not measure.
  - **J** acts on the transport term, which carries none of the four. Their growth only dilutes J's share of the entry,
    so J's gains may fall by a few per cent of themselves (deduced), not more.
  - **The C_S levers.** C_S (C_P⁰'s entry, the third way, C_S^h) carries μ𝔷² and d² = 6 DZ1² (:315–316), so Θ, D and the
    per-class way run through them. D's +0.0007 was measured at s1 D_A, where DZ1 holds. Where DZ1 must rise, the term D
    removes grows as DZ1², so D's fall of C_P⁰ would be larger than the 0.455 decade measured.
  - **P, P′ and X** act on S_M. The new factors carry none of the four: 𝔛^Ω_(1,t) (its 𝔨₂, 𝔨₂′, 𝔨₀^j and ϖ₁ come from
    the couplings' b, the face constants and the Lie constants of 𝒳, :129, :915, :939, :1737–1739), the new 𝔜 with its
    direction-resolved column (SH_YCOL, :1794) and 𝔜′. The old 𝔜^l_(1,t) does carry them, through 𝔩(𝔙₂) = [K_♯ K_rec (1
    + μ^(1/2) 𝔷′) + … + α terms]_t (:1744, :1748). But it sits on the side of the condition that a larger value only
    loosens, and P10 drops that term, so the certificate stands. Every face takes the new option in every run measured
    (new_share 1), so the value of S_M carries none of them. I did not trace S_F or 𝔛₂'s λ̃. Their gains are exposed
    instead through what binds after them. After K, 𝔰_\* binds through 𝔨_rec at s1 and lies 0.022 from binding at s2,
    where the writer's optima had it 0.049 / 0.058 away. If valid inputs raise 𝔨_rec, 𝔰_\* falls in every run and binds
    at K's point first. Held at the two optima, K's gain would fall by at most 0.049 / 0.036, to the difference of 𝔰_\*
    between them, 0.103 / 0.198 (deduced from the records; the rule re-optimises both runs, so this is an estimate, not
    a bound). That could happen in every case but s1 D_A through DZ1, and at s1 D_A through DZ2 and 𝔷.
  - **The two ceilings of §2.1** (K, no S_M; K, no closing) are set on 𝔰_\*'s side, by leps_s (levelK.py:2336), which
    falls one for one with lsupW, the supremum of 𝔰_\*'s entries. So they carry DZ1, DZ2 and the coupling through 𝔨_rec
    and are the most exposed figures of §2.1. S_M's value carries none of the four (above) and S_F I did not trace, so
    the lead of S_F over S_M after K is exposed, if at all, through S_F.
  - **Other figures that move with the inputs:** the coupling figure (halving it buys 0.027 / 0.011 at L4 D\*) and every
    lead between entries in §6's table.

- **The grid.** Every face supremum in the records is a maximum over the evaluator's nodes, as in every round. SK_YT's
  test and P10's lower bound use the same nodes and the same exact functions (|∂_γ|², (∂_γ^1)², 𝔳₀⁶ R⁻³), so they
  certify on the grid exactly as the writer's records do, no more.
- **One μ.** Every gain is at the writer's optimal μ for its case; with μ free it can only be larger.
- **P changes a definition the review leaned on.** R-P-GRD25 m1 restricts the carry-over of lem:tl5-hfxi-theta (d) at
  level four to an admissible choice. With "admissible in products" the restriction reads the same, since 𝔛^Ω_(1,t)
  carries none of 𝔰₁, 𝔵^z, 𝔵^ψ, so its forms with Ξ are itself; but the sentence at 87:11407–11408 must be rewritten
  with the products, and the reviewer will want the comparison of (d) through the constants with index Π re-read with
  it.
- **P's 𝔜 half is certified by a measurement, not by the text.** P10 shows the condition 𝔜_(o_t,t) ≤ 𝔜_(∘,t) holds in
  the text's forms with 0.048 decade to spare at the writer's optimum and 0.371 at K's (s1; s2: 0.258 at P′'s, 0.276 at
  P's, 0.299 at K's, 0.016 at the writer's own, the thinnest margin measured). A writer who adopts P should carry P10
  (or its stronger form with the dropped terms restored) as a check of each run; a run in which the margin turned
  negative would be admissible only in the evaluator's forms, as round 25's were.
- **X rests on a clause read from a proof.** The split |Ψ|² = 𝔨₀^j P₀, |D̂Ψ|² ≤ 𝔨₂′ P₁, P₀ + P₁ ≤ e_o + κ′ e_i is in the
  proof of lem:tl5-hfj-face (a) (87:9172–9174), not its statement; it must be promoted to the statement. The second
  fact, that the remainders R′_(J,B) of μ² X₁ are zeroth order, is stated at 87:7171–7174 (in the proof of
  lem:tl5-hfu-mixed) for the same remainders. The words of 𝒟_g and 𝒵_g must be checked to lie in ε_g's set with their
  weights, each word counted once; I checked the lengths (JB of length 2 to 4, σB of 2 to 3, ε_g over |C| ≤ 4) but not
  the weights 𝔬_C line by line.
- **SK_YT reads 𝔲_M back from the old 𝔜′.** The program does not store 𝔲_M; P5 recovers it per face from the old part
  with ϱ. It comes out on the evaluator's own grid of weights to 10⁻¹² (§2.6), but a writer should pass 𝔲_M explicitly.
- **J is exact, so it is the last of 𝔨_dir.** It is attained by a frame on every node; any further fall of C₁'s
  transport term needs a different form of the transport, not a sharper constant.
- **U touches fourteen statements** (§3), all of them a range or a citation of it. Containment is not at issue (the
  theorems hold for every υ in the range and the rule chooses), but the edit is wide for a gain at one case.
- **The C_S levers are dead at both levels** (with the present DZ1 and 𝔷; see the first bullet). Θ measured 0.0000, D
  +0.0007 at its upper figure; the per-class way can only lower C_S, which enters no lead entry by more than 2 × 10⁻⁴
  (𝔨_rec) or through an elasticity of about 0.004 (𝔐^(2), R-P-GRD25 n2).
- **The deduced figures** (§2.5) read the supremum point and are upper figures for the fall of their entry.
- **Appendix C.** Every gain above changes the level-four figures that Appendix C pins. I did not work on Appendix C;
  A-APPC3 is re-pinning it, and a round 26 that adopts P or X would hand it new targets.

## 5. Files

All under scratchpad/scopek/ (full path
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopek/).
- **Programs.**
  - `levelJ_f8fc0999.py` (and `levelJ.py`, the same bytes): the writer's program, copied from pgrd25/, untouched.
  - `mkK.py` (md5 4bb8ce9f; its earlier versions `mkK_6dfc849d.py`, `mkK_ed96fa7d.py`): writes `levelK.py` from
    `levelJ_f8fc0999.py` by asserted replacements P1–P12:
    - P1 SK_JNT, the joint 𝔨_dir;
    - P2 SK_ULO, the lower end of υ at N ≥ 6;
    - P3 SK_X1, the remainders of 𝔛₁ (1: 𝔨₀^j in place of 𝔨₂^j; 2: the pointwise (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2));
    - P4 SK_YP, the products;
    - P5 SK_YT, the 𝔜′ test in the text's forms;
    - P6 the joint ratio at the suprema;
    - P7 SK_THC, θ per transfer;
    - P8 a fuller print;
    - P9 and P10, diagnostics at x = 0.05 (what is left in 𝔛₁𝔜₁; the 𝔜 half's certificate);
    - P11 SK_NOCL, diagnostic only: the closing dropped, the ceiling of any lever on S_F and S_M together;
    - P12 SK_NOSM, diagnostic only: the S_M family dropped (S_tot = S_F, 𝔯_M = 𝔯_M⁰ = ε_M = 0), S_F kept, the ceiling of
      any lever on S_M.

    Every SK switch is off by default, and with all of them off levelK.py is levelJ.py (§2.6). Line numbers of
    levelK.py in this report are of bc0651f4, the version before P12; the final version, c0793d46, adds P12's three
    lines (6, 2331, 2332), so its lines are one later from line 6 and three later from 2330; those of levelJ.py are
    S-RIG's.
  - `levelK.py` (md5 c0793d46), with copies of each version a run used: `levelK_f429af9a.py`, `_25e8c952`, `_52c57d10`,
    `_6da656ac`, `_bd73ecb2`, `_84e4181f`, `_bc0651f4`, `_c0793d46`. `runs.done` names the version of every run.
  - `runK.sh`, `chainK.sh` (`[JT=secs] chainK.sh WAITPID|none "SUF|ENV|S N U MU|PRE" ...`), `prK.py` (`python3 prK.py
    SUF`: the figure, its gain on the writer's record, what binds, the entries of 𝔰_\*, the SK record), `leafcmp.py`
    (record against record, every number), `chkjoint.py` (the joint constant against brute force).
- **Records** (levelV_s{S}_{N}_{U}_vq_dDK{SUF}.json, logs j_s{S}_N{N}_{U}_vq_dDK{SUF}.log):
  - _ZSY, _ZC: the base checks;
  - _KJ1: J at L4 s1 D_A, L6 s1 D_A, L4 s1 D\*, L6 s1 and s2 D\*;
  - _KYB: P at s1 and s2 D_A;
  - _KX2: X at s1 D_A;
  - _KTH: Θ;
  - _KPK: K at s1 and s2 D_A;
  - _KUL: U at L6 s1 D_A;
  - _KYT: P′ (SK_YT alone) at L4 s1 and s2 D_A;
  - _KZY: every switch off at L4 s2 D_A, the fourth base check and P10 at the writer's s2 optimum;
  - _KDD: D (SH_DDF = 0) at L4 s1 D_A;
  - _KNC: K with the closing dropped (SK_NOCL) at L4 s1 and s2 D_A;
  - _KNS: K with the S_M family dropped (SK_NOSM) at L4 s1 and s2 D_A;
  - the logs _KD: the joint ratio over the lattice at s2 D_A and both D\*;
  - _KR0: the level-four record of a restricted-grid check that failed (NOTES.md, 07:56), used nowhere; the level-six
    run was stopped before it wrote one (its log is empty).
- **The writer's records**, copied: `p25/` (round 25's _ZSY, _ZSC, _ZC and their logs); `base/` (round 24's _w5s).
- **Notes**: `NOTES.md`, with every run, PID and finding in order. Drafts of this report: `draft_*.md` and `fills.json`,
  joined by `assemble.py` and reflowed by `reflow.py` (which asserts the words unchanged); `edit_ceil.py` made the last
  rewrite.

## 6. Ranked recommendation for round 26

1. **K at level four D_A: P and X together** (J and Θ come with it at no cost). +0.152 at s1 and +0.234 at s2, computed,
   with the 𝔜 half certified in the text's forms (P10). The text is one definition rewritten (admissible in products,
   87:11237–11238), one proof sentence (87:11293–11295), two sentences of rem:tl5-hfomega-what, one clause promoted from
   a proof (lem:tl5-hfj-face (a)), one bound added to lem:tl5-hfomega-fam (c), one sentence of the proof of
   lem:tl5-hfomega-mixed (a) and 𝔛^Ω_(1,t)'s definition (87:11229). The program needs SK_YT's test in the text's forms,
   SK_YP's products, SK_X1 = 2, and P10 kept as a check of each run. No theorem changes its statement.
   - The first step costs no text: **P′**, the evaluator's 𝔜′ test in the text's forms with the definition as it stands,
     is +0.113 at s1 and +0.114 at s2, 92 % / 91 % of P. It corrects the program, not the chapter, so round 26 should
     take it whatever else it takes.
   - With P′ in hand, the text's edits add the rest: the products (P − P′, +0.010 at s1, +0.011 at s2) and X (K − P,
     +0.030 at s1 and +0.110 at s2). At s2, where 𝔛₁'s remainder is the larger part of 𝔛₁, X is the edit worth making
     first.
   - After K the figure is bound by 𝔰_\* at s1 and by the closing at s2, with 𝔰_\* 0.022 away; 𝔨_rec leads 𝔰_\*, over
     C_P⁰ by 0.064 / 0.166. With the S_M family dropped it rises +0.103 / +0.086 above K, the most any further lever on
     S_M can buy; with the closing dropped it rises +0.395 / +0.725, and the difference needs S_F, now the larger part
     of the closing (0.35 / 0.56 decade over S_M), which this scope did not price (computed).
2. **J at both levels.** +0.0014 (L6 s1 D_A), +0.0006 (L4 s1 D_A), +0.0095 (L4 s1 D\*), +0.0089 / +0.0060 (L6 s1 / s2
   D\*). One corollary of lem:tl5-hfpi-column (c) and a minimum in eq:tl5-hfpi-kdir. It is exact, so it closes the
   question of 𝔨_dir. It is cheap and small, and it is the only item of this scope that reaches 𝔨_rec and 𝔐^(2) in every
   case.
3. **U at level six, s1 D_A only, and only alongside other edits of those statements.** +0.0008 (computed). One fact
   (𝔨_♯² ≥ 5𝔨_tr²), one proof sentence (87:8619–8622) and the range at fourteen sites. The supremum's υ moves to 0.1215,
   inside the new range, so no wider range would move that point further; there C₁^r's rise with 𝔨_R(υ) takes back most
   of what K_♯^υ gives (§1.2).
4. **Not recommended:**
   - Θ (0.0000);
   - D (+0.0007 at its upper figure, d² = 0), worth scoping again only once the recovery entry has been lowered, since
     the entry it lowers is C_P⁰ (§2.4);
   - the per-class way, whose upper figure is that of every C_S lever: zero where the recovery entry leads, under 0.002
     at level six;
   - the integral rule, at most +0.103 / +0.086 after K (the ceiling of S_M, §2.1); before X its upper figure, the free
     choice, stood only 0.013 / 0.010 beyond P;
   - the plain 𝔨₀^j substitution, dominated by X.

**Are the levers running out? Yes, for the present construction, with one part unpriced.** After K, every case at both
levels is bound by 𝔰_\* through the recovery entry (𝔐^(2) at level six, 𝔨_rec at level four), or, at L4 s2 D_A, has 𝔰_\*
within 0.022 of the closing. At L4 D_A the closing still holds room: no lever on S_M can add more than +0.103 / +0.086,
and levers on S_F with it no more than +0.395 / +0.725 (ceilings, computed); S_F is the one part of the present
construction this scope did not price. The recovery entry is at the floor of its construction:
- K_♯^υ, the factor of the recovery, is attained (lem:tl5-hfr-rec (a) is sharp at a diagonal Hessian) with T leading at
  every supremum; only the υ range at L6 s1 D_A is left in it (U);
- 𝔨_dir is exact after J;
- C₁ is an interpolation optimal in its weight, its first-order factors are the face constants, and its coupling part
  (12 % / 5 % of C₁ at D\*) is the operator norm of def:tl5-hfp-constants, which only a new lemma about 𝔄 could lower
  (halving it would buy 0.027 / 0.011 at L4 D\*, record);
- the terms with C_S^h are under 2 × 10⁻⁴ of 𝔨_rec and reach 𝔐^(2) with an elasticity of about 0.004.

These distances are measured with the evaluator's present DZ1, DZ2 and 𝔷 (§4). Valid inputs would move the ceilings and
the leads, since the recovery entry carries them; they would not move the floors of K_♯^υ and 𝔨_dir, which carry none of
the four, but C₁'s coupling part does carry them.

How far each case is from the floor of the present construction, and how far its lead entry is from the next entry (the
most a new construction of the recovery could buy before another entry binds, in decades of the entry; the figure moves
about one for one at L6 s1 D_A, measured by J):

| case | left to the floor (this scope's levers) | lead entry over the next |
|---|---|---|
| L6 s1 D_A | 0.0008 (U) + 0.0014 (J) | 𝔐^(2) over C_P⁰ 0.140 |
| L6 s2 D_A | about 0.0014 (J, deduced) | 𝔐^(2) over C_P⁰ 0.247 |
| L6 s1 / s2 D\* | J only: +0.0089 / +0.0060 (measured) | 𝔐^(2) over C₁ 0.307 / 0.358 |
| L4 s1 / s2 D\* | J only (+0.0095 at s1, measured; at most about 0.010 at s2, deduced) | 𝔨_rec over C₁ 0.297 / 0.347 |
| L4 s1 D_A | K: 0.152 | after K, 𝔨_rec over C_P⁰ 0.064 (over C₁ 0.235, if a d_K² lowers C_P⁰ as D does); S_M at most +0.103, S_F and S_M at most +0.395 |
| L4 s2 D_A | K: 0.234 | after K, closing binds with 𝔰_\* 0.022 away; 𝔨_rec over C_P⁰ 0.166 (over C₁ 0.240 with D's C_P⁰); S_M at most +0.086, S_F and S_M at most +0.725 |

So round 26 can take about 0.15 / 0.23 at level four D_A and about 0.01 elsewhere from this scope. Beyond that, level
four D_A has the closing's ceilings above, which only levers on S_M and S_F can reach; every other case needs the
recovery entry itself sharpened, which means a different construction of the recovery (or a lemma on the coupling), not
a sharper constant in the present one. I did not scope such a construction.
