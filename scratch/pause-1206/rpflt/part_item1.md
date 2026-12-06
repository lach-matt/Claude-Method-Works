## 1. Is each change the text's? (item 1)

Read from the diffs of PREFLIGHT's copies against `comb27/levelM_dz.py` (38c26247): `run/levelM_dz.py` = patch1
(51d68408), `levelM_pf5.py` (e2ee917e), `levelM_pf7.py` (04ddb396), `levelM_pf8.py` (7e07d359); the diffs are saved as
`S/rpflt/d_p1_pf5.diff`, `d_pf5_pf7.diff` and `d_pf7_pf8.diff`. Line numbers below are pf7's.

**K₃ floored at L, and replaced by L. The text's, and complete (deduced from the code).**
- pf7 2413–2419: `k3m_ = max(k3n.max(), PF_K3FAC · L[θ|s_b])`; pf8 takes `PF_K3FAC · L` alone under `PF_K3SET = 1`.
- K₃ enters the row only through `P['k3']` and `s0`: 𝔰₁ = x/(0.625 K₃ + x) (2660), the cap 1/(4 S_K3S K₃) (2665), xa
  (2667–2669) and s0 = min(s_b, 1/(2 S_K3S K₃)) (2418). Every use of K₃ moves with the floor; nothing reads the
  unfloored `k3n` afterwards except the record (2416).
- §1's L/K₃ table (PREFLIGHT 100–107) and §1's five rows (92–98) re-read from the KF1 records' `pflt.k3floor`: every
  entry agrees (computed). (2, D*)'s 12,753.06 is RIG-LIE2's final point; the KF1 record holds 12,752.71, as §1 says.
- Not settled by PREFLIGHT and not needed for (1, D_A): 𝔵^ψ = R22 · 𝔵^z keeps the grid ratio k₃^ψ/k₃ (924–979) when
  K₃ alone is floored. Raising K₃ and not k₃^ψ lowers that ratio, so keeping it is conservative (deduced; n3).

**𝒢^Φ in place of the program's conversion. The text's numbers as P-RES2 computed them, at the case μ; but they are
P-RES2's node floats, and the report does not carry R-PHI-C's measurement of how far those sit from the text (M2).**
- Which numbers: `_res2_load` (patch1) is P-RES2's `levelS.py` 99–112 and the conversion block is `levelS.py` 1540–1547,
  verbatim (computed by diff): 𝒞_f = Snorm(√(Σ_j μ^j (Σ_j′ qq[j][j′] μ^(−j′/2) 2𝒢^Φ_(j′))²)), with 𝒢^Φ_(j′) read as a
  ratio to the program's G_j′ and interpolated in log over P-RES2's (t, σ) lattice, repeated over x. That is
  lem:tl5-hfphi-residual (b)'s 𝒢^Φ_(j′) (87:10551–10556) in the "v4w" form (words added at the point).
