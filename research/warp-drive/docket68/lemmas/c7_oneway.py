#!/usr/bin/env python3
"""c7_oneway.py -- item 282: claim C7 (the chain's rows that rested on M1 alone, re-read at the small end) re-posed on
the glued one-way object.  C7 as verified (rows_small.py, items 263, 271) is kept as written with its item-281 note;
this is its one-way form, after C1's, C4's and C5's.  Worked in the conversation (computed with sympy, exact where
marked; STRUCTURAL where marked; deduced where marked; not verified by a separate session; not seated); 2026-10-12.

  V0 (read) M's item-282 words, verbatim in the rulings file.
  V1 (computed, exact; kept, rows_small G1s) One exact energy: E(N) = 3 pi c^4 r_h(N)^2/(8 G5), the Komar mass at
     r_h(N) (C4 N1), with the C7 verifier's figures (the example's E 5.32e-8 of the record's; T3/E3 flipping at the
     small end).  Re-posed: the README is held on the horizon's 3-sphere at r_h (C2 R1) -- the sphere where the faces lie
     -- not on "the bridge's least sphere".
  V2 (STRUCTURAL; G3s re-posed) "Both holds at least size": at the small end the hold is the horizon at r_h, on our
     face from the opening and on position 2's to its closing (c1_oneway K2), 2 pi^2 r_h^3 = 4 N ln2 l5^3.  The throat as
     the narrowest sphere of the eternal hole's t = 0 slice is dropped (282); there is no static throat (the C1 and C7
     verifiers), and r_h takes r0 = 2m's place without the relation carrying (2 G E/c^4 = 1.89e-15 r_h, kept).
     [Item 315 (V9 (1)): the identity holds on each face in that side's own l5 (240 (b)).]
     [Item 319 (V12 (Q3), (Q7 f)): "no static throat" is the C1 verifier's (254 (3)), not the C7 verifier's; the faces,
     V2's identity on both and the 33.4 clocks are the construction's single chart, position 2's r_h and l5 ours.]
  V3 (computed, exact; H2tu-s re-posed) The horizon's trace on each plane is r = r_h.  Position 2's plane reads the same
     f because the bounce's map (U, V) -> (-U, -V) is an isometry of the Kruskal form (b_bounce Q1) -- position 2's
     reading of its own side, nothing passing back -- not because the eternal solution's two exteriors are isometric.
     The 2-area reading, 6.6e14 N at the example, is kept with the verifier's qualification (a 4D-G reading).
     [Item 315 (V9 (1), V10 (3)): narrowed -- each plane reads its own horizon's trace, position 2's mass its own (240);
     that its r_h equals ours is the effective geometry's simplification, not claimed.  The 2-area reading is stated as
     the 4D-G reading of a 5D horizon it is.]
  V4 (computed; O1b/O1c re-posed, c5_oneway U1) The passage runs through the bounce, each part of the README falling to
     the quantum region in at most one clock; the interior's r = 0 is where the quantum region stands (273), not a
     singularity admitted outside a slice.
  V5 (computed, exact; O2s kept and re-read, i_oneway I3) The horizon is not extremal, kappa = c^2/r_h.  The C7
     verifier's qualification (3) -- the exponential white-hole blueshift returning at O1a's exit, e^66980 over the
     write's floor -- is carried by inflow from position 2 onto its face, which the one-way object excludes: nothing from
     position 2's exterior meets its white-hole face.  The threat is closed by 270, not by a mitigation; the results
     that rested on kappa = 0 (stability S5b, o3_hold O3c, write_cypher W4, marked at 281) stay as marked.
     [Item 315: the closure recomputed in V9 (5), not taken from i_oneway I3; the rows resting on kappa = 0 are other
     rows, not claimed by C7 (V10 (6)).]
     [Item 319 (V12 (Q1)): "closed by 270, not by a mitigation" did not stand -- the threat is carried by position-2
     rays that hug the face and never meet it; it is bounded over the face's open period, not excluded (V12).]
  V6 (computed, exact; kept) Z1t-s, Z2r-s, B2t-s and E4r-s, outside the hole: the 5D null energy zero on the radial ray,
     the plane's traceless G^a_b = (r_h^2/r^4) diag(1, 1, -1, -1), the Weyl reading's sign and size with the verifier's
     qualifications (rows_small's own checks).
     [Item 315 (V10 (1)-(4)): each qualification stated as a result with its scope, or left out of the claim.]
  V7 (the cypher NOT-RUN, stated) V1-V6 re-post rows and their figures; the object's causal order is c1_oneway K6's run.
     [Item 315: V8 puts C7's question through the calculator; V7 stands for V1-V6 as built.]
  V8 (computed; item 315) C7's question through the calculator, in the form C1's, C4's and C5's questions stand in
     (c4_residue R12; c5_oneway U7): clause by clause, one condition over the four interiors, tension and matter at
     statistics' rank over the population (F18; 292, 295), the question cell the quantum bounce's row at C4's (t, m).
     The rows are read from b_interior's cells, not set by hand: G1s, O2s, Z1t-s/Z2r-s, E4r-s and V5 are figures outside
     the hole and hold where the exterior is Tangherlini -- every interior but the inner horizon, whose charge or spin
     (B3) changes it (singular 1, inner 0, quantum 1, shell 1); G3s needs both faces, ours and position 2's (B6's
     one_way: singular 0, inner 1, quantum 1, shell 1); H2tu-s needs both faces and both exteriors Tangherlini, and V4's
     passage needs B6's complete route (singular 0, inner 0, quantum 1, shell 1).  Result: every clause 1 at orders 2
     and 3, the lawful orders, under all 96 codings (24 orderings x 4 orientations); 211's audit flags no key and no
     one-hot on any clause.  Control: the continuation alone, without tension and matter, is refused on every clause.
     [Item 489, beside the text: under M-NO-CAUCHY (484) the inner horizon's row is not computed (--record keeps it):
     over the three interiors left the result is the same, every clause 1 at orders 2 and 3 under all 24 codings, no
     key and no one-hot -- the inner horizon's row never carried the answer.]
     As for C4 and C5 (item 310 (4); c5_oneway U11 (13)), the agreement is a result about the rows, not a further
     computation of them: C7's rows do not turn on tension or matter once the interior is fixed, and the answer at the
     bounce is its own row read back.  [Item 317 (V11 (Q6)): the first half is the entered constancy read back.]
     [Item 319 (V12 (Q7 d), (e)): the control's refusal is the encoding's (its index keyed, K individuating every
     cell; 211), as c5_oneway U7 says; and with the other three interiors' rows flipped every clause still returns 1
     in 96/96 (computed), so V8's answer is the quantum bounce's row read back and nothing else.]
  V9 (computed where marked, deduced where marked; item 315) C7 against C1's, C4's and C5's verifications (items 304,
     310) and C5's U9-U11.
     (1) Position 2's reading, 240 (READ, M verbatim: "The mass on position 2's side is not equal to ours"; the C4
     verifier's (3)).  V3's "position 2's plane reads the same f" is narrowed: each plane reads its own horizon's trace,
     r = that side's r_h, position 2's mass being its own (M-P2-MASS-OWN); that position 2's r_h equals ours holds only
     in the two-exterior effective geometry with position 2's constants taken as ours -- the construction's
     simplification, not claimed.  V2's identity 2 pi^2 r_h^3 = 4 N ln2 l5^3 holds on each face in that side's own l5
     (the board's reading 240 (b), carried: "its throat holds exactly the README at position 2's own bit area").
     (2) G5 under the 2 : 1 bulk (the C4 verifier's, outside its claim; computed).  r_h is fixed by the README's bits
     in units of l5, so V1's E moves as (G5/G ell)^(-1/3): 1.404e9 J, 1.226e9 J at (3/2) G ell, 1.769e9 J at G ell/2 --
     each below ledger.py's assembly ceiling 1.1947e10 J, so the C7 verifier's T3/E3 flip at the small end stands on
     every G5; the readings H2tu-s's 6.6e14 N and E4r-s's -4.4e14 E move by the same factor (6.9e14 and -4.6e14; 8.7e14
     and -6.7e14); every clock-denominated figure is unchanged (c5_oneway U9).
     [Item 319 (V12 (Q2), (Q4)): with the measured G held, H2tu-s and E4r-s move as (G5/G ell)^(+2/3) -- 8.66e14 N and
     -5.77e14 E at (3/2) G ell, 5.00e14 N and -2.77e14 E at G ell/2 -- and K2's 33.4 clocks to 33.28 and 33.65; E as
     stated.  T3/E3 are those rows' (V10 (6)), with item 239's softening.]
     (3) The far hemisphere (the C4 verifier's reading at c4_residue R8): a warp-order question; C7 is claimed at flat
     order, as M1 is, where both halves of the hole are Tangherlini's (deduced), at most (r_h/ell)^2 = 9.3e-31.
     [Item 317 (V11 (Q8)): at O(r_h/ell) = 8.0e-16, not its square.]
     (4) V4's passage now stands on c5_oneway U11 (4): every timelike and null route crosses the core; and V2's
     "position 2's face" is reached by the README as its own image under the forced map (U, V) -> (-U, -V), a
     consequence of M's 273 (c5_oneway U10, U11 (9); c4_residue R13).  [Item 317 (V11 (Q3), (Q7)): forced on 270 (a)'s
     single chart; the README's image is the time symmetry of M's construction, deduced.]
     (5) V5's closure recomputed here rather than taken from i_oneway I3 (not separately verified): on the Kruskal form
     -F dU dV + r^2 dOmega^2 a future causal vector has dU >= 0 and dV >= 0, so from position 2's exterior (U' > 0,
     V' < 0 in Q1's image chart) U' never decreases and never reaches its white-hole face U' = 0 (computed): no inflow
     from position 2 meets the face, so neither the exponential blueshift of the C7 verifier's (3) nor Eardley's or
     Barcelo's instabilities, which need that inflow (c_junction J2, J5), arise.
     [Item 319 (V12 (Q1), (Q7 a)): refuted as a closure -- the fact is deduced, not computed, and holds in every white
     hole, the eternal one included; the threat rides on rays that hug the face and never meet it (V12).]
     (6) K2's closing of position 2's face within 33.4 clocks rests on c_junction J1, whose input c4_residue R7
     re-derived from the Killing field alone (one-way), with R7's item-310 note on the sign.
  V10 (deduced, with what is computed marked; item 315, M-NO-RESIDUE-TO-VERIFIER, 314) C7's residue closed to
     completion: the qualifications V1-V6 carried are each stated as a result with its scope, or left out of the claim
     with the reason.
     (1) Z1t-s and Z2r-s: both readings zero on the radial ray -- exact for the matter-free flat-order equator, which is
     what C7 claims (flat order, as M1); semiclassically the hole's outgoing flux loads the plane (c4_oneway P5, 0.29
     sigma at r_h), below 1% beyond 4.9 r_h and its bending below 1% beyond 8.4 r_h (c4_residue R11, computed), so the
     zero is C7's classical statement, as "C4 is classical" was closed for M1 (R11).
     [Item 319 (V12 (Q5)): the matter-free equator is a limit (184: "There are no matter free planes"); on M's plane
     the zero holds to M1-c's order in our matter (271 (4)).]
     (2) E4r-s: claimed for r_h << R << ell -- the five-dimensional field energy between the horizon and any sphere zero,
     the plane's 4D reading -(4/(3 pi))(ell/r_h)(1 - r_h/R) E, -4.4e14 E at the example, its ratio to E falling as
     N^(-1/3) ell^(2/3) (the C7 verifier's (1), (5), (6), all results); its value at r = ell, the r << ell form at its
     edge, is not claimed.
     (3) H2tu-s: the trace's 2-area read in the plane's bits, 6.6e14 N at the example, is a 4D-G reading of a 5D
     horizon -- stated as what it is; the 2N/pi at the crossover r_h = ell lies outside the small end (r_h < 0.1 ell)
     and is not claimed.
     (4) G3s: the hold at r_h takes r0 = 2m's place and the relation does not carry (2 G E/c^4 = 1.89e-15 r_h) -- a
     result.
     (5) O2s: kappa = c^2/r_h, a result; the exterior's mode stability (Ishibashi and Kodama, READ through
     B4D-STAGE1.md) is not part of C7's claim; the white-hole horizon's instabilities need inflow, which (V9 (5))
     never meets the face.
     [Item 319 (V12 (Q1)): replaced -- the face's stability against position 2's ambient fields is bounded over its
     open period for a blackbody bath and otherwise not claimed (240), V12 (Q1).]
     (6) The rows that rested on kappa = 0 (O3's figures, o3_hold O3c, write_cypher W4, warptheorem T1, stability
     S5b; marked at 281) and the rows G1s's value moves (T3, E3), or that still carry the large end's E(N) (G2, H1, I1),
     are other rows: not claimed by C7, named so no reader takes them as C7's.
     (7) B2t-s is cited from C1 (verified, item 254; c1_oneway K1) -- a verified claim, not residue.
     With these nothing in C7 is open: every figure computed, READ, or deduced from M's rulings and verified claims.
     [Item 319 (V12 (Q6)): or the board's readings named -- 270 (a)'s single chart, 273 (a) (V11 (Q7)).]
  V11 (item 317, under 316; deduced, with what is computed marked) C7 against C5's verification -- CONFIRMED with
     qualifications, its pairing sub-claim refuted (c5_oneway U12).
     (Q1) C7 asserts no pairing: no V entry claims that the README, or anything, pairs the bounce's negative null
     energy per ray.  But V2's faces and V4's passage rest on M's 273, whose option text promised the bounce "(to be
     paired per ray under 183)", and by Raychaudhuri's identity no matter on a ray the bounce turns brings its net to
     zero.  That conflict is put to M (c5_oneway U12 (Q1)); until M rules, C7's V2 and V4 rest on a premise with an open
     question, so under 314 and 316 C7 waits for that ruling before its verifier.
     [Item 318: M, "For the math"; closed in pair_math.py -- "183 everywhere" is excluded by M's own rulings (P3), and on
     the readings that remain the negative is confined to the quantum region, every classical ray keeping 183 (P2, P4).
     273 stands, and with it C7's V2 and V4; the premise has no open question left.]
     (Q3) V9 (4)'s "the README as its own image" is the time symmetry of the construction M chose (273; Haggard and
     Rovelli's assumption (iii)), deduced from M's ruling, not READ.
     (Q6) V8's "C7's rows do not turn on tension or matter once the interior is fixed" is the entered constancy read
     back (C7 replicates each row over every class), not a result of the calculator; that the bounce's answer does not
     turn on the inner horizon's row is one.
     [Item 319 (V12 (Q7 e)): that too is the quantum row read back -- flipping every other interior's row leaves
     96/96 at 1 (computed); nothing in V8 is a result beyond the entered row.]
     (Q7) V9 (4)'s map (U, V) -> (-U, -V) is forced on 270 (a)'s single Kruskal chart, a board reading.
     (Q8) V9 (3): warp-order corrections enter at O(r_h/ell) = 8.0e-16 (m1_small's item-269 note), not (r_h/ell)^2
     (computed below); negligible either way, and C7 is claimed at flat order.
     (Q4) V1's "the README is held on the horizon's 3-sphere" is C2 R1's count -- the horizon's area holding N bits --
     not a duration: nothing within the horizon lasts more than its stay (c5_oneway U12 (Q4)); V2's "hold" is the face
     standing, which the write's floor bounds.
     The rest of C5's verdict -- the species bound in t_b, E~ < 1, the seed, the attributions -- bears on nothing C7
     uses.
  V12 (item 319; the C7 verifier's report -- CONFIRMED with qualifications, one sub-claim refuted -- checked by the
     critic in conversation and seated; computed where marked, READ where marked, deduced where marked).
     (Q1, refuted and replaced) V5, V9 (5) and V10 (5).  On -F dU dV + r^2 dOmega^2, F > 0, a causal vector has dU dV >=
     r^2 |dOmega|^2/F >= 0 (deduced), so no future causal curve from an exterior reaches its past horizon -- in every
     white hole, the eternal one included, where the blueshift exists.  It is carried by rays that never meet the face:
     an outgoing ray of Killing energy E1 and an ingoing one of E2 meet with s = 4 E1 E2/f (computed), and f ~ |U| V
     near the face, so an ingoing ray sent at advanced time v_in meets the face's emission with s growing as
     e^(-v_in/r_h), one e-fold per clock, never crossing (Eardley's mechanism; bulk/STABILITY.md S5b, READ: rays hugging
     the white-hole surface "approach the surface and never reach it").  So "nothing from position 2 enters the passage"
     does not exclude it.  The board's reading that 276 bars position 2's own fields from the face is not taken: 240's
     M-SURVIVABILITY (M: "Survivability of the object when contained in position 2 depends on how well it is equipped to
     mitigate") puts position 2's variances on the object.  What limits the threat on the one-way object is the face's
     open period: the face is open at most 33.4 clocks (V9 (6), c_junction J1), so a hugging ray gathers at most e^33.4
     = 3.3e14 (c_junction J5, computed).  Against Barcelo's threshold of 0.28 E (c_junction J2, READ), a blackbody bath
     of position 2 from 3 K to 1e10 K delivers onto the face's sphere over the open period, with that blueshift, 2.2e-57
     to 2.8e-19 J -- 65 and 27 orders below (computed).  C7 claims that bound; the face's stability against position 2's
     other ambient fields is its variances (240) and not claimed.
     [Item 489, beside the text (F1 of the 488 verification): J1's period was withdrawn at 427.  On 390 the face is
     open while the README is within it, the write, 8.63e14 clocks (face2_open W2); over that the bound above is void,
     and the face's holding is face2_open's (W3-W6): FACE2s, OPEN.  V12's figures stand as the withdrawn model's.]
     (Q2) V9 (2): with the measured G held, r_h moves as g^(1/3), g = G5/(G ell), and both 4D-G readings -- H2tu-s =
     (2/pi)(G5/G)/r_h and E4r-s, their ratio -2/3 -- as g^(+2/3): 8.66e14 N and -5.77e14 E at (3/2) G ell, 5.00e14 N and
     -2.77e14 E at G ell/2 (computed).  K2's 33.4 clocks, ln(1 + (pi/10)(ell/r_h)), moves to 33.28 and 33.65 (computed);
     its finiteness is unaffected.  E moves as g^(-1/3), as stated.
     [Item 341 (the C8 verifier's (Q4), outside C8): "K2's 33.4 clocks ... moves to 33.28 and 33.65" moves only r_h
     inside the logarithm, whose prefactor (pi/10)(ell/r_h) has G5 = G ell built into E. With sigma fixed and E as
     g^(-1/3), as stated here, the prefactor carries 1/g as well -- 32.88 and 34.34 clocks, the bound e^34.34 = 8.2e14;
     with sigma = 3 c^4/(4 pi G5 ell), 33.28 and 33.65 stand (c8_level V10, computed). The record does not fix how sigma
     moves with G5; the finiteness is unaffected either way.]
     (Q3) C7's position-2 statements -- V2's face and its 33.4 clocks, V3's trace, V4's emergence, V9 (4)'s image -- are
     claims about the construction's single chart, where the map (U, V) -> (-U, -V) fixes one r_h on both faces and V2's
     identity then fixes position 2's l5 at ours (deduced).  Under 240 what carries to position 2's own laws is the
     face's existence and the finiteness of its closing, not the figures or the isometry.
     (Q4) C7 claims E below ledger.py's 1.1947e10 J ceiling on every G5; what that does to T3 and E3 belongs to those
     rows (V10 (6)), with item 239's softening (rows_small G1s: "softens this, it does not remove it").
     (Q5) The radial zero of Z1t-s/Z2r-s is exact in the matter-free flat-order limit (184: a limit, not M's
     configuration); on M's plane it holds to M1-c's order in our matter (271 (4)).
     (Q6) V10's closing line: every figure computed, READ, or deduced from M's rulings, verified claims, or the board's
     readings named -- 270 (a)'s single chart and 273 (a) (V11 (Q7)).
     (Q7) (a) V9 (5)'s fact is a one-line deduction, not a computation (relabelled).  (b) The mutant v9_past_allowed now
     admits a past-directed step, (-1, -1), not the spacelike (-1, 1).  (c) V5's check no longer reads i_oneway I3's set
     flag; it reads O2s and this entry's bound.  (d) V8's control is refused on an index 211 flags keyed, so the refusal
     is the encoding's.  (e) Flipping the other three interiors' rows leaves every clause 1 in 96/96 (computed): V8's
     answer is the quantum row read back and nothing else (V11 (Q6) noted).  (f) "No static throat" is the C1 verifier's
     (254 (3)).
     Outside C7, recorded (pair_math's item-319 note): P0's 177 string is the board's question and its 183 string the
     "Carried as M's" restatement, M's option text reading "zero net along each light ray"; P1's example illustrates the
     identity, not P2's confinement, and is not R6's Tangherlini-outside-a-core metric; P2's "keeps 183" means net >= 0
     -- a classical ray crossing the README carries net > 0, not 183's zero; P3 holds with 273, 270 and 276 fixed; P4's
     "nothing turns on the name" overstates -- 117/120 hold under 177's appearance and fail under "183 governs classical
     rays only"; Friedman, Schleich and Witt's "(M, g_ab)".  And c5_oneway U12 (Q6)'s one "result" is the quantum row
     read back too (its item-319 note).

What C7 does not claim (item 315, M-NO-RESIDUE-TO-VERIFIER) -- each left out with its reason, none open in C7.
  - That position 2's r_h or mass equals ours: 240 (V9 (1)).  [Item 319: C7's position-2 figures are the
    construction's single chart, where they are ours; under position 2's own laws only the face's existence and the
    finiteness of its closing carry (V12 (Q3)).]
  - [Item 319] The face's stability against position 2's ambient fields beyond the blackbody bound (240; V12 (Q1)).
  - [Item 319] What E's place below the ceiling does to T3 and E3: those rows' (V12 (Q4)).
  - [Item 317] That anything pairs the bounce's negative null energy per ray (V11 (Q1)).
  - Anything at warp order in r_h/ell, or semiclassical near the hole: C7 is classical at flat order, as M1 (V9 (3),
    V10 (1)).
  - E4r-s at r = ell, H2tu-s at the crossover (V10 (2), (3)); the exterior's mode stability (V10 (5)).
  - The other rows V10 (6) names, and the rows resting on more than M1 (M1P2x, WRITE, ARRIVAL, CLOSE).

What this does not show.
  - The rows resting on more than M1 (M1P2x, WRITE, ARRIVAL, CLOSE), as in rows_small.  [Item 315: not claimed.]
  - The O3 row's figures re-derived without kappa = 0 (marked at 281, not re-posed here).  [Item 315: O3's row, not
    C7's (V10 (6)).]

Imports rows_small.py, b_bounce.py, c1_oneway.py, c5_oneway.py, i_oneway.py, c4_oneway.py, calculator.py,
b_interior.py, index_audit.py and research/warp-drive/hlaw.py by path.  Stdlib + sympy.
python3 c7_oneway.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import itertools
import math
import os
import sys
from collections import Counter

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
M282 = "Re-pose them one-way (Recommended)"


def _load(name, key):
    spec = importlib.util.spec_from_file_location(key, os.path.join(HERE, name))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[key] = mod
    saved = list(sys.path)
    sys.path[:0] = [HERE]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    return mod


def checks_of(name, key, mut=None):
    m = _load(name, key)
    if mut:
        m.MUT[mut] = True
    try:
        return {n.split()[0]: ok for n, ok in m.checks(m.compute())}
    finally:
        m.MUT.clear()


INTERIORS = ("singular", "inner", "quantum", "shell")
C7VALS = {"G1s": {"singular": 1, "inner": 0, "quantum": 1, "shell": 1},     # outside the hole, exterior Tangherlini
          "G3s": {"singular": 0, "inner": 1, "quantum": 1, "shell": 1},     # both faces (B6's one_way)
          "H2tu-s": {"singular": 0, "inner": 0, "quantum": 1, "shell": 1},  # both faces, both exteriors Tangherlini
          "O2s": {"singular": 1, "inner": 0, "quantum": 1, "shell": 1},
          "Z1t/Z2r": {"singular": 1, "inner": 0, "quantum": 1, "shell": 1},
          "E4r-s": {"singular": 1, "inner": 0, "quantum": 1, "shell": 1},
          "V4": {"singular": 0, "inner": 0, "quantum": 1, "shell": 1},      # B6's complete route
          "V5": {"singular": 1, "inner": 0, "quantum": 1, "shell": 1}}
# [item 489, F11 of the 488 verification] M-NO-CAUCHY (484): "there are no chaucy horizons. If you are calculating
# anything involving a chaucy horizon, you have already failed."  The inner horizon's row (a Cauchy horizon, b_interior
# B3) is not computed unless the record is asked for (--record); V8 is taken over the three interiors left.
RECORD = "--record" in sys.argv
if not RECORD:
    INTERIORS = tuple(k for k in INTERIORS if k != "inner")
    C7VALS = {c: {k: v for k, v in row.items() if k != "inner"} for c, row in C7VALS.items()}
NCOD = math.factorial(len(INTERIORS)) * 4                            # orderings x orientations: 24 (96 on the record)
F18 = {(1, 1): {1}, (1, 0): {0, 1}, (0, 1): {1}, (0, 0): {0, 1}}
_V8 = {}


def calc_question():
    """V8: C7's question through the calculator, in the form C4's and C5's stand in (c4_residue R12, c5_oneway U7)"""
    key = tuple(sorted(k for k in MUT if k.startswith("v8_")))
    if key in _V8:
        return _V8[key]
    C4 = _load("c4_oneway.py", "c7o_c4")
    CA = _load("calculator.py", "c7o_calc")
    HL = C4._load_path(os.path.join(os.path.dirname(D68), "hlaw.py"), "c7o_hl")
    IA = _load("index_audit.py", "c7o_ia")
    cells = _load("b_interior.py", "c7o_bi").cells()
    keys = {"singular": (0, "none", "ours"), "inner": (1, "none", "pos2"), "quantum": (0, "quantum", "pos2"),
            "shell": (0, "shell", "pos2")}
    outside = {k: 1 - keys[k][0] for k in INTERIORS}                     # B3: no inner horizon, exterior Tangherlini
    if MUT.get("v8_inner_tangherlini"):
        outside["inner"] = 1                                             # the mutant: the inner horizon's exterior
    oneway = {k: cells[keys[k]]["one_way"] for k in INTERIORS}           # B6: both faces
    complete = {k: cells[keys[k]]["complete"] for k in INTERIORS}        # B6: a complete, regular route
    both = {k: oneway[k] * outside[k] for k in INTERIORS}
    vals = {"G1s": outside, "G3s": oneway, "H2tu-s": both, "O2s": outside, "Z1t/Z2r": outside, "E4r-s": outside,
            "V4": complete, "V5": outside}
    vals = {c: dict(v) for c, v in vals.items()}
    pop = not MUT.get("v8_no_population")
    out, audit = {}, {}
    for k in (2, 3):
        res = Counter()
        for perm in itertools.permutations(range(len(INTERIORS))):
            kmap = dict(zip(INTERIORS, perm))
            for tf, mf in itertools.product((0, 1), repeat=2):
                tq, mq = 1 ^ tf, 1 ^ mf
                at = (kmap["quantum"], tq, mq) if pop else (kmap["quantum"],)
                names = ["K", "t", "m"] if pop else ["K"]
                views = dict(order=(0,), algebra=(0,), geometry=(0,), information=(0,),
                             statistics=(0, 1, 2) if pop else (0,))
                ans = []
                for cl in C7VALS:
                    kn = []
                    for kk in INTERIORS:
                        for (t, m) in (F18 if pop else [(1, 1)]):
                            tt, mm = t ^ tf, m ^ mf
                            if (kk, tt, mm) == ("quantum", tq, mq):
                                continue
                            kn.append(((kmap[kk], tt, mm) if pop else (kmap[kk],)) + (vals[cl][kk],))
                    ans.append(C4._staged(CA, HL, names + [cl], kn, at, views, k)["answer"])
                    if k == 2 and perm == tuple(range(len(INTERIORS))) and (tf, mf) == (0, 0):
                        a = IA.audit_index(names + [cl], kn)
                        audit[cl] = bool(a["keys"] or a["onehot"])
                res[tuple(ans)] += 1
        out[k] = res
    _V8[key] = dict(out=out, audit=audit, vals=vals)
    return _V8[key]


