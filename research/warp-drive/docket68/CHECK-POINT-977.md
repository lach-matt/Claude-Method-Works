# Second reading of POINT-977 and INOUT-980 (items 977, 979, 980)

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named). Elsewhere the word means light's pace. (`LIGHTKINDS-1033.md`)]*

*[2026-12-29.]* I wrote neither. `lemmas/check_point_977.py` (k01 to k32, own code; 26 broken copies caught);
`lemmas/CheckPoint977.lean` (core, 8 theorems; 6 false copies refused); `CHECK-POINT-977.tsv`. Theirs all run clean.
String, twin and fit I had summed before I opened the pages, the rest after. READ: opened by me. 441, 746, 908, 971, 982
hold; one arrangement a sum. LAW, PLAIN, KEPT, LINES ...: as in 971's checks.

**The answer.** *Both pages are right in their main exact parts; each sells one gain that isn't there.* **POINT-977:**
26 rows stand and not 28. Z1q and Z1t want the bend. G0s stands past its lowest order only with a premise that the page
doesn't name, and five more rows lack one. The string theorem holds, with fuller premises. One of the three sentences
for M says both too little and too much. **INOUT-980:** in/out is time inside a hole, exactly. But its new law, "each
beat is a step in or a step out, and none is the last", doesn't bring the watch out: a room can swing in and out for
ever. So both counter-worlds stay, and M has nothing to choose there.
## 1. POINT-977: what falls or changes, strongest first
1. **Row Z1q falls back to the bend** (k06; Lean `q_under_one`). "Our plane is q = 1" doesn't follow from our sky's slow
   growth. The growth fits the push to the slope *beside us*. The row's 8πG is the bulk's gravity times that slope, and
   ours is the bulk's over the whole *room*. They agree only if one bend runs all the way in. *Counter-case,* nothing
   below nought: like sides, a slope that doubles where gravity is half ours. The sky is as flat, the push as well
   fitted, and q is 0.75.
2. **Row Z1t falls back, too** (k08). It is a row of the *wide* end, and IN/OUT speaks of the small hole. A wide hole
   disturbs what bends the way in, and then light on our plane meets more than nought, at second order. At lowest order
   POINT and LAW do. *And "the other 21 go by 971's trace"* isn't so for Z1q, Z1t, M1, E4r: there they stand "with the
   bend" (k30).
3. **G0s: 972's check was nearly right.** The near sum is the same at each order. But what the far cloud sends back must
   have one answer, too, and it has if no wave of the cloud's own fields lies below nought. If one does, sin(qr)/r
   stands still, is smooth and dies away, and the hole isn't alone (k09). *So: lowest order as it stands; all orders
   with STEADY, "no wave of the cloud below nought".*
4. **Premises left out** (k31). *H1:* KEPT, for it says "holds". *FAR:* LAW in the bulk; and round a hole that ends in
   the depth light gets out from some way off, not from the face on (k10: face 0.50, light from 0.71). *E1u:* if there
   is a bulk, LAW, SIDES and IN/OUT as well. *O3gs, E1us:* LINES rests on a bulk filled with magnetic charge (L173), and
   IN/OUT has nothing but gravity there. Both hold only if it weighs like a mere constant (`CHECK-971-AC.md`, 9). *Under
   all:* our four ways alike at every depth.
5. **B5a, B5cs, B5c stand by PLAIN, not by POINT.** POINT alone allows them turned round: one place, one wave, far
   reach, and a push below nought (k07; Lean `point_allows_push_below`). With "what makes our plane is plain, too",
   itself a premise (660), they are B5b said again.
6. **"Nothing is softened unsaid": two are.** M1 and E4r hold "as measured" for holes 0.2 mm wide or more: over 1e62
   bits (k12). A body's wide hole is 1.2e-21 m, 4e16 times under where Einstein's law is measured.
7. **The string theorem is right, and Krein's string rightly used** (k02; READ, 1409.0139, p. 1, 16, 22). *Its premises,
   whole:* one way; like sides; our four ways flat and alike at every depth; Einstein's law along the way in, nothing
   added; weak and still weights; the list exact, down to no distance at all. *Not needed:* "no end", for the string has
   its end in it; and "none below nought", which follows. *At most* one shape, as far in as gravity's wave can go.