- From where, and at which μ (computed from the chunk files): `pres2/cv/{1A,2A,1D,2D}_v4we` (element charts e) and
  `pres2/cv/{1A,1D}_v4wg` (seed 1's global chart g), lattices `sub2xA.npz` (D_A) and `sub2x.npz` (D*). Every chunk
  carries μ ∈ {case μ, 1}: 10⁻⁵, 3·10⁻⁵, 10⁻⁶, 3·10⁻⁶, which are COMB27's. RGE/RGG's log₁₀ 𝒞_f (4.25551, 4.16790, 4.89350,
  4.71230; g 4.00151, 4.53468) round to P-RES2's 4.256, 4.168, 4.893, 4.712, 4.002, 4.535 (read). The μ = 1 numbers
  (ϱ_t's factor) are recorded only, as P-APPC2 1216–1221 puts them in ϱ_ij.
- **How R-PHI-C's measurement carries (read; M2).** These are values at P-RES2's nodes, so a lower estimate of each
  supremum, and they are floats.
  - On f: at P-RES2's (1, D*) maximum node the text is ×0.953 of P-RES2's v4w at k = 3 (about −0.02 on log 𝒞_f, f
    up), k = 4 not measured; with the present enclosures in place of the floats log 𝒞_f rises by up to 0.16, so f
    falls by up to 0.16 more (R-PHI-C 293). Nothing in PREFLIGHT carries either figure. The slack runs put their
    factor on the face integrals, 𝔯, ε, R_ϱ, R₀ and sup W, not on 𝒞_f (patch6; computed from the diff), so "the
    slack's far end" (PREFLIGHT 390) leaves out the one input known to move by up to 0.16.
  - On ϱ_t's factor (§8 only): (1, D*) 3.966 → ≥ 4.008 (+0.042), (2, D*) ≤ +0.015, D_A not measured (R-PHI-C 289–291);
    with the present enclosures an element's allowance can fall by up to 0.27 decades (R-PHI-C 292). And 𝒢^ϱ_ij needs
    the production's ĝ, not the provisional background P-RES2 used (R-PHI-C F1, m2).
  - Where it lands: P-RES2's +0.042 runs below the text, so the (1, D*) worst ϱ_ij is −32.06 rather than −32.02 at C7's
    rule row: p = 61–62 unchanged; the interior floor's margin 1.0 → 0.96 (deduced from §8's arithmetic). In (1, D_A)
    an equal shift would take the (2,1) margin 0.64 → 0.60 at C7's rule row (estimated).

**The faces on τ-slabs, with the strip. Not the text's faces (M1).** `pf_sf` (pf7 353–368) and its helpers
(`pf_taumax`, `pf_ext`, 228–278):
- The outer face Σ₁ is right as far as it goes: the column v_j at τ₁ = u + κ′(v_j − ½), cut at τ₂ = v_j + κ(u + 10) ≤ v*
  (`xmo_`), κ = κ′ = KAP = 0.01 as SCOPE-R §4(d) and 87:4604ff. The v-spacing near v* (≈ 0.083) is about κ(u + 10), so the
  cut loses nothing there.
- **The inner face Σ₂ is sampled only on the grid's u-rows and the strip row u = u*.** Its cut τ₁ ≤ u* is
  u ≤ u* − κ(v − ½), which lies between the last grid row (−2.0228 in D_A) and u*; for v > 2.78 it removes that row
  altogether, and the face's corner, where 𝔞_i e^(φ/2) is largest (a_o ≈ 7.5 near u* in (1, D_A)), is never reached.
  The slab maximum falls back to the row below.
- **The weight is the evaluator's φ(u, v) = Φ_o(u) + Φ_i(v) at the nodes**, not the text's φ = Φ_o(τ₁) + Φ_i(τ₂) on the
  faces (SCOPE-R §4(d): S_F = μ^(−N/2)(∫ sup_(Σ₁(t,v*)) 𝔞_o C_∞ e^(φ/2) dt + ∫ sup_(Σ₂(u*,t)) 𝔞_i C_∞ e^(φ/2) dt);
  SLAB-G (iii), +0.07 to +0.09 decades in D_A). The switch table's "as the text's faces" (PREFLIGHT 230) claims both.
- Measured on SLAB-G's dumps of XSC's rows (`S/slabg/ev/sgdump_*_s1.npz`), against the record's trapezoid, in decades
  (computed: `sf/sfcheck.py` runs PREFLIGHT's `pf_sf` body; `sf/sfcheck2.py` adds two switches, `corner` = inner-face
  rows refined to 5·10⁻⁴ through the corner, `tauw` = the text's φ at each node; `sf/sfdirect*.py` integrate the text's
  faces directly on a fine t grid):

| case | PREFLIGHT (d), 4 slabs: Σ₁ / Σ₂ / S_F | + corner | + corner + τ weight | direct, φ(u,v) | direct, φ(τ) (SLAB-G Ttau) |
|---|---|---|---|---|---|
| (1, D_A) | +0.0166 / −0.1178 / **−0.0731** | −0.0015 | **+0.0795** | −0.0175 | +0.0664 |
| (2, D_A) | +0.0207 / −0.0302 / −0.0101 | +0.0127 | +0.0878 | −0.0092 | +0.0670 |
| (1, D*) | −0.5970 / −0.8386 / −0.7933 | −0.7224 | −0.0244 | −0.7585 | −0.0765 |
| (2, D*) | −0.3006 / −0.4191 / −0.3846 | −0.3468 | +0.0036 | −0.3747 | −0.0267 |

  The first column reproduces PREFLIGHT's ΔS_F of §5 (253–256) to four decimals in all four cases. With both repairs
  the 4-slab sum lies 0.013–0.05 above the direct quadrature, as an upper sum should (SLAB-G's B(50) − Ttau is
  0.011–0.045). So in (1, D_A) the text's S_F is **above** the record, as SLAB-G found for S_F and S_M there (SLAB-G
  §0 item 4), and PREFLIGHT's (d) has the wrong sign: its +0.005 on f is an artefact of the missed corner. The effect on
  the targets is item 3 below (RC7cr): f −0.071 in (1, D_A).
