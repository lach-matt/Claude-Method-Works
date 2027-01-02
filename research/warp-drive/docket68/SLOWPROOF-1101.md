# The slow rule with our plane and a field in it: a proof (item 1101)
*[A helper's page, 2027-01-02. Second reader: `CHECK-SLOWPROOF-1101.md`, `check_slowproof_1101.py`; corrections worked
in and marked (Q2).]* `slowproof_1101.py` (own code, s01 to s12; 14 broken copies, all caught; 20 s). `PLANE-1089.md`
and its check were read first, as asked; my own sums (`own_before.py`) stood before print and the record's program were
opened. READ: opened by me. *Record*: docket68. Pairs: ℓ = 0.667 nm, an example; 10.607 µm.

**The answer.** *Proved at first order in the field's weight, for each N by itself (Q2), under the condition that the
hole that rests on our plane is steady. Not proved past first order.* A magnetic field that lives on our plane, with no
electric one beside it at the hole (Q2), brought up over N beats, makes the hole's room A grow by

    ΔA / A  =  (6 eps / N) · Σ ,      Σ ≤ 2.1 S  at every pace ,      Σ → S  as N → ∞

S tells how evenly it climbs: 1 for an even climb, 1.2 for a soft one. So **C = 12.6 S, in units of eps · A, and 6 S in
the end**. And 6 S is sharp: slower is nearer to nought, never nought. *(Q2)* «N without end» is the formula's, not the
hole's: from some 4e5; 1e5 beats on the glow takes more than the field gives; there each is some 7e-23; 1e-23 of the
room. *(Q2)* A source far off on ONE side sends E = cB along, while the climb is quicker than light's way from it
(1,000 beats: from 7e-15; 1.8e-13 m on), and E counts as much as B: 12 S for 6 S, 25.3 S for 12.6 S (computed). Our
plane's push takes no part: its share is exactly nought at this order. So is that of anything else on our plane that B
itself doesn't stir, if no energy there is negative along light (Q2). With 1,000 beats and a soft climb, source all
round: at most 3.3e-20; 1.3e-21 of the room, 4.7e8; 1.9e7 bits.

**Words.** *r*: the hole's radius, 7.0e-18; 1.77e-16 m. *Beat*: r/c, 2.3e-26; 5.9e-25 s. *eps*: the field's weight
within the hole's width, (4π/3) r³ B²/2μ₀, over the hole's own: 4.6e-18; 1.8e-19, at the most our plane bears 9e-9;
1.4e-11. *Edge*: of the hole. *Ray*: a light ray that runs along the edge; K: its direction. κ: the edge's pull, 1/r.

## What goes against it, strongest first
1. **The condition isn't shown.** I found no proof that a small hole rests on a plane with a push, or that it is steady
   there. Print has it by numbers, with our plane as a mirror and for changes even round the axis; earlier runs doubted
   that there is one (named in 1105.2558, p. 1). At 10.607 µm a bare hole slips off, by e in 1.5e9 beats (record). First
   order bears that; «stays at rest» doesn't.
2. **Past first order nothing is proved.** The square terms are some 8 eps of the first (estimate): 7e-8; 1e-10 at the
   most. What is missing is one lemma: a push on our plane stirs the hole's shape by no more than a fixed number times
   the push, at every pace. I found it in no print, not even for the round hole in empty space. *(Q2)* So how small eps
   has to be may hang on N: a part like eps² that doesn't fall with N isn't ruled out. It would count from N ~ 1/eps on.
