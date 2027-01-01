# How the two qubits were made to share, and what that says for two universes (item 730)

*[Item 1033, which light is meant here. Its sums use: light in the colour of one step (a charge that steps down in an
atom, a molecule or a core, or a spin that flips). Elsewhere the word means light's pace. Photons that two spins give
off and a source's two beams, both in laboratories. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says rest state, or quiet of the bulk,
it means the lowest state: the least motion, and never none.]*

M, 730: "Yes but I also want to look at how a quantum computer recently entangled two quibits. I think the answers is
there in whatever that quantum computer did"

The question behind it is 729's: what puts the entanglement between us and position n there.

Script: `lemmas/qubit_share.py` (15 checks, 5 mutants that must fail, 2 seconds). The experiments' figures are READ from
the two papers: 2607.12002, page 5, "a state fidelity of F = (1 − ⟨XX⟩ − ⟨YY⟩ − ⟨ZZ⟩)/4 = 0.730(11)"; 2510.07139, page
2, the paired field "relaxes the qubits into a pure stationary state", and page 4, "a growing concurrence of up to C =
0.10 ± 0.01".

*[Since, on a skeptic's reading (`QUBITS-AND-BIRTH-730.md`): "no fourth" is withdrawn, since the record has a fourth
way: taking up what a medium already shares. So is the reading that puts the map before the sharing, which turns your
689 round. And so are the three sentences proposed below; one for QB stands on the main page in their place.]*

**Words used here.** *To share* is to be entangled. *Shared bits* are its amount. *A pair* is two things that share.
*Word* is a plain message, which can't go faster than light. *The middle* is a place that both sides reach. *r* is how
hard the source is driven. *C*, the concurrence, runs from 0 (nothing shared) to 1 (one full bit). *F*, the fidelity, is
how near a state is to the one wanted. *V* is how alike two photons are, from 0 to 1. *N* is the README's 2.5 × 10²⁸
bits. *The quiet bulk* is the bulk in its lowest state.

## In short

- **Both experiments obey one rule: something has to touch both.** Delft used a middle, where what each spin gave off
  met. ISTA used one source that fed both.
- **A middle that loses nothing can't make the two outsides share.** It needs somebody to learn its answer and send
  word. For the README that is 5 × 10²⁸ bits of word. Across a horizon no word comes back. So Delft's way doesn't fit.
- **But such a middle carries.** What goes through it still shares with what stayed. So the bounce would *make* sharing
  between here and there. It needn't be there beforehand. This comes after the opening, so it doesn't answer 729.
- **ISTA's settled state is the record's shared state for one bit, exactly.** And its two qubits were unlike. Only the
  sum of their notes was fixed, which is your 97 and your 687 in a laboratory.
- **The quiet bulk across a horizon isn't such a source.** Two things that sit still there settle into nothing shared.
  They share for a while, by about half a bit, and then it is gone.
- **What does it is a source that keeps sending both halves at the same moment.** That is a thing that changes in time
  and has both sides in its reach: a common beginning. So the lead points at being born together.

## 1. What goes against the result

1. **Neither experiment joins two things that never touch.** In both, something travelled to both, or from both.
   Nothing here shows sharing made across a horizon with nothing crossing it. The rule forbids it (exact).
2. **The lead answers a narrower question than you asked.** It says what kind of thing can put the sharing there. It
   doesn't say that such a thing was there for us and position n.
3. **A shared state used as a map needs word.** 687's J7 says a full shared state and a one-to-one map are the same
   list. As tools they aren't equal (exact, section 4). Your 689 stands as yours. It isn't derived here.
4. **What the bounce makes by carrying comes too late for 729.** It is there after the opening, not before.
5. **My guess on the quiet bulk broke in part** (section 6). The sharing doesn't simply die. It is paired off the
   wrong way round in time, and a store could still collect it.
6. **Section 6 is a model.** Two damped oscillators, weakly held to a plain massless field. Qubits are done to lowest
   order only. Gravity's own waves aren't in it.
