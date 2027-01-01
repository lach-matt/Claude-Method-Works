# The second reader on "is the bulk itself the thing with the sixteen" (`BULK16-908.md`)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means small weight, light's pace or a ray or a cone at light's pace. «The bulk's
own light» is mathematics here: rays and waves in eight directions; no such field is claimed. (`LIGHTKINDS-1033.md`)]*

*[Second reader, 2026-12-28.]* Files: `lemmas/check_bulk16_908.py` (own code; q1 to q15 before I opened the page's
script; q1 to q27, 3 s; 27 broken copies, all caught, 1 s; `--words` tries section 7), `lemmas/Check16b908.lean` (Lean
4, core only, 2 s; five broken copies refused). *exact, q*: whole numbers, fractions, or ranks modulo a prime; **[L]**
Lean; **[H]** by hand, here; READ: opened by me; *recalled*. The page's script runs as told. 441, 746, 908, 909 hold.
**"The 36"**: the empty bulk's 36 moves; *the empty bulk*: one arrangement, held fixed for the sum. *Letters, set, hand,
partner, runs back*: as on the page. *True state*: one whose weights add up to one. *Open, shut*: a move that doesn't,
that does, come round (14; 22).

**Verdict.** *The alphabet stands, sheets in, and every count I tried comes out. "Share fully" doesn't stand as put:* it
is a limit. **In a true state "all 36 nought" gives just the opposite: no part is moved by the 36 at all, and so shares
nothing that they move.** One table row is wrong as worded (a light ray), three need a condition. For M's sentence of 902
this is the closest in *form*, not the strongest: `TEN-902.md` has true states and bits, this has neither.
## 0. What goes against the page, first
1. **The heart of its section 3 has no true state** (2). "Endless: no finite amount" is too mild.
2. **Its own section 2 takes away the premise of its section 3.** There: a bulk that has the 36 keeps its totals, no law
   asks for nought. Then none asks for the full share.
3. **Most letters are no part of the bulk** (exact, q7): those that sit on some spot fill 24 of the 32 numbers. *Eight
   conditions tie a letter to a spot.* The script knows it (b8), the page doesn't say it.
4. **The rule for light is in print** for the bent bulk of five: a spot as Z = X W, and two spots "null separated … if
   and only if" what they cut out meets in one line (READ, 1607.03763, eq. 2.10 to 2.13). *New to me too: the sheets.*
## 1. "The bulk's alphabet": exact, with these conditions
- **One partner for the whole bulk** (exact, q4; [L] `shared_is_light`, `unlike_partners`). Two spots written with the
  same partner have letters in common just if light joins them: eight, else none (q3). *With unlike partners light-joined
  spots have none, and spots a quarter round apart have eight.* So the partner isn't free from spot to spot: it is the
  tenth of the page's ten flat numbers, chosen once.
- **Same hands only.** One hand of y and the *other* of y′ have eight in common if light joins y′ to y's far end (q5).
- **A light ray is not "a letter whose partners' marks are nought"** (exact, q8). Such letters fill 29 numbers, light's
  own 21. The others sit on no spot, and their 36 amounts have rank 6, not 2: *weightless, but with an own turning,* as
  the ladder's [s,s,0]. The row holds for a letter *that sits on a spot* (q7, q9).
- **For the bulk or for its edge only? For both** (exact, q6). An edge spot is sixteen letters, with no partner needed;
  light joins two just if they have eight in common. *The bulk's spots need the partner, the edge's don't.*
- **Bent, or empty only?** The first hand hangs on light alone: it holds in every bulk that is flat but for a stretch, so
  in 638 with plane and walls (exact, q11, q13: a ray through all four sheets keeps its eight). *Not where a wave of
  gravity runs* (q25: half of the letters turned; a hole: all, but half on a face along light).
- **More than the known twistor writing?** *In the empty bulk, no:* it is that writing for eight directions. *With 638,
  yes, a little:* sixteen rooms, one alphabet, one fixed arrow a room; and the sheets leave 45, 36, 28, 21, 15, 10
  (exact, q11, q12).
- **Also right:** 528 = 36 + 84 + 3 × 136; ways off a parting 8, 64, 272 (q1, q2); amounts = spot × push (q9); by 638's
  clock sixteen squares, never nought (q15); 830; 937 bits; 3e25 sets (q27); overlap (2 sinh(d/2L))⁻⁸ (q26). *"Each place
  becomes its push" after half a round holds for spots on the clock's middle line only* (q10).
