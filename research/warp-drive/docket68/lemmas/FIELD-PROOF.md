# The bulk's magnetic field: the complete proof of its computations (items 676 and 705)
*[Item 1033, which light is meant here. Its sums use: a light field of the whole bulk (a premise; charges would make
its waves, as they make ours); the bulk's magnetic filling, loose magnetic charge that keeps light on our plane (a
premise; no light on its way; nothing known makes it); magnetic lines through the hole, tube or street (no light on its
way; what puts and keeps them there isn't known). Elsewhere the word means small weight or light's strength, 1/137 with
us. Light's field is taken in five directions here; its even wave is our light, kept on our plane.
(`LIGHTKINDS-1033.md`)]*

*Written* 2026-12-24, on M's item 705 (1) ("676's field get a row of its own, computed · theorized, with nine rows
proved on it ... - Yes"), item 538 ("anything COMPUTED-THEORIZED should have a complete proof for the computations")
and item 534 (the theorized step is named). The checks are `field_proof.py` (F1-F9, selftest 14/14, mutants 5/5, six
seconds). It works each result out from the hypotheses below and then compares it with the record's own lemmas
(`hold_charge.py`, `magnetic_rows.py`, `alike_sides.py`), which it reads and does not use.

Labels: proved; computed (exact); computed (numerical, with its error); READ; estimate; theorized; M's.

**In short.**
- Five things are proved on the hypotheses: the rule for a holder; that field lines at rest pull the hole back, for
  any number of charges; that with the wall's own law more charge never lets go; that a magnetic charge stays on our
  plane and the hole loses it only in whole steps; that light is kept on our plane.
- **Three figures of the record stay estimates and can't stand in the row's words:** the count of charges, the time an
  unheld hole takes to leave, and the holding size. Each depends on our plane's own part of gravity, which nothing
  here computes.
- **The nine rows need more than the theorem gives.** They say "through the write" and "through the hole's life". The
  theorem gives a place of rest and the rule that the charge goes only in whole steps. That the hole *stays* there
  for 10²⁸ clocks against its own heat, and that it keeps its charges that long, are estimates. Section 5.
- **The example README is outside the theorem.** Its hole is narrower than our plane is thick (H7 fails).
- **One thing I expected and did not find.** A magnetic line in the bulk does not cost more the longer it is. It
  costs nothing there. It is an *electric* line that costs more with depth. The magnetic charge stays for another
  reason, which is exact (Part 4).

## 1. Hypotheses

- **H1.** General relativity in five dimensions; the bulk empty beside the hole. *Standing:* established as theory; M's
  B6' (201).
- **H2.** The hole is far thinner than ℓ: its neighbourhood is the round five-dimensional hole, f = 1 − r_h²/r², and
  our plane's own bend (1/ℓ) is left out. *Standing:* a range, stated: r_h/ℓ ≪ 1. A body's is 3 × 10⁻¹¹.
- **H3.** The same bulk on both sides of our plane. *Standing:* **the board's reading of M's 684 and 694; by 705 (2)
  "still to derive"**.
- **H4.** Our plane is the wall of the heavy field: one field, one wave in its law, V = (F²M²/2) cos²u. *Standing:* M's
  660 (and 659).
- **H5.** Maxwell's theory with light's strength D depending on depth, and Dirac's step of magnetic charge, h/e.
  *Standing:* established as theory (READ at 675: 1004.4078 for the method).
- **H6.** **The bulk on both sides is filled with condensed magnetic charge, and across our plane light's strength
  follows the heavy field's own wave: D = cos²u = sech²(My)**. *Standing:* **the theorized step. M's 676, on 675's
  "suppose"**.
- **H7.** Our plane is thin beside the hole and beside the move: w ≪ r_h, and w ≪ the well's width. *Standing:* a
  range, stated. **Fails for the example README; marginal at 25,000 charges**.
- **H8.** The field's own weight is left out: (8/π)(r_h/ℓ) × its energy in σ r_h³ ≪ 1. *Standing:* a range, stated.
  Holds for a body up to e of about 10¹³.