7. **ISTA got C = 0.10** (READ). That is at most 0.025 bits a pair, so 40 pairs or more for one bit (computed).
8. **The law used** is the usual one for two two-level things fed by a paired source. It is the paper's own, its (E6),
   with perfect one-way lines (`common_middle.py` M5 starts from that equation and gets the same state).

## 2. The common rule

**Two things that share nothing, acted on one at a time, never come to share, whatever word passes between them**
(exact; in print since the 1990s; the record has it at 99).

Checked on two qubits (Q1, computed). Sixteen rounds: one side asks itself a question, sends the answer, and the other
side acts on it. The test for sharing reads nought throughout. One gate that touches both gives half at once. And if
they share already, a question asked on one side never raises the amount on average.

So there are three ways, and no fourth:

| What touches both | Who did it |
|---|---|
| a middle, where something from each meets | Delft |
| a source, which sends something to each | ISTA |
| a carrier: a pair is made in one place and half is sent | every fibre link; section 4 |

## 3. Delft's way: a middle

**What they did (READ).** Two spins in one diamond chip. Each gives off a photon that shares with its own spin. The two
photons meet halfway. One click early and one late says that the two spins now share. Which detectors clicked says in
which of the ways, and one spin is turned to suit.

Take two pairs, A with a and B with b. The small ones, a and b, go to the middle.

**(a) If nobody learns the answer, nothing happens outside (exact, Q2a).** Whatever the middle does to a and b, the state
of A and B together stays what it was: nothing shared. The reason is one line. To find the state of A and B you sum
over all that a and b could do, and that sum doesn't care what was done to them. I checked it with chance unitaries and
chance lossy acts: the change is 3 × 10⁻¹⁶.

*So a middle that only acts, and loses nothing, can't by itself make the two outsides share.* A bounce is such a middle.

**(b) If the answer is learned, every answer serves (exact, Q2b).** Each of the four answers comes one time in four,
and each leaves A and B fully shared. If the two pairs share only in part, with concurrences C₁ and C₂, the mean after
the meeting is C₁ times C₂ exactly. The shared bits are never more than the weaker pair's.

**(c) The photons have to be alike (computed, Q2c).** If nobody could tell which spin a photon came from, the spins
share fully. With photons alike to V the state has F = (1 + V)/2 and concurrence V, which is 2F − 1.

| | READ | Worked here |
|---|---|---|
| V = 0.86, in a 10 ns window | F at most 0.93 | 0.9300 |
| V = 0.795, raw | | F at most 0.8975 |
| V = 0.948, in a 1 ns window | | F at most 0.974 |
| F = 0.730(11), measured | | concurrence at least 0.46(2) |
| chances 0.23 % and 0.30 %, halved | | 3.45 × 10⁻⁶ a try |
| 1000 tries a second | | one success in 289,855 tries, 290 s, 12.4 an hour |

The half is because only one early and one late click counts. Narrow windows raise V and cut the rate.

**(d) The amounts.** One pair costs 2 bits of word. Without the word the outsides share nothing, by (a). The word goes
at the speed of light at best, from the middle to one side.

- For the README: 5 × 10²⁸ bits of word (computed).
- At the paper's rate, 2 × 10²³ years (estimate, for scale only).

**Does it fit the corridor? No.** The spins needn't be alike, but the photons must, and something from *each* side has
to reach one place, and word has to come back. Position n lies past a horizon (729, exact). No word returns.

## 4. What a middle that loses nothing does do: it carries

**(exact, Q3.)** Let a go through the middle and come out on the far side. Then A, here, shares with a, there. One full
bit, where there was none. Nothing has to be learned and no word is sent. That is making the pair here and sending half
across.

- **How much:** at most one bit for each two-state thing carried (exact; checked 200 times). So at most N for a join
  of N bits, which is your 240.
- **It doesn't contradict (a).** There, both outsides stay out. Here, one of the inner ones changes sides.

**Set beside the record.** A hole's gravity makes pairs at its own face: one wave outside, its partner inside (729,
BOND-729, exact for a plain field). By J6 of 687, what falls in here comes out there. By your 726 we fall and they
rise. So the inner partners go through, and the outer ones stay with us. Then:

> Sharing between here and there would be *made by* the opening. It needn't be there beforehand (deduced).