def against():
    """V9: C7 against C1's, C4's and C5's verifications -- G5's factor on V1's figures; V5's closure recomputed"""
    RS = _load("rows_small.py", "c7o_rs2")
    o = RS.compute()
    E, bits, field = o["r1"]["E_s"], o["ex"]["bits2_over_N"], o["ex"]["field_over_E"]
    lr = o["ex"]["ell_over_rh"]
    # [item 319 (V12 (Q2))] the measured G held: r_h ~ g^(1/3), the 4D-G readings ~ (G5/G)/r_h ~ g^(2/3)
    gx = -1 / 3 if MUT.get("v12_g5_old") else 2 / 3
    g5 = {g: dict(E=E * g ** (-1 / 3), bits=bits * g ** gx, field=field * g ** gx, below=E * g ** (-1 / 3) < 1.1947e10,
                  k2=math.log(1 + math.pi / 10 * lr * g ** (-1 / 3))) for g in (1, 1.5, 0.5)}
    # V5: future causal vectors of -F dU dV have dU, dV >= 0 -- from U' > 0 the face U' = 0 is never reached
    dU, dV = sp.symbols("dU dV", real=True)
    future = [(a, b) for a in (0, 1, 2) for b in (0, 1, 2) if a + b > 0]
    if MUT.get("v9_past_allowed"):
        future += [(-1, -1)]                                              # the mutant: a past-directed step admitted
    causal = all(-a * b <= 0 for a, b in future)
    U0 = sp.Rational(1, 10)
    reach = any(U0 + 20 * a <= 0 for a, b in future)                      # twenty steps toward the face
    return dict(g5=g5, causal=causal, never=not reach, warp=(1 / lr) ** 2,
                warp1=1 / lr)                                   # [item 317 (Q8)] warp order enters at O(r_h/ell)


