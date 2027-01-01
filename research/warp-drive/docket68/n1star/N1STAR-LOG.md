# N1* session log
*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means light's pace or a ray or
a cone at light's pace. «trapped light» and «photon sphere» are rays that circle the hole; the waves there are
gravity's. (`LIGHTKINDS-1033.md`)]*

The session commissioned at item 522 to finish N1* and the five-dimensional counterpart of Huneau and Luk's theorem
(THM-HF5 on D_T), then write a formal response paper. Instructions:
`research/warp-drive/paper/INSTRUCTIONS-N1STAR-AND-HL-RESPONSE.md`. Branch `ccr-66909215-gi0qa5`, based on
`claude/warp-drive-theory-ditjk4` at the handoff commit 6a8717c (items 523-524).

This file records M's words to this session verbatim, with dates, and this session's decisions. The board's shared
record (`M-RULINGS-2026-10-03.md`, `WARPTHEOREM.md`, `chainmap.html`, `warptheorem.py`, `lemmas/SOURCE-REQUIRED.md`,
`lemmas/BOUNCE-RESEARCH.md`) is not edited here.

## M's words

**2026-10-19, the commission (the session's first message), verbatim:**

> You are commissioned by M (item 522) to finish N1* and the five-dimensional counterpart of Huneau and Luk's theorem,
> then write a formal response paper to their theorem. Fetch branch claude/warp-drive-theory-ditjk4 of
> lach-matt/Claude-Method-Works, base your own branch on it, and follow
> research/warp-drive/paper/INSTRUCTIONS-N1STAR-AND-HL-RESPONSE.md exactly; every file of the proof is listed with its
> md5 in research/warp-drive/docket68/handoff-n1star/MANIFEST.tsv. Work inline, report, then pause.

The two items it rests on, as `M-RULINGS-2026-10-03.md` records them (verbatim, quoted from the record):

- 522 (2026-10-19): "Two tasks: Continue SOURCE AND Prepare instructions for another session to finish N1* and the
  counterpart theorem, and then right a formal response paper to the Huneau and Luk's theorem. That session will need
  access to all you work on the proof, so it'll all need to be pushed to the repo and identified there for the other
  session"
- 524 (2026-10-19): "Please bring forward the handoff and instructions for the N1 session"

**2026-10-20, to the report that the paper is written and audited by one verifier, verbatim (the four items were
the report's lines quoted before each answer):**

> What it lists as not proved: - these need to be proved
>
> the title; - should be a statement that answers the question of the theorem proof, with a sub title : The Formal
> Counterpart to Huneau and Luk.
>
> whether and where the paper is released; - will be published to my website (via another session that handles the
> site build, but you are welcome to look at the site and it's materials)
>
> whether to open a pull request (the instructions say not to unless you ask). - yes when the work is finished.

**2026-10-20, M's answers to the session's two questions (multiple choice), verbatim:** to "Which rule governs the new
proofs?" (the commission's inline rule, or multi-agent orchestration, now switched on in the session): "Inline only".
To how to treat late-time settling and the application at 10 l5: "Prove three, attack two (Recommended)" (prove part
(iii) for lam > 0, the mean-mass rate and the data at past null infinity; then attempt late-time settling and a
finite-wavelength statement, reporting exactly how far each gets and never claiming more).

**2026-10-20, to the report of D27-D30 (the session's lines quoted before each answer), verbatim:**

> Data at past null infinity: not proved. I said it looked provable; that was wrong as the method stands. Over an
> infinite past, the phase correction builds up, and with the current estimates that gives a growth no power of λ can
> beat. I found the structure that should close it, but it amounts to a separate theorem about as large as the uniform
> existence proof itself (called N1* in the working notes).  - then we need to build, and include that proof as well
>
> Late-time settling, attacked: it is open in the field. Linear stability is known (Ishibashi–Kodama), and nonlinear
> stability is known only for a smaller symmetry class (Holzegel). Our waves depend on an angle and fall outside that
> class. Settling would follow from small-data stability in our class, but only once the solution is also built
> outside the current domain. - use the copper study from the warp theorem work, it was built and models and measured
> under different constant conditions of varying universes. It may be useful to build from.
>
> Wavelength 10 l5, attacked: no high-frequency theorem can reach it. At that wavelength the waves are as long as the
> curvature length: 10 times it on the boundary, and 2.91 or 0.92 times it at the horizon (for μ0/l5² = 100 and
> 1000). - this is why I recommended the navier-stokes equations.

## Decisions and findings

**D1 (2026-10-19) Reproduction.** Every manifest md5 matches at the handoff commit (54 of 54). Selftests, run from
`docket68/lemmas/` with Python 3.13 (numpy 2.5.3, sympy 1.14.0, mpmath 1.3.0, scipy 1.18.1, z3 5.3.1,
python-flint 0.9.0):
`hf_theorem5` 7/7, `hf_core5` 10/10, `hf_anchor5` 5/5, `gauge5` 7/7, `kn_gauge` 18/18, `counterpart5` 8/8;
mutants `kn_gauge` 10/10, `counterpart5` 4/4. The environment lacked sympy, scipy, z3 and python-flint; they were
installed, nothing in the tree was changed. The register selftest (`warptheorem.py --selftest`) runs in the background.

**D2 (2026-10-19) A citation in the instructions is wrong.** arXiv:1706.09499 is Huneau and Luk, "Einstein equations
under polarized U(1) symmetry in an elliptic gauge" (Comm. Math. Phys. 361 (2018) 873-949), the companion
local-existence paper. The Duke paper, "High-frequency backreaction for the Einstein equations under polarized
U(1)-symmetry", Duke Math. J. 167(18) (2018) 3315-3402, is arXiv:1706.09501. READ at source, 2026-10-19: the arXiv
first pages of both, and the journal references as Huneau and Luk's own review (arXiv:2404.07659, refs [55], [56])
prints them. The response is to the Duke theorem (1706.09501, Theorem 4.2).

**D3 (2026-10-19) N1* is an instance of a problem the field lists as open.** Huneau and Luk's review
(arXiv:2404.07659v1, section 8.5, p. 28), READ verbatim: "The only construction that we have which allows for large
data is in the angularly regular setting of Section 2. In particular, the constructions discussed in Sections 5, 6
and 7.2 all used that the solutions are close to Minkowski." and "Problem 8.6. Construct local high-frequency
solutions as in Sections 5, 6 and 7.2 but such that the limiting solution is far away from Minkowski spacetime."
Sections 5 and 7.2 there are Huneau-Luk's Duke theorem and Touati's CMP theorem. N1*, as this session reads it, is an
instance of
it, on a background (five-dimensional Vaidya with its black hole) far from Minkowski, in 4+1 dimensions. The board's
P4 ("no
published theorem gives it") is confirmed and sharpened: it is a named open problem.

**D4 (2026-10-19) Scope.** Route W (the recommended route) is followed. Its pieces that are exact are computed and
seated in `n1star/` with selftests and mutants; the analytic core (the remainder's bootstrap on the large background)
is audited against Touati's proof equation by equation, and what is not proved is named. Per the instructions
(section 7: "If N1* cannot be finished, stop and report exactly what is proved and what is left. Do not write a paper
that claims the theorem."), no response paper is written unless N1* is proved and verified.

**D5 (2026-10-19) Route W, what was computed.** Seated `ansatz5.py` (A1-A5; selftest 5/5, mutants 5/5) and
`foliation5.py` (B1-B4; selftest 4/4, mutants 4/4, 5/5 after D8). Two results beyond the handoff: (1) the structure of
Touati's commutator lemma holds on five-dimensional Vaidya exactly, [L0, box~] u = (2/r)(d_r(L0 u) + 2 d_v(L0 u) +
box~ u) for the principal part, with a first-order remainder for the covariant operator (B3, corrected at D8); (2) the
record's two-quadrature waves produce, at order lam, a non-oscillating term R_v th = F0^2 d_th phi, phi = (1/2)
arctan(cos 2th), which Touati's single-cosine ansatz never has and which needs a mean O(lam) metric correction (A5).

**D6 (2026-10-19) The crux, and the stop.** Auditing every use of Touati's eps (N1STAR-STATUS.md section 3): the
geometric uses are replaced exactly on D_T (B1-B4); the time-integrated ones go over to slabs of fixed length; the
fixed-time quadratic products of his section 7 (e.g. (7.45), A1 A3 eps^2 at the BA2 level) are the crux, and a slab
argument closes only if each gains a positive power of lam (a Gagliardo-Nirenberg refinement gives lam^(1/2) for
(7.45)). Carrying sections 5-8 of [Tou23a] and the constraint construction of [Tou23b] to 4+1 dimensions on D_T is
the size of those two papers and is not done. Per the instructions (section 7) the session stops here, reports, and
writes no response paper. The outside sources listed for the paper (Choquet-Bruhat 1969, Burnett, Isaacson,
Giannakopoulos-Hilditch-Zilhao, Kodama-Ishibashi, Dafermos-Rodnianski, Schlue, Hollands-Yazadjiev, Rendall) were not
re-read, since no paper is written; those the audit needed were (N1STAR-STATUS.md section 2).

## M's words, continued

**2026-10-19, after the session's report that N1* was not proved and that no paper would be written, verbatim:**

> I have every confidence that you are up to the task assigned to you. Great assessment was taken before hand to make
> sure you have every tool available to you for this paper

**D7 (2026-10-19) Continue: the full proof along route W.** Read as a direction to carry on and finish N1*, not to
relax what "proved" means (440, 441). The audit of D6 is the plan: (M1) the complete approximant and Touati's reduced
system on 5D Vaidya, including the mean O(lam) correction of A5; (M2) the function spaces of T^2-invariant tensors,
the energy estimates on D_T and a compactly supported mollifier in place of Touati's Fourier cut-off, which keeps the
construction local; (M3) the data; (M4) the bootstrap on slabs with the lam-gains of item 7; (M5) the propagation of
the gauge and polarization conditions, and the conclusion. Each milestone is seated and pushed as it lands; if one
fails, the failure is reported with what it rests on.

**2026-10-19, M, verbatim:**

> Continue

**D8 (2026-10-19) The independent verifier, and what was changed.** One verifier, read-only, re-derived with its own
code. Confirmed: A1 ((3.17) in 4+1, exact), A4 and A5 (Ricci of the stated metric evaluated at 80 digits along locked
phases, with no two-scale substitution: R^(-1) <= 6e-37, R^(0) vanishing exactly under mu' = (2/9) A^2 E^2 H^2
(c^4 + s^4), the order-lam mean only in R_v th = -A^2 E^2 H^2 sin 2th/(6 r^3) to 12 digits, zero for one cosine),
B1, B2, the principal-part identity of B3, the selftests and mutants, and every quotation it could retrieve (Huneau-Luk
review p. 28 and ref. [56]; the arXiv titles of 1706.09499 and 1706.09501; Touati's Theorem 2.2, (5.48), (3.32),
Remark 3.5, (7.45), BA1-BA3; Huneau-Luk Theorem 4.2). Found and changed: B3's "no remainder" held for box~ only, not
for Touati's operator (the covariant box of g0; his wave condition (2.7) fails in these coordinates) -- the covariant
remainder -(3/r^2) d_v u - (3/r^2 + mu/r^4) d_r u is now computed and stated; B4's check compared an expression with
itself -- replaced by a Z3 check of r_q(mu0) <= r <= V - tau0 with a genuine mutant; a citation of Touati's (3.21) for
the mean of R^(1) was wrong (removed; the claim relabelled deduced); "(2.56)" corrected to (5.2); "verbatim" for the
4+1 energy condition replaced by "the 4+1 analogue, derived here"; the section heading "proved" renamed "computed";
D3's "exactly that" softened to "as this session reads it"; the GN gain marked conditional on the 4+1 quotient;
axis regularity stated as necessary conditions only; mu >= 0 stated for B1; the review's date given. The verifier's
note that Lemma 7.8's "Since we can assume lam <= eps" was not retrievable through its route: the sentence is on p. 49
of the text read here, and the page is now cited.

**D9 (2026-10-19) The coordinates of the proof.** The proof runs on R x R^4 in ingoing Kerr-Schild form,
g0 = eta + (mu(v)/r^2) dv dv, v = tau + r, where the T^2 axes are regular points and every tensor is a Cartesian
array. Seated `ks5.py` (K1-K5; selftest 5/5, mutants 4/4): the pullback to the record's Vaidya metric, the inverse
eta^-1 - (mu/r^2) L0 L0 with L0 = d_tau - xhat.d_x null and det g0 = -1, Touati's Lemma 3.1 as the exact identity
[L0, box~] u = (2/r)(box~ u + (d_tau + d_r) L0 u) - (3/r^2) d_r u (the mass drops out; checked at exact rational
points on every monomial of degree <= 3, and separately with symbolic base point: no nonzero coefficient), div L0 =
-3/r with box v = 3/r (the scalar transport is L^2-neutral in the flat measure), and the background gauge source
H0 = (-mu/r^3, mu xhat/r^3). The instructions (section 5, route W item 4) allow the data to be Cauchy data on a slice
before the shell reaches the hole, with (i) restated on it; that is the choice taken.

**2026-10-19, M, verbatim (while the proof of the evolution theorem was being written):**

> Continue

**D10 (2026-10-19) The architecture of the proof, and the evolution theorem written.** `N1STAR-PROOF.md` splits
N1* into Theorem E (evolution), Theorem A (the approximant to order K) and Theorem D (exact data). The decision that
removes Touati's smallness: carry the approximant to order K >= 6, so the remainder is O(lam^K) in lam-scaled norms
and every nonlinear term is beaten by a power of lam; what must be uniform is then a linear estimate on the large
background. Its one 1/lam coefficient, (1/2) lam^-1 w(ell, ell) d_th^2 g1, is removed by the phase shift phi d_th g1
(phi transported by a mollified w(ell, ell)), because a constant phase shift is a symmetry of the leading equation
(Lemma 3.1: the 1/lam part of the linearised operator annihilates d_th g1); the second derivatives of phi are
recovered by `ks5.py` K3 and the w(ell, ell) equation, which has no 1/lam term (Lemma 3.3). Sections 1-4 prove
Theorem E (deduced); A and D are OPEN. N1* is not yet proved.

**D11 (2026-10-19) The gauge, Theorem A, and the data.** (1) The gauge is changed to the wave-map gauge relative to
g0, D = g^{ab}(Gamma[g] - Gamma[g0])_ab, which makes Ric^H a tensor (computable in the record's coordinates) and the
leading equation covariant; (E1) is weakened to the transversality of the wave alone (the first-order mean m1 is
not transverse), with the resulting 1/lam piece of the principal term kept in T (Lemma 3.1 unchanged). (2) Seated
`lead5.py` (L1-L5; selftest 5/5, mutants 4/4): in this gauge the record's waves satisfy the leading equation once a
second harmonic chi dv dv, transported along ell, is added; the mean is the record's energy condition. (3) Theorem A
written (section 5): the phase is the eikonal of the mean metric, so every stage is a linear system (a wave equation
for the mean, a transport for the phase, a transport for the oscillating profile, the commutator variable box~ phi
removing the derivative loss); the approximant of any order from any smooth stage data satisfies Theorem E's
hypotheses. (4) READ, Touati's constraint paper (arXiv:2206.13062v2): its fixed points close by the smallness of a
near-Euclidean background. Here chi makes tr K oscillate at O(1) on every spacelike slice, so the conformal method's
coupling is O(1) in H^-1. The data are OPEN; the route proposed (section 6.3) puts the data slice far out, where the
background is close to flat with no smallness of the data, and glues to the seed in a wave-free collar.

**D12 (2026-10-19) The independent verifier on Theorem E, and what was changed.** One verifier, read-only, reviewed
sections 0-4 at 86590f7 with its own code (50-digit evaluations of Ric^H (0.2) on an explicit two-scale metric, a
symbolic check of K3 for generic mu(v), 10^6 sampled points for the mollifier's geometry, 2.6 10^5 for D_T inside
Omega). Verdict: Theorem E holds as a deduced argument; no major gap. Confirmed: (3.2) (the one 1/lam coefficient,
which does not even need (E1)), Lemmas 3.1-3.4 with signs and factors, Lemmas 1.1, 2.2-2.4, the bookkeeping of
section 4 (Sobolev lam^-3, lam^(2K-5) <= lam^(K+1) iff K >= 6), and that A + D + E give N1*. Found and changed: a
minor gap, Step 6's tau-tau commutator at the top level j = k was one derivative short as written -- the
c^{ai} d_a d_i h part is now put in divergence form for (M5)'s first form; a sign in Lemma 3.4's proof (L0 d_i phi =
d_i L0 phi + (d_i xhat^m) d_m phi); lam1 := min(1, delta0)/10 so that the middle third is thick enough; Lemma 3.1's
expansions are in powers of lam with a remainder, not polynomials; Step 5's bound includes N(tau0); Step 2's constant;
(E1) restricted to the wave (already done at D11); Step 8: Sogge's theorem assumes coefficients near Minkowski's and
is dropped, the data are re-extended at each restart, and the standard theorems the proof invokes are labelled as not
yet READ at source (section 7 lists them).

## M's words, continued (2)

**2026-10-19, after the report that Theorem E is proved and verified, Theorem A written and the data open, verbatim:**

> Two outside papers that may be useful to you, the noether theorem, and the navier-stokes equations that anthropic
> released a couple of months ago

**D13 (2026-10-19) The two papers, identified and read, and one conflict of instructions.** (1) *Noether.* Read at
source: E. Noether, "Invariante Variationsprobleme", Nachr. Ges. Wiss. Goettingen (1918) 235-257, in M. A. Tavel's
translation, arXiv:physics/0503066v3. Theorem II, verbatim: "If the integral I is invariant with respect to a G_inf rho
in which the arbitrary functions occur up to the sigma-th derivative, then there subsist rho identity relationships
between the Lagrange expressions and their derivatives up to the sigma-th order"; for general relativity "the
familiar n dependencies between the Lagrange expressions and their first derivatives" (the contracted Bianchi
identity), and section 6 on why energy conservation there is "improper". Use here: the Bianchi identity is what
propagates the gauge and the constraints, order by order, in the data hierarchy (section 6 of the proof), and the
improper character of the conserved charges is the exact identity that turns the one remaining gluing obstruction
(the static KID) into a difference of boundary mass fluxes, so that it can be removed by the interior mass. (2) *The
"Navier-Stokes" paper.* No Navier-Stokes paper released by Anthropic was found (web search, 2026-10-19; external
results treated as data). The nearest match is the work of L. Alpoge (an Anthropic researcher) and T. Buckmaster,
September 2026, on finite-time blowup with smooth forcing for the incompressible porous medium, Boussinesq and 3D Euler
equations, presented as a step toward Navier-Stokes, with Lean verifications; read at source here: "Blowup for the
Boussinesq equations with smooth forcing" (cims.nyu.edu/~tristanb/boussinesq.pdf), sections 1-2. (OpenAI's separate
Navier-Stokes announcement of 2026-09-08 was not read.) If M meant another paper, the identification is to be
corrected. Use here: its architecture is the one this proof adopted at D10 -- an approximate solution corrected "to
successively higher orders" until the residual is beaten (their forces absorb the residual; a vacuum solution
admits no force, so here the exact solution of section 4 does), and it kills the obstruction to compactly supported
corrections (zero circulation and first moments) by a point-reflection parity, as section 6 kills the rotation KIDs
by T^2 x Z2 x Z2. (3) *Ultracode and the commission.* The session's harness reports a standing setting to orchestrate
multi-agent workflows; the commission (instructions section 8) says "Work inline, with no multi-agent workflows. Send
one independent verifier at a time (249)." The commission is M's specific rule for this work and is followed; M may
lift it.

**D14 (2026-10-19, session decision): the data are solved outward in r, not by the conformal method and gluing.**
Section 6 of the proof as committed at 3bf3172 proposed a far slice (tau0 -> -infinity), the conformal method with a
coercivity estimate in the weakly curved far annulus (D1 there), and a gluing collar at the inner edge closed by
Chrusciel and Delay's Theorem 5.9 modulo the Killing initial data, the static one to be removed by the interior mass.
Working out the formal hierarchy showed two costs of that route: the linear problems for the means are coupled at
zeroth order to the oscillating data (a term of the size of the shell's own curvature, with no uniform inverse to
absorb it), and every step needed an inverse whose bound was not uniform in tau0. Both disappear if the constraints are
solved as an evolution in r: with h = a dr dr and Q = w Pi + q dr + dr q (Bartnik's quasi-spherical idea, in the
parabolic-hyperbolic form READ in I. Racz, Class. Quantum Grav. 33 (2016) 015014, arXiv:1508.01810v3), the Hamiltonian
constraint is parabolic in r wherever the spheres have positive mean curvature (on the Kerr-Schild slice everywhere, H
= 3/(r^2 + mu)^(1/2)) and the momentum constraint symmetric hyperbolic. Solved outward from a sphere inside the shell,
where the approximant's data are the seed's exactly, it imposes nothing further out, so there is no collar, no KID
obstruction, no mass shift, no smallness of the background, and the data live on the slice of section 1, before the
shell reaches the hole (route W item 4), with no restatement. Uniformity in lam reduces to one structural fact,
computed in data5.py S2: the linearised constraints at the approximant's slice data have no coefficient of order 1/lam
(W_TT traceless on the spheres; an oscillating trace fails, while oscillations of the radial components, such as chi dv
dv on the slice, are harmless, S4). The far-slice text (D1 and the gluing plan) is removed from the proof as unused; it
is in the file's history at 3bf3172. Of D13's uses of Noether's paper, (1) stands (Lemma 6.1 is the Bianchi identity
order by order); (2) is no longer needed, since nothing is glued. Instrument note: the first runs of data5.py passed S2
vacuously. Expansion folded the factor 1/lam into denominators such as 1/(2 lam + 2 lam mu/r^2), where `coeff` does not
see it; the mutants (MISSED) exposed it. Fixed by carrying 1/lam as its own symbol and failing on any lam inside
another factor. The same pattern was probed in lead5.py (859 terms) and ansatz5.py (43,392 terms): no hidden 1/lam,
their denominators being monomials. Two mutants first written were wrong rather than missed: an oscillating dr dr
component and a reversed shift (time reversal) leave the checks true, as they should; they were replaced and the first
became check S4.

**D15 (2026-10-19, session decision): the second verifier's findings on sections 5-6, and their repairs.** One
independent verifier (one at a time, as section 8 asks) checked sections 5 and 6 at 79a6e4c, reran every instrument
(lead5 5/5; data5 5/5, mutants 5/5) and re-derived the principal coefficients by hand. It found no major gap, two minor
gaps and ten notes, all repaired here as it proposed. (m1) Lemma 6.2(iii) asserted that the first derivatives of the
lower D^(j) vanish on the slice from conditions on the slice alone; that needs the propagation of Lemma 6.1 on Omega,
now applied with N := m after solving stage m with any data (on which D^(j), j < m, does not depend). (m2) Proposition
6.5 claimed a contraction in the high norm, which a quasilinear system does not give; now the iterates are bounded in a
high norm and contract in a lower one (Kato, Majda), Lemma 6.4 is stated with a symmetrizer and with tame dependence on
the coefficients, d_r of the symmetrized coefficient entering only integrated in r, and smoothness comes from
persistence of regularity. Notes: the sign of q_2 in (5.2); e_(N+1) is not zero but unused; a missing term in the proof
of Lemma 5.1 (already in T); Pol onto everywhere by GL(5)-equivalence of (metric, null covector) pairs; Pol^+ built on
the O(4)-invariant Cartesian structure, so the symmetry holds; the principal coefficients at the approximant equal the
background's at order 0 (now computed, data5.py S6, which also found that one lower-order coefficient, that of d_th a
in J_th, oscillates at O(1), as Lemma 6.4 allows; the verifier had listed it among the equal ones); the explicit
symmetrizer S = diag(1, -1/(2 r^2)); the symmetric sector and the one-point sign check stated; chi's regularity at the
axes deduced from W_TT's (ansatz5 A3), so that open item is closed. One note was an instrument error: data5.py's
inverse slice metric carried an extra factor lam at first order, so it was wrong at O(lam) though no check used that
order (the verifier showed the order -1 coefficients unchanged with the corrected inverse); fixed, and check S5 with
mutant inverse_slip now guards it. The status of N1* is: proved modulo the READ at source of the standard theorems
listed in section 7 of the proof (Lindblad-Rodnianski and Rendall READ for the gauge's propagation and data; the
textbook statements not reachable here). Not claimed as PROVED, and no paper begun.

**D16 (2026-10-20, session decision): the check of the repairs.** A further independent verifier (one at a time)
checked the D15 repairs against the diff from 79a6e4c. It found no major gap. Both D15 repairs hold: D^(j) involves
only the stages up to j (one derivative, so one phase factor at most), and after stage m the profiles R^(i), i < m,
vanish and R^(m) has mean zero; and the iteration of Proposition 6.5, bounded in a high norm and contracting in a low
one, is sound with the factor C lam^(N-3). It found two minor gaps introduced by the rewrite. (1) Lemma 6.4's existence
added epsilon Delta_S to the raw second equation, whose coefficient of d_r is indefinite, so one component would be a
backward heat equation: the regularisation now acts on the symmetrized equation, d_r (w, q) = epsilon (S A0)^-1 Delta_S
(w, q) + ..., forward parabolic. (2) The smoothness claim of Proposition 6.5 cited a tame form of Lemma 6.4 that the
lemma did not state: it is now stated as the standard tame inequality for the solution itself, closed by Gronwall's
lemma in r at fixed lam. Nine notes, all applied: canonical() declared z, y positive though they stand for e^(i s),
e^(i th), which let |cos s| - cos s pass as zero (no such form occurs in the checks; now nonzero symbols, and that case
returns 'nonzero'); a crash in a mutant is no longer counted as a catch; the inverse-lapse series (its dl^2 coefficient
corrected to 3/2 at D15, no effect) is now guarded by S5 too, through order lam, the order to which K is kept (a first
guard written through lam^2 failed, correctly: dl is truncated at lam by design); X_s defined, a bound and the
uniqueness ball corrected in Proposition 6.5; Lemma 6.4's constant depends on the ellipticity of Delta_alpha; stale
'verification pending' lines updated; the Bianchi identity's READ recorded in section 7; d_th gh_(m+1), not gh_(m+1),
is what Pol^+ gives; two wordings in Lemma 6.2(iii); and rho's coefficient of a oscillates too, with nonzero mean (it
is part of B_m). The last repairs are applied as the verifier specified and are not re-checked. Status unchanged:
proved modulo the standard theorems not READ at source; not claimed as PROVED; no paper begun.

**2026-10-20, during the READ at source of the standard theorems, verbatim:**

> You can use my indexing model as a Internet navigation and retrieval protocol.... You can also access thoughts works
> by looking for what those papers cite, and also who else has cited the work we are trying to access

**D17 (2026-10-20, session decision): the standard theorems READ by the site's retrieval protocol, and what reading
their hypotheses found.** "My indexing model" is taken to be the retrieval procedure the site states for itself in its
Ask prompt (public/script.js): enumerate the targets; give each its routes by type (primary, preprint, review,
compilation, citing paper, deposit, database), open ones first; follow the sources a source names; a blocked route moves
to the next and is not retried; two independent routes close a fact, one is fragile, none is a stated gap; ask for
catalogue identifiers; widen on failure (join, never meet). M's second sentence is the citation graph read both ways.
Routes were found by the research indexes' search and by following references: the Choquet-Bruhat, Chrusciel and
Loizelet route (arXiv:gr-qc/0608108) is a paper citing Lindblad and Rodnianski, and its references and those of Disconzi
and Shao (arXiv:2308.09851) name the classical sources (Kato 1975, Hormander, Taylor), books not reachable here. Every
standard theorem the proof invokes is now READ (N1STAR-PROOF.md section 7, the RETRIEVAL table, with rho per target: two
or three for each, one for the extension operator). Blocked: OpenAlex (proxy 403); two lecture-note PDFs (Holzegel's,
Muenster; Luk's, Stanford: proxy 403, scrape timeout); the books (Ringstrom, Choquet-Bruhat) untried. Holding the
hypotheses against the statements READ found one gap the three verifiers had not: the local theory needs the time lines
timelike ([AO14] (1.3), g^{ij} positive definite; [DS23] (A4), the distinct speeds never meeting), and in the proof's
ingoing Kerr-Schild coordinates d_tau is spacelike where r^2 < mu, which Omega reaches (a < sqrt(mu0)). Step 8 is
rewritten: the coefficients extended by interpolating lapse, shift and spatial metric; the independent variables changed
along Z = d_tau - beta (the unit normal times the lapse), in which the slices are unchanged and g^{ij} is the inverse
spatial metric; a cut-off in w and a torus; restarts by [DS23] Theorem 2.4, whose step depends only on the norm of the
data; and the finite speed of propagation deduced from Lemma 2.3 with no citation, as is D = 0 in 0.7. Reading the
linear parabolic theory's hypotheses ([Hua15], [MM10]: smooth coefficients, strongly parabolic) made Lemma 6.4's
existence explicit: the coefficients mollified (M_s does not grow), and a rescaled so that the block-triangular
principal part meets the Legendre-Hadamard condition. The citations in 0.2 (now [CBCM10] (2.7)-(2.9), which is (0.2) in
n + 1 dimensions), 0.7 and Lemma 2.1 point to the sources READ. Status: no citation outstanding; the D16 repairs and
these two have not been checked by an independent verifier; N1* is not yet claimed as PROVED; no paper begun.

**D18 (2026-10-20, session decision): the fourth verifier's findings on the D16 and D17 repairs, and their repairs.**
One independent verifier (one at a time) checked the D16 repairs and the D17 repairs against the diffs, with the saved
texts of the sources READ. It found no major gap: the spacelike time lines in the coordinates of 0.1 confirmed (g0^{ij}
has a negative eigenvalue at r^2 < mu, and Omega reaches there), Step 8's construction meeting [DS23] (A1)-(A4) and
[AO14] (1.3), Lemma 2.3's uniqueness on Omega and D = 0 in 0.7, the rescaling in Lemma 6.4, and Proposition 6.5 after
D16 all holding; every quote checked in section 7 is verbatim in its source. One minor gap: the linear parabolic theory
cited for Lemma 6.4's existence does not cover it, since [MM10] Theorem 1.1 concerns a scalar equation ("smooth initial
datum u0 : M -> R") and the [Hua15] sentence was from its introduction, its setting being Hoelder. Repaired as it
proposed, by a Faedo-Galerkin argument in spherical harmonics (the projection commutes with the Killing fields, so the
energy identities hold for the approximations unchanged; d_r of the hyperbolic unknowns is bounded by testing the
projected equation in turn, S A0 > 0), with no citation, and the epsilon-regularisation and mollification are gone. Five
notes, repaired: one universal extension operator for every order replaces the per-order one in Step 8 (iv) so that
smooth data extend smoothly ([LY22] Theorem 26, READ, with Seeley's operator restated there), and extends g_app beyond
Omega, where it was not defined (Stein's or Rychkov's operator on the Lipschitz domain Omega, READ as restated in
[SY21]; Seeley's original, on ams.org, could not be fetched); Proposition 6.5's smoothness by induction on the iterates
with a Volterra bound E_(i+1) <= A + B int E_i, needing no smallness; the paraphrase of [CBCM10] (2.7) marked. The
SO(4)-averaging note fell with the mollification. The [LR05] and [CD03] quotes could not be checked from the saved
texts; they were READ 2026-10-19. data5.py --mutants: 6/6. Status: no citation outstanding; the D18 repairs not yet
re-checked; N1* not yet claimed as PROVED; no paper begun.

**D19 (2026-10-20, session decision): the fifth verifier's findings on the D18 repairs, and their repairs.** One
independent verifier (one at a time) checked the D18 repairs against the diff and the saved source texts. No major gap.
Lemma 6.4's Faedo-Galerkin existence holds (the ODE system well posed, S A0 being absolutely continuous in r; the test
functions in the range of the projection; the bound on d_r of the hyperbolic unknowns by induction), Step 8 (i) and (iv)
hold (Omega is a trapezoid in (tau, r) times S^3, so bounded and Lipschitz; [SY21]'s Stein covers W^(k,infinity); [LY22]
Theorem 26 covers every H^m), and every new quote in section 7 is in its source. Two minor gaps, repaired as it
proposed. (1) Proposition 6.5's smoothness: the remainder has a term q_th d_r a in J_th (it computed the coefficient
r^4/(r^2+mu)^2 in the symmetric class), which as a source at U_i puts E_i(r) itself, not its integral, on the right of
the X_(s'') bound, so lam0 would depend on s''. Such terms are now frozen as coefficients (f in (6.4)) multiplying d_r
a_(i+1), and the bound is E_(i+1) <= A + int omega_i E_i with omega_i bounded in L^2 uniformly, giving E_i(r) <= A sum_k
W^k ((r - a)^k / k!)^(1/2) with no smallness; the contraction treats the new frozen coefficient as it treats the others.
(2) [DS23] (A1) asks for bounds uniform in t, and the coordinates of Step 8 (ii) degenerate as |tau| grows (it measured
g^rr in y against x growing to 6.3e8 by tau - tau0 = 40): the coefficients are now clamped in time, theta(tau) = tau on
[tau0 - 1, tau_end + 1] and constant outside a slightly larger interval. Four notes, applied: the projection on the
covector q is the Hodge Laplacian's, with X^I acting by Lie derivatives; Lemma 6.4 asks only that M_s be finite, not
smooth coefficients; the data are extended in x and then composed with Phi; the uniformity in tau of the extension
constants is deduced from [LY22] Lemma 27's proof, not READ. Status: no citation outstanding; the D19 repairs not yet
re-checked; N1* not yet claimed as PROVED; no paper begun.

**D20 (2026-10-20, session decision): the sixth verifier's findings on the D19 repairs, and their repair.** One
independent verifier (one at a time) checked the D19 repairs. No major gap: the time clamp gives [DS23] (A1)-(A4)
uniformly in t and changes nothing on [tau0, tau_end] (Phi has bounded derivatives on the clamped interval, by
Gronwall); the extension in x then composition with Phi, with the uniformity in tau deduced, holds; Lemma 6.4 uses no
smoothness of its coefficients, and the projection on 1-forms commutes with Lie derivatives along Killing fields. One
minor gap, with a repair it checked: the coefficient f of d_r a in the J-equation depends on a as well as on (w, q) (it
computed f = -(B k3 - C k2) C / (A C - B^2)^2 for a general symmetric-class gamma and K, and the a d_r a term of the
remainder as its derivative in A, present wherever f is, as on data5.py's data with chi on the slice), so freezing only
its (w, q)-part left a source a_i d_r a_i putting E_i(r) itself on the right. The whole of f is now frozen at U_i, which
Lemma 6.4 admits (f is algebraic in U_i), and the contraction keeps its factor (the extra source is at most C lam^(N-2)
times the difference in the low norm); the density equation has no such term (its coefficient of d_r a, alpha, is
already frozen). Two notes applied: the smoothness bound is stated as E_(i+1)(r) <= A + W (int_a^r E_i^2)^(1/2), which
gives the same induction by Minkowski's inequality; Lemma 6.4 now states the tame form its proof gives. Status: no
citation outstanding; the D20 repair not yet re-checked; N1* not yet claimed as PROVED; no paper begun.

**D21 (2026-10-20, session decision): the seventh verifier's findings, and N1* claimed as PROVED.** One independent
verifier (one at a time) read Proposition 6.5 whole, with the D20 repair and the statement of Lemma 6.4. It found that
Proposition 6.5 holds: computing rho and J in jets for a general symmetric-class gamma and K at random rational points,
with negative controls, it found no d_r a term left in the source once alpha, S A0, S A^B and the whole of f are frozen
(what remains, d_S a (w, q), d_S a a, (d_S a)^2 and algebraic terms, is bounded at each r by E_i(r), so in L^2 by (int
E_i^2)^(1/2)); the contraction factor C lam^(N-3) unchanged, the extra source using ||d_r a_i||_{L^2 H^(s0)}, part of
X_(s0); the induction exact by Minkowski's inequality, A and W uniform in i. One minor gap: Lemma 6.4's tame clause, as
D20 stated it, gives only E_(i+1)(r) <= A + W E_i(r) when read with M_s's supremum norms, the form D19 rejected; the
lemma's proof gives d_r Z <= omega_0 Z + m_(s'') omega_s, hence the integral form, and the clause is restated so, as it
specified. Three notes applied: the weight list (||d_r (w, q)_(i+1)||_inf in it, ||d_r (S A0)||_inf in Gronwall's
exponent); the rate lam^(N-2) at every index (A is proportional to lam^(N-2), W independent of lam); the headings of 0.4
and 0.6 and the README's ranges, which understated the record. Decision: N1* is claimed as PROVED. Every theorem the
proof rests on is deduced here or READ at source with its hypotheses checked; seven verifiers checked the proof and
every round of repairs, none finding a major gap; the last round found the proposition it read to hold, and the one
clause it restated is the form that verifier derived from a proof it had checked. That restatement and the three notes
are the only text no verifier has read after the edit, and the proof file says so. Next, by the instructions: the formal
response paper to Huneau and Luk's theorem, its title saying "proposed"; not begun; it waits for M, as the commission
asks for a report and a pause, and its release is M's decision.

**2026-10-20, to the report of D21 (N1* claimed as PROVED), verbatim:**

> Excellent work. Yes please, continue with the paper

**D22 (2026-10-20, session decision): the paper.** Begun as the instructions' section 9 asks: Markdown in the paper
folder, with a check script that re-derives its numbers independently of the proof's instruments (`response5.py`: the
exact reduction to 2+1 gravity with two free waves, the background's Ricci and Kretschmann scalars and the quantum
boundary, the domain's contractions, the constraints' principal part, each with a negative control). The outside sources
it answers were re-READ for the page numbers the paper cites (2026-10-20): Huneau and Luk, arXiv:1706.09501v1, Theorem
4.2 (p. 10), (1.3)-(1.4) (p. 3), the elliptic gauge (3.4)-(3.5) (p. 7) and Burnett's formulation (p. 1); their review
arXiv:2404.07659v1, Conjectures 1.1-1.2 (p. 2) and section 8.5, Problem 8.6 (p. 28); Touati, arXiv:2206.12318v4, Theorem
2.2 (p. 12), (2.9)-(2.10) (p. 10), section 3.2.2 (p. 20); Luk and Rodnianski, arXiv:2009.08968v1, Theorems 1.9-1.10 (p.
5). The paper claims only what the proof gives: part (i) of the counterpart on D_T with Cauchy data before the shell
reaches the hole (the instructions' route W item 4), the C^0 rate O(lam), bounded derivatives and weak convergence; part
(iv) and the limit are cited from the board's exact instruments; the O(lam^2) mean-mass rate and part (iii) for lam > 0
are computed numerically at two seeds and are listed as not proved. Item 442's verbatim words name the research tree;
the paper quotes them with that word elided and marked.

**D23 (2026-10-20, session decision): the paper written.** `paper/RESPONSE-HL-5D.md`, title proposed, with
`paper/response5.py` (R1-R6, every check passing and every control rejected, about 20 seconds). It states Huneau and
Luk's Theorem 4.2 verbatim (arXiv:1706.09501v1, p. 10) and answers it with Theorem 1 on D_T cap {tau >= tau0}, Cauchy
data on Sigma_tau0, as D22 set out. Found while writing, and carried into the paper rather than left in the notes:
(1) at equality, mu0 = sqrt(72) l5^2, the boundary x = 1 is the seed's horizon for v <= v_start and is null there:
g0^-1(dPhi, dPhi) = 1 - sqrt(mu/(sqrt(72) l5^2)) - r_q mu'/(2 mu) (R6), so it is spacelike exactly where mu >
sqrt(72) l5^2 or mu' > 0, and for g_lam, lam small, when mu0 > sqrt(72) l5^2 (a uniform margin and the C^0 bound of
Theorem E; deduced). hf_theorem5 F2's "inside the horizon the boundary's normal is timelike" is right; the theorem's
"mu0 >= sqrt(72) l5^2" admits the null case. (2) R1 was first written symbolically and did not finish in seven minutes;
it now works from exact 2-jets at three rational points (one second). (3) Two identifiers the proof cited without them,
READ 2026-10-20: [CD03] is Chrusciel and Delay, arXiv:gr-qc/0301073v2, (2.1) on p. 4; [AG22] is F. Angeles,
arXiv:2204.01179v3, the quoted sentence in its abstract (p. 1) and (9.6) on p. 24. (4) Touati's sections 3.2.2-3.2.3
begin on p. 20 and his Lemma 3.1 is on p. 21. (5) In the paper the angular variable is called zeta and the curvature
ratio x_K, since x is also the Cartesian coordinate. The comparison with Huneau and Luk, Touati, and Luk and
Rodnianski is written point by point; the paper names, as an instance in a five-dimensional class and not as an answer
to it, the large-data problem of Huneau and Luk's review (arXiv:2404.07659v1, Problem 8.6, p. 28).

**D24 (2026-10-20, session decision): the work M set after the paper.** The title becomes a statement answering the
question of the theorem, with the subtitle "The Formal Counterpart to Huneau and Luk". The paper goes to M's website
through the site-build session; a pull request is opened when the work is finished. The four items the paper listed as
not proved are taken in M's order of answer: (1) part (iii) for lam > 0, (2) the mean-mass rate, which is computed
before anything is claimed, since an order-lam mean of the two-scale expansion is already on record (ansatz5 A4,
R^(1)_v theta) and the rate may fail, (3) the data at past null infinity, (4) late-time settling and the application at
10 l5 attacked and reported as far as they get. Inline, one verifier at a time.

**D25 (2026-10-20, session decision): part (iii) for lam > 0 proved.** N1STAR-PROOF.md section 8, Proposition 8.1, with
`horizon5.py` (H1-H3, selftest 3/3, mutants 3/3). The outgoing expansion of the spheres {v, r = const} is a smooth
function of g, linear in dg; for g0 it is (2 r^2/(r^2 + mu)) 3 (1 - mu/r^2)/(2 r), with a simple zero at sqrt(mu). The
reason the weakly converging dg does not spoil it: the leading wave enters at order lam^0 only through the trace of
d_th W on the spheres, which vanishes because W(ell, .) = 0 and tr W = 0 (lead5 L5), and along a column the phase is
constant, so the r-derivative of a profile carries no 1/lam. With the remainder's C^2 bound (Theorem E, Step 1, K >= 6),
each column has at most one zero, exactly one within C lam of sqrt(mu) on the columns that reach across it, for
mu0 > sqrt(72) l5^2; at equality on the columns with mu(v) >= mu0 + delta1. The per-column statement is the one the
record's numerics check (hf_mirror5: "its zero in each column").

**D26 (2026-10-20, session decision): the eighth verifier, on the paper, and its findings seated.** One independent
read-only verifier checked the paper at 49d5898 with its own code (the reduction proved fully symbolically, Vaidya's
Ricci and Kretschmann in Eddington-Finkelstein coordinates with mu(v), the commutator (2.4), the boundary (3.1), the
constraints' principal part by another route, Proposition 6.5's induction) and re-READ the quotations against the saved
sources. No major finding; two minor and 21 notes, all seated as it proposed. (m1) The constants of the approximant
were cited to counterpart5 P1, whose scan is of a different gauge's test-field exponent: relabelled deduced (the
profiles are lam-independent, section 5.4), P1 kept for lam < l5/10. (m2) Lemma 6.4's tame clause was stated with an
inequality that does not give it: the inequality the proof gives, d_r Z + c0 ||a||^2_(H^(s''+2)) <= omega_0 Z + C
||F||^2_(H^s'') + C m_(s'') omega_s Z^(1/2), now stated; the verifier checked that Proposition 6.5's use holds and that
no frozen source term carries d_r a_i. Notes: HL's (1.3) box restored, its p. 2-3 locator, a dropped footnote marker
declared; Touati's Fourier-multiplier sentence p. 21; [CBCM10]'s page removed (unpaginated HTML); Luk and Rodnianski's
reverse statement is their Corollary 1.14, on a domain short in one null direction; the boundary spacelike only for
mu0 > sqrt(72) l5^2; nothing is claimed beyond Omega, not beyond x = 1; the g_lam margin -delta + C lam; Q's linear and
constant parts; k = 6 only; uniqueness among C^2 solutions; R1 made exact (symbolic 2-jets in normal coordinates of g3),
K for mu(v) added to R3, R6's controls run one at a time; z3-solver listed. The retitling M set (D24) is applied.

**D27 (2026-10-20, session decision): the mean-mass rate proved, by a symmetry.** N1STAR-PROOF.md section 8, Lemma 8.2
and Proposition 8.2, with `mass5.py` (M1-M4, selftest 4/4, mutants 5/5). The record's "mean mass" (hf_mirror5:
M_mean, the angular mean of the mass aspect at past null infinity after the shell) has as its counterpart in the domain
the five-dimensional Hawking mass of the spheres S_(v,r), equal to mu(v) for Vaidya (M1). After the shell only the
means remain, so the mass is mu + lam DM[m1] + O(lam^2). m1 need not vanish (ansatz5 A5 computes a nonzero order-lam
mean source in the Bondi-type gauge), but the record's two polarizations a quarter turn apart make the leading wave
odd under sigma (th -> pi/2 - th, phi1 <-> phi2) combined with the phase reflection s -> 3 pi/2 - s (M2; one
quadrature, or two in phase, is not), the two-scale operator is equivariant under that reflection with lam -> -lam
(M3), and sigma is an isometry of g0 fixing each sphere (M4); by the uniqueness of every stage, sigma^* m1 = -m1, and a
natural mass cannot see it: DM[m1] = 0. The identification with the mass aspect at past null infinity itself needs
the construction from there (D28).

**D28 (2026-10-20, session finding): the data at past null infinity, reassessed.** At D24 this item was taken as
provable by the method of Theorem E. It is not, as the method stands. On the past region {tau <= tau0} the domain is
infinite in time; the coefficients of the remainder's equation decay like r^(-3/2) ~ |tau|^(-3/2), which is integrable,
but the decomposition w = h + phi [d_th g1] that removes the 1/lam coefficient has phi accumulating along the ingoing
generators, and the crude norm bounds of section 4 turn the loop phi -> h -> s -> phi into a Gronwall growth like
exp(C |tau|^(1/4)) over the past, which no power of lam beats; without the decomposition the 1/lam coefficient gives
exp(C lam^-1 |tau|^(-1/2)), harmless only for |tau| >= lam^-2. The structure that should close it was found: along the
cone the r-derivative of phi is (1/2) P s exactly, with no accumulation, so the dangerous coupling (d_v d_th g1)(d_r
phi), of size r^(-3/2), acts on s directly; the coefficients multiplying the accumulating parts (phi, d_v phi, the
angular derivatives) decay like r^(-5/2) or faster, and the Psi transport is neutral for r^2 Psi. A weighted Theorem E
on the infinite past, with the decay in r of every coefficient and of every profile of the approximant solved from
past null infinity (the means included), would then be a separate theorem of the size of N1* itself. Not proved here;
the paper says so (section 8) and reports what it needs. M is told before any of it is attempted.

**D29 (2026-10-20, session decision): the two items attacked, as far as they go.** Late-time settling: READ at source
(alphaXiv, 2026-10-20), Ishibashi and Kodama, arXiv:hep-th/0305185v3 (Prog. Theor. Phys. 110 (2003) 901): "higher-
dimensional Schwarzschild black holes are stable with respect to all tensorial types of linear perturbations" (p. 16);
Holzegel, arXiv:0808.3246v1: "the evolution of (SU (2) x U (1))-symmetric vacuum perturbations of initial data for the
five-dimensional Schwarzschild metric finally converges in a suitable sense to a member of the Schwarzschild family"
(abstract, p. 1; Theorem 1.1, pp. 5-6), a cohomogeneity-two subclass of the T^2 class (one field B, 1+1 equations). An
earlier guess at Holzegel's identifier (0808.3605) returned an unrelated paper and was discarded. The waves here depend
on th and are outside that subclass. Deduced: after the shell the solution differs from Tangherlini of the final mass
by lam m1 + O(lam^2) with its first derivatives on Omega, so settling would follow from small-data stability of
Tangherlini in the class, once the solution is also built outside D_T; both are open. The application at 10 l5:
computed (response5.py R7), lam/L with L = K^(-1/4) the curvature length is 10 on x = 1 and 2.913 (mu = 100 l5^2),
0.921 (mu = 1000 l5^2) at the horizon: no separation of scales, so no high-frequency theorem reaches it.

**D30 (2026-10-20, session decision): the ninth verifier, on section 8 and the paper's new text, and its findings
seated.** One independent read-only verifier checked Propositions 8.1 and 8.2 and Lemma 8.2 at ee41dbb with its own
code: the background expansion by the Lie-derivative formula (mu' does not enter), the absence of an O(lam^0)
oscillation for the record's wave itself at the shifted phase with chi and a generic mean m1, the remainder's C^2
bound, the counting, M1-M3 independently, the equivariance of every stage (no choice breaks it; the record's own
Bondi-gauge terms of ansatz5 A4-A5 carry the predicted parities), the supports, and R7. No major finding; one minor and
nine notes, all seated. (Minor) Holzegel's SU(2) x U(1) class is not a subclass of ours, as D29 said: its squashing is
a dphi1 dphi2 term that the reflections exclude, so the two classes meet only in spherical symmetry (the waves are
outside it either way); corrected in the paper, and D29's sentence stands corrected by this entry. Notes: Theorem 1
item 6 holds for lam <= lam1; H2 is a sample profile, so H2b is added (`horizon5.py`, the record's wave at the shifted
phase with chi dv^2 and every T^2-invariant component of m1, symbolic in every function; 4/4, mutants 4/4); k_g carries
a positive normalising factor c(g); the naturality used is diffeomorphism covariance, M[S](phi^* g) = M[phi(S)](g); the
induced action of S on the stage unknowns (m_j, phi_j, gh_j) written out; "apparent horizon" for g_lam replaced by the
zero of the spheres' outgoing expansion; the mean mass of the spheres kept apart from the numerics' mass aspect at past
null infinity; the decay claim in the past-null-infinity assessment labelled as an assessment; the [Hol08] locator
made consistent. Two prose lines of sections 2-6 that began with "- " (and so rendered as list items) were re-flowed;
the words of sections 0-7 are unchanged.

**D31 (2026-10-20, session decision): M's three directions, and how they are read.** (1) The construction from past
null infinity is to be built and included (Theorem P, N1STAR-PROOF.md section 9). The route, from D28's structure: the
seed region {v < v_start} is exactly the seed for the solution (its past-directed causal curves cannot leave it while
the metric there is the seed, so the remainder vanishes there by uniqueness), which removes the near-hole region from
the past estimates; on the rest of the past region r and |tau| are comparable and every coefficient decays; the
loops of the decomposition close with integrable kernels because the dangerous coupling (d_v d_th g1)(d_r phi) acts on
d_r phi = (1/2) P s, which does not accumulate; and the gauge vanishes for the limit solution because D(g_app) decays at
past infinity, so no constraints need solving there. What must be computed first: that the approximant has an expansion
near past null infinity in powers of r^(-1/2) without logarithms (a transport source of order r^(-5/2) would make one;
the leading wave's own transport is what removes it). (2) "The copper study" is read, until M corrects it, as the
SOURCE work carried at copper: seed_escape.py (linear scattering of the shell off the five-dimensional hole through
Kodama and Ishibashi's barrier, computed for the copper README at several seeds) with p2_matter.py (copper's molecules
and solids under the laws of the other positions); the first bears on late-time settling. (3) The Navier-Stokes
recommendation, for the wavelength 10 l5, is read as the computer-assisted method the Alpoge-Buckmaster Boussinesq
paper cites for the regime without a small parameter (Chen and Hou, "II: Rigorous Numerics", arXiv:2305.05660, cited
there as [4]): existence near a computed solution at a fixed wavelength, from a rigorous bound on its residual and on
the linearized operator. Order of work: (1), then (2) and (3).


**D32 (2026-10-20, session decision): Theorem P built (N1STAR-PROOF.md section 9; `past5.py` P1-P7, 7/7, mutants
7/7).** The construction from past null infinity is written out as a theorem: on P = {tau <= tau0, |x| >= a, v +
kappa t^(-1/4) <= V_P} (outer boundary spacelike with a margin decaying like t^(-5/4), P1), the seed region is exactly
the seed (Lemma 9.2); the stages of the approximant are solved with nothing coming in from past null infinity, each
with an explicit leading term in r and a remainder half a power better (classes L_p, O_p; Lemma 9.7, P2-P5), and the
residual is in E_3; the remainder is controlled with rotations as commutators (P6; Sobolev gains t^(-3/2)). The D31
expectation "an expansion in r^(-1/2) without logarithms" holds in this form: every source is r^-3 times a function
plus a better remainder, so no r^(-5/2) source (the logarithm of P4) ever occurs. One obstruction found while writing:
in norms, the auxiliary Psi of section 3.3 is transported with growth r^2 and forced by r^-1 times first derivatives,
so each unit of log t costs a constant factor (the true Psi has a cancellation that norms do not see). It is met in
two ways. For the stages, by subtracting the explicit leading terms first, after which every forcing integral
converges. For the remainder, by splitting the past at t = lam^-2: before it the 1/lam coupling integrates to a
constant and no decomposition is used (Proposition 9.8); after it the decomposition runs over an interval of length
lam^-2 with weights (T/t)^beta0, at a cost lam^(-2 beta0) with beta0 independent of K (Proposition 9.9), absorbed by
taking the approximant to order N = K + 4 + ceil(4 beta0). The limit is vacuum because D(g_app) decays at past null
infinity (D_0 = 0 by transversality and trace, D_j in E_2), so the energy of D tends to zero there and Lemma 9.5 gives
D = 0: no constraints are solved on this route. Its radiation field at past null infinity is lam [W_TT] exactly, the
record's F and G at every lam. The mean mass at past null infinity: P7 computes the sphere mean of the flux density of
that field exactly. **A correction of the session's own expectation:** it was taken to be (2/9) A^2 (env^2 + lam^2
env'^2), and the first form of P7 failed; the computation gives that plus a second harmonic, (2/9) A^2 [-(1/2)(env^2 -
lam^2 env'^2) sin(2v/lam) + lam env env' cos(2v/lam)], so the integrated flux oscillates by O(lam) while the shell
passes and exceeds mu by exactly (2/9) lam^2 A^2 int env'^2 + O(lam^3) after it. Turning that into a statement about
a mass at past null infinity needs a five-dimensional mass law there and an expansion of g_lam beyond the r^-2 the
estimates give; that stays OPEN (section 9.5). Theorem P is not yet read by a verifier.

**D33 (2026-10-20, session decision): the two attacked items built on M's directions (N1STAR-PROOF.md section 10;
`settle5.py` T1-T4, 4/4, mutants 4/4; `paper/response5.py` R7 extended).** Settling, on the copper study (read as
seed_escape.py, the black-hole strand; a locator found no README for the study as a whole and no correction of D31's
reading, so the reading stands until M corrects it): the class carries no vector-type perturbation and no linearised
rotation (T1); the copper study's barrier is exactly the tensor-type potential of Cardoso, Lemos and Yoshida (T2);
evolving it, and the scalar-type potential, in time reproduces their l = 2 continued-fraction frequencies to 1% (T3);
the least-damped mode of the class, scalar-type l = 2, has e-folding time 3.905 r_h, 39-124 l5 at the study's seeds
(T4). READ: Hung, Keller and Wang (arXiv:1809.05144v1) prove tau^-2 energy decay of the master quantities in dimension
six and below, the l < 2 part pure gauge plus linearised Myers-Perry, and leave the metric components open; Schlue
(arXiv:1012.5963v1) the same rate for the scalar wave. So linear settling holds in the class at the level of the
gauge-invariant quantities; nonlinear settling stays open (its reduced problem is 2+1-dimensional, like Klainerman and
Szeftel's polarized axisymmetric case in four dimensions). The wavelength: the Navier-Stokes direction is read at
source as Alpoge and Buckmaster's programme of September 2026 (a locator and an extractor read their Boussinesq paper
and the announcement): layers of exact waves with amplitudes solving ordinary differential equations on locally linear
backgrounds; Chen and Hou's rigorous numerics is cited there and is not part of their proof. **D31's reading (3) is
corrected accordingly.** What the method would change here is the parameter, lam/r in place of lam/L: 1.00, 0.32 at the
horizon and 1.85, 1.04 on x_K = 1 (R7), small nowhere; and its wavelengths are chosen, while 10 l5 is prescribed. The
finite-wavelength question stays open, with the route stated (a certified computed solution); the paper's section 8
items carry both.

**D34 (2026-10-20, session finding): a tenth verifier on Theorem P; one major gap, repaired (N1STAR-PROOF.md Lemma
9.4b, Proposition 9.9; `past5.py` P8).** The verifier read section 9 whole and ran past5.py (7/7, mutants 7/7, P7's
integration by parts re-derived by hand). It found the far region, the decay counting, the gauge argument, the
radiation field, uniqueness and section 9.5 to hold, and one MAJOR gap: in Proposition 9.9 the forcing of Psi's
transport omitted the commutator [box~, P] s, which the mollifier's shift makes of size ||d s|| with no decay in t;
with it the near-region loop grows like exp(c t^(1/4)), which no power of lam absorbs. Its proposed repair was checked
before use: P is the convolution followed by a radial shift, which in (tau, v, xhat) is v -> psi_tau(v) with psi
depending on tau only through Delta(tau), so L0 (= d_tau at fixed v) commutes with it up to O(lam h'); and with box~ =
-(1 + mu/r^2) L0^2 - 2 d_r L0 + (3/r) d_r + r^-2 Deltaring, the commutator is exactly -L0(2 (psi' - 1) C d_v g) plus
terms with factors 1/r, mu/r^2, lam h' (P8, exact for every psi independent of tau; its control, psi depending on tau,
fails). So Psi' := Psi - (1/2) X_s, X_s = 4 lam sigma_v C(d_r M s), is transported with a decaying forcing, and
Proposition 9.9 is rewritten for it. The minor findings are seated: the transports are commuted with lam d_tau, lam
d_r and Omega, which commute with L0 exactly, so their growth rates do not rise with the order (F2); beta0 depends on
the bounds of g0, g1, g2 only, not on N (F3); the smoothness of the limit by tame linear estimates at fixed lam (F4);
the hierarchy of constants in (9.7) and the convergence of the stage solutions with O(1) data for f (F5); Data(w) <= C
lam^-1 N_P (F6); Lemma 9.5's bound on P+ (F7); four wording points (F8). The repair has not been read by a verifier:
Theorem P is not claimed as PROVED, and the supplement's status lines say so. The earlier text was merged with PR #59
as "not yet verified"; nothing there claimed it proved.

**D35 (2026-10-20, session finding): an eleventh verifier on the repair; Theorem P PROVED.** The verifier read section
9 after D34, ran past5.py (8/8, mutants 8/8) and rebuilt the commutator independently with mu = mu(v) and psi =
psi(tau, v). Verdict: the repair closes the gap and Theorem P holds as stated; every step of D34's list and F2-F8 was
re-derived and found sound. Two minor findings and four notes, all seated: the coefficient of the angular derivatives
r^-1 Omega phi is E_(5/2), not E_(3/2), and D1 is taken as (d_tau phi, d_r phi, r^-1 Omega phi) with c0 = 0, 0, 1 so
that its top order closes; Lemma 9.4b's remainder with mu(v) and psi(tau, v) has exactly the four further terms the
verifier listed (mu(psi) - mu(v) and three with psi_t or psi_tt), each with a decaying factor, now stated and checked
in P8 (an exact polynomial identity on e^(a tau + b v), with two controls: the psi_t terms left out, the mu term left
out); the Z commute with the shift only up to bounded operators, which suffices; the data terms at tau_T are added to
every line of (9.9); the rate of p in Theorem A_P's convergence step is corrected; B and C are fixed so that the
constants close. These seated edits are the only text of section 9 no verifier has read after the edit.

**D36 (2026-10-20, M's direction): routes for the three open items.** M: "Still open, and stated as open in the paper: -
do some deep research on the web and suggest a method for closing these." The literature was read (alphaXiv; a search
for nonlinear stability of five-dimensional Tangherlini in a class depending on more than (t, r) found none) and one
method is proposed per item in ROUTES-OPEN.md; nothing is claimed proved. Mass at past null infinity: the five-
dimensional Bondi mass law is published (Tanabe, Tanahashi and Shiromizu, arXiv:0909.0426, (28)); with both reflections
it is the class's ansatz with C = 2P, and time-reversed its density is exactly P7's, (4/3)(p1_v^2 + p1_v p2_v + p2_v^2)
(routes5.py Q2; Q1: five-dimensional Vaidya has R_vv = 3 mu'/(2 r^3)); what remains is g_lam's expansion at I^- to their
order, by Theorem P's transport iterated, the r^-2 term of C vanishing because it is constant in v and zero on the seed.
Ten l5: a posteriori existence, Theorem E with certified numbers (Chernyshenko-Constantin-Robinson-Titi; Morosi-
Pizzocchero's control inequality; Reiterer-Trubowitz in general relativity), on the 2+1 system, decided first by the
growth factor exp int K over D_T. Settling: Hintz's generalized wave map gauge route (arXiv:2606.28253, full subextremal
Kerr, 2026) in the class, whose reflections and T^2 leave the mass as the only final parameter; first milestone, linear
stability in wave gauge within the class.

**D37 (2026-10-20, M's direction, "all 3 please, proceed with them in order"): the mass at past null infinity, Theorem
M.** Step 0 first: the numerical solver's mean-mass offset after the shell fits c lam^2 with c = 0.4568 and 0.4569 at
lam = 0.0125 (mu0 = 100 and 1000 l5^2), against the law's (2/9) int env'^2 = 5 pi^2/108 = 0.45693 for its sin^4 envelope
on [1/2, 7/2]: within 0.05 %, converging as O(lam) from 0.4589 and 0.4577 at lam = 0.05, 0.025 (bondi5.py B4,
response5.py R8). This compares the law with the solver's own integration of it (its mass aspect's rate is fixed by E_vv
= 0 at past null infinity), not with g_lam. Then the theorem, section 11: at fixed lam the far region of Theorem P is a
neighbourhood of past null infinity on which g_lam - g0 has an asymptotic expansion in r^(-1/2) to any order (Lemma 11.2
gains half an order per step by Theorem P's own energy estimate, and the remainders gain a full order under ell because
the wave equation is a transport along the outgoing generators for them, which reach the seed in a bounded parameter
length); Bondi coordinates are built on g_lam as in He and Lindblad's construction at future null infinity (the eikonal
transport has an r^-2 source because the first-order wave is transverse to ell), with the leading angular coefficient
untouched (Proposition 11.2, bondi5.py B2); and the five-dimensional Bondi hierarchy (Tanabe, Tanahashi and Shiromizu
2009, (28)) is recomputed in the class with every coefficient general as truncated Laurent series in s = r^(-1/2) (B1,
about a minute): b3 = b4 = b5 = 0, b6 = -(1/4)(p^2 + pq + q^2), u3 = u4 = 0, u5 and w3 = -(2/3) div u5, d_v a_i = 0, and
R_vv at s^6 the law d_v M = (4/3)(p_v^2 + p_v q_v + q_v^2) + (2/3) div(d_v u6), pointwise once a_i = 0, which the seed
gives. The Hawking mass of the Bondi spheres tends to the mean of M (B3). So the mean mass at past null infinity is
mu(v) + O(lam) in the shell and mu + (2/9) lam^2 A^2 int env'^2 + O(lam^3) after it, for g_lam: the paper's section 8
item closed; Theorem 3 in the paper. One correction of the session's own guess in passing: the areal radius's s^4
coefficient carries the divergence of the angular shift, rho_4 = tr_S G_4/6 - (1/3) div ϑ_4, as B2 found when the
guessed formula failed. Not claimed: uniformity in lam of the expansion beyond its leading term, which the law does not
need. Not yet read by a verifier.

**D38 (2026-10-20, M's direction, the second of the three): the go/no-go at 10 l5, measured.** ROUTES-OPEN.md section 2
asks first for the growth factor exp int K dv of the computed solution over D_T, non-rigorously. growth5.py runs the
solver of hf_mirror5.py on hf_core5's own domain (seed 1, A = 1, the record's envelope, the slice continued to the core
boundary x_K = 1: y = 1.361 for mu0 = 100 l5^2 and 1.815 for 1000 l5^2) at lam = 10 l5, that is lam/sqrt(mu0) = 1.000
and 0.3162, recording at every step two measures of K (the radiation field's own rate, and the sup of the first
derivatives of the five dimensionless departures from the seed in the Bondi chart, fifteen maxima kept apart), the
first v at which the scheme's premise fails (a second zero of the round spheres' outgoing expansion in some column, or
the core boundary untrapped), and, from a second run with A -> A(1 + 10^-3) on the same fixed step, the
finite-difference amplification of the data's difference into the slices. At mu0 = 100 l5^2 the premise fails at
v = 1.4516 (Ny = 20) and 1.4508 (Ny = 28), before the shell's peak at v = 2: the expansion acquires a second zero and
within 0.2 the boundary's W changes sign (its value +19 at v = 1.75 in a first trial), the mean mass aspect runs away
and the slice solve fails at v = 1.69-1.75. The time is the solution's in the scheme's gauge, not the grid's. The wave's
metric amplitude at the core boundary there is lam A r^-3/2 = 2.5, beyond the high-frequency regime hf_mirror5 X9
recorded as ending near 1.2; up to the break, int K_v dv = 0.52 (exp 1.7) and the amplification is 1.00. The record's
own regime, lam = 0.1 at mu0 = 100 l5^2, serves as control: complete, int K_v dv = 1.93 (exp 6.9), amplification 1.71.
The mu0 = 1000 l5^2 pair, and what the whole measurement decides, are D41.

**D39 (2026-10-20, M's direction, the third of the three): the linear milestone in the class.** ROUTES-OPEN.md section
3's first milestone L1 asks for linear stability of five-dimensional Tangherlini within the class with decay of every
metric component. What [HKW18] leave to "a suitable choice of linearized gauge" is, in the class, already written in
Kodama and Ishibashi's master-equation paper (hep-th/0305147, READ): for every scalar mode l >= 2 the gauge f_a = 0 =
H_T exists, and in it the metric components are their (3.14), the master field and its derivatives to order two with
coefficients bounded on r >= r_h uniformly in l; the tensor type is its own master field; the class has no vector type
and no l = 1; the l = 0 part is the mass shift. So every metric component of a perturbation in the class settles, in
that Regge-Wheeler-type gauge, to a change of mass at [HKW18]'s rate tau^-2 in energy with the loss of two derivatives
(Proposition 10.1, deduced from READ, section 10.3). Not L1: the gauge is not the wave-map gauge of the nonlinear
problem, and the pure-gauge passage between them (the zero-frequency analysis) is open, as it was in four dimensions.
The computed companion ROUTES-OPEN.md asked for: settle5.py T5, no growing mode for l = 2..10 in either type (the field
on a fixed region falls by five to fourteen orders within 150 r_h of the launch; the sign-reversed potential grows), and
T6, the late-time tail of the l = 2 master fields, 7.05 (tensor; 7.03 at half the step) and 7.06 (scalar) on [550, 700]
r_h measured from the launch and approaching 7 from above, 11.5 at l = 4: Cardoso, Yoshida, Dias and Lemos's t^-(2l+D-2)
for odd D (hep-th/0307122, READ; their D = 5 numerics 7.1 and 11.4), the flat five-dimensional Green's function's tail
and not the hole's. A first measurement with the time origin at the run's own t = 0 read 2.65 from the same points; the
control keeps that mistake visible. Not yet read by a verifier.

**D40 (2026-10-20): the twelfth verifier, on Theorem M.** One independent verifier read section 11, bondi5.py (ran
`--verbose`, 4/4, and `--mutants`, 5/5) and the paper's Theorem 3: "holds with the gaps listed", no major finding, five
minor, four notes, every attack it tried recorded as held. The five, each repaired in place: (1) Lemma 11.2 claimed the
ell-gain at every order m from a hypothesis without ell-derivatives of the source; the lemma now carries (H_m), and at
J = 3 the gains are proved by induction on m, the case m = 1 needing nothing and supplying ell u_1 in E_3 for the next.
(2) "u_1 in E_2 with all its derivatives" rested on Theorem P, which controls four; Lemma 11.0 gives every order at
fixed lam by commuting on the far region, the data on the null hypersurface {v = v_start} being zero. (3) The
contraction building v_B lost a derivative through eps(dů); v_B is now built by characteristics, the null geodesics of
g_lam asymptotic to the background's generators (an ODE contraction, no loss), and (11.9) is then an identity it
satisfies, from which the expansion follows as before. (4) B1's ansatz started b and U at s^3, so b_2 = 0, which the
chart does not give (e^{-2b} = 1 - (d_v C4/2) s^2 + ...), was assumed; B1 now runs the orders below the waves' first:
R_ss at s^-1, s^0 read -12 b_1, -24 b_2 and R_sth at s^-2, s^-1 read -(7/4) u_1, 3 b_1 u_1 - 3 u_2, so they vanish by
the equations (Proposition 11.3(0)). (5) G_k's coefficient is 2/(k - 3), not 2/(k - 4). The notes: the J = 3 source's
sign and argument; the areal condition's coefficient is 6 rho_k (the d_r r_B factors cancel), so it is algebraic as
stated; R_rr's orders are s^7..s^10; "derivatives in s raise the order" is false as written and is replaced by what
holds (d_r raises the s-order by two, v- and th-derivatives preserve it, and the s^6 equation's content is read off).
The ninth, that the solver's M = -w_y|_{y=0} was not independently checked, is covered by 11.4's own caveat. The
repairs are not themselves verified.

**D41 (2026-10-20): the go/no-go at 10 l5, the second seed and the verdict.** At mu0 = 1000 l5^2 (lam/r_h = 0.316, the
core boundary at r = 0.30 r_h where the wave's metric amplitude is 1.9) the record's scheme fails its premise as it did
at 100 l5^2: the round spheres' expansion acquires a second zero at v = 1.5825 (Ny = 24; the Ny = 28 and 20 runs to v =
1.75 agree, D43), W at the core boundary turns positive at v = 1.680 and the slice solve fails at v = 1.704, before the
shell's peak. To the break, int K_v dv = 0.75 (exp 2.1), int K_all dv = 12.3 (exp 2e5, d_r of W - W_V at the deep
boundary), amplification 1.00; the K referenced to Vaidya at the Isaacson mean mass rather than to the seed, after a
first run let the shell's own mass gradient dominate (int K_all dv = 12.6 at lam = 0.1, 8.8 of it the mass term's d_r;
the control now reads 8.77 with d_v of W's oscillating part the largest). The verdict (section 10.2): no approximant on
D_T at 10 l5 comes from the record's own scheme at either seed -- the core boundary x_K = 1 is not trapped throughout
the passage there, so the record's premise that the exterior is fixed by its own data fails, and step 2 of the route
must be re-posed with an inner boundary that stays outflow; and the sup-norm Groenwall factor is no measure of the
growth (1e3 to 1e5 against an amplification of 1.0 to 1.7), so the certified argument would need the propagator's norm.
growth5.py pins the seven runs (G1-G4) and reads them back; the run files are intermediate and `--merge` keeps one
trimmed data file. Not read by a verifier.

**D42 (2026-10-20, M: "evaluate what is still open, execute more deep research ... then work them to completion"):
the harmonic gauge in the class.** The literature was read again at source: Hung's four-dimensional even part in the
harmonic gauge (arXiv:1909.06733) is the template for L1 -- the Lichnerowicz equation under the gauge, the gauge
vector to the Regge-Wheeler gauge solving the tensorial wave equation with the Zerilli source, the l = 0 sector's
stationary one-form W* and linearly growing gauge-fixed mass change K*, and tau^(-2+) decay for the rest -- and nothing
of it exists in five dimensions. wavegauge5.py computes every explicit object of that structure on five-dimensional
Tangherlini in the class (section 10.4, Proposition 10.2): the Lichnerowicz identity and Gamma[pi_X] = box X (W1); the
tensor type is in harmonic gauge already (W5); the scalar gauge vector's three 1+1 equations per mode with the master
field as source (W4, l = 2 and 4); W* = dt/r^2 + sqrt(mu) dr/(r^3 f), regular at the horizon (W2); and K* = K +
pi_{W**} with A and B explicit, harmonic, linear in t (W3). What L1 still needs is the decay estimate for that system,
Hung's sections 5-8 in five dimensions; it is named and not attempted. Not read by a verifier.


**D43 (2026-10-20): the go/no-go at 10 l5 finished -- the grids, the deeper excisions, the criterion, the re-posing.**
The Ny = 28 and 20 runs at mu0 = 1000 l5^2 agree with Ny = 24 (break 1.5829, 1.5825, 1.5825; D41's forward reference
points here). The breakdown is read by a persistence criterion -- a second zero of the expansion holding over 0.01 in v,
or W >= 0 at the boundary (growth5.breakdown): a single-step excursion of the root count at v = 1.4516 had set the first
seed's figure, and the persistent figure is 1.500 (Ny = 20) and 1.496 (Ny = 28); both are stated in section 10.2. Deeper
excisions do not help and fail earlier: y = 1.6 (r = 0.39 r_h) at the first seed breaks at 1.410, W >= 0 at 1.455, the
solve fails at 1.556; y = 2.0 (r = 0.25 r_h) at 1.353, 1.362, 1.370; y = 2.2 (r = 0.21 r_h, Ny = 16) at the second seed
at 1.524, 1.558, 1.559 against 1.583, 1.680, 1.69 (G5, three runs pinned). The untrapping is of the seed's interior in
the scheme's gauge, from the inside outward, and the exterior of the event horizon is unaffected; D41's causal sentence
("the exterior is no longer fixed by its data") is narrowed in 10.2 to the region between x_K = 1 and the apparent
horizon. The question is re-posed as the characteristic initial value problem in double-null gauge, where Luk's theorem
gives local existence without smallness ([Wu26] Theorem 2.1, READ) and [Wu26]'s Theorem 2.2 is the a posteriori
structure; not built. K_all is now referenced to Vaidya at the Isaacson mean mass and U is carried as r U (the first
K_all was dominated by the seed-referenced mass gradient and mixed dimensions), and the amplification run is paired with
its own base (growth5.partner). One rule slip is recorded: a process was once addressed by `pkill -f` with a pattern
instead of by its PID; it killed the issuing shell and the selftest it named, nothing else, and was not repeated. Read
in part by the thirteenth verifier (D44). [D45 withdraws this entry's causal reading: the stored samples do not give the
direction of the untrapping, the zero of W moves inward, and nothing is said of the event horizon.]

**D44 (2026-10-20): the thirteenth verifier -- D38-D41, the repairs of D40, sections 10.2 and 10.3.** Two major findings.
(1) Lemma 11.0 ran Lemma 9.5's identity on the region between {v = v_start} and Sigma_tau, which is unbounded toward past
null infinity, where the flux of d^gamma u_1 is known to vanish only at the orders Theorem P controls (k = 6): the
twelfth verifier's gap was moved, not closed. Repaired by running the identity for each approximating solution g_n of
Proposition 9.8 on P cap {tau_n <= tau' <= tau}, the region of (9.8)'s own identity, where the data on Sigma_tau_n are
the approximant's residual, explicit, with constants independent of n, and passing the bounds to the limit by
Arzela-Ascoli; the sup-against-L^2 bookkeeping is written (floor((N + 2)/2) <= max(4, N - 3)). The verifier proposed a
finite derivative budget instead; k = 6 is fixed in Theorem P, so that route would re-run section 9 at a higher k, and
the one taken keeps every order. (2) Section 10.2's break time at the first seed, 1.4516 / 1.4508, was a single step of
the root count on both grids, and the amplification 1.00 was sampled before the field had grown: the grid agreement
supported a transient, not a persistent second zero -- as D43's criterion had found the same day. Nine minor findings and
notes, all seated: Proposition 11.2(i)'s nullity argument used the transverse Jacobi field d_{v0} gamma with the false
g0(ell, d_v) = 0 (now gamma' and d_{xhat0} gamma only, with the limits in E_1) and called -(2/r) xi' a Lipschitz
perturbation (it is the unperturbed angular operator); Proposition 11.2(iv) had e^{-2b} = 1 + 2 d_v ů (the factor is 1,
as B2 computes); "an order" is one power of r, two of s, in Theorem M(a) and Proposition 11.3's hypothesis; Proposition
10.1(iii)-(iv) hid a factor H ~ l^2 in Phi~ (the two derivatives lost are orbit-space for F_ab and angular for F) and
left the l = 0 gauge unfixed (h_0 = c K, now stated); the even-l claim for the tensor type is not needed and no longer
made; T5's region r* in [-20, 50] was covered by the computed slice only to tau = 175 at T = 120 (now T = 170, covered to
275, the checks restricted to the covered range, the figures unchanged to two digits), and its verdict is a finite-time
observation (rates above 0.08/r_h excluded); T6's "approaching 7 from above" is origin-dependent at that level (the
origin shifted by the launch radius gives 6.89 and 7.23; that the pair brackets 7 is now checked); 10.2's "ceases to be
trapped" and "ceases to be outflow" are given one meaning each, and the amplification is called the lower bound it is.
Open: the literature identifications ([KI03] (3.13)-(3.14), [HKW18] (169)-(186), [CYDL03] (14)) could not be re-fetched
by the verifier (403) and stand as READ by this session. Attacks that held: Lemma 11.2's coefficient 2/(k - 3) and G_4 =
2 int S_3, the induction at J = 3, Proposition 11.3(0) with its controls, the ODE classes of 11.2(i), 10.3's regularity
at the horizon and the absence of l = 1, settle5 6/6 with mutants 6/6, growth5's fields against hf_mirror5's form and
every figure of 10.2 from the pinned data, no line over 121 characters, no model identifier. The repairs of this entry,
D42's section 10.4 and D43's deeper excisions have not been read by a verifier.

**D45 (2026-10-20): the fourteenth verifier -- D42-D44, the repairs of D44, sections 10.2-10.4.** Verdict: the
mathematics repaired in D44 holds. Lemma 11.0's new argument closes the thirteenth verifier's gap rather than moving it
(the region is bounded, its boundaries Sigma_tau_n, Sigma_tau, B and {r = a} where u vanishes; the data on Sigma_tau_n
are the explicit E_2 part of g_app - g0 - r^(-3/2) G_3 at C t_n^(-1/2) and the residual's derivatives at C t_n^(-3/2);
the bookkeeping inequality is the right one; the pointwise bound is uniform in n and in the point, compactness
extracting convergence only); Proposition 11.2(i)'s classes, Lipschitz constants and nullity argument are right (the
verifier recomputed Gamma[g0]^v_{rb} = 0, Gamma^th_{r th} = 1/r, Gamma^v_{th th} = -r, Gamma^r_{rv} = -mu/r^3 and the
three E_1 limits); e^{-2b} = 1 + d_v ů; every instrument passes and reproduces every pinned figure; the verifier's own
sympy agrees with wavegauge5 (and a second sample tensor at five random rational points gives residual 1e-133 against 69
for the sign mutant); the 21 md5 rows of Appendix D match HEAD. One major finding, in section 10.2's reading of the
data: at v = 1.5 (mu0 = 100 l5^2) the samples carry r_lo = r_hi = nan with nz = 2, which by hf_mirror5.horizon means a
column with no zero of the expansion -- no round sphere trapped there -- so the untrapped region was not enclosed by a
trapped one at the quoted time; in the strongest column W > 0 only for r >= 0.74 r_h (W < 0 on 0.54-0.66), so "r <= 0.9
r_h have W > 0" was false below 0.72; the zero of W moves inward with v (0.86-1.02 at v = 1.0 and 1.25, 0.66-0.74 at
1.5, the boundary at 1.516), the opposite of "from the inside outward"; the direction of the second zero cannot be read
from the data at all (q stored as its maximum, the zeros only when every column has one); and "the exterior of the event
horizon is unaffected" is the conclusion the same paragraph says it cannot make. Repaired: section 10.2, D43 (a
bracketed note), ROUTES item 2 and the paper's section 8 now state what the samples show and withdraw the direction, the
inner MOTS and the event-horizon sentence; `--run` records every zero per column from this commit (growth5.zeros_of),
the pinned runs predating it, the direction OPEN. Minor, all seated: "stays from 1.500" was false -- nz = 2 holds on
[1.500, 1.540] (Ny = 20) and [1.496, 1.545] (Ny = 28), lapses on [1.548, 1.661] and [1.549, 1.717], returns from 1.669
and 1.721; the break time stands (the W clause at 1.516) and the text says "holds and lapses"; a grid-independent nz = 2
on [1.4758, 1.4839] (0.008 in v) is excluded by the hold 0.01 by 0.002, so the hold's sensitivity is stated (1.500 for a
hold in (0.0082, 0.040], 1.476 below); D38, not D41, quotes 1.45; Proposition 10.1(iii) split the derivative count
wrongly -- F_ab carries the factor m through its trace -2 r F, the bracket of (10.1) being traceless (the count is
unchanged); Proposition 10.2(iv)'s "can settle only to c1 K* + c2 pi_{W*}" was Hung's Theorems 1.3-1.4 transposed
without their decay estimate, now conditional; the paper's Appendix D and the README misstated which programs import
from the tree (growth5 the solver, past5 lead5); doubled list markers from the last round's rewrap in the README, the
paper and ROUTES; "section 9.3" for 9.4 and a circular clause in Lemma 11.1's proof. Open: the Hung attributions (arXiv
403 for the verifier), as before. Attacks that held: the 12 pinned runs and every figure of 10.2 to the digits quoted;
settle5 6/6 and 6/6 with the coverage arithmetic and the origin shifts (6.89, 7.23) rerun; the T5 control grows 1.5e7 ->
3e144 on the covered window; wavegauge5 5/5 and 5/5 with W2-W5 recomputed independently (W5: Gamma[h_T]_j = 2H (div T)_j
identically) and W4's coefficients theta-free at seven rational angles.

**D46 (2026-10-20, M: "deep research this and propose a method to approach solving this and closing the nonlinear
settlings"): the decay of the gauge-vector system, and the nonlinear settling -- the route.** The literature READ at
source: [Hun19]'s architecture (seven components with a semi-positive potential matrix, Proposition 4.2; the gauge
vector to the Regge-Wheeler gauge by invertible angular operators; the triangular system (4.21)-(4.25) of scalar wave
equations with potentials, each treated by the vector field method under l_0(l_0 + 1)/r^2 + V >= 0, Appendix A; the l =
0 ODE and red-shift argument, section 8; W* and K*, (8.1), (8.39)); [HKW18]'s tools stated for a general
Regge-Wheeler-type potential (Definition 8, Lemma 13, Proposition 15, Theorems 16 and 18) and the reason the decay stops
at six dimensions (the near-horizon Morawetz positivity, section 9.3.2); [Sch13]'s scalar decay on Schwarzschild of
spatial dimension n >= 3 (Theorems 1-2, the photon sphere, the p-hierarchy on r^((n-1)/2) phi); [KI03b]'s Maxwell master
equation (5.20); [Hin26]'s nonlinear programme -- the generalized wave map gauge with finite-dimensional gauge sources,
the strong constraint damping (1.43) of [Hin26a], the two 1-form black boxes (section 1.4.1), the zero-energy nullspace
of Kerr with its second-order pole from translations and boosts -- and [Hin26c]'s tame estimates, in 3 + 1 for
concreteness (Remark 5.6) with the general-dimension indicial gap (0, n - 2) (Proposition 9.40); the 2+1 reductions
[KS17], [Hun15], [HL17]. One computed input, W6: the gauge-vector system of W4 is triangular -- seven exact identities
at l = 2 and 4: div(box X) = box_l(div X); (box X)_t = box_l X_t + (2 mu/r^3) F_tr; (box X)_r = d_r S - f^-1 d_t F_tr -
(k^2/r^2) Q_r; r (box X)_L = box_l(r X_L) - (2 k f/r) Q_r; the Maxwell t-equation; the equation of F_tr; and box_l(r
F_tr) + (4 mu/r^4) r F_tr = r d(box X)_tr + 2(d_t S - (box X)_t) -- so every rung is a scalar wave equation on
Tangherlini with a potential obeying Hung's (A.3) (zero for S, X_t and r X_L; -4 mu/r^4 for r F_tr, positive against
k^2/r^2 for r^2 >= 4 mu/k^2), X_r algebraic. What the class removes: translations and boosts (no vector is fixed by both
rotations), the vector type and rotations, l = 1; the final state is the mass alone. ROUTES-OPEN.md section 4 proposes
route A -- L1 by Hung's architecture in five dimensions, six steps, the four things that must be done rather than quoted
named (the Morawetz currents for the rungs' potentials, the r^(3/2) weights in the r^p identity, Hung's Proposition 4.2
in the class, the l = 0 argument) -- and route B, the nonlinear settling in a generalized wave map gauge after [Hin26]:
mode stability of the ungauged equation already in hand in every dimension ([IK03], [HKW18]), the 1-form operators with
W* removed perturbatively, a five-dimensional constraint damping as the first genuinely new object, a first-order pole
at zero energy where Kerr has a second-order one (deduced from the structure, not proved), [Hin26c] in 4 + 1; the 2+1
reduction (2+1 gravity with a flat-target wave map, the polarized U(1) analogue with two scalars) recorded and not
recommended; and the first step, W7: Hung's Proposition 4.2 in the class. The ROUTES reference line pointed [Sch10] at
the paper, which has no such entry; [Sch13] replaces it. wavegauge5.py W6 and its control (the sign of 2 mu/r^3 and 4
mu/r^4) pass. Nothing in the route is proved. Not read by a verifier.

**D46, addendum (2026-10-20, after the push of 995929a).** The run under `--l4` finished: all seven identities at
l = 4 pass and the control fails, 72 minutes for l = 2 and 4 with the control. The three places that said the l = 4
run had confirmed the first four and the equation of F_tr (the wavegauge5.py docstring, Prop 10.2(vi), ROUTES-OPEN.md
section 4.1) now state the full result. Not read by a verifier.

**D47 (2026-10-21, M: "The open item: - begin with Route A, if it fails, then we will pursue route B. AND Unread. The D45
repairs, the paper's Theorem 3 text, and the D46 route have not been read by a verifier. - send these to the verifier
please"): the fifteenth verifier, then route A's first step, W7, with its four-dimensional control hung4.py.**

*The fifteenth verifier* (the repairs of D45, the paper's Theorem 3 against section 11, the route of D46; sent before
the route work began, one at a time). Verdict: no blocking finding; the D45 repairs hold with repairs, Theorem 3 holds
(labels and numbers as section 11 earns them, Lemma 11.0 sound as repaired), the route holds as a route. Nine repairs,
seated: (1) a bullet of the paper's section 8 merged into the one before it by a doubled marker mid-line, which D45's
pass over line starts missed; (2) growth5.py's G1 docstring still said the second zero "stays from 1.500" where the
data lapse and return; (3) section 10.2 said W < 0 persists out to 1.61 r_h in the other columns -- the stored samples
put the outermost W < 0 at 1.26 r_h (Ny = 20; 1.22 at Ny = 28), the next grid point 1.61 has W > 0 in every sample;
repaired to the samples, and escalated here as a figure in repaired text the record did not support; (9) bondi5.py's
`--verbose` ran B1 and B2 alone, with no controls, no B3-B4 and no summary, and exited 0 -- a defect of the
instrument, not of the mathematics; it is a modifier of `--selftest` now, listing B1's and B2's sub-checks; (14) ROUTES
4.4(3) called the first-order pole at zero energy deduced: in the harmonic gauge of W1-W6 the t-linear zero-energy
state K* = t pi_{W*} + (stationary) with Gamma[K*] = 0 (W3) is present, the second-order structure, and the first-order
claim rests on 4.4(2)'s unconstructed five-dimensional constraint damping removing W*, not on the symmetry -- OPEN now;
and 4.2(ii) credited Kerr's second-order pole to translations and boosts where 4.1 (READ) gives it to the generalized
boosts; (15) 4.3(2), 4.3(6)(a) and 4.5 carried pre-W6 wording (potentials V_r and V_L, a wave equation for X_r, "finish
W6" as the first step) -- rewritten; (16) the paper's "reduces to known tools rung by rung" against the route's four
things to be done rather than quoted -- aligned; (17) one paper under two labels, [Sch10] in section 10.1 and [Sch13] in
the route -- [Sch13] everywhere; (18) the gauges of Johnson's paper and of Hung, Keller and Wang's were swapped between
the route and section 10.3 -- Hung, Keller and Wang in the Regge-Wheeler gauge, Johnson in the generalized wave gauge,
from the titles, the papers not re-fetched. Seven notes: zeros_of verified (the map r = (y_ex(1 - t0)/2)^-2, the roots
refined in the same column, the two new pins); growth5.py's import of hf_core5.y_core omitted by the README and the
paper (added); the paper's Appendix C listed verifiers to the thirteenth (extended); Lemma 11.0's induction written for
d^gamma only while its statement has Omega^beta (a clause added: Lemma 9.3(a) with the rotation energies, the commutator
absorbed as in 9.8(iii)); Lemma 11.1's mutual induction with 11.0 acceptable; Proposition 10.2 skipped (v) (renumbered);
response5.py line 431 at 126 characters (wrapped) and W6's docstring saying "exact" for three points to forty digits
(reworded). The verifier re-derived W6's identities 1, 2, 6 and 7 with its own Christoffels (to 1e-172) and the master
equation of r^3 P against [KI03b] (5.20) by hand, and ran every fast selftest. Not checkable by it: Hung's (A.3) sign
convention, the two papers' gauges, [Hin26]'s pole attributions (the proxy's 403).

*Route A, first step (M: route A first; route B if it fails).* 4.5 named W7, Hung's Proposition 4.2 in the class.
READ at source (alphaXiv, [Hun19] pp. 17-25, 70-71, 75-79): Proposition 4.2 writes the harmonic-gauge system as
box H = A H + B H + U H in seven components, U along nabla_L in rows 6 and 7 only, A_main + B_main self-adjoint with
r^2 (A_main + B_main + O) semi-positive per mode (Lemma 4.3, eigenvalues (l+a)(l+a+1), a = -2, -1, 0, 0, 0, 1, 2),
and the red-shift needing the nabla_L' coefficient non-negative in the regular variables H6', H7' (p. 23: 4M/r^2 and
2M/r^2); and Appendix C: each row is a combination of the Lichnerowicz components and of the harmonic gauge
condition. The instrument built for it -- the Lichnerowicz operator and the gauge one-form on the class's mode ansatz
with the harmonic kept symbolic, its equation S'' = -2 cot 2th S' - k^2 S applied, the angle evaluated exactly at two
Pythagorean points, every coefficient a rational function cancelled -- found, in this order: (i) in the orthonormal
frame the Lichnerowicz system alone is box v = T d_t v + M v with no d_r term, M symmetric, T the chain coupling
(h_00, h_01) and (h_01, h_11) at sqrt2 f'/f and (h_0th, h_1th) at f'/f; in the null frame this is -f' times the boost
weight as the nabla_L' coefficient of each component (-2f' on h(L, L), -f' on h(L, d_th), 0 on h(L, L') and the
angular part, +f' on h(L', d_th), +2f' on h(L', L')), the Teukolsky-type structure -- so the red-shift coefficient is
negative on the positive weights, and Hung's zero rows 1-5 could not be the Lichnerowicz operator alone; a
four-dimensional run in his components showed the same first-order terms in rows 1 and 6 (a first version of that run
used 2/r for the scalar operator's radial coefficient, 2/r - 2M/r^2, and showed spurious terms in rows 2, 3 and 5;
corrected before anything was recorded); (ii) Appendix C, fetched for the discrepancy, resolves it: the gauge
condition is admixed, and that is what removes them; hung4.py recomputes his seven rows from the Schwarzschild metric
and reproduces the printed A, B and U -- rows 1-5 as printed, row 7 as printed with (HG3) for the printed "(ME3)" of
its combination, row 6 as printed once its combination is read as f (ME3) + (M/r^3)(ME6) + (4M(r - 2M)/r^3)(HG2) for
the printed (ME2), M/r^2, 4M(r - 2M)/r^2 (the printed one leaves second-order terms), "nabla_L . r" read as r nabla_L
in row 7 and as nabla_L(r .) in row 6; two misprints, no finding about the theorem; 2/2, mutants 3/3; (iii) W7 in five
dimensions, wavegauge5.py: in his components with (1 - f)/2 = mu/(2 r^2) where his M/r is the same (1 - f)/2, the
admixtures 2 f f' Gamma_r (rows 1, 6) and k f' Gamma_th/r (rows 4, 7), box_l H = A H + U H with U = (2f'/f) nabla_L
(H6 - H1) and (f'/f) nabla_L (H7 - H4) only; r^2 A_main at k^2 = l(l+2) with the eigenvalues (l+a)(l+a+2), a = -2, -1,
0, 0, 0, 1, 2, the characteristic polynomial factored over Q[l]; A - A_main/r^2 = O(mu/r^4); in the regular variables
every coefficient regular at the horizon, rows 1-5 without first-order terms, rows 6', 7' with 2f' nabla_L' and
f' nabla_L', f' = 2 mu/r^3 > 0, and no nabla_L; l = 0 with eigenvalues 0, 0, 3, 8. Seated as Proposition 10.2(vi),
ROUTES 4.6 and 4.5 (the order now: Hung's Proposition 4.1 in five dimensions on this structure, an estimate; the rungs;
the growing source and l = 0; then route B's constraint damping), the README and the paper. Labels: computed; the
estimate OPEN; nothing proved. Two slips in the check's code, caught by its own failing against the standalone
computation before anything was committed: a positive assumption on the eigenvalue symbol defeats sympy's polynomial
comparison, and the row-6' zeroth-order correction needed its 1/f. Not read by a verifier: W7, hung4.py, the repairs.


**D48 (2026-10-21, M: "Continue with Route A"): Hung's Proposition 4.1 in five dimensions, deduced as Proposition 10.3 on
W7's structure from the identities of W8.**

*What was read.* [Hun19] at source (alphaXiv): section 2 (the ingoing chart (2.1), the wave operator (2.2), the red-shift
cut-off and vector field (2.6)-(2.7), the vector-field sets (2.8), the red-shift identity (2.13), the divergence theorem
(2.14), the norms (2.15)-(2.22)); Lemma 3.2 and Corollaries 3.3-3.5 (the Hardy inequalities); section 4.1 in full
(Proposition 4.1 and (4.1), the components, Proposition 4.2 and (4.3), Lemma 4.3, Lemma 4.4 with the current (4.5) and
its divergence, the J_{H,delta} current (4.6), the regular variables H6', H7' and the red-shift current (4.7) with (4.8),
the proof of Proposition 4.1 with the T-current (4.9), Remark 4.5 on l = 1 and l = 0); Appendix A ((A.1)-(A.11), the
class V(delta, R_null, l_0) and Propositions A.4-A.5). [Sch13]: the radiation field r^((n-1)/2) psi and its potential
((5.11)-(5.12), at n = 4 the weight s^(3/2) and V0 = (3/4 + 9 mu/(4 r^2))/r^2), (2.17)-(2.20), Proposition 3.1,
(5.8)-(5.17).

*What was computed (wavegauge5.py W8).* On the W7 system, in the rescaling Hhat = diag(sqrt2, 1, sqrt2, sqrt2, 2 n_S,
sqrt2, sqrt2) H that makes the leading matrix symmetric: (a) the radiation field Psi = s^(3/2) Hhat obeys d_u d_v Psi =
-f (Ahat + V0) Psi - f Uhat Psi, and V_inf = lim r^2 (Ahat + V0) has the eigenvalues (l+a+1/2)(l+a+3/2) -- at least 3/4
at every l >= 2 and at least (3/32) l(l+2): the zero eigenvalue Hung's leading matrix has at l = 2 is lifted by the 3/4
of the five-dimensional radiation weight, so the far-region estimate needs no Hardy inequality (his Corollary 3.3 at l =
2); (b) Uhat Psi = (2f'/f) nabla_L (Psi6 - Psi1) - (3f'/r)(Psi6 - Psi1) and (f'/f) nabla_L (Psi7 - Psi4) -
(3f'/(2r))(Psi7 - Psi4), the zeroth-order parts from the weight; (c) the p-current's divergence, his (4.5) with every
power of s lowered by one, flux s^(p-5) Psi . V_inf . Psi >= 0 at I^+; (d) the red-shift divergence at r = r_h: his
(2.13) with (1/(2M), 2/M) -> (2/r_h, 6/r_h) and three terms new in five dimensions, (1/r_h)|nabla-slash Q|^2,
(2c/mu^(3/2))|Q|^2 and (2c/mu) Q . Q_R, the first-order term entering as 2 Q_R . beta Q_R with beta = diag(0, 0, 0, 0, 0,
2f', f') >= 0; (e) the J_delta current's divergence, his (4.6); (f) the rough Laplacian of S^3 on the one-form S_th dth
and the traceless tensor S_AB, -(k^2 - 2) and -(k^2 - 6), so K = diag(k^2, k^2, k^2, k^2 - 2, k^2 - 6, k^2, k^2 - 2); (g)
A - K/r^2, its regular form and A - A_main/r^2 are of degree at most one in k and the regular form is finite at r_h, so
one angular derivative bounds them uniformly in l; (h) at l = 0, A0 - A0_main/r^2 = O(mu/r^4) and the rescaling
diag(sqrt2, 1, sqrt2, sqrt2) makes A0_main symmetric, V_inf with eigenvalues 3/4, 3/4, 15/4, 35/4. The three divergence
identities are formal: two components, the matrices symbols, the structure the same at seven. Control: V0's sign reversed
and L-bar for L in J^p. The selftest is 8/8 in about seven and a half minutes, the mutants 8/8 in about six minutes; the
l = 0 matrices are cached from W7, which W8 reuses.

*What was deduced.* Section 10.5: the setting and norms of [Hun19] section 2 with (2M, 9M/4, 5M/2, 10M, M) -> (r_h, 9
r_h/8, 5 r_h/4, 10 r_h, r_h), M^-2 -> mu^-1, the radial weights lowered by one for the measure r^3 dr; Proposition 10.3,
his (4.1) with M^-1, M^-3 -> mu^-1/2, mu^-3/2; the proof in his three steps -- the far region on the p-current plus
epsilon J_delta (Lemma 4.4), the horizon on the red-shift current in the regular variables with sigma > 18/r_h and then
large ((4.8)), the T-current in the regular variables and the sum ((4.9)) -- every identity one of (a)-(h), every
inequality Cauchy-Schwarz or a choice of epsilon, R_H, sigma; the remark on l = 0 (his Remark 4.5), which does not bound
h_{l=0}: K* grows. Constants not tracked. Not a decay statement: the right side carries h on [r_rs,H, R_null + r_h],
where Proposition 10.1's master quantities and the gauge vector enter; the rungs' Morawetz estimates (4.3(2)), the
growing source and l = 0 remain. Seated: N1STAR-PROOF.md 10.5 and the closing paragraph of 10.4; ROUTES-OPEN.md 4.5 (the
order: the rungs next) and 4.7; the README; the paper's settling paragraph, Appendix C and D, the retrieval table,
[Sch13] in its references.

*Slips, each caught before anything was committed.* The seven-component divergences in full exceeded the thirty-minute
background limit (exit 143) -- the identities are formal now, two components with the matrices symbolic, which carries
the structure and loses nothing the proof uses, the bounds on the matrices being (a), (b), (g); the first p-current
template had its cross term with the wrong sign (the residual was exactly twice it); the first horizon template lacked
the (1/r_h)|nabla-slash Q|^2 term; V0 enters the system with a minus sign, read off the radiation identity's residual;
substituting r = r_h before replacing the derivatives by symbols left Subs objects; the k-degree script first ran from
the scratchpad and could not import the instrument; Proposition 10.2(vi)'s text and W7's docstring called the quotient
wave operator box_l, (v)'s symbol with the angular term included -- a notational slip, repaired (A carries K/r^2 on its
diagonal, W8(f)); a first statement of the bound on Uhat used the row constants 4 and 6 where the vector bound needs 9
and 13; and the instrument's lines ran past 121 characters four times before the length was asserted in the edit itself.
The sixteenth verifier was sent on W7, hung4.py, W8 and Proposition 10.3 with the D47 repairs.

*The sixteenth verifier* (W7, hung4.py, the D47 repairs, W8 and Proposition 10.3; Hung's and Schlue's papers were
unreachable to it through the proxy, so every item 'against Hung' was checked against the record's quotations and its own
derivations; it re-derived (a), (c), (d), (e), (f), the spectrum, the bound (10.9) in structure and numerically to l =
60, and the flux signs, and ran every selftest: wavegauge5 8/8 in 7m25s, its control False, mutants 8/8, hung4 2/2 and
3/3, bondi5 --verbose as repaired). Verdict: no blocking and no major finding. Four minor, each seated: (1) Step 1's
J_delta cross term was bounded with Hung's four-dimensional power s^(-3-delta) and absorbed by 's^(-3-delta) <= s^(p-4)',
which is false for p < 1 - delta; the five-dimensional powers are s^(-8-delta) on the gradients and s^(-10-delta) on
|Psi|^2 (from Q = s^-3/2 Psi), absorbed for every p >= delta -- repaired, the conclusion unchanged; (2) (W8h) called the
(2c/mu) Q . Q_R term new in five dimensions and quoted Hung's c sigma/(8M^2): the same current in four dimensions has c
sigma/(4M^2)|Q|^2 and (c/(2M^2)) Q . Q_R (the verifier's derivation, and this session's, now hung4.py C3, 3/3 and mutants
4/4), so the Q . Q_R term is four-dimensional too and his print differs by the normalisation of c -- two new terms,
corrected in the proof, the route, the paper and here, the print recorded as read; (3) the paper's md5 rows for
N1STAR-PROOF.md, N1STAR-LOG.md and README.md were D47's -- refreshed; (4) the paper's Appendix C said D1-D46 -- D48. Four
notes, each seated: |G_eta|^2 is mu^-2 |(sqrt mu d)^{<= 1} H|^2, not mu^-1; the T part of the red-shift current carries
2c/r^2; Hung's 10M is 5 r_h, and the record keeps R_null >= 10 r_h and says so; dvol_3 on Sigma' is r^3 dv domega / 2 in
the ingoing chart's v (a constant, constants not tracked). Sound by its report: the three steps, the flux signs, the
thresholds, the sufficiency of the two-component formal identities for the seven-component system, W7's regular
variables, hung4.py's two misprint claims as internally consistent, the D47 repairs, the records' consistency. Not
checkable by it: Hung's and Schlue's text, hung4.py's transcription of the printed rows, the W6 --l4 run.

**D49 (2026-10-21, M: "Continue please"): the rungs. The Morawetz current for the Maxwell potential, and the estimates of
[Hun19] Appendix A in five dimensions for every rung of the gauge-vector system (Propositions 10.4-10.5; rungs5.py
M1-M5).**

*What was read.* [HKW18] at source (alphaXiv), section 7 in full (pp. 28-48: Definition 8 and the energy-momentum tensor
(88), the decay foliation 7.3, the Poincare inequality (98) with lambda = 2 on scalar potentials, Lemmas 9-10, the
T-energy comparison (111), the red-shift 7.8 with Lemma 11 'for any bounded radial potential', Theorem 12 with its
Gronwall-type proof, Lemma 13, Theorem 14, the Morawetz currents (119)-(123), the r^p current (125), Proposition 15 with
its proof, Theorem 16, Lemma 17, Theorem 18 with its dyadic proof), 9.3.2 (pp. 54-57: the n = 3 and n = 4 choices of f
and beta, the epsilon_0 and epsilon_1 splits, the g-current, the red-shift addition, the boundary terms at the horizon,
the remark that the construction fails for n >= 5), 10.4.2 and 10.5 (pp. 66-67). ROUTES 4.3(2) and 4.3(6)(a) named the
Morawetz multiplier for the Maxwell potential as the one thing to be done rather than quoted.

*What was computed (rungs5.py).* (M1) the Morawetz identity (123) at n = 3 for a scalar with potential and source,
re-derived from the current on the quotient with the measure r^3 (the source enters as G (F d_r* u + omega u/2)); (M2)
with [HKW18]'s n = 3 choice read in mu = 2M -- F = (1 - 2 mu/r^2)(1 - mu/(2 r^2) + mu^2/(5 r^4)), beta = 1/(2 sqrt mu),
their 1/2 being in units M = 1 -- and the angular term borrowed at k^2 = 8, the bulk coefficient W is -(y^3/40) Q(y)
mu^(-3/2), y = sqrt(mu)/r, with Q of degree ten and no root in [0, 1] by Sturm's count, Q(0) = -300: W > 0 on the
exterior, W >= r^-3/4 for the Maxwell rung and r^-3/5 for the free one, W(r_h) = 17/(4 mu^(3/2)) and 141/(20 mu^(3/2)),
F'/f = dF/dr = mu (25 r^4 - 24 mu r^2 + 12 mu^2)/(5 r^7) > 0 on the closed exterior, the angular coefficient (r^2 - 2
mu)^2 (10 r^4 - 5 mu r^2 + 2 mu^2)/(10 r^11); a scan over beta = b0/sqrt mu found the bulk positive for b0 in {0.3, 0.5,
0.707} and negative on part of the exterior for b0 = 0 and b0 >= 1 (the control uses 2); (M3) k^2/r^2 - 4 mu/r^4 >=
k^2/(2 r^2) on the exterior for k^2 >= 8, equality at r_h at k^2 = 8, and |V| <= 4/mu; (M4) V_inf = k^2 + 3/4 and the
remainder -7 mu/(4 r^4) (Maxwell), 9 mu/(4 r^4) (free), the p-current identity (10.7) with the source for one component;
(M5) the g-current identity. Selftest 5/5 in about half a minute, mutants 5/5.

*What was deduced.* Section 10.6. Proposition 10.4, the rung estimate: the N-current, the Morawetz current cut off at
R_null + r_h, and the p-current with epsilon J_delta in one divergence theorem, every bulk positive, no compact-region
term; the source norm (10.16) is the one this proof produces -- mu^1/2 int s^(p+1)|G|^2 in the bulk (the radiation weight
supplies the power, so the s-exponent is Hung's), mu int |G|^2 on the two slices and mu^(3/2) int |nabla_T G|^2 on a
compact region in r, both from an integration by parts in T where the Morawetz bulk degenerates in nabla_T u at the
photon sphere; Hung's degenerate |d G|^2 and |d_r G|^2 terms are not reproduced and the norm is said to be this proof's.
Proposition 10.5, the decay: [HKW18] Theorem 18's dyadic argument with the source weights of Hung's I_source, the samples
at p = 2 - delta-bar and p = 1 with an interpolation of the weights between them, the far part of F from E^0_{L,ang} by
k^2 >= 8 alone (their Lemma 17), the photon-sphere degeneracy lifted by the one-dimensional Poincare inequality in r with
T u and k u (their commutation with T and Omega), and the rate (1 + tau/sqrt mu)^(-2 + p + delta + delta-bar): one delta
more than [Hun19] (A.10), the cost of controlling F between the dyadic samples with (10.17) itself (its right side
carries E^delta, interpolated, hence the loss) rather than with a separate boundedness theorem; said so in the statement.
Two readings of [HKW18] recorded: Proposition 15's hypothesis a_0 > 0 is stronger than its proof uses (a_0 bar = a_0 +
3/4 > 0 at n = 3, which the rungs' a_0 = 0 satisfies -- the 3/4 of Proposition 10.3's V_inf), and their beta = 1/2 is
dimensionful. Seated: N1STAR-PROOF.md 10.6 and the closing paragraph of 10.5; ROUTES-OPEN.md 4.5 (the order: the growing
source, then l = 0) and 4.8, [HKW18] in its references; the README; the paper. Labels: computed, deduced (constants not
tracked), READ; nothing proved. The seventeenth verifier is sent on section 10.6 and rungs5.py; its verdict follows.

*The seventeenth verifier (2026-10-21), and the repairs.* Verdict: three major findings, eight minor, two notes; the
instrument sound (an independent sympy derivation of M1-M5 from scratch reproduced every identity, polynomial and
constant), the arithmetic of 10.6 checked by hand, the records' md5s matching. The majors, each repaired the same day:
(1) the angular term was spent twice at l = 2 -- (M2) borrowed the whole of it into W through k^2 u^2 >= 8 u^2, and (b)
then used it again for the epsilon_1 split, the g-current's absorption and (10.21); at k^2 = 8 the displayed inequality
was false off the photon sphere. Repaired by borrowing half: W := W0 + 4 F (1 - 2 mu/r^2)/r^3 = -(y^3/40) Q(y) mu^(-3/2),
Q of degree ten with no root in [0, 1], Q(0) = -140, W >= r^-3/5 (Maxwell; min r^3 W = 0.240478) and r^-3/7 (free;
0.166665), W(r_h) = 29/(20 mu^(3/2)) and 17/(4 mu^(3/2)), W(r_P) = (11/20 - 51 sqrt 2/160) mu^(-3/2) for both; the other
half stays in the bulk with its coefficient proportional to k^2. Some borrowing is necessary -- r^3 W0 = -27/20 at the
horizon for the Maxwell rung and -> -1/2 at infinity for both -- and the thresholds are 27/112 (Maxwell, set at the
horizon) and 1/16 (free, set at infinity); theta = 1/4 serves both. rungs5.py M2 now certifies the half-borrowed W and
carries a second control, no borrowing at all (six mutants, all caught). (2) The closing paragraph of 10.6 and ROUTES 4.8
claimed that the gauge vector decays at the rate of Proposition 10.5 with the loss of a fixed number of derivatives, each
rung's source norm being the energy norm of the rungs below. Withdrawn: (10.16) asks for mu^1/2 int s^(p+1) |G|^2, a rung
supplies s^(p'-4) |nabla_L Psi|^2 with p' <= 2 - delta, r P's source 2 d_t S would need p' = p + 2, and r X_L's (2 f r/k)
d_r S grows in r -- which is the growing-source problem of 4.3(3), now stated as the next step, with what [Hun19] section
4.3 does read and recorded (tr h as the first rung, homogeneous, decaying at his Proposition A.5's rate with k = 1; P-bar
and W-bar through (4.27)-(4.30); eta_b; the sources G_P, G_0, G_1, G_2 bounded with (1 + tau/M)^2 factors in Lemmas
4.8-4.10 and 5.5). (3) I^(0) omitted the p-weighted data the proof uses: (iv) runs (ii)-(iii) for T u and k u, which
takes (10.17) for T^2 u, k T u and k^2 u and so E^{2-delta}_L for them at tau = 0. Enlarged to every order of T and k;
[Hun19]'s (2.23) at k = 0 carries E^{2-delta}_L for K^{<= 1} only, and the difference is said in the statement. The
minors: the slice term of (10.16) and the support of chi_T (the integration by parts in T is now confined to [r_1, 2 r_h]
around the photon sphere, chi_T supported in [r_0, 5 r_h/2] inside Sigma'', and (10.21) is used directly on [2 r_h, R_1],
where (1 - 2 mu/r^2)^2 >= 1/4); d_r(mu/r^2), not d_r*, in (10.18); the coefficient of |nabla-slash u|^2 is F (1 - 2
mu/r^2)/r; (10.21)'s weight r^-1 s^-2, with the constant depending on R_null, now in the statement of Proposition 10.4;
the source of the radiation variable s^(3/2) G and the second cross term's s^(1-delta); beta^2 F'/f <= 5/(4 r^3) in the
epsilon_0 split, with epsilon_0 <= 3c/(5 + 3c); the F' root count on 12 y^4 - 24 y^2 + 25; the README's W >= r^-3/4 and
"fourteen"; the paper's D1-D48 and the [HKW18] READ scope. The notes: r_0 <= 9 r_h/8 and r_1 >= 5 r_h/4, so that eta_rs
is constant off [r_0, r_1]; one sample time for u, T u, k u, T^2 u, k T u and k^2 u in (ii) and (iii); the cut-off
commutator of (c) paid by epsilon_M K^M; and the one the verifier could not settle -- whether the leaves are t = const
near the photon sphere, which the one-dimensional Poincare inequality in r needs -- settled by reading [Hun19] 2.2 at
source: g = r_* on [5M/2, R_null], so the leaves are t = const on [5 r_h/4, R_null] here, said in the proof. Seated:
N1STAR-PROOF.md 10.6 and the closing paragraph of 10.5; rungs5.py; ROUTES-OPEN.md 4.8; the README; the paper (the
settling paragraph, Appendix A, the [HKW18] and [Hun19] entries, D1-D49, the md5 rows). Labels unchanged: computed,
deduced (constants not tracked), READ; nothing proved. Selftest 5/5, mutants 6/6.

**D50 (2026-10-21, M: "Continue"): the growing source and the l = 0 sector -- [Hun19] sections 4.2 and 8 in five
dimensions (sections 10.7-10.8; growing5.py G1-G5, lzero5.py Z1-Z5).**

*What was read.* [Hun19] at source (alphaXiv): section 4.2 in full (pp. 26-32: (4.10)-(4.20), Proposition 4.7 with
(4.21)-(4.26), the substitution (4.27)-(4.30) with u, (4.31)-(4.34), eta_b and (4.35)-(4.42), Lemmas 4.8-4.10 with their
proofs), section 5 (Propositions 5.1-5.9, Lemma 5.5's proof with its three regions and the loss of a derivative at the
photon sphere, Lemma 5.8's Morawetz function for -2M/r^3), (6.1)-(6.11), section 8 in full (pp. 58-69: (8.1)-(8.33),
Theorem 8.1, Propositions 8.2 and 8.4, Lemma 8.3, the red-shift current (8.34) and the argument for d(tau), c_2(tau),
c_1(oo), Theorem 8.7), Appendix A (A.12)-(A.14) and Proposition A.6, Appendix B. [KI03] at source: sections 2-3 ((2.4)-
(2.8), (2.11)-(2.13), (2.20)-(2.21), (3.1)-(3.7), (3.9)-(3.14)), (6.1), Appendix A (A.1b). The order was ROUTES 4.5's:
the growing source, then l = 0; the l = 0 identities being quick, both were carried in parallel.

*What was computed.* growing5.py: (G1) [KI03]'s (3.7) at n = 3, K = 1, lambda = 0 is Q = 1296 x^3 + (624 m - 144) x^2 +
(36 m^2 - 432 m) x + 16 m^3 + 60 m^2, V_S = f Q/(16 r^2 H^2), and with (3.14) the reconstructed F, F_ab satisfy F^a_a =
-2F and the Einstein equations E_a = 0 modulo the master equation (at three (mu, k) and three radii); at n = 2 the same
transcription is the Zerilli potential. (G2) J = -Gamma[h_RW] in h_RW's components, (10.28); tr h_RW = F^a_a + 6F = 4F.
(G3) the direct system (10.29), Hung's (4.21)-(4.23): d_t X_t eliminated through div X, X_1 := f X_r, the (X_1, X_L) pair
coupled at zeroth order. (G4) in Hung's canonical form (d_r^2 eliminated, u + r carried as an abstract function with
d_t(u + r) = 1, d_r(u + r) = 1 - 1/f) and the normalisation phi = r^(-3/2) Phi_KI (box_l phi = V_phi phi, V_phi = -12 mu
(k^2 + 3)((k^2 - 3) r^2 + 2 mu)/(r^6 H^2)), the sources are exactly G_P = 4 r f d_t d_r phi + c_2 d_t phi + d_t Sigma,
J_t = -2 r f d_t d_r phi + c_t d_t phi, f J_r = -2 r d_t^2 phi + O(mu/r^2) d_r phi - r f V_phi phi, J_L = 0, 4F = 2 r f
d_r phi + c_F phi -- a first pass in the other canonical form (d_t^2 eliminated) showed apparent fourth-order terms with
r^3 weights, which were the artefact of that form; the coefficient functions read at k^2 = 8, 24, 48 and fitted in k, the
fit checked at a fourth mode, k^2 = 80 (added on the eighteenth verifier's note). (G5) the substitutions: r P-bar = r P -
r^2 d_t phi + (u + r)((2 k^2/3) phi + Sigma/2), X_t-bar = X_t + (r^2/2) d_t phi - (u + r) phi, X_1-bar = X_1 + (r^2 f/2)
d_r phi + (m r^4 + 6 mu^2)/(r^3 H) phi, X_L-bar = X_L + (k r/2) phi, each coefficient forced as 10.7 says (a hand
estimate 7 k^2/6 for the (u + r) phi coefficient was wrong; the computation gives 2 k^2/3 at every mode, and with the
coefficient halved to k^2/3 an O(1) d_t phi survives -- the control); the residual sources carry no second-order term,
every coefficient O(r^-2) or better, the (u + r)-weighted ones O(r^-4), and r P-bar's Sigma terms are exact, its phi
terms checked to leading order. Selftest 5/5 (about twelve minutes), mutants 5/5. lzero5.py: (Z1)-(Z5), the l = 0
identities (10.23)-(10.26), selftest 5/5 in a quarter of a minute, mutants 5/5; P = r (dW)_tr - 2 W0 is forced (the
coefficient -2 is the one value making box_s P a multiple of d_t S_W), the W3 equation carries f' L' W3 with f' > 0, the
second homogeneous solution of the W0 ODE is 1 + (mu/r^2) log(r^2/mu - 1), the particular W3 for W0 = c_1/r^2 is -c_1/(r
(r + sqrt mu)), W*'s own, and the l = 0 substitution P + (u + r) S_W/2 has the source -(mu/(r^2 f)) nabla_L S_W - (mu/(2
r^3)) S_W.

*What was deduced.* 10.7: the three-region bounds of his Lemmas 4.8-4.10 on the barred and hatted rungs, with the (1 +
tau/sqrt mu) factor on [b r_h, 2 b r_h] and the weights s^-2 nabla_L Sigma, s^-3 Sigma, s^-2 (sqrt mu d)^{<= 1} phi, (1 +
tau) s^-4 phi beyond; Propositions 10.4-10.5 then apply to r P-hat and X_t-hat, and (X_1-hat, X_L-hat) is a system with
the matrix of (10.29) and a source in (10.16). 10.8: his Theorem 8.1's argument on (10.23)-(10.26). What both leave: (a)
the rapid decay of the first rungs (Sigma, phi; S_W at l = 0) -- the hierarchy past p = 2, his Proposition A.5 with k = 1
and A.6, to be derived in five dimensions, where V_inf = k^2 + 3/4 never vanishes and the potentials' tails are r^-4; (b)
his section 6's coupled estimate for (X_1-hat, X_L-hat). Said in both sections and in ROUTES 4.5 and 4.9.

*Seated.* N1STAR-PROOF.md 10.7-10.8 and the closing paragraphs of 10.5 and 10.6; growing5.py; lzero5.py; ROUTES-OPEN.md
4.5 and 4.9; the README; the paper (the settling paragraph, Appendix A, the settling row, Appendix D, the [KI03] and
[Hun19] entries, D1-D50, the md5 rows). Labels: computed (exact at the sample points), deduced, READ; nothing proved; (a)
and (b) open. The eighteenth verifier is sent on 10.7-10.8, growing5.py and lzero5.py; its verdict follows.

*The eighteenth verifier (the same day; one agent, sent on 10.7-10.8, growing5.py, lzero5.py and the records).* No major
finding; six minor and five notes, all seated. Minor: the far-region bound of 10.7 omitted the (1 + tau/sqrt mu) mu^-1/2
s^-4 |Sigma| term its own (10.33) produces (added); (10.25) stood under "what is computed" and is deduced from (8.12)
with f d_r = d_t along the generator (relabelled, in 10.8 and in lzero5.py's docstring); G5 asserted less of (10.33) than
the text printed on lines 2-4 (G5 now checks line 2's d_r phi, phi and (u + r) phi terms exactly -- the last is -V_phi --
and lines 3-4 as single phi terms with the leading coefficients 2 mu k^2 (k^2 + 1)/((k^2 - 3) r^3) and -6 k mu (k^2 +
1)/((k^2 - 3) r^3), which the verifier had derived; the text prints them); this entry misrecorded the G5 control as 7
k^2/6 (it is the coefficient halved to k^2/3); the README's and the paper's import sentences omitted that growing5.py and
lzero5.py import wavegauge5.py; the paper's settling row cited 10.3-10.6 for instruments of 10.7-10.8. Notes: the fit in
k was checked at the fitting points only (a fourth mode, k^2 = 80, is now in SAMPLES; the verifier had run G4 and G5
there itself, passing); a doubled "(G1)"; the second-order flag tested d_t^2 on phi only (now on Sigma too); Appendix D's
R1-R7 is R1-R8; the branch name M's commission quotes at the head of this log carries a model-family word, left as M's
words. What held under its attack: (10.28), (10.30) and all five closed forms of (10.31) from its own Christoffels and
reconstruction with k symbolic; (10.32)-(10.33)'s forced coefficients and the Sigma line by hand; the l = 0 identities
from its own one-form box, Z2 in the stronger joint form (alpha, c) = (-2, 1); _frac's soundness; the mutants as real
controls; the md5 rows, counts and timings. Its verdict: 10.7-10.8 can be relied on as labelled, computed / deduced /
READ, nothing proved, (a) and (b) open. The repairs are seated in this PR before merge.

**D51 (2026-10-21, M: "Continue with the next step of Route A please"): the first rungs' rapid decay -- [Hun19]
Proposition A.5 with k = 1 in five dimensions, and the l = 0 obstruction (section 10.9; hierarchy5.py H1-H4).**

*The step.* ROUTES 4.5's order after D50: the two estimates 10.7 left, first the rapid decay of the first rungs (a), then
the coupled (X_1, X_L) estimate (b). PR #71 had merged (M, 17:11 UTC); the branch was restarted from main.

*What was read.* [Hun19] at source (alphaXiv): Appendix A in full, pp. 70-73 -- (A.1)-(A.14), the assumptions (A.3)
(T-energy), (A.4) (Morawetz), (A.5) (the r^p bulk), (A.6) (derivatives), the commuted potentials V^(j) := V + 2M/r^3 -
j(j + 1)/r^2 + 6 M j(j + 1)/r^3 with (A.7)-(A.9), Definitions A.1-A.2, Remark A.3 (V = 0 qualifies when l_0 >= k),
Propositions A.4-A.6 with the account of [2] (Angelopoulos-Aretakis-Gajic: r^2 L as commutator, the bad term absorbed by
Poincare, the l = 0 extension to p < 4 when the Newman-Penrose constant vanishes), the rate -2(k + 1) + p + (1 + 2k)
delta and the step E^{2,(j)}_L <~ E^{0,(j+1)}_L by Lemma 3.2; Lemma 5.3 with its proof (V^(1)_Z = V_Z - 2/r^2 + 14 M/r^3,
lim r^2 V^(1) = -2, lim V_Z = -8 M/r^3, the polynomial Q_1 and R_Z); Propositions 5.2 and 5.4, Lemma 5.5 re-read; (2.4)
Phi^(j) := (1 - 2M/r)^-1 M s^2 nabla_L Phi^(j-1), (2.19)-(2.23); Proposition 8.2 and Lemma 8.3.

*What was computed.* hierarchy5.py (H1) the commuted equation of Psi_1 := f^-1 r^2 nabla_L Psi for a symbolic
potential: L Lbar Psi_1 = -(2/r)(1 - 2 mu/r^2) nabla_L Psi_1 - f Vcal_1 Psi_1 + f (9 mu/(2 r^3) - r^2 V' - 2 r V)
Psi, Vcal_1 = Vcal - 2/r^2 + 12 mu/r^4, V^(1)_inf = k^2 - 5/4 = (l - 1/2)(l + 5/2); in four dimensions the same
computation gives Vcal_1 = l(l + 1)/r^2 + V^(1), his V^(1) exactly (his 14 M/r^3 counts the radiation field's 2M/r^3
from V; this entry first compared shifts from different baselines and called them different, repaired on the
nineteenth verifier's finding), with the first-order term -(2/r)(1 - 3M/r), which his remark does not print, and the
Psi term f (2M/r^2 - r^2 V' - 2 r V); the normalisation without f^-1 was tried and leaves a Psi term -2 k^2 mu
f/r^5, not uniform in l (the control). (H2) the p-current identity for Psi_1: the first-order term adds 2(1 - 2
mu/r^2) to the |nabla_L Psi_1|^2 bulk, positive beyond r^2 = (10 + p) mu/(4 + p); the Psi_1 nabla_L Psi_1 term
integrated by parts to the bulk r^(p-6) B_1. (H3) B_1 = ((2 - p)/2)(k^2 - 5/4) + (57/8)(4 - p) mu/r^2 for Sigma,
positive everywhere for l >= 1; for phi, B_1 >= (1/4)(2 - p)(k^2 - 5/4) for r >= R_1 = 8.14 r_h at k^2 = 8 and
everywhere at k^2 = 24, 48, 80 (p in [1/10, 19/10], a grid of 21, the first root in mu/r^2 found numerically to
thirty digits); the base bulk B_0 = ((2 - p)/2)(k^2 + 3/4) + (9/8)(4 - p) mu/r^2 for Sigma and R_0 = 10.56, 4.61,
3.04, 2.29 r_h for phi; (A.9): r^4 |V_phi|/mu <= 12 (k^2 + 3)/(k^2 - 3) = 26.40, 15.43, 13.60, 12.94 and r^3
|d_r(r^2 V_phi)|/mu <= 24 (k^2 + 3)/(k^2 - 3) = 52.80, 30.86, 27.20, 25.87, the suprema at infinity (this entry
first gave grid values over r <= 6.3 r_h, 25.13 and 47.84 at k^2 = 8, repaired on the nineteenth verifier's
finding), with V_phi -> -12 mu/r^4; (A.3): min r^2 (k^2/r^2 + V_phi) = 4/11, 124/9, 628/17, 5692/83, at the horizon,
and -1 at k^2 = 3 (the control). (H4) l = 0: V_inf = 3/4, V^(1)_inf = -5/4; the base bulk (3/8)(2 - p) + (9/8)(4 -
p) mu/r^2 is negative for p > 2 once r^2 > 3(4 - p) mu/(p - 2); in four dimensions the l = 0 bulk is (3 - p) M
r^(p-6), positive to p = 3 (the control asserts the five-dimensional sign of it). Selftest 4/4 (about a minute),
mutants 5/5.

*What was deduced.* Proposition 10.6, the rate (1 + tau/sqrt mu)^(-4+p+3 delta) for Sigma and phi at l >= 2 against
I^(1)[u], by his Proposition A.5's argument on (10.34)-(10.35) and H3: the base hierarchy, the commuted one with the bad
term absorbed into the base bulk at the same p (mu^2 r^(p-8) Psi^2 <= (mu/R_null^2) mu r^(p-6) Psi^2), the Hardy step
E^{2,(0)}_L <= 4 (100/99)^2 E^{0,(1)}_L with his exponents, in 10.5's normalisation Phi^(0) = s^(3/2) u and Phi^(1) =
sqrt(mu) f^-1 s^2 nabla_L Phi^(0) (the constant 4 and the identification of the norm with Psi = r^(3/2) u, first written
here, repaired on the nineteenth verifier's finding), and the dyadic argument twice. With it 10.7's bound closes as his
Lemma 5.5 and (a) is done for l >= 2. At l = 0 his route does not transcribe: Proposition A.6(1) needs V_inf = 0, and in
five dimensions V_inf = 3/4; S_W gets Propositions 10.4-10.5's rate only, and 10.8's conditional stands undischarged --
open, with two routes named (a different commutator at l = 0 in odd dimension; his Appendix B's O_j bounds at the weaker
rate).

*Seated.* N1STAR-PROOF.md 10.9, the closing paragraphs of 10.7 and 10.8; hierarchy5.py; ROUTES-OPEN.md 4.5 and 4.10; the
README; the paper (the settling paragraph, Appendix A, the settling row, Appendix D, the [Hun19] entry, D1-D51, the md5
rows). Labels: computed (exact; the radii and constants at four modes), deduced (Proposition 10.6), READ; nothing proved;
l = 0 and (b) open. The nineteenth verifier is sent on 10.9 and hierarchy5.py; its verdict follows.

*The nineteenth verifier (the same day; one agent, sent on 10.9, hierarchy5.py and the records).* No major finding; five
minor and four notes, all seated. Minor: (1) the four-dimensional comparison -- the record's own computation reproduces
Hung's V^(1) exactly, his V^(j) being counted from V, which already carries the radiation field's 2M/r^3 at j = 0, so his
14 M/r^3 is the 12 M/r^3 by which Vcal_1 exceeds Vcal - 2/r^2; the record had compared shifts from different baselines;
H1 now asserts the agreement, and 10.9, ROUTES 4.10 and this entry say it; (2) the (A.9) constants were grid suprema over
r <= 6.3 r_h; the exact suprema are 12 (k^2 + 3)/(k^2 - 3) and 24 (k^2 + 3)/(k^2 - 3), attained at infinity (26.4 and
52.8 at l = 2), now proved in H3 by Sturm sequences; (3) the Hardy step's constant is 4 (100/99)^2 in 10.5's
normalisation Phi^(0) = s^(3/2) u with Phi^(1) := sqrt(mu) f^-1 s^2 nabla_L Phi^(0) (his M s^2), the record having
written 4 and identified the norm with Psi = r^(3/2) u, off by a power of mu; the exponents were right; (4) l >= 1
against l >= 2 -- Proposition 10.6 is stated for l >= 2, Sigma alone at l >= 1 (for phi at l = 1, (A.3) fails), and 10.7,
10.8 and ROUTES 4.5 now say so; (5) ROUTES 4.9's label line said (a) and (b) open after (a) was done for l >= 2. Notes:
the paper's settling sentence now says every mode but the spherically symmetric one; the p-grid is complete because the
difference is affine in p, now checked; H3 now pins the radii, the (A.9) suprema and the (A.3) minima, the last exact at
the horizon because the function decreases in mu/r^2 (checked); H4's five-dimensional claims had no control -- V^(1)_inf
at l = 0 is now computed from H1's equation, and a second control drops the radiation field's (3/4)/r^2; a first attempt
at that control, V_inf claimed 0 at l = 0, passed and so was vacuous, because the Psi^2 bulk -(1/2) r^(3-p) d_r(r^p Vcal)
does not depend on how V_inf is split off -- V_inf's own role is the sign of the flux at null infinity, which is (A.8).
hierarchy5.py now: selftest 4/4 (about a minute), mutants 6/6. What held under its attack: (10.34) and (10.35) by two
independent routes and in Minkowski; B_0, B_1 and the l = 0 root; the radii to four digits; the absorption of the bad
term into the base bulk at the same p; the three deltas; the obstruction stated as the method's; the md5 rows and counts.
Its verdict: 10.9 can be relied on as labelled once these sentences are repaired; they are, in the PR that seats 10.10.

**D52 (2026-10-21, M: "Continue please"): the coupled estimate -- [Hun19] section 6 in five dimensions (section 10.10;
coupled5.py K1-K6); route A carried through for l >= 2.**

*The step.* ROUTES 4.5's order after D51: the coupled (X_1, X_L) estimate, 10.7's (b). PR #72 had merged (M, 17:45 UTC);
the branch was restarted from main. The nineteenth verifier, sent on 10.9, had not reported when this step began; its
findings are seated beside this entry when it does, and the twentieth is sent on 10.10 after it.

*What was read.* [Hun19] section 6 in full at source (alphaXiv), pp. 38-55: Proposition 6.1 and Decay[W], the assumption
(6.3), the identities (6.8)-(6.11) with F_1, F_2, F_3, the T-current (6.12)-(6.19) with A_W,in, A_W,ex, A_W,aux and his
positivity matrices ("only semi-positive definite with eigenvalues {0, 6}" at l = 1, p. 40), the Morawetz current
(6.22)-(6.27) with A_W,Mor, M_[bM,oo), M_[2M,bM] and the polynomials p_1, p_2, p_3, the f-bar current J_3,2, the r^p
current (6.28)-(6.32) with A_W,main and A_W,sub, section 6.5 with the order of the constants C_1, epsilon_2, epsilon_4,
R_T, b, and the dyadic argument (6.35)-(6.37).

*What was computed.* coupled5.py (K1) at l = 2, for the scalar-type one-form with W6's S, P, Q_t, Q_r: d_r X_1 + (3/r)
X_1 + (k/r) X_L = S + f^-1 d_t X_t, f d_r X_L + (f/r) X_L + (k/r) X_1 = (k f/r) Q_r, d_t X_1 = f (P + d_r X_t), and d_t
X_L = (k/r)(Q_t - X_t), the last not in his list; W6 re-run for Q_r and Q_t in terms of S, P and J. (K2) r^2 V -> [[k^2 +
3, 2k], [2k, k^2 - 1]] with eigenvalues (l + 1)(l + 3), (l - 1)(l + 1); his leading matrix's (l + 1)(l + 2), l(l - 1)
reproduced; the antisymmetric part (k mu/r^4)[[0, -2], [2, 0]]; A_12 = 0 at r^2 = 2 mu with a change of sign. (K3) the
weighted T-current identity for generic C and N; N_in (weight 10) and N_ex >= (k^2/4) r^-2 I for every real k^2 >= 8 on
[0, 1] and [0, 1/2] in mu/r^2, by Sturm sequences on the coefficients in k^2 - 8; with weight 1, N_in indefinite at the
horizon at k^2 = 8 (the control). (K4) the Morawetz identity for a pair with arbitrary V and symmetric M, and the
g-current, both exact with generic functions. (K5) the cross term -(2 k mu F/r^4)(X_L Y_1 - X_1 Y_L) and its completion
at the cost k^2 mu^2 F^2/((dF/dr) r^8); W_rest >= r^-3/40 on the exterior for every real k^2 >= 8, exactly. It was found
by exploring before it was checked: with half the angular term kept, the bulk is negative at l = 2 at infinity (-3/2
r^-3) and slightly negative at l = 4, 6 near 1.25 r_h; with a tenth kept it is positive, its least value 0.0352 r^-3 at l
= 2 at 1.261 r_h; beta = 1/4 and 3/4 were tried and are worse; completing the cross term into half of the radial square
instead (to keep the rest of it) fails at the horizon, so the full square is used and the radial derivative is recovered
from the completed square and the kept angular term. (K6) the radiation equation for the pair, V_inf = [[k^2 + 15/4, 2k],
[2k, k^2 - 1/4]] with eigenvalues (l + 3/2)(l + 5/2), (l - 1/2)(l + 1/2), the remainders O(mu/r^4) and the antisymmetric
part. Selftest 6/6 (about a minute), mutants 6/6.

*What was deduced.* Proposition 10.7, the pair at (1 + tau/sqrt mu)^(-2+p+3 delta) against Decay[X], by his section 6 on
K1-K6: the T-current's inner error through F_3, its outer error absorbed by the r^p bulk; the red-shift step by [HKW18]
Lemma 11 for a bounded matrix potential, deduced without a computation; the Morawetz bulk positive without the
compact-region substitution, which five dimensions does not need because the class starts at l = 2 where the pair is
definite; the photon-sphere degeneracy of the derivatives removed by (10.38) as his (6.8)-(6.9) remove it; the r^p
current with V_inf positive definite; his 6.5 and the dyadic argument. With 10.6, 10.9 and 10.10, every component of the
gauge vector and h = h_RW + pi_X decay in harmonic gauge at every mode l >= 2 of the class: route A carried through for l
>= 2, his Theorem 2.4(1) in five dimensions, deduced, by his section 7: Proposition 10.3 with its compact region bounded
by the master field and the gauge vector there. Open: l = 0 alone (10.9's obstruction), and with it the final state c_1
K* + c_2 pi_{W*} of Proposition 10.2(iv).

*Seated.* N1STAR-PROOF.md 10.10 and the closing paragraphs of 10.7 and 10.9; coupled5.py; ROUTES-OPEN.md 4.5, 4.9's last
bullet, 4.10 (its last bullet, and three more with the nineteenth verifier's repairs) and 4.11 (this list first named
4.10's last bullet alone; corrected on the twentieth verifier's note); the README; the paper (the settling paragraph,
Appendix A, the settling row, Appendix D and its import sentence, the [Hun19] entry, D1-D52, the md5 rows). Labels:
computed (exact; K1 at l = 2, K3 and K5 for every real k^2 >= 8), deduced (Proposition 10.7 and the l >= 2 conclusion),
READ; nothing proved; l = 0 open.

*The twentieth verifier (the same day; one agent, sent on 10.10, coupled5.py, the 10.9 repairs and the records).* No
major finding; six minor and eight notes, all seated in the PR that seats 10.11. Minor: (1) the photon-sphere step of
Proposition 10.7 (iii) bounded the angular term through (10.38) with a constant of order k^2 -- the first identity of
(10.38) carries (k/r) X_L -- so not uniformly in l, while 10.10's "What this gives" sums the modes; repaired by the route
this entry had named: the completed square bounds (dF/dr)|f d_r X|^2, the completion cost is at most 35/13 of the kept
tenth of the angular term (their ratio 50 x (1 - x/2 + x^2/5)/(25 - 24 x + 12 x^2), increasing in x = mu/r^2, now
computed in K5), and the identities then bound the angular term; (10.39) now says its constant is independent of l. (2)
The paper said the coupled estimate's Morawetz step needs none of Hung's compact-region substitutions, while step (iii)
uses (10.38) at the photon sphere and step (i) uses F_3: now "needs none of Hung's substitutions for its positivity". (3)
10.10's opening and coupled5.py's docstring said every current is computed; the red-shift current is deduced, now said.
(4) K3's sub-check of the inner error compared an expression with itself; it now forms C V - N_in and V - N_ex whole. (5)
coupled5.py's docstring called N_ex sym(V); it is [[V_11, V_12], [V_12, V_22]], now said. (6) The README's D1-D49, stale
since D50, now D1-D53. Notes: K5's discriminant branch was never used -- d_1 >= 0 on the exterior, with a double zero at
the photon sphere -- now asserted and the branch removed; the T-current's join adds c_1' f d_r X_1 d_t X_1 on [R_T, 4
R_T], again in F_3 alone, now computed in K3 and said in (i), with b r_h >= 4 R_T; (ii)'s coefficients are bounded per
mode, uniformity in l coming from the red-shift's angular term as in Proposition 10.3's Step 2, now said; the attribution
of C = diag(10, 1) to Hung, which the verifier could not check -- READ at source, pp. 41-42, (6.17)-(6.18): his J_1,1 +
J_1,2 weighs T[W_1] by 10 and T[W_2] by 2, now said in 10.10, coupled5.py and ROUTES 4.11, the five-dimensional (10, 1)
standing on K3; the 10.9 reading of his V^(j), which it could not check either -- READ at source, p. 71: "V^(j)(r) :=
V(r) + 2M/r^3 - j(j + 1)/r^2 + 6Mj(j + 1)/r^3", which carries the radiation field's 2M/r^3 at j = 0, so the repaired
comparison of D51 stands; the paper's Review bullet and Appendix C stopped at the sixteenth verifier, now through the
twentieth, with 10.11 marked unread; this entry's Seated list omitted ROUTES 4.9's last bullet and three bullets of 4.10,
now named; c' in (iii) is a function, now defined. What held under its attack: K4 and K5 rebuilt from scratch (its W_M
equal to the record's w_rest), the factorisation of e and the signs of a_1, a_2, d_0 and d_1, the minimum 0.0352 at 1.261
r_h at l = 2 on a 200,000-point grid, the keep and beta trials, K1 and (10.29) by an independent Christoffel computation
at l = 2, K3's positivity on a grid, every coupled5 mutant failing a substantive sub-check, the 10.9 repairs and the 27
md5 rows. Its verdict: 10.10 can be relied on as labelled once these sentences are repaired; they are. coupled5.py now:
selftest 6/6 (about a minute), mutants 6/6.

**D53 (2026-10-21, M: "Continue"): the l = 0 sector by another route -- the commuted hierarchy at l = 0 with a Hardy
absorption (section 10.11; lzerorate5.py Y1-Y5); route A carried through for every mode of the class.**

*The step.* ROUTES 4.5's order after D52: the l = 0 rapid decay by another route. PR #73 had merged; the branch was
restarted from main at f7a5577. The twentieth verifier, sent on 10.10, reported during this step; its findings are seated
above, beside D52, in the same PR.

*What was read.* At source (alphaXiv): [Hun19] section 8, pp. 58-70, in full, with Proposition A.6 ((A.12)-(A.14)) and
Appendix B, pp. 73-75. The l = 0 theorem's rate (1 + tau/M)^(-2+2 delta) comes from his Lemma 8.5, Err_{l=0} bounded by F
and the integrated B-bar of D^{<= 7} P-hat and S_W; c_1(oo) exists because c_1' is an exact tau-derivative of a quantity
that tends to zero; his Proposition 8.4 rests on Lemma 8.3's middle region, where G_P carries (1 + tau/M) |(M d)^{<= 1}
S_W|, which his Proposition 8.2's rate pays. [Sch13]: Theorem 1, Proposition 4.1 with its proof, Corollary 4.3,
Propositions 4.21-4.22 and (5.8)-(5.22); Proposition 4.1 holds with "no restriction on the spherical harmonic number".
And, for the twentieth verifier's two open questions, [Hun19] p. 71 and pp. 40-42.

*What was computed.* lzerorate5.py: (Y1) at k = 0 the commuted equation (Vcal_1 = -5/(4 r^2) + 57 mu/(4 r^4), C = 9 mu
f/(2 r^3)), the base current's |nabla_L Psi|^2 coefficient p f/2 - mu/r^2, and (10.35) on the outgoing leaf, the f's
cancelling; (Y2) the Hardy identity, its constant checked on w = 1 - R/r, the exact absorption identity (10.42) and the
perfect square for the bad term; (Y3) Q(p, x) and its corners, positive on [1/10, 9/10] at R_null = 10 r_h and on [delta,
1 - delta] at R_null = 3 r_h/delta^(1/2), and the leading-order window V^(1)_inf > -2, open in five dimensions at l = 0
and empty in four; (Y4) B_0 >= (3/8)(2 - p) and the T-energy density at most 12 times the p = 1 bulk on x <= 1/100; (Y5)
the cut-off source of P-hat, its growing terms in S_W and d_r S_W only, and (10.26) re-derived. Selftest 5/5 (about half
a minute), mutants 7/7. Found by exploring before it was checked: 10.10's Morawetz multiplier with M = 0 is of both signs
at l = 0 (r^3 s_0 is 3/4 at infinity and -1/2 at the horizon with beta = 0, and other choices of beta tried change sign
too), so the base Morawetz estimate at l = 0 is taken from [Sch13], READ, not computed; and the window is the
leading-order condition (4 + p)(2 - p) > 5.

*What was deduced.* Proposition 10.8: S_W at (1 + tau/sqrt mu)^(-3+p+3 delta), by the commuted hierarchy on [delta, 1 -
delta], whose bulk's zeroth-order term is the base energy one level up; P-hat at (1 + tau/sqrt mu)^(-1+4 delta), its
source decaying at that rate uniformly in p; W' -> c_1(oo) W* and h_0 -> c K* + c_1(oo) pi_{W*} at (1 + tau/sqrt
mu)^(-1+4 delta), by his section 8 and Appendix B. Proposition 10.2(iv)'s conditional and 10.8's are discharged, and with
10.10 route A is carried through for every mode of the class, deduced; the l = 0 rate is a power below his, and the data
need no Newman-Penrose condition.

*Seated.* N1STAR-PROOF.md 10.11, with pointers to it in 10.8-10.10; lzerorate5.py; ROUTES-OPEN.md 4.5, 4.11 and 4.12; the
README; the paper (the settling paragraph, Appendix A, the Review bullet, the settling and verification rows, Appendix D
with its import sentence and commands, the [Sch13] and [Hun19] entries, D1-D53, the md5 rows). Labels: computed
(lzerorate5.py Y1-Y5, exact), deduced (Proposition 10.8), READ ([Sch13]'s Morawetz estimate at l = 0); nothing proved.
The twenty-first verifier is sent on 10.11, lzerorate5.py and the twentieth's repairs; its verdict follows. Next: route
B's item 2, the five-dimensional constraint damping.

*The twenty-first verifier (the same day; one agent, sent on 10.11, lzerorate5.py and the twentieth's repairs).* No
major finding; two minor and nine notes, all seated in the PR that seats 10.12. Minor: (1) "which needs |V^(1)_inf| < 2"
was false as a general statement -- (4 + p)(2 - p) > -4 V1 holds for every V1 >= 0 -- and is now "V^(1)_inf > -2" in
10.11, lzerorate5.py, ROUTES 4.12 and D53 above; (2) 10.8 said 10.11 supplies its (a) and (b), and 10.9 that 10.11 "does
both" of its two options, where 10.11 supplies weaker forms -- S_W at -3 + p + 3 delta for p <= 2 - delta where Hung's
rate is -4 + p + delta up to 4 - delta, by the same commutator with a Hardy absorption -- and re-runs his Appendix B at
the weaker rate: both now say so. Notes: step (a)'s rate is (10.22)'s -2 + p + 2 delta, which [Sch13] Theorem 1's
boundedness would improve by a delta that (c) does not need, now stated; step (d)'s 4 delta in delta-bar's place leaves
10.5's range delta-bar <= 1/10 once delta > 1/40, and the verifier re-ran 10.5 (i)-(iv) to find only 4 delta < 1 and
-1 + 4 delta < 0 used, now said; the red-shift commutator gives Y^j S_W an inhomogeneous equation, so its Morawetz step
is (d)'s deduced one with a source, now said in (a); the [Sch13] quotation read as if the mechanism it named did nothing
at l = 0, and now rests on "for every solution of box phi = 0", the part of his proof that carries l = 0 not identified;
four gaps in the instruments -- Y3's label asserted the B_1 bound and checked only d_x c (now a sub-check of B_1 +
(5/8)(2 - p) = (57/8)(4 - p) x), the closed form Q(1 - delta, delta/9) = delta (25 - 19 delta + delta^2)/18 was never
asserted (now it is), Y1's leaf sub-check compared c with itself (its label now names its content, the substitution L
Psi_1 = f w' and the measure), and coupled5.py's d_2 - e^2 conjunct was d_2's definition (removed; the label says the
top coefficient is a square); the paper's "the window p < 1 at the null radius", where p < 1 is the leading-order
window, now "[delta, 1 - delta]"; c_1(tau) - c_1(oo) decays at the square root of the energy rate, its contribution to
the energy at the rate, now said, conclusion (iii) unchanged; the finiteness of E^{1-delta,(1)}_L is the condition d_r
Psi_1 = O(r^-2), now said; lzerorate5.py's "about a minute", now half a minute (37 s measured). What held under its
attack: an independent sympy check, importing none of the record's code, of the commuted equation at l = 0 and of the
leaf identity with its flux in (u, r) coordinates; the cut-off and null-infinity terms; (10.42) by hand; the absorption
bound and the C-term's cost; the window's corners, its control and Q(1 - delta, delta/9); the four-dimensional
comparison, (4 + p)(2 - p) > 8, empty; Y4; the rates of (c), (d) and (e), re-run; the l = 0 sign claim for 10.10's
Morawetz multiplier; the 10.10 repairs; every control failing a substantive sub-check; the 28 md5 rows. The proxy
refused it arXiv and alphaXiv, so it judged the READ inputs for internal consistency only. Its verdict: 10.11 holds as
labelled, and so do the twentieth's repairs; the sentences it named are repaired. lzerorate5.py now: selftest 5/5 (about
half a minute), mutants 7/7; coupled5.py 6/6, mutants 6/6.

**D54 (2026-10-21, M: "Continue"): route B's constraint damping in five dimensions -- the indicial roots of the
constraint propagation operator at zero energy (section 10.12; damping5.py U1-U6).**

*The step.* ROUTES 4.5's order after D53: route B's item 2. PR #74 had merged; the branch was restarted from main at
365a0ba. The twenty-first verifier, sent on 10.11, reported during this step; its findings are seated above, beside D53,
in the same PR.

*What was read.* At source (alphaXiv, 2026-10-21): [Hin26a] (P. Hintz, Constraint damping on subextremal Kerr
spacetimes, arXiv:2606.27658v2) pp. 1-3, 5, 7, 25, 29, 33-37 (section 4.3 to Remark 4.12, with Theorem 4.9), 67, 69-74
(Appendix A) and 85; [Hin26] (arXiv:2606.28253v2) pp. 1, 4, 25-26, 29 ((1.43)), 82 (Definition 4.2) and 136 (Theorem
7.1). His damping is C omega = h^-1 (2 c (x)_s omega - (1 - e) g iota_{c#} omega), c = r^-1 (dt - v dr); (1.43) asks the
zero energy operator of box^C for no indicial root with real part in [-C_0, 1); and the indicial roots see only the
Minkowski model at infinity.

*What was computed.* damping5.py: (U1) the indicial families from the definitions on Minkowski^{n+1}, n = 3, 4, the
four-dimensional ones his (4.19), (A.2), p_s0 and (A.13); (U2) the trace weight 2/(D - 2), which alone makes G C his
form; (U3) the five-dimensional polynomials, lam = 2 at l = 0 and 1, the h = 0 sextic 8 v (lam - 2) Q_5; (U4) the
certificate, Proposition 10.9; (U5) his weight 1 failing in five dimensions; (U6) a numerical survey over (e, h).
Selftest 6/6 (about eighty seconds), mutants 6/6. Found by exploring before it was checked: his weight transcribed
literally puts a root in (-1, 1) at l = 0, so the weight is the dimension's; U6's first statement, the upper roots above
2 once h is small against e, failed against lam = 2 at l = 1, a root for every (e, h) -- now set aside and found at all
nine, the others above 2 exactly where h <= e; and the certificate at 19/10 extends to the line 2, the cofactors of
lam - 2 at l = 0 and 1 allowing it: the strip [-100, 2) is clear but for the Coulomb root, simple, and the same at his
weight 1 in four dimensions up to his Coulomb root 1.

*What was deduced.* Nothing: Proposition 10.9 is computed, at one parameter point.

*Seated.* N1STAR-PROOF.md 10.12 with (10.46)-(10.47) and Proposition 10.9, and 10.11's last line pointing to it;
damping5.py; ROUTES-OPEN.md 4.4 item 2, 4.5 and 4.13; the README; the paper (the settling paragraph, Appendix A, the
Review bullet, the settling and verification rows, Appendix D with its import sentence and commands, the [Hin26a] and
[Hin26] entries, D1-D54, the md5 rows). Labels: computed (damping5.py U1-U5 exact, U6 numerical), READ ([Hin26a],
[Hin26]); nothing proved. OPEN: which strip the five-dimensional argument needs; [Hin26] Theorem 7.1 (1), (2) and (4)
for box^C on Tangherlini; the modification E^Upsilon of [Hin26] Proposition 6.12. The twenty-second verifier is sent on
10.12, damping5.py and the twenty-first's repairs; its verdict follows. Next: the rest of route B's item 2.

*The twenty-second verifier (the same day; one agent, sent on 10.12, damping5.py and the twenty-first's repairs).* One
major finding, six minor and seven notes, all seated in the PR that seats 10.13. Major: (1) every record called (v, e,
h) = (1/2, 1/100, 1/1000) "his parameters"; it is not his -- [Hin26a] suggests only v = 1/2 (p. 3), its one numerical
example is at (1/2, 10^-4, 10^-6) (p. 76), and [Hin26] fixes v and C_0 and no e -- and e = 1/100 lies far above the
bound his construction needs, "e_0 < c v^2 for c ~ 0.000152" (p. 33, after Lemma 4.4), so the claim that the strong
damping condition has a five-dimensional construction was unsupported at the stated point. The record's own certificate
passes at admissible points, which it showed; repaired: damping5.py's point is now (1/2, 1/102400, 10^-6), inside the
five-dimensional bound computed in 10.13 (W4: e_0 ~ 0.000069 v^2), the certificate re-run there (U4: [-100, 19/10]
clear, and [-100, 2] but for the Coulomb root), "his parameters" withdrawn wherever it stood, and the first point
recorded as an indicial statement only (10.13 W6). This step had found the same bound independently while the verifier
ran. Minor: (2) "So [Hin26] (1.43) holds in five dimensions" sat in a Proposition labelled computed, where the
computation reaches only the Minkowski model -- now a separate deduced paragraph naming its inputs; (3) Theorem 7.1(3)'s
clause that the roots accumulate only at +-infinity was not covered -- now U3's top-weight check, h^3 (kappa - lam^2)^3
and h (kappa - lam^2); (4) U6's l range was 10^6 over 85 sampled values, not 1.5 10^6 -- now said; (5) the paper's
settling paragraph made the zero-energy condition indicial only and gave the strip without its status -- now with
invertibility, the point inside the range and the transfer deduced; (6) the 10.11 sentence that the commuted J^(alpha)
of [Sch13] vanishes at l = 0, leaving the l = 0 carrier unnamed, was wrong about the proof -- READ at source (pp. 38-39,
43, 47): Step 2 treats pi_{<L} phi, which contains l = 0, by J^(alpha) = J^{X_a,0} + sum J^{X_b,2}(Omega_i .), whose
uncommuted part gives the bulk C(n - 1)/(alpha^2 r^n)(d phi/d r*)^2 ((4.64), (4.71)); now said; (7) "discharges the
conditional" in 10.8 and "10.8's with it" in 10.11 claimed his rate -- now at the weaker rate (-1 + 4 delta). Notes:
U1's closure was read on the t, r, theta components only (its own code asserts every component; the sentence stands);
routh_rhp did not refuse a zero constant term -- now asserted; "his p_v ((A.2))" -- the display of his section A.1, now
said; "no root in [-100, 2) but the Coulomb root" was self-contradictory -- now [-100, 2]; [Hin26] p. 29 ties the
strip's endpoint 1 to the shift lam - 1 under delta*, which does not depend on the dimension, so the literal [-C_0, 1)
may be the five-dimensional strip -- READ at source (p. 29) and now 10.12's account of which strip is needed, the
gauge-fixed operator's gap in five dimensions left OPEN; the weight 2/(D - 2) also preserves the form of l_{g,c,e} his
section 3 uses -- now 10.13 W1, whose control is the weight 1 making B indefinite; lzerorate5.py ran in 43 s -- now
"about forty seconds". What held under its attack: U1-U6 re-derived independently (its own Cartesian derivation with
other harmonics, full closure at three points, its own certificate by resultants and a Sturm count over Fractions),
every count reproduced, Hintz's printed four-dimensional formulas matched term by term, the certificate's logic, every
control failing substantively, every READ claim checked at source ([Hin26a], [Hin26], [Sch13] through alphaXiv), the
twenty-first's repairs but two, the 29 md5 rows. Its verdict: Proposition 10.9 and U1-U6 hold as computations; the
labels and the point are repaired.

**D55 (2026-10-21, M: "Continue"): the semiclassical inputs of the constraint damping in five dimensions (section 10.13;
semiclass5.py W1-W6), and the certificate moved inside the range they admit.**

*The step.* ROUTES 4.5's order after D54: the rest of route B's item 2. PR #75 had merged; the branch was restarted from
main at d481823, and M set FRUGAL_ALLOW_EXPENSIVE for the session so that the verifier could be sent. The twenty-second
verifier, sent on 10.12, reported during this step; its findings are seated above, beside D54, in the same PR.

*What was read.* At source (alphaXiv, 2026-10-21): [Hin26] pp. 17, 29 (the reason for (1.43)'s strip), 120-121 (Lemmas
6.10-6.11, Proposition 6.12), 134-137 (section 7.1, Theorem 7.1 and its proof); [Hin26a] pp. 9-10, 25-33 (section 3 and
section 4.1-4.2), 38-41 (Proposition 5.1), 43, 53, 66-68 (Theorem 6.2 and its proof); [Sch13] pp. 38-39, 43, 47 for the
verifier's finding (6). [Hin26] Theorem 7.1 (1)-(2) are [Hin26a] Theorem 6.2, proved by semiclassical estimates whose
inputs are his section 3 (stated for dim M = 4) and section 4's Minkowski symbol calculations.

*What was computed.* semiclass5.py: (W1) his fibrewise theory at n = 4 and the weight 2/3; (W2) the subprincipal symbol
from its definition, his four-dimensional formulas reproduced but Lemma 4.4's a_01, misprinted by a factor e; (W3) the
thresholds at dK+ and R_v, b_K > b_sf - 1 and b_sf < 1; (W4) the interior saddle, its e = 0 limit his, the admissible e
~ 0.000069 v^2 against ~ 0.000154 v^2; (W5) Lemma 4.3 dimension-free; (W6) the two points. Selftest 6/6 (about a
minute), mutants 6/6. damping5.py moved to (1/2, 1/102400, 10^-6), with U3's accumulation check and routh_rhp's guard:
6/6, mutants 6/6. Found by exploring before it was checked: the first statement of W4 took the limit e -> 0 entry by
entry and met a_01's 1/e^(1/2), which the determinant cancels; W6's first statement claimed h < e/10 for h = 10^-6 and e
= 1/102400, which is false -- now h < e, U6's boundary.

*What was deduced.* Nothing new: 10.12's transfer to Tangherlini is now labelled deduced; his Theorems 5.2 and 6.2 in
five dimensions are not deduced here.

*Seated.* N1STAR-PROOF.md 10.13 with Proposition 10.10, and 10.8, 10.11 and 10.12 repaired; semiclass5.py; damping5.py;
lzerorate5.py's header; ROUTES-OPEN.md 4.4 item 2, 4.5, 4.13 and the new 4.14; the README; the paper (the settling
paragraph, the Review bullet, Appendix A, the settling and verification rows, Appendix D, the [Hin26a], [Hin26] and
[Sch13] entries, D1-D55, the md5 rows). Labels: computed (semiclass5.py W1-W6, exact; W4's e_0 numerical), READ; nothing
proved. OPEN: a five-dimensional c of [Hin26a] Proposition 5.1's kind on Tangherlini, his section 5's 3b-estimates and
Theorem B.1 in five dimensions, E^Upsilon. The twenty-third verifier is sent on 10.13, semiclass5.py and the
twenty-second's repairs; its verdict follows. Next: the five-dimensional c on Tangherlini.

*The twenty-third verifier (the same day; one agent, sent on 10.13, semiclass5.py and the twenty-second's repairs).* No
major finding, six minor and seven notes, all seated in the PR that seats 10.14. Minor: (1) the records called the
certificate's point one "his construction admits" -- shown is only that it lies below Lemma 4.4's five-dimensional
bound; his construction also asks e below the black-hole-side bounds of Proposition 5.1 (e', (5.9)-(5.10)) and h below
Theorem 5.2's h_0(e), which he never makes explicit (his one numerical example, p. 76, is plotted, not certified) --
repaired to "below the five-dimensional bound of his Lemma 4.4, h < e chosen here" wherever it stood, with the
uncertified h_0 said, and the black-hole-side bounds met on Tangherlini in 10.14; (2) semiclass5.py's docstring still
said h < e/10 -- now h < e; (3) the reflow of D55 collapsed ROUTES 4.4's numbered items and 4.13's bullets into run-on
paragraphs -- the list layout of d481823 restored with the new text; (4) "his p_v ((A.2))" was repaired in damping5.py
only, while the log said everywhere -- now the display of his section A.1 in 10.12 and ROUTES 4.13 too; (5) Proposition
10.10(iv) dropped Lemma 4.3's range [r_0/2, 2 r_0], beyond r_0 (1 + 1/v) of which c is not timelike -- now stated, with
e <= w < 1 in the proof; (6) "U6 a numerical measurement around it" -- U6's grid does not contain the point; now a
survey at larger e and h. Notes: (7) 10.13's and ROUTES 4.14's OPEN lists omitted section 6's own five-dimensional steps
(the weights of (6.1) with the density r^3, (6.4), (5.16)) and "with them his Theorem 6.2" overstated -- now listed, the
overstatement removed, and S^C of (4.17), section 6's one Minkowski input, said to carry (its computation, not an
instrument here); (8) Proposition 10.10(ii)'s translation into (5.14) rests on b_sf = a_sf + 1 and the |dg|
normalisation -- now labelled deduced, READ at p. 39 in this step; (9) the thresholds -(n - 2)/2, (n - 2)/2 were checked
at n = 3, 4 only -- now said (it checked n = 2, 5 too); (10) the paper set 0.000069 v^2 against his 0.000152, where the
like-for-like figure is the computed 0.000154, e_0/v^2 being nearly independent of v -- now said; (11) the paper's
settling paragraph omitted Theorem 7.1(4), the tf-admissibility -- now listed; (12) W1's control is the weight 1 at n =
4 but the weight 3/2 at n = 3 -- now said; (13) Lemma 3.9 is correct as printed (a flattened extract had lost its
parentheses) -- nothing to change. What held under its attack: W1-W6 and U1-U6 re-derived independently (its own B, S by
Lemma 3.9 at both points, its own Sturm counts and bisection for e_0, the a_01 misprint confirmed basis-independently),
every control and mutant failing on its stated sub-check, every READ at source, the 30 md5 rows, the line lengths and
the paper's guard. Its scan at the point (mpmath, l <= 3 x 10^6) found no root in [-100, 2) but lam = 2 at l = 0 and 1,
the least other upper real part 2.000003.

**D56 (2026-10-21, M: "Continue"): a constraint damping 1-form on five-dimensional Tangherlini (section 10.14; cform5.py
C1-C7), and the twenty-third verifier's findings seated.**

*The step.* ROUTES 4.5's order after D55: the five-dimensional c of [Hin26a] Proposition 5.1's kind. PR #76 had merged;
the branch is main at 1c45342. The twenty-third verifier, sent on 10.13, reported during this step; its findings are
seated above, beside D55, in the same PR.

*What was read.* At source (alphaXiv, 2026-10-21): [Hin26a] pp. 1-3, 38-41 (Proposition 5.1 and its proof, (5.1)-(5.13),
footnote 14: r_2 >= 81m/e^(1/2) on Schwarzschild), 41 (Theorem 5.2, (5.14)-(5.15)), 43, 53 (Proposition 5.1 (4) and (6)
in use), 67 (Theorem 6.2's proof: alpha_K = 1, alpha_sf = -C_0 - 2) and 93 (Theorem B.4). Re-reading p. 39 showed
condition (6) on sf to rest on a delta'_r fixed by (4), which this step then computed rather than assumed.

*What was computed.* cform5.py, in Kerr-Schild time on Tangherlini (mu = 1): (C1) S from its definition on the
Tangherlini metric, of order zero, angle-free, block diagonal, semiclass5.py's at mu = 0; (C2) condition (1), the inner
piece dt + (v/2) dr past timelike for every r > 0; (C3) condition (6) on [r_h/2, oo) at r_0 = 100; (C4) condition (3) at
r_0 = 100; (C5) (5.8) on sf, failing only within 0.00166 of v; (C6) the smallest integer r_0, 86, by every integer in
[2, 86], and 137 at e/4; (C7) (4)-(5) on sf at e = 1/102400, the thresholds b_sf < b* = 0.99341 and b_K > b_sf - b*, and
positivity on all of sf at the weights (1, -102). Selftest 7/7 (about a minute and a half), mutants 7/7. Found by
exploring before it was checked: C6's first form bisected over [30, 100] and so claimed a smallest r_0 it had not shown
-- now every integer is run, and (3) holds at 86 alone below 87; the first reading of (6) on sf fixed delta = 1/100
without the delta'_r that (4) sets -- now C7; the r_0 bound scales neither as e^(-1/4) nor as his e^(-1/2) at these e --
recorded as two measurements, not a law.

*What was deduced.* (4)-(5) off sf in a neighbourhood of it, delta_r not explicit, and the smoothing of c at r_0/2 and 2
r_0, both by his arguments (pp. 39, 41).

*Seated.* N1STAR-PROOF.md 10.14 with Proposition 10.11, and 10.12-10.13 repaired; cform5.py; semiclass5.py's docstring;
ROUTES-OPEN.md 4.4 (its list restored), 4.5, 4.13 (its bullets restored), 4.14 and the new 4.15; the README; the paper
(the settling paragraph, the Review bullet, Appendix A, Appendix C, Appendix D, D1-D56, the md5 rows). Labels: computed
(cform5.py C1-C7, exact; C6 a measurement), deduced, READ; nothing proved. OPEN: his Theorem 5.2 in five dimensions (the
3b-estimates of his section 5, with h_0), section 6's five-dimensional steps, Theorem B.1, E^Upsilon. The twenty-fourth
verifier is sent on 10.14, cform5.py and the twenty-third's repairs; its verdict follows. Next: route B's item 2
continues at his section 5 in five dimensions.

*The twenty-fourth verifier (the same day; one agent, sent on 10.14, cform5.py and the twenty-third's repairs).* No
major finding, four minor and six notes, all seated in the PR that seats 10.15. Minor: (1) "every bound his Proposition
5.1 places on e -- ... Theorem 4.9's ... is met by computation" claimed Theorem 4.9 for every h below an h_0(e), where
Proposition 10.9 is computed at h = 10^-6 (it ran the certificate at 10^-8 and 10^-12 too, the same counts) -- now
"Theorem 4.9's at h = 10^-6"; (2) "where Kerr needs three" put down to rotation a saving that is the time's: Hintz's
three pieces come from Boyer-Lindquist time, and on four-dimensional Schwarzschild in Kerr-Schild time dt + dr/4 serves
alone (its exact check) -- now said in 10.14, ROUTES 4.15 and cform5.py; (3) semiclass5.py's W3 docstring still carried
the thresholds without "at n = 3 and 4" and the translation into (5.14) as computed -- now as in 10.13(ii); (4) the
paper's settling sentence omitted the smoothing of c from what is deduced -- now added. Notes: (5) "by scaling 86
mu^(1/2)" is a deduction (now labelled), and its threshold analysis finds (3) iff r_0 > 85.521 r_h, (6) iff r_0 > 32.900
r_h, and at e/4 (3) iff r_0 > 136.787 r_h, so every r_0 > 85.52 r_h works -- now in 10.14 and ROUTES 4.15 as its
measurement; (6) footnote 14 reads "roughly r_2 >= 81m/e^(1/2)" -- "roughly" restored; (7) with <c, dr> > 0 it is -c#,
not c, that points into the black hole -- now said; (8) the paper's [Hin26a] entry repeated pp. 38-41, 53 and 67, and
10.14's READ omitted p. 93 -- merged, and added; (9) C6's control mutated the assertion, not the instrument -- now the
scan with the window of (3) widened to 121/100; (10) C7's positivity holds to rho_K < 51.33, beyond the stated 10 -- the
statement stands. What held under its attack: Proposition 10.11 and C1-C7 re-derived with its own code (Cartesian
Kerr-Schild coordinates, a Christoffel-free divergence), validated on Hintz's printed Lemma 4.4 entries and the misprint
10.13 named; Lemma 3.8's translation into f e G(c) + 2 (1 - e) <c, dr>^2 > 0 with the signs of (6); the threshold b* =
27307/27306 - 819205^(1/2)/136530; every control failing for its stated reason; every READ at source; every repair of
the twenty-third but (8)-(9) in semiclass5.py's W3; the 31 md5 rows.

**D57 (2026-10-21, M: "Continue please"): the gauge potential operator in five dimensions -- the inputs of [Hin26]
Proposition 6.12 (section 10.15; gaugepot5.py G1-G7) -- and the twenty-fourth verifier's findings seated.**

*The step.* ROUTES 4.5's order after D56: the rest of item 2. PR #77 had merged; the branch is main at 5886b9b. Of the
rest, the modification E^Upsilon of [Hin26] Proposition 6.12 is the piece whose inputs are computations; the
twenty-fourth verifier, sent on 10.14, reported during this step.

*What was read.* At source (alphaXiv, 2026-10-21): [Hin26] pp. 25-26 (section 1.4.1), 82, 113 (section 6, (6.1)-(6.6)),
117-119 (Lemma 6.6, (6.17), Lemma 6.8), 119-124 (section 6.4: Proposition 6.9, Lemmas 6.10-6.11, Proposition 6.12 and
its proof, (6.20)-(6.28)). His Step 1 needs (6.26), <f, omega*> = 4 pi (-i sigma^ + c_b gamma^) != 0, which holds when
(6.21) and (6.23) are real and of one sign; Lemma 6.10's kernel he takes from [AHW24] on Kerr.

*What was computed.* gaugepot5.py: (G1) the indicial roots of box^Ups on 4+1 Minkowski, his Lemma 6.6 reproduced in four
dimensions, the gap (0, 2) and, for e gam^2 > 0, (0, lam_s1,2) with 2 < lam_s1,2 < lam_s0, at the weight 2/3; (G2) the
stationary mode equations on Tangherlini for symbolic l, the dt and spatial parts decoupled; (G3) the identities behind
the kernel for l >= 1; (G4) the l = 0 kernel, W*; (G5) the cokernel functional delta(r - r_h) dr at every l; (G6) the
pairings, 4 pi^2 against his 4 pi (his reproduced), eta != 0, (6.23) = -12 pi^2 c_v - 8 pi^2 c_r; (G7) the first term of
f at infinity, rho^3 by the dimension. Selftest 7/7 (about a minute and a half), mutants 7/7. Found by exploring before
it was checked: the first pairing used r_h^n for the sphere's area, r_h^(n-1), and gave 4 pi mu against his 4 pi -- the
four-dimensional control caught it; G2's first control (2 delta delta* on the dt part) was vacuous, the divergence of a
stationary dt-form vanishing -- now on the spatial part; with the weight 1 the modification near infinity moves the
Coulomb root down into the gap rather than up.

*What was deduced.* The kernel of box(0) on Tangherlini is W* alone: A(r_h) = 0 and three energy identities with
positive forms for l >= 1, the l = 0 computation; delta(r - r_h) dr spans the cokernel once the index is 0; the
augmented operator of his Step 1 is injective in five dimensions, its f in the target space for alpha + 2 < 1.

*Seated.* N1STAR-PROOF.md 10.15 with Proposition 10.12, and 10.14 repaired; gaugepot5.py; cform5.py and semiclass5.py's
docstrings and C6's control; ROUTES-OPEN.md 4.4, 4.5, 4.15 and the new 4.16; the README; the paper (the settling
paragraph, the Review bullet, Appendices A, C and D, the [Hin26a] and [Hin26] entries, D1-D57, the md5 rows). Labels:
computed (gaugepot5.py G1-G7, exact), deduced, READ; nothing proved. OPEN: [Hin26c]'s low-energy theory in five
dimensions, his Step 2, mode stability of box at nonzero frequencies, his Theorem 5.2, section 6's five-dimensional
steps, Theorem B.1. The twenty-fifth verifier is sent on 10.15, gaugepot5.py and the twenty-fourth's repairs; its
verdict follows. Next: route B's item 2 continues at [Hin26c] and his section 5 in five dimensions.

**D58 (2026-10-22, M: "Continue"): mode stability of the 1-form wave operator at nonzero frequency in five dimensions --
the input of [Hin26] Proposition 6.9 (section 10.16; modes5.py M1-M5) -- and the twenty-fifth verifier's findings
seated.**

*The step.* ROUTES 4.5's order after D57: the rest of item 2. PR #78 had merged; the branch is main at 6d6a368. Of the
rest, the mode stability of the unmodified operator at sigma != 0 is the piece [Hin26] takes from another paper ([AHW24]
on Kerr), and the one a static background reduces to ODEs.

*The twenty-fifth verifier* (on 10.15, gaugepot5.py and the twenty-fourth's repairs): no MAJOR finding. Every computed
claim of Proposition 10.12 reproduced with its own code -- Cartesian coordinates for the indicial roots, the Hodge
Laplacian for the mode equations and pairings, and a search for a kernel element at l = 1, 2, 3 by integrating the
decaying solutions inward, none found -- and its READ claims matched at source. One MINOR: the record gave box^Upsilon
the kernel W*, which is the unmodified operator's (his Lemma 6.10 is on box, and E^Upsilon exists to remove it; it
computed 2 E_inf G delta* W* != 0); repaired in ROUTES 4.4 (twice), 4.16, 10.15 and the paper. Six notes (nine items),
seated: G3's control now mutates the operator (f -> 1 in the A equation) where it tripped a literal; the W3 docstring
has 10.13(ii)'s qualifier; 10.15's and 4.16's OPEN lists name the high-energy side (his Proposition 6.5, Lemma 6.4,
Lemma 6.1) and the regularity behind the kernel; the weight-1 root is (1 + (9 - 8 gam^2 (1 - 3e))^(1/2))/2, in (1, 2)
only for e < 1/3 and 0 < gam^2 (1 - 3e) < 1 (confirmed here from gaugepot5.indicial); the admissible weight is alpha + 2
in (0, 1), his alpha + 2 + eta < 3/2 being a target weight; the trace weight at the horizon is stated, 2/3, (6.23) being
the same at 1 since tr delta* W* = 0; (6.26) can vanish only if (6.23)/(6.21) <= 0; this record's z is 4 e gam^2, his e
gam^2; READ: E^Upsilon is Definition 4.1 on p. 81 (as the verifier read; Definition 4.2 is E^C), gaugepot5.py's pages
and 10.15's agree at 117-118, 10.14's Theorem B.1 is on p. 87, and the paper's [Hin26a] entry is merged. Fifteen older
lines that opened with "+ " or "> " inside a paragraph -- eleven in N1STAR-PROOF.md, two here, two in ROUTES -- are
reflowed locally; a first attempt that moved one word and cascaded left seven lines over 121 characters, was restored
from git, and redone as a local reflow.

*What was read.* From D57's reading (alphaXiv, 2026-10-21), [Hin26] pp. 118-119: Proposition 6.9 takes high energies
from his Proposition 6.5 and bounded |sigma| >= c_0 from the unmodified operator by [Hin26c] Theorem 9.5's uniform
Fredholm estimates. [KI03b] (ROUTES 4.1; 2026-10-22): (4.23), (5.17), (5.19), (5.20) at zero charge -- the vector and
scalar Maxwell master equations, which (iii) and (iv) reproduce.

*What was computed.* modes5.py: (M1) box = 2 delta G delta* = d delta + delta d on five arbitrary functions of all five
coordinates, Schwarzschild reproducing it and f = 1 - mu/r, not Ricci flat, failing; (M2) the scalar wave, V_0 =
(f/r^2)(kappa + 3/4 + 9 mu/(4 r^2)); (M3) the Maxwell vector type, V_1 = (f/r^2)(lam - 1/4 + 5 mu/(4 r^2)), the record's
harmonic co-closed with lam = (l + 1)^2; (M4) the Maxwell scalar type, R[r^3 F_tr] = (r^2 M_t)' + i sigma r^2 M_r, V_2 =
(f/r^2)(kappa + 3/4 - 7 mu/(4 r^2)), F_tr = 0 and M = 0 forcing the field to vanish, l = 0 by M_r = -i sigma F_tr/f, and
the converse; (M5) positivity for r > r_h at l >= 1 (and V_0 at l = 0; V_2 negative near the horizon at l = 0, the
control), the tortoise coordinate, Cartan. Selftest 5/5 (about 40 seconds), mutants 5/5. Found by exploring before it
was checked: the representative harmonic cos^l th cos l p1 of symbolic degree made the scalar-type reductions slow (164
s for the converse, and over 300 s for the Hodge identity at fixed l, stopped); an arbitrary function S of the angles
with Delta S = -kappa S imposed as a substitution rule took about a second and covers every harmonic, and the Hodge
identity on arbitrary functions of all coordinates 13 s; a zero test by simplify spent 149 s on a control's nonzero
expression, where expanding the numerator took one.

*What was deduced.* The unmodified operator has no mode at sigma != 0, Im sigma >= 0, on five-dimensional Tangherlini,
for modes smooth across the future horizon and outgoing at infinity: delta omega by the scalar master equation (an
energy identity for Im sigma > 0, the constant Wronskian for real sigma), then d omega by the Maxwell ones (positive
potentials at l >= 1, the equation itself at l = 0), then omega = (i/sigma) d(omega(T)) by Cartan, a scalar mode again.

*Seated.* N1STAR-PROOF.md 10.16 with Proposition 10.13, and 10.14-10.15 repaired; modes5.py; gaugepot5.py (G3's control
and the docstring) and semiclass5.py's docstring; ROUTES-OPEN.md 4.4, 4.5, 4.16 and the new 4.17; the README; the paper
(the settling paragraph, the Review bullet, Appendices A, C and D, the [Hin26a] entry and a new [KI03b], D1-D58, the md5
rows). Labels: computed (modes5.py M1-M5, exact), deduced, READ; nothing proved. OPEN: that the kernel elements of his
spectral family in five dimensions lie in the class; his Proposition 6.5 and [Hin26c] in five dimensions; the rest of
item 2 as before. The twenty-sixth verifier is sent on 10.16, modes5.py and the twenty-fifth's repairs; its verdict
follows. Next: route B's item 2 continues at [Hin26c] and his section 5 in five dimensions.

**D59 (2026-10-22, M: "Continue please"): strong trapping admissibility of the gauge potential operator in five
dimensions -- the input of [Hin26] Proposition 6.5, his Lemma 6.4 (section 10.17; trap5.py T0-T4).**

*The step.* PR #79 merged; the branch restarts at main a75e91f. Of item 2's rest, 10.15-10.16 named the high-energy side
of his Proposition 6.9 as OPEN: his Proposition 6.5, from [Hin26c] Theorem 9.16 with his Lemma 6.4 as the input at the
trapped set. The lemma's content is a computation on the null geodesic flow; the theorem is [Hin26c]'s microlocal
analysis.

*What was read.* At source (alphaXiv, 2026-10-22; firecrawl timed out twice at 60 s): [Hin26] pp. 113-116 -- section 6's
opening, (6.1) E^Upsilon = 0 near the trapped set, (6.2), Lemma 6.1, Remark 6.2, section 6.1 with (6.12)-(6.16c), Lemma
6.4 and its proof, Proposition 6.5; and [Hin26c] (arXiv:2606.28008v1) pp. 88 (Definition 4.13: Gamma_0 = {xi = H_G xi =
0} in the future characteristic set; Lemma 4.14), 90-91 (Proposition 4.19, r-normal hyperbolicity), 101-103 (Example
5.4, Remark 5.6 -- "we work in 3 + 1 dimensions for concreteness" --, Definition 5.8, Remark 5.9), 265.

*What was computed.* trap5.py: (T0) (6.13) in five dimensions from the full symbol of 2 delta G delta* on half
densities: principal part G Id, subprincipal part i Gam^c_ab d_zeta_b G, so S_sub = -i nabla_{H_G}; (T1) the trapped set
r^2 = 2 mu, xi = 0, with C = 4 mu sigma^2 > 0, the differentials independent, and the normal expansion rate (2
mu)^(-1/2) = 1/r_ph (four dimensions: r = 3 mu/2, 1/(3^(3/2) M)); (T2) H_G C = 0 and his frame's Gram matrix C J on the
characteristic set, its complement the angular covectors orthogonal to eta; (T3) nabla_{H_G} e_0 = 0, e_1 -> -2 sigma
e_0, e_2 -> -2 sigma e_1, nilpotent (four dimensions: the same, e_3 parallel); (T4) the skew part N + N^* of norm
2^(1/2) eta^(1/2) for diag(1, eta^-1, eta^-2). Selftest 5/5 (about 12 seconds), mutants 5/5. Found by exploring before
it was checked: (6.16c) prints +2 sigma where the computation gives -2 sigma in four dimensions as in five -- his
relation is the computed one with e_1 -> -e_1, the convention not identified, harmless since the matrix is nilpotent
either way; with his inner product diag(1, eta^-1, eta^-2, eta^-3) the norm is of size eta^(1/2), not O(eta) as his
proof says -- harmless, as it tends to 0; the first symbol check failed only through |sin th| in sqrt(-det g), removed
by the chart's volume factor; and the first expansion-rate check compared four dimensions with 1/r_ph, which holds in
five only.

*What was deduced.* His Lemma 6.4 in five dimensions: with diag(1, eta^-1, eta^-2) on span{e_0, e_1, e_2}/C^(1/2) and g
on the complement -- invariant and g-skew, nabla being metric -- the skew part of S_sub is below any eps at the photon
sphere, so box, and box^Upsilon with E^Upsilon vanishing there, is strongly trapping admissible; and the trapped set is
r-normally hyperbolic, the flow on it the periodic geodesic flow of the round S^3 at the normal rate 1/r_ph.

*Seated.* N1STAR-PROOF.md 10.17 with Proposition 10.14, and pointers in 10.15-10.16; trap5.py; ROUTES-OPEN.md 4.4, 4.5,
4.16, 4.17 and the new 4.18; the README; the paper (the settling paragraph, Appendices A, C and D, the [Hin26] entry and
a new [Hin26c], D1-D59, the md5 rows). Labels: computed (trap5.py T0-T4, exact), deduced, READ; nothing proved. OPEN:
[Hin26c] Theorem 9.16 in five dimensions, and with it his Proposition 6.5; the rest of item 2 as before. The
twenty-sixth verifier, on 10.16, has not reported; its findings will be seated when it does, and the twenty-seventh sent
on 10.17 after it, one at a time. Next: route B's item 2 continues at [Hin26c] and his section 5 in five dimensions.

**D60 (2026-10-22, M: "Continue"): the structure and threshold quantities of the gauge potential operator in five
dimensions -- [Hin26] Lemma 6.1, (6.11) and footnote 71 (section 10.18; thresh5.py U1-U4).**

*The step.* PR #80 merged; the branch restarts at main f2f7f3b. Of item 2's rest, [Hin26a] Appendix B (Theorem B.1, the
tf-admissibility of box^C) was read first and is a microlocal theorem -- Fredholm analysis and a spacetime solvability
estimate -- whose five-dimensional inputs are threshold quantities; so are [Hin26c]'s. 10.15 named two of them OPEN:
Lemma 6.1's structure and the regularity behind its deduced (a), whose threshold [Hin26] footnote 71 gives as 3/2 in
four dimensions.

*What was read.* At source (alphaXiv, 2026-10-22): [Hin26a] (arXiv:2606.27658v2) pp. 1-2, 11 and Appendix B pp. 85,
87-88, 90-91, 93, 98 (Theorem B.1, Proposition B.2 and its proof, Theorem B.4, section B.4); [Hin26] p. 124 (footnote
71) and pp. 113-115 again; [Hin26c] pp. 101-105 (Definitions 5.10-5.11 -- vartheta_H+ = sup spec (rho^2/(2 (r_+ - m)))
xi^-1 sigma_1((P_0 - P_0^*)/2i) over N^*H+, s > 1/2 + vartheta_H+ --, Lemma 5.12, Definition 5.13), 158 (Definition 9.4,
with (n - 1)/2 in general dimension), 161-163 ((9.16a)-(9.16c), Theorem 9.5 with (9.20)).

*What was computed.* thresh5.py: (U1) box^Upsilon on 4+1 Minkowski in t* = t - r and the Cartesian frame is -2 d_t* rho
(rho d_rho - 3/2 - S-bar) + (stationary), S-bar omega = gam (omega + omega_t dt* + e <dt*, omega> dt), exact on a
stereographic chart; (U2) its spectrum gam (1 - e), 2 gam, gam, his (6.11)'s, the weight 2/(D - 2) making it
dimension-free (at weight 1 in five dimensions, (3/2)(1 - e) gam); (U3) at N^*H+, K/f'(r_h) lower triangular with
diagonal 1 + c_v gam_H r_h, -1 + 2 c_v gam_H r_h, c_v gam_H r_h -- 4D control 1 + 2 c_v gam mu, -1 + 4 c_v gam mu, 2 c_v
gam mu, his 3/2 at gam_H = 0; (U4) g00 in rho^2 C^oo and g - g-bar = O(rho^2) on Tangherlini. Selftest 4/4 (about 8
seconds), mutants 4/4. Found by exploring before it was checked: S-bar came out right at a boundary point but a symbolic
simplify could not clear the sqrt(x^2) forms, nor the d_t*^2 coefficient; the inverse stereographic chart, on which |x|
= R exactly, settles both.

*What was deduced.* The horizon threshold is s > 3/2 in five dimensions, and for 10.15's c_H = -(1/2) chi dr (c_v = 0)
at every gam_H -- equality where his footnote says "close to"; Lemma 6.1's structure holds with rho d_rho - 3/2 and
S-bar his, (6.7) with a power to spare; outgoing kernel elements ~ rho^(3/2 + S-bar), the threshold at R_out -1/2 +
S-bar as in (9.16c).

*Seated.* N1STAR-PROOF.md 10.18 with Proposition 10.15, and a pointer in 10.15; thresh5.py; ROUTES-OPEN.md 4.4, 4.5 and
the new 4.19; the README; the paper (the settling paragraph, the Review bullet, Appendices A, C and D, the [Hin26] and
[Hin26c] entries, D1-D60, the md5 rows). Labels: computed (thresh5.py U1-U4, exact), deduced, READ; nothing proved.
OPEN: [Hin26c]'s estimates themselves in five dimensions, the threshold at R_in, and the rest of item 2. The
twenty-sixth verifier, on 10.16, has still not reported; its findings will be seated when it does, and the
twenty-seventh then sent on 10.17-10.18. Next: route B's item 2 continues at [Hin26c] and his section 5 in five
dimensions.

**D61 (2026-10-22): the twenty-sixth verifier's findings seated.**

*The verdict* (on 10.16, modes5.py and the twenty-fifth's repairs, checked at ff67ac6): no MAJOR finding. Every computed
claim of Proposition 10.13 reproduced with its own code -- the Weitzenboeck identity in Kerr-Schild Cartesian
coordinates at exact rational points, the reductions in a hyperspherical chart from Christoffel symbols on Gegenbauer
harmonics l = 0..4, the vector harmonic l = 1..6 -- the deduced mode stability walked step by step and found to hold,
the READ claims matched at source ([Hin26] pp. 81, 116-119, 124; [KI03b] pp. 13, 17-18), the twenty-fifth's repairs
made, the fifteen reflowed lines changed only in their breaks.

*Three MINOR, repaired.* (1) The unmodified operator was still called "the gauge potential operator" in the titles of
10.16 and 4.17, the README and the paper's Appendix A bullets for modes5.py, D58's title, and the older gaugepot5.py
bullets; each now says the 1-form wave operator or the unmodified operator. (2) "Positive potentials" was stated without
the spherically symmetric exception -- V_2 r^2/f = 3/4 - 7 mu/(4 r^2) at l = 0, -1 at r_h -- in the paper's main text
and Appendix A and twice in 10.16; each now says l >= 1, the l = 0 Maxwell sector settled by its own equation. (3) The
outgoing class read "an expansion in powers of 1/r": with integer powers it holds no nonzero outgoing field, the
five-dimensional ones carrying r^(-3/2), so the theorem would have been near-vacuous; it now reads a conormal function,
powers of r^(-1/2) sufficing, the conditions uniform on the sphere (the argument used only that the class excludes e^(-i
sigma r*)), in 10.16 and modes5.py.

*Six notes (eight items), seated.* V_1's constant is -1/4, now listed beside the 3/4 of V_0 and V_2; M5 now checks r* -
r + mu/r to its r^-3 coefficient, -mu^2/3, where it showed only o(1/r); the OPEN list names [Hin26c] Theorem 9.5(5)
(kernel elements in A^(3/2 - eps), 10.18(b) with S-bar = 0), the index 0 that makes injectivity invertibility (his p.
119), and the interior uniqueness carrying the vanishing inside the horizon; modes5.py's docstring says M3's control is
caught by its second sub-check and that M4 (e) is not used in the deduction; "F_tr = 0 forcing the field to vanish" now
needs M = 0 and kappa != 0 (ROUTES 4.17, D58); D58's "Six notes" counts nine items, now said; the paper's [KI03b] entry
adds the 2026-10-20 reading of (5.20) (D46); and ROUTES 4.1's F_ai = E_a S_i is now KI03b's F_ai = r epsilon_ab E^b S_i
at Q = 0 ((5.10b), p. 17, as the verifier read). D58's title, its count and its F_tr sentence are corrected in place,
this entry recording it.

*Runs.* modes5.py 5/5, mutants 5/5 after the changes. The twenty-seventh verifier is sent on 10.17-10.18 (trap5.py,
thresh5.py) and these repairs.

**D62 (2026-10-22, M: "Continue"): the inputs of [Hin26c]'s high-energy and Fredholm estimates in five dimensions --
[Hin26] Propositions 6.5 and 6.9 deduced (section 10.19; hienergy5.py V1-V4).**

*The step.* PR #81 merged at 93edd5e; its last commit (a10a62c, D61), pushed after the merge, was rebased onto main as
305fd4c and merged as PR #82; the branch restarts at main 6f1b61c. The twenty-seventh verifier, on 10.17-10.18, is still
out. 10.16-10.18 left OPEN the high-energy estimates ([Hin26c] Theorem 9.16, which with his Lemma 6.4 gives [Hin26]
Proposition 6.5), the threshold at R_in, and, for his Proposition 6.9, Theorem 9.5's kernel class, the index 0 and the
interior.

*What was read.* At source (alphaXiv, 2026-10-22): [Hin26c] pp. 81 (Definition 4.5), 98 (Proposition 4.24), 104-105
again (Definition 5.11(5)-(6)), 158-159 (Definition 9.4, on R^n), 161, 163, 167-168 (Proposition 9.10; (9.32),
vartheta_in = sup sigma_1^b(Im P_0-hat(0))(-2 dr/r) - 2 Re S; (9.37), "symmetric with respect to the Euclidean volume
density r^(n-1) |dr dg|"; (9.41) with (n - 1)/2), 174-175 (Theorem 9.16), 178, 180 (Propositions 9.25-9.27), 182
((Gamma.1)-(Gamma.4), (9.79)-(9.81), and the remark that delta_Gamma(0) is arbitrarily small for tensor-valued
equations), 191 (Proposition 9.35, dr future timelike), 193 (the proof of Theorem 9.16); [Hin26] pp. 116 (Lemma 6.4's
proof, diag(1, eta^-1, eta^-2, eta^-3); Proposition 6.5), 119 (Lemma 6.8's proof: vartheta_in = vartheta_out = S-bar = 0
for the unmodified box), 122 (orders r > -1/2 at R_in), 200 (Remark 10.2).

*What was computed.* hienergy5.py: (V1) on 4+1 Minkowski rho (rho d_rho - c) is skew for rho^(-5) d rho iff c = 3/2, and
for box^Upsilon at the weight 2/3 the first-order part at the incoming covector satisfies A_w + S-bar = D S-bar D, D the
radial reflection, exactly over the sphere -- four-dimensional control at the weight 1, the same; (V2) on Tangherlini
the trapped set of G_1 is r^2 = 2 mu, C = 4 mu, with nu = 4 (2 mu)^(-1/2), {phi_u, phi_s} = nu/f, beta_0 = 2, and the
gap nu/(4 beta_0) = (8 mu)^(-1/2), half trap5.py T1's rate -- four-dimensional control r = 3 mu/2, beta_0 = 3,
1/(3^(3/2) mu); (V3) at a point of the trapped set the connection on trap5.py's frame is nilpotent with V_perp
invariant, spec p_1 = 0, +-(2 eta)^(1/2), delta_Gamma(0) = (mu eta)^(1/2); (V4) W = f/r^2 has one maximum, 1/(4 mu) at
r^2 = 2 mu, there is no ergoregion, and g^-1(dr, dr) = f < 0 inside. Selftest 4/4 (about 25 seconds), mutants 6/6. Found
by exploring before it was checked: the first-order part at the incoming covector leaves the spectrum unchanged -- A_w +
S-bar is S-bar conjugated by the radial reflection, in five dimensions and in four -- so the threshold at R_in is the
mirror of R_out's; and the five-dimensional angular chart is singular at theta = pi/2, so V3's point is theta = pi/4.

*What was deduced.* vartheta_in = -2 S-bar, the threshold at R_in -1/2 - S-bar; (Gamma.1)-(Gamma.4) with delta_Gamma(0)
= (mu eta)^(1/2) -> 0; the dynamics and the interior; with 10.18, [Hin26c] Theorems 9.16 and 9.5 in five dimensions on
the reading that section 9, stated for general n, carries over -- so [Hin26] Proposition 6.5, and with 10.16, the index
0 and uniqueness inside the horizon, his Proposition 6.9.

*Seated.* N1STAR-PROOF.md 10.19 with Proposition 10.16, and pointers in 10.16-10.18; hienergy5.py; ROUTES-OPEN.md 4.4,
4.5 and the new 4.20; the README; the paper (the settling paragraph, the Review bullet, Appendices A, C and D, the
[Hin26] and [Hin26c] entries, D1-D62, the md5 rows). Labels: computed (hienergy5.py V1-V4, exact), deduced, READ;
nothing proved. OPEN: section 9's proofs line by line for n = 4; the low-energy theory and [Hin26] Proposition 6.12;
[Hin26a] Theorem 5.2, section 6 and Theorem B.1. The twenty-seventh verifier's findings will be seated when it reports,
and the twenty-eighth then sent on 10.19. Next: [Hin26c]'s low-energy theory in five dimensions.

**D63 (2026-10-22): the twenty-seventh verifier's findings seated.**

*The verdict* (on 10.17-10.18, trap5.py, thresh5.py and the D61 repairs, checked at a10a62c): no MAJOR finding. Every
computed claim of Propositions 10.14 and 10.15 reproduced with its own code -- S_sub(box) = -i nabla_{H_G} in ingoing
coordinates with hyperspherical angles, the trapped set, and nu by integrating null geodesics (0.620177 against (2
mu)^(-1/2) = 0.620174 at mu = 1.3), the frame relations at exact rational points, S-bar's spectrum in the t* frame, K at
N^*H+ -- the deduced Lemma 6.4 and 10.18's (a)-(b) held, the optimisation over fiber inner products was found legitimate
(Definition 5.11(4)-(5), Lemma 5.12), the READ claims matched at source, the D61 repairs were made consistently, and all
35 md5 rows matched.

*One MINOR, repaired.* Deduced results were summarised as computed: 10.15's "Lemma 6.1's structure (computed in 10.18)"
and "its threshold, 3/2, computed in 10.18", ROUTES 4.4's "its horizon threshold is 3/2 ... (computed)", and the paper's
settling paragraph, which also called the thresholds complete where the one at R_in was open, and said "also under the
horizon modification" where that holds for 10.15's c_H (c_v = 0) only, vartheta_H+ being 1 + c_v gam_H r_h in general.
Each now says K and S-bar computed and the threshold 3/2 deduced for 10.15's c_H, the paper "the horizon and outgoing
thresholds"; the README's and Appendix A's thresh5.py bullets likewise.

*Nine notes, seated.* (1) The sign of (6.16c), traced: with his sigma = -<., d_t> and the standard H_p the coefficient
is -2 sigma, and his source, [Hin24a] Proposition 3.21 (p. 60), obtains +2 sigma with Remark 3.22's e_2, printed with
the sign opposite to its (3.34b); recorded in 10.17's Remark (a), as the verifier read. (2) "O(eta)" against eta^(1/2):
Remark (b) stands, and his Proposition 8.3 (p. 149) has the same wording, now noted. (3) "Expansion rate 1/r_ph" is the
rate per unit t, the normalisation of [Hin26c] Proposition 4.19, not the nu of its (4.48)-(4.49): "per unit t" added in
10.17, ROUTES 4.18 and the paper's Appendix A, and in 10.19, 4.20 and hienergy5.py. (4) S-bar named both the
endomorphism and the number inf Re spec S ([Hin26c] (5.2), p. 100, now READ; [Hin26] footnote 60, p. 114, now READ): a
sentence in 10.18, 10.19, ROUTES 4.19, thresh5.py and hienergy5.py says which is which, and "his (9.20): rho^(1 +
S-bar)" now reads (9.21), rho^(1 + S). (5) thresh5.py's U4 docstring: g - g-bar = mu rho^2 dt^2 + (mu rho^2/(1 - mu
rho^2)) dr^2, and its control fails both conjuncts, now said. (6) ROUTES 4.19 now names K as Proposition 10.15(iii)
does, the symbol at N^*H+ being i xi f'(r_h) K; D60 and U3's code call that matrix K/f'(r_h), recorded here. (7)
Records: 10.18's READ now matches D60's (pp. 100, 104-105 with Definition 5.13, 161-163; footnote 60); the paper's
[Hin26a] entry adds D60's 2026-10-22 reading of Appendix B, its [Hin26c] entry p. 100 and pp. 161-163; Appendix C's
verification row adds the twenty-sixth and twenty-seventh. (8) D61's "Six notes" listed eight items, now said in place.
(9) The threshold at R_in is vartheta_in, a property of the operator, which the order functions must clear: 10.18's
wording repaired.

*Runs.* thresh5.py 4/4 and mutants 4/4, hienergy5.py 4/4, response5.py all pass, after the changes. The twenty-eighth
verifier is sent on 10.19 (hienergy5.py, D62) and these repairs.

**D64 (2026-10-22, M: "Continue please"): [Hin26c]'s low-energy theory in five dimensions -- [Hin26] Proposition 6.12
deduced (section 10.20; lowenergy5.py L1-L3).**

*The step.* PR #83 merged at its head 54ad36c (D62-D63); the branch restarts at main 34a8199. The twenty-eighth
verifier, on 10.19 and D63, is still out. 10.15 left OPEN the index 0, tf-admissibility and the estimates of [Hin26]
Proposition 6.12; 10.19 left the low-energy theory.

*What was read.* At source (alphaXiv, 2026-10-22): [Hin26c] pp. 61 (Lemma 3.11 -- the shift alpha + 3/2 from |dx| to a
b-density --, Definition 3.12, (3.47)), 193-195 (Theorem 9.36 and its proof; section 9.5: (9.110) with (n - 1)/2,
Theorem 9.38 with n/2 and -n + 2 + beta), 197-198 (Corollary 9.39; Proposition 9.40, "Suppose the spatial dimension
satisfies n >= 3", tf-admissible with all weights in (0, n - 2), by Hankel functions), 198-200 (Theorem 9.41 and its
proof, Remark 9.42, Corollary 9.43); [Hin26] pp. 117-124 again.

*What was computed.* lowenergy5.py: (L1) on 4+1 Minkowski the 1-form wave operator acts componentwise and, conjugated by
e^(i sigma r), its spectral family is Delta_e - sigma^2, exactly over the sphere; (L2) at n = 4, u = r^-1 w gives
Bessel's equation of order l + 1, with exponents l and -(l + 2), and the Hankel asymptotics at 0, at infinity and on the
imaginary ray (mpmath, l = 0, ..., 4), so the outgoing solution is excluded exactly for weights below 2; (L3) the shift
n/2 = 2, and d_sigma^2 box(0) W* = 2 g00 W* = -4 mu rho^4 dt + O(rho^5), so the augmentation lies in the target iff
alpha + 2 < 1. Four-dimensional controls: n = 3 throughout. Selftest 3/3 (about 7 seconds), mutants 4/4. Found by
exploring before it was checked: the large-argument Hankel check at x = 10^4 missed its tolerance at order 5, the
correction (4 nu^2 - 1)/(8x) being 1.2 x 10^-3 there, so it is made at 10^6; and the exponent equation, solved with a
positive unknown, returned one root.

*What was deduced.* Theorem 9.36 at n = 4; Proposition 9.40 at n = 4 (READ for n >= 3, the inputs of its proof
reproduced); his Lemma 6.8 in five dimensions; Corollary 9.43, index 0, so 10.15's horizon functional spans the cokernel
of box(0); and his Proposition 6.12 -- box^Upsilon with 10.15's modification mode stable on the closed upper half plane
-- on 10.19's reading of [Hin26c] section 9 at n = 4.

*Seated.* N1STAR-PROOF.md 10.20 with Proposition 10.17, and a pointer in 10.15; lowenergy5.py; ROUTES-OPEN.md 4.4, 4.5
and the new 4.21; the README; the paper (the settling paragraph, the Review bullet, Appendices A, C and D, the [Hin26]
and [Hin26c] entries, D1-D64, the md5 rows). Labels: computed (lowenergy5.py L1-L3; exact, L2's asymptotics numerical),
deduced, READ; nothing proved. OPEN: section 9 line by line at n = 4; [Hin26] section 6.5 and Lemma 6.13; his sections 7
and 8 in five dimensions, and [Hin26a] Theorem 5.2, section 6 and Theorem B.1. The twenty-eighth verifier's findings
will be seated when it reports, and the twenty-ninth then sent on 10.20. Next: [Hin26] section 6.5 in five dimensions,
or [Hin26a] Theorem 5.2.

**D65 (2026-10-22): the twenty-eighth verifier's findings on 10.19 (hienergy5.py, D62) and the D63 repairs, seated.**

*The verifier.* The twenty-eighth, on 54ad36c: no MAJOR finding; three MINOR findings and eight notes. Every computed
claim of 10.19 reproduced, by its runs and by computations of its own -- V1's symbol algebra in five dimensions at the
weights 2/3 and 1 and in four; nu by an RK4 integration of the flow at mu = 1.3, 2.480675 against 4 (2 mu)^(-1/2) =
2.480695; the loss at theta = pi/3 with a generic eta -- and every control fails at its stated sub-check. Deductions
(a)-(d) hold on the stated reading; every READ matched at source; the D63 repairs were made; all 36 md5 rows matched.

*Three MINOR, repaired.* (1) The incoming threshold, and "every input", were called computed where they are deduced --
10.19(d) and its last paragraph, 10.18's pointer, ROUTES 4.4 and 4.5, hienergy5.py's V1 and Deduced paragraph, the
paper's settling paragraph -- and two inputs were not addressed: the horizon's radial point structure (9.24) and a
global t* with dt* past timelike (his Definition 9.3). Each site now separates the computed (A_w + S-bar = D S-bar D,
nu, beta_0, the spectrum of p_1 at a point, W, the time orientation) from the deduced (vartheta_in and its threshold,
(Gamma.1)-(Gamma.4)) and names (9.24) and t* as those of a non-degenerate static horizon, stated and not computed; the
README's and Appendix A's hienergy5.py bullets add "(deduced)". (2) [Hin26c] section 9 was described as stated for
general n. It sets up general n for scalar operators only -- "the purely notational modifications required to treat
operators acting on vector bundles are left to the reader" (p. 158) -- and states Theorems 9.5 and 9.16 on the Kerr
model with three-dimensional numbers: (9.20), (9.21), (9.55) in Part (5) of the proof (p. 172), his Proposition 4.24 in
section 9.3.6 (p. 193); read again at source here (alphaXiv, 2026-10-22: pp. 157-159, 163, 165, 172-173, 193). The
reading in 10.19(d) is now (i) the scalar-to-bundle step and (ii) Theorems 9.5 and 9.16 restated for n = 4, with (9.20)
and (9.55) at 3/2 (10.18(b)) and Proposition 4.24 replaced by (c); its OPEN list adds the scalar-to-bundle step, Lemmas
9.20, 9.21 and 9.33, Parts (3) and (5) of section 9.2.3 and section 9.3.6; (a) and the last paragraph no longer say that
the dimension enters only through (n - 1)/2; ROUTES 4.4, 4.5 and 4.20, hienergy5.py and the paper say the same. No
conclusion changes. (3) V4's docstring claimed g^-1(dr) future directed, which its code did not check: it checked
f(r_h/2) < 0 and f'(r_h/2) > 0, the second unrelated to time orientation. V4 now checks f' > 0 for every r > 0 with
f(r_h) = 0, so the signs hold on the intervals and not at one point, and g_vr = 1, g(d_v, -d_r) = -1, g(g^-1 dr, -d_r) =
-1; Proposition 10.16(iv) states it.

*Eight notes, seated.* (1) V1's identity is structural -- S-bar = (1/2) M(dt - dr) and A_w + S-bar = (1/2) M(dt + dr), M
the first-order symbol of 2 E-bar G delta* -- so it holds by reflection covariance at every weight and in every
dimension: recorded in 10.19's proof and in V1. (2) The control "the outgoing covector" is a sign flip of A_w, which
does not enter at R_out: renamed in 10.19 and hienergy5.py. (3) Proposition 10.16(iii) called gamma_+ and delta_Gamma(0)
computed; they are computed at one point, and hold on Gamma by 10.17's p_1 = 0 on V_perp (deduced) and the symmetry,
which the verifier's check at theta = pi/3 agrees with: (iii) now states the point values and (b) the deduction. (4) The
sign in (Gamma.3) is a normalisation, phi_u -> -phi_u preserving (Gamma.2): said in (b). (5) [Hin26c] p. 100 ((5.2)) and
[Hin26] p. 114 (footnote 60), cited in 10.19 and hienergy5.py, are added to their READ lists, and p. 100 to ROUTES
4.19's. (6) The paper's Review bullet gave the twenty-seventh "(D61)" where its convention, the decision of the sections
read, gives D59-D60, and Appendix C gave the twenty-sixth and twenty-seventh the decisions that seated them: now D58 and
D59-D60 in both, and the twenty-eighth added. (7) His Proposition 6.5 asserts its constant uniform over a compact set of
parameters, and Theorem 9.16's loss is delta_Gamma(Im sigma - eps): (d) says both. (8) The paper wrote A_ω where the
supplement writes A_w: now A_w.

*Runs.* hienergy5.py 4/4 and mutants 6/6 after the change to V4. The twenty-ninth verifier will be sent on 10.20
(lowenergy5.py, D64) and 10.21 once 10.21 is seated.

**D66 (2026-10-22, M: "Continue"): [Hin26a] section 6 in five dimensions -- his Theorem 6.2 deduced from his Theorem 5.2
(section 10.21; cpmodes5.py K1-K3).**

*The step.* The next piece of route B item 2 after 10.20: [Hin26a]'s constraint damping, whose section 6 deduces the
mode stability of the constraint propagation operator -- his Theorem 6.2, [Hin26] Theorem 7.1 (1)-(2) -- from his
Theorem 5.2. 10.12-10.14 had computed the indicial roots, the semiclassical inputs and a c on Tangherlini, and left
section 6's own steps OPEN.

*What was read.* At source (alphaXiv, 2026-10-22): [Hin26a] pp. 1-3, 41-42 (Theorem 5.2, (5.14)-(5.16), footnote 15),
66-69 (the end of section 5.2.7, Definition 6.1, Theorem 6.2 and its proof, (6.1)-(6.4), Remarks 6.3-6.4) and 93
(Theorem B.4), with pp. 9-11, 38-43, 47, 51, 54, 64, 87 and 98 read earlier the same day; [Hin26] p. 135 ((7.3)-(7.6)).
His proof fixes alpha_K = 1 and alpha_sf = -C_0 - 2, applies Theorem 5.2 with C_0 + 1 and Theorem 4.9 with C_0 + 4, puts
a mode's outgoing part in A^1 by the regular-singular ODE of (6.4), and gets the index 0 from Theorem B.1 with [Hin26c]
Corollary 9.43, or from the radial ODEs of a static metric.

*What was computed.* cpmodes5.py: (K1) on 4+1 Minkowski at the trace weight 2/3, box^C = -2 d_t* rho (rho d_rho - 3/2 -
S-bar^C) plus a stationary operator -- the d_t* d_r coefficient 2 Id, no d_t* times a tangential derivative, no d_t*^2
-- with spec S-bar^C = h^-1 {2 (1 - v), (1 - e)(1 - v), 1 - v (3x)}; (K2) at the incoming covector A_w + S-bar^C = D
S-bar^C(-v) D, spec h^-1 {2 (1 + v), (1 - e)(1 + v), 1 + v (3x)}; (K3) the weights: the slab's +1/2, a mode's data in
rho^(-2-eps) H-bar_b (r^3), alpha_sf = -C_0 - 5/2, l in [-C_0 - 2, 0). Four-dimensional controls: his (7.5) spectrum
with the shift 1, and his weights. Selftest 3/3 (about 5 seconds), mutants 3/3. Found by running: the first version
checked only the d_t* coefficient, so the form -2 d_t* rho (rho d_rho - ...) rested on the shift; the d_t* d_x
coefficients are now checked too. The twenty-eighth verifier's note on a mislabelled control in hienergy5.py applied
here as well: K2's control is the sign flip of A_w.

*What was deduced.* (6.4) on Tangherlini with 10.14's c; Part (1) and the injectivity of Part (2) from Theorem 5.2 in
five dimensions with alpha_sf = -C_0 - 5/2 and alpha_K = 1 (10.13's five-dimensional (5.14)); the index 0 by the radial
ODEs, c being spherically symmetric, with 10.12's roots and their even split at Proposition 10.9's point, for C_0 <= 96;
(B.13)'s window in five dimensions; so [Hin26a] Theorem 6.2 on five-dimensional Tangherlini, conditional on his Theorem
5.2 there, which stays OPEN.

*Seated.* N1STAR-PROOF.md 10.21 with Proposition 10.18, and pointers in 10.12, 10.13 and 10.20; cpmodes5.py;
ROUTES-OPEN.md 4.4, 4.5 and the new 4.22; the README; the paper (the settling paragraph, Appendices A, C and D, the
[Hin26a] entry and the [Hin26c] entry with D65's readings, D1-D66, the md5 rows, and Appendix D's mpmath sentence, which
said "the three that import" damping5.py where every program importing it needs mpmath). Labels: computed (cpmodes5.py
K1-K3, exact), deduced, READ; nothing proved. OPEN: [Hin26a] Theorem 5.2 and Theorem B.1 in five dimensions; [Hin26]
Theorem 7.1(4), section 6.5, Lemma 6.13 and sections 7-8. The twenty-ninth verifier is sent on 10.20-10.21
(lowenergy5.py, cpmodes5.py; D64, D66). Next: [Hin26a] Theorem 5.2 in five dimensions, or [Hin26] section 6.5.

**D67 (2026-10-22, M: "Continue"): the inputs of [Hin26a] Theorem 5.2 in five dimensions -- the theorem deduced on a
reading (section 10.22; solv5.py Q1-Q4).**

*The step.* 10.21 rested on [Hin26a] Theorem 5.2 in five dimensions, OPEN. [Hin26] section 6.5 was weighed first and set
aside for now: its Proposition 6.18 is organised by the indicial roots of the linearized gauge-fixed Einstein operator
([Hin26] Lemma 8.4), not yet in five dimensions, and only its Proposition 6.15 stands alone.

*What was read.* At source (alphaXiv, 2026-10-22): [Hin26a] pp. 9, 12-16, 25-27, 38, 41-44, 47-48, 51-52, 54, 56, 58-60,
64, 66; [Hin26] pp. 113, 118, 124-125, 128-129, 131-132 and 138 (sections 6.5 and 7.2, to weigh them). Proposition
5.16's energy estimates rest on Lemma 5.14, stated for any time-oriented Lorentzian vector space, and Corollary 5.15,
stated on R^(1+n) and for n-dimensional manifolds of bounded geometry (p. 60); Propositions 5.5-5.6 on Lemmas 3.5 and
3.7 alone ("does not rely on any fine properties of the null-geodesic flow", p. 44); and the weights enter only through
Proposition 5.1 (4)-(5).

*What was computed.* solv5.py Q1-Q4 (Proposition 10.19): Tangherlini in Kerr-Schild time is a 3sc-metric, g^-1 =
eta^-1 - mu r^-2 k# k#, its Christoffel symbols in mu rho^3 C^oo by Gamma(lam x; mu) = lam^-1 Gamma(x; mu lam^-2), two
powers beyond (2.12) (Schwarzschild: rho^2); r^2 G(d tau) = -(1 - tau^2) - mu r^-2 (1 + tau)^2, so d tau is past
timelike for g_3b for every T < 1, uniformly; dr is future timelike on [r_h/2, r_h); and his Proposition 5.1 (4)-(5)
holds at 10.21's weights (1, -C_0 - 5/2) for every C_0 >= 0, and on all of sf with rho_K <= 10 at C_0 = 96. Selftest 4/4
(about 15 seconds), mutants 4/4. Found by running: the first Q1 took r = |x| literally, and its scaling check over 125
components ran past three minutes; it was stopped by PID, and Q1 now treats r as an independent symbol with d_i =
d/dx_i + (x_i/r) d/dr, the scaling being a homogeneity in (x, r) jointly.

*What was deduced.* Lemma 5.3 and Propositions 5.5-5.6, 5.8-5.12 and 5.16 have their inputs in five dimensions; on the
reading that his 3b-analysis (sections 2.3 and 5.2) holds there, his Theorem 5.2 on Tangherlini at (v, e) = (1/2,
1/102400) with 10.14's c, for alpha_sf < b* - 1 and alpha_K > alpha_sf + 1 - b*, h_0 not explicit; with 10.21, his
Theorem 6.2 there for C_0 <= 96, on the same reading.

*Seated.* N1STAR-PROOF.md 10.22 with Proposition 10.19, and pointers in 10.21; solv5.py; ROUTES-OPEN.md 4.4, 4.5 and the
new 4.23; the README; the paper (the settling paragraph, the Review bullet, Appendices A, C and D, the [Hin26a] entry,
D1-D67, the md5 rows). Labels: computed (solv5.py Q1-Q4, exact), deduced, READ; nothing proved. OPEN: the line-by-line
reading of [Hin26a] sections 2.3 and 5.2 at n = 4, and h_0; his Theorem B.1 and [Hin26] Theorem 7.1(4); [Hin26] sections
6.5, 7.2 and 8 in five dimensions. The twenty-ninth verifier is still out on 10.20-10.21; 10.22 goes to the thirtieth.
Next: [Hin26a] Theorem B.1 in five dimensions, or [Hin26] section 7.2.

**D68 (2026-10-22): the twenty-ninth verifier's findings on 10.20-10.21 (lowenergy5.py, cpmodes5.py; D64, D66),
seated.**

*The verifier.* The twenty-ninth, on c5d17a2: no MAJOR finding; four MINOR findings and twelve notes. Every READ it
checked matched at source, all 38 md5 rows matched, every control fails at its stated sub-check, and an independent
symbol computation, S-bar^C = (r/2) B(dt - dr) and A_w + S-bar^C = (r/2) B(dt + dr) with B(zeta) = -2 iota_{zeta#} G C,
reproduces K1's and K2's spectra at both weights and dimensions. It found 10.21(b)'s r_* - r = -mu/r - mu^2/(3 r^3) +
..., the data weight, the weights and the n/2 shift right, and his Theorem 4.9(3) the even split the record uses.

*Four MINOR, repaired.* (1) Theorem 6.2(2) in five dimensions was stated "at that point and for C_0 <= 96, with h below
the h_0 of Theorem 5.2", but the roots are known at h = 10^-6 alone, and whether that lies below h_0(e) is not
certified. 10.21(e) now says (1) and the injectivity of (2) for every h in (0, h_0), the invertibility of (2) at h =
10^-6 provided it lies below h_0; 10.22(e), ROUTES 4.4, 4.22 and 4.23 and the paper ("its zero energy part at one
parameter point") say the same. The direct route needs C_0 <= 100; his C_0 + 4 (p. 67) serves his adjoint route, now
said, and the Theorem 1.1(2) analogue holds for C_0 <= 98; Theorem 5.2 is applied for C_0 + 1, also said. (2) The
Fredholm property of (6.1), on which index 0 gives invertibility, was used and not named: 10.21(d) now names it --
[Hin26c] Theorem 9.36 at n = 4 -- with box^C's threshold at the conormal bundle of the horizon below -C_0 - 1/2, not
computed here and OPEN in five dimensions (his Remark 5.7: the damping pushes it below any fixed number for small h).
(3) 10.20 used a wider reading of [Hin26c] than 10.19(d)'s: Lemma 3.11 and (3.47), Theorems 9.36-9.41 and Corollary 9.43
at n = 4 with alpha + 2, section 9.5 again for scalar operators. 10.20(e), the pointers in 10.15 and 10.16, ROUTES 4.21,
the paper and lowenergy5.py now say so. (4) Proposition 10.17(iii) called d_sigma^2 box(0) W* = 2 g00 W* computed; L3
types g00 (thresh5.py U4) and W*'s leading term (10.15) and computes their product, the identity d_sigma^2 = 2 g00 Id
being his Definition 9.4's: now labelled deduced, in 10.20 and lowenergy5.py.

*Twelve notes, seated.* (1) cpmodes5.py's docstring said D65: now D66. (2) Only (B.13)'s l-window is dimension-free; its
beta-range carries the density's shift ([Hin26] p. 137): "l-window" in 10.21, cpmodes5.py, ROUTES 4.5 and 4.22, the
README and the paper; the beta-range is taken up with Theorem B.1. (3) Checks that compared typed constants: K2's window
is now read off the computed spectra, each least eigenvalue shown below the others; K3's data weights are solved from
the integrability exponent; L2's top is read off the computed exponents; L3's shift is taken from its own computed
threshold; K3's top 2 and L3's rho^3 are typed from damping5.py U3 and 10.15(vi), where they are computed, and now say
so. (4) The lower end 0 of (0, 2) is READ (his Proposition 9.40, the adjoint condition), not computed: L2, the README
and ROUTES 4.21 now say so. (5) 10.20's setting called the augmentation "a functional at the horizon"; (6.24)'s row is
<., f*> with f* compactly supported and <W*, f*> = 1, the horizon functional entering through (6.26): repaired. (6)
10.21 credited 10.13 with the five-dimensional (5.14), which 10.13 deduces: repaired. (7) The constants C_0 + 1, C_0 + 4
and the Theorem 1.1(2) range: see (1). (8) 10.14's all-of-sf positivity was checked at (1, -102); 10.22's Q4 (D67)
checks it at 10.21's weights, at C_0 = 96 on all of sf and for every C_0 at the critical points. (9) ROUTES 4.4 called
[Hin26c]'s low-energy theory OPEN beside its deduction; D67 already replaced it by the line-by-line readings. (10) The
two t* conventions, t - r (L3, 10.18) and t - r_* (10.15(vi)), differ by O(mu/r) and move d_sigma box(0) W* only at
rho^5: said in 10.20 and lowenergy5.py. (11) lowenergy5.py's dead code removed. (12) The paper's [Hin26a] entry adds pp.
1-3 to its section 6 group, and its [Hin26c] entry (3.47) and Remark 9.42.

*Runs.* cpmodes5.py 3/3 and mutants 3/3, lowenergy5.py 3/3 and mutants 4/4, after the changes. The thirtieth verifier is
sent on 10.22 (solv5.py, D67) and these repairs.

**D69 (2026-10-22): [Hin26a] Theorem B.1 and [Hin26] Theorem 7.1(4) in five dimensions (tface5.py F1-F4; section
10.23).**

*The step.* With Theorem 5.2's inputs computed (10.22), the next piece of item 2 was his Appendix B, the transition face
problem on Minkowski space, from which [Hin26] Theorem 7.1(4) takes the tf-admissibility of box^C. READ at source
(alphaXiv): [Hin26a] pp. 85-88, 93-94, 96-98; [Hin26] pp. 136-137.

*Computed.* tface5.py F1-F4: (F1) box^C on 4+1 Minkowski in t* = t - r at the trace weight 2/3 is homogeneous of degree
-2, all 147 terms; (F2) the beta-range at the origin is (0, 2 + C_0], the density's shift n/2 = 2; (F3) at (1/2,
1/102400) the cf threshold alpha_cf > 1 - b*, bracketed at d = 0.9934 and 0.9935 in cform5.py's T, and -(1/2) r^2
l(dr/r) with characteristic polynomial (lam - v)^3 (lam^2 - (3 - e) v lam + (2 - e) v^2 - e) and positive eigenvalues;
(F4) section B.4's (alpha_sf, alpha_cf) = (-5/2, 5/2), the closing integral divergent, l = -1/2 in the l-window, beta =
7/2 for C_0 >= 3/2, (B.33)'s data shifts +1/2 and -1/2 from Omega's one time direction, and beta' = -beta + 2 - eps in
range iff beta in [-C_0, 2). 4/4, mutants 4/4, about 10 seconds; the four-dimensional controls reproduce his numbers.

*Deduced (10.23).* Proposition B.2 on the reading of 10.19-10.20, Theorem B.4 on 10.22's reading in its edge-b version,
Theorem B.1 on 4+1 Minkowski with beta in (0, 2 + C_0], and [Hin26] Theorem 7.1(4) with every beta in [-C_0, 2), at (v,
e) = (1/2, 1/102400), C_0 <= 100, and h = 10^-6 if that is below h_0. Nothing proved.

*Decisions.* (1) Hintz calls -(1/2) r^2 l(dr/r) positive definite with respect to Lemma 3.3's fiber inner product
because its eigenvalues are positive; the record computes the eigenvalues, deduces the rest as he does, and labels F3
so. (2) (B.33)'s data weights are not typed: their +1/2 and -1/2 are computed from the density in (tau, r), and are
dimension-free. (3) The closing integral is computed, not compared. (4) After a first passing run, F1's separate d_t*
sub-check, implied by the homogeneity, was replaced by a count of the d_t* terms, F3's threshold was bracketed directly,
F4's data shifts and closing integral were computed rather than typed, and the page of the Lemma 3.3 quotation corrected
to 96.

*Records.* 10.19-10.22's OPEN lists and ROUTES 4.4, 4.5, 4.22 and 4.23 point to 10.23 and 4.24; ROUTES 4.24; the README
(thirty-two programs); the paper's settling paragraph, review bullet, Appendices A, C and D, its [Hin26a] and [Hin26]
entries and the md5 table (40 rows).

*Next.* The thirtieth verifier's findings on 10.22 and D68 are seated when it reports, and the thirty-first is then sent
on 10.23 and tface5.py. Then [Hin26] sections 6.5, 7.2 and 8 in five dimensions.

**D70 (2026-10-22): the thirtieth verifier's findings on 10.22 and D68 (solv5.py; D67, D68), seated.**

*The verifier.* The thirtieth, on f0c106f: no MAJOR finding; four MINOR findings and thirteen notes. All three
instruments pass their selftests and mutants, every control fails at its stated sub-check, all 39 md5 rows matched; it
confirmed Q1's scaling at a rational point with the true r = |x|, Q4's thresholds to +-10^-3 and its positivity for C_0
in {0, 50, 96, 100, 200} with mpmath, and the D68 split (C_0 <= 100 direct, <= 98 for Theorem 1.1(2), (1) and
injectivity for every h < h_0, invertibility at 10^-6) at source.

*Four MINOR, repaired.* (1) "Every input ... is computed" overstated the labels: (4)-(5) off the critical points and the
smoothing of c (10.14(a)-(b)), Lemmas 3.3-3.8 (10.13(i)) and the uniformity Corollary 5.15 asks (p. 60) are deduced from
computed quantities. 10.22's setting and summary, ROUTES 4.4 and 4.23 and solv5.py's docstring now say "computed or
deduced from computed quantities"; 10.22(d) deduces the uniformity from (i) and c in rho_sf C^oo. The D67 entry's
"(4)-(5) holds ... for every C_0 >= 0" is superseded likewise (positive roots at the critical points for every C_0). (2)
His text was described as stated for general n where only Lemma 5.14 and Corollary 5.15 are (pp. 58-59); the rest of
section 5.2 is written in 3+1 (charts on S^2, p. 60; alpha_sf < -1/2 in Proposition 5.11, p. 54) and is to be read at n
= 4: 10.22's summary now says so. (3) The horizon-threshold caveat of D68 had not reached ROUTES 4.23 or 10.22's OPEN
list: added to both and to 4.23's OPEN line. (4) 10.21(d): the root statement dangled after a lower-case "its"
(repaired); Remark 5.7 concerns the spacetime estimate (5.21), so the threshold argument is now "by the mechanism of his
Remark 5.7, stated there for (5.21)"; his own Fredholm citations for (6.1), [HHV21, Theorem 4.3], [Vas21b, section 6],
[Vas18, Theorem 6.9] (p. 68), are named, with [Hin26c] Theorem 9.36 at n = 4 standing in their place; the condition is
written vartheta_H+ < -C_0 - 1/2, the threshold 1/2 + vartheta_H+ of 10.18's convention below -C_0; p. 44 added to
10.21's READ.

*Thirteen notes, seated.* (1) mu rho^2 runs to 4 at r = m: [0, 4] in 10.22(a) and solv5.py. (2) (10.49) is only
continuous at r_0/2 and 2 r_0; 10.22(a) now cites the smoothing (10.14(b), his p. 41) and r >= 3 r_0, and 10.23(a)
likewise. (3) Propositions 5.5-5.6 also use "only simple causal information" near tau = 0 and r = m (pp. 44-45), which
is 10.22(d): in the setting and (b). (4) delta_sf is not a continuity argument: C5 forces delta_sf > 0.0034, and (5)
holds there because T' at the sink does not depend on rho_K (C7; 10.14(iv)): in (c). (5) Q4's Sturm check now runs at
C_0 = 100, the largest C_0 10.21 uses (it held at 96; the verifier's corner minimum at 100 is 103.5). (6) [Hin23d]
replaced by his [Hin26d] section 3 (p. 19), the source he cites for the 3b-calculus. (7) The dimension also enters
through the trace weight 2/(D - 2); the thresholds are now compared at e = 0 (0 against his -1/2) and at e = 1/102400
separately, in 10.22 and in 10.23's summary. (8) solv5.py's Q1-Q4 labels now say what follows "so" is deduced, and Q2
computes the bound on all of tau in [0, T], r in [m, oo] (bound - G = T^2 (1 - s^2) + mu r^-2 (1 + T s)^2 at tau = T s),
not only its limit; the controls stay as they were, not vacuous, as the verifier found. (9) 10.21(b) now cites the e =
1/102400 thresholds (10.22(c), Q4). (10) h_0 = h_0(e, C_0), depending also on the weights, in 10.21(e), 10.22(e) and
ROUTES 4.23. (11) 10.20(e)'s "widened to (iii)" now reads "widened, for (iii), to". (12) Corollary 5.15 is on p. 59, not
60 as the D67 entry has it. (13) The README's mpmath sentence now covers every program importing those three.

*Runs.* solv5.py 4/4 and mutants 4/4 after the changes; response5.py all pass. Next: the thirty-first verifier on 10.23
(tface5.py, D69) and these repairs; and [Hin26] section 8 in five dimensions, its Lemma 8.4 first.

**D71 (2026-10-23): the thirty-first verifier's findings on 10.23, tface5.py, D69 and D70, seated.**

*The verifier.* The thirty-first, on 1012c7d (identical content at 8ccda3e): no MAJOR finding; eight MINOR findings and
seven notes. It confirmed the beta-range (0, 2 + C_0], the dimension-free +-1/2 shifts of (B.33), the cone-face
threshold as the translation of his (4.5), and, with [Hin26c] Theorem 9.38's general-n statement, F2's range and F4's
decay and threshold; it re-derived T's characteristic polynomial independently (b* = 0.993407313835418), read the D70
repairs at source, and found every md5 row current. Its first run stopped on a usage limit and resumed.

*Eight MINOR, repaired.* (1) "beta' in range for some eps > 0 iff beta in [-C_0, 2)" was false as an iff (beta < -C_0
passes with eps = -C_0 - beta): now "for every sufficiently small eps > 0", in 10.23 (iv) and (e), ROUTES 4.24 and
tface5.py, and F4 now tests the endpoints with symbolic eps and delta instead of typing the brackets. (2)
tf-admissibility has two halves ([Hin26c] Definition 5.10, p. 104; his p. 137); 10.23(e) now carries the adjoint half:
an element of the adjoint kernel, at the ztf weight -n + 2 + beta, is improved at ztf by [Hin26c] Theorem 9.38(5) and at
R_in to the decay 3/2 + S_in - eps, S_in = h^-1 (1 - e)(1 + v) from 10.21 K2, so lies where -l - 1 < -1/2 + S_in, the
l-window's lower end -- computed in F4. (3) The index 0 of Proposition B.2 is his relative index argument (p. 91), not
Theorem 9.38, whose part (3) gives only the independence of the weights; its numbers are now computed in a new F5: the
free 1-form operator's r-roots at the origin in five dimensions, -3, -2 | 0, 1 (l = 0), -l - 3, -l - 2, -l - 1 | l - 1,
l, l + 1 (scalar l >= 1), -l - 2 | l (vector), windows containing (-2, 0), crossing counts 2, 3, 1 equal to 10.12's; the
four-dimensional run reproduces his p. 91. 10.23(b) states the step, and pp. 89-91 are in the READ lists. (4) F3's
four-dimensional control was typed: T is now built from semiclass5.py for any n, and as e -> 0 (e symbolic, B being
singular at e = 0) the four-dimensional eigenvalues are 1 - 2d, 1/2 - d and 3/2 - d (twice), so d < 1/2, his alpha_cf >
1/2 ((4.7)); the five-dimensional are 2 - d (three times), 1 - d and 2 - 2d, so d < 1, 10.13's W3; at e = 1/102400 the
four-dimensional first zero is d = 0.4956, which F4 now uses. (5) Labels: F2-F5's docstrings say what follows "so" is
deduced; the README and the paper's Appendix A say tf-admissibility is deduced and that the sink threshold is 10.22's,
met. (6) Hypotheses: C_0 <= 100, the point and h = 10^-6 if below h_0 are now in the paper (settling sentence and
Appendix A), the README and ROUTES 4.4 and 4.5. (7) D70's supersession of "for every C_0 >= 0" now reaches ROUTES 4.23
("positive roots at the critical points for every C_0 >= 0"), solv5.py's Q4 label and the paper's Appendix A. (8) The
paper's thresholds now say "0 and 0 as e -> 0".

*Seven notes, seated.* (1) The quotation now reads "and is thus positive definite" (10.23, tface5.py). (2) 10.23(c)
cites cform5.py C7 for the half-line d < b*. (3) "The smaller root of q(d, 0)". (4) q(d, 0) is now derived from det T in
F3, not typed. (5) 10.23(a) now cites Proposition 10.9 directly, which is stated on 4+1 Minkowski. (6) Control coverage:
F3 adds the characteristic polynomial with n - 2 copies of v, F4 his top 1 claimed, F5 his window claimed; 7/7 caught.
(7) Small items: the 10.21(d) sentence restructured ("It is Fredholm by ... which stands here in place of his own
citations ..."); "only simple causal information" is attributed to Proposition 5.6's proof in 10.22 and its indentation
repaired; the paper's Appendix C row ends in ";"; verbose output prints decimals where it can. The label (10.23) of an
earlier equation shares its number with the section; it is cited elsewhere and stays.

*Runs.* tface5.py 5/5 and mutants 7/7, about 20 seconds; solv5.py 4/4; response5.py all pass. Next: [Hin26] Lemma 8.4 in
five dimensions (D72), its computations under way; the thirty-second verifier on 10.23's repairs and that section.

**D72 (2026-10-23): the thirty-second verifier's findings seated; [Hin26] Lemma 8.4 in five dimensions (10.24).**

*The verifier.* The thirty-second, on 3868a8e: no MAJOR finding; five MINOR findings and nine notes. It reran tface5.py
(5/5, mutants 7/7), solv5.py and response5.py and found the 40 md5 rows current; it recomputed F3's T and its limits,
F5's free roots by a Kelvin transform, and the adjoint half's S-tilde independently, from box^C's formal adjoint in the
incoming coordinate T = t + r: h^-1 {(1 - e)(1 + v), 2 (1 + v), 1 + v (n - 1 times)}, his p. 137 at n = 3 and 10.21
K2's at n = 4.

*Five MINOR, repaired.* (1) F4's "top 1" mutant was caught only by a typed top == n - 2, its endpoint equalities
carrying an offset that made them identities in the top: the offsets and the typed line are gone, and the mutant fails
at the endpoints, 1 - eps against -eps. (2) The adjoint half's S_in was typed where D71 called it computed: F4 now
computes S-tilde by the verifier's construction (s_tilde), asks the mixed coefficient -2 Id and no d_T^2 term, takes the
bottom of the spectrum, and a third control claims the other bottom h^-1 (1 - e)(1 - v); the dual weight -l - 1 is
labelled READ (his p. 137). (3) The paper's solv5.py bullet said "on all of the spatial face at C_0 = 100" where Q4
checks rho_K <= 10 (the verifier finds positivity lost near rho_K = 51.6): now "on the spatial face for rho_K <= 10 at
C_0 = 100". (4) D71's repair (6) said the proviso "h = 10^-6 if below h_0" was in the paper; it was not: the settling
sentence and Appendix A's tface5.py bullet now carry it. (5) 10.23's heading and Proof said F1-F4: now F1-F5 (D69, D71).

*Nine notes, seated.* (1) 10.23(b)'s hanging indent restored. (2) 10.23(b) says why [Hin26c] Theorem 9.38(3) does not
give the index: it makes the index independent of theta and of the weight, so with Corollary 9.39 it would give index 0
from tf-admissibility at theta = 0, which is what is being proved. (3) 10.23(b) adds the variable order l > -1/2 at R_in
and < -1/2 at R_out ([Hin26a] p. 91), which keeps the operator Fredholm as h^-1 -> 0, where (B.13)'s window empties. (4)
10.23(e) cites Corollary 9.39 (Definition 5.10 for every n) and the parenthetical to (9.115) (p. 195), the same
condition for every n, gives the five-dimensional density rho^-4 (p. 196), and records the verifier's comparison at ztf
(beta < 2 again) as not computed here. (5) "improved first at ztf by that theorem" now names the normal-operator
argument of its proof (p. 196). (6) F3's limit e -> 0 is a substitution, T's entries being polynomial in e: the
docstring and 10.23's Proof say so. (7) F5 now asks every root simple and found (multiplicities 1, as many as the
degree). (8) solv5.py's Q4 label: "every C_0 >= 0". (9) 10.23's Proof gives the 90 terms to the program; the READ lists
of 10.23, tface5.py and ROUTES 4.24 add [Hin26c] Theorem 9.38(3), its proof, Corollary 9.39 and Proposition 9.40; ROUTES
4.24's heading says D69, D71. The paper's hung4.py bullet regained its indentation.

*Lemma 8.4 (10.24; lin5.py E1-E5).* [Hin26] Lemma 8.4 lists the indicial roots of the linearized gauge-fixed Einstein
operator L by harmonic type, through those of box^Ups and box^C, and proves them by determinants computed in
Mathematica; Lemma 8.5 and Proposition 8.6 (tf-admissibility) rest on it. lin5.py builds L on 4+1 Minkowski from its
definitions (Cartesian, r an independent symbol, the harmonics of C^2 = R^4 with z^p a symbol so that l is symbolic) and
reads off the indicial matrices of r^2 L at a point. Computed: the types are preserved and his (8.5) holds at two points
(E1); det N_L = c (lam + l)(lam - l - 2) det N_Ups(lam - 1) det N_C(lam + 1) / D, every parameter symbolic, D = (lam -
1)^2 at s0 and s1, lam (lam - 2) at v1, 1 for l >= 2, and at the tensor type, which four dimensions lacks, det N_L = c
(lam + l)(lam - l - 2) (E2); his (1)-(5) recomputed in four dimensions (E3); the factors are gaugepot5.py's and
damping5.py's, and without damping the roots are integers outside (0, 2), as many on each side (E4); at the point (v,
e_C, gam_C, e_U, gam_U) = (1/2, 1/102400, 10^6, 1/100, 1/100), for l <= 12, the roots are simple, none has real part in
(0, 1], the types split 4 | 4, 6 | 6, 7 | 7, 2 | 2, 3 | 3, 1 | 1, box^C's nonpositive ones lie below -101, the least
positive real part is 1.000003, the greatest negative -3.3333 x 10^-7, the least distance from Z of a non-integer root's
real part (|lam| <= 50) 7.3846 x 10^-8, and 0 is a root at s0 and s2 only, its kernel annihilated by the gauge operator
(E5). Deduced for every l, with 10.12(i)'s box^Ups roots and Proposition 10.9's box^C roots: his Lemma 8.4 in five
dimensions, the gap beginning at 0 -- which 10.12 left "not computed here" -- and containing (0, 1]; Lemma 8.5; and
Proposition 8.6, both halves, on the readings of 10.19-10.23 but for the spectrum of his Lemma 8.2's S-bar_{E^Ups, E^C},
which the domain step of the kernel half needs. His cokernel argument says 3 roots are crossed at scalar type l >= 2
where his own list has 7 on each side, 3 being the 1-form count; the argument needs only that the two counts agree, and
10.24(d) says so.

*Three repairs inside the computation.* The first full run failed E1 at s0: N(lam) at the two points differed by the
ratio of r^2 there (25 against 9), the images carrying r^-2; every indicial matrix is now read off r^2 times the images,
which changes the determinants by constants only, and E1 passes. E5 now also reports the greatest negative real part
(the delta of his Proposition 8.6's proof) and the least distance from Z of a non-integer root's real part (his (8.13)).
The next run failed E4's comparison of det N_C with damping5.py's polynomials: the ratio is a power of gam_C alone,
damping5.py normalizing by powers of h = 1/gam_C, so the comparison now allows that power and nothing else (a helper
test: c gam_C^2 accepted, gam_C + 1 refused).

*Runs.* lin5.py 5/5 (about 50 minutes), mutants 4/4; tface5.py 5/5 (about 25 seconds), mutants 8/8; solv5.py 4/4;
response5.py all pass; md5 rows current. Next: the thirty-third verifier on 10.24, lin5.py and these repairs; then the
spectrum of S-bar_{E^Ups, E^C} (his Lemma 8.2) and (8.7) in five dimensions.

**D73 (2026-10-23): the thirty-third verifier's findings on 10.24, lin5.py and D72, seated.**

*The verifier.* The thirty-third, on 5795bd5: no MAJOR finding; five MINOR findings and seven notes. It reran lin5.py
(5/5; mutants 4/4), tface5.py (5/5; 8/8), solv5.py, response5.py, damping5.py and gaugepot5.py, found the 41 md5 rows
current, and recomputed the factorization by an independent construction -- a true r, other real harmonics, D Ric from
the linearized Christoffel symbols, the indicial matrices solved jointly at other points -- at s0-s3, v1-v3 and t2-t4,
symbolically where it could and at two random parameter points otherwise, with the stated D; the four-dimensional
control; E5's numbers from the full determinant, to every printed digit; and, from the factors, a scan to l <= 60 (no
root in (0, 1], even splits, the (8.13) distance 1.94 x 10^-8 at l = 50). It read every quotation of 10.24 at source,
and his "3" on p. 153 in the example after his Definition 2.30 (p. 67), the 1-form count.

*Five MINOR, repaired.* (1) Lemma 8.5 "for every parameter" overstated it: 0 is a simple root at s0 only if box^C has no
root at 1, which Proposition 10.9 gives at its point; 10.24(b) and its summary now say "for every z > 0 at Proposition
10.9's point". (2) 10.24(a) used, unstated, that box^Ups has no root in (-1, 0); it now says why, for every z > 0 and l
(at s0 (1 - (9 + 4z)^(1/2))/2 < -1; Q's negative roots solve lam (lam - 1) = s > l (l + 1) >= 2; the others are 1 - l
and -l). (3) The paper's Lemma 8.4 sentence dropped "at that point" and the factor at l <= 1: both restored; ROUTES 4.4,
4.5 and 4.25, the README and lin5.py's docstring now say "at the point" too. (4) "Coulomb root" was wrong at v1, where D
removes box^C's root 3 (its v1 roots are 3 and -1 - 2 v gam_C): lin5.py's docstring and the paper's lin5.py bullet now
say "2 (s0, s1) or 3 (v1)". (5) N(r^-1 delta_{E^Ups} G, 0) in 10.24(iv) is N(r delta_{E^Ups} G, 0), his N(rho^-1 ...)
with rho = 1/r; the code was right.

*Seven notes, seated.* (1) 10.24(c) states the five-dimensional improvement, (n - 1)/2 + S-bar - eps = 3/2 + min spec
S-bar - eps by [Hin26c] Theorem 9.38(5), his 1 - eps with (8.7), and (d) records that S-bar enters (8.17)'s Fredholm
setting only through admissible orders along the deformation, which any continuous S-bar allows, so (d) rests on the
readings. (2) Forward pointers: 10.12's "not computed here" and ROUTES 4.13's OPEN bullet now point to 10.24 and 4.25.
(3) The headings of 10.23 and ROUTES 4.24 add D72. (4) 10.23(iii) says the limit e -> 0 is a substitution. (5) The
equation label (10.24) shares its number with the new section, as (10.23) did; it is cited elsewhere and stays. (6)
lin5.py's "two generic points" is now "two points" (x_4 = 0 at one). (7) 10.24(a) names the closest pair at the point,
s1's physical 3 and box^Ups's 3 + z/12, 3.3 x 10^-7 apart; and 10.24(d) gives his "3" its source, p. 67.

*Runs.* lin5.py's changes are to its docstring only (its AST is unchanged, checked), so its 5/5 and 4/4 of D72 stand;
response5.py all pass; md5 rows current. Next: the spectrum of S-bar_{E^Ups, E^C} (his Lemma 8.2) and his (8.7) in
five dimensions, the one input Proposition 8.6 lacks.

**D74 (2026-10-23): [Hin26] Lemma 8.2's S-bar and (8.7) in five dimensions (10.25, sbar5.py).**

*M's words.* "Continue please", after PR #88 (D71-D73) merged; the branch restarted from main (b3ed5d0).

*What and why.* 10.24 left one input of [Hin26] Proposition 8.6 OPEN: the spectrum of S-bar_{E^Ups, E^C}, the
endomorphism by which 2 L-bar's d_t* terms differ from the wave operator's ((8.3b)), and his (8.7), min spec S-bar = 0,
with which his proof improves the decay at sctf to 1 - eps before the outgoing threshold (p. 152). His Lemma 8.2 (p.
146) gives S-bar as 1/2 rho^-1 times the d_t* coefficients of 2 E^C delta G + 2 (delta* + E^C) E^Ups G, with diagonal
2 (1 - v) gam_C, (1 - v) gam_C, (1 - e_C)(1 - v) gam_C, (1 - e_Ups) gam_Ups, gam_Ups, 0, 2 gam_Ups ((8.8)).

*Computed (sbar5.py S1-S3, exact).* On 4+1 Minkowski in t* = t - r: the wave operator is -2 d_t* rho (rho d_rho - 3/2)
plus a stationary operator; 2 L - box is first order with d_t* coefficient 2 rho S-bar, S-bar a constant 15 x 15 matrix
(the same characteristic polynomial at two points). Its spectrum is {0 (x5), gam_Ups (x3), 2 gam_Ups, (1 - e_Ups)
gam_Ups, (1 - v) gam_C (x3), 2 (1 - v) gam_C, (1 - e_C)(1 - v) gam_C}: the union of box^Ups's S-bar (10.18's) and
box^C's (10.21's), computed by the same construction, with five zeros; every eigenvalue >= 0, so min spec S-bar = 0, his
(8.7). The four-dimensional run gives his (8.8)'s seven values with multiplicities 1, 2, 1, 1, 2, 2, 1 in his order. And
the consequences: the improvement to 3/2 - eps (his 1 - eps), rho^(3/2 - eps) in rho^l L^2(r^3 dr) iff l < -1/2 - eps,
and (8.18a) beta_sctf < 3/2 (his 1).

*Deduced (10.25).* His (8.4) on Tangherlini, as 10.18 deduces (6.7); and the step of Proposition 8.6's kernel half that
10.24(c) left OPEN, so that Proposition 8.6 holds at Proposition 10.9's point for small gam_Ups on the readings of
10.19-10.24 alone.

*Two corrections inside the computation.* The first draft of S2 claimed the spectrum independent of the trace weight;
the run refused it: at the weight 1 in five dimensions the two eigenvalues (1 - e) gam become (3/2)(1 - e) gam, as
thresh5.py's control already records for box^Ups, and the minimum stays 0; S2 now checks that. And S2's incoming
control (t* = t + r) was described as giving a negative eigenvalue; it gives none -- its constraint part is gam_C {2 (1
+ v), (1 - e_C)(1 + v), 1 + v}, cpmodes5.py K2's spectrum at R_in -- and it is caught because the union fails; the
docstring and 10.25 say so.

*Runs.* sbar5.py 3/3 (about a minute), mutants 3/3; response5.py all pass; md5 rows current (42). Next: the
thirty-fourth verifier on 10.25, sbar5.py and the D73 repairs.

**D75 (2026-10-23): [Hin26] Proposition 8.3 in five dimensions, strong trapping admissibility of L (10.26, strap5.py).**

*M's words.* "Continue please", after PR #89 (D74) merged; the branch restarted from main (03650e6). The thirty-fourth
verifier, sent on D73-D74, is still reading.

*What and why.* His Proposition 8.3 (pp. 147-149) makes 2 L strongly trapping admissible for fixed modification
parameters (footnote 77: needed for b-regularity with a fixed loss). His proof writes i S_sub(2 L) = H_G + sigma A in the
frame of (6.16b) and the splitting (8.11), prints the 10 x 10 A, triangularizes it in (8.12) with eigenvalues 0 (6x),
-2 (1 - e_C) gam c_2, -2 gam c_2 (2x), -4 gam c_2, all >= 0 because c_2 = -g^-1(c_C, e_0) < 0, and weights (8.12) by
powers of eta. 10.17 had carried the frame to five-dimensional Tangherlini (his Lemma 6.4).

*Computed (strap5.py P1-P3, exact).* On an abstract quasi-orthonormal frame: with his sign the computed A equals his
printed matrix in all 100 entries, triangular in his (8.12) with his diagonal (P1); in five dimensions det(lam - A) =
lam^10 (lam + 2 gam c_2)^3 (lam + 4 gam c_2)(lam + 2 (1 - e_C) gam c_2) -- 3 (1 - e_C) at the trace weight 1 -- and a
constant basis triangularizes A for every c (P2); with c's angular part zero, A commutes with the rotation of the angular
plane, and in rotation-adapted units it is block triangular with scalar blocks, the rotation skew within each unit (P3).

*Deduced (10.26).* His Proposition 8.3 on five-dimensional Tangherlini: 10.14's c = a(r) dt + b(r) dr has no angular
part and is past timelike at the photon sphere, so c_2 < 0 and the blocks are >= 0; the inner product weights the
angular pairs alike, so the rotation of the plane along the flow -- the one point four dimensions lacks -- stays skew.

*Three corrections inside the computation.* The first run of P2 compared characteristic polynomials built on two
symbols named lam with different assumptions (charpoly's generator carries none), so equal polynomials compared
unequal: lam is now plain. The draft claimed the spectrum the same at the trace weight 1; the run refused it -- the
last eigenvalue becomes -3 (1 - e_C) gam c_2, as sbar5.py found for S-bar -- and P2 now checks both. P3's eta-rescaling
was written W A W^-1 where the orthonormal coordinates give W^-1 A W; fixed. And the paper's new sentence counted four
nonzero eigenvalues where there are five.

*Runs.* strap5.py 3/3 (a few seconds), mutants 3/3, each control failing for its stated reason (8 entries differ at
the computed sign; A not triangular with e_1^2 moved; A not commuting with the rotation at c_4 = 1/3); response5.py
all pass; md5 rows current (43). Next: the thirty-fourth verifier's findings on D73-D74 when it reports, then the
thirty-fifth on D75; his sections 8.4-8.5 in five dimensions.

**D76 (2026-10-23): the thirty-fourth verifier's findings on 10.25, sbar5.py, D73 and D74, seated.**

*M's words.* "Continue please", after PR #90 (D75) merged; the branch restarted from main (8d51f67).

*The verifier.* The thirty-fourth, on 49c0f00: no MAJOR finding; four MINOR findings and eight notes. It reran sbar5.py
(3/3; mutants 3/3) and response5.py (all pass), found the 42 md5 rows current, and recomputed S-bar by a route that
shares no code with sbar5.py: by hand from principal symbols, S-bar = rho^-1 [E^C sigma_delta(dt*) G + sigma_delta*(dt*)
E^Ups G], in his null splitting (5.27) at a point -- at n = 3 his (5.28) at h = 0 entry for entry, (8.8) with its
starred entries; at n = 4 lower triangular with sbar5.py's spectrum; at the trace weight 1 only the two (1 - e) entries
scaled by 3/2; and the 1-form S-bars equal to thresh5.py U2, cpmodes5.py K1 and his (7.5). It gave the union its reason:
S-bar = XY with X = [E^C | sigma_delta*] and Y = [rho^-1 sigma_delta G; rho^-1 E^Ups G], and YX is block triangular with
diagonal blocks S-bar^C and S-bar^Ups because sigma_delta G sigma_delta*(xi) = -|xi|^2/2 vanishes at the null dt*,
whence (n + 1)(n + 2)/2 - 2 (n + 1) zeros at every trace weight. It read [Hin26c] Theorem 9.38(2), (5) and Proposition
9.40 at source (arXiv:2606.28008v1, pp. 195, 197), and checked each D73 repair against the thirty-third verifier's list.

*Four MINOR, repaired.* (1) (8.8)'s multiplicities were misstated as 2, 2, 1, 1, 2, 1, 1; in his order they are 1, 2, 1,
1, 2, 2, 1, the ranks of the summands of his splitting (5.27). 10.25, sbar5.py's docstring and D74 above are corrected
in place, and S2 now compares the n = 3 spectrum with his seven values at those ranks in his order, which the
set-and-sorted comparison could not see. (2) ROUTES 4.5's "Next" named sections 8.3-8.5; D75 had already rewritten it to
6.5, 7.2, 8.4 and 8.5, right now that Proposition 8.3 is deduced in 4.27. (3) The paper's S-bar sentence reads "that it
needs", and its label is now "the spectrum computed, the improvement deduced". (4) Proposition 8.6 now carries both
hypotheses, Proposition 10.9's point and small gam_Ups, in the README, the paper's lin5.py and sbar5.py bullets, ROUTES
4.4 and 4.5, and the summaries of 10.24 and 10.25.

*Eight notes.* (1) The hanging indents of 10.24(b) and of ROUTES 4.13's OPEN bullet are restored. (2) The headings of
10.25 and ROUTES 4.26 add D76; those of 10.24 and ROUTES 4.25 would pass 121 characters with D73, D74 and D76, so they
stay and this LOG records the edits. (3) The paper's sbar5.py bullet says "the diagonal of his (8.8)", which is what S2
recomputes. (4) The READ ranges begin at p. 144, where section 8 fixes c_Ups = r^-1 dt and gam_Ups << 1. (5) 10.25(b)
now cites what his proof cites, [Hin26c] Theorem 9.38(5)'s parenthetical, the domain inclusion itself, under part (2)'s
threshold -1/2 + S-bar, here -1/2; (iii) is the cross-check. (6) The operator of that step, with the unmodified
symmetric gradient, has minimum 0 as well: the verifier computed {0 (ten times), gam_Ups (three times), 2 gam_Ups, (1 -
e_Ups) gam_Ups}, and S2 now checks it at gam_C = 0, which 10.25(ii) states. (7) 10.24(d) and its summary no longer read
as OPEN and computed at once. (8) 10.17's "Proposition 8.3 (p. 149)" is p. 147.

*Runs.* sbar5.py 3/3 (about a minute), mutants 3/3, the new checks refusing the misstated ranks; response5.py all pass;
md5 rows current. Next: the thirty-fifth verifier on 10.26, strap5.py, D75 and these repairs; and [Hin26] section 8.4,
his Proposition 8.8, in five dimensions.

**D77 (2026-10-23): the thirty-fifth verifier's findings on 10.26, strap5.py, D75 and D76, seated.**

*The verifier.* The thirty-fifth, on cca4070: no MAJOR finding; three MINOR findings and eight notes, all in the
records. It reran strap5.py (3/3; mutants 3/3), sbar5.py and response5.py, found the 43 md5 rows current, and recomputed
A by a route that shares no code with strap5.py: on concrete static Schwarzschild (r = 3M) and Tangherlini (r^2 = 2 mu),
along an equatorial circular null orbit, nabla_{H_G} from the Christoffel symbols along X = 2 zeta^#, E^C sigma_1(i
delta) G in coordinates with iota_{zeta^#}, in 10.17(iii)'s frame -- the connection matrix -2 sigma, 10.17's sign, in
both dimensions; the characteristic polynomials of P2, with 3 (1 - e) at the weight 1 and -3 m (1 - e) gam c_2 at the
symbolic weight m; P2's basis and P3's units holding with its A, and their controls failing; and, with 10.14's c at r^2
= 2, G(c) = -39/1280000, <c, dt> = -1/100, c_2 = -1/200 < 0. It read [Hin26] pp. 34, 113, 115-116, 144-149 and 152, and
[Hin26c] Definition 5.8 (pp. 102-103), Theorem 9.38 (p. 195) and Lemma 4.14 (p. 88) at source, and checked each D76
repair, patching S2 to the misstated ranks to see it fail.

*Three MINOR, repaired.* (1) ROUTES 4.25 and 4.26 still listed his Proposition 8.3 as OPEN; both now point to 4.27,
where it is deduced. (2) The paper's record of verifiers stopped at the thirty-third: its section 8 paragraph and
Appendix C's verification row now carry the thirty-fourth and thirty-fifth, and Appendix C's range reads D1-D77. (3) The
README's lin5.py bullet now carries "for small gam_Ups" on Proposition 8.6.

*Eight notes, seated.* (a) The sign: 10.17's s = -2 is his +2 read in the frame with e_1 -> -e_1 (and so c_1 -> -c_1);
P1 now checks it -- after that change of frame the computed A equals his printed matrix in all 100 entries -- and
10.26(i), its proof, ROUTES 4.27, the README and the paper say so. (b) P1 now compares the diagonal in his order, not
sorted. (c) P3's control breaks the commutation and the block triangularity both (five entries below the unit blocks,
recounted here); the docstring and 10.26 name both. (d) The paper's "reproduced" now says "with his sign convention".
(e) 10.26(a)'s degree 0 comes from the normalization by C^(1/2), H_G C = 0 keeping the connection matrix unchanged under
it. (f) iota_{e_2} is his notation, the contraction with the vector e^2 of the dual frame; the docstring and 10.26 say
so. (g) gam > 0 has its clause: sigma > 0 on the future characteristic set, d_t being timelike outside the horizon
([Hin26c] Lemma 4.14, (4.41)). (h) 10.26(iii) states the angular pair's normalization: in his 2 e_3 (x)_s e_4 the
rotation acts on (e_3 e_4, e_3^2 - e_4^2) as [[0, 2], [-2, 0]], both members of norm^2 2.

*Runs.* strap5.py 3/3 (a few seconds), mutants 3/3; response5.py all pass; md5 rows current. Next: [Hin26] section 8.4,
his Proposition 8.8 in five dimensions (D78), and a thirty-sixth verifier on these repairs with it.

**D78 (2026-10-23): [Hin26] Proposition 8.8 in five dimensions, mode stability (10.27, gmodes5.py).**

*What and why.* [Hin26] section 8.4 opens with Proposition 8.8, mode stability of L-hat(sigma) at 0 != sigma, Im
sigma >= 0. His proof (pp. 153-154) takes his Theorem 7.1(1), his Proposition 6.12 and [AHW24] Theorem 6.1(1): every
outgoing mode of D Ric is pure gauge, on Kerr through the Teukolsky equation. The first two are in five dimensions
already (10.21(e), 10.20(e)); the third was not. On Tangherlini the Kodama-Ishibashi decomposition [KI03] (read for
10.3, and now at its sections 2, 3 and 5 and Appendices A-B) reduces each harmonic type to one master equation, and
gmodes5.py computes that reduction from D Ric at n = 3.

*Computed (gmodes5.py G1-G5, exact).* A harmonic enters through its Taylor jets at a point of S^3 with rational sines,
every jet free but for its defining equations and their derivatives -- every harmonic of the type at once, the
isometries carrying the point anywhere. (G1) D Ric annihilates delta* omega for arbitrary jets; the tensor type gives
[KI03] (5.3) and V_T = (f/r^2)(l (l + 2) + 3/4 + 9 mu/(4 r^2)), 10.16's scalar wave potential. (G2) The vector type:
delta*(r^2 B V) shifts f_a by (r/2) D_a B and H_T by -k_V B/2; in H_T = 0, E_T = -(k_V/(2 r^3)) D_a(r^2 F^a), and Omega
= r^2 F^r/(i sigma) turns E_a = 0 into the master equation with V_V = (f/r^2)(l (l + 2) + 3/4 - 27 mu/(4 r^2)). (G3) The
scalar type: [KI03]'s gauge 1-form, -2 X_a S dy^a - (2 r^2/k) H_T S_i dz^i, leaves their F, F_ab; the seven reduced
equations; at sigma != 0, E_t, E_r and E_tr give exactly their (2.24a-c) with Z = i sigma Z~ (the other sign fails all
three), the remaining three one constraint that the flow preserves, their Phi (3.1) solving (3.5) with Q of (3.7), and
det[Phi; Phi'; C] = -r^4 (r^2 - mu)^5. (G4) l <= 1 at sigma != 0, pure gauge: scalar l = 0 by the algebraic gauge f_tt =
H_L = 0; vector l = 1 by E_r = r^2 d_t F^(1)/(2 (r^2 - mu)); scalar l = 1 by the algebraic gauge f_tt = f_t = H_L = 0,
determinant (r^2 - mu)(sigma^2 r^4 - mu)/(4 r^6); the eliminations over Q(3^(1/2), i)(r, sigma) at mu = 1 by the
homothety, every pivot's factors free of r powers of sigma. (G5) The potentials positive at l >= 2, Q >= 16 m (m - 3)(m
+ 9) for 3 < m <= 12 and Q >= 16 m^3 + 60 m^2 for m >= 12 (corrected in D79); in ingoing coordinates Gamma^lam_rr = 0,
and the master fields free of 1/f.

*Deduced (10.27).* (a) [AHW24] Theorem 6.1(1) on five-dimensional Tangherlini, in the class of 10.16: each master
equation as in 10.16(a); the gauge 1-forms in the class -- covariant on the orbit space at l >= 2, algebraic at l <= 1
with the sphere sigma^2 r^4 = mu removable, smooth across the horizon by the ingoing r-row ODE. (b) His Proposition 8.8
there, on the readings of 10.19-10.26, at Proposition 10.9's point with gam_Ups small; the kernel elements' class and
the interior uniqueness OPEN, as in 10.16.

*Notes on the computation.* (1) Zero tests by expand left the 1/f fractions uncombined, so D Ric(delta* omega) = 0 and
the vector match failed at first; every comparison now cancels. (2) The l = 1 elimination by rref took sixteen minutes
and divided silently by its pivots; it now runs over a fraction field at mu = 1, in about two minutes, every pivot kept,
and the factors free of r are powers of sigma. (3) The reverse direction of the scalar type -- that [KI03] (3.14)
carries every master solution to a solution -- ran for over half an hour unfinished and is not needed for uniqueness;
what is computed is the direction the argument uses, from the equations to the master equation, with Phi = 0 forcing the
invariants to vanish. (4) The master fields are built from static components, which carry 1/f at the horizon; written in
ingoing components they are free of it (G5), which is what puts them in 10.16's class.

*Runs.* gmodes5.py 5/5 (about five minutes), mutants 5/5; response5.py all pass; md5 rows current (44). Next: the
thirty-sixth verifier on 10.27, gmodes5.py, D77 and D78.

**D79 (2026-10-23): the thirty-sixth verifier's findings on 10.27, gmodes5.py, D77 and D78, seated.**

The thirty-sixth verifier read d47dbd0 read-only, every program run from an archive of it, and recomputed independently:
its own D Ric (equal to d/d eps Ric(g + eps h), annihilating d_mu g and delta* omega, agreeing with the record's dric in
all 25 components at the point), explicit harmonics (a TT tensor from two self-dual Killing forms, k_T^2 = 6; co-closed
vectors at l = 2 and 3; zonal scalars at l = 2 and 3; cos chi and a Killing field at l = 1) and the exceptional ranks at
numeric points, complex sigma among them. Verdict: D78 holds; no major finding; five minor findings and eight notes,
each seated here.

*Minor.* (1) Q >= 16 m (m - 3)(m + 9) is false for m > 12 (l >= 4): at x = 0 Q = 16 m^3 + 60 m^2, below the bound there;
at m = 21 Q's minimum on [0, 1] is 174636 against 181440. Q > 0 held by the code's own case split. Repaired in 10.27(v)
and in gmodes5.py's G5, docstring and check, which now verifies both branches -- Q - 16 m (m - 3)(m + 9) = 1296 x^3 +
(624 m - 144) x^2 + 36 m (12 - m)(1 - x) on 3 < m <= 12, every coefficient of Q(12 + p, x) nonnegative for p >= 0 -- and
records the failure at m = 21; D78's entry corrected in place. (2) The paper's Appendix C range stood at D77: now D79.
(3) ROUTES 4.25-4.27's OPEN lists did not point to 4.28: each now names his Proposition 8.8 deduced there. (4) The paper
stated Proposition 8.8 without its class and open items: it now says smooth across the horizon and outgoing at infinity,
deduced on the same readings, the kernel elements' class and the uniqueness inside the horizon open. (5) The paper's
[KI03] and [Hin26] entries lacked the reads of 2026-10-23: added ([KI03] sections 2, 3 and 5 and Appendices A-B; [Hin26]
pp. 25, 28, 34, 113-117, 135-137, 144-154).

*Notes.* (a) His Proposition 6.12 is a statement on all of X: omega must be continued into the part of X inside the
horizon as a solution of box^Ups(sigma) omega = 0 before it applies; 10.27(b), 10.27's OPEN list and ROUTES 4.28 now say
so, the continuation OPEN. (b) h_0 and the size of gam_Ups added to 10.27's and 4.28's OPEN lists. (c) gmodes5.py's
docstring and a comment had f_tt shifting by 2 (d_t A_t - Gamma^r_tt A_r); the code and the verifier's computation give
no factor 2: corrected. (d) E_T is not printed in [KI03]; their (5.12) implies it: the attribution corrected. (e) G4's
vector l = 1 label claimed f_a = (r/2) D_a B unchecked: the check now runs, on a mode with F^(1) = 0 and B = 2 i
f_t/(sigma r). (f) The determinant's value depends on C's normalization (the verifier's E_rr form gives -r^3):
10.27(iii) and the docstring now name the rows, r^(1/2) Phi, r^(1/2) Phi' and C as G3 normalizes it, a multiple of C by
a function of r rescaling the determinant by that function. (g) At scalar l = 1 the jets stop at order 2 with the
constraints at order 0; S's third jet enters D Ric only through nabla^j (nabla_j nabla_i - nabla_i nabla_j) S = 0, and
the verifier's order-3 jets gave identical reduced equations: said in the docstring and the proof. (h) The alphaXiv
extraction drops minus signs; (2.23)'s Z = i sigma Z~ was settled by (A.1b) through (2.22a), (2.24c), (3.9c) and (3.12c)
and by computation: 10.27's READ says so.

*Not checked by the verifier.* [AHW24] itself, read through Hintz; [KI03]'s minus-sign glyphs; the OPEN items; l >= 4
with explicit harmonics, which the record's general-k jets carry.

*Runs.* gmodes5.py 5/5, mutants 5/5; response5.py all pass; md5 rows current (44). The headings of 10.27 and 4.28 keep
D78 alone, D79 added there exceeding 121 characters. Next: [Hin26] section 6.5.1 and Proposition 8.9 in five dimensions
(D80).

**D80 (2026-10-23): [Hin26] section 6.5.1 and Proposition 8.9 in five dimensions (10.28, zstates5.py).**

M's commission (522) continues: route B item 2 carried to five dimensions step by step. After Proposition 8.8 (D78) the
next step of his section 8.4 is the zero energy theory, which rests on section 6.5.1's states built from the Minkowskian
symmetries and on Proposition 8.9's gauged linearized Kerr metrics. READ at source (alphaXiv, 2026-10-23): [Hin26] pp.
25, 81 (Definition 4.1), 124-128 (Lemma 6.13, section 6.5.1; 124-127 until D82), 154-155 (Propositions 8.8-8.9, Remark
8.10).

*Computed (Proposition 10.25, zstates5.py Z1-Z5).* (Z1) g - gbar in rho^2, Gamma in rho^3, r* without a logarithm. (Z2)
delta*_g dx^1 at rho^3, box dx^1 at rho^4; 2 an s1 root only at z = 0, the root through 2 (1 + (17 + 2z - 2 (z^2 + 4z +
16)^(1/2))^(1/2))/2 > 2 for z > 0. (Z3) The boost's stationary defect K at rho^2; 1 no s1 root. (Z4) R Killing, g
gbar^-1 R = R; V_1 = so(4). (Z5) d_mu g and h_A vacuum, at rho^2 and rho^3; eta_mu at rho^3; delta G h_A = 0 and eta_A =
E^Ups h_A = (2 gam mu/(f r^5)) w at rho^4; 1 no s0 root, 2 no v1 root. Controls: the four-dimensional orders; z = 0;
four-dimensional Schwarzschild's K at rho; f R; four-dimensional d_M g at rho.

*Deduced (10.28).* (a) His Proposition 6.15 in five dimensions, every order raised by one and no logarithm at the
boosts, h_v1 = 0. (b) His Proposition 8.9 there, no logarithm at the mass, g-dot^Ups(mu) at rho^2 and g-dot^Ups(A) at
rho^3, six angular momenta. Both on his Lemma 6.13 in five dimensions, OPEN since 10.20.

*Notes on the computation.* (1) The first draft read orders by simplify and as_leading_term along the ray and ran for
over ten minutes on one Christoffel table; every component along a ray is rational in R, so the order is now a
difference of degrees, exact. (2) A ray along (1, 1, 1, 1)/2, on which x^1 - x^2 vanishes identically, was replaced
before the first full run by the generic (2, 4, 5, 6)/9. (3) The symbolic inverse of the 5 x 5 Cartesian metric did not
finish in ten minutes; the inverse is now written out, delta_ij - mu x_i x_j/r^4, and checked against g. (4) D Ric of
h_A in Cartesian coordinates ran for over twenty minutes unfinished; in polar coordinates it takes under a second, and
Z2 moved there too (from four minutes), the orders read on gbar's orthonormal frame. (5) The draft gave the s1 root
through 2 as (1 + (9 + z)^(1/2))/2: the run refuted it, and the root is now solved exactly. (6) The draft's Z4 control,
the gbar-dual of R, was vacuous -- R is orthogonal to x, so its g- and gbar-duals agree -- and the selftest flagged it;
the control is now f R. (7) The draft's Z3 control was forced to fail; it now computes four-dimensional Schwarzschild's
K, of order rho, against the five-dimensional claim. (8) The rotation's gauge source was first written as an assumption;
it is now computed with 10.15's E^Ups at the trace weight 2/3.

*Also repaired.* D79's reflow doubled the marker ('- - ') of six bullets whose first line it rewrapped: ROUTES-OPEN.md
4.25-4.28's OPEN bullets and the paper's [KI03] and [Hin26] entries. Repaired; the reflow now keeps a bullet's own
marker.

*Runs.* zstates5.py 5/5 (about 15 seconds), mutants 5/5; response5.py all pass; md5 rows current (45). Next: the
thirty-seventh verifier on 10.28, zstates5.py, D79 and D80.

**D81 (2026-10-23): [Hin26] Lemma 6.13 and Proposition 6.18 (1)-(3) in five dimensions (10.29, genstates5.py).**

M asked to continue. 10.28 deduced section 6.5.1 and Proposition 8.9 in five dimensions on his Lemma 6.13 there, OPEN;
the next step of item 2 is that lemma and his section 6.5.2. READ at source (alphaXiv, 2026-10-23): [Hin26] pp. 51-52
(Lemmas 2.13 and 2.15), 64-67 (Definition 2.28, (2.37b), Lemma 2.29, (2.43)-(2.46)), 81, 113, 117-119, 121, 124-125
(Lemma 6.13), 128-134 (Proposition 6.18, Remark 6.19 and the proof; 129-134 until D83).

*Computed (Proposition 10.26, genstates5.py H1-H5).* (H1) Part (1) on Minkowski: W = r(-dt + b dr), b = (2 - e_U)/(4
e_U), h-bar^(0)_s0 = (2 - 5 e_U, -(2 + 3 e_U), 2 - 5 e_U, 4 (2 - e_U))/(16 e_U); on Tangherlini the source at rho^1 and
rho^3, nothing at rho^2 (Schwarzschild: (2M, 2M (2 gam_U + 1)) there). (H2) Part (2): W at rho^-2, (alpha, beta, kappa)
= (4 - 7 e_U, -(4 + 17 e_U), (2/3)(25 e_U - 4))/(24 e_U), h-bar^2_s1 stationary and nonzero. (H3) Part (3): kappa = 1 +
2 gam_U/5, h-bar^1_v1 = (1/4)(1 +- 2 gam_U/5). (H4) His printed (0, -1/4, -1/2, 0), (0, 0, 0, -1, 1/2, 0), kappa = 1 +
gam_U/2 and (6.40) reproduced in four dimensions. (H5) lam_s1,2 = 2 + z/12 + O(z^2) < lam_s0 = 2 + z/3 + O(z^2) for
every z > 0 (0 < z < 4 until D83). Controls: the five-dimensional claim on Schwarzschild; the factor 2 on B dropped; his
kappa in five dimensions; the five-dimensional kappa in four; z = 0.

*Deduced (10.29).* (a) His Lemma 6.13 in five dimensions on 10.20's readings, every correction of 10.28 inside the gap,
so 10.28's deductions no longer rest on an OPEN input. (b) His Proposition 6.18 (1)-(3) there: part (1) without his
logarithm, part (2) with its corrections at rho^-k, part (3) with six states at a = 0.

*Notes on the computation.* (1) The first test of h-bar^2_s1's stationarity compared unsimplified t-derivatives with 0
and reported False; with an exact zero test it holds -- the boost's t-terms cancel, as his Killing argument says. (2)
The coefficients of parts (1) and (2) carry 1/e_U, in four dimensions as in five: at e_U = 0, -1 (s0) and -2 (s1) are
roots of box^Ups(0), the coincidences his e_Ups > 0 removes (p. 81). (3) His splitting (2.37b) was READ before the
controls were written; with it his three printed vectors and (6.40) come out exactly, which fixes the convention the
five-dimensional numbers are stated in.

*Runs.* genstates5.py 5/5 (about a minute), mutants 5/5; response5.py all pass; md5 rows current (46). Next: the
thirty-seventh verifier's report on D79-D80, then one verifier on 10.29.

**D82 (2026-10-23): the thirty-seventh verifier's findings on 10.28, zstates5.py, D79 and D80, seated.**

The thirty-seventh verifier read 6ee0a75 (and 73c552e) read-only, every program run from an archive, and recomputed
independently: the five-dimensional indicial roots of box^Ups(0) in Cartesian coordinates without Christoffel symbols
(his Lemma 6.6 reproduced as the control), Z2-Z5 with symbolic angles (delta* by the Lie derivative, delta by the
density formula, D Ric as d/d eps Ric(g + eps h)), the boost terms of 10.28(a) with his Minkowski model, and the
one-spin Myers-Perry metric. Verdict: D80 holds; no major finding; four minor findings and eight notes, each seated
here.

*Minor.* (1) The READ ranges stopped at p. 127, while 10.28(a) uses p. 128 (the origin of (6.31)'s logarithm, f-breve's
type, h-breve^1, (6.35)), and Lemma 8.12 is on p. 157: 10.28's READ, zstates5.py's docstring, ROUTES 4.29 and D80's
entry (corrected in place) now read 124-128, with p. 157 read and recorded. (2) His section 8.4 numbers 8.10 a Remark,
8.12 a Lemma and 8.13 a Corollary: "Propositions 8.10-8.13" (10.28, 10.29, ROUTES 4.29 and 4.30), "Propositions
8.9-8.11" (10.27, ROUTES 4.28) and "Proposition 8.10 on" (ROUTES 4.5) corrected. (3) zstates5.py's line of 122
characters wrapped. (4) The paper's [Hin26] entry now records the reads of 2026-10-23 for sections 6.5 and 8.4.

*Notes.* (a) The Myers-Perry identification is computed now rather than left unREAD: Z6 types [ER08] (32)-(33) at d = 5,
READ at source, and finds Ric = 0 at three exact points, Tangherlini at a = 0 and d_a g at a = 0 = -h_A; 10.28(vi), (b)
and its OPEN list, ROUTES 4.29 and the paper, with [ER08] added to its references, say so. (b) 10.28(i)'s consequence
for his Lemma 6.14 is labelled deduced; (a)'s first and last boost terms now rest on (iii)'s computed residual, not on
(i). (c) His boost uses t-bar = t* + r: Z3 now computes, in retarded coordinates, K-bar of order rho^2 and the
stationary residual box^Ups_g B-bar - t* box^Ups_g dx^1 of order rho^3 (four dimensions rho, rho^2), B-bar Killing for
gbar. (d) The README and zstates5.py's docstring now cite Lemma 6.13 as deduced in 10.29. (e) Z5's root claims are the
polynomials' values, 2 (2 + z) and 3. (f) Z4 checks all six rotations and computes the ranks 6 and 4. (g) pp. 113 and
117 added to 10.28's and 4.29's READ. (h) Z1-Z3 and Z5 read every order at a second ray or angle as well.

*Notes on the computation.* (1) Z3's Killing test for B-bar first compared unsimplified entries with 0 and failed; they
vanish once sin^2 + cos^2 is reduced. (2) Z4's first rank of S_1 took derivatives at points where x^i/r is degenerate
and returned 0; it is now the rank of the four functions' values at four points.

*Not checked by the verifier.* The index sets; Lemma 6.13 in five dimensions (OPEN at 6ee0a75, deduced in 10.29 since);
pages outside those it read; minus-sign glyphs in the extraction.

*Runs.* zstates5.py 6/6 (about half a minute), mutants 6/6; genstates5.py 5/5; response5.py all pass; md5 rows current
(46). Next: one verifier on 10.29, genstates5.py, D81 and D82.

**D83 (2026-10-23): the thirty-eighth verifier's findings on 10.29, genstates5.py, D81 and D82, seated.**

The thirty-eighth verifier read fb25218 (and 967d52c) read-only, every program run from an archive, and recomputed
independently: parts (1)-(3) on 4+1 and 3+1 Minkowski in Cartesian coordinates without Christoffel symbols, the
coefficients solved at six points; the Tangherlini source by the density formula along two rays, with box_g(t* omega_s0
+ W) starting at rho^3 where four dimensions has a rho^2 term; the indicial polynomials from scratch, his Lemma 6.6 as
the control; Z3 with the Lie derivative; and Z6's Ricci tensor identically in cos theta. Verdict: D81 and D82 hold; no
major finding; five minor findings and notes, each seated here.

*Minor.* (1) "-k is no root for z > 0" held for small z only: the s0 polynomial vanishes at -2, -3 and -4 when z = 4, 10
and 18, the s1 polynomial at -3 and -4 when z = 20/3 and 252/17. 10.29(i), (ii) and (b) and genstates5.py's H1-H2 now
say 0 < z < 4 and 0 < z < 20/3 (-1 at s0 and -2 at s1 for every z > 0), computed exactly as the least positive zero in z
of 10.15(i)'s polynomial at each value, with z = 4 and z = 20/3 as new controls. (2) The five-dimensional Lemma 6.13 was
cited without "on the readings of 10.20" in the paper's settling paragraph, the README's two bullets, ROUTES 4.4, 4.5
and 4.29's OPEN list, and genstates5.py's docstring; each now carries it, and 10.28(a)'s "(OPEN since 10.20)" reads
"(deduced in 10.29 on the readings of 10.20)". (3) 10.29(a) passed from injectivity at the shifted weights in (0, 1)
(10.20(e)) to every weight of the gap without saying how; it now says it -- a kernel element at one weight of the gap is
polyhomogeneous by his Lemma 2.13 with exponents above the gap, so lies in every weighted space of it -- with his "and
thus has trivial nullspace on A^eps(X; T*X) for all eps > 0" (p. 121), READ at source. (4) "omega-breve^(0),1_s0 =
rho^-1 W + ..." in 10.29(b) and genstates5.py's H1 counted W's factor r twice; it reads W + .... (5) 10.29(a)'s "at
rho^2 for the translations and the rotations" now names the rotating metrics, the rotations needing none at a = 0; and
"10.12(i)" there and in genstates5.py, Proposition 10.12(i) of section 10.15, now reads 10.15(i), as zstates5.py and
10.20 write it.

*Notes.* (a) H4 now asserts the four-dimensional b = (2 - e_U)/(3 e_U) and (alpha, beta, kappa) = (2 - 3 e_U, -(2 + 7
e_U), 2 (4 e_U - 1))/(10 e_U) that 10.29(iv) prints. (b) (6.40) is printed on p. 130 and re-derived on p. 134; 10.29(iv)
and H4 cite both. Section 6.5.2 begins on p. 128: 10.29's READ, ROUTES 4.30 and D81's entry (corrected in place) read
128-134. (c) lam_s1,2 < lam_s0 holds for every z > 0, not only 0 < z < 4: 10.29(v), H5 and D81's entry say so. (d) d_a g
= -h_A, so h_A is the derivative with the rotation reversed; 10.28(b) and Z6 say so. (e) The partial controls are
completed: Z6 gains d_a g = +h_A claimed, H5 lam_s1,2's first-order coefficient claimed 1/3. (f) The one word the
identifier check flagged in the paper is a quotation of the author; unchanged. (g) The untracked puregauge5.py the
verifier saw is this record's next program, written meanwhile (D84).

*Not checked by the verifier.* The readings of 10.20 ([Hin26c] Theorem 9.36, Corollary 9.43 and section 9 at n = 4); the
index sets; 10.24's kernel dimension and root simplicity; his Lemma 2.15 in detail; minus-sign glyphs in the extraction.

*Runs.* genstates5.py 5/5 (about a minute), mutants 8/8; zstates5.py 6/6 (about half a minute), mutants 7/7;
response5.py all pass; md5 rows current (46). Next: D84, his Proposition 6.18 (4)-(7) in five dimensions.

**D84 (2026-10-23): [Hin26] Proposition 6.18 (4)-(7) in five dimensions (10.30, puregauge5.py).**

M asked to continue while the thirty-eighth verifier read D81-D82. 10.29 left his Proposition 6.18 (4)-(7) OPEN: the
pure gauge states built on the gauge potential operator's growing roots below -1, whose gauge potentials carry no
symmetry. READ at source (alphaXiv, 2026-10-23): [Hin26] pp. 19, 67 ((2.43)-(2.46c) and the remark after them), 113,
117-118 (Lemma 6.6's matrices, (6.17a)-(6.17b), Remark 6.7), 121, 128-134 (Proposition 6.18 (4)-(7), footnotes 74-76,
the proof), 149-151 (Lemma 8.4), 158 (section 8.5).

*Computed (Proposition 10.27, puregauge5.py J1-J5).* (J1) The indicial families of box^Ups on every harmonic type: in
four dimensions his Lemma 6.6 matrices entry by entry and his p. 134 values; in five dimensions det N0 exactly
10.15(i)'s polynomial, N1 = -2 (lam - 3/2) + 2 S-bar, at vl N1 = -2 (lam - 3/2 - gam_U). (J2) His four classes in five
dimensions, every l: Q(l(l + 1)) = l z and Q((l + 1)(l + 2)) = -(l + 2) z put Q's negative roots just below -l and -l -
1, with first-order coefficients -l/(2 (l + 1)(2l + 1)) and -(l + 2)/(2 (l + 1)(2l + 3)); s0's root is at -1 - z/3; sl's
-l + 1 and vl's -l are roots at every z; nothing else is <= 0 but the Killing roots. (J3) delta-bar* is injective at
every class root; his (2.46a)-(2.46c) come out. (J4) No resonance for 0 < z < 4 (four dimensions 0 < z < 3), the z = 0
coincidences all at sl (and at s0 in four dimensions). (J5) The states are exact on Minkowski at every class's largest
k; at vl kappa_i = prod (2l + 2j + 1 + 2 gam_U)/(j (2l + j + 2)), 10.29's 1 + 2 gam_U/5 at l = 1. Controls: his matrices
in five dimensions; z = -1/100; v1 claimed injective at -1; z = 0; the factor k!/(k - i)! dropped.

*Deduced (10.30).* (a) His Proposition 6.18 (4)-(7) in five dimensions on Tangherlini, on 10.29(a): his classes and
ranges, each stationary correction at rho^(mu + 2) where his is at rho^(mu + 1), no logarithm in the leading terms at e_U
> 0. (b) The tensor types of L-hat(0) carry no pure gauge state; their roots -2 and -3 fall with section 8.5's physical
states. All seven parts of his Proposition 6.18 now have five-dimensional counterparts.

*Notes on the computation.* (1) The vector harmonics of S^3 are P(x^3, x^4)(x^1 dx^2 - x^2 dx^1)/r^(l + 1), P harmonic
of degree l - 1 in (x^3, x^4): tangential, divergence-free and componentwise harmonic; at l = 1 the rotation of
10.28-10.29. (2) The irrational class roots are checked exactly with mu a symbol modulo its polynomial, each recursion
step scaled by det N0(mu - i), which is checked nonzero modulo it, so that the check cannot pass vacuously. (3) Real
roots are compared exactly (sympy's real_roots), never as floats. (4) The window [-3, 0] and the ranges are his, chosen
for the decay he proves; whether five dimensions needs the same window is left OPEN.

*Runs.* puregauge5.py 5/5 (about four minutes), mutants 5/5; response5.py all pass; md5 rows current (47). Next: one
verifier on D83 and D84 (10.28-10.30, genstates5.py, zstates5.py, puregauge5.py).

**D85 (2026-10-23): the thirty-ninth verifier's findings on 10.29-10.30, puregauge5.py, D83 and D84, seated.**

The thirty-ninth verifier read 6f373bd read-only, every program run from an archive, and recomputed independently in
Cartesian coordinates without Christoffel symbols, with generic harmonics other than the program's: N0 and N1 for s0,
s1-s5 and v1-v4 in both dimensions, the classes, the injectivity by the gcd of maximal minors over complex lam, the
states (the irrational roots at (1/5, 1/3), residuals about 1e-46), and D83's ranges by hand. Verdict: D83 and D84 hold;
no major finding; three minor findings and notes, each seated here.

*Minor.* (1) J4 asserted only that its bound was positive, which its least positive zero guarantees: a shift resonant at
z = 7/4 passed. J4 now asserts the bound exactly, 4 (four dimensions 3), the roots at it, and 10.30(iv)'s z = 0
coincidences class by class, with the range claimed 0 < z < 5 as a new control. (2) 10.30(b) said the coincidences "would
put logarithms" into -l + 1's first two steps. Computed at e_U = 0 (J6, new; gam_U = 1/3 and 2/7, both dimensions): -l +
1's first step is solvable, and its second step's obstruction is of degree 1 in the first step's kernel coefficient, so
one choice removes it; mu_l,0's first step is obstructed, so a logarithm is forced there. 10.30 gains (vi), and (b) says
which logarithms are forced, which are not, and which -- the stationary corrections, on Tangherlini's sources at e_U = 0
-- are not computed. (3) The paper's [Hin26] entry did not record D84's reads; it now has "READ 2026-10-23 for
Proposition 6.18 (4)-(7)", pp. 19, 67, 113, 117-118, 121, 128-134, 149-151 and 158.

*Notes.* (a) 10.29(a): injectivity past weight 1 follows by inclusion alone, rho^alpha H_b lying in rho^alpha' H_b for
alpha > alpha'; and a kernel element's exponents lie in the index set the roots above the gap generate, shifted by
integers and possibly with logarithms, not "among the roots". (b) The four-dimensional bound 3 is not sharp: at z = 3 the
s0 partner root 2 meets 0 and is double, the class root -2 nothing; five dimensions' 4 is sharp, the class root -2
meeting 0 under mu + 2. J4 asserts both and 10.30(iv) says so. (c) "No logarithm" holds in the leading terms: in five
dimensions omega-breve^2's first correction sits at rho^mu, the class root itself (four dimensions omega-breve^1's), and
at s0 mu_s0 + 4 = 1 - mu_s0 at z = 7/4, above the gap; his E_ind absorbs them. 10.30(a), its closing paragraph, D84's
entry (in place), ROUTES 4.31 and the paper say "in the leading terms". (d) J5's modular check is not vacuous because
each of its eight moduli is irreducible over Q; J5 now asserts it. (e) "Never at sl or vl for l >= 2" was computed for l
<= 5 and l <= 4; 10.30(iii) says so, and a new 10.30(c) deduces every l: a kernel element gives a stationary Killing
1-form of Minkowski space, and those have l <= 1 (his remark after (2.46c), p. 67). The paper and the README name the
computed range. (f) J1 asserts det N0 equal to 10.15(i)'s polynomial, ratio 1. (g) 10.30(a) cited 10.28(i), which covers
delta* and box(0) only, for the orders of A1 and A2; it now cites his decomposition on p. 132 (A0 in rho^2 Diff^2_b, A1
in rho Diff^1_b, A2 = -g^00 in rho^2 C^oo, from (6.4a)), READ at source, in five dimensions by 10.18(b): Tangherlini's A1
differs from Minkowski's in rho^3 Diff^1_b and A2 is in rho^2 C^oo, each two orders above the leading equation (deduced).
(h) The README bullet names the s2 root -1, and ROUTES 4.29's OPEN list points to 4.30-4.31 for his Proposition 6.18.

*Not checked by the verifier*, and OPEN as before: the readings of 10.20; Tangherlini's sources at e_U = 0, so whether
mu_l,1's stationary correction forces a logarithm; the simplicity of L-hat(0)'s roots beyond 10.24's parameter point; his
Lemmas 2.13 and 2.15 in detail.

*Runs.* puregauge5.py 6/6 (about four minutes), mutants 7/7; response5.py all pass; md5 rows current (47).

**D86 (2026-10-23): [Hin26] section 7.2 in five dimensions (10.31, dual5.py).**

M asked to continue after PR #95 merged. 10.30 left [Hin26] section 7.2 OPEN: the large zero energy states of the adjoint
of the constraint propagation operator, built on the Killing 1-forms of Minkowski space, whose trace-reversed symmetric
gradients span the cokernel of the linearized gauge-fixed Einstein operator in his section 8.4. READ at source (alphaXiv,
2026-10-23): [Hin26] pp. 126 ((6.30)-(6.32), Remarks 6.16-6.17), 134-137 (section 7, Theorem 7.1, (7.1)-(7.8)), 137-139
(Lemma 7.2, (7.9)-(7.15), Proposition 7.3 and its proof), 140-144 (section 7.2.1: (7.16), Proposition 7.4, Lemma 7.5,
(7.17)-(7.35)).

*Computed (Proposition 10.28, dual5.py A1-A3).* (A1) The adjoint 2 (delta + C*) G delta* has det N*(lam) = det N(2 - lam)
for s0, sl and vl (l <= 3), so its roots are 2 - conj(lam) (four dimensions his 1 - conj(lam), (7.10)); at v1 -1 and 3 +
2 v gam_C, and N*_v1(2) = 3 + 6 gam_C v_C where his p. 143 has N*_v1(1) = 2 + 4 gam_C v_C. (A2) On Tangherlini the
translations' source is at rho^4, the unique correction at rho^2, h*_s1 at rho^3 (four dimensions rho^3, rho^1, rho^2).
(A3) On one-spin Myers-Perry at first order in a, delta*_(g_a) V_a = -(mu/r^4) a dt (x)_s V', V' the rotation of the
bracket of V's plane with the spin plane, zero for the planes 12 and 34; for the other four c_0 = -2 mu/(3 (h + 2v)) and
h-sharp's rho^3 leading term carries his (7.18)'s ratios (h + 2v -+ 2)/(h + 2v); on Kerr his (7.20), (7.31) and (7.18)
come out. Controls: the shift 1 in five dimensions; the four-dimensional order rho^2 in five dimensions; his c_0 in five
dimensions.

*Deduced (10.31).* (a) His Lemma 7.2 in five dimensions, on what 10.21(e) rests on: invertible on the weights (0, C_0 +
2], the adjoint's roots 0, of negative real part or beyond C_0 + 2. (b) His Proposition 7.3 on Tangherlini: eleven dual
states against his seven, the time translation's and the six rotations' h* rapidly decaying at a = 0 and the
translations' at rho^3, one order faster than his (7.15). (c) Section 7.2.1 at first order in a: his (7.18) with m ->
mu/2 and rho^2 -> rho^3, depending on V only through V'; two of the six rotations Killing, so the space where (7.16)
holds falls from six to two.

*Notes on the computation.* (1) The adjoint is the formal one, 2 (delta + C*) G delta* with C* the pointwise adjoint of
C, his (7.11). (2) The angular components are read in the orthonormal frame (divided by r), as his splitting (2.37b)
does; read in coordinates they gave spurious orders in a first attempt. (3) A3's first control claimed the ratios, which
agree in both dimensions, so it could not fail; it now claims his c_0 = -2 mu/(h + 2v) in five dimensions, which does.
(4) Only first order in a: Myers-Perry enters through d_a g = -h_A (10.28(vi), Z6), and the higher orders, Lemma 7.5 on
the full metric and (7.19) stay OPEN.

*Runs.* dual5.py 3/3 (about a minute and a half), mutants 3/3; response5.py all pass; md5 rows current (48). Next: the
fortieth verifier on D85 and D86 (10.29-10.31, puregauge5.py, dual5.py).

**D87 (2026-10-23): the fortieth verifier's findings on 10.30-10.31, puregauge5.py, dual5.py, D85 and D86, seated.**

The fortieth verifier read 5df1aee and 925844b read-only, every program run from an archive, and recomputed independently
in Cartesian coordinates without Christoffel symbols, with its own harmonics: the adjoint's indicial families in both
dimensions (shift 2 in five, 1 in four, failing with the wrong shift), the translations' dual state at leading order in
the mass, the rotations' at first order in a on the full Tangherlini and Schwarzschild operators, J6's ranks and
obstructions, J4's bounds; it READ every quotation of 10.31 at source, and p. 132's decomposition and p. 67's Killing
remark. Verdict: D85 and D86 hold; no major finding; three minor findings, one of formatting, and notes, each seated
here.

*Minor.* (1) 10.31's Proof said the families are read "at r = 1 and two angles", but dual5.py's fam() decomposed at one,
A2 solved its correction at one and A3 read at one, so pure type and independence of the angle were never checked. fam()
now reads at two generic angles and asserts that they agree, A2's correction is checked at a second angle, A3's c_0 and
ratios too; the Proof says so. (2) A1 asserted box^C's polynomials 10.12's "up to powers of h" by checking only that the
ratio involved h alone; it now asserts the ratios h^-2 (s0), h^-3 (sl) and h^-1 (vl), and 10.31(i) prints them. (3) The
paper said the four non-Killing rotations carry "his coefficients": c_0 = -2 mu/(3 (h + 2v)) differs from his -2M/(h +
2v) by more than M -> mu/2, through N*_v1(2) = 3 + 6 gam_C v_C; only (7.18)'s ratios are his, and the paper now says so.

*Formatting.* The rewrapping helper of D85-D86 took the wrong continuation indent inside ROUTES 4.4's item 2, in 4.5's
paragraph (which it broke) and in the paper's verifier record; the three are reflowed.

*Notes.* (a) 10.31(i)'s "the adjoint's roots are 2 - conj(lam)" now reads "for these types", the general statement being
(a)'s. (b) A3 checks the lower orders for every non-Killing plane, not only 13. (c) The two Killing rotations are Killing
on the full one-spin metric for every a (its coefficients functions of r and theta, 10.28(vi)), so the space where (7.16)
holds is two-dimensional for small a != 0, not only at first order; 10.31(c) says so. (d) The paper's sentence on the
dual states now carries its condition, the readings 10.21 rests on. (e) The default python3 here is 3.13.16 with sympy
1.14.0 (python3.11 has no sympy in this container); Appendix D now says Python 3 and names them.

*Runs.* dual5.py 3/3 (about a minute and a half), mutants 3/3; response5.py all pass; md5 rows current (48).

**D88 (2026-10-23): [Hin26] Lemma 8.12 and Proposition 8.11 in five dimensions (10.32, pairing5.py).**

M asked to continue after PR #96 merged; the fortieth verifier's findings are D87. 10.31 left his Proposition 8.11, Lemma
8.12 and Corollary 8.13 OPEN: the zero energy kernel and cokernel of L-hat(0) and the pairings that count them. READ at
source (alphaXiv, 2026-10-23): [Hin26] pp. 145 ((8.1)), 154-158 (Proposition 8.9 through Corollary 8.13); [Hin24b]
(arXiv:2408.06715) pp. 13, 33 ((3.1a)), 38-39 (Lemma 3.8), 50-53 (Proposition 3.16, Lemma 3.17 and its proof); [Hin23b]
(arXiv:2306.07409) pp. 101-110 (Theorem 9.6 and its proof), 116-117. His Lemma 8.12 is proved by [Hin24b] Lemma 3.17's
proof, "verbatim", which removes the gauge terms and reduces to [Hin23b] Theorem 9.6, where every pairing is a boundary
pairing at infinity on the leading terms.

*Computed (Proposition 10.29, pairing5.py P1-P5).* The boundary pairings directly, on Minkowski in Cartesian coordinates,
chi a radial cutoff and the sphere integrals exact. (P1) Four dimensions: his table, -8 pi m-dot, -8 pi m (q . a-dot), 4
pi m (q . c). (P2) Five dimensions: mass against dt -3 pi^2 mu-dot, rotations -2 pi^2 mu on their own plane, the other
Kerr-row entries 0. (P3) Centres of mass (3 pi^2/2) mu (q . c), 0 against dt. (P4) The 11 x 11 matrix non-degenerate,
block triangular whatever the entries the leading terms leave undetermined. (P5) Kerr-Schild, a pure gauge tensor and t*
= t - r change nothing. Controls: G dropped; the mass perturbation's dr^2 dropped; h-breve dropped; the first-order
translation pairing, which his Theorem 9.6(6) says vanishes, in place of the centre of mass; a non-gauge term added.

*Deduced (10.32).* (a) The entries are -8 pi M-dot, -8 pi J-dot and 4 pi M (q . c) in both dimensions, M and J the ADM
mass and angular momentum. (b) His Lemma 8.12 in five dimensions at a = 0, and near it by continuity, for his L_b of
(8.1); his printed values, -16 pi m-dot and so on, are [Hin24b]'s, whose L is twice L_b. (c) His Proposition 8.11 with
dim ker = dim coker >= 11; equality rests on [AHW24] Theorem 6.1(2) in five dimensions, OPEN. (d) His Corollary 8.13 with
eleven for seven on (c).

*Notes on the computation.* (1) Three entries per centre of mass -- against the rotations of the planes containing its
direction -- sit above the critical weight: their leading terms vanish over the sphere, and they are not determined by
leading terms. The program returns them as undetermined, never as 0, and P4 shows the determinant free of them; his
argument for Theorem 9.6(5) gives 0 there at a = 0. (2) The first P4 control paired only the [[D Ric, t], chi] piece and
passed vacuously; the control is the Kerr-row formula applied to h_b,c, which is his Theorem 9.6(6), and it fails as it
should. (3) sym() first divided Python integers and produced floats; it is exact.

*Runs.* pairing5.py 5/5 (about two minutes), mutants 5/5; response5.py all pass; md5 rows current (49). Next: the
forty-first verifier on D87 and D88 (10.31-10.32, dual5.py, pairing5.py).

**D89 (2026-10-24): the forty-first verifier's findings on D87 and D88 (10.32, pairing5.py).**

The forty-first verifier read D87 and D88 with programs of its own (an explicit C^3 cutoff and Gauss-Legendre
quadrature, three independent formulas for every pairing, all agreeing to 5e-14): no major finding; every value
reproduces, the determinants, the ADM normalization and every quotation at its page. Five minor findings and two nits,
seated here; READ again at source (alphaXiv, 2026-10-24): [Hin26] pp. 125 ((6.29)), 138 ((7.12)), 156-157 (the kernel
proof, Lemma 8.12); [Hin24b] pp. 44 (Lemma 3.11), 51-53 (Lemma 3.17 and its proof).

*Minor 1 (the s0 sign).* [Hin23b]'s s0 dual 1-form is dt (Definition 9.2); [Hin26]'s omega-bar_s0 = g-bar(d_t*, .) = -dt
((6.29)) and omega*_s0 - chi g_b(d_t*, .) decays ((7.12)), as [Hin24b] Lemma 3.11(2) has omega*_s0 - chi d_t^flat. A
pairing is linear in the dual state, so with his normalization the mass entry is +8 pi m-dot for L_b (+16 pi m-dot for
[Hin24b]'s L = 2 L_b), +3 pi^2 mu-dot in five dimensions; he prints -16 pi m-dot, [Hin23b]'s sign, and uses it so in his
(8.37)(1). 10.32(b), ROUTES 4.33 and pairing5.py's docstring now say the factor and the sign; no non-degeneracy changes.

*Minor 2 (entries above the critical weight).* D88's boundary() skipped an integrand vanishing pointwise before it
looked at the weight, so the mass against all six rotations and each centre of mass against the three rotations of
planes not containing its direction (four dimensions three and one) came back 0, though they lie above the critical
weight, where the leading terms do not determine an entry -- his four-dimensional mass-against-rotation entry, -8 pi (q
. a) m-dot, comes from subleading terms. pairing5.py now reads each entry's weight from the homogeneity of its two
tensors (weight()) before computing it, returns every super-critical entry undetermined, and checks A and B against that
weight; undetermined() lists all of them, P4 takes them all as unknowns, and the determinants are unchanged: 2048 pi^7
mu^6 and -972 pi^22 mu^10 (the mass row's unknowns sit beside a dt column whose only nonzero entry is the mass's). At a
= 0 the mass's are 0 by SO(4) symmetry (the mass state invariant, the rotation duals spanning so(4), which has no
invariant vector), the centres of mass's by his Theorem 9.6(5) argument; 10.32(i)-(iv) and (b) say so.

*Minor 3 (Corollary 8.13).* It needs the (co)kernel exactly 11-dimensional near b_0, which is (c)'s equality, OPEN;
10.32's closing paragraph now carries Lemma 8.12 over and Proposition 8.11 and Corollary 8.13 up to the rigidity, and
the paper says "at zero rotation" and "near five-dimensional Tangherlini (linearised Myers-Perry plus pure gauge)".

*Minor 4 (independence).* The pairings of [L, t*] u with the dual states see b-dot only, h_s1(S) pairing to 0 with each
([Hin23b] Theorem 9.6(6)); S = 0 is his separate argument, h_s1(S) = 0 only if S = 0, d(rS) not being Killing ([Hin26]
p. 156). 10.32(c) now argues so.

*Minor 5 and the nits.* [Hin24b] Proposition 3.16 begins on p. 49: "49-53" in 10.32's READ, ROUTES 4.33, pairing5.py and
the paper's reference entry. ROUTES 4.32's "2 - conj(lam) for each root lam of box^C" now says "of these types", as
10.31(i) has since D87. "Its Minkowski part the boost's Killing form" (pairing5.py, 10.32(iii)) meant that the Minkowski
part vanishes, the boost being Killing, and now says that.

*A finding of D89's own (P5's pure gauge check).* D88's pure gauge tensor delta*(log R dt) has chi times it pure gauge
again (chi delta*(F dt) = delta*(G dt), G' = chi F'), so its cut-off source is identically 0 and the invariance check
tested nothing; the same holds for delta*(f(R) alpha) with alpha any constant 1-form, dchi (x)_s f alpha being delta*(G
alpha). P5 now uses delta*(x_2 R^-(n-2) dx_1), homogeneous as the mass perturbation, asserts that its source is not
zero, and finds 0 at every determined entry (dt and the translations) and the rotations undetermined, as the integration
by parts against D Ric* h* = 0 says. The selftests did not catch it because the check was vacuously true; mutants could
not, the control being elsewhere.

*Notes.* (a) The verifier's formula C gives the centres of mass against the rotations exactly 0 at first order in mu at
a = 0, the rotation duals exact on Tangherlini: the deduced 0, computed by it. (b) Hintz's four-dimensional shortcut "g'
in rho^2, omega* = O(1) => 0" moves to the threshold rho^3 in five dimensions, which is why the mass against dt is
critical there and not 0, as P2 has it. (c) The two Killing rotations are d_phi and d_psi of 10.28(vi)'s metric for
every a, and the rotation bracket is injective on the other four, as 10.31(c) says. (d) [AHW24] Theorem 6.1(2) itself
the verifier did not read; static5.py and 10.33 take it up (D90).

*Runs.* pairing5.py 5/5 (about three and a half minutes, P5 now pairing a source that is not zero), mutants 5/5;
response5.py all pass; md5 rows current (49).

**D90 (2026-10-24): [AHW24] Theorem 6.1(2) in five dimensions at a = 0 (10.33, static5.py).**

M asked to continue after PR #97 merged. 10.32(c) left one input of [Hin26] Proposition 8.11's kernel count OPEN in five
dimensions: [AHW24] Theorem 6.1(2), that every decaying stationary solution of D Ric(h) = 0 smooth across the horizon is
a linearized Kerr metric plus a pure gauge term. READ at source (alphaXiv, 2026-10-23 and 2026-10-24): [AHW24]
(arXiv:2207.12952v1) pp. 1, 35 (Theorem 6.1), 41 (section 6.4, its proof through the Teukolsky scalars and the gauge
invariants); [Hin26] pp. 156-157 (the kernel proof: u in A^(eps_ind - eps), "By [AHW24, Theorem 6.1(2)], with q =
eps_ind - 3/2 - eps ...", omega in A^(-1+eps_ind-eps); Corollary 8.13's proof). On Tangherlini, static, [KI03]'s
decomposition makes it ordinary differential equations in r, harmonic by harmonic.

*Computed (Proposition 10.30, static5.py S1-S6).* gmodes5.py's reduced operators (G1-G4) at coefficients independent of
t. (S1) Tensor, l >= 2: (1/r^3)(r^3 f H')' = l(l + 2) H/r^2, Phi = r^(3/2) H with V_T/f > 0, the energy identity,
exponents l, -(l + 2) at infinity and 0, 0 at r_h. (S2) Vector, l >= 2: E_r = (k_V^2 - 2) F_r/(2 r^2) forces F_r = 0,
E_t gives (r^5 y')' = (k_V^2 - 2) r^3 y/f with F_t = r y, its identity and exponents; h_ri = r (f_r - f_t/f) V_i in
ingoing form. (S3) Scalar, l >= 2: E_tr = k^2 F_tr/(2 r^2); in [KI03]'s X, Y the four even equations are equivalent to a
first-order flow, Y' = f'(X - Y)/(2 f) their (2.24b), the determinant of the solve 18 k mu r^2 (r^2 - mu)^6; Z~ defined
by (2.24a) has Z~' = X; Phi = (3 Z~ - r (X + Y))/(r^(1/2) H) solves the master equation at sigma = 0 with G3's V_S,
det[Phi; Phi'] = r^3/(k^2 mu) up to r^(1/2); X and Y free of 1/f in ingoing form where F_tr = 0. (S4) l = 0: f_tr enters
no stationary equation; the solutions are the time rescaling (f, 0) and the mass (r^-2, r^-2 f^-2), r^-2 dv^2 in ingoing
form. (S5) Vector l = 1: f_t = a r + b r^-3, a r the rigid rotation delta*(2 a t r^2 V), b r^-3 the rotation, regular in
ingoing form. (S6) Scalar l = 1: the stationary gauge f_tt = f_t = H_L = 0 algebraic, determinant -mu (r^2 - mu)/(4
r^6), then rank 3 of 3. Controls: Phi = r^(1/2) H; l = 1 at the vector type; Phi without 1/H; (r^-2, 0) for the mass;
the rotation in Schwarzschild form; f_t left free.

*Deduced (10.33).* (a) [AHW24] Theorem 6.1(2) at a = 0: h stationary, smooth across the horizon, conormal and O(r^-eps),
0 < eps < 1, with D Ric(h) = 0 is a mass and one of so(4)'s six rotations plus delta* omega, omega smooth across the
horizon and O(r^(1 - eps)); (b)-(e) sector by sector, the energy identities with 10.24's potentials, the exponents, the
gauge 1-forms and the horizon's r-row. (f) [Hin26] Proposition 8.11 at Tangherlini, dim ker = dim coker = 11, and
Corollary 8.13 there; near Tangherlini on the reading that (8.22)'s kernel dimension is upper semicontinuous in b, as
his Corollary 8.13's proof uses. (g) Without the decay the time rescaling and the rigid rotations (delta* of 1-forms
linear in t) and the static tidal fields at l >= 2 (not pure gauge) survive.

*Notes on the computation.* (1) At sigma = 0 [KI03]'s Z = i sigma Z~ leaves Z~ undefined, and Z = 0 there (F_tr = 0);
reading (2.24a) as Z~'s definition restores the master variable, and the flow then gives Z~' = X, (2.24c), as an
identity, not an assumption. (2) Phi = O(r^(7/2 - eps)) is a crude bound from X, Y = O(r^(1 - eps)) and the
coefficients' degrees 2 and 4; at l = 2 it is exactly what excludes the exponent 7/2, and it needs eps > 0. (3) At
vector l >= 2 regularity in ingoing form gives y(r_h) = 0 only once E_r has forced F_r = 0; at l = 1 E_r vanishes, F_r
is free, and that is where the rotation lives (S2's control). (4) At scalar l = 1 every stationary solution is delta* of
a stationary 1-form, the gauge determinant -mu (r^2 - mu)/(4 r^6) being nonzero; on Minkowski it vanishes, and there the
uniform field h_tt = 2 g z is pure gauge only through a 1-form quadratic in t; the decay enters this sector through
omega's growth, read from the f_rr, f_t and H_L rows. (5) The function F_t/r is y, not v, the ingoing coordinate being
v. (6) The exponents at infinity are from the limit of r^2 op(r^s)/r^s, the one at r_h from Frobenius' p0 and q0; a
first attempt multiplied by rho^(2-s) where rho^(1-s) was right and got 0.

*Runs.* static5.py 6/6 (about a minute and a quarter), mutants 6/6; response5.py all pass; md5 rows current (50).

**D91 (2026-10-24): [Hin26] section 8.5 in five dimensions, the physical states (10.34, physical5.py).**

M asked to continue, with fewer PRs; this batch carries D91 and the forty-second verifier's findings on D89-D90 in one
PR. READ at source (alphaXiv, 2026-10-24): [Hin26] pp. 25 (section 1.4.1), 140-142 (section 7.2.1), 154-163 (Remark 8.10
and (8.21), section 8.5: Proposition 8.14, Lemma 8.15, their proofs, (8.27)-(8.37)), 176 (Definition 9.10); [DLMF]
(15.8.2), (15.8.8), (15.10.1). His section 8.5 builds large zero energy states at the roots that are not pure gauge, sl
and vl's -l for l >= 2 (his window [-3, 0]: l = 2, 3), smoothly in the rotation by his Lemma 8.15; in five dimensions
10.24's physical roots are -l at every type, the tensor type included.

*Computed (Proposition 10.31, physical5.py Y1-Y4).* (Y1) 10.33's stationary equations are Gauss's hypergeometric
equation in z = r^2/mu: H with (-l/2, 1 + l/2, 1), y = F_t/r with ((1 - l)/2, (l + 3)/2, 3), Y = z^(1/2) (z - 1)^-1 w
with (-l/2, 1 + l/2, 2), l symbolic. (Y2) The solutions smooth at z = 1 -- F(-l/2, 1 + l/2; 1; 1 - z), (1 - z) F((l +
5)/2, (3 - l)/2; 2; 1 - z), z^(1/2) F(2 + l/2, 1 - l/2; 2; 1 - z) -- solve them, exactly where they terminate and at 40
digits for l = 2, ..., 8, and grow like r^l (H, f_t, F) with coefficients Gamma(l + 1)/Gamma(1 + l/2)^2 and two like it,
never 0, matched at z = 10^12. (Y3) From lin5.py's factors at 50 digits: at sl, vl, tl, l = 2, 3, -l simple and -l - 1
no root (his Step 4's condition), the root next to -l at sl box^Ups's class root. (Y4) L_R h_A = h_[A,B] on 4+1
Minkowski; <[A_V, e_12], A_V'> on so(4) of rank 4, kernel e_12 and e_34; in three dimensions his triple product.
Controls: c = 2 at the tensor type (Y1, Y2); -l for -l - 1; h_[B,A] for h_[A,B].

*Deduced (10.34).* (a) At a = 0, for every l >= 2 and the three types, the stationary solution smooth across the horizon
is unique up to scale and pure gauge and grows like r^l with a nonzero coefficient; put into the gauge it is his
Proposition 8.14's state, the tensor types t2, t3 and every higher l included; no obstruction at a = 0, a type-l tensor
pairing to 0 with the s0, s1, v1 dual states by SO(4) covariance. (b) His Lemma 8.15 in five dimensions: (1) minus
10.32's centre-of-mass row; (2) by his Remark 8.10, which holds in five dimensions with so(4)'s bracket, -pi^2 mu <[A_V,
A_b], A_V'>, 0 at a = 0, his Step 2 met by A_V1 = v_b/(pi^2 mu) by ad-invariance. (c) His Proposition 8.14 near a = 0
for l = 2, 3 by his Steps 0-5, on the readings 10.33(f) rests on.

*Notes.* (1) Y ~ r^(l-1) while X ~ r^(l+1)/mu and F ~ r^l: Y = r (f F_rr - 2 F) cancels at leading order; the
exponents (l - 1)/2 and -(l + 3)/2 of Y in z are Y1's (X = Y + r (r^2 - mu) Y'/mu). (2) At sl, -l and box^Ups's class
root mu_l,1 + 1 = -l - (l + 2) z/(2 (l + 1)(2l + 3)) + O(z^2) (10.30(ii)) are 3.81 x 10^-7 (l = 2) and 2.78 x 10^-7 (l
= 3) apart at Proposition 10.9's point, z = 4 e_U gam_U^2 = 4 x 10^-6 -- simple, but close; they meet at z = 0. The
in-progress commit printed 3.3 x 10^-7, section 10.24's s1 pair, in physical5.py and 10.34(iii); Y3 now checks the
first-order term (D92). (3) Lemma 8.15(1)'s zero against the non-Killing rotations at a != 0 is not established here
(10.32(b) has it at a = 0); his Step 2 uses that pairing only through his lambda-sharp functional and on the Killing
rotations, where his Theorem 9.6(5) argument applies, so the construction does not need it. (4) Which l five
dimensions needs is OPEN: his window [-3, 0] is his choice for the decay he proves (10.30).

*Runs.* physical5.py --selftest 4/4 at D91 (Y3 in 713 s, lin5.py's determinants); its mutants and the runs after D92's
change to Y3 are D92's.

**D92 (2026-10-24): the forty-second verifier's findings on D89-D90, seated.**

One independent verifier read D89 (f5d320e) and D90 (1c0fcda) against base 2af8d1a, rederiving Proposition 10.30's S1-S6
with a linearized Ricci tensor of its own (scalar type at general k, vector at general k_V, tensor at l = 2 by an
explicit harmonic, l = 0 and scalar l = 1) and the Minkowski pairings by its own code, and reading [Hin26] pp. 125, 138,
156-157, [Hin23b] Definition 9.2 and Theorem 9.6, [Hin24b] Lemmas 3.11 and 3.17, [AHW24] pp. 1, 35, 41 and [KI03] p. 11
at source. Verdict: no major finding; every computed claim reproduces; 10.33(a)-(g) hold as labelled; D89's s0 sign
confirmed at source. Four minor findings, three nits, notes.

*Minor 1 (P5 could not fail).* D89's pure gauge tensor delta*(x_2 R^-(n-2) dx_1) paired 0 by reflection parity alone:
against dt both sphere integrals vanish separately, the tensor odd under x_1 -> -x_1 and the dual even, and against the
translations a stationary spatial tensor has no tj source; the non-gauge x_1 x_2 R^-n (dt^2 + dR^2) passes the same
check with the same row. Repaired as proposed: delta*(dG), G = R in four dimensions and log R in five, homogeneous as
the mass, its source nonzero and its sphere integrals I_A = I_B = -4 pi and -3 pi^2, so its 0 against dt is -I_A + I_B,
a cancellation; P5 now requires both nonzero. A second control, the non-gauge R^-(n-2) |dx|^2 in its place (pairing -4
pi and -6 pi^2 with dt), is caught; mutants 6/6. pairing5.py's docstring, 10.32(v) and its proof, README and the paper's
appendix row say so.

*Minor 2 (p. 157 misdescribed).* ROUTES 4.34 and the D90 entry said near-Tangherlini rests on upper semicontinuity "as
his Corollary 8.13's proof uses". His proof takes the (co)kernel near b_0 as Proposition 8.11 gives it ("The
requirements on f*_j and f#_j are satisfied also for the (co)kernel ... when b is close to b_0") and cites [Vas13]
section 2.7 and [Hin26c] section 9.2.3 Part (3) for the continuity of the augmented operator's inverse in b; he uses no
semicontinuity. ROUTES 4.34 now has 10.33(f)'s wording (a property of the uniform Fredholm estimates his proof invokes,
not read line by line); the D90 entry stands as written and is corrected here.

*Minor 3 (Corollary 8.13 at Tangherlini).* Corollary 8.13 is a statement for b near b_0; at b_0 alone 11 for 7 gives the
augmented operator's invertibility there and no more. 10.33(f) and its closing paragraph, ROUTES 4.4, 4.5, 4.29 and
4.34, README, static5.py's docstring and the paper's appendix rows now say Proposition 8.11 at Tangherlini and, on a
reading, near it, with Corollary 8.13 on that reading; "at and near" is gone from the five places that had dropped the
qualifier, and from physical5.py's README and paper rows, which had copied it in D91.

*Minor 4 ([KI03] section 4 uncited).* [KI03] p. 11, section 4 "Static perturbations", prints the static system (4.1),
(4.2) and the master variable (4.3), Phi := (Q_Y X - Q_X Y)/(2 k^2 r^(n/2-1) f' H), and says "the same master equation
holds for both non-static and static perturbations" -- READ at source here (alphaXiv, 2026-10-24). static5.py S3 now
checks (4.2a), (4.2b) at n = 3 against the flow and (4.3) against the record's Phi, both identically; 10.33's opening,
10.30(iii) and its READ cite it. The D90 entry's note (1), which presented reading (2.24a) at sigma = 0 as the record's
own way to the master variable, is corrected here: [KI03] had done it.

*Nits.* (1) The energy identities S1 and S2 checked are identities for any f, V and lambda and could not fail; they are
no longer checks, and the sign each needs (V_T/f > 0, k_V^2 - 2 >= 5) is, as before. (2) [AHW24] v1's Theorem 6.1 (p.
35) is one statement for Im sigma >= 0, 0 < a < m, without numbered parts; [Hin26] cites its sigma = 0 case as Theorem
6.1(2), and static5.py's docstring now says so. (3) "10.24" meant two things in 10.33-10.34: Proposition 10.24
(gmodes5.py, section 10.27) and section 10.24 (lin5.py, Proposition 10.21); each use now says which, and 10.34's
"10.24(ii)" is Proposition 10.21(ii).

*Notes, accepted.* Not checked by the verifier: the tensor type at general l by explicit harmonics (l = 2 only); [Vas13]
section 2.7; the sign's use in [Hin26] (8.37)(1); the class and horizon smoothness of (8.22)'s kernel elements, which
the record marks OPEN. Its confirmations: 10.33(f)'s 0 < eps_ind - eps < 1 (Hintz takes eps_ind below d(Re lam, Z) <=
1/2, p. 125); Phi = O(r^(7/2 - eps)) excludes the r^(7/2) branch at l = 2, the logarithmic case included; the X, Y flow
has residues 0 and -1 at r_h; A_r = O(r^(1 - eps)) from the f_rr row; the [AHW24] and [Hin26] quotations and pages.

*D92's own finding.* Checking physical5.py's Y3 output: the root next to -l at sl is box^Ups's class root mu_l,1 + 1 =
-l - (l + 2) z/(2 (l + 1)(2l + 3)) + O(z^2) (10.30(ii)), 3.81 x 10^-7 below -l at l = 2 and 2.78 x 10^-7 at l = 3 (z = 4
x 10^-6), where the in-progress D91 commit printed 3.3 x 10^-7 -- section 10.24's s1 pair, z/12, copied to the wrong
root. The distance falls by ten with e_U (a scratch run at l = 2, e_U/10 and e_U/100). Y3 now requires the root real,
below -l, and its first-order term matched to 10^-3; 10.34(iii) and the docstring are corrected.

*Runs.* pairing5.py --selftest 5/5 (about three and a half minutes), --mutants 6/6; static5.py --selftest 6/6 (about a
minute), --mutants 6/6; physical5.py --selftest 4/4 (Y3 in 1047 s beside other runs, 713 s alone), --mutants 4/4;
paper/response5.py --selftest all pass; Appendix D's md5 rows current (51, physical5.py added).

**D93 (2026-10-24): [Hin26]'s window in five dimensions (10.35, window5.py).**

M asked to continue; the next of item 2's open pieces was 10.34's: which l five dimensions needs. READ at source
(alphaXiv, 2026-10-24): [Hin26] pp. 17-18 ((1.23): a term t*^-alpha at iota+ meets a large root lam at K+ as
t*^(-alpha+lam)), 27-30 (footnote 27: the t*^-1 term at iota+ from the trace-free spherical part's radiation coupling
into the (dt*)^2 component, (5.28)'s (7, 6)-entry), 32 (it "is anticipated to encode the Bondi mass"), 34 (the "2" of
2-admissibility is the order of L-hat_b(sigma)^-1's pole at 0; footnote 35), 85, 92-93 (Definition 5.2, Proposition
5.11, (5.27)-(5.28)), 117, 128 ([-3, 0] captures the pure gauge contributions to t*^-4), 149 (Lemma 8.4), 173-177
(Proposition 9.9, (9.32), Proposition 9.11, (9.39a)-(9.39b), "The smallest lam ... is lam = 1"), 199, 218, 225
(Corollary 11.10), 273 (u needs t*^(-2-eps_K) and the sources t*^(-4-eps_K)), 279, 324.

*Computed (Proposition 10.32, window5.py W1-W3).* (W1) lin5.py's roots in [-3, 0] at its point: in four dimensions
exactly his Lemma 8.4's, (9.32)'s set (s0: c0 e0; s1: c0 c-1 e-1; s2: c-1 c-2 e-2 e0; s3: c-2 e-1 e-3; s4: e-2;
s5: e-3; v1: e-1; v2: e-1 e-2; v3: e-2 e-3; v4: e-3), in five the same and t2: e-2, t3: e-3 -- every root real,
the class roots box^Ups's, none from box^C. (W2) The bookkeeping -- the j-th companion of a root mu at K+ order
alpha - mu + j (s1: alpha - 1 + j, v1: alpha + j), kept to order 4 -- returns (9.32)'s orders at alpha = 1, and
for every alpha in (1, 2] keeps s2, v2, t2 at -2 with no companion and nothing at l >= 3. (W3) box(r^-p a(t - r)
S) = (2p - d + 1) a' r^(-p-1) S + (l + p)(p - d - l + 2) a r^(-p-2) S: the radiative order (d - 1)/2 and the
Coulombic d - 2 coincide at d = 3 and part at d = 4, where the latter carries (d - 3) a' = a'. Controls: the
tensor types dropped (W1), s3 and v3 dropped at alpha = 1 (W2), the radiative order claimed to leave a' (W3).

*Deduced (10.35).* (a) alpha_5 = 2: Theorem M(c)'s mass aspect at r^-2, quadratic in the radiation fields, at the
Coulombic order -- on the reading that nothing at iota+ decays more slowly. (b) The pole order is 2, the
centre-of-mass chains ended by Proposition 10.29(iii)'s pairing, so the sources need t*^(-4-eps_K) as in four
dimensions. (c) The window is [-2, 0]; for any alpha_5 in (1, 2] the physical states needed are s2, v2, t2 at -2
alone: 10.34's l = 3 states and his Step 4 are spare. (d) alpha = 1 returns his [-3, 0] and (9.32).

*Notes.* (1) The four-dimensional control is exact: lin5.py at n = 3 reproduces every root of his Lemma 8.4 in [-3,
0], so the bookkeeping's input in five dimensions is the same computation. (2) The conclusion does not need alpha_5 =
2 exactly: any iota+ order in (1, 2] gives the same physical states; only a t*^-1 term at iota+, which in five
dimensions would need an r^-1 term at future null infinity, slower than radiation, would bring l = 3 back. (3) The
class roots just below 0 enter at order 2 + O(z) and are eliminated unless eps_K lies below their distance. (4) New
proposition numbers collide with section numbers (Proposition 10.32 in section 10.35); references to a proposition's
item now name the proposition (D94 completes this).

*Runs.* window5.py --selftest 3/3 (W1 in about 23 minutes, lin5.py's determinants in four and five dimensions),
--mutants 3/3, on the final file after D94's one-line docstring change (before it also 3/3 and 3/3).

**D94 (2026-10-24): the forty-third verifier's findings on D91-D92, seated.**

One independent verifier read D91 and D92 (627a0d3, e2ea5e5, 1bc4243 against d2735c0), recomputing Proposition 10.31
from [KI03]'s own equations (4.2), (5.3), (5.11)-(5.12) and the class root from its own box^Ups, and reading [Hin26]
pp. 25, 125, 155-163, 176, [KI03] p. 11 and [AHW24] p. 35 at source. Verdict: no major finding; every computed claim
reproduces; D92's repairs sound (the new P5 cannot pass by symmetry: against dt the pairing is (1/2) int (d_i d_j
h_ij - Delta tr h), whose kernel among isotropic tensors of the mass's homogeneity is exactly the pure gauge line).
Four minor findings, nine nits, notes. READ again here at source: [Hin26] pp. 145 ((8.2a)), 157-163.

*Minor 1 (Step 2 and its dependency).* His Step 2 uses Lemma 8.15(1)'s vanishing against every h*_v1 ("By Lemma 8.15,
the left-hand side of (8.34) is independent of the choice of V_1 ... Similarly, the left-hand side of (8.35) is
independent of S_1", p. 161), not only its lambda-sharp form as 10.34(b)(1) and D91's note (3) said; and his Steps 1-2
rest on his Proposition 7.4 and (7.19) ((8.32c)-(8.33), footnote 82), which five dimensions has at first order in one
spin only (10.31(c)). Repaired: 10.34(b) now modifies Step 2 -- under the five-dimensional Proposition 7.4 the
non-Killing pairings P(S_1, V') = <p_b(S_1), [A_b, A_V']> are absorbed into V_1, A_V1 = (v_b + p_b(S_1))/(pi^2 mu) --
and 10.34(c) adds Proposition 7.4, Lemma 7.5 and (7.19) on the full two-spin metric to its conditions; ROUTES 4.4 and
4.35, README, physical5.py's docstring, the paper's settling paragraph and 10.35(c) say so. D91's note (3) is
corrected here.

*Minor 2 (the factor of 2).* 10.34(b)(2) set -pi^2 mu <[A_V, A_b], A_V'> beside his -8 pi m. The record's formula in
four dimensions, with Proposition 10.29(i)'s rotation row -4 pi mu (mu = 2m), gives -4 pi m: his -8 pi m is (1/2)
times Lemma 8.12's printed -16 pi m (p. 159), the [Hin24b] normalization 10.32(b) halves. Now said, with which
operator L-hat(0) is: L_b's zero energy part, where his (8.2a) writes 2 L_b = ... + L-hat_b(0).

*Minor 3 (spanning).* "Every l >= 2 ... spanning ker N(L-bar(0), -l)" needs -l simple, computed for l <= 12 at the
point (section 10.24) and l = 2, 3 in Y3; existence, uniqueness and growth hold for every l. Qualified in 10.34(a),
ROUTES 4.35 and physical5.py.

*Minor 4 (the a-dependent zeros).* 10.34(b)(2)'s "0 against h*_s0 and h*_s1" cited a table that covers a = 0 only;
near it these are the rotation row's a-dependent entries, OPEN beyond continuity (10.32), and his Step 2 solves
(8.34)- (8.35) as a coupled system. Now said.

*Nits.* (1) ROUTES 4.35's "(4.24)" is 4.25 (lin5.py). (2) The paper's decision range and a missing ";" in its verifier
table. (3) An accidental wrap in 10.34's proof ("Controls: in" / "(i) c = 2 ..."). (4) "-l - 1 ... its nearest root at
distance 1": at sl it is the class root, at 1 - 3.81 x 10^-7 (l = 2) and 1 - 2.78 x 10^-7 (l = 3); said. (5) Bare
"10.30(ii)", "10.30(iv)", "10.32(ii)", "10.32(iii)", "10.28(v)", "10.28(vi)" and "10.23(ii)" collided with
Propositions 10.30, 10.32 and 10.28; each now names its proposition (10.27, 10.29, 10.25, 10.20) in 10.33-10.35,
physical5.py, pairing5.py and window5.py, and physical5.py's "10.24 found" is section 10.24's; LOG entries stand as
written. (6) 10.34's quotation "comprising the spaces N_sl(L-bar(0), -l)" was not verbatim: he prints N_s2 and N_v2 at
-2 (p. 158); quoted as printed. (7) ROUTES 4.34's READ list now has [KI03] p. 11. (8) DLMF 15.8.8's coefficient needs
m = b - a >= 1, here l + 1; said in 10.34's proof and the paper's [DLMF] entry. (9) New controls: physical5.py Y3 with
mu_l,0's first-order coefficient for mu_l,1's, static5.py S3 with [KI03]'s Q_X and Q_Y exchanged in (4.3); mutants 5/5
and 7/7.

*Notes, accepted.* His Step 2 prints "-8 pi m a(V_1) = v_b", but (8.35) with (8.33) gives +8 pi m a(V_1) = v_b, and
(8.35) prints lambda_b,s1 for lambda_b,v1; the record's sign is the consistent one, and 10.34(b)(2) now says so. Not
checked by the verifier: [Vas13] section 2.7, [Hin26c] section 9.2.3; his direct (8.30) computation of (8.29) (the
extraction's matrix is ambiguous); the tensor and vector equations from a linearized Ricci tensor of its own;
Proposition 7.4 in five dimensions beyond first order; box^C's roots for l > 12. Its runs: physical5 4/4 and mutants
4/4, pairing5 5/5 and 6/6, static5 6/6 and 6/6, response5 all pass; md5 rows matching at 1bc4243.

*Runs.* physical5.py --selftest 4/4 (Y3 in 718 s), --mutants 5/5; static5.py --selftest 6/6, --mutants 7/7;
pairing5.py --selftest 5/5, --mutants 6/6; window5.py as D93 records; paper/response5.py --selftest all pass; Appendix
D's md5 rows current (52, window5.py added).

**D95 (2026-10-24): the forty-fourth verifier's findings on D93-D94, seated.**

One independent verifier read D93 and D94 (306331c, ab2fdd7 against c219c0f), recomputing W1 from det N_L itself with no
cancellation rule, W2 at other iota+ orders and W3 in Cartesian coordinates, and reading [Hin26] pp. 16-17, 28, 32, 34,
37, 85, 92-93, 117, 128, 145, 149, 157-163, 169, 174, 177, 199, 218, 221, 225, 228, 248, 273, 279 and 324 at source.
Verdict: no major finding; every computed claim reproduces; D94's repairs sound. Two minor findings, nine nits, notes.
READ again here at source: [Hin26] pp. 16 ((1.19)), 17 ((1.23)), 28 (the three kinds of root), 31 (Figure 1.7), 149
(Lemma 8.4), 157 (Lemma 8.12), 169 (Proposition 9.4), 228 (Lemma 11.15's proof), 248 (Proposition 11.32's proof).

*Minor 1 (alpha_5 is a reading).* 10.35 gave alpha_5 = 2 and the window [-2, 0], naming one route only to a slower iota+
term, a radiation field with a nonzero late limit. But his index sets at I+ carry the radiative order: E+ "is the
(extended) union of E_I and an index set determined by the pure resonances" ((1.19), p. 16), E-sharp_+ has "smallest
elements (1, 0) and (1 + (1 - e_Ups) gam_Ups, 0)" (p. 248), and "The coupling of (A_h)_{7,4} with u_01 moreover
contributes the index set (1 + (1 - e_Ups) gam_Ups, 0) at I+" (p. 228); in four dimensions these coincide with the
Coulombic 1, in five the same bookkeeping gives alpha_5 = 3/2 + O(gam). Repaired: 10.35 leads with what holds for every
alpha_5 in (1, 2] -- s2, v2, t2 at -2 alone -- gives the window as [alpha_5 - 4, 0], names both readings, and lists what
3/2 adds; window5.py W2 computes it (s2's and s3's class roots just below -2 at k = 0, the class roots just below 0 at
s0 and s1 at k = 2 and just below -1 at s1 and s2 at k = 1, the physical states and the list of order at most 2
unchanged); ROUTES 4.4 and 4.36, README and the paper say so.

*Minor 2 (a root of box^C in the window).* "None from box^C" was false at four-dimensional s0: there det N_L = (1/16)
det N_Ups(lam - 1) det N_C(lam + 1), the surviving 0 is box^C's root 1 shifted by -1, and window5.py's tag "phys" came
from the order in which the cancelled roots were removed. Hintz lists it as 0, without the superscript C (p. 149), and
counts box^C's roots shifted by -1 as the third kind (p. 28). Repaired: W1 takes the roots of det N_L itself, checks
each class root against det N_Ups(lam - 1), and reports which of them are det N_C(lam + 1)'s -- four-dimensional s0's 0
alone, at s1 the same shifted root cancelling, none in five dimensions -- with D93's claim as a second control;
Proposition 10.32(i) and the docstring say so. The first rerun of W1 failed: it counted det N_C(lam + 1)'s roots in the
window rather than those of det N_L, and so found four-dimensional s1's cancelled 0 too; corrected and rerun.

*Nits.* (1) README and the paper had static5.py's mutants at 6/6 and physical5.py's at 4/4: 7/7 and 5/5. (2)
physical5.py's comment "(10.30(ii); D92)" now names Proposition 10.27(ii). (3) Ten bare references in 10.29-10.32 now
name Propositions 10.25 and 10.21; three older wraps beginning "+ " there (one at the margin) rewrapped. (4) The p. 17
quotation is now verbatim: "very large (i.e., very negative) indicial roots". (5) The "+ 1) a'" wrap in Proposition
10.32(iii). (6) Proposition 10.32(ii)'s s2 list ("its class root just below -1 (0) and its -2 (0)"). (7) Proposition 9.4
is on p. 169: 10.35's READ and window5.py; D93's entry stands. (8) Lemma 8.12's -16 pi m is on p. 157: 10.34; D94's
entry stands. (9) W1's tensor-type roots come from lin5.py's det N_L, no longer written in. (10) D94's "(8.34)- (8.35)"
stands as written.

*Notes, accepted.* His Step 2 as modified is solvable near a = 0 because the a-dependent cross entries vanish there: one
sentence in 10.34(b)(2). In four spatial dimensions the mass state r^-2 lies just outside L^2, where for Schroedinger
operators logarithms enter the low-energy resolvent: 10.35(b) now names this as a second reading in the pole order,
cross-referenced with ROUTES 4.4 item 3. W2 matched (9.32) and (9.39a)-(9.39b) term by term; twice the pole order
matches his Remark 11.4 (p. 221, read by the verifier, not here). Not checked by the verifier: [Hin26c]'s admissibility
at n = 4; a five-dimensional (5.28) and whether a (7, 4)-type coupling exists there, which decides how strong Minor 1
is; Proposition 11.16 in full; logarithms at the pole; Proposition 7.4 beyond first order (D96). Its runs: window5 3/3
and 3/3, physical5 4/4 and 5/5, static5 6/6 and 7/7, pairing5 5/5 and 6/6, response5 all pass; md5 rows 52 of 52 at
ab2fdd7.

*Runs.* window5.py --selftest 3/3 (W1 1398 s, beside its mutants; the first rerun failed W1, Minor 2's note), --mutants
4/4; physical5.py changed in a comment only, not rerun.

**D96 (2026-10-24): [Hin26] section 7.2.1 in five dimensions at every spin (10.36, mp5.py).**

M asked to continue; the open piece was the one 10.34(c) and 10.35 made a condition: his Proposition 7.4, Lemma 7.5 and
(7.19) on the full, two-spin Myers-Perry metric. READ at source (alphaXiv, 2026-10-24): [Hin26] pp. 69 (Definition
2.28), 126 (Remark 6.17), 140-144 (section 7.2.1, Lemma 7.5's proof through the coefficients of (3.17), the proof of
Proposition 7.4), 161 (footnote 82); [ER08] pp. 10, 14 ("the solutions belong in the Kerr-Schild class"), 16
((42)-(44)), 19.

*Computed (Proposition 10.33, mp5.py M1-M5).* The five-dimensional Myers-Perry metric in Kerr-Schild form for every spin
matrix A in so(4) at once: P = r^4 + s r^2 + p^2, M = (r^2 + s) I + A^2 (M/P = (r^2 - A^2)^-1 by Cayley-Hamilton), r the
root of Q = P - x^T M x, k = dt + M (r I + A) x . dx / P, H = mu r^2/(P F). (M1) k null on Q = 0; [ER08]'s Pi, F and
g_tt at block form; Tangherlini at A = 0; Ricci-flat exactly at rational points (two spins rotated out of block form by
a Cayley rotation, equal spins, one spin), the jet of g solved to second order in rational arithmetic; Kerr over so(3)
likewise. (M2) Q, P, x^T A^2 M^2 x invariant and M (r I + A) x covariant under so(4) on (x, A), symbolically for each
basis rotation, so delta* V_b = (1/2) L_R g_b = (1/2) D_A g_b([A_b, A_V]); the full identity at the exact points, r
implicit. (M3) Along a ray, D_A g(W) = (2 mu/r^4)(dt + dr) (x)_s V(W) exactly at A = 0, the same leading term at a
two-spin A, the rest from rho^4. (M4) dim ker ad_A = 6, 4 at a = +-b != 0, 2 otherwise; L_R g = 0 on a kernel basis.
(M5) From the Kerr-Schild leading term, dual5.py A3's correction shifted by the pure gauge mu/3 and the same leading
term of h-sharp. Kerr the control throughout. Controls: the even-dimensional H, the bracket reversed, the remainder at
rho^5, two Killing rotations at equal spins, c_0 unshifted.

*Deduced (10.36).* (a) His Lemma 7.5 at every spin, W = [A_b, A_V] for his S', h~_b : so(4) -> rho^4 C^oo, no pure
gauge term at leading order in Kerr-Schild coordinates, on the reading that route B's g_b is SO(4)-equivariant. (b)
His Proposition 7.4 with h-sharp on all of so(4), smooth in b, its leading term 10.31(iii)'s, and (7.19) at
rho^(floor(C_0) + 3) on 10.31(a)'s readings. (c) The Killing rotations jump 6, 4, 2; footnote 82 holds with
lambda-sharp(W) = <v_b, W>, and 10.34(b)'s modified Step 2 stands at every small spin. (d) 10.34(c)'s and 10.35(c)'s
condition is met on those readings. (e) Kerr returns his structure.

*Notes.* (1) The structural reason is the equivariance of the family, which 10.34(b)(2) already used at first order as
his Remark 8.10; what mp5.py adds is the family itself over all of so(4), checked, and the identity on the full metric.
(2) A first attempt checked the identities as rational functions in seventeen symbols and did not finish in ten minutes;
it was stopped (by PID) and the invariance checked on the polynomial building blocks instead. (3) The sign of the
leading term against his -2m depends on the orientation in which A is read as the angular momentum, which is not fixed
here; nothing deduced depends on it. (4) D93-D95's window and D96 together leave of item 2 in five dimensions sections
9-10 and the readings.

*Runs.* mp5.py --selftest 5/5 (M3 157 s, about three minutes in all), --mutants 5/5.

**D97 (2026-10-24): [Hin26] section 9.1 in five dimensions, the pure iota+ resonances (10.37, iota5.py).**

M asked to continue; the open piece was the second channel of alpha_5 that 10.35 left: a pure resonance of the model at
future timelike infinity with real part at most 2 would decay as slowly as the mass aspect. READ at source (alphaXiv,
2026-10-24; printed pages): [Hin26] pp. 16-17 ((1.16), (1.19), footnote 9, (1.20)-(1.22), Example 1.6), 149 (Lemma 8.4),
164-166 (Proposition 9.2 and its proof), 168 ((9.10)-(9.11), Definition 9.3), 170 (Remark 9.5), 172 (Definition 9.6,
Remark 9.7), 180 (Lemma 9.13), 184-185 (Definition 9.19, Lemma 9.21, Proposition 9.22).

*Computed (Proposition 10.34, iota5.py I1-I5).* (I1) The model by type from lin5.py's operators with t* = t - r: M0(D)
G + s M1(D) G = 0, M0 = (x - lam) L1, L1 affine, M1 lin5.py's N itself, the free transport at gam = 0 (L-bar half of
box there). (I2) A connection determinant through z = s/(s + 2), where the Frobenius series at both ends converge at s
= 2: the free 4+1 wave's 3 + l + k to 10^-25 and his u_3 = z^(3/2) exactly; box^C at s0, gam_C = 1. (I3) On box^C at
gam_C = 10 the argument principle counts 4 zeros in [6/5, 9/2] x [-3, 3], exactly 1 + mu + k for det N's upper roots,
and the resonant state's moment obeys N(lam - 1) m = 0 at 1 + mu and vanishes at 2 + mu. (I4) At the record's point det
N_L's roots in (0, 3/2] are box^C's less 1 (s0 1.0000747438, s1 1.0001201950, none at v1); over l <= 400 box^C has no
root in [-100, 2] but the Coulomb 2 at l = 0, 1, and roots in (2, 5/2) at every scalar l (two for 2 <= l <= 135), the
lowest 2 + 2.93 x 10^-6 at l = 2, none at the vector types; the s0 root decreasing inside (2, 5/2) from gam_C = 10^2 to
10^6. (I5) L-bar's s0 candidate is a pure resonance at gam_C = 10 and 100.

*Deduced (10.37).* (a) Towers lam -> lam + 1. (b) The descent: the moment m = int v^-lam G dv obeys N(lam - 1) m = 0,
or m = 0 and the time integral is a pure resonant state at lam - 1. (c) His Proposition 9.2(2)'s injectivity holds
below 1 + eps_ind in five dimensions as in four, on 10.24-10.25's readings. (d) Hence at the record's point every pure
resonance of L-bar below 5/2 sits at a root of box^C's zero energy operator in (2, 5/2), and none has real part at
most 2. (e) Those states are of the constraint kind; on a reading (the injectivity along gam_C in [100, 10^6]) Hurwitz
carries the s0 zero to 2.0000747 at the record's point. (f) The second channel of alpha_5 is closed on the alpha_5 = 2
reading.

*Notes.* (1) A first attempt bridged the two Frobenius series by ODE integration and located zeros by the smallest
singular value; poles of the unnormalized determinant within 5 x 10^-6 of integer-shifted exponents and ill-conditioned
columns made it unreliable, and the z-variable matching replaced it. (2) The builder first split the powers of T with z
= x1 + i x2 symbolic; sympy's expand moved T into denominators and the transport of the degree-p harmonics was lost. The
free-transport check caught it at s1, and it is I1's control. (3) At the record's point, 260 to 480 terms at 40 to 140
digits gave a smooth nonzero determinant at the s0 candidate; it drifted with the number of terms, and convergence needs
some 5 gam_C terms, so it was a truncation artefact and is not reported as a result. (4) The scoping note had the
five-dimensional injectivity bound at 3/2 + eps_ind; his proof gives 1 + eps_ind in any dimension, the bound coming from
Proposition 8.6's zero energy weight. (5) gam_C = 1000 at s0 and gam_C = 10 at s1 were attempted at 100 digits and are
noise-dominated: not used, and the s1 candidate is OPEN. (6) A "pkill -f" with -P (the shell's own children) was issued
in error; it matched nothing; every other process was stopped by exact PID. (7) The forty-fifth verifier's report on
D95-D96 arrived during this work and is seated as D98.

*Runs.* iota5.py --selftest 5/5 (I1 446 s, I2 35 s, I3 516 s, I4 31 s, I5 258 s), --mutants 6/6. Before these, I2 failed
twice and was repaired (a 1 x 1 eigenvalue call returned a nested list; two box^C zeros within 5 x 10^-6 of poles of the
unnormalized determinant, I2 restated on the other root and its tower), I1 once (L-bar's transport is half of box's, his
(8.5)) and I4 twice (a string comparison; the vector types' kappa, l (l + 2) as in damping5.py, not one less).

**D98 (2026-10-24): the forty-fifth verifier's findings on D95-D96, seated.**

One independent verifier read D95 and D96 (a5d581e, defc4c0, 65d2874, a24ab3f against 158c8b0), with its own checks: the
family's Ricci-flatness by 60-digit finite differences at two generic A in so(4) (|Ric| <= 2.4 x 10^-62 against |Riem|
0.03-0.10; a = -b too), the identification with [ER08] (42) by pulling g_A back to Boyer-Lindquist coordinates ((a_1,
a_2) = (-a, -b) to 5 x 10^-51), Lemma 7.5 at generic A and A_V (2 x 10^-51), the Killing dimensions, M3's remainder at
rho^4 (coefficient 0.30717), the asymptotic angular momentum, and W2's rule by hand. READ at source: [Hin26] pp. 1,
16-17, 28-29, 31, 65, 126, 128, 132, 138, 140-144, 149, 156-161, 168, 170, 228, 248, 253; [ER08] pp. 9-10, 14, 16-20.
Verdict: no major finding; five minor findings, seven nits, notes.

*Minor 1 (the orientation).* g_A at A = a J_12 + b J_34 is [ER08] (42) with (a_1, a_2) = (-a, -b); his p. 10 (16) and
p. 14's footnote 4 fix the sense, so A is minus the spin, and in four dimensions mp5.py's Kerr (A x = a x x) has J = -m
a. So W = [A_b, A_V] = -A_(S') for Hintz's S' = a(b) x a(V), and the leading term is his -2m with its sign. Checked
here independently: the standard Kerr-Schild Kerr has a (y dx - x dy)/(r^2 + a^2) in k for J = +m a, mp5.py's k has +a
(x dy - y dx)/(r^2 + a^2). Repaired: 10.33(ii), 10.36(a), mp5.py's M2 docstring and labels, ROUTES 4.37; D96's note (3)
stands as written and is superseded here.

*Minor 2 (stale OPEN lists).* 10.31, 10.32, 10.33, 10.34 and ROUTES 4.32 now carry "(10.36: Lemma 7.5 at every spin
computed; Proposition 7.4 and (7.19) deduced on readings)". *Minor 3 (a page).* Definition 2.28 is on printed p. 65:
10.36's READ, mp5.py, ROUTES 4.37; D96's entry stands. *Minor 4 (where the index sets live).* E_+ and E-sharp_+ are
index sets at iota+, carrying the I+ exponents: 10.35(a), window5.py, ROUTES 4.36; D95's entry stands; the argument is
stronger for it. *Minor 5 (a reading omitted).* The paper now states Proposition 7.4 on readings, an SO(4)-equivariant
family (supplement 10.31(a)).

*Nits.* (1) 10.36(b): a V' replaced by -V(W). (2) 10.36(a) and ROUTES 4.37: the Kerr-Schild dt is the ingoing time, so
dt + dr carries the spin-independent pure gauge mu rho^3 dr (x)_s rho V(W) against his static dt* + dr: "no
spin-dependent pure gauge term". (3) mp5.py: [ER08]'s (31) the class, (42)-(44) the Boyer-Lindquist form. (4) The paper:
the family's derivative, not half of it. (5) "Equal spins" -> a = +-b != 0 in 10.36(c), ROUTES 4.37 and the paper. (6)
10.29's wrap beginning "- 1)" rewrapped with the quotation kept, 10.28's bare 10.20(iii) now Proposition 10.17(iii), and
D95's nit (3) changed eleven references, not ten (D95 stands). (7) ROUTES 4.36's heading now (D93, D95).

*Notes, accepted.* His (7.26) confirms 10.36(a)'s account of his gauge term (m-independent, from varrho^2 = r^2 +
S(a)^2); 10.36(b)'s adjoint condition is consistent with 10.31(i); M5's shift mu/3 is exact; the Killing dimensions
agree with [ER08] section 4.3; D95's reading of alpha_5 and its caution at the threshold are sound. Not checked by the
verifier: Ricci-flatness symbolically; dual5.py's operators; lin5.py's determinants by another route; (7.19) beyond
leading order; route B's g_b in outgoing coordinates; a five-dimensional (5.28) and Proposition 11.16; [Hin26c]. Its
runs: mp5 5/5 and 5/5, window5 3/3 and 4/4, physical5 4/4, response5 all pass; md5 rows 53 of 53 at a24ab3f.

*Runs.* mp5.py --selftest 5/5 after its label and docstring edits (M3 195 s); window5.py's edit is to its docstring
alone (parsed); paper/response5.py --selftest: all checks pass, md5 rows 54.

**D99 (2026-10-24): the forty-sixth verifier's findings on D97-D98, seated.**

One independent verifier read D97 and D98 (92af9b0 against a24ab3f), with its own checks: the model rebuilt from
explicit functions of (t, x1, ..., x4) with Hintz's operators written directly, reproducing iota5.py's M0 and M1
symbolically at box^C s0 and s1, box^Ups s0 and L-bar s0, and the vector types' kappa = l (l + 2); the zeros reproduced
by double-precision shooting (box^C s0 at gam_C = 10) and by high-precision Taylor stepping (L-bar s0 at gam_C = 10, to
19 digits against box^C's root, and the single sign change at gam_C = 100); the descent and the injectivity line by
line; the constraint kind of 10.37(e)'s states (the gauge 1-form about 3 x 10^-2 at gam_C = 10 and 3 x 10^-7 at 10^6);
box^C's roots over l and along gam_C; the terms and digits the connection needs. READ at source: [Hin26] pp. 16-17, 149,
164-170, 172, 180, 184-185; [ER08] p. 14. Verdict: no major finding; three minor findings, eight nits, notes.

*Minor 1 (the l-range).* "One beyond" had lost 10.34(iv)'s l <= 400 and is false for large l: one root in (2, 5/2) for
136 <= l <= 706 and none from 707 -- recomputed here, and now in I4 to l = 711 and at l = 10^3, 10^4, 10^5. Repaired:
10.34(iv), 10.37(d) ("the lowest candidate over l <= 400") and its "What this gives", iota5.py's docstring and I4.
*Minor 2 (the index 0 half).* 10.37(c) had his proof of Proposition 9.2(2) carry over; it carries the injectivity step
(p. 166), not the index 0 step (pp. 167-168, the semiclassical estimate (9.9)), which in five dimensions is a reading
and on which "kernel element => pole" rests -- 10.34(v)'s and 10.37(e)'s "is a pure resonance". READ here at source, pp.
164-169. Repaired: 10.37(c) states the half carried and the reading; 10.34(v), (e), "What this gives", ROUTES 4.38 and
iota5.py say resonant state, and a resonance on that reading; the OPEN lists carry it. *Minor 3 (the paper's
qualifiers).* "And no pure resonance ... t^-2" now reads "at the parameters used and on readings", and "his injectivity"
the injectivity half of his inversion.

*Nits.* (1) iota5.py: I3's zeros are located to 10^-22, as the check asserts. (2) "Where the method reaches (gam_C <=
100)": at gam_C = 10 and 100. (3) 10.37(e)'s path rested on nine points: I4 now checks 201 points of a logarithmic grid
from gam_C = 10^2 to 10^6 -- box^C's s0 root alone in (2, 5/2) and decreasing, det N_L free of roots in (0, 1], its K
lowest roots those with real part <= 0. (4) 10.37(d)'s G1 parenthetical names the fact used: box^Ups's roots near -1 lie
below -1 for z > 0 (at s0 -1 - z/3 + O(z^2)), so their shifts are negative. (5) 10.36(a): [ER08]'s p. 10 (16) and p.
14's footnote 4, not "his"; LOG D98 stands. (6) LOG D98's nit (6) placed its repairs a section early -- the "- 1)" wrap
was in 10.30, the bare 10.20(iii) in 10.29; the repairs are right and D98 stands. (7) mp5.py's M4 label: a = +-b != 0.
(8) 10.34(v): 260 to 480 terms, as LOG D97 has it.

*Notes, accepted.* A pure resonant state is now defined by his (9.17), L1(D) G vanishing one order beyond the outgoing
exponents (p. 169) -- what 10.37(b) uses, and what covers a lam equal to an outgoing exponent (D100 uses it); 10.37(a)'s
(D - lam) G != 0 now rests on the behaviour at v = oo. iota5.py's connection now asserts at every evaluation that the K
lowest roots of det N are those with real part <= 0, the exact root 0 within 10^(-dps/3). The connection needs of the
order of 3 gam_C terms and digits growing with them (900 terms and 400 digits at gam_C = 300), so 10.34(v) and ROUTES
4.38 say millions of terms, and digits to match; LOG D97's "some 5 gam_C" stands. Not checked by the verifier: the s1
and l >= 2 candidates; his index 0 proof in five dimensions; pp. 180 and 184-185 beyond the citations; his section 12;
iota5.py's I1 at v2 and t2 by its own route. Its runs: iota5 5/5 (I1 430 s, I2 33 s, I3 531 s, I4 32 s, I5 276 s) and
mutants 6/6, mp5 5/5, response5 all pass; md5 rows 54 of 54 at 92af9b0.

*Runs.* iota5.py --selftest 5/5 (I1 454 s, I2 34 s, I3 544 s, I4 149 s, I5 296 s) and --mutants 6/6; mp5.py --selftest
5/5 (its M4 label changed); paper/response5.py --selftest all pass; md5 rows refreshed.

**D100 (2026-10-24): [Hin26] (5.27)-(5.28) and Proposition 5.14 in five dimensions (10.38, scri5.py).**

M asked to continue; 10.35 left alpha_5 between 2 and 3/2 + O(gam) for want of a five-dimensional (5.28), and 10.37 had
closed only the pure resonance channel. READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 85 (after
Definition 5.2), 91-93 (Definition 5.4, Lemma 5.6, Proposition 5.11, (5.25)-(5.28)), 96-98 ((5.36)-(5.43), Definition
5.13, Proposition 5.14 and its proof), 164-169 (Proposition 9.2 and its proof, (9.11), Definition 9.3, Proposition 9.4,
(9.17)).

*Computed (Proposition 10.35, scri5.py C1-C3).* (C1) sbar5.py's S-bar written in his splitting (5.27) with S^3 is lower
triangular, the same at two points, with his diagonal, his (5, 2) entry and his (7, 4) entry 2 (1 - e_Ups) gam_Ups, and
three trace couplings changed -- (3, 1), (4, 1), (4, 3), (7, 3); in four dimensions, at the trace weight 1, it is his
printed (5.28) at h = 0, all 49 entries. (C2) iota5.py's det L1 by type is the product of 3/2 + (A_0)_ii - x over the
type's slots: s0 1, 3, 4, 7; v1 2, 5; v2 2, 5, 6; t2 6. (C3) At s0, gam_C = 10 and 100, at pi_01's and pi_11's radiative
exponents, and at t2, lam = 3/2, the connection with the exponent's own column is nonzero and continuous through it.

*Deduced (10.38).* (a) The perturbation's entries of A_h and B_h fall half an order in five dimensions (scaling). (b)
Definition 5.2's rates with 3/2 for 1. (c) The (7, 6) coupling and the iteration's quadratic sources reach the
11-component at the Coulombic 2, the mass aspect's; the (7, 4) entry carries pi_01's radiative exponent into pi_11;
F_I,11 in five dimensions. (d) A radiative term reaches iota+ at its own order only through a resonant state there at
that exponent; 10.37(b) holds at such a lam verbatim under D99's definition, and with 10.37(c)-(d) the least iota+ order
is at least 2. (e) alpha_5 = 2 by both channels, on readings, and the window [-2, 0]. (f) Four dimensions, not examined.

*Notes.* (1) The working notes first had his (7, 4) entry as (1 + v_C) gam_C + e_Ups gam_Ups - 2 d_1(r h_01), which is
his (7, 3); the printed matrix (p. 93) and C1's control have (7, 4) = 2 (1 - e_Ups) gam_Ups, the entry his Lemma 11.15's
proof couples. (2) The wrapping helper, run on iota5.py whole, joined a function's lines into a paragraph; the file was
restored from git, the patches reapplied, and only its docstring rewrapped. (3) I4's fine grid first failed: det N_L's
exact root 0 comes out at +-10^-22 at 30 digits; the checks take a tolerance, as the connection's new guard does. (4) A
symbolic det of iota5.py's 4 x 4 M0 ran for minutes; C2 divides M0 by x - lam entrywise first. (5) C3's continuity check
first asked 10^-12 relative and failed at gam_C = 100, where the determinant's noise is 10^-11 -- its differences at lam
+- 10^-15, 10^-25 and 10^-40 all of that size and of either sign, against 3 x 10^-15 at gam_C = 10 -- so it asks 10^-9.
(6) The forty-sixth verifier's report arrived during this work and is seated as D99; the forty-seventh reads D99-D100.

*Runs.* scri5.py --selftest 3/3 (C1 54 s, C2 250 s, C3 409 s) and --mutants 4/4 (about nine minutes); paper/response5.py
--selftest all pass; md5 rows 55, scri5.py added.

**D101 (2026-10-24): the forty-seventh verifier's findings on D99-D100, seated.**

One independent verifier read D99 and D100 (28fbe64 against ef1ae32), with its own checks: his matrix recomputed from
the linearized gauge-fixed operator built from his Definitions 4.1-4.2 and (4.13), applied in Cartesian components to
e^(k (t - r)) r^-x times explicit frame fields -- all 49 four-dimensional entries against his printed (5.28), the
five-dimensional ones at two points; C2's slots from the pointwise a' term; C3's values at gam_C = 10 by a Frobenius
expansion in s and Taylor stepping, to 15 digits at s0 and identical at t2; the l-range by exact Sturm counts in (2,
5/2]; his pp. 87-96 and 228 for 10.38(a); 10.37(b) at lam equal to an outgoing exponent. READ at source: [Hin26] pp.
81-83, 85, 87, 93, 167-169, 223, 228. Verdict: no major finding; three minor findings, five nits, four notes.

*Minor 1 (four trace couplings).* C1 and 10.38 said "three trace couplings changed" and listed four, (3, 1), (4, 1), (4,
3) and (7, 3); the verifier's own route gives those four as the only entries that differ from his. Repaired: "four" in
scri5.py's docstring, Proposition 10.35(i), 10.38's "What this gives", README, ROUTES 4.39 and the paper (twice); LOG
D100 stands. With its note: which entries differ is slot 3's normalization -- the record takes the coefficient of r^2
g-slash, tr-slash/3, where his pi_C has (1/2) tr-slash (Definition 5.2, p. 85, READ here). In his, row 3 scales by 3/2
and column 3 by 2/3, so (3, 1) and (7, 3) become his and only (4, 1) and (4, 3) differ, by (1 - e_C)(1 + v) gam_C/3 and
(1 - e_C)(1 - v) gam_C/6 -- checked here by hand from C1's entries, and now said in 10.35(i) and ROUTES 4.39. *Minor 2
(page numbers).* 10.38's READ, ROUTES 4.39 and LOG D100 cited printed pp. 91-93 for Definition 5.4, section 5.2's
opening and Lemma 5.6, which are on p. 87 (PDF p. 91); printed p. 91 is Corollary 5.10. READ again here: p. 87 holds
Definition 5.4, Lemma 5.6 and (5.11), pp. 92-93 Proposition 5.11. Repaired in 10.38 and ROUTES 4.39; LOG D100 stands.
*Minor 3 (a reading at K+).* 10.38(d)'s "Its term solves the homogeneous model ... So it is a resonant state" also needs
nothing below order 2 fed into iota+ from K+, so that at v = oo the least term carries E_K's exponents alone; on
10.35(c)'s bookkeeping the zero energy and pure gauge states enter at K+ order alpha_5 or are eliminated as his are, so
the conclusion stands, on that reading. Repaired: (d) names it, (e) lists it among its readings, and 10.38's and ROUTES
4.39's OPEN lists carry it.

*Nits.* (1) iota5.py's I4 asserted "not two" for 136 <= l <= 400 but not "one", which 10.34(iv) states; it now asserts
one root in (2, 5/2) at l = 0, 1 and for 136 <= l <= 400, and the docstring's (ii) says so. (2) 10.35's OPEN list now
points to 10.38(d) for a radiation field's late limit, and 10.35(a)'s "has been written (D95)" to 10.38. (3) 10.38(d)'s
t*^(x0 - 2): up to logarithms. (4) README said "All forty-five" against 47 programs -- off by two since before D99 --
and its log range D1-D75; now forty-eight with aug5.py, and D1-D102. (5) scri5.py's docstring: about nine minutes for
the mutants, as LOG D100 has.

*Notes, accepted.* (1) C3's determinant is about 7 x 10^-12 at s0 because two E_K exponents nearly coincide (0 and
-1.33 x 10^-6, the smallest singular value 1.2 x 10^-6), so the test relative to the grid is the meaningful one;
10.38's proof now says so. (2) His own identification, "A_h = A_0 = S-bar_(E-bar^Ups, E-bar^C) in the notation of Lemma
8.2" (p. 223, Proposition 11.6(1)), and (8.8), p. 146 -- READ here -- are now in 10.38's setting and READ. (3) The
paper's sentence and Appendices A-D matched the record but for minor 1. (4) His (9.17) reads "(v d_v - 1 - S-bar) h in
A^(E^tot_(iota+,I) + 1)" (p. 169, READ here); 10.37's definition is its five-dimensional form, 3/2 for his 1. Not
checked by the verifier: C3 at gam_C = 100 by a second method (one column took 572 s at 130 digits); lin5.py's model
matrices beyond L1; 10.24-10.25's readings; his pp. 27-29, 248 and 273; Proposition 11.16 in five dimensions. Its runs:
scri5 3/3 (C1 55 s, C2 262 s, C3 396 s) and mutants 4/4; iota5 5/5 and mutants 6/6; mp5 5/5; response5 all pass; md5
rows 55 of 55 at 28fbe64.

*Runs.* iota5.py --only 4 (218 s, the new assertion passing) and --mutants 6/6 (about fifteen minutes); scri5.py's
changes are its docstring's; paper/response5.py --selftest all pass; md5 rows refreshed.

**D102 (2026-10-24): [Hin26] section 10.1 in five dimensions, the augmented zero energy operator (10.39, aug5.py).**

M asked to continue; ROUTES 4.4 route B item 2 carries [Hin26] to five dimensions step by step, and section 10 --
2-admissibility -- is the next. READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 145 (Lemma 8.1,
(8.2a)-(8.2b), (8.5)), 199-205 (Theorem 10.1, (10.1)-(10.9b), Remark 10.2, footnotes 96-97, Lemma 10.3 and its proof,
Lemma 10.4 and its proof to (10.18)), 207-209 ((10.23), (10.24a)-(10.24c), Lemma 10.5, (10.26), Proposition 10.6 and its
proof, Proposition 10.7 with (10.28)-(10.32)), 211-212 ((10.36)-(10.41), Remark 10.8, Lemma 10.9), 214 ((10.46)-(10.48),
Lemmas 10.10-10.11).

*Computed (Proposition 10.36, aug5.py A1-A3).* (A1) On 4+1 Minkowski with sbar5.py's E^Ups and E^C, the gauged mass
state r^-2 (dt^2 + dr^2) + delta*(r^-1 (a dt + b dr)) and rotation state 2 r^-4 dt (x)_s w + delta*(p r^-3 w), p = -4
gam_Ups/3, in closed form, solve L-bar g-dot = 0 at the symbolic point (X1, 0, X3, 0), every parameter symbolic, with no
logarithm; in four dimensions the mass state's gauge 1-form needs c log r dt, the logarithm of his (8.19). (A2) [L-bar,
T] g-dot is nonzero and of degree -3 and -4 (four dimensions -2 and -3, his (10.9a) and (3, 0)), and [[L-bar, T], T]
g-dot = 0. (A3) L-bar(chi(r/T) g-dot) is of iota+ order 4 and 5 (four dimensions 3, his borderline, and 4, his
(10.24b)).

*Deduced (10.39).* (a) Every five-dimensional entry of (10.5) is in A^3, from 10.28's orders and Lemma 8.1's structure,
g^00 in rho^2 C^oo. (b) Such an entry lies in the target space for alpha_sf + 2 < 1, so on (0, eps_ind); his criterion,
o(r^-2), is the same in both dimensions. (c) His (10.24a) serves every state -- chi_K g-dot and chi_K h^(<=1)_s1, L_b of
them of iota+ order 4 -- and Lemma 10.4 holds with his proof: no improved states. (d) Proposition 10.6 from 10.32's
pairings. (e) Proposition 10.7 and Theorem 10.1, 2-admissibility with alpha_sf + 2 in (0, eps_ind), on readings. (f) No
logarithm in the augmentation; whether the resolvent has one at sigma = 0 is his section 11's question.

*Notes.* (1) The first ansatz for the four-dimensional mass state's gauge 1-form, r^0 (a dt + b dr), has no solution: 0
is an s0 root of box^Ups(0) there (10.28), and the log r dt term his (8.19) carries is needed; in five dimensions the
ansatz with log r admitted returns the log coefficients 0. (2) A1 first checked L-bar g-dot = 0 at three numerical
points, which proves it for the mass state, invariant under SO(4), but not for the rotation state; it now checks at the
symbolic point (X1, 0, X3, 0), which meets every orbit of the rotations of the planes 12 and 34. (3) A first run
substituted the parameters into the states before the operator was applied, which left the operator's own symbolic; they
are substituted after. (4) The forty-seventh verifier's report arrived during this work and is seated as D101; the
section was first numbered D101.

*Runs.* aug5.py --selftest 3/3 (A1 15 s, A2 183 s, A3 301 s with the controls, about eight minutes) and --mutants 4/4
(about four minutes); paper/response5.py --selftest all pass; md5 rows 56, aug5.py added.

**D103 (2026-10-24): the forty-eighth verifier's findings on D101-D102, seated.**

One independent verifier read D101 and D102 (8ab8e22 against 4c144f1), with its own checks: L-bar rebuilt in Cartesian
components from his (8.1), (6.5) and (7.3) without sbar5.py or aug5.py; the gauged states' closed forms (5D mass a, b;
5D and 4D rotation p; the 4D mass's c and b), the log coefficients 0 in five dimensions at r^0 log r and at r^-1 log r,
the residuals of L-bar g-dot zero at eight generic five-dimensional and five four-dimensional points, the degrees of A2
and A3 at two parameter sets, and the leading matrix of [L-bar, T] on r^-k U, whose eigenvalues are (n - 1)/2 - k + spec
S-bar to 2 x 10^-14 in both dimensions; the target space arithmetic; D101's slot 3 arithmetic. READ at source: [Hin26]
pp. 113, 135, 145-146, 149, 154, 164, 169, 199-209, 212-216, 223, 234. Verdict: no major finding; four minor findings,
four nits, notes.

*Minor 1 (the boosts' cut-off order).* 10.39(c) said L_b of chi_K g-dot or chi_K h^(<=1)_s1 is of iota+ order 4 and that
(iii) computes it; (iii) computes the mass state's only -- no boost state is built on the model, where it vanishes --
and 10.39's OPEN list had the boost entry by computation open. Repaired: (c) says the mass state's order is computed and
the boosts' deduced; ROUTES 4.40 likewise. *Minor 2 (the cut-off's place).* The paper's "the states cut off near
timelike infinity" read as inverted: chi_K is 1 near K+ and vanishes near I+ and for t* <= 1 (his p. 203). Repaired:
"cut off to vanish near future null infinity". *Minor 3 (a qualifier).* The paper's "Nor does the zero energy
augmentation need Hintz's improved states" now reads "Nor, on readings, does". *Minor 4 (two readings not named).* His
Theorem 10.1's proof takes the representation (10.4) from the Paley-Wiener argument of [Hin26c] Theorem 12.2's proof (p.
200) and adapts [Hin26c] section 14.1 (pp. 201, 212); both are now among 10.39(e)'s readings, its OPEN list and ROUTES
4.40's.

*Nits.* (1) aug5.py's five-dimensional log ansatz sat at r^0 log r, not at the gauge 1-form's own power r^-1; it is now
r^-(n-3) log r -- r^-1 log r in five dimensions, log r in four, as before -- and A1 passes, the log coefficients 0 (the
verifier checked both powers). (2) 10.39(i): "takes p = -2 gam_Ups and none" now reads "with no logarithm, as in his
(8.20)". (3) A parenthesized (10.28) could be his equation or this record's section: 10.39 now says a bare 10.n is a
section here and a parenthesized (10.n) one of his equations, and writes "section 10.28(a)-(b)" and the like where both
meet. (4) 10.39(b)'s 7.3846 x 10^-8 is the bound 10.24(a) computes for his (8.13) at l <= 12, the record's number, not
his; said so.

*Notes, accepted.* (1) The trace weight 2/(D - 2) of E^C is derived in the record (U2, damping5.py), and the verifier
re-derived it; E^Ups's 2/3 is the record's choice made as E^C's is (10.15), and A1's closed forms depend on it. (2) His
p. 202: "It is via inverting the iota+-normal operator ... that one can both improve the iota+-decay rate and obtain the
correct asymptotics at I+"; the chi_K route does not do this -- 10.39(c) now says so, with whether his section 11 needs
those asymptotics open. (3) His p. 208: "h*_b,s0 has O(r^-2) decay (as do all other dual states in (7.15))". (4) His
(8.8) (p. 146) and Proposition 11.6(1) (p. 223) as D101's note 2 has them. Not checked by the verifier: scri5.py;
dual5.py and pairing5.py; the eleven-state kernel count; the boost states; the naive (10.5) claims; his section 11; his
Definitions 5.2 and 5.4 and (5.28) (D101's p. 85 READ is this session's); the 7.3846 x 10^-8. Its runs: aug5 3/3 (A1 20
s, A2 216 s, A3 313 s) and mutants 4/4; iota5 --only 4 True; response5 all pass; md5 rows 56 of 56 at 8ab8e22.

*Runs.* aug5.py --selftest 3/3 (A1 23 s, A2 316 s, A3 354 s with the controls, about eleven and a half minutes on a
loaded machine) and --mutants 4/4 (about five minutes) after nit (1); paper/response5.py --selftest all pass; md5 rows
refreshed.

**D104 (2026-10-24): [Hin26] section 10.2 in five dimensions, 2-admissibility with no sf-loss (10.40, lowfreq5.py).**

M asked to continue; after section 10.1 (D102) the proof of his Theorem 10.1 itself, his section 10.2, is the next step
of ROUTES 4.4 route B item 2. READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 25 (the Fourier
transform convention, Figure 1.5), 54-55 (Definition 2.19, Lemma 2.20), 60 ((2.25a)-(2.26b)), 199-201 (Theorem 10.1,
(10.1)-(10.4), Remark 10.2), 212-217 (Lemma 10.9 and its proof, (10.45), Lemmas 10.10-10.13, (10.46)-(10.64), the end of
the proof of Theorem 10.1), 225 (Corollary 11.10, Theorem 11.12's opening).

*Computed (Proposition 10.37, lowfreq5.py W1-W2).* (W1) For a piecewise cubic chi, 1 on [0, 1/4] and 0 from 1/2, C^1 at
its joints, the zero-frequency integrals at r = 2 of d_T(chi(r/T) g-dot) and of d_T^2(chi(r/T)(T h + h')) are g-dot and
h exactly; aug5.py's mass state is of degree -2 (four dimensions -1), from its components, so the weights of the states
g-dot and h_s1 in r^alpha L^2(r^(n-1) dr) are below 0 and 1 (four dimensions -1/2 and 1/2, his (10.51) and (10.52)).
(W2) Section 10.2's weight arithmetic at 598 rational points of alpha_sf + n/2 in (0, eps_ind): five dimensions
alpha_sf + 1, alpha_sf + 2, the final alpha_sf, loss 0; four dimensions his -1/2 - eps, 1/2 - eps, -3/2 - eps and loss
alpha_sf + 3/2 + eps.

*Deduced (10.40).* (a) His Lemmas 10.9-10.11 lossless as his, on readings. (b) Lemma 10.12 in five dimensions: d_t*
g-dot^aug in A^(oo,3,oo) and d_t*^2 h^aug in A^(oo,4,oo), tf orders 2 and 3, weights 0 and 1 against r^3 dr; the radial
threshold at R_out, with Remark 10.2's margin, binds -- alpha_sf + 1 at s' = s and alpha_sf + 2 at s' = s - 1. (c) Lemma
10.13 twice gives u in H^((s-1;k),(alpha_sf,-2)): (10.3) with no loss, every delta >= 0, or every delta > 0 if [Hin26c]
Definition 5.13 asks it. (d) His (10.52) as printed, at s' = s, would need s < -1 + eps at R_out, where Remark 10.2
gives s < -3/2 - alpha_sf; his proof uses (10.52) only through (10.63), at s - 1, where it holds -- a reading, recorded
and not more. (e) His Corollary 11.10 and Theorem 11.12 carry delta; his section 11 is not examined.

*Notes.* (1) sympy does not integrate the piecewise chi to infinity, nor over (1, 8); W1 integrates the explicit cubic
over the transition [4, 8] at r = 2, where chi(2/T) varies, and checks chi C^1 at its joints, so that the second
derivative carries no delta there. (2) W2's grid is five eps_ind, ten alpha_sf and twelve eps; 598 of its 600 points
have eps below both margins, and the two others are skipped. (3) Section 10.40 first cited 10.39 parenthesized, which
10.39's own convention reads as his equation; it now says "section 10.39".

*Runs.* lowfreq5.py --selftest 2/2 (W1 5 s, W2 under 1 s) and --mutants 3/3 (about 3 s); paper/response5.py --selftest
all pass; md5 rows 57, lowfreq5.py added.

**D105 (2026-10-24): the forty-ninth verifier's findings on D104, seated.**

One independent verifier read D104 (2567ab5 against 2a90dc7) with its own checks: the zero-frequency integrals with a
different step at r = 1/3, 2 and 7 over the whole transition; the chain of weights re-derived from his text with the scf
requirement from (2.25a) in each dimension; the reading of (10.52); md5 rows 57 of 57. READ at source: [Hin26] pp. 21,
34, 53-55, 60, 199-200, 202-205, 209, 212-217, 225-226. Verdict: the conclusion holds on readings, with more room than
stated; one major finding, four minor findings, seven nits.

*Major (the mechanism).* D104 took the requirement at R_out, "s' + alpha' < -1/2", as a condition of Lemma 2.20 and kept
it in five dimensions, so that "the radial threshold binds". It is not Lemma 2.20's -- Plancherel, with no threshold (p.
55) -- but the scf weight of his columns: (2.25a) gives the scf order min(beta_I, beta_iota) - eps (p. 60), his (10.54)
has I+ order 1, and his p. 216 has "the requirement on r here is that r < -1/2 at the zero section R_out" for (10.56)'s
scf order 1 - eps; his p. 206 makes the same link, "r + alpha_sf + 1 < 3/2 - eps" for the scf order 3 - eps. Checked
here at source (pp. 60, 206, 215-217). In five dimensions the augmentation chi_K g-dot has no I+ term, the scf weights
are 1 - eps and 2 - eps against |dx|, the requirements s' + alpha' < 1 and < 2 hold at s' = s, and the columns carry the
states' own weights -eps and 1 - eps; the initial weights (10.61)-(10.62) set the bound, and u_sing is at alpha_sf as
before. Repaired: lowfreq5.py W2 reads both weights from (2.25a) -- a column of iota+ order q and I+ order beta_I has tf
weight q - 1 - n/2 and scf weight min(beta_I, q) - n/2, less eps -- and returns his values in four dimensions, -eps, 1 -
eps (also at s' = s) and alpha_sf in five, and, with I+ terms at the radiative order 3/2, alpha_sf + 1 - eps, alpha_sf +
2 - eps and a loss of eps; a third control holds D104's alpha_sf + 1 and alpha_sf + 2 and is caught. 10.40's setting,
Proposition 10.37(ii), the proof, (b)-(e) and the closing paragraph, ROUTES 4.41, README, and the paper's sentence and
Appendix A are rewritten; "binds" is gone.

*Minor.* (1) "r^alpha L^2(r^(n-1) dr)", read literally, is the opposite convention; the code used his, rho^alpha L^2 =
r^-alpha L^2, and the text and the code's comment now say so. (2) "p. 25" for Figure 1.5 was the PDF page; the printed
page is 21 (its header "KERR 21", read here). (3) Lemma 10.13's independence of the dimension is shown for s = 0; for
variable orders his proof refers to [Hin26c] Lemma 14.6 (p. 217), now in 10.40(c) and its OPEN list. (4) W1's weight for
h_s1 is the mass state's plus 1, h_s1's order 3 being 10.28's and not measured; said so.

*Nits.* (1) "His loss is the r^-1 tail" now names both columns and their I+ order. (2) 10.40(e) carries (c)'s Definition
5.13 hedge. (3) [Hin26c] Theorem 12.2 is back on the OPEN list. (4) The paper's Appendix A bullet now says that the time
derivatives of the columns have the states as zero-frequency values. (5) The paper's Appendix C row for settling read
10.3-10.29 (Propositions 10.1-10.26); now 10.3-10.40 (Propositions 10.1-10.37). (6) 10.39(e)'s sf-loss now points to
10.40. (7) W1 has a negative control: a ramp chi, C^0 only, under which the second integral is -3h'/8, not h.

*Notes.* Not checked by the verifier: [Hin26c] (Definitions 5.11 and 5.13, Lemmas 3.9 and 14.6, (13.30a), Theorems 9.16,
12.2 and 14.2); Lemma 10.9 line by line; printed p. 201; the 10.39 readings; response5.py --full. Its runs: lowfreq5.py
2/2 and mutants 3/3; response5.py all pass; md5 rows 57 of 57 at 2567ab5.

*Runs.* lowfreq5.py --selftest 2/2 (W1 5 s, W2 under 1 s) and --mutants 5/5 (about 3 s); paper/response5.py --selftest
all pass; md5 rows refreshed.

**D106 (2026-10-24): [Hin26c]'s readings behind 10.40, at source (10.41, lowfreq5.py W3).**

M asked to continue. Section 10.40 rested on [Hin26c] at n = 4 for Definition 5.13's delta, (13.30a), Lemmas 14.6 and
3.9, and the Paley-Wiener argument and section 14.1 that [Hin26]'s proof of Theorem 10.1 follows; this step reads them.
READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26c] pp. 8, 20-21, 56-59, 106-107, 233, 235, 252, 255,
262-267. [Hin26c] is written on Kerr in 3 + 1 dimensions, so each is READ at n = 3.

*Read.* Definition 5.13: "Let aleph >= 0 and alpha_sf in R, delta >= 0" -- delta = 0 is admitted, and Remark 5.14's
relaxed version, with margin d and loss s - d, is [Hin26]'s (10.3). (13.30a): "The shift of 3/2 in the decay orders at
rho^-1(0) = scf cup tf is due to the passage from mu to mu_b", with L^2(X, mu) = rho^(3/2) L^2(X, mu_b). Lemma 14.6: at
s = 0 an estimate in t at each fixed r; general s through an elliptic t*-translation-invariant 3b-parametrix. Theorem
12.2's Paley-Wiener argument: in t* alone, on Theorems 9.41, 9.16 and 9.5(6). Theorem 14.2, the template: the loss from
u_0 in rho C^oo through Lemma 14.5's condition (14.16).

*Computed (Proposition 10.38, lowfreq5.py W3).* The density shift n/2 -- 3/2 at n = 3, 2 at n = 4 -- from the thresholds
of r^-a in L^2(r^(n-1) dr) and L^2(r^-1 dr); (13.30a)'s rule reproduces his p. 206 (two instances), p. 216 ((10.56)) and
(10.59), and gives 10.40(b)'s five-dimensional requirements and weights. Controls: the shift 3/2 at n = 4; no shift.

*Deduced (10.41).* (a) 10.40's conclusion holds with sf-loss 0 in Remark 5.14's sense (margin 1), the hedge on delta
removed; 10.40(c) and (e) now say so. (b) (13.30a) at n = 4: the shift computed, the microlocal part of Lemma 13.13 a
reading. (c) Lemmas 14.6 and 10.13 at s = 0 hold at every n; general s rests on the 3b-calculus ([Hin23d], not read).
(d) The Paley-Wiener argument rests on the readings of 10.19-10.20; section 14.1's loss comes from the zero energy
state's decay, as 10.40's does. (e) Still readings at n = 4: Lemma 3.9, Lemma 13.13's microlocal part, the 3b-calculus,
Theorems 9.5, 9.16 and 9.41; 10.40's OPEN list now says so.

*Runs.* lowfreq5.py --selftest 3/3 (W1 5 s, W2 and W3 under 1 s) and --mutants 7/7 (about 4 s); paper/response5.py
--selftest all pass; md5 rows refreshed.

**D107 (2026-10-24): the fiftieth verifier's findings on D106, seated.**

One independent verifier read D106 (5d0a56c against 541e310) with its own checks: every quotation in 10.41's READ
re-read at source in [Hin26c] (pp. 8, 20-21, 45-46, 55-60, 106-107, 158, 172-173, 198, 200-201, 227-228, 233, 235,
247-248, 252-253, 255, 260-267, 277) and [Hin26] (pp. 199-200, 206, 208, 210, 212, 215-217); the density identity at n =
3, 4, 5, the thresholds, the rule's instances and (14.16) at n = 3 and 4 by its own sympy script; md5 rows 57 of 57.
Verdict: D106 stands; no major finding; two minor findings, five nits, notes.

*Minor.* (1) 10.41(c), its OPEN list, ROUTES 4.42 and LOG D106 put Lemma 14.6's general-s step on [Hin23d]
(arXiv:2302.13803); the class Psi-tilde_3b of (3.27) is built on the scaled bounded geometry calculus, "the scaled
bounded geometry perspective introduced by the author in [Hin26c]" (pp. 45-46) -- in [Hin26c]'s own references P. Hintz,
*Pseudodifferential operators on manifolds with scaled bounded geometry*, CAMS 6 (2026) 153-243 (p. 277) -- with
[Hin23d] named only for "the proof of the boundedness of a 3b-ps.d.o. on 3b-Sobolev spaces" with smooth coefficients (p.
46). Checked here at source. Repaired: 10.41's READ (c), (c), closing paragraph and ROUTES 4.42 name the paper and its
key; its section 3.1 is set "on an n-dimensional manifold". (2) Proposition 10.38's first sentence held only near
infinity: on all of R^n no power of r is in either space. Repaired: "near infinity (|x| >= 1)", there and in
lowfreq5.py's docstring.

*Nits.* (1) "three printed instances" now "four printed instances, at three places". (2) (14.16)'s quotation had
"s|_(R_out)" inside the quote marks; it now transliterates his subscript. (3) The rule's r < -1/2 - eps for every eps is
his r < -1/2; said so in Proposition 10.38, and W3's shift() comment says it brackets the threshold. (4) The paper
grouped p. 8 with "the setting"; it is the sf-loss, and 10.41's READ now quotes pp. 8 and 106-107. (5) The shift
alpha_sf + 3/2 -> alpha_sf + 2 is 10.23(ii)'s, as applied in 10.24(d).

*Notes, accepted.* (1) Parts of [Hin26c] are written in general n -- section 3.1 (p. 46), section 13.1's b-spaces (p.
247), Definition 9.4 (p. 158) -- so "written on Kerr in 3 + 1" is its subject, not every section; 10.41's setting now
says so. (2) The Paley-Wiener argument also needs the spectral family invertible for Im sigma >= 0, mode stability
(10.27); 10.41(d) now says so. (3) Theorem 14.2's loss passes through one t*-integration (m = 1); 10.41(d) says so. Not
checked by the verifier: 10.40 and W1-W2 beyond the pointer edits; whether [Hin26]'s section 11 needs delta > 0 for
other reasons; the calculi at n = 4; Theorems 9.5, 9.16 and 9.41 at n = 4; 10.27. Its runs: lowfreq5.py 3/3, mutants
7/7; response5.py all pass.

*Runs.* lowfreq5.py --selftest 3/3 (W1 5 s, W2 and W3 under 1 s) and --mutants 7/7 (about 4 s); paper/response5.py
--selftest all pass; md5 rows refreshed.

**D108 (2026-10-24): [Hin26] section 11.1 in five dimensions, admissibility and forward solutions (10.42, cone5.py).**

M asked to continue; after section 10 (D102-D107) his section 11 is the next step of ROUTES 4.4 route B item 2, and its
section 11.1 makes [Hin26c]'s main result available. READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp.
218-226, 231, 244, 263; [Hin26c] pp. 107, 109, 201, 228.

*Computed (Proposition 10.39, cone5.py C1-C3).* (C1) 1/(t* r^n) = rho_I^n rho_+^(n+1) rho_K for [Hin26c]'s (11.4): the
b-density shifts (n/2, (n+1)/2, 1/2), his (11.5) at n = 3 and (2, 5/2, 1/2) at n = 4; beta_+ in (1/2, 1/2 + eps_ind) at
both; his delta > beta_+ - 1/2 is Theorem 10.1's; the radiation field's I+ order -1/2 against |dt dx| at both, so beta_I
< (n - 1)/2 + S-bar: 1 and 3/2. (C2) Mass, rotation and boost differences of degrees -2, -3, -2 along rays (four
dimensions -1, -2, -1). (C3) Ric of g = eta + M r^-(n-2) (dt + dr)^2 with M = mu_0 + d F(r/t): zero for F constant, the
linear part of degree -n and supported where F varies, the quadratic of degree -(2n - 2), no cubic.

*Deduced (10.42).* (a) E+ from (2, 0), min Re E+ >= 2, with 10.38's alpha_5 = 2. (b) Lemma 11.5's l_+ < 2, Definition
5.15's l_+ <= 1 binding. (c) Proposition 11.6 on 10.38's (5.28) at h = 0; Corollary 11.9's P(g0, g0) in rho_+^4 C^oo.
(d) Corollary 11.10 with l_+ in (0, 1), l_K in (2, 2 + eps_K]. (e) Theorem 11.12 with delta = 0 and beta_I in (beta_+,
3/2): u in H^(k, beta_I, beta_+, -3/2)_b.

*Notes.* (1) C3's first test took the part linear in d, which also carries mu_0 d terms, as one homogeneous piece and
failed; graded by order in the deviation (M = eps(mu_0 + d F)) the pieces are homogeneous of degrees -n and -(2n - 2).
(2) C1's first formula for the top of beta_I added 1/2 twice and failed against his 1; the threshold alpha_I < -1/2
shifted by n/2 gives 1 and 3/2.

*Runs.* cone5.py --selftest 3/3 (C1 under 1 s, C2 2 s, C3 7 s) and --mutants 3/3 (about 6 s); paper/response5.py
--selftest all pass; md5 rows 58, cone5.py added.

**D109 (2026-10-24): the fifty-first verifier's findings on D108, seated.**

One independent verifier read D108 (58655de against 1ca71df) with its own checks: every quotation of 10.42 re-read at
source ([Hin26] pp. 218-226; [Hin26c] pp. 107, 109, 201, 226, 228); the density identity for symbolic n and the
b-density Jacobians at the I+/iota+ corner and in the interior of iota+; the three background differences in
five-dimensional Cartesian coordinates, each uncut term with linearized Ricci zero, and the cut-off terms' linearized
Ricci of degrees -4, -5, -4; chi_K = chi_0(t*) chi_1(r/t*) read at [Hin26] p. 318; md5 rows 58 of 58. Verdict: D108
stands; no major finding; three minor findings, four nits, a note.

*Minor.* (1) Proposition 10.39(i), labelled computed, and cone5.py C1, README, ROUTES 4.43 presented the top of beta_I,
3/2, as computed; only the radiation field's I+ order is, the threshold of [Hin26c] (10.2) at n = 4 is a reading, as
10.42(e) already said. Repaired: 10.39(i) states the reading; C1's docstring, comment and label, README and ROUTES 4.43
likewise. (2) The paper's "every order at timelike infinity one higher than his": the admissibility weight l_+ is
bounded by Definition 5.15 and beta_+'s interval is his. Repaired in the paper: "the background's orders at timelike
infinity one higher than his", in its settling paragraph. (3) The paper's Appendix A, README and ROUTES 4.43 put "the
patched background's curvature of order 4" under cone5.py; C3 computes the cut-off mass interpolation, the rotation and
boost being deduced. Repaired in all three; 10.42(c) now gives the deduction, his own count (g - g-bar in rho_+^2 C^oo,
d in rho_+ V_b, so Ric in rho_+^4 C^oo), which the verifier confirmed with its own linearized computation.

*Nits.* (1) 10.42(d)'s aleph = 2 cited sections 10.28-10.29 only; the 2-admissibility is deduced in 10.39-10.41(a), now
cited beside them. (2) (d)'s l_+ in (0, 1) is a subset of what (b) admits, (0, 1]; harmless, kept. (3) C1's control
swapped one hard-coded tuple and was caught only by comparison with another; repaired: the identity is now checked with
the shifts themselves (exponents twice the shifts), so the control fails at the identity, at n = 4, and downstream. (4)
Timings 3 s and 8 s against the log's 2 s and 7 s; machine variance.

*Note.* [Hin26] Theorem 13.1 has (1, 1) in E+ in four dimensions; 10.42(a) leaves the logarithmic content of E+ in five
dimensions to the later sections, consistent with 10.28's "no logarithm". Not checked by it: [Hin26] pp. 231, 244, 263
and (8.7) at source; 10.38, 10.40 and 10.41's internal derivations; the quadratic curvature of the rotation and boost
cut-offs (order 6 or more by the count).

*Also.* `render_pdf.py` joined a list item's continuation lines only at three spaces of indent, so every wrapped bullet
of a paper indented by two split into a bullet and a stray paragraph; it now joins at two, its selftest carrying the
case, and takes the page title from the paper's first heading. The paper's sections 8-9 were arranged at M's direction
of 2026-10-24 and the arrangement withdrawn the same day at M's next direction (D110); only the repairs above are in the
paper.

*Runs.* cone5.py --selftest 3/3 and --mutants 3/3; render_pdf.py --selftest PASS; paper/response5.py --selftest all
pass; md5 rows refreshed.

## M's words, 2026-10-24

**2026-10-24, after the fiftieth verifier's report and the question how close the counterpart paper is, verbatim:**

> Work the extended work into the paper as support for the commissioned work. Tell me the criteria that separates the
> work from being proven. Tell me the title again, so I may consider it. The paper will be published to my webpage
> later today in another session that handles the webpage build. Yes, render the PDF for my review

**2026-10-24, during that arrangement, verbatim:**

> The nonlinear route is only partly built. It has computed and deduced the inputs of Hintz's method in five
> dimensions through his section 11.1 (sections 10.13–10.42). Many steps there rest on reading his four-dimensional
> arguments as holding in five dimensions. - the warp session, which needs this work, says that we need to finish the
> extended nonlinear works

**2026-10-24, next, verbatim:**

> The work has to be finished first and then fully built into the paper

**D110 (2026-10-24): the arrangement withdrawn; the remaining route planned (ROUTES 4.44).**

The paper's sections 8-9 had been arranged as asked (a supporting section 8 with Table 8.1 and a section 8.5 on what
separates it from a proof, a condensed section 9, the abstract and section 1.3 pointing to them). M's next direction
puts the work before the paper, so the arrangement is withdrawn and not committed; the draft and its PDF are kept
outside the tree, and the paper carries only D109's repairs. The criteria that separate the extended work from a proof,
as they were set out for M: readings of [Hin26], [Hin26a] and [Hin26c] at n = 4; parameter points and finite ranges (one
gauge point, h below an h_0 his proof does not make explicit, l <= 12); steps not carried (section 11.2 on, section 12,
section 13, section 5's exterior theorem); computations on the Minkowski model with the transfer deduced; the linear
route's steps taken in Hung's shape with constants not tracked; and the global step from Theorem 1's domain to a Cauchy
surface of the exterior. ROUTES 4.44 orders the work that removes them, the class reduction first.

No five-dimensional nonlinear stability theorem for Tangherlini exists to shorten the route: a search of the literature
(alphaXiv, 2026-10-24, recency first) returned linear, Riemannian and numerical work only.

**D111 (2026-10-24): A1, the class in [Hin26]'s construction (10.43, class5.py).**

M asked to continue, with as few PRs as possible and in record time; the title is to be reconsidered when the work is
finished. ROUTES 4.44's A1 first: what of Hintz's states, parameters and steps survives in the T^2-mirror class. READ at
source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 63, 219, 301-302, 310, 312, 321-322.

*Computed (Proposition 10.40, class5.py C1-C2).* Of the fifteen Killing fields of 4+1 Minkowski only d_t is G-invariant
(T^2 alone: three); the mass change is invariant; one invariant scalar and one invariant TT tensor harmonic at each even
l, none at odd l, no invariant divergence-free 1-form (l <= 8).

*Deduced (10.43(a)-(e)).* Equivariance of P with the radial modifications of 10.14-10.15; b = (m, 0), S = 0, no S_1 or
V_l component; Steps 2 and 5 absent, Step 4 the mass alone; only the mass's kernel state and the time translation's dual
state, the s0 generalized state, the even scalar pure gauge classes, and the s2 and t2 physical states remain; the
iteration on the G-fixed subspaces, on a reading of Theorem 12.8's proof checked at A7.

*Notes.* (1) The tensor count first ran by substituting the polynomial ansatz into the symbolic Laplacian and clearing
denominators through the rational parameterization; it took minutes per degree. It now imposes each equation exactly at
48 rational points of the circle, more than twice its degree as a trigonometric polynomial: seconds. (2) A kill of the
slow run by pattern matched its own shell and ended it; processes are killed by exact PID only. (3) The axis smoothness
conditions change no count, the polynomial ansatz being regular already; the controls that bite are the reflections
dropped (two divergence-free 1-forms appear) and the eigenvalue moved by one.

*Runs.* class5.py --selftest 2/2 (about thirty seconds) and --mutants 3/3.

**D112 (2026-10-24): A2, [Hin26] section 11.2 in five dimensions (10.44, iplus5.py).**

READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 47, 49-50, 57-58, 86, 181, 224-230, 235. His b-ODE
lemmas are stated for any compact manifold with corners and any number of parameters, so they hold with S^3.

*Computed (Proposition 10.41, iplus5.py P1-P3).* The I+ normal operator's leading part -(rho_I d - (n - 1)/2)(rho_I d -
rho_+ d), 3/2 at n = 4; the exceptional exponents 2 and 3/2 + (1 - e_Ups) gam_Ups, his reproduced at I0 = 1;
non-resonance for gam_Ups != 1/4; the gap at the point.

*Deduced (10.44(a)-(e)).* (11.26), (11.34) and the I+ index sets in five dimensions; Lemma 11.15, Propositions 11.14 and
11.16; E_+ with min Re 3/2 + (1 - e_Ups) gam_Ups, so that 10.42 (pointer added to its (a)) no longer needs 10.38's
readings for E_+.

*Notes.* (1) P1 first compared the plain wave operator with his L_0 and found a remainder of order rho_I^-1 with a
factor 3 for every n; his L is -box/2 to leading order, and with that normalization the remainder is rho_I R exactly.
(2) lin5.py's point uses its own symbols (v, eC, gC, eU, gU) with no assumptions; they are mapped to sbar5.py's by name.
(3) The first mutants of P2-P3 changed a matrix whose diagonal both dimensions share, and were not caught; the exponents
are now functions of the leading exponent I0, and I0 = 1 is the control.

*Runs.* iplus5.py --selftest 3/3 and --mutants 3/3 (seconds).

**D113 (2026-10-24): A3, [Hin26] sections 11.3-11.6 in the class (10.45).**

READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 23, 218-219, 221, 231-262. His Steps 1-4 build the
low-energy part u_reg + g-dot + h_s1 and integrate twice because of the boost's second order pole; in the class the
boosts and translations have no G-fixed element (10.43), so h_s1 = 0 and the four steps are one.

*Deduced (10.45(a)-(e)).* Propositions 11.17 and 11.32 with one integration; Step 2 void; Proposition 11.34 and
Corollary 11.46 with u~ of K+ order alpha_K - 1 on f of K+ order in (1, 1 + eps_K); h needed to K+ order 1 + eps_K + eps;
the iota+ orders 3/2 + (1 - e_Ups) gam_Ups - eps for u~ and 5 + 2 (1 - e_Ups) gam_Ups - eps for f.

*Notes.* Nothing computed: the reduction is the equivariance of 10.43 applied to his proofs. iplus5.py's three lines
over 121 characters are wrapped.

**D114 (2026-10-24): A4, [Hin26] sections 11.7-11.8 in the class (10.46, sharp5.py).**

READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 218, 221, 263-266, 274-294, 302. His Step 6 eliminates
the pure gauge terms of K+ order at most 2 (p. 289, "(so <= 2)") and records every term below 4 + eps_K; a root mu fed
by t*^-alpha at iota+ gives K+ order alpha - mu (footnote 124).

*Computed (Proposition 10.42, sharp5.py K1-K4).* The class's types and roots; for every iota+ exponent in [3/2 + (1 -
e_Ups) gam_Ups, 3] the eliminated terms within s0 e0, s0 c0, s2 e0, the recorded within these and s2 c-1, no physical
state; his eight parameters and his physical s2, v2, s3, v3 reproduced at alpha = 1 in four dimensions; his weights in
the five-dimensional gaps.

*Deduced (10.46(a)-(e)).* Proposition 11.51 with the mass alone; Theorem 11.59 with u_exp the mass change and four pure
gauge terms, u~ of K+ order 3 + eps_K; h needing K+ order 3 + eps_K; Corollary 11.66 with q-vec the mass and those four;
10.45's OPEN weight l_I settled as his 3 + eps_I.

*Notes.* (1) The elimination rule is his "(so <= 2)": eps_K lies below every class root's distance (about 10^-6 here),
so a class root at alpha = 2, of order 2 + 10^-6, is recorded rather than eliminated; window5.py's W2 at alpha = 2 lists
s0's and s1's class roots among the eliminated, labelled "at 2 + eps" -- a difference of convention, his p. 289
deciding. (2) K2's run is about eight minutes, nearly all in lin5.py's scalar-type determinant; caching it across l did
not shorten it, and the cache was removed. (3) In the class no physical state is recorded at any iota+ exponent above 1,
so the late-time expansion below K+ order 3 + eps_K is pure gauge apart from the mass.

*Runs.* sharp5.py --selftest 4/4 and --mutants 4/4 (about nine minutes each).

**D115 (2026-10-24): the fifty-second verifier's findings on D111 seated.**

The fifty-second verifier confirmed C1 and C2 by an independent count (ambient polynomials on R^4, exact ranks), the
sampling argument exact (the cleared numerators' trigonometric degree at most 14 at l = 8, against 48 points), and (a),
(b)'s A = 0, (d) and (e)'s labelling at source. Seated:

- Major: 10.43(c) said Steps 2 and 5 are absent; only their modifications vanish. Step 2 now reduces to Proposition
  11.20 with S-dot = 0 and no augmentation #1, Step 5 to Proposition 11.51 with no S_1 shifts and no modifications
  (10.46(a)); 10.45(b), ROUTES 4.45 and 4.47 and the README follow. D111's LOG entry stands as written.
- 10.43(b): b - b0 and b_rem keep their mass component, (u^0_lam, f_lam) and h-tilde their G-fixed parts; the S_l-even
  statement is now about the S_l and V_l components.
- The tensor count's completeness: class5.py C3 (new, stdlib) counts the harmonics a second way, as homogeneous
  polynomials on R^4 with ranks modulo 2^31 - 1, whose nullities bound the counts from above; the totals are SO(4)'s and
  the G-invariant counts meet C2's lower bounds, which are therefore exact.
- T^2 alone is now counted, not exhibited: two divergence-free 1-forms at each odd l, and two TT tensors at every even l
  from 2 on (C3's control, which sees more than one solution); x.H = 0 dropped is a second control.
- 10.43(e): the scheme runs for P o Psi, Psi(U) = (chi_-(t*) h_(-S), 0, 0) + Phi(U), with D_S(h_(-.))(S') in its
  assumption (3): absent in the class, S = S' = 0; h_0's invariance needs (13.5)'s uniqueness (A8); (12.34) and (13.6)
  to be READ at A7.
- Pages: Definition 2.27 spans pp. 63-64; chi_K = chi_0(t*) chi_1(r/t*) is p. 318 (both READ at source today). Nits: Pi
  is a bounded projection, of norm 1 for G-invariant norms; tensors "at each even l >= 2" in ROUTES 4.45 and the README;
  the ansatz degree floor(l/2) + 1; chi_- and chi_+ named in (a).
- Noted, not adopted: the verifier's second route for A7 -- if Phi is G-equivariant on all of D^oo, the G-average of U'
  solves (12.35) with the same estimates -- recorded in 10.43's OPEN line.

*Runs.* class5.py --selftest 3/3 (about forty seconds) and --mutants 5/5.

**D116 (2026-10-24): A7, [Hin26] section 12 in the class (10.47); the route's labels.**

READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 182-186, 295-297, 301-302, 304, 310, 312, 315-317,
321.

*Deduced (10.47(a)-(e)).* The class's data space: the mass, the G-fixed iota+ data, the mass remainder and the tail; his
conormal gauge remainders at 3 + eps_+ belong to the tail, the class's K+ threshold being 3 + eps_K. Phi is
O(4)-equivariant on all of D^oo -- every step of his construction is canonical (the inverse of the iota+ normal
operator, Res_iota+ of (9.56), Corollary 9.18's contour integral, the unique expansions at R = 0, the unique
modification parameters, cut-offs in t* and r) -- so Theorem 12.3 holds in the class with K+ order 3 + eps_K, and
Theorem 12.8's read-off, starting from Corollary 11.66's unique solution and using Proposition 9.22's explicit right
inverse, gives a G-invariant U': 10.43(e)'s reading is deduced, and the fifty-second verifier's averaging route is not
needed.

*Notes.* (1) ROUTES 4.44's plan numbers his section 11.3-11.6 as A3-A5, sections 11.7-11.8 as A6 and section 12 as A7;
ROUTES 4.47 and 4.48 had labelled D113 and D114 "A3" and "A4". Their headings now read A3-A5 and A6, and their "Next"
lines follow; D113's and D114's LOG entries stand as written. (2) 10.43(e) now points to 10.47(c)-(e). (3) Nothing
computed here: the five-dimensional inputs are Propositions 10.34 and 10.40-10.42.

**D117 (2026-10-24): A8 and A9, [Hin26] sections 5 and 13 in five dimensions in the class (10.48, 10.49); Phase A
complete.**

READ at source (alphaXiv, 2026-10-24; printed pages): [Hin26] pp. 2-3, 84-110, 318-323. His section 5 builds on [Hin23a]
(p. 84: "The setup, estimates, and arguments are very similar to those in [Hin23a]"; Theorem 5.17's proof "the same ...
as that of [Hin23a, Corollary 3.36]"), a reading ROUTES 4.44 had not listed; it is B10.

*Deduced (10.48(a)-(e)).* In five dimensions every I+ exponent is at least 3/2, so the simplest space of Theorem 5.17
carries no radiation-field term for 1 < l-flat_I < 3/2 ((5.25)'s 2 l-flat_I <= 3 holds); Theorem 5.21 needs min Re E_0 >
3/2 + 2 gam_Ups, which admits the r^-2 mass change exactly when gam_Ups < 1/4; in the class S = 0, h_0 = h, G-invariant
-- closing 10.47(e)'s open item.

*Deduced (10.49).* Theorem 13.1 in five dimensions in the class: G-invariant partially polyhomogeneous data near
Tangherlini of mass m_0 settle to Tangherlini of a nearby mass at t*^(-2-eps_K) in spatially compact sets, on the
readings of 10.13-10.48, [Hin26a], [Hin26c] and [Hin23a]. This completes Phase A of ROUTES 4.44.

*Notes.* (1) 10.48(c) first said that no weak null structure enters in five dimensions and cited 10.38(a) for it;
neither was checked, and the sentence now says only that the radiation fields sit at r^(-3/2) and that nothing uses it.
(2) 10.49(a)'s cross-references are 10.15-10.18 for Proposition 6.12's inputs and 10.24-10.25 for Proposition 8.6's,
checked against the section headings. (3) Nothing computed in D116-D117; the fifty-third verifier, on D112-D115, is
still running.

**D118 (2026-10-24): Phase C deduced (10.50).**

Phase C was taken before Phase B because it decides whether the route connects to the record's own solution at all. It
does, on readings: after the shell, {v > v_end}, every oscillating profile vanishes -- W is proportional to env, env = 0
there (mu' = (2/9) A^2 env^2, mu constant for v >= v_end), Lemma 6.2's oscillating stage data are built from W and
earlier oscillating parts, and Lemma 5.3(c)'s transports run along ell, on which v is constant -- so the approximant
there is Tangherlini(mu_end) plus smooth lam-independent means times powers of lam, and its data on a tau-slice after
the shell are small in every unscaled norm Theorem E controls. Beyond the bounded Omega the data are glued
G-equivariantly to exact Tangherlini; the result is a compactly supported perturbation, Hintz's Theorem 1.1 case, inside
10.49's hypotheses.

*Notes.* (1) Theorem E is stated at k = 6, which is [DS23]'s lower bound k > 4/2 + 1 (section 4); Hintz's iteration
needs H^d smallness for a large d, so Theorem E must be rerun at higher order (C-i). (2) The gluing's obstruction space
is the G-invariant Killing initial data; Proposition 10.40(i) leaves d_t alone, matched by the mass (C-ii). (3) Nothing
computed here.

**D119 (2026-10-24): Phase B begun; C-i discharged (10.51).**

Theorem E at every order: the record's section 4 uses k = 6 only through Lemma 2.1's scaled L^inf bounds, the L^inf/L^2
split of Step 4's commutator terms and [DS23]'s condition k > 4/2 + 1, all of which hold at every k >= 6 with
k-dependent constants; the bootstrap closes when 2K - 5 >= K + 1, whatever k is. The inputs at order k come from Theorem
A (5.4) and from Proposition 6.5, whose bound sup_r ||d_r^j U||_{H^s} <= C_(j,s) lam^(N-2-j) holds at every order with
lam0 independent of it. So 10.50(d)'s H^d smallness holds once k >= d and K >= d + 1.

*Notes.* (1) [Hin26c] states (Remark 5.6, printed p. 101) that it works in 3 + 1 dimensions for concreteness and refers
to [Hin23c] section 3.1.2 for general dimension; some of its results (Corollary 9.39, Proposition 9.40) are stated for
general n. Its audit, and one of [Hin26a] and [Hin23a], are running as background reads; their reports are claims to be
checked at source, not discharges. (2) The fifty-third verifier, on D112-D115, is still running.

**D120 (2026-10-24): B8 discharged (10.52).**

eind5.py E1-E2 computes, at the record's point, that every indicial root of L is simple for every l >= 2 -- exactly, the
scalar, vector and tensor types -- and that his (8.13) holds for every l with eps_ind at most 1.94137 x 10^-8: an exact
certificate puts box^C's upper scalar and vector roots right of Re lam = 51 for every l >= 10^4, and a 30-digit scan
over l < 10^4 finds the least distance from Z, at l = 50, box^Ups's root near 1 - l. Section 10.52 (Proposition 10.43)
deduces [Hin26] Lemma 8.4 in five dimensions at the point for every l.

*Notes.* (1) The first run covered the scalar and tensor types only; 10.24's vector type carries box^C's quadratic,
which was added to E1 and E2 before anything was written, with the same bound. (2) The bound is attained at the edge of
(8.13)'s |lam| <= 50 and so depends on that cutoff; he uses (8.13) only for |lam| <= 4. (3) Selftest 2/2 (about four
minutes), mutants 2/2.

**D121 (2026-10-24): the fifty-third verifier's findings on D112-D115 seated.**

One major finding: sharp5.py K3's bookkeeping rule was stated for every iota+ exponent, and at his alpha = 1 it would
record the physical s2, t2 and s4 e-2. Repaired by deducing the class's iota+ index sets (10.46, new paragraph): his
E_+'s (1, 0) is the Kerr parameter change and E-tilde_+'s (1, 0) u (1 + E_ind) the boost, both absent in the class,
where the mass change enters at rho_+^2; so every iota+ exponent the class's sources carry is at least alpha_min, K3's
hypothesis, now stated in sharp5.py and 10.46(ii). Minor findings, all seated: 10.44's READ page for Definition 11.3 (p.
220); Proposition 10.41's exponent 2 = 2 I0 - 1 rests on 10.38(a)'s scaling, a reading, and is so labelled (iplus5.py
P2, ROUTES 4.46); the gap's upper end is 63999567/128, checked exactly (P2); P3 now applies L_0 with the full A_0 to the
seven-component ansatz, with a control; 10.45(d)'s iota+ requirement on f is 3 + min Re E_+ - eps = 9/2 + (1 - e_Ups)
gam_Ups - eps, D113's figure having been (L - L_b) u's order (ROUTES 4.47); 10.43's C3 upper bound justified (a TT
eigentensor extends to a harmonic homogeneous polynomial, G-equivariantly) and its doubled end mark removed.

*Notes.* (1) sharp5.py K3 and K4 and iplus5.py rerun after the repairs: pass; mutants unchanged. (2) The response
paper's "(D1-D108)" is stale; it is rebuilt in Phase D.

**D122 (2026-10-24): the companion papers audited for their dimension; the plan for B1-B4 and B10 (ROUTES 4.55).**

Two background readers audited [Hin26c], and [Hin26a] with [Hin23a], for where the dimension enters. Neither paper is
written for general dimension, but the analysis under each is, and the items split three ways: by citation, by a short
argument at n = 4 from the record's computed inputs, and real work (ROUTES 4.55). One finding was applied at once:
[Hin26a] has no Theorem 7.1, and 10.49(a)'s label now reads [Hin26] Theorem 7.1, his summary of [Hin26a]. One finding
shortens B10: [Hin23a] Theorem 3.35 peels off the radiation field, which five dimensions does not carry, so [Hin26] p.
102's first step suffices there. The readers' claims are not discharges; each is to be checked at source.

**D123 (2026-10-24): B1-B2 at source -- [Hin26c] section 9 at n = 4 (10.53); B5 restated.**

Read at source: [Hin26c] section 9 is written for general n (Definitions 9.3-9.4; Theorem 9.38, Corollary 9.39 and
Proposition 9.40 carry n), and the n = 3 numerals elsewhere in it (Theorems 9.36 and 9.41, Corollary 9.43, Definition
5.13(2), Theorems 10.1 and 11.1) come from the b-density alone, so at n = 4 they become the record's alpha + 2.
Bundles are "purely notational" at source. Section 10.53 records this; B1-B2 are discharged but for Theorem 9.16's
proof at n = 4. [Hin26a]'s h_0 is itself non-explicit (Theorems 4.9, 6.2; Remark 6.3), so B5 is restated (ROUTES
4.56): the record's point computations are to be made uniform in h at its e_C.

*Notes.* (1) The fifty-fourth verifier is running on D116-D122; 10.53 is outside its range. (2) Nothing computed here.

**D124 (2026-10-24): B5 discharged, B6 deduced -- every small h, not one point (uniform5.py, 10.54).**

[Hin26a]'s h_0 is not explicit (D123), so the five-dimensional statement wanted is his: at the record's e, every
sufficiently small h. uniform5.py H1-H2 proves exactly that box^C's indicial roots avoid [-100, 2] but for the simple
Coulomb root at l = 0, 1, for every h in (0, 10^-6] and every type and degree: damping5.py U4's line-crossing
certificate with h a second parameter, the crossing polynomials' critical values in h (leading coefficient in kappa,
value at kappa_0, discriminant in kappa) having no root in (0, 10^-6]. Section 10.54 (Proposition 10.44) deduces his
Theorem 4.9 in five dimensions for every such h, sorts the record's other point computations into those that inherit,
those free of h or improving as h falls, and those holding off a countable set, and deduces the horizon threshold for
every small h.

*Notes.* (1) The certificate's counts are reported right | between | left, 10.12's convention. (2) The deduction in
10.54(c) rests on the record's own statements of which quantities grow with gam_C; the fifty-fifth verifier is to check
it. (3) Selftest 2/2 (about twenty seconds), mutants 2/2.

**D125 (2026-10-24): B9 discharged; B4, B7, B10 deduced at source (transfer5.py, 10.55-10.57).**

transfer5.py computes five-dimensional Tangherlini in Kerr-Schild form, exactly: its connection is two orders below
Minkowski's (mu G_3 + mu^2 G_5), g^00 = -4 mu rho^2 with t* = t - r, and the damping 1-forms with the static time differ
from Minkowski's at r^-3. Section 10.55 deduces the transfer (B9) -- every operator differs from its model in rho^4
Diff_b, one order better than four dimensions -- and B7: the kernel class (10.53(c)), the interior uniqueness by the
radial systems' regular singular point at the horizon, the index 0 at nonzero frequency on Theorem 9.16's reading.
Sections 10.56 and 10.57 read [Hin26a] section 5.2 and [Hin23a] section 3 at source: the first takes only symbol data
from the metric, all computed in five dimensions, leaving the commutators' signs as the one reading; the second is
needed only near a piece of I+ for compactly supported data, its h-dependent couplings drop into the error term at
r^-(3/2), and its peeling theorem is not needed.

*Notes.* (1) transfer5.py: selftest 2/2 (about four minutes), mutants 2/2. (2) The fifty-fourth verifier's report
arrived while this was written; D126 seats it.

**D126 (2026-10-24): the fifty-fourth verifier's findings on D116-D122 seated.**

Verdict PASS with one major finding: Phase A was called "complete" while 10.45(e) and 10.48(c) rest on Phase B readings.
Repaired in 10.49 and ROUTES 4.51 ("10.48" named here in error; D129): complete conditional on its readings, B1-B4, B10
and 10.45(e)'s [Hin26c] Proposition 13.18 and Corollary 13.17 at n = 4 (D117's wording stands in its entry as written
then). Minor findings, all seated: k = 6 is Step 4's floor, not [DS23]'s, which asks k > 3 (ROUTES 4.53; D119's wording
likewise stands); 10.46's quotation of [Hin26] p. 221 made verbatim; the trace weight 2/(D - 2) cited as the record's own
derivation (damping5.py U2), [Hin26a] (3.2) having weight 1 (ROUTES 4.55); eind5.py and 10.52 state that l = 0 and 1 are
10.24(iv)'s; the --only summaries of eind5.py, sharp5.py, uniform5.py and transfer5.py count the checks run. Nits: ROUTES
4.55's -n + 2 + beta attributed to Corollary 9.39, its Theorem 11.1 clause made grammatical; 10.50(f)'s K >= d + 1.

*Notes.* (1) The verifier recomputed 1.94137 x 10^-8 from the closed form z l/(2 (l + 1)(2 l + 1)) at l = 50 and checked
E2's certificate numerically at 61 kappa up to 10^15 kappa*. (2) It did not check C-ii's gluing or Lemma 6.2's
oscillating data, nor anything after d479898.

**D127 (2026-10-24): B3 deduced at source; (2.27), the iota+ spectrum, 10.38(a) and C-ii closed (10.58-10.59).**

[Hin26c] sections 5, 7, 8, 10, 11 and 13 read at source: section 7's estimates use the principal symbol and the
thresholds only, (2.27) is Minkowski algebra, (5.7)'s "1" is (n - 1)/2, and every other n = 3 numeral is a density
shift, rho_I^n rho_+^(n+1) rho_K at n = 4. [Hin26] Proposition 2.25 is stated on R^n, which discharges 10.46(e)'s
(2.27). The iota+ resonances between 5/2 and 3 + eps_+ need no location (sharp5.py K3 sweeps the interval); 10.38(a)'s
exponent is at least 2 > alpha_min under either reading; and [CD03] is dimension-free, so the gluing of C-ii needs only
the Tangherlini mass family and is G-equivariant by uniqueness. Phase B now leaves one kind of reading, named in ROUTES
4.59: the analytic estimates of the companion papers at n = 4 given five-dimensional symbols.

*Notes.* (1) Nothing computed here. (2) The fifty-fifth verifier is running on D123-D126.

**2026-10-24, after the paper was rebuilt (d13d9a3), verbatim:**

> Settling only has to hold within your symmetry class. - the warp session asks that we include the asymmetry class as
> well

**D128 (2026-10-24): the general class planned (ROUTES 4.60).**

Theorem 4 is stated in the T^2-mirror class, which is what settling needs. M relays the request to include the general
class as well: perturbations with no symmetry, whose development should settle to a boosted, centred, slowly rotating
Myers-Perry black hole near Tangherlini. Read against the record: sections 10.13-10.42 and Phase B used no symmetry (the
states, pairings, rigidity, window and Lemma 7.5 were computed for all of so(4) and S_1); the class entered at 10.43,
where it removed his boost, rotations and centre-of-mass motions, made the zero energy pole first order, and fixed the
final parameter to the mass. What it left is ROUTES 4.60's Phase E: the inputs at every b near b0 in the Myers-Perry
family (where [Hin26] takes them at each b from [AHW24] and [Hin26a]), his Lemma 8.15 on the non-Killing rotations, the
low-energy structure with the boosts, his sections 11.3-11.8, 12, 5 and 13 with the full parameters and two orders of
loss at K+, and the gluing to the boosted Myers-Perry family ([CD03] Remark 8.2 names the one missing element). READ for
the plan ([Hin26], alphaXiv, 2026-10-24; printed pages): p. 5, Remark 1.4, "The mode stability result of
Andersson-Hafner-Whiting [AHW24] for linearized gravity holds in the full subextremal range and is used here as a black
box"; p. 25, the zero energy nullspace "is 7-dimensional ... spanned by (i) linearized Kerr metrics ... (ii) deformation
tensors ... of asymptotic translations", with the boosts' generalized states, "a second order pole at sigma = 0, and thus
forward solutions of L_b lose two powers of t*-decay"; p. 144, section 8's parameters "b = (m, a) that are close to
subextremal parameters b0"; p. 154, Proposition 8.8's proof, "By [AHW24, Theorem 6.1(1)], we obtain u = delta*(sigma)
omega", at each b.

**D129 (2026-10-24): the fifty-fifth verifier's findings on D123-D126 seated.**

Verdict: PASS on the computed claims -- uniform5.py 2/2 and mutants 2/2, with an independent 150-digit spot check at h
= 10^-6, 10^-9, 10^-12, 10^-15 and l up to 10^4 (no non-Coulomb root in (-100, 2], the counts at all 34 sampled l);
transfer5.py 2/2 and mutants 2/2, Ricci flatness at four more random rational points -- and PARTIAL on the deductions.
One major finding: 10.54(c) listed 10.38 among the uses of gam_C-proportional quantities through lower bounds only,
where 10.38(iii) is a non-resonance computed at gam_C = 10 and 100 and OPEN at the record's gam_C; repaired (10.38
dropped from the list, its status stated; B5 does not rest on it). Minor findings, all seated: the top-weight parts
are h^3 (kappa - lam^2)^3 and h (kappa - lam^2), only their roots free of h (10.54(a), damping5.py U3's docstring);
the scalar type 0 quartic's leading coefficient h^2 added to -h^3, -h (10.54's proof, uniform5.py); (8.13) holds at
each h with its own eps_ind(h) > 0, the record using only eps_ind > 0 (10.54(d)); transfer5.py T2's homogeneity,
tested at one point, is now exact, G_j(s x) = s^-j G_j(x) as rational functions of x, r and a scale s (10.55's proof);
"10.44(i)" for the lower-triangular A_0 and its gap corrected to 10.44(ii) at two sites (the proposition numbers are
the record's sequential ones: 10.44's section holds Proposition 10.41, 10.54's Proposition 10.44); [Hin26c] p. 168's
quotation given its qualifier "when S = 0 and Q = 0"; D126's "10.48" corrected in place to 10.49 and ROUTES 4.51;
eind5.py's docstring on l = 0 and 1 reworded (simplicity at l = 0 and 1 and (8.13) at l = 1 from 10.24(iv), the scan
covering l = 0 and l >= 2). The quotations the verifier could not retrieve were retrieved here at source (alphaXiv,
2026-10-24): [Hin26c] (5.10) and (5.13) (p. 103) carry "rho d_rho - 1 - S", Definition 5.13(2) (p. 106) "tf-admissible
with weight alpha_sf + 3/2", Corollary 9.43 (p. 200) as quoted, proved through Theorem 9.41 and the index of (9.18);
[Hin26a] p. 60 ("M is an n-dimensional manifold of bounded geometry") and p. 65 (the density identity) as quoted; and
[Hin23a]'s "a radiation field" is p. 9's, Theorem 3.35's improvements being (3.63)-(3.64), 10.57's READ (4) restated
so. Nits: 10.46's paragraph reflowed so that no line opens with "0)". Not checked by it, and not by this entry:
10.54(b) line by line, 10.55(c)'s pole orders at r_h, commits 634eb63 and d13d9a3 (the fifty-sixth reads those).

**D130 (2026-10-24): E1-E2, the inputs at every b near b0 (10.60).**

[Hin26] takes mode stability and the zero energy count at each Kerr parameter from [AHW24]; the record had them at
Tangherlini alone. READ at source (alphaXiv, 2026-10-24): [HHV21] (arXiv:1906.00860v2) pp. 6, 14, 90, 92-98 -- the
perturbative route from Schwarzschild to slowly rotating Kerr, and its p. 14, "we expect the linear stability of
higher-dimensional Schwarzschild black holes ... and their perturbations, slowly rotating Myers-Perry black holes [MP86],
to follow by similar arguments"; [Hin26] pp. 5, 122-124, 136, 144, 153-154, 200-201, 208-209; [Hin26c] p. 157. Deduced:
high energy uniformly near b0 (the conditions at b0 strict, normal hyperbolicity stable), intermediate frequencies by
continuity, low energy by the eleven states against the kernel's upper semicontinuity and his Propositions 10.6-10.7,
whose proofs use only Proposition 8.11 and Lemma 8.12; E2 by 10.34(b) and 10.36. Nothing computed.

**D131 (2026-10-24): E3-E6, [Hin26] sections 11-13 and 5 without the class (general5.py G1, 10.61-10.62).**

READ again for the boosts (printed pages): [Hin26] pp. 25, 40, 76-81, 108-110, 218-221, 231-294, 296-323, Theorem 13.1's
"(1, 0), (1, 1) in E_+" and its proof's weakest terms. Computed (Proposition 10.46): the bookkeeping over every type with
threshold 4 -- six classes eliminated, fourteen recorded, the physical s2, v2, t2 at -2 with no companion and only while
alpha <= 2; his four-dimensional lists reproduced. Deduced: his six steps with the boosts and rotations (the index sets
at iota+ with min Re alpha_min, the boost's logarithms absent by 10.28), Definition 12.1's full U, Theorems 12.3, 12.8,
5.23 and 13.1 in five dimensions without the class. The tensor type's physical state t2 is the one new kind, recorded by
a parameter beside his S_2, V_2. OPEN: the logarithms at (2, 1) and K+, covered either way.

**D132 (2026-10-24): E7, the gluing to the Myers-Perry family; Phase E complete on its readings (general5.py G2,
10.63).**

[CD03] Remark 8.2 (p. 36): "The argument below carries over to any dimension, the only element missing is an equivalent
of Proposition F.1 for the family of translated, rotated, and boosted Myers-Perry metrics". READ (alphaXiv, 2026-10-24):
pp. 34-38, 72, 75-77 (Theorem 7.7, Theorem 8.1 and its proof, the reference family's condition 4, (E.5b), (E.9), Appendix
F, Proposition F.1, (F.4)-(F.6)). Computed (Proposition 10.47): the charges' Jacobian at Tangherlini, diagonal, E = 3 pi
mu/8, J = (pi mu/4) W, P = -E v, E C = E c, determinant (3 pi/8)(pi mu/4)^6 (3 pi mu/8)^8; four dimensions reproduces
(F.4)-(F.6). Deduced: Proposition F.1's equivalent near Tangherlini (inverse function theorem), the gluing of the data of
g_lam after the shell, perturbed without symmetry and with (E.9)'s parity, to a translated, rotated and boosted
Myers-Perry metric, and its development settling to Myers-Perry at O(t*^(-2-eps_K)). general5.py: selftest 2/2 (seconds),
mutants 2/2.

**D133 (2026-10-24): the fifty-sixth verifier seated (10.58-10.63 and the paper).**

Its report: the computed claims pass (general5.py G1-G2 re-derived by its own ADM quadrature on S^3 and by hand
bookkeeping; transfer5 T2, response5 R1-R8, all 65 md5s), the READs it checked match, 10.58-10.62's deductions sound.
One major finding, checked at source ([CD03] pp. 35-38, 72-77, alphaXiv 2026-10-24) and seated: 10.63(b) had the second
fundamental form's parity backwards. (E.9) is stated on the spacetime metric under x^mu -> -x^mu, time included, so its
3 + 1 form bounds gamma^- and k^+; (8.1) as printed has K^-, which boosted Kerr, p. 38's reference family, would fail,
and (E.9)'s Kerr value alpha_- = 2 is that of Kerr's even K; we read (8.1) with k^+. G-invariance gives gamma^- = 0, not
k^+ small. Found in seating it: on 10.50's tau-slice tau = t - mu/r + O(r^-3), so the unperturbed data's k is even at
r^-3, alpha_- = 2, the borderline (E.9) excludes; the gluing moves to a Cauchy surface Sigma'' that is the tau1-slice
near the hole and a static slice far out, where k = 0, [Hin26]'s own initial surface near infinity (his section 5.7.1),
and Theorem 4(ii) is restated on Sigma'' with [CD03]'s condition, alpha_- > 2. Minor findings seated: the glued member's
charges lie in a small ball about the data's (Remark 8.4); Remark 13.2 covers the member's mass and spin, its boost and
translation lying in 10.49's class (E_0 may contain 2 + N); the charge map's smoothness from the exact Myers-Perry
charges ([ER08] (34), pp. 14, 16, READ); 10.60(b)'s uniformity cited to [Hin26] p. 119 (the verifier's p. 121 is printed
p. 119) and [Hin26c] Remark 7.2 (p. 116), p. 157 kept as the spacetime estimate's; 10.60(d)'s dependencies of
Proposition 10.6 (Lemma 10.4, the dual states' decay, p. 208) and the first row's domain membership ((10.48), pp. 204,
214-216, READ); the paper's overclaims (the gluing computed, every input computed, one kind of reading) and stale
references; the nits (a line opening ">=", |P| = E|v|, general5.py's (E.14) for P = -m v, G1's image check automatic,
10.58-10.63). The separation's item (iii), constants not evaluated, is withdrawn as a gap: lambda_1 and delta exist and
are not evaluated, as Hintz's smallness constant is not.

**D134 (2026-10-24): [Hin23a] section 3 at n = 4 by modification (exterior5.py X1-X6, 10.64).**

The user's direction (2026-10-24): "What separates it from proved. The same three things as before: - continue please".
Item (iii) is not a gap (D133). For item (i), [Hin23a]'s section 3, the one reading that is a whole proof in another
dimension, is replaced by a proof by modification. The six places n enters are computed (Proposition 10.48): the
conjugated wave operator's ((n-1)(n-3)/4) r^-2, the b-density, the energy form (3.25) with Lap + 3/4, the gauge
endomorphism (2.11) from Definition 2.2 (his matrix and five intermediates at n = 3; at n = 4 lower triangular with
diagonal 2 gC, gC, 3gC/2, -3gU/2, -gU, 0, -2gU, his Remark 2.3's duality holding at both), the quadratic radiation term
r^(1-k) against the linear (critical at n = 3, r^-(1/2) at n = 4), the Sobolev counts; then each of his steps runs with
the computed quantity in place (10.64(a)-(i)). exterior5.py: selftest 12/12 (about ten seconds), mutants 4/4. Remaining
of item (i): [Hin26c] sections 7-9, [Hin26a] section 5.2, and for part (ii) [HHV21]'s perturbation arguments, Hintz's
boost sections and [CD03]'s argument at n = 4.

**D135 (2026-10-24): [Hin26a] section 5.2 at n = 4 -- the calculus and the commutators (10.65).**

10.56 had narrowed B4 to one reading, that the commutator computations of [Hin26a] sections 5.2.1-5.2.6, not redone at n
= 4, give the signs of the computed five-dimensional symbols. Redone at source (alphaXiv, 2026-10-24): each is the
principal symbol identity a H_(-l+j) a + S a^2 = c_0 a^2 + b_0^2 + b^2 - e^2 + f, in which the dimension enters only
through l, j, S, w and the density defining S, all 10.13's at n = 4; the square roots are Proposition 5.1 (3)-(6),
computed (10.14, 10.22); Lemma 5.14 and Corollary 5.15 are stated in every dimension; and the 3b-calculus is constructed
on R_t x R^(n-1)_x for every n ([Hin23d] pp. 3, 7, 10-12, 109). B4 discharged at source; nothing new computed. The user
noted that arXiv has a connector: it is alphaXiv, through which every READ of the record was taken; its full-text mode
now carries the censuses of [Hin26c] sections 7-9, [HHV21]'s perturbation arguments, [Hin26]'s boost sections and
[CD03]'s gluing.

**D136 (2026-10-24): the fifty-seventh verifier on 10.64 and D133's repairs, seated.** Majors: M1, Theorem 4 (ii) and
10.63(b)-(c) named the base of the perturbed data as g_lam's data, which on Sigma'' are the glued development's (g_lam
on Omega, exact Tangherlini outside a compact set) -- named so now; M2, the order of [Hin23a] Proposition 3.29's
h-dependent entries at n = 4 was stated, not computed -- computed now (exterior5.py X7: from Ric(g) - delta*_(gb,E_C)
Upsilon(g; gb) linearized in g = gb + r^-k h; at n = 3 his four printed entries in L_2's normalization, at n = 4
r^-(1/2) times them, exactly). Minors: each entry is linear in h, not bilinear (m1); the duality is computed at n = 3
and 4, not every n (m3); Lemma 3.6 at n = 4 computed (X8: xbar_I = min(sqrt3/2, 1/(2 mu^(1/4))), r > 2 sqrt(mu), f >
3/4, (3.8) negative) (m4); the class's gluing needs no parity, the other KIDs' charges vanishing on G-invariant data by
averaging (m5); lambda1 and delta exist by the deduction (m6); the norms of 10.62(d) for 'Hintz's norms' (m7); P = -E
v's sign convention (n1); the seating renumbered D136, D135 being 10.65's (m2). exterior5 --selftest 16/16, --mutants
6/6. The censuses of [Hin26c] sections 7-8 (122 rows), [HHV21] (205), [Hin26]'s boost sections (123) and [CD03] (126)
came back from the alphaXiv full texts; their replacements at n = 4 follow.

**D137 (2026-10-24): the censuses' readings carried to n = 4 (10.66-10.68).** From the full-text censuses: [CD03]
Theorem 8.1's proof uses the dimension at five steps written for n = 3, through (5.2)'s weights and through Appendix E's
exponents; gluing5.py D1-D3 computes them (fifteen KIDs; charges R^-(n-2) and R^-(n-1) under the rescaling; s = t + n -
2), and 10.66 runs the proof at n = 4. Without parity the linear KIDs' errors are O(R^-2 alpha), so at n = 4 decay
faster than r^-(3/2) replaces (E.9) -- impossible at n = 3, where (E.5b) caps alpha at 1 -- and Theorem 4 (ii) is
widened accordingly. Recorded: [CD03]'s printed s = t - 1 gives a solution only in rH^(t-3) x rH^(t-2), and (8.7) prints
R^-1 for charges D2 scales as R^-2. [Hin26]'s boost (D4): his phi_S is the Lorentz boost of rapidity c/2; the
Kerr-Schild mass term pulls back to mu r^(2-n) a^n (dt*)^2, his 2m(a^3 - 1) at n = 3 and mu(a^4 - 1) at r^-2 at n = 4,
inside his class. [Hin26c] sections 7-8 (edge5.py E1-E4): the edge form of the wave operator at I+, the K-current (8.10)
reproduced at n = 3 with the threshold unchanged at n = 4, the rotation fields of S^3; 10.67 carries sections 7-8 and
Theorem 9.16's proof to n = 4. [HHV21] (10.68): its two arguments the record uses are dimension-free, Lemma 11.1 with N
= 11. A first run of the boost prototype exhausted memory and restarted the container; the fifty-eighth verifier,
reading 10.65 and D136, was restarted with it.

**D139 (2026-10-24): a second census, by token sweep (10.69).** censusweep.py lists every marker of the dimension on
every page of the passages carried to n = 4 (270 hits, 204 pages). Each was read against the sections. All are accounted
for but one: [Hin26a] p. 62's density on level sets of tau, r^3 |dr dgslash|, chosen so that with |d tau| it is the
metric density -- at n = 4, r^4 |dr dgslash_S3|. It is a norm convention and changes no estimate. Also: the 58th
verifier's brief had named [Hin26c]'s full text for [Hin26a]; corrected by message, 10.65's quotes being from the right
paper.

**D138 (2026-10-24): the fifty-eighth verifier on 10.65 and D136, seated.** Majors: M1, X7's (4,7) entry -2 matched
Hintz's printed -(1/2) d_1 h_ab only by contraction with T, a reading not stated; the entry maps the tf block to a
scalar, so contraction is the natural reading, now stated in exterior5.py, 10.64 and the control, with the coordinate
reading's -1 recorded (HIN329_ALT) -- the computed -2 and the n = 4 power are unaffected. M2, 10.65's calculus rested on
[Hin26d], unread (10.56's OPEN item); read at source (arXiv:2408.06651): Definitions 1.3 and 1.9 are for a smooth
n-dimensional manifold and example (10) builds the 3b-algebra with S^(n-2) fibres, so the item closes. Minors: (E.9) is
used only for J^munu (m1); [Hin23d] p. 10 quoted verbatim (m2); both n conventions stated (m3); X7 is the principal part
(m4); X7's operator is (3.30)'s but for the h-free gamma_Ups term (m5); the label of 10.64 now names the reading (m6).
Nits: xbar_I's cap not computed, stated; timings. The verifier's independent jet-based recomputation reproduced every X7
coefficient at n = 3 and n = 4 at two radii.

**D140 (2026-10-24): the deductions inventoried (10.70).** Four extraction passes listed every deduced item of
10.12-10.69 with its sources and sorted it by one rule: 248 items, D 90 (bookkeeping on computed values), B 60 (a 3 + 1
proof carried by modification), C 31 (perturbation or continuity), A 29 (a general-n result applied), ? 38. The
extractors had no write tool and returned their rows inline; the rows were saved as returned, and merged into
DEDUCTIONS.tsv. The paper's 8.8 now gives the count: the 60 B items are the core of the line-by-line check.

**D141 (2026-10-24): the perturbation steps at proof level (10.71).** The 31 C rows of DEDUCTIONS.tsv share one shape: a
property at one point carried to a neighbourhood. Lemma 10.52 proves the three abstract steps they use -- openness of
invertibility by the Neumann series; dim ker <= N near a Fredholm index-0 point by a rank-N stabilization V = sum f_j
l_j; persistence of strict inequalities on compact sets -- and cites Rouche/Hurwitz and the inverse function theorem.
Each C row is mapped to its lemma and its continuity input, READ from its source; ten rows the rule misfiled (exact,
computed, or B steps) are listed apart.

**D142 (2026-10-24): the general-n steps' hypotheses placed (10.72).** An extraction pass listed each A row's hypotheses
and where the record establishes them: 23 of 28 complete, 5 partial, and one row (10.51 (c)) missed and misfiled. Three
partials were closed by reading at source: [Hin26] Proposition 5.25 (pp. 110-111), a triangular frame system the same in
any n; [Hin26] Lemma 10.13 (p. 217) and [Hin26c] Lemma 14.6 (pp. 264-265), Hardy inequalities in t with general s by the
3b calculus. 10.41 (d)'s inputs are 10.53's and 10.67's; 10.38 (a) is X7's computation for [Hin23a]'s gauge, deduced for
[Hin26]'s.

**D143 (2026-10-24): the fifty-ninth verifier on D137-D139, seated.** gluing5.py and edge5.py 4/4 with mutants 4/4;
censusweep.py reproduced for five papers; quotations verbatim. M1 (major): the parity inventory listed only (E.19) and
(E.20b); [CD03] also uses parity for the Lorentz invariance of J^munu ((E.21)-(E.23), p. 74) and the preservation of
(E.9) under boosts, both on the way to (E.14) -- uses that fall on the Myers-Perry family, which has alpha_- = 3 -- and
(E.20b)'s bulk term is finite because the data are vacuum. Seated in 10.63(b) and the paper's 8.7. M2 (major): that the
reason given for reading (8.1) with k^+ is false. Checked: on the boosted slice t = v x of a static metric, K = v N
Hess_h(x) + O(v^2), odd and of order m r^-2 for Schwarzschild, so r |K^-| ~ r^-1 and printed (8.1) forces alpha_- <= 1 <
alpha; the verifier's reading dropped (8.1)'s factor r. Refuted; the sign argument the verifier gave is the one 10.63(b)
already states. Minors: [Hin26d] pages 4, 8, 26 -> 5, 9, 27 (m1; journal line verified, DOI added); (8.7)'s R^-1 for J
and E C at n = 3 read as a misprint, the n = 3 proof needing the parity-improved error, n = 4 not (m2); gluing5.py D2-D4
and edge5.py E2, E4 now test what they claim (m3); censusweep.py read the CD03 copy's page markers as opening their pages
when they close them, so its window ran one page late -- corrected, with p. 38 added: 278 hits on 205 pages, CD03 48,
all accounted for in 10.69(e) (m4); HHV21's "7-dimensional" on p. 70 (m5). Nits: "deductions by modification"; 10.69(c)'s
dimensions per n; 10.66(d)'s units; 10.63(c)'s parity alternative.

**D144 (2026-10-24): the undecided rows read (10.73).** All 38 ? rows of DEDUCTIONS.tsv read in full. Ten are summaries
and two four-dimensional remarks; ten are bookkeeping on computed values (10.36 (a)'s "reading" that route B's family
is equivariant is discharged by mp5.py M2's computation), three applications with hypotheses placed, five elementary
steps written out where they stand. Two recurring kinds get lemmas: Lemma 10.55 (equivariance) for the five symmetry
steps of the class, and Lemma 10.54 (harmonic synthesis) for the sums over harmonics in 10.27 (a) and 10.33 (a), whose
input -- gauge 1-forms with coefficients bounded uniformly in l -- synth5.py computes (S1-S2, B = -2 H_T/k, A_a = -(2
r/k)(f_a + (r/k) d_a H_T), B = -2 H_T/k_V) with the floor k^2 >= 8 (S3); 3/3, mutants 3/3. 10.40 (a) is a modification
step. DEDUCTIONS.tsv gains a column `final`.

**D145 (2026-10-24): the modification steps' changes placed (10.74).** One extraction pass tabulated the 60 B rows
(10.40 (a) added by hand): the places each says change between n = 3 and n = 4, where each five-dimensional value comes
from, inputs, residual wording, readings. 28 values the rows only state were placed by hand: 11 arithmetic in n, 8
computed, 8 at an earlier section, 1 the record's choice. B-MAP.tsv. A modification step then holds if its source proof
uses n only at its listed places -- the census question -- so 8.8 (ii) reduces to (i). The paper's abstract, 1.3, 8.8
and 9 now say so.

**D146 (2026-10-24): eleven modification steps written out (10.75).** An extraction pass located the source proof behind
each of the 61 modification steps (its choice of result wrong for about a third, reassigned by hand). The short ones
held in full text were read at source and matched step by step to their five-dimensional justifications: [Hin26]
Proposition 8.8 (the contracted Bianchi identity and box^Ups = 2 delta_(E^Ups) G delta* made explicit), Lemma 8.5
(lin5.py E5 computes its conclusion), Lemma 6.10 (replaced by the record's energy identity), Lemma 6.13, Proposition
10.6, the remark after (2.46c); [Hin26c] Corollary 9.43; [CD03] Theorem 8.1, whose twelve steps 10.66 places; and three
that 10.31 (a)-(b) and 10.18 (b) had already written out step by step -- [Hin26] Lemma 7.2, Proposition 7.3 and Lemma
6.1 (1). These eleven rest on their inputs, not on a census. The other 50 carry proofs of several pages each.

**D147 (2026-10-24): the sixtieth verifier on D140-D145, seated.** synth5.py 3/3, gluing5.py and edge5.py 4/4 with
mutants caught; mp5.py 5/5; censusweep.py 278; the counts of 10.70, 10.73 and 10.74 reproduced; the five quotations of
10.72 verbatim; the D143 refutation of the fifty-ninth's M2 confirmed. M1 (major): Lemma 10.54 (ii)'s C^1 clause needs
d_r^2 u, which the hypothesis did not give, and the gauge 1-forms contain d_r H_T -- repaired: the hypothesis takes i <=
2 with two stated bounds on A_j, and 10.73 (vi) writes the weights for 10.33 (a) and the compact interval of 10.27 (a).
M2 (major): the paper's abstract, 1.3, 8.8 and 9 claimed proof level for every non-modification step and "each
computed" for the modification steps' values; now qualified -- two exceptions named (10.38 (a), 10.21 (e)), the values
computed, deduced in an earlier section, arithmetic or the record's choice, 11 rows naming no place, and the reduction a
rule deduced, not proved. Minors: B-MAP.tsv's `kind` column and rule -- under it the 28 hand placements are 11
arithmetic, 12 computed, 4 at an earlier section, 1 choice, where D145 gave 8 and 8 (m1); the 30 readings' sources
reworded (m2); 10.71's misfiled rows are eleven, not ten as D141 said, and its closing sentence now covers them (m3);
beta = min(alpha, n - 2) derived from the decay rates (m4); 10.36 (a)'s equivariance deduced from mp5.py M2's symbolic
block checks, the full metric checked at three spins (m5); 10.70's ? sentence (m6). Also seated: Lemma 10.52's continuity
of the inverse and the onto-witness; the rotations' isometry and strong continuity proved; Proposition 5.25's (h~_1)_0j
coefficient is -e_0 t_IVP (10.72); "278 hits on the 205 pages swept, 81 with a hit"; Kerr's K order sourced; Lemma
14.6's density; the paper's "Settling, proved." heading renamed.

**D148 (2026-10-24): one exception removed; fourteen modification steps written out.** [Hin26] Definitions 4.1-4.2 read
at source: E^Ups_g0 and E^C_g0 use only the background g_0 and the fixed 1-forms, and enter P(g, g_0) and its
linearization (4.13) with g_0's coefficients, so the h-dependent terms are [Hin23a]'s (3.30) term by term and X5, X7's
orders carry: 10.38 (a)'s deduced link is READ (10.72 (iii)), and the one exception left is 10.21 (e). Three more
modification steps matched step by step against their source proofs, read at source: [Hin26] Proposition 6.15 (10.28
(a), with the regularity-in-b paragraph added), Proposition 6.18 (4)-(7) (10.30 (a)), and the injectivity half of
Proposition 9.2 (2) (10.37 (c)). And [Hin26] Propositions 8.11 (10.32 (c)) and 7.4 (10.36 (b)). Sixteen of 61 written
out (10.75); 45 rest on the censuses. Paper: "but for one".

**D149 (2026-10-24): the sixty-first verifier seated; a lemma at the horizon proved, the continuation deduced.** The
verifier read D146-D147 (10.73-10.75 (i)-(xi)) and found four majors. M1: 10.75 (i)'s step (7) used omega's continuation
inside the horizon, which 10.27 (b) had left OPEN and 10.55 (c) does not give. Repaired by proof: Lemma 10.56 (10.76) --
for z X' = A(z) X with A smooth, a solution vanishing to infinite order on one side vanishes (a Gronwall bound), and one
smooth up to 0 from one side extends as a smooth solution (Borel's lemma and variation of constants against a flat
error); the same for f phi'' + Q phi' + R phi = 0 with f's zero simple. With it, deduced at proof level: every
operator's radial system has f = g^-1(dr, dr); omega is smooth up to r_h by the radial components of delta* omega = u, a
regular system; it continues as a solution of box^Ups omega = 0, so Proposition 6.12 applies on X; and the interior
uniqueness (10.15 (a), 10.16, 10.55 (c)) is deduced at proof level (10.76 (b); D157) in place of 'its Frobenius
exponents are finitely many'. M2: 10.75
(iii) rests on 10.19 (d)'s reading; marked, and B-MAP.tsv's row says so. M3: 10.15 (a) and 10.63 (c) named no place;
given their places (the replaced citation; 10.66's seven), so 52 name some and 9 none, 96 placements (32 computed, 52
section, 11 arithmetic, 1 choice; 10.31 (b)'s Z4 token counted computed, m6), 31 rows on a reading. M4: the paper called
the deductions' inputs computed and READ; it now names readings, the modification steps' conclusions, among them (31 of
61; ten of the sixteen written out), in the abstract, 1.3 and 8.8. Minors: (xi) Proposition 10.15, with Q's order
deduced from Proposition 10.45; (viii) [CD03]'s printed s = t - 1 and (8.7) noted; (iv) Corollary 9.43's
tf-admissibility hypothesis placed; (ii) E5 for l <= 12, 10.24 (a) for every l; (vi) the Killing lift from R x (R^n \
0), a superset, and 'justifies it in one line'; (v) Lemma 2.13 on b-manifolds; paper 1.3 adds the record's choice. The
verifier did not read D148.

**D150 (2026-10-25): eleven more modification steps written out.** Read at source and matched step by step at n =
4 (10.75 (xvii)-(xxvii)): [Hin26] Proposition 10.7 and Theorem 10.1, whose proof is 10.40 (a)-(c) (10.39 (e)); Lemmas
10.9-10.11 (10.40 (a)); Lemma 8.15 with Proposition 7.4 and Lemmas 2.15, 7.2 (10.60 (f)); Lemma 11.15 and Proposition
11.14 (10.44 (c)); Theorem 5.23 and Lemma 3.19 (10.66 (f)); Theorem 13.1 (10.62 (d)) and its Step 1 in the class (10.49
(a)); [Hin26c] Theorem 9.36 (10.20 (a)) and Lemma 13.13 (10.41 (b)); [Hin24b] Lemma 3.17 (pp. 51-53, fetched in full
text), which [Hin26] Lemma 8.12's proof cites verbatim (10.32 (b)); and [Hin26a] Theorem 4.9, whose appendix proof is
replaced at n = 4 by Proposition 10.44's certificate (10.54 (a)). Writing them out found nine places of the dimension
their B-MAP rows did not name -- the tf norm's |sigma|^(n/2) and alpha_0's -n/2 in Proposition 10.7, the embedding
(3.72), Lemma 13.13's 5/2 and 3/2, Lemma 11.15's Step 2 index sets and Step 3 condition, so(4)'s bracket in Lemma 8.15
(2), the boost pullback's a^4, and the boundary terms of Lemma 3.17 -- and one reading (Theorem 9.36's radial estimate,
10.19). Counts: 53 rows name places, 8 none; 105 placements (33 computed, 57 section, 14 arithmetic, 1 choice); 32
rows on a reading; twenty-seven written out, fifteen on a reading; 34 rest on the censuses.

**D151 (2026-10-25): three more written out.** [Hin26] Proposition 8.14 (10.34 (c); Steps 0-5 at n = 4, Step 0 not
used, Step 2 the record's modification), (2.27) with Proposition 2.25's proof, b-analysis free of n (10.46 (e)), and
section 5.6's boost pullback (10.62 (c)). Two more places named ((8.33)'s vector in so(4); the boost pullback at r^-2).
Thirty of 61 written out, eighteen on a reading; 31 rest on the censuses.

**D152 (2026-10-25): [Hin23a] section 3's four steps written out.** Propositions 3.17 (10.64 (b)), 3.29 (10.64 (e))
and 3.32 with Lemma 3.33 (10.64 (g)), and Corollary 3.31 (10.64 (f)), read at source (pp. 15-30) and matched step by
step to exterior5.py X1-X7: the leading operator with Lap + 3/4, the symmetric density, Q-bar, the h-free lower
triangular A, the h-entries r^(-1/2) below his, the quadratic term in the error, the Sobolev counts, and Lemma 3.33 not
used since A^0_h = 0. Thirty-four of 61 written out, eighteen on a reading; 27 rest on the censuses.

**D153 (2026-10-25): the sixty-second verifier seated.** It read D148-D149: Lemma 10.56 and 10.76 passed line by
line, 10.75 (xii)-(xvi) and the D149 repairs matched their sources, and B-MAP's counts reproduced. M1: the paper's
verifier record, D149's heading here and ROUTES 4.80's heading said the continuation was proved; only Lemma 10.56 is,
the continuation deduced at proof level from it -- now worded so (10.27's notes too). Minors: 10.76 (a)'s phi''
coefficient is a constant multiple of f (-f, -f/2 in his convention); Lemma 10.56 (c) says flat; the sigma = 0 remark
names its source (u - g-dot^Ups(b-dot))_(r nu) and the subtraction of the Killing and s1 states; the interior is
Lemma 10.56 (c) (B-MAP, 10.55 (c), ROUTES); 10.74's "seven places 10.66 computes" is "places (four computed)"; [CD03]'s
s = t - 1 is on p. 37 (10.75 (viii), 10.66's READ), and (viii) no longer calls it a reading; 10.75 (xii)-(xiii)'s item
references name Propositions 10.25 and 10.27; (xv)'s cokernel argument names (7.13), (7.15) and the pairings; three
wrapped lines that began with a list marker rewrapped, and the wrapping now avoids them; "READ at source since"
dropped; the paper's md5 rows refreshed and its record scoped to (i)-(xi).

**D154 (2026-10-25): [Hin26] section 5's exterior steps written out.** Proposition 5.11 with Proposition 5.14 and
Corollary 5.15 (10.48 (b)): (4.13) term by term, the h-free parts computed (scri5.py), the h-dependent ones [Hin23a]'s
(3.30) (READ) at r^(-1/2) below his (X7), the annihilating diagonal entries at 10.44 (b)'s five-dimensional exponents.
Theorem 5.17 (10.48 (c)), whose proof is [Hin23a] Corollary 3.36's, now on 10.75 (xxxi)-(xxxiv) instead of a reading
of [Hin23a] at n = 4, so 10.48 (c)'s reading is cleared (31 rows on a reading). Thirty-six of 61 written out, eighteen
on a reading; 25 rest on the censuses.

**D155 (2026-10-25): [Hin26] section 12 written out.** Theorem 12.3, the construction of Phi in section 12.2.1,
and Theorem 12.8's peeling of Corollary 11.66's solution (pp. 304-318), matched step by step at n = 4 without the class
(10.62 (b), 10.75 (xxxvii)) and in it (10.47 (d)-(e), (xxxviii)-(xxxix)). Seventeen places named in B-MAP (iota+ over
S^3, the parameters at (2, 0), the source at t*^-4, the induction from alpha_min, Res(L-bar, 2) = {0}, the lists, Case
A's K+ order in the class); section 9's iota+ solution theory marked as the reading it is on 10.47 (d) and 10.62 (b)
(33 rows on a reading). Thirty-nine of 61 written out, twenty-one on a reading; 22 rest on the censuses.

**D156 (2026-10-25): [Hin26] Theorem 11.12 and [Hin26a] Theorem 6.2 written out.** Theorem 11.12 has no proof
of its own -- [Hin26c] Theorem 11.1 applied through Corollary 11.10 in the unweighted densities, at n = 4 with the
shifts (2, 5/2, 1/2) (10.42 (e)). [Hin26a] Theorem 6.2's proof (pp. 67-69): (6.4) with the shift 3/2 and three angular
copies (10.21 (a)), Part (2)'s injectivity (10.21 (c)) and the whole (10.56 (b)), each step matched to cpmodes5.py,
solv5.py, Proposition 10.9 or a named section. Eight places named; 10.21 (c) and 10.56 (b) marked as resting on 10.56
(a)'s reading (35 rows on a reading). Forty-three of 61 written out, twenty-four on a
reading; 18 rest on the censuses.

**D157 (2026-10-25): the sixty-third verifier seated.** It read D150-D153 (10.75 (xvii)-(xxxiv)) against the
sources: no major; (xxii), (xxiii), (xxvii) and (xxxiii) partial; B-MAP's counts, D153's repairs, the paper's counts and
the hygiene passed. Minors seated: m1, (xxvii) now names [Hin24b]'s step replacing g-dot^Ups by g-dot (Lemma 3.14 and
integration by parts against h*); m2, at n = 4 (A_h)_(7,6)'s (2, 0) enters at Step 3, not Step 2, and Step 3's min Re
E^C_I > 1 and (11.26)'s remainder class are named; m3, two source misprints no longer carried -- [Hin23a] (3.47)'s 2
rho_I^-1 rho^3 is 2 rho_I rho^-3 (2 rho_I rho^(-7/2) at n = 4, (xxxiii) and 10.64 (f)), and [Hin26c] p. 60's
(|sigma|^(3/2))^2 is (|sigma|^(-3/2))^2 with r-hat = r |sigma| ((xvii)); m4, three places added to B-MAP (10.49 (a)'s
I+ threshold 3/2, 10.66 (f)'s spin order r^-3 and (3.43)'s normalization 2/pi^2 over S^3), so D150's nine was a floor;
m5, D149's entry here says the interior uniqueness is deduced; m6, ROUTES 4.81's "none of them in [Hin23a]" corrected
(10.48 (c), written out in D154), the paper's [Hin26] sections already section 11 (D155); m7, Appendix C's sources and
verifier record, and [Hin23a]'s p. 15; m8, "at most about seven pages" ((xvii)'s section 10.2) and (xxx)'s pp. 108-109;
m9, (xxxiv)'s B_g; m10, (xviii)'s Paley-Wiener representation, (xxiii)'s (5.46) and (xxviii)'s Part (2) and Step 5
range named; m11, 10.74's n/2 sentence corrected.

**D158 (2026-10-25): [Hin26a] Appendix B written out.** Proposition B.2's microlocal Fredholm argument and
relative index count (10.23 (b)), Theorem B.4's energy, radial-point and propagation estimates on edge-b spaces (10.23
(c)) and section B.4's conclusion (10.23 (d)), read at source (pp. 87-98) and matched step by step: the scalar part's
shift 3/2 and its symmetry for r^3 dr, the thresholds from K1-K2 and F4, the Mellin weight -2 + beta, the index counts
2, 3, 1 and F5's free roots, the cf positivity and characteristic polynomial (F3, C7), the density r^4 and the data
weights (F4). Six places named. Forty-six of 61 written out, twenty-seven on a reading;
15 rest on the censuses.

**D159 (2026-10-25): [Hin26c] Proposition 9.10 and Theorem 9.5 (3), (5) written out.** Proposition 9.10's
proof (pp. 167-168) is written with (n - 1)/2 and r^(n-1) at source; at n = 4 V1's skewness and A_w + S-bar = D S-bar D
give 10.19 (a)'s threshold. Theorem 9.5 (3)'s augmentation argument and (5)'s embedding and ODE (pp. 172-173) give
10.55 (b) on 10.19 (d)'s and 10.53 (e)'s readings. Three places named. Forty-eight of 61 written out,
twenty-nine on a reading; 13 rest on the censuses.

**D160 (2026-10-25): [Hin26] sections 11.3-11.6 written out.** Propositions 11.17 and 11.32 with Lemmas 11.18-11.19 in
the class (10.45 (b)), Steps 1-4 without it (10.61 (b)), the class's reductions of his steps (10.43 (c)) and their
conclusion (10.45 (e)), read at source (pp. 231-262) and matched step by step: Theorem 11.12, Propositions 11.14 and
11.16 at n = 4 ((xl), (xxii), 10.44 (d)), the iota+ cap 3/2 + (1 - e_Ups) gam_Ups, the states one order faster, S_1 =
R^4, b in R + so(4), the boost's iota+ order 2, the unweighted density |dx|/|x|^4. Section 9's solution theory
(Corollary 9.12, Propositions 9.11, 9.30, 9.35) is a reading at n = 4, as (xxxvii) found for Corollary 9.18; so is
[Hin26c] Proposition 13.18. Fourteen places named. Fifty-two of 61 written out, thirty-two on a reading; 9 rest on the
censuses.

**D161 (2026-10-25): [Hin26] sections 11.7-11.8 written out.** Proposition 11.51's induction, Theorem 11.59's
four parts and Corollary 11.66 with Lemma 11.65, read at source (pp. 262-295) and matched in the class (10.46 (a)-(b))
and without it (10.61 (c)): S_1 = R^4 and so(4), absent in the class; Proposition 10.46's lists, or 10.42 (ii)'s, in
place of (9.39b)'s; one order of loss in the class; Remark 10.8's logarithm 10.35 (b)'s question. Twelve places named.
Fifty-five of 61 written out, thirty-five on a reading; 6 rest on the censuses, none
in [Hin26]: [Hin26c]'s sections 5 and 7-13 and [Hin26a]'s Theorem 5.2.

**D162 (2026-10-25): the sixty-fourth verifier seated.** It read D154-D157 at source and found one major and ten
minors. The major (M1): (xxxvii) did not place S^(0)_1, whose patch -d chi_K (x)_s omega^(0)_b,s1 has iota+ order 1 in
every dimension. Read at source ((1.39), footnote 143, (11.135a), Step 1.3), the patch is pure gauge for g-bar to leading
order, the gauge 1-form omits it, and its source [L_b, chi_K] h_b,s1 has order 5 at n = 4 (10.28's A^(3,0)). Its
quadratic terms have order 4, so Theorem 12.8 subtracts S^(0)'_1 at lam_0 = 2. Placed in (xxxvii) and 10.61 (a); B-MAP
gains one place. The minors are seated: two reading marks, whole-section citations of census rows counted (thirteen
items now), wording and pages; 10.75's page-count sentence, stale since D160, corrected. Fifty-five of 61
written out, thirty-seven on a reading; 6 rest on the censuses.

**D163 (2026-10-25): [Hin26c] sections 7-8 written out.** Section 7's radial point, trapping and commutator estimates and
section 8's energy estimates, read at source (pp. 114-157), matched at n = 4 as (lvi)-(lvii). The trapping estimate is
[Hin21] Theorem 3.9, read at source and stated for a manifold of any dimension (p. 36). The one new computation is
(7.22)'s density, 2 rho_+^-5 x_I^-8 for his 2 rho_+^-4 x_I^-6, with its symmetric operator (x_I d_x_I - 3), and (8.14)'s
skewness, checked exactly with the constant n - 2 as a failing control. Eleven places named, two corrected. Fifty-seven
of 61 written out, thirty-seven on a reading; 4 rest on the censuses: 10.19 (d), 10.22 (e), 10.53 (e) and 10.58 (c).

**D164 (2026-10-25): [Hin26c] Theorems 9.5 and 9.16 written out.** Theorem 9.5's proof (section 9.2.3, with
Propositions 9.9 and 9.11 and Lemma 9.13) and Theorem 9.16's (section 9.3) read at source (pp. 161-193) and matched at
n = 4 as (lviii)-(lix). Section 9.3 is written for a general stationary wave operator on R_t x X, and Lemma 9.13 for
fields spanning V(S^(n-1)); the n = 4 inputs are the horizon (10.18), the trapped set and loss (10.19 (b)) and the
dynamics (10.19 (c)). Both rows keep one reading, his scalar-to-bundle remark. Eight places named.
Fifty-nine of 61 written out, thirty-nine on a reading; 2 rest on the censuses: 10.22
(e) and 10.58 (c).

**D165 (2026-10-25): the sixty-fifth verifier seated.** It read D158-D162 at source and found three majors and
eight minors. M1: (li), 10.43 (c), rests on (xlix)'s readings and 10.46 (a)-(b)'s and did not say so; it now does, B-MAP
marks it, and the counts of D162-D164 on a reading were one short. M2: (xxviii) credited the source with the root gap;
the source's Step 5 uses Theorem 7.1 (2) and passes over the endpoint A^(-C_0), and the root gap is now the record's own
route, with A^(2-) checked inside 10.21 (e)'s range. M3 is answered at source: the subtraction of D_U Phi(b', S',
S^(0)'_1, (0, f'_1), 0, ...) is his Step 1.3's general case (p. 315), now quoted; only its placement at lam_0 = 2 is the
record's, now marked. Minors seated: (11.135a)'s gauge 1-form, the commutator's +2, three kinds relabelled computed,
10.32 (b)'s placed column, 10.45 (e)'s weight, (11.107b), (11.66a)-(11.66b), (11.227a), the closing paragraph's ranges,
10.62 (b)'s inputs. The note on D163's counts was already repaired in D164. Fifty-nine of 61 written out,
forty on a reading; 2 rest on the censuses.

**D166 (2026-10-25): [Hin26c] Theorem 10.1, Theorem 11.1 and section 13.2 written out.** The second-last census row,
10.58 (c), as 10.75 (lx): Definitions 5.13, 5.15 and 5.18, section 10's normal operator analysis (Propositions 10.6,
10.12 and 10.14 with Lemmas 10.7-10.10) and its proof of Theorem 10.1, Theorem 11.1's approximation argument, and
section 13.2's Corollary 13.17 and Proposition 13.18, read at source and matched at n = 4. New instrument iplusnorm5.py
(N1-N9, 9/9, mutants 9/9; Proposition 10.57) computes each place at n = 3 against print and at n = 4; nineteen places
named. His (1.3.1) sum omits Re S and his (1.3.2) sum prints +4 Re S where -4 Re S gives his stated threshold; both are
the same at n = 3 and n = 4. Lemma 10.9's parametrix, Hintz's 0-calculus Theorem 1.5 (arXiv:2112.08130), is stated for an
n-dimensional manifold with boundary: READ. The row keeps a reading, now (lvi)-(lix)'s and 10.20's.
Sixty of 61 written out, forty-one on a reading; one rests on its census: 10.22 (e).

**D167 (2026-10-25): [Hin26a] Theorem 5.2 written out; no census row left.** The last census row, 10.22 (e), as
10.75 (lxi): his section 5.2 read at source (pp. 41-66) and matched at n = 4, every five-dimensional place computed in
10.13, 10.14 and 10.22 or READ in 10.65; nine places named. It rests on no reading; 10.21 (c) and 10.23 (c), whose one
reading was Theorem 5.2's, are re-marked with it, and (xlii), (xliii) and (xlv) say so. All 61 modification steps are
written out at n = 4; thirty-nine take a reading among their inputs. The paper's abstract, introduction,
section 8.8 and section 9 now name the readings beside the censuses.

**D168 (2026-10-25): the sixty-sixth verifier seated.** It read D163-D165 at source: no major, four minors. Seated:
(7.11a)-(7.11b) for (7.11); Proposition 7.10's (7.25) is [Hin21] (3-24) for QPQ^-, "almost" Definition 5.8 for P, and
the n = 4 check is (5.9) at the trapped set; 10.45 (e)'s non-change place dropped from B-MAP; (lvii)'s two z's told
apart. Its other checks passed, among them the counts at each commit, (7.22)'s density and (8.10)'s K-current recomputed
at both n, and D165's quotations verbatim.

**D169 (2026-10-25): the readings traced to their roots.** The 39 rows that took a reading, traced through the
sections they cite (10.77, READINGS.tsv): four rested on statements since READ or written out and are re-marked
(10.23 (b), 10.23 (d), 10.46 (e), 10.62 (c)); the thirty-five others rest on ten roots, two of them the source's own
steps at every n, three groups of companion results at n = 4 READ at n = 3, five the record's own questions. The
paper's section 8.8 names them.

**D170 (2026-10-25): three of the record's roots settled.** 10.78: Lemma 10.58 (deduced at proof level) gives
Corollary 8.13's semicontinuity from uniform estimates, so RK rests on RU; RG follows from the uniqueness of each
step's data in Theorem 12.8's proof (p. 315) and G-equivariance; RE is mp5.py M2's covariance, the family taken as
route B's g_b. Seven roots remain. RH at the record's point needs a computation: at the horizon's null conormal dr,
l(dr) has eigenvalues 2a (three times), 4a and 2(1 - e) a with a = c_t(r_h) > 0, so the damping is not small in e, but
the undamped part in B's inner product carries B's conditioning, about 1/e.

**D171 (2026-10-25): RH computed.** 10.79 and `hthresh5.py` T1-T5: [Hin26c] (5.17)'s horizon quantity for box^C, READ at
source with its normalisation (4.28) and the component R+_H+ = {xi_0 > 0} (Definition 4.8), computed at the record's
point in [Hin26a] Lemma 3.3's B. The undamped part, from the operators' definitions, is the B-symmetric part of 2
Gamma_t, spectrum +-(e^(1/2) + e^(-1/2))/r_h: vartheta_0 = 102401/640, not the 1/e the conditioning suggested. With the
damping, vartheta_H+ = -4995.83... at h = 10^-6, and the threshold 1/2 + vartheta_H+ < -100 holds for every h below h_2 =
2.6197... x 10^-5. RH leaves READINGS.tsv; every row it touched keeps RB, so thirty-five rows still take a reading. Of
the record's own roots RP remains.

**D172 (2026-10-25): the sixty-seventh verifier seated.** It read D166-D168 at source: two majors, five minors. M1, that
(1.3.1)'s threshold is not (10.28) unchanged, is answered at source the other way: vartheta_dK+,in by (5.20) contains S's
-(S + S^*), the printed prefactor is -xi/2 (the report read -xi^2), and so D166's own claim that his sum omits Re S was
the error; iplusnorm5.py N6 derives the S part now (9/9, mutants 9/9). M2 accepted and repaired by re-scoping 10.22 (e)'s
row to Theorem 5.2; its second sentence's inputs are 10.21's and carry RB. Minors seated: five placements re-kinded
arithmetic (88/94/38/1), 10.22's stale sentences, the paper's 61, [Hin23e].

**D173 (2026-10-25): RL written out.** 10.80 and `tfnorm5.py` R1-R4 (4/4, mutants 4/4): [Hin26c] Theorem 9.38 and
Corollary 9.39, stated and proved for every n, and Theorem 9.41, written at n = 3, read at source and written out at n =
4 on (xx), (xlvii), (xlviii), (lix) and 10.20-10.21. The proof of (9.117) misprints one intermediate line at every n; the
identity itself holds, with S~ = S-bar for the Minkowskian model. RL leaves the twenty-two rows it touched; each keeps
RB, so thirty-five rows still take a reading. Five roots remain: RB, RU, RC, RI and RP.

**D174 (2026-10-25): RC READ for general n.** 10.81: the calculi behind [Hin26c] Lemmas 3.9, 13.13 and 14.6 are
constructed for every n in [Hin23d] (pp. 22-37, 59, 96-101), read at source; the three lemmas carry no numeral of the
dimension. 10.41 (b), whose one root it was, leaves the readings: thirty-four rows take one. Four roots remain: RB, RU,
RI and RP. D173 re-wrapped five lines that began with a list marker, three of D172's rewrap of (lx) and two of 10.80's.

**D175 (2026-10-25): the sixty-eighth verifier seated.** On D169-D172 (47e3f62): no majors; nine minors. Two semicolons
inside B-MAP.tsv entries made commas (10.15 (a), 10.58 (c)), so either separator counts 214 places and 221 placements;
(5.17)'s prefactor written with his varrho^2 in 10.18, 10.79 and `hthresh5.py`; 10.22 (e)'s r = m named as his inner
bound r_h/2; e named e_C in 10.79; 10.77's counts marked D169's; iplusnorm5.py N5's label narrowed. On the fibre inner
product, 10.79 states the reading that (5.17) asks for one fixed in advance, and `hthresh5.py` T6 (6/6, mutants 6/6)
computes 1/2 + vartheta_H+ = -4995.44, -4877.97 and -2500.47 for B with e' = 10^-5, 1/10 and 3; the verifier's own
construction gave other values in the same direction. Two minors stand as written: the statement counter (Lemma 10.58
sits in section 10.78) and 10.74's 'one reading' for 10.21 (c) and 10.23 (c).

**D176 (2026-10-25): RI written out.** 10.82 and `iotasol5.py` J1-J5 (5/5, mutants 5/5): [Hin26] section 9 --
Propositions 9.2 (both halves), 9.4, 9.9, 9.11, 9.15, 9.22, 9.30 and 9.35, Corollaries 9.12 and 9.18, Lemmas 9.14, 9.21
and 9.26, (9.54)-(9.56) -- read at source and written out at n = 4. The model from -box gives c = (n - 1)/2 for his 1 at
every place it moves a threshold (s < 2 - Re lam, Re lam < 5/2, the I+ weight 3/2 - eps, Re lam < 3/2 for the expansion,
l_scf < 3/2); the conjugation that carries the Fourier side to N_tf is rhat^(lam - 1) at every n, so the injectivity
bound 1 + eps_ind stands; the index 0 half runs on (lx), Proposition 8.6 and Corollary 9.39 at n = 4; the expansions gain
t2 at -2 and t3 at -3; Lemma 9.26's residue has rank 10 on S^3. (9.7) prints rhat^-2 N_tf for the bracket that (9.58)
makes rhat^2 N_tf. RI leaves twelve rows; 10.47 (d)-(e) rest on RB. Three roots remain: RB, RU and RP.

**D177 (2026-10-25): the sixty-ninth verifier seated.** On D173-D175: no majors; nine minors. (3.46)'s norm factor at n
= 4 is |sigma|^(-2 - alpha), the print reversing the sign of n/2 as its density line does ((xviii) named that line;
10.80 and `tfnorm5.py` R3 now say so), harmless, the factor on both sides of the chain; R3's embedding check moved to
ztf in r-hat, where the loss n/2 lives, and its factor check now tests the sign; R4's remainder gains the S term. 10.74
counts 34 rows on a reading. The fibre inner product: the threshold is not inner-product-free -- `hthresh5.py` T6 now
finds 1/2 + vartheta_H+ = +790.43 at e' = 10 and the crossing of -100 at e' = 7.764, B' positive definite throughout --
so 10.79 states the existential reading on Proposition 7.4 alone, Lemma 5.12 cited for the like choice at
vartheta_dK+,out, and drops 'any one'. 10.81 no longer calls [Hin23d] the source of every class [Hin26c] uses (Psi~_3b
comes from the scaled bounded geometry paper, p. 46, not fetched) and names the numerals (d) places; Theorem 2.9 is
p. 27. READINGS.tsv keeps 10.41 (b) with '-' as it keeps the four D169 rows. The paper's `hthresh5.py` bullet reads
6/6. A wrapped LOG line from D163 that began with a list marker is rewrapped.

**D178 (2026-10-25): RP settled.** 10.83, deduced: the six rows that took 10.35 (b)'s second reading use of the zero
energy pole only Hintz's structure -- L~'_b(sigma)^-1 uniformly bounded with sigma d_sigma-regularity (Proposition 10.7,
written out at n = 4 in (xvii)) and the augmentation's explicit columns with sigma^-1 and sigma^-2 -- and at n = 4 those
columns carry no logarithm, the naive entries being of degree -3 inside the target space (10.39). Remark 10.8's sigma log
|sigma| terms do not arise at n = 4; S^(0),(2,0)_0 removes an absent term. RP leaves six rows. Thirty-four rows take a
reading and rest on RB and RU alone; none of the record's own roots remains. Logarithms inside the augmented inverse at n
= 4 are not settled and not used.

**D179 (2026-10-25): the seventieth verifier seated.** On D176-D177: no majors; eight minors. 10.80 (c)'s remainder
carries the S term R4 gained in D177. `tfnorm5.py` R3's embedding check integrated a symbolic power whose condition sympy
returned without the borderline; it now integrates just above and below a = q - n/2 (4/4, mutants 4/4). `hthresh5.py`'s
inner product dependence, unexercised by T6's control, is T7 with its own (7/7, mutants 7/7). `iotasol5.py`: J1's d_t*^2
check is exact, J4 compares the incoming exponent with c - S, J2 checks the ranges of (9.5) and (9.21) and names its n =
4 values as the record's (5/5, mutants 5/5). 10.82: READ from p. 164; (e) names E^C_I,sharp's 2 as 10.59 (c)'s reading.
The marker guard now also refuses a wrapped line that begins with a number and a full stop, and one such line, with four
that began with + or -, is rewrapped. The paper's `hthresh5.py` bullet states that the threshold holds in the inner
product fixed, and its section 8.8 that Hintz's own theorem rests on RB and RU too.

**D180 (2026-10-25): the seventy-first verifier seated.** On D178-D179: no majors; eight minors, every page claim
checked at source where the record holds the page (p. 211's (10.37)-(10.38a) and "used only in section 11.8", p. 212's
(10.41)). 10.83 (a) said section 11 uses two things of the pole; it uses three -- the uniform bound, the explicit
columns, and the coefficients' structure at zf, a value at 0 plus a remainder of positive order, through L~(0)^-1 on
Taylor coefficients, Lemmas 11.21 and 11.33, [Hin26c] Proposition 13.18 and (10.40), all written out at n = 4 in
(xlix), (l), (liii) and (liv) -- and sections 11.3-11.7 invert (10.26)'s L~, not (10.41)'s L~'. 10.83 (c)'s Jensen
clause was wrong: a 1/log |sigma| coefficient does not fit that structure; what excludes it is Proposition 10.6, Lemma
11.21 and Proposition 13.18 at n = 4, now the argument. Proposition 10.7's write-out is (xvii), 10.39 (e); D178 and the
earlier 10.80 (c) and B-MAP 10.39 (e) said (xviii), corrected in place there and in ROUTES 4.101 and LOG D178. 10.83
(d): 10.43 (c) reaches RP through 10.46 (b). D179's marker count was wrong -- one line with a number and a full stop,
four with + or - -- corrected in place; the four numbered lines left (PROOF section 10.21, ROUTES 4.99 and 4.101, LOG
D177) are rewrapped. `iotasol5.py` J2 drops a conjunct true by construction ((9.21)'s end is computed, not checked);
`hthresh5.py` T7's control now moves the e' = 10 check to e' = 3 as well. The paper says what the rows use of the pole,
not its form. No row of READINGS.tsv changes.

**D181 (2026-10-25): RB and RU written out.** 10.84, deduced at proof level from a census of [Hin26c] section 9
read at source in full text (pp. 157-200, every numbered item; bundle notation occurs in it only in Theorem 9.5 and after
(9.81)). RB: six kinds of site use scalarity -- Im P and p_1 become self-adjoint endomorphisms with scalar commutants
(P's principal symbol G Id); each threshold the top or bottom of their spectra, section 5's definitions, an inner product
per radial set; the square roots of positive definite endomorphism symbols are symbols, so b and Garding stand; signs
keep; the defect measure is endomorphism-valued and its trace carries Steps 1-4 with tr(p_z m) at most the top of spec
p_z; the energy estimate takes a connection. RU: symbolic constants are uniform by the openness of strict inequalities
(Remark 7.2's mechanism, the trapped set by [HPS77]); Theorem 9.28's contradiction admits b_j -> b_0; the inverse bounds
are uniform by Lemma 10.59. [Hin26] pp. 119 and 124 assert RU for section 9, so his theorem in 3 + 1 dimensions rests on
it as on RB. READINGS.tsv: no row rests on a reading. Not re-run line by line: the scalar proofs with the substitutions.

**D182 (2026-10-25): the seventy-second verifier seated.** On D180-D181: one major, nine minors; 10.84's
conclusion stands. The major: 10.84 (b) put the trapped set's threshold in an inner product on E_X, but the record's
(10.17 (a)'s B_eta) is Definition 5.8's, on the pullback bundle over phase space, homogeneous of degree 0; in an inner
product on E_X sup_Gamma p_1 need not be small. Hintz's own device carries it to E_X: (5.9)'s elliptic Q, Q P_0 Q^-
having the subprincipal part (5.8) bounds in a fixed inner product. 10.84 (b), (e) and (g) now run Theorem 9.28's
arguments for Q-hat P_h,z Q-hat^- on Q-hat u and return by Q-hat's ellipticity near Gamma, as Proposition 7.10 does in
spacetime, Q fixed at b_0 serving near b_0 by (P3). Minors: the bottom eigenvalue of S + S*, not of 2 (S + S*), lies in
[2 S-bar - eps, 2 S-bar]; [Hin25a] Corollary 9.38 and Theorem 9.44 and Theorem 9.36's energy estimate near r = m take
(f)'s connection current; the delta_Gamma-loss step is uniform with Q_3 fixed at b_0 and the loss delta_Gamma,b0(Im
sigma - 2 eps); Theorem 9.16 (3) comes from (9.59), not Lemma 10.59; Lemma 10.59's second part now states Y Hilbert and
the duality on a dense subspace; the p. 157 "perturb" sentence precedes section 9's heading; T7 of `hthresh5.py` is T7
and T8 (8/8, mutants 8/8), J2 of `iotasol5.py` is J2 and J6 (6/6, mutants 6/6), so each conjunct has its own control;
10.83 (c)'s 1/log |sigma| tends to 0, its remainder not of positive order. The paper's passages that still described the
readings as standing, and section 9's list, are revised with 10.85-10.86 (D183). LOG D181's bundle-notation list omitted
p. 158's sentence and Proposition 9.40; noted, not changed.

**D183 (2026-10-25): section 9 re-run on bundles; RB's census by a second method.** M asked that 10.84's caveat -- that
it placed each change but did not re-run Hintz's scalar proofs with the changes in -- be addressed. 10.86 re-runs each
proof of [Hin26c] section 9 the record uses on E_X in the source's order, (a)-(x): every display with its bundle form,
every standard step taken from a cited source ([Vas13], [Mel94], [Hin25a], [DZ19], [Zwo12], [Dya16], [HV16]) written in
its bundle form, and each proof's uniformity in b, on a frame (F1)-(F8): inner products, the End-valued calculus,
commutators with scalar commutants, square roots and Garding, matrix-valued defect measures, the energy identity with a
connection, sums of squares and matrix indicial families. `bundle5.py` (E1-E6, 6/6, mutants 6/6) computes the frame's
identities exactly. At the trapped set the run is for Q P Q^- with (5.9)'s time-translation-invariant Q, its kernel
localised in t - t' as Q_3's so the family stays holomorphic, which is where the bundle case is more than notation.
10.85: `bundlesweep.py` (W1-W4, 4/4, mutants 4/4) sweeps section 9's full text for every marker of scalarity or bundles,
341 in 38 of its 62 items, proofs and subsections, each placed; it found the energy estimates near r = m and Proposition
9.19, now placed, and the p. 157 sentence's place. The paper's abstract, introduction, section 8.8 and section 9 now say
what the seventy-second verifier asked: the readings are settled, written out or READ, the census is evidenced by two
methods and not proved, and the deductions are written out at proof level, not proofs checked at the level of the
theorem's statement.

**D184 (2026-10-25): the seventy-third verifier seated; the full write-out begun.** M, after D183: "What stays open.
These are still deductions at proof level, read by independent verifiers, not proofs checked at the level of the
theorem's statement. The completeness of each census is evidenced by two methods, not proved. - this needs to be closed,
it needs to be proved". Asked how, M chose "Start the full write-out": the five-dimensional proof written in full,
self-contained, section by section, from [Hin26c] section 9 on, in a new directory `proof5/`, each finished section
proved at n = 4 and leaving the census behind; Theorem 4 stays deduced until the last section is done. The seventy-third
verifier, on D182-D183: one major, nine minors, a note on the source; the conclusion of 10.84-10.86 stands. Major: (r)'s
energy weight had the wrong sign -- e^(-lambda r) with X = nabla r future timelike gives -lambda T[u](X, X) <= 0 in the
direct estimate, nothing absorbing it; the direct estimate takes e^(lambda r), the adjoint e^(-lambda r), and at bounded
sigma |u|^2 comes from a Poincare inequality along r from the support; (e) and (t) follow. Minors: (F6)'s box_nabla :=
-g^(mu nu) nabla nabla, the divergence's signs and curvature term, E5's model scope; (F8) and (u), the adjoint's indicial
family lambda -> N(-lambda-bar)* and its roots -n + 2 + lambda-bar as printed; (m)'s sign and the kernel cut-off stated
as a choice; (n)'s (9.84a) for P' modulo (Im z) h Psi^1_h; (q)'s (Q_3)_h,z; (k)'s attribution; (e) Part (5) at n = 4,
A^(3/2 + S-bar - eps) and rho^(3/2 + S), the n = 3 numbers having been carried; the paper's stale md5, its "exactly" for
bundle5.py's model cases and the timings; bundlesweep.py's exit without `--texts`. The verifier's note on page 169 --
[V^alpha, 2 i sigma rho^2 d_rho] = 2 i alpha_1 sigma rho V^alpha for mixed alpha -- led, on reading Lemma 9.13 for the
write-out, to a sign slip in the source: V^alpha (P-hat_0 u) = P-hat_0 V^alpha u + [V^alpha, P-hat_0] u makes (9.45)'s
diagonal term + 2 i k sigma rho, not - 2 i k sigma rho, and with the true sign the Step 2 claim of Proposition 9.11 --
that the term enters with the sign of -b* b -- fails, the threshold moving by k. The repair: that term is rewritten
through P-hat_0 u = f, so the diagonal is P-hat_0 itself and the rest are of the classes the proof already handles;
(9.44) and Theorem 9.5 (4) stand as stated ((c), (d)).

**D185 (2026-10-25): the full write-out, Part I.A written.** `proof5/PART-I-SPECTRAL.md` proves [Hin26c] Theorem 9.5 at n
= 4 for operators on a trivial bundle of any rank with a fibre inner product, with constants uniform in the operator (its
Theorem 8.1), self-contained from the scattering calculus of [HJS] (arXiv:2604.18956, stated for every n, with bundles
and variable orders), READ at source: a regularised positive commutator lemma iterated in steps of at most 1/4 (section
3), the radial estimates at the horizon, R_in and R_out (section 4), propagation and elliptic estimates (section 5),
Hormander's extendible and supported spaces and the energy estimate at the artificial boundary at every order (section
6), and parts (1)-(6) of the theorem (section 7). Its status is written: not yet verified, so not proved, and Theorem 4
stays deduced. It found five things (its section 9): F1, the sign slip in [Hin26c] (9.45), seated in D184; F2-F3, the n =
3 exponents and the energy weight in 10.86, repaired in D184; F4, four steps the source leaves implicit, filled -- the
cut-off to the characteristic set at R_in and R_out, a defining function in S*X at the horizon, the regularisation and
iteration the source omits (p. 165), and the energy estimate at every order, which the source cites from [Hin25a]; F5, a
harmless misprint on p. 167 (H_(Re G_sigma) q over the boundary is 4 sigma_0 |eta|^2, printed as 2 sigma_0 |eta|^2; only
its sign is used). `proof5/README.md` holds the plan: I.B ([Hin26c] 9.3) next, then I.C (9.4-9.6), II ([Hin26c] 7-8 and
10-13), III ([Hin26]), IV ([Hin26a] 5.2 and 6, [Hin23a] 3), V ([CD03], [HHV21]), VI (that the record's operators satisfy
each part's hypotheses) and VII (the assembly). The seventy-fourth verifier reads Part I.A.

**D186 (2026-10-25): the seventy-fourth verifier seated (Part I.A of the write-out).** It read
`proof5/PART-I-SPECTRAL.md` line by line against [Hin26c] sections 9.1-9.2 and [HJS]: two major findings, seven minor,
nits; F1-F5 confirmed (it recomputed [V^alpha, rho V_1] = alpha_1 rho V^alpha in sympy for seven words), every other step
checked sound. Major 1: Lemma 3.1 asked for <F_eps v, v> >= -C |v|^2 on H^(s - kappa) and claimed C_eps in Psi^(2s - 2
kappa), false where the absorbing term has top order (sigma_1 Re_h T at R_in, -iota sum W*W at R_out, Proposition 5.2
(b)); the identity is now proved for Schwartz w only, applied to w_t = T_t v, and every term but F's passes to the limit,
so F_eps is never applied to u -- the source's (9.39) and (9.50) take the same formal step (F6). Major 2: [HJS] p. 77
takes the differential order constant, and Part I.A allowed a variable regularity order; every proof uses only s = s_c,
so Theorem 7.2 is now stated for constant s (Remark 1.1), and Part I.B's calculus, with variable orders in all three
senses, supplies the elliptic estimate at variable s should a later part need it. Minors: Lemma 4.1's extension q_ext = q
o pi with dq_ext = 0 on the radial set; Proposition 5.2's square root through Q_0 + lambda, not Lemma 2.2; Theorem 7.2
(6)'s holomorphy by Cauchy's formula from a Cauchy difference quotient in a weaker space, and its C^j step at b-regular
levels; Lemma 3.2's K_E as a finite union over the steps; Proposition 4.2's positivity from an epsilon-free lower bound;
the citation of [HJS] Proposition 4.1 replaced by a one-line proof. Nits: orders in Step 1, step (c) through E_eps(Id -
Phi), Phi_J microlocally the identity, Lemma 2.1 (c) for operators of scalar principal symbol, the cut-off in Lemma 6.1,
infinite-order vanishing in Proposition 6.4, the h-pairing in Green's formula, (9.56) for (9.57), sigma-dependence of B
and G in Propositions 4.6 and 4.9, flow boxes rebuilt for each b in section 8, the letter N. No statement of Theorem 7.2
changed but the restriction to constant s. Part I.A is labelled proved once a reader has checked these repairs.

**D187 (2026-10-25): the seventy-fifth verifier seated (the D186 repairs).** It read every D186 repair in
`proof5/PART-I-SPECTRAL.md` against the findings it answers and confirmed each: Lemma 3.1 now paired only with Schwartz
approximants w_t = T_t v, Theorem 7.2 at constant s, Lemma 4.1's extension, Proposition 5.2's square root through Q_0 +
lambda, Theorem 7.2 (6) by Cauchy's formula, Lemma 3.2's finite union, Proposition 4.2's epsilon-free bound. Two minor
findings, both in the variant of Remark 3.3 that Proposition 5.2 (ii) uses. Minor 1: the main term was passed to the
limit t -> 0 without a reason for the bound to survive; it survives because the sequence is bounded in the target space,
so a subsequence converges weakly and the norm is weakly lower semicontinuous. Minor 2: Step 1 bounded A_eps P w_t
through [A_eps, T_t], which no lemma bounds uniformly in t; it now splits A_eps P w_t = A_eps T_t Phi P u + A_eps T_t [P,
Phi] u + A_eps [P, T_t] v and bounds each term directly, the last by Lemma 2.1 (c). Six nits: (H4) states r_e > r_h;
Remark 1.1 defines r_Gamma > r_e and makes Part I.B a forward reference; Lemma 4.1's Taylor bound with M >= max(C'/(2
b_0), 2 C_2); Proposition 4.6's Q^(0) with r_0 and z_eps := rho^(-1/2) Q~^(-1/2) in S^(-inf, 1/2); Propositions 4.6 and
4.9 with their lower bounds epsilon-free; Proposition 5.2 and section 7.1 (E) with E elliptic on K_E^*. No statement
changed. The two repairs are read by the next verifier, with Part I.B.

**D188 (2026-10-25): Part I.B of the write-out written ([Hin26c] Theorem 9.16 at n = 4 on bundles, uniformly in the
operator).** `proof5/PART-I-B-HIGHENERGY.md`, ten sections. (1) The setting: (H6) the Lorentzian structure, (H7) normally
hyperbolic trapping on bundles, (H8) the global dynamics; the trapping thresholds gamma_+- defined as the exact
thresholds sup_Gamma lambda_max(p_1 - eta q) = 0, resp. nu_min/2, with gamma_- < 0 assumed. (2) The semiclassical
scattering calculus with matrix-valued symbols and variable orders, proved from Fourier analysis and Schur's test, as no
text of it could be READ. (3) One positive commutator scheme, estimates proved for Schwartz functions and extended by
density. (4) Elliptic and propagation estimates, with flow boxes depending on z and the difference H_z - H_(Re z)
absorbed by the term lambda Q. (5) One radial lemma for the horizon, R_in and R_out; at R_out the large imaginary part of
z^(-1) P is W* M W - g_00, non-negative exactly; b-regularity there through the corrected commutator system of I.A Lemma
4.8, read semiclassically. (6) The trapped set: a lossless estimate, matrix-valued defect measures (through tr and
lambda_max), the loss-one estimate after [Dya16], an entire complex absorption Q(conj sigma)* Q(sigma) of exact sign, a
three lines lemma with proof, and the precise loss after [HV16]. (7) The energy estimate at the artificial boundary for
every Im z >= 0, through the weight e^(lambda r). (8) Theorem 1.3 (1)-(5) assembled; (9) uniformity; (10) findings.
Findings: (F1) [Hin26c] Theorem 9.28 says B elliptic 'at dR_+' for 'at Gamma'; (F2) inf for sup in the proof of (9.83);
(F3) the range -beta <= h^(-1) Im z in the loss-one proof against Im(h^(-1) z) >= beta in the theorem; (F4) (9.80)
divides by min q, which justifies the interpolation's lower line (Im sigma < 0) only when q is constant on Gamma; (F5)
Theorem 9.16 (1) at Im z = 0 needs gamma_- < 0, which [Hin26c] notes holds in its applications and which is now part of
(H7); (F6) (9.77) carries (9.45)'s diagonal sign slip again, avoided by moving the term to the right side (Lemma 5.6);
(F7) the printed norm after (3.35) has <x>^(-r) for <x>^r; (F8)-(F9) the changes of statement (constant s, monotonicity
on neighbourhoods, exact thresholds) and of method. Nothing is labelled proved: the next verifier reads Part I.B, with
the two D187 repairs of Part I.A.

**D189 (2026-10-25): the seventy-sixth verifier seated on Part I.B; Part I.A proved.** The seventy-sixth verifier read
`proof5/PART-I-B-HIGHENERGY.md` line by line, with the two D187 repairs of Part I.A. Part I.A: both repairs correct (the
variant of Remark 3.3 by weak lower semicontinuity; Lemma 3.1 Step 1 split into three terms), so Part I.A is labelled
proved. Part I.B: the architecture sound, every computation recomputed correct (sympy for I.A (4.4), the radial
thresholds for P and P*, Lemma 1.1, (5.7), Lemma 5.4, the cut-off of Lemma 4.3), (F1)-(F9) correct. One major finding,
nine minor, nits; all seated in place. (M1) Proposition 7.2: Corollary 4.6 leaves h^N ||GW||_(H^s) on a set larger than
the left side controls, and W was known only in L^2; now W in H^s at each h by I.A Proposition 6.4 (iii) and uniqueness,
and Corollary 4.6' (new) iterates Lemma 3.3 lowering all orders, leaving ||W||_(L^2). (m1) (H8) used the local sets
Gamma_(u/s), which no flow satisfies; now the global trapped sets, with a no-return clause (H8) (b) that keeps section
8.2 acyclic. (m2) Theorem 6.8 (ii): the auxiliary absorption -i Q~ had the wrong sign for z_0 = -1; now -i z_0 W~* W~, W~
scalar. (m3) section 8.1: points over r >= b'_2, operators over r > b'_1, (1 - chi) u bounded. (m4) Theorem 1.3 (5) with
h as in (3). (m5) Lemma 6.2 (a): B = G* Q G + R with Theorem 2.7, the factor |g|^(-2) restored. (m6) section 9: every
operator of the contradiction arguments built from b_j's data. (m7) Proposition 6.1: nu' independent of U by ellipticity;
M in [M_0, 2M_0]. (m8) Theorem 2.4: omega := sum (sup o + sup o' - inf (o + o')). (m9) Proposition 6.4 Steps 2-4 at
delta_1 with Gamma(delta_1) in Ell(B), a_0, psi >= 0. Nits: Lemma 6.9 needs varpi not in K; Lemma 5.1's iteration
parameter 2 4^(-j) delta; the signs in Propositions 5.2 and 5.5; typos in section 2.2 and (2.5); (F7)-(F8) for (F3)-(F4);
the 'two changes' sentence; section 4.1; section 8.4 cites I.A Theorem 7.2 (2) for part (2); a notation paragraph (h,
lambda, H_(z_0)); Lemma 1.1 (e) at every real z by homogeneity; Lemma 4.3's product image left as it is. A new source
finding (F10): [Hin26c] Theorem 9.28 (2) states the adjoint estimate for z in 1 + i[-h beta, nu], which for beta < 0
misses the real axis that (9.59) needs; Part I.B's range z_0 + i[h beta, nu'] is the correct one. Part I.B's repairs are
read by the next verifier, with Part I.C.

**D190 (2026-10-25): Part I.C of the write-out written ([Hin26c] sections 9.4-9.6 at n = 4 on bundles, uniformly in the
operator).** `proof5/PART-I-C-LOWENERGY.md`: Theorem 3.1 = [Hin26c] Theorem 9.36 (the zero energy operator, Fredholm on
b-spaces of weight alpha + 2); Theorem 4.3 = Theorem 9.38 (the tf normal operator on the sc-b spaces of tf); Definition
5.1 (tf-admissibility on the Fredholm spaces, implied by the source's Definition 5.10 given its (9.115), which is neither
proved nor used); Corollary 5.2 = Corollary 9.39; Proposition 5.3 = Proposition 9.40 (asymptotically Minkowski, weights
(0, 2), Bessel order l + 1, DLMF READ); Theorem 6.4 = Theorem 9.41 with Remark 9.42 (uniform low-energy estimates on the
glued norm of Definition 6.1, from the two model estimates; an adjoint estimate added); Corollary 6.6 = Corollary 9.43;
Theorem 7.1 (uniformity in b; (G), (Z) and (TF) are open). Seven findings (section 8): (F1) the Mellin line of Lemma 3.11
and the line in the proof of (3.47) both carry a reversed sign, and the two cancel; (F2) the power |sigma|^(3/2 - l) in
(3.46) is |sigma|^(-3/2 - l), and it cancels in the proof of 9.41; (F3) the adjoint weight in (9.107) is -alpha, not
-alpha - 2; (F4) the proof of (9.117) drops one cross term, and the conclusion holds; (F5) the condition |e^(i theta) +-
1| <= 1/2 in Theorem 9.38 (1) has the wrong sign; (F6) the proof of Corollary 9.43 infers the invertibility of the
augmented operator from injectivity alone, closed by Theorem 6.4 (2)-(3); (F7) slips of the pen in the proof of 9.41 and
in 9.38 (3). Weaker than the source (Remark 6.7): the smallness c_k may depend on k, the other weights are taken one at a
time, and (9.120) is proved for the plain operator only. The gap hypothesis is labelled (G), as (H6)-(H8) are Part I.B's.
Next: the seventy-seventh verifier reads Part I.C, with the D189 repairs of Part I.B.

**D191 (2026-10-25): the seventy-seventh verifier on Part I.C and on the D189 repairs of Part I.B, seated.** Part I.C:
no major finding. One statement gap: Theorem 4.3 (4) (higher b-regularity at the transition face) was not stated uniform
in theta, while Corollary 5.2 (b) at k >= 1 and Theorem 6.4 (1) use that uniformity; now stated, with the proof noting
that its steps depend on theta only through the constants of (1)-(2). Nine minor findings, seated: the Mellin transform
is defined only for e^(c0 t) v in L^2, so Lemma 2.6 at negative orders is proved on C_c^infty and extended by density;
the charts of Lemma 6.2 (a) are dilations at both ends, not related by an inversion; the absorption in the adjoint
estimate of Theorem 6.4 (2) needed v in H^(2-s) near tf, which ellipticity at fibre infinity gives; Lemma 2.5's proof
reworded so that no commutator with the cut-off arises; Lemma 5.4 stated for theta in [0, pi), the functions at theta =
pi being those of theta = 0; the kernel coefficients in Proposition 5.3 renamed a_j, apart from Lemma 5.4's constants
c_j; (K2)'s uniformity cited to the proof of I.A Proposition 5.1; a draft fragment deleted from section 4.1; and one
clause in Part I.B, Proposition 6.4, Step 2, choosing delta_1 with Gamma(delta_1) inside Ell_h(B_1) as well. Nits seated
(a split reference, integer N in Lemma 2.6, Lemma 2.7 qualitative). The verifier confirmed (F1)-(F7), recomputing (F4)
with sympy and the conjugation of the tf operator at n = 3, 4, 5, and confirmed each of the thirteen D189 repairs of
Part I.B. Parts I.B and I.C are verified; each is labelled proved once its D191 repairs are read, by the reader of Part
II.A. Part II.A is being written: [Hin26c] sections 2-3 at n = 4, with the scaled bounded geometry calculus of [SBG]
READ; its k = 0 elliptic and real principal type estimates with coefficients of finite regularity and variable orders,
which the source calls standard and no text here states, are set apart as Part II.A' (to be written).

**D192 (2026-10-25): Part II.A of the write-out written ([Hin26c] sections 2-3 at n = 4).** `proof5/PART-II-A-SETUP.md`:
the compactifications and the b-, 3b-, eb- and e3b-structures with the commutator lemmas (Lemmas 2.2-2.11 = [Hin26c]
Lemmas 2.11-2.20); the scaled bounded geometry calculus READ in [SBG] as (S1)-(S11); the e3b-calculus on unit cells with
S^3 charts; Lemmas 5.1-5.3 (Fourier near K+, the norms of Part I.C) and 6.1-6.2 (Mellin at iota+, line Im sigma =
alpha_+ + 5/2, 0,b weights (2(alpha_I + 2), alpha_K - alpha_+ - 2)); Lemma 7.1, Proposition 7.4 (supported and
extendible spaces); Definitions 8.1, 8.3, Lemmas 8.2-8.8 (finite regularity, a microlocal parametrix to finite order,
multiplication and pseudolocality proved by the closed graph theorem and mollification in the secondary charts, Lemma
3.21, Lemma 3.22 at n = 4 with x_I^8 rho_+^5 rho_K = 1/(t_* r^4) exactly on Omega, (3.72) with alpha + 2); Propositions
9.1-9.2 (b-regularity), Lemma 9.3 (commutator identities, re-proved), Lemma 9.5 (the product estimate by Sobolev
embedding and interpolation in place of Moser, three derivatives dearer), Proposition 9.6 (tame multiplication),
Corollary 9.7, Propositions 9.8-9.9 (tame elliptic and propagation estimates). Findings (section 10): (G1) Lemma 2.11's
weighted class; (G2) the Mellin line of Lemma 3.14, the same reversal as I.C (F1); (G3) the tame estimates (3.84)-(3.85)
use an infimum norm their proofs do not support, now stated per representation; (G4) slips in section 3.4, among them
s-m printed for s-m+1 in (3.85); (G5) [Hin26c] Propositions 3.23-3.24 at k = 0, cited by the source as standard, are not
stated in any text READ here for finite regularity and variable orders ([SBG] has no propagation, [HJS] constant
differential orders, arXiv:1311.6859 constant orders), so they are standing inputs (L3)-(L4), to be proved in Part
II.A'. Next: the seventy-eighth verifier reads Part II.A, with the D191 repairs of Parts I.B and I.C.

**D193 (2026-10-25): Part II.A' of the write-out written; the standing inputs (L3)-(L4) of Part II.A proved.**
`proof5/PART-II-A2-STANDARD.md`: [Hin26c] Propositions 3.23-3.24 at k = 0 on e3b-spaces, for coefficients of finite
regularity, variable orders and constants locally uniform in the operator. Section 2: the calculus of finite regularity;
every operation of the smooth calculus is bounded by finitely many seminorms (Banach-Steinhaus on Fréchet symbol spaces)
and passes to finite regularity by the closed graph theorem, mollification in the charts of the secondary structure and
weak lower semicontinuity (Proposition 2.4 (a)-(f); the regulariser, square roots, a supremum bound). Section 3: Theorem
3.1 = (L3), by a parametrix of finite regularity and a half-step iteration. Sections 4-5: the positive commutator lemma
and its iteration; the exact Hamilton field of the operator of finite regularity, flow-box coordinates of regularity
d_0 - 1, and a commutant whose every positivity is an exact square, so no sharp Gårding inequality is used; the imaginary
part is absorbed by the large constant M; Theorem 5.4 = (L4). Findings (section 6): (G6) the source's hypothesis H s <= 0
near WF'(B) cap Char(L) within Char(L) does not suffice, and (L4) asks it on a neighbourhood of the backward segments;
(G7) classical principal symbols for P_m. Next: seat the seventy-eighth verifier on Part II.A (D194), then the
seventy-ninth verifier on Part II.A'.

**D194 (2026-10-25): the seventy-eighth verifier on Part II.A and the D191 repairs, seated; Parts I.B and I.C proved.**
It confirmed all ten D191 repairs of Parts I.C and I.B, so both parts are proved; the notation of I.C Proposition 5.3
(iii) was aligned with (ii), as it asked. On Part II.A, two major findings. M1: (L4) as the source states it is false, by
L = D_t in one unit cell with an order rising along the backward curve away from WF'(B); it is the gap II.A' records as
(G6), found independently, and (L4) and Propositions 9.2 and 9.9 now ask H s <= 0 on a neighbourhood of the backward
segments. M2: the proof of Proposition 9.9 chose G_3 near WF'(B), impossible as WF'(G_3) contains the segments; its
operators are now chosen by the openness statement (O) of section 9, applied twice. Seven minor: d_0 chosen before the
finite set P in (L3)-(L4), and systems stated; the operators localized near the diagonal ([SBG] Definition 3.34 makes it
optional, Remark 3.48); the variable-order Plancherel theorem READ in [SBG] (4.24a-b), pp. 73-74, into (S9); a false
commutator inclusion in the source's proof of its Lemma 2.11, replaced by an argument; the uniqueness of integral curves
at the boundary faces and the continuity of the flow (II.A' Lemma 5.1 (c)), with chi supported away from I^0 cup K^-,
where the coefficients need not vanish; the threshold of Lemma 8.5 (b); parametrices to finite order in Lemmas 4.1 and
7.1. Nits: the angular term of (2.27), the coefficients in Lemma 2.5, the multiplier -i sigma in Lemma 6.2, section 10's
silent repairs, the constant of Proposition 9.8, the page of (S10). II.A' aligned: the quantifiers, Lemma 5.1 (a) and
(c), the statement and uniformity of Theorem 5.4, (G6)-(G7). Next: the seventy-ninth verifier reads Part II.A' and the
D194 repairs.

**D195 (2026-10-25): the seventy-ninth verifier on Part II.A' and the D194 repairs, seated; Part I.A returned to
verified.** It confirmed every D194 repair of Part II.A (M1 with (L4) and the openness statement (O), M2, m1-m7, the
nits) and the I.C rename, and confirmed (G6)-(G7) at source. On Part II.A', one major finding: the class of symbols of
finite regularity was copied too narrowly from [SBG] Definition 4.6 (bounded derivatives in place of the intersection
over delta of the (1 - delta, delta) classes), and the second part of the square-root lemma was false in it (for Q = c +
x^2 L the second derivative of Q^(1/2) at 0 is L/sqrt(c)); so z_eps and the parametrix of Lemma 4.2 were used as
operators of exact order without proof. Repaired: Definition 1.3 counts the logarithmic factors, C^(M)_nu with
derivatives of order j bounded by <log rho_inf>^(nu j), inside [SBG]'s class, whose operators act without loss; Lemma 2.2
(mollification) and Proposition 2.4 carry the index; Lemma 2.5 is restated and proved by the resolvent integrals Q^(-1/2)
= pi^(-1) int s^(-1/2) (s + Q)^(-1) ds and its companion for Q^(1/2), with index nu + 1, and the counterexample shows the
index cannot be kept; Lemma 2.6 loses delta; z_eps has index 1 and exact order, and the parametrix of Lemma 4.2 exact
order. Seven minor: (4.1) holds only for a self-adjoint commutant, now C := i(L* A*A - A*A L); the cut-offs chi_s, chi_e
were not 1 on [0, T] with psi even, now one-sided; the pairing hypothesis on H^K' in place of H^infty; Lemma 4.2's nested
sets with closures inside the ellipticity sets, and J > 4 tau; smooth B_alpha in the patching of Theorem 5.4; the
injectivity of the perturbed flow box, by the slice argument made uniform; the convergence of the outer factors in
Proposition 2.4. Nits: two indices in Theorem 3.1, the constant of the positivity, the operator Lie algebra of rho B
([SBG] Proposition 3.3), the density of the adjoint, Proposition 2.4 (e) for r factors, Op(1) = I, and the wording of
(S8) in Part II.A. The cut-off slip is also in Part I.A (Proposition 5.2), repaired the same way, and the
self-adjointness of its commutant, which (3.4) needs, is now stated there; Part I.A returns from proved to verified until
the eightieth verifier reads the repair. Next: the eightieth verifier on the D195 repairs; Part II.B.

**D196 (2026-10-25): the eightieth verifier on the D195 repairs, seated; Part II.B written.** It confirmed every D195
repair: the class C^(M)_nu of Definition 1.3 inside [SBG] Definition 4.6, whose operators act without loss; Lemma 2.5 by
the resolvent integrals, with index nu + 1, and its sharpness; the exact orders of z_eps and of the parametrix of Lemma
4.2; the seven minor repairs; the one-sided cut-offs of Part I.A Proposition 5.2. No major finding. Two minor: g_j in
Lemma 4.2 must be supported in U'_j cap U_(j-1), with the closure of U_j inside it; the number M of seminorms in
Proposition 2.4 is taken at the orders raised by 2 delta. Six nits: the source's 'Theorem 3.44 remains valid' is read as
its composition calculus, Theorem 3.51 (a READ decision, stated in Part II.A' section 1.1 and in (S8)); Definition 1.3
names its coordinates (x, omega, tau = log|zeta|); the counterexample of Lemma 2.5 for every nu; chi_inf supported in
{rho_inf < 1}; Lemma 2.6 applied with delta/2; and, pre-existing in Part I.A, the commutant of Proposition 4.9 stated to
be h-symmetrised, as Lemma 3.1 (i) requires. All seated. Part II.B written (PART-II-B-DYNAMICS.md): [Hin26c] section 4 at
n = 4, with the Kerr computations replaced by (K1) (Minkowski to order r^-2 in the frame dt_*, dx), (K2) = (H1)-(H8),
(K3) (r-normal hyperbolicity of the trapped set) and (K4); the map Phi_z0 identifies I.B's semiclassical phase space with
the 3b-cosphere bundle over K+ where z0 sigma >= 0; closed forms over iota+ and near I+; Propositions 6.1, 8.1, 8.2.
Findings (B1)-(B4), slips of the source: 'increasing' for decreasing in the proof of Lemma 4.6 (2); the conic extension
xi_3b = 2 sigma_3b and the field 2r d_t* - r d_r in Lemma 4.6 (4); -4 for -2 in (4.18); a gap in the proof of Lemma 4.20,
not used. (B5) the rate r^-2, (B6) (4.67) consistent with the corrected (2.27), (B7) the changes of statement. Next: the
eighty-first verifier on Part II.B and the D196 repairs; Part II.C.

**D197 (2026-10-25): the eighty-first verifier on Part II.B and the D196 repairs, seated; Parts I.A, II.A and II.A'
proved.** It read Part II.B line by line and recomputed the Minkowski 3b-symbol (3.2), H_{G_3b} from II.A (2.1), all six
lines of (3.4), the error class rho_+^2 V_b, both linearisations, the closed forms of Lemma 3.2 (logistic xi-hat,
homogeneous solution 1/cosh 2s, particular solution -e^{-2s}/cosh 2s), Lemma 3.3 (1)-(3), the map Phi_z0 and (Phi_z0)_*
H_z0 = (<x>/r) rho-tilde_inf H_{G_3b}, Lemma 4.2, Lemma 5.2 (d), the eb-symbol (7.1) with its angular coefficient 1,
(7.2), (7.4), Lemma 7.2, the 3b-eb conversion of Lemma 7.3, and Propositions 6.1, 8.1, 8.2 against (H3), (H4), (H7),
(H8), (Gamma.4) and the source's (4.72). It confirmed (B1)-(B4) at source (pp. 82-83, 91-93). One minor finding: the
statement of Lemma 3.3 (4) printed the source's r d_t* - 2r d_r, which the proof corrects to 2r d_t* - r d_r. Four nits:
the Leibniz rule cited as Lemma 2.1; dr is future timelike inside the horizon, not past; 'within Sigma' for the
characteristic sets of r d_r and 2r d_t* - r d_r; the two meanings of rho_K and of rho_+ declared. All seated. It
confirmed all nine D196 repairs (Lemma 4.2's supports, Proposition 2.4's M, the sharpness example for every nu,
Definition 1.3's coordinates, chi_inf, Lemma 2.6 with delta/2, the Theorem 3.51 READ decision in II.A' section 1.1 and in
(S8), and Part I.A Proposition 4.9's h-symmetrised commutant); one nit, f' compactly supported in the sharpness example,
seated. Status: Parts I.A, I.B, I.C, II.A and II.A' proved; Part II.B verified. Next: Part II.C ([Hin26c] sections 5-6),
in writing.

**D198 (2026-10-25): Part II.C written ([Hin26c] section 5 and section 6 but 6.3, at n = 4).**
`proof5/PART-II-C-OPERATORS.md`. Section 1: stationary wave-type operators (Definition 1.1, (5.1a) with 3/2); Lemma 1.2,
the stationary wave-type operators are the stationary operators whose spectral families satisfy (H1), (H2), (H6); Lemma
1.3, tensor wave operators in the coordinate frame of (t_*, x) have S = 0 and spectral difference in rho^4 Diff^2_b (the
source: S in rho C^inf, rho^3, from Kerr's rate); Lemma 1.4 = Lemma 5.7 with the normal form -(x_I d_xI - 3 - 2S)(x_I
d_xI - 2 rho_+ d_rho+) + 2 x_I^2 Delta at scri+. Section 2: trapping admissibility from I.B's (Gamma.4); tf-admissibility
from I.C Definition 5.1; Definition 2.4 the admissible orders; Lemma 2.5 ([Hin23c] Proposition B.1, Jordan scaling and a
partition of unity); Lemma 2.6 = Lemma 5.12, the symmetry of -2 d_t* rho(rho d_rho - c) for rho^-5 d rho forcing c = 3/2,
theta_out = 2 inf lambda_min((S+S*)/2) and theta_in^3b = theta_in of I.A; Definition 2.7, aleph-admissibility with
tf-weight alpha_sf + 2. Section 3: Definition 3.1; Lemma 3.2 = Lemma 5.16, the time function, with an explicit gluing (a
smooth minimum in log F and a smooth maximum in r, whose differentials are convex combinations); Definition 3.3 and Lemma
3.4 ((5.27) with exponents 3 + 2 mu); Lemma 3.7. Section 4: Lemma 4.1, the perturbed field differs by a b-vector field in
eps w C^(d0-1) V_b; Proposition 4.2 = Proposition 6.1, including the backward half. Section 5: Proposition 5.1 =
Proposition 6.4 by the construction of [Hin23c] Appendix C written out (Lemmas 5.3-5.5; chi_I near scri+, chi_iota near
iota+ with f_T = rho^-1(1 - xi-hat), for which H-bar f_T = 2 rho^-1 exactly; the gluing by psi_0(x_I)); the time
localisation chi_t of [Hin23c] is not needed, the error near scri+ carrying x_I^(2 l_I). Findings (C0)-(C8); (C1)-(C3)
are slips of the source. Next: the eighty-second verifier on Part II.C; Part II.C' (Proposition 6.3, a self-contained
persistence theorem for the stable and unstable hypersurfaces of a decaying non-autonomous perturbation).

**D199 (2026-10-25): Part II.C' written ([Hin26c] Proposition 6.3 at n = 4).** `proof5/PART-II-C2-TRAPPING.md`. Section
1: Theorem 1.1, a quantitative persistence theorem: a flow V_0 on [T_0, inf) x O with a compact invariant manifold Gamma
cut out by phi_u = phi_s = 0, with exact normal equations V_0 phi_u = -nu_u phi_u, V_0 phi_s = nu_s phi_s (nu_u, nu_s >=
nu > 0) and tangential growth C_eps e^(eps |tau|), perturbed by V-tilde with |V-tilde|_(C^k) <= eps t^(-l) on unit
windows, has hypersurfaces W^u = {phi_u + psi_u = 0}, W^s = {phi_s + psi_s = 0} tangent to d_t + V_0 + V-tilde, with
psi_u in C^k, psi_s in C^(k-1), both O(eps t^(-l)) with their derivatives. Section 2: the proof by the graph transform.
Coordinates (y, a, b) = (pi, phi_u, phi_s); time-T maps with exact multipliers m^u <= e^(-nu tau), m^s >= e^(nu tau); eps
= nu/(2k) and T with e^(-nu T)(2 Lambda_T)^k (1 + 2T)^l <= 1/4; each transform a one-dimensional shooting problem; the
stable graph by a contraction in a weighted sup norm and Arzela-Ascoli (C^(k-1)), the unstable by forward iteration from
alpha_0 = 0 (C^k). Section 3: Lemma 3.1, the hypotheses from Part I's (Gamma.1)-(Gamma.3) and (K3), the independence of
the restricted differentials by Poisson brackets; Lemma 3.2, the projected field; Lemma 3.3, the characteristic set
graphed over the stationary one; Proposition 3.4 = Proposition 6.3 with phi-tilde^u in C^(d0-1), phi-tilde^s in C^(d0-2),
d0 >= 3, near the trapped set. Findings (C'1)-(C'3): [Hin21] Theorem 2.6 is replaced, not used; the stable hypersurface
loses a derivative; the source's R^5 is R^7 at n = 4. Next: the eighty-third verifier on Part II.C' once the
eighty-second has reported; Part II.D ([Hin26c] section 7).

**D200 (2026-10-25): the eighty-second verifier seated; Part II.C verified.** The verifier read Part II.C in full against
the cited parts and the source pp. 100-114, re-derived every computation by hand, and confirmed (C1)-(C3) at source (p.
107, Definition 5.11 (1) on p. 104, (6.5) on p. 111). No major finding. M1: the proof of Lemma 1.3 printed g-bar =
-dt_*^2 - 2 omega_i dt_* dx^i + delta_ij dx^i dx^j, while the correct last coefficient is delta_ij - omega_i omega_j
(from dt = dt_* + omega_i dx^i); the argument for omega^mu Gamma-bar_{kappa mu nu} = 0 used the wrong form. The claim
holds: omega^mu g-bar_{kappa mu} = -delta_{kappa 0} is constant, so the two derivative terms are -T_{kappa nu} and -T_{nu
kappa} with T_{kappa nu} = (d_nu omega^mu) g-bar_{kappa mu} = r^-1 (delta - omega omega) symmetric, and they cancel; the
first term vanishes by homogeneity. Repaired. Nits: N1 the smoothed minimum F of Lemma 3.2 satisfies e^(-kappa/2)
min(F_1,F_2) <= F <= min(F_1,F_2) (not 'between F_1 and F_2'), and (b) follows from min >= C'(1+C/2) on the transition;
N2 the cut-offs of section 5.2 take values in [0,1]; N3 Lemma 4.1 (a) at d_0 = 1 over Omega; N4 epsilon_I^2 < 1/10
recorded among the constraints; N5 Lemma 5.5 (c) by H-bar f_W = 2(2 - xi)xi >= delta/2; N6 Proposition 4.2's backward
half says why the curve cannot leave through {r = r_0}; N7 (K1)'s {r > R} costs nothing on the compact annulus. All
seated. The verifier accepted Lemma 3.7 and the closure in Lemma 4.1 (b) at the level of the write-up and did not compare
[Hin23c] Appendix C, checking section 5.2 on its own terms. Status: Parts I.A-I.C, II.A, II.A' proved; II.B and II.C
verified; II.C' written. Next: the eighty-third verifier on Part II.C' and the D200 repairs; Part II.D ([Hin26c] section
7.1), in writing.

**D201 (2026-10-25): the eighty-third verifier seated; Part II.C' verified.** The verifier read Part II.C' in full and
the D200 repairs to Part II.C, re-derived every step by hand, and confirmed (C'1)-(C'3) at source ([Hin26c] pp. 110-113;
[Hin21] section 2.4, (I.3), footnote 8, Theorem 2.6). No major finding. Minor: (1) Lemma 2.1: with Lip beta <= theta_0 =
(4C_T)^-1 the term Lip beta |d_b(Phi_y,Phi_a)| is 1/4, not O(delta), as d_b f_tau is only bounded by C_T; now theta_0 :=
delta, h' >= e^(nu tau)(1 - 3 C_T delta), and the factor (1 - 2C_T delta)^-1 becomes (1 - 3C_T delta)^-1 throughout; (2)
(S3) needs |beta| <= M_0 eps rho as well (used for the pure w-derivatives of Phi_b); (3) W-hat_0 t_* = q_1 exactly, since
z.d_z G_1 = 2G_1 + q_1, so V^0 = d_t* + H_G1/q_1; (4) the citation for the frame d_t*, d_x near (K+)^o; (5) epsilon_0
small also for M'_0, M'_1 of the unstable hypersurface. Nits: the derivative formula in (S3) (sign of the beta term, the
i = 1 case, orders <= i of Phi), C_at defined as the distortion of linear maps between charts, tau-derivatives in (T2),
the backward window factor counted once, q_1 >= beta_0 on O_0, relative compactness of Y, T_0 = 1 on Omega_*, footnote 8
of [Hin21] quoted verbatim. On the D200 repairs to Part II.C all correct; one nit, C'(1 + C/2) <= 1/2 (as C^l <= 2 + C),
stated. All seated. The verifier did not check [HPS77]'s numbering of definitions. Status: Parts I.A-I.C, II.A, II.A'
proved; II.B, II.C and II.C' verified. Next: Part II.D ([Hin26c] section 7.1), in writing (D202).

**D202 (2026-10-25): Part II.D written.** `proof5/PART-II-D-REGULARITY.md`, [Hin26c] section 7.1 at n = 4 (pp. 114-127):
Theorem 1.2, the source's Proposition 7.1, with Pu in H^s, one derivative lost at the trapped set. Section 2: Lemma 2.1
(the term JL), 2.2 (iteration), 2.3 (symbol identity to commutator inequality), 2.4-2.5 (norms through symbols; they
replace a Garding lemma with margin and its corollary). Section 3: the horizon, the two radial sets over dK+, Lemma 3.4
((7.22) at n = 4), the two radial sets at I+. Section 4: Lemma 4.1 makes the hypersurfaces of Part II.C' defining
functions, H phi^u = -w_u phi^u + r_u rho^2 G and H phi^s = w_s phi^s + r_s rho^2 G, by Hadamard's lemma; Proposition 4.2
([Hin26c] 7.10) by a damped equation for Phi_u u (no threshold), a commutator with Phi_u that bounds u near {phi^s = 0}
by sqrt(delta), a propagation estimate with the weight |phi^s|^(-beta), beta < 1/2, and their combination, which closes
as delta^(1/2 - beta) -> 0; one regulariser, kappa = 2, half steps in the order. Section 5: the assembly in six steps,
finite times controlled away from dR_I+,out, which Step 6 controls at once with t_+ = infinity. Section 6: findings
(D1)-(D8), among them three faults of the source's Proposition 7.9 (reversed time cut-offs, statement (4), the sign of H
t_* off the characteristic set for finite t_+) and two factor-2 slips. The draft's (1.4) had Pu in H^(s-1); the source's
(7.5) has H^s, and so does Theorem 1.2. Not yet read by a verifier. Next: the eighty-fourth verifier on Part II.D; then
Part II.D' ([Hin26c] section 7.2).

**D203 (2026-10-25): Part II.D' written.** `proof5/PART-II-D2-BREGULARITY.md`, [Hin26c] section 7.2 at n = 4 (pp.
127-141): Theorem 1.1, the source's Proposition 7.11, the global estimate with k degrees of b-regularity, and its tame
version. Section 2: the commuted system for a family X_1..X_J (X_J = I) of commutator fields, indexed by words;
hypotheses (C), (C2) at the trapped set, and (M); Lemma 2.1 (the system L^(k)), 2.2 (mixed norms), 2.3 (the induction,
which needs q - 1 >= 1 + lambda for a forcing term with q commutators), 2.4 (tame), 2.5 (the estimates of Part II.D for
systems L (x) Id - Q under the sign condition (2.8)). Sections 3-6: the families near I+ (2t d_t, -2r d_r and the six
rotations of S^3; Lemma 3.1, [Hin26c] Lemma 7.12 at n = 4), at the horizon (d_r and t d_t; the commutator with d_r
contributes -j beta_0 <= 0, the red shift), over dK+ (t d_t, with r d_t elliptic) and at the trapped set (t d_t, with
(C2) through a parametrix of d_t^2). Section 7: the six steps of Part II.D section 5 with the b-versions, and the tame
estimate. Section 8: findings (D'1)-(D'8), among them (7.57) and its analogue in the proof of Proposition 7.22, printed
as inclusions that are false (a counterexample is given; the reverse holds and is what the arguments use), the weights of
(7.28), and the source's multi-indices for fields that do not commute. Not yet read by a verifier; the eighty-fourth
verifier is reading Part II.D. Next: seat it; the eighty-fifth verifier on Part II.D'; Part II.E ([Hin26c] section 8).

**D204 (2026-10-25): the eighty-fourth verifier seated; Part II.D verified.** The verifier read Part II.D in full
against [Hin26c] pp. 114-127 and re-derived every Q_eps, sign and threshold ((7.6), (7.13), (7.17)-(7.19), (7.23)), the
n = 4 density and adjoint algebra of Lemma 3.4, the arithmetic of (4.3) and (4.8)-(4.13), the half-step induction, the
covering and section 5's dynamics against Part II.B; (D1)-(D4) confirmed at source and in [Hin21]. No major finding.
Minor: (1) Step 3 of Proposition 4.2 used the particular case of Lemma 2.5, whose hypothesis fails, as x_1 = Psi_3
(Q_eps + 2 beta w_s)^(1/2) vanishes where z = F chi_3 does; now the general case, with q_1 = zeta |phi^s|^beta (Q_eps +
2 beta w_s)^(-1/2) and sup |q_1| <= (2R_3)^beta c_0^(-1/2); (2) in Proposition 3.6, with eta_t = 1 on [0, oo) the e_-
set could touch the set where B is elliptic, which Lemma 2.2 excludes; now eta_t = 1 on [-1/4, oo) and (4) reads t_* <=
t_*,- - 1/4. Nits: interiors of the sets U(.) and epsilon' = 2^(J_0+3-j) delta_2 at step j; Lemma 4.1 (d)'s bracket
formula used only at rho_K = 0; c_us > 0 over dSigma^- by (Gamma.3), so no change of sign; F extended off W; Theta
constructed. All seated. Taken as stated, not re-proved by the verifier: II.A' Proposition 2.4, Lemmas 4.1-4.2, Theorem
5.4, II.C' Theorem 1.1. Status: Parts I.A-I.C, II.A, II.A' proved; II.B, II.C, II.C' and II.D verified; II.D' written.
Next: the eighty-fifth verifier on Part II.D'; Part II.E ([Hin26c] section 8), in writing.

**D205 (2026-10-25): Part II.E written.** `proof5/PART-II-E-ENERGY.md`, [Hin26c] section 8 at n = 4 (pp. 141-157).
Section 1: slabs {T_0 <= t-flat <= T_1} with initial face t-flat = T_0 and final faces t-flat = T_1, r = r_0; the normal
form near I+ at n = 4 (Lemma 1.1, the source's (8.3)); the extension of P across r = r_0 and below t-flat = 1 (Lemma
1.2); pairing, duality and density on slab spaces (Lemma 1.3). Section 2: the energy identity, dominant energy, a
Poincare inequality with an exponential weight; the K-current of X_0 = x_I^(-4b-2)(d_t* - x_I d_x_I) at n = 4 (Lemma
2.4: cross term -3, angular -(2b+3), the dt*^2 coefficient -(2b+1) as at n = 3); the estimates near I+ for P with e^(-2
Phi t*) X_0^(alpha) and for P* with -e^(2 Phi t*) X_0^(-alpha-1), both with the coefficient 12 delta' on zeta_t*^2;
Proposition 2.7. Section 3: a time function F = t* - kappa x_I'^(2 l_I) whose derivative along the flow is a sum of
squares modulo the principal symbol near the outgoing radial set over I+ (Lemma 3.1), the localised sink estimate for P
and source estimate for P* (Proposition 3.2), regularity on nested slabs (Lemma 3.3), and solvability by duality at all
orders (Proposition 3.4). Section 4: b-regularity on slabs and the tame estimate, on nested slabs with room (Lemma 4.1,
Propositions 4.3-4.4). Section 5: r-slabs in the interior, energy estimates with e^(2 Phi r) t*^(2 alpha_K) grad r
(Lemma 5.1), the flow (Lemma 5.2), regularity, solvability and continuation (Lemma 5.3, Proposition 5.4), b-regularity
with (t* d_t*, d_x, I) and tame (Lemma 5.5, Proposition 5.6). Section 6: Theorem 6.1, the source's Theorem 8.14, from
the slab Omega_{1,5}, Part II.D' Theorem 1.1 and the interior. Section 7: findings (E1)-(E13), among them the case of
Proposition 7.9 the source's slab argument uses, the adjoint estimate it leaves to the reader, Theorem 8.14 applying the
slab results at T_0 = 1 below their range T_0 >= 2, the weights on Pu in (8.46), constant orders in 8.11-8.13 applied
with variable ones, and the condition alpha_+ < alpha_I - 1/2 omitted from Theorem 8.14. Not yet read by a verifier. The
eighty-fifth verifier is reading Part II.D'. Next: seat it; Part II.F ([Hin26c] sections 10-13).

**D206 (2026-10-25): the eighty-fifth verifier seated; Part II.D' verified.** The verifier read Part II.D' in full
against [Hin26c] pp. 127-141, re-derived Lemmas 2.1-2.5, the commutators of sections 3-6 (including the so(4) Casimir
identity) and the assembly, and confirmed (D'1) (the counterexample) and (D'2) at source. Major: Lemma 4.1 (c), (4.1),
was false for k >= 2: in the system (2.2) the letter-1 coupling of a word alpha goes to the word 1.(alpha\i), which
differs from alpha unless i = 1, so the coupling matrix at the horizon is -qN with N not diagonal, and the Hermitian
part of N is indefinite (eigenvalue -0.207 at k = 2, J = 3, computed by the verifier), so (2.8) fails and the threshold
rises. Repair: for a letter j commuting with the family, X_j X^(alpha\i) = X^(alpha[i->j]), so the coupling may be
written into the component alpha[i->j] (2.2'); Lemma 2.1 holds for that form, Lemmas 2.3-2.5 use only its structure, and
at the horizon, where d_r and t* d_t* commute, the coupling through letter 1 is diag(j_alpha) Q_11, giving (4.1) as
printed. Minor: (C2) now allows R^(2) = R' + R''X_j (Lemma 6.1 produces D'R_K X_1), with the bound in Lemma 2.3
unchanged; the tame assembly bounds the terms at d by Steps 1-6 run at k = d, not by (1.1); in (D'3) the source's
expansion (7.37) is exact, only X_j X^gamma != X^(gamma + e_j) is a gap. Nits: the sign of the double commutator, a term
of the form Q^(2) X_1 X_1, finite-order parametrix remainders, the citation II.A Lemma 8.5 (b), the sign on dSigma^-,
the global extension of the families as commutator fields, C_k' vs C_k. All seated. Status: Parts I.A-I.C, II.A, II.A'
proved; II.B, II.C, II.C', II.D and II.D' verified; II.E written. Next: the eighty-sixth verifier on Part II.E; Part
II.F ([Hin26c] sections 10-13), in writing.

**D207 (2026-10-25): the eighty-sixth verifier seated; Part II.E verified.** The verifier read Part II.E in full against
[Hin26c] pp. 141-157, recomputed Lemma 2.4 (the K-current and T-term near I+) with sympy at n = 4 and at n = 3 (where it
reproduces the source's (8.10), confirming (E9)), re-derived Lemma 2.5's coefficient, Propositions 3.2 and 3.4, sections
4-6 and Theorem 6.1, and confirmed (E1)-(E13) at source. No major finding. Minor: (M1) admissible orders are slab orders
only over Omega_*, while Lemma 3.3 (a) at T_0 = 1 propagates below t* = 1 and over [r#, r_0]; the order is extended by
its own formula II.C (5.3), whose iota+ term is absent there and whose I+ term depends on the eb fibre variables only,
and its monotonicity there is II.C's computation with Lemma 1.2 (ii); (M2) the collar flow is defined only near
Omega^-_* at bounded times, so it is applied after a cut-off in t-flat, which changes neither the pairings nor the
restrictions; (M3) the tame inductions of Propositions 4.4 and 5.6 (b) mixed norms on one slab with words on the next,
so they now use two nested slabs per step; (M4) WF'(E_+) in {t* >= t_+} does not by itself give t-flat > T_1, which
holds once the neighbourhood K of I+ is small; (M5) the extended t-flat is defined by the gluing formulae of II.C Lemma
3.2 with C >= 4(r'_0 + 1), not by Seeley's extension; (M6) Proposition 3.2 assumes t_- - omega_0 >= 1/2. Nits N1-N9
seated (the null case of Lemma 2.2, the coefficient 8 delta' on extended slabs, p_0 of the commuted system, the
dependence of d_0, the range of T_0 in Lemma 3.3 (a), b < r-natural + delta_0 in Lemma 5.3, the faces in Lemma 2.3,
epsilon_{P,2}, the density step in Proposition 3.4). Status: Parts I.A-I.C, II.A, II.A' proved; II.B, II.C, II.C', II.D,
II.D' and II.E verified. Next: Part II.F ([Hin26c] sections 10-13), in writing as D208.

**D208 (2026-10-25): Part II.F written, [Hin26c] section 10 at n = 4.** proof5/PART-II-F-IOTA.md: the normal operator of
the stationary model at iota+ (with the factor t*^-2, (F1)) and its Mellin family; the semiclassical 0- and cone
calculus on iota+ with I.B's positive commutator scheme carried to it; high frequencies without and with b-regularity
(Proposition 10.6 (2), on families of parameters that keep Re z = +-1, (F2)), every threshold at the four radial sets
recomputed at n = 4 (the R_cf,out sign, (F4)); bounded frequencies (Proposition 10.6 (1)): Fredholm of index 0 for Im
sigma > -gamma_I and invertible for Im sigma > -1 - beta_+, through the elliptic estimate, I.C's normal-operator
estimate at K+, and at I+ the Fredholm property of a compact model from [0C] Theorem 3.4 (READ; the parametrix with
bounds, constancy of the boundary spectrum not needed), proved by the Schur test; the reduced normal operator inverted
with modified Bessel functions (DLMF 10.28.2, 10.30.2, 10.40.1-2, READ); the kernel by the Fourier transform in v, a
conormal Fourier bound proved here, and I.C's tf-admissibility (the source's 1 + Im sigma, (F6)). Forward solutions of
the normal operator (Proposition 10.12, with the source order s - 1, (F7)); strong uniqueness by a Paley-Wiener-Schwartz
support lemma at a constant order (Lemma 6.4), the source's comparison needing a variable order it does not have near I+
(G3), and the extension's control at I+ by rescaling and an auxiliary operator in II.E's class (Lemma 6.3). The modified
operator P_+ (Proposition 10.14): orders with dilation-invariant error orders and a slack eta_1 (G4), finite-time
solvability through an auxiliary operator (G5), the radial estimates at cf with a time cut-off (G6), the uniform
estimate for the approximations and the weak limit. Theorem 10.1 at n = 4 in four steps. Findings (F1)-(F9), gaps
(G1)-(G7). Status: Parts I.A-I.C, II.A, II.A' proved; II.B, II.C, II.C', II.D, II.D' and II.E verified; II.F written.
Next: the eighty-seventh verifier on Part II.F; Part II.F' ([Hin26c] section 11).

**D209 (2026-10-25): the eighty-seventh verifier on Part II.F seated; II.F verified.** No major finding; seven minor and
eight nits, all seated in proof5/PART-II-F-IOTA.md (section 9.4). Minor: Theorem 8.1 Step 0 solves the early part at the
slab order s + 1 (one order was lost in the cut-off error); Lemma 5.8's weight at I+ is the bounded rho_0f; Lemma 2.2's
density carries rho_0f^3 near 0f (a weight; conclusions unchanged); Lemmas 7.2 (c) and 7.3 (b): the relative decay
rho_+^2 of g_0 - gbar at iota+ is the n = 4 value, now cited to II.B Lemma 1.1 (1.2) (the verifier's rho_+ is the
source's n = 3 Kerr value; (F11)); the absorption step takes T = 2/delta; finite speed of propagation is now Lemma 1.3,
proved from [BGP] = Bar-Ginoux-Pfaffle, arXiv:0806.1036 (READ: Theorem 3.1.1 p. 68, Remark 3.1.3 p. 72, Definitions
1.3.5 and 1.3.8, Lemmas A.5.6 and A.5.9), with the monotone functions of Lemma 1.4 (t_*, B = t_* + R~(r), r on the band,
t-flat, t-flat_+ and the Minkowski t and t -+ r), and used in Lemmas 6.3 and 7.5, Propositions 6.2 (2) and 7.4 (2) and
Theorem 8.1; [Ho85] remains only for the existence of the Cauchy solution in Lemma 6.3 (cited, not read); the five [0C]
statements were re-read at source. Nits: (F10) the sign in Theorem 10.1's last display, (F12) cf and tf interchanged,
(F14) the symbol (10.7); Lemma 1.2's term (i) was misprinted rho.rho for rho (its form tau R^-2 stands); Lemma 6.3's
smallness lambda^-(1 - l_+) in the e3b class; Proposition 7.4 (2)'s assumptions ordered. Four repairs found while
seating: Lemma 6.3's slab starts at C' T' and the comparison is made on a region where both solutions live, with no loss
of time range; Proposition 7.4 (2) runs at the scale mu = min(1, R_0/(3 tau_0)), its hypothesis giving vanishing only
before 1/tau_0; Lemma 7.3 (b)'s modified metric is localised to R >= 1/2 (it was gbar near K+); Theorem 8.1 is stated
and proved on Omega_*, where II.F' uses it ((F13)), with tau_0 < C' tau_1 / 2. Part II.E gains (E14): its tame
Propositions 4.4 and 5.6 (b) use the simultaneous extension of II.F' Lemma 2.5. Status: Parts I.A-I.C, II.A, II.A'
proved; II.B, II.C, II.C', II.D, II.D', II.E and II.F verified.

**D210 (2026-10-25): Part II.F' written, [Hin26c] section 11 at n = 4.** proof5/PART-II-F2-TAME.md: Theorem 11.1 on
Omega_*, forward solutions of admissible wave-type operators on b-Sobolev spaces with decay at I+, iota+ and K+, tame in
the b-regularity, as the weak limit of the forward solutions of P_epsilon (equal to P up to time ~1/epsilon, to P_0
after), with the estimate for P_epsilon uniform in epsilon from II.E Theorem 6.1, II.F Theorem 8.1 and the slabs of
II.E; Corollary 1.2 (unweighted b-densities); Remarks 11.2-11.4. Written out where the source passes over them: the
order margin 3 + delta + aleph (the source's 2 + delta + max(1, aleph) misses II.F Theorem 8.1's hypotheses two orders
down when aleph >= 1); cut-offs in t-flat, whose level sets carry the slabs; and a simultaneous Seeley extension across
r = r_0, bounded at every order of b-regularity, where the order is a constant integer. Findings (F'1)-(F'12). Not
carried: the statement on Omega (principal part that of Kerr); uniformity in P_0, open until a later part needs it.
Status: Parts I.A-I.C, II.A, II.A' proved; II.B-II.F verified; II.F' written. Next: the eighty-eighth verifier on the
D209 repairs and Part II.F'; Part II.G ([Hin26c] section 12, the Nash-Moser iteration, with the (12.7) finding).

**D211 (2026-10-25): Part II.G written, [Hin26c] section 12's tools.** proof5/PART-II-G-NASHMOSER.md: Theorem 2.1, the
Nash-Moser theorem in the form of [Hin26c] Theorem 12.4 (supports tracked by subspaces B^k_eta), proved by the iteration
u_{j+1} = u_j - S_{theta_j} Psi(u_j) Phi(u_j), theta_j = theta_0^{(3/2)^j}, with ||Phi(u_j)||_2d <= theta_j^-(8d+2),
|u_j|_N <= theta_j^(4d+2), N = 21d + 6, convergence in every B^k by interpolation through the smoothing operators, and
the support in B_{eta_0/2} from the closedness of the subspaces ([SR89] and [Hin24a] not read, not used). Proposition
3.1 (Proposition 12.6): smoothing operators on w H_b^k(Omega_eta)^{bullet,-}, from a Fourier smoothing with a spatial
localiser, Seeley extension at the extendible faces, charts at {|t| <= c_1} in which t is a coordinate (b-cells near
I+), and a cut-off in t that leaves the rest without support control; Example 3.2 checks the hypotheses on Omega_* with
t = t-flat - 1. Lemma 4.1 (Lemma 12.8): Sobolev, products and nonlinear functions, tame, from Gagliardo-Nirenberg read
off the Fourier transform. Section 5: the section 12.1 weights at n = 4, 0 < eps_I < eps_+ < 1, pointwise decay
rho_I^(3/2 - eps_I) rho_+^(3/2 - eps_+) rho_K^(1/2); Theorems 12.2-12.3 and the model problems not carried (12.3 due in
Part III with aleph > 0). Findings (H1)-(H9): (12.7) and Theorems 12.9, 12.11 reverse eps_+ vs eps_I against Theorem
11.1's beta_+ < beta_I; Theorem 12.4 needs closed subspaces for the support of its solution, and its support hypothesis
on Phi is over-stated; Theorem 12.12's beta_+ sign; Proposition 12.6's localiser support, its charts in {t > 0}, and
Example 12.7's global t-bar; the Nash-Moser loss; Lemma 12.8 (3)'s space. Status: Parts I.A-I.C, II.A, II.A' proved;
II.B-II.F verified; II.F' and II.G written. Next: seat the eighty-eighth verifier; Part II.G' ([Hin26c] section 13,
improving decay).

**D212 (2026-10-25): the eighty-eighth verifier seated.** It read the D209 repairs to Part II.F and Part II.F' in full,
with sympy checks (density, the (F14) symbol, Lemma 2.3's margins, Theta's bounds, Lemma 6.3's inequality). Verdict:
the II.F repairs pass; II.F' passes with one statement repair. Major 1 (II.F' Theorem 1.1): uniqueness was claimed in
H^{s'} for every s', but Lemma 2.2 needs the smallness of II.E Proposition 3.4 (i), whose d_0 depends on s'; the class
is restricted to s' >= s_u = inf s - 2, and that smallness joins section 3.1 (d^U_0 in D_0). Minor 1 (II.F Lemma 6.3):
the time cut-off is scaled, psi~(t_*/lambda). Minor 2 (II.F Lemma 6.4, Proposition 6.2 (1)): the bound on Im sigma >=
max(0, -gamma_+) by the invertibility, in the strip below by the support; the contour moves to gamma >= max(2,
-gamma_+). Minor 3 ((E14)): II.E's tame bounds (4.4), (5.6) (b) and (6.2) are stated for orders constant and in N_0 near
the extension face; II.F' 8.2 (b) amended. Nits: Lemma 1.3's tangent sign and its [BGP] citation (A.5.9), Lemma 6.3's
open cover, a vacuous clause of Lemma 7.5, (F'4)'s addendum, Lemma 2.2's forward reference. Recorded in II.F section 9.5
and II.F' section 8.4. Status: Parts I.A-I.C, II.A, II.A' proved; II.B-II.F' verified; II.G written. Next: Part II.G'
([Hin26c] section 13); the eighty-ninth verifier on the D212 repairs and Part II.G.

**D213 (2026-10-25): the eighty-ninth verifier seated.** It read Part II.G line by line and the D212 repairs, with a
sympy script of 24 exponent identities and inequalities for the Nash-Moser iteration (all hold). Verdict: Theorem 2.1 a
complete proof; Proposition 3.1 and Lemma 4.1 correct up to presentation; the D212 repairs correct and complete, the
restricted uniqueness class consistent with every later use. No major. Minors: (H2) and (H7) withdrawn as misreadings
of the source (its B^k_0 is the whole space; its rho_H^eps hypothesis holds in Example 12.7); (T3)'s first clause, false
in Example 3.2 and unused, deleted; the orthant norm equivalence of Step 4 and the identification of B^k_0 with II.F'
(1.2) written out (Seeley; II.F' Lemma 2.5). Nits: citations (Seeley, r'_0, (1.4)), t on all of M', the covers, (H3)'s
description of the applications, (H9), the closure in (T2), and how P acts in II.F' Theorem 1.1's uniqueness class.
Recorded in II.G section 6.3. Status: Parts I.A-I.C, II.A, II.A' proved; II.B-II.G verified. Next: Part II.G'
([Hin26c] section 13), then one verifier on it with the D213 repairs.

**D214 (2026-10-25): Part II.G' written.** `proof5/PART-II-G2-DECAY.md`, [Hin26c] section 13 at n = 4, in seven
sections: the Fourier transform on the line (Definition 2.1 to Proposition 2.8, the lossy transform of Corollary 13.7
proved directly, with the Taylor terms indexed by the weight), on the resolved product spaces (Lemma 3.1 to Proposition
3.5, the zf expansion extracted by Taylor's formula in sigma at fixed x), the resolvent bounds (Lemma 4.1 to Proposition
4.7, shifts 3 and 2, threshold 3/2 + S-bar, the high-energy bound proved from I.B Theorem 1.3 through a semiclassical
comparison lemma, radii c_k), the radiation field (Lemma 5.1 to Proposition 5.4: the normal form with indicial root 3/2,
transport along W, the coefficient of r^(-3/2)), what is not carried (Theorem 13.21, Remarks 13.1, 13.15, 13.22, the
figures) with uniformity reduced to Part I's, and findings (J1)-(J13) with the sources. The source's [Tay11a], complex
interpolation and [Hin26b] Lemmas 2.12 and 2.23 are replaced by lemmas proved here. Status: Parts I.A-I.C, II.A, II.A'
proved; II.B-II.G verified; II.G' written. Next: the ninetieth verifier on Part II.G' and the D213 repairs; then Part
III.

**D215 (2026-10-25): Part III planned; Part III.B written.** PR #126 merged at D203 before the D204-D214 pushes; PR #127
opened for them (draft), CI green. Part III follows [Hin26]'s sections 2-12 as III.A-III.J (section 13 to Part V); three
extractors took digests of sections 2, 3-4 and 5 (scratchpad). `proof5/PART-III-B-FAMILY.md`: [Hin26] sections 3-4 at n
= 4 -- the compactification with S^3; Myers-Perry in Kerr-Schild form for every A in so(4), the radial function and the
Kerr-Schild algebra (k null, <l, x> = r, F in (0, 1], H > 0, dt - beta d|x| timelike for beta in (-1, 1]); the outgoing
form by t -> t - T_mu(|x|), T_mu = 2 sqrt(mu) artanh(sqrt(mu)/|x|), no logarithm; Proposition 3.6 (g_b - g_mu in |x|^-3,
g_mu - gbar = mu |x|^-2 (dt - d|x|)^2); explicit t_* and t_IVP; seven linearised parameters; initial data gamma_mu =
(1+mu/|x|^2) d|x|^2 + |x|^2 gslash, k in |x|^-3; null coordinates; boosts (h_S = mu (a^4 - 1), c^2 = (2/pi^2)||S||^2,
remainder rho_0^2 rho_I^3 rho_+^2); the gauge-fixed equation with trace weight 2/3 and Lemma 4.4 at D = 5. Symbolic
checks: chk3b.py, chkboost.py, chkric.py (Tangherlini Ricci-flat). Finding (K1): Definition 3.17 inconsistent, Lemma
3.18's vanishing for r <= 5m_0 not given by the cut-offs; repaired by a radial cut-off. Next: seat the ninetieth
verifier; Part III.A or III.C.

**D216 (2026-10-25): the ninetieth verifier seated; Parts II.F, II.F' and II.G proved.** It read Part II.G' line by line
with sympy checks of (5.1), the remainder of (5.2), (J1), (J2), (J6), Lemma 2.3's Hardy chains and Proposition 5.4's
identities, and the D213 repairs of II.G. Verdict: sections 2-5 complete proofs at n = 4, every cited statement of
I.A-I.C, II.A, II.C, II.E, II.F' as used, (J1)-(J13) correct readings with the three claimed failures real; the D213
repairs correct. No major. Minor 1: Lemma 3.4's proof had dt_*/<t_*> <= dT/T reversed; the bound now splits at T = 2.
Minor 2: the order of Q_alpha,beta in (4.1b) is (-N, r - r_out + eps). Nits: (1+j) in Proposition 2.8 (1); ell
independent of eps; Re sigma_0 = 0 in Corollary 4.2 (1); C_0 >= 1; density for Leibniz' rule; Proposition 4.7 at every
weight of the gap and (J10)(b); (J6)'s scope; rho_+ after Definition 5.2; a scratch reference; Lemma 13.6 fails too
((J1)). Recorded in II.G' section 7.3. With the D212 repairs confirmed at D213, Parts II.F, II.F' and II.G are proved;
II.G' is verified. Status: Parts I.A-I.C, II.A, II.A', II.F, II.F', II.G proved; II.B-II.E and II.G' verified; III.B
written. Next: Part III.A' (harmonics on S^3) and III.A; the ninety-first verifier on III.B and the D216 repairs.

**D217 (2026-10-26): the ninety-first verifier seated; Part III.B verified, Part II.G' proved.** PR #127 merged at D214
and PR #128 at D216. The verifier read Part III.B with sympy and numerical checks (Kerr-Schild identities for a
non-block A, Lemma 3.7's beta range, the boost exponent, constant and remainder class, Lemma 6.2 with a failing weight-1
control) and confirmed (K1) and the D216 repairs. No major. Minor 1: Lemma 3.5 (b)'s intermediate g_{t|x|} had a sign
slip; corrected. Minor 2: Lemma 5.2's hypothesis now exhaustive, cut-offs strictly nested, small boosts shown
admissible. Ten nits seated (III.B section 7.3). Status: Parts I.A-I.C, II.A, II.A', II.F, II.F', II.G, II.G' proved;
II.B-II.E and III.B verified. Next: Part III.A' ([Hin26] section 2.4 at n = 4, harm5.py).

**D218 (2026-10-26): Part III.A' written.** PR #129 opened for D217. [Hin26] section 2.4 at n = 4 in
proof5/PART-III-A2-HARMONICS.md: harmonics on S^3 by type, (2.34)-(2.35), Lemma 2.29 in the null splittings, the types
including the new tensor type, the indicial roots by type and (2.46) with the Killing-field injectivity. All at general
N: the three facts the draft cited (the co-closed spectrum, the TT classification, Lichnerowicz's commutation) are
proved here from the Ricci identity and five ambient identities. The constants of Lemma 2.29 change with N (3/2, 2 rho
d_rho; 3, -3/2, 7/2, -5/2; 3, 4); G, the Christoffel symbols and delta* do not. harm5.py K5: the formula equals the
Cartesian componentwise computation entry by entry at N = 2 and N = 3, every type, l symbolic; K6 factors the
determinants as -d, d + 2 over the degree lists. Next: the ninety-second verifier on III.A' and the D217 repairs.

**D219 (2026-10-26): Part III.A written.** [Hin26] sections 2.1-2.3 at n = 4 in proof5/PART-III-A-PREREQ.md. The
b-analysis lemmas are dimension-free and proved in full (the Mellin argument of Lemma 2.13 and the choice-free contour
of Lemma 2.15 written out); the 3b- and sc-b notions and Lemma 2.20 restated and proved on R^{1+4}; Lemmas 2.22-2.23
proved with the Hardy estimates checked; Proposition 2.25 proved from II.G' Propositions 3.3 and 3.5. Findings: (L1) the
matching condition (2.29) takes the log index k(E_K, j) where k(E_K, j + 1) is needed, so it is meaningless as printed
already for E_K = (1,0); repaired in (4.4). (L2) a zf-weight misprint in the proof; (L3) the commutator of sigma d_sigma
with chi(sigma), harmless; (L4) Cauchy's constant in Lemma 2.15. Next: the ninety-second verifier's report on III.A';
the ninety-third on III.A.

**D220 (2026-10-26): Part III.D written.** [Hin26] section 6 to Proposition 6.9 at n = 4 in
proof5/PART-III-D-GAUGEPOT.md: the gauge potential operator near the five-dimensional Tangherlini parameter. Structure
near infinity with a gained power (the mass enters at |x|^-2), the model operator at general N (m = 2/N, +-N e), the
indicial roots by type (s0: 0, 3, 1/2 +- (9/4 + z)^(1/2); sl, vl; z = 4 e gamma^2) with the gap (0, lambda_{s1,2}), the
threshold s > 3/2, the trapped set in the open form gamma_- < 0, high energies, Tangherlini mode stability away from 0
by ODE arguments with positive potentials (no [AHW24]), perturbation to b near b_0, and tf-admissibility. (D4): the
record's supplement 10.60 (b) said strong trapping admissibility persists because "the inequalities are open"; for
every epsilon that is not so, and Part I.B needs only gamma_- < 0. harm5.py K7-K8; thresh5, trap5, hienergy5, modes5,
gaugepot5 and lowenergy5 rerun, all pass. Next: the ninety-second verifier's report; the ninety-third on III.A and
III.D; Part III.D' ([Hin26] section 6.4).

**D221 (2026-10-26): the ninety-second verifier seated; Part III.A' verified, Part III.B proved.** The verifier read
Part III.A' and harm5.py line by line (Lemma 1.2 checked by machine at N = 2 on generic fields with a failing control;
every K5 matrix recomputed at lin5's second point; the Cartesian bases traced against (2.2)) and confirmed every D217
repair of Part III.B. No major. Minor 1: section 3.3 and (H6) said no outside result on harmonics is used, but Lemma 1.4
quotes the decomposition of harmonic polynomials, the density of polynomials and the spectral theorem; both now name
them. Minor 2: K2 and K3 asserted closure only; the selftest now asserts their determinants against the degree lists,
and the proof of Lemma 2.3 says K5 carries K6 to the Cartesian side. Nits: K5 at the second point, a 2-tensor N-control,
`sign` removed, Lemma 1.5's l ranges, z^(l-2) beta (x) beta proved tensor type, (H6) on the READ V_l. Also III.D
Proposition 6.2 (d): the horizon is null, not spacelike; the continuation inside it is now by the mode equations, whose
first-order form (r - r_h) Y' = M Y is regular singular at r_h, and Gronwall's inequality. Status: Parts I.A-I.C, II.A,
II.A', II.F, II.F', II.G, II.G', III.B proved; II.B-II.E, III.A' verified; III.A, III.D written. Next: the ninety-third
verifier on III.A and III.D; Part III.D'.

**D222 (2026-10-26): Part III.D' written.** [Hin26] section 6.4 and Lemma 6.13 at n = 4 in
proof5/PART-III-D2-ZEROENERGY.md. Lemma 6.10 on five-dimensional Tangherlini without [AHW24]: the kernel of the 1-form
wave operator at zero energy is span W*, W* = r^-2 dt + r_h r^-3 f^-1 dr, by energy identities (the divergence, the
field, the gauge, as in III.D Proposition 6.2 at sigma = 0) and the continuation inside the horizon; the cokernel is the
pairing l with d(H(r - r_h)), because Box_0 H(r - r_h) = 0 (the horizon is characteristic for the stationary operator)
and Box d = d Box_0, with index 0 from I.C Corollary 6.6. Lemma 6.11: l([Box, t_*] W*) = 4 pi^2 and l(2 E_H G delta* W*)
= 4 pi^2, by hand in the ingoing chart and computed (gaugepot5 G6). Proposition 6.12: Step 1 by a Grushin problem with
a fixed augmentation (psi, phi compactly supported), to which I.C Theorems 6.4 and 7.1 apply as proved; the Schur
complement c is -4 pi^2 (-i sigma + gamma)/l(psi) + o(|sigma| + gamma), by the pairings and the convergence of the
augmented inverse to (W*, 0); so the horizon modification alone gives mode stability on |sigma| <= c_1 with c_1
independent of gamma. Step 2 around that base point at low, middle and high frequencies. (D'4): the source's Step 2
asserts that its low-energy radius does not depend on gamma_{Ups,H}; as written that is not shown, and is not needed
here. Lemma 6.13: invertibility at every s gives the infinite regularity that Lemma 2.13 needs. Next: the ninety-third
verifier's report (III.A, III.D); the ninety-fourth on III.D'; Part III.D''.

**D223 (2026-10-26): Part III.D'' written.** [Hin26] section 6.5.1 at n = 4 in proof5/PART-III-D3-SYMSTATES.md. Lemma
6.14 one power better throughout (Myers-Perry meets Minkowski at mu |x|^-2 and Tangherlini at |x|^-3, III.B (3.5)).
Proposition 6.15: the time translation is Killing; the translations' correction solves P_b omega' = -P_b dx^i, source in
rho^4, so omega' at rho^2 without logarithm (2 is no root once z = 4 e gam^2 > 0); the boost's source (3.5) is in rho^3
(Q_b in rho^3 Diff^1_b, R_b in rho^4 Diff^2_b, the commutator in rho Diff^1_b on omega'), its correction at rho^1 -- no
root, so no logarithm and no formal solution lemma, c_{b,s1} = 0; the rotations' at rho^2, and when the rotation field is
Killing the state is g_b(R_V, .) by the triviality of the zero energy kernel (six at zero rotation). The leading term of
h-breve^1 is scalar type 1 by SO(4) equivariance at zero rotation and one power of decay in general. Next: Part III.D'''
(Proposition 6.18); verifier 93's report.

**D224 (2026-10-26): Part III.D''' written.** [Hin26] section 6.5.2 at n = 4 in proof5/PART-III-D4-GENSTATES.md. A
lemma solves P_b u = f with a prescribed leading term at rho^m (m <= 2): the leading coefficient by N(A, m)^-1 on its
type, the rest by III.A Lemma 1.5 and III.D' Lemma 5.1. Proposition 6.18 at n = 4: the recursion A_0 w^j = -A_1 w^(j-1)
- A_2 w^(j-2) (the source prints A_0 for A_2), the states on the time translation (leading W = |x| (-d t-bar + beta_e
d|x|), beta_e = (2 - e)/(4e), its correction at rho^1, no logarithm), on the boosts to degree 4 (s1 roots -2, -3, -4
absent for 0 < z < 20/3), on the rotations to degree 3 ((1 + 2 gam/5) |x| V), and the four classes with the source's
degrees, each correction two orders below its leading term. h^(0),<=k normalised by (k + 1)^-1 (the source's (6.39a)
omits the factor). The spanning of ker N(L-bar(0), lambda) is deferred to section 8's part. harm5 selftest passes in
full after the D221 edits (169 checks); zstates5, genstates5, puregauge5 rerun, all pass. Next: verifier 93; Part
III.E.

**D225 (2026-10-26): Part III.E written.** [Hin26] section 7 to Proposition 7.3 at n = 4 in
proof5/PART-III-E-CONSTRAINT.md. Theorem 7.1 at n = 4 is stated as Theorem 1.1 and left to Part IV ([Hin26a] at n = 4).
Lemma 7.2: the adjoint of the constraint propagation operator at zero energy is invertible for b-weights alpha in (0,
C_0 + 2] and s <= C_0 + 1 (the source's (0, C_0 + 1]: the Coulomb root is 2 at n = 4), indicial roots 2 - conj(lambda);
inverse images partially polyhomogeneous and vanishing inside the horizon. Proposition 7.3: the large zero energy dual
states of the time translation, the four translations and the six rotations, their trace-reversed symmetric gradients
one order faster; eleven at zero rotation against the source's seven. Findings (E1)-(E4). Section 7.2.1 is Part III.E'.
Next: seat verifier 93.

**D226 (2026-10-26): verifier 93 seated; Parts III.A and III.D verified.** III.A M1: the source's Proposition 2.25 (1)
integrates R_I one factor at a time by Lemma 2.23, and once z and z + 1 both occur the extended union returns (z + 1, 1)
at tf; the stated set is right and now follows from a new Lemma 3.3 (the product of the transport operators, solved for
each zf coefficient by an ordinary differential equation in y, Lemma 1.2 applied in decreasing real part, then Lemma 3.2
with nothing at x = 0). Found while repairing: Lemma 2.23 assumes alpha > beta and reduces by x^z u, which needs alpha +
Re z > beta; u = x^-z chi(xy) (xy)^c with alpha + Re z < c < beta is a counterexample (L5); in Proposition 2.25 the
weight beta_K is free there and is taken large. m1: Lemma 1.4 first solves the terms of F on Re = beta (no pole of
N(A)^-1 there), Lemma 1.5 iterates over Re <= beta; m2: decreasing real part in Lemma 1.3 and Proposition 4.2. III.D m3,
a fault in I.B: section 6 took h_Gamma from the base, while Lemma 5.2's depends on the covector. I.B Lemma 6.0 is the
source's conjugation (5.9): Q = Op(b-tilde^(1/2)), P_Q = Q P Q^-1 = P + hX with X microsupported near Gamma, Im(Q P
Q^-1) = Q Im_B(P) Q^-1 exactly for B = Q*Q, so the threshold symbol in h_Gamma is (6.0) = (1/2)(p_1 + b^-1 p_1 b) +
(i/2) b^-1 [r, b] + (1/2) b^-1 H_G b, which is what III.D computes in its frame; Propositions 6.1 and 6.4 are proved for
P_Q and carried back with B_1 Q, E_1 Q, G_1 Q. II.C's remark that (5.9) was not used is corrected. Nits n1-n8. I.B goes
from proved to verified until a reader reads Lemma 6.0. Next: verifier 94 on III.D'-III.E and the D226 repairs; Part
III.E'.

**D227 (2026-10-26): Part III.E' written.** [Hin26] section 7.2.1 at n = 4 in proof5/PART-III-E2-V1STATES.md. III.B's
Kerr-Schild family is O(4)-equivariant (s, p^2 invariant, M covariant, the root r_A invariant, Phi_mu radial), so for R
= A_V x . d_x, L_R g_b = d/ds g_(mu, e^-sA_V A e^sA_V) = D_A g_b([A, A_V]): his Lemma 7.5 is an exact identity, its
leading term mu rho^3 (dt_* + 2 d|x|) (x)_s rho V(W) read off the Kerr-Schild expansion (u = r/|x| = 1 + O(rho^2) by the
implicit function theorem, l_A = d|x| + rho rho V(A) + O(rho^2)), with no pure gauge term. Proposition 7.4: omega-sharp
= V_b + c_0 |x|^-3 V(W), c_0 = mu (1 + 2 (1 + v) gam) / (3 (1 + 2 v gam)) from the v1 indicial value 3 (1 + 2 v gam),
computed by hand on Minkowski (delta-bar(f dr (x)_s V) = -(1/2)(f' + 5 f/r) V, (E-bar)*(f dt (x)_s V) = -gam f V / r,
(E-bar)*(f dr (x)_s V) = -gam v f V / r); leading term mu rho^3 (dt_* + kappa d|x|) (x)_s rho V(W), kappa = (1 + 2 (v -
1) gam)/(1 + 2 v gam); formal solution to rho^(floor(C_0) + 2), remainder by III.E Lemma 2.1. D Ric(0)* h-sharp is
compactly supported: D Ric* G = G D Ric (the linearised Einstein tensor is self-adjoint) and the family is Ricci-flat;
the source's route needs G^2 = Id, false in 4 + 1 dimensions. Killing rotations ker ad_A: 6, 4, 2 by so(4) = so(3) +
so(3). dualv1_5.py V1-V4 new, mp5.py 5/5. Next: Part III.F ([Hin26] section 8).

**D228 (2026-10-26): Part III.F written.** [Hin26] section 8 to 8.1 at n = 4 in proof5/PART-III-F-LINEARISED.md. 2 L_b =
box + 2 E^C delta G + 2 delta*_(E_C) E^Ups G + 2 R from III.B (6.7)-(6.8); near infinity -2 d_t* rho (rho d_rho - 3/2 -
S-bar) plus Q d_t* (rho^3) and R_b (rho^4), sorted as in III.D Lemma 2.1. S-bar: the d_t* coefficient of 2 L-bar - box
is 2(-E^C iota_X G + (dt* (x)_s .) E^Ups G), a product UV through T* + T*; det(lam - UV) = lam^5 det(lam - VU), and V_1
U_2 = iota_X G(dt* (x)_s .) = 0 (dt* null, iota_X g = dt*), so VU is block triangular with diagonal blocks rho S-bar^C
and rho S-bar^Ups, each triangular in (angular, dt*, k = d t-bar + d|x|) by hand: gam_C {1 - v (x3), (1 - e)(1 - v), 2
(1 - v)}, gam_Ups {1 (x3), 2, 1 - e}. Trapped set: weights 0, 1, 2, 1, 1 on e_0, ..., e_4; N lowers, iota_{E_2} G lowers
by 2, E^C raises by the weight of c's component (2 only for c_2), the rotation of V_perp preserves; W = 2 wt + s (s = 1
on T and the spatial trace-free part) makes the one wt-preserving off-diagonal map T -> e_0 e_2 lowering; the
W-preserving part is scalar plus skew on seven R-invariant pieces; inner product eta^(-2W). lgrade5.py checks it for
every c. Next: Part III.F' ([Hin26] 8.2-8.3).

**D229 (2026-10-26): verifier 94 seated.** The ninety-fourth verifier read the D226 repairs and Parts III.D' and III.D''
in full: Major 0, Minor 4, Nit 7. m1: III.A Lemma 1.3's direct proof loses one derivative per factor; repaired by u =
u_p + homogeneous solutions, u_p the composition of Lemma 1.2's solution operators (in rho_H alone, commuting with d_y),
the coefficients c_(z,l) read off u - u_p on rho_H >= 3/4 (the source's Lemma 2.11 has the same gap). m2: in III.D''
Proposition 3.1 the general-b boost difference is in H-bar^(oo, alpha'')_b for every alpha'' < 2, not O(rho^2), and
delta*_(g_b)(0) of it is O(rho^(alpha''+1)), which is what the sentence needs. m3: I.B's paragraph after Lemma 6.0 now
names Proposition 4.5, Corollary 4.6 and Theorem 2.4, via Remark 4.7, for P_Q. m4: I.B Proposition 6.1's b is built from
p'-natural_z := p'-natural + varsigma sigma (Im X(z) - Im X(z_0)). Seven nits seated. The verifier's scratch checks:
v94_pairing.py (4 pi^2 at n = 4, control 4 pi at n = 3), v94_indexsets.py, v94_sym60.py, v94_L5.py. III.D proved;
III.D', III.D'' verified; III.A, I.B verified with repairs to be read. Next: verifier 95; Part III.F'.

**D230 (2026-10-26): Part III.F' written.** [Hin26] 8.2-8.3 at n = 4 in proof5/PART-III-F2-INDICIAL.md. The roots by
type from lin5.py E2's factorisation det N_L = c (lam + l)(lam - l - 2) det N_Ups(lam - 1) det N_C(lam + 1) / D, D =
(lam - 1)^2 at s0, s1 and lam (lam - 2) at v1, where box^C's vector type 1 roots are 3 and -1 - 2 gam_C v_C by hand (V
Killing; delta*_{E^C}(f V) = (df + 2 gam_C f c) (x)_s V; delta(F dr (x)_s V) = -(1/2)(F' + 5F/r) V). No root in (0, 1];
even split per type; 0 only at s0, s2. Simplicity needs z = 4 e_U gam_U^2 > 0, box^C's roots simple and off {1 - l, 3 -
l, l + 3, l + 5} (scalar) and {1 - l, 2 - l, l + 3, l + 4} (vector), and z off a countable set (lam^Ups strictly
increasing in z: Q_l(kappa) = -kappa); (8.13) needs box^C's roots with integer real part in [3, 51] real; these are
(C2)-(C4), for Part IV. Lemma 8.5 by hand: h_s0 = -dt^2 + (2 - e_U)/(4 e_U) dx^2 (E^Ups G h = -gam r^-1 dt (2 - e_U (1 +
4B))). Proposition 8.6: kernel by Bianchi, eta_0 = O(r^-1-eps) inside box^C's tf range [-C_0, 2) (no Lemma 8.5 needed),
then the gamma_C-free operator D Ric + delta* delta_{E^Ups} G perturbed from box; cokernel by index 0, via a relative
index lemma at ztf (Mellin, Smith form) and a deformation tau (gam_C, gam_U), the even split at both ends; finitely many
isotypic components meet a strip (Clebsch-Gordan). linroots5.py R1-R3 new. Next: Part III.F'' ([Hin26] 8.4).

**D231 (2026-10-26): verifier 95 seated.** The ninety-fifth verifier read the D229 repairs (all correct and complete)
and Parts III.D''', III.E, III.E', III.F in full: Major 0, Minor 2, Nit 6. M1: III.D''' Proposition 3.1's recursion
claimed the other terms two orders down where Lemma 2.1 gives epsilon_ind; only epsilon_ind is used, so the wording is
narrowed (the first correction of each state is two orders down, as (D'''3) now says). M2: III.E's consequence (a)
applied the inverse at alpha = C_0 + 2 to an f outside its target; restated at alpha in (0, min Re F - 2) with the
uniqueness step. Six nits. III.E Theorem 1.1 (3) amended with the count by type and (C2)-(C4) for III.F'. I.B, III.A,
III.D', III.D'' proved; III.E' proved (no findings); III.D''', III.E, III.F verified.

**D232 (2026-10-26): Part III.F'' written.** [Hin26] Proposition 8.8 at n = 4 in proof5/PART-III-F3-MODES.md. The
horizon threshold of L_b, which III.F did not state (lhor5.py, new: K at N*H on half densities, the background
polynomial (k - 2)(k + 2)(k - 1)^3 (k + 1)^3 k^7, and with the modifications five eigenvalues lowered by x (2, 1, 1, 1,
1 - e_C) and five raised by y (2, 1, 1, 1, 1); control: E^C's sign reversed). At b_0, for every sigma != 0 in the closed
upper half plane: the gauge 1-form eta = delta_{E^Ups} G u solves box^C eta = 0 by Bianchi, so eta = 0; per type and
degree, Kodama-Ishibashi gives h = delta* omega on the exterior (gmodes5 G1-G5; the s1 algebraic gauge degenerates at
sigma^2 r^4 = mu_0 and the two 1-forms are glued by analyticity of the static radial system); box^Ups omega = 0 there;
omega is continued inside the horizon as a solution (Borel, then a flat correction by variation of constants for (r -
r_h) Y' = M Y) and vanishes by III.D' Proposition 4.1 on all of X-bar; then h = 0 on the exterior and, by the same ODE,
inside. Near b_0 for |sigma| >= c_0 by compactness and I.A Theorem 8.1. Open: b != b_0 with 0 < |sigma| < c_0. gmodes5
G3 gains the E_T check (trace-free angular equation = -(k^2/4r^2)(F^a_a + 2F)). Next: verifier 96; Part III.F'''.

**D233 (2026-10-26): Part III.F''' written.** [Hin26] 8.9-8.13 at n = 4 in proof5/PART-III-F4-ZERO.md. The gauge
correction of the mass lands at rho^1 and of the spin at rho^2, neither an indicial root of box^Ups(0), so Proposition
8.9 has no logarithm (III.D' Lemma 5.1 (2) with III.A Lemma 1.4's index set). Remark 8.10 becomes g-dot^Ups(0,[A,A_V]) =
2 h_b,v1(V) by III.E' Lemma 2.2 and mode stability on A^eps. [AHW24] Theorem 6.1 (2) on Tangherlini is proved per type
and degree from static5.py's zero-frequency Kodama-Ishibashi formulas: energy identities for l >= 2 (the scalar master
field O(r^(7/2 - beta)) excludes the exponent l + 3/2 >= 7/2), explicit gauges at l = 0, 1, and the extension across the
horizon by III.F'' Lemma 2.1 at sigma = 0. Proposition 8.11 at b_0: Bianchi kills eta, Theorem 3.1 per harmonic, the
gauge potential continued inside the horizon (III.F'' Lemma 2.3 at sigma = 0), its expansion at 0 (only the root 0,
dt-bar and d(rS)), subtraction of omega_s0, omega_s1(S), mode stability; near b_0 the augmented operator, invertible at
b_0, stays invertible (I.C Theorem 7.1), so dim ker <= 11, with continuity of the eleven states. The dual states are
independent at every b: a Killing form vanishing inside the horizon vanishes, and the leading terms dt-bar, dx, V are
independent. No pairings used; the adjoint (8.25) needs G^-1 = Id - (1/3) g tr at n = 4. lin5.py E1-E5 all pass (E2 1226
s, E3 1078 s, E4 1296 s, E5 202 s). From now on verifiers run on Opus, not Fable (M, 2026-10-26). Next: Part III.F''''.

**D234 (2026-10-26): Part III.F'''' written.** [Hin26] Lemmas 8.12, 8.15 and Proposition 8.14 at n = 4 in
proof5/PART-III-F5-PAIRINGS.md. The source's 'the proof of [Hin24b, Lemma 3.17] applies verbatim' is written out: with P
= D Ric = P0 + P1 d_t* + P2 d_t*^2, G P self-adjoint and |dg_b| = |dt*||dx| give (G Pj)^T = (-1)^j G Pj, and P delta* =
0 gives P1 delta* omega = -P0 k(omega), P2 delta* omega = -P1 k(omega); so <L1 u, h*> = lim <[P0, chi_R] u, G k(omega*)>
and the generalized pair's <L2 h + L1 h-breve, h*> = lim <[P1, chi_R] h + [P0, chi_R] h-breve, G k(omega*)>, the gauge
terms dropping out, which is what pairing5.py computes. Values 3 pi^2 mu-dot, 2 pi^2 mu <A-dot, A'>_F, (3 pi^2/2) mu
xi_S . xi_S'. Lemma 8.15's v1 functional on all of so(4) from Remark 8.10 on im ad_A and the spin-independence of the
leading terms (the images over small spins span so(4)). Proposition 8.14 at -2 for s2, v2, t2, Step 2 modified (the
centre-of-mass pairings against the rotations are absorbed); no -3 states, no companions (window5.py W2). Next: verifier
97 (Opus); Part III.G.

**D235 (2026-10-26): verifier 97 seated.** The ninety-sixth verifier (Fable) was stopped by M before it reported; from
now on verifiers run on Opus. The ninety-seventh (Opus) read the D231 repairs and Parts III.F'-III.F'''' in full: no
major finding, three minor (III.F' C_0 = 100, not >= 101; III.F'' Lemma 2.1 (b)'s false bound A = O(r^-1), the
conclusion through the b-system in (w_r, w_t*/r, w_A/r); III.F'''' Step 3's u_b only conormal, now polyhomogeneous by
III.A Lemma 1.4) and eleven nits (among them the sign of Lemma 2.3's flat correction, epsilon_ind < 3 x 10^-6 at the
record's point, the energy identities for complex solutions), all seated in place. The D231 repairs are confirmed:
III.D''', III.E and III.F are proved; III.F', III.F'', III.F''' and III.F'''' are verified. linroots5, lhor5 and gmodes5
rerun by the verifier and pass. Next: Part III.G; verifier 98 on III.G and these repairs.

**D236 (2026-10-26): Part III.G written.** `proof5/PART-III-G-SPECTRAL.md` writes out [Hin26] Proposition 9.2 at
n = 4: the spectral family of the model operator at future timelike infinity is Fredholm of index 0 across the light
cone below the threshold s < 2 - Re lambda, b-regular there, invertible for Re lambda < 3/2 (against the source's
1 + epsilon_ind at n = 3) and finite-meromorphic. The fixed-lambda theory rests on Parts I.A and I.C, the high-frequency
estimate in vertical strips on I.B at the light cone and II.F at the cone point, with the escape function
-(v + 2)(v xi + 1). New instrument `sf5.py`, checks S1-S8 with failing controls, passes. Findings (G1)-(G6). Next: Part
III.G' ([Hin26] Proposition 9.4); verifier 98 on III.G and the D235 repairs.

**D237 (2026-10-26): Part III.G' written.** `proof5/PART-III-G2-IOTA.md` writes out [Hin26] Proposition 9.4 at n = 4
with Definitions 9.3 and 9.6 and Remark 9.7: the inverse of the iota+-normal operator, partially polyhomogeneous at I+
with exponents 3/2 plus the small eigenvalues of S (S being semisimple at n = 4), polyhomogeneous at K+ with the index
set generated by the roots of III.F', with a finite-regularity version and the boundary spectrum. New checks: sf5.py
S9-S10 and sbar5.py S4, with failing controls, pass.

**D238 (2026-10-26): verifier 98 seated.** The ninety-eighth verifier (Opus) read III.G and the D235 repairs. One major
finding (III.G Proposition 4.6 used a constant-order slab estimate where the semiclassical order varied; repaired by a
factor g(v) making the order constant on the slab), one minor (injectivity stopped at Re lam < 3/2 by the method; now
Re lam < 2, with Lemma 3.1 for every s and II.F Lemma 5.7 for a > -1), and nine nits, all seated. III.F', III.F'',
III.F''' and III.F'''' are proved; III.G is verified, its repairs to be read. sf5.py S11 (new) passes. Next: Part
III.G''; verifier 99 on III.G' and these repairs.

**D239 (2026-10-26): Part III.G'' written.** `proof5/PART-III-G3-GRAFT.md` writes out [Hin26] Definitions 9.8 and 9.10,
Propositions 9.9 and 9.11 and Corollary 9.12 at n = 4. The window is l_K < 3: every iota+ order grafted exceeds 1, so
no state at -3 and no companion of the physical states at -2 is needed. The roots in (-3, 0] are tabulated with their
states, whose leading terms span the indicial kernels. The expansion at K+ is log-free. Grafting uses an exact identity
for L_b near iota+. New obligation (C5) gamma_C v_C >= 1/2 for Part VI.

**D240 (2026-10-26): verifier 99 seated.** The ninety-ninth verifier (Opus) read III.G' and the D238 repairs. One major
finding (the finite-regularity order of (v d_v - 3/2 - S) h is l_I, not l_I + 1), two minor (gamma_Ups < 3/8 and the
choices of eps and l_I; holomorphy of the coefficients by Mellin integrals) and seven nits, all seated; the D237
misprint finding on the source's (9.22) withdrawn. The D238 repairs are correct: III.G is proved; III.G' is verified,
its repairs to be read. Next: Part III.G'''; verifier 100 on III.G'' and these repairs.

**D241 (2026-10-26): verifier 100 seated.** The hundredth verifier (Opus) read III.G'' and the D240 repairs. One major
finding (the iota+-normal operator belongs to 2 L-bar, so Theorem 4.2's (4.4) failed by a factor 2), two minor (the
window is conditional on the least grafted order exceeding 1 + max(eps_K, eps_ind), an open reading for the direct
grafts at lam = 1; Corollary 4.3's hypothesis) and seven nits, all seated. The D240 repairs are correct, one nit seated:
III.G' is proved; III.G'' is verified, its repairs to be read. Next: Parts III.C and III.G'''.

**D242 (2026-10-26): Part III.C written.** [Hin26] sections 5.1-5.3 at n = 4: the exterior region's corner
coordinates, the perturbation classes with index sets from 3/2 at null infinity, the structure of the linearised
operator there (constant lower-triangular A-bar; the perturbation's part half an order lower, so the source's A^h - A_0
and B^h are errors at n = 4), and the forward mapping with F_I,11 = 1 + (E^C u (3/2 + (1 - e_Ups) gamma_Ups, 0)). One
index condition and gamma_Ups < 1/4 added. New instrument ext5.py E1-E5 (5/5; mutants 6/6). Next: III.G'''; verifier
101.

**D243 (2026-10-26): Part III.G''' written.** [Hin26] section 9.1.3 at n = 4: the iota+-normal operator on partially
polyhomogeneous inputs. One exceptional exponent at n = 4, so the least incoming pole is lambda_sharp = 3/2 + (1 -
e_Ups) gam_Ups (simple); the continuation's agreement with III.G''s inverse and the left inverse behind Lemma 9.21 are
proved where the source asserts them. Recorded for III.J: the lambda_sharp channel is one the record's alpha_5 = 2
reading did not consider. ext5.py E6-E7 added.

**D244 (2026-10-26): verifier 101 seated.** The hundred-and-first verifier (Opus) read III.C and the D241 repairs to
III.G''. No major finding; four minor (pi-slash_0's radiation allowance, now with obligation (C7); A-bar's frame; E3's
source and a third control of E5 showing the strengthened index condition is needed; the condition's relation to the
source's) and six nits, all seated, and one nit on III.G'''s (4.5). III.C is verified, its repairs to be read; III.G''
is proved. Next: verifier 102 on III.G''' and these repairs; Part III.G''''.

**D245 (2026-10-26): verifier 102 seated.** The hundred-and-second verifier (Opus) read III.G''' and the D244 repairs.
The claims asked are proved (lambda_sharp the least incoming pole, simple; agreement with III.G''s inverse below it).
No major finding; four minor (the frames on iota+; finite regularity on strips; the mechanism of the exceptional term,
a v^lambda_sharp term of Pi_(2 gam_Ups) h; the record's account) and fourteen nits, all seated. D243's statement that
the record's alpha_5 = 2 reading "did not consider" the lambda_sharp channel is withdrawn: N1STAR-PROOF.md 10.38 (d)
treats incoming terms below 2 and closes it on its readings; open for III.J is whether section 12's linear grafting
errors reach it. III.G''' is verified, its repairs to be read; III.C is proved. Next: Part III.G''''.

**D246 (2026-10-26): Part III.G'''' written.** [Hin26] section 9.2 at n = 4: the tf-normal operator, its formal
solutions at ztf, the expansion of its inverse at r-hat = 0 over the window (-3, 0], grafting into the low-energy space
(Proposition 9.30) and conormal sources (Proposition 9.35). Every row of the window is treated by one merged-residue
argument. Three corrections to the source: (9.58) is 2 L-bar's operator, (9.59)'s rho-power, and the first step of the
proof of Proposition 9.35, which fails for conormal coefficients and is repaired. At n = 4 the window needs l_zf < 3;
whether sections 11.5-12 need more is for III.I-III.J. New instrument tfgraft5.py T1-T4. Next: verifier 103.

**D247 (2026-10-26): verifier 103 seated.** The hundred-and-third verifier (Opus) read III.G'''' and the D245 repairs.
No major finding in III.G''''; three minor and eight nits, all seated: the bound l_zf < 3 of D246's (3.1) is not needed
(Lemma 3.3 now splits as the source's Case 1 when Re alpha_0 > 2; D246's statement that a larger l_zf would need one
more companion is withdrawn), the exceptional s1 term adds tf-exponents at 4 to the grafting error (4.3) (the source's
imprecision too), and l_zf is now assumed off N_0. The D245 repairs are correct; D245's "fourteen nits" were eleven on
III.G''' and three on III.C. III.G'''' is verified, its repairs to be read; III.G''' is proved. Next: Part III.H.

**D248 (2026-10-26): Part III.H written.** [Hin26] section 10.1 at n = 4. The zero energy states cut off near I+ need
no improvement at iota+ in five dimensions: their source terms are O(r^-4) in a cone inside iota+, and the naive
columns, O(r^-3), lie in the target for every sf-weight with alpha + 2 in (0, 1). The augmented zero energy operator
is invertible by the pairings of III.F''''; Theorem 4.1 extends I.C Theorem 6.4 to columns depending on sigma, giving
the source's Proposition 10.7. From it, L-hat_b(sigma) is invertible for small sigma != 0 and b near b_0 with a uniform
radius, which closes the range III.F'' section 5 left open: [Hin26] Proposition 8.8 at n = 4 near b_0. One correction
to the source: its (10.6b) does not give the injectivity its proof of Proposition 10.6 uses. Next: verifier 104.

**D249 (2026-10-26): verifier 104 seated.** The hundred-and-fourth verifier (Opus) read III.H and the D247 repairs.
No major finding in III.H; two minor and six nits, all seated: the uniformity in b of the source-term bounds loses a
delta, as the states are continuous in b only below their weights (Remark 2.6; eps_0 = (1 - (alpha + 2))/4 absorbs it),
and the C^j dependence of the Schur complement in Theorem 4.1 (3) is now proved (Banach-Steinhaus and Leibniz). (H2) is
strengthened: under (10.6a)-(10.6b) alone the source's Proposition 10.6 itself fails. The D247 repairs are correct;
tfgraft5.py's T3 docstring now says the control fails (ii) too. III.H is verified, its repairs to be read; III.G'''' is
proved. Next: Part III.H'.

**D250 (2026-10-26): Part III.H' written.** [Hin26] Theorem 10.1 at n = 4 (PART-III-H2-ADMISS.md): L_b is 2-admissible
with sf-weight alpha_sf (alpha_sf + 2 in (0, 1)), margin 1 and sf-loss 0, for orders of a class O_c, at b_0 for every k
and on neighbourhoods B_K of b_0 for k <= K. The source's loss at n = 3 does not arise: the zero energy contributions'
t_*-derivatives have transforms bounded at sf-weights below 0 and 1, rapidly decaying at scf by III.H's cone cut-off.
Found in the source: the incoming threshold of its hypothesis is one short of what its Lemmas 10.9-10.10 use; repaired by
measuring the high frequencies at alpha_sf + 1 and the regular part at regularity s + 1. Also the k-dependent
neighbourhood, the conditions (C1)-(C3) on the orders, the bounded frequencies, and a translation-invariant parametrix
for the variable-order step of Lemma 10.13. Next: verifier 105.

**D251 (2026-10-26): Part III.I written.** [Hin26] section 11.1 at n = 4 (PART-III-I-CONE.md): the perturbation classes
with (2,0) in E_+, the e3b class with no gam_Ups restriction, the structure of the dynamical operator in the forward cone
with the constant matrix A-bar (the source's A^h, B^h half an order lower), the forward mapping, the patched background's
curvature at rho_+^4, admissibility relative to L_b with p_0 = p~_1 = 0, and Theorem 11.12 at b_0 with sf-loss 0. II.C's
orders lie in III.H''s class O_c, which settles III.H' (H'7). Open: Theorem 11.12 for b != b_0 (2-admissibility for all
k near b_0; II.F' uniformly in the model) and the iteration's weights at n = 4.

**D252 (2026-10-26): verifier 105 seated.** The hundred-and-fifth verifier (Opus) read III.H' and the D249 repairs. No
major finding in III.H'; three minor and nine nits, all seated: the bounded-frequency range now freezes the induced
orders on finitely many intervals (cost 2 eps in the high-frequency weight, unfelt in the conclusion), Lemma 6.1 is
stated without b-regularity, and Lemma 6.2 treats the boundary r = r_0 by a cut-off and an extension. The source's
incoming-threshold gap (H'2) is confirmed real. The D249 repairs are correct. III.H' is verified, its repairs to be read;
III.H is proved. III.I's Lemma 5.1 drops a redundant condition. Next: verifier 106 on III.I.

**D253 (2026-10-26): Part III.I' written.** [Hin26] section 11.2 at n = 4 (PART-III-I2-SCRI.md): the structure of the
dynamical operator at scri+ with the constant A-bar of L_b, partial polyhomogeneity at scri+ without loss at iota+
(Proposition 11.14, Lemma 11.15) for weights below l_I^max = 3/2 + (1 - e_C)(1 - v_C) gam_C and off 3/2 + sigma_Ups, the
radiation field at 3/2 in pi-slash_0 only, and formal solutions at scri+ (Proposition 11.16) with one exceptional term
where the source has two. Next: verifier 106 seated, then verifier 107 on III.I'.

**D254 (2026-10-26): verifier 106 seated.** The hundred-and-sixth verifier (Opus) read III.I and the D252 repairs.
III.I: one major finding (Proposition 4.1's weights must stay below a_I + 1/2 at scri+ and a_+ + min Re E_+ at iota+,
which the source's Proposition 11.8 also needs, now (I6)), two minor (the inverse metric by a finite Taylor expansion
and Moser's estimate under H^3-smallness; Lemma 3.1 away from K+) and eight nits, all seated: III.I is verified, its
repairs to be read. The D252 repairs to III.H' are correct but one: a frozen order need not be admissible at nearby
frequencies, so the bounded frequencies now use the induced orders, uniform by I.A Theorem 7.2 (1); two nits. Next:
verifier 107 on III.I' and these repairs.

**D255 (2026-10-26): Part III.I'' written.** [Hin26] section 11.3 at n = 4 (PART-III-I3-ALMOST.md): the two integration
lemmas (11.18, and 11.19 with its moment condition, which also needs beta_K > -1), the three frequency ranges in
b-spaces (II.G' Corollaries 4.2 and 4.5, Proposition 4.7's proof applied to the augmented operator, the cut-off states'
transforms), and Proposition 11.17 at b_0: sources with K+-weight alpha_K in [1/2, 1) give forward solutions of
K+-weight alpha_K - 2 that keep the iota+-weight min(alpha_+, 3/2, min Re E_+) - eps, where the source's falls to
alpha_K - eps; the iteration's window is the exact gap (0, 1). Next: verifier 107's report, then verifier 108 on
III.I''.

**D256 (2026-10-26): verifier 107 seated.** The hundred-and-seventh verifier (Opus) read III.I' and the D254 repairs.
III.I': three major findings -- Proposition 2.1 reaches only l_I < a_I + 1/2 and l_+ < a_+ + min Re E_+ (the products;
the source's 3 + eps_I is this bound), Lemma 2.2 needs alpha_+ < min Re E_+, and (3.2) needs III.A's extended unions
(the source's (11.33) has the same slip) -- two minor and eight nits, all seated: III.I' is verified. The D254 repairs
are correct but for one reason in III.I Lemma 3.6 and three nits, seated; III.H' is proved. Next: verifier 108 on
III.I'' and these repairs; Part III.I''' ([Hin26] section 11.4).

**D257 (2026-10-26): Part III.I''' written.** [Hin26] section 11.4.1 at n = 4 (PART-III-I4-BOOST.md): Lemma 11.21 (the
augmented operator and its columns near zero energy, by Fubini on X_sc-b) and Proposition 11.20 at b_0: for sources of
K+-weight alpha_K in (1, min(a_K - 1, 3/2)) the forward solution is chi_K h^(<=1)(S-dot) plus a remainder of K+-weight
alpha_K - 2, S-dot = S-hat_1(0), the iota+-weight kept at min(alpha_+, 3/2, min Re E_+). At n = 4 the source's iota+
step is not needed and the zero energy window is (0, 1). Next: verifier 108's report.

**D258 (2026-10-26): verifier 108 seated; III.I'' verified, III.I and III.I' proved.** The hundred-and-eighth verifier
found no major finding in Part III.I'' and confirmed its iota+-weight min(alpha_+, 3/2, min Re E_+) - eps; three minor
findings (Lemma 3.1's support, a gap the source shares; c fixed per order k; locally uniform continuity) and nine nits
are seated. The D256 repairs to III.I', III.I and III.H' are correct, so III.I and III.I' are proved. Next: verifier 109
on III.I''' and these repairs; Part III.I''''.

**D259 (2026-10-26): verifier 109 seated; III.I''' verified, III.I'' proved.** The hundred-and-ninth verifier found no
major finding in Part III.I''' and confirmed its n = 4 departures (no iota+ step, the window (0, 1), the K+-range, S-dot
as the coefficient of t_* at K+); three minor findings (Step 4's a priori weight against min Re E_+, the support of F v,
c fixed per order) and seven nits are seated. The D258 repairs to III.I'' are correct, so III.I'' is proved. Next: Part
III.I''''.

**D260 (2026-10-26): Part III.I'''' written.** [Hin26] section 11.4.2 at n = 4 (PART-III-I5-UNBOOST.md): the correction
terms and the augmented operator P_1 (in the form of the source's Remark 11.27, so its linearisation is III.I's operator
with a shifted perturbation), the boost identity (11.78b), the parameter derivative (Lemma 11.28, iota+-order 4 so no
splitting), and Proposition 11.30: the map from the source's boost parameter to the forward solution's is invertible
near the identity, so a forward solution with no boost term, growing like t_*^(2 - alpha_K), exists. Found: the
generalised boost state must be re-centred by the constant C' between III.B's t and III.D''s t-bar. Next: verifier 110.

**D261 (2026-10-26): verifier 110 seated; III.I'''' verified, III.I''' proved.** The hundred-and-tenth verifier found no
major finding in Part III.I'''' and confirmed the boost identity (11.78b) exactly, the re-centring of the boost state,
the linearisation of P_1 and the invertibility of the boost parameter map; two minor findings (room for the I+-weight in
the continuity lemma, the S-dependence of the C^infinity error in Lemma 3.1's count) and nine nits are seated. The D259
repairs to III.I''' are correct, so III.I''' is proved.

**D262 (2026-10-26): Part III.I''''' written.** [Hin26] section 11.5 at n = 4 (PART-III-I6-ALMOSTBDD.md): Proposition
11.32, almost boundedness: once the boost is eliminated, forward solutions grow at most like t_*^(2 - alpha_K) for every
alpha_K < 2, with iota+-weight min(alpha_+, 3/2, min Re E_+). The proof runs Part III.I''''s argument in rounds, adding
a step at iota+ from the exponent 3/2 + (1 - e_Ups) gam_Ups (no pole of the iota+-normal operator below 2); the source's
Lemma 11.33 and its Step 3.2 are not needed at n = 4. Next: verifier 111.

**D263 (2026-10-26): verifier 111 seated; III.I''''' verified, III.I'''' proved.** The hundred-and-eleventh verifier
found no major finding in Part III.I''''' and confirmed the iteration at iota+, its termination and S_0 = 0. Two minor
findings are seated: the K+-order is now fixed and l_K varies with the exponent, as in the source's (11.102), since
later rounds' coefficients do not vanish near K+; and alpha#_+ avoids the exponents the iteration creates. Nine nits.
The D261 repairs to III.I'''' are correct (one stale input dropped), so III.I'''' is proved.

**D264 (2026-10-26): Part III.I'''''' written.** [Hin26] section 11.6.1 at n = 4 (PART-III-I7-PARAMS.md): Proposition
11.34, the extraction of the black hole parameters: for real sources with no boost term and a little more than t_*^(-2)
decay at K+, the forward solution is a cut-off linearised Myers-Perry metric, a cut-off centre-of-mass shift and a
remainder decaying at K+. No logarithmic centre-of-mass term at n = 4; the tf-improvement uses III.G'''' Proposition
5.1, whose singular boost-type term is moved into the S_1-column exactly. Steps 1-2 carry D263's fixed K+-order. Next:
verifier 112.

**D265 (2026-10-26): Part III.I''''''' written.** [Hin26] section 11.6.2 at n = 4 (PART-III-I8-UNPARAM.md): the
corrections, the operator P_2 with parameters (S, b - b_0, S^(0)_1), and the elimination of all parameters (Corollary
11.46): a unique choice makes the forward solution decay at K+. At n = 4 the source's centre-of-mass correction has
iota+-order 1, outside the perturbation class, so the exterior background is translated as it is boosted; III.B (5.3)
survives with the same leading term, so the earlier parts apply. Continuity at the base point by a difference identity
at L_b0.

**D266 (2026-10-26): verifier 112 seated; III.I'''''' verified, III.I''''' proved.** The hundred-and-twelfth verifier
found no major finding in Part III.I''''''. Three minor findings are seated: the admissibility lemma for conormal
sections now lowers the order at the outgoing radial set (the zero section, not elliptic) and uses that kernels do not
depend on the order; reality comes from the real solution's K+-limit; and the decomposition is for one fixed eps, the
parameters being intrinsic. Eight nits. The D263 repairs are correct (a literal line break and a doubled label fixed),
so III.I''''' is proved.

**D267 (2026-10-26): Part III.I'''''''' written.** [Hin26] section 11.7 at n = 4 (PART-III-I9-COMMOTION.md): decaying
centre-of-mass motions and almost t_*^-1 decay. At n = 4 the motions come only from the s1 row of the iota+ step, at
exponents in [lam_sharp, 2), so they are read off on spacetime; there is no proliferation of logarithms, the motion
index set is fixed in advance, and each level of the induction is a finite-dimensional map close to the identity. The
zero energy analysis gains a tf-iteration. Proposition 11.51: K+-weight alpha - 2 for every admissible alpha < min(a_K,
3).

**D268 (2026-10-26): verifier 113 seated; III.I''''''' verified, III.I'''''' proved.** The hundred-and-thirteenth
verifier found no major finding in Part III.I''''''' and confirmed the translated-background repair of the
centre-of-mass correction. Two minor findings are seated: the uniformity of the bounds now covers the null-infinity map
applied to L, and the continuity lemma counts order-2 terms at an admissible iota+-weight. Seven nits. The D266 repairs
are correct (one stale sentence fixed), so III.I'''''' is proved.

**D269 (2026-10-26): verifier 114 seated; III.I'''''''' verified, III.I''''''' proved.** The hundred-and-fourteenth
verifier found no major finding in Part III.I'''''''' and confirmed its design (motions only from the s1 row at iota+, a
closed motion index set, no new logarithms), the motion identity, the tf-iteration and the induction eliminating the
motions; two minor findings (the a priori step of the base level, a gauge-term derivative in the linearisation in the
parameters) and seven nits are seated. The D268 repairs to III.I''''''' are correct, so III.I''''''' is proved.

**D270 (2026-10-26): Part III.I''''''''' written (corrections #4, the operator P_4).** [Hin26] section 11.8 to Lemma
11.57 at n = 4: six row types, gauge towers from III.D''', the operator with every modification parameter, and its
linearisation in the exact form f = L m + r, the remainder of iota+-weight above 5 + eps_+ with no index set to track.
Theorem 11.59 is the next part; verifier 115 reads this part and the D269 repairs.

**D271 (2026-10-26): verifier 115 seated; III.I''''''''' verified, III.I'''''''' proved.** The hundred-and-fifteenth
verifier found no major finding in Part III.I''''''''' and re-derived its rows, towers, the row identity and the exact
linearisation f = L m + r with both weights of the remainder; two minor findings (the towers' index sets in E_ind, and
the strong K+-decay of h being needed also for the remainder) and seven nits are seated. At the non-rotating b_0 the
v1 coefficient space is 0. The D269 repairs to III.I'''''''' are correct (one residue seated), so it is proved.

**D272 (2026-10-26): Part III.I'''''''''' written.** The first half of [Hin26] Theorem 11.59 at n = 4: the parameter
exponents are fixed with log orders that grow with the real part, which closes the self-consistency of the source's
Remark 11.62; towers, joint injectivity, uniqueness of row expansions and forward Fourier tails are proved; and the
iota+-terms of u-exponent below 2 are solved in spacetime up to the K+-order 4 + eps_K, which (C5) makes possible, their
K+-terms identified as rows. The spectral half and the elimination follow as III.I'''''''''''.

**D273 (2026-10-26): Part III.I''''''''''' written.** The second half of [Hin26] Theorem 11.59 at n = 4: four Taylor
levels, a zero-energy solve with its expansion at each, the tf-model in its polyhomogeneous form at levels 1-2 and its
conormal form at level 3; the resolvent decomposed into physical pieces, so the augmented system is inverted only at
zero energy and at the last level; the K+-terms below alpha - 2 identified as the rows N_sigma by forward tails, the
mass producing the boost rows at lambda = 3; and the elimination (11.222) at K+ as one step from an admissible
alpha' in (2,3), a perturbation of the identity.

**D274 (2026-10-26): verifier 116 seated; III.I'''''''''' verified, III.I''''''''' proved.** The hundred-and-sixteenth
verifier found one major finding in Part III.I'''''''''': the log-order constant L_0 was asked to bound exponents up to
the real part 5, where (H3) feeds the rows' own log orders back into the sources, so no class could satisfy (H3). It is
repaired by bounding the log orders only below 2 lambda_sharp, where nothing depends on E_+, which is all that the
sources record. Three minor findings (E_par closed under +1, (H4) as a_I > 3 + eps_+, a sign in the forward-tail
lemma) and seven nits are seated. The D271 repairs are correct, so III.I''''''''' is proved. Seating this exposed a
gap in III.I''''''''''': the column terms were known at tf only conormally; a new lemma shows them polyhomogeneous at
b_0, and their exponents join the parameter exponents.

**D275 (2026-10-26): verifier 117 seated; III.I''''''''''' verified, III.I'''''''''' proved.** The
hundred-and-seventeenth verifier found one major finding in Part III.I''''''''''': the zero-energy data of the spectral
cascade are found for
each sign of sigma, and the boost data at the first Taylor level can differ between the signs, which the sorting of the
pieces at K+ ignored. A matching step on the time derivative, as in Part III.I'''''' and the source's own caveat, shows
the difference vanishes. Three minor findings (Proposition 5.1's range at the last level, a degree, and the transfer of
III.I'''''''' Proposition 4.1 to the corrections #4) and twelve nits are seated. The D274 repairs are correct, so
III.I'''''''''' is proved.

**D276 (2026-10-26): Part III.I'''''''''''' written.** Part 4 of [Hin26] Theorem 11.59 at n = 4: the forward solution
is a sum of towers of the zero-energy states, with partially polyhomogeneous coefficients, plus a conormal boost and a
conormal black hole parameter, modulo a remainder two orders better at K+, and its iota+ expansion has the index set
of the parameter exponents. The identification uses the equation rather than forward Fourier tails: below the order
alpha every K+ coefficient is a stationary solution of moderate growth, and those are exactly the Table 1.1 states,
the black hole parameters and the boosts, with no growing boost state and no early parameter term.

**D277 (2026-10-26): verifier 118 seated; III.I'''''''''''' verified, III.I''''''''''' proved.** The
hundred-and-eighteenth verifier found one major finding in Part III.I'''''''''''': two pieces cut off at the transition
face were filed as decaying fast at K+, and they carry zero-energy terms of orders 2 to 4; they are now expanded and
treated like the other zero-energy pieces. Six minor findings (profiles only conormal, two estimates in Lemmas 2.1-2.2,
the iota+ exponents of the columns, Step 0's row orders, and where the coefficients' exponents lie) and eleven nits
are seated, with three nits in III.I''''''''''', whose D275 repairs are correct. Preparing section 11.8.3 showed that
the source's Corollary 11.66 does not transfer verbatim at n = 4: its proof applies Theorem 11.59 at a background
with only 2 + eps_K orders of K+-decay, and the n = 4 argument reaches the order 4 + eps_K in one step that needs the
background to decay to that order. The route is recorded (ROUTES-OPEN 4.201).

**D278 (2026-10-26): Part III.I''''''''''''' written.** The expansion of forward solutions at K+ now holds at every
level between 3 and 4 + eps_K, not only just below 4 + eps_K. The source reaches its final decay rate level by level,
and records that the background needs only a little more than two orders of decay at K+; the n = 4 write-out had taken
one large step that needs four. Section 11.8.3 linearises at a background with only the weaker decay, so it needs the
intermediate levels. Below the order 4 the last level of the spectral cascade has a negative weight at zero energy,
which removes a step rather than adding one, and the two results it calls accept that weight as they stand. Sources
with the further iota+ exponents produced by differentiating the towers in the black hole parameters fit the existing
count of logarithms.

**D279 (2026-10-26): Part III.I'''''''''''''' written (section 11.8.3 at n = 4).** The parameters of the expansion at
K+ become arguments of the gauge-fixed Einstein operator, and the linearised equation at such an augmented point has, for
every source, a unique choice of the modification parameters after which the solution is the augmentation of new
parameters plus a remainder with the decay assumed of the background: the source's Corollary 11.66. The source takes
its earlier theorem at the augmented background. At n = 4 that background decays too slowly for the one-step route of
the earlier parts, so the forward solution there is taken as it is, and its decay is raised level by level with the
theory at the original background, the intermediate levels written in D278. The linearisation in the black hole
parameters needs the zero-energy states at nearby parameters, normalised by their leading terms.

**D280 (2026-10-26): verifier 119 seated; III.I''''''''''''' verified, III.I'''''''''''' proved.** Verifier 119 read the
expansion at every level and the repairs to the expansion at K+, and found one major gap. The index set E_sharp allowed,
below 2, log orders larger than those of E_++, so the enlarged sources below 2 could fall outside the class that the
spacetime phase indexes. E_sharp is now M below 2 and keeps the count K only from 2 up; every use was rechecked. A minor
gap above the order 4 is closed by taking eps < beta - 4. The two gaps it found in the plan for section 11.8.3 are
closed by III.I'''''''''''''' as written. All nits are seated. Next: verifier 120 on III.I''''''''''''''.

**D281 (2026-10-26): verifier 120 seated; III.I'''''''''''''' verified.** Verifier 120 read the absorption of the
expansion into the operator, and found one major gap. Near the non-rotating black hole the rotation states vanish, so a
slowly decaying rotation of the gauge was booked as a fast-decaying tower; at a rotating black hole nearby the same term
decays slowly, and the derivative of the operator in the black hole parameters lost half an order at the horizon. Such
terms are now carried as rows of all rotations, which never enter the metric near the horizon, and are fixed by the
expansion. Four minor points (the gain of the corrections at timelike infinity, the mechanism behind the towers near
b_0, the independence of the losses, a missing citation) and seven nits are seated.

**D282 (2026-10-26): Part III.J written.** The efficient parameterisation of [Hin26] section 12 at n = 4: a tuple of
data determines the metric perturbation and the modification parameters so that the augmented operator vanishes at
timelike infinity to the order 5 + eps_+ and decays at the horizon to the order alpha. In five dimensions the expansion
at timelike infinity starts above 3/2, so below 3 + eps_+ no two terms interact; each exponent is one linear model
equation, and the map is affine in the data, which makes it smooth and tame without further work. The source's map with
an initial solution and its Theorem 12.8 come next; two points for Theorem 12.8 are recorded.

**D283 (2026-10-26): Part III.J' written.** [Hin26] Theorem 12.8 at n = 4: every solution of the linearised equation
that the forward theory produces is the derivative of the parameterisation at suitable data, so the parameterisation
describes the linear solutions exactly. A gap between the decay at timelike infinity of the linear solutions and that of
the nonlinear class closes: no exponent lies between the two orders, so the spectral construction does not change as its
threshold approaches the larger one. Still open: the tame form of the estimates, and the linear theory away from the
reference black hole.

**D284 (2026-10-26): verifier 121 seated.** Verifier 121 read the repairs of D281 and found them sound but for one step:
the last step of the expansion theorem invoked a uniqueness that the enlarged parameter space no longer has, since the
rotation coordinates stay free until the expansion fixes them. The rotation-row terms are now moved into the source, and
the earlier theorems are applied with the original parameters, where their uniqueness holds. The rotation rows are made
a separate index set, the coefficients of the expansion are shown to be determined by the solution through dual
functionals, and six nits are seated. Next: verifier 122 on Parts III.J and III.J' and these repairs.

**D285 (2026-10-26): verifier 122 seated; III.J and III.J' verified.** Verifier 122 read the two parts of the efficient
parameterisation and the repairs of D284, and found the repairs sound. Its one major finding: at a rotating black hole,
a slowly decaying rotation term of the expansion, at the exponent 2, would leave the square of itself in the operator
with too little decay at the horizon. Such terms are now carried by the rotation rows as well, which never enter the
metric near the horizon, so every coefficient left in the expansion decays fast enough at every nearby black hole. Three
minor points and ten nits are seated. Next: verifier 123 on these repairs, while the tame estimates are written.

**D286 (2026-10-26): Part III.J'' written: tame estimates.** The source asserts that the tame form of its first linear
estimate propagates through all of its section 11, and states the tame estimate of the linearised solution maps without
proof. Here it is proved at the reference black hole: a calculus of tame families, the elementary maps (forward
solutions, coefficients of the background, model inverses at every finite order with a fixed loss) and an inventory of
every construction. One model map, the high-frequency part, loses derivatives in proportion to the order unless the
trapping is strongly admissible; that is proved at the reference black hole only, so the tame form near it joins the
open linear theory at other black holes. Next: verifier 124 on this part.

**D287 (2026-10-26): verifier 123 seated; III.I'''''''''''''', III.J and III.J' proved.** Verifier 123 read the repairs
of D285 (the rotation rows extended to the exponents of real part 2, and the minor points of verifier 122) and found
nothing of weight: seven nits, all seated. The absorption of the expansion into the operator and both halves of the
efficient parameterisation are now proved at the reference black hole. Next: verifier 124 on the tame estimates.

**D288 (2026-10-26): Part III.C' written: the exterior solution and its partial polyhomogeneity.** The source's sections
5.4-5.5 at n = 4. The exterior domain is shown spacelike with the weights at null infinity shifted by one half. The
exterior solution is stated as the output of Part IV, which writes out the exterior estimates. The expansions at
spacelike and null infinity are derived. At n = 4 the perturbation enters the operator at null infinity only half an
order below the leading part, so the equation is integrated directly, slot by slot, and the radiation fields need not be
subtracted: the obligation left by III.C is settled. Next: verifier 125.

**D289 (2026-10-26): Part III.C'' written: boosts and gauged Cauchy data.** The source's sections 5.6-5.7 at n = 4. A
boosted Kerr metric is shown to lie in the perturbation class of III.C on the exterior domain, after the past slab of
that domain was made steeper so that it stays where the initial-value cut-off is 1; that settles the obligation III.C
left open. The exterior solution is pulled back by boosts in a gauge that is cut off near the initial surface, and
gauged Cauchy data are built. At n = 4, data in Boyer-Lindquist form need no logarithmic terms. One misprint in the
source's support condition is recorded. Next: verifier 125.

**D290 (2026-10-26): verifier 124 seated on Part III.J''.** Two major findings. The spaces of the linear theory are
defined with every decay rate read 'minus an arbitrarily small loss', so at a fixed order they are not Banach spaces,
which the Nash-Moser theorem of II.G needs; and the cited statements did not name the norm in which the background is
small. The second is settled: every part's 'small' is smallness in one fixed norm. The first is repaired as far as it
goes: the spaces are taken at a fixed loss and the estimates stated so. That exposes a real gap. The solution maps are
shown to take a source at one loss to a solution at a larger loss, while the forward map gains nothing in the decay
rates; Nash-Moser needs both on one pair of scales. The source states its linear estimate with no loss in the rates. At
n = 4 this is now open as (J''4), and the next part proposes to remove the loss after the fact, face by face. Six minor
findings and seven nits seated.

**D291 (2026-10-26): verifier 125 seated on Parts III.C' and III.C''.** One major finding: the boost theorem claimed
that the boosted solution is the pullback of the unboosted one by pulling back the whole gauge-fixed equation, but the
gauge term is built from a fixed 1-form that boosts do not preserve. The claim holds for data satisfying the
constraints, where both terms of the equation vanish near the initial surface; it is now stated and proved so, and the
same gap is recorded in the source. Eight minor findings: a commutator bound too weak at null infinity (the true bound
uses that the leading part commutes), the last integration round, two misprints (one in the source), a corrupted
formula, a sign in the time function, a boost size that depended on the radius (fixed by doubling the radius), and two
steps of the boost theorem's proof made explicit. Next: verifier 126 on the repairs of D290 and D291.

**D292 (2026-10-26): verifier 126 seated; the exterior parts III.C' and III.C'' are proved.** The verifier read the
repairs to the tame estimates and to the two exterior parts and found every earlier finding resolved, the open problem
of the weights stated accurately, and no new major finding. Three minor findings on the tame estimates are seated: the
loss of the input may a priori depend on the order, which is now said and put into the open item; the last continuity
inputs are traced to one fixed norm; and the decay losses at the black-hole face must be sorted into margins and
logarithms before the next part treats them. Next: the exact-weight part.

**D293 (2026-10-30): the exact-weight part is written.** The linear solution maps had been shown to lose an arbitrarily
small amount of decay between source and solution, which the Nash-Moser scheme cannot absorb. The new part shows that
every loss reaching a final weight can be avoided. One is an artefact of writing logarithms in the time coordinate
instead of the defining function of the face; three come from pointwise bounds, which are re-proved in L^2; the rest
are margins chosen with room. Under new conditions that each exclude finitely many weights, the solution maps act at
the weights the source states, and the tame estimates hold on one pair of scales. Verifier 127 reads it.

**D294 (2026-10-30): uniformity near the reference black hole.** The linear theory had been proved for the
non-rotating reference black hole only, because two inputs were missing at nearby parameters. The first was that
high-frequency waves near the trapped photon orbits decay with an arbitrarily small loss at every nearby black hole.
This now follows from a frame built from the null geometry alone, which works at every parameter where the source used
a frame special to Kerr. The second was that the forward-solution estimates hold uniformly as the black hole varies.
The model operator at future timelike infinity turns out not to depend on the black hole at all in five dimensions,
and the rest is continuity and compactness. The linear estimates therefore hold near the reference black hole,
uniformly and continuously. What remains is to rerun the later linear parts at a rotating base point.

**D295 (2026-10-30): verifier 127 seated; the tame estimates are proved.** The verifier confirmed the repairs to the
tame estimates, so that part is proved. In the exact-weight part it found one gap. Where future timelike infinity
meets the black-hole face, the decay at both faces had been shown separately but not jointly. That needs a fourth
re-proof of a pointwise bound in L^2, not three as D293 said, and the new lemma supplies it. Three smaller corrections
are seated: a remark had overstated what the time-coordinate convention rules out; the tame corollary now explains why
the steps left with small losses do no harm; and one of the new conditions is a smallness bound, not a finite
exclusion, while another is vacuous.

**D296 (2026-10-30): the exact-weight part is proved.** The verifier read the repairs to the exact-weight part and
found them correct, so it is proved: the solution maps lose nothing in the decay weights at the reference black hole.
It also read the uniformity part and found no major gap. It had four smaller points, all now seated. The constants are
uniform for every order of regularity by compactness. The neighbourhood of the reference black hole is now chosen
after the constants it must respect, not before. One step at future timelike infinity is run with the reference
operator. One condition on the orders is checked at the nearby black holes too.

**D297 (2026-10-30): the linear theory away from the reference black hole.** The chain of parts that builds the solution
maps was written for the reference black hole, but the nonlinear iteration moves the black hole's parameters. A new part
carries the chain to every nearby black hole. One thing does not carry over by perturbation. At the reference black hole
every rotation is a symmetry, so rotations produce no terms; at a rotating one they do, and those terms cannot be
removed the way the others are. As in the source, they are carried by rows already built for the purpose, with their
coefficients read off from the construction itself. A list of every place the chain used the reference black hole
backs the transfer; the part says plainly that this list comes from a search.

**D298 (2026-10-30): the uniformity part, second reading.** The verifier read the repairs to the uniformity part and
found no major gap. It had two smaller points, now seated. The order in which the neighbourhood and its constants were
chosen was still circular as written. And one smallness condition did not cover every time slab it was used on. Both
are repaired the same way: the estimates on slabs are applied to the nearby black hole's own operator, whose constants
vary continuously with the parameters, so the condition is no longer needed.

**D299 (2026-10-30): the uniformity part is proved; the base-point part needs one repair.** The verifier read the
repairs to the uniformity part and found them sound, so it is proved. It also read the new part on nearby black holes
and found one real gap. At a rotating black hole the rotation terms decay more slowly than at the reference one, slowly
enough to fall below the decay levels at which the other terms are removed one by one. They therefore cannot wait until
the end, as the reference case lets them. The repair treats them as ordinary terms of the levels they fall in, with
their sizes read from the construction, and removes them together with the rest. At a rotating black hole the result is
unique only once those sizes are fixed this way; the later parts never needed more. Four smaller points were repaired
too. One is a sign. Another is a small mismatch between objects built at the nearby black hole and corrections built
at the reference one. Its size is controlled, and the one estimate it rests on is marked for the next reading.

**D300 (2026-10-30): the nonlinear theorem is written, pending Part IV.** The last part of the black-hole chain is now
on the page: the step that turns the linear theory into the nonlinear stability result. It runs the iteration that
corrects an approximate solution again and again until it is exact, starting from a solution near the initial
surface. It then shows that the gauge condition, imposed by hand, holds automatically, so the result solves Einstein's
equations and not just a modified version of them. Three places needed more care than the source gives them. The
early solution was built in a slightly different gauge from the later one, and the two only match where a certain
cut-off equals one, so the cut-off is adjusted to make them match. The iteration's bookkeeping of where each term lives
needed conditions on every part of the unknown. The boost direction has to carry the early solution along. The theorem
still rests on Part IV, the exterior estimates, which is not yet written; this part says exactly what it needs from
there.

**D301 (2026-10-30): the exterior estimates begin.** The last unwritten input of the chain is the analysis far from the
black hole, near the null infinity where gravitational radiation escapes. This first instalment sets up the
geometry there and proves the basic energy estimate. In five dimensions two things change: the conjugation that
removes the first-order term uses a different power of the radius, and the wave operator acquires a positive constant
next to the angular Laplacian. The constant only helps, so the source's estimate goes through unchanged. The estimate in
the far region before radiation arrives, which the source takes from an earlier paper, is written out here.

**D302 (2026-10-30): the base-point part, second repair.** The verifier found the earlier repair sound except for one
step. The argument that the elimination at a nearby black hole is a small perturbation had borrowed a continuity
statement proved by comparing with the reference black hole. Near the final black hole that comparison is too crude.
The smallness is now shown directly: every quantity involved is bounded uniformly, and the only terms that couple the
unknowns are themselves small. The small mismatch between objects built at the two black holes is redefined so that
it decays fast enough near the black hole, and where its decay at late times lies is now settled.

**D303 (2026-10-30): the exterior estimates, second part.** The linearised equation near null infinity is put in the
form the energy method needs, with the coupling between its components given by a constant matrix whose diagonal is
non-negative. One finding: the earlier part had placed the error terms in a class that loses two powers of the angular
weight, and a finer count repairs it. The energy estimate and its tame form are proved for the whole system by choosing
an inner product on the tensor bundle in which the coupling between components is small.

**D304 (2026-10-30): the nonlinear theorem, first repair.** The verifier found three structural gaps in the nonlinear
theorem, each present in the source as well. The right inverses keep their supports only at base points that already
vanish below the level, and the iteration theorem now asks for no more than that. The boosted initial family was
placed on the wrong image of the initial region. And the support classes were defined by a time function along whose
levels the expansions at null infinity cannot be split; they are now defined by the standard time function. The region
near null infinity at bounded time is now posed after the compact part, since its points depend on all of the data.
The exterior estimates of the earlier part had three smaller gaps, now closed.

**D305 (2026-10-30): the exterior solution.** The exterior solution is now proved at the level of the statement used
later. The equation near null infinity is integrated along its two families of curves, the Cauchy problem near spatial
infinity is solved in both time directions, and the sharp decay is recovered in two rounds: in five dimensions every
coupling that brings the radiation of one component into another is of lower order. The nonlinear solution follows
from the iteration theorem, and the cut-off gauge changes nothing where the fine structure is used.

**D306 (2026-10-30): the slab near null infinity.** The region near null infinity at bounded time beyond the exterior
domain is now solved. Its past boundary would have included a surface that touches null infinity and becomes null there,
where no Cauchy problem of the needed kind is available; so the region is solved together with the exterior domain,
from the initial surface and from a compact surface on its inner side, neither of which reaches null infinity. The
boosted background is checked in coordinates shifted in time, which the stationarity of the black hole allows.

**D307 (2026-10-30): constraint damping, first part.** The constraint propagation equation of the gauge is shown to
have no growing or oscillating modes and an invertible stationary operator, given the solvability theorem of the next
part. The five-dimensional inputs (the algebra of the damping term with its five-dimensional trace weight, the decay
rates at infinity for every small parameter, the damping form on the black hole, the horizon threshold) were computed
exactly earlier and are now assembled into the proof. The stationary operator's invertibility is obtained from an
estimate for the adjoint problem, which avoids an index count.

**D308 (2026-10-30): constraint damping, second part.** The solvability theorem for the constraint propagation
equation on weighted spaces, on which the first part rested, is proved in five dimensions for the black holes near
the reference one, with one small parameter threshold for all of them. The source's chain of microlocal estimates is
written out with each five-dimensional input named: the compactification with three-sphere fibres, the volume
density, the causal character of the time functions (exact in Kerr-Schild time), the damping algebra and the damping
form. Three families of propagation estimates the source leaves to the reader are stated and proved, and the order
in which the estimates feed each other is listed step by step. One overstated sentence of the first part, about where
a positivity holds, is corrected without changing any conclusion.

**D309 (2026-10-30): the hundred-and-thirty-third reading.** The reader found one real gap. The nonlinear argument had
been moved onto a time function whose causal margin near null infinity is too thin to survive the perturbation, so a
uniqueness step could fail there. It is moved back onto the time function built for that purpose, whose margin is
robust, and the cost of doing so, half-integer powers at null infinity, is shown to stay inside the function spaces.
Eight smaller gaps are closed: a cut-off that could not exist as specified, a backward problem with an inflow
boundary, a bound that held at high levels only, norms that were too weak, and the uniqueness statements made precise.
The exterior's first estimate part is now proved, and its second and third parts verified.

**D310 (2026-10-30): constraint damping, third part.** The last property the constraint propagation equation needs is
now proved in five dimensions: its behaviour at the transition between zero and nonzero frequencies, which is governed
by an exactly scale-invariant model problem on flat space. The model is shown to be invertible, first by counting
(its index is zero, because the number of exponents that cross a line when the damping is switched off matches on
both sides, two, three and one in the three families of harmonics on the three-sphere), then by solving the model's
wave equation in spacetime with weights that exclude any stationary solution. With this, all four properties of the
constraint damping that the stability proof uses are proved, given the dynamical facts about the black hole.

**D311 (2026-10-30): a margin restored.** The hundred-and-thirty-fourth verifier read the constraint damping parts and
found one error of substance: in five dimensions a time-independent function needs slightly more decay to be square
integrable over the region than the write-out allowed for, so the step that proves the zero frequency operator onto
was one unit short at the damping strength the proof fixes. The repair applies the same estimate at a weight one unit
weaker, where the decay that the exponents guarantee suffices; the source keeps the same margin. Two smaller gaps in
the spacetime estimate, a geometric condition used outside the region where it was proved and a limit taken without a
continuous trace, and one in the slab's definition, are closed. Three earlier parts are now proved.

**D312 (2026-10-30): the constraint damping proved.** The hundred-and-thirty-fifth verifier read the last constraint
damping part, the scale-invariant model at the transition between frequencies, and found no error of substance: three
gaps with evident repairs (a parameter interval misstated, the index shown independent of the choice of function
spaces only for the kernel and not for the cokernel, and a thin strip missing from one chain of estimates). It also
confirmed every repair of the previous round. With this, the exterior estimates, the nonlinear theorem near null
infinity and the first three constraint damping parts are proved; the fourth awaits a reading of its repairs.

**D313 (2026-10-30): the gluing, written out.** The step that attaches an arbitrary small perturbation of the black hole
to an exactly known rotating, moving black hole far away is now written out in five dimensions. The published argument
works in any dimension except for one ingredient, which it names as missing: that the conserved quantities of the
rotating, boosted and translated family, energy, momentum, angular momentum and centre of mass, can be prescribed
freely near those of the static black hole. That is proved here by computing how each changes with each parameter, a
calculation that symmetry reduces to four numbers. In five dimensions the decay of the fields is fast enough that the
symmetry condition the published proof imposes on the data at infinity is not needed.

**D314 (2026-10-30): the geometry the estimates assume.** Many earlier parts assumed facts about how light moves near
the five-dimensional black hole: that the horizon traps rays at the right rate, that there is exactly one unstable
photon sphere, and that every other ray falls in or escapes. These are now proved for the static black hole. The
photon sphere sits at the square root of twice the mass parameter; the rays that approach it are found in closed form;
and a single quantity, the radial momentum times the distance from the photon sphere, increases along every ray except
those on the sphere itself. That quantity is what will carry the conclusions over to slowly rotating black holes.

**D315 (2026-10-30): the gluing checked.** The hundred-and-thirty-sixth verifier read the gluing part and found that it
uses nothing special to three dimensions, and that the conserved quantities of the rotating black hole family were
computed correctly. It found three gaps with evident repairs, the most substantive being that the published method
projects with respect to the perturbed geometry rather than the flat one, which changes which finite set of directions
must be matched. The last constraint damping part is now proved.

**D316 (2026-10-30): the horizon of the rotating black holes.** The facts about the horizon proved last time for the
static black hole are now carried over to the slowly rotating ones. The horizon of a rotating black hole in the
coordinates the proof uses is located exactly, by an identity checked symbolically, and the properties the estimates
need there survive a small rotation because they are strict inequalities on a fixed compact set. The photon sphere is
harder: a general perturbation argument would give its shape only with limited smoothness, so it will be treated
through the special conserved quantity that rotating black holes in five dimensions possess.

**D317 (2026-10-30): the static black hole's dynamics checked.** The hundred-and-thirty-seventh verifier read the
dynamical part at the static black hole and found no major gap. It found three minor ones: a quantity attached to the
choice of time was carried between two time functions without proof (it agrees on the trapped set, which is all that is
used); one of the two incoming sets at infinity was overlooked in a limit argument, which is now read off directly with
explicit uniform bounds; and a lemma assumed both time coordinates timelike where one is null. All are repaired. It also
read last time's repairs to the gluing part and found them correct, so the gluing part is now proved.

**D318 (2026-10-30): the static black hole's dynamics proved.** The hundred-and-thirty-eighth verifier read the horizon
part for the rotating black holes and found three minor gaps: that the hypotheses survive the change of coordinates
which pins the horizon was asserted rather than shown, a rescaled flow was defined only near the horizon's conormal set
but used everywhere, and one step that keeps a curve from returning was argued wrongly. All three are repaired. It also
read last time's repairs to the static case and found them correct, so that part is proved.

**D319 (2026-10-30): light trapped around the rotating black holes.** The last dynamical facts the estimates need are
the behaviour of light rays near the rotating black holes: where they can orbit, how fast nearby rays peel away, and
where every other ray ends up. Light rays in the five-dimensional rotating black hole have a hidden conserved quantity,
and the rays separate into a radial motion and an angular one in the very coordinates the proof uses, which a 40-digit
check confirms. The radial motion is governed by a polynomial that, near the static black hole, stays convex, so rays
can orbit only on one surface near the photon sphere, and that surface and its escape routes come out in closed form.
The rate at which rays spread along the orbiting surface is bounded by the integrability of the angular motion: the
special orbits are all stable oscillations, as for the Kerr black hole's equator.

**D320 (2026-10-30): the parameters fit together.** The proof leaves many numbers to be chosen: how strongly the
constraints are damped, how the gauge is modified near the horizon and at infinity, the decay rates, the size of the
neighbourhood of the static black hole. Each part says how small or large its numbers must be. A new part lists every
such condition with where it is stated and shows they can all be met at once, by choosing in an order where each bound
depends only on what was chosen before. It also confirms that the one gap left open in the mode-stability part was
closed by a later low-frequency argument.

**D321 (2026-10-30): the trapping part checked.** An independent reader went through the part on the trapped light rays
and the global behaviour of light near the black hole, recomputing the separation identities and the rates by hand. No
major gap. One minor one: a light ray outside the horizon that approaches it forever without crossing had not been ruled
out. It is now: near the horizon's radial set a quantity grows along every forward ray, so a ray cannot settle there.
Thirteen smaller notes (notation, constants, the order of a few quantifiers) are repaired, and in the horizon part the
transported inner product now carries the Jacobian of the diffeomorphism, which makes an identity exact.

**D322 (2026-10-30): the settling theorem assembled.** The last part of the proof puts the pieces together into the
paper's Theorem 4. In the symmetric class: after the shell, the record's solution is a small smooth perturbation of the
final black hole. Its data on the initial surface of the nonlinear theorem are glued, keeping the symmetry, to an exact
black hole far out. The nonlinear theorem, run so that every step respects the symmetry, then shows the solution settles
to a non-rotating black hole at rest. Without symmetry the theorem now covers perturbations in the nonlinear theorem's
own data class. Writing it out found that the paper's version without symmetry claimed too much: gluing a general
perturbation to an exact solution far out changes its late-time behaviour near the hole, so it only shows the glued data
settle. It also found that the data must decay with polyhomogeneous terms to third order, which the parameter part had
not recorded; that part is repaired.

**D323 (2026-10-30): the assembly checked.** An independent reader went through the assembly of the settling theorem,
the parameter part and the trapping repairs. No major gap. In the symmetric run, three steps needed care: the symmetry
argument now covers the actual symmetry group, not only the full rotation group; the black-hole-dependent ingredients
are averaged as whole families; and the nested cut-off functions are chosen symmetric directly, since averaging them one
by one could break their nesting. In the parameter part, the order of choices had become circular after the last change:
one decay rate must now be chosen after the data classes. The trapping and horizon parts are now proved: the reader
found every earlier repair correct.

**D324 (2026-10-30): the assembly proved.** A further reader checked the repairs to the assembly and the parameter part
and found them correct, so both are now proved. It also re-checked two older parts left at the verified stage, the
spherical harmonics on the three-sphere and one part of the cone analysis, re-running their checks, and found their
repairs correct: both are now proved. In the paper, the settling theorem's quantifiers now come in the right order: the
data class and the decay rate are fixed first, and Theorem 1 is taken at a high enough order on an enlarged domain. The
rate is stated as just below the earlier value everywhere it appears.

**D325 (2026-10-30): the record made consistent.** Twenty-three parts had been proved on the record while their own
status lines still said written or verified; each now opens with the stage reached, the date and the reader, as the
record has them. Eight wrapped lines in the first three parts, all from early sessions, began with a vertical bar and
are rewrapped; nothing in their mathematics changed. A reader is checking the six oldest parts still at the verified
stage, and the paper's restated settling theorem.

**D326 (2026-10-30): two more parts proved.** A reader checked the repairs to the six oldest parts still at the verified
stage, those on the dynamics of the stationary model, the operator classes, the trapped sets of perturbed metrics, the
microlocal regularity with and without b-regularity, and the energy estimates, together with the paper's restated
settling theorem. No major gap; the earlier repairs hold, the horizon coupling of the b-regularity part included. The
dynamics part and the regularity part without b-regularity, with wording points only, are now proved. Four parts had one
smaller point each, now repaired: the trapped-set part had stated an inclusion of regions the wrong way round, and now
starts its construction at a later time that the region does contain; the energy part had inferred that an operator
annihilates a function from where its singularities lie, which does not locate its kernel in time, and the operator is
now built with its kernel near the diagonal, as the regularity part already does; a parity was misnamed; and a stale
sentence contradicted a correction. In the paper the decay rate's quantifier now comes before the smallness it governs.
These four parts are proved once a reader confirms the repairs.

**D327 (2026-10-30): two searches replaced by proofs.** A further reader confirmed the last repairs to the operator
classes, the b-regularity part and the energy part, which are now proved, and found one repair to the trapped-set part
incomplete: the construction's start time had been moved, but two sections before it still began at the old time, where
the metric need not be defined. They now begin at the new time too. Two smaller points in the assembly and the paper are
repaired: the settling theorem's statement now names the decay rate among the things its constants depend on, and the
paper says where the decay parameter is chosen. Of the three places where the write-out still rested on a search of its
own text, two are now proved by complete enumeration. Where the parts use the constraint damping parameter, a script
lists every line that can use it, 175 in 26 parts, and classifies each: the damping theorem is applied at one fixed
value only. Where the energy and regularity parts were said not to use a triangular structure assumed of the operators,
a second script lists every line that names the objects that structure is about, 104 in five parts: none uses it. Each
script fails if a line appears that it does not list. The third search, the transfer of the linear theory to rotating
black holes, rests on reading about eight thousand lines, and is next.

**D328 (2026-10-30): the damping argument restated.** The reader of the last repairs found them sound but for three
points. The trapped-set part's new start time had not been carried into the regularity part's setting, which still began
at the old time; it now begins at the new one, and the start time is doubled so that it lies inside the region where the
metric is defined rather than on its edge. The trapped-set part is now proved. The enumeration for the damping parameter
reached the right conclusion from a premise that was too narrow: the damping theorem's content also reaches the parts
through conditions and results derived from it that do not cite it by name. The argument now rests on what any use at
another value would need, an operator with a different damping parameter, which can be written only through that
parameter; the script now also catches a citation split across a line in the other direction, and checks that no
rescaled damping operator occurs. Both scripts now key their classifications to the text of each line rather than its
number, so that an edit elsewhere in a file no longer breaks them while a changed line still does. The reading of the
transfer to rotating black holes has begun with its first batch.

**D329 (2026-10-30): the census read line by line, and what the search had missed.** The transfer of the linear theory
from the static black hole to nearby rotating ones had rested on a search of the text for the static black hole's name.
It is now being read line by line in five batches, every use of the base point recorded with what supplies it at a
rotating one. The first two batches are in. The first found what the search could not: an identity in the boost part
that holds only because the static metric is Ricci flat in a transition region, where the background at a rotating base
point is not. The identity there carries an error of the size of the rotation, and the boost parameter is now controlled
by a direct bound in the size of the data, the boost and the rotation rather than by continuity at a fixed black hole.
The fifth batch found one theorem, at exact weights, that the transfer used but never stated at a rotating black hole;
it is now stated, with its reasons. Smaller points from both are seated, among them a superseded remark that a trapping
bound shrinks with the order. The three middle batches are still being read.

**D330 (2026-10-30): the census read through, and two more gaps.** The three middle batches of the reading are in, so
every line of the linear theory's parts has now been read for its uses of the static black hole. The second batch found
the parameter identities, the companions of the boost identity for the mass, the rotation and the centre, exact only at
the static black hole, for the same reason as the boost: in a transition region the background interpolates between the
static and the rotating metric, and the correction terms are built from the static one. Each identity now carries an
error of the size of the rotation, and the first level of the elimination is bounded directly rather than by continuity.
The third batch found that the expansion lemmas used, without saying so, that the rotation state vanishes at the static
black hole. At a rotating one the rotation state is a combination of the mass and translation states, one lemma's
conclusion fails, and the expansion now removes the rotation content through the rotation rows rather than through an
antiderivative, with no map inverted. The fourth batch found no major gap, only that nothing stated the reality of the
objects at a rotating black hole; it is now stated, with its reason. The smaller findings of all three are seated, and
the transfer theorem's census is now the reading itself, not a search. One reader takes the repairs of both rounds next.

**D331 (2026-10-30): the repairs read, and the rotation state at a rotating black hole.** One reader went through the
repairs of the last two rounds. The boost repair, the parameter repair and the corrected start time of the microlocal
part were found correct, the last of which proves that part. The expansion's repair was not: it removed the rotation
content together with a translation part, which it then put one order too low. That part is in fact zero. The antipodal
map of the four spatial directions is a rotation by half a turn in both planes of rotation, so it is an isometry of
every five-dimensional rotating black hole; translations are odd under it and rotations even, so the rotation state at a
rotating black hole is a change of the black hole's parameters alone, with no translation part. With that, the
expansion's repair needs only the rotation rows. Two smaller points: a comparison of two parameter maps is now stated
for the sources on which each is defined, and the argument that the damping parameter is used at one value now covers
the damping's other constants, fixed once, with a second enumeration that checks it.

**D332 (2026-10-30): VI.C proved; the parity argued from the constructions.** A reader went through the last round of
repairs and the paper's new account of the write-out. It found the repairs correct in substance: the antipodal map is a
symmetry of every rotating black hole here, the rotation state is a change of the black hole's parameters alone, the
expansion is back at its exponents, and the comparison of the parameter maps is now sound. But the written reason for
the parity was wrong. It cited a matrix of interior pairings as if it fixed a state by its leading terms, and it skipped
the gauge correction of the parameter state. The parity is now argued from how each state is built: each is a Minkowski
1-form of definite parity corrected by an inverse that commutes with the symmetry. The part on the parameters, with nits
only, is proved. The paper's account was found to match the record, but for a line count, 7,577 rather than the planning
estimate of 8,055, and a claim that the write-out uses no census at all, which now says no census of the source papers.
One more reading of the parity argument and of the paper remains.

**D333 (2026-10-30): every part proved.** A reader went through the parity argument, now built from the constructions of
the states, and the paper's account of the write-out, and found them correct. With that, every one of the seventy-four
parts of the five-dimensional write-out is proved: written in full, read line by line by an independent reader, its
findings repaired and the repairs read again. The censuses that once carried the companion papers to five dimensions,
and the three searches inside the write-out itself, are replaced by proof: the first by the write-out, two of the others
by enumerations that fail on any line they do not list, and the third by a reading of every line. The paper now says so,
with its account of the write-out carried through all seventy-four parts.

**D334 (2026-10-30): the linear statement, written.** The paper's section 8.2 lists the linear level of settling as
deduced: the decay of the metric in a Regge-Wheeler-type gauge from [KI03] and [HKW18], and in the harmonic gauge by
Hung's route in five dimensions. Part VIII (proof5/PART-VIII-LINEAR.md) proves it in the gauge of the nonlinear
problem, as the linearisation of III.K at the Tangherlini data. Every linearised data set in III.K's class has a
linearised vacuum development that settles to a linearised Myers-Perry metric at the rate of Theorem 4; in the class,
to a change of mass alone. Nothing new is estimated: the linear Cauchy problem near the initial surface, III.K's right
inverse at the zero perturbation, and the Bianchi identity linearised at a Ricci-flat metric. What it does not assert:
that a linearised solution given in another gauge differs from this one by a linearised diffeomorphism (Remark 2.4).
Written; to be read.

**D335 (2026-10-30): the linear statement, verified.** A reader went through Part VIII and every part it cites and
found no step that fails, and nothing claimed beyond what is proved. One gap in a justification: the linearised
constraints were carried to the initial surface by differentiating along a family whose second derivatives the proof
did not control; the argument now differentiates along the straight line through the background, using the first
conclusion of the same lemma. Six small corrections are made: an operator's name, a citation, the order of quantifiers
in the rate, the classes in which the initial solution is unique, a one-sided extension, and the wording about the
boost. To be read.

**D336 (2026-10-30): the linear statement, proved.** A second reader went through the repairs to Part VIII and found
them correct, with three textual corrections, now made. So the linear statement of the paper's section 8.2 is proved:
every linearised data set in Hintz's class has a linearised vacuum development in the gauge of the nonlinear problem
that settles to a linearised Myers-Perry metric at the rate of Theorem 4, and in the class to a change of mass alone.
The paper's sections 8.2, 8.8 and 9 now say so; the deduced routes in other gauges stay beside the proof. The other two
things the paper lists as not proved stay so, for the reasons recorded in ROUTES 4.257: evaluating lambda_1 and delta
needs every constant of the write-out made explicit, and the physical wavelengths are a large-data problem without a
small parameter.

**D337 (2026-10-30): the feasibility study begun; the Drive paper read.** M asked for a feasibility study of the
certified computation at 10 l5, and pointed to a new paper in the Drive folder as possible guidance on making lambda_1
and delta evaluable. The study's first phase (CERTIFY-10L5.md): the a posteriori theorem the record pointed to, [Wu26]
Theorem 2.2, gives the right structure but no usable constants; the class keeps the characteristic structure of the
double-null gauge in five dimensions (dnull5.py, computed exactly); at 10 l5 the data are one broad pulse, so the
computation is easy and the analysis is hard; ball arithmetic is available and fast. The deciding questions are whether
a double-null evolution reaches the end of the domain, and whether a certified linear constant stays near the measured
one; the first is next. The Drive paper is a three-page programme on the cosmological constant with no proofs and no
explicit constants; it does not help with lambda_1 and delta, which reduce to III.K's Nash-Moser threshold and so to
every constant of the linear theory (ROUTES 4.260).

**D338 (2026-10-30): lambda_1 and delta reduced to named constants; the sites where numbers are lost, listed.** M asked
for deep research on methods of evaluating constants that come from compactness, contradiction or Fredholm arguments,
and then for the proof. Methods found at source (EFFECTIVE-CONSTANTS.md section 1): verified inverse-operator norms by
a Schur complement and a Neumann series (Sekine, Nakao and Oishi); proof mining, which replaces arguments by sequences
with finite covers (Ferreira, Leustean and Pinto); validated Taylor models for black-hole ODEs (Goldstein and
Jejjala). Proved from proved parts (section 2): II.G's Nash-Moser threshold is an explicit formula, and lambda_1 and
delta are explicit functions of a finite list of constants. A first reader confirmed the first half and found the
second incomplete: three smallness thresholds of the nonlinear step were missing, the loss d is itself not yet a
number, and lambda_1 was badly defined. All of it is repaired, and is to be read again. The ledger
EFFECTIVE-LEDGER.tsv lists 165 sites in proof5, 35 of which hide a constant; they sit mostly in the linear theory's
foundations. A number would need those constants made explicit with certified computation at Tangherlini: a programme
of the size of the linear write-out itself (section 5). The feasibility study's solver design is recorded
(CERTIFY-10L5.md section 6a).

**D339 (2026-10-30): the reduction read twice more; the thresholds defined rather than listed.** Two more readers went
through the reduction of lambda_1 and delta. Each confirmed the previous repairs and each found smallness conditions
still missing from the list: first those the nonlinear step takes from the exterior and slab solutions it imports,
which are two more Nash-Moser arguments; then three more inside statements it applies. A list made by hand had now
been incomplete three times. So the reduction now defines the two remaining thresholds directly, as the largest radius
and the largest data size at which every smallness condition of the nonlinear step holds. They are positive because
there are finitely many. The list of their parts is kept beside them as an inventory, marked as not claimed complete,
for the work of making each part a number. To be read.

**D340 (2026-10-30): the reduction's last two thresholds fixed as a pair.** A fourth reader found the chain from the
nonlinear step to lambda_1 and delta correct, but the definitions of the two remaining thresholds ill-posed: some
smallness conditions involve the data and the unknown together, and some thresholds on the unknown change with the
data. The reduction now fixes a pair, a data size and a radius at which every such condition holds, and takes it from
the nonlinear step's own proof, which shows that one exists. It also says plainly what this does not give: those two
numbers are defined by the proof's hypotheses, not computed. To be read.

**D341 (2026-10-30): the pair's existence argued from the proof itself.** A fifth reader accepted the definition of
the pair and found the argument for its existence leaning on a sentence the reduction itself calls loose. The
argument now runs through the nonlinear step's own quantifiers: the Nash-Moser theorem is applied on a ball of fixed
radius on which the right inverses must exist, the radius is uniform over small data, and the remaining conditions
hold after shrinking both. The given parameters of the final assembly are added to the list. To be read.

**D342 (2026-10-30): the radius's lower bound stated.** A sixth reader found the existence argument nearly valid: it
needed the radius of the Nash-Moser step to be bounded below uniformly over small data, which the record implies but
the reduction had not said. It follows from the record's own claim that the Nash-Moser threshold is uniform, since
that threshold falls as the radius falls. Stated, with three small corrections.

**D343 (2026-10-30): the reduction read a seventh time, with no major finding.** The last reader found the existence
argument valid up to one clause (the constants of the estimates may be taken at least 1, which makes the lower bound
on the radius uniform), now added with two small corrections. The reduction of lambda_1 and delta to named quantities
stands: they are explicit formulas in the Nash-Moser constants, the loss, the gluing's constants, the record's
threshold, the given parameters, and a pair of thresholds that the nonlinear step's proof shows to exist but does not
compute.

**D344 (2026-10-30): a double-null evolution at the prescribed wavelength.** The feasibility study's first decisive
question is whether the problem at 10 l5 can be evolved in double-null coordinates at all, since the record's own
coordinates broke there. A prototype solver now exists (dnsolve5.py). It reproduces the exact seed at second order,
and its curvature diagnostic reproduces the seed's curvature. On the record's data it passes the point where the
record's chart broke, at both seeds. At the first seed the computed solution converges, on the region where curvature
stays below the record's bound, up to about half the domain; beyond that the shears need more resolution. Two things
were learned on the way: the natural first coordinate squeezes the late interior into a sliver, which a logarithmic
grid fixes; and the wave raises the curvature above the bound near the inner edge earlier than the seed alone would,
so the true domain is smaller than the seed suggests. At the second seed the run reaches about three quarters of the
domain before an axis growth whose onset moves later with resolution. Nothing here is a bound; it is the measurement
the study said to make first.

**D345 (2026-10-30): the gauge comparison of the linear result, written.** Part VIII had proved linear stability in the
gauge of the nonlinear problem and left out the comparison with other gauges (its Remark 2.4). Part IX
(proof5/PART-IX-GAUGE.md) proves it: a linearised vacuum solution whose data are those of a Lie derivative is itself a
Lie derivative, the generating vector field unique up to Killing fields, on a domain shown to be globally hyperbolic;
existence for data without compact support is reduced to the compactly supported case. The pointwise identities are
checked in checks/ix5.py (six checks, six controls). An earlier version of the script spent eighteen minutes in
symbolic simplification; the identities are now decided by evaluation at random rational points to sixty digits,
in under a minute. Verifier 162 is reading it.

**D346 (2026-10-30): the equality case, and a stale figure corrected.** At μ0 = √72 l5² (EQUALITY5.md, checks/eq5.py):
the solution equals the seed exactly before the shell starts, by the record's energy inequality run on a region with
a null face; so the curvature boundary there is the seed's horizon. After the shell starts the boundary is spacelike
outside a layer whose width tends to zero with λ; inside the layer the record's bounds do not decide it, and the note
says why. In its place, a domain within O(λ) of the record's, inside the same curvature bound, that nothing enters from
inside; and the horizon statement at equality. Verifier 163 is reading it. Separately, D344 had compared the
double-null run's second zero (1.425) with the record's break at the first seed as 1.45; the record's persistent break
there is 1.500, the 1.4516 having been a single-step excursion (D43-D44), and 1.583 at the second seed. Corrected in
CERTIFY-10L5.md and ROUTES 4.267; the conclusion (the run passes the break) stands. dnsolve5.py gains an optional
exponential filter in x for the axis-resolution runs of G1.

**D347 (2026-10-30): two verifiers seated; the loss d added up as far as it goes.** Verifier 162 read Part IX and found
it sound: four minor findings (a case split in the extension of the existence theorem, a check that tested two of the
three directions it claimed, the settling clause stated beyond its domain, a symmetry hypothesis left implicit) and
five nits, all seated, with a seventh computed check. Verifier 163 read the equality case and found it sound: four
minor findings, mostly about citing the right step (the solution's data agree with the seed's as a metric, which the
proof of Theorem D gives, and not only as Cauchy data) and two overstatements in the summary, and nine nits, all
seated. The loss d: adding up the last tame-estimate part's losses step by step ends in an explicit function of
weights that the proof fixes only by inequalities, of step counts it chooses freely, and of five losses whose proofs
give no closed form (LOSS-D.md). So that item was not bookkeeping; it is three tasks, now named. On the way, k'' turned
out to be used in the nonlinear step and in Part VIII but never defined; it is now the largest, over the orders used, of
the loss the initial-data proposition gives.

**D348 (2026-10-30): one count in the loss is very large.** Fixing the weights needs the index sets' numbers, and the
record's own numbers decide one step count already. The smallest gap in the indicial roots at the record's parameter
point is 2.93 millionths, and every later small constant is chosen below it. One chain of decay levels in the last
augmentation part must step by less than that constant and climb by about 2, so it has more than 660,000 levels. The
tame-estimate part composes the levels, so if each costs a derivative the loss d is above 660,000 and the regularity
the nonlinear step needs is above 13 million derivatives. This is no gap in a proof; it is the size of the number the
proof produces at the chosen parameters. Whether another admissible parameter point opens the gap is the first
question for fixing the weights.

**D349 (2026-10-30): the count, read again.** A verifier read the loss note and found its structure wrong in one
respect and its main count incomplete. The loss is not a sum over the table's rows but a recursion over calls: an
inner part's loss is paid every time an outer loop calls it. And inside each of the 680,000 levels of the chain found
in D348 there is a second loop that climbs by the same tiny gap, about 300,000 rounds near the top: some 5 × 10¹⁰
rounds in all. Within the tame-estimate part's own accounting each level already costs two derivatives, so the loss
that accounting produces exceeds 1.3 million without further reading; whether each inner round costs one more is to
be read. These are sizes of the number this proof produces, not of the best possible loss, and the note now says so.
It also found that the definition of k'' made the day before was scoped too narrowly at one bound needed at every
order; that bound now carries the order-dependent loss.

**D350 (2026-10-30): the first constant of the linear theory made explicit.** For the scalar wave operator on the
seed, one angular harmonic at a time, the step that the record proves only by contradiction (no outgoing solution at a
real nonzero frequency) now has a constant: the Wronskian is at least twice the frequency, by conservation of flux;
the solutions grow at most like exp(∫V/|σ|) through the potential barrier; so the outgoing resolvent, cut off to an
interval, is bounded by an explicit number for every harmonic and every real frequency (E2-PILOT.md). Off the real
axis the bound is uniform in the harmonic. On it, the bound grows like exp(l²/|σ|), and making it uniform needs an
estimate of the decay under the barrier, the next step; low and high frequencies and the record's norms remain.

**D351 (2026-10-30): the angular resolution of the double-null runs.** A filter in angle keeps the shears bounded
but does not make them converge. With more angular modes and with finer steps in v, the solution on the curvature-
bounded region converges only up to v ≈ 1.5, not 2.0 as D344 read from its (u, v) refinement alone. Beyond it the
disagreement starts at one axis, near the seed's horizon, where the angular spectrum stops decaying: the solution
steepens there faster than 24 modes resolve. Finer v-steps change nothing, so it is not a stability limit of the
step. Whether the steepening is the solution's or the axis treatment's is now G1's question.

**D352 (2026-10-31): what a uniform bound must reach, and a sign.** The actual per-harmonic cut-off norms of the
scalar wave operator fall like about 12/(l(l+2)) once the barrier covers the interval, far below the explicit bound,
which grows like exp(l²/σ); the missing ingredient for uniformity is a lower bound on how fast the solutions grow
through the barrier. A review caught a missing minus sign in the kernel's formula (the bound used only its modulus,
and stands). The paper's equality sentence now states both conditions under which the horizon has exactly one zero.

**D353 (2026-10-31): the small gap cannot be opened by the parameters.** The tiny indicial gap behind the long loops
of D348-D349 is set by one of the constraint-damping parameters, and the admissible range of all three, which the
record fixes by positivity at an interior saddle, allows a gap of at most about 3 × 10⁻⁵: ten times the record's, no
more. So the loss of this proof stays above about 130,000 whatever the parameters; a gap of order one would need a
different constraint damping.

**D355 (2026-10-31): the resolvent bound uniform in the harmonic.** The per-harmonic bound of D350 grew like
exp(l²/σ) because it ignored that the solutions decay through the potential barrier. An energy identity on the
interval now bounds the cut-off resolvent by one over the barrier's height above σ², asymptotically 17/(l(l + 2)),
for every harmonic past an explicit l_0(σ): 14, 19 and 50 at σ = 0.3, 1 and 3 in closed form, and 3, 7 and 18 when its
two conditions are evaluated by quadrature. The bound is within a factor 2 of the measured norms (0.059 against 0.040
at σ = 0.3, l = 16). The two conditions are the signs of |u|²'s derivative at the interval's ends. Both come from the
flux and from the WKB energy |u'|² + (σ² − V)|u|², which is monotone on each side of the barrier. The harmonics below
l_0 keep the old constant.

**D356 (2026-10-31): the uniform bound read by an independent verifier.** Verifier 165 found the proofs of E2.5 sound
and the check's closed form identical to the text. It found seven minor points and six nits, all seated. Two constants
were rounded the wrong way for lower bounds; one step of the monotonicity argument was false as stated but holds after
a different normalisation; and the open-items note overstated what is proved. The harmonics below the proved threshold
are split in two. Where the barrier covers the interval, only the end signs are missing. Where it does not, another
argument is needed. Their constant at σ = 3 is now quoted from the proved threshold (e^417), not the computed one.

**D357 (2026-10-31): the six losses without a formula, given formulas.** The loss d of the nonlinear proof was a
recursion over explicit losses and six that the record proves finite without computing them. Re-reading the six
proofs with every loss carried turns each into a closed form. The forms are in the chosen weights, the threshold
constants of the operators at the horizon and the incoming radial set, and the sizes of finitely many index sets.
- Two of the six already had their formula in the proof, past the lines the first extraction read.
- Two reduce to a third, the inverse at the light cone.
- That one's unexplained part, "depending on s", is zero on a careful reading. What remains is a count of derivative
  steps: 7 + 2⌈ℓ_I − Re λ⌉ below Re λ = 2, at most 12 above.
So d is now an explicit function of numbers the record computes or chooses. Making it a number still needs those
numbers chosen and the loops counted.

**D358 (2026-10-31): the six losses read by a verifier.** Verifier 166 checked the closed forms against the cited lines
of the proofs; they hold, and so does the reading that the term the record left as depending on s is zero. One rule
was wrong. The light-cone loss does not grow steadily as the exponent falls, so its maximum over a strip is not at the
strip's ends; at ℓ_I = 3.2 it is 11 at both ends of [1.4, 2.5] and 12 inside. The right statement is a bound by the
larger of 7 + 2⌈ℓ_I − λ_−⌉ and 12. With the strip's lower end just below 3/2, which the record requires anyway, the
loss of the resonance maps is 30. Three smaller corrections and six nits are seated:
- a regularity order is now chosen non-negative;
- one corollary's +2 was a double count;
- the free choices still in the formulas are named.

**D359 (2026-10-31): above the barrier the resolvent is tame.** For each harmonic the potential has a single hump. At
frequencies above its top, the same monotone energy bounds both outgoing solutions everywhere by 2σ²/(σ² − max V).
The cut-off resolvent is then at most Λσ/(σ² − max V), polynomial in place of the old exponential: at σ = 3 the
first five harmonics are now bounded by 1.3 to 4.4 against measured norms of 0.41 to 0.67. The old exponential
constant remains only for the harmonics whose barrier top lies above σ² without covering the interval.

**D360 (2026-10-31): the black-hole interior after the shell, first step.** Theorems 1-3 stop a time T after the shell,
and only the exterior is stated beyond. The late-time development of Theorem 4 already reaches inside the event
horizon, down to half the horizon radius. So whenever the final mass is at most about 136 l5², it covers the whole
interior up to the curvature boundary for all later times; that includes the first seed at 10 l5 unless the wave adds
more than 36 l5². Two limits come with this. It is a continuation fixed by the gluing at large radius, and it is the
record's own only where the record's data determine it. Larger masses need the inner radius lowered, which the
construction makes as a choice. BEYOND5.md says what each of these needs.

**D361 (2026-10-31): more matter families, scoped.** The proof uses a single family of waves in four places: the exact
null phase, the one null dust it averages to, the single large coupling in the linearization, and the transport that
regains a derivative. With several families the new difficulty is the cross coupling, each family's large term felt
by the other's component. The closest published work is Touati's multiphase construction for any number of null dusts
(3 + 1 dimensions, no symmetry, regular background). For Vlasov matter it is Huneau and Luk's limit through ever more
dust families (small, localized data under U(1) symmetry). FAMILIES5.md proposes as a first computable step the
two-family Stage 0 in the class: the ingoing shell crossed by an outgoing packet, whose mixed harmonics are
non-resonant and solved by division.

**D362 (2026-10-31): the three new notes read.** Verifier 167 found the resolvent bound above the barrier correct, its
check reproduced, and the interior note's main claim and mass condition right. For the paper's first seed it computed
the gain in the λ → 0 limit, about 0.18 μ0 with the record's envelope (if the amplitude is in seed units, still to
confirm). That gives a final mass of about 118 l5², inside the condition. Its other findings are seated:
- the two developments are one spacetime only on the domain of dependence of the shared data, not on all of the
  record's domain;
- the curvature boundary is a coordinate radius, so the statement needs strict inequality and small parameters;
- the class run, not the asymmetric theorem, is the tool for the record's own data;
- Touati's theorem assumes a background near Minkowski;
- two expectations in the families note are now labelled as such.

**D363 (2026-10-31): the inner radius need not be half the horizon radius.** The development of Theorem 4 was built
on the region outside r_0 = ½√μ_end, which reaches the curvature boundary only for masses up to about 136 l5². A census
of every line of Parts III-VII naming the inner radius (308 lines, 25 files; `checks/r0census5.py`) finds that 108
lines name another r_0, and of the remaining 200 all but five use only that the boundary is spacelike inside the
horizon, or a constant chosen from it. The five put ½R_1 into an inequality, and each still holds at every smaller
radius once the spin bound is tied to the radius. So with the inner radius at half the smaller of R_1 and r_q, the
development covers the interior down to the curvature boundary for every mass (BEYOND5.md Proposition 6.2, deduced
from the census, which is a reading and not a re-proof). The families note now locates the cross coupling of two
families: only the second-harmonic gauge terms carry it.

**D364 (2026-10-31): the cross coupling of two families is a gauge artefact at leading order.** The record's
second-harmonic term χ dv² is pure gauge to first order: it is the Lie derivative of the background along a small,
rapidly oscillating multiple of the null generator. The record needs it only because its wave-map gauge cannot meet
the vv second harmonic of the λ⁰ equation in any other way. A generalised wave gauge, with a fixed oscillating gauge
source of order λ, meets that harmonic algebraically and sets χ and its outgoing twin to zero. Both first-order waves
are then purely angular, and the cross couplings vanish at leading order (FAMILIES5.md section 1, deduced). What it
costs (propagating the gauge condition with a source, comparing the two gauges, and the absence of further large
coefficients) is left to the two-family computation of step 4.

**D365 (2026-10-31): the longest loop in the loss is set by a choice.** The chain of levels that dominates the loss d
climbs in steps smaller than α − 4, because each level gains what the decay of the background's correction allows.
The top order α is capped at 4 + ε_K, and the record states the cap as the order that four zero-energy solves reach.
No obstruction is named. So a fifth solve, if the next term of the zero-energy expansion exists in five dimensions,
would make the step about 1, cutting the chain from more than 65,000 levels to about three (LOSS-D.md LD6). Whether
that term exists is the open question: logarithms enter the free resolvent's expansion in even spatial dimension. The
nested loop set by the constraint damping's gap is not touched.

**D366 (2026-10-31): verifier 168 on the inner-radius census.** The census tool and three of its repairs held. One
use had been misread: the damping 1-form's positivity condition near the inner boundary had been checked only down to
half the horizon radius, so it depended on the value. It holds all the way in. Inside the horizon the record's inner
piece of the 1-form points into the hole and stays past timelike, and the lapse function is negative, so the
condition's quadratic form is positive (BEYOND5.md Proposition 6.2, repaired). The minor findings are seated: a
smaller spin bound, a sharper form of the Kerr-Schild condition, a free margin where two Parts left one undefined, the
exact horizon radius in Part VI, and Part IX named as outside the census.

**D367 (2026-10-31): the two developments written as one spacetime.** Part VII left unwritten the identification of
the record's spacetime with the development of the glued data where both are determined by the same data. It is now
Lemma 6.3 of BEYOND5.md. Before the slice the record's metric, near the hole, and after it the development: the two
glue smoothly, because the vacuum equations fix every normal derivative at the slice from the data. To the future
the two developments are identified on their largest common development, by Sbierski's construction of the maximal
development without Zorn's lemma (read at source). How far that common region reaches is not decided.

**D371 (2026-10-31): the band of harmonics between the two resolvent bounds, computed.** At σ = 3 the cut-off resolvent
of the scalar wave on 5D Tangherlini was computed for every harmonic up to 25 (`checks/e2band5.py`). It peaks at 1.13 at
l = 5, the harmonic whose barrier top is nearest σ², and is at most that for every l. In the band the two proved bounds
leave open (5 ≤ l ≤ 11 has the barrier below σ² on part of the interval), the solutions grow by tunnelling up to 10¹⁴,
but the Wronskian grows in step, so the kernel stays of order one. A bound for the band must use that growth of the
Wronskian, which the earlier per-harmonic constant threw away; E2-PILOT section 3d proposes how.

**D354 (2026-10-31, recorded late): the axis nodes, and the curvature cut that did not help.** Part of the angular
disagreement at 10 l5, and the singular solves at the finest angular resolutions, came from rounding: at the nodes next
to an axis the solver's small linear solve loses precision like a high power of the distance to the axis. Solving
there in extended precision cures it. The curvature domain was then rebuilt from the absolute value of the Kretschmann
scalar, since that scalar turns negative where the runs disagree. On it the runs agree to a part in a million up to
v = 1.5. Beyond, they still disagree, starting at the axis inside the horizon at v ≈ 1.65, where the curvature is
0.81 of the boundary value: inside the domain. So the failure is the scheme's at the axis, not a sign that the domain
is too large. At the second seed the run converges to v ≈ 3-3.5 and then steepens at the other axis.

**D368-D372 (2026-10-31): each Part re-proved at the lowered inner radius, and a mismatch in the record found.** At
the author's request the census behind Proposition 6.2 is being backed by a re-proof, Part by Part
(BEYOND5-R0-PROOF.md). Batches 1-3 cover the common facts, Parts I and II, III.B to III.K, and Part IV, each read by
its own verifier. Two of the three verifiers, working separately, found the same thing. The record's Part VI places the
artificial boundary of the spectral and spacetime estimates at five eighths of the horizon radius. III.K and Part VII
place the inner boundary of the development at one half. So, as written, the record controls its development only
outside five eighths. The repair puts the estimates' boundary at the development's own inner radius, with a thin
collar inside where the background metric is still defined; nothing near the horizon moves. With it, the earlier
bound μ_end ≤ 135.76 l5² for reaching the curvature boundary stands. Without it the bound is 55.61 l5², and the first
seed (about 118 l5²) would need the lowered radius of Proposition 6.2. Batch 4 (Parts V-IX, including Part VI's checks
at the new radii) is next.

**D373 (2026-10-31): the repair carried into the record.** At the author's word, Part VI itself now puts the
artificial boundary of the estimates at the development's inner radius, one half of the horizon radius, with a collar
reaching down to three eighths, where the background metric and its time function are still given by the same
formulas. The horizon-side radii are unchanged. Part VI's two companion files are read on the larger region, and the
places where a fraction of the radius entered a bound are updated (in VI3 nine sixteenths, now seven sixteenths; in
VI2 a supremum and a time bound, from one half to three eighths; verifier 172's n4). The census
of lines naming the inner radius grows from 308 to 320, all twelve new lines in Part VI, and BEYOND5.md and the re-proof
note now describe the record as repaired. One verifier reads the amendment.

**D374 (2026-10-31): batch 4 of the re-proof, Parts V, VII, VIII and IX.** Part V never reaches the inner
region: the gluing works a hundred horizon radii out. Part VII needs one choice redone, the record's collar below
the seed's curvature radius, which must now sit below half the lowered radius; the record's domain allows any such
collar. Parts VIII and IX inherit III.K's sets. Part IX cites the same lemma that Part VII and III.K did from the
development's inner radius, while the lemma covered only five eighths: a third site of the mismatch, closed by D373,
and harmless at Tangherlini, where the radial direction is timelike all the way in. Part VI's section waits for the
verifier of D373.

**D375 (2026-10-31): verifier 172 seated; Part VI re-proved at the lowered radius.** The verifier found the radii,
the census and the alignment with III.K and Part VII sound, and one gap: the amendment carried the metric and its time
function into the new collar, but not the auxiliary gauge forms from which Parts III and IV build their operators.
Those forms are given by formulas that make sense at every radius, so one cited sentence closes it (finding (VI.A7)).
A citation that implied a smaller parameter set was narrowed, the collar line of the census is reclassed as resting
on a value (three eighths at least one quarter), and six nits are seated. The re-proof's section on Part VI, held
back for this verifier, is written: every inner-region step uses only that the radial direction is timelike inside
the horizon, on compact sets. Batch 4 is complete and goes to one verifier.

**D376 (2026-10-31): two crossing families at leading order.** The first computable step proposed for more matter
families is done: an ingoing and an outgoing high-frequency wave on a general round background with two null
directions, expanded exactly. At leading order the averaged equation is Einstein with two null dusts, each carrying
its own energy along its own direction, and the two do not interact in the mean. Each family's oscillating terms are
those of the single-family construction. The new terms, where the two phases mix, are solved algebraically, because
the sum of two different null directions is not null. What remains is the background itself, a solution with two
dusts, and the energy estimate with two large couplings.

**D377 (2026-10-31): the loss lever examined, and closed as stated.** The suggestion of D365 was that one more
zero-energy solve might lift the decay order that sets the step of the long chain in the loss count. Reading the record
again: four solves already serve every order up to five, so the count of solves is not what caps it. The cap is a gap
condition. A set of exponents that the construction must avoid near 3 contains a point only 2.93 millionths above 3,
coming from the same constraint-damping root that LD5 found cannot be moved far at any admissible damping. So the
chain's step is bounded by the same gap as the nested loop, and both levers come down to one: a constraint damping with
a gap of order one, or a construction that handles that exponent rather than excluding it.

**D378 (2026-10-31): verifier 173 seated on batch 4.** No major finding: Parts V-IX hold at the lowered radius.
One step was missed, in the record as well as in the note. The propagation of the gauge condition (Part VIII, and
III.K before it) needs past causal curves to stay off the inner boundary, which is the radial direction being timelike
there; the record cited a model problem at infinity instead. Both record sites now name the right lemma. The
dependence of Part VII's constants on the lowered radius was stated too narrowly, and five nits are repaired. The
re-proof of every Part at the lowered radius is complete and read.

**D379 (2026-10-31): a bound for every harmonic at every real frequency.** The band of harmonics whose potential
barrier straddles the frequency had only an astronomically large constant (e^54). A one-dimensional Morawetz identity,
with a multiplier that changes sign at the top of the barrier, gives an explicit bound instead, about 20 at the
reference frequency, for every harmonic from l = 1 and every real frequency, staying finite as the frequency goes to
zero. It is coarser than the computed norms but finite and explicit; the positivity it needs is checked on a grid, not
yet certified. The lowest harmonic, l = 0, is not covered by this multiplier.

**D380 (2026-10-31): verifier 174 seated; the loss lever's account corrected.** The two-phase computation stands:
the verifier rebuilt it by a slower route and found every component equal. Its tests now also assert how the second
harmonics enter, and three more deliberate errors are each caught. The write-up says plainly which statements are
automatic and which inputs were chosen. The account of the loss lever (D377) reached the right number by a wrong
route: it placed a damping root in a set of exponents where the record does not put it. Corrected from the record's
text, the cap on the chain's step is a parameter of the construction that the record itself ties to the same
constraint-damping gap, and the cascade's third level is tied to it as well. The conclusion is unchanged: both long
loops come down to the damping gap. The wrong step is withdrawn and recorded as such.

**D381 (2026-10-31): why the first seed's run stops converging at an axis.** The double-null code carries the angle
in a gauge where it is dragged along the ingoing light rays. Integrating that drag on the saved runs shows that, inside
the horizon, rays at a fixed geometric angle are pressed into the axis by a factor e⁻⁵ just where the two angular
resolutions first disagree, and by e⁻¹³ shortly after: the structure the wave carries is squeezed inside the first grid
node. So that failure is at least largely the coordinate's, and the remedy is a different shift condition, not more
resolution. The second seed's failure, at the other axis, shows no such drag and remains open.

**D382 (2026-10-31): verifier 175 seated on the Morawetz bound and the loss lever.** The bound's proof is right, and
its positivity holds with wide margins. The verifier's one major point was a claim stated wider than its check: the
instrument covers harmonics up to l = 30, not every l, though the verifier's own scans at l = 60, 100 and 200 also
pass, so a proof for large l with a finite check below would close it. The rest are corrections of size: a dropped
term in the zero-frequency value, the horizon condition s ≤ 1 rather than s < 1, the tail now checked to fall, the
comparison carried to two more frequencies (every bound above the computed norm), and the bound's growth in frequency
attributed to the flux step, not to trapping. The repaired loss-lever account stands; which reading of a small
constant the record uses, and that a further gap condition is not shown to bind, are now stated.

**D383 (2026-10-31): the two-phase gauge condition at the next order.** With the mixed terms of the correction fixed
by the leading equation, the gauge condition at the next order holds on them too, as the Bianchi identity says it must
where the mixed symbol does not vanish: tested on concrete functions at random points, the residual is at rounding
level, while the same test with the correction's sign flipped fails. The pure terms at that order, which need the
correction's own transport, are not checked.

**D384 (2026-10-31): the Morawetz bound for every harmonic, certified.** Centring the multiplier at the photon sphere
instead of at each harmonic's own barrier top makes the positivity condition grow with the harmonic index, so a single
check at the lowest harmonic proves it for all of them. That check, and the constants, are now certified by interval
arithmetic, with explicit bounds for the two tails beyond the computed range. Every harmonic from l = 1 has an explicit
certified bound for the cut-off resolvent at every real frequency: about 21 across the band at the reference frequency,
and at most 19.2 for every harmonic from l = 6, uniformly. The lowest harmonic, l = 0, is still not covered.


**D385 (2026-10-31): verifier 176 seated on the certificate.** The lemma, the interval arithmetic and both tail
bounds are right. The verifier's one major point was in the printing, not the proof: D384 rounded its certified
decimals to nearest, so a few printed bounds sat just inside the certified ones and were false as written, among
them "at most 19.2" above, where the certified bound is 19.22. Every printed bound is now rounded outward from the
interval's end by exact arithmetic, and the table, the notes and the routes carry the corrected figures (about 21
across the band becomes at most 20.99). The subdivision endpoints are now carried at the intervals' own precision,
so the pieces cover the range exactly rather than by a rounding accident; the controls now run the bisection itself
where it must fail, at the lowest harmonic and at a too-wide multiplier, each with a certified negative value; and
the lowest harmonic's failure is stated as what it is, a negative region near r = 3.2, rather than only the
inequality the tail proof needs.

**D386 (2026-10-31): the swapped gauge removes the drag.** With the angle's shift moved from the ingoing to the
outgoing direction, the angle is carried along the curves that carry the ingoing wave, so its angular profile is no
longer pressed into an axis; the remaining drag is under a factor of three, against e^13 before. The field equations
in the new gauge are the old ones with the two null directions exchanged, exactly, so the solver is the old one
mirrored; its one new piece is a transverse derivative of the shift on the wave's initial cone, obtained by carrying
the fields' transverse derivatives along that cone. The two gauges agree on a quantity they must share, the volume of
each symmetry sphere, to within each one's own discretisation error, and that agreement improves with resolution.
At the reference wavelength the solution now converges in angle to about v = 2.1 of 4.5, where it stopped at 1.65. It
then fails at the other limit already seen: the axis where one of the angular fields drops out of the metric, outside
the horizon and at low curvature. That axis condition, not the gauge, is now the obstruction.

**D387 (2026-10-31): the lowest harmonic, certified.** The positivity condition of the Morawetz bound cannot be met
at the lowest harmonic by any multiplier of the form used so far. Adding a lower-order term to the multiplier, with
the right sign, changes the condition to one that is linear in the new term, so whether a term exists is a linear
program; one was found, built from 43 smooth bumps, rounded, and the rounded one certified directly by interval
arithmetic with explicit tail bounds. The cut-off resolvent at the lowest harmonic is now bounded at every real
frequency, by about 275 at the reference frequency, so every harmonic has a certified bound there.

**D388 (2026-10-31): the last unread step of the gluing, read.** The argument that joins the record's spacetime to
the development used, without a source, the fact that the region determined by the gluing surface is a well-behaved
spacetime in which that surface is a complete slice. Its first half is now read at source, in a set of lecture notes
that state it for exactly this kind of surface, one without boundary and not closed; a standard review states it only
for closed surfaces, which this one is not. The second half is now proved here in a few lines from two statements read
in the same notes. One elementary fact about how timelike curves combine, and the fact that the region contains the
surface, are used as the notes use and remark them, not read as proved statements.

**D389 (2026-10-31): the background of the two-family scheme.** The two-wave averaged equations need a background
spacetime carrying two streams of null dust, one ingoing and one outgoing, and that background had not been built.
In the round class its equations reduce to two wave-type equations in the two null coordinates, in which the dust does
not appear at all, plus one constraint on each initial cone, which is where the dust enters. The constraints are
preserved by the evolution exactly because each stream's energy is carried along its own direction, which is the
averaged law found earlier; with any other dependence they would not be. The mass changes only through the two
fluxes, gained from the ingoing stream and lost to the outgoing one. A computed instance with two crossing pulses
behaves accordingly: the constraints stay satisfied to second order in the step, and the final mass agrees with the
fluxes. The background on the record's own domain, which would need the outgoing stream's data from the far past, is
not built.

**D390 (2026-10-31): one parameter row brought into line with the theorem it serves.** The table that fixes the
proof's free parameters in a consistent order defined the indicial-gap constant as the smallest real part of one
index set, a quantity from which no number follows. The proof's own statement uses a different constant, the gap of
the indicial roots from the integers, which is the small number already measured at the record's parameter point.
The row now reads it as the proof does.

**D391 (2026-10-31): verifier 177 seated; one conclusion of D386 withdrawn.** The lowest-harmonic certificate stands
as written. The swapped gauge's mirror equations, its initial-cone construction and the invariant comparison stand
too, and the gain in convergence (to about v = 2.1 from 1.65) is unchanged. But D386's account of where and why it
then fails was wrong. The radius quoted there was read at the grid point next to the opposite axis; at the failing
point the radius is at the run's own cut-off. The new gauge, while no longer pressing the angle into that axis, draws
it away from it, by a factor up to about ten, and that drives the coordinate-dependent radius at the axis node down to
the cut. So the failure is not shown to be the axis condition rather than the gauge, and the claim that it was is
withdrawn. The next step is a cut-off on a quantity both gauges share, and the curvature domain recomputed from this
run, before either cause is named.

**D392 (2026-10-31): a cut-off on a shared quantity does not move the limit.** The swapped-gauge runs were repeated
with the cut-off placed on the radius defined by each symmetry sphere's volume, which both gauges agree on, instead of
the coordinate-dependent radius at a grid point. The runs then keep a few thousand more cells. Those are exactly where
the radius at the grid point next to one axis falls well below the old cut-off, and none of them converge. So under
either cut-off the converged region ends where that radius drops to about half the horizon value, at the same axis
where the original gauge also failed. Whether that is the solver's treatment of the axis at small radius or the
geometry itself is still undecided; the next comparison uses the size of the circle that stays finite on that axis,
which does not depend on the gauge.

**D393 (2026-10-31): measured in what the geometry contains, the swapped gauge goes further.** The field whose
non-convergence marked the swapped gauge's limit is one that drops out of the metric on the axis where it failed, so
its error there says little about the spacetime. Measured instead in the fields the metric is built from, and in the
size of the circle that survives on that axis, which both gauges must agree on, the swapped-gauge solution converges
with the angular resolution to about v = 3 of 4.5 away from the cut-off, by factors of 6 to 50 per refinement, and
stays resolved to better than one part in a thousand beyond that. The original gauge, measured the same way, fails
just after 1.65. The cells right at the cut-off are resolved less well, and the curvature domain is not imposed in
these figures.

**D394 (2026-10-31): the frequency bounds hold just off the real axis too.** The Morawetz bounds were proved at real
frequencies, where the outgoing solution radiates and a flux term enters. With the frequency moved into the upper half
plane the solution decays at both ends, the flux term disappears, and a new term appears in its place, proportional
to the frequency's imaginary part squared; the energy identity bounds it by the same quantity the flux term was
bounded by, at twice the constant. So every bound proved for real frequencies extends, with that factor, to the
whole upper half plane for every harmonic from the first, and for the lowest harmonic in the sector where the real
part dominates. A direct computation at four distances from the axis gives norms well below the bound and below the
general bound for a self-adjoint operator, which checks the computation itself.

**D395 (2026-10-31): verifier 178 seated; D393 cut back.** Three of D393's statements went further than the
measurements. The field said to have dropped out of the metric on the axis does enter it there, through the metric's
rate of change across the axis and so through the curvature on the axis; and on the axis it stops converging at
about v = 2.25, so the curvature there is not converged beyond that. The claim that the metric converges to about
v = 3 away from the cut-off depended on how many rows next to the cut-off were left out: with three rows left out it
reaches about 2.25, with forty the whole domain, the error rising steadily toward the cut-off. And the late
differences grow with the resolution, so they give no error estimate. What stands: the metric's values converge in
angle on a strip below the cut-off, much further than in the original gauge; the axis geometry does so only to about
v = 2.25. The gluing argument, the two-dust background and the parameter-row repair were confirmed, with small
corrections to their wording.

**D396 (2026-10-31): the two-wave gauge condition at the next order, on what remained.** At the next order the gauge
condition had been checked only on the terms that mix the two waves. On the averaged part it now holds outright: the
waves' own contribution vanishes, and nothing else can reach it. On the terms that belong to one wave alone, the
waves' contribution does not vanish, but the second-order correction has exactly the freedom to cancel it, in
components that do not enter the leading equations, so the earlier stage is untouched. Whether the components so
fixed agree with the correction's own transport at the following order is the next check, and is not made.

**D397 (2026-10-31): the last unmeasured constraint on the chain's step, narrowed.** The step of the long chain in
the loss is capped by a small gap constant, and one further condition might cap it further: no exponent in a certain
set may fall just above two or three. That condition holds exactly when the constant is below the set's smallest
distance above those integers. The parts of the set that the record computes cannot bring that distance below the
gap constant, so if the condition binds harder it must be through one of four ingredients the record has not computed
as numbers in five dimensions. A small root sitting just above two belongs to a different operator and is not in the
set.

**D398 (2026-10-31): the lowest harmonic off the axis, everywhere.** The off-axis extension had left one sector of
the upper half plane uncovered at the lowest harmonic, where the frequency's imaginary part dominates and the
lower-order term in the multiplier has the wrong sign. In that sector the energy identity itself bounds the solution's
size, which bounds the wrong-signed term by the size of the correction term, a fixed number below two thirds. So the
lowest harmonic, like every other, now has an explicit bound throughout the upper half plane; a direct computation at
three points, on both sides of the sector's edge, sits well below it.

**D399 (2026-10-31): the double-null runs refined in the null directions, and the two gauges on the same cells.** The
runs had been refined only in angle. Refined twice in the two null directions, the swapped gauge converges at about
second order everywhere away from the cut-off, but its error there is much larger than its angular one, so the null
grid, not the angular resolution, limits its accuracy. Because the two gauges share their null hypersurfaces, they can
also be compared cell by cell, and on the cells both keep the original gauge does better: it converges cleanly at
second order with errors 14 to 57 times smaller early on, and in angle further than the swapped gauge, the axis
included. Its earlier failures all lie on cells the swapped gauge's cut-off drops. So the earlier comparison of the two
gauges was mostly a comparison of which cells each keeps. In both, the failing cells border the cut-off near one axis
at small radius; what causes that is still open. Whether the swapped gauge's convergence is truly second order is not
settled by three grids, and a fourth, finer one is running.

**D400 (2026-10-31): where the record's own data stop, and what continuing them asks.** To run the late-time theorem
on the record's own solution rather than on glued data, the solution must be known on the whole initial surface out
to spatial infinity. It is not: the record and its supplement build it only up to a fixed advanced time, and the
surface leaves that region on its way out, so its whole outer end lies beyond what the record constructs. Neither
construction reaches further at a fixed wavelength, since their constants grow with the region. What remains is the
region to the past of the surface's outer part, bounded by an incoming light cone on which the solution is known and by
past null infinity, where after the shell nothing comes in. So the missing step is a scattering problem near spatial
infinity with no incoming radiation, followed by an expansion of its solution there, fine enough to place the data in
the late-time theorem's class. What the record provides on the cone, a leading inverse-square term and a bound on
the rest, is not yet such an expansion.

**D401 (2026-10-31): the gauge-fixed pieces of the second-order correction, one stage on.** At the previous stage the
gauge condition fixed five components of the second-order correction on each harmonic that belongs to one wave alone.
The question left was whether those values agree with what the field equations demand of the same components at the
next stage. They do, and without computation: the field equations differ from Einstein's by a term built from the
gauge condition, so the Bianchi identity ties the divergence of the next stage's equations to the gauge condition,
and on these harmonics the relevant symbol vanishes. The five equations that would constrain the fixed components
therefore hold identically, and the remaining ten are transport equations for the ten components left free. Checking
this on the assembled next-stage equations would need a background that actually solves its field equations, which
is available only numerically, and is not done.

**D402 (2026-10-31): verifier 179 on the last six entries.** One serious finding, about the loss's gap condition: the
earlier reduction ruled out each candidate one step at a time, but the record's set of exponents is closed under
repeated additions, so a sum of several steps can land just above the next integer, and the column offsets can bind
from exponents below two as well. The open question is now stated as those two kinds of coincidence, still not
computable from the record. The resolvent bounds off the real axis and the gauge result at the next order were
confirmed. The comparison of the two gauges was confirmed in substance, with corrections to its numbers: measured in
the one field both gauges share, the original gauge's error in the null directions is 2 to 29 times smaller, not 14
to 57; the swapped gauge is better in angle on one stretch; and one comparison had used different cells on its two
sides, which, done like for like, only strengthens it. A control in the gauge check could not have failed; it is
replaced by checks that can, and they pass.

**D403 (2026-10-31): the null-direction convergence settled, and where the original gauge stops.** A fourth, finer
grid shows the swapped gauge converging at second order in the null directions; the coarser three had not yet
reached that regime. On the finest grid its error is a few tenths of a percent. The original gauge, examined on its own
cells, keeps failing on a stretch even well inside its own cut-off, and exactly on cells beyond the swapped gauge's
cut-off: both gauges stop converging at about the same events, which points away from either gauge as the cause.

**D404 (2026-10-31): the first resolvent bound with a derivative.** The bound on each angular mode of the wave equation
controlled only the size of the solution. The same identity also controls its radial derivative, and, through the
split that made the bound uniform in the mode number, its angular derivative too, uniformly in the mode number, with
a weight that vanishes at the photon sphere, where light can orbit and no such estimate can be uniform without loss.
The constants are explicit and certified at one frequency, and a direct computation sits well inside them. It is a
first step from these simple norms toward the record's.

**D405 (2026-10-31): verifier 180 on the last five entries.** One serious finding, again about the loss's gap
condition: two of the cases the previous repair named as possible are ruled out by bounds the record itself proves on
the offsets, so what remains is narrower, an exponent lying within about a millionth below two at the record's point.
The record's own printout also shows the smallest distance from an integer to be about forty times smaller than the
figure used so far; the earlier bounds stay true, only loose. The other arguments held and the numbers reproduced.
The field used to compare the two gauges' accuracy is not gauge-free point by point, since the angle labels differ;
measured instead on the invariant section volume, the original gauge is up to fourteen times more accurate, and
equally accurate early on. The original gauge's error falls steadily toward the swapped gauge's cut-off rather than
stopping at an edge. The derivative check gained an independent derivative and pinned constants.

**D406 (2026-10-31): the slowest-decaying part of the record's correction, followed out to spatial infinity.** After
the shell, the record's correction terms fall off like the inverse square of the distance, with an angular pattern
fixed on the incoming light cone. Following one such pattern to spatial infinity, in flat space and with nothing
coming in from past null infinity, gives an exact answer: a finite polynomial in the inverse distance, built from a
Chebyshev polynomial, because in four space dimensions the relevant recursion stops after finitely many steps. So this
part of the data reaches spatial infinity with a clean expansion, of the kind the late-time theorem requires, with
odd angular patterns dropping out at leading order. The curved-space corrections, the remainders, and a term-by-term
check that the coefficient really stays constant after the shell are not done.

**D407 (2026-10-31): the structure behind the previous deduction, computed.** The deduction that the next stage's
equations leave the gauge-fixed pieces alone rested on an identity. Its linear part can be computed exactly without
knowing the background's own field equations, and it comes out as claimed: the ten free pieces do not appear in the
five equations that hold automatically, and each of the other ten equations moves its own piece along the incoming
direction. The full next stage, with the waves' own contributions, still needs a background that solves its
equations, and is not done.

**D408 (2026-10-31): the gap condition probably binds, and hard.** Two of the exponents that the record's own
operator produces sit just above the integer 2, by amounts that are almost exactly in the ratio four to one. If both
enter the set of exponents the condition ranges over, as they generically would, then sums of them land within half a
millionth of a millionth above the next integer, about a hundred and sixty thousand times closer than the scale used
so far. The step of the long chain must then be smaller than that, and the number of its levels rises to trillions.
Whether those two exponents really appear with nonzero coefficients is not something the record settles; that is the
remaining question. [Corrected in D413: only one of the two can enter in the way assumed, and without the pair the
sums come no closer than about five hundredths of a millionth, so "probably binds, and hard" is withdrawn.]

**D409 (2026-10-31): the derivative bound for every mode at one frequency.** The bound with a derivative now has an
explicit, certified constant for every angular mode at the test frequency, and so for the full wave equation on the
cut-off region, summed over the modes. The lowest non-trivial mode sets the constant, as it already did for the size
of the solution.

**D410 (2026-10-31): moving the cut-off.** Running the original gauge with the cut-off at three different radii
separates two things. Where the numerical solution first goes wrong always sits right next to the cut-off, and the
error there shrinks as the cut-off is raised: that part belongs to the cut-off. But at one place on the axis, at an
areal radius of about one and well away from every cut-off, the solution fails to converge in angle by the same amount
whichever cut-off is used. That part belongs to the axis or to the geometry itself, and a run with the axis treated
differently is under way to tell which. [Corrected in D413: the cut-off cannot affect the cells that are kept, so there
is only one failure, and the cut-off only decides how much of it is shown.]

**D411 (2026-10-31): the same around the black hole.** Repeating the previous calculation with the black hole's
curvature included, for a scalar wave, the clean structure survives: no logarithms can appear at any order, the
leading pattern is unchanged, and the curvature only adds corrections falling off two powers faster. The expansion
no longer stops after finitely many terms, but it converges numerically out to spatial infinity. A proof of
convergence for every angular pattern, and the tensor version, are not done.

**D412 (2026-10-31): the open coefficient is a global one.** Whether one of the two nearly-commensurate exponents
really appears was tested against the simplest local mechanism: a forcing from the black hole's curvature at exactly
the resonant order would have made the coefficient large and certainly nonzero. The forcing is present but points in
a direction the resonance does not see, so it produces nothing special. The coefficient is therefore set globally, by
regularity at the horizon, and has to be computed from the full radial problem, most easily at a larger damping
parameter where the two exponents separate, then followed down. [Qualified in D420: the forcing is harmless only when
one particular damping parameter is switched off; switched off the other way it is not, which is why its response is
large at the record's point. The conclusion stands.]

**D413 (2026-10-31): the 181st verifier's findings seated, and the second axis treatment tried.** The verifier found
two real errors. First, in D408 one of the two nearly-commensurate exponents enters the record's sets shifted by a
whole unit, and a shifted exponent can be used only once in the windows that matter. So the near-cancellation between
the two never comes into play. With the one exponent that can be repeated, the sums come within about five hundredths
of a millionth above an integer, not half a millionth of a millionth. That is close to the scale the record's
construction already allows, but not shown to be below it, so the claim that the gap condition binds hard is withdrawn.
Second, in D410 the cut-off cannot influence any cell the solver keeps, because the solver drops every cell whose past
touches the cut. So there is one failure, at fixed events near the axis, and the cut-off only decides how much of it is
kept. The run with the axis treated differently is back: it fails at the same event by about the same amount, and the
two treatments differ there by amounts of the same order as the two resolutions do. A run at higher angular
resolution is under way to tell
whether the failure is a matter of resolution. The minor findings (a missing condition on sources at large distance, a
sum over modes that left out the lowest one, table entries rounded the wrong way, a wording about which terms were
computed, a missing control) are repaired as well. [Corrected in D420: the scale the record allows is about two hundred
and fifty times smaller than said here, so the sums stay well above it; and the two axis treatments agree only at the
one point quoted, while on the axis itself they settle to different values.]

**D414 (2026-10-31): two families of waves, the large terms of the linearised equation computed.** With one family of
waves, the equation for a small correction has exactly one large coefficient, and one particular component of the
correction feels it. With two families crossing, the computation gives exactly one such coefficient per family and no
new ones. Each family's own large term disappears from the component that family singles out, but the other family's
does not. It survives only through a gauge term that the record's choice of gauge carries along, and with the gauge
choice proposed earlier it disappears too. So the cross-coupling between the two families is, at this level, an
artefact of the gauge. The energy estimate in either gauge is not done.

**D415 (2026-10-31): the open coefficient depends on a free choice.** The coefficient that decides whether the
repeatable exponent of D413 appears belongs to a state defined on the whole spacetime, so it depends on how the
record's gauge is set up in the interior. The record fixes that only far out and leaves the interior to a cut-off of
its choosing. Changing the cut-off changes the coefficient, generically, so the question has no answer from the record
alone. One condition on the cut-off would make that term vanish. Until such a choice is made, the bound of D413 is the
one to carry.
[D429: asserted, not shown; it holds unless a certain integral vanishes identically, which is not computed.]

**D416 (2026-10-31): the derivative bound for the lowest mode.** The bound on the derivative of the solution now
covers the spherically symmetric mode too: the identity used for that mode already contains the derivative term, so
the same short argument applies. Its constant, about 809, is the largest of all the modes at the test frequency, so it
sets the constant for the full wave equation on the cut-off region, at the test frequency. An earlier note that this mode
needed a different
argument is withdrawn.

**D417 (2026-10-31): the slowest part of the correction at spatial infinity, with the record's full equation.** D406
followed the slowest-decaying part of the correction to spatial infinity with the plain wave equation. The record's
equation also carries its gauge-damping terms. In flat space those terms respect the scaling symmetry, so the solution
is a fixed profile in one variable, and spatial infinity sits at an ordinary point of that profile's equation. So the
clean expansion survives whatever the damping, although the leading number changes. With the damping switched off the
calculation reproduces D406 exactly. The curved-space version, with the black hole's mass included, is not done.
[D429: one angular pattern at a time, and assuming the solution is unique; for all patterns at once a bound uniform
in the pattern is still missing.]

**D418 (2026-10-31): more angular resolution alone does not help.** At five angular resolutions on the same grid in
time and radius, the failure on the axis does not settle down. Where the solution was already accurate, the
differences between successive resolutions grow as the angular resolution rises. So at this grid, adding angular
modes makes things worse rather than better, and the step in the two null directions is what limits the accuracy. The
earlier reading that the event "barely converges" in angle is withdrawn. Runs refining both together are under way.
[D429: more than the data show. What they show is an error that grows with the number of angular modes; whether a
finer step in the null directions cures it is the test now running.]

**D419 (2026-10-31): the better gauge works at the first stage.** D414 showed that with the gauge proposed for two
families, the cross-coupling between them disappears. This step checks that the gauge can actually be imposed at the
first stage of the construction. The second harmonics that the record's gauge handled with an extra wave term are
absorbed algebraically by the gauge source instead, with an explicit formula, and nothing else at that stage changes.
The next-order gauge condition and its propagation are not done.

**D420 (2026-10-31): the 182nd verifier's findings seated.** Two real errors, both mine.
- *The record's smallest scale.* The number used for it was really a cutoff value in one of the record's own
  computations, not a minimum. Followed through, the record's definition, taken literally, admits no positive scale at
  all. Taken the sensible way, the scale is about two hundred and fifty times smaller than D413 said. The gap condition
  is
  still not shown to bind, but the length of the record's long chain is now at least about ten thousand million steps
  under one reading of the record, and about twenty million under the other.
- *The axis.* The quantity compared on the axis is not the geometry itself but its slope there, and the two axis
  treatments settle to different slopes. In the geometry's own values they agree to a thousandth at the event. There
  the solution converges slowly, and the real failure starts a little later and worsens with resolution.
[D429: the first reading is excluded by the record itself; the second, corrected in D422, gives about a hundred
million steps. The geometry's values differ by a quarter of a hundredth at the coarsest setting, the improvement
before that point has stalled, and the axis value has not settled at the finest setting.]

Smaller corrections: one condition holds only along one way of switching the damping off, a missed third window that
changes nothing, a constant that tends to 2.0 rather than 1.86, and an earlier verifier's harmless warning,
recorded.

**D421 (2026-10-31): the next angular pattern checked.** D417's argument that the slowest part of the correction
stays clean at spatial infinity, with the record's full equation, was computed for the simplest angular pattern and
claimed for all. The next pattern, with six components instead of four, has exactly the same structure, so the claim
is now checked on two patterns.

**D422 (2026-10-31): the record's smallest scale, settled from its own text.** The record uses two different small
numbers under one name. One belongs to the gauge, and D420's reading of it is the record's own. The other is the one
that limits the long chain, and its definition covers far more of the record's exponents than the record actually
computed. Including them, the number is about four times smaller than the record printed. So the long chain has at
least about a hundred million steps, and the loss it produces is at least about two hundred million derivatives.

**D423 (2026-10-31): the better gauge, one stage further.** The gauge condition of the alternative gauge also holds at
the next order: the extra term the gauge source brings lands in exactly the equation that a free piece of the
next-stage correction controls, and solving for that piece removes it at every harmonic checked. Why the condition then
stays true for all time is the standard argument, deduced and not checked here.

**D424 (2026-10-31): the derivative bound on a whole range of frequencies.** The weights used in the bounds do not
depend on the frequency, so every constant grows with the frequency in an explicit way. The bound found at the test
frequency therefore holds for every frequency below it, down to zero, with the constant falling to about 530 near
zero. This is still for the region between the horizon and the outer cut-off, not the record's full norms.
[D427: the 530 is an upper bound near zero, not the exact constant.]

**D425 (2026-10-31): the record's loss, as numbers.** With the scale settled in D422, the record's own accounting gives
a loss of at least about two hundred million derivatives from the long chain alone, and its inner loop runs more than a
million billion rounds in all. These are lower bounds on what the record's proof delivers, not on what the best proof
could do.

**D426 (2026-10-31): the clean expansion survives the black hole's mass, at first order.** The record's full
equation was carried to spatial infinity in flat space in D417. With the black hole's mass included to first order, the
correction it brings obeys an equation of the same kind, with no new problem point at spatial infinity, so the
expansion there stays free of logarithms. Higher orders in the mass, and the other angular patterns, are not done.

**D427 (2026-10-31): verifier 184 on the last six.** An independent reader re-ran D421 to D426 and broke none of them.
Three needed their wording tightened. One angular pattern's check covered three of the seven pieces that should vanish;
all seven are now checked, and they do. The bound near zero frequency is an upper bound, not the exact constant. And the
absence of logarithms at spatial infinity comes from that point being an ordinary point of the equation, not from the
signs of the exponents, which matter at the other end.

**D428 (2026-10-31): the better gauge, kept for all time.** D423 left one step argued but not checked: why the gauge
condition of the alternative gauge, once true at the start, stays true. That is now computed. The quantity that measures
the failure of the gauge obeys a wave equation of its own, the starting data can be chosen to make it zero, and the
constraint equations then make its rate of change zero too, so it stays zero. The last step, that a wave starting from
nothing stays nothing, is the standard argument, not recomputed here. The case of data given on a light cone rather than
at an instant is not done.

**D429 (2026-10-31): verifier 183 on D415 to D420.** The reader found three real errors. First, D420 offered two
readings of a small number in the record's proof; the record's own text excludes one of them, and the right one had
already been fixed in D422. Second, at the axis of the run the claims that the two treatments each settle and that the
geometry agrees to a thousandth were not borne out: at the finest setting the axis value moved again, and at the
coarsest the two treatments differ by a quarter of a hundredth. Third, the clean expansion at spatial infinity with the
record's full equation holds one angular pattern at a time and assuming uniqueness; for all patterns together a bound
uniform in the pattern is missing, so that condition is open again. Nine smaller points were corrected with them.

**D430 (2026-10-31): the record's gap condition does not bind, as far as the computed numbers go.** The record's
proof needs a small number to stay below the gaps of a certain set of exponents. With every exponent computed so far
put in at once, the smallest gap is still about fifty billionths, while the other condition on the same small number
already forces it below about twenty billionths. So the gap condition adds nothing from these exponents, and the long
chain's length stays at about a hundred million steps. Exponents the record does not list could still change this.

**D431 (2026-10-31): the derivative bound without the blind spot.** D404's bound on how fast the waves can vary
around the sphere switched itself off at the radius where light can orbit the black hole. On the range of frequencies
D424 covers, that blind spot costs only a larger constant: about 990 instead of about 810, set by the last angular
pattern before a closed formula takes over. It is still for the region between the horizon and the outer cut-off.

**D432 (2026-10-31): the finer runs are in.** The two runs with the step in both null directions halved finished,
and comparing all four settles what limits the accuracy where. Up to the time 1.8 it is the null step: halving it
changes the geometry by about a hundred-thousandth, while adding angular modes changes it by about a billionth. Between
1.8 and 2 it is the angular resolution instead, and only in a thin shell of small radius, between 1.0 and 1.2;
halving the null step leaves that difference unchanged there. After 2, near that shell, nothing converges yet; further
out the runs stay
close to each other until about 3.

**D433 (2026-10-31): verifier 185 on the last five.** Nothing was broken; the derivative bound without the blind spot
was confirmed as written. Four statements were tightened: the gauge argument needs the starting data to satisfy the
constraint equations and to be smooth enough for the energy estimate; the gap computation's comparison run cannot fail
by construction and is now called a consistency check (a stronger probe, admitting more exponents, still leaves the gap
condition slack); the error between the times 1.8 and 2 is described by what it depends on, not by what causes it; and
one test added earlier follows from another by linearity and is labelled so.

**D434 (2026-10-31): the clean expansion's leading number at the record's own setting.** D417 found the leading
number at spatial infinity for one test value of the record's damping; the record's own value is a million times
larger, which makes the equation very stiff. The stiffness turns out to sit only in solutions the data exclude, so the
number is well defined and computable, and it settles as the damping grows. It differs substantially from the
undamped one: one component the undamped equation sends to zero comes out of order one. Computed, not certified.

**D435 (2026-10-31): verifier 186 on D434.** The numbers held up, and running the damping on to a million million
puts the record's setting within about a millionth of the limit. One sentence claimed more than was computed: the
number found is for the simplest angular pattern only, and each other pattern has its own.

**D436 (2026-10-31): every angular pattern at the record's setting.** D434 found the clean expansion's leading
number for the simplest pattern only. Now every pattern up to twelve is done, of all three kinds. One kind never feels
the damping at all. For the other two, every pattern behaves as the simplest one did, with no trouble where the data
are given, and the numbers grow only like a power of the pattern's complexity, at most its square for the first three
rates of change. That is what summing all the patterns needs, but twelve patterns are evidence, not a proof for all.

**D437 (2026-10-31): the condition at spatial infinity, proved for all patterns.** D436 showed the first twelve
angular patterns behaving well; now a proof covers every pattern at once. The equation for each pattern has the same
shape whatever the pattern, with the pattern's complexity entering only in controlled places, and the friction it
carries at the light cone is the same for every pattern and points the right way. An energy argument then bounds every
pattern's leading number by one constant, and its rates of change by powers of the complexity. So the sum over all
patterns behaves, and the condition at spatial infinity for the record's full equation holds, at the record's setting,
given that the solution is unique. The constant is astronomically large, but it does not grow with the pattern.

**D438-D439 (2026-10-31): verifiers 187 and 188 on the last two.** Neither broke anything. The first checked the
reduction for every pattern against an explicit second pattern built independently, found that the behaviour at the
light cone is exactly the same for every pattern (so nothing goes wrong there at any pattern, not just the first
twelve), and fixed two bookkeeping factors. The second re-derived the proof for all patterns and confirmed it, with one
figure corrected (a growth ratio that had only been checked on special data) and the closing statement given back its
qualifiers: at the record's setting, for smooth data, assuming the solution is unique.

**D440 (2026-10-31): the gauge holds when the data sit on light cones.** D428 showed that the coordinate condition the
reduced equations rely on stays true once it holds at the start, but only for data given at one instant of time. The
record's own problem gives its data on light-like surfaces instead, where that argument does not apply. Now an exact
check shows the same thing there. On such a surface the condition's failure can only travel along the light rays, one
piece after another, and each piece stays zero if the data obey the surface's own constraint equations and the
condition holds where the two surfaces meet. Still assumed rather than computed: that such data exist (solving those
constraints, with the condition where the surfaces meet), the matter terms, and the standard uniqueness theorem for
data of this kind.

**D441 (2026-10-31): verifier 189 on D440.** Nothing broke. An independent computation, built a different way,
reproduces the three transport equations and their coefficients, and one of them was also derived by hand in every
dimension. The corrections are wording. The first equation is linear only once the solution is known (in terms of the
data alone it is quadratic in the unknown, though zero still solves it), and the summary entry had claimed more reach
than the main text.

**D442 (2026-10-31): a number the record left to chance.** The record's treatment of one slowly decaying term depends on
whether a certain coefficient is zero. Earlier work showed the answer cannot be read off locally and argued that it
depends on two smoothing functions the record never fixes. Now the coefficient has been computed outright, by solving the
equations from the black hole's horizon outwards, for 22 different choices of those functions and three settings of the
damping. It is never zero, and it changes with every choice, so the dependence is now measured rather than asserted. No
choice tried made it vanish, so for every choice computed, at the two damping strengths tried, the record does carry this
term; the record's own, much weaker damping was not computed.

**D443 (2026-10-31): verifier 190 on D442.** The number stands: the verifier rebuilt the equations independently and
recomputed the coefficient by a different numerical method, agreeing to nine digits. The corrections are about reach:
the result covers two damping settings, not the record's own; three of the 22 choices were the same baseline; and
whether those damping settings meet the record's smallness conditions was not checked.

**D445 (2026-11-01): where the large-domain simulation breaks.** The numerical evolution at the record's setting stops
converging near one axis, a little beyond where it was known to converge, and it was not known whether the method's
treatment of that axis was at fault or the solution itself. Rerunning with the incoming waves weakened answers it. At
half the record's strength or less the evolution converges to the end of the domain, axis included, to about one part in
a hundred million. The failure appears only between half and three quarters of the record's strength, grows very fast
with it, and tracks the solution's angular detail outgrowing the resolution. So the axis treatment is sound where the
waves are weaker, and the failure comes with sharpening detail. Whether at full strength that is a genuine singularity, a
steep but smooth feature, or the method failing only for large fields is the next question.

**D446 (2026-11-01): verifier 191 on D445.** The numbers stand: the full-strength runs are identical to the earlier
ones and every quoted figure checks. The reading was too confident in two places. The scan shows the method sound only
where the waves are weaker; at full strength it cannot yet tell a true singularity from a steep feature or from the
method failing only for large fields. And the weaker runs are not nearly linear, as claimed: they already respond
nonlinearly by about a fifth, and still converge, which makes the point stronger.

**D447 (2026-11-01): a condition that was assumed, now checked.** Carrying the solution's slow fall-off out to spatial
infinity needs the self-interaction terms beyond a certain shell to fall off faster than a stated rate. The record
expected them to, because the leading parts there no longer change in time, but had not checked it. A short exact
scaling check confirms it: products of such time-independent terms fall off two powers faster than required. What is
still unchecked are the terms that involve the smaller, less well described remainder.

**D448 (2026-11-01): the light-surface constraints can be solved.** D440 showed that the coordinate condition holds
for data on light-like surfaces if those data satisfy the surfaces' own constraint equations, but did not check that
such data exist. An exact computation now shows the constraints form a chain of ordinary differential equations along
the light rays: one for the overall size of the cross-sections, then one for the shift-like components, then one for
the remaining component, each with a nonzero leading coefficient. So they can be solved in turn from free data and
values where the two surfaces meet. What is left is matching the conditions at that meeting place.

**D449 (2026-11-01): verifier 192 on D447 and D448.** Both stand. The scaling check was redone with the record's exact
damping direction and still holds, and its numerical extraction was confirmed exact. For the light-surface constraints
the verifier re-derived the three leading coefficients independently, and asked for, and got, a further check that each
equation really leaves out what the chain needs it to leave out. The statements of what is solvable, and of what data
the meeting place supplies, are now stated precisely.

**D444 (2026-11-01): how much the trapped light costs at high frequency.** The proved bound on the time-independent
problem grows in proportion to the frequency, but the actual size of the solution operator had been measured only up
to a modest frequency. A faster method now measures it up to thirty-two times higher. The worst case is always the
angular pattern that sits exactly at the top of its potential barrier, the light trapped at the photon sphere, and the
size falls like the logarithm of the frequency divided by the frequency. So trapping costs only a logarithm, as the
general theory leads one to expect, and the proved bound is far from sharp there. This is a measurement and a fitted
law, not a proof.

**D450 (2026-11-01): the coefficient at the record's own setting.** D442 computed the coefficient at stronger damping
than the record's, because at the record's setting two of the solution's rates of fall-off differ by only three parts
in ten million and are hard to separate. They separate cleanly after all: the coefficient there is about 141, the same
to ten digits however the calculation is arranged. Its size comes from the near-coincidence, which forces it to almost
cancel a nearby term the equations require anyway. So at the record's own setting
too the term is present, and how the record's free smoothing functions are chosen changes it only slightly.

**D451 (2026-11-01): verifier 194 on D450.** The number stands: an independent method gives the same coefficient to
nine decimal places. The reading was corrected: the near-coincidence explains why the coefficient is large, but the
small remainder seen along one direction is not forced by it, and the full leftover term is larger in another
direction. The horizon smoothing function, not the weak damping, is what moves that remainder.

**D452 (2026-11-01): where the proved bound loses.** Set beside the measurements of D444, the proved bound is weakest
not at the trapped light but at the lowest angular patterns, where it grows in proportion to the frequency while the
true size there is small. At the highest frequency computed it is a hundred thousand times too large. A summary line
that had quoted the proved bound's better values for every pattern was corrected to the section's own table.

**D453 (2026-11-01): verifier 193 on D444.** The method and the numbers hold up: the norms agree with a dense
computation and with the independent solver to ten digits, and the finer and wider checks stay inside the stated
accuracy. The law fitted to them was stated too strongly. The largest size oscillates as the frequency changes, with a
period of about a half, the spacing of the trapped patterns, and the six frequencies computed all fall at the same
point of that cycle; a fine scan near frequency 12 runs about 9 % from peak to trough, the peaks about 2 % above the
fit. So the law holds at the frequencies sampled, its upper envelope appears to share its slope, and the loss is still
only logarithmic. The worst frequencies per pattern lie on that envelope, not on the fit, and the lowest pattern at low
frequency is covered by its own lemma, which the text now names.

**D454 (2026-11-01): the cross terms of the sources.** The condition between the two cones needs the nonlinear sources
to fall faster than the inverse fourth power of the radius. D447 showed that the leading parts' own products do. The
record's remainder class bounds every derivative by the same power, with no gain from differentiating, so its products
with the leading part were left open. Counting powers settles it: the worst term, the leading part times two
derivatives of the remainder, falls like the radius to the power minus four and a half, which is enough. A remainder
built to oscillate shows the bound is reached, and one whose derivatives do gain falls two powers faster, as the
earlier estimate assumed.

**D455 (2026-11-01): the conditions where the two cones meet.** The characteristic problem takes data on two null
cones, and where they cross the gauge condition must hold. Computed exactly there, it is one relation per component,
and each relation ties one number of the first cone to one of the second: how fast the first cone's cross-sections grow
to how one of the second cone's metric components starts, and the same with the cones exchanged, and the mixed
components in pairs. So the growth rates of both cones can be chosen freely, which corrects the earlier reading that
the gauge fixes the first cone's growth rate.

**D456 (2026-11-01): verifier 195 on D452 and D454.** Both hold, with corrections. For the proved bound: its widths
come from a fixed grid, and at the lowest pattern the best sits at the grid's edge; widths just beyond it are allowed
and lower the bound by about a third. The trapped patterns at the highest frequencies lie beyond the range the lemma's
constants were computed for, and the comparisons hold at the sampled frequencies. For the sources: the record's
remainder class does gain from derivatives along the spheres, only not along the radius, so the test function used was
outside the class. One that oscillates in the radius is inside it, and still reaches the bound. The bound stands, with
a margin of only half a power, which bears on the open question about half-integer powers.

**D457 (2026-11-01): no cut-off found that removes the term.** At the record's own setting the coefficient is about
141, and almost all of it is forced by a near-coincidence far out, which the record's free smoothing functions cannot
touch. Measured over every placement of a small change in those functions between the two ends of the computation, any
change of size up to one moves the coefficient by less than a tenth, and even enormous changes move it by at most about
seventeen. So within these choices the term stays, and the smaller gap bound is the one to carry. One family, a large
negative change in the horizon function, makes the calculation itself unreliable and is left undecided.

**D458 (2026-11-01): the axis failure looks like the method's.** At the record's full strength the computation breaks
down at the axis, and it was not known whether the solution itself turns singular there, develops a very sharp but
smooth feature, or the method fails. The breakdown begins at the grid point next to the axis, in the one field the
geometry there hardly depends on, and turns into a zigzag from point to point. Raising the rounding error by a factor
of 800 does not move it at the coarser setting. Packing more grid points near the axis, which would resolve a sharp
feature better, makes it come sooner and stronger, and makes a weaker wave that otherwise converges fail too. That
points to how the method treats the axis rather than to the solution, though not cleanly, since the packed grid has
costs of its own. The size of the circle at the axis, which does not depend on the coordinates, converges better than
the other quantities. The next step is an axis treatment that does not lose digits there.

**D459 (2026-11-01): verifier 196 on D455 and D457.** Both stand, with corrections. The conditions where the two cones
meet were re-derived by hand and symbolically; two of their remainders are now known exactly. The earlier reading was
right once the second cone's numbers are given, and wrong only in fixing both cones at once, so the correction had
overstated it. For the cut-off scan, the first-order figure is an estimate rather than a bound, since a cut-off near
the end of the range moves the coefficient slightly more, and the large-change ranges hold at the sampled sizes; the
conclusion that the term stays is unchanged.

**D460 (2026-11-01): a better multiplier lowers the one-derivative constant fourfold.** The certified constant for one
derivative, about 809, came from the lowest angular pattern, because the weight used in the proof is nearly flat at the
outer end of the region. A weight that is narrow toward the horizon, as the proof needs, but wider outside brings the
lowest pattern down to about 117, the next one from about 675 to 184, and every higher pattern below about 62, so the
whole constant would be about 184. This is computed in ordinary floating point and is not yet certified; the earlier
constants are reproduced as a control, and the certification is the next step.

**D461 (2026-11-01): the record's remainder bound is too weak for the last source term.** Between the two surfaces the
nonlinear terms must fall faster than the inverse fourth power of the radius. For the part of the solution that differs
from the record's approximation, the record bounds its size and its first derivatives by the inverse square of the
distance, with no improvement from differentiating, and says nothing about second derivatives. With only that, the
products of this remainder with itself and with the leading part fall exactly like the inverse fourth power, as an
example within the bound shows, and the terms with second derivatives are not controlled at all. The small powers of
the wavelength in front do not help, since the condition is about the power of the radius. So the record needs a
stronger remainder bound here.

**D462 (2026-11-01): verifier 197 on D458 and D460.** The packed-grid result does not say what D458 said. Only one of
its two runs fails, and that run carries forty times the rounding error at the axis and goes wrong mostly on the far
side, where the packed grid is coarser; the other run behaves like the plain grid. So the experiment cannot tell the
possibilities apart, and the reading that it points to the method's treatment of the axis is withdrawn, though nothing
found points to the solution itself. For the better multiplier, the numbers and the argument hold; the reason given for
one failed choice was wrong, and the higher patterns' bound is in a slightly weaker weight, which does not change the
constant of about 184.

**D463 (2026-11-01): the dusts do not disturb the order of the constraints.** The family carries two streams of null
dust. Their stress enters the constraint equations on a null surface algebraically, with no derivatives of the metric,
so the gauge still propagates, and the three constraints can still be solved one after another: the first gains a
source fixed by the data, the second stays linear in its unknown, and the third does not see the unknown the third step
solves for. A stream moving along the surface drops out there altogether.

**D464 (2026-11-01): verifier 198 on D461 and D463; D461's conclusion withdrawn.** The remainder's sources are as large
as D461 said where they act, but they act only in a band of bounded advanced time next to the first surface, since that
is the only region where the record bounds the remainder, and spatial infinity lies at infinite advanced time. A source
confined to such a band reaches the far region one power weaker: in a simple model a full source shifts the coefficient
that matters by one half, while the same source cut to the band only contributes at the next order. So the record does
not need a stronger bound there, and the second derivatives are bounded elsewhere in the record after all. The dust
result stands, with two clarifications.

**D465 (2026-11-01): the cut-off scan, carried to the edge of the record's freedom.** D457 varied the smoothing
functions only near the horizon. Farther out the damping function's influence on the coefficient stops falling: it
settles at about seven hundredths per unit of radius. But the record confines that function to within five horizon
radii, so over everything it allows a change of size one moves the coefficient by about a fifth, against the 141 that
is forced. The other function's influence keeps falling and is negligible. So the term stays for every such choice the
record permits.

**D466 (2026-11-01): the better multiplier, certified for every pattern but the lowest.** The improvement found in D460
is now proved, not just computed, for every angular pattern from the first up: interval arithmetic checks the
positivity everywhere it is needed, with explicit bounds for the two ends, and the resulting constant over those
patterns is at most about 185, against 675 before. The lowest pattern needs an extra correction term, which is computed
but not yet certified.

**D467 (2026-11-01): half powers are allowed.** BEYOND5 had left open whether the record's solution class allows terms
falling like half-integer powers of the distance. Read at source, it does: near null infinity the class is built on a
coordinate that is the square root of the natural one, so half steps appear automatically, and the data are allowed any
exponents above a threshold, not only whole numbers. The integer-power condition used earlier is a convenient
sufficient test, not a description of the class. Whether a half-power term coming from the sources keeps the record's
data norm finite depends on that norm's weights, which are not read here.

**D468 (2026-11-01): two checks confirmed, three statements tightened.** The independent check of the strip computation
and of the cut-off sensitivities confirmed both, with separate code. Three statements said more than was shown. That a
source confined near the incoming null surface enters one power lower is shown in the spherically symmetric model, not
yet in general, and beyond the region where the approximation is defined nothing bounds the remainder. One of the two
dust streams was named for the other. And the 0.21 left out two short intervals; computed now, they make it 0.22. No
conclusion changes.

**D469 (2026-11-01): the certificate and the reading stand.** The independent check found no error in the certified
multiplier bound or in the reading of the solution class. It asked for tests showing that the certificate's tail
estimates and its constants step can fail; they are now included and fail where they should. It also asked for one
monotonicity step to be stated, which now is. On the reading: half powers are admitted at the boundary that matters
because nothing in the data's conditions asks for whole numbers, and the evidence from the other boundary, which had been
quoted first, bears on that boundary only.

**D470 (2026-11-01): what the dusts need on a null surface.** The earlier check took the two dust streams' densities on a
null surface as given. Computed exactly in four and five dimensions: the stream that moves along the surface is not free
there; its density is carried along the surface's light rays from where they start, by an equation whose one coefficient
the gauge condition fixes. The stream that crosses the surface can be prescribed freely on it, and its equations then fix
how it leaves. So of the record's two streams, one is chosen on each surface and the other is carried in from the corner.

**D471 (2026-11-01): the dust result stands, and is simpler than stated.** The independent check reproduced it by hand
and found that, once the gauge condition is used, the surface's own focusing drops out: the stream along the surface
simply grows or decays at the rate the gauge source sets. It also made the scope exact: a crossing stream in general
carries several free functions on the surface, the record's carries one, and the other surface follows by symmetry rather
than by computation.

**D472 (2026-11-01): no cut-off found makes the coefficient vanish, now to second order.** The earlier scans beyond the
matching radius were only first-order, and very large negative choices of one cut-off had been left undecided because the
numerics broke down there. With the horizon solutions kept orthonormal along the way, which does not change the quantity
computed, every case is now decided: the coefficient stays above 107 in every scan, against 141.4 at the record's choice,
and never changes sign; the apparent sign change the old numerics showed was their failure.

**D473 (2026-11-01): the better multiplier now covers the spherically symmetric mode too.** The improved estimate
certified for every harmonic but the lowest needed, for the lowest, one extra correction term, as the old estimate had.
That term is now found and checked by rigorous interval arithmetic, including both infinite ends. So a single choice of
multiplier certifies every harmonic, and the overall constant at the sampled frequency falls from 808.6 to 184.8, about a
factor of four and a half.

**D474 (2026-11-01): the near-surface sources stay one power down in the higher modes too.** The model showing that
sources confined near the incoming null surface arrive one power lower than a source everywhere had only been run for the
spherically symmetric mode. Run now for the next four angular modes, it shows the same or better: one power lower for two
of them, and lower still, below what the numerics resolve, for the other two.

**D476 (2026-11-01): what the literature already guarantees for the null-surface problem.** Read at source, a standard
review states the theorem that data on two intersecting null surfaces determine a solution near their intersection,
uniquely, for vacuum and for matter whose energy flux through the surface involves no derivatives, provided the matter's
own equations are well posed. The record's two dust streams meet both conditions, by the earlier checks. The guarantee is
only near the intersection; further out it is open.

**D477 (2026-11-01): the improved constant holds in the original norm too.** The better multiplier measures the angular
part of the solution with a slightly different weight from the one the estimate was first stated in. The two weights are
now compared rigorously: one is everywhere at least 0.71 times the other on the region concerned. That is enough for the
improved overall constant, 184.8 against 808.6, to hold in the original weight as well.

**D478 (2026-11-01): the certificate for the lowest mode stands; its printed digits are now rounded the safe way.** The
independent check re-derived every bound and sampled the functions at high precision, finding no error. It found that a
few printed constants had been rounded to the nearest digit rather than in the direction that keeps them true bounds, by
a unit in the last place. They are corrected, and the checks now always round outward.

**D479 (2026-11-01): the coefficient also survives changes close to the horizon.** The last untested stretch of the
cut-off functions lay just outside the black hole, where the computation started from a series. Starting the series
closer in opened most of that stretch; there too no change, however large, brings the coefficient near zero: it stays
between 140.3 and 142.0.

**D480 (2026-11-01): the weight comparison and the rounding fix stand; the literature reading is narrowed.** The
independent check confirmed the certified weight ratio and the safer rounding. It could not reach the paper quoted for
the null-surface theorem, so the quotations were checked here against the paper's text instead. It also pointed out that
the theorem needs one more assumption than was spelled out, now stated; and that the no-condition-at-the-corner claim
holds for the record's own dust streams, not for every possible one.

**D481 (2026-11-01): both results stand, and one has an exact formula.** The independent check reproduced the coefficient
scans with three different integrators, and noted that the ranges quoted were over the sampled amplitudes only. For the
near-surface sources it solved the model exactly: the coefficient that decides whether they arrive one power lower is
minus pi over four for the symmetric mode, and exactly zero for every even mode from the second on, where they arrive two
powers lower.

**D482 (2026-11-01): the coefficient can vanish after all.** The near-horizon scan had sampled only twelve amplitudes.
The independent check scanned between them and found that the coefficient swings through infinity and through zero at
particular large amplitudes, about 1,600 and 15,000 times the natural size of the cut-off. The record's definition does
not forbid such cut-offs. So the earlier claim that no choice makes the coefficient vanish is withdrawn: it is safely
nonzero at the record's own choice and near it, but not for every allowed one.

**D484 (2026-11-01): the record's gauge fits the theorem's.** The null-surface theorem is stated with its own choice of
gauge. Read closely, that choice's reference metric plays no real role, and its source term is fixed on the surfaces by
the data and free off them. The record's gauge differs only by terms without derivatives of the metric, which do not
change the kind of equation the theorem treats.

**D475 (2026-11-01): the curvature where the numerics fail.** Followed through the earlier runs at five wave strengths,
the curvature, which no choice of coordinates can disguise, stays within a few times its background value wherever the
two resolutions agree, and shows no sign of running away before the numerics fail. Where they fail, the curvature itself
is unresolved at every angle, not only near the axis. So the failure is real in the geometry as computed, but nothing
resolved points to a singularity.

**D485 (2026-11-01): the curvature check holds; the gauge argument needed a better reason.** An independent check
reproduced every curvature number. It found the growth with wave strength more varied than stated, the unresolved values
starting lower, and, at the two strongest waves, convergence lost first away from the axis; these are corrected. On the
gauge, the reason given was wrong: the record's choice does add terms with derivatives of the metric, but only first
derivatives, so the equations stay of the kind the theorem treats and the conclusion holds.

**D486 (2026-11-01): at high frequency the bound now falls instead of growing.** The explicit bound for each angular mode
grew in proportion to the frequency, while the true size of the resolvent falls. Two changes reverse that. The modes that
pass over the potential barrier already have a simple bound that falls; and for the modes near the photon sphere the
weight used in the estimate is made sharper at the peak and gentler away from it. Taken over every mode, the bound now
falls from about 11 to about 1 as the frequency goes from 3 to 96, within a factor of 10 to 20 of the true size, where it
used to be off by up to a hundred thousand. Computed, not yet certified.

**D487 (2026-11-01): the strip, for the full equations.** Sources confined to a band along the incoming null surface were
known, in a model equation, to reach the far region one order lower than sources spread everywhere. Seen from far away
the band is a thin layer, so its whole effect is a jump across it, and the rest is a solution of the equations with no
source. That reproduces the model's exact answer, and for the record's own equations, in every angular mode computed, it
gives the same order with no logarithm. So these sources do not touch the coefficient the far-field statement needs.

**D488 (2026-11-01): further than the corner, for empty space.** The theorem used so far gives a solution only near the
place where the two initial null surfaces meet. Two later papers push that to a whole band along both surfaces: the first
in four dimensions, the second in every higher dimension, five included, but only for empty space. The record's surfaces
carry streams of null dust, which neither paper treats, so for the record the corner is still as far as the reading goes;
the likely route to the band is clear but not carried out.

**D490 (2026-11-01): the route for the dust is not the easy one.** The check confirmed every quotation and reading. But
the route called clear for the dust streams loses a derivative: the dust's own equation feeds an angular derivative of
the geometry back into the system, which then asks for one more, without end. The known way round is a different, partly
elliptic system, worked out in four dimensions; nothing comparable is known here for five. The band the earlier papers
give may also thin out far along the surfaces.

**D483 (2026-11-01): where the coefficient vanishes.** Sampling the coefficient had missed its zeros, because each comes
paired with a blow-up just beside it, where the coefficient returns to its sign. Scanning instead for the blow-ups, which
a smooth quantity marks by changing sign, finds them only for very large changes of the record's choices close to the
horizon: one in one family, four in another, each with its zero beside it, and none at all for changes further out, up to
amplitudes a hundred thousand times the record's own.

**D491 (2026-11-01): the strip's corrections come in whole powers.** The independent check confirmed the strip's main
result, but not what was said of its next terms: they come in whole powers of the distance, not the fractional ones
claimed, because the equations do not change under a shift in time, so the band's thickness only adds a Taylor series.
The record's own model computation had shown the first of them already. The fractional powers were an artefact, and the
question they raised falls away.

**D489 (2026-11-01): the curvature check, with the time grid refined too.** The earlier check had only refined the
angles. Doubling the grid in the two null directions as well changes the curvature by a fraction of a per cent where it
had settled, so the moderate curvature before the failure stands. Where the failure begins, the angular grid is what
limits the computation, not the time step.

**D492 (2026-11-01): the strip's coefficient, for every angular mode at once.** The strip result had been checked mode by
mode up to twelve. The argument that bounded the full problem uniformly in the angular mode carries over to the strip's
order with one shift, so the strip's coefficient is bounded for every mode at once. The bound is enormous, as the earlier
one was, but it does not grow with the mode.

**D493 (2026-11-01): the high-frequency bound, checked from scratch.** An independent reimplementation reproduced every
number of the new high-frequency bound and confirmed it lies above the true size wherever it was compared. It corrected
where the worst angular mode sits (a few modes below the one trapped at the photon sphere, not just below the barrier), a
small grid omission that had printed the bounds a hair too low, and several loose figures. The bound is 9.5 to 19 times
the true size, as stated after the corrections.

**D494 (2026-11-01): the dust theorem, read.** The one theorem that handles streams of null dust like the record's, along
the two null directions and even as thin shells, was read at source. It gives a solution in a band along a whole initial
surface, as the record would need, but it is proved in four dimensions, on two-spheres, and part of its proof leans on
other four-dimensional results. A five-dimensional version is not known here.

**D495 (2026-11-01): the dust theorem, read again.** The check confirmed every quotation and corrected the details: which
of the two initial surfaces the band runs along, where the paper defines its dusts, that its two-spheres could be any
closed surfaces (so the restriction is to four dimensions, not to spheres), and that its solutions are weak ones. It also
noted that the record's dusts match the paper's only if they run along null surfaces built from the metric, which the
record's coordinates do not guarantee away from the initial surfaces.

**D496 (2026-11-01): the strip, out to mode forty.** Computed out to angular mode forty, the strip's coefficients level
off for one family of modes and fall for the other, as the bound proved for every mode says they must not exceed. They
are computed at the record's own damping strength, which matters at high modes.

**D497 (2026-11-01): the new bound, certified at one frequency.** At the frequency where the earlier certified bounds
were worked out, the new high-frequency bound is now certified too, by arithmetic that keeps track of every rounding: for
every angular mode the size of the resolvent there is at most about 11, where the best certified figure had been about
359. The same route can be repeated at higher frequencies.

**D498 (2026-11-01): where the coefficient vanishes, checked.** An independent check found every blow-up and every zero
of the coefficient at the same place to all printed digits, and a scan five to ten times finer found no others. It
corrected how close to breaking the computation is near them, which had been overstated a hundred-thousand-fold, and
listed the kinds of pairs a sign scan of this sort cannot see.

**D499 (2026-11-01): the curvature check, checked.** Every number reproduced, but the curvature had first been computed
on runs made without the extra-precision step at the axis, not on the runs the record named; the two agree where the
curvature settles, not after. And the small angular differences quoted where it settles came from the way values were
interpolated between grid points: done properly they are a thousand times smaller, so there the time step, not the
angular grid, sets the error. The moderate curvature before the failure stands.

**D500 (2026-11-01): the strip's uniform bound, checked.** An independent check re-derived the argument and found that it
does not depend on the degree it was first written for, so it applies at the strip's degree; every constant and every
computed coefficient reproduced. It noted that two of the program's steps printed numbers without judging them (now
judged), that one check could not fail at a bound so large, and that the bound covers the first two strip coefficients
but not the later ones.

**D501 (2026-11-01): the certified bound, certified again.** An independent check redid the certificate with a different
interval library and derivatives taken automatically rather than by formula, and got the same bound, about 11. It
corrected the comparison: the best earlier certified figure was about 275, not 359.

**D502 (2026-11-01): the strip, for the last kind of mode.** The one family of angular modes not yet treated, the purely
angular ripples, turns out to behave exactly like the simplest model: the record's full equations reduce to it there,
checked exactly on every such mode of the three lowest orders. So the strip's coefficient is known in closed form for
every one of these modes: it vanishes for every even mode, is small for the odd ones, and shrinks as the mode grows.

**D503 (2026-11-01): the bound, certified at five more frequencies.** The certificate that fixed the bound at one
frequency now runs at any, with the multiplier chosen for each: at frequencies two to thirty-two times higher the
certified bounds are about 5.9, 3.8, 2.4, 1.5 and 1.0, within one per cent of the computed ones and falling as the
frequency rises. Between the sampled frequencies the bound is still only computed, though the same pieces would certify
whole intervals.

**D504 (2026-11-01): the last kind of mode, checked.** An independent check proved the reduction a second way and
confirmed every number. It corrected the summary: the check was exact on one random mixture of the modes at each order,
not on every mode; and at even modes it is the leading coefficient that vanishes, the strip still entering one order
later, with a small coefficient that also shrinks as the mode grows.

**D505 (2026-11-01): the five new certificates, checked.** An independent check certified the same bounds again with a
different interval library, slightly tighter. It found that one of the sanity checks meant to show the certificate could
fail was, at the three highest frequencies, testing a formula outside the range where it holds; that check is now
restricted to its valid range, and a different check that does fail is added. The bounds themselves are unaffected.

**D506 (2026-11-01): the bound, certified across the whole band.** The parts of the certificate that do not depend on the
frequency were certified once for each angular mode up to 190, and the rest is an explicit formula in the frequency, so
every frequency from 3 to 96 is now certified, not just six of them: the resolvent is at most about 11.5 there, for every
angular mode, close to the computed worst case of 11.35. Together with the earlier certified bounds below 3, every
frequency up to 96 is covered.

**D507 (2026-11-01): how many derivatives the proof spends.** An open condition in the count of derivatives the record's
proof uses up was settled from the proof's own bookkeeping: a step repeated more than a million billion times costs at
least one derivative each time, so the proof as written spends at least about 10¹⁵ derivatives, not 10⁸. This is what the
written argument costs, not what the result needs; the number is set by one very small spectral gap.

**D508 (2026-11-01): the strip's term fits the data class.** The condition the record uses to put data in its class asks
only for smooth expansions in inverse powers of the radius. The strip's contribution is such an expansion, mode by mode,
and its derivatives grow only polynomially with the mode, so for a smooth source the contribution fits the class. What is
still missing is that the record's actual sources have such an expansion: the record bounds them, but does not expand
them.

**D509 (2026-11-01): the derivative count, checked.** An independent reading confirmed that each repetition of the step
costs derivatives, but for a different reason than the one given: the record's summary of that step named an operation
the step does not perform, while the step does apply second-order operators, which cost two derivatives each time. So the
count is at least twice what was stated, and two of the printed figures were rounded slightly too high.

**D510 (2026-11-01): the data-class argument, checked.** An independent check confirmed the argument and closed small
gaps in it: the purely angular modes and the two lowest modes needed their own sentence, the record poses its data on a
slightly tilted surface rather than a flat one (the argument carries over), and the computed check was worded more
strongly than a check over the first forty modes can bear.

**D511 (2026-11-01): the whole-band certificate, checked.** An independent check, with its own code and a different
arithmetic library, certified the bound again for every frequency from 3 to 96 and every angular mode, and found it
slightly smaller (11.46 against 11.48). It corrected figures printed beside the result: the number of steps in the
largest single certificate, the value of one auxiliary quantity, how densely the bound was compared with the
floating-point one, and the constant that applies below frequency 3, which is much larger (about 275) than the band's.
The earlier log entry's 'computed worst case of 11.35' is the floating-point value of the same bound; the computed
resolvent itself is about ten times smaller.

**D512 (2026-11-01): two crossing wave families, the step that regains a derivative.** With one family of waves, the
record's proof removes its one dangerous large term by splitting off a piece carried along the wave. With two families
crossing, the same split along each family's own direction removes every large term at once, in the gauge the record
uses. What remains of the interaction is of ordinary size, and the two split-off pieces then feed each other through
bounded terms, which a standard growth argument should control; that argument is not yet written out. In the alternative
gauge proposed earlier for two families, which had looked better, the split brings a large interaction back.

**D513 (2026-11-01): the two-family split, checked.** An independent check found a sign error in how the split-off
pieces are carried along the waves: the convention of the record's transport, which runs against the wave's direction,
was copied onto one that runs with it. As written the large terms would have doubled instead of cancelling. With the
sign corrected the argument stands, and the check confirmed the rest of it, including that the alternative gauge does
bring a large interaction back.

**D514 (2026-11-01): a second long loop in the derivative count.** The step repeated more than a million billion times
(D507) has a twin. The levels below a certain order run a loop of the same length, which restarts at every level and
does not depend on any fine structure. So the record's proof spends at least twice as many derivatives as counted
before, more than 5 × 10¹⁵. An upper figure still needs two more loops counted, whose lengths do depend on that fine
structure.

**D515 (2026-11-01): the second wave profile's failure, read by curvature.** For the record's second, shorter wave
profile, the curvature invariant was computed at three angular resolutions. It is resolved, and close to the black
hole's own, everywhere until a certain time. After that it first stops agreeing between resolutions away from the axis,
and only later at the axis where the solver had seemed to fail; the very large values near that axis come from the
finest resolution alone. This points to a defect of the numerical scheme there rather than of the solution, though it
does not prove it.

**D516 (2026-11-01): the second long loop, checked.** An independent reading confirmed the doubled derivative count and
its figures. It corrected which of the record's steps is the second of the two loops whose length depends on fine
structure, and how the first of them should be bounded.

**D517 (2026-11-01): half powers at spatial infinity.** The record measures its initial data in a norm built around a
chosen list of allowed powers of the inverse radius. For the list the record uses, whole powers only, a half power such
as one over the radius to the five halves makes that norm infinite. But the record's own rules allow a list with half
powers too, and with it such data are admitted, by the same argument. The price is that the choice feeds into a gap
condition later in the proof, whose margin, and with it the derivative count, would then need recomputing.

**D518 (2026-11-01): the second wave profile's curvature, checked.** An independent check reproduced the curvature
computation exactly and found the conclusion stronger than stated: where the finest resolution shows the huge values, it
even has the wrong sign, while the two coarser ones agree with each other and stay close to the black hole's own
curvature.

**D519 (2026-11-01): half powers, checked.** An independent reading confirmed that half powers are admitted, but showed
that admitting them costs nothing further: the record's construction already carries half powers in the list that the
later gap condition sees, whatever list the data use. So the gap condition and the derivative count are unchanged; at
most some logarithmic orders rise.

**D520 (2026-11-01): the far-region sources are smoother than their bound.** The record's estimate in the far region
also controls derivatives along the spheres, at no cost, so the sources that feed the strip have a fixed number of
smooth angular derivatives, uniformly out to infinity. That is enough for the data class if the far-region estimate is
taken to a high enough order. The record does this for the near region but not for the far one; that step, and one
limit, remain.

**D521 (2026-11-01): the far-region step was already in the record.** An independent check found that the record already
takes its far-region estimate to every order for a fixed wavelength, and passes it to the actual solution, which is all
that was needed: the sources feeding the strip are smooth along the spheres to every order. What is left is their
dependence along the radius, which no argument so far controls; that is now the open item.

**D522 (2026-11-01): the record's core estimate with two wave families.** The section of the record that removes the
dangerous large term was carried over to two crossing families, step by step. Two things change. The pieces split off
along each family must be defined together, as a small coupled system, because each family's wave leaves an oscillating
trace in the other's direction. And each family's key equation picks up a bounded coupling to the other's. With those,
every term is of the kind the record's estimate already handles. Still missing: the two-family approximate solution
beyond its first stage, and the estimate written out in full.

**D523 (2026-11-01): the two-family core estimate, checked.** An independent check recomputed the key identities by
computer algebra, confirmed the bookkeeping by two routes, and found one omitted small term, of a kind the estimate
already controls, and some wording to tighten.

**D524 (2026-11-01): a finer grid makes it worse.** At the second wave profile, the angular resolution was raised once
more without refining the time grid. The finer run is less accurate from the start and blows up earlier, everywhere
around the circle, while the two coarser runs still agree with each other. A real feature of the solution would sharpen
under refinement, not appear earlier. This points to the numerical scheme, as the same experiment did for the first
profile. Both grids refined together are now running.

**D525 (2026-11-01): the finer grid's failure, checked.** An independent check confirmed the finding and every figure,
and showed that the largest values quoted came from cells next to the solver's own cut; away from it the failure is ten
times smaller but still huge and still early. It also recalled that for the first profile the simplest explanation, time
steps too coarse for the angular grid, did not survive a test, so the runs now going will decide it here.

**D526 (2026-11-01): the two-family approximate solution to every order.** The record builds its approximate solution
stage by stage, each stage a linear system along the wave. With two crossing families the same works. Each family's pure
oscillations are carried along its own direction, and the mixed ones, which oscillate in both phases at once, are fixed
by a simple division. That division never gets close to zero, so nothing is lost. What remains is the domain and the
initial data for two families.

**D527 (2026-11-01): the two-family approximate solution, checked.** An independent check recomputed the key division by
computer algebra and confirmed the construction. It found that each stage's mixed oscillations come out one derivative
less smooth than the previous stage's, which costs nothing for smooth data, and it named one coefficient the write-up
had left implicit.

**D528 (2026-11-01): the trapping bound certified up to twice the frequency.** The rigorous bound on the black hole's
resolvent near its trapped orbits, which held for every frequency from 3 to 96, was run on to 192 and holds there too,
with the same largest value, 11.48, and a bound that keeps falling as the frequency rises (0.66 at 192). The run took an
hour and a half.

**D529 (2026-11-01): one of the two uncounted loops, counted.** Of the two repeated steps whose length was still
unknown, one advances by the smallest exponent the proof's expansions contain. Read off the record's own list of
exponents, that step is about seventeen times the smallest admissible gap, so this loop is shorter than the two already
counted, unless the record admits one further exponent that none of its cited states carries; if it does, this loop
becomes by far the longest. Which is the case is not settled by the record's text.

**D530 (2026-11-01): the far strip's data inherit the sources' radial shape, nothing worse.** The narrow strip of
sources along the incoming light cone was shown, exactly in the model and by deduction for the full equations, to pass
on whatever power-law expansion its sources have along the cone, shifted by three powers, with no logarithms. So what is
open is only whether the remainder has such an expansion out toward past infinity. A model computation shows why it
matters: a remainder that oscillated along the cone would leave the initial data rough at infinity, outside the class
the final assembly needs. The record's waves are incoming and do not oscillate that way, but the record does not prove
the remainder doesn't.

**D531 (2026-11-01): the uncounted loop, checked.** An independent reading confirmed every number but corrected the
headline. Each chain of that loop is shorter than one level's worth of the loop already counted, but there is one chain
per exponent of a function the record does not list, so the whole loop is shorter only if there are fewer than about
nine of them. It also stated two things the note had assumed: why reflected roots are left out, and why the record's
other classes add nothing small.

**D532 (2026-11-01): the bound up to frequency 192, checked.** An independent check re-certified the last intervals with
its own interval arithmetic and found no error of substance. It corrected the wording: the bound does rise a little
between frequencies 3 and 3.25 before falling, one lower bound had been rounded the wrong way, and three places still
gave the old range.

**D533 (2026-11-01): the region of the proof, for two kinds of dust.** The proof's first lemma, which fixes the region
where everything happens and checks its boundaries are the right kind, was carried over to two crossing streams of dust.
The background then looks like the record's with one extra function, which the outgoing dust can only push in the
harmless direction, so every inequality holds with at least the record's margin, except one: the inner boundary must
still lie inside the black hole, which fails if the outgoing dust carries off too much mass. A computed example shows
both the normal case and that failure.

**D534 (2026-11-01): the last uncounted loop, bounded in form.** The second repeated step whose length was unknown turns
out to be governed by a different small number from the one assumed: the smallest exponent of the corrections a black
hole makes to flat-space solutions near future timelike infinity, which the record never computes. And each of its
rounds clears a whole window at once, so its length per level is that window divided by this number. If the number is as
large as the record's smallest root, the loop is about one twentieth of the counted ones; computing it from the
five-dimensional black hole is the next step.

**D535 (2026-11-01): the far strip, checked.** An independent check found no error of substance and turned one deduction
into a computation: the full equations' profile reduction behaves exactly as claimed at four non-integer powers. It also
found the consequence stronger than stated: a remainder oscillating along the cone would push the data out of the
required class already at the first derivative, not the second.

**D536 (2026-11-01): what the far-strip question needs, mapped.** The record already controls one derivative along the
strip for the parts of its approximate solution built by integrating along light rays, but not for the rest, nor for the
remainder. The natural tool is the scaling symmetry of flat space. But even full control of that kind is not enough: the
data need an actual expansion in inverse powers of the radius, which the equations' transport structure should give step
by step, provided one logarithmic term is kept out.

**D537 (2026-11-01): the two-dust region, checked.** An independent check confirmed the algebra but found the
computation covered too little: the inner boundary had been tested only at the last moment of the run. On a larger
computed region it holds all along, with room to spare. It also found that one conclusion, that the light rays reach the
initial surface, needs the background on the whole region, which is still to be built.

**D538 (2026-11-01): the last loop, checked and tightened.** An independent reading found that the record's own
bookkeeping already fixes the unknown step from below by its smallest root, so no new computation is needed for the
bound: that loop is at most about one seventeenth of the counted ones. Whether it is even shorter, a single round per
level, depends on one term the record does not settle.

**D539 (2026-11-01): the last loop's length, settled at the record's point.** The term that decides whether the last
loop takes one round or about a million and a half per level was already computed in this note's own earlier work, and
it is present, so the loop takes the longer count, still about one seventeenth of the loops already counted.

**D540 (2026-11-01): the far-strip expansion was already in the record.** An independent reading found that the record's
eleventh section already proves what the last two notes called open: the actual solution has an expansion in inverse
half-powers of the radius toward past infinity, with no logarithms, at each fixed wavelength. So for the solution itself
the question is settled; what is left is the same expansion for the parts of the approximate solution built by energy
rather than by integration along light rays.

**D541 (2026-11-01): the last loop, unsettled again.** An independent check found that the bound of the last two entries
rests on reading the record's lists of exponents as built from the black hole's actual roots. The record writes them
more loosely, as any list above a tiny threshold. Read that way, the two loops could be far longer than the ones already
counted, by up to about a hundred times. So which reading the record's construction supports now decides the order of
the loss; "settled" in the previous entry was premature.

**D542 (2026-11-01): the reading, settled by the record's construction.** The record's loose notation for exponent lists
turns out to stand for lists its construction builds from the black hole's actual roots, each state's exponents being
its leading one plus whole numbers or a root plus whole numbers. Tracing which states can produce a small exponent
leaves only one, the boost state, with the record's smallest root. So both remaining loops are bounded as the earlier
entries said, the last one at about one seventeenth of the counted ones.

**D543 (2026-11-01): the second wave profile's blow-up was the grid's.** Refining the time steps along with the angular
resolution made the huge curvature values at the finest angular grid disappear: the curvature stays within a small
multiple of the black hole's own, and the two finest angular grids agree closely until late times. So the earlier
blow-up was the angular grid outrunning the time step, not the solution. Late times near the axis still need finer
grids.

**D544 (2026-11-01): the reading, checked.** An independent check confirmed the conclusion, that the smallest exponent
any state contributes is the record's smallest root, by going through every family of states, but found the argument
given for it wrong in two places, including one family it had claimed without reading. The argument is now the right
one: a smaller exponent would need a state starting just above two, and none does.

**D545 (2026-11-01): the approximate solution's parts, by the same induction.** The parts of the approximate solution
built by energy have explicit leading terms and remainders that solve equations of the same two kinds the record's
eleventh section already handles: a wave equation and transports along light rays. Running that section's step-by-step
argument on them should give each part the same expansion toward past infinity, with no logarithms. With that, the far
strip's contribution to the data would be in the class the final assembly accepts. The induction is described, not yet
written out.

**D546 (2026-11-01): the high-curvature boundary for two dusts.** The curvature that defines where the proof stops was
computed exactly for two crossing dusts: it is the black hole's own term plus a never-negative term from the crossing.
So the region keeps the record's shape, and both remaining conditions of the region's lemma follow from one: the mass
inside must stay above the record's minimum, which limits how much mass the outgoing dust may carry away.

**D547 (2026-11-01): the second wave profile, checked.** An independent check reproduced every number and confirmed that
the blow-up is gone on the finer grid, but corrected where the remaining disagreement lies (off the axis, not at it) and
showed that the late-time figures depend on how the curvature's time derivatives are differenced; with a more accurate
stencil they are smaller still.

**D548 (2026-11-01): the approximant's expansion, checked.** An independent check found that one of the three equations
had been matched to the wrong lemma: the phase correction's transport is a plain integration along the incoming rays,
not the damped transport the lemma covers, and it expands on its own with no logarithm. More seriously, the lemma used
for the third equation gives only a first term and a remainder, so the approximant's full expansion, and with it the
claim about the far strip, is conditional on expanding that equation's coefficient, which the record does not do.

**D549 (2026-11-01): the two-dust curvature region, checked.** An independent check reproduced the curvature formula by
a different computation, but found that the inner boundary's condition had been taken from the wrong place: the mass
must be bounded below on the whole region, the inner boundary included, where the outgoing dust can have carried mass
away, not only on the high-curvature region. With that bound, as in the record, the condition holds; and the second
property needs no mass condition at all. The region is no longer a simple radius, so "keeps the record's shape" was too
strong.

**D550 (2026-11-01): the inner loop's length, from the record's own bookkeeping.** The count of the second-level rounds
had two open factors, the number of starting exponents and their logarithm orders. The record bounds both through one
set it defines, in which every exponent of that level lies and where overlapping chains are counted once. Counting only
the part of the set the record names already gives about 7.5 million exponents per level, under a third of the counted
inner rounds, so whether the loop is shorter depends on generators the record does not list. The record's ceiling on the
logarithm orders, though, is about 2 × 10¹³ per exponent, so its own bookkeeping does not bound this loop below the
counted ones; only the orders actually produced could, and they are not computed.

**D551 (2026-11-01): the missing coefficient expands.** The check of the approximant's expansion had left one condition:
the coefficient in the third equation had to have an expansion of its own. Reading how the record builds that operator
shows it depends only on the background and on the leading wave, the later corrections cancelling out, and both are
given by exact formulas with finitely many powers of the radius. So the lemma can be applied again and again, each step
half a power further, and never meets the one power where a logarithm would appear. What is left is to write the
induction out with its derivative bounds.

**D552 (2026-11-01): the two-dust background exists as far as the proof needs.** A published continuation criterion for
crossing null dusts in four dimensions (Moschidis 2017) carries over to five with one change, the cube of the radius in
place of its square. It shows the two-dust background can be continued as long as the radius stays away from zero, each
bound following from the data and the ones before it. Since the inner boundary is trapped, the region the proof uses
never reaches the centre, so the background exists there given its data. What remains for this family is the outgoing
dust's data at past null infinity.

**D553 (2026-11-01): what each round of the two uncounted loops costs.** The record's own accounting charges a round of
the second-level loop exactly what it charges an inner round, since both invert the same model operator and apply the
full operator to the result; one application also handles all the logarithm powers of an exponent at once. A round of
the other loop costs at least four plus the loss of a resonance inverse the record never computes, so that loop stays
below the counted ones only if that unknown loss is under about thirty.

**D554 (2026-11-01): the inner loop's bound, checked.** An independent check reproduced every number. It corrected one
comparison, which had set a count of rounds against a loss, and narrowed two statements: the thresholds hold at the
largest admissible step and loosen as it shrinks, and the merging of chains rests on the construction's reading of the
increments, since the record says only that the set is finite. With one round per exponent, as the record's own
proposition allows, the question stays open rather than settled against the record.

**D555 (2026-11-01): the coefficient's expansion, checked.** An independent check confirmed each step of the argument,
including a numerical check of the background term, and found no error. It narrowed the claim: what is established is
the coefficient's expansion and one step of the lemma; the later steps need the source expanded order by order, which is
the part still to be written.

**D556 (2026-11-01): the two-dust extension, checked.** An independent check confirmed the identities by a separate
computation and the bounds on the computed background, but the claim went too far. The criterion only says that a
solution already given on a rectangle, with the radius away from zero, continues to its edge; it does not produce the
solution. That needs a local existence statement in five dimensions and the continuation argument of the published
paper, neither written yet. The change from four to five dimensions is also more than one power: the mass and its
equations take different exponents and constants.

**D557 (2026-11-01): the per-round losses, checked.** An independent check found that the resonance inverse's loss is
not unknown: an earlier section of this note had already given it in closed form, about eleven at the record's weights.
It also found that a lower bound had been used as an upper bound, so the claimed comparison with the counted loops is
withdrawn; what stands is a condition on the ratio of the two rounds' costs, neither of which the record caps. The
second-level round's cost equals the inner round's only up to a term not yet shown equal.

**D558 (2026-11-01): the two-dust background exists.** The missing existence step was closed directly. Writing the
equations as integral equations and capping their nonlinearity above the bounds already proved, an iteration converges
on the whole rectangle at once; the bounds then show the cap is never reached while the radius stays away from zero, so
the capped solution is the true one. Numerically the same iteration converges on the computed example and agrees with
the earlier scheme. The background therefore exists on the region the proof uses, given data on its two light cones;
what remains for this family is the outgoing dust's data.

**D559 (2026-11-01): the approximant's expansion, closed at the level of the count.** The last open step for the far
strip was the derivative bookkeeping of the induction. It runs as the record's own expansion of the solution does: the
equations' coefficients are exact, two of the three equations hand their derivative gains down directly, and in the
third the one extra derivative is paid for by the decay of its coefficient. With the approximant expanded as the
solution already is, their difference is too, and the strip's contribution to the data falls in the class the final
assembly accepts. Written as a deduction, not yet line by line.

**D560 (2026-11-01): the two inner rounds cost the same.** The one term left unequal between a second-level and an inner
round, the loss of the model inverse both apply, depends only on a weight that both kinds of round set to the same
value, so in the record's accounting the two rounds cost exactly the same and the earlier comparisons of round counts
are comparisons of loss.

**D561 (2026-11-01): the two-dust existence, checked.** An independent check found no break in the argument and
reproduced the computation, but the statement had dropped two hypotheses (the data on the two light cones must satisfy
the constraints, and both dusts carry positive energy), and the far corner of the computed example is not resolved by
either numerical scheme, so the computation supports smoothness away from that corner only. The result is a deduction
with one sketched step, not a finished proof.

**D562 (2026-11-01): one weight given a number.** The weight that sets the resonance inverse's loss can be chosen in a
range every admissible choice of the record's free parameter allows, and with that choice the loss is exactly eleven
across the whole window where that loop runs; at the source's own values it is at most thirteen. So a round of that loop
costs at least fifteen derivatives in the record's accounting.

**D563 (2026-11-01): equal cost, checked.** An independent check found the claim that the two inner rounds cost the same
holds only conditionally: the inverse's loss depends on two further choices that the record leaves free at each use, and
equality needs both uses to make the same ones, which is natural but not written. Several citations were also corrected.

**D564 (2026-11-01): the approximant's expansion, checked.** An independent check found no break in the derivative
bookkeeping. It replaced an infinite Taylor series by a finite one with remainder, named the property that closes the
induction's self-referential term, and narrowed the status: the expansion is deduced at the level of the count, still to
be written line by line.

**D565 (2026-11-01): the weight's choice, checked.** An independent check confirmed the loss of eleven but found that
the record itself states two different upper bounds for the weight in different places, so the range chosen is
admissible for every parameter value only on one of them; on the other a smaller range still gives eleven. "Costs at
least fifteen" is what the record's accounting charges, not a proven minimum, and the claim at the source's values
rested on a bound the record does not state.

**D566 (2026-11-01): the data for two families, scoped.** The record builds its data in three steps; each was read for a
second, outgoing family of waves. The gauge part and the wave profiles go through family by family, and the one
computation the nonlinear step rests on, that the linearised constraints have no term of size 1/λ, still holds with both
families: it depends only on the waves being traceless on the spheres, not on the direction they travel. The outgoing
waves cannot arrive from past null infinity, so their data sit on the initial slice. Left: the radial solvability checks
on the two-dust background.

**D567 (2026-11-01): the trapping bound certified up to 384.** The rigorous bound on the black hole's resolvent near its
trapped orbits, run on from 192 to 384, holds there with the same largest value, 11.48, and keeps falling as the
frequency rises (0.44 at 384). The measured value is still about twenty times smaller than the bound, and the gap is
widening slowly. The run took a little over three hours.

**D568 (2026-11-01): a premise named, and the two-family check widened.** The independent check of D566 found one step
cited as settled that is not: that both families' rays reach the initial slice, which rests on the two-dust background
existing on the whole region, still a sketch. It is now listed as a premise. The cancellation was rechecked with both
families off flat space, on a dynamic background and on a static one with both phases exactly null, and holds in both; a
wave with a trace still breaks it. D566's "depends only on the waves being traceless" said more than was tested, and its
outgoing data sit on the initial slice because the iteration needs nothing else, not because they cannot come from past
null infinity.

**D569 (2026-11-01): two coefficients the expansion needed, computed.** The argument that the construction has an
expansion at past null infinity used two coefficients of the equation for the mean metric that had been asserted, not
shown. They are now computed exactly: one is built from the background alone, and the waves add to the other only a term
that falls off like the inverse cube of the radius. Both fall off fast enough for the argument.

**D570 (2026-11-01): an apparent conflict in the record, resolved.** The proof states two different upper limits for one
of its weights, and D565 had recorded them as two readings. Read at source, they belong to two different steps: the
stricter one is added by a later step, for a stated reason, and every step after that uses it. So both hold, the
stricter one is the operative limit, and the loss computed for those rounds stays attainable.

**D571 (2026-11-01): the finer angular run goes unstable.** Refining the angular resolution again, at the finer time
grid, does not help: the new run agrees with the others early on and then blows up at every angle at the same point in
time, just as the previous refinement did on the coarser grid. All four runs so far fit a simple rule linking the
angular and time resolutions, so the test that would decide convergence is to run all three angular resolutions on a
finer time grid. That needs more disk than this machine has free.

**D573 (2026-11-01): one step's cost, counted.** One of the proof's repeated steps had been charged the cost of a single
operation. Read through, that step performs the operation three times in sequence for the weights in use, so it costs
three times as much, and each round of the loop it belongs to costs at least 19 rather than 15. Separately, D572 set up
the finer-grid runs that the convergence question of D571 needs; they are running.

**D574 (2026-11-01): the band check's labels corrected.** The independent check of D567 reproduced every certified
number. It corrected three labels: one row of ratios had been described as the certified bound when it was a
floating-point estimate, the certified ratios being slightly larger; the window of candidates matters at the top
frequency only; and D567's "0.44 at 384" uses the wider window, the certificate's own value there being 0.48. The
measurement at frequency 160 has also come in: the bound is about 22 times the measured value there.

**D575 (2026-11-01): two claims of the last hour narrowed.** The independent check found that the agreement between the
two coarser angular resolutions, which the step rule of D571 rested on, holds only on the cells the finest run kept.
Compared on their own cells, they agree closely everywhere except next to the excised region, where they differ hugely;
the finest run's blow-up is in the interior. So there are two different failures, and the simple rule linking the
resolutions is now only a hypothesis. On D570: the stricter weight limit is not used by every later step, as that entry
said, and the reason given for it was this note's reading, not the record's statement.

**D576 (2026-11-01): D573 corrected.** D573 counted the cost of a step for the most general input, but inside each round
of the loop the step only ever sees a much simpler input, for which it costs what the note had charged before. So a
round still costs 15, or 17 for a slightly larger weight; D573's higher count applies only to one separate use of the
step, outside the loop.

**D577 (2026-11-01): D569 confirmed, its wording narrowed.** The independent check reproduced the computation of the two
coefficients and found no error in it. D569's summary said more than was computed: the waves' contribution is computed
exactly, but the background's part, and so the statement that both coefficients fall off fast enough, rests on a short
argument rather than a computation.

**D578 (2026-11-01): the expansion at past null infinity, written out.** The argument that every stage of the
approximate solution has an expansion in powers of the radius near past null infinity had been given in outline. It is
now written as a proposition with a proof at the same level of detail as the record's own corresponding proposition for
the exact solution, using the coefficients computed in D569.

**D580 (2026-11-01): D578's proof repaired.** The independent check found that the written-out proof started its
induction from a stronger property than the record supplies, and misdescribed how one kind of coefficient is obtained.
Both are fixed: the induction now starts from what the record gives and builds the rest step by step. Three supporting
facts are used without being proved here, and the entry now says so instead of calling the question closed.

**D581 (2026-11-01): the derivative bounds on the whole band.** The certified bound on the black hole's resolvent up to
frequency 384 also bounds the solution's derivative there, through a corollary the record already had; the constants are
now computed exactly, growing only slowly with the frequency (from about 420 to about 510 at the points where the bound
is known, and at most about 1500 anywhere on the band).

**D582 (2026-11-01): another step's cost, bounded below.** A second step of the proof, which a verifier noted had not
been counted, improves the solution's decay in small increments, each costing two derivatives. At the weights in use it
needs at least four increments, so at least eight derivatives, once per round of the outer loop; it is not inside the
inner loop, whose per-round cost of 15 is unchanged.

**D583 (2026-11-01): the two failures are one.** Looking at which cells were excluded, the two coarser angular
resolutions exclude exactly the same cells, and they disagree only next to the extra cells the finest one excluded when
it blew up; there the solutions themselves differ, by several per cent, not just the curvature computed from them. So
there is a single troubled region at late times, where the finest run fails first and the other two are not yet
resolved. The finer-grid runs now in progress test exactly that region.

**D584 (2026-11-01): the two kinds of round cost the same.** Whether the two kinds of round in the proof's longest loops
cost the same depended on two numbers chosen inside one of the record's lemmas. Read at source, those numbers are chosen
once, in the lemma's own proof, from the operator alone, so every use of the lemma gets the same cost, and the two kinds
of round, which use it with the same weight, cost the same.

**D585 (2026-11-01): the paper's list of what is not proved, brought up to date.** Its section 9 still described the
state of things before the work of the last two hundred and fifty entries. It now says, with each claim's label, how far
the evaluation of the constants has gone (the loss d bounded below but not a number, the first linear constant certified
up to frequency 384), what the double-null runs at the physical wavelength show and that they certify nothing, how far
the solution is carried inside the black hole and what stands between it and the record's own data, and what two
crossing dusts have and have not been given. The verifier record is extended to match. No new mathematics; the new text
is to be read by a verifier.

**D586 (2026-11-02): two small corrections from the latest check.** The independent check of the last four entries found
nothing major. One row of the table of derivative bounds was labelled with the wrong frequency interval; on the right
one its numbers rise slightly (205.8 for 205.4), and the bounds over the whole band are unchanged. And the claim that
two kinds of round in the loss count cost the same holds only if one weight takes the value the record allows but does
not fix at one of the levels; that condition is restored, in the paper too. The rest were labels and wording.

**D587 (2026-11-02): the expansion at past null infinity, with nothing left asserted.** The written-out proof that the
approximate solution's parts expand in powers of r^(−1/2) toward past null infinity rested on three properties it stated
without showing. All three now have short proofs: one derivative is just a coordinate derivative in disguise; the
coefficients that couple the unknowns are built from the background and the first wave alone, because averaging over the
phase kills every other term, which a count of orders shows term by term; and the Taylor remainder keeps its decay
because the phase is constant along the direction that matters. An exact check backs each one.

**D588 (2026-11-02): one of the loss's unknowns becomes a number.** How many derivatives the proof loses each time it
inverts the model operator at the transition between low frequencies and spatial infinity depends on a threshold the
record never worked out. It is computed here, exactly: it is zero, as for the scalar wave. So that inversion costs one
derivative, every round of the long loops costs three, and the two kinds of round cost the same without any extra
condition. The record's own lower bound on the total loss rises accordingly, to more than 7.9 × 10¹⁵.

**D589 (2026-11-02): the paper's new list of what is not proved, checked.** The independent check of the refreshed
section found nothing major. It found several statements a little broader than the record: one derivative bound that
holds for every harmonic but the lowest, a ratio quoted as 21 that is 22, a claim that all the finest runs agree to a
late time when the finest departs earlier, and a list of what the loss still needs that left out the weights and counts
themselves. All are repaired, with a wrong citation and several unexplained terms.

**D590 (2026-11-02): the threshold result checked.** The independent check re-derived the threshold from the record's
definitions by its own computation, with a harder test operator, and agreed: it is zero, and the inversion at the
transition face costs one derivative, whatever regularity the proof chooses there. The repairs are small: the paper's
label for the result now says it is deduced from an exact computation, one operator's thresholds are justified by the
right reason, a range of entry numbers is corrected, and the printed lower bound on the loss is rounded so that its two
figures agree.

**D591 (2026-11-02): the paper's appendices brought up to date, and its reproduction table made to check itself.**
Appendix D's table of file fingerprints had six stale rows and none for the files section 9 now rests on; it is
regenerated, nineteen files are added, and the paper's check script now verifies every row (R9) and can rewrite the
column on request, so the table cannot drift again unnoticed. The script also re-derives two of section 9's figures
independently: the lower bound on the loss (R10) and the derivative constants on the certified band (R11). Appendix A
lists the programs behind section 9 and the script's checks R8-R11 (it still said seven checks); Appendix C maps section
9's claims to their sources.

**D592 (2026-11-02): the two-family check, with the second harmonics, by its parts.** The direct computation for both
wave families with their second harmonics on the growing black hole has been running for hours. Because the dangerous
large coefficients are linear in the waves, it splits into one-wave pieces; three were already checked, and the fourth,
the outgoing family's second harmonic alone, is checked now and gives no large coefficient, while a deliberately broken
version does. So the whole case has none. The direct run, and the companion check on the principal coefficients, are
still going.

**D593 (2026-11-02): the paper's first audit batch read and repaired.** An independent reader went through the abstract
and the first four sections looking for anything a referee would reject. The one serious finding: Theorem 3 rested on
the explicit form of the leading wave and on how its two profiles combine, and the paper never wrote either down; it now
does, as a displayed equation in section 2.4 that the theorem cites. The lesser findings were one symbol used for two
different constants (now two symbols), a uniqueness claim missing its rate, a statement about Theorem 2 that promised
more than was written out (narrowed, and the rest said to follow by the same argument), and three phrases that leaned on
the board's internal record, which the paper must not do. Ten small corrections to wording, labels and citations went in
with them. Sections 5-10 and the appendices are next, one batch at a time.

**D594 (2026-11-02): three stale phrases in the paper's settling section.** Written before the later sub-sections
settled the points, they still called open a five-dimensional counterpart of one known method, a class of kernel
elements, and a reading of one cited section. The first now says that method is not used here because the class is
settled another way; the other two point to the sub-section that settles them.

**D595 (2026-11-02): two derived steps given computations.** The author's rule is that everything derived must be proved
with computational support. The wave formula the paper printed at D593 had been transcribed from the supplement, not
checked; the paper's check script now verifies it against the supplement's own program and derives the mass law from it,
with a deliberately wrong formula as the control. And the two-family case of D592 had been settled by an argument (the
dangerous coefficients are linear in the waves); it is now being computed directly, by an exact method that keeps only
the terms able to reach those coefficients, the method itself checked against the full computation on cases where that
is affordable, including cases where the coefficient is nonzero. The first comparison agrees; the rest is running.

**D596 (2026-11-02): the two-family check finished, and the first four sections' deductions given computations.** The
direct computation that had run for five and a half hours finished and confirms what D592 had argued: with both wave
families and their second harmonics on the growing black hole, the dangerous large coefficients are absent, and the
leading coefficients of the constraint system are those of the background. Separately, every step the paper's first four
sections call deduced was checked for a computation behind it; three had none, and each now has one in the paper's check
script: that the approximation's building blocks carry no hidden wavelength, the exact margin by which the boundary of
the domain is spacelike, and the identity that makes the constructed metric a vacuum solution, verified exactly on
random five-dimensional metrics. Each comes with a deliberately broken control that fails.

**D597 (2026-11-02): the paper's second audit batch (sections 5-7) read and repaired.** The reader found no serious
error: the proof outline matches the supplement step for step. The fixable findings were two sets of numbers copied from
an outdated run of a check program (now the program's current output), a clause calling a result 'an assessment, not
computed' that the next paragraph computes and proves (removed), leftover internal labels, two constants used before
being defined, several symbols each used for two different things (renamed), a quotation supporting the wrong half of
its sentence, and an omitted finer run of the numerical solver (now stated, with why it is grid-limited). Under the new
rule the reader also listed nine steps of the proof's outline that rest on argument without a computation behind them;
they are queued, each to be computed with a control.

**D598 (2026-11-02): three of the nine steps given computations.** That the smoothing operator never reaches outside the
domain is now certified by a solver over the real numbers, and the certification exposed a condition the proof used
without stating it (the smoothing profile must stay between -1 and 1), now stated, with a check that the claim fails
without it. The geometry that lets the local existence theorems apply inside the horizon is verified as exact
identities, and the first-order correction to the boundary condition is computed, showing that the wave itself drops out
of it. Six of the nine remain.

**D599 (2026-11-02): three more of the nine steps computed, after two bugs of my own were caught.** The structure of the
gauge-fixed field equations that makes only one coefficient large is now verified exactly; so are the phase-shift
identity behind the proof's key lemma and the cancellation that removes the large coefficient from the decisive
component, both on the actual leading-order wave. The first runs of the last two had silently dropped the very terms
being tested: a deliberately broken control that should have failed passed, which is how the fault was found. With the
helper fixed and a control that genuinely breaks the structure, the checks pass and the controls fail.

**D600 (2026-11-02): the paper's third audit batch (the settling section) read and repaired.** The reader found one
serious overstatement: a sentence claimed more for a gluing construction than the supporting text proves, and it now
says what is and is not shown. The settling theorem's statement was brought into exact agreement with the supplement's
(a missing quantifier, the full condition on a decay parameter), stale 'not computed' and 'open' phrases were updated, a
decay rate of a linear tail was no longer presented as the nonlinear rate, a mode frequency was converted to the paper's
sign convention, and several sentences that rested on the review record rather than on the proofs themselves were
rewritten. Eight steps lacking computational support were listed and queued.

**D601 (2026-11-02): the second test wave at the finest grid.** The three angular resolutions were run on a null grid
one and a half times finer. The two coarser ones agree well away from one late region; the finest departs there exactly
as before, so refining the grid did not change it, and the earlier explanation (a time-step limit growing with the
angular resolution) is ruled out by the numbers. What the finest run meets is not decided; the late region stays
unresolved.

**D602 (2026-11-02): two of the settling section's steps computed.** That the class of an earlier stability result and
this paper's symmetry class meet only in spherical symmetry is now an exact computation, and so is the first step of the
induction showing that the waves' oscillating parts vanish once the shell has passed.

**D603 (2026-11-02): the bootstrap's bookkeeping computed.** The counting of powers of the wavelength that makes the
core estimate close is now a program: each term's power is derived from the stated rules, every condition holds at the
order the proof uses, and the program shows the counting fails one order lower, as it should.

**D604 (2026-11-02): the mass statement's symmetry computed.** The first-order correction to the mean geometry must
change sign under a reflection of the sphere for the mass to be unaffected at that order; its source is now computed to
do so, with a deliberately symmetric control that fails. Of the nine steps the second reader listed, eight are now
computed; the ninth needs a numerical run.

**D605 (2026-11-02): audit batch 4 seated.** Verifier 259 on the paper's sections 8-10 and Appendices A-D. M1 (the Review
bullet: no D-numbers or ordinals, the log provenance only, the readers called verifiers) and M2 (a program named after
every computed clause) repaired, with minors m1-m8 and the nits; references completed; Appendix D refreshed (22 md5
rows); a Computational support bullet in section 9. response5.py R1-R14 pass. Queued: verifier 259's
computational-support items 1-7 and C7 (ROUTES-OPEN.md D605).

**D606 (2026-11-02): computational support completed.** C7 (`checks/csolve5.py`), section 8's c2-c7 (flux5, mpdata5,
eindcert5, kirecon5, vii5census, hclass5) and verifier 259's items 1-4, 6, 7 (eqlayer5, charge5, support9, e2lower5,
twodomainx5) computed, each with a negative control; the paper cites each at its claim; response5.py R1-R14 pass. New:
the constraint map's quadratic part has no 1/lam coefficient at the stage-0 data; eps_ind's scan certified; Proposition
10.1's normalisation named; the E2 bound certified at most 23-41 times the norm. Item 5 running (ROUTES-OPEN.md D606).

**D607 (2026-11-02): the program verifiers seated; the census of deduced claims computed.** Two verifiers on D606's
checks, nine programs repaired (controls that can fail, scopes stated). Corrections: (8.13) holds off a countable set of
h, not at every h (re813.py; N1STAR-PROOF.md 10.54(d) corrected); Proposition 10.1's uniform bound is for r^(3/2) Phi,
not the fields [HKW18] bound (kirecon5.py P2; Prop 10.1 (iii)-(iv) and the paper's 8.2 now on r <= R); C7c's contraction
measured (rates 3.55, 4.03 against N - 3); the charges per round grow by 4 per unit of l_I, not 2. New checks for the
census's open rows: support5b, support5c, support3, ledger5, stage5, gauge5, support8b, support8c, census9, excise5;
level2loop5, lambdacount5, twodomain5, r0census5 cited. Deeper excisions on a second grid: deeper is earlier on both.
ROUTES-OPEN.md D607.

**D608 (2026-11-02): the second program-verifier round seated; (VII5) read.** Four verifiers on D607's checks, one per
batch: majors in excise5 (a control that could not fail; the breakdown criterion), census9 C23 (78 sites, not 17) and
vii5census (three Table 1.1 symbols), repaired; no majors in the other twenty, minors repaired; stage5 S4 (the whole
R^(1) odd under the combined map, one quadrature failing in all seven components), support5c's C11 controls, gauge5's
labels. (VII5), the one check the paper listed as awaiting a reader: the 577 listed uses read by three readers
(checks/VII5-READING.tsv, vii5read.py): none uses more than its site's conditions; five undecided for one reason -- the
proofs use the 1-form towers of every type, which Lemma 3.1 (C3) named for s1 only -- so Lemma 3.1 amended, with
delta*'s commuting with rotations and reflections computed (vii5read Q3). ROUTES-OPEN.md D608.

**D609 (2026-11-02): Theorem 1's last two items written out for the constructed solutions.** The decay and symmetry
statements the main theorem makes are now proved for the solutions built from past null infinity (N1STAR-PROOF.md
Proposition 9.10), from four inputs each computed: the remainder bounds, the first stage, the support, and the symmetry
(stage5.py S4). A verifier found it correct; its minor points are seated. Also: the 577 listed uses of the averaged
choices read and Lemma 3.1 amended (vii5read.py); the flux check's bilinear bound computed (flux5.py F4); the inner
boundary restated at every curvature scale (innerr5.py); the approximant's computed reach extended to all fifteen
components at order lam^1 and to order lam^2 (stage5b.py B1-B3).

**D610 (2026-11-02): the gauge comparison's domain repaired; four workstreams' first results seated.** A reader of Part
IX found that the region where the linear solution lives ends at the initial hypersurface near the inner boundary, so
the comparison could not be posed on a region around it. The comparison is now made on the future half of a larger
region where only the background is used, with the gauge source extended across the hypersurface and the difference
extended by zero (PART-IX-GAUGE.md, finding (IX5); ix5.py X8 computes that the initial hypersurface is
noncharacteristic for the gauge-fixed operator, with the ungauged operator as a control that fails). Workstream A: the
gauge-fixed mass change stated in the supplement was singular at the horizon; the regular one carries half the
coefficient of the ingoing time, which regularity forces (gdrepair5.py); in harmonic gauge the spherical part settles
at t^(-1/2) for compactly supported gauge data (GAUGEDECAY5 R2.13, admbox5.py); seated in the supplement's 10.2(iv),
10.8 and the paper's 8.2. Workstream F: the earlier scheme's second zero belongs to that chart's tilted spheres, not to
a second marginally trapped surface (sectexp5.py, secondzero5.py); the paper's sentence replaced. Workstream B: Theorem
4 holds in the half-integer class at the same rate (SETTLE-GLAM5 round 2). Workstream C: the two-family theorem read
with no major gap. Readers and next rounds running for A, B, C, D and F.

**D611 (2026-11-02): the gauge comparison's repair read; workstream A round 3.** A reader of D610's repair of Part IX
found no major gap and recomputed the noncharacteristic coefficient independently with m = 3 (its own computation;
ix5.py X8 covers every m >= 2 in (a) and computes m = 2 in (b); corrected at D617).
Seated: section 0 now states why only the compact part of the linear solution's domain meets the initial hypersurface
where nu = 0; the zero extension's smoothness is shown in Step 3 rather than taken from the reference's device, which
there applies to a section smooth on the whole manifold; the reference re-read at source; III.K's 'two-sided
neighbourhood' qualified; BEYOND5-R0-PROOF section 11 marked as the pre-D610 text. Workstream A round 3 (GAUGEDECAY5):
(S_K) holds for every beta below the constraint damping's margin (gdsk5.py); the gauge-decay note restated on the
repaired domain, with the source extended across the hypersurface and the solution shown independent of the extension
(gdix5.py); in harmonic gauge every perturbation in the class has a representative equal to the linear solution near
the initial surface and harmonic on the late region out to null infinity, settling on compact sets at t^(-1/2)
(gdscri5.py); harmonic gauge down to the initial surface needs one weighted estimate for the 1-form wave operator near
spatial infinity, (Ext box). A reader of round 3 and a round 4 on (Ext box) and the rate are running.

**D612 (2026-11-02): workstream D round 3 (CONSTANTS5).** The threshold lambda0 this proof delivers is traced factor by
factor to the supplement; at the numerical point it is at most 0.026986 (certified), with the pointwise norm on arrays
read as the operator norm, which N1STAR-PROOF.md now states after (0.3) (lzerotrace5.py T6); the wavelength 10 l5 lies
more than 37 times beyond it. The loss d has the floor 8.41e15 and, from the write-out's own bounds, no ceiling below
1.49e31 (dceiling5.py); lambda1 and delta are bounded above only, and the seven inverse bounds a lower bound needs are
named at their sites (nkind5.py). The reader's findings on rounds 1-2 are seated (gronwall5.py rewritten; controls that
could not fail now mutate the code they test). A reader of round 3 and a round 4 (the pole orders for d's ceiling,
certified stage solves for lambda0's value, one inverse bound) are running.

**D613 (2026-11-02): workstream A's round-2 reader seated at the supplement and the paper.** The change of mass mu-dot is
defined where it is first used; (Dyn) is cited to Part VI.A Theorem 6.1, which proves it at b_0; the l = 0 statement is
phrased with the gauge vector Z (GAUGEDECAY5 R2.13 (b)). The reader's other findings went to round 3.

**D614 (2026-11-02): the norm on arrays stated.** N1STAR-PROOF.md now states after (0.3) that the pointwise norm of an
array is the operator norm, the reading under which workstream D certified lambda0 <= 0.026986 (lzerotrace5.py T6); any
other norm on arrays changes only constants. Every line of the supplement above line 86 moved by +7; lzerotrace5.py
and lzeroaudit5.py re-pinned.

**D615 (2026-11-02): Lemma 6.2's proof fixes stage N's data.** Workstream E (EQUALITY5-LAYER round 3, stagen5.py S1)
and its round-3 reader (m1) found that Lemma 6.2's proof fixed the stage data for m = 1, ..., N - 1 only, leaving stage
N's data free; Theorems A,
D and E hold for every smooth choice (stagen5.py S2-S3), but round 4 computed that the choice decides the very edge of
the layer for Theorem 1's g_lam (stagefree5.py G1-G3: adding the Cauchy data of +-2 A grad grad f to stage N's mean
changes g_lam's A-linear part by exactly +-2 lam^N A grad grad f, which makes the boundary spacelike or timelike there).
The proof now runs the same rule at m = N, with step (iii) inside Theorem A of order N (after stage N the order-N
residual is -(1/2) e_{N+1} d_th^2 W with e_{N+1} independent of th, whose th-mean vanishes). A reader of round 4
re-derived the amendment and found it correct. stagen5.py S1 and stagefree5.py G4 re-pinned to the amended text; each
control now requires the old wording to be absent.

**D616 (2026-11-06): which stage data Lemma 6.2 means.** The reader of round 4 noted that Lemma 6.2's statement was
still existential, so modified stage-N data would still satisfy it. The statement now says the stage data constructed
in the proof are fixed by the seed and N, and that "the stage data of Lemma 6.2" in Proposition 6.5 and section 6.4
means these. stagen5.py and stagefree5.py rerun (all pass, every control fails). The reader's three major findings on
round 4 (Theorem L_E rests on two sketches; Proposition L.12 (iii) is shown only for delta < (1 - gamma)/4; the paper
text overstates what decides Theorem 1's very edge) and seven minor ones went to round 5. Workstream B round 4 and
workstreams A and D round 6 reported; readers of each, and rounds A7 and D7, are running.

**D617 (2026-11-06): Part IX proved.** A full line-by-line re-read of PART-IX-GAUGE.md, for the promotion from
verified, found no major gap: it checked every step by hand, opened every citation into Parts II, III, VII and VIII and
the paper's section 8.2, re-read [BGP] at source, reran `ix5.py` to the byte-identical `checks/ix5.out` (X1-X8 pass,
every control false), mutated the code each check tests (each fails under at least one mutation) and recomputed the
noncharacteristic coefficient with its own code at m = 2 and m = 3. Seated: section 0's slab clause, which said
rho'_I > 1 on the initial surface (true only if T'' > C'', which nothing bounds), now uses R_9 > R_nu and t_IVP >= r/4
on the slab (m1); [BGP] p. 81's device is a section vanishing to infinite order along S (m2, completing D611's n2);
eight nits (Lemma 2.1 (f) cites X7; the status line records D611; the introduction states Corollary 2.3's hypotheses;
the tensor is smooth on the interior of N and up to the initial surface; T' >= 0 in Corollary 2.3; R_nu's source; Remark
2.4 (c) needs only k's invariance; checks/ix5.out.tmp removed and D611's entry corrected). Finding (IX6). Part IX is
proved; the paper's section 8.2 says so. GAUGEDECAY5's citations of Part IX's lines go to workstream A's round 7.

**D618-D620 (2026-11-06): four readers report; three repairs started; two censuses re-keyed.** Each reader is
independent, and none edited a file.
- The reader of N1STAR-PROOF.md section 11 (Theorem M) found two majors.
  - Lemma 11.0 counts the top-order term b.dU as known. R4-B closes this once its notes 1-7 are repaired; they went
    to workstream B's round 5, which owns that replacement text.
  - (9.10) lacks a factor (1 - pi/2) on its oscillating terms, and so does Theorem M(c)'s (11.3). The angular means on
    S^3 are <H^2 c^2 s^2> = pi/4 - 1/2, and `past5.py` P7 passed only because sympy's whole-sum integral drops a pi
    term. The repair agent (D618) is re-deriving it and repairs (9.10), section 9.5, (11.3), P7 and section 11's
    minors m1, m2, m4-m6.
- The reader of section 6 found no major gap: 3 minor findings (the tame clause's D26 form, the status lines,
  D616 unpinned) and 13 notes. They are being seated as D619.
- The reader of workstream C's round 5 found Theorem V not yet a theorem (D2 with overlapping families, and N odd), with
  three further majors (dust/label separation, Theorem K's Cauchy stability, the dust clause inside the horizon). This
  went to round 6.
- The reader of proof5's post-proof amendments found every amendment holds, and found that D611's two inserted lines
  in III.K had left two line-keyed checks failing. D620 repairs this:
  - `checks/vii5census.py`: chi_- moves to K:215-217 and chi_9 to K:338-339. V1 passes again, and the .out is
    regenerated; vii5read still passes Q1-Q3.
  - `checks/r0census5.py`: the K keys move to 135, 136 and 561. The selftest is ok, and BEYOND5-R0.tsv is regenerated.
  - The rest of that reader's findings (m1-m6; m6 is far-region compactness near I+ in III.K) are being seated as D621.
- Workstream D round 7 (D_0 <= 177; lambda0 < 0.0019079 in the Frobenius reading; L_b0(0)'s tensor blocks inverted
  with constant 3.939), workstream E round 5 (Theorem L_1E), workstream F round 3 (Theorem 7.L off the axes) and
  GLUEDECAY5 (gluing never extends Theorem 4 (ii) beyond Hintz's class) all reported. A reader of each is running,
  and so are rounds D8 and F4.

**D619, D623, D624 (2026-11-06): sections 6 and 0-4 seated; section 6 proved.**
- D619: the section 6 reader's findings are seated in N1STAR-PROOF.md.
  - m1: the D26 form of Lemma 6.4's tame clause was false. The inequality lacked + C m^2 omega_inf^2; the corrected
    form is computed in `checks/tame5.py`.
  - m2: the status lines are corrected.
  - m3: D616 is pinned by `checks/stagen5.py` S5.
  - The thirteen notes are seated, including the symmetrizer on all fields (`checks/indepcons5.py`,
    `checks/symmshift5.py`).
- D624: an independent verifier read the D619 seating. Every finding is seated correctly and there is no new major or
  minor finding. Its four nits are applied:
  - W's added part is C lam^(N-3), not C lam^(N-2);
  - "section 5.4";
  - "the proof's energy estimate at index 0";
  - "section 6.1".
  It also found that the large-gamma_rA failure of the coordinate reading comes from Pi, not from q_r = 0. The seated
  text, which pairs Pi with q_r in each reading, is accurate as written. Section 6 is proved.
- D623: the sections 0-4 reader's findings are seated.
  - Major: 0.3's eps1 sentences. Lemma 1.1 (e) needs eps1 < mu0/a^2 - 1, and Lemma 2.3 needs eps1 < s0, which gives
    |gt^-1| <= (s0 - eps1)^-1 by Weyl's inequality (`checks/eps1hyp5.py` H4-H6).
  - Minors: Lemma 2.2's mollifier Jacobian needs a slope bound |sigma0'| <= 7 (`checks/support5.py` C14, by Z3); the
    [BH17] title; lzerotrace5 T7's enclosure, now two-sided; and Step 6's w-part.
  - The six nits are applied.
  - A confirming reader of the D623 seating is running.

**D618, D621, D625 (2026-11-06): (9.10) corrected; III.K's far region; the confirming reads of D623 and D622, seated.**
- D618: the section 11 reader's Major 2 is confirmed and repaired.
  - (9.10)'s oscillating terms carry the factor 1 - pi/2. The moments <H^2 c^4> = <H^2 s^4> = 1/2 and <H^2 c^2 s^2> =
    pi/4 - 1/2 were re-derived four ways: partial fractions in z, in u = sin^2 th, by hand, and 50-digit quadrature.
  - The integrated flux oscillates with amplitude (pi/2 - 1)(lam/18) A^2 env^2, in antiphase to the old one. The
    post-shell (2/9) lam^2 A^2 int env'^2 is unaffected.
  - `past5.py` P7 had passed the old form because sympy 1.14.0's whole-sum integral drops the pi term. P7 now
    integrates term by term, checks against quadrature, and keeps the whole-sum route as a control (selftest 8/8,
    mutants 12/12).
  - Seated in section 9.5, in Theorem M (c)'s (11.3) and its proof, and in section 11.4 (the solver's mean is a node
    mean, the sphere mean only after the shell), with that reader's minors m1, m2, m4-m6 and nits n1-n5.
  - `bondi5.py` B2 now asserts the coefficients of e^(2 P2) and e^(-2 b_B) (selftest 4/4, mutants 7/7).
  - Lemma 11.0 is untouched; its replacement is workstream B's (R5-D). The paper's blocks P1-P3 are prepared, not
    seated. D32's entry above quotes the old (9.10) and stays as written.
- D621: the proof5 amendments reader's m1-m6 and nits are seated.
  - m6 is proved by III.K Lemma 6.1, in a new section 6. For every h small in II.C's class, alpha = dt-flat_* + r^-1
    dr is past timelike near I+, with r g^-1(alpha, alpha) <= -1/2. This gives II.F Lemma 1.3's compact sets.
  - The lemma is cited at Proposition 4.2, Lemma 2.3 and (K9). Part VIII Step 4 now writes out II.F Lemma 1.4 (a).
  - m1: Part VII names the v1 tower as a map of V_1 and restricts the delta* sentence to the types of T.
  - m2: vii5census C3 gains seven spellings, giving 632 use lines, 55 of them new. All 55 were read: 343 / 205 / 79 /
    0 MORE / 5 UNDECIDED, resolved.
  - m3: vii5read Q2 checks content anchors, Q3 checks pointwise, and there is a new Q4.
  - m4: the conditions are affine. m5: PART-VI4 row w1 has eps_ind <= delta_50 = 1.94137e-8.
  - New `checks/scrirad5.py`, R1-R3: 11 of 12 external mutants are caught; the survivor has margin.
  - Left open: III.K Proposition 1.2 applies II.F Lemma 1.3 on the slab near I+, where R2 shows dt can be spacelike for
    h merely small in the class. This needs a reader.
  - The paper's two blocks are prepared, not seated.
- The confirming read of D623 (sections 0-4): **proved.**
  - Every finding is seated correctly, and there is no new major or mathematical minor finding.
  - The eps1 Major was checked independently: the least eigenvalue on ker d(v + tau) is min(1, (3 + m)/5); eps1 <
    mu0/a^2 - 1 is sharp; and s0 = 0.0307685596.
  - Two replacement texts were specified:
    - Step 8's uniqueness, stated in the class |g - g0| <= eps1 that Lemma 2.3 needs. The solution and its image under
      an isometry of g0 both lie in that class, which covers 0.7's symmetry argument. "eps2 <= eps1" would be neither
      needed nor sufficient.
    - The Weyl bound, deduced for the case used.
  - Lemma 9.4's lam <= d0/20 is right and was already seated.
  - Eight notes, two of them instrument gaps. lzerotrace5 T6's "eps1 = 3/5" holds at P* only. eps1hyp5 H6's random
    sampling misses a 5 % inflation of the perturbation norm (mutant E8).
- The confirming read of D622 (sections 8-9, Proposition 10.1, Lemmas 10.1a-10.1b).
  - Proved: section 8, sections 9.1-9.4, Propositions 9.9-9.10, Proposition 10.1 (i)-(iii) and (iv-b), Lemma 10.1a and
    Lemma 10.1b (a).
  - (iv-a) is correctly deduced from GAUGEDECAY5 Theorem 1.5, which is verified, not proved.
  - Lemma 10.1b (b) is true, with one wrong step. The first reader's Major is closed.
  - Five minor findings:
    - m1: Q_0 is necessary only for its scalar-type part, since the tensor-type components carry no derivative.
    - m2: Lemma 10.1b (b)'s domain-of-dependence step is false for tau > s(rho_0) - s(r_h).
    - m3: stale labels.
    - m4: (iv-a)'s setting. h must reach inside the horizon; beyond 2 R_1, h = g-dot_RW - mu-dot L_V g; and R_1 names
      two radii.
    - m5: the paper block's R^5 names no measure.
  - A check gap: redshift5 R8 never tested q(q - 1) != 0, so the mutant sigma/kappa = 1 survived.
  - Nits.
- D625: both readings are seated in N1STAR-PROOF.md, with D618's status lines (its m3). Status after D625:
  - Sections 0-4 are proved (D625). Section 6 is proved (D624).
  - Section 8, sections 9.1-9.4 and Propositions 9.9-9.10 are proved.
  - Proposition 10.1 (i)-(iii), (iv-b) and Lemmas 10.1a-10.1b are proved. Lemma 10.1b (b)'s proof was repaired at
    D625 by the reader's argument.
  - (iv-a) is deduced from Theorem 1.5 (verified); workstream A's round 9 settles its status.
- D625, sections 0-4:
  - (a) and (b) are seated as specified, with 0.7's addition and the eight notes.
  - lzerotrace5 T6 now says "at P*".
  - eps1hyp5 H6 adds the aligned perturbations +-eps1 e e^T to every batch. The 5 % mutant now fails H6; it passed
    before.
- D625, sections 8-10.3:
  - m1-m4 are seated. m2 uses the reader's argument: (a)'s backward Gronwall between the outgoing rays from (Sigma_0,
    r_h + eps) and (Sigma_0, rho_1), letting eps -> 0.
  - The nits are seated:
    - the per-mode bounds over ||Y||^2;
    - Q_0's harmonic named;
    - the tensor type's rotation sum k^2 + 4;
    - Lemma 10.1b for smooth h, by approximation;
    - Lemma 9.4's min(lam1, d0/20);
    - Proposition 9.10's last sentence cites C13.
  - redshift5 R8 now tests q(q - 1). The mutant sigma/kappa = 1 now fails R8; it passed before.
  - redshift5 R13's pending paper blocks carry m5, m1's paper part and the Proposition 3.3 proof nit.
- D625, the rest:
  - The header is rewritten to match.
  - Sections 9.5 and 11 as edited at D618 await one confirming read. Lemma 11.0 awaits its replacement (workstream B,
    R5-D).
  - lzerotrace5 and lzeroaudit5 are re-pinned (T0, A0) to the D625 file and re-keyed by content. lzeroaudit5's
    section 6 rows had been 1-4 lines behind since D624, so A1 was failing with 24 hits unclassified. They are
    re-keyed, and the ten new hits are classified.
  - Not yet read: the D625 seating itself.
  - Left to the paper pass: the blocks of D618, D621 and D622, and the vocabulary of 8.2's block. That block calls
    GAUGEDECAY5 Theorem 1.5 "independently verified" but RWGAUGE5 Theorems 1-2 "proved", though each has had one
    reading.
  - GAUGEDECAY5's own status line ("Not verified by a second reader") is stale against R2.V; that line is workstream
    A's.

**D626, D628 (2026-11-06): III.K Lemma 6.2 and the census's spellings; the D621 seating read twice.**
- D626 (no entry was written at the time): an independent verifier read the D621 seating.
  - Lemma 6.1 holds, and so do its uses in Proposition 4.2 and Part VIII.
  - Item 0: Proposition 1.2 applies II.F Lemma 1.3 with tau := t_IVP near infinity, for the perturbed metric, unchecked.
    New III.K Lemma 6.2: for r >= R the Cartesian components of g_S - eta are at most 1/20 (III.C's class), so
    g_S^-1(dt, dt) <= -1/2 and |V^x| <= 2|V^t| (`checks/scrirad5.py` R4, control N6).
  - N1: Lemma 2.3's use of Lemma 6.1 repaired (its level lies below the support of h~').
  - N2: vii5census widened to every spelling of the 1-form towers (twenty-four symbols beyond (C3)'s two) and to symbols
    across a line break: 713 use lines, the 81 new ones read (375 / 246 / 87 / 0 MORE / 5 UNDECIDED). New V2: every
    other spelling of omega is excluded with a reason (137 = 80 + 57 + 0).
  - Nits 1-10 seated. Paper blocks 1-2 prepared, not seated.
- D628: a confirming reader of D626.
  - Minor: Lemma 6.2's compact-set clause claimed more than it proved. For tau = -t_IVP, r decreases along every future
    causal curve inside the horizon, and the support hypothesis puts the level below Sigma_IVP. The clause now gives the
    bound near infinity, r <= max(R, r(p)) + 2(tau(p) - c), which is what Proposition 1.2's uses need; away from
    infinity the sets are as in Proposition 1.2's proof (future curves: N's inflow boundary and the slab). The proof's
    lower bound on r is for past curves only, and its last sentence is withdrawn.
  - New `checks/scrirad5.py` R5, on g_b0 in Kerr-Schild form. The future radial null slopes are -1 and -9/41 at mu = 1,
    r = 4/5. Inside the horizon r decreases along future causal curves and increases along past ones. |dr/dt| <= 1, and
    dt + a dr is past timelike for a in [0, 1/32]. z3 refutes controls N7 (r kept along future curves) and N8 (a up to
    1). Mutants 8/8 caught.
  - V2 keeps primes (150 = 83 + 67 + 0). A primed spelling is excluded only by its location, and none of the 13 hides a
    C3, C3' or C4 object. The reader's planted primed spelling now fails V2, and a fourth control plants it as text. V2
    mutants 6/6 caught.
  - Also seated: Lemma 6.2's time orientation, (VII5)'s "twenty-four further" and K's trailing newline.
  - The paper blocks: Block 1's completeness clause is reworded, and Blocks 3-5 (the Appendix entries and the claims
    table) are new; all are prepared, not seated.
  - SETTLE-GLAM5's re-keys (471, 513-521) have landed (workstream B). Its md5 pins of K and VII are f29e2aa8 and
    500c085b, the D628 files (:630, :936, :1576, :2068, :2628) [amended D629: this line first named 14b79c32 and
    81a9effd, the D626 files, which SETTLE-GLAM5 no longer pins]; D628 leaves the pinned lines unchanged.

**D622 (2026-11-06; recorded at D627, as it had no entry of its own): the reader of sections 8, 9 and Proposition 10.1
seated.** That reader found section 8, Theorem P with its proof, and Proposition 9.10 to hold once its findings were
seated. It also confirmed the (9.10) error in 9.5 and found one major gap.
- The Major: Proposition 10.1 (iv) misread [HKW18]'s E~^N as "N-th order" energies. They are the first-order energies of
  the red-shift multiplier N = T + Y ((114)-(115), p. 39). At r = r_h the master equation does not give the transversal
  d_r^2, so (iv) did not reach the horizon; it also used (i)'s static K, which is singular there.
- Closed by two routes:
  - (iv-a): Part VIII's data class, by GAUGEDECAY5 Theorem 1.5 (b), (d). It holds pointwise at t*^(-w+eps') with
    w > 2, the horizon included, with a loss of two derivatives. Theorem 1.5 is verified, not proved.
  - (iv-b): [HKW18]'s data with one red-shift datum Q_0, rate C R^5 (D + Q_0)(1 + tau)^-2 uniformly in l. It rests on two
    new lemmas.
    - Lemma 10.1a: the red-shift commutation is exact in 1+1. Its damping (j + 1) f'/2 does not involve the potential
      and is (j + 1) kappa > 0 at the horizon, kappa = 1/r_h ([DR08] Theorem 7.2, p. 87; [Sch13] Lemma 3.2).
    - Lemma 10.1b: Q_0 cannot be dropped. The modes e^(-sigma v)(r - r_h)^(sigma/kappa), 1/2 < sigma/kappa <= 3/2,
      sigma/kappa != 1, have every I finite and Q_0 = oo.
  - K is now Proposition 10.2 (iv)'s horizon-regular r^-2 dv^2. "N-th order" survives only inside the quoted
    superseded text.
- Minors M1-M5 and the nits, all seated with [amended D622] notes:
  - M1: the status lines of section 9 and Proposition 9.10;
  - M2: (vth, p1, p2) as the angles of S^3;
  - M3: "orthonormal frame";
  - M4: Proposition 9.9's bootstrap factors C/beta and C/(beta - 1), with beta0 = max(2, 4C + 1);
  - M5: Proposition 9.10 (1) through Theorem E on g_lam's own trace, the lower semicontinuity of Data, and uniqueness
    on Omega;
  - the nits: Proposition 8.1's mu0 >= sqrt(72) l5^2 with delta2 and C = 2 C'; eight invariant components; Lemma 8.2's
    wording; Proposition 8.2 citing `checks/support5c.py` C13; eps_U; gh~ in E_(5/2); and Proposition 10.1 (ii)'s
    gauge vector with its angular part.
- Lemma 9.4 gains lam <= d0/20, since without it the radial eigenvalue reaches 1 - 1.4 at lam = 1/10, Delta = 1.
- New `checks/redshift5.py`: R1-R14 pass and every control fails; 16 of 16 mutants are caught. Eight paper blocks
  are carried in its R13, not seated in the paper.
- The confirming read is the one recorded at D625. The rest of D622's report is in the scratchpad's report-r622.md.

**D627 (2026-11-06): the D625 seating read; its minor and eight notes seated.** An independent reader confirmed the D625
seating, with one exception and eight notes. It also re-derived the tensor factor k^2 + 4 with sympy.
- The exception, a minor: Lemma 10.1b's case of smooth h assumed smooth data converging to the singular modes in every
  I_(X Psi)(Sigma_0). The natural R(r + eps) does not do this: its I_(T^2 Psi) error grows like eps^(-1/2) at
  sigma/kappa = 5/4. The same gap reached (iv-b)'s "not bounded by any sum of I's".
- That minor is seated in the reader's form, re-derived:
  - average Phi_n over the flow of T with a smooth rho supported in (0, t_0), 0 < t_0 < s(rho_0) - s(r_h);
  - T^a of the average is (-1)^a int rho^(a)(t) Phi_n o phi_t dt, so the energy bound on [0, t_0] gives convergence
    in every I_(X Psi)(Sigma_0);
  - near the horizon on Sigma_0 the averaged limit is (int rho e^(-sigma t) dt) e^(-sigma v) R, because phi_t of such a
    point lies in the domain of dependence of Sigma_0 cap {r < rho_0};
  - lower semicontinuity then gives Q(0) -> oo.
- (iv-b)'s sentence now says "for smooth h either".
- New `checks/redshift5.py` R16 (the reader's model, with the exact solution of the naive data). The averaged errors in
  I_(T^a Psi), a = 0, 1, 2, fall as about eps^(3/2) (I_(T^2 Psi) 8.9e-6, 1.6e-9, 9.0e-13 at eps = 1e-3, 1e-5, 1e-7,
  sigma/kappa = 5/4), and Q(0) of the averages grows (3.9, 42, 426). The averages' jets obey the model's relations.
  Control: the naive data, 0.70, 6.9, 69.
- The nits:
  - the header's "found section 8, Theorem P and Proposition 9.10 to hold";
  - [amended D625, noted D627] marks on the ten D625 edits that carried none;
  - "for each type";
  - Y_ab defined at (35) and carried in (173);
  - "would meet that span";
  - Step 6's clause on c0-c3 moved to the end of its parenthesis;
  - "Step 8," back in the 0.4 heading, which now reads "re-read D623, D625" to fit 121 characters;
  - new `checks/redshift5.py` R15 for k^2 + 4.
- R15 checks -sum L_Omega^2 h = nabla^* nabla h + 6 h - 2 tr(h) g on generic symmetric h, and 12 = k^2 + 4 on two TT
  harmonics at l = 2, where nabla^* nabla = 6 matches (42). k^2 + 3 = 11 is rejected. Control: 5 h in place of 6 h.
- Section 11's "Proved means proved" is marked as pending the section 11 read (F1 on Lemma 11.0). Nothing else in
  section 11 is changed; WS-B round 6's R6-D blocks are for a separate pass.
- lzerotrace5 and lzeroaudit5 are re-pinned to the D627 file and re-keyed by content. Two of 0.3's audit rows now share
  line 118.
- redshift5 R13's 8.2 block is re-keyed to the paper as it stands since RWGAUGE5's block was seated in 8.2 (8a1f050).
  It now replaces only 8.2's first sentence, which keeps "as a power of R"; the seated RWGAUGE5 text after it stays.
- External mutants of R15 and R16: 4 of 4 caught (five Killing fields; a Lie-derivative term dropped; T^a not on rho; the
  v-part of the exact solution dropped).
- Runs, every .out saved:
  - redshift5: R1-R16 pass, every control fails.
  - Pass: eps1hyp5, support5, stagen5, r5edits5, census9, stagefree5, support8b, zerohardy5, lzerotrace5 (T0-T7,
    C1-C6) and lzeroaudit5 (A0-A3, C1-C3).
  - `response5.py --update-md5` refreshed six rows of Appendix D. Its selftest passes but for R9, on
    PART-III-K-NONLINEAR.md and BEYOND5-R0.tsv, which another workstream was rewriting during the runs.
- Not yet read: the D627 seating itself, and the D618 edits to sections 9.5 and 11.

**D629 (2026-11-06): the confirming read of D626/D628; one paper-block finding and five nits seated.**
- The reader confirmed the supplement side: III.K, Part VII and the checks hold, every finding is seated, and no major
  or minor finding is open there.
  - Minor (paper Block 1): its OLD ran through the caveat "The verdicts are readings, not computations, ..." and its NEW
    dropped it. The caveat is restored with V2's reach ("V2 sorts the spellings of omega only"). Applied to a scratch
    copy, the sentence occurs once before and once after, and no line exceeds 121.
  - Nit 1, K's slab: "r >= R_nu - C|c|" holds for curves entering the slab from N cap {t_IVP < 0}, not for a point of
    the slab over {r < R_nu}. The backward problem's domain is now named, X := (N cap {t_IVP < 0}) cup ({0 <= t_IVP <=
    |c|} cap {r + 2C t_IVP >= R_nu}). Future causal curves do not leave X while t_IVP <= |c|, since d(r + 2C t_IVP) >= C
    dt_IVP > 0 along them; so r >= R_nu - 2C|c| on X. Re-derived first.
  - Nit 2, R5 (iv): it now covers m > 0 and -1 <= a < 1. The clause's a = nu' - beta, with beta from III.B Lemma 3.7's
    proof; z3 proves beta > -5/7 from its formula, so a lies in [-1, 3/4). This is wider than the reader's [-1, 1/32],
    as beta can be negative on [2R_1, 3R_1]. New controls N9 (m = 0 allowed) and N10 (beta > -2/3).
  - Nit 3, V2: the narrow rules are pinned to the files their reasons name (the dual states, the gauge potential, the
    source's state, omega^sharp, and the Cauchy data omega^(0), omega^(1)). The count stays 150 = 83 + 67 + 0. The
    reader's W7 (omega^(0) in III.G3) and W8 (dot omega_b in III.K) now fail V2 and are controls.
  - Nit 4: the D626/D628 entry's SETTLE-GLAM5 pins corrected to f29e2aa8 and 500c085b. D629 changes K again, so
    SETTLE-GLAM5's K pin is stale once more; K's pinned lines are unchanged. VII is unchanged at D629.
  - Nit 5, K:690: "stays in the past cone of eta" now reads "stays in the component that continues eta's past cone".
  - A first wording of nit 1 named r_0 and so added a line to the r_0 census (SPC 122, selftest FAIL); it was reworded,
    and the census is back at 323 lines, BEYOND5-R0.tsv unchanged.
  - Mutants: R5 9 of 9 caught by text mutation, plus a deleted check that survives as it must; V2 6 of 6; the D628 sets
    again 8/8 and 6/6; the reader's R5 M1-M5 and V2 W1-W8 all caught (W9, a bare omega in K, passes by design).
  - Paper Blocks 1-5 prepared, not seated; Block 3 now names V2's pinned rules.

**D629 follow-up (2026-11-06).** The D629 confirming read confirmed D626, D628 and D629 with no finding open (no major,
no minor) and two optional wording nits, both now seated in proof5/PART-III-K-NONLINEAR.md: the D629 record (:617) writes
the Kerr-Schild $dt_{\mathrm{KS}}$, and the X-bracket (:725-727) adds that $X$ is closed, II.F Lemma 1.3 being applied on
$X^\circ$ with the slab taken to $|c|+\delta$. K gains two lines after :725; `checks/vii5census.out` re-saved (its one C1
use line K:733 is now K:735); r0census5 --selftest ok (323 lines) and vii5read unchanged.

**D630 (2026-11-06): Lemma 11.0's replacement R6-D seated; the D627 reader's notes.**
- WS-B's R6-D (SETTLE-GLAM5.md, final, superseding R5-D) is seated in N1STAR-PROOF.md's Lemma 11.0.
  - Its four blocks were applied as printed. Each old text occurred once, and the result is byte-identical to WS-B's
    round-6 verifier's applied copy (md5 172af376): 31 lines added, all inside Lemma 11.0.
  - That verifier had found the mathematics correct and non-circular. R6-D answers SETTLE-GLAM5's F1, the section 11
    reader's Major 1: the induction now counts the top-order term b . d U as unknown, through f_gamma in (9.3) before
    Gronwall's lemma, at a lam-free factor e^(2C(1 + lam)).
  - Two "[amended D630: WS-B round 6, R6-D ...]" marks close the two blocks. Each sits at the end of its block's last
    line, and the rest of that line follows on its own line, so no text of R6-D is rewrapped. The old texts are R6-D's
    "Edit 1, old" and "Edit 2, old" in SETTLE-GLAM5.md.
- Section 11's status: "Proved means proved" is now pending only the section 9.5/11 confirming read. F1 is answered by
  R6-D, seated here.
- The D627 confirming reader confirmed D627, with four optional notes, all seated:
  - (iv-b): "smooth approximants of its solutions";
  - Lemma 10.1b's parenthesis: "smooth data of that mode", "Phi_n their solutions", rho "not identically 0";
  - its label cites R16;
  - its (b)'s note reads "was "a neighbourhood of the horizon"".
- `checks/r6edits5.py` and `checks/r5edits5.py` now recognise the seated state. When R6-D's new blocks occur once in the
  live file and its old ones not at all, they undo R6-D and its two marks in memory and run every check as before.
  The undone copy restores the pre-seating Lemma 11.0 exactly. r6edits5's new E1s checks that re-applying the blocks
  gives the live file but for the two marks.
- Lines 1-958 are unchanged, so lzerotrace5's and lzeroaudit5's PIN and rows stand; their FILE_PIN is re-pinned.
- Runs, every .out saved: redshift5 (R1-R16), eps1hyp5, support5, stagen5, r5edits5, r6edits5, census9, stagefree5,
  support8b, zerohardy5, lzerotrace5 and lzeroaudit5 all pass. `response5.py --update-md5` refreshed three rows (the
  proof, support5.out, census9.out), and its selftest passes, R1-R14.
- Not yet read: D618's sections 9.5 and 11 (with R6-D now in place), and the D630 seating.
- The header's Theorem M paragraph still says R5-D's replacement "is pending". It is left for the next pass of lines
  1-958 (WS-A's D631).

**D631 (2026-11-06): WS-A's final texts for the supplement; the header on R6-D.**
- WS-A's R12.h (GAUGEDECAY5.md, confirmed by an independent reader with no major or minor finding) has twelve
  replacement texts. Texts (1), (2), (9), (10), (11) and (12) have their old text in N1STAR-PROOF.md, once each, and
  not in the paper, so they are seated here exactly as printed. Texts (3)-(8) are the paper's and wait for the final
  paper pass.
  - (1), 10.2 (iv): the l = 0 settling in harmonic gauge, with its exact t_*^-2 leading term for compactly supported
    data, the rate t_*^(-min(p,3/2)+eps) for data of order p, the representative of Corollary R4.4 and its l >= 2 part.
  - (2), 10.8: the same for W'.
  - (9), Proposition 10.1 (iv-a): its domain, N^+.
  - (10): the proof's status of GAUGEDECAY5 Theorem 1.5, now proved (R10.p, R11.p, R12.p).
  - (11), the header, and (12), Proposition 10.1's label: (iv-a) is deduced from Theorem 1.5, which is proved.
  - Each new text is followed by "[amended D631: WS-A R12.h text (n)]", placed so that the text still occurs verbatim.
    Where the line would pass 121 characters, the rest of the line moves to the next.
- The header's Theorem M paragraph: F1 is "answered by workstream B's R6-D, read by its round-6 verifier, seated in
  Lemma 11.0 (D630) and re-read line by line and found correct by its round-7 reader". Section 11's status keeps
  "[pending the section 9.5/11 confirming read]", as that reader is still running.
- The header grows by two lines, so lines 59-960 of sections 0-6 move by +2. lzerotrace5's and lzeroaudit5's rows are
  re-keyed, and PIN (lines 1-960) and FILE_PIN are re-pinned.
- Text (1) as printed has a line beginning "+ O(t_*^(-3+eps))", which a Markdown renderer reads as a list item. It is
  seated exactly, and noted here.
- Runs, every .out saved: lzerotrace5 (T0-T7, C1-C6), lzeroaudit5 (A0-A3, C1-C3; 95 hits, 0 unclassified), redshift5
  (R1-R16), stagen5, r5edits5, r6edits5, census9, stagefree5, support8b and zerohardy5 all pass.
  `response5.py --update-md5` refreshed two rows (the proof, census9.out), and its selftest passes, R1-R14. The paper's
  R12.h old texts (3)-(8) each still occur once there.

**D632 (2026-11-06): the confirming read of sections 9.5, 9.10 and 11, seated.** An independent reader confirmed:
- section 9.5 with its D618 edits, with one minor finding;
- Proposition 9.10 as amended at D622 and D625;
- section 11 with D618 and D630, where R6-D is seated byte-exact and its induction holds line by line;
- the D630 notes in 10.3.

It found one minor finding and eight nits; all are seated, each with an [amended D632] note.
- m1: D618's note in 9.5 stated "1 - pi/2 = 1 - 2 <H^2 cos^2 th sin^2 th>", which is false (1 - 2 (pi/4 - 1/2) =
  2 - pi/2). The coefficient is -2 <H^2 cos^2 th sin^2 th>, and the first coefficient 1 was -2 times sympy's -1/2.
  - In `past5.py` P7 now computes the coefficient, kap = -2 mom[2], where it had hard-coded float(1 - pi/2). Its comment
    and printed message state the true identity.
  - The reader's mutant, P7 with the false identity, now fails P7: c, d (deviation 3.65) and e.
- The reader's gap, that no program read the printed formulas, is closed by a new `past5.py` P9. It reads (9.10) and
  (11.3) from N1STAR-PROOF.md, parses them, and compares them with the computed sphere mean and its v-integral's
  coefficients. Two controls fail as they must: the displays with (1 - pi/2) read as 1, and the coefficient by the
  false identity. On scratch copies, (11.3) alone without its factor and (9.10) alone with coefficient 1 each fail P9.
- n1: Lemma 11.0's bookkeeping: "(9.8) with Lemma 9.3, for u_1^n, at the lowest orders".
- n2: Lemma 11.2's energy step: a known E_(q+1/2) source by the hypothesis on u~~.
- n3: the rotation case of R6-D's bookkeeping. For pure rotations the |gamma'| = |gamma| term has the L^2 factor
  ||Omega^gamma u_1^n|| <= C t^(1/2), so ||R_gamma|| <= C t^(-3/2) still holds (or the term goes through Lemma 9.3(b));
  the aside on c U as a source is for Cartesian gamma.
- n4: Theorem M (b)'s h is 9.5's H.
- n5: 9.5's "phase mean is mu' at leading order".
- n6: 11.1's "with the Cartesian derivatives Theorem P controls".
- n7: 11.4's "converging to 0.4569", without "as O(lam)".
- n8: Proposition 9.10's "to order k + 1".
- The status lines in the header, section 9 and section 11 now record the confirming read and D632. Section 11's
  "Proved means proved [... pending the section 9.5/11 confirming read]" now reads "read by an independent confirming
  reader of sections 9.5, 9.10 and 11, its findings seated at D632".
- None of R6-D's text is touched. Its precondition holds (each new block once, each old block absent), and its two
  D630 marks are unchanged. The reader's r6edits5 test gaps on Edit 2 are workstream B's.
- The header grows by two lines, so lzerotrace5's and lzeroaudit5's rows below line 59 move by +2. PIN (lines 1-962)
  and FILE_PIN are re-pinned.
- Runs, every .out saved: past5 (`--selftest` P1-P9 9/9, `--mutants` 14/14, past5.out regenerated, 485 s), lzerotrace5
  (T0-T7, C1-C6), lzeroaudit5 (A0-A3, C1-C3; 95 hits in lines 1-962, 0 unclassified), redshift5 (R1-R16), stagen5,
  r5edits5, r6edits5, census9, stagefree5, support8b and zerohardy5 all pass. bondi5 is not run: it reads only its
  RUNS json, not N1STAR-PROOF.md. `response5.py --update-md5` refreshed three rows (the proof, past5.py, census9.out),
  and its selftest passes, R1-R14.
- A first r5edits5 run during D632 failed E1f. It ran against workstream B's working copy of r6edits5.py, whose
  bounds_ok then read Edit 2's factor, which R5-D's text lacks. With r6edits5.py as committed at 480bc8b, r5edits5
  passes on the D632 file and its output is unchanged.

**D633 (2026-11-06): the status words after D632.** Editorial; no mathematics is changed. D632 seated the confirming
reader's findings on D618's edits to section 9.5, Proposition 9.10 and section 11, and on R6-D in Lemma 11.0, and that
reader found section 9.5, Proposition 9.10 and section 11 correct line by line. So Theorem M and section 9.5 are written
out and verified with every finding seated: proved, in the sense of N1STAR-PROOF.md's lines 1-8.
- Theorem M is proved (D632).
  - The header's Theorem M paragraph: "It is proved (D632) [amended D633: was "It is deduced"]". The verifier history
    after it is unchanged.
  - Section 11's status: "Theorem M is proved here (D632) [amended D633: was "is deduced here"]".
- Section 9.5 is proved (D632).
  - The header: "sections 9.1-9.5 [amended D633: was "9.1-9.4"; 9.5 proved at D632] and Propositions 9.9-9.10 are
    proved".
  - Section 9's status: "**and section 9.5 is proved (D632)** [amended D633: this clause added]", after the D632 note.
- No other line gives Theorem M, section 11, section 9.5 or (9.10) as deduced or pending, and section 0 has no entry for
  Theorem M or section 11. The method labels of headings and statements ("(deduced)", as in 9.1-9.4 and Proposition
  11.2) are not status words and stand. Section 9's "P1-P8; D35" names Theorem P's inputs at D35 and stands.
- The header's two edits are refilled within their paragraphs (lines 42-44 and 51-61), so lines 1-962 keep their
  numbers and lzerotrace5's and lzeroaudit5's rows stand. Line 44 still ends "which is proved", so WS-A's R12.h text
  (11) occurs as printed. Sections 9 and 11 each gain one line, split at the amendment as at D631.
- README.md: the `past5.py` entry is P1-P9, with P9's clause, `--selftest` (9/9, about 6 minutes) and `--mutants`
  (14/14). The selftest took 357 s at a load average near 18 on four cores; its output is the D632 run's.
- Runs (the new outputs are not saved over the D632 .out files): past5 `--selftest` 9/9; stagen5, r5edits5, census9,
  support8b, zerohardy5, stagefree5, lamL5b, redshift5 (R1-R16) and rwgauge5u (U1-U11) pass, redshift5's and
  rwgauge5u's outputs the saved ones exactly. r6edits5 passes: as committed its output is the saved one exactly; the
  working copy (another workstream's) catches one E3 control by one more predicate.
- lzerotrace5's T0 and lzeroaudit5's A0 first failed, only on PIN and FILE_PIN, which are hand-set to the D632 file
  with no update flag. T1-T7 and C1-C6 passed, every trace fragment on its line; A1-A3 and C1-C3 passed, 95 hits, 0
  unclassified. Both were then re-pinned by the main session (lines 1-962 111719cdec3f0fabeb4ef66b4eb1d7e7, the file
  5c1a186aa2528e503e24c336f9a6dcef, 11402 lines as the checks count them; each pin's history comment carries D633) and
  rerun: lzerotrace5 T0-T7, C1-C6 and lzeroaudit5 A0-A3, C1-C3 all pass, exit 0; both .out files regenerated, differing
  from the D632 ones only in the pinned md5s and the line count.
- `response5.py --update-md5` refreshed two rows (the proof, README.md), and its selftest passes, R1-R14.
