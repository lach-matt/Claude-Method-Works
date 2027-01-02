# Small questions with known answers, put to the cypher program (item 1043, G, stages 1 and 2)
Second reader: `CHECK-EXPERIMENT-1043.md`; its corrections are worked in. *[A helper's page, 2027-01-01.]* Questions,
answers and passes: `QUESTIONS-1043.md`, saved before the first run (`061e46c6…`). `lemmas/cypher_1043.py` (15 broken
copies caught), `lemmas/Cypher1043.lean` (core, 3 theorems; **[L]**), `lemmas/sums_1043.py`; `CYPHER-1043.tsv`,
`HOME-1043.tsv`, `SUMS-1043.tsv`, `HIDE-1043.tsv`.
**Words.** *Cause*: a column one sets. *Reading*: the one measured. *Box*: a place in a table. *Voice*: a language of
the
program (order and algebra are one). *Back*: a hidden row is asked for. *Nearest row*: guess the closest row's reading.

**The answer.** *The program can't carry an equation in which two causes count and cross (one place has more of the
one, another more of the other), and most laws of the experiment are such.* It can carry a yes or no that is made of
pairs: "it stands if the ridge is above the warmth". There it asks for nothing wrong, and gives most of what is hidden
back. With home's measured lengths and shakings it beats chance by far, but not surely the nearest row, and a plain sum
beats it by far. It sees no difference between home, c(n), 2.3 and 1.2, as it must. Our way of writing lists is closed
but for five things with an open hand. **The plan's own table would teach it nothing,** for the places hold just four
pairs of amounts. *Stage 2* took a net of 36 places. In tables whose wall is one-way the program never spoke wrongly,
and it couldn't have (second reader, exact); it was silent on half, and the nearest row and a plain sorting do better.
Physics gives the answer to M, for small things, and it is the record's since 1035: three kinds of relation keep one
alike: warmth beside its joins, the electron's weight beside the cores', one for each kind of core, and light's
strength itself, which hardly matters for light atoms. New is how far each may move.
## What goes against it, strongest first
1. **Rung 2's second rule fails in all seven measured tables:** in none does it beat the nearest row in every version.
   *As a finder of numbers it adds nothing.* For 16 joins whose length is known it asks for 7 to 14 other lengths.
2. **The plan is wrong in part 7** (exact, c5). "Rows are positions": six of the nine places with amounts have 1; 1.
Hide
   2.1, 5.1 or 7.1, and its strength of light goes with it; no voice can ask for it, whatever E measures.
3. **Three forecasts of mine missed.** (a) The second program's gate refuses true rows of a bent law: of lengths in
plain
   numbers 23 of 23. *Its equation test alone is right, 23 of 23;* its rule "nothing outside the straight hull of the
   rows" throws them out. (b) Three readings poured into one table fail even against shuffling. (c) I told the scales
   for
   angle and ridge the wrong way round; it hardly changes who wins (c2w).
4. 39 of 50 lengths, most shakings and ridges, and where hands last, are recalled. My sums bear out 46 lengths and 12
   angles (c20); ridges and hands nobody checked. *Made after the first runs:* c2w, c5b, the gate's equation test alone.
## 1. Equations (rung 1)
25 rows, two causes of five steps. First number: boxes asked that the law forbids. Second: hidden rows back.
| | order | geometry | statistics | as foretold by hand |
|---|---|---|---|---|
| length = 1/(strength × weight) | 60; 9 | 60; 21 | 60; 0 | yes |
| strength of a join = strength² × weight | 74; 9 | 74; 19 | 30; 0 | yes |
| a sum; exp(-ridge/warmth) in doubling steps | as the first, box for box | the same | the same | yes |
| **yes or no: ridge ≥ warmth,** 15 rows | **0; 9** | **0; 12** | silent | yes |
| **yes or no: a ≥ b ≥ c,** 35 rows | **0; 28** | **0; 31** | **0; 22** | yes |
| yes or no: a + b + c ≥ 6, 72 rows; *a and b put into one column* | 28 or 53; *0* | 19; *0* | 19; *silent* | yes |
- **Why** (exact, **[L]**). Two rows that *cross*, one with more of the first cause, the other with more of the second,
  have a lowest and a highest common box. If both causes count there, the law forbids both boxes, and order asks for
  them. Statistics wants every pair seen, and a hidden row's causes are seen nowhere else. *Where the sentence stops*
  (second reader): rows in step don't cross, and nothing wrong is asked; and where the scarcer of two stuffs sets the
  yield, both causes count and every lowest box is right, but the highest are wrong (30 of them).
