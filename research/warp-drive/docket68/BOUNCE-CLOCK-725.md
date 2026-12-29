# The bounce's clock and its extension (item 725; OPEN-702 section 5, line 9)

A helper's page. Script: `lemmas/bounce_clock.py` (S1 to S8, each with a mutant; 14 s for `--selftest`).
Labels: **exact** (a sympy identity or a complete argument here), **computed** (quadrature, tolerance given),
**READ** (in the record, at the place named), **deduced**, **assumed**, **recalled** (from memory, not read today).
No file of the repository was changed. No outside source was read: the task allowed none.

## 0. The answer in five lines

- The question was: is the bulk's own clock the only one, in an empty interior, that runs without end?
- **No.** Two counterexamples, both exact: the metric function xi, and the clock conjugate to Newton's constant.
- But a theorem holds that is more useful than uniqueness. Every clock conjugate to a constant of the vacuum
  action is slow, and in every one of them unitarity forces the same reflection (section 3, Theorem D).
- QB cannot drop the step. Clocks exist in the same empty interior for which unitarity forces nothing (the area
  as time; any fast clock), and one for which unitarity is impossible (xi).
- The step can be restated more weakly, on both halves (section 5).

## 1. What the record has, and what its clock is

- **READ, BOUNCE-PROOF.md (H4), L2, L14; bounce_qm Q1; bounce_close C1.** The clock T is the variable conjugate to
  the bulk's cosmological constant Lambda (Henneaux and Teitelboim's term Lambda T'). Its rate is
  T' = 2 N Y = 2 sqrt(-g). So T is **twice the five-volume per coordinate cell** (per unit of z and of the unit
  3-sphere). It is the unimodular clock carried to five dimensions. It is not a four-volume: the bulk is 5D.
- **READ, why it was chosen.** Three reasons are on the record. (i) The prior art uses it (bounce_qm's header;
  BOUNCE-RESEARCH.md section 60). (ii) "The bulk is AdS5, so its cosmological constant and that clock are the
  record's own": no matter is added (bounce_close C1). (iii) It is slow: finite at the singularity,
  T_left = (2 r_h tau - tau^2)^2/2 at Lambda = 0, and "the record's own content requires a slow clock", because
  with a fast one the README would end at r = 0, against 491 and 418 (C1). Reason (iii) rests on rulings.
- **READ, what is theorized.** BOUNCE-PROOF.md section 4, third bullet: "The record requires a slow clock (L14).
  The bulk's clock is one. The family of L5 is a choice among unitary extensions (Gielen and Ried's), and the
  time-symmetric state is the record's 273 (a)." FIVE-628.md section 2 names it (c) and calls it "a live risk".
  Its proposed first step, the clock scan, had not been run. This page is that scan, done by proof where possible.
- **READ, Gotay and Demaret.** The record holds one sentence: "a clock that reaches the singularity in finite time
  forces the bounce; a clock running to infinity there does not" (BOUNCE-RESEARCH.md section 60), and Gielen and
  Menendez-Pidal's "the clock variable must be valued over the entire real line". The 1983 paper itself is cited,
  not quoted. **Recalled, not read:** slow = the singularity at a finite value of the time; fast = at an infinite
  value; their conjecture is that unitary slow-time dynamics is never singular and fast-time dynamics always is.

## 2. The clocks of the empty interior, one by one

