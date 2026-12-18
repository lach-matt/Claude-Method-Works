import sys
BAD=["+ ","- ","* ","> ","#","=","|"]
def wrap(text,first_len=0,width=121):
    words=text.split(' ')
    lines=[];cur=''
    for w in words:
        cand=(cur+' '+w) if cur else w
        lim=width-(first_len if not lines else 0)
        if len(cand)<=lim: cur=cand
        else:
            lines.append(cur); cur=w
    lines.append(cur)
    for l in lines[1:]:
        for b in BAD:
            if l.startswith(b): print('BAD START',repr(l[:20]),file=sys.stderr)
    return lines
texts={}
texts['00']=("on which settling is proved, for one admissible choice of the weights, orders and inner products and the index sets "
"as the proofs construct them, 1.2497 × 10²⁴ < d < 1.57157 × 10⁵⁰ for the loss d with which the settling proof applies "
"the Nash–Moser theorem; at equality, μ0 = √72 l5², timelike curves of g_λ cross the boundary in a layer whose width "
"tends to zero with λ; and at the physical wavelength 10 l5 there is no separation of scales, existence holding where "
"the solution is the seed.")
texts['01']=("d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct them, and "
"d < 1.57157 × 10⁵⁰ at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]). A "
"high-frequency theorem, whose expansion parameter is the wavelength over the curvature length, does not apply at a "
"prescribed wavelength of 10 l5; there existence holds where the solution is the seed ([[thm:ten-l5]]). [[ch:scope]] "
"collects these statements.")
texts['90d']=("The loss d is at least the loss d_acc that the proof assigns to the tame estimates, and the regularity of the Nash–Moser "
"step is N_NM = 21d + 6; d_acc is composed of elementary losses in closed form, of the loss of the forward solution "
"operators, at most 20,180, and of the numbers of steps of the iterations of the construction ([[thm:loss-d]] (i)). At the "
"computational point of [[def:ec-point]], d > 1.403 × 10²⁰ and N_NM > 2.946 × 10²¹, so that log₁₀ δ < −1.351 × 10²¹ "
"([[thm:loss-d]] (ii), [[prop:ec-delta-cap]]), and d > 1.2497 × 10²⁴ and N_NM > 2.624 × 10²⁵ at every admissible choice of "
"the weights, for the index sets as the proofs construct them ([[cor:uc-two-offsets]]). These are lower bounds for the "
"loss that this proof's choices produce, not for the least loss with which the tame estimates hold ([[thm:loss-d]]). At "
"that point, for those index sets and at one admissible choice of the weights and of the free orders and inner products, "
"d is at most an integer below 1.57157 × 10⁵⁰ and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). The "
"computational point is a point at which the formulas of the proof can be evaluated, and it lies outside the set on "
"which [[thm:settling]] is proved ([[rem:ec-point-outside]]). No result of [[ch:explicit-constants]] is used in the proof "
"of any theorem outside that chapter; the explicit indices of [[prop:ii-a1-2-4]] and [[lem:ii-a-8-5]], which "
"[[prop:fwd-calculus]] proves, and the value N′ = 13 of [[ch:s06]], which rests on [[lem:fwd-orders]], are used only in "
"that chapter ([[ch:explicit-constants]]).")
texts['90layer']=("where it is timelike for g_λ, and future timelike curves cross it into D_T ([[thm:layer]], [[cor:layer]]). That the "
"domain of [[prop:eq-domain]], whose inner boundary no future causal curve enters, is needed in place of D_T is not shown "
"([[cor:layer]]). Inside the layer, for δ ∈ (0, 1/2] and P > 4, the boundary is spacelike above the band between the "
"levels λ^(3+δ) and λ^(3−δ), and it has points of both characters on every window of length 4πλ that starts where |env| "
"first reaches a level between λ^P and λ^(3+δ) ([[prop:layer-regions]]); on the band its character is decided up to a "
"factor 1 ± 2λ^(1/10) in the ratio of the first-degree amplitude to the margin ([[rem:edge-criterion]]). For an "
"envelope increasing at its edge with the hypothesis (H_N) of [[def:edge-hypotheses]] the band is decided by one switch "
"per column ([[thm:l-24]]), and the very edge for envelopes with the edge hypotheses, which hold for env_C "
"([[thm:very-edge]], [[cor:edge-envelope]]). Some regularity of the edge is needed: for an explicit smooth envelope "
"whose intervals of zeros accumulate at the edge, the boundary is spacelike throughout intervals of length 4πλ below "
"the level λ^(3+δ), for every small λ ([[prop:edge-dips]]), and at a dip of a general envelope the criterion of "
"[[rem:edge-criterion]] decides nothing.")
texts['90rb']=("Explicit resolvent bounds are proved for the scalar wave operator on five-dimensional Tangherlini of mass 1, cut off to "
"{6/5 ≤ r ≤ 4}: for every harmonic and every real 0 < |σ| ≤ 3, and with the constant 11.477 for 3 ≤ |σ| ≤ 384 "
"([[prop:morawetz-resolvent-l-ge-1]], [[prop:morawetz-l-zero]], [[thm:band]]); the same identities bound the cut-off "
"resolvent of every master operator of the 1-form wave operator and of the linearised Einstein operator, at every harmonic "
"and every real σ ≠ 0 ([[prop:morawetz-master-potentials]]). The smaller values observed for the scalar wave operator "
"from |σ| = 12 on, and their decay in |σ|, are not proved ([[rem:band-observed]]). For the scalar-type blocks of the "
"linearised gauge-fixed operator at zero energy, an upper bound for the least singular value obstructs a good constant "
"at a weight next to an indicial root ([[lem:rb-quasimode]]).")
texts['90reach']=("perturbations that (ii) reaches, directly or through gluing uniformly in the gluing radius, are exactly those small in "
"Hintz's class: a perturbation of order of decay a > ℓ0 and small enough size is reached directly, which over the "
"admissible ℓ0 covers every a > 3 ([[cor:after-shell-every-rate]]), for 3/2 < a ≤ ℓ0 the rate does not decide, and the "
"statement that (ii) applies up to the gluing is false for fixed size and large radius at every such a "
"([[thm:after-shell-reach]]).")
texts['01app']=("[[app:standard-results]] states the results of the literature that the proofs use, each with its source and, where "
"the source gives them, its number and page; [[app:tables]] prints the coefficients of the explicit polynomials, "
"approximants and enclosures that the proofs use.")
for k,t in texts.items():
    print('=====',k)
    for l in wrap(t): print(l, '   ['+str(len(l))+']' if len(l)>121 else '')
