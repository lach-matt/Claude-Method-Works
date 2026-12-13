## 2. Price (computed, except where marked deduced)

Every run is at the writer's optimal μ for its case, on the writer's full grids, with the base K and J (SK_YP=1 SK_YT=1
SK_X1=2 SK_JNT=1 SK_THC=1 at level four, SK_JNT=1 at level six), and the rule re-optimises the rest. Gains are against
that base: _KPK at L4 D_A (−20.1442 / −19.0710), _LKJ at L4 D\*, _KJ1 at L6 (−26.4992 s1 D_A, −35.6698 s1 D\*,
−30.9507 s2 D\*) and _ZC's log (−24.3864, no J) at L6 s2 D_A.

### 2.1 Level four, D_A: the closing and S_F

| variant | s1 D_A | gain | s2 D_A | gain | after it (s1; s2) |
|---|---|---|---|---|---|
| K (base) | −20.1442 | | −19.0710 | | 𝔰_\* binds, closing 0.012 away; closing binds, 𝔰_\* 0.022 away |
| S_F × 0.5 (_LF5) | −20.0182 | +0.1260 | −18.8789 | +0.1921 | closing binds, 𝔰_\* 0.092 away, x 0.25; closing binds, 0.043, x 0.20 |
| **S_F → 0 (_LF0), the ceiling of every S_F lever** | −19.7676 | **+0.3766** | −18.5185 | **+0.5525** | 𝔰_\* binds, closing 0.056 away, x 0.40; closing binds (S_M alone), 𝔰_\* 0.020 away, x 0.55 |
| 𝔨_rec → 0 (_LK0), the ceiling of every recovery construction | −20.0756 | +0.0686 | −18.9023 | +0.1687 | closing binds, 𝔰_\* 0.057 away; closing binds, 0.019 |
| S3: the n rule's weight, w = 0.76 (_LNW) | −20.1778 | −0.0336 | | | closing binds, 𝔰_\* 0.006 away, x 0.12 |
| S3: w = 0.6 (_LNW6) | −20.1442 | +0.0000 | | | as K (S_F −0.0004) |
| S3′: w = 0.5 without domination (_LNF5) | −20.1442 | +0.0000 | = K (deduced) | 0 | as K, every digit |
| Lemma A (_LLA) | −20.1241 | +0.0201 | −19.0671 | +0.0039 | 𝔰_\* binds, closing 0.002 away; closing binds, 𝔰_\* 0.022 away |
| S_F cut by the reach of S2 and S4′ together (_LCT: × 0.641 / × 0.357) | −20.0760 | **+0.0682** | −18.7936 | **+0.2774** | closing binds, 𝔰_\* 0.057 away, x 0.20; closing binds, 𝔰_\* 0.049 away, x 0.25 |
| the same with Lemma A (_LLAc) | −20.0653 | +0.0789 | −18.7906 | +0.2804 | 𝔰_\* binds, closing 0.018 away, x 0.20; closing binds, 𝔰_\* 0.050 away, x 0.25 |
| record: K, no S_M (SCOPE-K) | −20.0410 | +0.1032 | −18.9849 | +0.0861 | |
| record: K, no closing (SCOPE-K) | −19.7490 | +0.3952 | −18.3462 | +0.7248 | |

S_F is +0.377 / +0.553 of the +0.395 / +0.725 the closing holds after K; S_M alone, once S_F is gone, costs 0.018 at s1.

_LCT is the price of S2 and S4′ together, computed for a uniform cut of S_F by their reach (§1.1, deduced); the levers
cut S_F by kind, not uniformly, so it is a model of them, not a run of them. At s1 it lands on _LK0's figure to 0.0004.

**The S_F levers between the computed points (deduced).** The figure is interpolated piecewise linearly in Δ log₁₀(S_F
+ S_M) through K, _LCT, _LF5 and _LF0, with S_F's share 0.690 / 0.786 at K's optimum and each lever's fall of S_F from
§1.1. The response is not linear: at s1 it is 0.55 per decade of S_F + S_M up to _LCT and 0.96 from _LCT to _LF5, so an
interpolation through K, _LF5 and _LF0 alone gave +0.085 where _LCT measures +0.068 (and +0.263 where it measures +0.277
at s2):

| lever | S_F falls (s1 / s2) | price s1 | price s2 | grade |
|---|---|---|---|---|
| S4′: 𝔰_P by the kind of Φ₁ (𝔨_rec only for Φ₁ = D̂²h) | 0.142 / 0.218 (ceiling 0.153 / 0.229) | +0.051 (ceiling +0.055) | +0.143 (+0.150) | reach from P13b (§1.1) |
| S2: 𝔨_B by the kind of Φ₂ (𝔷 only for Φ₂ = Ψ_C) | 0.051 / 0.230 (ceiling 0.459 / 0.576) | +0.019 (+0.184) | +0.150 (+0.329) | reach from P13b (§1.1) |
| S2 and S4′ (one count) | 0.193 / 0.448 (ceiling 0.612 / 0.805) | **+0.068** (+0.231) | **+0.277** (+0.403) | computed for the uniform cut (_LCT) |
| S1: products over the words for every monomial | about 0.8–1.2 / 0.8–1.4 | +0.28 to +0.33 | +0.40 to +0.51 | if the other monomials gain 0.15–0.03, the type-D ones having gained 0.030 |
| all of S_F | | +0.377 | +0.553 | computed (_LF0) |

S4′ reaches at L4 D_A most of what the recovery entry is worth there (+0.051 against _LK0's +0.069 at s1, +0.143 against
+0.169 at s2): at level four D_A the recovery entry costs mostly through S_F, and S4′ takes it out of S_F without a new
construction of the recovery. S2 reaches little at s1, where the curvature terms, which keep 𝔷, are most of the
word-by-word part, and as much as S4′ at s2.

Lemma A adds +0.020 / +0.004 alone and +0.011 / +0.003 on top of the cut: at s1 it lowers 𝔰_\*'s entry (𝔨_rec, through
C₁) until the closing caps it 0.002 away; at s2 the closing binds and it acts only through C_P in S_F.