**The system (READ, L2; exact, S1).** H = N C, C = -(2/3) p_xi p_Y - 6 + 2 Lambda Y. Y = r^2. xi = -r^2 f.
k = p_xi is conserved. Write u(Y) = 9Y - (3/2) Lambda Y^2. For Lambda <= 0 (the bulk's), u rises from 0 without end.
Every solution is xi = xi0 - u(Y)/k^2, with Y falling for k > 0 (black hole) and rising for k < 0 (white hole).
The constants xi0 = xi + u/k^2 and T0 = T + 3Y^2/(2k) are conjugate to k and Lambda, and commute with each other.

**Three facts used throughout (exact).**
- C is of first degree in each of p_xi, p_Y and Lambda (S1). So xi, Y and T each give a first-order
  Schroedinger equation with no square root.
- The curve xi(Y) depends on k^2 only (S2). A black hole and its time reverse draw the same curve in the plane of
  the two metric variables.
- At fixed Lambda the Wheeler-DeWitt equation is d_xi d_u psi = psi: the massive Klein-Gordon equation in null
  coordinates on the half-plane u > 0. The singularity is the null edge u = 0. Black holes are one sign of
  frequency, white holes the other.

| Clock | Value at the singularity | Monotonic through the classical interior | Schroedinger form, self-adjoint? | Does unitarity force a bounce? |
|---|---|---|---|---|
| **Y** (area radius squared; r) | finite and fixed, Y = 0: the clock itself ends | yes, everywhere (exact) | yes: the generator is the real function (3/k)(3 - Lambda Y) of k. Self-adjoint with no boundary condition (exact; S5) | **No.** Each k is a pure phase. The state arrives whole at Y = 0 and the clock stops |
| **ln Y**, 1/Y | infinite (fast) | yes | the same flow relabelled; unitary | **No** |
| **xi** (-r^2 f; g_zz times Y) | finite, xi0, free: slow, runs over the whole line | yes for Lambda <= 0 (exact; S2). Reads the same on a black and a white hole | first order, but its generator is the inverse of -i d/du on a half-line. Deficiency indices (1, 0) per Lambda: **no self-adjoint extension** (exact) | **Unitarity is impossible.** The norm falls at the rate \|d_xi psi(xi, 0)\|^2 for both orientations (computed to 3e-6; S5) |
| any F(xi, Y) | F(xi0, 0) | cannot be monotonic through a mass-keeping bounce (Theorem B) | in general second order | cannot describe one |
| **proper time** | finite: r_h from the horizon at Lambda = 0 (exact; S2) | yes | **none in vacuum.** It is not a function on the phase space. With dust added its energy must be zero for the interior to be empty, and then the states do not evolve (deduced) *[968: a spread of that energy is enough, 1.2e-28 of a README at least to tell the fall at all; and by a watch that never stops the turn is then forced (`FIND-968-B.md`, 1; `CHECK-968-BN.md`)]* | not a clock of the empty interior |
| **K** (trace of the extrinsic curvature) | minus infinity (fast). Plus infinity at the horizon | yes: dK/dtau = -K_ij K^ij + 2 Lambda/3 < 0 (exact; S3) | not worked here: the Hamiltonian is the volume as a function of K, a cubic to invert | **Not settled here.** READ: a fast clock forces nothing. Computed: along QB's own solution K turns twice (S8), so K cannot time the bounce |
| **T** (five-volume; conjugate to Lambda) | finite, T0, free: slow | yes (READ, L14) | not self-adjoint; equal indices; extensions exist (READ, L5) | **Yes** (READ, L5; re-derived in Theorem D) |
| **T_c** (integrated 3-sphere curvature; conjugate to Newton's constant) | finite, free: slow | yes: T_c = c - 9Y/k (exact; S2) | the same structure as T (exact; S4) | **Yes** (computed: the black branch alone 1, 0.5, 1e-5; with the reflection 1; S6) |
| **rho = 1/Y density clock**, tau = -(3/2k) ln Y | infinite (fast) | yes | essentially self-adjoint, indices (0, 0) (exact; S4) | **No.** The branch alone keeps its norm to 1e-12 and \<Y\> falls as exp(-(2k/3) tau) (computed; S6) |

Notes on the table.
- **K, exact (S3).** K = -(2 xi p_xi + Y p_Y)/(3 Y sqrt(xi)). At Lambda = 0, k = 3: K = (3Y - 2 mu)/(Y sqrt(mu - Y)).
  It is the Gotay-Demaret fast clock of this interior, and it needs no matter.
- **T_c and T_G, exact (S2).** Give the action an overall constant alpha (one over Newton's constant). After a
  rescaling of the lapse, C = -(2/3) p_xi p_Y - 6 a1 + 2 a2 Y with a1 = alpha^2 and a2 = alpha^2 Lambda. The
  constraint is linear in both. The clock conjugate to a1 runs at 6 N: the 3-spheres' curvature times the
  five-volume. At fixed Lambda it runs at (6 - 2 Lambda Y) N and equals c + 2k (xi - xi0) on a solution. So the
  Newton clock is xi made odd under time reversal.

## 3. The theorems

**Theorem A (the three first-order clocks; exact).** In the record's variables the constraint is of first degree
in exactly p_Y, p_xi and Lambda. Of the three clocks Y, xi and T:
- Y gives unitary evolution with no boundary condition and no bounce;
- xi admits no unitary evolution at all;
- T admits unitary evolution only with a reflection.

So T is the only one of the three in which unitarity is both possible and a restriction.

*Proof.* Degrees: S1. Y: in the k-representation i d_Y psi = (3/k)(3 - Lambda Y) psi, a real multiplication
operator. xi: psi = e^{i k xi} g(u) gives i g' = g/k, so 1/k acts as i d/du on L^2((0, inf), du). The equation
i g' = +-i g has the solutions g = e^{+-u}; only e^{-u} is normalisable: indices (1, 0). An inverse swaps the
two indices and keeps them unequal. By von Neumann no self-adjoint extension exists. Directly: with
chi = i d_xi psi one has psi = -i d_u chi, so d/dxi int |psi|^2 du = -|chi(xi, 0)|^2 <= 0. The classical reason:
as xi grows every solution, black or white, runs into u = 0 and none comes out. T: L5. QED.

**Theorem B (no metric clock sees a bounce; exact).** Let F be any function of xi and Y. On a history that goes in
as a black hole and comes out as a white hole with the same mass and the same k^2, F takes the same values on the
way out as on the way in. So F is not monotonic through it.

*Proof.* The curve xi = xi0 - u(Y)/k^2 is even in k (S2), and mass mu = xi0 k^2/9 with k^2 fixes xi0. QED.

So a clock for QB's object must be odd under time reversal: a momentum, or a variable added to the metric's two.
T, T_c and K are odd. Y and xi are even.

**Theorem C (irreducibly slow; exact).** Let tau be a clock whose value at the singularity, tau0, is a free
constant of the motion ranging over the whole line (T0 for T). Then no relabelling tau -> f(tau), monotonic and
onto the line, makes it fast.

*Proof.* f(tau0) is finite for every finite tau0. QED.

The converse case matters. The vacuum function -3Y^2/(2 p_xi) has the same values as T - T0 on every solution.
Its singular value is fixed at 0. It is a relabelling of Y, k by k, and gives the unitary, bounce-free flow of
the Y clock. **So what forces the bounce is not the five-volume as a number. It is that the constant conjugate to
it is a quantum variable, so that the states are functions of both metric variables at one time** (deduced). That
is exactly (H4), and it is why (H4) cannot be dropped.

**Theorem D (density clocks; exact. This is the main result).**
Hypotheses. rho is continuous and positive on (0, inf) with int^inf rho dY infinite. V(Y) is real. tau is the clock
d tau = rho(Y) N dt, conjugate to the constant that multiplies rho in the constraint. Its generator is
h = (1/rho)((2/3) d_xi d_Y + V(Y)) on smooth functions of compact support in L^2(d xi rho dY). Put
R(Y) = int_0^Y rho.

Statement.
1. The ordering is unique by L3's own argument: the minisuperspace metric at lapse 1/rho is rho d xi dY, and it
   is flat for every rho that depends on Y alone.
2. **Slow** (int_0 rho finite). The deficiency spaces are infinite and equal. The +i space lives on k < 0 and the
   -i space on k > 0. Every self-adjoint extension therefore ties white-hole modes to black-hole modes. On the
   black branch alone the norm is int_tau^inf |a_k(s)|^2 ds and falls to zero. Unitarity forces the reflection.
   For L6's Gaussian state every increasing function of Y has an expectation that rises with |tau|, so the
   sphere has a least size above zero at tau = 0.
3. **Fast** (int_0 rho infinite). Both deficiency indices are zero. The generator is essentially self-adjoint.
   Each k evolves alone and unitarily, and \<Y\> -> 0 on the black branch. Nothing is forced.
4. The vacuum action supplies exactly rho = 2a Y + 6b with a, b >= 0: the five-volume clock (a), the Newton
   clock (b) and their sums. All are slow.

*Proof.* (1) The curvature of rho d xi dY is proportional to d_xi d_Y ln rho / rho = 0. (2, 3) Fourier transform in
xi. For each k the equation h* phi = +-i phi is a first-order equation in Y with the one solution
g = exp[-(3i/2k) int V +- (3/2k) R] (S4), so |g|^2 = exp(+-3R/k) and the norm is int exp(+-3R/k) dR over the range
of R. Slow: the range is (0, inf) and the integral is finite exactly when +-1/k < 0. Fast: the range is the whole
line and it is never finite. The solutions are psi = int dPi dk alpha e^{i Pi tau} e^{i k xi} e^{i F}, and with
y = 3R(Y)/(2k) the measure rho dY is (2|k|/3) dy, so the norm is L5's expression word for word with 3Y^2/(2k)
replaced by 3R/(2k): the black branch holds int_tau^inf |a_k|^2 and the white branch int_-inf^tau. Slow: y runs
over a half-line, and the sum is constant if and only if |a_-k| = |a_k|. Fast: y runs over the whole line and each
branch is constant alone. The folded normal law is stochastically increasing in the size of its mean, which gives
the monotone expectation. (4) Section 2's note. QED.

Theorem D proves both halves of Gotay and Demaret's conjecture inside this family (deduced; their paper not read).

**Counterexample to uniqueness (exact).** "The bulk's clock is the only one that runs without end" is false in
each named class.
- Functions of the two metric variables: xi is slow, monotonic, and ranges over the whole line.
- Clocks conjugate to a constant of the action: T_c is slow, monotonic, odd, ranges over the whole line, and
  forces the same reflection.

What separates T and T_c from every other clock in the table is the pair of properties in Theorems B and D: odd
under time reversal, and conjugate to a constant of the vacuum action.

## 4. The extensions

- **All of them (exact, von Neumann).** The self-adjoint extensions of H_S are the unitary maps U from the +i space
  (functions on k < 0) onto the -i space (functions on k > 0). **None leaves the black branch alone.** No extension
  commutes with p_xi: every one breaks the translation of xi. That is why an extension knows a mass.
- **L5's family (deduced).** p_xi^2 commutes with H_S. An extension keeps k^2 if and only if U commutes with
  multiplication by |k|, and then U is multiplication by a phase: alpha(-k) = e^{i chi(k)} alpha(k). So L5's
  family is exactly the extensions that keep k^2, the size of the z cell. chi is any real function on k > 0;
  "odd" is its definition on k < 0, not a restriction.
- **Time symmetry of the law (exact; S7).** Time reversal, alpha(k) -> conj alpha(-k), maps every member of the
  family to itself. A rule that mixes |k| is not mapped to itself (residual 1.1). So 273 (a), read as a symmetry
  of the dynamics, removes no member.
- **What does not depend on the member at all (exact from L5's formula; computed, S7).** The sphere's
  distribution at every T: it contains |a_k(s)|^2 only. A brute-force wavefunction with two different chi gives the
  same distribution to 1e-9. So QB's part 1, the least sphere, and part 6 hold for every member and every state.
  The reflection takes no clock time in any member.
- **What does (exact; computed to 5e-4, S7).** \<xi\> carries \<-theta'(k)\>, and the boundary condition gives
  xi0_out = chi'(k) - xi0_in. In mass: **mu_out = k^2 chi'(k)/9 - mu_in.** Each member has a pivot mass
  k^2 chi'(k)/18 and reflects masses about it. No member keeps the mass of every state. The member
  chi(k) = -18 mu/k keeps the mass mu at every k.
  *[Item 732 (`TIE-732.md`, 1): no extension of any kind keeps the mass of every state, not only none of this
  family.]*
- **So.** Parts 3, 4 and 5 hold for every member with beta replaced by \<chi'\>, on the state that is
  time-symmetric for that member. Part 2 needs one real number of the member: chi'(k_c) = 18 mu/k_c^2. That
  number is the same statement as "the state is time-symmetric" (L8). It is 273 (a) read as a condition on the
  state. No exact fact found here supplies it: energy is not conserved between two asymptotic regions by any
  theorem used in the record, and 386 and 183 are rulings.

## 5. Can QB drop one of its four theorized steps?

**No.** The clock is still a choice. In the same empty interior:
- with the area as time, the evolution is unitary and nothing turns round;
- with a fast clock, the same;
- with xi, no unitary evolution exists.

**It can be restated more weakly.** Section 4's third bullet of BOUNCE-PROOF.md could read:

> *The clock and the extension.* Theorized: (i) time is conjugate to a constant of the bulk's vacuum action,
> Lambda or Newton's constant, and that constant is a quantum variable; (ii) the extension keeps the z cell (k^2);
> (iii) the hole's state is time-symmetric for it, one real number, chi'(k_c) = 18 mu/k_c^2 (273 (a)).
> Proved: every clock under (i) is slow and forces the reflection; every extension couples the two branches;
> parts 1 and 6 and the least sphere hold for every member under (ii) and every state.

What is gone from the step: "the bulk's clock" as a named choice among clocks of its kind, and "Gielen and Ried's
family" as a choice. What stays: that time is of that kind at all, and the one number.

## 6. What is settled, what isn't

**Settled (exact or computed).**
- The record's clock is the five-volume, conjugate to Lambda.
- It is not the only clock that runs without end. Two counterexamples.
- Theorems A to D. The table of section 2, except the one cell on K.
- Every self-adjoint extension couples the branches. L5's family is the k^2-keeping ones. Time reversal keeps
  every member. mu_out = k^2 chi'/9 - mu_in.

**Not settled.**
- The quantum theory in York time K. Only the classical facts and the two turns through the bounce are here.
- For extensions outside L5's family, that every state ends wholly white. The norm formula gives it whenever the
  extension's spectrum is purely the continuous one of L4; that was not proved for a general U.
  *[Item 732 (`CLOCK-732.md`, 5): it holds for every one of them. The inside is one unbroken line.]*
- Whether (i) can be derived. Theorem C says what would have to be shown: that Lambda is a quantum variable.
- Parts 3 to 5 in the Newton clock: Theorem D gives the reflection and the least sphere there, not \<xi\>.
  *[Item 732 (`CLOCK-732.md`, 3): part 3, two horizons only, holds in it, if each side has one exact mass, and for
  unlike pushes as well. Parts 4 and 5 aren't worked with numbers.]*
  *[Item 734 (`LAW-734.md`, 3): parts 4 and 5 now have numbers on that clock. The curvature stays bounded, at most
  0.36 of the sharp shape's, and the way across takes 2 r_h/c.]*
- Gotay and Demaret's paper was not read. Their definitions are recalled.

**What each finding would change in the register.** Nothing changes status. QB stays COMPUTED-THEORIZED and the
sixteen rows stay on it. NOTE_538_QB's phrase "the clock and the extension (the record's slow clock, 273 (a))"
could become the weaker text of section 5. OPEN-702 line 9 can be closed as answered: "No; restated more
weakly". L14's "Hence slow ... not a reparametrisation of a fast one" is right and now has its reason
(Theorem C). L5 item 2's "the theorem is stated for this family" can name the family: the extensions that keep k^2.

**What broke.**
- The hoped-for uniqueness. It is false, twice.
- sympy returned the wrong one-sided limit of K at the horizon (-oo for +oo). The check now evaluates K at
  1e-12 from each end.
- My first tolerances on the xi clock's packet (2.5 % of the norm was still inside at xi = 7; moved to 14) and on
  the numerical k-derivative (241 points gave 3e-3; 721 give 4e-4).
- The first S8 grid ran from the bounce outward and the end-sign test failed; sorted.
- Each of S1 to S8 carries one mutant, not one per sub-claim. Each mutant changes one claim and fails.