3. **2.1 and 2.25 are proved by a machine sum rounded outward,** in my own code and not in a proof assistant (Mathlib
   isn't here). An ordinary run tops out at 2.0960 (Q2). By hand alone: the limit 6 S, and that some finite number does.
4. **Light's plain law, no glow.** Past 1e20 T the vacuum answers, and 6 and 2.1 may move; 1/N needs only that it
   answers evenly when slow. *(Q2)* Both fields are past it at the hole's poles: 5.8e23; 1.8e20 T. With the glow the
   room shrinks, whatever the field does (`PLANE-1089.md`).
5. **For a field that isn't weak** there is an exact sum (section 3), but no number.

## 1. The theorem
**If the hole that rests on the plane is steady, then** a field that is even far off and is brought up as B·s(t/T), with
T = N beats, s from 0 to 1, leaves the room as it was up to

    0 ≤ ΔA/A = (6 eps/N) Σ ,   Σ ≤ min{ 2.1 S ,  S + 2.25 √(S S₂)/N } ,   S = ∫₀¹ s'² dx ≥ 1 ,   S₂ = ∫₀¹ s''² dx

*and for a field that only grows, at any pace, even at once:* ΔA/A ≤ 3.2 eps. *(Q2)* That is for the part that is even
over the hole. What changes faster than light crosses the hole isn't even there: with all its parts a far ring gives
3.16 eps, a wave from one side 8.4 eps (computed). Left out: shares of order eps, r/ℓ and (r/R)², R the distance of the
source, and the square of the source's own pull. *Smooth enough:* no jump, S finite. For the second bound s' starts and
ends at nought and S₂ is finite. Corners are allowed for the first. With a jump the room gained is some 3 eps, and no
longer falls with N. «In direction» counts as well: then s' is the length of the change of the three parts.

| asked | meaning | shown? |
|---|---|---|
| A1 rests | a still solution, bulk and plane, with the hole's edge crossing the plane; κ one number | by numbers only: 1105.2558, pp. 1, 3 |
| A2 round | on our plane, near the hole, f = 1 − r²/ϱ² up to r/ℓ = 1e-8; 1.7e-11 | by numbers: small ones «behave like» the round one in five directions (same, p. 3) |
| A3 steady | (a) no ripple grows as fast as e in a beat; (b) in the end it is still | with our plane: for a mirror (p. 2) and even round the axis, by a count of modes, «should be stable» (same, p. 4). Empty space in five directions: proved bounded, and dying off, for the ripples' master parts, not yet for the whole shape (1809.05144, Theorem 2, p. 4) |
| A4 field | light's law alone on our plane, none in the bulk (there: 1.5 S, eps then the weight in a 4-ball) (Q2); no spin; no line ends in the hole; the source's own pull left out; *(Q2)* no even electric field at the hole: source all round it, or a climb slower than light's time to the source. Else add the same law for E/c | put in; the field itself is steady (its hill 2f/ϱ² is never negative) |
| A5 mirror | two like sides, and all that is done is alike on both | put in. *Needed for A1 and A3 only. The area law doesn't ask it* |
| A6 our plane | no energy on it, or in the bulk (Q2), is negative along light; *(Q2)* B itself doesn't stir what is there (no charges, no second light mixed with ours); Einstein's law, no pull-term of our plane's own. Its thickness: section 2, step 2 | for a bare push: exact |
| A7 sizes | eps ≪ 1; source at 10 r or more, and nearer than where the field's own weight bends our plane, 1e-5; 0.04 m (at the most it bears, 3e-10; 4e-6 m) | sums, s12 |
| A8 no glow | no quanta. The glow takes over after some 4e5; 1e5 beats | record |

## 2. The proof, first order
**Step 1. Room is what runs in** (exact; any plane, any hole at rest). Let J be a strip of edge carried by a ray, v the
ray's clock that goes with κ, K_ij the strip's rate of stretching, R the bulk's bend. Along each ray

    J'' = κ J' − J ( R(K,K) + K_ij K^ij − K² ) ,      R(K,K) = κ₅ T(K,K)       (a fixed constant in the bulk drops out)

At rest K_ij = 0. So at first order J'' = κJ' − J κ₅T(K,K). Ripples of gravity alone give J' = const · e^(κv), and by
A3(a) the constant is nought: *at first order nothing that gravity does by itself changes the room.* That includes the
source's pull and a slow slip. Summing up over v and the edge: **κ ΔA = κ₅ ∫∫ T(K,K) dA dv.** Print has the same in four
directions and for any law of gravity (gr-qc/0106071, eq. 49; 2402.00818, Theorem 2), not with a sheet.
**Step 2. Our plane sends nothing in** (exact). On the still edge R(K,K) = 0, so our plane's own T(K,K) = 0 there,
whatever it is made of. By A6 it is never negative, so nought is its least value. *(Q2)* That alone doesn't make its
first change nought, for eps runs one way only: light too is never negative and nought at rest, and its first change is
the whole effect. It does for what moves by a share of eps: then the change turned round (−eps) is allowed as well, and
a least value has no slope. What answers B itself moves by √eps and adds a share of its own, like light's (also as 1/N
when slow). For a bare push it is exact: T(K,K) = σ (n·K)², n square to our plane, K·K = 0, and n·K, the bending under
the field's own weight, is of order eps. *No thickness:* T has a spike at our plane (Q2), the metric's slope a step,
and the edge a kink there. The kink's angle β goes as β' = κβ − κ₅ t(K,K), and new rays fill a strip that widens by β:
the same sum. *With thickness* it holds while the strip won, 5e-25; 2e-26 m at the very most (Q2), is narrower than our
plane; and as J never falls, the sum stays an upper bound for the strip beyond that (s10).
**Step 3. Light's energy over the edge** (exact). On ds² = −f dt² + dϱ²/f + ϱ² dΩ, even far off: A_φ = ψ sin²θ,

    ψ_tt = ψ_xx − (2f/ϱ²) ψ ,  dx = dϱ/f ;   still: ψ = (B/2)(ϱ² + r²) ;   ∫T(K,K) dA = (8π/3) ψ̇²/(μ₀ c) at the edge

