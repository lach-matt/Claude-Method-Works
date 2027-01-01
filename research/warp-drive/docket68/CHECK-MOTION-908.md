# CHECK-MOTION-908: the second reader on results in a bulk that is all motion (item 908)

*[Item 1033, which light is meant here. Its sums use: the bulk's own unrest (needs no maker, if the bulk is there; no
light to see by); the hole's glow (made at the hole's edge by known law, never seen for a hole; 2 to 7 parts in 100 of
it are light); anything that moves as light does, of whatever kind (so no maker has to be named). The page is about the
bulk's own motion; light comes in only by 685. (`LIGHTKINDS-1033.md`)]*

*[Second reader, 2026-12-29.]* Script: `lemmas/check_motion_908.py` (own code, the sums written before I opened theirs;
k1 to k16; 16 broken copies, all caught; 2 s each; `--words` tries section 7). `lemmas/Motion908.lean` (Lean 4.33, core
only, 0.5 s, no gaps; 2 broken copies refused). Theirs runs: 19 of 19, 19 broken copies caught. No search. 441, 459, 746
hold. Pairs: 0.667 nm (an example, no end, 898); 10.607 µm. **P**: `MOTION-908.md`. **Words** as there; *shared*:
entangled, what a README needs (row I1); *in common*: that and all that mere chance would give as well.

**Verdict.** *P stands in its main lines, and every amount comes out again.* Three things have to change. **(1) It isn't
"superposition" alone that joins, but a superposition with a push that leads it on: motion.** Without push it does just
what chance does (exact). *That is better for M, not worse.* **(2) The N under a patch is what is in common, and less
than half of it is shared.** **(3) WRITE's row doesn't say something that can't be.** Smaller: 0.6 mm is 3.7; "a round"
is "a radian"; five rows on null energy were missed; one of the ten moves, the clock's, does add once anything stirs.
## 0. What goes against it, first
1. **By P's own measure chance joins as well** (computed, k1). In its small model a shape unsure by mere chance shares 0,
   but leaves *more* in common, 0.005 to 0.05 bits, than the least motion, 0.001 to 0.015. *So "N in common" doesn't show
   that two places are joined. It takes the shared part:* at most 0.0042 of the 0.0095 bits a gap³ (computed, k6).
2. **A superposition can join nothing** (exact, Lean `no_push_is_chance`; k2): see 1.
3. **"It joins places with one another" is too wide** (computed, k4). In a row of springs neighbours share; the next but
   one shares nothing, at every tie tried, with up to 0.4 bits in common. *Two hole-wide places 1 m apart share as good
   as nothing.*
4. **"The clock" is a move too** (computed, k5). It adds nothing to the least motion. But stir one spot between two
   places, and the clock's move alone takes them from 0 to 0.1 bits. *P's "exact" (q04) is for moves that carry each
   place by itself.*
5. **The hole is the exception to "makes none"** (READ, `CHECK-EDGE-850.md`, 1; P says it, but not in its answer): there
   the least motion is pulled apart at the face for as long as the hole lasts. That is its glow, 1.41 N in the shortest
   write.
## 1. The three ways to be a shape
| the shape's number is | the two share | how sure |
|---|---|---|
| held fixed | 0 | exact, any two things (Lean `held_is_product`) |
| unsure by chance | 0; *in common above nought* | exact, any two things |
| **a superposition without push** | **0, the same table as by chance** | exact, any two things, for all time (Lean) |
| a superposition with a push, least motion | **above nought, always,** for two springs on *one* number | theorem, by hand |
| the same, many numbers between the two | above nought or nought | computed, k4 |
- **The proof of the third row.** If nothing leads the number on, each of its values goes its own way: c(x) a(x) b(x).
  Leave the number out, and what is left is the sum of |c|² × (a state of the one) × (a state of the other): chance.
- **The proof of the fourth,** by hand here (k3; not searched whether it is in print; last step in Lean,
  `one_number_always_joins`). Let S be the root of the springs' law K, numbers 1, 2 for the two and 3 for the shape. K₁₂
  = 0 gives S₁₂ = −S₁₃S₂₃/(S₁₁ + S₂₂). Unshared would ask (1/S₃₃ + 2/(S₁₁ + S₂₂))² ≤ 1/S₃₃², and that never is. *Any two
  paces, any two ties; 4,000 cases tried.*
