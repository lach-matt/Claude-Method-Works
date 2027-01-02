# A field on our plane, brought up slowly, with a hole there: the run with the clock on (item 1101)
*[A helper's page, 2027-01-02. Second reader: `CHECK-SLOWRUN-1101.md`, `check_slowrun_1101.py`; corrections worked in
and marked (Q2).]* `slowrun_1101.py` (own code; 13 tests, 14 broken copies, all caught; runs in pieces under a minute,
kept in the table), `SLOWRUN-1101.tsv`. Pairs of numbers: ℓ = 0.667 nm, an example; 10.607 µm; 1.4e28 bits (Q2).
**Words.** *r*: the hole's radius. *Beat*: r/c, 2.3e-26; 5.9e-25 s. *N*: beats in which the field comes up. *Room*: the
area of the edge. *The record's fields*: 2.9e23; 9.1e19 T, what the fewest lines that END in the hole make at its edge,
used here as an even field far off. By the record such lines make 2.9e23 to 4.2e23; 0.9e20 to 1.3e20 T there, and an even
field kept up far off holds as well with 1/1.764 of it, 1.6e23 to 2.4e23; 5.2e19 to 7.5e19 T (Q2). *e*: the field's
weight against the hole's, 16πG₅·(energy in a m³)·r/c⁴ = 6.5e-17; 2.6e-18 for them. *Parts*: ripples on the
three-sphere, by number L.

**The answer.** *Yes, in the run the slow rule holds: field on the plane, hole answering, first order in the field's
weight. Our plane's own weight is not in the run. For the room `SLOWPROOF-1101.md` has it at this order, if the hole
rests steadily on our plane. That it does isn't shown, so the question isn't closed (Q2).*
1. **What the hole takes in falls as 1/N,** up to N = 3,000 and for three ways of switching on. At 1,000 beats it is
   the wall rule (8π/3) r⁴ B'²/(μ₀c) to 2 in 1,000 or better. 98, 94, 22 and 0.19 J of `PLANE-1089.md` come out again.
2. **The wall rule is no ceiling.** At 10 beats the hole takes 16 to 41 in 100 more. The most, for an even field, any
   switching and any N, is **2.10 times the rule** (computed; proved by a machine sum in `SLOWPROOF-1101.md`) (Q2). That
   is for waves from all round. From magnets far off on one side it is up to twice as much (Q2).
3. **The edge stretches and settles.** Its broad part is within 1 in 100 of the still value 20 beats after the field is
   up, later 2 in 1,000. Brought up in 10 beats or fewer it overshoots: to 1.9 times at 1 beat, 1.24 to 1.62 at 10, by
   the switching; at 30 beats 1.04 (Q2). Field off: round again; the room won stays.
4. **Each strip of the edge grows by what runs in there, and by nothing else** (exact at first order, every part).
5. **The shear's own room** is 0.15 e²/N times 1.3 to 2.4 by the switching: 3.5e16; 9e17 times less than what runs in.
6. **Off the plane** a field that lives on our plane only pulls a hole back. At the largest ℓ an even one of 5.4e19 T
   just makes up for the push that slides a bare hole off. *(Q2)* It *holds* the hole, against the hole's own warmth and
   through a write, from **7.5e19 T** on, if it is up within some 1e9 beats, 6e-16 s, and for as long as it is kept up.
   That is the hold by lines that only run through, which the record has (1005, 1020, 1038), and no second one.

## What goes against it, strongest first
1. **Our plane is there as the place of the field, not with its own weight.** Its push and the bulk's bend are left out
   of runs 1 and 2. By size they are r/ℓ = 1e-8; 1.7e-11 (as in `PLANE-1089.md`). Terms with both the push *and* the
   moving field have not been run. That is the very step M asks for. *(Q2)* For the room the sister proof shows it: at
   first order the push adds nothing. For the shape, and for the hole's resting steadily there, it still rests on sizes.
2. **First order only.** The shear's room is the one piece of second order done; the rest of that order is not. *(Q2)*
   It is 30 eps² where the proof took 20 (eps: its measure, e = 14.1 eps); its «8 eps» is then some 12 (estimate).
3. **A mirror** in runs 1 and 2. Run 3 is a linear law with the force worked out, not the full equations.
4. **The field comes as even waves from far off,** with no maker, and no wave of gravity comes with it: a choice.
   Starting 30 r out and not 10 r moves the shear's parts at N = 10 by 1 in 100, and the energy by less than 1e-5.