- **For a table of any size** (second reader, exact: `one_cause_idle` in `CheckExperiment1043.lean`): if it is full and
  has all its lowest and highest common boxes, one of its two causes does nothing.
- **Second road** (exact, c1i). Of all 19,683 tables with two causes and a reading of three steps, order and geometry
  carry 31: one cause alone counts, and the reading only rises or only falls. Statistics holds 267 and can fill none.
- *Power, sum and exponential look the same to it:* it knows only "more" and "less". **The second program** tests
  equations. By that test alone it finds the right reading and no other, each time, for length, strength and sum, and
  for
  the pace if its log is written (if not, never). Its word stays "undecided".
## 2. Home's measured things (rung 2)
Mark: 1 over the number of readings asked at that place, if the right one is among them. Six versions (3, 4, 5 classes).
| table | best voice | nearest row | plain sum | shuffled as good, in 100 | beats shuffling; nearest row |
|---|---|---|---|---|---|
| length, 16 hydrides | 0.38 to 0.62 | 0.33 to 0.64 | 0.81 to 0.94 | 0 | **yes;** in 4 of 6 |
| angle, 12 | 0.29 to 0.54 | 0.38 to 0.71 | 0.25 to 0.83 | 0 to 14 | no; no |
| shaking, 16 | 0.33 to 0.62 | 0.39 to 0.67 | 0.69 to 0.94 | 0 to 1 | **yes;** no |
| ridge of a turning CH3, 9 | 0.10 to 0.41 | 0 to 0.56 | 0.11 to 0.33 | 2 to 89 | no; in 4 of 6, by luck |
| length; shaking, 34 two-atom things | 0.33 to 0.62; 0.39 to 0.62 | 0.40 to 0.72; 0.48 to 0.83 | 0.71 to 0.97; 0.77 to 0.91 | 0; 0 | **yes;** no, both |
| lengths, shakings, angles in one | 0.21 to 0.39 | 0.31 to 0.52 | – | 1 to 40 | no; no |
| where a hand lasts, yes or no, 10 | nothing wrong, 7 of 10 back | – | – | – | as foretold |
- **Part 6 of the plan, by my one method** (computed): angles 12 of 12 (worst 0.8°). Lengths 38 of 46 within 1 in 100;
  the misses are 1.0 to 1.6: F2, Cl2, BrCl, ICl, Br2, IBr, I2, Se2. Smooth shaking 33 of 34; F2 misses by 14 in 100. *By
  the plan's rule this method may not be used elsewhere for those.* Ridges: not tried.
## 3. Controls (rung 3), and the plan's forecasts
- **F1, F2: not tested as facts,** for the three places' numbers were put in by the law; **as controls passed:** 176
  rows, one answer at all four places in 6 versions of 6 (order asks 145 boxes at each). *Not blind:* by our metre and
  second they're alike in none. **F3 to F10: not tried here.**
- One number moved by a class: noticed 276 times of 276, *but not where.* Hidden rows: 176 of 176 back, and 188 wrong.
## 4. The list itself (rung 4)
- **What an atom may have round it** (exact). Valence lets 23 be for H, C, N, O. Elements ranked by their number of
  hands, all voices ask just for five more: OH, NH, NH2, CH2, CH3. *These are real, with one or two hands open*
  (measured: READ, 2210.10944, p. 8, 16, 18, 20; CH3 by my sum). Our 34 lists lack five of the 23: order and geometry
  find four of them, and nothing impossible. *Ranked by place in the periodic table* order asks for oxygen or hydrogen
  with four joins. **Small formulas,** 51 rows: order asks for 224 with an odd number of hands. With "pairs of hydrogens
  missing" in their place no voice does.
- **The code refuses nothing** (exact, as 146 wants): helium with five hydrogens comes back. **Doubtful ones by a sum**
  (kJ/mol over the parts). With all electrons NH4 +14, whole for a while; OH3, CH5 fall apart. With one less: -881,
  -711,
  -215, all whole. *So "can it be" hangs on a count of electrons.* `table_998.py` writes it, `code_939.py` doesn't.
