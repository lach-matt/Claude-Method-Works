# Item 731: what is in print on sound, light and two places at once

*[Item 1033, which light is meant here. Its sums use: light on its way (made by charges that are pushed or step down,
by opposites that end each other, and by heat). Elsewhere the word means light's pace or a ray or a cone at light's
pace. (`LIGHTKINDS-1033.md`)]*

*[Item 908: the bulk is all motion at once and never at rest. Where this page says rest state, or quiet of the bulk,
it means the lowest state: the least motion, and never none.]*

M, 731: "If light cannot touch two positions at the same time in a superposition, can sound?"

Script: `lemmas/lit_731.py` (34 checks, 6 mutants killed, under a second). Labels: READ (whole / pages / extract), with
the page of the PDF; computed (by the script); deduced (my step, not in a paper); record (already in docket 68). Papers
were read through a reader that returns the pages of the PDF. arXiv itself is blocked here.

## In short

- **The premise needs one repair.** Light can be in two places at once. One photon in two arms is standard, and it is
  how two resonators 20 cm apart were made to share (READ). What stops light in 730 is the horizon, not superposition.
- **Sound can too.** One phonon has been split into two channels (READ). Two ions that never touch share through one
  vibration, even a warm one, and the vibration drops out at the end (READ).
- **Sound is never faster than light.** Causality gives c_s <= c (READ). In ordinary matter the ceiling is 36.1 km/s,
  which is c/8300 (READ, computed). So sound can't reach where light can't.
- **In every experiment the vibrating thing spans both places.** One trap. One 2 mm chip. Nothing in print has a
  medium across a horizon. And a medium has rest mass, which does not cross here (rulings 386, 491, 680).
- **Bulk shortcuts are real in print but small, and they obey the bulk's own light cone** (READ).
- **One thing does span a horizon in print: a mode.** The modes that are natural to the whole space have support on
  both sides (READ). That is the pair structure 704 and 730 already have. It is not a carrier.

## 1. What goes against "yes", first

| # | Against | Where | Label |
|---|---|---|---|
| 1 | Light is not barred from two places. So "light can't, can sound?" starts from a wrong step. | 1710.11147 p3, eq. (2) | READ |
| 2 | "Causality implies an absolute bound v_s <= 1" (units of c). Sound stays inside the light cone. | 1408.5116 p1 | READ |
| 3 | In matter made of atoms the upper bound is "v_u = alpha (m_e/2m_p)^(1/2) c ~ 36,100 m/s". | 2004.04818 p3, eq. (9) | READ, computed |
| 4 | Through a chain with local links there is "a finite speed at which correlations and entanglement can be distributed". | quant-ph/0603121 p1 | READ |
| 5 | The shared mode in a trap is the ions' own joint motion. The ions sit in one trap. The medium touches both. | quant-ph/9810039 p1 | READ |
| 6 | The travelling phonon needs the chip: a "2 mm-long acoustic quantum communication channel". | 1903.05672 p1 | READ |
| 7 | A sound horizon holds only sound. Light passes it. The reverse case is not in print that I found. | `wavecorridor.py` | record |
| 8 | Shortcut through the bulk: "True causality should be defined by the null geodesics in M" (M is the bulk). | gr-qc/0007070 p5 | READ |
| 9 | On a brane that does not expand, or expands at a fixed rate, "the photon horizon and the bulk gravitational horizon would be exactly identical". | gr-qc/0103070 p5 | READ, computed |
| 10 | Ripples on a hole's face fall in: "waves are only absorbed by the black branes but not emitted from there". | hep-th/0205052 p7 | READ |
| 11 | A mode on both sides of a horizon can't be rung from one side to be heard on the other. | from 2 and 4 | deduced |

Row 11 is mine. No source I read says it in those words for a horizon. The Lieb-Robinson paper says it for a chain:
"the amount of information that can be send outside the lightcone is exponentially small" (p2).

## 2. What was read

