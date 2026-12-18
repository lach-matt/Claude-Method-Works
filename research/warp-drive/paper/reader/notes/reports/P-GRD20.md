# P-GRD20: writer's report (sec:tl5-hfj; the forms of the leaves along the curves, and the parts with |Ψ|² of both densities)

Writer's report. All three levers end in proved text, drafted at both levels (N = 4 and N ≥ 6):
- **Lever 1 holds and pays.** The forms of the leaves may vary along the curves, at the cost 2rℓ_γ. It pays through the
  weight it puts along the curves, not through the condition factor.
- **Lever 2, as named, does not reach S_F.** P-GRD19's route A in (c) and its route B in [𝔨₂]_t act only in S_M. The
  same mechanism at the conversion into the bulk densities does lower S_F's products, by 0.4–1.2 decades in the
  factor, and it is drafted.
- **Lever 3 (optional) holds.** It is drafted, and it pays nothing at present.

**File:** research/warp-drive/paper/reader/proofs/P-GRD20.md, md5 51a10cd50d832faee8614af74dc7defd, 498 lines, copied
once.
- Base: HEAD 8d202f97, chapter md5 d3990676, 8903 lines.
- Layout: chapter text 1–258 (12 labels), Placement 260–283, Comparison 285–481, crosswalk rows 483–498.
- Assembled numbering:
  - Section 57.35;
  - Lemmas 57.275 (lem:tl5-hfj-forms), 57.276 (lem:tl5-hfj-face) and 57.277 (lem:tl5-hfj-conv);
  - Definition 57.278;
  - Theorems 57.279 (thm:tl5-hfj4, N = 4) and 57.280 (thm:tl5-hfj, N ≥ 6);
  - Remark 57.281;
  - displays (57.197)–(57.200).
- Merged, the chapter has 9163 lines, and the section is 87:8906–9163.
- **Index letter j, label prefix tl5-hfj.**
  - Taken as section letters: none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a. In use as constant
    indices: l, h, ♯. Of the Latin letters, only b, i, j, m and o are free as section letters.
  - b is the word length in lem:tl5-hfa-c1. i and o are the indices of e_i, e_o, 𝔣₂^i and 𝔣₂^o, which this section uses.
    m would give 𝔐_m^(m).
  - j is no index of constants in 87 (checked by grep): C₁^j, C_S^j, 𝔨₂^j, 𝔐_j, η_j, Y_j, S_F^j and 𝔯^j occur nowhere.
  - Near-clashes a reader may flag: A_j and B_j, sums in one proof at 87:5699; the order index of k₁^(j,·,r); the spin j
    of the leaf lemmas.
  - The new free share is 𝔫. It occurs in 87 only as 𝔫_Φ, at 87:6047–6056. θ was avoided, as ν = μ^θ at level four.
  - Renamed while drafting:
    - A_o, A_i became 𝔨_o, 𝔨_i, because A_i is the fields of lem:tl5-hfa-c1 (a);
    - a proof-local P was dropped, because P is a metric function.
  - 𝔨_o, 𝔨_i, P_o, P_i, 𝔣^o, 𝔣^i and ℓ_γ occur nowhere in 87.
- **Drafts** in scratchpad/reader/pgrd20/:
  - src.md (src_v1.md is the two-change first version) and chapter.md;
  - comp.md, scope.md, numbers.md, mains.txt, rest_template.md, rest.md and ptr.txt;
  - tools/ (adapted, plus mkrest.py);
  - orig/ and tree/;
  - NOTES.md.
- **Spot checks** in scratchpad/p20n/:
  - diag.py, built from G0t's head and middle with blk_diag.py; its output is in p20_*.json and d_*.log;
  - levelW.py, a patched copy of G0u's program built by mk.py, with the switches P20TIP, P20L, P20CONV and P20K0;
  - runW.sh, sched.sh, the chain scripts, the queues q1–q3, and summ20.py;
  - the records levelV_*_w*.json and the logs r_*.log.

  No handoff note was needed.

## 1. What each lever became