A rate, for scale: one massless line at a horizon's heat hands out 0.120 shared bits in each time 1/κ, κ being the
horizon's rate (exact for one line). For the README's hole, 8.5 × 10⁻¹⁸ to 2.1 × 10⁻¹⁶ m across, one line gives N bits
in 6 × 10³ to 1.5 × 10⁵ seconds (estimate). That is the hole's own glow, counted as pairs.

**What this leaves needed.**
- **That there is a middle which both touch.** Why does the bounce lead to position n at all, and not back into our own
  universe? Carrying takes the way as given. 687 said the same: "any one-to-one map keeps what falls in".
- **Carrying is touching.** If the bounce carries, the two universes do touch, through it. Nothing with rest mass
  crosses (386, 680), and waves without it do.
- **It comes after.** It can't be what was "shared beforehand" in row I1's named step.

**What it doesn't overturn.** 100 and 140 (everything is entangled, always), 686 (the join is entanglement) and 689
(the entanglement is itself the map) are yours and stand. Carrying shows only that sharing *afterwards* doesn't need
sharing *before*. It says nothing against sharing before.

**Is it consistent with 689? Yes, in one reading, and I should be plain about the other.**

J7 of 687 is exact: a full shared state of N bits and a one-to-one map on N bits are the same list of numbers. But as
things to *use* they aren't equal (exact, Q3):

| You have | You get | At what cost |
|---|---|---|
| the map, used once | the shared state | none. Make N pairs here and send one half of each through |
| the shared state | the map | 2 bits of word a qubit, sent across. Or luck: one chance in 4 each, 4⁻ᴺ in all |
| the shared state, no word | nothing | what arrives is blank, whatever was sent (2 × 10⁻¹⁶ off blank) |

So the map is the stronger of the two. The state follows from it for nothing. The map follows from the state only with
word, and word needs a way across already. And doing anything to one half of a shared state doesn't move the other half
at all (exact; this is J9 again).

- **The reading that fits:** the bounce is the map, and the shared state is that same map seen once it has been used.
  Then "the entanglement is itself the map" holds as J7 has it, and the middle comes first.
- **The reading that doesn't follow from the math:** that sharing alone, with nothing acting on both, takes what falls
  in here to there. Ordinary quantum theory says no. Something has to act on both. In the record that is the bounce.

Which comes first is therefore not a matter of taste: from a map you get the state, and not the other way without
word. I didn't rework 689's table of what arrives. That count is closed.

**How I tried to break it.** (1) Does (a) forbid it? No, as above. (2) Could the amount beat N? No: one bit a carrier.
(3) Is the inner partner free to share with us if the hole already shares all N bits with position n? One thing can't
share fully with two. The new pairs are new waves, so the count isn't broken, but the hole can't then be full of old
shares as well. That is the closed question of what a hole gives out, and I leave it. (4) Does it need rest mass to
cross? No. It held.

## 5. ISTA's way: a common source

**What they did (READ).** One device pumps out microwaves in pairs. One of each pair goes to each of two qubits, 50 cm
apart, that can't see each other. Nobody measures and nobody steers. In 300 ns the qubits settle into a shared state.

**(a) The settled state (exact and computed, Q4a).** Write g for a qubit at rest and e for it raised. With perfect
one-way lines the law has two ways to jump. Each is "this one drops, or that one rises", with weights cosh r and
sinh r. Exactly one state is left alone by both:

  cosh r |g,g⟩ − sinh r |e,e⟩, which is the paper's state with sinh² r pairs (the sign is the pump's phase).

- It is the only settled state, and it is pure (exact at tanh r = 1/2; computed at three r).
- **C = tanh 2r** (exact).
- **It is the doubled heat state of two two-level things:** |g,g⟩ + e^(−x/2) |e,e⟩ with tanh r = e^(−x/2), where x is
  the gap over the heat. Each qubit by itself is simply warm. That is the record's shared state, for one bit (685, 686).
- It settles more slowly the more it shares: the slowest rate goes as 2/(3 cosh 2r) of the line's (computed).
- A line that loses spoils it. At r = 0.6: C = 0.83 with no loss, 0.62 if a tenth is lost, 0.24 if half is.

