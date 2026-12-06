## 6. What is left for the proved letters

The machinery is complete for S_F, S_M, 𝔯 (𝔯_w and 𝔯_M), ε (the two S-norms) and ε_M in the sense that it takes any
provider of the interface of §2.4 and returns outward-rounded upper bounds of the text's τ-slab integrals of what it is
given, labelled by the weakest input. What it is given here is a FLOAT stub. What a proved run still needs:

1. **A provider of enclosures over cells for every point function of the table in §2.4**, each an upper bound of the
   text's quantity on the cell's part of D^κ times the whole leaf: 𝔞_o, 𝔞_i (through C_P^♮ and 𝔎^ℵ), the ϱ- and η₀-parts
   of 𝔟_o, 𝔟_i, the S_M brackets' point functions (𝔳₀, 𝔴₀ fixed per face, R, Ω̂, c, the 𝔨's, ϖ₁, ϖ₂, the 𝔩's, 𝔨_dir^Λ,
   |D̂∂_γ|, |∂_γ|, 𝔨_γ), k₂^z, s_N[2R̂ic] and the ϱ part of ε, and the leaf measure. Where a letter is proved as a
   supremum over a face rather than a point function, it enters as a point function constant on the cells of that face
   and the incidence does the rest. The `corners` method may return the Ball mids. `cell` may return its enclosures
   per leaf piece, shape (n, m), for m pieces covering the leaf; the machinery then forms every bracket per piece and
   maximises afterwards (§2.4). For brackets of several factors that is worth having: taking each factor's range over
   the whole leaf cost 3 % on the S_M option brackets of the stub. One such source already exists:
   PORT-B's `S/portb/pi2_s{1,2}_{A,S}.npz` hold outward enclosures `Ddg_lo`, `Ddg_up` of |D̂∂_γ| and `kap0_up` of ϰ₀
   per box: 18,220 three-dimensional boxes at (2, D_A), in PORT-B's own coordinates, each normalised to [−1, 1].
   A provider that maps a slab cell to the boxes it meets and takes their maximum would supply `D`, and ϰ₀ inside
   𝔣₀ and 𝔣₁, with no change to the machinery. That coordinate map is the remaining work, not the machinery.
2. **Proved couplings** as scalars: 𝔠^Mq₁, 𝔠^Mq₂ (here cMq·q from the evaluator), C_(E,3), C_(E,4) (here read off the
   evaluator's FQ/F4 ratios, spread ≤ 10⁻¹⁵), 𝔗(𝔶), μ/ν, 𝔵^z, ϱ, η₀, the levels of t = q₃𝔗 the evaluator picks for
   C_(P,ϱ)^p (it rounds the level up to the next of 57 values) and the η₀ factor t0b.
3. **The rates as PLRates with proved nodes** (here the evaluator's rates on its u and v nodes). Nothing else about
   them is needed; their nonnegativity is used for e^(−φ) in the S-norm and is checked at load.
4. **Three readings the stub makes that a proved provider must make explicitly or replace:**
   (a) (∂_γ¹)² in 𝔜′_(o,t) is bounded by |∂_γ|² (as the evaluator does);
   (b) the leaf measure dμ is bounded by 2π² max_x R³ per cell (the evaluator's `Ro`), and the leaf supremum by the
       maximum over 15 x nodes (the stub's piecewise-linear reading in x); a proved provider bounds the leaf;
   (c) the strip of D_A between the grid's last node u = −2.0228 and u* = −2 (and the analogous gap in D* if any, §4.4)
       is covered by the provider's clamped value; a proved provider covers it by its own enclosure.
5. **𝔲_M per slab.** def:tl5-hfe-constants asks 𝔲_M to be a positive continuous function on D̄ (10253–10260); a value
   fixed per τ₁-slab is not continuous across slab ends. The bound is still reachable: take 𝔲_M continuous, equal to the
   slab's value except on windows of width δ at the slab ends, where it moves monotonically between the two values; there
   𝔱_(3,0)(t; 𝔲) = [𝔳₀⁶R⁻³(𝔲 + 18𝔲⁻¹|D̂∂_γ|²)]_t is convex in 𝔲 and 𝔱_(3,1) decreasing, so on a window the ∘ bracket is
   at most the larger of its values at the two neighbouring 𝔲_M's, and the excess over the slab sum is at most
   (number of slab ends) × δ × (largest integrand), which → 0. The closing inequality is strict, so this suffices; but
   it is a step the text does not state, and the evaluator's per-row choice of 𝔲_M has the same character. Options in
   U_Ω need no continuity (assigned on Borel sets, 11236–11238).
6. **Measurability of the brackets in t** (§1.4): not stated in the text; the slab bounds sidestep it for the bound, not
   for the text's own integral.

Nothing in `slabg.py`, `integrals.py` or the selftests changes when a Ball provider replaces `GridFloatProvider`; the
validation script is the only place that knows the stub.

7. **𝔯 (𝔯_w, 𝔯_M), ε and ε_M are built and selftested, but not validated against the evaluator.** The selftests check
   the S-norms of ε against closed forms (§3); `integrals.r_w`, `integrals.r_M` (which also returns ε_M) and
   `validate_r.py` exist, and `ev/chainE.sh` would produce the dumps they need (`ev/levelM_sg2.py`, a second patch of
   the evaluator copy that also writes the 𝔟, ϱ, η₀ and ε arrays). They were not run: the brief puts S_F and S_M with
   their validation first, and S_M's validation took the time (§5). That is the first thing to run next, about 25
   minutes for the dumps and a few minutes per case at K = 50.