**Lever 1, the per-leaf condition factor: proved and drafted, and it pays.**
- **Where the factor enters.** h₀ = α²du² + β²dv² + ρ²γ₀ has numbers fixed per face (87:5818–5820). In the proof of
  lem:tl5-hfe-face (a) the factor comes in at three places:
  - |A(p)| ≤ 𝔴₀(p)^r|A(p)|₀ on the leaf of p (87:7312);
  - |·|₀ ≤ 𝔳₀^r|·| at the face points (87:7323);
  - g_J(1/2) ≤ sup_(S_a)𝔳₀^(2r)… (87:7319–7320).

  The constancy of h₀ is used once, in ℒ_(∂_γ)h₀ = 0 (87:7316). lem:tl5-hfa-face (a), (b) use the same three
  (87:8639–8649). In the constants the factor appears as:
  - 𝔴₀(p)⁶ sup 𝔳₀⁶ in C₁^a and C_(1,ϱ)^a (87:8664–8667);
  - 𝔴₀(p)⁴ sup 𝔳₀⁴ in C_S^a, C_S^(f,a) and C_S^(h,a) (87:8740–8746);
  - 𝔴₀(p)^(2r) sup_(S_a)𝔳₀^(2r) in the parts with η₀ (87:6671, 87:7707).
- **The route** holds, with three refinements of P-GRD19's sketch.
  - **The cost.** Take the frame V = (∂_u, ∂_v, X₁, X₂, X₃) commuting with ∂_γ and e_k = V_k/c_k. Then (d/dv)|B|₀² =
    2⟨B, ℒ_(∂_γ)B⟩₀ − 2Σ_k(Σ_i c′/c)B(e_k)² ≤ 2|B|₀|ℒ_(∂_γ)B|₀ + 2rℓ_γ|B|₀², with ℓ_γ := max(0, −α′/α, −β′/β, −ρ′/ρ).
    Only a form that decreases towards p costs.
  - **The Sobolev step.** It does not change. The leaf inequality is applied once, on the leaf of p, with that leaf's
    numbers.
  - **The regularity.** α, β and ρ must be C¹ in v. Continuity is essential: a jump in the form would bring back a
    condition factor.

  The constants are those of eq:tl5-hfa-c1 and eq:tl5-hfa-cs with the following changes:
  - 𝔴₀(p) is formed with the form of the leaf of p, and 𝔳₀ at each point with the form of that point's leaf;
  - 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ replace 𝔲₁^a and 𝔲₀^a.

  Each face carries two families, one for the steps of first order and one for those of zeroth order, because each
  step, with its parts with ϱ and η₀, is one application of the inequality. A reader evaluates the factor from the data
  and the chosen α, β and ρ, as with the face factor now. Constant forms give back sec:tl5-hfa exactly.
- **What it can reach.**
  - **The bound.** The face contains the leaf of p and ℓ_γ ≥ 0, so no family gives a constant below the supremum over
    the leaf of p alone, taken with that leaf's form (proved; stated in rem:tl5-hfj-what).
  - **Why G0u's price is not a bound.** G0t's per-point record takes forms that vary over S³ along a leaf. Those are not
    forms of lem:tl5-hft-leaf, whose proof needs SO(4) to preserve h₀ (87:5785–5786). So G0u's price is not a bound for
    this route, in either direction.
  - **The condition factor alone does not move** (computed). When each face is replaced by its last leaf, with the form
    searched again, the fall is:
    - 0.000 at the 5–75 % quantiles of the points in all four cases;
    - 0.000 at 95 % in three cases, and 0.012 at seed 1 D*;
    - 0.000 for the supremum over the points.
  - **The weight along the curves is what pays.** With λ(v)²h₀, λ = e^(L(v_p−v)/6), the face suprema are localised near
    the leaf of p.
- **What would be needed for the per-point factor:** a leaf inequality for forms that vary over S³. Not attempted.

**Lever 2, S_F at level four.**
- **The routes as named do not hold for S_F.**
  - P-GRD19's route A in lem:tl5-hfe-face (c) (87:7303–7305) acts through 𝔜^l_(1,t) (87:7408), and so in S_M^u and
    𝔯_M^u (87:6980–6983).
  - Its route B in the other uses of 𝔨₂ acts in [𝔨₂]_t of S_M^u, 𝔯_M^u and ε_M^u, and in 𝔍_g ≤ [𝔨₂]_t^½Y_s (87:5709,
    87:7053).
  - Neither enters S_F, 𝔎 or 𝔎^D. They would pay only if S_M bound, and S_M lies 1.09–1.88 decades below S_F (G0q).
