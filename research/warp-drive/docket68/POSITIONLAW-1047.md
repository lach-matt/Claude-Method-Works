# What law of gravity the people of a position find, by their own clocks and rulers (item 1047, R2)
Second reader: `CHECK-RELATIVITY-1047.md`; its corrections are worked in, marked (Q2).

*[A helper's page, 2027-01-01.]* `lemmas/positionlaw_1047.py` (own code, q01 to q19; 19 broken copies caught, 4 s);
`lemmas/PositionLaw1047.lean` (core, 12 theorems, no axiom of ours; 10 false copies refused; **[L]**);
`POSITIONLAW-1047.tsv` (32 positions, 16 readings each). My own derivation came first (not seated), then the
record, then print. READ: opened by me; *record*: docket68. 746, 908, 971, 982, 991, 992 hold; one arrangement a sum,
held fixed for it. *Given:* WORLD, and Einstein's law in the bulk (LAW). Pairs: ℓ = 0.667 nm, an example; 10.607 µm.
**Words.** *Own*: read by clocks and rulers that stay on that plane. *x*: the pace of n's clocks over ours, by gravity's
one wave; *folds* e: x = 1/e^e. *Top*: a plane from which that wave fades on both sides. *Leaning*: it grows on one
side, toward a stronger plane. *Held, loose*: something keeps the plane's distance from the other planes, or nothing
does. *s*: how steeply the wave climbs on the near side over how steeply it falls on the far side. *Strength*: G, in
m³/kg s², by own units.

**The answer.** *Yes, one set of equations serves every position, each time in that position's own units. But a position
has two strengths of gravity, not one:* **G_w, with which the wave answers (it turns light), and G_s, with which a whole
even sky answers to its own matter. Bodies draw each other with (4 G_w − G_s)/3.** Einstein's law holds there just when
the two are one number. That is so at every top, its two sides alike or not, if no loose plane is near, and wherever a
plane is held. It isn't so on a leaning plane that is loose: deep down its people find the law that Nordström wrote down
in 1913 (recalled), and not Einstein's. A few pure numbers part the kinds of place. How deep one lies shows in two
things only: in gravity measured very close up, and, on a loose plane, in how little light bends.
## What goes against it, strongest first
1. **Much of it was on record or in print.** The plane's law is print's (READ, gr-qc/9910076, eq. 17 to 22; mine is the
   same, sign for sign). That a loose plane draws bodies with 4/3 and turns no light, and that its sky answers with −4
   times ours, is the record's (807, X1). *New here:* the two strengths in one equation for all planes on one way; the
   tie between the three readings; that its deep end is Nordström's law; how far down Einstein's law ends for a held
   plane; holes.
2. **The law doesn't close on the plane.** What comes in from the bulk (E_ab) can't be foretold by who lives there
   (exact; READ, same, p. 4). In the far law only one part closes, each plane's own R.
3. **Who holds a plane isn't known** (KEPT, KIND). Every «held» here stands on that, and on a holder that weighs next to
   nothing; and a hold of short reach isn't the same as one of long reach (equation 5).
4. **Worked for one wide way.** The 18 positions past a wall are an example only (971). Held, they're alike by 996's
   law; loose, and how near the law holds there, isn't derived.
5. *Two of my first guesses fell:* that the law fails nearer than ℓ at every place (deep down and held it fails much
   farther out), and that the shape of each test is the same at every place.
## 1. The equations
*Once for all:* signs (−,+,+,+). q_ab: the plane's own shape, so own clock and own ruler. κ = 8πG₅/c⁴, in m²/J. λ: the
plane's push; τ_ab: its matter, both J/m³. L5: the bulk's constant, which may differ from side to side, L: a sky's, both
1/m². K_ab = ½ ∂_n q_ab: how the plane lies bent in the bulk, 1/m; n: off the plane. T_ab: what else is in the bulk,
J/m⁴. [ ]: one side less the other; a bar: the mean of both.

    (1) NEAR, for any plane, any sides, any matter, at a point (exact, q01 to q05)
        G_ab = −½ L̄5 q_ab − (κ²λ²/12) q_ab + (κ²λ/6) τ_ab + κ² π_ab + Q_ab(K̄) − Ē_ab + (2κ/3)(T̄_ab + (T̄_nn − T̄/4) q_ab)
        π_ab = −τ_ac τ^c_b/4 + τ τ_ab/12 + q_ab (3 τ_cd τ^cd − τ²)/24 ,   Q_ab(K) = K K_ab − K_ac K^c_b − ½ q_ab (K² − K_cd K^cd)
        K̄^ab (τ_ab − λ q_ab) = −[L5]/κ + [T_nn] ,     D^a τ_ab = −[T_bn] ,     E^a_a = 0          (bend alike on both sides: K̄ = 0; [L5] = 0 = [T_nn] is one way to it, Q2)
    (2) FAR, all planes i on one wide way, for what is wider than the near edge of section 2 (exact to lowest order, q06 to q10)
        g_i = x_i² g :  one sky told in each plane's own size; x_i may change from place to place and in time
        R[g_i] = 4 L_i − (8πG_s,i/c⁴) τ_i                                                  each plane by itself, its own matter only
        Σ_i x_i² { (G_ab[g_i] + L_i g_i,ab)/G_s,i − (8π/c⁴) τ_i,ab } = 0                       one for all planes together
        c⁴/(8πG_s,i) = (ℓ₊ + ℓ₋)/2κ ,     1/G_w,i = Σ_j (x_j/x_i)²/G_s,j ,     L_i = (8πG_s,i/c⁴)(λ_i − the push that fits)
        ℓ₊, ℓ₋: how far the wave reaches off the plane on either side; below nought on a side where it grows
    (3) HELD, each x_i fixed: Einstein's law, with one strength
        G_ab[g_i] + L g_i,ab = (8πG_w,i/c⁴) { τ_i,ab + Σ_j≠i (x_j/x_i)² τ_j,ab }             the others' matter weighs here unseen
        held beside our top:  G_w = x² G ,   L_n = L/x² ,   our matter counts 1/x⁴ times as dense by their units
    (4) LOOSE AND DEEP, x → 0 :  R = 4 L_n + (8π|G_s|/c⁴) τ ,  q_ab = (one number a place) × flat        Nordström's law
    (5) WHAT TWO WEIGHTS FEEL, distance r, if the hold's own wave reaches Λ:  φ = −(m/r) { G_w + ⅓ (G_w − G_s) e^(−r/Λ) + near part }
        near part, top, like sides:  ⅔ G (ℓ/r)² ;     leaning, deep:  (5/2) s³ G (ℓ/r)⁶ , no x in it ;     r far under ℓ:  (4/3π) G₅/r
- *Why two.* A weight on a plane does two things: it stirs the wave, and it bends the plane in the bulk. The wave's part
  has a third of the trace, the plane's own bending makes up the rest. At a top the two come out as Einstein's half
  (exact; READ, hep-th/9911055, eq. 23 to 25, and both its planes come out of (2), q07). Leaning, the bending has the
  other sign.
- *Three roads to (2):* the jump across a plane; the whole wave in the bulk by its own functions (agrees to 5e-6 on six
  planes, q10); two growing planes with heat between them, each by its exact law (the sum closes, no plane by itself
  does, q09). In one plane's words it is print's law with one more field, with the same function (READ, hep-th/0207029,
  abstract; q08).
- *Unlike sides:* the number before τ_ab in (1) isn't the strength felt. It is (ℓ₁+ℓ₂)²/4ℓ₁ℓ₂ times too great (1.125 at
  two to one), and the plane's own mean lie, K̄, takes it back. *(Q2: E_ab can't: it has no trace, and in an even bulk it
  is nought while the surplus is there.)* Felt is 2κ/(ℓ₁+ℓ₂) (exact; READ, hep-th/0105091, eq. 67, the same).