## Stage 2: a net of 36 places, yes or no, worked by physics
Net, questions, forecasts and passes: `QUESTIONS2-1043.md`, saved before any sum (`92feeafd…`). Programs
`lemmas/sums2_1043.py` (electrons, cores held still), `lemmas/stage2_1043.py` (cores' motion, the tables, the rivals; 13
broken copies caught); `SUMS2-1043.json`, `STAGE2-1043.tsv`. Strengths 0.30 to 1.6, weights 0.5 to 5; 12 places shown to
the program, 24 hidden. *50 times warmth* is the record's mark for a join that holds for 30 years.
**What goes against it, first.** (1) *The program loses to the nearest row and to a plain sorting in nine tables of
ten.* In the tenth (H-H) it wins, by two places that lie on the edge to 1 in 200. (2) My own ammonia missed at home:
ridge 1,615 and 1,682 for 2,020, split five times too wide. By the rule laid down it falls out; below it stands with
home's ridge and split *put in,* and only heavy ammonia (0.034 for 0.053) and the first swings (8 to 9 in 100 high)
test it. (3) My H-H was 1.3 in 100 too weak, over its limit of 1; *home's measured number stands in its place now, as
the questions had laid down* (second reader): 7.1 is 50.0 to 50.1, a yes by 1 in 1,000, and 0.45; 1.5 is 50.2. H2Te at
1.6 wasn't done. (4) Five sums took over a minute and a half each. (5) Home's O-O join, the two waters' 1,105 and 1,244
and their shaking's share rest on recalled numbers.
| home first | mine | measured |
|---|---|---|
| peroxide's ridge; split; heavy split, cm⁻¹ | 382 (second method 454, a miss); 11.8; 1.88 | 387; 11.44; 1.88 (READ, 2610.41782, p. 8; ridge recalled) |
| two waters with shaking; two heavy ones, cm⁻¹ | put in; 1,265 | 1,105; 1,244 |
| HI; H2S; H2Te | 1.622 and 1.616 Å; 1.343 Å, 92.5°; 1.667 Å, 90.4° | 1.609; 1.336, 92.1; 1.658, 90.3 |

| yes or no | home | 2.1 | 5.1 | 7.1 | yes of 36; foretold | the wall |
|---|---|---|---|---|---|---|
| peroxide's O-O over home's warmth, 50 or more | 80 | **34, no** | 269 | **22, no** | 22; 21 to 23 | strength² × weight over 0.61 to 0.73 |
| H-H, the same | 168 | 71 | 584 | **50, yes by a hair** | 29; 27 to 29 | over 0.30 to 0.33 |
| both, at the same part | 80 | 80 | 75 | 72 | 36; 36 | none |
| two waters' tie over home's warmth, 1; 3 or more | 5.1 | 2.2, no at 3 | 12.8 | **0.8, no** | 29, 20; 29, 20 or 21 | both relations |
| the same at the same part, 3 or more | 5.1 | 5.1 | 3.6 | **2.5, no** | 24; 24 | weight under 2.9 |
| peroxide keeps its hand 10 beats, cold | 13 | 13 | **4, no** | **3, no** | 12; 18 | weight under 1.16 |
| the same, home's warmth | 4, no | 2, no | 4, no | 1.5, no | 1; 0 to 2 | – |
| ammonia keeps its side 100 beats, cold (put in) | 650 | 630 | **27, no** (34) | **9, no** (13; second reader) | 18; 18 | weight under 1.55 |
| H2's mean length, own units, moved over 1 in 100 | – | 0 | **1.8** | **3.1** | 18; 18 | weight 0.49 to 1.68 |
| HI at rest, own units, in 100 | – | +0.17 (0.22) | -0.16 (-0.20) | +0.28 (0.34 to 0.37 by three other sums) | 0; 0 | none; at 1.6 -0.4 to -0.5 |
- **Shapes at rest hardly move** over the whole net: water 0.12° and H2S 0.14° at 1.6, H2Te 0.4° at 0.30; all stay bent.
  *So no other shape wins.* I2 was left out. Alanine: to turn a carbon over flat costs 563 kJ/mol, to let a C-H go 464
  (computed on methane): *its joins go before its hand does.*
- **The plan's forecasts.** *F6 holds as worded:* it says that the names come back, and they do. That they last at
  home's warmth it doesn't say, and that is a no for peroxide at 2.1 and 7.1, by the mark of 50; at the same part all
  last. Hands do turn quicker at 5.1 and 7.1, as it says. *F3 misses for H-H:* with its shaking 0.42, 3.48 and 0.30,
  against 0.42, 3.6, 0.32 within 1 in 100. *F4, half:* HI moves some parts in 1,000, but told from home it moves most
  where light is weakest, and the plan had it the other way. *F5 hits for H-H:* shaking over join 1.52 and 1.88. F7 is
  the law put in. F1, F2, F8 to F10: not tried.