8. **"Each such world has one like-sided twin (exact)": not for two wide ways or more** and a sharp place. Krein's
   condition is that a sum has an end (READ, p. 22, 7.3), and there it has none (k04); the page's proof cut the sum off.
   So "however many" falls.
9. **"What lies at depth a shows at size s only by e^(−2a/s)"** is right for waves of that length and wrong for a list
   by distance: there it goes by a power, 2.4 in 1000 at a fifth of the depth, 52 times more (k05; a flat way). And the
   "second plane" that was found is a layer with twice the room (p11), no push.
10. **The fit** takes for granted Einstein's law, one way, like sides and an even, empty bend beside us.
11. **Told twice:** the words are print's (two opened again), the grades fair but for one: *proved* is that *some* crowd
    gives the same pull; that it is a strongly bound one is the guess. "No help for so small a hole": right. *And* known
    kinds alone make gravity a little stronger close up (k13), so the premise needs a size: deeper than 3.0e-20 m for a
    body.
12. *Small.* A push of its own is a kink along one way; at a point of two ways or more it is a spike. The ten numbers at
    a spot are the *measure*; the shape is the bend, twenty (k01).
## 2. The three sentences for M (POINT, section 7)
- *What a universe is.* The first half is clean, and goes with 851. "Two that are alike in all of it are still two" is a
  claim, M's own 809: put it beside.
- *The premise.* By its letter it is another claim than POINT with IN/OUT (Lean `sentence_too_weak`, `_too_strong`). It
  leaves out that the axis is wide and empty and that gravity still reaches far. And "one axis more" shuts out three,
  against 959 and M's 611, "relative to me as a 4D object it is 5+3".
- *The opening.* "In a world where" is an if. M, 955: "i don't prefer conditionals". Better the premise first, named as
  not derived, then the theorem. Whether it may stand there at all (971) is M's.
## 3. INOUT-980: what falls or changes, strongest first
1. **The law of 2, 2 doesn't do the work** (k22; Lean `busy_and_never_out`). Sizes 1, 2, 1, 2 … have no idle beat and no
   last one, and never come out. The page has this room itself, at (c). So "nothing stays behind", "one law in two
   halves does the work of three sayings" and "one counter-world, not two" fall. *And QB's own mean turn breaks it:* a
   beat laid evenly across it is idle (k21; Lean `even_turn_has_an_idle_beat`).
2. **At the turn in/out is neither a way nor time:** the page's own number is nought there, for that one moment.
3. **"No moment is the last" is weaker than QB's premise: yes.** In whole beats it is "the watch never stops", one of
   QB's three sayings; such a watch can still lose (Lean `never_stops_can_lose`). None of the four roads gives the turn;
   (c) is a true exchange. The counter-cases are lawful.
4. **982.** Neither page names it to say no. *But INOUT's strongest "against" leans on it unsaid:* the rule in print is
   for a whole that one now lays down, "globally hyperbolic", and a now without end (READ, 2501.17910, p. 4). 484 would
   grant the first; by 982 nobody leans on it: an if, no bar. *What stands:* if one now lays down the whole, goes on
   without end, and heat's law holds all through, there is no turn. *"A charge still makes one"* is Einstein's law
   alone; in ours the turn comes first, under 4e8 lines. Its spins in eight directions are right (k25).
5. **"The light gets here later"** only if sent from nearer than 16.4 billion light years; else never (k24).
6. **"An empty inside idles only with a constant":** right. But ours carries lines, and with a field's lines a size that
   stays is lawful with none (k26). *Small:* "Tide × (time left)⁴" is the bend squared.
## 4. Between the two
- *5 + 3 and 4 + 4:* the pages agree. In/out as depth: five and three. As time: our four, and four hidden with the depth
  among them. POINT's "perhaps" can go. 36 = 15 + 15 + 6 = 10 + 16 + 10 (k28). Neither page leans on the other.
