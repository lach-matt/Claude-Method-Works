# G0s: the seventeenth sharpening (P-GRD17, the step at low levels word by word through the map of the recovery) on top of P-GRD15 and round 16, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0s/` and ran
under `nice -n 19`, at most two at a time. No background command ran past 100 minutes. I touched no process except my own
jobs; the seed-1 reference solver (PID 11454) ran throughout. I read nothing under method/, drive/, extracted/ or
recovered/. G0r (`g0r/G0r.md`) is the baseline throughout; `g0r/` is left as it was.

**What I evaluated.** P-GRD17: sec:tl5-hfn, a draft for chapter 87, read from proofs/P-GRD17.md at 076b34f2 (md5
10d83c5c, lines 1–186; branch ccr-af9edcf6-9a60sz), with the writer's report notes/reports/P-GRD17.md. Both are copied to
`g0s/` (`P-GRD17_076b34f2.md`, `P-GRD17_report.md`). I applied it on top of G0r's code: P-GRD15 at both levels, and round
16 (def:tl5-hfk-constants, thm:tl5-hfk) at level 4, with G0r's refined ω grid (`k16f`) in all four cases.

**Implemented (lem:tl5-hfn-low, def:tl5-hfn-constants), level 6 only.** At every point p and every level x:
- 𝔨_rec^n(B) = 𝔨_♯(C₁^k(ΓB) + 𝔷₁^kμ^½C₁^l({B}) + 𝔷₂^kμC_S^f) + (1 − 𝔰₁^v)⁻¹μ𝔯_♯C_S^f, with C_S^h for B = ∅.
- 𝔐_n^(m) = max(𝔨_rec^n(∅), 𝔨_rec^n(B), |B| ≥ 1) + (1 − 𝔰₁^v)⁻¹α_𝔄^(m,μ)𝔐_p^(m) for m = 1, 2 (𝔨_rec^n(∅) alone at m = 0,
  which no constant at level 6 uses).
- 𝔐_n^(m) replaces k₁^(m,μ,p)𝔐_p^(m) in C_(∞,μ)^(m): m = m_P = 1 in C_P^v (and through it 𝔎, 𝔎^D, S_F and the closing), and
  m = N − 4 = 2 in 𝔰_\*'s term with A.
- The parts with ϱ and η₀ (C_P^ϱ, C_(P,0), and their 𝔰_\* forms) are kept, as the theorem keeps them. 𝔯 and ε are
  unchanged (ε^n = ε^f), both routes of eq:tl5-hff-routes are evaluated at every grid point, and the better is kept.

**Interpretation choices** (state them with the figures):
- **C₁^k(ΓB)** is round 16's construction at the count 7: K_rec(p) times the code's family constant C₁^l with ω(p) =
  𝔨_Γ/(√7K_rec) times the old factor on kind 2 (the nonlinear parts (43·7)^½𝔵^z(…)/(1 − 𝔵^z)) and kind 3 (𝔞_𝔄, through the
  stacked-rows bound with the rows weighted, as in G0r §G0r.4). ω(p) is rounded up to G0r's refined grid (18 values, 0.378
  to 0.8), which is conservative.
- **One C₁^k(ΓB) for every B.** The code's family constants depend on the family only through its count (G0r's convention,
  under which C₁^l({ZB}) was measured in §G0r.4 item 2). So C₁^k(ΓB) is the same for |B| = 0, 1, 2, C₁^l({B}) is the
  one-word C₁, and the maximum over B is the larger of B = ∅ (with C_S^h) and |B| ≥ 1 (with C_S^f).
- 𝔷₁^k and 𝔷₂^k are round 16's (𝔷₁^k = 3(|T|⁻²|D̂T|² + λ_M⁻¹Σ|D̂K_ab|²)^½, 𝔷₂^k = 2𝔨_Γ × the code's bound of |D̂²Z|).
  𝔨_♯ and (1 − 𝔰₁^v)⁻¹𝔯_♯ are the code's (formed at h = HMAX ≥ 𝔰₁^v).
- The coupling part is the code's: k₁^(m,μ,p) minus 𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½(1 − 𝔰₁^v)⁻¹𝔯_♯, times 𝔐_p^(m) with C_S^h at
  b = 0 and C_S^f at b ≥ 1.
- **Checked in every run** (computed): 𝔐_n^(m) ≤ k₁^(m,μ,p)𝔐_p^(m) at every point, and its part without the couplings is
  ≤ (𝔨_♯K_rec(1 + μ^½𝔷′) + μ^½(1 − 𝔰₁^v)⁻¹𝔯_♯)𝔐_p^(m), as the last paragraph of lem:tl5-hfn-low proves.

**Unchanged.** Everything else is G0r's: lever 3a and route (𝔯) of P-GRD15, η₀ at its largest admissible value, 𝔶 at
s = 1, Y_f through the closing margin, 𝔤₁ at the largest 𝔰_♭, and G0r's main grid.

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0s/` (§G0s.6);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0r, P-GRD17 or its report, cited.