**(b) The qubits were unlike (READ; exact, Q4b).** Their notes were 6.761 and 10.044 GHz. Only the sum, 16.805, had to
equal the pump's. Two things follow.

- **The state is still under each one's energy counted in its own beat:** H₁/w₁ − H₂/w₂ leaves it alone. That is J2 of
  687 and your 97: "Clock synchronizing doesn't need the relative time to match at both positions".
- **Each has its own heat, in the ratio of the notes:** 0.673 to 1. One x serves both. So "two different geometries
  that mimic each other" (687) is what the experiment did. Nothing about the two had to be alike but the weights.

**For two unlike gravities** the same condition can be stated (exact for a plain field, Q4c5). Two things held at rates
a₁ and a₂, one on each side of a horizon, see a field whose pairing depends on a₁t₁ + a₂t₂ alone: each clock in its own
beat. A wave of note w₁ here pairs with one of w₂ there when w₁/a₁ = w₂/a₂. Strength of gravity, size and ℓ don't
enter. That agrees with 729.

## 6. Is the quiet bulk across a horizon such a source?

The quiet bulk does share across a horizon: paired waves, one on each side, with tanh r = e^(−πw/κ) (701, 729; exact for
a plain field). It looks like ISTA's source. I suspected it wouldn't work like one. That is half right.

**The pairing, exactly (Q4c1).** Take a massless field and two things held still, one on each side, each with its own
clock running forward from the moment the two are level. In four dimensions the field's value at one, at its time t₁,
and at the other, at its time t₂, go together by

  a² / (16 π² cosh²(a(t₁ + t₂)/2)), and to the power (D − 2)/2 in D dimensions (checked for 4, 5 and 8).

It depends on the *sum* of the two times. ISTA's source depends on the *difference*.

- **ISTA:** the sum of the notes is fixed, so both halves leave at one moment. A wave here now has its partner there now.
- **The quiet bulk:** nothing pumps it, so the difference of the notes is fixed, at nought. A wave that reaches us at
  time t after the level moment has a partner that reached them at time t *before* it.

It is first in, last out. The later we look, the longer ago their half went by.

**What two things that forget would get (computed, in a model, Q4c2 and Q4c3).** Two damped oscillators, each
forgetting at rate g:

