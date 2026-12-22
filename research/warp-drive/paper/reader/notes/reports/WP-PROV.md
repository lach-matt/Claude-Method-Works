# WP-PROV report: the provider between the jets-pass store and E, F, G and H

> Fixed copy by R-WP-PROV (2026-12-12), from the report at md5 3084ac02. Every change is marked [R-WP-PROV] and follows
the review `S/reader/reviews/R-WP-PROV.md`; the code fixes it refers to are in `S/rwpprov/code_fix/`.

**Ground rules held.** I edited no repository file and committed nothing. I read the branch ccr-af9edcf6-9a60sz from
ea00afcd (HEAD is now 1d5f2e7e) and wrote only under `S/wpprov/`, with a running log in `S/wpprov/NOTES.md`.
S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I ran nothing
against p1A, took no claim there and wrote nothing under `S/wpdp/`; I listed p1A's files and copied its config, its
level-0 plan, its complete chunks c00000–c00028 (each checked: the `.npz`'s sha256 equals its `.sha256`) and its one
gphi record into `S/wpprov/p1Acopy`. Every job ran alone, at nice 19 with one thread, under 2.5 GB (the largest
1,225 MB, before a fix; since then under 660 MB). No job of mine is still running.

## Summary

- **Inventory (§1).** Every per-cell and per-element input E, F, G and H read from the store is read at leaves only,
  and once p1A and its four install steps are complete every one is PROVED about the production background, except
  𝒞_f (its records are proved, but SLAB-G's 𝒮₀ step that forms 𝒞_f from them is not built). Outside the store, the
  rates, the row constants G and F do not yet form (r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0), the 𝒮₀ step and WP-I's B3
  keep every final figure FLOAT. The store replaces P-RES2's 2.187 and R-PHI-C's 0.27 with element (2,1)'s gphi record.
  One input is in a direction the store never produces: F reads ϖ′'s lower end, which falls to 0; measured, that does
  not change W.
- **The provider (§2, §3).** `S/wpprov/prov/storeprov.py` reads leaves only and refuses, naming the file, cell or
  element, on: a config or case digest that does not match; a plan, chunk, sidecar or record whose checksum fails; a
  sidecar by a module outside the accepted set (cpl 2d86d7dd; cpf2 c097ac5a or cpf 58dc59e4; ax f99b6236; L4/CF of
  042da6c7) or bound to other chunk bytes; a missing leaf, chunk or quantity; a hole of the cover; an interior-flagged
  record at a leaf. It labels every value and never upgrades FLOAT, and it treats boxes as closed. The proof that a
  served value encloses its input over the whole cell (§3): the consumer's box is mapped outward in 200-bit arb; the
  plans are checked to tile each element exactly; every point of the box in D^κ lies in a kept leaf, because a cell is
  dropped only when it is proved outside D^κ at its lower-left corner and a kept hole refuses; the value is the maximum
  (minimum) over kept leaves. The selftest: 61 checks, 0 failed, each with a negative control (§6).
- **Connections (§4).** E through SLAB-G's provider interface (`adapters.SlabStore`), F and W-L2's final W through
  WPF's chart-cell providers (`adapters.ChartLetters`), G through the base provider under `WPPProvider`, H through its
  case file (`h_conv.py`). Each is switched by `WPPROV_STORE`; unset, each consumer runs its own stub and reproduces the
  adopted figures bit for bit: E's max λ 0.9970788149732, F's W 11.928497971430534 with all 41 arrays identical, G's
  S_F and every statistic of `e2e_s1_-2.0_K50_SF.json`, H's pins (−20.47, −20.62) (§5.1).
- **End-to-end run (§5).** On the tB2b pilot and the p1A copy, in hybrid mode (store where it serves, stub elsewhere,
  labelled FLOAT): every traced value passed through unchanged (E 60, 60, 48, 60; G 60; F 120). Refusals shown end to
  end on five damaged copies of the pilot: a flipped bit (`checksum`, 1,176 asks), an unaccepted module (`md5`, 792), an
  interior record at a leaf (`interior`, 256), a missing sidecar (`missing-leaf`) and a hole (`gap`, +294); in pure
  mode E refuses at its first cell. A finding: E's hybrid reads its stub on the store's 16 x pieces, which by itself
  gives λ 1.00653 against 0.99708, and G's S_F +0.007 and +0.008 decades (F has none). Hybrid figures are
  comparisons, not the adopted figures.
- **Resolution (§7).** At level 0 the leaves are not tight enough for E, for F's ϖ′ or for G. Computed on the pilot and
  the p1A copy: E's λ is 4.45–4.95 at the pilot's three served cells (the couplings decide it); F's W rises 0.393
  decades and G's S_F 1.127 (outer, net of the partition effect) with only element (1,1)'s level-0 letters served; K₃
  over element (1,1)'s level 0 is at least 1.385·10⁷ [R-WP-PROV: 13,856,468.9] against the case's 2,750, and the case's
  𝔰₁ is set by K₃ = 2,750. With F's and G's moves, H's pins fall to (−21.33, −21.48). ℳ^ℵ, 𝒜^Ξ (WP-AX) and Λ₄ (WP-L4)
  are adequate at level 0 for (1, D_A). The planner (`prov/planner.py`) refines named leaves only, by wpd's own
  bisection and chunking, and its dry run on the p1A copy is accepted by the provider's tiling check; it prices about
  1,500 CPU-s per refined leaf per level with every addq and 630 with cpf2. How many levels are needed is not known: no
  level-1 letters exist yet.
- **One run of H, one 𝔰₁ (§8).** Following R-T-87 (item 15): WPH §2.1's monotonicity is false for ϱ_t (measured: 76
  instances, at most 1.4·10⁻¹⁰ decades at R-WPH's records), feeding H upper ends is sound by lem:appc-closing, and the
  condition is that ϱ_t, f, η₀^♯ and ε^♯ come from one run of H with one fixed 𝔰₁^Ξ. The provider enforces it: a
  store digest taken before and after every read that reaches H (`rundigest.py`, `drun.sh`, `h_conv.py`), and
  `hbind.py`, which binds H's output to that digest and 𝔰₁ and refuses a certificate checked against another run's
  targets or another 𝔰₁ (selftest 23 checks, 0 failed; on the p1A copy the stub set's certificate is refused
  against the p1A set as `mixed runs`, and its values, re-held, fail ϱ, f and δ_w).
- **Run plan (§9).** Census and digest; K₃ from the provider; 𝔰₁^Ξ from K₃ with `h.py s1`; E pure; the R2 loop of
  named leaves for E, F's W cells and G's S_F cells; F and G at 𝔰₁^Ξ through `drun.sh`; H with `--store` and `--s1`;
  bind; check every certificate against the one set.
- **What is left (§11)** is led by p1A itself (39 of 96 level-0 chunks written at 21:37 UTC), the refinement loop and
  its unknown cost, wpd's `refine-named` (the owner's change), the 𝒮₀ step, the unbuilt row constants, and F's and G's
  𝔰₁.

Every figure below is labelled: PROVED (with its inputs), computed (run here, FLOAT unless said), FLOAT, or estimated.

## 1. Inventory

### 1.1 What the store serves

Every per-cell quantity is read at **leaves only**: a cell that a later plan refines is never read, and a record that
cpfmod2 flags interior is refused if the plans make its cell a leaf (§3). The per-element records are one per element.
"PROVED" below means: the stored end bounds the quantity over the record's closed box (or element), as the producing
package claims, for the production background of case (1, D_A) (`prod:51bac7e8…`, parameter digest `e725aa99…`); the
provider adds no claim of its own beyond §3.

| input (consumer) | store quantity: record, key, level | direction | once p1A is complete |
|---|---|---|---|
| Λ_k, k = 1, 2, 3; Λ^R_k, k = 0..3; H′_k, k = 0, 1, 2 (G: Lk1–3, LR0–3; F: Λ₁, Λ₂ into ϖ′; H through K₃) | chunk `store/Lnn/cNNNNN.npz`, keys `L1–L3`, `LR0–LR3`, `H0–H2` (each stored as min(own, parent's), the raw end kept as `_raw`); every leaf, levels 0–5 | upper | PROVED (WP-D's jets pass), about the production background. [R-WP-PROV] p1A's chunks c00000–c00023 were written by wpd 1477e3e6 before WP-GF's fix (no `gf_md5`), sound but looser by WP-GF; c00024 on by 15288c29 with gf 1e5294a6. The provider does not check the engine |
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
| [R-WP-PROV] G's per-cell inputs `k1mu`, `zfr`, `C1`, `krec`, `C1r`, `krecr`, `k2`, `C10`, `krec0`, `f0`, `f1`, `f2o`, `f2i` (with `xpsi`, `xpsiq` above: wpp.py `INPUTS`, line 194) and `CP0`, `CP00` (`ZEROTH_DIRECT`, line 196) | G (S_F) | WPF's F5/F7/F8 and PORT-B per WPP §2.4; on the p1A copy all of them fell back to the stub at every one of G's 10,651 cells (`fell_back_cell_pieces`) | not costed | no: the stub's values, labelled FLOAT |

**Bottom line.** Once p1A and its four install steps are complete, every per-cell and per-element input that E, F, G
and H read from the store is PROVED, with one exception: 𝒞_f, whose records are proved but whose 𝒮₀ step is not built.
What keeps every final figure FLOAT is outside the store: the rates (E's own test decides them), the row constants of
§1.2 that G and F do not yet form, G's fifteen per-cell inputs and CP0, CP00 from F and PORT-B [R-WP-PROV], the 𝒮₀ step,
and WP-I's B3. Two items W-L2 §7 lists as FLOAT leave that list through the store itself: ϖ′'s upper end (formed from
the store's Λ₁, Λ₂) and P-RES2's 2.187 together with R-PHI-C's 0.27 (replaced by element (2,1)'s gphi record). One input
F reads is in a direction the store never produces: ϖ′'s lower end, which falls to 0; on the p1A copy that leaves W
unchanged to the last bit (§5.4). Being PROVED is not the same as being tight enough: on level-0 leaves E, F's ϖ′ and
G's letters all move their figures past the margins (§7).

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
| gphi, CF records | `.sha256`; `meta.background`; CF: `phic_md5` accepted. [R-WP-PROV] As shipped the background test passes a record with no `background` key, and only NaN is refused; the fixed provider also requires `kind`, `element` equal to the file's, μ = 1 and kmax = 3 (gphi), the case μ and kmax = 4 and `finite` (CF), and finite nonnegative values | checksum, binding, md5, quantity |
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
WP-L4, WP-GF). It does not check the gphi record's engine md5 (only its checksum, its background when the key is
present, and NaN [R-WP-PROV: +∞, negative values, the element, kind, μ and kmax were not checked; fixed in
`code_fix/prov/storeprov.py`]; see What is left). The letters' own engine is bound through the config's case digest and
the chunk checksums, not through an md5 of wpd.py.

## 4. Connections to E, F, G and H

Each consumer is a copy in `S/wpprov/cons/`, changed only where its existing input interface is built. The switch is an
environment variable or an option; with it unset the consumer's code path is the original's, line for line.

| consumer | interface used | the switch | what the store supplies | names |
|---|---|---|---|---|
| E: WPE's rate test (R-WPE's fixed `ratetest.py`, read in place) | SLAB-G's provider interface (`cell`, `corners`, `scalar`, `rates`, `names`, `labels`) | `e_run.py --prov stub` (default) or `--prov store` with `WPPROV_STORE`, `WPPROV_CASE`, `WPPROV_EXPECT`; `--pure` | `adapters.SlabStore` over the store's 16 x pieces | `adapters.wpe_map`: B_k_l → `cpl:B_k_l_1A`; M_m_k (k = 0, 1, 2 = +, −, ∥) → `cpl:M_m_p/m/par`; F_m_k (k = 0..3 = +, −, ∥, 0) → `cpf:F_m_p/m/par/0`; H_m → `cpl:H_m`; sqcO3; Eo_k, Ei_k (lower); Eo_1 = Ei_0 = 0 |
| F: WPF's W (`wpfrun.py` e7192353 → 708dc04b) | `wpfrun.aleph_providers`, which builds four `EP2.Provider`s (α_A^ℵ, a_A^ℵ(1), a_A^ℵ(7), ϖ′) per PORT-B chart cell | `WPPROV_STORE` set or not (`WPPROV_PURE=1` to refuse; `WPPROV_ACCT` for the account) | `adapters.ChartLetters`: per chart cell, the store's ℳ^ℵ, the six 𝒜^Ξ_(ij′), Λ₁, Λ₂, then WPF's own `alpha_aleph_M`, `family_aleph`, `varpip` | the letter groups are served separately: ϖ′ needs Λ₁, Λ₂; the three aleph letters need ℳ^ℵ and all six 𝒜^Ξ |
| W-L2's final W | the same hook in W-L2's copy of `wpfrun.py` (62249a23 → 37f736d7); W-L2's runner calls `WR.aleph_providers` | the same variables | the same | the same |
| G: WPP under SLAB-G's S_F (`wpp_e2e.py` 11b6d9d4 → 2255cebf) | the base provider under `WPPProvider` (SLAB-G's interface) | `WPPROV_STORE` set or not (`WPPROV_PURE`, `WPPROV_TRACE`, `WPPROV_COMPARE`) | `adapters.SlabStore` | `adapters.wpp_map`: Lk1–3 → `let:L1–L3`, Lk4 → `l4:L4`, LR0–3 → `let:LR0–LR3`, LR4 → `l4:LR4`, H0–H3 → `cpl:H_0–H_3` (WPP's H are the couplings ℋ_m, not the letters H′_k) |
| H: R-WPH's `h.py` f9c4165b, unchanged | the WPH/1 case file, each value `{"value", "label"}` | `h_conv.py CASE OUT` with `--store RUN`; without it the case file is copied unchanged | K₃ per row by `k3_sup` at the row's (μ, θ, s_flat); 𝒢^ρ per element from the gphi records; W and S_F as F's and G's outputs (`--W`, `--SF`, or the decades the store moved them, `--dW`, `--dSF`) | a served value is written as the exact decimal of its binary64 end, labelled PROVED; anything refused keeps the case file's value and label |

How a hybrid run mixes store and stub. With a stub behind it, `SlabStore` serves each (cell, x piece) the store can
serve and takes the stub's value for every other one; `ChartLetters` does the same per chart cell and letter group.
Every stub value read this way is moved two binary64 steps outward and counted, and the run is labelled FLOAT. In
pure mode the first refusal propagates to the consumer. Because the store's values are over x intervals, the stub is
re-read over the same intervals (its piecewise-linear interpolant in x, min and max over each interval), not at its own
x nodes; §5.3 shows what that alone does to E.

What changed in each consumer, beside the switch:
- `e_run.py` (new; 965de621) runs R-WPE's fixed rate test exactly as R-WPE's `r2cmp.py` does, with the provider chosen
  by `--prov`. In pure mode it gives the rate test the stub's rates as FLOAT (the rates are no store quantity), and it
  reports a refusal instead of a traceback.
- `wpfrun.py`: the hook function and two lines that call it (the diff against e7192353 is exactly that).
- `wpp_e2e.py`: `base_provider` returns the store-backed base when `WPPROV_STORE` is set, and each step adds the
  account and the pass-through check.
- `h_conv.py` (new; 0707b3a1) writes the case file, with the store's digest taken before and after the read in a
  `provider` block (§8.4); `h.py` is run unchanged from R-WPH's directory. `hbind.py` (new; 318d04ce) binds H's output
  to that digest and one 𝔰₁, and checks certificates against one bound set (§8.4).
- W-L2: my copy of W-L2's code (`S/wpprov/cons/wl2/`) carries R-W-L2's fixed `wdrun2.py` (4cd24773) and `wdself4.py`
  (6cabefb4) beside the patched `wpfrun.py`. It was not run here (§9).

## 5. End-to-end run on pilot data

Two stores were read: the tB2b pilot (`S/wpprov/pilot/tB2b`: element (2,1), chunk c00100 with cells 200 and 201 at
x ∈ [−1, −3/4], every sidecar at the accepted md5s, on tB2's background) and the p1A copy (`S/wpprov/p1Acopy`: p1A's
config, L00 and the complete chunks c00000–c00028, which cover element (1,1) wholly and part of (1,2), plus p1A's
gphi record for element (1,1); no sidecar, because p1A has written none). Neither is the production store complete,
so every consumer runs in hybrid mode: the provider serves what the store holds, the stub (FLOAT) fills the rest, and
the output is labelled FLOAT. Pure mode (no stub) is shown to refuse.

### 5.1 The stubs reproduce the adopted figures, bit for bit (computed)

With the switch unset each consumer runs its own stub, as before the connection:

| consumer | run | adopted figure | reproduced |
|---|---|---|---|
| E | `e_run.py 1A 1` (965de621) | R-WPE: "fix 1A depth 1: 3233 cells, max lam 0.9970788149732, 0 fail" | the same line (6.8 and 7.6 CPU-s, before and after the edit to e_run) |
| F | `wpfrun.py 1 A` (708dc04b) | WPF's W 11.928497971430534 | the same W; all 41 arrays of the cells file bit-identical to WPF's (194 CPU-s) |
| G | `wpp_e2e.py … 50` (2255cebf) | `S/wpp/out/e2e_s1_-2.0_K50_SF.json`: SF_o 14.560788566205085, SF_i 14.952204528161676, nref [3862, 1124], 15,279 cells; the reference SF_o 14.563200166245483, SF_i 14.951792891413541, nref [1813, 617], 7,013 cells | every figure and every statistic identical (640 CPU-s, 296 MB) |
| H | `h.py run` (f9c4165b) on 1DA_form_cr1.json and on `h_conv.py`'s copy of it with nothing set | rule row θ = 0.6875, pins (−20.47, −20.62) | both outputs byte-identical (md5 20fbec1c…), the same rows, pins and hypotheses (`logs/hdemo.log`) |

### 5.2 Values pass through unchanged (computed)

Each consumer run in store mode keeps a trace (`WPPROV_TRACE=N`): for N served (cell, piece) pairs it records the
value the consumer received and the value a fresh `storeprov.py query` returns for the same box, and
`passthrough_all_same` is true only if every pair is equal as binary64. It was true in every run that served anything:
E on tB2b (60 values) and on the md5, interior and noside stores (60, 48 and 60), G on the p1A copy (60), and F on
the p1A copy, where `cons/wpf/fpass.py` held the 120 Λ₁, Λ₂ inputs of 60 traced chart cells against a fresh read
(120 of 120 equal). In the runs that
served nothing (tamper, hole) there is nothing to trace.

### 5.3 Refusals (computed)

E in hybrid mode on five test stores, each a copy of the tB2b pilot with one fault put in (about 11–12 CPU-s each,
VmHWM about 150 MB). The refusal counts are per (cell, piece, quantity) ask; `gap` 2,142,816 and `missing-leaf`
≈ 475,000 in every run are the asks outside the pilot's element and in its unwritten chunks.

| store | fault | refused as | served (cell, piece) pairs | max λ, fails |
|---|---|---|---|---|
| tB2b | none | — | 150 | 4.9546557268770, 5 |
| tamper | one bit of c00100.npz flipped | `checksum` 1,176 | 0 | 1.0065278404690, 2 |
| md5 | the config registers the cpl role under an unaccepted md5 | `md5` 792 | 48 (ℱ only) | 1.0065278404690, 2 |
| interior | cell 200's cpf2 record flagged interior (as cpfmod2 flags a refined parent) and the level-1 plan removed, so cell 200 looks like a leaf | `interior` 256 | 102 (couplings only) | 5.0590898104693, 5 |
| noside | the cpl sidecar removed | `missing-leaf` (no extra kind) | 48 (ℱ only) | 1.0065278404690, 2 |
| hole | a level-1 plan over cell 200 with 7 of its 8 children, the eighth inside D^κ | `gap` +294 (2,143,110) | 0 | 1.0065278404690, 2 |

E in pure mode on tB2b refuses at its first cell: `REFUSED gap: part of the box (ξ −9.104979868664035, v 0.5 …
0.5057079528623816) lies in no element of the store` (0.9 CPU-s, exit 3). The selftest (§6) adds the wrong-md5 sidecar
meta, a tampered `.sha256`, a tampered level plan, a broken binding and every tiling fault, each with its negative
control.

**A finding, not a fault: the hybrid's stub is read on the store's partition.** With nothing served (tamper, hole) E's
hybrid gives λ = 1.0065278404690 with 2 fails, where the native stub gives 0.9970788149732 with none. The hybrid reads
the stub on the store's 16 x intervals (the minimum and maximum of the stub's piecewise-linear interpolant on each
interval, then two binary64 steps outward), where the native stub evaluates at its own 15 x nodes. So the hybrid's
baseline is the stub enclosed on the store's pieces, which is the honest comparison for a store value but is not the
adopted figure. The adopted figure is reproduced by leaving the switch unset (§5.1).

