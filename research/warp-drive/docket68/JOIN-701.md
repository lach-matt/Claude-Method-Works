# Four rows in their new words, and B7's status looked at again (item 701)
*[Item 908: the bulk is all motion at once and never at rest. Where this page says still, static or at rest of the
bulk, it means one arrangement held fixed for the sum. Where it says that the whole is still, at rest or never
changes, it means all motion at once, with no before and after. Where it says rest state, or quiet of the bulk, it
means the lowest state: the least motion, and never none.]*

M, 701: "Yes", to the board's question whether to adopt the four wordings of `WORDING-700.md` for the register, with
B7's status to be looked at again.

Instruments: `lemmas/three_rows.py` (7 checks, 3 mutants) and `lemmas/b7_join.py` (5 checks, 3 mutants).

## 1. In short

- **B4a, B5a, B6 and B7 say your words now.** The old words are kept in the register beside them. The theorem's
  statement repeats those rows, so it is brought in line too.
- **No row is left that doesn't hold as worded.** All 95 stand. Some fifteen still have a word or a figure to add.
- **B7: its first half is proved. Its second half rests on one premise.** That two universes are joined by entanglement
  is true of a bulk in a quiet state. It isn't true of every state a bulk could be in. So that ours is such a bulk is
  your ruling, and not something the math gives.
- **On your own scale that is "computed · theorized".** The register keeps B7 at "proved" until you rule.

## 2. What went into the register

| Row | Now |
|---|---|
| B4a | the global bulk's shape: each position's bulk, both sides of its plane, has one end; two positions in one universe are joined through their one bulk with no horizons until the opening |
| B5a | positivity on each plane: our plane's stress, and that of any position n's plane that holds its own gravity, each meets B5'a's condition by itself |
| B6 | k's ratio fixed by the work: between alike sides, k_n/k = (G_n/G)/(G₅,n/G₅); one half for d(n), with our G₅ |
| B7 | formation: before the opening the positions are joined with no horizons: through the bulk within one universe, by entanglement between universes (686, 689) |

**In the statement** three clauses follow: the join before the opening, where the energy is positive, and the bend. One
more had to change with them. It said "our plane and position 2's coincide everywhere (275)", which you took back at
684. It now says that position n's plane is its own and need not lie on ours.
*[2027-01-02, 1100: M didn't take 275 back; it is conjecture about the entanglement of two positions]*

## 3. B7, first half: within one universe

Two places in one universe are both on our plane. Before the opening the bulk is still, and nothing in it is trapped
(`b7_geometry`, G1 to G3). A path through the bulk joins the two (G5). The old proof used 275, and this one doesn't need
it. **Proved,** as before.

One exception was known already: the event horizon of any collapse starts a little before the hole does (G4).

## 4. B7, second half: between universes

**What holds.**
- **Sharing needs no horizon and makes none (computed, exact).** Our side by itself is the same whether another place
  holds the other half or not, and whatever is done there. So the first half's proof holds on each side by itself.
- **A quiet bulk does share across a horizon (computed, exact; READ).** A wave that is smooth through a horizon is a
  pair of like waves, one on each side. That is the pair of like states of 685 and 686, and here nobody has to put it
  in. Published theorems have it in general: for the lowest state, for heat states and for many others, any two regions
  set apart are entangled, a horizon between them or not (Verch and Werner; Hollands and Sanders).

**What doesn't.**
- **Not every state shares (computed; READ).** Sanders proved in 2023 that a field can be in an ordinary, smooth state
  in which two regions set apart share nothing. I made one on a chain of springs. A little noise cancels every
  correlation, and it costs a finite energy.
- **So the sharing doesn't follow from there being one bulk.** `STILL-685.md` had said as much: "A still whole can just
  as well hold two universes that share nothing."

**What isn't covered.** Nobody was found to have proved the sharing for a bulk with a plane in it, or for gravity's own
waves there. With gravity itself quantised, even what counts as "two regions" is disputed. Two bulks with no connection
at all aren't covered either. By your 212 there is one bulk, and our universe is a cell of it.

*[Item 729 (`BOND-729.md`, `LITERATURE-729.md`): for a plain field a published theorem covers a bulk with our plane in
it, since our plane has a thickness (math-ph/0202003, READ). For gravity's own waves it is argued now, with one step
to write out. None of it reaches position n.]* *[1079: written out in five directions; it reaches n's plane where n lies
in one stretch of bulk with us.]*

**A caution on "no horizons".** Position n, with a gravity of its own, lies beyond a horizon of the bulk (684, 685). So
there is a horizon between us and it. The row says that the *join* has none, and that is right: the sharing doesn't
pass through anything. *[2027-01-02, 785: n needs no gravity apart, so it may lie in our stretch; 1079 takes it so]*

## 5. The status

By your 441 a ruling isn't a proof. By your 534 and 538 a row whose computations are complete, and which rests on a step
that can't be proved, is "computed · theorized", with that step named. Seven rows have that status now. B7 would be the
eighth:

> **Theorized, named:** that the bulk is in a state that shares between our cell and position n's (your 686, with 100
> and 140).