| | Shared |
|---|---|
| at the level moment | next to nothing (weight 0.006 against a noise of 0.24) |
| at time 1/g after it | the most: 2/e = 0.736 of the pair's weight |
| after 2.4/g | nothing |
| settled, for ever | **nothing** |
| fed both halves at one moment (ISTA's way) | settled, pure, 1.36 bits |

- **At most 0.56 bits, once** (0.60 for a broad line). Longer memory makes it later and not bigger. Above a heat of
  1.18 quanta there is none at all (exact in the model's narrow limit).
- Two qubits switched on once, at lowest order (Q4c4): they share if their windows mirror each other about the level
  moment. Move both windows forward by 8/a and it is gone.

**Where my guess broke.**
- **The sharing between the two whole sides never dies.** Each side's own motion can't change it (exact). It only moves
  out of reach of things that sit still and forget.
- **A store would still collect it.** A thing that took its half early and was then shut off shares with one that takes
  its half late. In the model the amount depends on t₁ + t₂ alone. So it can be done with stores, filled in mirror
  order about one moment that both sides must know. That moment is itself something in common.
- **So the plain answer is: it doesn't happen by itself.** ISTA's qubits needed no timing and no store.

**Set beside the record.** The pair rate over the noise rate is e^(πw/a), which is 1/tanh r (exact). The pairing across
the horizon is the same-side pairing moved by half the heat's period (exact). And "we fall, they rise" (726, J6, J8) has
the same mirror in it. That is a likeness. I haven't derived one from the other.

**What would do it.** A source that keeps making pairs and sends both halves at one moment. Three things mark it:
1. **It changes in time.** ISTA's pump puts in the energy of each pair. A still thing can't. Your 685 has the whole as
   still: then the whole can't be the pump for parts whose clocks both run forward.
2. **Both sides lie in its reach,** each at its own delay, and the delays have to stay fixed.
3. **It fixes a sum,** in one beat (97).

A space that expands does all three: it makes pairs of waves with momenta k and −k at one moment, which then fly apart
(in print; not worked here). So does anything with a beginning that both sides came out of. That is the "born inside
one hole" lead. Whether it gives N bits where a body is, is worked in
`BIRTH-730.md`. It doesn't.

## 7. Which ways fit a README of 2.5 × 10²⁸ bits

| Way | What touches both | Must they be alike? | Every time? |
|---|---|---|---|
| Delft: a middle that is read | what each gives off, and word back | photons yes, spins no | no: 3 in a million |
| a middle that isn't read | the same, without the word | | |
| a carrier: half is sent | what goes through | no. As many states (240) | yes |
| ISTA: a common source | the source's two beams | **no.** Only the sum, in one beat | yes, by itself |
| the quiet bulk across a horizon | one state, made nowhere | no. w₁/a₁ = w₂/a₂ | no: settled, nothing |
| a pull (729) | the field between them | | |

| Way | Bits | Fits the corridor? |
|---|---|---|
| Delft: a middle that is read | 1 a success; 5 × 10²⁸ of word in all | **no.** No word returns across a horizon |
| a middle that isn't read | **0** (exact) | no |
| a carrier: half is sent | 1 a carrier, N at most | **yes, if the bounce carries.** After the opening only |
| ISTA: a common source | under 1 a pair; 40 pairs a bit as got | **yes, if there is one:** born together |
| the quiet bulk across a horizon | 0.56 once; more only with stores | **not by itself** |
| a pull (729) | | no, past a horizon (exact, 729) |

**What the lead answers.**
- *What puts sharing between two things that never meet:* always something that reaches both. Never nothing.
- *Must the two be alike:* no. ISTA's weren't. Your 687 and 97 are what the laboratory found.
- *Is the settled state ours:* yes. It is the doubled heat state, bit for bit.
- *Does it take watching or steering:* not ISTA's way. It settles.

**What it doesn't answer.**
- Whether there was a common source for us and position n. The experiment shows the kind of thing. It can't show that.
- Why the bounce leads to position n.
- How N bits come to be where a body is. ISTA's pairs go where the lines take them.

## Settled

- The rule, and the three ways (exact).
- A middle that isn't read leaves the outsides unshared; one that is read needs 2 bits of word a pair (exact).
- A middle that loses nothing carries, one bit a carrier (exact).
- The map gives the state for nothing; the state gives the map only with word (exact).
- ISTA's settled state: one, pure, C = tanh 2r, the doubled heat state (exact). Unlike things, one beat (exact).
- Across a horizon the pairing goes as 1/cosh^(D−2) of the sum of the times (exact, plain massless field).
- Two forgetting things there settle to nothing; about half a bit in passing (computed, in the model).

## Not settled

- Whether we and position n had a common source.
- What picks position n as the far side of the bounce.
- The same sums for gravity's own waves, and for qubits beyond lowest order.
- Whether a store that collects in mirror order means anything for a hole. I didn't work it.

## What it would change in the register (proposed only)

No status moves. Three sentences, yours to take or leave:

- **For B7 or I1:** "Sharing between two universes needs something that reaches both: a middle, a source or a carrier
  (730). A quiet bulk across a horizon doesn't hand it to things that sit still."
- **For QB:** "A bounce that loses nothing can't make the two outsides share, and does carry: what goes through still
  shares with what stayed (730)."
- **Beside J7:** "The map gives the state at no cost; the state gives the map only with word (730)."

## What broke

- **"The quiet bulk across a horizon can't feed two things at all."** It can, for a while, by half a bit. And a store
  could collect it. What holds is that they don't settle into it.
- **"The sharing dies like 1/cosh²."** The sharing between the whole sides doesn't die. What dies is the part that
  still things can reach.
- **"Map and shared state are the same resource."** They are the same list. They aren't the same tool.
- My first closed form for how fast ISTA's state settles was wrong for strong driving. It gets slower, not faster.