With E = 3πr²c⁴/8G₅ and A = 2π²r³ this gives ΔA/A = (3/2) ΔE/E = (6 eps/N) Σ, Σ = ∫(dψ_edge/dx)² / (B r²)², x = t/T.
**Step 4. One pace at a time.** For the pace w (phase per beat; r = 1 from here) let H(w) be ψ at the edge over its
still value. B is *what the same source would make at the hole's place with no hole there*: finite, though the field's
whole energy isn't. Let u be the wave that only runs in, 1 at the edge, its phase taken off: (f u')' − 2iw u' − 2u/ϱ² =
0. The far wave φ = e^(iwx)(1 + i/wϱ) misses the equation only by −(4i/w) f ϱ⁻⁵ e^(iwx) (exact). Putting the two
together:

    1/H(w) = (8/3) ∫₁^∞ u ϱ⁻⁵ dϱ − (4/3) i w − (4/3) w²            (exact; up to a phase)

At w = 0, u = (1+ϱ²)/2 and H = 1. Also |u| ≤ √2 (1+ϱ²)/2: ψ over its still shape is a swing with friction only. So the
integral goes over to its value at w = 0, and H → 1 (proved by hand).
**Step 5. H² ≤ 2.1 and H² ≤ 1 + 2.25 w, at every w.** Past w = 0.72: what gets in is never more than what comes, so H²
≤ 9/(16w⁴). Below: u from the edge to ϱ = 10 or 14 in power series, each step rounded outward, all tails bounded; the
rest of the integral by the two bounds on u (s03, s04). *Checks:* top 2.0960 at w = 0.537 by an ordinary run (Q2); the
slow end is print's (16/9) w⁴ (hep-ph/0212199, eq. 54, for one more direction and j = 1).
**Step 6. All paces together, tails and ringing and all.** ∫ψ̇² dt over *all* time = (1/2π) ∫ H² |B's rate at w|² dw.
With H² ≤ 2.1: Σ ≤ 2.1 S. With 1 + 2.25 w, by Cauchy and Schwarz: the second bound. H → 1 and H² bounded: Σ → S. For a
field that only grows |B's rate at w| ≤ B, and (6/2π)∫H² ≤ 3.2 (s05).
**Step 7. How far off the source is hardly matters** (Q2: for a source all round the hole). A ring or shell at R instead
of far off changes H by the factor |1 + δ| at most, with η = −½ ln(1 − r²/R²) and |δ| ≤ η/(1−η), *at every pace* (one
sum over the same leftover as in step 4; s07). The bound on ΔA grows by 1 in 100 at R = 10 r, by 1 in 1e4 at 100 r. ∎
*(Q2)* Checked by a run with a clock, shell at 10 r. A ring's other parts add 1 in 1e6 when slow, under 1 in 1,000 up to
w = 1.

| N | Σ, even climb (S = 1) | bound | Σ, soft climb 3x² − 2x³ (S = 1.2, S₂ = 12) | bound |
|---|---|---|---|---|
| 1 | 0.49 | 0.53 | 0.50 | 0.53 |
| 10 | 1.16 | 2.1 | 1.62 | 2.05 |
| 100 | 1.02 | 2.1 | 1.209 | 1.29 |
| 1,000 | 1.002 | 2.1 | 1.200 | 1.209 |

