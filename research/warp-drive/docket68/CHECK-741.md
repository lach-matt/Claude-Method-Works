# The second hand on item 741: what holds, what doesn't

*[Item 1033, which light is meant here. Its sums use: anything that moves as light does, of whatever kind (so no maker
has to be named); the README, or what its energy comes out as, taken for light (our choice, no find; each quantum has
known makers, what would send them all isn't known). Elsewhere the word means light's pace. The README is taken for
light; only claim 8 (hill, colour) hangs on it. (`LIGHTKINDS-1033.md`; the README as charge: `CHARGEREADME-1033.md`)]*

Script: `lemmas/check_741.py` (23 checks, 23 mutants, all caught; 10 s). Own code, other coordinates or another method
each time. No script of the record is imported, no literature was searched. The five scripts also run clean here (9, 15,
10, 14 checks; the index table). Labels: exact, computed, estimate, READ, recalled, assumed, deduced. F0 is F at the
throat.

*This page was written against the first drafts of `OPENING-741.md` and `EXISTENCE-741.md`. Both have been rewritten
since, and what is found wrong here is mended there. "OPENING 5, line 8" is no longer in it.*

## 1. Wrong, or at odds with itself
1. **"Full first, and then open, is the only order that gives one face" is wrong** (exact, K6; OPENING 2 and 6). Let the
   weight keep step with the size, m = s^2. Then F = x^2/(x^2 + s^2): one cold face at every size, from thin to full,
   and nothing comes back. *Right:* it is the only order that gives one face *at full size from its first moment*.
2. **OPENING 5, lines 3, 5 and 7, don't fit together** (exact on WAYS' mean rule, K23). Pulls are written (ours, n's).
   - Start (0, E), as line 3 has it, and let the README bring W = E: the end is (E, 0). F0 is 1/2 before and after.
     *There is never a face.* It is WAYS' own first row in section 4.
   - (0, 2E) to (E, E) has a face. But it stands there before the README comes, against 282.
   - (E, E) to (2E, 0) is what lines 5 to 7 say together. It counts the README twice: once as the weight that makes the
     face, and once as the light that goes in. That goes further against 133.
3. **"When the README's weight comes on" can't be the README's light** (exact, K2, K5, K6). At a throat of steady size
   F0 = 2 - (8 pi G/3) a^2 (density - pull). Light has no part in that difference. It goes straight through, and F0
   stays. Line 5 is marked "exact, if held". *It should say:* at that moment the holder makes the density at the throat
   leap from nought to 3/(8 pi G a^2). The page has this only at the end, as "not settled". And if the weight did come
   with the light, bit by bit, the way would stay open both ways until the last bit was in.
4. **"R R'' along the ray is fixed" is wrong** (exact, K11). It is in the brief, and in the header of `existence_741.py`,
   E6. What is fixed is the sum of R'', which is 2. R R'' gives 3.108 and 2.542 for two shapes. The code and the page's
   own words are right. Even the 2 needs the light to come out in the colour it went in. At half the colour it is 1.5.
5. **Line 8 can't end as the page says without a bad place** (section 3, claim 9). "No bad place anywhere" and "our face
   closes by it" don't go together.

## 2. The theorem, attacked (claim 2)
**It holds for what it covers** (exact, K7, by doubling the sheet along its sides). The arrow, the count and the three
ways to pair four ends are right. What it leans on, and the page doesn't say or says only in passing:
- **"Round" means one centre for everything.** So it covers two *separate* universes. **Two places joined through a
  common bulk aren't covered:** a throat there is a handle, and it has two centres. Then:
  - with no time closed on itself, Geroch's theorem still says no smooth beginning (recalled). It needs no roundness;
  - with time closed on itself, the count allows a smooth one if a closed piece is left over (2 = 0 + 2, K8). So
    WAYS 0.1, "closed time paths don't help here", is only for the round case.
- **If our space is a sheet in a bulk with more ways, "bad place" is only the sheet's** (exact, K21). Two sheets in a
  flat bulk can meet at a point, *or on a whole sphere of full size at once*, and be one joined sheet after it. They
  stay slower than light all along, and the bulk has no bad place anywhere. A closed piece is still left over in the
  second case. This is shape only: what would make sheets do it, and their own weight, isn't worked. 282 says "joined
  through the bulk", so this third reading belongs beside the two under "what we can't tell" in OPENING 3.
  *[Item 742 (`PLANES-MEET-742.md`, 1): K21 leaves the sheets' weight out. With it, two planes that each keep their
  own gravity can't meet so.]*
- **"The left-over is always closed" needs a middle in each space** (exact, K8). If either already has a hole with a
  bridge to somewhere else, the left-over is open: another throat, between two other outsides.
- **"No middle but an endless throat" isn't covered.** The assumption "a middle is smooth" leaves out a space that runs
  down for ever, as a cold hole's still picture does. The step at infinity could then be missed (deduced).
- "Far away nothing changes" also means that whatever changes fits in a finite box with every bad place cut out. Without
  that the count says nothing.
- Closed rings of space can meet and vanish if time may close on itself (K7). No throat comes of it. "Each piece keeps
  its kind" is a little too wide.
- O5's odd-or-even rule for four dimensions only binds if spinning matter has to fit (recalled). In five the Euler count
  binds without that.

## 3. Claim by claim
| | verdict | |
|---|---|---|
| 1 | **confirmed**, with conditions | On a tube of steady least spheres R doesn't change in any direction, so the flow is nought (exact, K1; other coordinates). "In sum" has to take in the bulk's pull on our plane, and gravity's own waves if it isn't round. *On the one face* the match must be below nought. While the way is open both ways, as much ordinary light coming back does it too. OPENING 4 leaves that out. |
| 1, times | **right only for one kind of holder** | (pi/2) sqrt(T) = 9.9e12 to 4.7e14 is right if the holder follows the throat down and keeps F0 = 0 (K3). If the weight at the throat stays and nothing else is given, it is 4.10 T^(1/4): **1e7 to 7e7 clocks**. At once: 2.0, or 1.03. The verdict stands, more so. "7 to 330 picoseconds" is the large size only; at the small one 0.3 to 13. |
| 3 | **confirmed**, by whose clock | -4.000 E, +4.000 E (corners made round, K9). 0.599 and 0.414 are the skin's own time. By a clock in the middle of either ball the dust takes **1.31**, so "gone in under a clock" needs "by the skin's own time". Never over 1: for the empty one cut by light only. |
| 4 | **confirmed for the shape,** not for who does it | See 4 below. |
| 5 | **confirmed**, but for R R'' | No glow; 3/(8 pi G5 a^2); E + what is outside: 2.000 and 1.333; pull 0 at the face and 1 far off (K10). v = x is met once by *every* path not faster than light, sideways ones too (K12). It needs a shape that stands still. |
| 6 | **confirmed for BB** | For TF the glow is **sqrt3 times** that (K13), so one bit short shows after 2.2e14 clocks and not 3.9e14. Both are 2/glow, a choice of a factor of 2 or so. |
| 7 | **confirmed; fragile** | See 7 below. |
| 8 | **confirmed; the last one is too kind** | 4/3, 10/9 (K15). 2E, 4E/3. 2/t^2, 0.67/t^2, 8/t^2 (K17). 0.707, 0.866, 0.816; tones to 3 places for BB, TF and eq. 17, which lasts 1.22 (K16). 13/12 (K17). See 8 below. |
| 9 | **half right** | See 9 below. |

**Claim 4.** Nothing goes without bound, and no light is stopped, while there is no weight (K4). It needs density -3s''/s
and a pull -3/s^2 - 3s''/s (times 1/(8 pi G)). Three conditions:
- *It isn't free of trapping.* While it widens, a layer from x = -2ss' to the throat has all light spreading. No face,
  but mark 3 of the definition isn't met there.
- *The start can't be a few bits thin.* At one bit the throat is half the Planck length of five dimensions (estimate).
- *"At once" is the local face.* The last light of side n that gets through is on a sphere of 5.1 r_h ten clocks before
  (K22). By last rays the one-way surface is older, and comes in from side n.

*The front* (exact, K5; like pulls on both sides). It carries +E far out here, nought at the throat, -E far out there. If
the README's own light is part of it, the holder's share is **0, -E and -2E**. Ordinary light goes straight through and
brings no weight on.

**Claim 7.** The closing rule, coded anew, gives 13 held, 11 asked for, ours among them (K14). Of the 1,728 ways to
order the marks, 1,296 ask for ours.
- **A fair order that doesn't:** W by how far throat and mouth differ: as wide 0, narrower 1, wider 2, none 3. Then 39
  cells are asked for, and ours isn't.
- **The demand hangs on one cell** placed by hand: (3, 0, 2, 2), the tunnel held by streams of light. Without it ours
  isn't asked for. H6 says the demand rests on no formula of ours. True, but it does rest on that one row.
- Without the time mark ours is simply held.

**Claim 8, the README's own light.** One quantum of 7.4 c/r_h turned back: 3.8e13 clocks (K18, K19; estimate). But light
of 7.4 doesn't fit into E, as SIGNS says. At W = E, in the longest write and with every lane our plane has, the colours
have to start near 0.8 c/r_h. Then 2.5% at least is turned back, and **the white face ends after some 3e10 clocks**
(estimate). That is a thousand times sooner than the page's figure. S2's turning is 13.2 and 12.2 arcminutes by its own
script, and not 13.1 and 12.1.

**Claim 9.** Letting go narrows the throat. What then happens is the holder's to say.
- *If the weight stays,* the one face does part in two, with a glow: at 0.9 of the size, sqrt(1 - s^2) = 0.44 (K20).
- *If the weight at the throat follows the size,* there is one cold face all the way down, no glow, and nothing closes.
- *Our face doesn't close by the glow alone* (computed). As it glows its weight falls to s^2 E, the throat's own. There
  the two faces meet again and the glow stops. A cold rest stays. It is gone only if the throat goes to nought, and that
  is a bad place by the theorem.
- *The weight.* A steady throat lets nothing through in sum, so what we have stays ours, and only our glow takes it.
  With line 7's pulls, 2E here and none there, the faces aren't alike: ours 1.19 r_h and cooler, theirs 0.96 r_h and
  hotter. Theirs turns black after some 100 clocks (K23, estimate). It has no pull left to pay a glow with, so its side
  goes below nought, or the holder pays. The page says nothing of position n's side there.

## 4. Not checked, and what broke
Not checked: the literature, the 292 rows' places, l above 1 in the light turned back, gravity's own ringing. What
broke: I first had 'as wide lowest' as the one thing that loses our cell; it is only half of the 432 orders. My first
reading of the tones was off by 1 to 3%, from too short a rule; a longer one mended it.