| Topic | Paper | How much | What it gives |
|---|---|---|---|
| A | Sorensen, Molmer, quant-ph/9810039 | whole (5 pages) | gate through a shared vibration; works warm; motion drops out |
| A | Molmer, Sorensen, quant-ph/9810040 | whole (4 pages) | many ions at once through one mode, "hot" |
| A | Cirac, Zoller 1995 | not reached | only as described in 9810039 p1 |
| A | 2611.31534 (23 Nov 2026) | pages 1-3, 5, 13, 14, 19 | newest warm gate: n = 50(5), fidelity 100.0 +0.0 -0.4 % |
| B | Bienfait et al, 1903.05672 | pages 1-6, 8, 10-12 | travelling phonon entangles two qubits 2 mm apart |
| B | Qiao et al, 2302.07791 | pages 1-4, 8, 9, 12, 14 | one phonon in two channels; two-phonon interference |
| B | newest 2026 phonon link | not found | two searches gave proposals and devices, no new experiment |
| C | Riedinger et al, 1710.11147 | pages 1-5, 11, 13 | one phonon shared by two resonators 20 cm apart, put there by light |
| D | Bedaque, Steiner, 1408.5116 | whole (5 pages) | c_s <= c from causality; c/sqrt3 for scale-free matter |
| D | Bravyi, Hastings, Verstraete, quant-ph/0603121 | whole (5 pages) | Lieb-Robinson: sharing through a chain has a top speed |
| D | Trachenko et al, 2004.04818 | pages 1-6 | fastest sound in matter, 36.1 km/s |
| E | Chung, Freese, hep-ph/9910235 | whole (9 pages) | signals through an extra dimension beat light on the brane |
| E | Ishihara, gr-qc/0007070 | whole (12 pages) | the same for gravity; the bulk's cone is the true one |
| E | Caldwell, Langlois, gr-qc/0103070 | whole (12 pages) | by how much: tiny now, at most 10^3 to 10^4 early |
| E | Policastro, Son, Starinets, hep-th/0205052 | whole (19 pages) | horizon ripples that diffuse; infall condition |
| E | same authors, hep-th/0210220 | whole (18 pages) | horizon ripples that are sound, speed c/sqrt3 |
| F | Crispino, Higuchi, Matsas, 0710.5373 | pages 1, 2, 6-12 | one mode with support on both sides of a horizon |

The first id given to me for Bienfait, 1903.06193, is another paper (phonon band gaps for qubits). The right one is
1903.05672. The second Policastro paper is where the sound is. The first has only the modes that diffuse.

## 3. A. Two ions that never touch, one vibration

- **The vibration is the go-between.** "The ion trap method uses collective spatial vibrations for communication
  between ions, and it requires that the system is restricted to the joint motional ground state of the ions"
  (9810039 p1, on Cirac and Zoller). READ.
- **It need not be cold.** The scheme is "insensitive to the vibrational state". The inner state "may be observed with
  ions in any superposition or mixture of vibrational states" (9810039 p1, p2). READ.
- **Why.** Two paths interfere. One carries a factor n + 1 and the other n, with opposite signs, so "the n dependence
  disappears" (p2). computed: the sum is 1 for every n from 0 to 59.
- **The motion drops out.** The vibration levels "only enter virtually": "we never transfer population to states with
  different vibrational excitation" (p1). The inner state ends "not entangled with the vibrational motion" (p2). READ.
- **Even while the motion is being kicked.** "The gate is almost unaffected even though the duration of the gate is
  much longer than the coherence time of the channel used to communicate between the qubits" (p3). READ.
- **Their numbers hold together.** 200 kHz, coupling 0.1, detuning 0.9: 5 ms from gg to ee (p3). computed: 5.0 ms.
- **Many at once.** With N ions on one mode the same light gives the state of all-down plus all-up. The inner state
  "evolves in a manner independent of the external state, which may be in a mixed (e.g., thermal) state" (9810040 p2).
  READ. Their time, "nu t ~ 1500" (p3): computed 1492.
- **Newest (November 2026).** Two ytterbium ions, cooled only as far as laser cooling goes, "n = 50(5)", which is 2.5
  times that limit and 1.2 mK. Bell state at "100.0 +0.0 -0.4 %" (2611.31534 p1, p2, p13). READ, computed. "At the
  detuning at which its loops close, the gate does not depend on the occupation of the mode" (p13). READ.