- *The near part* (computed, its number read off, not proved) agrees with the program of 853's second reader at three
  places.
## 2. Where it holds and where it fails
*By n's own metres and kilograms; gravity over ours. s = ½ for the leaning ones. «Near edge»: nearer than that weights
don't draw each other by Einstein's law. «Dense edge»: 2λ/c², over that the square of the matter leads.*

| position | law there | light; bodies; whole sky | own sky's e-fold, years | near edge, m | dense edge, kg/m³ |
|---|---|---|---|---|---|
| **1.1** home; **z(n), a(n)** *(their matter differs, gravity doesn't)* | Einstein's | 1; 1; 1 | 1.75e10 | 6.7e-10; 1.1e-5 | 1.4e45; 5.7e36 |
| **c(n)** = 2.2, held | Einstein's, and we weigh there | 1; 1; 1 | as ours | as ours | as ours |
| c(n) if loose | neither: space bends half as much as clocks | 1; 4/3; 0 | its own | as ours | as ours |
| **d(n),** a top with a bend of its own | Einstein's | ½; ½; ½ | its own | 1.3e-9; 2.1e-5 | 7e44; 3e36 |
| d(n) by depth, held | Einstein's | ½; ½; ½ | 1.2e10 | 6.2e-10; 9.8e-6 | 7e44; 3e36 |
| d(n) by depth, loose | neither. *It would show with us: light over bodies 0.96 here, so it is shut out (Q2)* | 0.57; 2.10; −4, over what our top has by itself | its own | 2e-9; 3e-5 | the same |
| **1.2** | Einstein's | 1e15, all three | its own | 7e-25; 1e-20 | 1e60; 6e51 |
| **1.3** | **Einstein's for the whole sky only;** weights draw five-way at every size that light can have crossed | 4e-44 | its own | 1.8e34; 2.9e38 | 54; 2e-7 |
| **2.1,** 13 folds, held | Einstein's | 5.1e-12, all three | 4.0e4 | 4.2e-8; 6.7e-4 | 7e44; 3e36 |
| **2.1,** loose | **Nordström's** | 5.1e-12; 4/3; −4 | its own | 2e-9; 3e-5 | the same |
| **2.3,** 50 folds, held | Einstein's, in a sky 3.2e4 m wide | 3.7e-44, all three | 3.4e-12 | 0.0095; 151 | the same |
| **2.3,** loose | **Nordström's** | 3.7e-44; 4/3; −4 | its own | 2e-9; 3e-5 | the same |
| 3.1 to 8.3, held *(walls as an example)* | Einstein's, from some edge on | x², all three: ¼ at 3.2, 5.2 to 3e-96 at 6.3 | 1.75e10 × x | not derived | not derived |
| a bare place | none of this form (section 5) | – | – | – | – |
- **What is left over at home** (exact sizes): the square term is 7e-43; 2e-34 in a body, 7e-28; 2e-19 in the densest
  star. The leak is 3e-19; 8e-11 at a metre, 6e-37; 2e-28 at the Sun's rim, 2e-71; 4e-63 for the sky. At 2.1, held:
  5e-45; 9e-20 at a metre. *At 2.3, held:* 7e-13 at a metre for the small ℓ; for the large one a metre is far inside the
  near edge.
- **New: a held plane has a last depth for Einstein's law.** The near edge grows as e^(e/3) and the sky shrinks as
  e^(−e). They meet at 61; 54 folds. Deeper, its whole sky still grows by Einstein's law, but no two weights in it ever
  draw each other so.
- **With a loose plane as lit by our own heavy field** (s = ⅓) the numbers are x²; 1; −3: bodies fall just as here, and
  only light and the sky tell the difference (record, p09 of X1; exact again, q17).
## 3. What they would measure
*Twins: the same number of grains, by the same count of own metres, as the Earth, the Sun, Mercury's road. Each row by
n's own clock and ruler. All positions and all readings: the .tsv.*

| test | ours | 2.1 held | 2.1, 2.3 loose | c(n) loose | d(n), own bend | 1.2 |
|---|---|---|---|---|---|---|
| a clock a metre higher gains | 1.09e-16 | 5.6e-28 | 1.46e-16 | 1.46e-16 | 5.5e-17 | the Earth's twin is a hole |
| Mercury's road turns, arcsec a century by count of rounds | 43 | 2e-10 | **−9.6, backward** | 38 | 21.5 | – |
| light bent at the Sun's rim, arcsec | 1.75 | 9e-12 | 9e-12; 7e-44 | 1.75 | 0.88 | – |
| a hole's pull over a star's of like weight | 1 | 1 | **4e-12; 3e-44** *(deduced)* | ¾ | 1 | 1 |
| two holes of 30 Suns: highest pitch, Hz | 73 | no sum | no sum | 73 | 147 | 7e-14 |
| – the same as G_w M × pitch/c³ | 0.0217 | – | – | 0.0217 | 0.0217 | 0.0217 |
| a hole of a Sun's weight: width, m; glow, K | 2,953; 6.2e-8 | no sum | no sum | as ours | 1,477; 1.2e-7 | 3e18; 6e-23 |
| a body's README's hole, radius, m | 8.5e-18; 2.1e-16 | the same | the same | the same | the same | 3.8e-14 |
| Planck length, time; weight, over ours | 1; 1; 1 | x; x; 1/x | x; x; 1/x | 1; 1; 1 | 0.71; 0.71; 1.41 | 3.2e7; 3.2e7; 3.2e-8 |
| sky's growth in own Planck times, 3 (Ht_P)² | 2.9e-122 | **the same** | its own | its own | its own | its own |
| a cold star's most grains | 1.7e57 | 1.5e74 | 1.1e57 | 1.1e57 | 4.8e57 | 5e34 |

*«No sum»: such a hole is narrower there than the near edge, so neither law for holes serves. 2.3 held has no room for a
twin of the Earth. Loose: that holes carry none of the plane's own bending is print's rule for such laws (recalled), not
redone.*
- **Pure numbers that differ:** gravity on one grain beside ħc (5.9e-39 with us), and with it a cold star's count and
  the three tests at twins; the near edge over an atom's width (13; 2e5 with us, 510; 8e6 at 2.1 held); sky's answer
  over bodies' (1; 0; −3); space's bend over clocks' (1; ½; −1); light's strength and the electron's weight where a
  position has its own (2.1, 5.1, 7.1).
- **The same at every position:** light's pace by own metre and clock; each number that belongs to wide holes alone
  (width × glow, highest pitch × weight, bits); on one wave, held, the sky's growth in own Planck times (exact, [L]). *So
  our own measured dark energy is theirs, too, in their own least areas; their sky's edge is x times as far (Q2).*
- **The perfect disguise** (OWNBODY's twin, tried here on six tests, q14): a plane held e folds down whose grains weigh
  e^e times ours reads every number as we do, but *two (Q2):* the near edge lies x^(−4/3) times as many atoms out, and
  its densest stuff lies x^(−4) times nearer the dense edge. At 13 folds a star's is 4e40 kg/m³, past that edge at the
  large ℓ.
## 4. Could they tell where they are? Could we?
- **What kind of place: yes, by three readings and one tie** (exact, [L]): *3 × bodies + sky = 4 × light.* All alike: a
  top, or held. Bodies over light: loose, or a loose plane near. Sky below nought: leaning and loose.
- **How deep: held, only by gravity nearer than the near edge,** or by stuff near the dense edge (Q2)**.** There the
  bulk's own G₅ and ℓ come out, and G₅/(G_w ℓ) is 1 at our top and 1/x² down the slope. A leak that goes as 1/r⁶ tells a
  deep slope, one as 1/r² a top; not far down the two look alike (853). *Loose, light tells it at once:* light over
  bodies is ¾ x² at s = ½.
- *x itself* joins two positions' readings of one thing. From one to another and on to a third it reads the same as
  going at once (exact, [L]), the three told at one place.
- **Us.** Space over clocks is 1 + (2.1 ± 2.3)e-5 (READ, 1403.7377). By the tie our sky's strength should then be the
  laboratory's to 1 + (4.2 ± 4.6)e-5. The newest maps give 0.9920 ± 0.0025 (READ, 2609.40176, abstract). *So that hint
  can't come from a loose plane near us:* light would be off by 175 errors. (914 has the same by another road.) A loose
  c(n) beside us would read ½: shut out. Loose ones from 4.4 folds down stay hidden (the record's number again).
- **So we sit at a top, or we lean and are held stiffly; nothing measured parts the two** (839, 853). By the balances
  alone we could lie some 35; 6 folds down a slope (estimate, scaled from 853's longest way); 839's other limits bite
  sooner.
- *Heat that isn't light* would show a weight or a hole far down the bulk (q04). Under 0.125 of a neutrino's kind
  (record, 646).
## 5. Bare places and unlike ones
- **No plane there:** only the bulk's own law, G_AB = −L5 g_AB. To stay at one depth takes a push of c²/ℓ = 1.4e26;
  8.5e21 m/s², the same at every depth, and what isn't pushed slides off in 3.5e-18; 5.6e-14 s by its own clock (exact).
  Two things a metre apart would part as if at c²/ℓ² = 2e35; 8e26 a second squared. *Who could measure it?* Nobody made
  of charges: no light is there and no atom stands (1031). What gravity alone holds can be there, a hole; it reads
  nothing. What an eye moving with the bulk would read is R1's.
- **Where weight crosses,** as at an open white face: D^a τ_ab = −[T_bn], so its people find energy gained or lost from
  nowhere.
- **Light with a pace of its own** (807, on the table): then the law has a clock in it and one more term, (1 − k²) ×
  shear², and they'd find gravity's waves 1/k times as fast as their light (record, `CHECK-EQNS-807.md`, 7). I didn't
  redo it.
- **Another arrangement** (820, 948): the same equations, with its own reaches and κ; no x ties it to us.
## 6. What it does for the rows and premises
| row or premise | whose clocks and rulers does it say? | what it may say now (proposal) | ground |
|---|---|---|---|
| R1 | lengths, weights, warmth; **clocks missing** | «… in n's own lengths, weights and warmth, *and by n's own clocks,* whose own README …» | 1037; the readings of section 3 |
| R2 | clocks; **rulers missing** | «… with the same geometry as the object, *told in n's own atom lengths,* and behaving …» | the same |
| E2xs, E2x | **yes, both** | add: «Weight is told as energy here, not by how hard it pulls.» | on a loose plane a hole pulls by G_w alone |
| H2txs | first sentence yes, **last one no** | «In our bulk it is as wide and as heavy there as here, *each by the rulers and clocks on the spot.*» *(Q2: this wording, not the other page's)* | (1): κ is one for the bulk |
| H2tx | **no** | «… whatever n's gravity, *by n's own rulers and clocks*. Its radius goes as n's least length *(told by the strength that turns light)* …» | (2); only where the hole is wider than the near edge |
| LAW | **no** | «… in our four directions and in position n's, *where n's plane is a top or is held* …» | (2), (3), (4). No row of a small hole leans on the clause |
| LIGHT, PACE (1031) | nothing owed: pure numbers | – | – |
| STAND | its γ is right, **its numbers don't say whose** | section 7 | on a loose plane γ is 4/3 and not x² |
| TIME | right as law, **its seconds don't say whose** | section 7 | – |

**No status moves.** KEPT gets a sharper meaning: held means that Einstein's law holds there; loose, that it doesn't.
## 7. Words to change (proposals)
| file *(in the first, x is the grains' weight, μ since 1047)* | exact old text, standing once | new |
|---|---|---|
| `LAW-1031.md` | «333; 570; 1500; 1185 K. Gravity 3e8; any; 4e17; 2e14. Growth 2.9; 8e12; 5e5; 2e4 a second» | «*By n's own thermometer, metre and clock, for x = 1:* 333; 570; 1500; 1185 K. Gravity, as bodies there feel it, 3e8; any; 4e17; 2e14 of ours. Growth 2.9; 8e12; 5e5; 2e4 a second» |
| `LAW-1031.md` | «1 ms; 1e-13; 2e-7; 2e-6 s. To behave: a second for a heart» | «*by n's own clock, for x = 1:* 1 ms; 1e-13; 2e-7; 2e-6 s. To behave: a second for a heart» |
| `BEAT-814.md` | «gravity: still, turning, waves, their sky» | «gravity: still, turning, waves, their sky *(where n's plane is held; loose they're four numbers, 1047)*» |

*Least sure:* whether anything holds a plane; that holes carry none of the loose pull; the near part's number for s
other than 1, ½ and ⅓; all of it past a wall; that an estimate scaled from 853 says how far down we ourselves could lie.

**For M, in plain words.** You were right, this was missing. Each position now has its equations, in its own clocks and
rulers. Where a plane is its own summit, or something holds it, its people find Einstein's law, with a strength of their
own. Where it leans on a stronger plane and nothing holds it, they find another law: things fall about as here, but
light hardly bends, and planets' paths turn backward. By comparing falling, light and their sky's growth they can tell
which kind of place it is. How deep they lie shows only in gravity measured close up, or in light that hardly bends. We
sit on a summit, or are held firmly. Without a plane nobody like us could measure.