H6 has two halves and both are theorized. The first is 676's own words. The second is the "suppose" of
`BORN-675.md` section 3, which 676 took over with "this field". Without the second half there is no Born-Infeld
law (Part 3) and the stiff law's upper limit comes back.

Units below: r_h = 1, σ = 1 (our plane's push), c = 1. e is the field's energy at the hole's edge on an unanswering
plane, over σ. x = e/R⁴ is the same at a ring of radius R. T_o is our plane's pull along the lines, and T_s across.

## 2. The theorem

**THM-MB.** On H1 to H8:

1. **The holder rule (proved, exact).** Stress (ρ, p_out, p_side) on our plane beside a hole moved off it by a small d
   pulls the hole back by 4π r_h² d ∫ (ρ − p_out + 2 p_side) dr/r², to first order in the stress.
2. **The sign (proved).** A radial magnetic field at rest on our plane, of any strength, pulls a hole that has moved
   a little off the middle back to it. The pull is 4πσ r_h κ(e) d with κ > 0 for every e > 0. This needs only
   T_o ≥ T_s and T_o > 0. κ = (4/5) e at small e (exact), and K(1 − Q) ≤ κ ≤ K with K and Q two integrals.
3. **More never lets go (proved, with one numerical figure).** *[968 (`FIND-968-F.md`): for a strength that goes by the
   heavy field's value, any one. In a bulk filled as print has it, 676 at its word, the pull across turns into a push
   from x = 1 to 10 on, by the filling, and there is a most: 1.1e8 to 3.6e8 charges for a body at the largest ℓ in all
   that were run (`CHECK-968-FK.md`).]* By the wall's law T_o = σ√(1+2x) and T_s = σ/√(1+2x) (exact). So T_s > 0 at
   every strength, and κ(e) rises with e. If our plane's own part gives the hole a stiffness κ_own, of either sign, the
   middle is a place of rest exactly when κ(e) + κ_own > 0. That is every count above one least count, with no most. By
   the stiff law T_s < 0 above x = 1 and there is a most.
4. **The charge stays (proved, exact).** A magnetic charge on our plane is where a line of the bulk goes through it.
   The count of crossings inside any sphere on our plane changes only when a crossing passes through that sphere.
   So the hole can't hand its charge to the bulk or to another universe, can't lose a fraction of a step, and can't
   close while it has any.
5. **Light is kept (proved, exact, for a wall that is flat across its thickness).** A wave of light that is alike at
   every depth solves the bulk's equations for any bend. It has finite strength 2/M, one speed and one unit of
   charge. The next waves start at the heavy field's mass M. Electric lines cost more the deeper they go.

What the theorem does **not** contain: any count of charges, any length of time, any holding size.

## 3. Proofs

**P1 (Part 1; F1).**
1. Our plane with tension σ and stress τ on it obeys S^ab K_ab = 0, with S^ab = −σ h^ab + τ^ab and K_ab the mean of
   its bend on the two sides. This is Israel's condition contracted with Codazzi's, and with H3 nothing stands on
   the right.
2. The middle plane of the round hole has K_ab = 0, so it solves this for any τ. Move it by a small height h. Then
   δK_ab = ∇_a∇_b h + R_anbn h, and δ(S^ab K_ab) = S^ab δK_ab, because the other term carries K_ab = 0. So the stress
   need not be small for the next step, and how it changes when the plane moves does not enter.
3. With H1, h^ab R_anbn = R_nn = 0. So σ □h = τ^ab(∇_a∇_b h + R_anbn h). To first order in τ, h = d + h₁ and
   σ □h₁ = d τ^ab R_anbn.
4. The hole's tides at its middle plane, from its metric (F1, exact): R_tntn = μ/r⁴, R_rnrn = −μ/r⁴, and μ/r⁴ for each
   of the two ring directions, in an orthonormal frame, μ = r_h². So τ^ab R_anbn = (μ/r⁴)(ρ − p_out + 2 p_side).
5. For a plane at rest □h = (1/r²)(r² f h′)′. Integrate from the hole, where f = 0, outward: σ r² f h₁′ →
   μ d ∫ (ρ − p_out + 2 p_side) dr/r². Far away h₁′ = c/r², and a plane of tension σ that rises by c/r² pulls the hole
   toward itself by 4πσ c. ∎
6. Read off (F1): the offset gives 0, light straight in or out 0, dust u, light from every side 4u/3, a scalar cloud
   less than 0, field lines at rest 4u. The record's `hold_charge.rule` gives the same form (compared in F1/F5).
   Mutant: without the sideways term field lines give 2u.

**P2 (Part 2; F2, F3).**
1. A radial magnetic field at rest has the same pull along its lines as its energy (it looks the same to anyone
   moving along them). So our plane's whole stress is (energy, along, across) = (T_o, T_o, T_s), functions of the ring's
   radius. Its conservation on the plane reads (r² T_o)′ = 2 r T_s (F2, exact, for the wall's law and the stiff one).
2. Put step 2 of P1 to work with this stress and no expansion in it. The equation for a small move is

   **(A h′)′ = B h, A = r² f T_o, B = (2μ/r²)(T_o − T_s).**

   F2 checks it a second way: it takes the plane's energy, 4πσ ∫ ε(R) R² √(1 + f r²θ′²) dr with R = r sin θ, writes its
   equation, and puts θ = π/2 + h/r. The difference from the line above is nothing, exactly, for both laws.
3. A ≥ 0, and it is zero only at the hole. B ≥ 0 because T_o ≥ T_s. Take the solution that is regular at the hole with
   h = h₀ > 0 there. Then A h′ = ∫ B h from the hole outward. While h > 0 the right side is above zero, so h′ > 0, so
   h grows and stays above zero. So h never turns, and far away c = ∫ B h dr > 0: the plane rises away from the hole
   and pulls it toward its own side. ∎ (Mutant: with the tide's sign turned, κ < 0.)
4. Bounds. h₀ ≤ h ≤ h∞ gives h₀ K ≤ c ≤ h∞ K, with K = ∫ B dr. And h∞ − h₀ = ∫ (A h′)/A ≤ h∞ Q with
   Q = ∫ (1/A) ∫ B. So K(1 − Q) ≤ κ ≤ K, κ = c/h∞. At small e, K = (4/5) e and Q is of order e. F3 computes κ
   directly as well (relative tolerance 10⁻¹⁰): 0.99986 of (4/5) e at e = 10⁻⁴, and inside the bounds at every e
   tried. At large e the numbers go as 0.64 e^¼ (computed; not proved).
5. The same argument covers every ripple of our plane round the hole: a ripple with l turns round the ring adds
   T_s l(l+1) h² to the energy, which is above zero as long as T_s is.

**P3 (Part 3; F5, F3, F4).**
1. *The wall's law.* By H4 the wall's energy is ∫ √(2V) dφ = 2F²M. By H6 a magnetic field B alike at every depth
   adds (B²/2) cos²u to V. On an unanswering wall its energy is B²/M; call that xσ. Then V becomes (1 + 2x) times
   itself, exactly, and the wall's energy becomes σ√(1 + 2x). The wall gets thinner by the same root.
2. The flux through a patch is kept when the patch is stretched (Part 4). So x goes as 1/area², and the pull across
   the lines is d(energy × area)/d(area) = σ/√(1 + 2x). Their product is σ² at every strength. To first order they
   are 1 + x and 1 − x, the stiff law. `magnetic_rows.layer` gives the same two (compared in F1/F5). ∎
3. *No most.* T_s > 0 for every x, so by P2 (5) no ripple gains, and by P2 (3) κ > 0. With the stiff law T_s < 0 above
   x = 1 and short ripples there gain without end: that was 674's upper limit. (Mutant: the stiff law put in.)
4. *κ rises with e.* κ is the least value of ∫ (A h′² + B h²) dr over all h that go to 1 far away. (Its equation is
   P2's, and at the solution it equals [A h h′] far away, which is c.) A and B both rise with e at every r:
   √(1+2x) does, and so does 2x/√(1+2x). A least value of a sum that rises everywhere rises. ∎
5. *The least count.* Suppose that everything else our plane does to a hole a little off its middle is a pull
   4πσ r_h κ_own d. The middle is a place of rest when κ(e) + κ_own > 0. Since κ rises from 0, that is every e above
   one e*, where κ(e*) = −κ_own, and e* = 0 if κ_own ≥ 0. A field e is P = 4π r_h² √(2μ₀ e σ)/(h/e) steps of charge
   (exact; F9 agrees with `alike_sides.steps` to 10⁻⁹). **This is where the other helper's result enters: it sets
   κ_own, and nothing else in the theorem moves.**
   *[The same day (`PARTICLES-702.md`): the known particles' part is small, about a tenth of the thickness's, and the
   same way round. So "none" and "2.5 million" below both go, and strength one's row stands.]*
6. *Beyond a small move (computed, numerical).* F4 solves the whole plane by its own equation, written here from
   the energy in P2 (2). A bare hole is pushed on by 0.264 to 0.266 d³ (the record: 4/15, itself numerical). A field
   pulls back by 0.790 e d at one degree. The well is 7.57 and 7.68 e² σ r_h³ deep at e = 0.003 and 0.01 (12π/5 =
   7.54 from the two leading terms) and ends near d = √(3e). These are not proved. They also need the well to be
   wider than our plane is thick (H7), which is e ≫ (w/r_h)²/3.

**P4 (Part 4; F7).**
1. In five dimensions the source of magnetism is a line, not a point: dF = J and J is a 3-form. From d(dF) = 0 the
   lines have no ends. This is H5 alone, whatever D does and whatever the bulk is filled with.
2. A line that runs from far on one side of our plane to far on the other crosses it, counted with sign, once,
   however it is moved (F7: 2,000 random moves; exact by the intermediate value theorem). A line with both ends on
   one side crosses it a net zero times: a north and a south. So charges appear and vanish on our plane only as
   opposite pairs, and the net count on the whole plane never changes.
3. Take a sphere on our plane round the hole. For any depth y the same equation, with only our plane's three
   directions, is Gauss's law: the flux through the sphere is the count of crossings inside it (F7: the flux of
   g/4πR² is g at every R). The parts of the field that point into the bulk are not in that equation. So the flux
   through the sphere can't drain into the bulk. It changes only when a crossing passes through the sphere.
4. So: (a) what a far sphere reads of the hole's charge is the count that went in less the count that came out, on
   our plane; (b) a crossing is one whole step, so there is no loss smaller than a step; (c) the hole can't close
   with a count other than nought; (d) nothing reaches position n's plane through the hole, since that plane has
   its own count (`mouth_charge.py` Q1, Q5: the same, read not rerun). ∎
5. What a crossing weighs is all on our plane, because the field's energy carries the weight D, which is zero in
   the bulk (F6). That is why the *magnetic* line costs nothing there. How much it weighs is an estimate (section 4).

**P5 (Part 5; F6).**
1. Take the bulk's metric as a² (our four directions) + dy². For a field A_μ(x) with no part along y the action is
   ∫ D(y) dy times Maxwell's own: the a's cancel in four dimensions' worth of √g g g. So such a wave solves the
   equations for any bend a(y), and it is ordinary light with one speed. Its strength is ∫ D dy.
2. With H6, ∫ sech²(My) dy = 2/M: finite. Every charge on our plane meets the same ∫ D, so there is one unit of
   charge. (Mutant: D = 1, the bent bulk alone, gives no finite strength. That is the record's "bent space alone
   doesn't do it".)
3. The other waves. With a flat across the wall's thickness, and χ = √D ψ, they obey −χ″ + M²(1 − 2 sech²(My)) χ =
   m² χ. χ = sech is the wave of step 1 at m = 0 and has no node, so nothing lies below it. tanh is the first wave
   that is not held, at m = M exactly. So the gap is M. ∎
4. A bundle of electric lines of a given flux, at depth y, costs 1/D(y) = cosh²(My) for each unit of length, which
   grows without end. A magnetic one costs D(y), which goes to nothing. So electric charge and its lines are kept
   on our plane (READ at 675: hep-th/9612128), and magnetic lines are free in the bulk.

## 4. Estimated, not proved

None of these may stand in the row's words as a result.

- **The count: 25,000 for a body (17,000 to 93,000; 2.5 million at worst; none)**. *The theorem gives:* P above P(e*),
  κ(e*) = −κ_own, exact in κ_own. *A two-sided bound?* **No.** κ_own is the record's estimate with an unknown sign.
  With the record's four values the middle is steady from 0, 1.8 × 10⁴, 9.1 × 10⁴ and 2.5 × 10⁶ steps (F9). The
  record's own figures are higher because they add the hole's heat
- **Time for an unheld hole to leave: 10¹¹ clocks**. *The theorem gives:* it grows at γ, with (γ r_h/c)² =
  (8/π)(r_h/ℓ)(−κ_own), exact for slow motion (F9). *A two-sided bound?* **Only given κ_own.** Then it is between about
  2 and 70 times 1/γ, by how small the first kick is. If κ_own ≥ 0 it does not leave at all at first order
- **The holding size: 4.5 × 10³¹ bits; a body's under 46 nm**. *The theorem gives:* nothing. It needs the bulk's own
  bend, which H2 leaves out. *A two-sided bound?* **No.** `alike_sides` A10 calls it "a long extrapolation"
- The well's depth, (12π/5) e² σ r_h³. *The theorem gives:* computed to 2 % for e up to 0.01. *A two-sided bound?* Yes
  in that range, numerically. Not if H7 fails
- That the hole stays in its well through the write. *The theorem gives:* the depth over the hole's heat is exact
  arithmetic: 5.7 × 10¹⁸ e² for a body. *A two-sided bound?* **No.** How kicks from the hole's own heat add up over
  10²⁸ clocks is not established physics here
- What a charge weighs: 384 to 454 TeV. *The theorem gives:* nothing. *A two-sided bound?* **No** (the record: "tens of
  percent")
- That no charge is torn out or boiled off. *The theorem gives:* boiling: a body's heat is 90 MeV, so e^(−10⁶) whatever
  the weight is to a factor of ten. *A two-sided bound?* Tearing: the record's formula asks for 5 TeV at 25,000 steps
  and 47 TeV at 2.5 million. The margin is wide, the formula is READ and not checked here
- That a closing hole throws its charges out. *The theorem gives:* Part 4 (c): it must, or it doesn't close. *A
  two-sided bound?* **No.** `mouth_charge` Q4 is an estimate

One estimate of my own, not checked by anyone: kicks along our plane can't move the hole off it. Only what goes
into the bulk can, and that is gravity's waves. And all the quanta a hole of mass M ever gives out, each of energy
about its heat T, add about T²/(2Mc²) each to the swing: at most about T/2 over the whole life. If that holds, the
well need only be a few times deeper than the heat, without the logarithm. It would make the record's count
somewhat lower, not higher.

## 5. What the nine rows need, and whether the theorem gives it

**Every one of the nine needs something the theorem does not prove.** In each case it is one or more of four things:
a **duration** (the hole stays for the write or the life); the **count** (κ_own); the **example** (H7 fails for the
example README, whose figures are printed in the rows); and **like sides** (H3, still to derive by 705 (2)).

- **O3s.** *Needs:* the hole kept on our plane from the opening through its life. *Gets:* a place of rest for a small
  move, for any count above the least (Parts 2, 3); the charge kept except in whole steps (Part 4). As the hole shrinks
  with its count fixed, e rises as 1/r_h⁴ and Part 3 says the hold only gets firmer. *Lacks:* the duration against
  heat; that the charges aren't torn out near the end; κ_own; the example.
- **O3gs.** *Needs:* a resting place for the one motion that takes the hole off our plane. *Gets:* exactly that, to
  first order and in slow motion; and no ripple of our plane gains (P2 (5)). *Lacks:* **that this motion dies away.**
  The theorem gives a swing that does not grow. The row says every disturbance decays. Nothing here damps the swing.
  Also a hard knock (F4 is numerical).
- **WRITEs.** *Needs:* the hole held through the whole write. *Gets:* as O3s. *Lacks:* the duration (3 × 10²⁸ clocks
  for a body) is the estimate of section 4; the inflow's own kicks are not treated.
- **ARRIVALs.** *Needs:* the charges get in before the hole slides off. *Gets:* that such charges are on our plane and
  are counted (Part 4); the hill √(1+q²) for the next one (F8, exact). *Lacks:* how long the hole waits (10¹¹ clocks,
  an estimate that needs κ_own < 0); how charges are made and aimed (the record takes the aim as given).
- **CLOSEs.** *Needs:* the charge goes somewhere as the hole closes. *Gets:* that it can only go back onto our plane,
  in whole steps, and the hole can't close before (Part 4). *Lacks:* **that it does go.** If it didn't, the row would
  fail, and the theorem can't say which. An estimate (Q4).
- **E1us.** *Needs:* our energy comes back to our universe. *Gets:* the hole is on our plane at rest; charged matter
  and light are kept on it (Part 5). *Lacks:* the duration; how much goes into the bulk as gravity's waves is the row's
  own.
- **E1xs.** *Needs:* nothing of our E crosses. *Gets:* as E1us. *Lacks:* as E1us. 676's "3 millionths" was for 1.5 ×
  10⁸ charges and is not from this theorem.
- **CLOSE.** *Needs:* the large hole kept on our plane while it shrinks to its end. *Gets:* Parts 2 to 4 once r_h ≪ ℓ,
  if it carries a count above the least by then. *Lacks:* between about ℓ and where H2 holds the theorem is silent; the
  holding size is an estimate; that the charges are there.
- **E1u.** *Needs:* as CLOSE, for the energy. *Gets:* as CLOSE. *Lacks:* as CLOSE.

**So what do the nine rows read?** "Proved on MB" is true of the part that says *there is a place of rest and the
charge can't drain*. It is not true of *through the write* and *through the life*. Two honest ways out, for M:
- the rows say "held at the middle by its charge (MB), for as long as it keeps a count above the least"; or
- MB's theorized step names the durations as well (section 6, the second line).

*[The board, the same day. M had already ruled at 705 that the nine rows read "proved on it", so the second way is the
one taken: the register's row MB names both steps. The first way is what the row drafts of `ROWS-DRAFT-702.md` do, and
O3gs's draft takes the off-plane motion out of its "every disturbance".]*

## 6. Beyond established physics (theorized, named)

1. **That the bulk on both sides is filled with condensed magnetic charge, and that light's strength across our
   plane follows cos² of the heavy field's angle** (H6; M's 676 on 675). No magnetic charge has been seen. The field
   is outside the known particles and the 26 constants.
   *[Item 866: one filling of the least pole, taken as one field at rest, doesn't keep light; two do. MB takes light's
   law as given, so no word moves.]*
2. If M wants the nine rows to rest on MB alone: **that a hole in its well stays there against its own heat, and
   keeps its charges, through the write and its life** (the estimates of section 4).

What the published flat-space argument leaves open (0710.5051, READ at 675, not read again here):
- It is for a thin surface in flat space, and it argues that what keeps light in must be magnetic. Part 5 shows
  that a falling D *does* keep light in for any bend. It does not show that a condensate gives such a D in a bent
  bulk, nor that nothing else could.
- In five dimensions magnetic sources are lines (P4 (1)). So "filled with magnetic charge" has to mean a bulk
  filled with such lines. Whether lines condense, in a gauge theory that has no good short-distance behaviour in
  five dimensions, is not established by anyone.
- **Does such light stay light at any distance? (READ at source, 0710.5051, the board, the same day.)** On a surface
  with two directions the paper finds that it doesn't: the bulk's magnetic charges now and then tunnel through, and
  over exponentially large distances the light becomes confining. For three directions, as ours has, it makes "a
  strong argument" that this can't happen: light has two ways of shaking, and no massive particle has exactly two. It
  "cannot rule out" the effect if the bulk supplies the missing part, "especially if the extra dimensions have infinite
  volume and no mass gap". Ours are endless (638). The Galaxy's own magnetic field already bounds it, to a mass
  below 10⁻²⁷ eV. So it stays open, and it is bounded.
- Near the hole the bulk is bent hard. What a condensate does at a horizon in the bulk is untouched here.
- Our plane's own bend (1/ℓ) is left out by H2. The theorem says nothing for holes near ℓ, where the record finds
  that the field's weight counts and there may be a most.

## 7. What is not claimed

- No count of charges, no time, no holding size (section 4).
- Nothing for the example README, or any hole narrower than our plane is thick.
- Nothing for unlike sides. There the record has a steady pull to hold against and a least field near e = 0.2
  (computed, numerical, `magnetic_rows` R2). Parts 1, 2, 4 and 5 do not use H3. Part 3 (5) does.
- Not that the swing in the well dies away, and not that a hard knock is survived.
- Not that such charges can be made, sorted or aimed.
- Not that the hole's own shape is unchanged by the field, beyond H8.
- κ_own: the formulas for it, (2/15) r_c ℓ/r_h² and −(4/5)(w/r_h)², are the record's (`alike_sides.own`), read and
  not proved here.

## 8. The row

**MB** the bulk's magnetic field M ruled at 676, realized as light's strength following the heavy field's own wave
across our plane: light and electric charge kept to our plane, a magnetic charge a line through our plane that
cannot leave it and that a hole loses only in whole steps, and a hole far thinner than ℓ and wider than our plane
drawn back to the middle by any count of charges above a least one that our plane's own part sets, with no most
(field_proof, FIELD-PROOF.md) | COMPUTED-THEORIZED

**Theorized, named:** that the bulk on both sides of our plane is filled with condensed magnetic charge and light's
strength follows cos² of the heavy field's angle (676 on 675; argued for flat space in 0710.5051, not derived for a
bent bulk of five dimensions).

The id MB is free in the register (FIELD is too). It reads beside QB.

## 9. Found in the record

- **`RULED-702.md` section 5** says such a row "can't yet be computed · theorized by 538. The hold's figures are
  estimates". That stands for the figures. It is met here by keeping every figure out of the theorem.
- **The nine rows hold only with a duration that is estimated** (section 5). `RULED-702.md` section 6 would mark them
  "proved on the magnetic field" without that word.
- **O3gs** as worded says every disturbance decays. With the field the off-plane motion swings and is not shown to
  decay.
- **H3 is in the count.** By 705 (2) like sides are still to derive. `RULED-702.md` has "for the small rows like
  sides only set the count of charges". That is right, and the count is then not a result twice over.
- **`alike_sides.least`** adds the field the heat asks for to the field our plane's own part asks for. They answer
  two different questions (how deep, how steady), and the sum is safe but is not a least.
- **The well at 25,000 charges is 2.5 times as wide as our plane is thick.** `alike_sides.py` says so itself ("good
  to a factor of a few"). It means that the record's central count sits at the edge of H7. From about 10⁵ charges
  up a body's hole is inside the theorem's range.
- **0710.5051's own caveat** was not in `BORN-675.md` (section 6 above; read since, and a note added there).
- Nothing in `hold_charge.rule`, `magnetic_rows.layer` or `alike_sides` (A1 to A3) was found wrong: each came out
  the same when worked from the metric and the wall here.
