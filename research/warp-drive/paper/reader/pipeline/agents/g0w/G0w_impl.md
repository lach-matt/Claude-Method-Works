
**The program.** `levelG.py`, built by `mkG.py` from `levelZ_rebuilt.py`, which is the writer's program rebuilt in `g0w/`:
- `levelY.py` is a copy of `p21n/levelY.py`, and `mkYr.py` (the writer of P-GRD21's `p21n/mkY.py`, pointed at `g0v/levelX.py`)
  rebuilds it byte for byte from G0v's program (md5 65aceca8; checked by cmp, computed);
- `mkZr.py` is `p22n/mkZ.py` reading `g0w/levelY.py`; it writes `levelZ_rebuilt.py`, equal to `p22n/levelZ.py` byte for
  byte (md5 88ef4c34; cmp, computed);
- `mkG.py` then applies my patches (written atomically, ast-checked). The reader read the writer's patch (R-P-GRD22 §6) and
  I found it sound: its two switches are kept as they are.

**P-GRD21 is off in every run.** Its switches default to off (`P21S`, `P21X`, `P21PT`, `P21DIAG` unset, `P21NL` = 1, and
`P21LGPT` acts only with `P21S` or `P21X`), and no run sets any of them: the runner `runG.sh` names none, and no record holds
P-GRD21's leaf factor (`p21f`) or point values (`p21pt`). Its diagnostics (`p21`) are written in every record, as in the
writer's runs, and change no constant (the checks below).

**The two changes, as the writer's switches** (off by default; with both off the program is G0v's):
- **The numerators (lem:tl5-hfpsi-count, lem:tl5-hfpsi-nl; `P22NL=1`).** The numerators x of the nonlinear parts of 𝔩_D,
  𝔩_J (every form the program makes of them, the one word, the families 𝔚_b, C₁^(υ,j)(ΓB), the forms with index r) and of
  [𝔩(𝔙₂)]_t at level four are multiplied by R(μ) := max over the 𝔰_♭ and θ of the grid of sup k₃^ψ / sup k₃, k₃ the constant
  of the run's absorption (k₃^♮(μ) at level six, option (b); k₃^♮(ν), ν = μ^θ, at level four), with 𝔠^ψ_n = μ^½𝔠^♮_n(μ) +
  (1 − μ^½)𝔠^(H)_n(μ) formed from the program's Λ_k as its 𝔠^♮ is. As x ≥ 𝔵^z, x R(μ) ≥ 𝔵^ψ; the denominators keep x, the
  counts (43n)^½ are kept, and the part with ϱ is untouched.
- **The factor at a point (lem:tl5-hfpsi-point; `P22T3=1`).** x in the factor 1/(1 − x) in front of the entries of C_P, of
  𝔰_\* and of their parts with ϱ and η₀ is multiplied by R(μ) at level six (option (b), θ = 1, the only option of the level-six
  runs) and by R_q(μ) := max over 𝔰_♭ and θ of k₃^ψ(ν)/k₃^♮(ν) at level four.
- `P22T2` (𝔵^ψ in the recovery's own absorption, 𝔨_A, λ_t) is a price, not a theorem, and is off in every run of the headline.

**𝔲₁ rebalanced.** G0u's rule 𝔲₁ := (Y′/X′)^½ is formed from 𝔩_D and 𝔩_J (`u1n`, through `lDJ`), and `lDJ` carries the
first change; so with `P22NL=1` 𝔲₁ is re-formed on the new 𝔩 in every run (deduced from the code; the records `u1n` move with
it). 𝔲₀ is G0u's rule on the zeroth-order brackets, with the cost L₀ (below).

**My switches** (all off by default; with all of them off `levelG.py` is `levelZ_rebuilt.py`):
- `G0W_XZ=1`: the containment check. With `P22NL=1 P22T3=1` on, R(μ) and R_q(μ) are set to 1 after they are formed and
  recorded: 𝔵^z in place of 𝔵^ψ and 𝔵^ψ_q.
- `G0W_L0G=L₀,…`: **the zeroth-order forms with L₀ per face** (lem:tl5-hfj-face (b): one family of forms per face for the
  zeroth-order steps, here λ = e^(L₀(v_p − v)/4) on the form of the face, with the weight e^(−L₀(v_p − v)) on 𝔳₀⁴ and the
  cost 4ℓ_γ = L₀ in 𝔲₀^a). For each L₀ of the grid the program forms the zeroth-order brackets with index a with the cost L₀
  and searches G0u's three candidate forms with the weight of that L₀; per face and per (μ, t) one (form, L₀) of the 3 × 4
  candidates is taken by the face maximum of max(𝔤₁ρC_S^(h,j), C_S^(f,j)), that is C_P^(0,j)'s, as G0v's one family takes
  its form, and C_S^(f,j), C_S^(h,j) and the terms on S_a (C_(0,0), formed with the family's form and L₀ on S_a) are then
  those of the chosen candidate. 𝔲₀ is **one** function on D̄ for all the faces, as lem:tl5-hfa-zero requires: G0u's rule
  at one L₀ (`G0V_L0`, 0.3 in the headline, which must belong to the grid), and the integrands at every other L₀ carry
  their own cost at that same 𝔲₀. The headline's grid is {0, 0.1, 0.3, 1}.
- Prices, not theorems: `G0W_SBF=1` (the threshold 𝔰₀ = 1/(2 sup k₃) without its cap 𝔰_♭) and `G0W_XCAP` (x = 𝔰₁^v (5/8)(1 −
  𝔰₁^v)⁻¹ sup k₃ capped at a given value instead of 1/4, a configuration above the largest x of the grid being skipped; with
  the x grid extended by `G0L_XL`), the companions of `G0S_K3S` (the threshold 1/(2 sup k₃) with k₃ scaled).

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0w/` (§G0w.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0v, P-GRD22, the writer's report or records (p22n/), or R-P-GRD22, cited.
