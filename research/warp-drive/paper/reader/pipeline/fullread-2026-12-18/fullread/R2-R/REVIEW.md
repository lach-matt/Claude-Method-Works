# R2-R — second reading, batch R

## RR43 (Ch 50, chapters/80-two-dusts.md): CONFIRMED WITH CHANGES

- RR43-M1 (M): CONFIRMED. The grade, the counterexample and the threshold N ≥ 2 all stand. One further site needs the
  same change: the n-phase theorem at 82-vlasov.md:1304 (own finding R2-1 below, patched).
- RR43-m1 (m): CONFIRMED. The patch is modified: the substitute now covers every metric within ε1 of g0, not g_λ alone.
- Own findings: one M (R2-1) and two n (R2-2, R2-3). Each has a patch in patches.final.json.

Header

- Paper: /home/user/Claude-Method-Works/research/warp-drive/paper/reader/ (P). Files read, with their md5 at reading
  (each is identical to the referee's version):
  - 80-two-dusts.md e5151c0c…: lines 1–130, 130–760, 760–890, 1055–1175 and 1180–1376.
  - 82-vlasov.md c37740b8…: lines 375–520, 1180–1345, 1400–1490 and 2040–2100.
  - 02-setting.md 4329a7b1…: §gauge, §profiles, lem:eigen, §waves, lem:mean-leading and prop:limit.
  - 08-horizon-mass.md 9699c1e5…: lem:sphere-two-scale and the proof of prop:mean-mass.
  - 00-front.md 8f5404b6…: the abstract.
  - 01-introduction.md 4e6e0481…: lines 60–70 and 185–200.
  - 90-scope.md 6c2ae858…: lines 180–215.
  - 03-theorems.md 96b8f150…: lines 365–395.
  - Grep sweeps over every chapter for thm:two-dust-approximant, def:two-dust-approximant, thm:vlasov-n-approximant,
    "every N", "N ≥ 1", "two-phase" and "every order".
- Referee's files: FINDINGS.md ff9568bc, patches.json b1058b09, checks c4 and c5 (read and run).
- Start Fri Dec 18 07:20:37 UTC 2026; review written after 07:42:34 UTC (date -u).
- Tools: Python 3.13.18 with sympy 1.14.0 (exact symbolic algebra), all jobs run at nice 19. P/assemble.py --check and
  P/lint.py --chapters were run on temporary copies under R2-R/, never on P.

### RR43-M1 — thm:two-dust-approximant is false at N = 1: CONFIRMED (M)

**The statement and the mechanism.** 80-two-dusts.md:747 says "For every N ≥ 1". The definition is at 546–553.

- (E2₂) at 552 asks that the λ⁰ coefficient R^(0) of the two-scale expansion of Ric^H(g_app) vanish identically.
- At N = 1, g_app = g0 + λ[g1]. By (E1₂) (550–551) and by the theorem (751), g1 = m1 + W_in(θ1 + φ_1^in)
  + W_out(θ2 + φ_1^out) carries no mixed harmonic.
- A profile λ^j g_j first meets Ric^H at order λ^(j−2) (lem:two-dust-nonresonance, 617–628). So R^(0) depends on g1
  and on the mixed part of g2 only; the pure part of g2 meets g0⁻¹(dϕ_𝔨, dϕ_𝔨) = 0.
- The mixed part of R^(0) at N = 1 is therefore R^(0)_× of lem:two-dust-stage-zero (b) (559–561), at the shifted
  phases, with q = 0.
- The terms from m1 and from dφ_1 are pure harmonics; for example ½ m1(ℓ_𝔨, ℓ_𝔨) F_𝔨² W_𝔨 and 2 ℓ_𝔨·dφ_1^𝔨 F_𝔨² W_𝔨.

So (E2₂) holds at N = 1 exactly when R^(0)_× ≡ 0 on Ω₂ × T².

**Where the proof breaks.** At N = 1 the step "the coefficient of λ⁰ of R[G(·, · + Φ)] is R^(0) of g_app" (762–764)
is false. The dropped remainder changes Ric^H by O(λ^(N−1)) = O(1) (762), and it contains λ²[q].

**Independent verification.** I did not rerun the referee's route; my check is R2-R/checks/r2_m1_mixed_r0.py
(md5 030bbc46…, output in r2_m1_mixed_r0.out).

- It computes the full reduced tensor Ric^H = Ric − ½(g_mρ ∂_n D^ρ + g_nρ ∂_m D^ρ), gauge term included, in every
  component, not only the angular trace.
- The bilinear λ⁰ terms carry one phase derivative on each wave, or two on one wave and none on the other. They are
  therefore algebraic in (W, FW, F²W), with coefficients built from the values of g0, dv and du at the point. Terms
  with Γ[g0] or with an X-derivative of a wave are O(λ).
- So the model −2s du dv + Σ_k (1 + λ a_k(v/λ) + λ b_k(u/λ)) dy_k², with g0 flat, gives the exact bilinear λ⁰ part.
- Both waves are diagonal in the orthonormal frame (dϑ, c dφ1, s dφ2), by eq:waves at 02-setting.md:433–434.

Results:

- **Control:** R^(−1) = 0 for traceless waves.
- **Control:** the in-in mean equals −¼⟨|F1W|²⟩ dv⊗dv (Isaacson, lem:mean-leading), and every other mean
  component is 0.
- **Cross-check of the paper's identity:** the angular trace of the mixed part equals g0^(uv) F1F2⟨W_in, W_out⟩.
  This is eq:two-dust-trace-mixed (80-two-dusts.md:1255) with q = 0; the residual is 0.
- **Generic waves:** the mixed part is uv: −¼ Σ_k F1a_k F2b_k, together with nonzero angular components.
- **The waves of the chapter:** uv is −(A1A2/12)(−c⁴ sin(θ1+θ2) + 2c⁴ cos(θ1−θ2) + c² sin(θ1+θ2)
  − 4c² cos θ1 cos θ2 + 2 cos θ1 cos θ2), c² = cos²ϑ. Its value is −0.0732 at A1 = A2 = s = 1, c² = 1/3,
  θ1 = 0.3, θ2 = 0.7. The three angular components are nonzero as well.
- **Agreement with c4:** the uv bracket equals the referee's F1F2⟨W_in, W_out⟩ written in sin ϑ. Both give
  0.8788 at that point.

R^(0)_× is proportional to A env(v) · A₂ env₂(u). It is therefore nonzero wherever both envelopes are.

**The crossing lies in Ω₂ (my argument, not the referee's).** Take env > 0 on (v_start, v_end) and env₂ > 0 on
(u1, u2); this is admissible data.

- Consider the corner p = (u1, v_start) of Q×. On 𝒞_in at u = u1 the cone is untrapped, r² > μ0 + E₂ (def at
  50–51). For v ≤ v_start, along u = u1 the background is Tangherlini of mass μ0 + E₂ (prop:two-dust-background (a)).
  So R(p) > √(μ0 + E₂) ≥ r_q(μ0 + E₂), since r_q(μ)⁴ = √72 μ l5² ≤ μ0 μ ≤ μ².
- p lies to the future of Σ_τ0, which u = u1 meets at R = r2 with v = τ0 + r2 < v_start. So p is an interior point of
  D_T ∩ {τ > τ0}, which is contained in Ω₂ (lem:two-dust-domain (f), 384).
- Points of the open diamond near p have env·env₂ ≠ 0, so (E2₂) fails there.

**Grade.** M stands: the theorem statement is false for one value of its parameter. Nothing downstream breaks; every
use takes N ≥ 9.

**Threshold N ≥ 2.** I re-ran the proof at N = 2. g_app = g0 + λ[g1] + λ²[g2]. After the Taylor rewrite, the mixed
part of g2 is ĝ_2's (q) at the shifted phases; the other parts of g2 (m2, φ_2 F W) are pure. The dropped terms are
O(λ³) and change Ric^H by O(λ^(N−1)) = O(λ). So R^(0)(g_app) = ℛ^(0)(shifted) = 0, using e_1 = 0 from stage 1.
(E1₂) and (E3) with K = 1 are as written. N ≥ 2 is exact.

**Consistency.** The uniform section already uses g2 ("g1, g2 the first two profiles of g_app", 777; Y_𝔨 at 774).

**The repair** "N ≥ 1" → "N ≥ 2" at 747 is right and kept. I add R2-2 (n), which writes into the proof where N ≥ 2
enters.

**Every restatement, citation or paraphrase, and whether it needs the change:**

- 80-two-dusts.md:
  - 77 (item 2 of thm:two-dusts): N = K + 3 ≥ 9. No change.
  - 100: the conjunction, no N. No change.
  - 546 (def:two-dust-approximant, "Let N ≥ 1"): a definition, not false. No change.
  - 768 ("[[thm:approximant]] is the case W_out = 0"): still true as a specialisation. thm:approximant itself also
    holds at N = 1, because one phase gives no mixed harmonics. No change.
  - 824 and 879 ((L4) and its proof, "for the approximant of …"): structural, no N. No change.
  - 1055 (thm:two-dust-data): N := K + 3. No change.
  - 1091 (lem:two-dust-stage-data (b), "For every N there are stage data for …"): stage data exist for every N, and at
    N = 1 the hierarchy induction (m = 0, …, N − 2) is empty and harmless. No change needed. "N ≥ 2" is optional, for
    uniformity only.
  - 1304 (lem:two-dust-quarter-turn (d)): no N. No change.
  - 1350 (proof of thm:two-dusts): N = K + 3. No change.
- 82-vlasov.md:
  - 1304 (thm:vlasov-n-approximant, "for every N ≥ 1"): **needs the same change** (R2-1 below).
  - 1335 (its proof, "The assembly is that of [[thm:two-dust-approximant]]"): no change once 1304 reads N ≥ 2.
  - 1407 (thm:vlasov-n-data): N := K + 10. No change.
  - 1481 (two-scale versus fixed-phase forms, "as in the proof of …"): a claim at N = K + 10, not about "every N". No
    change.
  - 2048, 2072 and 2096: inherit the n-phase theorem, no own N. No change.
- Front matter and other chapters:
  - 00-front.md abstract: "approximate solution of every order" (line 19) is the one-phase theorem, true for N ≥ 1;
    "extends to two crossing null dusts" (line 31) states no N. No change.
  - Chapter 1 (01-introduction.md 61–67, 115, 131, 167, 192): one-phase "every order" or no N. No change.
  - 03-theorems.md 371–372: no N. No change.
  - 04-approximant.md 5, 76 and 466: one phase; R^(0) depends on g1 alone there. No change.
  - Chapter 58 (90-scope.md 188–210): no N. No change.
  - No other chapter states a multi-phase approximant "for every N" (grep over all 62 chapter files).

### RR43-m1 — the large-λ step of prop:two-dust-mean-mass: CONFIRMED (m); patch MODIFIED

**The finding.** 80-two-dusts.md:1344–1345 cites the "Larger λ" step of the proof of prop:mean-mass
(08-horizon-mass.md:395–404). That step gets spacelike spheres from lem:eigen (02-setting.md:326, least eigenvalue 1 of
g0 on ker dτ) and from ε1 < 3/5. Neither is established on Ω₂.

- In the chart (v, R), ker dτ has dv = dR. So g0 on ker dτ is G dR² + R² dΩ², with G = e^ψ(2 − e^ψ f)
  = 1 − (1 − e^ψ)² + e^(2ψ) μ/R².
- The chapter shows only G ≥ e^ψ (1073). The ε1 of lem:two-dust-domain (e) (380–383) is tied to s0, not to 3/5.

**G < 1 does occur for admissible data.** This argument is my addition; c5 shows only the algebra.

- On {u ≥ u2}, ψ depends on v alone, and e^ψ = dṽ/dv with ṽ the seed's advanced time (eq:two-dust-chart).
- For a thin packet crossing an ingoing ray at radius r_s, dṽ/dv = f_M(r_s)/f_μ0(r_s), M = μ0 + E₂. This tends to 0 as
  r_s ↓ √M, which is allowed, since the packet need only be untrapped with r1 > √μ0.
- So on Σ_τ0 just inside such a packet, G ≈ 2e^ψ < 1.

**Grade.** m stands. lem:two-dust-domain (e) gives what is needed: every symmetric g with |g − g0| ≤ ε1 on Ω₂ is
Lorentzian and keeps Σ_τ spacelike; each S_(v,R) lies in a Σ_τ. g_λ is within ε1 (proof of thm:two-dusts, 1355). The
rest of the cited argument carries over unchanged: continuity in (X, g, ∂g), −g(n⁺, n⁻) > 0, bounded R, and μ
bounded on Ω₂.

**The patch.** The referee's text makes the spheres spacelike "for g_λ" only. The cited argument also needs
spacelikeness at every point of its compact set {X ∈ Ω, |g − g0(X)| ≤ ε1, |∂g| ≤ C} (08-horizon-mass.md:400–402).
(e) gives that for every such g; for a pointwise value, use the constant perturbation g0 + (g − g0(X)). The final text
reads:

"… as in the proof of [[prop:mean-mass]], with [[lem:two-dust-domain]] (e) in place of [[lem:eigen]] and of ε1 < 3/5:
Σ_τ, and so each sphere in it, is spacelike for every symmetric g with |g − g0| ≤ ε1 on Ω₂, g_λ among them. ∎"

There are no other uses of lem:eigen, 3/5 or 2/5 in 80-, 81- or 82-.

### Own findings

- **R2-1 (M), 82-vlasov.md:1304.** thm:vlasov-n-approximant says "for every N ≥ 1". Its stage 0 removes R^(0)_× by the
  λ²-profile q (1325–1333), and its assembly is that of thm:two-dust-approximant (1335). So at N = 1, (E2₂) fails
  wherever two families overlap with F_A F_B ≠ 0. The families may overlap anywhere (1410), and (ii′) presupposes
  overlaps.
  - Evidence (check above, torus case): for torus-polarised waves (def:vlasov-wave, polarisation dφ1² − dφ2²), the
    mixed λ⁰ part of Ric^H(g0 + λW_A + λW_B) has uv component −2ξη sin θ1 sin θ2 ≠ 0.
  - Hand check: the same value follows from the exact torus metric, whose gauge field D vanishes at order λ⁰ in its
    mixed part and whose λ² term is torus-only. So its orbit block, −Σ_i ∂ψ_i∂ψ_i, carries the mixed term
    −2F_AF_B sin θ_A sin θ_B (du_A⊗du_B + du_B⊗du_A).
  - Repair: "N ≥ 1" → "N ≥ 2" (patch RR43-r2-1). All uses take N = K + 10. The old string does not overlap
    R2-B/combined.final.json (RR01-r2-2 at 82:1438) or RR46/patches.json (RR46-m1, m1b, n1–n4). RR45 has no
    patches.json. Units RR45 and RR46 should be told.
- **R2-2 (n), 80-two-dusts.md:762–764.** The proof does not show where N ≥ 2 is used. Patch RR43-r2-2 adds "the remainder
  changing Ric^H by O(λ^(N−1)) ⊂ O(λ) as N ≥ 2" to the (E2₂) sentence, re-wrapped so that no line starts with "=".
- **R2-3 (n).** The narrowness of the referee's m1 substitute; corrected as above.
- **Local look, nothing further.**
  - 727–767 (the remark on lem:linear-wave on Ω₂): v ≤ V + 1 + τ_end − τ0 < V1 and v0 < τ0 + a ≤ v are as stated.
  - 1324–1365: the supports used at 1337–1339 are proved in lem:two-dust-stage-data (b) (1152–1157), and the two-phase
    λ* comes from 1210.
  - The statements cited by both findings: lem:two-dust-stage-zero (a)–(f), lem:two-dust-nonresonance,
    lem:two-dust-stages, lem:two-dust-domain (e)–(f) and lem:two-dust-slice.

### The referee's checks

- **c4** (run, PASS, 0.70377). It tests ⟨W_TT^in, W_TT^out⟩ ≠ 0 under the chapter's own identity
  eq:two-dust-trace-mixed. It would catch a vanishing pairing, but not an error in that identity or a gauge
  contribution. It is therefore not independent evidence; my full Ric^H computation closes that gap.
- **c5** (run, PASS). The algebraic identity for G, and G ≥ e^ψ. It can fail (it asserts G < 1 at a sample), but the
  sample (e^ψ = 0.9, R = 10, μ = 1) is not shown to occur on Ω₂. The thin-packet argument above supplies that.
- I did not rerun c1–c3, which bear on no M or m finding.

### Patch tests (temporary copies only)

- R2-R/tmp-base (P unchanged): assemble.py --check gives labels 5511, problems 0; lint.py --chapters gives 62 files,
  0 hits.
- R2-R/tmp-RR43-final (the four patches of patches.final.json applied): labels 5511, problems 0; 62 files, 0 hits.
- Each old string occurs exactly once. The longest new line is 114 characters. The new text holds no file names and no
  code. The labels lem:sphere-two-scale, prop:mean-mass, lem:two-dust-domain and lem:eigen resolve.
- R2-R/tmp-RR43 holds an intermediate wording of RR43-r2-2 and is superseded.

### The final patch set (RR43/patches.final.json)

- RR43-M1: kept as is (80-two-dusts.md:747).
- RR43-r2-2: new (80-two-dusts.md:764).
- RR43-m1: modified (80-two-dusts.md:1345).
- RR43-r2-1: new, in 82-vlasov.md:1304.
