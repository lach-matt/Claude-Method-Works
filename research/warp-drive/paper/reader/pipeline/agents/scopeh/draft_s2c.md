### 2.5 RIG-S2's correction of c_\* (computed, except where marked)

**The fault in round 24's program (record; deduced).** `cstar = c.min()` over the lattice (levelI.py:281) and Σ₂'s
coefficient min 2κc/(1 + κ²c²) over the lattice (levelI.py:480, the P23TH branch q_dDK uses) are both taken at the
lattice's last node. In D_A that node is u = −2.0228, where c = (1 − u⁻²)/2 = 0.3778024, not c(u\*) = 3/8 (RIG-S2:29–35,
87–88). In D\* the lattice minimum is already 21/242. Σ₁'s coefficient is a minimum at c(−10) and is unaffected. c_\*
enters three places, and nothing else:
- the cap 𝔰_(θ,Θ) = min(ϑ₁Σ₁, ϑ₂Σ₂);
- the cap c_\*κ/2;
- HMAX, an upper bound for 𝔥 ≥ 𝔰₁ in the constants, where a larger value is conservative.

So in D_A the caps were 0.747 % (0.0032 decade) too high, and a record is affected only if its 𝔰₁ exceeds the proved cap
at its own thresholds.

**The repair.** The switch SH_CSTAR = 3/8 puts c_\* at u\* into the caps and HMAX after the ϑ₁ grid is formed, so the
candidate thresholds are unchanged. Its log prints Σ₂ = 7.4998945327 × 10⁻³ and c_\*κ/2 = 1.875 × 10⁻³, which are
RIG-S2's figures (thresholds.json, `4|1|-2`).

| record (D_A) | 𝔰₁ at the optimum | proved cap at its thresholds | figure: as computed → with c_\* at u\* |
|---|---|---|---|
| round 24, level 4, seed 1 | 5.8635 × 10⁻⁵ | 7.4999 × 10⁻⁵ | −20.5444046 → −20.5444035 (same optimum) |
| round 24, level 4, seed 2 | 1.4184 × 10⁻⁵ | 2.2500 × 10⁻⁵ | −19.4751711 → −19.4751634 (same optimum) |
| **round 24, level 6, seed 1** | **2.2668 × 10⁻⁴ (over)** | 2.2500 × 10⁻⁴ | **−26.7064 → −26.7097 (−0.0032)** |
| **Z, level 6, seed 1** | **2.2668 × 10⁻⁴ (over)** | 2.2500 × 10⁻⁴ | **−26.4974 → −26.5006**; the gain is +0.209 either way |
| **ZS, level 4, seed 1** | **7.5559 × 10⁻⁵ (over)** | 7.4999 × 10⁻⁵ | **−20.16079 → −20.16075 (same optimum; the closing binds, so 𝔰₁ hardly enters)** |
| ZSE (level 4) and ZE (level 6), seed 1 | the old cap (over) | as above | not rerun; each moves as ZS and Z do (deduced: same thresholds, same 𝔰₁) |

- Every other record's 𝔰₁ is below the proved cap at its own thresholds:
  - S alone has 𝔰₁ = 𝔰_♭ = 10⁻⁴ against 2.2500 × 10⁻⁴ at ϑ₂ = 0.03;
  - Z and ZR at level four, and every seed 2 D_A record;
  - every D\* record (the cap is unchanged there). Five D\* records sit on the cap itself, 4.7–4.8 × 10⁻¹⁶ relative above
    the exact rational cap: round 24's level 4 (2, D\*), my S, ZS and ZSE at level 4 (1, D\*) and my Z at level 6 (1, D\*). This is
    the binary64 rounding of the cap, RIG-S2's "one ulp". Lowering 𝔰₁ by that much moves no printed digit (deduced: a
    change of 7.5 × 10⁻³ relative moved the figure by 0.0032 decade at most).

  The check is exact: the cap min(ϑ₁Σ₁(c(−10)), ϑ₂Σ₂(c_\*), c_\*κ/2, 𝔰_♭) in rationals, at each record's own ϑ₁, ϑ₂ and
  𝔰_♭ taken as exact dyadics, against its 𝔰₁. In every case the binding term is the ϑ₂ term, except S alone, which is
  on 𝔰_♭.

  These records move by HMAX's fall alone. The two level-four reruns measure that at 10⁻⁶–10⁻⁵ decade; for the rest
  it is deduced.
- **Level six (1, D_A) is the one figure the correction moves:** round 24's −26.706 becomes −26.710. It moves my gains
  only where the base and the variant sit at the cap differently. They do not at level six, and at level four the
  rerun ZS gives +0.384 either way.
- Every 𝔰₁ above is also below 8/(8 + 5k₃^Ξ) at its optimum, as before.