5. *No glow.* With it the hole loses more than the field gives from some 4e5; 1e5 beats on (`PLANE-1089.md`).

## Method
- **The field** (run 1): Maxwell's law on the plane's own shape, −f dt² + dr²/f + r² dΩ₂, f = 1 − r_h²/r². *By clock*:
  time slices that cross the edge, fourth-order steps in r, exact steps in time. *By frequency*: each wave alone from a
  series at the edge outward, then all waves summed. Neither uses the other.
- **The hole** (run 2): Einstein's small changes round the five-direction hole, derived here and checked in exact
  fractions. They come down to one wave for each part, with the field's push as source. Without a source the wave law is
  print's (hep-th/0308128). *Two codes,* the second in the outside observer's time with the source written anew: they
  part by 2e-4 at N = 10, and by less the finer the steps. The edge is traced by its light rays, back from the end.
- **Checks:** what runs into a ball of 3 r, less what stays there, is what the edge takes (0.64684 both). Slow waves:
  share swallowed 16/9 (ωr/c)⁴, and 4/9 for a hole of four directions, as in print (hep-ph/0212199, eq. 55, n = 1, 0).

## Run 1: energy into the hole
In joules for 2.9e23; 9.1e19 T, then over the wall rule, by frequency. *Smooth*: no kink; *very*: smooth to all orders.
These two are steeper in the middle: for the same N the rule itself gives 1.20 and 1.96 times the ramp's.
| N | even ramp, J | ramp | smooth | very | smooth, by clock |
|---|---|---|---|---|---|
| at once | 97.6; 0.153 | – | – | – | – |
| 1 | 93.5; 0.146 | 0.487 | 0.412 | 0.256 | 0.412 |
| 3 | 72.2; 0.113 | 1.127 | 1.046 | 0.715 | 1.046 |
| 10 | 22.3; 0.035 | 1.160 | 1.348 | 1.415 | 1.348 |
| 30 | 6.8; 0.011 | 1.056 | 1.061 | 1.143 | 1.061 |
| 100 | 1.95; 0.0031 | 1.017 | 1.007 | 1.016 | 1.007 |
| 1,000 | 0.19; 3.0e-4 | 1.0017 | 1.0001 | 1.0002 | 1.0001 |
| 3,000 | 0.064; 1.0e-4 | 1.0006 | 1.0000 | 1.0000 | 1.0000 |
- *On and off again:* twice as much from N = 10 on (to 8 in 100). Up in 1 beat and at once down: a fifth of that.
- *Uneven fields* (l = 2, 3): at the edge 1 and 8/15 of r^(l+1) far off (exact), and 1/N too: 1.005; 1.004 at N = 100.
- *A hole of four directions* goes to the same law more slowly: 1.10 at N = 100, and its most is 17 times the rule.
- *Finer steps, N = 10:* off by 2e-5, 6e-6, 2e-6, 6e-7 at most, for steps of 0.12, 0.09, 0.06, 0.045. *The kinked ramp
  by clock* is 0.2 to 0.5 in 100 low from N = 100 on and mends slowly: wide steps far off blur the kink.

