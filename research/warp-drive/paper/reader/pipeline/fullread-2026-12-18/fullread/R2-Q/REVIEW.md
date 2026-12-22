# R2-Q: second reading of RR33 (Ch 39, 47-s28-gluing.md; Ch 40, 48-s29-linear-stability.md)

| unit | verdict |
|---|---|
| RR33 | **CONFIRMED** (patches.final.json is the referee's patches.json, byte for byte) |

Sources read: P/chapters/47-s28-gluing.md (md5 ff27c9de…, as the referee read it) and 48-s29-linear-stability.md
(md5 30847a40…, unchanged). Referee files: RR33/FINDINGS.md (md5 7d6ab293…), RR33/patches.json (md5 ed194291…),
RR33/checks/. Start Fri Dec 18 07:20 UTC 2026; end Fri Dec 18 07:49 UTC 2026 (date -u).

The launch message asked for RR33-m1 to be tested, with every later use of its sign. It is the unit's only finding.
The referee graded M 0, m 1, n 0.

## RR33-m1 (m): the sign of the ADM momentum, and what follows from it. CONFIRMED, grade m right, patches kept

**The claim.** The edition defines K by eq:v-0-2, which is K = ∇n with n future directed (47-s28-gluing.md:52).
With this K the ADM momentum is +𝔔_(e_l)/16π. The edition prints −𝔔_(e_l)/16π at 47:148–149, and the reason it gives
belongs to the opposite convention for K.

### The sign, checked three ways independently of the referee

1. **A nonlinear computation at finite parameters.** The script is R2-Q/checks-RR33/boosted_flux.py; its output is in
   boosted_flux_out.txt.
   - Method:
     - The Kerr–Schild Myers–Perry metric is built numerically as the edition defines it (30-s11-myers-perry.md:655–660).
     - It is pulled back by 𝒫_p(y) = Λ_w y + (0, c), as in def:v-2-1.
     - K is taken from eq:v-0-2 with no linearisation. Derivatives are by complex step.
     - The flux 𝔟_X of lem:v-1-2 is integrated over S_R by a product Gauss rule on 𝕊³.
   - Results:
     - 𝔔_(e₀)/16π equals E cosh w, with E = 3πm/8, to six digits.
     - 𝔔_(e₁)/𝔔_(e₀) = −0.291301 at w₁ = 0.3 and +0.462095 at w₁ = −0.5, both at R = 120. The velocity of the hole is
       −tanh w₁ = −0.291313 and +0.462117.
     - For a general w, (𝔔_(e_l)/𝔔_(e₀))_l equals −(tanh|w|)w_l/|w| to 10⁻⁵.
     - Control: with K replaced by −K, every ratio changes sign. So the check can fail.
   - Since P/E is the velocity for a body of positive energy, the momentum is +𝔔_(e_l)/16π.
   - The same run gives:
     - 𝔔_(e′_l)/𝔔_(e₀) = −c_l exactly. The centre of mass is at −c, where the hole sits.
     - 𝔔_(e₁₂)/16π = −(πm/4)a at A = aW₁₂, for a = 0.2 and a = 0.4. This holds exactly, not only to first order.
2. **The edition's own conventions elsewhere.**
   - 83-localised-data.md:83–87 uses the same K, K(X, Y) = g(∇_X n, Y). It states ℳ_i = Ein(n, e_i) and that the (J, ρ)
     of thm:std-cd-constraints is (−2ℳ, ℋ).
   - At :6264–6267 it identifies data with T(n̂, ·) = −ϖa²ν^♭ as dust moving along +ν.
   - So the J of eq:v-0-1 is −2Ein(n, ·) = −16πT(n, ·), which is +16π times the momentum density. This is the
     referee's argument 1, and the edition already relies on it.
3. **Frame dragging.**
   - At A = aW₁₂ with a > 0, the shift of g^KS at x = (R, 0, 0, 0) has b₂ < 0 (boosted_flux_out.txt).
   - So g_(tψ) < 0, where ∂_ψ := x¹∂₂ − x²∂₁. As for Kerr, the hole therefore turns along +ψ, that is along −W₁₂x.
   - The flux gives c_J < 0, which says the same thing only if J = +16πj. With J = −16πj it would say the opposite.

**By hand.** I re-derived a₁₁ = −6π²m (47:250–265), a₂₂ = −6π²m (:244–249), c_E = 6π² (:239–242) and c_J = −4π²m (:267–278),
each against its displayed intermediate formula. I found no slip.

### Downstream uses, and the other places where the edition states these signs

I searched every chapter for: 𝔔; the labels prop:v-1-3, prop:v-2-3, cor:v-2-4, lem:v-1-2, eq:v-1-1, def:v-2-1 and
ch:s28; and the words momentum, angular momentum, centre of mass, ADM, 3πm/8, πm/4, rapidity and velocity.

- **Signs of physical momentum, angular momentum and centre of mass** for this construction are stated only at 47:149,
  :265, :278 and :292–293.
- **61-after-shell.md** names the charges without a sign:
  - :424: "(𝔔_(e₀), 𝔔_(e_l)), the energy and momentum";
  - :481 and :485: "carries no (angular) momentum";
  - :498.
- **61-after-shell.md:617** states Δ𝔔_(e′_l) = −6π²m_λc_l. This is a value of 𝔔, and it agrees with a₂₂.
- **34-s15-linearised.md:1797–1800** gives the signs of Hintz's dual-state pairings, which is a different normalisation
  and does not involve 𝔔.
- **83-localised-data.md:6271–6273** concerns a different, quadratic charge.
- **Ch. 30, 30-s11-myers-perry.md:948 and :996**, calls |w| the rapidity of the boost Λ_w.
  - So "momentum per unit rapidity is the energy" (47:265, :293) can only mean dP/dw = +E, which is wrong: dP/dw = −E.
  - The referee's explicit "−w times the energy" settles this.
- **Nothing depends on the old sign.**
  - In Ch 39 "Only 𝔔 is used below" holds: no proof uses the ADM reading.
  - In Ch 61 the inverse-function arguments use only D𝔮̃, through c̃_E, ã11 and c̃_J. There, "energy and momentum" is
    a name.
- **Grade m is right.**

### The four patches

- **Consistency.** The four patches agree with each other. The new :149 sets "similarly for the others", so every
  charge divided by 16π is the physical quantity. Read that way, :266–267, :280–281 and :295–296 agree with it and
  with the numbers above.
- **The angular momentum at :278 changes orientation, not value.** One point is worth recording for the coordinator:
  - The printed (πm/4)A_ab is correct for the usual J_ab := ∫(x_a j_b − x_b j_a). Since (W_ab x) · j = x_b j_a − x_a j_b,
    J_ab = −𝔔_(e_ab)/16π = +(πm/4)A_ab.
  - The patch instead names 𝔔_(e_ab)/16π, the charge about W_ab x, and gives it the value −(πm/4)A_ab. This is the
    orientation of the edition's own identification with [ER08] in the proof of prop:iii-b-3-4 (30-s11:695–723, with the coordinate change at :717).
  - There a₁ = −a and a₂ = −b, and dψ_i = −dφ_i + f_i dr. So ∂_(φ₁) = W₁₂x, and ER08's J₁ = (2/3)M a₁ equals
    −(πm/4)A₁₂ = 𝔔_(e₁₂)/16π. The numerical run confirms this.
  - So the patch is right, it states its quantity explicitly, and it is needed for agreement with the new "similarly
    for the others". The old line was not wrong in the usual orientation; it was only out of step with the repaired :149.
  - I keep the patch as it is.
- **The patch checks of the brief**, all passed:
  - each old string occurs exactly once (the shared patch checker and my own application);
  - every new line is at most 120 characters (102, 47, 99, 52, 107, 13, 118, 116); the 121-character lines in the file
    are all older;
  - no file or program names and no code appear;
  - [[eq:v-0-2]] resolves.
- **Build.** I applied all four patches to a temporary copy, R2-Q/tmp-RR33/, which holds chapters/, assemble.py, lint.py,
  OUTLINE.md and STYLE.md. Run there, never in P:
  - assemble.py --check: "labels 5511, computations cited 0, problems 0";
  - lint.py --chapters: "62 file(s), 5511 label(s) defined, 0 hit(s)".
  The unpatched copy, R2-Q/tmp-base/, gives the same.
- **Wording.** "The black hole moving with velocity −(tanh|w|)w/|w|" is interpretive: g^KS is defined only for
  |x| ≥ 50R₁. It matches the register of "the mass of five-dimensional Tangherlini" at :241–242, and I do not change it.

## Own findings

None graded. I read the twenty lines around 47:149, :265, :278 and :293. That covers prop:v-1-3 and its proof,
lem:v-1-4, the base, c_E, a₂₂, a₁₂, a₁₁ and c_J of prop:v-2-3, rem:s28-jacobian, and the closing paragraph. I also read
the statements the finding cites: eq:v-0-1, eq:v-0-2, lem:v-1-2 and def:v-2-1. I checked the equivariance step
𝒫_p ∘ Õ = Õ ∘ 𝒫_(p·O) and the decay exponents of eq:v-1-3. I found nothing further.

## The referee's checks, run and read

The checks were run with Python 3.13.18 and sympy 1.14.0, at nice 19, single-threaded, under ulimit -v 2500000.

- **checks/momentum_sign.py.** Prints: Codazzi True; velocity −tanh(w); "equal: True".
  - Part (a) is a real test. My control copy with K negated, R2-Q/checks-RR33/momentum_sign_control.py, prints False.
  - In part (b) the worldline is a real computation. But the line "equal: True" compares a hard-coded a₁₁ against
    the same arithmetic and cannot fail; it is not evidence by itself.
  - The value of a₁₁ comes from charges.py.
- **checks/charges.py w1**, re-run. Gives d𝔔_(e₁)/dw₁ = −6π²m (R2-Q/checks-RR33/charges_w1_rerun.txt), as in
  charges_out.txt.
  - It computes K as NΓ⁰_ij of the full metric, which equals eq:v-0-2. So it does not rest on the chapter's hand
    formula.
  - It computes a value rather than testing a claim, and it would expose a sign error in a₁₁.
  - An earlier run over w1, c1, m and base was stopped at the 580 s limit by the machine's load.
- **checks/flux_identity.py.** All True. It uses generic functions, so it can fail.
- **checks/make_patches.py.** Read only. It checks occurrences and widths, as the shared checker does.

My own checks are in R2-Q/checks-RR33/:
- boosted_flux.py: numpy 2.5.3, complex-step derivatives, Gauss quadrature on 𝕊³, with a sign-flip control.
- momentum_sign_control.py.
- The by-hand re-derivations above.

## Final patch set

RR33/patches.final.json is byte-identical to RR33/patches.json (md5 ed194291106face5ad521fa7972c8f84). It holds the
four RR33-m1 pairs, kept as they are. No own patches.
