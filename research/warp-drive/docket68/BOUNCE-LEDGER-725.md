# Everything open, unexplained, assumed or inconsistent about row QB (item 725, ledger)
*[Item 1033, which light is meant here. No sum here relies on light. The README is taken for light; a list of open
points, nothing hangs on it. (`LIGHTKINDS-1033.md`; the README as charge: `CHARGEREADME-1033.md`)]*

A list, not a solution. Nothing here is solved and nothing in the repository was changed. Paths are inside
`research/warp-drive/docket68/`; `L/` is `lemmas/`; `RULINGS` is `M-RULINGS-2026-10-03.md`; `BR` is
`L/BOUNCE-RESEARCH.md`; `BP` is `L/BOUNCE-PROOF.md`. The number after a colon is the line.

Labels: exact, computed, estimate, READ, assumed, deduced. **(new)** marks what I found on the way and no page says yet;
those are mine to be broken. Kinds: **sum**, **proof**, **literature**, **ruling**, **words**.

The script is `lemmas/bounce_numbers.py` (8 checks, 4 mutants, all caught). I also ran 26 of the record's own scripts,
listed in section 5. All their selftests pass.

The ledger is of the record as it stood at item 724. `CROSSING-725.md` appeared in the repository while I wrote. By its
first lines it answers point 9 (what goes in a second later comes out a second later) and reads 106 in another way than
point 18. If it stands, those two come off, points 16, 17 and 24 change with it, and C17 is open again. I haven't
checked it.

## In short

- **25 points are truly open** (section 1). Four of them could take QB or its rows down: the clock (2), what waits inside
  while the README is written (9), the face it leaves by (11), and the README missing from QB's own inside (7).
- **24 points are closed** (section 2), each with the item that closed it.
- **21 things are said in two ways** (section 3). Eight are figures to put right (W4, W8 to W12, W15, W19). Six are real
  clashes (W1, W2, W3, W14, W17, W18). Seven are different quantities under one name, and are fine once named.
- **The largest clash:** rows Z3bs, Z3b and Z3q say that the bounce's negative energy is "net zero along every ray". Row
  Z3bs's own ground, `pair_math` P1, proves that it is below zero on every ray that gets through. On QB's own metric it
  is below zero too (computed, new).
- **I found no verifier's report on QB.** Its three scripts say "not verified" in their headers.

## 1. Truly open

### What QB takes as given (its proof names these)

**1. Untested law.** Quantum mechanics is taken to hold where nothing has been tested. `BP`:17, :206; `FIVE-628.md`:232.
Later item: none; 539 measured how far off a test is. Kind: literature, and nature's. The one thing left to do is to see
whether independent programmes give the same bounce (`FIVE-628.md`:233-235), and that wasn't done. *Would change:* QB's
status and the 17 rows on it.

**2. The clock.** Whether another good clock gives no bounce, or another one, was never run. `FIVE-628.md`:210-224, :236;
`OPEN-702.md`:201; `BR`:3380. 537 showed that the bulk's clock is slow and rises steadily (`BP`:186-192). It didn't show
that it is the only one. The record's reason to refuse a fast clock is that the README would end there, "against 491 and
418" (`BR`:3395-3397), and by 441 a ruling isn't a proof. Whether it is the clock of 714's README of every moment is
open too (`SCHRODINGER-714.md`:127). Kind: sum, then literature. *Would change:* whether there is a bounce at all.

**3. The other ways to mend it.** The proof covers one family of joining rules. "Other unitary maps ... exist; the
theorem is stated for this family". `BP`:76-78, :213. Later item: none. Kind: proof. *Would change:* "every state is
reflected" into one mass, parts 1 and 2 of QB, rows H2, FACE2s, FACE2.