- **What holds instead (proved, drafted):** route B's mechanism at the conversion in lem:tl5-hfv-conv (87:6178–6191).
  - There, 2Ω̂²𝒥_g² ≤ (1/z̲ + 1/c)e_o + e_i (87:6187, from 87:5330). |Ψ|² is bounded through e_o alone, and its constant
    is added to that of the derivatives.
  - e_i holds 2Ω̂²z|Ψ|² as well (87:3707–3711), and that part has been unused since 87:4493.
  - lem:tl5-hfj-conv: for a share 𝔫 ∈ [0, 1], 2Ω̂²𝒥_g² ≤ max(1/c, 𝔫/z̲)e_o + max(1, (1 − 𝔫)/z)e_i. The Cauchy–Schwarz
    inequality then gives 𝔣^o and 𝔣^i, which are taken where both are at most the old factors.
  - At 𝔫 = 0 (computed): the old case c/z̲² + 1/z̲ ≤ 2 holds at no point, so the old factor is 𝔣₂ everywhere. The new
    pair is lower in both entries at every point in all four cases.

    | fall of the factor, in decades | D_A | D* |
    |---|---|---|
    | 𝔣^o against 𝔣₂ | 0.38–1.20 (median 0.94) | 0.06–1.26 (median 0.48) |
    | 𝔣^i against 𝔣₂ | 0.58–0.85 (median 0.74) | 0.64–1.09 (median 0.90) |
- **𝔎's leader C_P^v𝔨_B.**
  - C_P^v falls with 𝔨_rec, through lever 1.
  - 𝔨_B = max(𝔷, 𝔤₁) (87:5594, 87:6217) bounds an energy factor by 𝒥_g. It is not a density constant, so route B does
    not reach it.
  - What would be needed: the monomials of 𝔎^D split by whether their energy factor is differentiated. Not attempted.

**Lever 3, C_P⁰ (optional): proved and drafted; pays 0.000 now.**
- The face density holds 2Ω̂²(z̲ + κ′z)|Ψ|², and lem:tl5-hfa-face (c) drops κ′z (87:8656).
- With 𝔨₀^j = 1/(2Ω̂²(z̲ + κ′z)) and 𝔨₂^j = max(𝔨₀^j, 𝔨₂′), both ways of C_S^(f,·) and C_S^(h,·) fall, and so do the
  𝒥_g terms of C₁. The cost is nothing.
- In the runs the target does not move: C_P⁰ binds nowhere, and the 𝒥_g terms of C₁ are negligible.

**The other open items of P-GRD19 stay open:** the direction-resolved first-order step, an ℓ² bound over the words,
and the diagonal entries in the recovery. No route was found on the way.

**What was proved (the chapter text):**
- **lem:tl5-hfj-forms** (a), (b): the transport with α(v), β(v), ρ(v) along the curves, at the cost 2rℓ_γ, for every
  rank and for symmetric 2-tensors.
- **lem:tl5-hfj-face:**
  - (a) the whole part with |Ψ|² of the face density;
  - (b) the steps of zeroth and first order with two families per face, with 𝔨₀^j and 𝔨₂^j, and their comparison at
    constant forms.
- **lem:tl5-hfj-conv:** the conversion, for every 𝔫.
- **def:tl5-hfj-constants**, **thm:tl5-hfj4** (N = 4, route (𝔰)) and **thm:tl5-hfj** (N ≥ 6, either route).

## 2. Containment, checks, crosswalk

**Labels (12):** sec:tl5-hfj, lem:tl5-hfj-forms, lem:tl5-hfj-face, lem:tl5-hfj-conv, eq:tl5-hfj-conv,
def:tl5-hfj-constants, eq:tl5-hfj-constants, thm:tl5-hfj4, eq:tl5-hfj-closing4, thm:tl5-hfj, eq:tl5-hfj-closing,
rem:tl5-hfj-what.

**Containment.** The old choice is constant leaf forms along each curve, with the same υ, 𝔲₀ and 𝔲₁, and any 𝔫.
- **The forms.** ℓ_γ = 0, so lem:tl5-hfj-forms is lem:tl5-hfa-face (a), (b) exactly, C_(1,ϱ)^j = C_(1,ϱ)^a, and the
  parts with η₀ are unchanged.