- **Not read:** a 2025 or 2026 record for the longest chain on one mode. The searches gave none I could confirm.

**What this is, in 730's words:** a middle that nobody watches and that loses nothing, with a way across. It is the
third line of 730's table. The way across is the trap.

## 4. B. Sound that travels

- **Bienfait et al (2019).** Two qubits on one chip, joined by a sound channel on the surface. "Using a 2 mm-long
  acoustic quantum communication channel, equivalent to a 500 ns delay line" they get "quantum state transfer between
  two qubits with a 67% efficiency" and "an entangled Bell pair with a fidelity of F_B = 84 +- 1%" (p1). READ.
- **Speed.** 4.034(2) km/s in the free part; mirrors 2029.6 um apart (p6, table S1). computed: 0.50 us one way, and
  74,300 times slower than light. They say the light equivalent would be a cable of "~ 100 m" (p2).
- **How it was done.** Half a phonon is let go and caught: "share half of an itinerant phonon" (p4). The loss is the
  channel's: e^(-508/1200) = 0.65 (p3, p10). computed.
- **Qiao et al (2023).** A beam splitter for sound "deterministically converts a single incident phonon to a
  superposition output state, with one phonon in either of the two output channels" (p1). The two qubits that catch
  it share at "F = 0.816 +- 0.004" (p2). READ. **This is one quantum of sound in two places at once.**
- **Size.** "a single phonon represents the collective motion of a large number (~ 10^15) of atoms" (p1). READ.
- **Two phonons meet.** Visibility "0.910 +- 0.013" (p1). computed from their 0.61 splitter: 0.908; from their two
  measured rates: 0.910.
- **Newest 2026 result:** not found. I report that, and no number.

## 5. C. One quantum in two places: light does it as well

Riedinger et al (2018): two silicon beams on two chips "separated by 20 centimetres". "The entangled quantum state is
distributed by an optical field" (p1). A click that can't say which beam it came from leaves

    |Psi> = ( |1>_A |0>_B  +-  e^(i theta) |0>_A |1>_B ) / sqrt 2        (p3, eq. 1)

One phonon, in beam A and in beam B. Reading it out gives the same form for **one photon in two arms**
(p3, eq. 2). "The mechanical systems do not interact directly at any point" (p5). READ.

computed from their raw counts (p11): the witness is 0.63, below the bound of 1; they give 0.612 by their own
estimate. The record already has this experiment's kind at 704 (f).

**So:** superposition is no limit on light. In 730 the limit was a horizon: light that leaves here never arrives
there. That limit binds sound more tightly than light (section 6).

## 6. D. Limits on sound

- **From causality.** "Causality implies an absolute bound v_s <= 1 and thermodynamic stability guarantees that
  v_s^2 > 0" (1408.5116 p1; c = 1). READ. This is a statement in a paper's introduction, not a proof there.
- **Scale-free matter.** "the vanishing of the trace of the momentum-energy tensor ... implies that the energy density
  and the pressure p are related by e = 3p and, consequently, that v_s^2 = 1/3" (p1). READ.
- **Atoms.** 36,100 m/s, "about twice as large as v in diamond" (2004.04818 p3). READ. computed: 36,100; c/8300.
- **Sharing through a chain.** "there is a finite speed at which correlations and entanglement can be distributed".
  With no outside channel, "the time it takes to distribute entanglement between two nodes in a spin-network scales
  as the distance between the nodes" (quant-ph/0603121 p1). READ. The speed is "related to some speed of sound" (p4).
- **Their own caveat.** With plain word sent outside the chain one can do it "in a single unit of time by making use
  of the concept of quantum teleportation" (p1). That is 730's first line: someone learns the middle's answer.

## 7. E. Where sound and light part ways

**Sound horizons.** The record has it (`wavecorridor.py`, 704 (a)): a sound horizon holds sound and not light. I
found nothing in print that holds light and passes sound. By section 6 there can't be (deduced).

**Shortcuts through the bulk.**

