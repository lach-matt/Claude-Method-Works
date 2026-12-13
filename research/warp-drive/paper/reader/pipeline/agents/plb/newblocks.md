construction contribute their numbers of steps, among them three nested ones. Two of these iterations alone, each of
their steps being charged at least one derivative for the inverse of the model at the transition face, whose incoming
threshold is non-negative ([[lem:ec-theta-in]], [[thm:loss-d]]), make d_acc, and so d, larger than
3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²) at every point of the set on which [[thm:settling]] is proved, where
z = 4e_Υγ_Υ² and γ_C are the gauge and damping parameters and g(z) = z/27360 + z²/1088; so d is unbounded on that set
([[thm:ec-lb-proved]]). At one parameter point of the gauge and damping parameters they make d_acc, and so d, larger
than 1.403 × 10²⁰ and N_NM larger than 2.946 × 10²¹ ([[thm:loss-d]]), and larger than 1.2497 × 10²⁴ and 2.624 × 10²⁵
for the index sets as the proofs construct them ([[cor:uc-two-offsets]]). At that point, at one admissible choice of
the weights and of the free orders and inner products ([[def:uc-choice]], [[def:cs-choices]]), d_acc and d_NM, the
latter the d of [[thm:iii-k-3-2]], at least the orders at which its lemmas ask U small ([[prop:uc-d-small]]), are at
most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter
point lies outside the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and the bounds at it bound
what this proof's choices produce, not the optimal loss. The

**Remark {#rem:ec-point-outside}** (The computational point and the proved set.) The computational point lies outside
the set on which [[thm:settling]] is proved, and it lies outside through h. [[thm:settling]] takes h in the set 𝖧 of
[[eq:iv4-0-1]], whose supremum h_* = min(10⁻⁶, h_0, h_tf) is at most 10⁻⁶ whatever the values of h_0 and h_tf, and
𝖧 ⊂ (0, h_*); so h = 10⁻⁶ is not in 𝖧 ([[rem:s14-eps-ind-scope]]). Whether the gauge half of the point lies in the
proved set is not decided: the parameters γ_Υ and e_Υ are required in [[thm:vi-c-2-1]] to lie below thresholds whose
existence is proved and whose values are not determined, and (γ_Υ, e_Υ) = (1/100, 1/100) is not shown to lie below them.
[[def:ec-point]] does not fix the parameter γ_(Υ,H) of the horizon modification (row u2 of
[[sec:vi-c-1]]), on which the threshold ε_1 of [[prop:iii-d1-4-1]] for γ_Υ and e_Υ depends, and no number of this
chapter depends on it: the horizon thresholds that enter do not involve it ([[lem:iii-d-5-1]], and [[lem:iii-f2-1-1]],
where y = 0 for the 1-form c_(Υ,H) = −½χ dr), and the indicial roots of (□^Υ_b)^(0), which fix ℳ and ε_Υ, do not
depend on the horizon modification ([[sec:iii-d2-1]]). So the computational point is a point at which the formulas of
the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Every number of this
chapter that depends on the point is stated at it. For h ∈ 𝖧 the theorems use only 0 < ε_ind(h) ≤ δ_50
([[prop:np-10-52]] (iii)), and the lower bound of [[thm:loss-d]] uses besides only ε_Υ < 1.46214·10⁻¹⁰, which holds at
every h, ε_Υ being fixed by (γ_Υ, e_Υ) ([[lem:ec-gauge-gap]], [[prop:ec-rounds]]). At every point of the proved set the
lower bound holds as an explicit function of z = 4e_Υγ_Υ² and h, with no threshold evaluated
([[thm:ec-lb-proved]]).


The bounds (ii) are lower bounds for the loss that this proof's choices produce, not for the least loss with which the
tame estimates hold; for the index sets as the proofs construct them, (G) asks ε_K < μ_G ([[thm:is-gap]]), and the lower
bound rises to 3R > 1.2497 × 10²⁴ ([[cor:uc-two-offsets]]). At every point of the set on which [[thm:settling]] is
proved, d_acc ≥ 3R > 3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²), where z = 4e_Υγ_Υ² is that point's gauge parameter, not
4·10⁻⁶, and g is the function of [[eq:ec-lb-g]] ([[thm:ec-lb-proved]]). The bound (iii) is explicit in the numbers of
steps, which