"Computed · theorized" closes a row, so the theorem would still follow from its rows with none open.

Row I1, "the passage is N bits of entanglement", leans on the same ruling. You asked about B7, so I haven't looked at
I1's status.

## 6. The complete proof (538)

1. **Within one universe.** For times before the opening the metric is e^(−2|y|/ℓ) η + dy² with the plane at y = 0
   (`b7_geometry` G1). ∂_t is a Killing field and timelike everywhere (G2). A strictly stationary spacetime has no
   closed trapped or marginally trapped surface (Mars and Senovilla, gr-qc/0309055, READ). Both places lie at y = 0, and
   the curve (d s, a sin πs) joins them through y > 0 (G5). ∎
2. **The join makes no horizon.** Let ψ be the state of both sides and ρ ours alone, ρ = Tr_n ψψ†. An operation there,
   with Σ K†K = 1, leaves ρ unchanged (`b7_join` J1). Every quantity on our side, the energy that bends our bulk
   included, is a function of ρ. So step 1 holds here, and in the same way there. ∎
3. **A quiet bulk shares.** Let a wave of frequency ω be smooth through a horizon whose rate is κ. Carried through it, it
   is Σ e^(−πωn/κ) |n⟩|n⟩, up to a factor. Its two halves share (N + 1) log₂(N + 1) − N log₂ N bits, with
   N = 1/(e^(2πω/κ) − 1). That is above nothing for every ω (J2). In general: a state with the Reeh–Schlieder property
   is entangled between any two causally separated regions. ∎ (READ; on a fixed, smooth background)
4. **Not every state.** Let K be the correlations between the two regions, K = Σ λ f gᵀ. Add Σ λ (f, −g)(f, −g)ᵀ to the
   correlations of positions, and the same for momenta. What is added is never below nothing, so the result is still a
   state, and nothing of K is left. For such a state that is no sharing at all (J4). ∎ So step 3 can't be carried to
   every state, and the named step is needed.

## 7. Sources

- READ by me, on the exact point: Verch and Werner (quant-ph/0403089), Thm 8.2 and page 23; Sanders (2304.03120), the
  abstract, the introduction and Thm 3.4; Agullo and others (2302.13742), the introduction.
- AGENT read: Hollands and Sanders (1702.04924), Cor. 1 and Thm 2 (c); Bros, Epstein and Moschella (hep-th/0111255),
  Lemma 4.1, for empty anti-de Sitter space; Strohmaier (math-ph/0002054), Thm 4.8; Clifton and Halvorson
  (quant-ph/0001107); on gravity itself, Raju (2110.05470) and Giddings (2112.03207).
- The record: `b7_geometry.py` (442), `rederive.py` X4 (465), `STILL-685.md`, `CONDITIONS-686.md`.