## 2. "Share fully", redone
**What the page proves is right as a table:** what the 36 leave alone is, on each kind, one number for all its steps.
*But a table is a true state only if the squares of its numbers add up.* So:
> **(a)** *Let the 36 act on each of two parts by itself. If a true state of the whole has all 36 nought, each part alone
> has them nought too.* **Nothing that the 36 move is shared, or even there.** [H]
> **(b)** *Without the "true": as a limit, or with the 36 divided out, each kind of the one part goes with the like
> run-back kind of the other, fully. One such share for each kind.* [H; that a whole with nothing outside it may be read
> so is recalled.]
- **By hand, (a).** What one part sees of the whole is a table that its 36 leave alone, with a finite sum. So each of its
  heights has finitely many states. Take a push X and a mix E of moves with XE − EX = iE: on those states E would lead
  from a value x of X to x + i, but X's values are real. So E is nought, and by brackets all 36. ∎ *The same for the ten
  that the sheets leave.* One pair in full: exact, q19; [L] `no_true_state`.
- **How near does a true state come? New, for sets and their run-back twins.** *The letters agree as sharply as you like,
  and all 22 shut totals are nought exactly, at any finite share. But each of the 14 open totals keeps a spread of 2ħ,
  however hard the squeeze* (exact, q16). **And in every true state the 14 squares add up to 18ħ² or more** (exact, q17).
  *By hand:* the whole is a function f of 32 letters that a move only shifts; with q_i = z·X_i z/z·z the open moves give
  Σ X_i q_i = 7 − 2Σq_i², and Σq_i² ≤ ½; so ½(7 − 1) ≤ √½ × √(the sum). ∎ *Against a big share 2ħ is little; it is never
  nought.* **For 909: not even a set with its twin can have no push left.**
- **What does hold for true states: turns** (exact, q21). *If a whole has no own turning, a part that has some shares
  log₂ of its kind's size at least:* 1 bit for half a turn in our sky, 2.8 for an arrow in seven ways. Our sky's three
  turns are among the ten, so this holds with plane and walls in. *Small, but firm.*
- **"The address is a move": right, 36 numbers, 8 + 28.** *But the ties leave only one.* Do g on the one part, and the
  totals that don't keep g are no longer nought: 14 for a plain push, 8 at the least [H] (exact, q20; [L] `address`).
  They are nought only with one part's marks moved by g. **So "the ties make the share" and "the moves lead from share to
  share" are true of the same 36, but not in one whole at one time.**
- **In a bulk with an end, and without.** *Without,* as the empty one: the 36 are there, their totals are kept, any value
  will do. *Closed, bent inward:* the ties ask for nought, but none of the 36 is left [H: what the closing keeps has to
  be left alone by all turns and pushes about a spot; 36 = 28 + 8 has no such part]. *With sheets:* ten, kept. **I know
  of no bulk that has the 36 and is asked to have them nought.** At its least motion the empty one has (recalled), and
  there (a) holds: no part is stirred.
- **Clashes?** *`SHARE36-902.md`, E1a: with one word.* Moves act on each part by itself, so they never *make* a share;
  ties *ask* for it. *`ACROSS-LAW-903.md`, 4: none.* There one tie and a web may leave "at n" out; here all 36 lead to
  every spot, so all spots weigh alike [H]. *`TEN-902.md`: none.* There the two halves of one set, in true states; here
  two sets.
- **The strongest link to M's 902?** *In form yes:* one set of 36 asks for the share and names the way. *In footing no:*
  a limit, a twin not shown, no law that asks, and ten left on our side of n.
## 3. What falls: right
- **Exact, by my own count** (q22, q23): two and three sets have new kinds of light's turning from 9 and 13 (5; 14), of
  gravity's from 10 and 14 (15; 105); one set none. So *sets that all run one way* never hold a wave of gravity or light.
  *With run-back ones it is open;* the table says so, the words for M don't.
- **Two edge quanta hold gravity's wave: yes. Light's only if the two are of unlike sorts:** like ones give s even only
  (exact, q23). *This is no "alphabet" yet:* two quanta, not letters.
- **The size as a field:** 8 or −1, not 4 (exact, q24). *The board's "4, never nought" falls, as it says.*
## 4. "The bend's size is what gives the other hand": nearly
*The size does, and it does so in a flat bulk too* (exact, q14): there all spots have one and the same second hand, that
of the far end. **What the bend adds is that each spot has an other hand of its own.** Across a sheet the two have
nothing in common: right.
## 5. M's reading, "likely the 8D bulk itself"
> **The one true sentence:** *the sixteen pairs are the letters of the bulk's own light: with one partner chosen, every
> spot, ray, sheet and length of the bulk, 638's sheets in, can be spelled in them.*
- **Against it as "the thing that has the sixteen":** the law of `DEFINE16-906.md` asks for sixteen places with their
  pushes *and nothing else;* the bulk has 28 a spot, without end. Gravity's wave, the bulk's own motion, isn't spelled in
  them. Most letters spell no spot. The same letters serve 8 to 11 directions. *It is written in the sixteen, and doesn't
  consist of them.*