- **D\*.** No printed target moves (the closing is slack there, PREFLIGHT 268–270, which I confirm). But "the slabs lower
  S_F by 0.79 and 0.39 decades and widen the closing's slack to 1.06 and 1.23" (270–271) and §5's "+0.353 / −0.005 if the
  closing bound" (255–256) are the same artefact: with the text's faces S_F moves by −0.02 and +0.004 at 4 slabs.
- The strip is an extrapolation, as §9 item 3 says; it is inside every repaired figure too.
- `step` is never read by the code: slabs are on whenever PF_TAU is non-empty (n2).

**One option per slab. The plan's (SCOPE-R §4(b)), as built (deduced from `pf_uon`, pf7 369ff).** On each slab the
option of least windowed S_M integrand is taken, the old option on ties, and 𝔯 follows S_M's choice, as the table at 232
says. Two remarks, neither measured: the window pairs the weight e^(φ/2) with the bracket at the same u, rather than
bounding the product by the product of the suprema; and S_M's weight w_t = e^(φ(t,v*)/2) is the same in both readings of
φ (SLAB-G), so M1 does not touch S_M. PREFLIGHT's (b) cost, 2–3·10⁻⁵ decades, is read from T5step_tau_opt_strip against
T5step_tau_strip and agrees (computed).
- **The text as merged at 19:00 (134adfed, P-SLABTXT) bears this out (read).**
  - Its new paragraph after lem:tl5-hft-face makes every integral over t or over a face an upper integral.
  - It fixes α, β, ρ and the forms of lem:tl5-hfj-face (b) "face by face, with no condition on how they vary with the
    face".
  - It allows 𝔲_M to be a function of τ₁ alone, constant on finitely many intervals.
  - So a choice per τ₁-slab is within the text, and coarser than a choice per face.
  - The same paragraph bounds A_o on Σ₁(t, b′) by its supremum a_o(t) over Σ₁(t, v\*), and A_i by a_i(t) over
    Σ₂(u\*, t), at τ₁ = t and τ₂ = t. These are the faces M1 takes, and nothing there changes M1.

**The finer x grid, and the cap level 0.753451 in (1, D\*). The grid is the plan's (SCOPE-R row A (v)); the remark on
the present pin is true only for x (n1).**
- `mk6.py` (d21aef7b) adds xcap = cap · 0.625 K₃/(1 − cap), cap = min(s_b, c_*κ/2, capv), rounded **up** to 10⁻⁹,
  and steps of 0.01 between the chosen level's neighbours. Re-derived: 0.7597 at K₃ = 7,002.10 (s_b = 10⁻³) and 0.75345
  at 6,944.90 (s_b = 3·10⁻⁴), with 𝔰₁'s cap 1.73554·10⁻⁴ (computed).
- XF1's (1, D*) rule row is −27.70056, which rounds down to −27.71, 0.00056 below the present pin −27.70. **The present
  pin was not formed on another grid**: COMB27 formed it on the default 31 levels at the evaluator's K₃ = 5,669.59. It is
  out of reach because K₃ ≥ L = 7,002.10 (×1.235) lowers 𝔰₁ at every x, and at the cap level no x does better. It is
  reachable by the text's per-row constants: §3's offset at that row is +0.0145, which would put XF1's row near −27.686
  (estimated: the offset was measured at XSC's row, not XF1's). **No printed figure rests on it**: 𝒢^Φ moves the (1, D*)
  f pin by 0.6 decades anyway (C7: −28.31).