- *One word, two things.* **In:** down the depth (POINT), toward the hole (INOUT); for one who comes to our hole along
  the depth these are opposite. **Size:** a sphere's or a change of ruler (INOUT), a distance (POINT).
## 5. What stands
*POINT:* light nine, clock one; found, not made; unlike sides can't be told; the height's table (k14); the kinds; POINT
is weaker than L088. *INOUT:* the way in is time from the face on, black and white; the empty hole's order; only the
sign is free; 0.75 and 0.816; a step and a change of size are one move for the even bend, in depth as in time, exactly
(a plane or matter breaks it, our sky is 0.45 off); that either *is* size is print's guess; no row moves.
**Least sure:** STEADY as the only thing G0s lacks; FAR close in on a bent way; the filling of 1.4.
## 6. The 28 rows
| row | the page: on | my word | what I'd add or change |
|---|---|---|---|
| B5a | POINT | stands, by PLAIN | what makes our plane is plain (660); POINT does nothing in it |
| B5cs | POINT | stands, by PLAIN | the same for n's plane; NPLANE |
| B5c | POINT | stands, by PLAIN | the same; 971 had no PLAIN here |
| G0s | POINT, IN/OUT | stands, one premise more | lowest order as it is; all orders with STEADY |
| FAR | POINT | stands, one premise more | LAW in the bulk; "far enough out" for a hole that ends in the depth |
| FARs | POINT, IN/OUT | stands | own sum, any slope beside us |
| E1u | no bulk | stands, one premise more | with a bulk LAW, SIDES, IN/OUT besides LINES, STAY |
| B4a | POINT | stands | FLAT, named |
| B7 | POINT | stands | STATE, NPLANE; without 484 |
| H1 | POINT, IN/OUT | stands, one premise more | KEPT, for "holds" |
| H2tu | POINT, IN/OUT | stands | LAW |
| O1bs | POINT, IN/OUT | stands | LAW, TURN (well inside) |
| O1cs | POINT, IN/OUT | stands | the same; with n's glow counted L186, as the page says |
| O2 | POINT, IN/OUT | stands | LAW |
| O3gs | POINT, IN/OUT | stands, one premise more | the magnetic filling weighs like a constant |
| Z1q | POINT, IN/OUT | **needs the bend** | without "our plane is q = 1", and with G for the bulk's times the slope: stands |
| Z1ts | POINT, IN/OUT | stands | LAW |
| Z1t | POINT, IN/OUT | **needs the bend** | at lowest order on POINT and LAW |
| Z2rs | POINT, IN/OUT | stands | LAW |
| Z3bs | POINT, IN/OUT | stands | LAW, TURN, BELL |
| Z3q | POINT, IN/OUT | stands | the same, with 1.4 |
| B1 | POINT, IN/OUT | stands | LAW |
| B2ts | POINT, IN/OUT | stands | LAW |
| E1us | POINT, IN/OUT | stands, one premise more | as O3gs |
| E4rs | POINT, IN/OUT | stands | LAW |
| M1s | POINT, IN/OUT | stands | LAW |
| M1 | no bulk | stands, narrower | 0.2 mm wide or more, or Einstein's law far closer in; its clause on the corridor asks for QB |
| E4r | no bulk | stands, narrower | the same width |

*So:* 6 on POINT, 17 on POINT with IN/OUT, 3 with no bulk needed: 26. The bend: 9. Only with no bulk 3, no 31, as told.
## 7. Words to change: carried, all 45 in `WORDS-977.tsv`

**For M, in plain words.** Both pages hold in the main. From the bulk your universe is one place on gravity's wave, and
its height there tells its gravity and its clocks. Inside a hole in and out are time, exactly. Three things change. 26
rows stand on your picture, not 28. The last premise offered to you says one axis more; your count has four. And the
other page's new law for the turn doesn't work: a room could swing in and out for ever and never let anything go. So the
turn stays unproved. A rule in print stays against it, but only as an if: it needs one moment that settles all the rest,
and by your word on the Cauchy horizon we don't lean on that. By itself neither picture gives a row solid ground.
