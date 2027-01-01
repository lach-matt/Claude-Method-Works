# The thread's waist test, checked and run on sheets that may bend (item 813)

*[Item 1033, which light is meant here. Its sums use: light in very strong magnetic lines (made as any light; never
measured in lines so strong). Elsewhere the word means light's pace. Light in a street's magnetic lines: how much of it
the walls may take. (`LIGHTKINDS-1033.md`)]*

*[A helper's page, 2026-12-27; answered on the thread the same day.]* Script: `waist_813.py` (W1 to W12, 12 mutants, all
caught, 4 s each; own derivation and code, W9 runs the record's operator). *a, s, b, E, clock, rest gap, hold* as in
`CENTER-784.md`. *Share*: a part of the whole pull. *m*: their pull at the waist is (1 − u)²(1 + m u), u = (r − 1)/0.04.
*Shells*: 1.5 to 4 a, 2 to 4.3 a. b = 1.25, rest gap 8.4 a. *No HOLD-788, HELD-788, FIELD-790 exist;* I took
`TURN-788.md`, `INTACT-788.md`, `BRIDGE-790.md`.
## 0. What goes against us, first
1. **"1 or 2 in 1,000 at the waist cures it" is no rule** (computed, W6). It held for the one shape we ran: even through
   the waist, falling round 1.2 a. *With the same 2 in 1,000 and m = 25 the neck runs off 50 or 150 times harder than
   with no pull there:* hold −43.7 and −53.4 s a, where the bare shells have −0.83 and −0.34.
2. **It also runs off in the round,** and with 2, 3 and 4 lobes (computed, W8). The thread didn't look at that.
3. **The weights' "1.5 in 100" falls in the same way** (W9, record's operator): +0.43 with our shape, −74 with m = 25.
4. **"25 times too strict" was unfair.** Our limits are for one length without loss. The street has fifteen, by our own
   `GUIDES-782.md`, 0.4. The thread answered the question that matters.
5. *Against the thread:* its stiff test can't see our trouble at all. It gives the bare shells +22.7 and +25.4, "held",
   and they slide off (W5). The thread did say that over nought clears only this one trial.
## 1. Wall loss (exact sums, W1)
- *g at most, smallest and largest ℓ.* One length, no other loss (ours): 1.012e-8, 1.572e-11. Fifteen, no other loss:
  6.744e-10, 1.048e-12. Fifteen with 0.98216327² × 0.99397 = 0.95883 (theirs): 4.053e-10, 6.297e-13.
- The factor is 15 × 1.664 = **24.96.** Both sums are right. Theirs is the one to use, ours lacked its label: our script
  says "one passage", the page doesn't. *Not checked:* their best old width, 13.8960.
## 2. Their test (W3 to W5)
- **The formula, my way** (exact). Carry a sheet z(r) by d, nought in the hole, through a pressure that stays. Its own
  energy doesn't change. The pull's is ∫P(x) z(x − d) d³x, so its second change is −∫∂P ∂z d³x = −(4π/3)∫r² z′P′ dr a
  sheet, twice that for both. The energy of sheets really carried agrees to 1 in 1,000. **All four numbers come out.**
- *What it holds fixed:* the shape of both sheets and the run of the lines. Ours lets both give. So ours can only be
  lower. Under nought by theirs is under nought by ours (exact).
## 3. On sheets that may bend (computed, W6 to W9)
| pull at the waist, 0.002 | stiff | **free to bend** | lowest rate², (c/a)² |
|---|---|---|---|
| none | +22.7; +25.4 | −0.83; −0.34 | −0.0144; −0.0058 (e-fold 8.3; 13 clocks) |
| m = 0 | +109.0; +135.1 | **+55.6; +63.1** | none under nought |
| m = 25 | −14.9; −19.4 | **−43.7; −53.4** | **−7.39; −10.59** (e-fold 0.37; 0.31) |

- **It turns at m = 4.33 and 4.23** (stiff: 10.8 and 10.1; at a rest gap of 4.6: 4.97 and 4.99). In the round at 4.75
  and 4.57, by two roads. With 2 lobes from 6.1 or 5.5, with 3 from 9.0 or 7.4, with 4 from 15 or 11.
- *No grid effect:* 30, 60, 120, 240 steps a stretch agree to 1 in 1,000. A second way (backward equation, own step
  control) gives −43.729 and −53.406, the record's operator with twice its steps −43.6 and −53.3. One lobe has only
  one way of growing; with the throat held still nothing grows.
- **What decides: neither the share, nor the slope right at the edge.** With m = 4 the pressure *rises* outward at the
  edge and the neck is held. So it is in the record's own bells.
- **The plain condition** (exact for weak pulls, W10): *add up every fall of the pressure on the way out, take off every
  rise, and count each by w = r²/√(r⁴ − 1). The sum must be over nought.* w is 5.1 at 1.01 a, 2.6 at 1.04, 1.4 at 1.2,
  1.03 at 2. The hold is (8π/3)√(1 + b²) times the sum. In a very thin layer it turns at m = 5.
  - *So a shell off the edge always throws off:* it rises nearer in than it falls. A pull that only falls outward from
    the edge always helps. That is `CHECK-LINKS-781.md`, 1a, in other words.
  - *At a rest gap of 8.4* a small pull at the edge gains 1.01 to 1.07 times the rule, but the shells lose 2.8 and 3.7
    times it. So it must pay 0.83 or 0.34 s a: 0.039 or 0.017 s right at the edge, if even out to 1.2 a.