- **Every other replaced number is at most its index-a counterpart:**
  - 𝔨₀^j ≤ 𝔨₀ and 𝔨₂^j ≤ 𝔨₂^a, and the integrands are monotone in them;
  - 𝔣₂^(o,j) ≤ 𝔣₂^o and 𝔣₂^(i,j) ≤ 𝔣₂^i by construction, for every 𝔫.
- **Consequences:**
  - C₁^j(𝔚) ≤ C₁^a(𝔚), C₁^(υ,j)(ΓB) ≤ C₁^(υ,a)(ΓB), C_S^(f,j) ≤ C_S^(f,a), C_S^(h,j) ≤ C_S^(h,a), C_P^(0,j) ≤ C_P^(0,a),
    S_F^j ≤ S_F^a and 𝔯^j ≤ 𝔯^a;
  - ε^j = ε^a;
  - η_j ≥ η_a, A_j ≤ A_a, B_j ≤ B_a, Y_j ≤ Y_a and 𝔰_*^j ≤ 𝔰_*^a.
- **So the hypotheses carry over:** those of thm:tl5-hfa4 and thm:tl5-hfa imply those of thm:tl5-hfj4 and thm:tl5-hfj
  (the last claims of the theorems).
- **Not equality.** The face change takes no choice and lowers 𝔨₀ wherever κ′z > 0, so at the old choice the theorems
  contain the old ones by inequality.
- **Nothing earlier changes.** No earlier text is edited, so the present closing conditions stay valid.
- **Both levels are kept,** with the routes and υ ranges of sec:tl5-hfa.

**Checks** (fresh scratch tree from 8d202f97, section merged):
- `lint.py --chapters`: 62 files, 5394 labels, 0 hits.
- `assemble.py --check`: 0 problems.
- In-memory check: `[] 0`.
- Numbering: 0 of the 5382 existing numbers change; 12 are added.
- Lines:
  - chapter text at most 120 characters, also with every label resolved;
  - the notes at most 121, apart from the crosswalk rows;
  - no wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|";
  - no file or program names in the chapter text.
- Pointer line: 118 characters, 113 resolved:

  "[[sec:tl5-hfj]] varies the forms of the leaves and takes |Ψ|² from both densities ([[thm:tl5-hfj4]],
  [[thm:tl5-hfj]])."

  Resolved: "Section 57.35 varies the forms of the leaves and takes |Ψ|² from both densities (Theorem 57.279, Theorem
  57.280)."
- The merged lines 8906–9163 equal P:1–258 byte for byte, and lines 1–8903 of the chapter are unchanged.
- Crosswalk: 12 rows, ASCII, 4 tab-separated columns, each at its label's line.

**Crosswalk rows** (P-GRD20.md@PENDING:<line>):

| label | line |
|---|---|
| sec:tl5-hfj | 1 |
| lem:tl5-hfj-forms | 30 |
| lem:tl5-hfj-face | 68 |
| lem:tl5-hfj-conv | 117 |
| eq:tl5-hfj-conv | 127 |
| def:tl5-hfj-constants | 144 |
| eq:tl5-hfj-constants | 162 |
| thm:tl5-hfj4 | 164 |
| eq:tl5-hfj-closing4 | 170 |
| thm:tl5-hfj | 204 |
| eq:tl5-hfj-closing | 211 |
| rem:tl5-hfj-what | 235 |

## 3. Gains

**How they were computed** (my runs, computed):
- a patched copy of G0u's program, with both P-GRD19 routes and G0u's rebalanced weights on;
- nice 19, one job at a time;
- three- or four-value μ grids around each G0u optimum;
- switched off, it reproduces G0u's targets to the last digit: −28.203 / −26.186 / −36.972 / −32.735 at level six and
  −21.372 / −20.339 / −28.293 / −25.457 at level four;
- forms: G0u's forms times λ(v)², λ = e^(L(v_p−v)/6), on the first-order faces only, with L = 30 on every face; the
  zeroth-order steps keep constant forms;
- 𝔫 = 0.