def hugging():
    """V12 (Q1): the blueshift rides on rays that hug the face; bounded by the face's open period (c_junction J5)"""
    f, E1, E2 = sp.symbols("f E1 E2", positive=True)
    out_, in_ = sp.Matrix([0, 2 * E1 / f]), sp.Matrix([2 * E2 / f, 0])  # (p^u, p^v) on -f du dv, p . d_t = -E
    g = sp.Matrix([[0, -f / 2], [-f / 2, 0]])
    s_cm = sp.simplify(-((out_ + in_).T * g * (out_ + in_))[0])
    v, k = sp.symbols("v_in kappa", real=True)
    growth = sp.simplify(sp.diff(sp.log(s_cm.subs(f, sp.exp(k * v))), v))   # f ~ |U_e| V, V = e^(kappa v_in)
    CJ = _load("c_junction.py", "c7o_cj")
    x = CJ.example(CJ.seen())
    blue = 1.0 if MUT.get("v12_no_hugging") else x["blue"]                   # the mutant: hugging rays read as excluded
    dose = {T: x["bath"][T] * blue for T in x["bath"]}
    return dict(s=s_cm, growth=growth, blue=blue, dose=dose, threshold=x["threshold"],
                orders={T: math.log10(x["threshold"] / d) for T, d in dose.items()})


