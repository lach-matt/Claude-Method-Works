**Checks** (computed).
- With P-GRD17 switched off (`G0S_N17=0`), the code reproduces G0r's level-6 headline to 0.001: −29.272 / −27.260 /
  −37.874 / −33.692 (at each case's optimal μ).
- With round 16 on, the level-4 main runs reproduce G0r's round-16 figures to 0.001: −21.652 / −20.597 / −28.486 / −25.662.
  These are also this report's level-4 figures, since P-GRD17 changes nothing at level 4.
- `levelS.py` is built by G0r's recipe (`g0l/levelZ_head.py` + `g0p/levelL_mid.py` + `levelS_tail.py`).
- The containment of lem:tl5-hfn-low holds at every point, μ and x of every level-6 run (6,688 checks):
  - 𝔐_n^(2)/k₁𝔐_p^(2) ≤ 0.41 (0.16–0.21 at the optima's x);
  - 𝔐_n^(1)/k₁𝔐_p^(1) ≤ 0.50 (0.35–0.41 there);
  - the part without the couplings is at most 0.50 of (𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½(1 − 𝔰₁^v)⁻¹𝔯_♯)𝔐_p^(m).

**The confirmed text.** Round 17 was merged at 1a5b14bb as Section 57.32. The reader's fixed copy, proofs/P-GRD17.md at
b19817d3 (md5 abb90f19, read with `git show`, saved as `g0s/P-GRD17_b19817d3.md`), differs from the draft I implemented in
three passages of the chapter text, all wording:
- the last sentence of lem:tl5-hfn-fam's proof;
- "(J, C) with C ∈ 𝔚′" for "(J, B) with B ∈ 𝔚′";
- the first sentence of rem:tl5-hfn-what.

No display and no constant changes, so the figures here are those of the confirmed text (deduced from the diff).

---
## G0s.0 The headline (computed)

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD17** | **10^−28.46** | **10^−26.45** | **10^−37.14** | **10^−32.94** |
| G0r (P-GRD15), main grid | −29.27 | −27.26 | −37.87 | −33.69 |
| **gain** | **+0.808** | **+0.807** | **+0.732** | **+0.749** |
| writer (deduced): "about +0.65 to +0.70"; lower figure at fixed parameters | +0.69 | +0.69 | +0.65 | +0.67 |
| writer's upper figure −log₁₀ r + log₁₀ s + w, with s and w as measured here | 0.821 | 0.819 | 0.743 | 0.759 |
| the fall of 𝔰_\*'s θ-weighted supremum at the optimum | −0.808 | −0.807 | −0.732 | −0.749 |
| route (𝔰) in place of route (𝔯) | −30.86 | −27.85 | −39.42 | −33.88 |
| what binds afterwards | **f, through 𝔰_\*'s term with A**; closing 3.28 away | 2.65 | 4.91 | 4.44 |
| f / ϱ | −28.46 / −24.58 | −26.45 / −23.30 | −37.14 / −30.01 | −32.94 / −27.50 |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭ | 10⁻⁵; 0.17; 3.98 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17; 1.73 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14; 4.53 × 10⁻⁶; 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| log₁₀ S_F (G0r) | 18.66 (19.16) | 17.30 (17.81) | 25.18 (25.61) | 21.51 (21.98) |
| **level 4** (round 16, thm:tl5-hfk; P-GRD17 changes nothing here) | **10^−21.65** | **10^−20.60** | **10^−28.49** | **10^−25.66** |
| G0r (round 16) | −21.652 | −20.597 | −28.486 | −25.662 |
| gain | 0.000 | 0.000 | 0.000 | 0.000 |

- **The gain is the fall of the leading entry, one for one.** The optimum keeps G0r's parameters exactly: the same μ, pair
  (ϑ₁, ϑ₂), 𝔰_♭, x and route, and the same 𝔰₁^v, since none of the caps of 𝔰₁^v involves the entry. So
  f ∝ 𝔰₁^v/sup(C_(∞,μ)^(2)μ^(−3)e^(φ/2)) falls by exactly the fall of that supremum.
- **It exceeds the writer's per-case lower figures by 0.08–0.12, and the writer's "about +0.65 to +0.70" by up to 0.16.
  It sits 0.01 below the writer's own upper figure** once s and w are measured (§G0s.2).
  - The writer's lower figure (0.69 / 0.69 / 0.65 / 0.67) used r alone, and so set C₁^k = K_rec C₁^l and k₁ = 𝔨_♯K_rec.
  - The weighted image gives w = 0.05–0.10, the factor s gives 0.015–0.031, and the 𝔷₁ term and the couplings take back
    0.01.
- **Route (𝔯) is still the better route**, by 0.93–2.40. Route (𝔰) gains +0.53 / +0.60 / +0.55 / +0.63 from round 17,
  against G0r's route-(𝔰) records (−31.40 / −28.45 / −39.97 / −34.51). Those optima sit at small ϑ₂ (3 × 10⁻⁴ to 10⁻³) and
  x ≤ 0.04, as in G0r.
- **S_F falls by 0.49 / 0.51 / 0.43 / 0.47**, because 𝔐_n^(1) replaces k₁𝔐_p^(1) in C_P^v, which leads S_F's products.
  Since f rises by more than that, the closing comes 0.28–0.32 decades nearer: 3.60 → 3.28, 2.95 → 2.65, 5.21 → 4.91 and
  4.72 → 4.44. It costs nothing, because the closing is still 2.6–4.9 decades away.
- **Level 4 is unchanged**, as the text says (computed: the round-16 runs reproduce G0r to 0.001).

## G0s.1 What binds afterwards (computed)

**Level 6.**
- **f binds alone, through 𝔰_\*'s term with A.** The closing is 3.28 / 2.65 / 4.91 / 4.44 decades away.
- ϱ is 3.9 / 3.1 / 7.1 / 5.4 decades above f. It is bound by 𝔰_\*'s ϱ term. 𝔯's ϱ part is 1.57 / 1.00 / 3.53 / 2.86
  further, and ε's 2.77 / 3.71 / 1.98 / 4.06 further.
- **𝔰₁^v**, unchanged from G0r:
  - in D_A it sits at 𝔰₀/2 = 1/(4k₃), with ϑ's cap 1.48× / 1.14× higher and 𝔰_♭/2 1.26× / 2.89× higher;
  - in D\* it sits at ϑ's cap, with 1/(4k₃) 1.64× / 1.17× higher and 𝔰_♭/2 3.68× / 11.0× higher.
- **𝔰_\*'s supremum** (θ-weighted, μ^(−3)e^(φ/2), at the optimum's pair and x) is led by 𝔐_n^(2):

| entries of C_(∞,μ)^(2) at the supremum | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔐_n^(2) over the next entry, C₁** | **+0.399** | **+0.390** | **+0.447** | **+0.444** |
| 𝔐_n^(2) over C_P⁰ | +0.637 | +0.837 | +0.587 | +0.908 |
| (G0r: k₁𝔐_p^(2) over C₁; over C_P⁰) | (+1.21; +1.45) | (+1.20; +1.64) | (+1.18; +1.32) | (+1.19; +1.66) |
| in 𝔐_n^(2) there: 𝔨_♯C₁^k(ΓB) / 𝔷₁ term / 𝔷₂ and 𝔯_♯ terms / couplings | 97.2 / 1.8 / 0.0 / 1.0 % | 97.4 / 2.4 / 0.0 / 0.2 % | 97.7 / 0.9 / 0.0 / 1.4 % | 97.9 / 1.1 / 0.0 / 1.0 % |
| which B leads 𝔨_rec^n | ∅ (C_S^h), at every point | ∅ | ∅ | ∅ |

- **C_P^v** is led by 𝔐_n^(1) at every point (seed 2 D\*: 98 %, with C_P⁰ at 2 %). At the optimum's x, θ-weighted, it
  is +0.396 / +0.389 / +0.443 / +0.440 over C₁ and +0.634 / +0.837 / +0.583 / +0.905 over C_P⁰.
- S_F is its products f₂𝔎^D, 5.9 / 6.1 / 6.5 / 6.5 decades above the linear part. 𝔎 is led by C_P^v𝔨_B at every point.
- **So after round 17 the level-6 targets are bound by** 𝔨_♯C₁^k(ΓB), the family of the seven words through the map, at
  97–98 % of the entry; by 𝔰₁^v (k₃ in D_A, the ϑ cap in D\*); and, 0.39–0.45 decades below, by the one-word C₁. The
  entry is now within half a decade of C₁, where it was 1.2 decades above in G0r.

**Level 4** (round 16; P-GRD17 changes nothing here; as G0r §G0r.4):
- The closing binds at seed 1 D_A (𝔰_\* 0.21 spare) and seed 2 D_A (0.29). 𝔰_\* binds at seed 1 D\* (the closing 0.37
  spare) and seed 2 D\* (0.01).
- f binds in all four. ϱ is 0.14 / 0.05 / 0.21 / 0.44 above it, bound by ε.
- 𝔰_\*'s θ-weighted supremum (its entries are C_P^v's at N = 4) is led by 𝔨_rec^k:
  - over the next entry by +0.393 / +0.387 / +0.416 / +0.439;
  - the next is C₁, except at seed 1 D\*, where C_P⁰ and C₁ are both 0.42 below;
  - over C_P⁰ by +0.45 / +0.63 / +0.42 / +0.89.