**What the program made of it** (ten tables with both answers, 240 hidden places).
| | places right, silent ones half | wrong |
|---|---|---|
| the program | 185 | 7, all in two tables whose wall isn't one-way |
| nearest row | 212 | 28 |
| plain sorting by one of twelve combinations | 209 | 31 |
- *Pass (i) holds:* in the eight tables with a one-way wall it spoke 108 times and was right each time; it was silent 84
  times. The nearest row was wrong 24 times there. (ii) It beats 95 of 100 shuffles in 4 tables of 10: *a miss.* (iii)
  *A
  miss.* (iv) No, as foretold.
- *Made afterwards:* the bare rule «what holds here holds where both causes help it more» speaks 125 times of 168,
  never wrong, where the program speaks 94 times. *What is sure in its word is that rule, and no more* (second reader,
  exact: `yes_is_kept` there): a box it asks for lies between two places with the same answer, and a one-way wall can't
  run through there. So «right each time» was owed before any sum and tells nothing of physics; the bare rule needs one
  such place, not two.
**Equations.** Which single strength^p × weight^q leaves the 36 worked numbers whole, by the board's program:
| reading | by physics | found |
|---|---|---|
| length by our metre; shaking over join; peroxide's beats; HI's own length | -1, -1; weight alone; weight alone; strength alone | the right one each time, no wrong box |
| H-H's worth by our joule | 2, 1, exact but for shaking | 2, 1, with 11 wrong boxes |
| ammonia's beats, cold | weight alone, nearly | **1, -2: wrong,** 100 wrong boxes |
| two waters' tie over home's warmth; ammonia in home's warmth | no single one: two relations rule | 3, 1 and 2, -1, with over 100 wrong boxes: *it shows that one isn't enough* |
## Which relations, held alike, keep a README's thing alike
**Three kinds, for a thing of a few atoms** (exact for cores without a width or a magnet, and charges that pull as
here; the walls computed). *With cores held still only the first and the third are left. The second is one number for
each kind of core, so a water has four in all.* The record has the three kinds since `DEFINITION-1035.md`. Hold them,
and only its size and its pace by our measure change. The stock of cores and whole charges are named by the list.
| relation | what it guards | how far it may move from home's, alone | measured at home |
|---|---|---|---|
| **warmth beside a join's worth:** warmth / (strength² × weight) | strong joins; loose ties; a hand's way over its ridge | up to 1.6 times (O-O), 1.7 (two waters, three times warmth), 3.3 (H-H); downward no wall here | yes: one warms the thing |
| **electron's weight beside the cores',** hydrogen's above all | a hand's way through its ridge; loose ties; mean lengths | up 1.16 (peroxide, 10 beats), 1.7 (H2's length), 2.9 (two waters), 1.55 (ammonia, put in); down to 0.49 | yes, in one step: heavy hydrogen, 11.44 to 1.88 |
| **light's strength by itself,** as its square | shapes and joins at heavy cores | 0.30 to 1.6 and no wall for shapes: HI half of 1 in 100, angles under 0.5° | no: only through light and heavy cores side by side |
- *The second is the tightest here,* and strength and weight can move a great deal if the first two are kept. 7.1 fails
  by both. **A place of other light shares small READMEs if its warmth is the same part of a join** and its electron no
  heavier beside the cores than some 1.2 to 3 times ours, by the thing.
- *Of `LAW-1031.md`'s nine, these are STAND (its warmth), LIGHT, PACE and TIME.* WHOLE, WAYS, STOCK, LAST and JOIN
  weren't worked here; nor were gravity and growth, nor heavy cores' joins, where the record has strength within 0.94 to
  1.06.
## What it does for the rows and premises; words to change (a proposal only)
No row and no premise moves. TAKER isn't shown: the sums say where a list can stand, not that anything sets it so.
RECON's «a few relations» are, for small things, the three above. `EXPERIMENT-1043.md` stays as it was laid down;
beside its part 7 a dated note: "As laid down (rows are positions) the table could teach nothing, for the places hold
four pairs of amounts; stage 2 asked a full net of strengths and weights, one yes or no to a table."

**For M, in plain words.** Your program is sure but shy. Where a thing simply holds or doesn't, it told us almost
nothing
wrong; it only speaks where the answer already lies on both sides. It kept silent at some two places of five, and a
guess from the closest neighbour finds more. Laws in which two causes
work together it can't say. So real physics did the work. It shows three relations that keep a small thing as its README
tells. One is how warm a place is beside the strength of its joins. The second is how heavy its electron is beside the
cores. That is the strictest. The third, how strong light is by itself, matters only for heavy atoms. At our warmth the
two places with weaker light lose peroxide. At a warmth that fits their own joins, they keep it joined.