def compute():
    rs = checks_of("rows_small.py", "c7o_rs")
    bb = checks_of("b_bounce.py", "c7o_bb")
    c1 = checks_of("c1_oneway.py", "c7o_c1", "opens_at_bifurcation" if MUT.get("faces_at_bifurcation") else None)
    c5 = checks_of("c5_oneway.py", "c7o_c5")
    return dict(rs=rs, bb=bb, c1=c1, c5=c5, cq=calc_question(), ag=against(), hg=hugging())


def report(o):
    print("c7_oneway.py -- claim C7 re-posed on the one-way object (item 282)\n")
    for k in ("rs", "bb", "c1", "c5"):
        print("  %s %s" % (k, o[k]))
    cq = o["cq"]
    for k in (2, 3):
        print("V8 order %d over %d codings: %s" % (k, NCOD, dict(cq["out"][k])))
    print("V8 211's audit per clause: %s" % cq["audit"])
    for g, v in o["ag"]["g5"].items():
        print("V9/V12 G5 = %.1f G ell: E %.4g J (below the ceiling: %s), H2tu-s %.3g N, E4r-s %.3g E, K2 %.2f clocks"
              % (g, v["E"], v["below"], v["bits"], v["field"], v["k2"]))
    h = o["hg"]
    print("V12 s = %s; d ln s/d v_in = %s; a hugging ray's blueshift over the open period %.3g; a blackbody bath with "
          "it %.2g J (3 K) to %.2g J (1e10 K), %.0f and %.0f orders below 0.28 E" % (
              h["s"], h["growth"], h["blue"], h["dose"][3.0], h["dose"][1e10], h["orders"][3.0], h["orders"][1e10]))
    print("V9 future causal steps keep dU, dV >= 0: %s; position 2's face never reached from its exterior: %s; "
          "r_h/ell = %.2g (warp order, item 317), its square %.2g" % (o["ag"]["causal"], o["ag"]["never"],
                                                                      o["ag"]["warp1"], o["ag"]["warp"]))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    rul = " ".join(open(RULINGS, encoding="utf-8").read().split())
    add("V0 M's item-282 words verbatim in the rulings file", M282 in rul)
    rs = o["rs"]
    add("V1 E(N) the Komar mass at r_h(N), with the C7 verifier's figures (rows_small G1s, R1)",
        rs.get("G1s") and rs.get("R1"))
    add("V2 the hold is the horizon at r_h, on both faces, V = 0 on neither (rows_small G3s/H2tu-s, c1_oneway K2)",
        rs.get("G3s/H2tu-s") and o["c1"].get("K2"))
    add("V3 the bounce's map is an isometry keeping U V (b_bounce Q1); each plane reads its own horizon's trace "
        "(V9 (1), item 315)", o["bb"].get("Q1"))
    add("V4 the passage through the bounce (c5_oneway U1)", o["c5"].get("U1"))
    h = o["hg"]
    add("V5 kappa = c^2/r_h (rows_small O2s); the white-hole blueshift bounded over J1's open period (V12 (Q1), "
        "item 319; that period withdrawn at 427, face2_open at 489)", rs.get("O2s") and "%.2g" % h["blue"] == "3.3e+14")
    add("V6 Z1t-s/Z2r-s and E4r-s, outside the hole (rows_small)", rs.get("Z1t-s/Z2r-s") and rs.get("E4r-s"))
    cq = o["cq"]
    add("V8 C7's question through the calculator in R12's form: the rows read from b_interior's cells; every clause 1 "
        "at orders 2 and 3 under all %d codings; no key or one-hot (item 315; the inner horizon's row excluded, 484, "
        "item 489)" % NCOD,
        cq["vals"] == C7VALS and all(cq["out"][k] == Counter({(1,) * len(C7VALS): NCOD}) for k in (2, 3))
        and not any(cq["audit"].values()))
    ag = o["ag"]
    rul_ok = "The mass on position 2's side is not equal to ours" in rul
    ok = rul_ok and all(v["below"] for v in ag["g5"].values()) and "%.4g" % ag["g5"][1.5]["E"] == "1.226e+09"
    ok &= "%.4g" % ag["g5"][0.5]["E"] == "1.769e+09" and ag["causal"] and ag["never"]
    ok &= "%.2g" % ag["warp"] == "9.3e-31" and "%.2g" % ag["warp1"] == "9.6e-16"
    ok &= ["%.3g" % ag["g5"][g][q] for g in (1.5, 0.5) for q in ("bits", "field")] == ["8.66e+14", "-5.77e+14",
                                                                                     "4.16e+14", "-2.77e+14"]
    ok &= ["%.2f" % ag["g5"][g]["k2"] for g in (1, 1.5, 0.5)] == ["33.42", "33.28", "33.65"]
    add("V9 against the verifications (item 315): 240's words read; V1's E below the ceiling on every G5 (1.226e9, "
        "1.769e9 J); no future causal curve from position 2's exterior reaches its face; warp order at O(r_h/ell) = "
        "8.0e-16 (item 317)", ok)
    f, E1, E2, k = sp.symbols("f E1 E2 kappa", positive=True)
    ok = sp.simplify(h["s"] - 4 * E1 * E2 / f) == 0 and sp.simplify(h["growth"] + sp.Symbol("kappa", real=True)) == 0
    ok &= "%.2g" % h["blue"] == "3.3e+14" and ["%.2g" % h["dose"][T] for T in (3.0, 1e10)] == ["2.2e-57", "2.8e-19"]
    ok &= all(v > 26 for v in h["orders"].values())
    add("V12 (item 319) the blueshift rides on rays that hug the face: s = 4 E1 E2/f, one e-fold per clock; bounded by "
        "e^33.4 = 3.3e14 over J1's open period (withdrawn, 427; face2_open, 489); a blackbody bath with it 2.2e-57 to 2.8e-19 J, 27 orders or more below "
        "0.28 E; the G5 readings as g^(2/3), K2 33.28-33.65 (V9)", ok)
    return res


MUTANTS = {"faces_at_bifurcation": "our face opened at U = V = 0 (through c1_oneway)",
           "v12_no_hugging": "rays hugging position 2's face read as excluded, no blueshift (V12 (Q1))",
           "v12_g5_old": "the 4D-G readings moved as g^(-1/3) (V12 (Q2))",
           "v8_no_population": "C7's question without tension and matter, the continuation alone (V8)",
           **({"v8_inner_tangherlini": "the inner horizon's exterior read as Tangherlini (V8)"} if RECORD else {}),
           "v9_past_allowed": "a past-directed step admitted toward position 2's face (V9)"}


def selftest():
    r_ = checks(compute())
    for n, ok in r_:
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))
    k = sum(ok for _, ok in r_)
    print("selftest: %d/%d" % (k, len(r_)))
    return k == len(r_)


def mutants():
    caught = 0
    for kk, desc in MUTANTS.items():
        MUT.clear()
        MUT[kk] = True
        try:
            failed = [n.split()[0] for n, ok in checks(compute()) if not ok]
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-20s %-58s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