### 5.4 The p1A copy: what level-0 letters do to F, G and H (computed)

**G** (`wpp_e2e.py … 50`, `WPPROV_STORE=p1Acopy`, hybrid, `WPP_RW=0`; 498 CPU-s, 369 MB; `logs/g_store_p1A.log`).
The store served Λ₁, Λ₂, Λ₃ and Λ^R_0 … Λ^R_3 at 17,777 (cell, piece) pairs each, 10.4 % of the 170,416 asked; every
other ask fell back to the stub (Λ₄ and Λ^R_4, which the jets pass does not store; ℋ₀ … ℋ₃, whose cpl sidecars p1A
has not written; and the unwritten chunks), with 2,090,969 `missing-leaf` refusals and no `gap` (p1A's level-0 plan
covers D^κ). G's S_F with the store: outer 10^15.69463915381859, inner 10^15.335546470780345, against the stub's
10^14.560788566205085 and 10^14.952204528161676: **+1.134 and +0.383 decades** (FLOAT: the rest is the stub). Store
over stub at the served pairs, log₁₀, median (90th percentile, maximum): Λ₁ 1.48 (2.23, 2.73), Λ₂ 1.01 (3.87, 4.45),
Λ₃ 1.39 (5.69, 6.44), Λ^R_0 0.35 (0.68, 1.99), Λ^R_1 1.28 (1.88, 2.39), Λ^R_2 0.75 (3.56, 4.14), Λ^R_3 1.11 (5.40,
6.15). All 60 traced values passed through unchanged. Two cautions: the hybrid reads the stub on the store's x pieces,
which by itself moved E's λ by 0.95 % (§5.3); for G it was measured by a run on a store that serves nothing (the
tamper copy of the pilot: no letter served, 776 CPU-s, 332 MB), which gives 10^14.567378110284375 and
10^14.960583311485966, +0.0066 and +0.0084 decades over the stub, so the store's own contribution is +1.127 (outer)
and +0.375 (inner); and the reference grid's S_F (14.563200166245483, 14.951792891413541) does not use the provider, so
`diff_dec` in the output compares WPP-with-store against the stub reference.