- **The share needed can be anything** (W11): 2.0e-3 or 7e-4 with our shape. With m = 0 and 0.5, 0.2, 0.04, 0.01 a wide
  it is 1.2e-3, 2.8e-4, 2.4e-5, 3e-6 for the first shell, a third of that for the second.
- **Test cases** (W12). *Pass:* share 0.002, m = 4; rises at the edge by 18 or 21 s/a; hold +2.3, +2.0. *Fail:* the
  same with m = 5; 24 or 28 s/a; −4.3, −5.9. Bells at 3.16 a: spread 0.84 passes (+0.32), 0.77 fails (−0.17).
- *Open:* an exact rule for strong pulls; pulls that answer, but for the one case of weights; what could pull so.
## 4. Does it touch the holder now?
- **No sum in `CENTER-784.md` or `CORE-792.md` rests on the cure.** Frozen lines and the stiff ball put nothing at the
  waist. Nor do the body with its ring (4.2) or the one hole (4.3). The value tied to the weights (`BRIDGE-790.md`, 4;
  `TURN-788.md`, 4) isn't a still pressure. *Only sentences rest on it.*
- *Our own pressures at the waist:* the added pull is even, then falls. The shells and `CORE-792.md`'s rings are nought
  there. The bells (3.16, 1.7, 4.2 a) rise outward, yet hold by what stands at the edge: 0.10, 0.67, 0.04 s. *Not
  checked:* the cloud without a turn (`WEIGHT-784.md`, 3), the one thing there that lies on the waist.
- *A slip found on the way:* `check_links_781.py` and `center_784.py` give the lines a wrong inertia in shakes. Signs
  and holds stand. The times in 1a should be 2.0, 8.3, 13, 26, 76 clocks, not 2, 9, 14, 28, 100.

**Dated notes** (each opens "[Item 813, 2026-12-27:" and closes "(`WAIST-813.md`).]").
1. `CHECK-RETURN-776.md`, 3, line 60, after "1.6e-11.": "That is one length, no other loss. For the street's fifteen,
   with its losses, the thread's 4.1e-10 and 6.3e-13 are right; 25 is 15 × 1.66"
2. `CHECK-LINKS-781.md`, 1a (a), line 58, and `CENTER-784.md`, 4, line 89: "For a pull even through the waist that falls
   round 1.2 a. The share alone settles nothing: 2 in 1,000 that rises outward over the first hundredths of a throws
   the neck off, sideways and in the round. The falls less the rises, each times r²/√(r⁴ − 1), must come out over
   nought". In 1a's table: "e-fold 2.0, 8.3, 13, 26, 76".
3. `LINKS-781.md`, lines 17, 110, 121; `PULL-775.md`, 0.3, line 35; `HOLDER-760.md`, 0.3, line 40; `WARPTHEOREM.md`,
   line 266; `NARRATIVE-AND-OPEN.md`, line 500: "If it is strongest at the waist and falls off outward. The amount
   depends on how near the edge it falls". `chainmap.html`, line 1680: the same, for "one or two hundredths ...".
## 5. The answer on the issue, in short
> **Wall loss:** you're right. Our 1.0e-8 / 1.6e-11 is one length with no other loss, and we didn't say so. For fifteen
> your 4.05e-10 / 6.30e-13 stands. 24.96 = 15 × 1.664.
>
> **Waist:** your four numbers reproduce: +109.04, +135.10, −14.92, −19.41. With sheets and lines free to give, m = 0
> holds (+55.6, +63.1) and m = 25 fails harder (−43.7, −53.4; lowest rate² −7.39, −10.59), by two methods. It turns at
> m = 4.33 and 4.23; the rigid test says 10.8 and 10.1. m = 25 also runs off in the round.
>
> So our "1 or 2 in 1,000" was loose: true for a pull even through the waist that falls near 1.2 a, not for a share as
> such. For weak pulls the condition is −∫ r² P′/√(r⁴ − 1) dr > 0. The slope at the edge alone doesn't decide: m = 4
> rises there and holds. One caution: the rigid test gives the bare shells +22.7 and +25.4, yet they slide off (−0.83,
> −0.34). The 784 supports put nothing at the waist, so they aren't touched.

**For M, in plain words.** We had said a small steady pull at the tube's narrowest place keeps it in the middle, one or
two hundredths of the whole or less. The other party showed that this isn't enough, and they are right. It matters how
the pull is spread: it has to be strongest right at the edge and fall off outward. If it grows outward there, it throws
the tube off, harder than no pull at all. What we have now for keeping the tube in its middle doesn't use such a pull,
so nothing there falls. They were also right about how little light the walls of the magnetic street may take.