**4. The same mass.** Unitarity alone doesn't give it. A lopsided state goes in at 0.7 and comes out at 1.3 (run again:
0.7000 and 1.3000). It is thrown out by 273 (a), 183 and 386. `BP`:20, :128-131; `BR`:3405-3407. Kind: ruling now, a
proof wanted. *Would change:* H2, FACE2s, FACE2, O1a.

**5. Off the round shape.** QB is exact for a round hole. That any other hole nears its middle the same way is a
conjecture (BKL). In five empty dimensions the approach is expected to swing for ever, and whether the record's own shape
stops that wasn't computed. `BP`:211; `FIVE-628.md`:226-228. Kind: sum and literature. *Would change:* QB for a real
hole, which our plane and the light that writes it make a little unround.

**6. Where it sits, and what sets that.** The place is set by the spread of the state over values of the bulk's constant
(`BR`:3367-3373). What fixes that spread isn't said. 537 called it the freedom of a cell's size (`BR`:3415-3418). 538
needs only "well inside the horizon", and that rests on coefficients "unmeasured (bounded only by 1e74)" (`BP`:215). For
a body the bounce would reach the horizon at a coefficient of 7 × 10¹⁶ (computed, new). Every other row has one value of
ℓ and no spread. Kind: literature; not ours to measure. *Would change:* no row while it is well inside; every time and
size quoted for the bounce.

### What is not in QB at all

**7. The README isn't in it.** QB is worked for an empty hole (`BP`:15; `TWO-PLACES-724.md`:27; `chainmap.html`:1292). By
418 and 432 what falls in is the README. A bounce with the falling light in it was never worked. I found no paper on
that cited in the record. Kind: sum, after literature. *Would change:* QB, and "it rides as one whole".

**8. The README's map was computed on another inside.** That what comes out can be undone exactly (R1) was run on
`transition5q`, loop gravity's geometry, at masses of 10⁴ and 10⁶, and never on QB. `L/passage_est.py`:43-55;
`L/r1_exact.py`, X1. A body is at 2 × 10¹⁸. The stirring grew from 7 to 20 between the two masses run. R1 doesn't name QB
as its ground. Kind: sum. *Would change:* R1's ground, clause (I).

**9. The wait.** Everything that falls in reaches the middle within one clock (`L/b4d_small.py`:43;
`L/arrival_small.py`:132). The write lasts some 10²⁷ to 10²⁹ clocks. The README is held whole through it and let go at
its end (432 (2), `L/sync_face.py`:54; `L/RELEASE-PROOF.md`:25). No page says where the first parts are meanwhile, nor
why QB doesn't carry each across as it arrives. 312 and 432 had it that the energy is all there at the opening; that
settles the energy and not the bits. Kind: sum, and maybe a ruling. *Would change:* "released whole", so FACE2s, FACE2,
RL, R1 and O1a.

**10. The long thin inside.** While the mouth is held the inside grows by about a width a clock (estimate). Whether it
breaks up, and what the bounce does with it, isn't worked. `FLOW-713.md`:97; `chainmap.html`:984. Kind: sum. *Would
change:* QB's evenness along the hole.

**11. The face it leaves by.** If nothing inside changes along the hole, as in QB, a body that crosses a hole already
standing keeps its own energy and leaves by the face *opposite* the one the record names (exact,
`L/c4_residue.py`:162-175; rerun). 312 closed it, because then the README was all inside when the faces began
(`RULINGS`:3653-3668). Since 426 and 486 its bits come in over a long write into a standing hole (`RULINGS`:5673-5677;
`L/passage_est.py`:63). Nobody went back to it (new). Kind: sum, then a ruling on which outside is position n. *Would
change:* H2, O1a, FACE2s, FACE2.

**12. What is left here afterwards.** On QB nothing is left on our side when it is over: the share here goes to nothing
(`BP`:23, :118-120). The record keeps our hole standing for a whole life after that, and has its middle keep whatever
falls in later (`L/b4d_small.py`:130-137, D15; 336). Why the bounce doesn't take that as well isn't said, and no drawing
of the whole has both (new, as a clash with QB). Kind: sum. *Would change:* CLOSEs, CLOSE, B4ds, B3s, I3s.