- C_P^v at x_D is led by 𝔨_rec^k at 100 / 100 / 100 / 96 % of the points (C_P⁰ holds 4 % at seed 2 D\*).
- S_F's products lead its linear part by 4.2 / 4.4 / 4.9 / 4.9. 𝔎 is led by C_P^v𝔨_B.

## G0s.2 The quantities the writer asked for (computed)

The optimum's μ, pair and x are those of §G0s.0. They are G0r's, so old and new constants are compared at one point.
**The operative point** is the one holding 𝔰_\*'s θ-weighted supremum. It is the same point before and after round 17,
and the target moves with the entry there.

**1. 𝔐_n^(m) against k₁𝔐_p^(m)** (log₁₀), at the three points (coordinator's request):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔐_n^(2) / k₁𝔐_p^(2), at the operative point** | **−0.808** | **−0.807** | **−0.732** | **−0.749** |
| 𝔐_n^(1) / k₁𝔐_p^(1), at the operative point | −0.481 | −0.472 | −0.430 | −0.424 |
| at the point holding sup C_P^v (G0r's, where k₁𝔐_p^(1) leads): m = 1 / m = 2 | −0.516 / −0.844 | −0.554 / −0.885 | −0.465 / −0.771 | −0.531 / −0.855 |
| at the point holding sup k₁𝔐_p^(2): m = 1 / m = 2 | −0.518 / −0.846 | −0.554 / −0.885 | −0.465 / −0.771 | −0.531 / −0.855 |
| sup 𝔐_n^(m) / sup k₁𝔐_p^(m), unweighted, the optimum's x: m = 1 / m = 2 | −0.501 / −0.830 | −0.502 / −0.837 | −0.465 / −0.771 | −0.531 / −0.855 |
| the same at x = 𝔵_D = 0.05 | −0.469 / −0.728 | −0.462 / −0.731 | −0.447 / −0.704 | −0.487 / −0.755 |

- The two unweighted points coincide in three cases. At seed 1 D_A they are neighbouring points, and the ratios agree to
  0.002.
- The fall is 0.04–0.14 smaller at the operative point than at the unweighted suprema, because s is smaller there (item 2).
- 𝔐_n^(1) falls about 0.33 less than 𝔐_n^(2), as 𝔐_p^(1) has one family fewer: 𝔐_p^(1)/𝔐_p^(2) = 10^(−0.33/−0.34/−0.31/−0.33)
  there.

**2. s = k₁/(𝔨_♯K_rec)**:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **at the operative point, k₁ = k₁^(2,μ,p) (log₁₀ s)** | **1.058 (+0.024)** | **1.075 (+0.031)** | **1.037 (+0.016)** | **1.035 (+0.015)** |
| the same without the couplings, (𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½𝔯_♯)/(𝔨_♯K_rec) | 1.056 | 1.074 | 1.034 | 1.033 |
| at the point holding sup C_P^v; at the point holding sup k₁𝔐_p^(2) | 1.184; 1.206 | 1.327; 1.327 | 1.150; 1.150 | 1.350; 1.350 |

- s is μ^½𝔷′ and μ^½𝔯_♯/(𝔨_♯K_rec) at the point, plus the couplings (0.1–0.3 % of k₁).
- s is larger at the unweighted suprema, where μ^½𝔷′ and μ^½𝔯_♯/(𝔨_♯K_rec) are larger, than at the operative point.

**3. C₁^k(ΓB) against K_rec C₁^l(ΓB)** at level 6:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **C₁^k/(K_rec C₁^l) at the operative point (log₁₀ = −w)** | **0.802 (−0.096)** | **0.802 (−0.096)** | **0.890 (−0.051)** | **0.860 (−0.066)** |
| ω(p) there (the grid value used); K_rec | 0.457 (0.46); 1.059 | 0.456 (0.46); 1.039 | 0.684 (0.70); 1.091 | 0.611 (0.62); 1.115 |
| at the point holding sup C_P^v | 0.814 | 0.814 | 0.880 | 0.868 |
| unweighted sup ratio at the optimum's x (median) | −0.089 (−0.122) | −0.086 (−0.099) | −0.055 (−0.081) | −0.061 (−0.087) |
| the same at x = 𝔵_D (median) | −0.062 (−0.094) | −0.063 (−0.073) | −0.046 (−0.066) | −0.045 (−0.065) |
| (level 4, G0r round 16, at sup 𝔨_rec^k, x = 𝔵_D) | (0.850) | (0.866) | (0.901) | (0.902) |
| **r = C₁^l({ZB})/𝔐_p^(2)**: operative point; sup C_P^v point; sup k₁𝔐_p^(2) point | −0.701; −0.699; −0.698 | −0.692; −0.696; −0.696 | −0.676; −0.664; −0.664 | −0.678; −0.677; −0.677 |

- **w is larger at level 6 than at level 4 in D_A** (0.096 against 0.06–0.07), for two reasons:
  - the level-6 optimum sits at x = 0.17, where kind 2's nonlinear parts weigh more (at x = 𝔵_D the sup ratio is −0.06);
  - ω at the operative point is 0.46, against 0.50 at level 4's.
- In D\* ω is larger (0.61–0.70), so w is smaller.
- r is the same at all three points to 0.012. G0r's −0.70 / −0.70 / −0.66 / −0.68 at the optimum's x holds at the
  operative point too.

**4. The share of the coupling part (1 − 𝔰₁^v)⁻¹α_𝔄^(m,μ)𝔐_p^(m) in 𝔐_n^(m):**

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **m = 2; m = 1, at the operative point** | **1.00 %; 0.23 %** | **0.19 %; 0.04 %** | **1.40 %; 0.35 %** | **1.00 %; 0.24 %** |
| at the point holding sup C_P^v: m = 2; m = 1 | 1.94 %; 0.45 % | 2.65 %; 0.61 % | 1.17 %; 0.29 % | 2.08 %; 0.49 % |
| the same part's share of k₁𝔐_p^(m) before (operative point, m = 2; m = 1) | 0.15 %; 0.08 % | 0.03 %; 0.01 % | 0.26 %; 0.13 % | 0.18 %; 0.09 % |

- The couplings keep 𝔐_p^(m), so their share rises by the fall of the rest, ×5.4–6.7.
- They are still at most 1.4 % of the entry at the operative point (2.7 % at the named points).
- The writer's open item, "the couplings could use 𝔐_p^(m−1)" (𝔐_p^(1)/𝔐_p^(2) = 10^(−0.31 to −0.34)), is therefore worth
  ≤ 0.003 decades at the operative point (deduced: log₁₀ 1/(1 − 0.014 × 0.51)).

**The bookkeeping of the gain** (deduced from the table): 𝔐_n^(2)/k₁𝔐_p^(2) at the operative point is
(C₁^k/K_rec C₁^l) · r · s⁻¹ divided by the leading term's share. In log₁₀:
- −0.096 − 0.701 − 0.024 + 0.012 = −0.809 at seed 1 D_A, against −0.808 measured;
- −0.096 − 0.692 − 0.031 + 0.011 = −0.808 at seed 2 D_A, against −0.807;
- −0.051 − 0.676 − 0.016 + 0.010 = −0.733 at seed 1 D\*, against −0.732;
- −0.066 − 0.678 − 0.015 + 0.009 = −0.750 at seed 2 D\*, against −0.749.