**F** (`wpfrun.py 1 A`, `WPPROV_STORE=p1Acopy`, hybrid, through `drun.sh`: the store's digest d37aefc5… before and
after, 32 files, none incomplete; 204 CPU-s, 437 MB). The store served ϖ′ (from Λ₁, Λ₂) at 4,426 of 25,128 chart cells
and refused the aleph letters everywhere (no ax sidecar: `missing-leaf` 45,806; 24 chart cells outside D̄, `empty`).
W (the adopted entry, `entry_txtPi1L2`) is **12.321921895471224 against 11.928497971430534, +0.393 decades** (FLOAT).
31 of the 41 cell arrays moved, at all 848 cells; the entry by a median of +0.39 decades and up to +1.05. With nothing
served (the tB2b run, which meets none of F's cells) W is bit-identical to the stub's, so F's hybrid has no partition
effect: the whole move is the store's ϖ′. F reads ϖ′ at both ends, the upper end in the C₁ integrand and b_Π and the
lower end in b_o (`_bo_lo`, for Σ^Π membership). The adapter hands `varpip` the store's Λ₁, Λ₂ as [0, U], so ϖ′'s lower
end is 0 where the store serves; this is sound but is a direction the jets pass does not produce (§1.2). A second run
with Λ₁, Λ₂ taken as the constants U themselves (`WPPROV_VARPI_POINT=1`, a measurement switch, default off; 203 CPU-s)
gives the same W to the last bit and differs only in C_r^P, C_r^L, C_r^{L2} at 256 cells (down by at most 0.14
decades). So the 0.393 is from ϖ′'s upper end, that is, from the width of level-0 Λ₁, Λ₂ (§7.2).

**H** (`cons/wph/hdemo.sh`, 1.2 CPU-s for all of it). `h_conv.py --store p1Acopy --dW 0.3934 --dSF 1.1339` read the
store at digest d37aefc5… (taken before and after the read, unchanged). K₃ was refused for all seven rows
(`missing-leaf: chunk L00/c00029 not written`: D^κ meets element (1,2)'s unwritten chunks), so each row keeps its
case K₃ (FLOAT). 𝒢^ρ was served for element (1,1), 10.555642475458704 (PROVED about p1A's background), and refused
for the other three (no record). 𝒞_f was refused for all four (no CF record). W and S_F were moved by F's and G's
store runs (FLOAT, rounded up two binary64 steps; [R-WP-PROV] S_F by the gross 1.1339 decades, partition effect
included, the conservative choice against the net 1.127). h.py then gives rule row θ = 0.6875 again, **ϱ_t 10^(−21.33)
and f 10^(−21.48)** against the stub's 10^(−20.47) and 10^(−20.62), ε^♯ 1.88·10⁻¹⁷ against 1.36·10⁻¹⁶, η₀^♯ unchanged
(2.126·10⁻¹⁸: R₀, r_M0 are not store inputs), all seven hypotheses at the targets hold at the picked row, and rows θ =
0.875 and 1.0 become inadmissible. The element target is ρ_11 = 2.21556926721·10⁻²³ = round_down(10^(−21.33)/(2 ×
10.555642475458704)) to 12 digits, as WPH forms it. Everything is FLOAT: this shows the chain working, not a figure for
the paper.

### 5.5 One H run, one target set (computed)

`hbind.py selftest`: **23 checks, 0 failed** (1.0 CPU-s), each a refusal or a failure with its control: a
certificate naming another set, another 𝔰₁, a missing value, a target raised after binding, an H output not reproduced
from its case file, a store-read case bound without its store, a consumer run whose store moved, binding after the
store moved, a consumer that formed its constant with another 𝔰₁, h_conv's read of a store that moves during the read
(no case file written), and a file without or with a wrong `.sha256` (named incomplete, digest unchanged); the controls
hold at the targets, bind to the digest h_conv read, and still hold against their own set after the store moves, with
the note.

On the p1A copy (`logs/hdemo.log`):

| set | store digest | 𝔰₁ (exact) | ϱ_t | f_t | η₀^♯ | ε^♯ |
|---|---|---|---|---|---|---|
| stub c6ac3d88… | none | 8586222425339459/2^66 | 3.405651·10⁻²¹ | 2.412681·10⁻²¹ | 2.12617012606779915559313·10⁻¹⁸ | 1.3613954854780234136269·10⁻¹⁶ |
| p1A 5e3cd323… | d37aefc5… | the same | 4.707516·10⁻²² | 3.334967·10⁻²² | the same | 1.8818109096275802408112·10⁻¹⁷ |

The p1A set was bound with F's digests (measured by `drun.sh` before and after F's run, equal) and G's (reconstructed:
G ran before `drun.sh` existed, and every file of the copy has mtime and ctime at or before 19:40:53 UTC, before G
started, so F's digest at 20:38 is the state G read; the record says so). A certificate at each set's own targets
holds against that set (exit 0). Each set's certificate checked against the other set is refused, `mixed runs`
(exit 3). The stub set's values re-held against the p1A set (the certificate re-issued under the p1A set's id) fail:
ϱ, f and δ_w are over (exit 1). That is R-T-87's point 3 measured: a later run's targets can be lower, so a certificate
that passed one set has to be held again against the next.

## 6. Selftest

`S/wpprov/prov/selftest.py` builds its stores as copies under `S/wpprov/test/` (from the tB2b pilot and the p1A copy)
and never touches a store it did not make. **Last run: 61 checks, 0 failed, 1.9 CPU-s, 78 MB** (`logs/selftest7.log`,
after the last change to `storeprov.py` and `adapters.py`). Every claim has a negative control, listed beside it.

| claim | check | negative control |
|---|---|---|
| config bound to the case | the pilot is refused against p1A's digests (`config`) | accepted when its own digest is named |
| value = max (min) over the meeting leaves, bit for bit | a box meeting cells 200 and 201 returns the larger stored end of each (L1 10.94487576905804, H′₂ 1.5350366619812144, ℳ^ℵ 0.1832263917618939, 𝒜^Ξ₃₀ 22963.185750448363, ℋ₀ 0.07784095774846995, F_(0,0) 55.059836759919875, F_(3,∥) 19722.086056889068) and the smaller lower end (Eo₀ 0.2290435958168933, T_lo 0.9572091397641163) | a box strictly inside cell 200 reads cell 200 only |
| closed boxes | a query on the face x = −7/8 meets both cells | the lower corner of cell 200 meets its unwritten neighbours and is refused (`missing-leaf`, c00060) |
| missing leaf | a box meeting cell 202 (chunk c00101 not written) is refused | (the face query above is served) |
| gap | a box in element (1,1), which the pilot does not plan, is refused | — |
| hole of a refinement | a level-1 plan with 7 of 8 children loads with one hole; a box inside the missing child is refused (`gap`), and the interior parent is not read | a box inside a present child reads the child at level 1 |
| interior record | with the level-1 plan removed, cell 200's interior-flagged cpf2 record is refused (`interior`) | with the plan present, the box is served from the children |
| md5 | a sidecar role registered under an unaccepted md5 (`md5`); a sidecar whose own meta names another module (`md5`) | the ax sidecar of the same store is served |
| checksum | a chunk with one bit flipped; a sidecar whose `.sha256` was changed; a level plan with one bit flipped (all `checksum`) | the untouched chunk of the same store is served |
| binding | a chunk rewritten with a consistent checksum unbinds its old sidecars (`binding`) | — |
| tiling | a child shifted 2^-24 off the bisection; a cell refined twice; a level-0 grid with one cell widened (all `plan`) | the exact bisection is accepted |
| outward map | `from_uv`'s ξ interval contains asinh(500(u + 1)) by a 400-bit reference at five u; `from_chart` agrees with WPF's chart map | a binary64 point map encloses it at none of the five |
| D^κ test | (−1.9, 1) is proved outside; (u*, 0.6) is outside | (−3, 1) is not declared outside; (u*, ½) is on the boundary and not declared outside |
| labels | `SlabStore` pure is PROVED, hybrid FLOAT | — |
| missing sidecar | a leaf without its cpl sidecar is refused (`missing-leaf`) | the cpf2 sidecar of the same chunk is served |
| L4 records | a bound, computed, non-mock record of the accepted wpd/letters6 is served | refused: a mock (`binding`), another wpd.py or letters6.py (`md5`), `computed=False` at a computed level (`binding`), bound to other chunk bytes (`binding`), no install (`missing-leaf`) |
| gphi records | p1A's element (1,1) record is served, 𝒢^ρ = 10.555642475458704 | refused: another background (`binding`), NaN (`quantity`), wrong `.sha256` (`checksum`). [R-WP-PROV] Served by the shipped provider: the record under another element's name, a record with no background, kmax 2 (2.0149 for 10.5556), +∞, −1; all refused by the fixed provider's section 16b |
| CF records | a record by the accepted phic is served | refused: another phic (`md5`), none written (`missing-leaf`) |
| K₃ | `k3_sup` over cells 200, 201 at (10⁻⁵, 11/16, 10⁻⁴) equals the stored k3_1A, psi_1A, psinu_1A (4048.1662569553923, 5.503136487565808, 81.46314609468781) bit for bit | at θ = 5/8 it differs (5946.17); over the whole of D^κ the pilot is refused (`gap`); θ = 0.7 is refused (`quantity`) |
| holes over D^κ | a refinement chain to level 2 toward the (2,2) corner drops one child, re-proved outside, and the cover is accepted (2,890 leaves); p1A's level-0 cover is accepted (2,880 leaves) | the same chain with one inside child also dropped is refused; p1A's plan with one inside cell removed loads with one kept hole, and a point at its centre and the whole-domain reader are refused (`gap`) |

The consumer-level refusals of §5.3 are a second, end-to-end layer on top of these. `cons/wph/hbind.py selftest` (23
checks, 0 failed) covers the store digest and the binding of H's output; its checks are listed in §5.5.

## 7. Resolution: are p1A's leaves tight enough for E, F and G?

p1A refines only where K₃ exceeds its threshold (21,332.03 for 1A), to maxlev 5. Its level-0 plan is the full grid
(2,880 cells, 720 per element); every one of them is a leaf until the run refines it. The pilot (tB2b) is two level-0
cells of the same layout, with all three sidecars at the accepted md5s but on tB2's reduced background. So the pilot
measures enclosure width at level 0, mixed with a background difference, and the p1A copy measures the letters at
level 0 on the production background (no sidecar exists for p1A yet).

### 7.1 E: no

- **Pilot, computed.** At the three E cells the pilot serves (u ∈ [−2.99, −2.60], v ∈ [1.740, 1.804], x piece
  [−1, −7/8]), λ is 4.955, 4.713 and 4.454 with the store's values against 0.967, 0.969 and 0.958 with the stub
  (`out/e_store_tB2b.json`): a factor of 4.7–5.1, and E needs λ ≤ 1.
- **Which inputs, computed.** With only ℱ from the store (the `md5` and `noside` runs of §5.3 refuse the couplings)
  λ is 0.976, 0.977, 0.965 at the same cells; with only the couplings from the store (the `interior` run refuses ℱ),
  5.06, 4.82, 4.56. So the couplings decide it. Store over stub at those cells, in decades: ℳ_(3,−) +1.03, 𝔅₁₃ +0.93,
  ℳ_(3,+) +0.90, ℳ_(3,∥) +0.90, 𝔅₀₃ +0.82, then down to ℋ₀ +0.14; ℱ from F_(3,0) +1.27 down to F_(0,+) −1.28
  (medians of the three cells; the background differs, so these mix width and background).
- **p1A, cited.** WP-CPL measured ℳ₃ at p1A's level-0 cells at 3.9·10⁴–1.05·10⁵ against values of about 7–66, three
  to four decades; WPE's precision lives at levels 6 to 8 (WP-CPL §4.3), below p1A's maxlev 5 and on cells K₃ does not
  select. So no setting of p1A's own refinement rule makes E pass on proved inputs.
- **What would.** WPE-K §8's loop, cell by cell: run E on proved inputs, refine only the leaves under the cells that
  fail, rerun. The planner below is that refinement step. Its cost is not known, because neither the fraction of cells
  that fail at each level nor the number of x-cells per (t, σ) sub-box has been measured (WP-CPL §4.4). For scale:
  V0x's tightest (1, D_A) cell needs 30 (t, σ) sub-boxes at 2^-10 (WP-CPL §4.3); with about 100 x-cells each and about
  12 CPU-s per production sub-cell (8 of jets, 3.9 of couplings) that one cell is about 36,000 CPU-s (estimated), and a
  uniform 2^-10 over the cover is about 4·10⁵ CPU-h (WP-CPL), so the loop is affordable only if few cells fail.

### 7.2 F: ℳ^ℵ and 𝒜^Ξ yes for (1, D_A); ϖ′ from level-0 Λ₁, Λ₂ no

- **ℳ^ℵ and 𝒜^Ξ, cited.** WP-AX: level-0 ax enclosures move (1, D_A)'s W by +0.0075 at the W cell and up to +0.106
  decades with the largest level-0 factors across x, against the smallest margin 0.2138; one more level gives
  +0.0001 to +0.0008. The D* cases need level 3.
- **ϖ′ from p1A's level-0 letters, computed.** With element (1,1)'s level-0 Λ₁, Λ₂ served (4,426 of 25,128 chart
  cells, 17.6 %; the aleph letters still the stub; §5.4), W rises from 11.928497971430534 to 12.321921895471224,
  **+0.393 decades**, more than W-L2's smallest margin 0.2138. 483 of F's 848 cells now exceed the stub's largest
  entry; 30 lie within 0.1 decades of the new largest and 58 within 0.2. The move comes from ϖ′'s upper end: F also
  reads ϖ′'s lower end (b_o, for Σ^Π membership), and taking Λ₁, Λ₂ as the constants U themselves instead of
  [0, U] changes only C_r^P, C_r^L, C_r^{L2} at 256 cells (by at most −0.14 decades) and leaves W bit-identical
  (§5.4). So F needs refined Λ₁, Λ₂ under the cells that decide W, as G does; ℳ^ℵ and 𝒜^Ξ need at most one level.
  The remaining three elements are not yet written, so the full move may be larger.
- **Advice.** Name the leaves under F's W-deciding cells (the 30–60 cells within 0.1–0.2 decades of W, a few leaves
  each) with the planner and refine them until W stops moving; then the same for G (§7.3). How many levels that takes
  is not known: no level-1 letters exist yet in p1A or the pilot to measure the rate at which Λ₁, Λ₂ tighten.