**13. The energy, on both sides.** QB gives the white hole our hole's mass, and says "no net energy" is made (`BP`:25,
:132). But by 336 our energy stays here and comes out as our glow (`RULINGS`:4338). By 111 it is "one energy read from
two sides" (`RULINGS`:810), and by 240 the far side's is its own. QB's own sum doesn't show how both hold. Kind: proof;
the rulings are given. *Would change:* QB part 2, E2us to E2x, E3.

**14. The sign of the sum along a ray.** See section 3, W1. Kind: words, and maybe a ruling on 183. The sum is done,
twice. *Would change:* the words of Z3bs, Z3b, Z3q and clause (Z), and the map's line that the total is "never below
zero".

**15. What is bounded.** "The curvature is bounded" (`BP`:27, :142-150) is said of the metric made from the mean size and
the mean pull. The mean of the curvature itself isn't finite, by L6's own formula, because the wave reaches size zero
(exact on L5's norm, new). And the size is spread by 42 in 100 of its mean at the middle (computed, new). QB's proof says
"effective metric" and doesn't say this. Kind: proof. *Would change:* QB part 4, O1bs, O1b, or only their words.

**16. The narrow waist.** The record has the mouth as the narrowest place, where N bits just fit (`FLOW-713.md`:33-36;
FACE2s, V5). QB's least sphere is far narrower. For a body it has 8 × 10⁻¹⁴ of the mouth's area, room for 2 × 10¹⁵ bits
by the same count, and not 2.5 × 10²⁸ (computed, new). A limit on area may not apply to things strung out along the
hole. Nobody has asked. Kind: sum and literature. *Would change:* FACE2s's "it fits", R1, clause (I).

### The crossing itself

**17. How long both horizons hold it.** The page has two figures (section 3, W2). Both use the classical formula for the
time. On QB's own metric a quarter is left after 0.70 l₅/c and not 1.46 (computed, new). `TWO-PLACES-724.md`:40-42, :69;
`L/here_or_there.py`:64-67. And all of it is on 415's place, which 538 says no row needs. Kind: sum. *Would change:* the
figure on the page and the map. No row.

**18. 106's middle hold.** There both horizons hold the bits "because the corridor builds position 2 with the bits in
mind" (`RULINGS`:761). QB gives that hold 10⁻³⁴ s or so. The copy's parts are 3 ns apart for light.
`TWO-PLACES-724.md`:65-69; `WARPTHEOREM.md`:168. Kind: sum, then M's. *Would change:* RL, R5. A sibling page of 725 is
on it.

**19. That "there" is position n, that there is no third place, and that it goes as one.** Any one-to-one map keeps what
falls in, one back into our own universe too. `MIMIC-687.md`:123-125; `TWO-PLACES-724.md`:26-27, :70;
`RULINGS-TO-DERIVE.md`:58. Rulings carry all three (273, 687, 689, 163, 432). Kind: ruling now, a proof wanted. *Would
change:* B7, I1, H2, O1a.

**20. Two unlike faces.** For a large README the far face has another size and mass. QB, H2 and FACE2 are written for one
gravity and one bend. `MIMIC-687.md`:164, :190; `OPEN-702.md`:251; `chainmap.html`:978. 702 closed it for small ones
(`CELLS-702.md`:56). Kind: sum. *Would change:* H2, FACE2, QB at the large end.

**21. The large hole's inside.** QB takes a round, empty, five-dimensional inside at both ends (`BP`:15). A large hole's
isn't that: its own inside is "not computed", only bounded (`BR`:2128, :3292; `RULINGS`:5731). Kind: sum, a long one.
*Would change:* O1b, O1c, B3, B4d, M1.

**22. The magnetic charge.** Since 705 every small hole carries some. QB's proof has none (`BP`:15). It is said to stand
by an estimate, up to about 10³⁷ bits (`ROWS-676.md`:111-117; `ROWS-684.md`:94). A charge can open a second horizon
inside, which QB's part 3 forbids, and that wasn't checked in QB. What little magnetism gets through is open too
(`ROWS-676.md`:95; `BORN-675.md`:130). Kind: sum. *Would change:* QB part 3, FACE2s, E2us, E2xs.

**23. The hole with its glow.** QB's unitarity is about the inside only. The split of the information rows asks it of the
hole and its glow together. "QB doesn't prove it." `ISLANDS-702.md`:12-13, :31, :75. Kind: ruling, on whether "on QB" may
mean that. *Would change:* I3s, I3.

### Around the row

**24. The far face's words, and RL's step.** FACE2s says that the face is open "at most 2 r_h/c", FACE2 four clocks. RL
has it white for 66, and a limit of 2016 asks for 2.67 at the least. New words are drafted and not in.
`BULKWAY-722.md`:134-141; `RELEASE-ROWS-722.md`:106-108; `WARPTHEOREM.md`:199. The step from the face into the copy is
RL's own (`TWO-PLACES-724.md`:62). Kind: ruling for the words; the step has no carrier. *Would change:* FACE2s, FACE2,
RL.

**25. No verifier, and rows that don't say they lean on it.** The scripts say "not verified"
(`L/bounce_qm.py`:13, `L/bounce_close.py`:7, `L/bounce_proof.py`:8). The verification of the whole theorem was before QB
(488) and is still owed (`BR`:3281). 671's reader looked at it only for two constants (`ROWS-671.md`:118). And O3s, O3,
M1P2xs, M1P2x use the far face's open time without naming it (`RELEASE-ROWS-722.md`:136), R1 uses the inside's map, and
13 proved rows rest on rows on QB with no label (`RULED-702.md`:164). Kind: proof (a reader), then words. *Would change:*
labels only, unless the reader finds something.

## 2. Closed, and by what

| | Point | Closed by |
|---|---|---|
| C1 | An inner or Cauchy horizon on the way | 464, 471, 480 to 484; QB part 3 (`BP`:26). But see 22 |
| C2 | A classical bounce | 318 (`RULINGS`:3827) |
| C3 | A semiclassical bounce | 465, 466 (`BR`:1960). Offered as a finding, not ruled (`RULINGS`:6304) |
| C4 | Whether the core delivers the README to the bounce | assumed at 422, deduced at 475, computed at 478 (`BR`:2119-2128) |
| C5 | What the geometry inside the region is | specified at 482, computed at 483 in loop gravity, QB since 537 |
| C6 | How likely the crossing is | 483: certain, on that theory; QB L5 says the same |
| C7 | Haggard and Rovelli's long time, and quantum effects outside the horizon | 277: they belong to a two-way object |
| C8 | Other spins in loop gravity give another mass | 485: ruled out by known gravity far from the middle (`BR`:2324) |
| C9 | The equal mass on 415's shared onset | 537; the statement's words at 542 (D3). Now point 4 |
| C10 | Is the bulk's clock slow | 537, C1. That it is the only one: point 2 |
| C11 | Is the round inside a shortcut | 537, C2: it is all of the round case, exactly. Off it: point 5 |
| C12 | The size of the cell in the clock's spread | 537, C6. What sets the place: point 6 |
| C13 | x_b = 1 as a premise | 538, P6 |
| C14 | Does the outcome hang on which universe's constants hold | 539: no, but for ℓ |
| C15 | Where the negative energy sits on QB | 542, Z3q. Its sum along a ray: point 14 |
| C16 | Three more Planck-size places: the two faces' ends and the core | 352, 353 (ruled) |
| C17 | The far face held open through the whole write | withdrawn at 491 |
| C18 | The far face open 33.4 or 33.6 clocks | withdrawn at 427, corrected at 542 (D1). Still in `L/b4d_small.py`:49, :63 |
| C19 | The README recovered only nearly | withdrawn at 491: exact, on a known map. See point 8 |
| C20 | "The bounce" as a word | 534: kept, and named |
| C21 | How sharing becomes an opening | 687: by the bounce, if the sharing is the map; 689 ruled that it is |
| C22 | Are all N bits there at the bounce, after a long write | 689 and 702 (`L/whole_write.py`), given the sharing that B7 and I1 name |
| C23 | Two unlike faces, small README | 702 (`L/one_g5.py`) |
| C24 | A README spread through the bulk, against 328 | 724: withdrawn |

## 3. Said in two ways

"Script" is what the record's own script prints now, unless it says mine.

| | What | One place | Another place | Script | Verdict |
|---|---|---|---|---|---|
| W1 | negative energy along a ray through the bounce | "net zero along every ray": rows Z3bs, Z3b, Z3q (`warptheorem.py`:1899, :1946, :1948), `WARPTHEOREM.md`:113, `L/z3q.py`:16. "Never below zero": `chainmap.html`:558 | below zero on every ray that gets through: `L/pair_math.py`:10-17, `RULINGS`:3838-3848, `BR`:2104 | `pair_math` −15.04 on its own metric. Mine on QB's −5.84 (units E Y^(3/2)σ), by two ways | **real clash.** Z3q measures that the *mass* comes back in full. That isn't the sum of the energy a ray meets. Point 14 |
| W2 | how long both hold it | 2 × 10⁻³⁴ or 5 × 10⁻³³ s: `TWO-PLACES-724.md`:41 | 10⁻³⁴ to 10⁻³³ s: same page :69, `WARPTHEOREM.md`:3354, `chainmap.html`:1284 | 10 l₅/c is 1.9 × 10⁻³⁴ and 4.7 × 10⁻³³ s. A quarter is left after 2.7 × 10⁻³⁵ and 6.8 × 10⁻³⁴ s | the short form is five times too low at the top, or a mix of two measures. Point 17 |
| W3 | the far face's open time, in clocks | at most 2: FACE2s | 66 to 67 white: RL. 35.8 is the example's. 33.4: C18 | 2.007; 65.8, 67.2; 35.8 | **real clash of words.** Point 24 |
| W4 | the crossing, 2 r_h/c, for a body | 5.7 × 10⁻²⁶ to 1.4 × 10⁻²⁴ s: `chainmap.html`:447 | at most 2.3 × 10⁻²⁴: `chainmap.html`:697; 9.2 × 10⁻²⁶ to 2.3 × 10⁻²⁴: `NARRATIVE-AND-OPEN.md`:33 | the first (mine, from `bulk_way`) | stale: the count before 702 |
| W5 | the most curvature | 0.7424: `BP`:148 | 0.59: `BR`:3366. 0.2917: `BR`:2249. 256: `BR`:2211 | 0.7423 to 0.7424; 0.588; 0.2917; 256.0 | all right. 0.59 is a test state whose bounce is close to its horizon; the last two are other geometries. 0.7424 was computed at the middle only. I scanned it: that is the most |
| W6 | the radius at the bounce, example README | 6.47 × 10⁻²³ m: `WARPTHEOREM.md`:5303, QB | 2.9 × 10⁻²³: `L/b_bounce.py`, Q5. 6.4 × 10⁻²⁴: `L/c4_residue.py`:90 | 6.47, 2.65 and 0.59 × 10⁻²³ m. For a body on QB 3.7 × 10⁻²² to 9.3 × 10⁻²¹ m, 66,000 l₅ | three rules. QB's holds since 537. The other two are also stale since 624. No page gives a body's |
| W7 | the time in the core | 1.6 × 10⁻⁷ clock: `L/c4_residue.py`:90 | 1.46 l₅/c each side: `BR`:3369, 2 × 10⁻⁵ clock | 1.6e-07; 1.4565 | another core. Superseded, not marked |
| W8 | how far above any test, inside ℓ's window | 4.97 orders, 1.28 × 10⁹ GeV: `BP`:279, `BR`:3516, `WARPTHEOREM.md`:1291 | 5.01: `warptheorem.py`:1758 | 5.01, 1.405 × 10⁹ GeV; meets the top at 173.80 and not 173.84 GeV | stale since the window's top moved at 624 |
| W9 | ℓ's floor in QB's proof | 0.611 nm: `BP`:257 | 0.667 nm: `STALE-LEDGER.md`:49 | `qb_baez` still 0.611 | stale since 618 to 620. l₅ and the curvature move with it |
| W10 | the cell above which the spread is small | 4.4 × 10⁻²⁶ and 1.1 × 10⁴ m: `BR`:3371, :3417 | 4.0 × 10⁻²⁶ and 7.2 × 10³ m: `L/bounce_close.py`:46 | 4.03 × 10⁻²⁶, 7.23 × 10³; large end 7.9 × 10⁻²⁸, 1.9 × 10⁻²⁹ | stale since 624, the large end's too |
| W11 | the crossing at the large end | 2.71 × 10⁻¹³ and 1.53 × 10⁻¹² s: `BR`:2258 | | 2.06 × 10⁻¹³ and 1.33 × 10⁻¹² | stale since 624 |
| W12 | the mass left at the middle | "about 3e-6 mu": `BP`:132, `L/z3q.py`:15 | | 3.09 × 10⁻⁶ | it is the test state's. The example's is 4 × 10⁻⁵ and a body's 2 × 10⁻⁹ (mine) |
| W13 | x_h, the horizon's place | 1.6 × 10⁻⁹: `BP`:176 | 8.5 × 10⁻¹⁰: `BP`:175 | both | fine: the example's and a test state's. A body's is 3.7 × 10⁻¹⁸ (mine), and isn't on any page |
| W14 | 415's boundary, x = 1 | "derived": `BR`:2037 | "not derived here": `L/quantum_onset.py`:26. "Unmeasured": `BP`:215 | exact that only x counts, given its premises; the 1 is 405's "no coefficient" | **real clash of grade.** Also 415 has it as where known gravity *stops*, and QB as where the bounce *is*. On QB the mass has left by order one from x = 0.37 on |
| W15 | a counterfactual in 415's script | √(l₅/ℓ): printed by `L/quantum_onset.py`, Q6 | l₅/ℓ: its own note of 430 | prints the first, with the note under it | known wrong, noted, not repaired. No row |
| W16 | how short of 2 r_h the crossing is | "about 0.25": `BR`:3376 | "0.25-0.3": `BP`:157; "0.3 ... plus 3 (...)²": `BP`:28 | 0.24, 0.25, 0.28; the bound holds at all five places | the same thing. The spread in k makes the difference. Not derived |
| W17 | can the board do anything on QB | "nothing the board can compute": `NARRATIVE-AND-OPEN.md`:74, :360, `chainmap.html`:918 | "computable now": `FIVE-628.md`:222; "the clock is **now**": `OPEN-702.md`:216 | | **real clash.** The second is right |
| W18 | the narrowest place | the mouth: `FLOW-713.md`:35 | QB's least sphere | 8 × 10⁻¹⁴ of the mouth's area (mine) | **real clash.** Point 16 |
| W19 | loop gravity's own correction | 2 × 10⁻⁶² and 1 × 10⁻⁶⁴: `BR`:2301 | | 3.9 × 10⁻⁶² and 1.4 × 10⁻⁶⁴ | stale. No row |
| W20 | what the equal mass rests on | one shared onset, 415: `BR`:2336, notes of 489 | time reversal: `BP`:128 | | changed at 537. The old notes stand marked |
| W21 | time across the inside | 2.000 r_h | 1.9107 r_h: `transition5`, F6; m²/l_P: `BR`:2043 | 2.0000; 1.9107 | the second is a drawn geometry, the third a two-way object (277) |

## 4. The rows on QB, and what each takes

From `RESTS_ON_NOW` and `CURRENT_BASIS` in `warptheorem.py` (97 rows, run). No name `HOLDS_*` exists in it.

- **Proved on QB (10):** H2, O1a, O1bs, O1cs, O1b, O1c, Z3bs, Z3b, Z3q, M1. **On QB and RL (6):** FACE2s, FACE2, B3s, B3,
  B4ds, B4d. **RL** rests on QB.
- They take from it: one way through (1), the same mass (4), two horizons (22), bounded curvature (15), complete paths, a
  short crossing (24). The numbers in brackets are the open points that touch each.
- `transition5q` is still what `L/face2_release.py` V1 and `L/passage_est.py` Q5 run. QB is named beside them.

## 5. What was read and run

- **Read in full:** `BP`, `L/RELEASE-PROOF.md`, `STILL-685.md`, `MIMIC-687.md`, `FLOW-713.md`, `TWO-PLACES-724.md`,
  `RULINGS-TO-DERIVE.md`, `L/bounce_qm.py`, `L/z3q.py`'s and `L/quantum_onset.py`'s headers. **In the parts that touch
  the bounce:** `BR` sections 1 to 4, 29, 32 to 40, 58 to 63, 65, 66; `FIVE-628.md`, `OPEN-702.md`,
  `NARRATIVE-AND-OPEN.md`, `WARPTHEOREM.md`, `chainmap.html`, `STALE-LEDGER.md`, `ISLANDS-702.md`, `ROWS-676.md`.
- **Rulings that name or carry the bounce, opened:** 106, 110, 111, 132, 163, 177, 183, 240, 273 to 278, 311 to 318,
  336, 386, 390, 405, 415 to 432, 443, 444, 471 to 492, 534 to 542, 628, 687, 689, 721 to 725. The others were found by
  search only.
- **Not there:** no `L/PASSAGE-*.md` and no `L/ARRIVAL*.md` exist. I read `L/SIM2-PASSAGE.md`, `bulk/PASSAGE5D.md` (by
  search: neither has the bounce), `L/arrival_small.py` and `L/passage_est.py` in their place.
- **Run, with their selftests, all passing:** bounce_qm, bounce_close, bounce_proof, qb_baez, z3q, transition5,
  transition5q, transition5r, quantum_onset, passage_est, here_or_there, b_bounce, c4_residue, face2_release,
  face2_open, release_proof, pair_math, still_whole, mimic_join, bits_shared, one_g5, r1_exact, b_interior, core_large,
  bounce_scope, handover.
- **Not read:** `BR` sections 5 to 28, 30, 31, 41 to 57, 64, 67 to 69, but for search hits. They are the routes
  withdrawn at 480 to 484 and SOURCE's work. A point worded in a way I didn't search for could be missing.

## 6. How it ends

**Settled.** The 24 of section 2. The numbers of section 3 as the scripts give them today. That 0.7424 is the most along
the whole bounce, which the record had assumed.

**Not settled.** The 25 of section 1.

**What each would change in the register.** Said point by point. In one line: 2 and 3 touch QB itself. 7, 9, 11, 12 and
16 touch what the README does in it. 14, 15 and 24 are words. 23 is a label. 6, 17 and most of section 3 touch no row.

**What broke while I worked.**
- My first sum for W1 disagreed with its own check. I had the focusing term twice too large. Mended; the two now agree to
  the fifth figure.
- I had taken 0.59 for a clash with 0.7424. It is a test state, and I dropped it.
- I had listed the wait (9) as closed by 312. That was about a README all inside at the opening, before 426.
- The marks **(new)** are one reader's. Points 11, 12, 15 and 16 want a second one before anyone builds on them. Point 16
  is the weakest: an area may be no limit there.