As d ≥ d_acc, the bound of [[thm:loss-d]] (ii) gives, at the computational point, log₁₀ δ < −1.351 × 10²¹; at every
point of the proved set, [[cor:ec-lb-delta]] bounds log₁₀ δ by a function of the gauge and damping parameters.


orders of its function spaces only up to admissibility, so explicit constants need those choices made with numbers, which
this chapter does only at a point outside the proved set: [[def:ec-point]] for the gauge and damping parameters, and
[[def:uc-choice]] and [[def:cs-choices]] for the weights, orders and inner products on which d depends. The lower bound
for d of [[thm:ec-lb-proved]] needs no such choice: it holds at every point of the proved set as an explicit function
of the gauge and damping parameters, and it tends to infinity as z tends to 0 or γ_C to infinity, so that no upper
bound for d holds on all of that set ([[rem:ec-lb-unbounded]]). Among the inputs


far as they are explicit, among them an upper bound for λ0 at a numerical point; for the loss d with which the settling
proof applies the Nash–Moser theorem, a lower bound at every point of the set on which settling is proved, which grows
like the inverse square of the gauge parameter and like the square of the damping parameter, so that d is unbounded on
that set, and, at a parameter point outside it, for one admissible choice of the weights, orders and inner products and
the index sets as the proofs construct them, 1.2497 × 10²⁴ < d < 1.57157 × 10⁵⁰; at equality, μ0 = √72 l5², timelike
curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the physical wavelength 10 l5
there is no separation of scales, existence holding where the solution is the seed.


evaluated; [[prop:lambda0]] bounds λ0 above at a numerical point, and [[ch:explicit-constants]] states where the explicit
evaluation of λ1 and δ stops and bounds the loss d with which the proof of [[thm:settling]] applies the Nash–Moser
theorem. At every point of the set on which that theorem is proved, d > 2.2456 × 10⁹ z⁻²(1 + 25.15z)⁻² and
d > 0.3168 γ_C², z = 4e_Υγ_Υ² and γ_C being the gauge and damping parameters of [[ch:s13]] and [[ch:s14]]
([[thm:ec-lb-proved]]), so that d is unbounded on that set. At a point of the gauge and damping parameters outside it,
d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct them, and
d < 1.57157 × 10⁵⁰ at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]). A


- *The constants of [[thm:settling]].* The loss d with which the Nash–Moser step is applied, at least the loss that
  the proof assigns to the tame estimates, and its regularity N_NM = 21d + 6, with explicit lower bounds at every point
  of the proved set, as functions of the gauge parameter z = 4e_Υγ_Υ² and the damping parameter γ_C that grow like z⁻²
  and γ_C² ([[thm:ec-lb-proved]]); at a parameter point that lies outside the proved set, explicit lower bounds
  ([[thm:loss-d]]) and explicit upper bounds for d and N_NM at one admissible choice of the weights, orders and inner
  products ([[thm:uc-integer]]); through the lower bounds, upper bounds for δ and for the modulus of the initial family
  at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini ([[ch:resolvent-bounds]]); and where
  explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).


iterations of the construction ([[thm:loss-d]] (i)). At every point of the set on which [[thm:settling]] is proved,
with z = 4e_Υγ_Υ² and γ_C the gauge and damping parameters, d > 2.2456 × 10⁹ z⁻²(1 + 25.15z)⁻², d > 0.3168 γ_C²,
N_NM > 4.7158 × 10¹⁰ z⁻²(1 + 25.15z)⁻² and N_NM > 6.654 γ_C², so that log₁₀ δ < −2.163 × 10¹⁰ z⁻²(1 + 25.15z)⁻² and
log₁₀ δ < −3.052 γ_C² ([[thm:ec-lb-proved]], [[cor:ec-lb-delta]]); these bounds tend to infinity as z or γ_C⁻¹ tends
to 0, so that no upper bound for d holds on all of that set ([[rem:ec-lb-unbounded]]). At the
computational point of [[def:ec-point]], d > 1.403 × 10²⁰ and N_NM > 2.946 × 10²¹, so that log₁₀ δ < −1.351 × 10²¹

every constant, and this paper does not determine ε_ind(h) for h ∈ 𝖧 beyond 0 < ε_ind(h) ≤ δ_50 and the bound
ε_ind(h) < 40h/13 of [[lem:ec-lb-ind]], which is the smaller for h ≤ 6.309·10⁻⁹. [[cor:s14-eps-ind-point]] shows that
the upper bound δ_50 is attained at the end h = 10⁻⁶ of the interval on which ε_ind is