### 7.3 G: Λ₄ yes; the level-0 letters no

- **Λ₄, Λ^R_4, cited.** WP-L4: level-0 Λ₄ suffices (grq moved by at most 0.30 % for (1, D_A), 1.15 % for (2, D_A)).
- **Λ_k, Λ^R_k from p1A's level 0, computed.** With element (1,1)'s level-0 letters served (10.4 % of G's asks, the
  rest the stub; §5.4), G's S_F rises by 1.134 decades (outer) and 0.383 (inner), of which the hybrid's partition effect
  is 0.007 and 0.008, so the store's letters account for 1.127 and 0.375. At the served pairs the store's upper ends
  exceed the stub's values by a median of 0.35–1.48 decades and up to 6.4 decades (Λ₃, Λ^R_3). A level-0 leaf of p1A
  spans 1/5 of an element's t range, 1/9 of its s range and 1/16 of x (720 = 5 × 9 × 16 per element), and the letters
  vary by orders of magnitude across such a leaf, so its upper end is far above the value at a node. p1A refines only
  where K₃ exceeds its threshold, which is not where G's integrand is decided. So G's S_F needs refined leaves under the
  cells that decide it, by the same named-leaf loop as E; the margin S_F leaves in H is the measure of how far.
- **ℋ_m, pilot.** Store over stub at the pilot's three E cells: ℋ₀ +0.14, ℋ₃ +0.04, ℋ₂ −0.09, ℋ₁ −0.14 decades
  (background differs).