*(Σ computed wave by wave, no run with a clock. At N = 1 the bound is the one for any pace.)* The record's table in
`PLANE-1089.md` comes out again. A field that isn't even far off has more parts, each with a law like this and its own
number: H² reaches 11; 72 times its slow end for the next two (computed, s11). Their slow limit is the same.
## 3. Past first order
- **Exact, for any strength** (given a smooth edge that is at rest before and in the end, and no new rays):

      κ ΔA = ∫∫ [ κ₅ T(K,K) + K_ij K^ij − K² ] dA dv

  If all goes slowly, K_ij as 1/N and T(K,K) as 1/N², then ΔA goes as 1/N, however strong the field. *That it goes so is
  the assumption,* not a result. From below ΔA ≥ 0 always (area law; gr-qc/0001003, Theorem 1.1, asks a smooth world).
- **The thin plane does no harm here either:** a strip that only opens across our plane has K_ij K^ij − K² = 0 (exact).
  With the shear alone this term would look endless for a plane of no thickness.
- **Second order, conditional.** Let A3 hold with a number: K_ij ≤ c₂ · eps · (rate of s²), at every pace and for all
  parts together. Then the square terms add at most some c₂² eps² σ₂/N, σ₂ = ∫(2ss')² dx, and the field's own change as
  much again. The still shape of the record (longer by 4.4 eps) gives some 39 eps² σ₂/N, 8 eps of the first order.
  *Estimate.*
- *What print lacks for c₂:* it bounds ripples that are let go, not ones that are driven, and for master parts only.
## 4. What stays open
(1) A1 and A3 with our plane's push, and without the mirror. (2) The number c₂. In empty space it is a finite piece of
work; with A2 it would carry over up to r/ℓ. (3) How far r/ℓ moves 6 and 2.1: only its order is deduced, no number. (4)
Spin; lines that end in the hole. (5) Light's law past 1e20 T.
## 5. Is there a theorem in print?
None found for a slow change of an edge with no small strength (arXiv alone, some 20 searches). What there is:
| source | READ | says |
|---|---|---|
| gr-qc/9805047 | pp. 1 to 5 | a «conjecture» with examples; «an "adiabatic theorem" for black holes must exist» (p. 3) |
| gr-qc/9805045 | pp. 1, 3 (Q2) | where the conjecture comes from: «not yet a theorem but a collection of examples» (p. 1) |
| gr-qc/0307087 | pp. 1 to 4 | *defines* slow edges; then shear goes as the pace, T(K,K) as its square (eq. 8), and κ × rate of area = both (eq. 11). Four directions, trapping edges. It assumes what A3 asks |
| 1202.5789 | pp. 1, 9, 10, 14 to 18 (Q2) | a review of slow edges: near each there is a light-like edge whose change «closely mirrors» it (p. 9); one example in five directions. Slowness is put in |
| 2210.15246 | abstract; p. 1; closing part | the same for three worked solutions, one in five directions (another law of gravity) |
| 2402.00818 | pp. 18 to 20 | first order: Theorem 2; second order: shear squared (eq. 113), without matter |
| gr-qc/0106071 | pp. 12 to 14 | first-order area law, eqs. 46 to 49 |
| hep-th/0305185 | pp. 1 to 3 | round hole, any number of directions: no growing part |
| 1809.05144 | pp. 1 to 5 | the same made into bounds; dying off up to six directions; the whole shape left «to later work» (p. 4) |
| 1105.2558 | passages, pp. 1 to 4 | small holes on a plane, by numbers; steadiness «at least with axisymmetry» (p. 4) |
| hep-ph/0212199 | pp. 11, 12 | light on the plane round such a hole, slow end |
| gr-qc/0001003 | p. 3 | the area law's conditions |

**For M, in plain words.** The proof is there for a weak field, and ours is very weak. A field brought up slowly leaves
the hole's room as it was: ten times slower, ten times less growth, with our plane and its push in it. Our plane's push
adds nothing to that, and nothing else on it does unless the magnetism itself stirs it (Q2). One «if» stays: that the
hole rests steadily on our plane. I found no proof of that yet; only computer runs say so, with our plane as a mirror.
What the field does by its own weight squared is far smaller still, but there I have only an estimate. And it never
comes to nought: the room always grows by a hair, and if we wait too long the hole's own glow takes more than that
(Q2). If the magnets stand far off on one side, and not all round, count double (Q2).

*[2027-01-02, after the run with a clock:]* the square terms come out at some 12 eps of the first, not 8 (estimate): the
shear is 30 eps² where this page took 20 (`SLOWRUN-1101.md`, objection 2). They stay far under the first order.