## 6. How sure
*Surest:* 1, the lists, q16, q17, q20. *Leans on memory:* (b)'s second half; what the ladder's [s,s,0] is in letters.
**Wrong if** a true state of two moved parts has all 36 nought, or a set and its twin come under 18ħ².
## 7. Exact words to change (¦ is the table's line; each old text stands once; R2 marks them)
| page | old → new |
|---|---|
| **In `BULK16-908.md`:** | «No second reader yet.» → «Second reader: `CHECK-BULK16-908.md`; its corrections are worked in and marked R2.» · «*That nature does so isn't shown.*» → «*(R2) It is a limit that no true state reaches (3). That nature does so isn't shown.*» · «come home turned by a wave, all by a hole (exact, b15).» → «come home turned by a wave, all by a hole, but on a face along light half (exact, b15; R2).» · «pushes, the other; 28 moves keep it ¦» → «pushes, the other; 28 moves keep it; *most letters sit on no spot: eight conditions (exact, b8; R2)* ¦» · «**just if they have letters in common: then eight, else none**» → «**just if they have letters in common, same hand with same hand and one partner for all spots (R2): then eight, else none**» · «one letter whose partners' marks are nought; it sits on every spot of the ray» → «one letter that sits on a spot and whose partners' marks are nought; then it sits on every spot of the ray *(R2: with the marks alone nought it can have own turning, and sit on no spot)*» · «each place becomes its push; each letter turns its sign, no spot does» → «on the clock's middle line each place becomes its push *(R2)*; each letter turns its sign, no spot does» · «light's letters do the same (twistors, recalled). New to me is 638 with its sheets.*» → «light's letters do the same (twistors, recalled), in a bent bulk of five too (READ, 1607.03763, eq. 2.10 to 2.13; R2). New to me is 638 with its sheets.* *(R2) J has to be the same for all spots: with unlike ones light-joined spots have no letter in common (Lean, `lemmas/Check16b908.lean`).*» · «**So the bend's size is what gives the other» → «*(R2) In a flat bulk all spots have one and the same second hand (exact).* **So the bend is what gives each spot its own other» · «gravity's wave not shown in it ¦ exact, unseen ¦» → «gravity's wave not shown in it ¦ exact as a limit, in no true state (R2); unseen ¦» · «light's at 6, gravity's at 7 (exact to twelve steps up, b20;» → «gravity's at 7, and light's at 6 if the two are of unlike sorts (R2) (exact to twelve steps up, b20;» · «- **Theorem** [H]. *If a whole» → «- **Theorem** [H], *for a limit, not for a true state (R2)*. *If a whole» · «*685 had energy alone; there two could share nothing.* **It holds for any thing, not just the sixteen.**» → «*685 had energy alone; there two could share nothing.* **It holds for any thing, not just the sixteen.** *(R2)* **In a true state, one whose weights add up to one, all 36 nought says the opposite: each part alone has them nought, and shares nothing that they move.** *How near one comes, for a set and its twin: the 22 moves that come round nought exactly, at any finite share; each of the 14 open ones keeps a spread of 2ħ in the squeezed state, and in every true state their squares add up to 18ħ² or more (exact, `lemmas/check_bulk16_908.py`, q16, q17). What is firm in true states is the turns: if a whole has no own turning, a part that has some shares log₂ of its kind's size at least, one bit for half a turn in our sky, sheets in (exact, q21).*» · «**This is "all motion at once":**» → «**This is "all motion at once", taken to its limit (R2):**» · «*As ties the 36 make the share; as moves they lead from any such share to any other.* That is M's sentence.» → «*As ties the 36 ask for the share (as moves they never make one: `SHARE36-902.md`, E1a; R2); as moves they lead from any such share to any other.* That is the form of M's sentence. *(R2) Not in one whole at one time, though: with all 36 ties in force one address is left, up to marks; after a move of the one part alone 8 totals or more aren't nought (exact, q20).*» · «*(ii)* It is endless: no finite amount.» → «*(ii)* It is endless: no finite amount, no true state; and no law asks for it, for a bulk that has the 36 keeps its totals (2; R2).» · «the list; the two sixteens. **Deduced:**» → «the list; the two sixteens, as a limit (R2). **Deduced:**» · «Gravity can't be built from sixteens, in any number. As a thing, the sixteen is a stir in it, not the whole. It fits» → «Gravity can't be built from sixteens that all run one way. The sixteen is a stir in the bulk, not the whole. It fits» · «back, that share fully. The 36 lead» → «back, that share fully; no real state gets there. The 36 lead» |

**For M, in plain words.** Your guess holds in one exact sense: the sixteen pairs are the letters of the bulk's own
light. Every spot, ray and length can be spelled in them, your plane and walls included. But most of what the letters can
spell is no place in the bulk, and gravity isn't spelled in them. So the bulk is written in the sixteen, not made of
them. The fine sentence about two sixteens that share everything has to be weakened. It is a limit. No real state reaches
it: some push is always left over, never less than a fixed amount. That fits your law of no rest, as far as such pairs
go. What is firm is small: if a whole doesn't turn, any part with half a turn shares at least one bit with the rest. That
holds with your plane and walls in. It says nothing yet about n.