- **What is assumed.** That gravity answers bodies (902, owed); springs, pure tie to one number, nothing else touching
  them.
- **"The very word on which it hangs": half fair.** Superposition is needed, and so is motion. *M's two words do it
  together:* "never at rest because it is a superposition". A superposition that nothing leads on would be no better than
  chance.
## 2. "Has the sharing and makes none"; "no move adds"
- **Has and makes none:** exact, for any lowest state: it doesn't change, so nothing in it does.
- **No move adds:** exact for shifts and turns that take both places along, in any state. For the clock only in the least
  motion (0.4). *So 902's sentence was right for a bulk in its least motion, and P's "stays so in a bulk that moves"
  isn't.*
- **Where the bulk isn't in its least motion:** by the hole it makes sharing between inside and outside (0.5). In our
  sky's own stir it adds next to nothing: P's ceilings hold (k10).
## 3. The amounts, by my own code
| P has | I get | |
|---|---|---|
| 0.0096 bits × sky ÷ gap³ | **0.0095** (k6) | *of it shared: 0.0042 at most* |
| N under 0.14; 3.5 µm at 1.2 r | **the same, in common** | *N shared: 0.18; 4.6 µm at the least* |
| two skies, a m³: 9e48; 6e44 bits | **the same** | |
| two places 1 m apart: 2e-69; 8e-64 | **the same,** for a field of our sky | *the bulk's own field: 1e-84 at both ends (estimate, k8)* |
| 1/120; 1/1536 "each round" | **right each radian** (exact, k9) | *a round takes 6.3 times that: 1/19; 1/244* |
| 4e-7 pairs a m³ and s; 6e34 s for N | **the same** (k10) | |
| the hole 5e-15; its square 1 part in N | **5.5e-15; 0.76 in N** (k7) | *the table's "1 part in N squared" is a slip* |
| a wall's reach: 0.0005 to 0.004 a kind | **the same by the ruler a** | *by the bulk's own bend a/√3: 0.002 to 0.02* |
| waves under 0.6 mm; 0.03 mm | **3.7 mm; 0.19 mm long** (k7) | *P's is the wave over 2π; its point gets stronger* |
| 33 clocks; ln N = 65; 2.9 bits; 0.13 mm | **the same** (k14) | |
| a gap's least motion shifts what is shared by 3 to 5 e | **by 6 e² on the mean** (k13) | *3 to 5 e is a real swing's (row P15)* |
- **With `BREAK-909.md`** (0.07; 0.008 a kind) **there is no clash in kind.** It takes the ruler a/√3, 5.2 times as much,
  and one step of lengths where P takes all longer ones. *Both say: percents. Either page should name its ruler.*
- **One clash to settle:** P's row W3 has "none is ever without motion" for all 28 numbers. BREAK shows that the 28 go by
  marks and can be laid to nought at a spot; only the 20 kinds of wave can't. *BREAK is right:* a slice made of all
  straight ways out of a spot has none there (exact, by hand).
## 4. The sorting
- **All ten of class iii.** P6, P8, P10, P11, P12, P14, P16 and clause (B) are rightly there. **WRITE isn't:** a tool, i
  (5). *RL half:* its own words already say that such a face ends; what falls is only a face held fixed for the sum.
- **Fifteen others by lot** (clause O, P2, P9, P15, P19, S9, W1, W2, W4, W6, W9, W10, FAR, Z1ts, MB): all in the right
  kind. Three need a word: *W2:* "no arrangement has it" is wrong, for one in which nothing moves has it too (READ,
  `STILL-817.md`, 0.5). *P15:* above. *Z1ts:* "exact" by the plain law; the fields' own least motion has a null energy
  there.
