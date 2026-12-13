# WP-DN3: the N₁ hierarchy Ξ₁…Ξ₄ for (1, D_A), PARTIAL

Written 2026-12-13, 07:37 UTC. Work directory:
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpdn3/` (S/wpdn3).
The resume file is `S/wpdn3/NOTES-RESUME.md`. It is the fuller account, and the place to start for anyone who resumes.

**Status.** The coordinator stopped the work at 07:35. The author concluded the paper at its merged text at 07:34 UTC,
and the hierarchy is closed as open work. All of my jobs were stopped by exact PID. Nothing was written into the
repository.

**No Ξ_k was computed.** No result below is PROVED or computed for the hierarchy itself. The only measurements are the
development slice and a timing prototype. Labels follow S-DATA l.13–14.

Scope, as set by the coordinator at 07:12: (1, D_A) only, with nothing D*-specific. Separately, WP-DN0's fixed seed
module (fbed6588) replaces seed.py v1 in my copy of the code.

## 1. The operator and its derivation: PARTIAL (written, not run)

- `code/ricw.py` evaluates E = −2Ric^W(g) for g = ĝ + h, with h the general eight-function G-invariant tensor. It
  works over any ring: exact Fraction jets for the identities, arb for computation. It also gives each piece of
  eq:tl5-hf-n separately, with every 𝔮 and 𝔠 group on its own so that each can be dropped as a control.
- `code/opcheck.py` holds the checks, none of which has run:
  - **T0** (sympy): the second-order part is g^{ls}∂_l∂_s g_ab. Control: Ric without the gauge term.
  - **T1** (exact): eq:tl5-hf-n on a general and on a double-null background, with eleven drop controls.
  - **T2** (exact): the principal symbol. Control: the prediction made with ĝ^{ls}.
  - **T3** (exact): 𝔠(ĝ⁻¹)h = −𝓡̂h, E(ĝ) = −2R̂ic, and N(th)/t² converges.
  - **T4** (arb): agreement with WP-DN1's symbolic Ricci (the reader's symcheck route). Control: a perturbed argument.
  - **T5** (arb): the exact seed vacuum gives E = 0. Control: a perturbed metric component.
- The split of the principal part on N₁ was derived on paper and is not machine-checked. ĝ is double-null, so
  ĝ^{uu} = ĝ^{ux} = ĝ^{vv} = 0 identically (the inverse was checked by hand). Writing h = Σ η_j du^j, the du^{j−1}
  coefficient of L̂h = 2R̂ic − N(h) is
  j(2ĝ^{uv}∂_vη_j + C^uη_j) = 2R̂ic_{j−1} − rest_j(η_{<j}) − [N(h)]_{j−1}.
  This is transport along ∂_v at fixed x at the linear level; β = O(h) enters only nonlinearly. From □̂,
  C^u h′ = −(ĝ^{λμ}Γ̂^u_{λμ})h′ − 2ĝ^{uv}(Γ̂^ρ_{va}h′_{ρb} + Γ̂^ρ_{vb}h′_{aρ}).

## 2. Coefficients and sources: PARTIAL (design only)

- (estimated, derived and unchecked) The linear covariant coefficient after division by 2L^v = 2ĝ^{uv} is
  𝔞 = ĝ^{λμ}Γ̂^u_{λμ}/(2ĝ^{uv}) times the identity. It is the same for every k. 𝔞_k − 𝔞 is nonlinear and linear in Ξ₁:
  (k − 1)∂_uH^{uu}/(2ĝ^{uv}) plus the polarised quadratic terms.
- ω(∂_v) = (ĝ(D̂_vE₀, F_i))_i, with c(−10) = 99/200 from def:tl5-hf-frame, Ω̂ = e^W and |T| = 2√c e^W. Then
  𝔄_k = |𝔞_k| + 2|ω|.
- q₁: on N₁ with h|N₁ = 0, the k = 1 quadratic term is exactly −2𝔮 with D̂h = du ⊗ Ξ₁, so 𝔮₁(Ξ)Ξ = 𝔮(Ξ du)/ĝ^{uv}.
  q₁ is the norm of the symmetric polarisation in a k-orthonormal basis.
- Sources: 𝔉_k = ∂_vΞ_k − AΞ_k from the solved hierarchy. Part (i), (ℒ_ê₃)^{k−1}(2R̂ic), is taken separately on the
  du-series. Part (iii) comes from h|N₁ = G^♯ − ĝ by (F7), with ξ′ transported as x-jets with zero value on S
  (`code/data.py`, written and never imported).
- **None of 𝔞, ω, 𝔄_k, 𝔅_k or q₁ has been evaluated.**

## 3. The solve: NOT DONE

The planned approximant is RK4 at step 0.1 on 61 rows with Hermite interpolation, run separately for the Ric part and
the data part. The defect would be sampled where the interpolant is not collocated. X₁ would be twice the q₁ = 0
bound, with the (7.3) check made and half that bound as the control. `code/hier.py` is not written.

## 4. Each Ξ_k against its demand: NOT DONE

Demands, ε^♯μ^{−k/2}/300 with ε^♯ = 1.88e-17 (FLOAT) and μ = 1e-5:

| k | demand |
|---|---|
| 1 | 1.98e-17 |
| 2 | 6.27e-15 |
| 3 | 1.98e-12 |
| 4 | 6.27e-10 |
| 5 | 1.98e-7 |

My only figures are a crude scale estimate (**estimated**) from WP-DN1's residual maxima: Ξ₁ ≲ 1e-41 to Ξ₄ ≲ 1e-33,
about 23 orders below the demands. This is not a bound.

## 5. Selftests and controls: NOT RUN

They are designed (opcheck T0–T5 with their controls; see NOTES-RESUME.md §3 and §6). The hierarchy controls are not
written: dropped source, wrong X₁, perturbed ĝ jet, wrong case digest. The case digest itself was checked by hand:
`S/prodprep/run_s1A/out/case.txt` has md5 a9c98c1523842281c351d7647805a5c0, as required.

## 6. Slice measurements and full cost: PARTIAL

**Measured.** dev_n1 at K = 7, seed 1, N 40, h 0.05, 301 rows:

| node | CPU-s | maxrss | wall | output |
|---|---|---|---|---|
| x03 | 75.0 | 92 MB | 487 s | 3.77 MB |
| x08 | 73.3 | 92 MB | 494 s | 3.81 MB |

The third node, x12, was stopped. A prototype timing: Ric(ĝ) on jets (P = 8, LU = 7) costs 0.158 CPU-s per
(row, node).

**Estimated** cost for (1, D_A):

| piece | CPU-s |
|---|---|
| K = 7 developments on 17 nodes | about 1,260 (65 MB) |
| K = 11 developments on 17 nodes, needed for Ξ₄ by finding (a) | 3,100–4,900 |
| Ric jets | about 260 |
| hierarchy | about 100–300 |
| resolved grid of 185–256 nodes at K = 11 | 33,000–74,000 |

## 7. Run procedure: PARTIAL

`S/wpdn3/run/slice_dev_K7.sh` runs dev_n1 through `code/base/job.sh` (the brief's limits, refusing below 4,000 MB
available) for the nodes in `NODES` at order `K`. It writes `.tmp` files and moves each into place only on success.

The next commands, one at a time:
1. `code/base/job.sh 60 out/logs/opcheck.log python3 code/opcheck.py --out out/opcheck.json`
2. `K=11 NODES=08 run/slice_dev_K7.sh`
3. hier.py, once it is written.

Before the first run, fix two defects:
- `gjets.py` must set `ctx.cap = max(ctx.cap, 400)` itself. At P = 10 its series have length 11, which flint's default
  cap of 10 would cut silently.
- `data.py`'s Christoffel multiplies arb series by a Fraction.

**On series precision (the coordinator's question).**
- Nothing I built calls `seed_xi_series`.
- The copied `b7.py` uses only `seed.Rs`, an mpmath root with no series. Its own series set `prec` explicitly, and
  its main sets `ctx.cap = 400`. `dev_n1.py` also sets `ctx.cap = 400`.
- My `gjets.py` passes `prec=` explicitly on every series it creates, but does not set `ctx.cap`; that is the defect
  above.
- `data.py` sets `ctx.cap = max(ctx.cap, 400)` at import.

## 8. What I need from WP-DN2's cover

- Per v-cell of N₁ = [1/2, 7/2] × [−1, 1], enclosures of the development's fields and their x-jets to order K − 3,
  with K ≥ 11 for Ξ₄. The fields are R, m, n, s, their v-derivatives, and g1u, g2u, g3u, Wu, bu. These give h|N₁ and
  ∂_vh|N₁ through (F7) and ξ′.
- An enclosure of ξ′, or of its transport error.
- The truncation majorants of the development.
- Their evaluation on the cells where I enclose the defects d_k in arb.

The single call to change is the sup hook in the Gronwall. It takes the grid maximum now and the cover's enclosure
later.

## 9. Findings against the lemmas (recorded, not repaired)

- **(a)** Ξ₄ by the full x-jet chain needs h|N₁ at x-order 8, that is, development order K ≥ 11; Ξ₅ needs K ≥ 13.
  S-DATA's K ≥ 7 (m5) counts direct dependence only. With K = 7, the data part is complete for Ξ₁ and Ξ₂ only.
- **(b)** D7's defect form puts the true lower Ξ_j, with tangential derivatives, into 𝔉_k. (7.2) bounds only
  sup|Ξ_j − Ξ̃_j|, so the error has to be propagated on the x-differentiated system. Along ∂_v that system is
  lower-triangular in x-order.
- **(c)** ξ′ is an RK4 approximant with no enclosure, as in WP-DN1. Its effect is about 1e-55 (estimated).
- **(d)** (derived, unchecked) The linear 𝔞_k is a scalar multiple of the identity and the same for every k.

## 10. What is left open

Everything after the development slice:
- the operator checks;
- the hierarchy solve;
- all coefficients and bounds;
- the defects;
- the comparison with the demands;
- every selftest;
- the K = 11 node;
- md5 binding of outputs (none exist).

Files and md5s are listed in `S/wpdn3/code.md5`.