- Chung and Freese: "A signal traveling along an extra-dimensional null geodesic may leave our three-brane ... and
  subsequently return to a different place on our three-brane in a shorter time than the time a signal confined to our
  three-brane would take" (hep-ph/9910235 p1). READ. Their working case needs a second brane and k L ~ ln 10^5 (p4).
- It is "apparent causality violation": the far point "will still be within the 5-dimensional light-cone" (p8). READ.
- Ishihara: with matter on the brane, the brane is "concave towards M in the null direction", so a bulk ray arrives
  first. "The causality in the view point of Sigma is apparently violated. True causality should be defined by the
  null geodesics in M" (gr-qc/0007070 p5). READ. For an empty brane there is no shortcut: "any null geodesic in Sigma
  is also a null geodesic in M" (p4).
- Caldwell and Langlois give the size (gr-qc/0103070 p5, eq. 19; p6, eqs. 22, 25). READ:

| Case | Reach of gravity over reach of light | Label |
|---|---|---|
| brane at rest, or expanding at a fixed rate | exactly 1 | READ; computed from eq. 19 |
| today, bulk radius l up to 1 mm | 1 + (1/10)(l H0)^2 (1+z)^(5/2), with l H0 below 10^-29 | READ; computed 7.6 x 10^-30 |
| earliest times the model allows | about 10^3; 10^4 at the loosest | READ; computed 590 and 5,900 |

- Their verdict: "although light is supplanted by the graviton in determining the causal structure of the brane-world,
  the effect in a realistic scenario is small" (p2). And: "there is no shortcut for compact, flat extra dimensions"
  (p8). READ.

**Read against this record (deduced):** these are gravity's waves, on straight null paths of the bulk. They don't
break the bulk's cone. A horizon of the bulk stops them as it stops light. So they don't join us to a position that
keeps its own gravity. They do show that "what light on our plane can't reach" and "what nothing can reach" differ.

**Ripples on a hole's face are sound.** For the hole with a flat face in a bulk of five dimensions:
"the correlation functions exhibit a pole corresponding to the propagation of the sound wave ... with the correct
value for the speed of sound, v_s = 1/sqrt3" (hep-th/0210220 p12). READ. "In this paper we have demonstrated how
sound waves emerge from gravity" (p14). Damping: omega = q/sqrt3 - i q^2/(6 pi T) (p12, eq. 3.23); computed: it is
(2/3)/(4 pi T). These ripples run along the face. Across it they only go in (table 1, row 10).

## 8. F. One mode on both sides of a horizon

Crispino, Higuchi and Matsas (0710.5373), for the horizon of an accelerated observer in flat space:

    G_w(V) = theta(V) g_w(v) + theta(-V) e^(-pi w/a) g*_w(v-bar)         (p8, eq. 2.61)

Each piece lives in one wedge. The sum is one mode of the whole space: "these functions are purely
positive-frequency solutions in Minkowski spacetime" (p8). Such modes "form a complete set of solutions ... not only
in the left and right Rindler wedges but also in the whole of Minkowski spacetime" (p12). READ.

The quiet state of the whole space, written by wedges, is the paired state (p9, eq. 2.76): equal counts on the two
sides, weights e^(-pi n w/a). "The correlation between the right and left Rindler wedges in the usual Minkowski vacuum
state plays an important role" (p7). READ. computed: the weights sum to 1 and the mean count is 1/(e^(2 pi w/a) - 1).

**So yes, in print one vibration mode spans both sides of a horizon.** It is the field's own mode, of any field,
light included. It is what 704 (a) and 730 section 3 call the pairs. It gives sharing that is there already. It does
not let either side add to it (deduced, table 1 row 11).

## 9. What stays open

- No source read here treats a horizon between two universes. Section 8 is for flat space and an accelerated observer.
- "c_s <= c from causality" is quoted from an introduction. I did not reach a paper that proves it.
- Cirac and Zoller 1995 and the original Lieb and Robinson 1972 were not reached. Both are quoted second hand.
- No 2025 or 2026 record for travelling phonons or for the longest ion chain was confirmed.
- Whether the bulk here has anything that plays the part of a medium on both sides is not a question for a search.