### 7.4 W, the rates, K₃ and the margins at level 0

- W at (1, D_A): +0.0075 to +0.106 decades from ℳ^ℵ, 𝒜^Ξ (WP-AX), and +0.393 from ϖ′ on element (1,1)'s level-0
  Λ₁, Λ₂ (computed, hybrid). The pins move with W only where 𝔰_* binds (W-L2 §6.3). On level-0 letters the move exceeds
  W-L2's smallest margin 0.2138, so level 0 does not carry F's W; refined leaves at the W cells do (estimated).
- The rates: E fails at level 0 (above), so no rate set is shown admissible on level-0 inputs; the rates stay FLOAT.
- K₃ and 𝔰₁ (computed): over element (1,1)'s 720 level-0 leaves, K₃ at the picked row (θ = 11/16) is at least
  1.385·10⁷ (13,856,468.9; `out/k3part.json`; a partial maximum, so the whole-domain value is at least this), against
  the case's 2,749.6. The case's 𝔰₁ = 1.1637·10⁻⁴ is set by the x condition (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ x^z = 0.2 at K₃ =
  2,749.6, which allows K₃ up to about 2,750. p1A refines while a leaf's k3 at s_b = 10⁻⁴ exceeds 21,332.03, to maxlev
  5. [R-WP-PROV] If it ends with no hot leaf (DONE.json `complete: true`), K₃ at s_b is below 21,332.03 (about 0.1 %
  more at H's s_flat = 3·10⁻⁴), and 𝔰₁ = 8x^z/(8x^z + 5K₃) is between about 0.93 and 7.76 times smaller than the case's
  (the largest non-hot level-0 k3 is 2,472.5 on element (1,1) and 2,568.3 on (1,2)). If it ends at maxlev with hot
  leaves (`complete: false`, which wpd allows), there is no such bound: K₃ can stay near the level-0 1.386·10⁷ and 𝔰₁
  about 5,040 times smaller. DONE.json's `complete` must be read before K₃ (§9, step 1a). Every constant formed with 𝔰₁
  (F's W, G's S_F) and every budget of H moves with it; this is why §9 fixes 𝔰₁^Ξ from the provider's K₃ before F and G
  run.
- The margins with H (computed, hybrid, FLOAT): with F's +0.393 and G's +1.134 the pins fall from (−20.47, −20.62) to
  (−21.33, −21.48) at the same picked row, with the case's K₃ and 𝔰₁ kept (§5.4).
- S_F: up by about 1.13 decades on level-0 letters (computed, hybrid, one element of four; §5.4). Through ε_cl this
  lowers f_t by up to as much where ε_cl binds; §5.4's H run shows what it does to the pins.

### 7.5 The planner: refine named leaves only

`S/wpprov/prov/planner.py` is the specification and a dry run. It names leaves either directly (`--leaf LEV,IDX`) or by
consumer boxes (`--box u0,u1,v0,v1,x0,x1`: every leaf the provider would read for that box), and writes the next
level's plan into a directory of its own (a copy of the run's config and levels, never the run), then loads it with
the provider's tiling check.

What it refines and the rules it keeps:
- **R1** only leaves (a refined cell is refused, `plan`), because the provider refuses a cell refined twice;
- **R2** the children are exactly wpd's bisection; a child wholly outside D^κ of every case is dropped, as wpd's refine
  drops it, and the provider re-proves each dropped child outside;
- **R3** the new level is the run's next index; `plev`, `parent` and `pq` (the parent's stored letters) as wpd writes
  them, so the workers store each child's letters as min(own, parent's);
- **R4** chunks as wpd's `write_level`: one element and one side of x = 0, at most `cfg['chunk']` cells;
- **R5** after the workers write the new chunks, every registered addq runs on them with the accepted module (cpl
  2d86d7dd, cpf2 c097ac5a with IMAX = 0, ax f99b6236), WP-L4's L4 record is written (computed at the levels in
  `config.l4.levels`, inherited otherwise), and the parents' cpf2 records are flagged interior as cpfmod2 does;
- **R6** every plan and record gets its `.sha256`, and DONE.json is set aside as wpd's own `retol` does (renamed, never
  restored), because while it is present `next` answers DONE and the workers stop. [R-WP-PROV] The earlier rationale
  was wrong: wpd's REFINE refines only while hot leaves remain and `lev < maxlev`; after a complete run no child of a
  non-hot leaf is hot, and after a maxlev stop the next REFINE writes DONE at once. Restoring the old DONE.json would
  overwrite the record wpd writes after the named level.