**Assumption: every supremum at one point.** The figures are gains of these runs at the parameters named. They are not
bounds on what other choices of L, 𝔫, the weights and the forms give, and those choices may add to them.

**The one upper figure, for the forms.** It replaces every face by the leaf of p, searches the form again and sets
ℓ_γ = 0, which no family passes. At seed 1 D_A it is +0.197 at level six and +0.185 at level four. The family reaches:
- +0.196 at L = 30 and +0.192 at L = 100, at level six;
- the cost is L against 𝔲₁, whose median is 1,064 and least value 708 at the operative μ.

**Through the theorems, all three changes:**

| | seed 1, D_A | seed 2, D_A | seed 1, D* | seed 2, D* |
|---|---|---|---|---|
| **level six**, target | −28.007 | −25.766 | −36.849 | −32.346 |
| gain | **+0.196** | **+0.421** | **+0.122** | **+0.390** |
| **level four**, target | −20.967 | −19.768 | −28.165 | −25.012 |
| gain | **+0.405** | **+0.571** | **+0.128** | **+0.445** |

**Level six.**
- The forms give everything. At seed 1 and seed 2 D_A, L30 alone gives the same gain as all three changes, +0.196 and
  +0.421.
- The conversion and the face density give 0.000: the closing is 3 decades away, even though S_F falls by 0.66.
- Afterwards 𝔰_* binds in all four cases, with the closing 3.85 / 3.07 / 5.93 / 5.34 away.
- The entry still leads. C_P⁰ is now next to it, 0.233 / 0.194 / 0.358 / 0.386 below; C₁ was next before, 0.285 /
  0.275 / 0.382 / 0.367 below.
- The optimum is G0u's in all four cases.

**Level four, the parts at seed 1 D_A / seed 2 D_A:**
- conversion alone: +0.210 / +0.314;
- forms alone: +0.118 / +0.232, after which C_P⁰ comes to lead;
- together: +0.405 / +0.571, more than the sum of the parts;
- the face density adds 0.000.

**Level four, afterwards:**
- 𝔰_* binds at seed 1 D_A, with the closing 0.07 away;
- the closing binds at seed 2 D_A, with 𝔰_* 0.14 away;
- 𝔰_* binds at seed 1 D*, with the closing 0.85 away;
- 𝔰_* binds at seed 2 D*, with the closing 0.37 away. There the bound on ϱ, −25.012, now sets the target, f being
  −24.954.

  C_P⁰ is next to the entry, or leads it, in all four cases.

**Compared with G0u §G0u.4** (record): the per-leaf condition factor was priced at +0.13–0.21 at the medians; S_F ÷ 2
at +0.201 / +0.248 / 0.000 / +0.003; and C₁^(υ,a) ÷ 2 with S_F ÷ 2 at +0.361 / +0.436 / +0.286 / +0.297.

## 4. What is left open

- **The forms.**
  - L per face or per point; here one L serves every face.
  - The searches for the forms are not re-targeted to the weighted integrands.
  - Zeroth-order forms. Their weight 𝔲₀ is of order one, so the cost 4ℓ_γ comes at once, and C_S's suprema already sit
    at the leaf of p (median fall 0.004–0.013).
  - The per-point factor would need a leaf inequality for forms that vary over S³.
- **𝔫.** Only 𝔫 = 0 was run. 𝔫 = z̲/c keeps 𝔨_o and lowers 𝔨_i; it was not run.
- **𝔨_B.** The split of 𝔎^D by the kind of energy factor.
- **The products with no factor at a point (S_M):** P-GRD19's routes A and B there. They lead nowhere at present.
- **P-GRD19's three other items.**
- **For the evaluator:**
  - measure with L per face, 𝔫 per point and 𝔲₁ rebalanced for the cost;
  - check that at L = 0 every new constant is at most G0u's. In my runs at L = 0 (seed 1 D_A at both levels, seed 2 D_A
    at level four) no target is worse.
- **What binds next:** at level four, C_P⁰ and the closing.

No repository file other than proofs/P-GRD20.md was written, and nothing was committed. Only my own jobs, under
scratchpad/p20n/, were started, all at nice 19 and one at a time. No job was killed. I stopped one of my own background
wait loops after the queues had finished; it only slept and polled a file. scratchpad/bsolv/ (PID 15912) was not
touched.
