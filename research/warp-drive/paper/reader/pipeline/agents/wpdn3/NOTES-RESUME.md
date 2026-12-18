# WP-DN3: resume notes (N₁ hierarchy for (1, D_A)), stopped 2026-12-13 07:36 UTC

Stopped on the coordinator's instruction. The author concluded the paper at its merged text at 07:34 UTC, and this
work is closed as open work. All of my jobs were stopped by exact PID at 07:35. The only one running was the K = 7
development at node x12, which was computing (it wrote only to a `.tmp` file, which does not exist). No job of mine
is running now.

Directory: `S/wpdn3/` with S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`.
The brief is `S/brief_wpdn3.txt`. The running log is `S/wpdn3/NOTES.md`; `S/wpdn3/code.md5` lists every file with its
md5. The partial report is `S/reader/reports/WP-DN3.md`.

Scope as last set by the coordinator: (1, D_A) only. Nothing D*-specific is to be built, tested or costed.

## 1. What is done

| item | state |
|---|---|
| Base code copied from `S/rwpdn1/code_fix/` (16 files, checked against `code_fix.md5` cef82706) to `code/base/`, plus `symcheck.py` and `ricci_e4.py` from `S/rwpdn1/tests/` | done, md5 verified |
| `code/base/b1/seed.py` replaced by WP-DN0's fixed module (md5 fbed6588134a5691522c3492a55a7b9b; v1 f1b599f2 truncated series to 10 terms) | done |
| `out/ricci_full.pkl` (edc10b4f; its `src_md5` field matches `ricci_sym.py` fb9e5ada) and `ricci_sym.pkl` (69a57023), copied from WP-DN1 | done |
| `code/ricw.py`: generic tensor code over a ring (exact Fraction jets, or arb), giving E = −2Ric^W, the chapter's pieces of eq:tl5-hf-n (each 𝔮 and 𝔠 group separately, for the drop controls) and L̂ | written, **never run** |
| `code/opcheck.py`: operator checks T0–T5 with negative controls (see §3) | written, **never run** |
| `code/gjets.py`: ĝ's five fields as XJ jets (du-series of length LU × dx-polynomial of order ≤ P) with v-derivatives to order 2 | run once inside `proto1.py` (P = 8, LU = 7) |
| `code/source.py`: Ric(ĝ) on those jets, from WP-DN1's lambdified symbolic Ricci | run once inside `proto1.py` |
| `code/lin.py`: float (du, dx) jets (NX), v-jets (VJ) and linear forms (LF) to pull the coefficients of L̂ out | written, **never run** |
| `code/data.py`: h\|N₁ = G^♯ − ĝ with x-jets from a development, via (F7) and the x-differentiated transport for ξ′ | written at 07:24, **never imported** |
| `code/hier.py` (the hierarchy solve, coefficients, Gronwall, demands, selftests) | **not written** |
| K = 7 development slice (`run/slice_dev_K7.sh`) | x03 and x08 complete; x12 stopped at 07:35 with no output |

## 2. What was verified, and how

- The md5s of the 16 copied files against `S/rwpdn1/code_fix.md5`, and of the inputs named in the brief (all agree).
- `case.txt` of (1, D_A) (`S/prodprep/run_s1A/out/case.txt`) has md5 a9c98c1523842281c351d7647805a5c0, as the brief
  says. This was checked by hand with md5sum; the program check (refuse a wrong digest) is not written.
- `proto1.py` (log `out/logs/proto1.log`, 4.9 CPU-s, 361 MB): GhatJets initialisation took 4.30 CPU-s. Ric(ĝ) on
  XJ (P = 8, LU = 7) took 0.158 CPU-s per (row, node). At v = 3.5, x = 0.0923, Ric_uu's value is 8.18e-45 and its
  du-coefficient −2.40e-42. That is the same order as WP-DN1's residual maxima (1.24e-43 at k = 0, 5.23e-41 at
  k = 1), but it is one point and has not been checked against WP-DN1's numbers.
- K = 7 development at x03 and x08 (logs `out/dev_s1_K7/x03_K7.log` and `x08_K7.log`): 75.0 and 73.3 CPU-s user,
  maxrss 92 MB, 487 and 494 s wall, 301 rows each, and pkl files of 3.77 and 3.81 MB. The development's own
  constraint residuals E3, E1 and rform print as 0e-71 to 0e-79.

Nothing about the operator, the hierarchy or Ξ_k has been verified by running code.

## 3. What is not done

1. `opcheck.py` has never run. It is designed to check:
   - **T0** (sympy): the second-order part of −2Ric^W is g^{ls}∂_l∂_s g_ab in all eight components. Control: Ric without the gauge term must fail.
   - **T1** (exact): eq:tl5-hf-n for a general and a double-null background. Controls: dropping each of q1..q6 and c1..c5 must break it.
   - **T2** (exact): the principal symbol, with all 48 second-order coefficients perturbed at once. Control: the prediction made with ĝ^{ls} must fail.
   - **T3** (exact): 𝔠(ĝ⁻¹)h = −𝓡̂h; E(ĝ) = −2R̂ic; N(th)/t² converges.
   - **T4** (arb): ricw's Ric agrees with WP-DN1's ricci_full. Control: a perturbed g1_xx argument.
   - **T5** (arb): the exact seed vacuum gives E = 0. Control: g_11(1 + 1e-3 du²) gives E ≠ 0.
2. Not done:
   - the hierarchy solve;
   - 𝔞, ω, 𝔄_k, 𝔅_k, q₁ and X₁;
   - the (7.3) check and the (7.2) bounds;
   - the defects;
   - the comparison of each Ξ_k with its demand;
   - the selftests: dropped source, wrong X₁, perturbed ĝ jet, wrong case digest;
   - binding the outputs by md5.
3. The K = 11 development at x08, needed for the data part of Ξ₃ and Ξ₄ (finding (a)).
4. The run procedure in `run/` covers the K = 7 slice only.

**Known defects in the unrun code, to fix first:**
- `data.py`: `christ()` calls `ricw.christoffel`, which multiplies by `Fraction(1, 2)`. On XJ of arb_series that will
  probably raise TypeError. Use a local Christoffel with `arb(1)/2`.
- `gjets.py` does not set `ctx.cap` itself; it relies on the caller (`proto1` set 400). `xfun` makes series of
  length P + 1, which is 11 at P = 10. Under python-flint's default cap of 10, those series would be cut silently,
  the same fault as seed.py v1. Add `ctx.cap = max(ctx.cap, 400)` at import, and an assertion that a length-(P + 1)
  series survives `log`.
- `lin.py`: pass the closed-form double-null inverse to `ricw.lhat` (ĝ^{uu} = ĝ^{ux} = ĝ^{vv} = None,
  ĝ^{uv} = −e^{−2W}/2, ĝ^{vx} = −e^{−2W}b/2, ĝ^{xx} = e^{−g1}, ĝ^{ii} = e^{−g_{i+1}}). Otherwise ĝ^{vv} carries float
  noise and lhat asks for ∂_v² of h. The derivation that ĝ^{vv} = 0 is in NOTES.md §design.
- The NX box truncation and the triangular validity of the hierarchy:
  - when rest_j is computed by applying L̂ to h^(<j) = Σ_{m<j} η_m du^m, give h du-length j + 2, zero-padded. Otherwise `add` truncates the du^{j−1} coefficient away;
  - the valid x-order of η_j is p₁ − 2(j − 1) (p₁ = 8 at P = 10). Garbage beyond it is harmless only if it is never read; track validity explicitly.

## 4. Design reached (derived on paper, NOT machine-checked; check before use)

- h = Σ_j η_j du^j on N₁, with du = u + 10.
- ĝ is double-null, so ĝ^{uu} = ĝ^{ux} = ĝ^{vv} = 0 identically. The du^{j−1} coefficient of L̂h = 2R̂ic − N(h) then gives
  j(2ĝ^{uv}∂_vη_j + C^u η_j) = 2R̂ic_{j−1} − rest_j(η_{<j}) − [N]_{j−1}, where rest_j involves η_m (m < j) with ∂_x, ∂_x²,
  ∂_v and ∂_v∂_x, and never ∂_v². The linear part is transport along ∂_v at fixed x.
- From □̂ (𝓡̂ has no derivatives): C^u h′ = −(ĝ^{λμ}Γ̂^u_{λμ})h′ − 2ĝ^{uv}(Γ̂^ρ_{va}h′_{ρb} + Γ̂^ρ_{vb}h′_{aρ}). So
  ∂_vη_j = Aη_j + f_j, with A independent of j. The covariant coefficient (D̂_vΞ = 𝔞Ξ + 𝔉) is the scalar
  **𝔞 = ĝ^{λμ}Γ̂^u_{λμ}/(2ĝ^{uv}) times the identity**, the same for every k at the linear level. The k-dependence of
  𝔞_k is only nonlinear: (k − 1)∂_uH^{uu}/(2ĝ^{uv}) and 2B(Ξ₁, ·), both linear in Ξ₁. Check this against an exact
  LF extraction (`lin.lhat_coeffs` with `ricw.JetRing` as the base). The control is the formula without the Γ̂_v
  action, which must fail.
- ω(∂_v) = (ĝ(D̂_vE₀, F_i))_{i=1..4}, with E₀ = (cê₃ + ê₄)/(2√c e^W), E₁ = (ê₄ − cê₃)/(2√c e^W), F_x = ∂_x/√ĝ_xx and
  f_i = ∂_φi/√ĝ_ii. Here c = c(−10) = 99/200 (def:tl5-hf-frame), Ω̂ = e^W, and |T| = 2√c e^W (checked by hand).
  𝔄 = |𝔞| + 2|ω| (S-DATA-LEMMAS D7; the signed 𝔞 + 2|ω| is sharper).
- q₁: on N₁ with h|N₁ = 0, H = 0 there, so the k = 1 quadratic term is exactly −2𝔮 with D̂h = du ⊗ Ξ₁. Then
  𝔮₁(Ξ)Ξ = 𝔮(Ξ du)/ĝ^{uv}. q₁ is the Frobenius norm of the symmetric polarisation over a k-orthonormal basis of the
  eight-dimensional class. A numpy formula is planned; check it once against `ricw.chapter_pieces` at one point.
- Sources: 𝔉_k := ∂_vΞ_k − AΞ_k from the solved hierarchy. Part (i) separately, as (ℒ_ê₃)^{k−1}(2R̂ic)/(2ĝ^{uv}) on
  the du-series. Superposition: a Ric-only run (h₀ = 0, full x-order) and a data-only run (R̂ic = 0, x-order K − 3).
- Approximant: RK4 at step 0.1 on 61 rows (v = 0.5 + 0.05 i), Hermite cubic through the nodes. The defect is sampled
  at the midpoint rows, where it is not collocated (FLOAT). Ξ_k = [(∇_{ê₃})^k h]_{du⁰} on VJ jets, which also gives
  ∂_vΞ_k.
- SUP hook: every sup in the Gronwall (𝔄 and 𝔅 on v-cells, sup over x) goes through one function. It is the grid
  maximum now and becomes WP-DN2's cover enclosure later.

## 5. Findings (recorded, not repaired)

- **(a)** Ξ₄ by the full x-jet chain needs h\|N₁ at x-order 8, that is, a development with K ≥ 11 (ξ′ needs ∂_ub′,
  available at x-order K − 3), and Ξ₅ needs K ≥ 13. S-DATA's "K ≥ 7" (m5) counts the direct dependence only. With
  K = 7 the data part is complete for Ξ₁ and Ξ₂ only.
- **(b)** D7's defect sentence uses the true lower Ξ_j with tangential derivatives, but (7.2) bounds only
  sup\|Ξ_j − Ξ̃_j\|. The error of a lower level enters a higher one through ∂_x, ∂_x² and ∂_v∂_x, so the bound has to be
  run on the x-differentiated system. Along ∂_v that system is lower-triangular in x-order, because β = O(h).
- **(c)** ξ′ by RK4 is an approximant with no error enclosure, as in WP-DN1. Its size is about 1e-47, so its effect on
  the hierarchy is negligible (about 1e-55, estimated), but it is not proved.
- **(d)** (derived, not checked) The linear 𝔞_k is a scalar multiple of the identity and does not depend on k (§4).

## 6. The exact next step, and the command for it

Every job goes through `code/base/job.sh`. It applies autogroup 10, oom 800, `ulimit -v 2500000`, nice 19 and single
threads, and refuses to start below 4,000 MB available. Run one job at a time.

1. Fix the two code defects above in `gjets.py` and `data.py`. That is an edit, not a job.
2. Run the operator checks:
   `cd S/wpdn3 && code/base/job.sh 60 out/logs/opcheck.log python3 code/opcheck.py --out out/opcheck.json`
   Expect some T-checks to need fixing on their first run; the code has never executed.
3. The K = 7 node x12, if three nodes are wanted:
   `cd S/wpdn3 && NODES=12 run/slice_dev_K7.sh`
   And the K = 11 node for findings (a)/(b):
   `cd S/wpdn3 && K=11 NODES=08 run/slice_dev_K7.sh` (writes `out/dev_s1_K7/x08_K11.pkl`).
4. Write `code/hier.py` to the design in §4. Its first check is the A-formula against the exact LF extraction. Then:
   - the one-shot identity [L̂h]_{du^{j−1}} = 2R̂ic_{j−1} at the RK4 nodes;
   - control: a dropped source term must break it;
   - wrong X₁ (half the q₁ = 0 bound) must break (7.3);
   - a perturbed ĝ jet (`GhatJets.fields(drop=...)`) must make the source exceed WP-DN1's maxima;
   - a wrong case digest must be refused.

## 7. Inputs (paths relative to S unless absolute)

| input | md5 |
|---|---|
| `prodprep/run_s1A/out/case.txt` (read only) | a9c98c1523842281c351d7647805a5c0 |
| `wpdn3/code/base/*` (from `rwpdn1/code_fix/`, list cef82706) | see `wpdn3/code.md5` |
| `wpdn3/code/base/b1/seed.py` (WP-DN0's fixed seed.py) | fbed6588134a5691522c3492a55a7b9b |
| `wpdn3/out/ricci_full.pkl` (src_md5 = ricci_sym.py fb9e5ada) | edc10b4f295a575a50d430893f118eff |
| `wpdn3/out/ricci_sym.pkl` (also `code/out/`, read by dev_n1) | 69a5702330dba6d11cff3914cfff72a8 |
| `wpdn3/out/dev_s1_K7/x03_K7.pkl` (seed 1, K 7, N 40, h 0.05, nout 5) | 2983759c09e1a2e0c35c538a348d5e76 |
| `wpdn3/out/dev_s1_K7/x08_K7.pkl` | d6f01691e841ab219521b89de973a1ed |
| WP-DN2's cover (when it exists): `S/wpdn2/` | n/a |

What the hierarchy needs from WP-DN2's cover:
- sup over N₁ = [1/2, 7/2] × [−1, 1], per v-cell, of the development's fields and their x-jets to order K − 3
  (K ≥ 11 for Ξ₄). These are g1u…bu, R, m, n and s with their v-derivatives, giving h\|N₁ and ∂_vh\|N₁ through
  (F7) and ξ′.
- An enclosure of ξ′ itself, or of the transport's error.
- Truncation majorants for the development series.
- Enclosures over cells of the defects d_k(v, x). These are built from my approximant, so the interface is: WP-DN2
  evaluates its cover on the cells I name, and I evaluate d_k in arb on those cells.

## 8. Cost (CPU-seconds; at present load 1 CPU-s is about 6.6 s wall)

| piece | measured / estimated |
|---|---|
| development, K = 7, one node | **measured** 73–75 CPU-s, 92 MB, 3.8 MB disk |
| development, K = 7, 17 nodes | estimated 1,260 CPU-s, 65 MB disk |
| development, K = 11, one node | estimated 180–290 CPU-s (cost × (11/7)² to (11/7)³; unmeasured) |
| development, K = 11, 17 nodes | estimated 3,100–4,900 CPU-s |
| Ric(ĝ) jets at P = 10, 61 rows × 17 nodes | estimated 260 CPU-s (0.158 measured at P = 8, scaled to about 0.25) |
| float hierarchy (5 levels, one L̂ per level on NX vectorised over rows) | estimated 40–100 CPU-s per run of 3 nodes |
| opcheck | estimated 60–200 CPU-s |
| resolved grid (185–256 nodes; figure carried from my notes, check before use) | estimated, K = 11: 33,000–74,000 CPU-s |

CPU used by this work package: about 230 CPU-s (proto1 5, three K = 7 developments 75 + 73 + about 45 killed, plus
small checks).
