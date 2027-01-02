# The ladder of small questions for the cypher program, laid down before the first run (item 1043, G, stage 1)
*[2027-01-01, 21:25 UTC. Nothing below has been run. What is worked out by hand is marked (hand). Its fingerprint goes
into the results before the first run; a later change would show.]*
**Words.** *Cause*: a column that one sets. *Reading*: the column that is measured. *Class*: readings put in groups by
size, for the program knows only "more" and "less". *Box*: a place in a table. *Asked*: a voice wants a box that has no
row. *Voice*: order (algebra is the same one), geometry, statistics, information. *Turning*: a scale read backwards.
*Hide*: take a row out, and ask the rest. *Gone with it*: a hidden row that was the only one with some value; nobody can
ask for it then. *Mark* of a hidden row: 1 over the number of readings asked at its causes, if the right one is among
them; else 0. *Nearest row*: the rule of thumb: take the class of the row fewest steps away (several: shared out).
**What holds for all.** Board's program `tools/cypher.py`, asked itself for the main tables; own quick code for the many
shuffles, held against it first. Free choices are all run. Order and information are told for the turning named here,
and as the mean over all turnings beside it.
## Rung 1. Equations: what kind of relation can it carry at all?
Two causes with five steps each, 25 rows, the reading by law exactly. Each row hidden by itself. *Pass: gives the hidden
rows back, and no wrong reading beside them.*
| | law | table: causes; reading | known beforehand (hand) |
|---|---|---|---|
| 1a | length = 1/(light's strength × electron's weight) | both 1, 2, 4, 8, 16; nine lengths | 60 wrong boxes by order, geometry and statistics alike; back: order 9 (the inner rows), geometry 21 (all but the corners), statistics 0. **Fails** |
| 1b | strength of a join = strength² × weight | the same; 13 readings | wrong: order and geometry 74, statistics 30; back: order 9, statistics 0. **Fails** |
| 1c | a sum: a + b | 0 to 4 each | word for word 1a's answer: it can't tell a sum from a product |
| 1d | pace = exp(-ridge/warmth) | both 1, 2, 4, 8, 16 | 1a's again, warmth turned: it can't tell an exponential either |
| 1e | the same | ridge and warmth 1, 2, 3, 4, 5 | 19 paces; 16 of 25 are gone with their row; at most 9 can come back |
| 1f | yes or no: "stands if ridge ≥ warmth" | rows are the pairs that stand, 15 of 25 | **passes:** no wrong box by any voice; back: order 9, geometry 12 of 15, the rest are ends; statistics is silent at two columns |
| 1g | yes or no, three amounts, by pairs: a ≥ b ≥ c | 35 rows of 125 | **passes:** none wrong; back: order 28, geometry 31, statistics 22 |
| 1h | yes or no, three that count together: a + b + c ≥ 6 (a strength of the form α²m, in logs) | 72 rows of 125 | **fails:** wrong: geometry and statistics 19, order 28 or 53 by turning. If the three are first put into one column: none wrong |
| 1i | *all* 19,683 tables with two causes and a reading of three steps each | – | order carries just 31: those where one cause alone counts and the reading only rises or only falls. Statistics, geometry: counted, no forecast |
| 1j | the collaboration's second program (its gate tests equations between the numbers themselves) on 1a to 1d | logs, and plain numbers | the gate lets the true box by and refuses each other reading, for 1a and 1b in logs or plain, for 1c plain, for 1d only if the log of the pace is written; its word stays "undecided" each time, for statistics never agrees |
*Why, in one line (hand):* the voices look at columns two by two; a reading that two causes settle together shows in no
pair. And where two causes name a row, statistics never asks for the hidden one: that pair is seen nowhere else.
## Rung 2. Home's measured things
**2.0 The numbers first.** `HOME-1043.tsv`: each with its source, READ or recalled. Every recalled length and angle is
held against a sum of my own (one method, one set of functions). *Pass: within 3 in 100 and 2°.* What misses is taken out
and told.
| | rows | causes; reading | |
|---|---|---|---|
| A | 16 hydrides, carbon to iodine | row and column of the centre; length of the join | measured |
| B | 12 of them with an angle | the same; angle | |
| C | the 16 | the same; shaking, all arms together | |
| D | 9 things with a CH3 that turns | row and column of its partner; ridge | |
| E, F | some 33 two-atom things | rows of both atoms, one, two or three joins; length; shaking | |
| G | 10 centres that are handed | row and column; "the hand lasts at room warmth", yes or no | only the yes are rows |
| H | A, B, C in one | row, column, which reading; class | here the two causes are seen again elsewhere |
*Free choices, six versions each (but G):* 3, 4 or 5 classes; cut into equal numbers, or into equal steps.
*Turning told:* row up, column down (length, ridge); row down, column up (shaking, angle); mean over all beside it.
*Rules for passing, for each table:* (i) the mean mark of the best voice beats the same table with its readings shuffled,
in at least 95 of 100 of 300 shufflings, in every version (the same with every column shuffled, 885's way, told beside);
(ii) it beats the nearest row in every version. Told beside them: a plain sum (what the row adds plus what the column
adds), and how many second readings it asks for at things whose reading is known, each of them wrong for certain.
*Forecast:* (i) holds for A, C, H, may hold for E, F, fails for B, D (too small). (ii) fails everywhere: no better than
the nearest row. Statistics gives 0 in A, B, C, D (hand), something in E, F, H. G: no wrong box, back: order 7,
geometry 6 of 10 (hand).
## Rung 3. The controls: home, c(n), 2.3, 1.2
Columns: position, thing, which reading, class. Readings as pure numbers: each length over H2's, each shaking over H2's,
each angle: rung 2's 44 rows, four times over. *Pass:* (a) every voice asks the very same boxes at each of the four
(hand: a table that is home's times four has home's answer times four, exactly); (b) with lengths and shakings told in
our metre and our second the four are *not* alike, so it isn't blind; (c) one pure number moved by one class at one
position is noticed by statistics, every time: it asks the right class back there, and the wrong one at the three others
(hand), so it sees *that* something differs, not where; (d) each of the 176 rows hidden comes back by statistics.
## Rung 4. The list itself
**4a. Small formulas.** All with one to three atoms of carbon, nitrogen, oxygen, and hydrogens, that valence allows
(4, 3, 2, 1 hands; joins of one to three). Written (i) by the four counts, (ii) with "pairs of hydrogens missing" in
place of hydrogen. *Known (hand):* hydrogen and nitrogen are even or odd together. *Forecast:* in (i) order and geometry
ask for odd ones, statistics for none; in (ii) no voice asks for an odd one.
**4b. What an atom may have round it.** A row: element, joins, how many of them to hydrogen; for H, C, N, O. Valence lets
23 be (hand). The shelf (some thirty small things, `SHELF` in the program) has 18 of them; not in it are carbon with four
others, nitrogen with (2,0), (2,1), (3,0), (3,1), all of them common. Elements ranked (i) by number of hands, (ii) by
place in the table, both ways round. *Known (hand):* from the shelf
| ranking | order asks | geometry | statistics |
|---|---|---|---|
| by hands, up | 9: the four of nitrogen, and five with an open hand: OH, NH, NH2, CH2, CH3 | the same 9 | 4: N(3,0), OH, CH2, CH3 |
| by place, up | 23; down 22 | 11: those 9, C(1,0), C(1,1) | the same 4 |
From all 23: by hands, every voice asks just for the five with an open hand. *So the way of reading is closed but for
those five.* Each asked box is judged: valence yes; open hand (stands, but takes the next partner; print); needs charge;
or no such thing. *Pass: by hands, nothing asked that no laboratory knows; else told.*
**4c. Does the code itself refuse anything?** Helium with five hydrogens is written and read back (hand: yes, by 146).
**4d. The doubtful ones by a sum** (own, one method): N(4,4), O(3,3), C(5,5), with their full count of electrons and with
one less; C(1,0) as CO; CH3, NH2, OH. *Forecast:* N(4,4), O(3,3), C(5,5) fall apart or lie above their parts with all
electrons, and hold with one less. So "can it be" hangs on a number of electrons that the older code leaves out and
`table_998.py` writes.
## Rung 5. The plan's own table, before anybody fills it
Rows: the places of `EXPERIMENT-1043.md`, part 4, that have both amounts; causes: light's strength, electron weight.
*Known (hand):* only four pairs of amounts stand there (1; 1, 0.65; 1, 1.25; 2.3, 0.30; 3.5). Each of the three other
strengths stands once, so a hidden 2.1, 5.1 or 7.1 is gone with its row, and strength and weight never change one
without the other but at 2.1. *So no voice can give back a place with other light, whatever E measures.* What would mend
it: made-up places between them, a full net of strengths by weights. I run the same hide and find on such a net with a
known rule (yes or no: the list holds if the strength of its joins over warmth is above a bound), 4 by 4 and 6 by 6.
## What would make me say "it finds nothing here"
Rung 2 (i) and (ii) both failing, or rung 3 (a) or (b) failing. No threshold above is moved afterwards.
