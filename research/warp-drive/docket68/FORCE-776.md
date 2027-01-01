# Check of thread entry 8124188876: the force between bodies, the exchange on the sheets, motion as matter
*[Item 1033, which light is meant here. No sum here relies on light. Elsewhere the word means small weight. Light
stands here only as a test of how space bends, true for any colour. (`LIGHTKINDS-1033.md`)]*

*[A second hand's page, seated 2026-12-27. Its answer to the thread is entry 8124712303.]*

Script `lemmas/force_776.py`: 11 checks, 11 mutants caught, about 12 s each way, own code. Deriving G is left out.
Labels: exact, computed, deduced, READ, estimate. Assumed: Einstein's law, still bodies, no quantum terms.
**Verdict.** The exchange does what is asked, at first order, at every depth. The force law and the 2/5 are right
within what they assume. Three things need mending, one can't be checked, and one step of our own brief was wrong.

**Words.** F: the warp. phi: the map, four fields. xi: how far phi moves. k: the change of the metric F^-2(eta + h).
Load: how strongly a body stirs a wave. b: the push along each hidden direction. R: the closed space's radius.

## 0. What goes against us or against the entry, first
1. **The sheet has to be phi = const, not y = const** (exact, K8). (Np)' = -rho N' holds only with N' taken along
   phi = const. At fixed y it misses rho xi'.dlnF. That is second order, the same order as p' itself.
2. **A piece is missing if rho and p are counted per volume of the whole eight-dimensional space** (exact, K8). Then
   (N V p)' = -rho V N', V the hidden room per sheet, which changes with r. Third order. Counted per sheet it's right.
3. *[Checked since, `FOUR-ROOTS-776.md`: the warp is given now. Both signs hold; the numbers come out as −0.0029510 and
   +0.0238035, not as printed.]* **The two new numbers can't be checked.** The entry doesn't give the warp "with the
   four roots", and the record's `size_mode_759.py` takes radial warps only. The radial pair is right, -0.002618 and
   +0.026714 (both solvers). For the earlier quadratic warp with 0.01 on one axis I get **-0.003429 and +0.023776**
   (computed, K6), and not -0.003062 and +0.023666. The second lies below mine, so by point 4 it's another warp, or
   gravity's rules aren't kept exactly.
4. **A projection only bounds the lowest m^2 from above** (deduced, if it keeps gravity's rules exactly). So a minus
   sign is safe and a plus sign isn't. A = 1 rests on convergence. For the two warps above mine is settled to 3e-6.
5. **"The remainder needs -2 D4 in total" is too weak.** The fixed lift needs -D4/2 in *each* direction. With all
   streams along one direction the bound is 1/4, not 2/5 (exact, K10).
6. **Our brief said dphi can't have an inverse everywhere on a closed S^4.** That is so for four plain number fields
   only. Here the map goes from one S^4 to another, and it has an inverse everywhere (section 2).

## 1. Force between bodies: holds, and for unlike bodies too
- **The formula** (computed, K4). The whole first-order answer, no gauge fixed, equals

      R12(r) = 1 + (4/3) sum_t V a_t a'_t (1 + m r) e^(-m r) + sum_s (2 V L_s L'_s / K_s) (1 + m r) e^(-m r)

  to 6e-6, for 4 x 4 depths. a: tensor form factors. L: scalar loads. K: the scalar mode's norm. V = sum of F^-6.
- **The same inner shape isn't needed.** The squares become products. M is the mass in our units, m/F at its depth.
- **Equal and opposite: yes, along our directions** (computed, K3, K5). The answer is symmetric in the two bodies, and
  only their distance counts. It needs the exchange, or something else that holds the bodies. *Along the hidden
  directions the two pulls don't cancel;* the map or the walls take the rest (deduced).
- **Unlike depths or shapes: terms can be negative.** At depths 0 and 2.4 (angles on the S^4), eps 0.1, A 1, R12 is
  0.007, 0.60, 1.55, 1.34, 1.03 at r = 0.1, 1, 3, 10, 30 R. At the same depth it is 3.93, 1.60, 1.30 at 1, 3, 10 R.
- **Closed model, R12 -> 1:** right for A = 1, but only past the light size mode, m R = 0.163. At 10 R it is still 1.30.
  For A = 0 there is no gap: m^2 is below nought, and R12 never settles.
- *[995: at thin sheets a body in one piece can be kept in balance by its own stress only if it reaches across all four,
  with a pull Mc²/2L through each (proved).]*
- **Our crossing isn't closed, and R12 goes to 1 as a power** (exact in form; number computed, K11):

      R12 = 1 + W/(V r^2) + ...      W = sum over directions of (leading Om)^-6,   V = sum of Om^-6

  It is **1 + 149.1 a^2/r^2** at d = 1/4, ell = 10a, and 1 + 2(ell^2 + 3a^2)/r^2 for thin walls. For the *potential* the
  coefficient is a third of that, which is the record's 4 c2/3.
- **Depth and shape drop out of this spin-2 term** (exact: the held wave is flat in k; tested to 1% with shells at
  three depths). Spin 0 falls faster for bodies on our plane: r^-3.9 (READ, `SPIN0-759.md`). *Off our plane* one spin-0
  piece goes as r^-2.006 (READ, computed there once). So there 149.1 isn't all of it at any distance that matters.

## 2. The exchange: suffices at first order
- **Why it is needed** (exact). Relabel the hidden places by zeta. Matter's own part changes by -J.zeta, with
  J_a = -(rho - 3p) d_a lnF for matter without hidden stress. Light has J = 0. Put -J into the map's equation,
  E_i d_a phi^i = -J_a, and the sum doesn't change.
- **At every depth, for each mode** (computed, K2). The load is N + 2 xi.dlnF for dust. Under all relabellings it
  changes by 1e-15, with hidden stress too. Without the exchange it changes by 0.03 to 0.09, and 2 to 7% of the source
  then fits no answer at all (computed, K3).
- **Is the map's equation solvable?** Where dphi has an inverse it isn't a further condition: Einstein's equations, with
  nothing left along the sheets, imply it (exact). Where dphi has no inverse, J must vanish along the lost direction.
- **On the closed S^4 the inverse is everywhere** (deduced). H is finite and 3h + 6 Hess F/F is above nought (at least
  2.0 at eps 0.1, K7), so dphi kills no direction. Four plain numbers can't do it: such a map of an S^4 always folds.
- **Don't solve it on a frozen shape** (computed, K7). Alone, the map's operator has -2 (the 5 one-lobed slopes) and 0
  (the 10 turns) among its values, so there would be conditions. With gravity's rules kept, both are gone.
- **Symmetries:** a turn that leaves F alone asks for no net twist. J.turn = 0 at every point, so it holds by itself.
- **The zero mode** is gravity's own wave, as usual. Next: the size mode, m^2 = 0.027 at eps 0.1, then 3.9 and up.
- **So the branch is plausible for a pole raised enough** (deduced, not proven). "Weak" has to mean weak against eps^2:
  8 pi G rho R^2 well under m^2 R^2, so 0.027 at eps 0.1. For A = 0 still fields swing as cos(kr)/r and don't settle.
- **No action is needed, but there is one.** The exchange is the same as letting the fluid read its hidden place off
  phi. A mass that goes as F(phi) gives the same first-order load for dust, but not with hidden stress (exact).
- **Second order:** the condition is J = 0 along phi = const (exact). With points 1 and 2 of section 0 mended it is met
  at every order. Simplest: labels with phi = y. The slip is small: 2 xi.dlnF is under 0.4% of N at eps 0.1 (computed
  once, not in the script, in labels without mixed parts, for spread matter).

## 3. Motion as matter: each step
| step | verdict | what it assumes |
|---|---|---|
| null streams: sum p_hidden = D4 | exact | no rest mass in eight dimensions. A field at rest isn't such a stream |
| the lift needs -2 D4 | exact, as -D4/2 in each direction | the hidden shape held rigid; rho goes as F^2 |
| rho_kin/rho <= 2/5 | exact as a linear bound | streams spread evenly; no visible push in sum; four directions |

- **General form** (exact, K10): rho_kin/rho <= (1 + P/rho)/(2(1 + s)). s: the largest share of one direction, 1/4 if
  even. P: the summed visible push of the rest. Even and P = 0 gives 2/5, one way gives 1/4.
- **Does the field state supply the tension? Not by itself, if it sits at our place** (exact). Whatever holds a small
  still lump has a hidden push that just cancels the lump's: the sum over both is 0, not -2 D4. It could only be more if
  the stress runs right round the hidden space or out to the walls.
- **The inner shape must respond, and it does** (computed, K9). In the closed model with no hidden stress at all, light
  bends as gamma = 0.98 far beyond the size mode's reach, 0.50 at it, 0.21 inside. All hidden motion: 0.97, 0.33, 0.01.
  With b = -rho/2 it is 1 at every distance and nothing responds. *In our warped shape the same* (READ,
  `TENSION-759.md`): the walls and the bulk answer with b = -(rho - 3p)/2 on the mean, and gamma goes to 1.
- **So 2/5 limits a rigid shape and not matter.** All matter as motion (635) has rho_kin = rho. It can't go with a rigid
  shape. It can with one that answers. The price is close by, where light would bend wrongly.

**Agreed:** the endless lift fails for lasting curvature (757). **Not worked:** the roots, a full star, moving bodies.

**For M, in plain words.** Two bodies pull each other equally and oppositely, also when they sit at different depths.
Far away the pull is the ordinary one, and the difference dies off with the square of the distance. The entry's way of
holding matter on its sheets works: the four fields take up the push, and nothing depends on how we name the hidden
places. One condition: a sheet has to be marked by the fields and not by our own labels. Matter as hidden motion is
fine too, as long as the hidden shape may answer to it. In a stiff shape at most two fifths of matter could be such
motion. Our shape isn't stiff.