On the live run the same selection must go through wpd.py's own `write_level` as a subcommand (`refine-named RUN LEV
LIST`), run by the run's owner after DONE.json, so that the plan is wpd's. That subcommand is not written: it is a
change to wpd.py, which is not mine to make. [R-WP-PROV] Inside wpd.py it changes the file's md5, which the provider's
`ACCEPT['l4_wpd']` (042da6c7) pins; a separate program importing wpd's `write_level`, `bisect` and `flags` avoids that.
Nothing in wpd forbids a level beyond maxlev written so.

Dry run on the p1A copy, computed (`logs/planner.log`, 0.3 CPU-s): one consumer box (u ∈ [−9.9, −9.8],
v ∈ [1.0, 1.05], x ∈ [−1, −0.8]) and the leaf (0, 5) name 5 level-0 leaves; the planner writes a level-1 plan of 40
children in 2 chunks into `S/wpprov/plan_dry` (none dropped outside D^κ), the provider loads it with its tiling check
(2,880 leaves → 2,915, no hole), and it prices the refinement at 7,500 CPU-s with every addq, 3,150 with cpf2 only,
and 120 KB. Run again on its own output, it refuses (0,5), `plan: cell (0, 5) is not a leaf (R1)`, and refuses a new
level-1 leaf, `missing-leaf: chunk L01/c00000 not written` (R3: a child's letters are not written yet).

Cost: about 1,500 CPU-s per refined leaf per level with every addq (letters, cpl, cpf at `WPCPF_MMAX=3`, ax), 610–650
with cpfmod2 (WP-AX, estimated), and about 3 KB of records per child on p1A's sizes. The refinement is isotropic
(wpd's bisection halves t, s and x together); WP-CPL's anisotropic refinement would need a change to wpd's bisection and
to the provider's tiling check together.

## 8. H fed with ends: monotonicity, soundness and one run per target set

**The question (the coordinator's note).** WPH.md §2.1 says every target and budget is monotone in each constant (the
sentence is at line 235), so H can hold an upper-bounded constant at its upper end and a lower-bounded one at its lower
end. Does every target H prints stay no larger than the target at the true inputs when each input is replaced by its
end in the direction §1 gives it? And if not, what must H and the provider do?

**8.1 The claim is false for ϱ_t, measured.** By reading h.py (f9c4165b), `chain()`:
- ε̄ = min(ε_cl, ε_s) falls as K_c, S_F, S_M or W rises; f_t = sp·ε̄/C_f/10 falls as any of those or C_f rises.
- η₀^♯ = min(𝔰₁/2, (r/2)/(R₀ + r_M0), 𝔰₁/(4 s_η0)) falls as R₀, r_M0 or s_η0 rises.
- ϱ_t = min(rt1, rt2, rt3)/10 with rt2 = (r/2)/(R_ρ + r_Mρ) and rt3 = 𝔰₁/(4 s_ρ), both monotone, but
  rt1 = (1 − sp)·ε̄/(c_r C_ρε + c_εM·η₀^♯). A larger upper end of R₀, r_M0 or s_η0 lowers η₀^♯, which lowers rt1's
  denominator and **raises** rt1. Where rt1 binds, the printed ϱ_t is larger than the ϱ_t at the true constants.

R-T-87 (item 15) reaches the same result from Appendix C's own formulas: η₀^♯ falls as c_𝔯^η = R₀ + r_M0 or
c_𝔰^η = L_η/4 rises, ϱ^♯'s first term (1 − s_ℵ)ε^♯/(c_ε + c_M η₀^♯) then rises, and ϱ^♯ is also not monotone in 𝔰₁
(𝔰₁ enters η₀^♯ and rt3 in opposite senses).

Size at R-WPH's own records (computed). `S/wpprov/cons/wph/mono.py` imports R-WPH's h.py unchanged. For every row with
T5 formed and every upper-bounded constant, it takes the case value as the upper end and the value scaled by 1/2 and by
1/10 as the "true" one, reruns the chain and compares. Three case files: 1DA_form_cr1, 2Ds_form_cr1, 1DA_form_cr0.1
(2.5 CPU-s).
- 76 instances where a printed target exceeds the one at the truer constant. All are ϱ_t, all through R₀ or r_M0
  (the term (r/2)/(R₀ + r_M0) decides η₀^♯ at these rows; s_η0's term does not bind here, so it shows no instance,
  though it can). f_t and η₀^♯ show none.
- The largest is 1.36·10⁻¹⁰ decades: 1DA_form_cr0.1, row θ = 0.75, R₀ at 1/10 of the case value. A typical instance:
  1DA_form_cr1, row θ = 0.625, R₀ halved: ϱ_t = 5.456032660833135·10⁻²¹ at the end against 5.456032660826363·10⁻²¹ at
  the truer value (5.4·10⁻¹³ decades), with η₀^♯ 1.104·10⁻¹⁸ against 2.208·10⁻¹⁸.
- It is small because c_εM·η₀^♯ is about 3·10⁻¹² of c_r C_ρε at these rows (c_εM 5.25·10⁷, η₀^♯ ≈ 2·10⁻¹⁸, C_ρε 40).
  No pin moved in any of the 76.
- The bound over unknown truths is the case where η₀^♯ reaches its cap 𝔰₁/2: the excess is then
  log₁₀[(c_r C_ρε + c_εM 𝔰₁/2)/(c_r C_ρε + c_εM η₀^♯)], 0.82 to 1.89 decades over the seven rows of 1DA_form_cr1.
  That needs R₀ + r_M0 smaller than its upper end by a factor of about 5·10¹³, so it is a bound, not an expectation.

**8.2 Feeding H upper ends is still sound, by lem:appc-closing.** The reason is R-T-87's, and it replaces the one in
WPH §2.1. Every inequality of eq:appc-split (P-APPC2.md line 1238 at 1d5f2e7e) bounds a constant from above by an
expression that increases in its coefficient, because ϱ, η₀ and 𝔜 are nonnegative. So coefficients formed from upper
ends of their inputs are valid coefficients. lem:appc-closing (line 1288) takes any positive numbers satisfying
eq:appc-split, forms eq:appc-budgets (line 1248) from them, and proves (a) and (c) of thm:tl5-hfaleph4 from the four
hypotheses ϱ ≤ ϱ^♯/10, 𝒮 ≤ s_ℵε^♯/10, δ_w ≤ ε^♯ and η₀ ≤ η₀^♯. It never compares the budgets of one set of
coefficients with those of another. So the budgets H forms from the provider's ends are budgets the lemma applies to,
whether they are larger or smaller than those the exact constants would give. My earlier argument (H checks A1 at the
targets with the ends, and each A1 check is monotone in the constants and in f, ϱ, η₀) is consistent with this and
measured (in all 76 instances the row admissible at the end is admissible at the truer constants; [R-WP-PROV] 48 of the
76 are admissible at the end, all 48 also at the truer constants, and 28 at neither; the 38 through r_M0 are exact
excesses below binary64 resolution in decades), but it is not the
guarantee; the lemma is.

**8.3 The condition: one run of H, one 𝔰₁.** The lemma needs one set of coefficients throughout. So ϱ_t and f (which
the certificates are held against) and η₀^♯ and ε^♯ (which the data are checked against: η₀ ≤ η₀^♯, δ_w ≤ ε^♯) must
all come from the same run of H, with one fixed 𝔰₁^Ξ used everywhere. Mixing runs is unsound in general. The one
non-monotone dependence is exactly between ϱ_t and η₀^♯: take ϱ_t from a run on a refined store, where a tighter
R₀ + r_M0 has raised η₀^♯ and lowered rt1, together with η₀^♯ from an earlier run, and neither run's lemma covers the
pair. A tighter upper end can lower a target, so a certificate that passed one run's ϱ_t cannot be presumed to pass a
later run's. Either the earlier run's whole set (ϱ_t, f, η₀^♯, ε^♯) is kept and used as it stands, or the certificates
are held again against the later set. 𝔰₁ is one number because ϱ^♯ is not monotone in it: a lower end in one place and
another value elsewhere would not be safe.

**8.4 How the provider enforces it.** Three pieces, all in `S/wpprov/`:
- `prov/rundigest.py` computes a store's digest: the sha256 of a sorted listing of (sha256, path) for every file the
  provider can read (config.json, levels/Lnn.npz, every chunk and sidecar, every gphi and CF record). A file enters
  only if its .sha256 is present and agrees; a file without one, or with a disagreeing one, is not complete, the
  provider never serves it, and it is named under `incomplete` and left out. A new chunk, level or record changes the
  digest.
- `cons/wph/h_conv.py` takes the digest before and after it reads the store. If the two differ, the read is refused
  (`REFUSED store-moved`, exit 3) and no case file is written. Otherwise the digest goes into the case file's
  `provider` block and into OUT.prov.json. h.py ignores the block. `--s1 EXACT` sets every row's 𝔰₁ to the one fixed
  𝔰₁^Ξ (formed first from the provider's K₃ by `h.py s1`), so H forms every budget with it.
- `cons/wph/hbind.py` binds and checks. `bind` re-runs h.py (md5 f9c4165b checked) on the converted case and refuses
  unless the result equals H's output file; refuses unless the store's digest now equals the one h_conv read; refuses
  unless each consumer run named with `--input` (F's W, G's S_F) read that same digest before and after it ran; and
  refuses unless each consumer named with `--s1-used NAME=EXACT` formed its constant with the set's 𝔰₁; and
  writes a target set: the store digest, the picked row, its exact 𝔰₁ (and s_flat), ϱ_t and f_t as exact rationals
  (the printed budgets divided by 10), η₀^♯ and ε^♯ (H's `eta0_budget` and `delta_budget`), the pins, the label, the
  element targets, and `set_id`, the sha256 of all of it. `check` holds a certificate against one set. It refuses
  (exit 3) a set whose content no longer gives its `set_id`, a certificate that names another `set_id` ("mixed
  runs"), an 𝔰₁ other than the set's, and a certificate missing any of ϱ, f, η₀, δ_w (the lemma needs all four). It
  then compares each value exactly: ϱ ≤ ϱ_t, f ≤ f_t, η₀ ≤ η₀^♯, δ_w ≤ ε^♯ (exit 0 if all hold, 1 if any exceeds).
  With `--store` it also reports whether the store has moved since the set was bound. That is a note, not a refusal:
  the earlier set stays usable as a whole, and to use the later run, H is run on it, a new set is bound and the
  certificate is held again against that set.
- [R-WP-PROV] As shipped, `--input` and `--s1-used` are optional, W and S_F reach h_conv by hand (`--W/--SF/--dW/--dSF`)
  and are not tied to F's and G's output files, bind does not read drun's `output_sha256`, and job.sh/drun.sh always
  return 0. The plan below therefore requires all four options, takes W and S_F from the named output files, and uses
  the fixed job.sh and drun.sh, which record and return the real exit code. `eps_sharp` is H's `delta_budget`, which is
  ε̄ only under the default policy (every case file uses it); a case with another `delta` should be refused. A
  `set_id` also depends on the files' paths, so the same content bound from another directory gets another id.

hbind's selftest and the demonstration on the p1A copy are in §5.5. A stub run (no store) binds with `store: null`;
its set cannot be mixed with a store-bound set, because the `set_id`s differ.

**8.5 What the record should say.** WPH §2.1's sentence should be corrected as R-T-87 proposes: the targets are not
monotone in R₀ + r_M0, L_η and 𝔰₁, and H is sound because it forms every budget from one set of upper ends (with one
fixed, lower-bounded 𝔰₁^Ξ) and lem:appc-closing applies to that set. I do not recommend capping rt1 at 𝔰₁/2 to restore
monotonicity: it costs 0.82–1.89 decades of ϱ_t at 1DA_form_cr1 and the lemma does not need it.

## 9. Run plan for when p1A is complete

**When.** After DONE.json and the four install steps in their order (cpl addq; WP-L4's install with its L4/CF records;
cpf2 addq with IMAX = 0; ax addq), and only with the run's owner agreeing that p1A may be read. For scale (computed
from the listing): p1A had written 33 of its 96 level-0 chunks at 20:26 UTC and 39 at 21:37 UTC, about 5 chunks an
hour with both workers running, so level 0 needs about 11–12 more hours (estimated); the K₃-driven levels 1–5 and the
installs follow, and their length is not known. The provider only reads; it takes no claim and writes nothing under the
run. Every command below runs through `S/wpprov/job.sh LOG TIMEOUT …` (autogroup 10, oom 800, nice 19, one thread, the
free-memory check), one at a time; the consumer runs whose outputs reach H (steps 5 and 6) run through `S/wpprov/drun.sh
RUN NAME OUTPUT LOG TIMEOUT …`, which records the store's digest before and after the run and the output's sha256 in
`out/NAME.digests.json`. `RUN=S/wpdp/runs/p1A`, `P=S/wpprov`, `H=S/rwph/code_fix/wph`.

**The rule the plan keeps (§8.3, R-T-87 item 15).** One H output set comes from one state of the store and one 𝔰₁.
𝔰₁^Ξ is fixed first, from the provider's K₃ (step 2b), and F, G and H all form their constants with it. Steps 5–8 read
the same store digest; if any digest moves between them (a chunk, level or record landed), the steps from 5 on are
repeated, and nothing from the earlier pass is mixed into the later one. Every certificate is held against one bound
set by `hbind.py check`, which refuses any other set or any other 𝔰₁. After an R2 refinement (step 4) the earlier set
is either kept and used whole, or 2b–8 are rerun, a new set is bound and every certificate is held again against it.

[R-WP-PROV] Corrections to the table below (the full plan with preconditions, writes and undo is in the review's §3):
(i) after step 1, step **1a**: DONE.json `complete: true` and refine.log's last `hot: 0`, else the owner runs
`wpd.py retol RUN thr --maxlev N` and nothing below is run; (ii) step **2c**, not built: the evaluator, W-L2's leaf
records and SLAB-G's dump at 𝔰₁^Ξ, without which step 5 cannot set F's 𝔰₁ (`wpfrun.py` line 109 reads `k_s1` from the
dump) and step 6 has no dump; (iii) step 4's OUTDIR must be a new directory outside the run: the shipped planner
deleted an existing OUTDIR (demonstrated on a copy), the fixed planner refuses it; step 4 writes a level into the live
run and cannot be undone; (iv) step 5 hashes F's W file (`cons/wpf/out/wpfrun_s1_A.json`), not the account; step 6's
OUTPUT must be G's result file (`$P/out/g_p1A.log` does not exist); (v) every pass writes to its own `out/pass_k/` with
digest names `F_k`, `G_k`.

| step | command | check that must hold | cost (CPU-s) |
|---|---|---|---|
| 0 | `cd $P/prov; python3 selftest.py`; `python3 $P/cons/wph/hbind.py selftest` | 61 checks, 0 failed; 23 checks, 0 failed (§5.5) | 2; 1 |
| 1 | `python3 $P/prov/storeprov.py check $RUN`; `python3 $P/prov/rundigest.py $RUN --out $P/out/p1A.digest.json` | `cover: complete`; census: `let`, `cpl`, `cpf`, `ax`, `l4` served at every kept leaf, with no `missing-leaf`, `md5`, `binding` or `interior`; gphi served for all four elements; CF served for all four (else 𝒞_f stays FLOAT); the digest's `incomplete` list empty | 0.25 per 2,880 leaves (§10); the digest reads every file once |
| 2 | `python3 $P/prov/storeprov.py k3 $RUN 1e-05 θ s_b` for each H row | finite; the value at (10⁻⁵, 11/16, 10⁻⁴) equals the maximum of the stored `k3_1A` over the leaves (bit for bit, as in the selftest) | ≈ 2·10⁻⁴ per leaf per row (§10) |
| 2b | `python3 $H/h.py s1 0.2 <K₃ of step 2> 0.0003 0.001875 0.00022499683598199398 6` for the row to be used (x^z, s_flat, c_*κ_m/2, 𝔰_θ^Ξ of the case file) | an exact 𝔰₁^Ξ; recorded in the notes; every later step uses this number | < 1 |
| 3 | `cd $P/cons/wpe; WPPROV_STORE=$RUN WPPROV_CASE=1A python3 e_run.py 1A 1 --prov store --pure --out $P/out/e_p1A_pure.json`, then the same without `--pure` and at depth 2 | pure: no refusal; `passthrough_all_same` true; λ printed with the label PROVED for the store's inputs and FLOAT for the rates. Expect λ > 1 at level 0 (§7): the cells that fail are the R2 loop's input | 12–25 per run |
| 4 | R2 loop for E, F's ϖ′ and G (§7): `python3 $P/prov/planner.py $RUN OUTDIR --box …` on the failing E cells and the cells that decide W and S_F, as a dry run; then the owner's `wpd.py refine-named`, the workers, and every addq on the new level; then steps 1–3 again | the planner's plan is accepted by the provider's tiling check; after the new level, step 1 again, with a new digest | ≈ 1,500 per refined leaf per level with every addq, 630 with cpf2 only; total not known (§7) |
| 5 | `cd $P/cons/wpf; $P/drun.sh $RUN F $P/out/wpf_p1A_acct.json wpf_p1A.log 5400 env WPPROV_STORE=$RUN WPPROV_PURE=1 WPPROV_ACCT=$P/out/wpf_p1A_acct.json python3 wpfrun.py 1 A` with F's leaf 𝔰₁ set to 𝔰₁^Ξ (save `out/` first); W-L2's final: `cd $P/cons/wl2; WPPROV_STORE=$RUN WPPROV_PURE=1 python3 wdrun2.py VARIANTS.json` with W-L2's final variants per leaf and rate set | no refusal; the account's `fell_back` empty; `fpass.py` on the account 100 %; F's printed 𝔰₁ is 𝔰₁^Ξ; `out/F.digests.json` has `moved: false` and step 1's digest | F ≈ 200; W-L2 ≈ 630–850 per leaf and rate set |
| 6 | `cd $P/cons/wpp; $P/drun.sh $RUN G $P/out/g_p1A.log g_p1A.log 5400 env WPPROV_STORE=$RUN WPPROV_PURE=1 WPP_RW=1 python3 wpp_e2e.py ev/… sg/<SLAB-G's dump at 𝔰₁^Ξ> 50` | no refusal; `passthrough_all_same` true; S_F and r_w printed; `out/G.digests.json` has `moved: false` and step 1's digest | ≈ 450–1,000, plus SLAB-G's dump at the new 𝔰₁ (SLAB-G's cost) |
| 7 | `python3 $P/cons/wph/h_conv.py $H/cases/1DA_form_cr1.json $P/out/h_1DA_p1A.json --store $RUN --s1 <𝔰₁^Ξ> --W <F's log₁₀W> --SF <G's log₁₀S_F>` then `python3 $H/h.py run $P/out/h_1DA_p1A.json $P/out/h_1DA_p1A_res.json` | h_conv not `REFUSED store-moved`; its digest equals step 1's; K₃ served for every row; 𝒢^ρ served for all four elements; `hypotheses_at_targets` all hold at the picked row; the margin formed with log₁₀(2𝒢^ρ_21) instead of 2.187 + 0.27 | < 30 |
| 8 | `python3 $P/cons/wph/hbind.py bind $P/out/h_1DA_p1A.json $P/out/h_1DA_p1A_res.json --store $RUN --input F=$P/out/F.digests.json --input G=$P/out/G.digests.json --s1-used F=<𝔰₁^Ξ> --s1-used G=<𝔰₁^Ξ> --out $P/out/hset_1DA_p1A.json` | `BOUND`; the set's store digest is step 1's; its 𝔰₁ is 𝔰₁^Ξ | ≈ 1 |
| 9 | for each certificate: `python3 $P/cons/wph/hbind.py check $P/out/hset_1DA_p1A.json CERT.json --store $RUN` | `HOLDS`, with no `NOTE` (else the store moved after binding: keep this set whole, or rerun 2b–8 and hold every certificate again) | < 1 each |