## Run 2: the shape and the room, smooth switching
Stretch of the circle that runs along the lines and our plane, broad part (L = 2), over its still value, 0.2222 e.
| N | its most | field just up | 5 beats on | 10 on | 20 on | shear's room × N, lowest parts |
|---|---|---|---|---|---|---|
| 1 | 1.91 | 0.05 | 1.79 | 0.91 | 0.995 | 0.129 |
| 3 | 1.84 | 0.29 | 1.38 | 1.006 | 0.992 | 0.335 |
| 10 | 1.33 | 1.26 | 0.94 | 1.006 | 0.998 | 0.286 |
| 100 | 1.004 | 1.004 | 0.999 | 1.000 | 0.999 | 0.1311 |
| 1,000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.1306; from the still shape alone 0.1307 |
- *Last column:* in e²·∫((s²)')²dx, s the switching from 0 to 1. Per beat 1/N², in all 1/N. All parts: 0.148.
- *Parts up to 8, N = 30:* 0.2820 e in the run, 0.2822 e still. All parts, still: **0.3148 e**, `PLANE-1089.md`'s 0.31.
- *The waist* (round the lines, on our plane) moves by 0.034 e at most on the way (N = 1), and ends unmoved.
- *Room of three parts (L = 2, 2, 4), N = 10,* from the shape and from what ran in: −0.06864, −0.06863; −0.10980,
  −0.10981; 0.02615, 0.02615 e; the whole edge 0.0686 e both ways. *(Q2)* Parts, not strips: no strip loses room. In
  this order the room is 8πG₅ δE/κ, no more.
- **To mend in `PLANE-1089.md`:** «circle over the poles off our plane −0.31». *(Q2)* Two circles go off our plane. The
  one **across the lines** changes by **−0.196 e** for all parts (−π/16 to 9 digits; −0.22 is the broad part; that
  page's own code gives −0.195 up to L = 12). The one over the field's poles doesn't change at all. So «flatter off the
  plane by the same share», there in the answer, goes too: by 0.62 of that share, across the lines only. «2/9» is 8(1 +
  8 ln 2)/(75π) = 0.22223: no harm.

## Run 3: pushed off our plane
- On a plane shifted by d each bit is pulled back by 2 B_r² d/r⁴ (B_r: the field straight at the hole), never pushed.
  In all 224π/45 · B² r d/μ₀: worked out here, and then found in the record too (`CHARGES-1005.tsv`, `EMLINES-1020.md`,
  `CHECK-FARADAY-1038.md`) (Q2). *(Q2)* Exact at first order in d for any field on our plane, moving ones as well; for
  an even one also at every d tried, and far off the pull stays the same. It is the field's weight that pulls. The
  hole's own answer stays nought (1038). The field's makers aren't counted, and light of the whole bulk wouldn't pull.
  Half of the pull comes from within 1.5 r. Lines cross the edge, as any still field's do; none has to end there.
- Per beat²: hold by the bend 1.1e-16; 2.8e-22. Our plane's own push 1.2e-17; 4.7e-19. Field 3.4e-17; 1.3e-18.
- At 0.667 nm the hole stays anyway, if our plane is under 5.5e-22 to 7.4e-22 m thick and its sides are alike to 1 in
  7e11 (record) (Q2). At 10.607 µm a bare one goes, by a factor 2.7 in 1.5e9 beats; 9.1e19 T up in 1e6, 1e8, 1e9, 3e9,
  1e10 beats lets it get to 1.000, 1.001, 1.12, 2.0, 22 times its first distance. *(Q2)* Begun where its own warmth has
  it, 1.2e-5 r off, it is still caught if 7.5e19; 9.1e19 T is up in 6e9; 8e9 beats.

*(Q2)* At the largest ℓ, 1.4e28 bits; how deep the hollow is, in quanta of the hole's warmth (a write asks 62):
| even field, T | 5.4e19 | 5.5e19 | 6e19 | 7.45e19 | 9.1e19 |
|---|---|---|---|---|---|
| depth | 0 | 0.2 | 5 | 62 | 250 |
- *(Q2)* All this takes our plane as 2.1e-20 m thick (the record's «strength one»). At 4e-20 m, the most that colliders
  leave, it takes 1.0e20 T to make up for the push and 1.2e20 T to hold; the known particles may add 1 in 10 (record).
  As the hole glows away the field has to grow as 1/r. Taken away, its lines are gone in some 30 beats (record) and the
  slip begins again. Both sides have to pull alike, to some 1 in 4e11 for the fewest lines (record).
## What it can't show, and sources
That the hole rests on our plane to begin with; what the plane's weight does beside a moving field; second order but for
the shear. *Least sure:* the plane's own push (`BEND-887.md`), that is, how thick our plane is (Q2). READ:
hep-th/0308128, eqs. 3.6 (p. 9), 4.12 (p. 11), 5.25 to 5.43 (pp. 18 to 22); hep-ph/0212199, eq. 55 (p. 12);
`PLANE-1089.md`, `CHECK-PLANE-1089.md`, `BEND-887.md`.

**For M, in plain words.** We let the clock run. A field on our plane comes up, fast or slowly, with the hole there. Ten
times slower, ten times less goes into the hole. It gets a little longer along the lines and stays so. Its room grows
only by what falls in. Take the field away, and it is round again. If the hole slips off our plane, the field pulls it
back and never pushes. At the largest ℓ that is enough from 7.5e19 T on, for as long as the field stays; it is the hold
by lines that we had already (Q2). Still missing: our plane's own weight in the same run. For the room the proof has it,
if the hole rests steadily on our plane; that it does, nobody has shown (Q2).
