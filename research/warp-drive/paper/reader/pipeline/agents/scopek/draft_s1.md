## 1. What each part is made of, and what in it is wasted

### 1.1 The joint 𝔨_dir (task 1; deduced, then computed)

**What the text has.** lem:tl5-hfpi-column (c) (87:10733–10734) bounds |𝒳_γ (D̂Φ_Z)_Z|² ≤ 𝔨_dir Σ_Z P₁[Φ_Z] with
𝔨_dir of eq:tl5-hfpi-kdir (87:10718). Its proof (87:10758–10770) bounds the five columns one at a time and adds:
- the two parts with Φ_T, D̂_(∂_γ)Φ_T in column E₀ and D̂_(∂̃_γ)Φ_T in column E₁, enter as |T|⁻² (𝔨_γ + 𝔨̃_γ) =
  𝔨_T^γ, as if they were independent;
- the rotation part of column E₁ enters through 𝔨_ℓ, which uses λ_M⁻¹ |∂_γ^∥|² for (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥.

**The exact constant (deduced).** Let k be the metric dual to P₁: on (ê₄, ê₃, leaf) it is diag(1, 1/(cκ′), 𝔨_∥),
since P₁ = |D̂_(ê₄)Ψ|² + cκ′ |D̂_(ê₃)Ψ|² + (c + κ′) Ω̂² |∇̸Ψ|² (lem:tl5-hfpi-dir, 87:10654–10672). Each column of
𝒳_γ is a sum over Z of D̂_X Φ_Z with fixed vectors X, so the best constant in (c) is the largest eigenvalue of the
5 × 5 Gram matrix G_rs = Σ_Z k(X_(r,Z), X_(s,Z)), the tensor values being Euclidean. Its entries:
- k(∂_γ, ∂_γ) = 𝔨_γ, k(∂̃_γ, ∂̃_γ) = 𝔨̃_γ, k(E₁, E₁) = 𝔨_(E₁), k(∂_γ, ∂̃_γ) = 1 − κ′/c;
- k(∂_γ, E₁) = 1/(√c Ω̂) = 𝔨_∥ ∂_γ^1, so k(∂_γ, v_ab) = Σ_j c^ab_j (∂_γ^j/(√c Ω̂) − ∂_γ^1 𝔨_∥ ∂_γ^j) = 0; and
  k(∂̃_γ, E₁) = 0;
- Σ_(a<b) k(v_ab, v_ab) = 𝔨_(E₁) (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + 𝔨̃_γ tr M⁻¹ =: 𝔨_ℓ′ ≤ 𝔨_ℓ, using C Cᵀ = M⁻¹ and (∂_γ^1)² 𝔨_∥
  = 𝔨̃_γ (87:10662).

So G is block diagonal, with the block {E₀, E₁} equal to |T|⁻² [[𝔨_γ, 1 − κ′/c], [1 − κ′/c, 𝔨̃_γ + |T|² 𝔨_ℓ′]] and
the block {f_j} equal to 𝔨_γ M⁻¹, and

    𝔨_dir^J := max(λ_max(|T|⁻² [[𝔨_γ, 1 − κ′/c], [1 − κ′/c, 𝔨̃_γ + |T|² 𝔨_ℓ′]]), 𝔨_γ λ_M⁻¹)

is the exact constant of (c): attained, and at most 𝔨_dir. Checked against a brute-force λ_max(L Lᵀ) over 20,000
random frames to 2 × 10⁻¹⁵ (computed, chkjoint.py).

**Why it is worth so little (deduced).** With b̂ small, 𝔨_γ ≈ 𝔨̃_γ = 1 + κ′/c and the T block has eigenvalues 2 and
2κ′/c, against the text's trace 2(1 + κ′/c). So the ratio is about 1/(1 + κ′/c), and κ′/c is 0.020–0.026 on the
D_A lattice (up to 0.115 on D\*). SCOPE-H's 0.75 and the random frames (median 0.665) do not describe these frames: there κ′/c is not small.

**Measured (computed).** Over the whole lattice, the ratio 𝔨_dir^J/𝔨_dir is:

| lattice | min | 1 % | 10 % | median | 90 % | max | κ′/c |
|---|---|---|---|---|---|---|---|
| s1 D_A | 0.968 | 0.969 | 0.975 | 0.980 | 0.980 | 0.980 | 0.020–0.026 |
| s2 D_A | 0.968 | 0.969 | 0.975 | 0.980 | 0.980 | 0.980 | 0.020–0.026 |
| s1 D\* | 0.847 | 0.887 | 0.903 | 0.971 | 0.980 | 0.980 | 0.020–0.115 |
| s2 D\* | 0.893 | 0.899 | 0.906 | 0.971 | 0.980 | 0.980 | 0.020–0.115 |

(computed: levelK.py with SK_JNT=1, P21DIAG=1, records _KJ1 and _KD, quantiles 0, 0.01, 0.1, 0.5, 0.9 and 1 over the
nodes). The joint constant is never above the text's (frac_gt1 = 0).

The R block (𝔨_γ λ_M⁻¹) leads nowhere, and 𝔨_ℓ′/𝔨_ℓ ≥ 0.99999 on the D_A lattice and ≥ 0.9989 on D\* (records
_KJ1; ∂_x is M's eigendirection with eigenvalue R² e^(−2(P+Q)), and λ_M⁻¹ is attained along it). At the suprema the
ratio is 0.972 for 𝔐^(2) at level six (s1 D_A)[[KDSUP]].

### 1.2 Level six: the entry 𝔐^(2) (record and deduced)

𝔐_r^(2) = max_B 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹ α_𝔄 𝔐_p^(2) (eq:tl5-hfr-low, 87:8593–8594), and at the supremum it is
𝔨_rec^r(∅) to about 1 %, with C_S^h and the couplings in the rest (record; R-P-GRD25 n2: the entry falls only
0.0013–0.0018 when Z1 lowers C_S by 0.35–0.45 decade). 𝔨_rec^r(∅) is C₁^υ(Γ) to about 98 %, and C₁^υ(Γ) is
K_♯^υ(p) times C₁^r(Γ) formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ (lem:tl5-hfr-fam, 87:8546–8562). So the entry is two
factors:
- **K_♯^υ** (lem:tl5-hfr-rec, 87:8426–8445). At the supremum T leads in all four cases, and K_♯^υ is 0.697 / 0.702 / 0.714 /
  0.727 of the unsplit factor 𝔨_♯ K_rec of lem:tl5-hfk-rec, at υ = 1/7 / 0.155 / 0.182 / 0.214 (s1 D_A / s2 D_A / s1 D\*
  / s2 D\*, record n18 at x\*). This factor is the price of recovering the (1, 1)
  entry from the equation (D̂²Ψ(1, 1) = D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j) + …, 87:10737–10739). It is at its floor: the
  bound of lem:tl5-hfr-rec (a) is attained by the Hessian diag(a, a + 3|b|, −b, −b, −b) in (E₀, E₁, f_j), and the
  split υ is optimal at every point where υ is interior (deduced).
- **C₁^r(Γ)**, which is (X Y)^(1/4) up to fixed factors, with X the face sup of the first-order density and Y the
  transport term (√𝔨_dir + 𝔩_D √𝔨₂′ + 𝔩_J √𝔨_μ)². The lead √𝔨_dir is a median share 0.61 / 0.56 / 0.82 / 0.81 of
  √Y at x = 0.05 (computed). So d log C₁ ≈ ¼ · share · d log 𝔨_dir.

**What can still move it:**
- the joint 𝔨_dir: ¼ · 0.61 · log₁₀ 0.972 ≈ −0.0019 decade at most at s1 D_A (deduced); measured −0.0014 on 𝔐^(2)
  and +0.0014 on the figure. At D\*, where the ratio at the supremum is 0.898 / 0.897 and the share 0.82 / 0.81, the
  deduced fall is 0.0096 and the measured one 0.0090 / 0.0060 (§2.3);
- the range of υ at N ≥ 6. At level six D_A the rule puts υ at the lower end 1/7 at 94 % of the points (s1, record
  n18 ups_lo_frac 0.941), and at the supremum (υ = 1/7 at s1; 0.155 at s2). The range [1/7, 7] comes from
  lem:tl5-hfr-low's proof (87:8619–8622), which uses 𝔨_♯² > 4𝔨_tr². But 𝔨_♯² − 5𝔨_tr² = 𝔥(3𝔥 + 3/√2 − 2)/(1 − 𝔥)²
  ≥ 0 for every 𝔥 ∈ [0, 1), with 𝔨_tr² = (1 + 𝔥/√2)/(1 − 𝔥)² (87:8430). So (3υ + 6υ⁻¹ − 9) 𝔨_tr² ≤ 9𝔨_♯² holds
  wherever 3υ + 6υ⁻¹ ≤ 54, that is on [9 − √79, 9 + √79] = [0.11181, 17.89]; 𝔨_R(υ)² ≤ 8𝔨_♯² needs only υ ≥ 1/36, and
  𝔨_T(υ)² ≤ 8𝔨_♯² needs υ ≤ 38/3. So lem:tl5-hfr-low holds for υ ∈ [9 − √79, 7], for every 𝔥, with no other change;
  [1/8, 7] is a round subset. 1/9 is out of reach of this proof: at 𝔥 = 0, 𝔨_♯² = 5𝔨_tr² exactly and 3/9 + 54 > 54
  (deduced).

  Measured (U, §2.3): +0.0008 at s1 D_A. The supremum's υ moves from 1/7 to 0.1215, inside the new range, and K_♯^υ falls
  0.0058 decade there; but C₁^r is formed with 43^(1/2) 𝔨_Γ^υ/K_♯^υ, and 𝔨_R(υ)² = 𝔨_♯² + (υ⁻¹ − 1) 𝔨_tr² rises as υ
  falls, so the entry nets −0.0008. At s2 D_A and both D\* υ is already interior at the supremum (0.155, 0.182, 0.214),
  so U cannot act there (deduced);
- nothing else in the entry: λ̄_M cannot enter K_♯^υ (the recovery inverts the rotations through c^ab_j, which needs
  λ_M⁻¹, the largest eigenvalue of M⁻¹), and 𝔨_(γ∥) of eq:tl5-hfomega-kgp (87:11055) is the joint constant of a
  derivative along ∂_γ and along the leaf, the special case of §1.1 for one column.