Notes:
- W and S_F must be handed to H in H's normalisation (WPH §2.6, F6); `h_conv.py` rounds both up two binary64 steps
  when it exponentiates them.
- A certificate file names the set it is held against (`set_id`), the 𝔰₁ it was formed with, and its four values ϱ,
  f, η₀ and δ_w as exact decimals or fractions. A certificate formed before a set existed is not held until it names
  one.
- F and G do not yet print their 𝔰₁ exactly; `--s1-used` is entered from the value they were given. Having each print
  it exactly would let the binding read it (What is left).
- The labels stay FLOAT at the end while the rates and the row constants of §1.2 are FLOAT; the store's inputs are
  PROVED inside that.
- If any step refuses, the refusal names the file, cell or element; nothing is to be read around it.

## 10. Costs

All in CPU-seconds (user + system of the job's children, from `cpurun.py`), run one at a time at nice 19 on a machine
whose four cores were busy with p1A and the reference rerun, so wall times are two to three times the CPU times.
Peak memory is the children's maximum resident set.

| run | CPU-s | peak MB |
|---|---|---|
| provider selftest (last of seven runs) | 1.9 | 78 |
| hbind selftest (last of three runs) | 1.0 | 51 |
| E: stub, twice | 6.8, 7.6 | — |
| E: tB2b store (before the traceback fix) | 22.1 | 1,225 |
| E: five refusal stores | 57.9 in all (11.0–12.0 each) | ≈ 150 |
| E: pure on tB2b (refused at the first cell) | 1.1 | 85 |
| F: stub; tB2b store; p1A copy; p1A copy with ϖ′ at the point | 194.5; 206.5; 205.6; 203.8 | 408; 657; 437; 439 |
| G: stub; p1A copy; a store that serves nothing | 642.0; 499.5; 776.5 | 296; 369; 332 |
| H: the whole of `hdemo.sh` (three h.py runs, two h_conv runs, two binds, five checks), twice | 1.4, 1.2 | 52 |
| mono.py (H's monotonicity, three case files) | 2.5 | 17 |
| k3part.py (element (1,1), seven rows) | 1.4 | 48 |
| planner: dry run and two refusals | 0.9 in all | 53 |
| census (`storeprov.py check`) on the p1A copy and the pilot | 0.6, 0.2 | 68 |
| fpass, fcmp (twice), fwcells | < 1 each | < 60 |

Unit costs for planning the run on the complete store (computed on the p1A copy):
- the census: 0.25 CPU-s for 2,880 leaves (inside the job), about 10⁻⁴ per leaf;
- K₃ over a leaf at one (μ, θ, s_b): 1.8–2.6·10⁻⁴ CPU-s, so about 1 CPU-s per row per 5,000 leaves;
- the provider inside a consumer: E's hybrid run costs 11–12 CPU-s against the stub's 7 on the same 3,233 cells; F's
  hybrid costs the same as its stub (about 200); G's hybrid run cost 500 against the stub's 640 (its adaptive
  refinement built fewer cells);
- the store digest reads each file once (p1A's level-0 chunks average 27.8 KB, so about 2.7 MB for 96; the
  sidecars add about 1.8 KB per cell).

My files under `S/wpprov` total 18 MB.

## 11. What is left

1. **p1A itself.** 39 of 96 level-0 chunks were written at 21:37 UTC (33 at 20:26); then the K₃-driven levels 1–5, the
   gphi records of elements (1,2), (2,1), (2,2), and the four installs (cpl addq; WP-L4's install with its L4 and CF
   records; cpf2 addq with IMAX = 0; ax addq). Nothing in §5 is a figure for the paper until §9 is run on the complete
   store.
2. **The refinement loop and its cost.** E, F's ϖ′ and G's letters all need leaves finer than level 0 under the cells
   that decide them (§7). The planner names them and prices them, but how many levels each needs is not known, because
   no level-1 letters exist yet to show how fast the enclosures tighten. The first measurement is one planner level on
   a few dozen named leaves, which costs about 1,500 CPU-s each with every addq.
3. **wpd.py's `refine-named`.** The live refinement must go through wpd.py's own `write_level` as a subcommand
   (`refine-named RUN LEV LIST`, run by the run's owner after DONE.json), with DONE.json set aside so that wpd's own
   workers can claim the new level (§7.5, R6, as corrected). It is a change to wpd.py and is not mine to make.
   [R-WP-PROV] Better as a separate program, so that wpd.py's md5 (pinned through the L4 install) does not move.
4. **𝔰₁ from the provider's K₃.** The case files' 𝔰₁ is set by K₃ = 2,750; p1A's K₃ will be larger (its refinement
   threshold is 21,332.03), so 𝔰₁^Ξ will be smaller, by up to about 7.8 times if p1A ends with no hot leaf and by much
   more if it stops at maxlev with hot leaves [R-WP-PROV; §7.4], and F's W, G's S_F (SLAB-G's dump at that
   𝔰₁) and H all have to be formed at it (§9, step 2b). F and G should print the 𝔰₁ they used exactly, so that
   `hbind.py` can read it instead of being told it.
5. **The 𝒮₀ step.** 𝒞_f = 2𝒮₀[𝒢^Φ] needs SLAB-G's 𝒮₀ norm applied to the CF records; it is not built, so 𝒞_f stays
   FLOAT however complete the store is.
6. **The row constants G and F do not form.** r_Mρ, r_M0, C_ρε, c_εM, s_ρ, s_η0 have no producer; R_ρ and R₀ are formed
   by G on FLOAT inputs; the map from the store's k₃^ψ to R₂₂, R₂₂Q is not built (§1.2).
7. **ϖ′'s lower end.** F reads it for Σ^Π membership; the store gives 0. Measured on the p1A copy it does not change W.
   If it ever does, either a rigorous point evaluation of the norms inside each chart cell or a ruling that ϖ′ is the
   constant formed from the bounds U would give a positive lower end (§1.2).
8. **The gphi engine's md5.** The provider checks a gphi record's checksum, background and finiteness [R-WP-PROV: as
   shipped, the background only when present and NaN only; fixed in `code_fix/`], but not the md5
   of the engine that wrote it (WP-GF's `gphi_gf`); the CF records' phic md5 is checked.
9. **W-L2's final W** was not run here. My copy carries R-W-L2's fixed `wdrun2.py` (4cd24773) and `wdself4.py` beside
   the patched `wpfrun.py`, connected the same way as F.
10. **φ_ij** is not wired into H's case files, so `h_conv.py` writes it as STUB and the element targets f_ij carry that
    label.
11. **Certificates.** `hbind.py check` defines what a certificate must state (the set's id, its 𝔰₁, and ϱ, f, η₀, δ_w).
    The producers of the certificates (WP-I's B3 among them) have to adopt that format, or one has to be agreed.
12. **The record.** WPH §2.1's sentence (line 235) should be corrected as R-T-87 proposes (§8.5). That is for the
    record's keepers.
13. **The hybrid's baseline.** A hybrid figure is the stub read on the store's partition where the store does not
    serve; for E that alone moved λ by 0.95 % (§5.3). Hybrid figures are comparisons, never the adopted figures.

11. [R-WP-PROV] **G's fifteen per-cell inputs** and CP0, CP00 come from F and PORT-B and are the stub's today (§1.2);
    S_F stays FLOAT until they are formed.
12. [R-WP-PROV] **The code fixes**: `code_fix/prov/planner.py` (no deletion), `storeprov.py` (records bound to element
    and quantity; read once), `rundigest.py`, `selftest.py` (69 checks), `job.sh`, `drun.sh` (real exit codes), to be
    accepted and installed before §9 is run.

## Files

All under `S/wpprov/` (S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`). Nothing was written
into the repository, under `S/wpdp/` or in any other agent's directory. md5s were taken at 21:37 UTC.

**The provider (`prov/`)**

| file | md5 | what it is |
|---|---|---|
| `prov/storeprov.py` | d14ad2d7 | the provider: leaves only, refusals, bindings against the accepted set and the case digest, labels kept (§4) |
| `prov/adapters.py` | 9f31d490 | the consumer adapters, upper ends as [0, U] and lower ends as [L, ∞]; `WPPROV_VARPI_POINT=1` is a measurement switch, off by default (§4, §5.4); the previous version is kept as `adapters.py.pre_vpoint` (fd5b796c) |
| `prov/selftest.py` | 22f5b9a0 | the selftest with negative controls, 61 checks (§6); its test stores are in `test/` |
| `prov/planner.py` | 961fcfd1 | the refinement planner, named leaves only (§7.5) |
| `prov/k3part.py` | 47c0cad6 | K₃ per leaf and row at element (1,1) (§7.4) |
| `prov/rundigest.py` | 70f56960 | the store digest over complete readable files (§8.4) |

**Consumer connections (`cons/`)**

| file | md5 | what it is |
|---|---|---|
| `cons/wpe/e_run.py` | 965de621 | E's rate test with the provider switch |
| `cons/wpf/wpfrun.py` | 708dc04b | WPF's W with the provider switch |
| `cons/wpf/fpass.py` | f8120ff3 | F pass-through check against a fresh store read |
| `cons/wpf/fcmp.py` | f47d51b9 | F cell-array comparison |
| `cons/wpf/fwcells.py` | 157a1908 | the F cells that decide W |
| `cons/wpp/wpp_e2e.py` | 2255cebf | WPP plus SLAB-G's S_F with the provider switch |
| `cons/wl2/wdrun2.py`, `wdself4.py`, `wpfrun.py` | 4cd24773, 6cabefb4, 37f736d7 | W-L2's final W, R-W-L2's fixed copies |
| `cons/wph/h_conv.py` | 0707b3a1 | converts the provider's output into H's case file; refuses a moved store; `--s1 EXACT` (§8.4) |
| `cons/wph/hbind.py` | 318d04ce | binds one H output set to one provider run and one 𝔰₁, and checks certificates against it; 23-check selftest (§8.4) |
| `cons/wph/hdemo.sh` | ebde22ed | the H end-to-end and binding demo (§5.5) |
| `cons/wph/mono.py` | cf0e37b6 | the monotonicity measurement (§8.2) |

**Job wrappers**

| file | md5 | what it is |
|---|---|---|
| `job.sh` | 3c49c957 | autogroup 10, oom 800, nice 19, one thread, free-memory check, timeout |
| `drun.sh` | ab5ad9c2 | `job.sh` with the store digest before and after, and the output's sha256 |
| `cpurun.py` | 608b9f9f | CPU-time and VmHWM accounting |
| `eref.sh`, `grun.sh` | 3faca3a0, 151c655b | the E refusal demos and the G runs |

**Outputs (`out/`, `plan_dry/`, `logs/`)**

| file | md5 | what it holds |
|---|---|---|
| `out/hset_stub.json` | 68337fdc | H output set at the stub, set_id c6ac3d88…, store none |
| `out/hset_p1A.json` | d9c3d4f3 | H output set on p1Acopy, set_id 5e3cd323…, store d37aefc5… |
| `out/h_1DA_p1A_res.json` | aca7a1d3 | H's result on p1Acopy (hybrid, FLOAT where the stub serves) |
| `out/h_1DA_orig.json`, `out/h_1DA_conv0_res.json` | 20fbec1c (both) | H's adopted result and its reproduction through the provider at the stub |
| `out/cert_at_stub.json`, `out/cert_at_p1A.json`, `out/cert_stub_reheld.json` | | the certificates used in the binding demo |
| `out/F.digests.json`, `out/Fpt.digests.json` | 1a6336d8, 44436f70 | store digests before and after the F runs |
| `out/G.digests.json` | ada37d7b | the same for G, reconstructed from file times and marked so |
| `out/wpf_store_p1A_acct.json`, `out/wpf_store_p1A_pt_acct.json` | 40f510a8, 9dd3c2fd | F's served and refused counts, store and point-ϖ′ runs |
| `out/wpf_stub/`, `out/wpf_store_tB2b/`, `out/wpf_store_p1A/`, `out/wpf_store_p1A_pt/` | | F's outputs per run |
| `out/e_*.json`, `out/e_*_lam.npz` | | E's stub, store and refusal runs |
| `out/k3part.json` | 25a8cc6c | K₃ per leaf and row (§7.4) |
| `plan_dry/` | | the planner's dry-run output (§7.5) |
| `logs/g_store_p1A.log`, `logs/g_none_tamper.log` | d56c1c57, df32aff3 | G on p1Acopy and G's partition baseline (G writes its figures to its log) |
| `logs/hdemo.log` | 4bee2c1e | the H demo (final run) |
| `logs/selftest7.log`, `logs/hbind_self3.log` | | the last provider and hbind selftests |

**Inputs copied in, read only:** `p1Acopy/` (complete p1A chunks whose sha256 matched, with the run's config and
levels; latest file 19:40:53 UTC, chunk c00028) and `pilot/tB2b/` (the pilot store). `vendor/` holds read-only copies
of `ball.py` and `k3b.py`.

**Notes:** `NOTES.md`, kept throughout with times from `date -u`.