- **The 46 rows without a condition, ten by lot** (ENCODE, H3, E1u, Z3b, SOURCEs, B5b, I1, E1xs, B5px, Z3a): seven are
  free of it. **Three aren't, and two like them: Z3a, B5a, B5b, B5pu, B5px** rest on 320, "null energy at every point".
  That is a square for plain matter only. Take the least motion off, and a wave in "none and two" lies at −0.45 of it at
  a spot (exact, k12). (B5a's own text says "classically".) *What is left is 183, net along a whole ray. So a condition
  "no least motion" was hidden there.* No status moves by me.
## 5. The register's words
- **WRITE: "2e38 s" is right for one ℓ only** (k11). It is the large end at 20 ℓ with ℓ = 0.667 nm. By 898 ℓ has no lower
  end: under 9e-17 m such a write fits our sky's age, and a body's own, if its hole is a large one, takes 0.14 s. *Nor
  does growth undo the row:* with dark energy alone nothing changes round the hole, out to our sky's horizon; the growing
  sky is a standing one in other marks (exact without the hole; with it to 3e-57, deduced). **So the row stands; only
  "static bulk" goes (908).**
- **Better words for WRITE, WRITEs:** a bulk has no size to keep. *"The hole keeps its size, and the bulk next to it its
  shape, through the whole write at the large end."* True, in the mean.
- **B4a:** "no bulk ... joins two" would deny section 2. 685 speaks of light, and has conditions; new words in 7.
- **Clause O, O1bs, B7, M1:** true as proposed. **862, "At rest they are nought".** P has "On the average they are
  nought": not so where something crosses. *The plainest I find, with M's last sentence left as it is:*
> *"Between our four directions and the outside four, gravity has sixteen parts. None is ever quite nought: where nothing
> crosses, each only trembles about it. What switches one on is what crosses there: energy, or a push."*
- It is 673 ("never be 0, only near zero") and 908 in one. *It holds if gravity is quantum; by the plain law they are
  nought.*
## 6. The sentence for a map
- *As it stands:* "never without motion" leaves out the "if"; "places" is too wide (0.3). **Proposed:** *"If gravity is
  quantum, as every field is that we have tested, the bulk is never without motion. Held fixed, fields and all, it would
  join nothing. In its least motion, a superposition, it joins places that lie close together. That is there already."*
## 7. Words to change (each old one stands once; `--words`). Then a new row for the table: its last row
| **In `MOTION-908.md`:** | «No second reader yet.» → «Second reader: `CHECK-MOTION-908.md`; its corrections are worked in and marked Q2.» · «60 rows, 53 of the 99 register rows in them (in the other 46 I found» → «61 rows, 58 of the 99 register rows in them *(five more by Q2)* (in the other 41 I found» · «*In common*: what two places tell of one another; at most half is sharing.» → «*In common*: what two places tell of one another; at most half is sharing, *and mere chance makes some too (Q2)*.» · «One that is a superposition does, by its least motion» → «A superposition with a push that leads it on does, by its least motion» · «*So M's "because it is a superposition" is the very word on which it hangs.*» → «*So it hangs on two words of M's together, "superposition" and "never at rest": a superposition without push joins no more than chance does (exact, Lean, Q2).*» · «motion adds next to nothing. **Between our plane and n's,» → «motion adds next to nothing, but at a hole (2). **Between our plane and n's,» · «patch of 0.14; 3.5 µm.** Most other» → «patch of 0.14; 3.5 µm; at most 0.45 N of it is sharing (Q2).** Most other» · «3. **902's sentence was right about moves, and stays so in a bulk that moves** (exact, q04): what keeps a shape acts on» → «3. **902's sentence was right about moves that take both places along, in a bulk that moves too** (exact, q04). *The clock's move adds nothing while the least motion is all there is; where something stirs, it alone makes fixed places share (computed, Q2).* The others act on» · «it told of no lack, for the two places share already.» → «it told of no lack, for places close together share already *(far ones as good as nothing, Q2)*.» · «5. **One register row can't be so as worded: WRITE** (section 4).» → «5. **One register row has to lose the words "static bulk": WRITE** (section 4). *That it "can't be" falls (Q2).*» · «bulk. An n that keeps a gravity of its own doesn't (684).» → «bulk, for the sums here. An n that keeps a gravity of its own doesn't (684); *there the least motion shares over the face between (701), not worked here (Q2).*» |
| **In `MOTION-908.md`:** | «- **In waves under 0.6 mm the least motion is the larger** (0.03 mm if all that moves counts),» → «- **In waves under 3.7 mm long the least motion is the larger** (0.19 mm if all that moves counts; *the 0.6 and 0.03 of before were a wave over 2π, Q2*),» · «So half of 701's premise is» → «So a part of 701's premise, at our plane, is» · «**0.0005 to 0.004 a kind; 0.07 to 0.5 in all** (estimate)» → «**0.0005 to 0.004 a kind; 0.07 to 0.5 in all** (estimate; *at the bulk's own bend, a/√3, 5.2 times as much, the ruler of `BREAK-909.md`, Q2*)» · «¦ unsure by chance, as widely as in its least motion ¦ 0 ¦» → «¦ unsure by chance, as widely as in its least motion; *or a superposition without push (exact, Q2)* ¦ 0; *in common 0.005 to 0.05 bits* ¦» · «¦ **in its least motion, a superposition** ¦ **0.0013 to 0.017 bits, for ever the same** ¦» → «¦ **in its least motion, a superposition with a push** ¦ **0.0013 to 0.017 bits, for ever the same;** *above nought for any two springs on one number (theorem, Q2)* ¦» · «*That gravity answers bodies so is 902's step, and owed.*» → «*That gravity answers bodies so is 902's step, and owed. With many numbers of a field between two places it can be nought: in a row of springs the next but one shares nothing (computed, Q2).*» · «¦ between ¦ the least motion has ¦» → «¦ between ¦ the least motion has in common ¦» · «2e-69; 8e-64 bits (field of one number)» → «2e-69; 8e-64 bits (field of one number, of our sky; *the bulk's own 1e-84, estimate; shared: as good as nothing, Q2*)» · «¦ **the same, under 0.14; 3.5 µm** ¦ **N** ¦» → «¦ **the same, under 0.14; 3.5 µm** ¦ **N;** *shared at most 0.45 N; N shared asks 0.18; 4.6 µm or more (Q2)* ¦» · «each round of a swing puts» → «each radian of a swing *(a round is 6.3 of them, Q2)* puts» · «**i. a tool:** stands ¦ 32 ¦» → «**i. a tool:** stands ¦ 33 ¦» · «904; 48 register rows ¦» → «904; 49 register rows, *WRITE with them (Q2)* ¦» · «¦ WRITE's words; RL's face held fixed;» → «¦ *null energy "at every point" (Z3a, B5a, B5b, B5pu, B5px; Q2);* RL's face held fixed;» |
| **In `MOTION-908.md`:** | «"the hole and the bulk next to it keep their size through the whole write at the large end"» → «"the hole keeps its size, and the bulk next to it its shape, through the whole write at the large end"» · «the shortest such write takes 2e38 s, 3e20 e-folds of our sky: plane and bulk far out don't stay as they are so long. Next to the hole growth counts 3e-57 (q09)» → «"static bulk" goes by 908. *The row stands (Q2):* the 2e38 s are for ℓ = 0.667 nm, an example and no end (898); under 9e-17 m such a write fits our sky's age. With dark energy alone nothing changes round the hole, out to our sky's horizon; growth counts 3e-57 there (q09)» · «"the hole and the bulk next to it keep their size …"» → «"the hole keeps its size, and the bulk next to it its shape, through the whole write at the small end"» · «"On the average they are nought, and they swing about that without end."» → «"None is ever quite nought: where nothing crosses, each only trembles about it." *(Q2)*» · «"no bulk, held fixed or moving, joins …"» → «"in no bulk, held fixed or moving, does light get from one to another that each keep their own gravity, where null energy is kept and no sky falls back"» · «move of the bulk adds to what two places share. They share already, by the bulk's least motion. What adds is gravity» → «move of the bulk that takes both places along adds to what they share. Close places share already, by the bulk's least motion. What adds is a wave that runs between them, gravity» · «*"The bulk is never without motion. Held fixed, fields and all,» → «*"If gravity is quantum, as every field is that we have tested, the bulk is never without motion. Held fixed, fields and all,» · «it would join nothing; as a superposition it joins places with one another. That is there already."*» → «it would join nothing. In its least motion, a superposition, it joins places that lie close together. That is there already."*» · «Your reason, the superposition, is just what counts. A bulk held» → «Your two words count together: superposition, and motion. A bulk held» · «A superposition joins places by its least» → «A superposition in motion joins close places by its least» · «patch narrower than a hair has as much in common as a README holds.» → «patch narrower than a hair has as much in common as a README holds, and less than half of it is sharing.» · «stand. One row's words must change,» → «stand. One row's words should change,» |
| **In `MOTION-908.tsv`:** | «Against it: no move by itself adds to what two places share. By the bulk's least motion they share already.» → «Against it: no move that takes both places along adds to what they share. Close places share already, by the bulk's least motion.» · «what keeps the shape acts on each place by itself. As an objection it falls:» → «shifts and turns act on each place by itself; the clock's move adds nothing to the least motion, but does where something stirs (Q2). As an objection it falls:» · «N bits already under a patch 0.14; 3.5 um wide» → «N bits in common, at most 0.45 N of it shared (Q2), under a patch 0.14; 3.5 um wide» · «A move of the bulk never adds to what two places share. They share already, by the bulk's least motion. What adds is gravity that changes, or a pull» → «A move of the bulk that takes both places along never adds to what they share. Close places share already, by the bulk's least motion. What adds is a wave that runs between them, gravity that changes, or a pull» · «of its weight a swing» → «of its weight a radian of the swing» · «one in its least motion that both touch joins the two» → «one in its least motion that both touch joins the two, by its push: a superposition without push joins no more than chance (Q2)» · «in waves shorter than 0.6 mm our bulk» → «in waves shorter than 3.7 mm our bulk» · «0.6 mm; 0.03 mm if all that moves in our sky is counted» → «3.7 mm; 0.19 mm if all that moves in our sky is counted» · «what is theorized is the state shared with n	0.6 mm» → «what is theorized is the state shared with n	3.7 mm» · «no arrangement has it» → «no arrangement in which anything moves has it (one in which nothing moves has it too, Q2)» · «so none is ever without motion» → «so none is ever sure in both; the twenty kinds of wave are never without motion (Q2)» · «its own least motion changes what the two sides share by 3 to 5 times its size» → «a real swing e changes what the two sides have in common by 3 to 5 e, its own least motion by some 6 e squared on the mean (Q2)» · «WARPTHEOREM.md:6442	iii+i	As worded it can't be: at the large end even the shortest write outlasts our sky's doubling, so plane and bulk far out don't stay as they are so long. The hole and the bulk next to it do» → «WARPTHEOREM.md:6442	i	stands; only 'static bulk' goes, by 908 (Q2). The long write is for ell = 0.667 nm, an example and no end (898); under 9e-17 m it fits our sky's age. With dark energy alone nothing changes round the hole, out to our sky's horizon» · «the write 2e38 s or more, 3e20 e-folds of our sky; next to» → «the write 2e38 s at 0.667 nm, 0.14 s for a body whose hole is a large one; next to» · «WRITE the hole and the bulk next to it keep their size through the whole write at the large end» → «WRITE the hole keeps its size, and the bulk next to it its shape, through the whole write at the large end» · «WRITEs the hole and the bulk next to it keep their size through the whole write at the small end» → «WRITEs the hole keeps its size, and the bulk next to it its shape, through the whole write at the small end» · «1 part in N squared;» → «its square 1 part in N;» · «no bulk, held fixed or moving, joins two that each keep their own gravity» → «in no bulk, held fixed or moving, does light get from one to another that each keep their own gravity, where null energy is kept and no sky falls back» · «the first half is exact in any empty bulk, moving ones too;» → «the first half is exact by the plain law in any empty bulk, moving ones too; the fields' least motion has a null energy of its own (Q2);» · «On the average they are nought, and they swing about that without end.» → «None is ever quite nought: where nothing crosses, each only trembles about it.» |

**For M, in plain words.** The page holds, and its numbers came out again. Your sentence stands on two words together:
superposition, and motion. A superposition that nothing leads on joins no more than mere chance does. One in motion does
join. Against it: it joins only what lies close together. And of the README's worth that our plane and position n have in
common, less than half is truly shared; the patch has to be a third wider for all of it. One row was wrongly blamed: the
write at the large end can be, only its words "static bulk" have to go. Five rows on null energy hold for plain matter
only; at a single spot the least motion can go below nought. For your sentence on the sixteen parts I'd say: "None is
ever quite nought: where nothing crosses, each only trembles about it." All of this asks that gravity is quantum.
