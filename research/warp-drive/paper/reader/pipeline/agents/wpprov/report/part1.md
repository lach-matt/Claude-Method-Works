## 1. Inventory

### 1.1 What the store serves

Every per-cell quantity is read at **leaves only**: a cell that a later plan refines is never read, and a record that
cpfmod2 flags interior is refused if the plans make its cell a leaf (§3). The per-element records are one per element.
"PROVED" below means: the stored end bounds the quantity over the record's closed box (or element), as the producing
package claims, for the production background of case (1, D_A) (`prod:51bac7e8…`, parameter digest `e725aa99…`); the
provider adds no claim of its own beyond §3.

| input (consumer) | store quantity: record, key, level | direction | once p1A is complete |
|---|---|---|---|
| Λ_k, k = 1, 2, 3; Λ^R_k, k = 0..3; H′_k, k = 0, 1, 2 (G: Lk1–3, LR0–3; F: Λ₁, Λ₂ into ϖ′; H through K₃) | chunk `store/Lnn/cNNNNN.npz`, keys `L1–L3`, `LR0–LR3`, `H0–H2` (each stored as min(own, parent's), the raw end kept as `_raw`); every leaf, levels 0–5 | upper | PROVED (WP-D's jets pass under WP-GF's fixed engine), about the production background |
| K₃, k₃^ψ(μ), k₃^ψ(ν) at (μ, θ, s_b) (H; F's 𝔵^ψ, 𝔵^ψ_q) | at the case constants (μ 10⁻⁵, θ 11/16, s_b 10⁻⁴): chunk keys `k3_1A`, `psi_1A`, `psinu_1A`; at any other (μ, θ, s_b): `k3b.k3`, `k3b.k3psi` (vendored, e1793a79 = wpd's `eng/k3b.py`) over each leaf's stored letters | upper; the maximum over every leaf that meets D^κ | PROVED when the cover of D^κ is complete; refused (gap) before |
| couplings 𝔅_kl (k ≤ l ≤ 3), ℳ_(m,±,∥), ℋ_m (m ≤ 3), √c Ω³ (E); ℋ_m (G's H0–H3) | sidecar `cNNNNN.cpl.npz`, cplmod 2d86d7dd: `B_k_l_1A`, `M_m_p`, `M_m_m`, `M_m_par`, `H_m`, `sqcO3` | upper | PROVED after the cpl addq (WP-CPL) |
| E_o, E_i diagonals (E) | the same sidecar: `Eo_k_1A` (k = 0, 2, 3), `Ei_k_1A` (k = 1, 2, 3); E_o,1 = E_i,0 = 0 exactly | lower | PROVED after the cpl addq |
| T, λ_M lower ends (F's PORT-B parts) | the same sidecar: `T_lo`, `lamM_lo` | lower | PROVED after the cpl addq; served, but not read by F's present interface (§4) |
| ℱ_(m,ϰ), ϰ ∈ {+, −, ∥, 0}, m ≤ 3 (E's F_m_k, k = 0..3) | sidecar `cNNNNN.cpf2.npz` (cpfmod2 c097ac5a; cpfmod 58dc59e4 accepted as fallback): `F_m_p`, `F_m_m`, `F_m_par`, `F_m_0`; `cpf_interior` flags refined cells, whose m ≥ 1 values are +∞ (IMAX = 0) | upper | PROVED after the cpf2 addq (WP-CPF2) |
| ℳ^ℵ, 𝒜^Ξ_(ij′) for i ≤ 3, j′ < i (F, W-L2: into α_A^ℵ, a_A^ℵ(1), a_A^ℵ(7)) | sidecar `cNNNNN.ax.npz`, axmod f99b6236: `Maleph`, `A_i_j` | upper | PROVED after the ax addq (WP-AX) |
| Λ₄, Λ^R_4 (G's Lk4, LR4) | WP-L4's L4 records (install by wpd.py 042da6c7 with letters6.py 82e9bb8c): `L4`, `LR4`; computed at the levels in `config.l4.levels`, inherited as child ∩ parent below | upper | PROVED after WP-L4's install |
| 𝒢^ρ_ij per element (H's element targets ρ_ij) | `store/gphi/el_i_j.npz`, key `Grho` (= max over \|J\| ≤ 3 of 𝒢^Φ_J at μ = 1 over the element's chart; written by wpd's gphi pass) | upper | PROVED; (1,1) is written now (10.555642475458704), (1,2), (2,1), (2,2) are running under WP-GF's engine |
| 𝒢^Φ_(k) at the case μ per element (H's 𝒞_f) | `store/cf/el_i_j.npz`, keys `GJ_k`, `Gw_k`, `Gmax_k`, phic 1871c3b7 (fast) or 22124672 accepted | upper | the records PROVED once written; 𝒞_f = 2𝒮₀[𝒢^Φ] itself stays FLOAT, because the 𝒮₀ step is not built |

Notes on the table:
- W-L2 §2.3: F forms K_rec^r per query cell itself (entry_pi2 `_krecr`), so `cpl:Krec0` is not an input of F.
- The direction rule is cplmod's: keys with the prefixes `T_lo`, `lamM_lo`, `Eo_`, `Ei_` are lower ends; every other
  key of every role is an upper end.
- Every upper-end quantity in the table is a norm or a supremum of absolute values, so 0 is a valid lower end for it;
  the adapters pass [0, U] (§4). Lower-end quantities pass [L, +∞].

### 1.2 What p1A never produces

These are the inputs of E, F, G and H, and of the margin, that no record of the store encloses (W-L2 §7, WPH §2.6).
"Built" means a program exists that computes it in a form a proof could use.

| input | where it enters | what would prove or enclose it | cost | built? |
|---|---|---|---|---|
| the rates a_o, a_i (evaluator's, WPE's depth-2 fit, WPE-K's V0, V0x) | E (the rate test itself), F's and G's weights | a rate is a choice, so nothing encloses it; what must be proved is that it is admissible (def:tl5-hf-rates), i.e. that E passes on proved inputs | E itself is cheap (12 CPU-s per pass on R1c's 3,233 cells); the cost is in the inputs' refinement (§7) | yes: phi.py's exact piecewise-linear rates, WPE's rate test; the R2 refinement loop is WPE-K §8's |
| φ_ij per element | H's element targets f_ij | exact from the rates (phi.py) | small | yes (WP-E); not wired into H's case files, so `h_conv.py` writes it as STUB |
| ϖ′ | F (W): the upper end in the C₁ integrand and b_Π, and the **lower end** in b_o (Σ^Π membership) | the upper end is not a separate input: WPF forms it by `wpf.varpip` from the store's Λ₁, Λ₂ (§4), PROVED to the extent varpip is the text's ϖ′ (WPF's claim). The lower end needs lower ends of Λ₁, Λ₂, which the jets pass never stores; the adapter passes [0, U], so it is 0 (sound). Either a rigorous point evaluation of the norms inside each chart cell (a lower bound of a supremum), or a ruling that ϖ′ is the constant formed from the bounds U, would give a positive one. Measured: it does not change W (§5.4) | lower end: one jets evaluation per chart cell, not costed | upper end yes; lower end no |
| the leaf scalars 𝔰₁, 𝔵 and the row's R₂₂, R₂₂Q | F (W), G (S_F), H | 𝔰₁ and 𝔵 are choices: `h.s1_choice` gives 𝔰₁ from the proved K₃ and the proved c_*κ_m/2, 𝔰_θ^Ξ, once, before F and G form their constants with it (§8.3, §9); 𝔵^ψ = 𝔵R₂₂ and 𝔵^ψ_q = 𝔵R₂₂Q are formed from K₃ and k₃^ψ, which the store serves (lem:tl5-hfpsi-point) | small | s1_choice yes; the formula from the store's k₃^ψ to R₂₂, R₂₂Q is WP-F's and WP-D's and not built |
| the record's f, ϱ and every other row constant H reads: S_F, S_M, R_ρ, R₀, r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0 | H | formed by G (SLAB-G's slab machinery: S_F, S_M; r_w for R_ρ, R₀) and F (the C_∞ family for s_ρ, s_η0) from the store's inputs and the rates | G's S_F about 400 CPU-s per case (WPP); the rest not costed | S_F, R_ρ, R₀: yes (FLOAT inputs today); r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0: not built |
| 𝒞_f | H | 2𝒮₀[𝒢^Φ] from the CF records (above) and SLAB-G's 𝒮₀ norm | the CF records: WP-L4's install; 𝒮₀: not costed | the records yes; 𝒮₀ no |
| P-RES2's factor 10^2.187 in element (2,1)'s margin | the margin | it is 2𝒢^ρ_21 by a float. **The store replaces it**: p1A's gphi record of element (2,1) is the enclosure, and H's element target ρ_21 = 10^pin_ρ/(2𝒢^ρ_21) uses it directly | none: p1A is computing it | yes. Today ≥ 2.0957 (WP-GF: batch 54 gives 62.33, so log₁₀(2𝒢^ρ_21) ≥ 2.0957 whatever the rest) |
| R-PHI-C's allowance 0.27 | the margin | it covers the gap between P-RES2's float 𝒢^ρ and an enclosure; once the record above is used, the margin is formed from the enclosure and no allowance is needed | none | yes, with the record |
| B3 = 1.2·10⁻²⁴ (expected, PREFLIGHT 525) | the margin | B^Ξ_ij ≤ f_ij on element (2,1): WP-I's certificate | not costed | no |
| c_*κ_m/2, 𝔰_θ^Ξ | H | already PROVED (rig2/thresholds.py) | — | yes |
| θ, μ, ϑ₁, ϑ₂, s_b, r, sp, c_r | H, F, G | choices, exact | — | — |
| the point and node floors beside W | W-L2 | floors, not inputs | — | — |

**Bottom line.** Once p1A and its four install steps are complete, every per-cell and per-element input that E, F, G
and H read from the store is PROVED, with one exception: 𝒞_f, whose records are proved but whose 𝒮₀ step is not built.
What keeps every final figure FLOAT is outside the store: the rates (E's own test decides them), the row constants of
§1.2 that G and F do not yet form, the 𝒮₀ step, and WP-I's B3. Two items W-L2 §7 lists as FLOAT leave that list
through the store itself: ϖ′'s upper end (formed from the store's Λ₁, Λ₂) and P-RES2's 2.187 together with R-PHI-C's
0.27 (replaced by element (2,1)'s gphi record). One input F reads is in a direction the store never produces: ϖ′'s
lower end, which falls to 0; on the p1A copy that leaves W unchanged to the last bit (§5.4). Being PROVED is not the
same as being tight enough: on level-0 leaves E, F's ϖ′ and G's letters all move their figures past the margins (§7).

## 2. The provider

`S/wpprov/prov/storeprov.py` (md5 in Files). Python 3, numpy and python-flint (arb). It never writes.

- `Store(run, case, expect=None)` loads `config.json` and every level plan, and checks:
  - the config's `background` and `param_digest` against the case's (EXPECT['1A'] is p1A's; a pilot is accepted only
    when named, `expect=PILOT_EXPECT['tB2']`);
  - each plan's `.sha256`;
  - the tiling (§3 (T));
  - which sidecar role is registered in `config.extras` with an accepted md5 (`cpl`, `cpf2` or `cpf`, `ax`), and
    whether WP-L4's install is recorded (`config.l4`, `config.wpl4`).
- `enclose_parts(names, Q, pieces)` is the reader. Q is a box in the store's exact (ξ, v, x) space; `pieces` is a
  partition of Q's x range (the store's level-0 x pieces, 16 on p1A). For each piece it finds the kept leaves (§3 (Q)),
  and for each name returns the largest upper end (smallest lower end) over them, or a Refusal for that (name, piece).
  `enclose()` is the same with the first refusal raised.
- `from_uv(u0, u1, v0, v1, x0, x1)` maps a consumer's box outward (u → ξ = asinh((u + 1)·500) in arb at 200 bits, the
  ball's lower end for u0 and upper end for u1; v and x exactly). `from_chart` does the same for WPF's PORT-B chart.
- `all_leaves_in_Dk()` and `k3_sup(μ, θ, s_b)` are the whole-domain readers for H. `element_record(kind, e)` reads
  the gphi and CF records.
- Refusal kinds: `config`, `plan`, `checksum`, `md5`, `binding`, `missing-leaf`, `gap`, `interior`, `quantity`,
  `empty`. A refusal names the file, cell or element.
- Command line: `storeprov.py check RUN` (load, cover of D^κ, a census of what every leaf serves per role),
  `storeprov.py k3 RUN μ θ s_b`, `storeprov.py query RUN u0 u1 v0 v1 x0 x1 NAME…`.

What each binding check compares:

| check | compared | refusal |
|---|---|---|
| config | `background`, `param_digest` against the expected case | config |
| plan | each `levels/Lnn.npz` against its `.sha256`; the tiling | checksum, plan |
| chunk | sha256 of the `.npz` against its `.sha256` | checksum (absent: missing-leaf) |
| sidecar | the role's md5 in `config.extras` and the sidecar's own `meta.module_md5`, both in the accepted set; `meta.chunk_sha256` equal to the chunk's sha256; the sidecar's `.sha256`; `meta.background` equal to the config's | md5, binding, checksum |
| cpf2 interior | `cpf_interior` set at a cell the plans make a leaf | interior |
| L4 | the install record names wpd.py 042da6c7 and letters6.py 82e9bb8c; not a mock; `computed` at every level the run computes; bound to its chunk | md5, binding |
| gphi, CF records | `.sha256`; `meta.background`; CF: `phic_md5` accepted | checksum, binding, md5 |
| any value | key present and finite | quantity |

Labels: a value read from the store keeps the label PROVED (about the background above); `SlabStore` and
`ChartLetters` carry the label FLOAT whenever a stub is behind them, and nothing upgrades a FLOAT value.

## 3. Why each value encloses its input over the whole cell

Let a consumer ask for input q over a cell V (a box in its own coordinates, closed) times an x piece P.

**(O) The box is mapped outward.** The store's leaves are boxes on the 2^-24 grid of (t, s, x), and in element e
ξ = m_e + h_e t, v = mv_e + hv_e s with exact rationals (prodbg's layouts, `LAYOUTS`, `VLAY`), so each leaf's (ξ, v, x)
box is exact (Fractions). The consumer's box is mapped to Q ⊇ its image: u ↦ ξ is increasing, and the lower end of
ξ(u0) and the upper end of ξ(u1) are the ends of 200-bit arb balls that contain the true values. v and x map exactly.
The selftest holds the map against a 400-bit reference at five u, and checks that a plain binary64 map would fail at
all five (§6).

**(T) The plans tile each element.** Checked once per store from the plans alone: each element's level-0 cells are an
exact product grid over a rectangle R_e (contiguous intervals on each axis; a cell absent from the grid is a hole);
each refined cell's children are exactly cells of wpd's bisection (snap_mid on the 2^-24 grid; an absent child is a
hole); no cell is refined twice. So the leaves and holes of e are closed boxes whose union is R_e. A plan that breaks
any of this is refused (`plan`).

**(Q) Every point of V that matters lies in a kept leaf.** Let Q be clipped to D̄ = [−10, u*] × [½, 7/2] × P.
1. The part of Q outside every R_e is computed exactly by box subtraction. Each remaining box must be proved outside
   D^κ, or the query is refused (`gap`).
2. Take p ∈ Q ∩ D^κ. By 1, p is in some R_e, so by (T) in a leaf or hole c of e whose closed box meets Q (a face or a
   corner counts). The provider keeps every such c except those for which c ∩ Q is proved outside D^κ. The test is at
   the lower-left (u, v) corner of c ∩ Q: τ₁ = u + 0.01(v − ½) and τ₂ = v + 0.01(u + 10) increase in u and v, so if
   τ₁ > u* or τ₂ > 7/2 there, the whole of c ∩ Q is outside D^κ. The corner's u comes from ξ by the lower end of an
   arb ball, so the test is rigorous. Hence the cell c containing p is kept.
3. A kept hole is a refusal (`gap`). A kept leaf whose chunk or sidecar is missing, damaged, unbound or by an
   unaccepted module is a refusal (§2). So when a value is returned, every kept cell is a leaf with a valid record.
4. The record's upper end U_c bounds q on c's closed box (the producing package's claim). So q(p) ≤ U_c ≤ max over
   kept leaves. As p was any point of V × P in D^κ, the maximum encloses q there. Lower ends symmetrically.

Points of V outside D^κ are not covered and need not be: every consumer integrates or tests over D^κ only. The plans'
own `may`/`sure` flags are not trusted, and no interior cell's record is ever read: a cell refined by a later plan is
not a leaf, and a cpfmod2 record flagged interior at a cell the plans make a leaf is refused.

**(W) The whole-domain readers.** `all_leaves_in_Dk` takes Q = D̄ and the steps above; it refuses unless D^κ lies in
the union of the R_e and no kept cell is a hole. K₃ is the maximum of k3b's upper end over every kept leaf, computed
from that leaf's stored letters at the asked (μ, θ, s_b). Since k₃ over D^κ is at most the maximum over the leaves
covering D^κ, this encloses sup_(D^κ) k₃. θ must be exact in binary64 (k3b takes ν = μ^θ as a ball).

**(A) The adapters add nothing but the enclosure.** `SlabStore` asks for the bounding box of the cell's polygon in
D^κ (SLAB-G's `Domain.polygon`, exact), which contains the cell's part in D^κ; it returns [0, U] for an upper-end
input (all are norms, §1.1) and [L, +∞] for a lower-end one, per x piece. The value U or L is the binary64 number from
the record, passed through without rounding (§5.2 checks this bit for bit). `ChartLetters` gives WPF's own formulas
(`alpha_aleph_M`, `family_aleph`, `varpip`) the store's enclosures as intervals [0, U], so the letters are enclosed to
the extent those formulas are interval-sound, which is WPF's claim, unchanged.

**What the proof does not cover.** It assumes each record is what its package claims (WP-D, WP-CPL, WP-CPF2, WP-AX,
WP-L4, WP-GF). It does not check the gphi record's engine md5 (only its checksum, background and finiteness; see What
is left). The letters' own engine is bound through the config's case digest and the chunk checksums, not through an
md5 of wpd.py.
