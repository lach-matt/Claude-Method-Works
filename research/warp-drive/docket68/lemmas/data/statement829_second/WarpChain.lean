/- WarpChain.lean -- made by lang_829.py from warp_chain.json (md5 21200f7e1df7dea427a3cf1a4951c8ce); don't edit it,
    run the program again.
The warp chain (item 829) for Lean 4, core only: the state is a record, each step a function on it, the numbers are
fractions, each fact a line of `Facts`, each shape a line of settings, each need a `def`, each joint a theorem.
R is any ordered field: so what is proved holds for the real numbers, roots and all.
A theorem here says that the joints fit as written.  An estimate in the statement stays an estimate. -/
set_option linter.unusedVariables false
set_option linter.unusedSectionVars false
set_option linter.unusedSimpArgs false
set_option maxHeartbeats 1000000
open Classical
namespace WarpChain
variable {R : Type} [Lean.Grind.Field R] [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R]
  [Lean.Grind.OrderedRing R]

/-! ## The numbers -/
@[reducible] def light : R := 299792458
@[reducible] def depth_lo : R := (667 / 1000000000000)
@[reducible] def depth_hi : R := (10607 / 1000000000)
@[reducible] def bits_body : R := 25000000000000000000000000000
@[reducible] def bits_example : R := 2742570310000000
@[reducible] def K_size : R := (183461733 /
    5000000000000000000000000000000000000000000000000000000000000000000000000000000)
@[reducible] def K_full : R := 142579875000000000000000000000000000000000000
@[reducible] def mix : R := (57 / 50)
@[reducible] def K_lines : R := 12946565700000000000000000000000000
@[reducible] def K_lane : R := (277253343 / 100000000)
@[reducible] def K_tracks : R := (26 / 25)
@[reducible] def K_rest : R := (52441151 / 20000000)
@[reducible] def K_snap : R := (7 / 5)
@[reducible] def K_zone : R := 38
@[reducible] def K_run_lo : R := (23 / 5)
@[reducible] def K_run_hi : R := (57 / 10)
@[reducible] def K_first : R := (7 / 10)
@[reducible] def K_pair : R := (8876819 / 625000)
@[reducible] def K_ring784 : R := (159260819 / 5000000)
@[reducible] def K_low : R := (124 / 125)
@[reducible] def K_high : R := (1001 / 1000)
@[reducible] def K_win_lo : R := (53 / 10)
@[reducible] def K_win_hi : R := (119 / 20)
@[reducible] def K_centre : R := (77953591 / 2000000)
@[reducible] def K_wide : R := (1 / 4)
@[reducible] def K_share : R := (29 / 100)
@[reducible] def K_core_lo : R := (264981241 / 500000)
@[reducible] def K_core_hi : R := (192921679 / 100000)
@[reducible] def K_room : R := (49 / 25)
@[reducible] def K_into : R := (20681237 / 12500000)
@[reducible] def waist_lo : R := (1531 / 1000)
@[reducible] def waist_hi : R := (43 / 25)
@[reducible] def K_ring_lo : R := (331069997 / 100000)
@[reducible] def K_ring823 : R := (136258193 / 25000)
@[reducible] def K_d823 : R := (220760913 / 25000000)
@[reducible] def K_ring_hi : R := (210342683 / 10000)
@[reducible] def K_d_lo : R := (103597617 / 12500000)
@[reducible] def K_d_hi : R := (106849517 / 10000000)
@[reducible] def K_thread : R := (33 / 10)
@[reducible] def K_thread_q : R := (63 / 5)
@[reducible] def K_loose : R := 76135514
@[reducible] def K_stray : R := (68147901 / 50000)
@[reducible] def K_stop : R := 1000
@[reducible] def K_col : R := 1129409070000000000
@[reducible] def K_life : R := (78150011 / 250000000)
@[reducible] def K_steady : R := (1 / 100)
@[reducible] def K_cross : R := 11
@[reducible] def K_rim : R := (5562533 / 5000000)
@[reducible] def K_white : R := 49
@[reducible] def K_instant : R := 64
@[reducible] def K_owed : R := 4
@[reducible] def K_own : R := 15800
@[reducible] def K_charge : R := (9997 / 10000)
@[reducible] def K_light0 : R := (959402571 / 1000000000)
@[reducible] def K_light1 : R := (464609657 / 500000000)
@[reducible] def K_grav : R := (1 / 20000)
@[reducible] def K_leak : R := (1 / 10000)
@[reducible] def thick_lo : R := (3 / 100000000000000000000000)
@[reducible] def thick_hi : R := (1 / 10000000000000000000)
@[reducible] def K_dose : R := 350
@[reducible] def K_stock : R := (462962963 / 100000000000000000000)
@[reducible] def K_edge : R := (124766493 / 10000000)
@[reducible] def K_out_lo : R := (311916231 / 100000000)
@[reducible] def K_out_hi : R := (187149739 / 50000000)
@[reducible] def K_kinds_lo : R := 8
@[reducible] def K_kinds_hi : R := 5
@[reducible] def K_tear : R := 20
@[reducible] def K_swept : R := 44
@[reducible] def K_oneway : R := 2000000000000
@[reducible] def K_far : R := (8 / 5)
@[reducible] def K_near : R := (6 / 5)
@[reducible] def K_rest_lo : R := (1 / 20)
@[reducible] def K_rest_hi : R := (11 / 20)
@[reducible] def K_alike_lo : R := (12 / 25)
@[reducible] def K_alike_hi : R := (91 / 100)
@[reducible] def K_folds_lo : R := 8
@[reducible] def K_folds_hi : R := 340
@[reducible] def K_borne : R := 10

/-! ## The list -/
/-- sizes, letters, and what is worked out from them -/
structure Amounts (R : Type) where
  (bits depth size full thick leak alike m a b d w : R)
  (ring_at e flip e_share leave beside lump e_now e_later q tracks T : R)
  (T_out free rs rim life drift column zone below_light below_lines share1 colour : R)
  (first stay stray supply stock heat gap0 chosen beside_us feed glow rest : R)
  (folds : R)
  (same gather e_first into round charge stand_free stand_ring stand_light stand_full stand_into stand_wide : Prop)
  (centred kept near_always turns shuts whole goes_over : Prop)
/-- the things nobody has yet -/
structure Things where
  (balanced brought caught chosen_near drawn_near ends_ready entangler filled gap_held hole_ended hole_held let_go :
      Prop)
  (let_out light_free middle_made mouth_held off_plane one_start parts_whole passes_by pays_light pile_held
      reaches_both reader : Prop)
  (rest_out ring_held ring_lets_by ring_no_matter ring_one_body sharing_used shut_on_hole store stroke supplied
      throat_open to_n : Prop)
  (unsettled waist_is_middle white_held writer : Prop)
/-- what may change on the way -/
structure State (R : Type) where
  (object list carried on_way in_middle out taken copy e_ours e_way e_middle e_theirs : R)
  (gap poles_ours poles_theirs ring_ours ring_theirs tube hole over sign sign_ours sign_theirs hand : R)
  (clock_ours clock_theirs mass_over shared e_glow : R)

/-! ## The facts -/
structure Facts (t : Things) (x : Amounts R) : Prop where
  of_bits : 1 ≤ x.bits ∧ x.bits ≤ 10000000000000000000000000000000000000000
  of_depth : (667 / 1000000000000) ≤ x.depth ∧ x.depth ≤ (10607 / 1000000000)
  of_size : 0 ≤ x.size ∧ x.size ≤ 1
  of_full : 0 ≤ x.full ∧ x.full ≤ 10000000000000000000000000000000000000000
  of_thick : (3 / 100000000000000000000000) ≤ x.thick ∧ x.thick ≤ (1 / 10000000000000000000)
  of_leak : (-1) ≤ x.leak ∧ x.leak ≤ 10000000000000000000000000000000000000000
  of_alike : 0 ≤ x.alike ∧ x.alike ≤ 1
  of_m : 0 ≤ x.m ∧ x.m ≤ 1
  of_a : (9 / 10) ≤ x.a ∧ x.a ≤ 4
  of_b : 0 ≤ x.b ∧ x.b ≤ (3 / 2)
  of_d : 0 ≤ x.d ∧ x.d ≤ 40
  of_w : 0 ≤ x.w ∧ x.w ≤ (1 / 10)
  of_ring_at : (6 / 5) ≤ x.ring_at ∧ x.ring_at ≤ 8
  of_e : 0 ≤ x.e ∧ x.e ≤ 1
  of_flip : 0 ≤ x.flip ∧ x.flip ≤ 1000
  of_e_share : 0 ≤ x.e_share ∧ x.e_share ≤ 10000000000000000000000000000000000000000
  of_leave : 0 ≤ x.leave ∧ x.leave ≤ 1000000000000000000000000000000000000000000000000000000000000
  of_beside : 0 ≤ x.beside ∧ x.beside ≤ 1
  of_lump : 0 ≤ x.lump ∧ x.lump ≤ 1
  of_e_now : 0 ≤ x.e_now ∧ x.e_now ≤ 1
  of_e_later : 0 ≤ x.e_later ∧ x.e_later ≤ 1
  of_q : 0 ≤ x.q ∧ x.q ≤ 10000000000000000000000000000000000000000
  of_tracks : 0 ≤ x.tracks ∧ x.tracks ≤ 10000000000000000000000000000000000000000
  of_T : 0 ≤ x.T ∧ x.T ≤ 1000000000000000000000000000000000000000000000000000000000000
  of_T_out : 0 ≤ x.T_out ∧ x.T_out ≤ 1000000000000000000000000000000000000000000000000000000000000
  of_free : 0 ≤ x.free ∧ x.free ≤ 40
  of_rs : 0 ≤ x.rs ∧ x.rs ≤ 10000000000000000000000000000000000000000
  of_rim : 0 ≤ x.rim ∧ x.rim ≤ 10000000000000000000000000000000000000000
  of_life : 0 ≤ x.life ∧ x.life ≤ 1000000000000000000000000000000000000000000000000000000000000
  of_drift : 0 ≤ x.drift ∧ x.drift ≤ 10000000000000000000000000000000000000000
  of_column : 0 ≤ x.column ∧ x.column ≤ 1000000000000000000000000000000000000000000000000000000000000
  of_zone : 0 ≤ x.zone ∧ x.zone ≤ 10000000000000000000000000000000000000000
  of_below_light : 0 ≤ x.below_light ∧ x.below_light ≤ 100
  of_below_lines : 0 ≤ x.below_lines ∧ x.below_lines ≤ 10000000000
  of_share1 : 0 ≤ x.share1 ∧ x.share1 ≤ 1
  of_colour : 0 ≤ x.colour ∧ x.colour ≤ 10000000000000000000000000000000000000000
  of_first : 0 ≤ x.first ∧ x.first ≤ 1
  of_stay : 0 ≤ x.stay ∧ x.stay ≤ 100000000000000000000000000000000000000000000000000000000000000000000000000000000
  of_stray : 0 ≤ x.stray ∧ x.stray ≤ 10000000000000000000000000000000000000000
  of_supply : 0 ≤ x.supply ∧ x.supply ≤ 10000000000000000000000000000000000000000
  of_stock : 0 ≤ x.stock ∧ x.stock ≤ 10000000000000000000000000000000000000000
  of_heat : 0 ≤ x.heat ∧ x.heat ≤ 1
  of_gap0 : 0 ≤ x.gap0 ∧ x.gap0 ≤ 10000000000000000000000000000000000000000
  of_chosen : 1 ≤ x.chosen ∧ x.chosen ≤ 1000000
  of_beside_us : 1 ≤ x.beside_us ∧ x.beside_us ≤ 1000000
  of_feed : 0 ≤ x.feed ∧ x.feed ≤ 10000000000000000000000000000000000000000
  of_glow : 0 ≤ x.glow ∧ x.glow ≤ 10000000000000000000000000000000000000000
  of_rest : 0 ≤ x.rest ∧ x.rest ≤ 1
  of_folds : 0 ≤ x.folds ∧ x.folds ≤ 1000000
  above_T : 0 < x.T
  above_a : 0 < x.a
  above_bits : 0 < x.bits
  above_depth : 0 < x.depth
  above_e : 0 < x.e
  above_full : 0 < x.full
  above_size : 0 < x.size
  above_tracks : 0 < x.tracks
  G01 : (x.size ^ 3 = ((K_size * x.bits) * x.depth))
  G02 : ((x.full * x.depth) = (K_full * x.size ^ 2))
  G03 : ((x.q * x.depth) = ((((mix * K_lines) * x.b) * x.a ^ 2) * x.size ^ 2))
  G04 : (¬ x.charge ∨ (((K_kinds_hi * x.q) ≤ x.tracks) ∧ (x.tracks ≤ (K_kinds_lo * x.q))))
  G05 : (x.charge ∨ (x.tracks = (K_tracks * x.a ^ 2)))
  G06 : (x.e_first ∨ (((x.T * x.tracks) * x.e) = (K_lane * x.bits)))
  G07 : (¬ (x.e_first ∧ x.charge ∧ x.into) ∨ ((x.T ^ 2 * x.tracks ^ 2) = ((K_edge * K_lane) * x.bits ^ 2)))
  G58 : (¬ x.e_first ∨ (x.charge ∧ x.into) ∨ ((x.T ^ 2 * x.tracks) = (((2 * K_life) * K_lane) * x.bits ^ 2)))
  G08 : ((0 < x.free) ∧ (x.free ^ 2 = ((K_rest ^ 2 * x.a ^ 2) * (1 + x.b ^ 2))))
  G09 : ((((((x.rs * K_pair) * x.ring_at ^ 2) * x.size) * x.a ^ 4) * (x.d - x.free)) ≤ (x.w ^ 2 * x.depth))
  G10 : ((0 < x.w) ∨ (x.rs = 0))
  G11 : ((x.same ∧ (x.beside = 0) ∧ (x.m = (x.lump * x.e))) ∨ (¬ x.same ∧ (x.beside = x.m)))
  G12 : ((x.gather ∧ (x.lump = 1)) ∨ (¬ x.gather ∧ ((x.lump * x.T) = K_cross)))
  G13 : ((x.e_first ∧ (x.e_now = x.e) ∧ (x.e_later = 0)) ∨ (¬ x.e_first ∧ (x.e_now = 0) ∧ (x.e_later = x.e)))
  G14 : (¬ x.gather ∨ ¬ x.round)
  G15 : ((¬ x.into ∨ x.gather) ∧ (¬ x.e_first ∨ x.gather))
  G16 : (x.stand_free ↔ (¬ x.into ∧ (x.beside = 0) ∧ (x.w = 0) ∧ (x.d = x.free) ∧ (1 ≤ x.b) ∧ (x.b ≤ K_snap)))
  G17 : (x.stand_ring ↔ (¬ x.into ∧ (x.beside = 0) ∧ (0 < x.w) ∧ (K_low ≤ x.rs) ∧ (x.rs ≤ K_high) ∧ (4 ≤ x.ring_at) ∧
      (x.b = (5 / 4)) ∧ ((K_win_lo * x.a) ≤ x.d) ∧ (x.d ≤ (K_win_hi * x.a))))
  G18 : (x.stand_light ↔ (¬ x.into ∧ (0 < x.beside) ∧ (x.beside ≤ (K_wide ^ 2 * x.a ^ 2)) ∧ (((K_centre ^ 2 * x.size)
      * x.a ^ 5) ≤ (x.beside ^ 2 * x.depth)) ∧ (x.b = (5 / 4)) ∧ (3 ≤ x.ring_at) ∧ (((53 / 10) * x.a) ≤ x.d) ∧ (x.d ≤
      ((42 / 5) * x.a)) ∧ (((K_core_lo * x.size) * x.a ^ 5) ≤ ((x.w * x.beside) * x.depth)) ∧ (((x.w * x.beside) *
      x.depth) ≤ ((K_core_hi * x.size) * x.a ^ 5)) ∧ (x.rs ≤ K_share)))
  G19 : (x.stand_full ↔ (¬ x.into ∧ (x.beside = 1) ∧ (waist_lo ≤ x.a) ∧ (x.a ≤ waist_hi) ∧ ((5 / 4) ≤ x.b) ∧ (x.b ≤
      K_snap) ∧ ((3 / 2) ≤ x.ring_at) ∧ (x.ring_at ≤ 4) ∧ ((K_ring_lo * x.size) ≤ (x.w * x.depth)) ∧ (K_d_lo ≤ x.d) ∧
      (((x.w * x.depth) ≤ (K_ring_hi * x.size)) ∨ (K_d_hi ≤ x.d))))
  G20 : (x.stand_into ↔ (x.into ∧ (x.m = 1) ∧ (x.a = 1) ∧ ((3 / 5) ≤ x.b) ∧ (x.b ≤ 1) ∧ (0 < x.d) ∧ (x.d ≤ K_into)))
  G21 : (x.stand_wide ↔ (¬ x.into ∧ (x.beside = 0) ∧ (x.w = 0) ∧ (x.d = x.free) ∧ (x.a = K_thread) ∧ ((x.b * x.a ^ 2)
      = K_thread_q)))
  G22 : (x.centred ↔ (x.stand_free ∨ x.stand_into ∨ (x.stand_ring ∧ t.ring_one_body) ∨ ((x.stand_light ∨
      x.stand_full) ∧ t.ring_held ∧ t.hole_held)))
  G23 : (x.kept ↔ (x.centred ∧ ((x.w = 0) ∨ t.ring_held) ∧ (t.hole_held ∨ ((x.beside = 0) ∧ (x.into ∨ ¬ x.gather)))))
  G24 : (¬ x.kept ∨ (x.T ≤ x.stay))
  G53 : (x.kept ∨ (x.stay ≤ K_loose))
  G25 : (((t.mouth_held ∨ (x.into ∧ ¬ x.charge)) ∧ (x.stray ≤ (1 / 10))) ∨ (¬ t.mouth_held ∧ ¬ (x.into ∧ ¬ x.charge)
      ∧ (K_stray ≤ x.stray)))
  G26 : ((((x.column * K_col) * (x.ring_at * x.a) ^ 2) * x.size ^ 2) = (x.w * x.full))
  G27 : ((x.b < 1) ∨ (K_zone ≤ x.zone))
  G28 : (x.near_always ↔ ((0 < x.d) ∧ ¬ t.drawn_near))
  G29 : (x.into ∨ (x.b < 1) ∨ (x.first = K_first))
  G30 : (¬ (x.into ∧ t.stroke) ∨ (x.first = 1))
  G31 : ((0 < x.beside) ∨ x.into ∨ (x.b < 1) ∨ ((x.rim * x.depth) = (((K_rim * (x.b - 1) ^ 3) * x.a ^ 3) * x.size)))
  G32 : ((x.beside = 0) ∨ (((K_life * x.bits) * x.beside ^ 2) ≤ x.life))
  G33 : (((x.beside = 0) ∧ (x.drift = 0)) ∨ ((0 < x.beside) ∧ ((x.drift * x.life) = x.T)))
  G34 : (((x.round ∨ x.charge) ∧ (x.below_light = 0)) ∨ (¬ x.round ∧ ¬ x.charge ∧ (x.below_light = K_owed)))
  G35 : (((x.round ∨ ¬ x.charge) ∧ (x.below_lines = 0)) ∨ (¬ x.round ∧ x.charge ∧ (x.below_lines ≤ K_owed) ∧
      (((K_owed * K_own) ≤ (x.below_lines * x.q)) ∨ (x.below_lines = K_owed)) ∧ (¬ (x.same ∧ x.into) ∨ (x.below_lines
      = K_owed))))
  G36 : x.turns
  G37 : (¬ x.charge ∨ x.gather ∨ (0 < x.beside) ∨ (K_charge ≤ x.share1))
  G38 : (¬ x.charge ∨ x.gather ∨ (x.beside = 0) ∨ (K_charge ≤ x.share1))
  G39 : (x.charge ∨ x.gather ∨ ¬ t.light_free ∨ (0 < x.beside) ∨ (K_light0 ≤ x.share1))
  G40 : (x.charge ∨ x.gather ∨ ¬ t.light_free ∨ (x.beside < 1) ∨ (K_light1 ≤ x.share1))
  G41 : (x.gather ∨ (x.colour = 1))
  G42 : (¬ (x.gather ∧ t.let_out) ∨ ((x.colour = 1) ∧ (x.share1 = 1)))
  G43 : (¬ ((1 / 2) < x.share1) ∨ x.whole)
  G44 : ((x.gather ∧ ((K_out_lo * x.bits) ≤ ((x.T_out * x.tracks) * x.e)) ∧ (((x.T_out * x.tracks) * x.e) ≤ (K_out_hi
      * x.bits))) ∨ (¬ x.gather ∧ (x.T_out = 0)))
  G45 : (x.into ∨ (0 < x.beside) ∨ (0 < x.w) ∨ ¬ x.shuts)
  G46 : (¬ (¬ x.into ∧ (x.beside = 0) ∧ (0 < x.w) ∧ t.let_go) ∨ x.shuts)
  G47 : (¬ ((0 < x.beside) ∧ t.let_go ∧ t.shut_on_hole) ∨ x.shuts)
  G48 : (¬ (x.into ∧ ((K_tear ≤ x.leave) ∨ (K_far ≤ x.d))) ∨ x.shuts)
  G49 : ((t.brought ∧ (1 ≤ x.stock)) ∨ (¬ t.brought ∧ (x.stock ≤ K_stock)))
  G50 : (¬ t.passes_by ∨ ((x.heat * x.full) ≤ K_dose))
  G51 : (¬ t.supplied ∨ (((((x.e + x.beside) + (2 * x.w)) + x.e_share) + x.feed) ≤ x.supply))
  G52 : (¬ t.chosen_near ∨ (x.beside_us = x.chosen))
  G54 : ((x.e_first ∧ (((x.feed * x.T) * x.tracks) = (K_lane * x.bits))) ∨ (¬ x.e_first ∧ (x.feed = 0)))
  G55 : ((¬ x.e_first ∧ (x.glow = 0)) ∨ (x.e_first ∧ x.charge ∧ x.into ∧ (((x.glow * K_edge) * x.bits) = (x.T *
      x.tracks))) ∨ (x.e_first ∧ ¬ (x.charge ∧ x.into) ∧ ((((x.glow * 2) * K_life) * x.bits) = x.T)))
  G56 : ((¬ (x.into ∧ x.charge ∧ (K_swept < x.leave)) ∧ (x.rest = 0)) ∨ (x.into ∧ x.charge ∧ (K_swept < x.leave) ∧
      (K_rest_lo ≤ x.rest)))
  G57 : (x.goes_over ↔ (¬ x.gather ∨ (t.let_out ∧ t.to_n ∧ t.white_held ∧ (x.T_out ≤ x.leave) ∧ ((x.rest = 0) ∨
      t.rest_out))))
  G59 : (¬ (x.into ∧ (x.leave < K_tear) ∧ (x.d ≤ K_near)) ∨ ¬ x.shuts)
  G60 : ((¬ (x.depth = depth_lo) ∨ (K_folds_lo ≤ x.folds)) ∧ (¬ (x.depth = depth_hi) ∨ (K_folds_hi ≤ x.folds)))

/-! ## The steps: what is named gets its new value, all else stays as it was -/
/-- The object stands at position 1 and nothing else has begun. -/
noncomputable def S00 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  list := 0,
  carried := 0,
  on_way := 0,
  in_middle := 0,
  out := 0,
  taken := 0,
  copy := 0,
  e_ours := x.supply,
  e_way := 0,
  e_middle := 0,
  e_theirs := 0,
  gap := x.gap0,
  poles_ours := 0,
  poles_theirs := 0,
  ring_ours := 0,
  ring_theirs := 0,
  tube := 0,
  hole := 0,
  over := 0,
  sign := 1,
  sign_ours := 1,
  sign_theirs := (-1),
  hand := 1,
  clock_ours := 0,
  clock_theirs := 0,
  mass_over := 0,
  shared := 0,
  e_glow := 0 }
def S01_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (t.entangler ∧ t.reaches_both)
def S01_if2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.reader
/-- First the two positions are entangled. Then the object is read at one last instant, into a list. -/
noncomputable def S01 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  shared := if S01_if1 t x s then 1 else s.shared,
  list := if S01_if2 t x s then s.object else s.list }
/-- The energy for the trip is at hand: one E, and what the write brings along. -/
noncomputable def S02 (t : Things) (x : Amounts R) (s : State R) : State R := s
def S03_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.writer
/-- The list is put onto something without rest mass. -/
noncomputable def S03 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  carried := if S03_if1 t x s then s.list else s.carried }
def S04_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.gap_held
/-- The chosen universe's plane rests beside ours. -/
noncomputable def S04 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  gap := if S04_if1 t x s then x.d else s.gap }
def S05_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.ends_ready
/-- Poles, and a ring if there is one, lie ready on both planes. -/
noncomputable def S05 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  poles_ours := if S05_if1 t x s then x.q else s.poles_ours,
  poles_theirs := if S05_if1 t x s then (-x.q) else s.poles_theirs,
  ring_ours := if S05_if1 t x s then x.w else s.ring_ours,
  ring_theirs := if S05_if1 t x s then x.w else s.ring_theirs }
def S06_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.into ∧ t.stroke) ∨ (¬ x.into ∧ t.parts_whole))
/-- The corridor is there, at one stroke. -/
noncomputable def S06 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  tube := if S06_if1 t x s then x.a else s.tube,
  clock_ours := (s.clock_ours + 3),
  clock_theirs := (s.clock_theirs + 3) }
def S07_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (((x.beside + x.e_now) = 0) ∨ (x.into ∧ t.stroke) ∨ t.middle_made)
/-- What is to be in the middle from the opening on comes there: a second hole, or the README's own E, or nothing. -/
noncomputable def S07 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  hole := if S07_if1 t x s then (x.beside + x.e_now) else s.hole,
  e_ours := if S07_if1 t x s then ((s.e_ours - x.beside) - x.e_now) else s.e_ours,
  e_middle := if S07_if1 t x s then ((s.e_middle + x.beside) + x.e_now) else s.e_middle }
/-- All of it stands, and stays in its place. -/
noncomputable def S08 (t : Things) (x : Amounts R) (s : State R) : State R := s
def S09_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((t.mouth_held ∨ x.into) ∧ (¬ x.gather ∨ x.into ∨ t.off_plane))
/-- The README goes in at our mouth. -/
noncomputable def S09 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  on_way := if S09_if1 t x s then s.carried else s.on_way,
  e_ours := (s.e_ours - x.e_later),
  e_way := (s.e_way + x.e_later) }
/-- All bits of the README come to the middle. It takes T. -/
noncomputable def S10 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  in_middle := s.on_way,
  e_middle := (s.e_middle + s.e_way),
  e_way := 0,
  hole := (s.hole + (x.lump * x.e_later)),
  clock_ours := (s.clock_ours + x.T),
  clock_theirs := (s.clock_theirs + x.T),
  e_ours := (s.e_ours - x.feed),
  e_glow := (s.e_glow + x.glow) }
def S11_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.turns
/-- What is in the middle collapses, its signs flip, and it is let go, in one instant. Part by part, this runs along
    with the write. -/
noncomputable def S11 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  sign := if S11_if1 t x s then (-s.sign) else s.sign,
  clock_ours := (s.clock_ours + x.flip),
  clock_theirs := (s.clock_theirs + x.flip) }
def S12_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.goes_over
/-- The README comes out at n, whole and in order, with its energy. -/
noncomputable def S12 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  out := if S12_if1 t x s then s.in_middle else s.out,
  over := if S12_if1 t x s then 1 else s.over,
  e_theirs := if S12_if1 t x s then ((s.e_theirs + s.e_middle) - x.beside) else s.e_theirs,
  e_middle := if S12_if1 t x s then x.beside else s.e_middle,
  hole := if S12_if1 t x s then x.beside else s.hole,
  clock_ours := ((s.clock_ours + K_cross) + x.T_out),
  clock_theirs := ((s.clock_theirs + K_cross) + x.T_out),
  shared := if S12_if1 t x s then 0 else s.shared }
def S13_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.shuts
def S13_if2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.hole_ended
/-- The corridor shuts. -/
noncomputable def S13 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  tube := if S13_if1 t x s then 0 else s.tube,
  e_theirs := if S13_if2 t x s then (s.e_theirs + s.e_middle) else s.e_theirs,
  e_middle := if S13_if2 t x s then 0 else s.e_middle,
  hole := if S13_if2 t x s then 0 else s.hole }
/-- Nothing is left between, and the books are closed. -/
noncomputable def S14 (t : Things) (x : Amounts R) (s : State R) : State R := s
def S15_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.caught
/-- What came out reaches each part of the copy, and the energy goes by. -/
noncomputable def S15 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  taken := if S15_if1 t x s then s.out else s.taken }
def S16_if1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (t.brought ∧ t.one_start)
/-- Their matter becomes the body, under their laws. -/
noncomputable def S16 (t : Things) (x : Amounts R) (s : State R) : State R := { s with
  copy := if S16_if1 t x s then s.taken else s.copy }
/-- The copy stands at n, the same as the object, and the corridor is gone. -/
noncomputable def S17 (t : Things) (x : Amounts R) (s : State R) : State R := s

/-- the state before each step, from START on -/
noncomputable def at0 (t : Things) (x : Amounts R) (s : State R) : State R := s
noncomputable def at1 (t : Things) (x : Amounts R) (s : State R) : State R := S00 t x (at0 t x s)
noncomputable def at2 (t : Things) (x : Amounts R) (s : State R) : State R := S01 t x (at1 t x s)
noncomputable def at3 (t : Things) (x : Amounts R) (s : State R) : State R := S02 t x (at2 t x s)
noncomputable def at4 (t : Things) (x : Amounts R) (s : State R) : State R := S03 t x (at3 t x s)
noncomputable def at5 (t : Things) (x : Amounts R) (s : State R) : State R := S04 t x (at4 t x s)
noncomputable def at6 (t : Things) (x : Amounts R) (s : State R) : State R := S05 t x (at5 t x s)
noncomputable def at7 (t : Things) (x : Amounts R) (s : State R) : State R := S06 t x (at6 t x s)
noncomputable def at8 (t : Things) (x : Amounts R) (s : State R) : State R := S07 t x (at7 t x s)
noncomputable def at9 (t : Things) (x : Amounts R) (s : State R) : State R := S08 t x (at8 t x s)
noncomputable def at10 (t : Things) (x : Amounts R) (s : State R) : State R := S09 t x (at9 t x s)
noncomputable def at11 (t : Things) (x : Amounts R) (s : State R) : State R := S10 t x (at10 t x s)
noncomputable def at12 (t : Things) (x : Amounts R) (s : State R) : State R := S11 t x (at11 t x s)
noncomputable def at13 (t : Things) (x : Amounts R) (s : State R) : State R := S12 t x (at12 t x s)
noncomputable def at14 (t : Things) (x : Amounts R) (s : State R) : State R := S13 t x (at13 t x s)
noncomputable def at15 (t : Things) (x : Amounts R) (s : State R) : State R := S14 t x (at14 t x s)
noncomputable def at16 (t : Things) (x : Amounts R) (s : State R) : State R := S15 t x (at15 t x s)
noncomputable def at17 (t : Things) (x : Amounts R) (s : State R) : State R := S16 t x (at16 t x s)
noncomputable def at18 (t : Things) (x : Amounts R) (s : State R) : State R := S17 t x (at17 t x s)
/-- what is so before START -/
structure Begin (s : State R) : Prop where
  of_object : 1 ≤ s.object ∧ s.object ≤ 10000000000000000000000000000000000000000

/-! ## The needs -/
/-- First of all the two positions are entangled: a machine does it, through something that reaches both. -/
def S01_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (t.entangler ∧ t.reaches_both)
/-- The object is there, whole, and hasn't been read before. -/
def S01_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((1 ≤ s.object) ∧ (s.list = 0))
/-- Something reads a whole body at one instant. -/
def S01_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.reader
/-- There is enough for the README, for what stands beside it in the middle, for the rings, and for what the write
    brings along and the hole glows away again, 0.47 of E. -/
def S02_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (((((x.e + x.beside) + (2 * x.w)) + x.e_share) + x.feed) ≤ s.e_ours)
/-- README and hole together are one E, not two. -/
def S02_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.e + x.beside) = 1)
/-- The list is there, whole. -/
def S03_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.list = s.object)
/-- Something turns the list into what crosses. -/
def S03_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.writer
/-- What it is written in has no rest mass anywhere near the corridor. -/
def S03_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.charge ∨ (x.d ≤ x.zone))
/-- Both signs of charge stay in balance to a few tens at every moment. -/
def S03_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.charge ∨ t.balanced)
/-- The list stays unsettled until it is at n. -/
def S03_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.unsettled
/-- It isn't light: light never crosses. It behaves as light would. -/
def S03_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.charge
/-- The plane beside ours is the one that was chosen. -/
def S04_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.beside_us = x.chosen)
/-- Something rests the two planes apart, and the bulk between them unbent. -/
def S04_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.gap_held
/-- So near that measured gravity doesn't notice. -/
def S04_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (((x.d * x.size) ≤ K_grav) ∧ ((x.d * x.size) ≤ ((1 / 1000) * x.depth)))
/-- Our dark energy comes out right with a plane so near: only if their own leak is as strong as ours, to 2; 1 in
    10,000 in its mean, and to 1e-11; 1e-14 in its swing. (The fields are common to all, the leak isn't.) -/
def S04_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (((-K_leak) ≤ x.leak) ∧ (x.leak ≤ K_leak))
/-- It is near only here, and only while the corridor is there (126). -/
def S04_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ¬ x.near_always
/-- Our own plane's two sides are alike enough to let one hole stand on both planes for a write: about half alike at
    the least, 0.48 if the planes lie 0.5 apart, 0.91 at 1.6 (between them: assumed). -/
def S04_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.into ∨ ((((K_alike_hi - K_alike_lo) * (x.d - (1 / 2))) / (11 / 10)) ≤ (x.alike - K_alike_lo)))
/-- Nothing has crossed yet, so nothing of ours can have put it there. -/
def S05_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.over = 0) ∧ (s.mass_over = 0))
/-- One act lays poles, ring and pressing weight ready on both planes. -/
def S05_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.ends_ready
/-- Lines come whole: there is at least one. -/
def S05_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (1 ≤ x.q)
/-- The lines are too weak to snap, and strong enough to hold a tube if there is one. -/
def S05_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.b ≤ K_snap) ∧ (x.into ∨ (1 ≤ x.b)))
/-- Our plane is thin beside the way through, as every page takes it. -/
def S05_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.thick ≤ (((1 / 10) * x.a) * x.size))
/-- The bulk is filled as 676 has it. -/
def S05_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.filled
/-- The planes rest at a distance at which the opening of a tube was run. -/
def S06_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.into ∨ (((K_run_lo * x.a) ≤ s.gap) ∧ (s.gap ≤ (K_run_hi * x.a))))
/-- As many poles lie here as there, of opposite signs. -/
def S06_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.poles_ours = x.q) ∧ (s.poles_theirs = (-x.q)))
/-- The middle is empty when the planes are pressed there. -/
def S06_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.hole = 0)
/-- What lies ready holds the empty tube that has just opened: planes at just its distance, or a ring of just the
    weight. -/
def S06_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.into ∨ ((s.ring_ours = 0) ∧ (s.gap = x.free)) ∨ ((0 < s.ring_ours) ∧ (K_low ≤ x.rs) ∧ (x.rs ≤ K_high)))
/-- It opens at its full size, at one stroke: known laws let a face start from a point, full a clock later. -/
def S06_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (1 ≤ x.first)
/-- For a tube: walls that meet part whole and join round the rim. -/
def S06_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.into ∨ t.parts_whole)
/-- For one hole on both planes: something brings E together there at one stroke. -/
def S06_N7 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.into ∨ t.stroke)
/-- The sharing comes first, and what is shared opens the corridor and holds it. -/
def S06_N8 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.shared = 1) ∧ t.sharing_used)
/-- If a weight is to stand in the middle of a tube, something brings it to the exact centre. -/
def S07_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (((x.beside + x.e_now) = 0) ∨ x.into ∨ t.middle_made)
/-- A tube is wide enough for what comes to weigh in its middle. -/
def S07_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.into ∨ (x.m ≤ (K_room * x.a ^ 2)))
/-- The thing in the middle is a hole: gravity itself. -/
def S07_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (0 < x.m)
/-- And it is the README itself, no second thing. -/
def S07_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.same
/-- This shape has been shown to stand in the round. -/
def S08_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.stand_free ∨ x.stand_ring ∨ x.stand_light ∨ x.stand_full ∨ x.stand_into)
/-- Nothing pushes it off sideways. (Nothing holds it there either: its glow shoves the one hole 2e4; 7e5 of its
    radii during the write, 1e-13; 1e-10 m, and the lines go along with it.) -/
def S08_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.centred
/-- Something keeps the ring in its place. -/
def S08_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.ring_ours = 0) ∨ t.ring_held)
/-- Something keeps a weight in the middle of a tube. -/
def S08_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (t.hole_held ∨ ((x.beside = 0) ∧ (x.into ∨ ¬ x.gather)))
/-- The ring isn't matter: what centres the tube is part of the corridor, and no mass is. -/
def S08_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.ring_ours = 0) ∨ t.ring_no_matter)
/-- A hole with both planes in it stays round when dented: with 0 to 5 lobes nothing falls, if the planes rest 0.5 to
    2 of its radii apart. -/
def S08_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.into ∨ (((3 / 5) ≤ x.b) ∧ (x.b ≤ (7 / 5)) ∧ ((1 / 2) ≤ x.d) ∧ (x.d ≤ 2)))
/-- What stands there is the shape that was worked: these planes, these lines, this weight, this width. -/
def S08_N7 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.gap = x.d) ∧ (s.poles_ours = x.q) ∧ (s.poles_theirs = (-x.q)) ∧ (s.ring_ours = x.w) ∧ (s.hole = (x.beside +
      x.e_now)) ∧ (s.tube = x.a))
/-- The README finds the mouth. On the lines the aim follows by itself, for they end on the hole and go along with
    it. A tube's mouth, or light, has to be aimed. -/
def S09_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.into ∧ x.charge) ∨ (x.stray ≤ (1 / 10)))
/-- The ring doesn't stop the README. -/
def S09_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.ring_ours = 0) ∨ (x.column ≤ K_stop) ∨ t.ring_lets_by)
/-- If the README is gathered in a hole in the middle of a tube, something carries it off our plane to that hole, and
    from there to theirs: neither plane touches it. -/
def S09_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ x.into ∨ t.off_plane)
/-- The corridor is open and has kept its size. -/
def S10_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((0 < s.tube) ∧ (s.tube = x.a))
/-- All of it stands for the whole write. -/
def S10_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.T ≤ x.stay)
/-- A second hole doesn't glow away before the end. -/
def S10_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.beside = 0) ∨ (x.T ≤ x.life))
/-- The pull keeps to one part in a hundred. -/
def S10_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.ring_ours = 0) ∨ (x.drift ≤ K_steady))
/-- What passes at one moment doesn't burst the tube. -/
def S10_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.gather ∨ ((x.lump * x.e) ≤ x.rim))
/-- If it gathers bit by bit, something keeps in the middle what is there so far. (A hole of E that is there already
    keeps it.) -/
def S10_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ x.e_first ∨ t.pile_held)
/-- And there is room for its bits: a hole with a share u of the energy holds only u to the 3/2 of the bits. (A hole
    of E holds just all.) -/
def S10_N7 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ x.e_first ∨ t.store)
/-- A tube still stands when all of E is in its middle, planes and lines as they were. -/
def S10_N8 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ x.into ∨ x.stand_wide)
/-- The README is one whole at every moment, not a part here and a part there. -/
def S10_N9 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.gather ∨ x.whole)
/-- The hole keeps its size during the write: what the README's own stream brings is just what the hole glows out,
    0.47 of E. Only one quick write does that; every slower one has to be fed by others, with 1e6; 1e3 E if it takes
    a second. -/
def S10_N10 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.feed = x.glow)
/-- The flip lasts one instant. The write keeps its own length. -/
def S11_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.flip ≤ K_instant)
/-- What flips is a hole, and holds its own bits: so all of E, at one stroke. Of P parts, each a hole, each has room
    for one over root P of its bits. -/
def S11_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.same ∨ (1 ≤ (x.lump * x.e ^ 3)))
/-- The sign's turn: it goes in with our signs, and the middle turns them over. This costs nothing. -/
def S11_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.turns ∧ (s.sign = s.sign_ours))
/-- A bundle's turn: if the carrier travels as a bundle, as light would, and goes through the middle, something pays
    4 E below nought. Charge on the lines has no bundle and doesn't owe it. -/
def S11_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.below_light = 0) ∨ t.pays_light)
/-- The place's room. Held whole at its own size the README flips at a place as wide as itself. That asks 4 E below
    nought on a ray, whatever goes through and whatever it is written in. Only a narrower place asks less, 4e-5; 1e-3
    E at 15,800 lines, and no word of M's has one. -/
def S11_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.below_lines = 0) ∨ t.throat_open)
/-- And if it is a hole of E, a law turns all of its bits from black to white at one stroke. (The flip is that. How
    its order and energy leave, together, is S12.) -/
def S11_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ t.let_out)
/-- It goes through the middle. -/
def S11_N7 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.round ∨ t.waist_is_middle)
/-- When it flips the whole README is there, and way, planes and lines are as they were. -/
def S11_N8 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.in_middle = s.object) ∧ (s.tube = x.a) ∧ (s.gap = x.d) ∧ (s.poles_ours = x.q) ∧ (s.poles_theirs = (-x.q)))
/-- The way out stays open until all is out, 0.15 to 0.35 millionths; thousandths of a second, 6e18; 2e20 clocks. By
    known law a white edge lasts 44; 48. By M 850 the corridor itself, which is the README, keeps it. -/
def S12_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ t.white_held ∨ (x.T_out ≤ K_white))
/-- More than half gets over at the first go; the rest can go again. -/
def S12_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((1 / 2) ≤ x.share1)
/-- Colour and order are kept. -/
def S12_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (x.colour = 1)
/-- It comes out with their signs. -/
def S12_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.sign = s.sign_theirs)
/-- All of it goes to n, and none of it home. As light, in a few clocks, each plane gets half, as a mean. One way it
    can go only along the lines, and only slowly. -/
def S12_N5 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ (t.to_n ∧ (¬ x.into ∨ (K_oneway ≤ x.leave))))
/-- Nothing stays behind: what is left in the hole when the first plane comes off gets to n as well. By itself it
    falls to the plane that still holds, and that is ours if all of E runs to n. -/
def S12_N6 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.rest = 0) ∨ t.rest_out)
/-- Its energy stays with its order until all of it is out: so many bits have room in so small a place only with all
    of E. -/
def S12_N7 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ x.gather ∨ (x.T_out ≤ x.leave))
/-- The one law found for M's 850 lasts as long as the README takes to leave: at the smallest depth just about, at
    the largest 34 to 68 times too short. -/
def S12_N8 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (¬ (x.into ∧ x.gather ∧ x.charge) ∨ (x.folds ≤ K_borne))
/-- All of the README is over. -/
def S13_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.over = 1)
/-- The corridor shuts. The planes come off the hole, each closes for itself, and they don't join: so it is if E
    takes twenty clocks or more to leave. -/
def S13_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  x.shuts
/-- The middle is empty, as in all the runs. -/
def S13_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.hole = 0)
/-- If a hole is still there, something ends it. -/
def S13_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.hole = 0) ∨ t.hole_ended)
/-- No hole is left. -/
def S14_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.hole = 0)
/-- One E, the README's, has gone over to n. (What the write brought along has glowed out, half here and half there.)
    -/
def S14_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.e_theirs = 1)
/-- The loose ends of the lines add up to nought. -/
def S14_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.poles_ours + s.poles_theirs) = 0)
/-- As much time has gone by there as here: side by side the two clocks keep step, to 1e-7; 2e-10. -/
def S14_N4 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.clock_theirs = s.clock_ours)
/-- All that is out is the object's own list. -/
def S15_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.out = s.object)
/-- Something takes it up, keeps it until all is in, and hands each part its piece. -/
def S15_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.caught
/-- The copy takes up next to nothing of the energy: 2e-17; 6e-16 of E at the most. By M 155 and 280 the rest goes
    into position n's own room there. -/
def S15_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((x.heat * x.full) ≤ K_dose)
/-- As much of their own matter as the body has is at the spot. (Whose it is M has said: theirs.) -/
def S16_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (1 ≤ x.stock)
/-- All parts start at one 'now'. -/
def S16_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  t.one_start
/-- The copy is the object, to the last bit. -/
def S17_N1 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.copy = s.object)
/-- The corridor is shut. -/
def S17_N2 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  (s.tube = 0)
/-- No rest mass went over, and the hand is the object's. -/
def S17_N3 (t : Things) (x : Amounts R) (s : State R) : Prop :=
  ((s.mass_over = 0) ∧ (s.hand = 1))

theorem up2 (a b : R) (hb : 0 ≤ b) (h : a ^ 2 ≤ b ^ 2) : a ≤ b := by
  apply Classical.byContradiction; intro h1
  have h2 : 0 < a - b := by grind
  have h3 := Lean.Grind.OrderedRing.mul_pos h2 h2
  have h4 := Lean.Grind.OrderedRing.mul_nonneg hb (show 0 ≤ a - b by grind)
  grind
theorem up3 (a b : R) (hb : 0 ≤ b) (h : a ^ 3 ≤ b ^ 3) : a ≤ b := by
  apply Classical.byContradiction; intro h1
  have h2 : 0 < a - b := by grind
  have h3 := Lean.Grind.OrderedRing.mul_pos h2 h2
  have h4 := Lean.Grind.OrderedRing.mul_pos h3 h2
  have h5 := Lean.Grind.OrderedRing.mul_nonneg hb hb
  have h6 := Lean.Grind.OrderedRing.mul_nonneg h5 (show 0 ≤ a - b by grind)
  have h7 := Lean.Grind.OrderedRing.mul_nonneg hb (show 0 ≤ (a - b) * (a - b) by grind)
  grind
theorem cancel {a b c : R} (hc : 0 < c) (h : (a - b) * c = 0) : a = b := by
  apply Classical.byContradiction; intro no
  have := Lean.Grind.Field.mul_inv_cancel (show a - b ≠ 0 by grind)
  grind
theorem times_pos {a b c : R} (h : a < b) (hc : 0 < c) : 0 < (b - a) * c :=
  Lean.Grind.OrderedRing.mul_pos (by grind) hc
theorem times_nonneg {a b c d : R} (h : a ≤ b) (h2 : c ≤ d) : 0 ≤ (b - a) * (d - c) :=
  Lean.Grind.OrderedRing.mul_nonneg (by grind) (by grind)


/-! ## What never changes, step by step, from any state -/
def K1 (t : Things) (x : Amounts R) (s : State R) : R := s.object
theorem K1_S01 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S01 t x s) := by
  simp only [K1, S01] at *
  try grind
theorem K1_S02 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S02 t x s) := by
  simp only [K1, S02] at *
  try grind
theorem K1_S03 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S03 t x s) := by
  simp only [K1, S03] at *
  try grind
theorem K1_S04 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S04 t x s) := by
  simp only [K1, S04] at *
  try grind
theorem K1_S05 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S05 t x s) := by
  simp only [K1, S05] at *
  try grind
theorem K1_S06 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S06 t x s) := by
  simp only [K1, S06] at *
  try grind
theorem K1_S07 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S07 t x s) := by
  simp only [K1, S07] at *
  try grind
theorem K1_S08 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S08 t x s) := by
  simp only [K1, S08] at *
  try grind
theorem K1_S09 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S09 t x s) := by
  simp only [K1, S09] at *
  try grind
theorem K1_S10 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S10 t x s) := by
  simp only [K1, S10] at *
  try grind
theorem K1_S11 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S11 t x s) := by
  simp only [K1, S11] at *
  try grind
theorem K1_S12 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S12 t x s) := by
  simp only [K1, S12] at *
  try grind
theorem K1_S13 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S13 t x s) := by
  simp only [K1, S13] at *
  try grind
theorem K1_S14 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S14 t x s) := by
  simp only [K1, S14] at *
  try grind
theorem K1_S15 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S15 t x s) := by
  simp only [K1, S15] at *
  try grind
theorem K1_S16 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S16 t x s) := by
  simp only [K1, S16] at *
  try grind
theorem K1_S17 (t : Things) (x : Amounts R) (s : State R) : K1 t x s = K1 t x (S17 t x s) := by
  simp only [K1, S17] at *
  try grind
def K2 (t : Things) (x : Amounts R) (s : State R) : R := ((((s.e_ours + s.e_way) + s.e_middle) + s.e_theirs) +
    s.e_glow)
theorem K2_S01 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S01 t x s) := by
  simp only [K2, S01] at *
  try grind
theorem K2_S02 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S02 t x s) := by
  simp only [K2, S02] at *
  try grind
theorem K2_S03 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S03 t x s) := by
  simp only [K2, S03] at *
  try grind
theorem K2_S04 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S04 t x s) := by
  simp only [K2, S04] at *
  try grind
theorem K2_S05 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S05 t x s) := by
  simp only [K2, S05] at *
  try grind
theorem K2_S06 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S06 t x s) := by
  simp only [K2, S06] at *
  try grind
theorem K2_S07 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S07 t x s) := by
  simp only [K2, S07] at *
  try grind
theorem K2_S08 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S08 t x s) := by
  simp only [K2, S08] at *
  try grind
theorem K2_S09 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S09 t x s) := by
  simp only [K2, S09] at *
  try grind
theorem K2_S10 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K2 t x s = K2 t x (S10 t x s) := by
  have := F.G54
  have := F.G55
  have := F.G07
  have := F.G58
  have h_T := F.above_T
  have h_bits := F.above_bits
  have h_tracks := F.above_tracks
  have p : 0 < x.T * x.bits * x.tracks := (Lean.Grind.OrderedRing.mul_pos (Lean.Grind.OrderedRing.mul_pos h_T h_bits)
      h_tracks)
  have key : x.feed = x.glow := by
    apply cancel p
    simp only [K_edge, K_lane, K_life] at *
    grind
  simp only [K2, S10]
  grind
theorem K2_S11 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S11 t x s) := by
  simp only [K2, S11] at *
  try grind
theorem K2_S12 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S12 t x s) := by
  simp only [K2, S12] at *
  try grind
theorem K2_S13 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S13 t x s) := by
  simp only [K2, S13] at *
  try grind
theorem K2_S14 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S14 t x s) := by
  simp only [K2, S14] at *
  try grind
theorem K2_S15 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S15 t x s) := by
  simp only [K2, S15] at *
  try grind
theorem K2_S16 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S16 t x s) := by
  simp only [K2, S16] at *
  try grind
theorem K2_S17 (t : Things) (x : Amounts R) (s : State R) : K2 t x s = K2 t x (S17 t x s) := by
  simp only [K2, S17] at *
  try grind
def K3 (t : Things) (x : Amounts R) (s : State R) : R := (s.poles_ours + s.poles_theirs)
theorem K3_S01 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S01 t x s) := by
  simp only [K3, S01] at *
  try grind
theorem K3_S02 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S02 t x s) := by
  simp only [K3, S02] at *
  try grind
theorem K3_S03 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S03 t x s) := by
  simp only [K3, S03] at *
  try grind
theorem K3_S04 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S04 t x s) := by
  simp only [K3, S04] at *
  try grind
theorem K3_S05 (t : Things) (x : Amounts R) (s : State R) (h0 : s.poles_ours = 0 ∧ s.poles_theirs = 0) : K3 t x s =
    K3 t x (S05 t x s) := by
  simp only [K3, S05] at *
  try grind
theorem K3_S06 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S06 t x s) := by
  simp only [K3, S06] at *
  try grind
theorem K3_S07 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S07 t x s) := by
  simp only [K3, S07] at *
  try grind
theorem K3_S08 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S08 t x s) := by
  simp only [K3, S08] at *
  try grind
theorem K3_S09 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S09 t x s) := by
  simp only [K3, S09] at *
  try grind
theorem K3_S10 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S10 t x s) := by
  simp only [K3, S10] at *
  try grind
theorem K3_S11 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S11 t x s) := by
  simp only [K3, S11] at *
  try grind
theorem K3_S12 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S12 t x s) := by
  simp only [K3, S12] at *
  try grind
theorem K3_S13 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S13 t x s) := by
  simp only [K3, S13] at *
  try grind
theorem K3_S14 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S14 t x s) := by
  simp only [K3, S14] at *
  try grind
theorem K3_S15 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S15 t x s) := by
  simp only [K3, S15] at *
  try grind
theorem K3_S16 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S16 t x s) := by
  simp only [K3, S16] at *
  try grind
theorem K3_S17 (t : Things) (x : Amounts R) (s : State R) : K3 t x s = K3 t x (S17 t x s) := by
  simp only [K3, S17] at *
  try grind
def K4 (t : Things) (x : Amounts R) (s : State R) : R := s.hand
theorem K4_S01 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S01 t x s) := by
  simp only [K4, S01] at *
  try grind
theorem K4_S02 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S02 t x s) := by
  simp only [K4, S02] at *
  try grind
theorem K4_S03 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S03 t x s) := by
  simp only [K4, S03] at *
  try grind
theorem K4_S04 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S04 t x s) := by
  simp only [K4, S04] at *
  try grind
theorem K4_S05 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S05 t x s) := by
  simp only [K4, S05] at *
  try grind
theorem K4_S06 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S06 t x s) := by
  simp only [K4, S06] at *
  try grind
theorem K4_S07 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S07 t x s) := by
  simp only [K4, S07] at *
  try grind
theorem K4_S08 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S08 t x s) := by
  simp only [K4, S08] at *
  try grind
theorem K4_S09 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S09 t x s) := by
  simp only [K4, S09] at *
  try grind
theorem K4_S10 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S10 t x s) := by
  simp only [K4, S10] at *
  try grind
theorem K4_S11 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S11 t x s) := by
  simp only [K4, S11] at *
  try grind
theorem K4_S12 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S12 t x s) := by
  simp only [K4, S12] at *
  try grind
theorem K4_S13 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S13 t x s) := by
  simp only [K4, S13] at *
  try grind
theorem K4_S14 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S14 t x s) := by
  simp only [K4, S14] at *
  try grind
theorem K4_S15 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S15 t x s) := by
  simp only [K4, S15] at *
  try grind
theorem K4_S16 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S16 t x s) := by
  simp only [K4, S16] at *
  try grind
theorem K4_S17 (t : Things) (x : Amounts R) (s : State R) : K4 t x s = K4 t x (S17 t x s) := by
  simp only [K4, S17] at *
  try grind
def K5 (t : Things) (x : Amounts R) (s : State R) : Prop := ((s.sign_ours * s.sign_theirs) = (-1))
theorem K5_S00 (t : Things) (x : Amounts R) (s : State R) : K5 t x (S00 t x s) := by
  simp only [K5, S00] at *
  try grind
theorem K5_S01 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S01 t x s) := by
  simp only [K5, S01] at *
  try grind
theorem K5_S02 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S02 t x s) := by
  simp only [K5, S02] at *
  try grind
theorem K5_S03 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S03 t x s) := by
  simp only [K5, S03] at *
  try grind
theorem K5_S04 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S04 t x s) := by
  simp only [K5, S04] at *
  try grind
theorem K5_S05 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S05 t x s) := by
  simp only [K5, S05] at *
  try grind
theorem K5_S06 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S06 t x s) := by
  simp only [K5, S06] at *
  try grind
theorem K5_S07 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S07 t x s) := by
  simp only [K5, S07] at *
  try grind
theorem K5_S08 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S08 t x s) := by
  simp only [K5, S08] at *
  try grind
theorem K5_S09 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S09 t x s) := by
  simp only [K5, S09] at *
  try grind
theorem K5_S10 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S10 t x s) := by
  simp only [K5, S10] at *
  try grind
theorem K5_S11 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S11 t x s) := by
  simp only [K5, S11] at *
  try grind
theorem K5_S12 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S12 t x s) := by
  simp only [K5, S12] at *
  try grind
theorem K5_S13 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S13 t x s) := by
  simp only [K5, S13] at *
  try grind
theorem K5_S14 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S14 t x s) := by
  simp only [K5, S14] at *
  try grind
theorem K5_S15 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S15 t x s) := by
  simp only [K5, S15] at *
  try grind
theorem K5_S16 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S16 t x s) := by
  simp only [K5, S16] at *
  try grind
theorem K5_S17 (t : Things) (x : Amounts R) (s : State R) (h : K5 t x s) : K5 t x (S17 t x s) := by
  simp only [K5, S17] at *
  try grind
def K6 (t : Things) (x : Amounts R) (s : State R) : Prop := (s.mass_over = 0)
theorem K6_S00 (t : Things) (x : Amounts R) (s : State R) : K6 t x (S00 t x s) := by
  simp only [K6, S00] at *
  try grind
theorem K6_S01 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S01 t x s) := by
  simp only [K6, S01] at *
  try grind
theorem K6_S02 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S02 t x s) := by
  simp only [K6, S02] at *
  try grind
theorem K6_S03 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S03 t x s) := by
  simp only [K6, S03] at *
  try grind
theorem K6_S04 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S04 t x s) := by
  simp only [K6, S04] at *
  try grind
theorem K6_S05 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S05 t x s) := by
  simp only [K6, S05] at *
  try grind
theorem K6_S06 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S06 t x s) := by
  simp only [K6, S06] at *
  try grind
theorem K6_S07 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S07 t x s) := by
  simp only [K6, S07] at *
  try grind
theorem K6_S08 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S08 t x s) := by
  simp only [K6, S08] at *
  try grind
theorem K6_S09 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S09 t x s) := by
  simp only [K6, S09] at *
  try grind
theorem K6_S10 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S10 t x s) := by
  simp only [K6, S10] at *
  try grind
theorem K6_S11 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S11 t x s) := by
  simp only [K6, S11] at *
  try grind
theorem K6_S12 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S12 t x s) := by
  simp only [K6, S12] at *
  try grind
theorem K6_S13 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S13 t x s) := by
  simp only [K6, S13] at *
  try grind
theorem K6_S14 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S14 t x s) := by
  simp only [K6, S14] at *
  try grind
theorem K6_S15 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S15 t x s) := by
  simp only [K6, S15] at *
  try grind
theorem K6_S16 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S16 t x s) := by
  simp only [K6, S16] at *
  try grind
theorem K6_S17 (t : Things) (x : Amounts R) (s : State R) (h : K6 t x s) : K6 t x (S17 t x s) := by
  simp only [K6, S17] at *
  try grind
def K7 (t : Things) (x : Amounts R) (s : State R) : R := s.clock_ours
theorem K7_S01 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S01 t x s) := by
  simp only [K7, S01] at *
  try grind
theorem K7_S02 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S02 t x s) := by
  simp only [K7, S02] at *
  try grind
theorem K7_S03 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S03 t x s) := by
  simp only [K7, S03] at *
  try grind
theorem K7_S04 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S04 t x s) := by
  simp only [K7, S04] at *
  try grind
theorem K7_S05 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S05 t x s) := by
  simp only [K7, S05] at *
  try grind
theorem K7_S06 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S06 t x s) := by
  simp only [K7, S06] at *
  try grind
theorem K7_S07 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S07 t x s) := by
  simp only [K7, S07] at *
  try grind
theorem K7_S08 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S08 t x s) := by
  simp only [K7, S08] at *
  try grind
theorem K7_S09 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S09 t x s) := by
  simp only [K7, S09] at *
  try grind
theorem K7_S10 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S10 t x s) := by
  have := F.of_T
  simp only [K7, S10] at *
  try grind
theorem K7_S11 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S11 t x s) := by
  have := F.of_flip
  simp only [K7, S11] at *
  try grind
theorem K7_S12 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S12 t x s) := by
  have := F.of_T_out
  simp only [K7, S12, K_cross] at *
  try grind
theorem K7_S13 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S13 t x s) := by
  simp only [K7, S13] at *
  try grind
theorem K7_S14 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S14 t x s) := by
  simp only [K7, S14] at *
  try grind
theorem K7_S15 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S15 t x s) := by
  simp only [K7, S15] at *
  try grind
theorem K7_S16 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S16 t x s) := by
  simp only [K7, S16] at *
  try grind
theorem K7_S17 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K7 t x s ≤ K7 t x (S17 t x s) := by
  simp only [K7, S17] at *
  try grind
def K8 (t : Things) (x : Amounts R) (s : State R) : R := s.clock_theirs
theorem K8_S01 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S01 t x s) := by
  simp only [K8, S01] at *
  try grind
theorem K8_S02 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S02 t x s) := by
  simp only [K8, S02] at *
  try grind
theorem K8_S03 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S03 t x s) := by
  simp only [K8, S03] at *
  try grind
theorem K8_S04 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S04 t x s) := by
  simp only [K8, S04] at *
  try grind
theorem K8_S05 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S05 t x s) := by
  simp only [K8, S05] at *
  try grind
theorem K8_S06 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S06 t x s) := by
  simp only [K8, S06] at *
  try grind
theorem K8_S07 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S07 t x s) := by
  simp only [K8, S07] at *
  try grind
theorem K8_S08 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S08 t x s) := by
  simp only [K8, S08] at *
  try grind
theorem K8_S09 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S09 t x s) := by
  simp only [K8, S09] at *
  try grind
theorem K8_S10 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S10 t x s) := by
  have := F.of_T
  simp only [K8, S10] at *
  try grind
theorem K8_S11 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S11 t x s) := by
  have := F.of_flip
  simp only [K8, S11] at *
  try grind
theorem K8_S12 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S12 t x s) := by
  have := F.of_T_out
  simp only [K8, S12, K_cross] at *
  try grind
theorem K8_S13 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S13 t x s) := by
  simp only [K8, S13] at *
  try grind
theorem K8_S14 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S14 t x s) := by
  simp only [K8, S14] at *
  try grind
theorem K8_S15 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S15 t x s) := by
  simp only [K8, S15] at *
  try grind
theorem K8_S16 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S16 t x s) := by
  simp only [K8, S16] at *
  try grind
theorem K8_S17 (t : Things) (x : Amounts R) (s : State R) (F : Facts t x) : K8 t x s ≤ K8 t x (S17 t x s) := by
  simp only [K8, S17] at *
  try grind

/-! ## The shape M830: M's own: the hole is the README, all of E from the opening, held whole, let go at one stroke;
    both planes run into it; it leaves along the lines -/
structure M830 (x : Amounts R) : Prop where
  is_bits : x.bits = bits_body
  is_same : x.same
  is_gather : x.gather
  is_e_first : x.e_first
  is_into : x.into
  is_round : ¬ x.round
  is_charge : x.charge
  is_a : x.a = 1
  is_b : x.b = 1
  is_d : x.d = K_into
  is_w : x.w = 0
  is_ring_at : x.ring_at = (21 / 5)
  is_e : x.e = 1
  is_flip : x.flip = 44
  is_leave : x.leave = x.T_out
/-- the steps before step k went through -/
structure M830_gone (t : Things) (x : Amounts R) (s : State R) (k : Nat) : Prop where
  went_S01_if1 : 1 < k → S01_if1 t x (at1 t x s)
  went_S01_if2 : 1 < k → S01_if2 t x (at1 t x s)
  went_S03_if1 : 3 < k → S03_if1 t x (at3 t x s)
  went_S04_if1 : 4 < k → S04_if1 t x (at4 t x s)
  went_S05_if1 : 5 < k → S05_if1 t x (at5 t x s)
  went_S06_if1 : 6 < k → S06_if1 t x (at6 t x s)
  went_S07_if1 : 7 < k → S07_if1 t x (at7 t x s)
  went_S09_if1 : 9 < k → S09_if1 t x (at9 t x s)
  went_S11_if1 : 11 < k → S11_if1 t x (at11 t x s)
  went_S12_if1 : 12 < k → S12_if1 t x (at12 t x s)
  went_S13_if1 : 13 < k → S13_if1 t x (at13 t x s)
  went_S13_if2 : 13 < k → S13_if2 t x (at13 t x s)
  went_S15_if1 : 15 < k → S15_if1 t x (at15 t x s)
  went_S16_if1 : 16 < k → S16_if1 t x (at16 t x s)
theorem M830_size (t : Things) (x : Amounts R) (M : M830 x) (F : Facts t x) :
    (424473 / 50000000000000000000000) ≤ x.size ∧ x.size ≤ (106743 / 500000000000000000000) ∧ (424473 /
        50000000000000000000000) * x.size ≤ x.size ^ 2 ∧ x.size ^ 2 ≤ (106743 / 500000000000000000000) * x.size := by
  have := F.G01
  have := F.of_bits
  have := F.of_depth
  have h0 : 0 < x.size := by grind [F.above_size]
  simp only [M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_size, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have a : (424473 / 50000000000000000000000) ≤ x.size := by apply up3 <;> grind
  have b : x.size ≤ (106743 / 500000000000000000000) := by apply up3 <;> grind
  have c := times_nonneg a (show (0 : R) ≤ x.size by grind)
  have d := times_nonneg b (show (0 : R) ≤ x.size by grind)
  exact ⟨a, b, by grind, by grind⟩
theorem M830_free (t : Things) (x : Amounts R) (M : M830 x) (F : Facts t x) :
    (185407 / 50000) ≤ x.free ∧ x.free ≤ (74163 / 20000) ∧ (185407 / 50000) * x.free ≤ x.free ^ 2 ∧ x.free ^ 2 ≤
        (74163 / 20000) * x.free := by
  have := F.G08
  have := F.of_a
  have := F.of_b
  have h0 : 0 < x.free := by grind
  simp only [M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_rest, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have a : (185407 / 50000) ≤ x.free := by apply up2 <;> grind
  have b : x.free ≤ (74163 / 20000) := by apply up2 <;> grind
  have c := times_nonneg a (show (0 : R) ≤ x.free by grind)
  have d := times_nonneg b (show (0 : R) ≤ x.free by grind)
  exact ⟨a, b, by grind, by grind⟩
theorem M830_full (t : Things) (x : Amounts R) (M : M830 x) (F : Facts t x) : 871904000000000 ≤ x.full ∧ x.full ≤
    10716800000000000000000 := by
  have := F.G02
  have hd := F.above_depth
  have := F.of_depth
  have := M830_size t x M F
  simp only [M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_full, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  constructor
  · by_cases h : 871904000000000 ≤ x.full
    · exact h
    · have := times_pos (show x.full < 871904000000000 by grind) hd
      grind
  · by_cases h : x.full ≤ 10716800000000000000000
    · exact h
    · have := times_pos (show 10716800000000000000000 < x.full by grind) hd
      grind
theorem M830_q (t : Things) (x : Amounts R) (M : M830 x) (F : Facts t x) : (902547 / 10) ≤ x.q ∧ x.q ≤ 1109350000000
    := by
  have := F.G03
  have hd := F.above_depth
  have := F.of_depth
  have := M830_size t x M F
  simp only [M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_lines, bits_body, mix, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  constructor
  · by_cases h : (902547 / 10) ≤ x.q
    · exact h
    · have := times_pos (show x.q < (902547 / 10) by grind) hd
      grind
  · by_cases h : x.q ≤ 1109350000000
    · exact h
    · have := times_pos (show 1109350000000 < x.q by grind) hd
      grind
theorem M830_S01_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 1) (h0 : t.entangler) (h1 : t.reaches_both) : S01_N3 t x (at1 t x s) := by
  simp only [S01_N3, at0, at1, S00, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S01_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 1) : S01_N1 t x (at1 t x s) := by
  have := B.of_object
  simp only [S01_N1, at0, at1, S00, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S01_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 1) (h0 : t.reader) : S01_N2 t x (at1 t x s) := by
  simp only [S01_N2, at0, at1, S00, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S02_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 2) (h0 : t.supplied) : S02_N1 t x (at2 t x s) := by
  have := F.G51
  simp only [S02_N1, at0, at1, at2, S00, S01, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S02_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 2) : S02_N2 t x (at2 t x s) := by
  have := F.G11
  simp only [S02_N2, at0, at1, at2, S00, S01, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S03_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 3) : S03_N1 t x (at3 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  simp only [S03_N1, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S03_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 3) (h0 : t.writer) : S03_N2 t x (at3 t x s) := by
  simp only [S03_N2, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S03_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 3) : S03_N3 t x (at3 t x s) := by
  have := F.G27
  simp only [S03_N3, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_into, K_zone, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S03_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 3) (h0 : t.balanced) : S03_N4 t x (at3 t x s) := by
  simp only [S03_N4, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S03_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 3) (h0 : t.unsettled) : S03_N5 t x (at3 t x s) := by
  simp only [S03_N5, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S03_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 3) : S03_N6 t x (at3 t x s) := by
  simp only [S03_N6, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S04_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 4) (h0 : t.chosen_near) : S04_N1 t x (at4 t x s) := by
  have := F.G52
  simp only [S04_N1, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S04_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 4) (h0 : t.gap_held) : S04_N2 t x (at4 t x s) := by
  simp only [S04_N2, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S04_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 4) : S04_N3 t x (at4 t x s) := by
  have := F.G01
  have := F.of_d
  have := F.of_depth
  have := F.of_size
  have := F.above_depth
  have := F.above_size
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := M830_size t x M F
  have b_free := M830_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S04_N3, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_grav, K_into, K_size, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : (x.d * x.size) ≤ K_grav
  rotate_left
  have := times_pos (show K_grav < (x.d * x.size) by grind) hd
  have := times_pos (show K_grav < (x.d * x.size) by grind) hs
  grind
  by_cases n1 : (x.d * x.size) ≤ ((1 / 1000) * x.depth)
  rotate_left
  have := times_pos (show ((1 / 1000) * x.depth) < (x.d * x.size) by grind) hd
  have := times_pos (show ((1 / 1000) * x.depth) < (x.d * x.size) by grind) hs
  grind
  grind
theorem M830_S04_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 4) (h0 : t.drawn_near) : S04_N5 t x (at4 t x s) := by
  have := F.G28
  simp only [S04_N5, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S05_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 5) : S05_N1 t x (at5 t x s) := by
  simp only [S05_N1, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S05_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 5) (h0 : t.ends_ready) : S05_N2 t x (at5 t x s) := by
  simp only [S05_N2, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S05_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 5) : S05_N3 t x (at5 t x s) := by
  have := F.G01
  have := F.G03
  have := F.of_depth
  have := F.of_q
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := M830_size t x M F
  have b_free := M830_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S05_N3, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_lines, K_size, bits_body, mix, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : 1 ≤ x.q
  rotate_left
  have := times_pos (show x.q < 1 by grind) hd
  have := times_pos (show x.q < 1 by grind) hs
  grind
  grind
theorem M830_S05_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 5) : S05_N4 t x (at5 t x s) := by
  simp only [S05_N4, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_snap, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S05_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 5) : S05_N5 t x (at5 t x s) := by
  have := F.G01
  have := F.of_a
  have := F.of_depth
  have := F.of_size
  have := F.of_thick
  have := F.above_a
  have := F.above_depth
  have := F.above_size
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := M830_size t x M F
  have b_free := M830_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S05_N5, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_size, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.thick ≤ (((1 / 10) * x.a) * x.size)
  rotate_left
  have := times_pos (show (((1 / 10) * x.a) * x.size) < x.thick by grind) hd
  have := times_pos (show (((1 / 10) * x.a) * x.size) < x.thick by grind) hs
  grind
  grind
theorem M830_S05_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 5) (h0 : t.filled) : S05_N6 t x (at5 t x s) := by
  simp only [S05_N6, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) : S06_N1 t x (at6 t x s) := by
  simp only [S06_N1, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_run_hi, K_run_lo, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) : S06_N2 t x (at6 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S06_N2, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) : S06_N3 t x (at6 t x s) := by
  simp only [S06_N3, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) : S06_N4 t x (at6 t x s) := by
  simp only [S06_N4, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_high, K_into, K_low, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) (h0 : t.stroke) : S06_N5 t x (at6 t x s) := by
  have := F.G30
  simp only [S06_N5, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) : S06_N6 t x (at6 t x s) := by
  simp only [S06_N6, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N7 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) (h0 : t.stroke) : S06_N7 t x (at6 t x s) := by
  simp only [S06_N7, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S06_N8 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 6) (h0 : t.sharing_used) : S06_N8 t x (at6 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  simp only [S06_N8, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S07_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 7) : S07_N1 t x (at7 t x s) := by
  simp only [S07_N1, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S07_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 7) : S07_N2 t x (at7 t x s) := by
  simp only [S07_N2, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_room,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S07_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 7) : S07_N3 t x (at7 t x s) := by
  have := F.G11
  have := F.G12
  simp only [S07_N3, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S07_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 7) : S07_N4 t x (at7 t x s) := by
  simp only [S07_N4, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S08_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N1 t x (at8 t x s) := by
  have := F.G11
  have := F.G12
  have := F.G20
  have := F.of_m
  simp only [S08_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S08_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N2 t x (at8 t x s) := by
  have := F.G11
  have := F.G12
  have := F.G20
  have := F.G22
  have := F.of_m
  simp only [S08_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S08_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N3 t x (at8 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S08_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S08_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N4 t x (at8 t x s) := by
  have := F.G11
  simp only [S08_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S08_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N5 t x (at8 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S08_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S08_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N6 t x (at8 t x s) := by
  simp only [S08_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S08_N7 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 8) : S08_N7 t x (at8 t x s) := by
  have := F.G11
  have := F.G13
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  have := W.went_S06_if1 (by decide)
  simp only [S08_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S09_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 9) : S09_N1 t x (at9 t x s) := by
  simp only [S09_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S09_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 9) : S09_N2 t x (at9 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S09_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, K_stop, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S09_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 9) : S09_N3 t x (at9 t x s) := by
  simp only [S09_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S10_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N1 t x (at10 t x s) := by
  have := W.went_S06_if1 (by decide)
  simp only [S10_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N2 t x (at10 t x s) := by
  have := F.G11
  have := F.G12
  have := F.G20
  have := F.G22
  have := F.G23
  have := F.G24
  have := F.of_m
  simp only [S10_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem M830_S10_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N3 t x (at10 t x s) := by
  have := F.G11
  simp only [S10_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N4 t x (at10 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S10_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, K_steady, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem M830_S10_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N5 t x (at10 t x s) := by
  simp only [S10_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N6 t x (at10 t x s) := by
  simp only [S10_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N7 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N7 t x (at10 t x s) := by
  simp only [S10_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N8 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N8 t x (at10 t x s) := by
  simp only [S10_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N9 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N9 t x (at10 t x s) := by
  simp only [S10_N9, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S10_N10 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 10) : S10_N10 t x (at10 t x s) := by
  have := F.G07
  have := F.G54
  have := F.G55
  simp only [S10_N10, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_edge, K_into, K_lane, K_life, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) : S11_N1 t x (at11 t x s) := by
  simp only [S11_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_instant, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) : S11_N2 t x (at11 t x s) := by
  have := F.G12
  simp only [S11_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) : S11_N3 t x (at11 t x s) := by
  have := F.G36
  simp only [S11_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) : S11_N4 t x (at11 t x s) := by
  have := F.G34
  simp only [S11_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_owed, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) (h0 : t.throat_open) : S11_N5 t x (at11 t x s) := by
  simp only [S11_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) (h0 : t.let_out) : S11_N6 t x (at11 t x s) := by
  simp only [S11_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N7 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) : S11_N7 t x (at11 t x s) := by
  simp only [S11_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S11_N8 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 11) : S11_N8 t x (at11 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  have := W.went_S06_if1 (by decide)
  simp only [S11_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S12_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) (h0 : t.white_held) : S12_N1 t x (at12 t x s) := by
  simp only [S12_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_white, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S12_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) (h0 : t.let_out) : S12_N2 t x (at12 t x s) := by
  have := F.G42
  simp only [S12_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S12_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) (h0 : t.let_out) : S12_N3 t x (at12 t x s) := by
  have := F.G42
  simp only [S12_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S12_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) : S12_N4 t x (at12 t x s) := by
  have := F.G36
  simp only [S12_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S12_N5 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) (h0 : t.to_n) : S12_N5 t x (at12 t x s) := by
  have := F.G04
  have := F.G05
  have := F.G44
  have := F.of_depth
  have := F.of_leave
  have := F.above_depth
  have p_T : 0 ≤ x.T_out := by grind [F.above_T, F.of_T_out]
  have r_q := M830_q t x M F
  have r_tracks : 401132 ≤ x.tracks ∧ x.tracks ≤ 9681520000000 := by
    have := F.G04
    have := F.G05
    simp only [M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
        M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_kinds_hi, K_kinds_lo, K_tracks,
        bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
        not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
    grind
  have := times_nonneg r_tracks.1 p_T
  have := times_nonneg r_tracks.2 p_T
  simp only [S12_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, K_kinds_hi, K_kinds_lo, K_oneway,
      K_out_hi, K_out_lo, K_tracks, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : K_oneway ≤ x.leave
  rotate_left
  grind
  grind
theorem M830_S12_N6 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) (h0 : t.rest_out) : S12_N6 t x (at12 t x s) := by
  simp only [S12_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S12_N7 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 12) : S12_N7 t x (at12 t x s) := by
  simp only [S12_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S13_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 13) : S13_N1 t x (at13 t x s) := by
  have := W.went_S12_if1 (by decide)
  simp only [S13_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S13_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 13) : S13_N2 t x (at13 t x s) := by
  have := F.G48
  simp only [S13_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_far, K_into, K_tear,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S13_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 13) : S13_N3 t x (at13 t x s) := by
  have := F.G11
  have := W.went_S12_if1 (by decide)
  simp only [S13_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S13_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 13) : S13_N4 t x (at13 t x s) := by
  have := F.G11
  have := W.went_S12_if1 (by decide)
  simp only [S13_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S14_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 14) : S14_N1 t x (at14 t x s) := by
  have := W.went_S13_if1 (by decide)
  have := W.went_S13_if2 (by decide)
  simp only [S14_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S14_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 14) : S14_N2 t x (at14 t x s) := by
  have := F.G11
  have := F.G13
  have := W.went_S06_if1 (by decide)
  have := W.went_S12_if1 (by decide)
  have := W.went_S13_if1 (by decide)
  have := W.went_S13_if2 (by decide)
  simp only [S14_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S14_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 14) : S14_N3 t x (at14 t x s) := by
  have := F.G01
  have := F.G03
  have := W.went_S05_if1 (by decide)
  simp only [S14_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, K_lines, K_size, bits_body, mix, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S14_N4 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 14) : S14_N4 t x (at14 t x s) := by
  have := F.G07
  simp only [S14_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_edge, K_into, K_lane, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem M830_S15_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 15) : S15_N1 t x (at15 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S12_if1 (by decide)
  simp only [S15_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S15_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 15) (h0 : t.caught) : S15_N2 t x (at15 t x s) := by
  simp only [S15_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem M830_S15_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 15) (h0 : t.passes_by) : S15_N3 t x (at15 t x s) := by
  have := F.G50
  simp only [S15_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_dose, K_into, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem M830_S16_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 16) (h0 : t.brought) : S16_N1 t x (at16 t x s) := by
  have := F.G49
  simp only [S16_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16, S00,
      S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S01_if1, S01_if2, S03_if1, S04_if1,
      S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_cross, K_into, K_stock, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S16_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 16) (h0 : t.one_start) : S16_N2 t x (at16 t x s) := by
  simp only [S16_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16, S00,
      S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S01_if1, S01_if2, S03_if1, S04_if1,
      S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, M.is_bits, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem M830_S17_N1 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 17) : S17_N1 t x (at17 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S12_if1 (by decide)
  have := W.went_S15_if1 (by decide)
  have := W.went_S16_if1 (by decide)
  simp only [S17_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S17_N2 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 17) : S17_N2 t x (at17 t x s) := by
  have := F.G48
  simp only [S17_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_far, K_into, K_tear, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem M830_S17_N3 (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
    (W : M830_gone t x s 17) : S17_N3 t x (at17 t x s) := by
  simp only [S17_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
      M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_into, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind

/-- {START} S01; S02; ... {END}: with these 9 things, and no step taken as gone through, START leads to END -/
theorem M830_START_to_END (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s)
     (h0 : t.brought) (h1 : t.caught) (h2 : t.let_out) (h3 : t.one_start) (h4 : t.reader) (h5 : t.rest_out) (h6 :
         t.to_n) (h7 : t.white_held) (h8 : t.writer) :
    S17_N1 t x (at17 t x s) ∧ S17_N2 t x (at17 t x s) ∧ S17_N3 t x (at17 t x s) := by
  have := F.G01
  have := F.G03
  have := F.G04
  have := F.G05
  have := F.G36
  have := F.G37
  have := F.G38
  have := F.G44
  have := F.G45
  have := F.G46
  have := F.G47
  have := F.G48
  have := F.G56
  have := F.G57
  have := F.G59
  refine ⟨?_, ?_, ?_⟩
  · simp only [S17_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
        at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
        S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
        M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
        M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_alike_hi, K_alike_lo, K_borne, K_centre, K_charge,
        K_col, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_dose, K_edge, K_far, K_first, K_folds_hi,
        K_folds_lo, K_full, K_grav, K_high, K_instant, K_into, K_kinds_hi, K_kinds_lo, K_lane, K_leak, K_life,
        K_light0, K_light1, K_lines, K_loose, K_low, K_near, K_oneway, K_out_hi, K_out_lo, K_owed, K_own, K_pair,
        K_rest, K_rest_hi, K_rest_lo, K_rim, K_ring784, K_ring823, K_ring_hi, K_ring_lo, K_room, K_run_hi, K_run_lo,
        K_share, K_size, K_snap, K_steady, K_stock, K_stop, K_stray, K_swept, K_tear, K_thread, K_thread_q, K_tracks,
        K_white, K_wide, K_win_hi, K_win_lo, K_zone, bits_body, bits_example, depth_hi, depth_lo, light, mix,
        thick_hi, thick_lo, waist_hi, waist_lo, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
        or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
        true_implies, h0, h1, h2, h3, h4, h5, h6, h7, h8] at * <;> grind
  · simp only [S17_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
        at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
        S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
        M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
        M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_alike_hi, K_alike_lo, K_borne, K_centre, K_charge,
        K_col, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_dose, K_edge, K_far, K_first, K_folds_hi,
        K_folds_lo, K_full, K_grav, K_high, K_instant, K_into, K_kinds_hi, K_kinds_lo, K_lane, K_leak, K_life,
        K_light0, K_light1, K_lines, K_loose, K_low, K_near, K_oneway, K_out_hi, K_out_lo, K_owed, K_own, K_pair,
        K_rest, K_rest_hi, K_rest_lo, K_rim, K_ring784, K_ring823, K_ring_hi, K_ring_lo, K_room, K_run_hi, K_run_lo,
        K_share, K_size, K_snap, K_steady, K_stock, K_stop, K_stray, K_swept, K_tear, K_thread, K_thread_q, K_tracks,
        K_white, K_wide, K_win_hi, K_win_lo, K_zone, bits_body, bits_example, depth_hi, depth_lo, light, mix,
        thick_hi, thick_lo, waist_hi, waist_lo, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
        or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
        true_implies, h0, h1, h2, h3, h4, h5, h6, h7, h8] at * <;> grind
  · simp only [S17_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
        at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
        S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
        M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d,
        M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_alike_hi, K_alike_lo, K_borne, K_centre, K_charge,
        K_col, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_dose, K_edge, K_far, K_first, K_folds_hi,
        K_folds_lo, K_full, K_grav, K_high, K_instant, K_into, K_kinds_hi, K_kinds_lo, K_lane, K_leak, K_life,
        K_light0, K_light1, K_lines, K_loose, K_low, K_near, K_oneway, K_out_hi, K_out_lo, K_owed, K_own, K_pair,
        K_rest, K_rest_hi, K_rest_lo, K_rim, K_ring784, K_ring823, K_ring_hi, K_ring_lo, K_room, K_run_hi, K_run_lo,
        K_share, K_size, K_snap, K_steady, K_stock, K_stop, K_stray, K_swept, K_tear, K_thread, K_thread_q, K_tracks,
        K_white, K_wide, K_win_hi, K_win_lo, K_zone, bits_body, bits_example, depth_hi, depth_lo, light, mix,
        thick_hi, thick_lo, waist_hi, waist_lo, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
        or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
        true_implies, h0, h1, h2, h3, h4, h5, h6, h7, h8] at * <;> grind

/-- the things that some joint of this shape owes; and ?hole_ended, which a step uses and no joint owes -/
structure M830_given (t : Things) : Prop where
  is_balanced : t.balanced
  is_brought : t.brought
  is_caught : t.caught
  is_chosen_near : t.chosen_near
  is_drawn_near : t.drawn_near
  is_ends_ready : t.ends_ready
  is_entangler : t.entangler
  is_filled : t.filled
  is_gap_held : t.gap_held
  is_hole_ended : t.hole_ended
  is_let_out : t.let_out
  is_one_start : t.one_start
  is_passes_by : t.passes_by
  is_reaches_both : t.reaches_both
  is_reader : t.reader
  is_rest_out : t.rest_out
  is_sharing_used : t.sharing_used
  is_stroke : t.stroke
  is_supplied : t.supplied
  is_throat_open : t.throat_open
  is_to_n : t.to_n
  is_unsettled : t.unsettled
  is_white_held : t.white_held
  is_writer : t.writer
theorem M830_goes (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s) (G :
    M830_given t) (k : Nat) : M830_gone t x s k := by
  have := F.G01
  have := F.G03
  have := F.G04
  have := F.G05
  have := F.G36
  have := F.G37
  have := F.G38
  have := F.G44
  have := F.G45
  have := F.G46
  have := F.G47
  have := F.G48
  have := F.G56
  have := F.G57
  have := F.G59
  constructor <;> intro _ <;> simp only [at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13,
      at14, at15, at16, at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2,
      S15_if1, S16_if1, M.is_bits, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_alike_hi, K_alike_lo, K_borne, K_centre,
      K_charge, K_col, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_dose, K_edge, K_far, K_first,
      K_folds_hi, K_folds_lo, K_full, K_grav, K_high, K_instant, K_into, K_kinds_hi, K_kinds_lo, K_lane, K_leak,
      K_life, K_light0, K_light1, K_lines, K_loose, K_low, K_near, K_oneway, K_out_hi, K_out_lo, K_owed, K_own,
      K_pair, K_rest, K_rest_hi, K_rest_lo, K_rim, K_ring784, K_ring823, K_ring_hi, K_ring_lo, K_room, K_run_hi,
      K_run_lo, K_share, K_size, K_snap, K_steady, K_stock, K_stop, K_stray, K_swept, K_tear, K_thread, K_thread_q,
      K_tracks, K_white, K_wide, K_win_hi, K_win_lo, K_zone, bits_body, bits_example, depth_hi, depth_lo, light, mix,
      thick_hi, thick_lo, waist_hi, waist_lo, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies, G.is_balanced, G.is_brought, G.is_caught, G.is_chosen_near, G.is_drawn_near, G.is_ends_ready,
      G.is_entangler, G.is_filled, G.is_gap_held, G.is_hole_ended, G.is_let_out, G.is_one_start, G.is_passes_by,
      G.is_reaches_both, G.is_reader, G.is_rest_out, G.is_sharing_used, G.is_stroke, G.is_supplied, G.is_throat_open,
      G.is_to_n, G.is_unsettled, G.is_white_held, G.is_writer] at * <;> grind
/-- every joint at once -/
theorem M830_every_joint (t : Things) (x : Amounts R) (s : State R) (M : M830 x) (F : Facts t x) (B : Begin s) (G :
    M830_given t)
    (a0 : S04_N4 t x (at4 t x s)) (a1 : S04_N6 t x (at4 t x s)) (a2 : S12_N8 t x (at12 t x s)) :
    S01_N3 t x (at1 t x s) ∧
    S01_N1 t x (at1 t x s) ∧
    S01_N2 t x (at1 t x s) ∧
    S02_N1 t x (at2 t x s) ∧
    S02_N2 t x (at2 t x s) ∧
    S03_N1 t x (at3 t x s) ∧
    S03_N2 t x (at3 t x s) ∧
    S03_N3 t x (at3 t x s) ∧
    S03_N4 t x (at3 t x s) ∧
    S03_N5 t x (at3 t x s) ∧
    S03_N6 t x (at3 t x s) ∧
    S04_N1 t x (at4 t x s) ∧
    S04_N2 t x (at4 t x s) ∧
    S04_N3 t x (at4 t x s) ∧
    S04_N4 t x (at4 t x s) ∧
    S04_N5 t x (at4 t x s) ∧
    S04_N6 t x (at4 t x s) ∧
    S05_N1 t x (at5 t x s) ∧
    S05_N2 t x (at5 t x s) ∧
    S05_N3 t x (at5 t x s) ∧
    S05_N4 t x (at5 t x s) ∧
    S05_N5 t x (at5 t x s) ∧
    S05_N6 t x (at5 t x s) ∧
    S06_N1 t x (at6 t x s) ∧
    S06_N2 t x (at6 t x s) ∧
    S06_N3 t x (at6 t x s) ∧
    S06_N4 t x (at6 t x s) ∧
    S06_N5 t x (at6 t x s) ∧
    S06_N6 t x (at6 t x s) ∧
    S06_N7 t x (at6 t x s) ∧
    S06_N8 t x (at6 t x s) ∧
    S07_N1 t x (at7 t x s) ∧
    S07_N2 t x (at7 t x s) ∧
    S07_N3 t x (at7 t x s) ∧
    S07_N4 t x (at7 t x s) ∧
    S08_N1 t x (at8 t x s) ∧
    S08_N2 t x (at8 t x s) ∧
    S08_N3 t x (at8 t x s) ∧
    S08_N4 t x (at8 t x s) ∧
    S08_N5 t x (at8 t x s) ∧
    S08_N6 t x (at8 t x s) ∧
    S08_N7 t x (at8 t x s) ∧
    S09_N1 t x (at9 t x s) ∧
    S09_N2 t x (at9 t x s) ∧
    S09_N3 t x (at9 t x s) ∧
    S10_N1 t x (at10 t x s) ∧
    S10_N2 t x (at10 t x s) ∧
    S10_N3 t x (at10 t x s) ∧
    S10_N4 t x (at10 t x s) ∧
    S10_N5 t x (at10 t x s) ∧
    S10_N6 t x (at10 t x s) ∧
    S10_N7 t x (at10 t x s) ∧
    S10_N8 t x (at10 t x s) ∧
    S10_N9 t x (at10 t x s) ∧
    S10_N10 t x (at10 t x s) ∧
    S11_N1 t x (at11 t x s) ∧
    S11_N2 t x (at11 t x s) ∧
    S11_N3 t x (at11 t x s) ∧
    S11_N4 t x (at11 t x s) ∧
    S11_N5 t x (at11 t x s) ∧
    S11_N6 t x (at11 t x s) ∧
    S11_N7 t x (at11 t x s) ∧
    S11_N8 t x (at11 t x s) ∧
    S12_N1 t x (at12 t x s) ∧
    S12_N2 t x (at12 t x s) ∧
    S12_N3 t x (at12 t x s) ∧
    S12_N4 t x (at12 t x s) ∧
    S12_N5 t x (at12 t x s) ∧
    S12_N6 t x (at12 t x s) ∧
    S12_N7 t x (at12 t x s) ∧
    S12_N8 t x (at12 t x s) ∧
    S13_N1 t x (at13 t x s) ∧
    S13_N2 t x (at13 t x s) ∧
    S13_N3 t x (at13 t x s) ∧
    S13_N4 t x (at13 t x s) ∧
    S14_N1 t x (at14 t x s) ∧
    S14_N2 t x (at14 t x s) ∧
    S14_N3 t x (at14 t x s) ∧
    S14_N4 t x (at14 t x s) ∧
    S15_N1 t x (at15 t x s) ∧
    S15_N2 t x (at15 t x s) ∧
    S15_N3 t x (at15 t x s) ∧
    S16_N1 t x (at16 t x s) ∧
    S16_N2 t x (at16 t x s) ∧
    S17_N1 t x (at17 t x s) ∧
    S17_N2 t x (at17 t x s) ∧
    S17_N3 t x (at17 t x s) := by
  have g := M830_goes t x s M F B G
  exact ⟨M830_S01_N3 t x s M F B (g 1) G.is_entangler G.is_reaches_both,
    M830_S01_N1 t x s M F B (g 1),
    M830_S01_N2 t x s M F B (g 1) G.is_reader,
    M830_S02_N1 t x s M F B (g 2) G.is_supplied,
    M830_S02_N2 t x s M F B (g 2),
    M830_S03_N1 t x s M F B (g 3),
    M830_S03_N2 t x s M F B (g 3) G.is_writer,
    M830_S03_N3 t x s M F B (g 3),
    M830_S03_N4 t x s M F B (g 3) G.is_balanced,
    M830_S03_N5 t x s M F B (g 3) G.is_unsettled,
    M830_S03_N6 t x s M F B (g 3),
    M830_S04_N1 t x s M F B (g 4) G.is_chosen_near,
    M830_S04_N2 t x s M F B (g 4) G.is_gap_held,
    M830_S04_N3 t x s M F B (g 4),
    a0,
    M830_S04_N5 t x s M F B (g 4) G.is_drawn_near,
    a1,
    M830_S05_N1 t x s M F B (g 5),
    M830_S05_N2 t x s M F B (g 5) G.is_ends_ready,
    M830_S05_N3 t x s M F B (g 5),
    M830_S05_N4 t x s M F B (g 5),
    M830_S05_N5 t x s M F B (g 5),
    M830_S05_N6 t x s M F B (g 5) G.is_filled,
    M830_S06_N1 t x s M F B (g 6),
    M830_S06_N2 t x s M F B (g 6),
    M830_S06_N3 t x s M F B (g 6),
    M830_S06_N4 t x s M F B (g 6),
    M830_S06_N5 t x s M F B (g 6) G.is_stroke,
    M830_S06_N6 t x s M F B (g 6),
    M830_S06_N7 t x s M F B (g 6) G.is_stroke,
    M830_S06_N8 t x s M F B (g 6) G.is_sharing_used,
    M830_S07_N1 t x s M F B (g 7),
    M830_S07_N2 t x s M F B (g 7),
    M830_S07_N3 t x s M F B (g 7),
    M830_S07_N4 t x s M F B (g 7),
    M830_S08_N1 t x s M F B (g 8),
    M830_S08_N2 t x s M F B (g 8),
    M830_S08_N3 t x s M F B (g 8),
    M830_S08_N4 t x s M F B (g 8),
    M830_S08_N5 t x s M F B (g 8),
    M830_S08_N6 t x s M F B (g 8),
    M830_S08_N7 t x s M F B (g 8),
    M830_S09_N1 t x s M F B (g 9),
    M830_S09_N2 t x s M F B (g 9),
    M830_S09_N3 t x s M F B (g 9),
    M830_S10_N1 t x s M F B (g 10),
    M830_S10_N2 t x s M F B (g 10),
    M830_S10_N3 t x s M F B (g 10),
    M830_S10_N4 t x s M F B (g 10),
    M830_S10_N5 t x s M F B (g 10),
    M830_S10_N6 t x s M F B (g 10),
    M830_S10_N7 t x s M F B (g 10),
    M830_S10_N8 t x s M F B (g 10),
    M830_S10_N9 t x s M F B (g 10),
    M830_S10_N10 t x s M F B (g 10),
    M830_S11_N1 t x s M F B (g 11),
    M830_S11_N2 t x s M F B (g 11),
    M830_S11_N3 t x s M F B (g 11),
    M830_S11_N4 t x s M F B (g 11),
    M830_S11_N5 t x s M F B (g 11) G.is_throat_open,
    M830_S11_N6 t x s M F B (g 11) G.is_let_out,
    M830_S11_N7 t x s M F B (g 11),
    M830_S11_N8 t x s M F B (g 11),
    M830_S12_N1 t x s M F B (g 12) G.is_white_held,
    M830_S12_N2 t x s M F B (g 12) G.is_let_out,
    M830_S12_N3 t x s M F B (g 12) G.is_let_out,
    M830_S12_N4 t x s M F B (g 12),
    M830_S12_N5 t x s M F B (g 12) G.is_to_n,
    M830_S12_N6 t x s M F B (g 12) G.is_rest_out,
    M830_S12_N7 t x s M F B (g 12),
    a2,
    M830_S13_N1 t x s M F B (g 13),
    M830_S13_N2 t x s M F B (g 13),
    M830_S13_N3 t x s M F B (g 13),
    M830_S13_N4 t x s M F B (g 13),
    M830_S14_N1 t x s M F B (g 14),
    M830_S14_N2 t x s M F B (g 14),
    M830_S14_N3 t x s M F B (g 14),
    M830_S14_N4 t x s M F B (g 14),
    M830_S15_N1 t x s M F B (g 15),
    M830_S15_N2 t x s M F B (g 15) G.is_caught,
    M830_S15_N3 t x s M F B (g 15) G.is_passes_by,
    M830_S16_N1 t x s M F B (g 16) G.is_brought,
    M830_S16_N2 t x s M F B (g 16) G.is_one_start,
    M830_S17_N1 t x s M F B (g 17),
    M830_S17_N2 t x s M F B (g 17),
    M830_S17_N3 t x s M F B (g 17)⟩

/-! ## The shape T781: the empty tube, no ring -/
structure T781 (x : Amounts R) : Prop where
  is_bits : x.bits = bits_body
  is_m : x.m = 0
  is_same : ¬ x.same
  is_gather : ¬ x.gather
  is_e_first : ¬ x.e_first
  is_into : ¬ x.into
  is_round : x.round
  is_charge : x.charge
  is_a : x.a = 1
  is_b : x.b = (5 / 4)
  is_d : x.d = x.free
  is_w : x.w = 0
  is_ring_at : x.ring_at = (21 / 5)
  is_e : x.e = 1
  is_flip : x.flip = 2
  is_leave : x.leave = x.T_out
/-- the steps before step k went through -/
structure T781_gone (t : Things) (x : Amounts R) (s : State R) (k : Nat) : Prop where
  went_S01_if1 : 1 < k → S01_if1 t x (at1 t x s)
  went_S01_if2 : 1 < k → S01_if2 t x (at1 t x s)
  went_S03_if1 : 3 < k → S03_if1 t x (at3 t x s)
  went_S04_if1 : 4 < k → S04_if1 t x (at4 t x s)
  went_S05_if1 : 5 < k → S05_if1 t x (at5 t x s)
  went_S06_if1 : 6 < k → S06_if1 t x (at6 t x s)
  went_S07_if1 : 7 < k → S07_if1 t x (at7 t x s)
  went_S09_if1 : 9 < k → S09_if1 t x (at9 t x s)
  went_S11_if1 : 11 < k → S11_if1 t x (at11 t x s)
  went_S12_if1 : 12 < k → S12_if1 t x (at12 t x s)
  went_S13_if2 : 13 < k → S13_if2 t x (at13 t x s)
  went_S15_if1 : 15 < k → S15_if1 t x (at15 t x s)
  went_S16_if1 : 16 < k → S16_if1 t x (at16 t x s)
theorem T781_size (t : Things) (x : Amounts R) (M : T781 x) (F : Facts t x) :
    (424473 / 50000000000000000000000) ≤ x.size ∧ x.size ≤ (106743 / 500000000000000000000) ∧ (424473 /
        50000000000000000000000) * x.size ≤ x.size ^ 2 ∧ x.size ^ 2 ≤ (106743 / 500000000000000000000) * x.size := by
  have := F.G01
  have := F.of_bits
  have := F.of_depth
  have h0 : 0 < x.size := by grind [F.above_size]
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_size, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have a : (424473 / 50000000000000000000000) ≤ x.size := by apply up3 <;> grind
  have b : x.size ≤ (106743 / 500000000000000000000) := by apply up3 <;> grind
  have c := times_nonneg a (show (0 : R) ≤ x.size by grind)
  have d := times_nonneg b (show (0 : R) ≤ x.size by grind)
  exact ⟨a, b, by grind, by grind⟩
theorem T781_free (t : Things) (x : Amounts R) (M : T781 x) (F : Facts t x) :
    (209867 / 50000) ≤ x.free ∧ x.free ≤ (83947 / 20000) ∧ (209867 / 50000) * x.free ≤ x.free ^ 2 ∧ x.free ^ 2 ≤
        (83947 / 20000) * x.free := by
  have := F.G08
  have := F.of_a
  have := F.of_b
  have h0 : 0 < x.free := by grind
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_rest, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have a : (209867 / 50000) ≤ x.free := by apply up2 <;> grind
  have b : x.free ≤ (83947 / 20000) := by apply up2 <;> grind
  have c := times_nonneg a (show (0 : R) ≤ x.free by grind)
  have d := times_nonneg b (show (0 : R) ≤ x.free by grind)
  exact ⟨a, b, by grind, by grind⟩
theorem T781_full (t : Things) (x : Amounts R) (M : T781 x) (F : Facts t x) : 871904000000000 ≤ x.full ∧ x.full ≤
    10716800000000000000000 := by
  have := F.G02
  have hd := F.above_depth
  have := F.of_depth
  have := T781_size t x M F
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_full, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  constructor
  · by_cases h : 871904000000000 ≤ x.full
    · exact h
    · have := times_pos (show x.full < 871904000000000 by grind) hd
      grind
  · by_cases h : x.full ≤ 10716800000000000000000
    · exact h
    · have := times_pos (show 10716800000000000000000 < x.full by grind) hd
      grind
theorem T781_q (t : Things) (x : Amounts R) (M : T781 x) (F : Facts t x) : 112818 ≤ x.q ∧ x.q ≤ 1386680000000 := by
  have := F.G03
  have hd := F.above_depth
  have := F.of_depth
  have := T781_size t x M F
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_lines, bits_body, mix, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  constructor
  · by_cases h : 112818 ≤ x.q
    · exact h
    · have := times_pos (show x.q < 112818 by grind) hd
      grind
  · by_cases h : x.q ≤ 1386680000000
    · exact h
    · have := times_pos (show 1386680000000 < x.q by grind) hd
      grind
theorem T781_S01_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 1) (h0 : t.entangler) (h1 : t.reaches_both) : S01_N3 t x (at1 t x s) := by
  simp only [S01_N3, at0, at1, S00, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S01_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 1) : S01_N1 t x (at1 t x s) := by
  have := B.of_object
  simp only [S01_N1, at0, at1, S00, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S01_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 1) (h0 : t.reader) : S01_N2 t x (at1 t x s) := by
  simp only [S01_N2, at0, at1, S00, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S02_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 2) (h0 : t.supplied) : S02_N1 t x (at2 t x s) := by
  have := F.G51
  simp only [S02_N1, at0, at1, at2, S00, S01, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S02_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 2) : S02_N2 t x (at2 t x s) := by
  have := F.G11
  simp only [S02_N2, at0, at1, at2, S00, S01, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S03_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 3) : S03_N1 t x (at3 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  simp only [S03_N1, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S03_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 3) (h0 : t.writer) : S03_N2 t x (at3 t x s) := by
  simp only [S03_N2, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S03_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 3) : S03_N3 t x (at3 t x s) := by
  have := F.G08
  have := F.G27
  have := F.of_d
  have := F.of_depth
  have := F.of_zone
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := T781_size t x M F
  have b_free := T781_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S03_N3, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_rest, K_zone, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.d ≤ x.zone
  rotate_left
  have := times_pos (show x.zone < x.d by grind) hd
  have := times_pos (show x.zone < x.d by grind) hs
  grind
  grind
theorem T781_S03_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 3) (h0 : t.balanced) : S03_N4 t x (at3 t x s) := by
  simp only [S03_N4, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S03_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 3) (h0 : t.unsettled) : S03_N5 t x (at3 t x s) := by
  simp only [S03_N5, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S03_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 3) : S03_N6 t x (at3 t x s) := by
  simp only [S03_N6, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S04_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 4) (h0 : t.chosen_near) : S04_N1 t x (at4 t x s) := by
  have := F.G52
  simp only [S04_N1, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S04_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 4) (h0 : t.gap_held) : S04_N2 t x (at4 t x s) := by
  simp only [S04_N2, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S04_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 4) : S04_N3 t x (at4 t x s) := by
  have := F.G01
  have := F.G08
  have := F.of_d
  have := F.of_depth
  have := F.of_size
  have := F.above_depth
  have := F.above_size
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := T781_size t x M F
  have b_free := T781_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S04_N3, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_grav, K_rest, K_size, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : (x.d * x.size) ≤ K_grav
  rotate_left
  have := times_pos (show K_grav < (x.d * x.size) by grind) hd
  have := times_pos (show K_grav < (x.d * x.size) by grind) hs
  grind
  by_cases n1 : (x.d * x.size) ≤ ((1 / 1000) * x.depth)
  rotate_left
  have := times_pos (show ((1 / 1000) * x.depth) < (x.d * x.size) by grind) hd
  have := times_pos (show ((1 / 1000) * x.depth) < (x.d * x.size) by grind) hs
  grind
  grind
theorem T781_S04_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 4) (h0 : t.drawn_near) : S04_N5 t x (at4 t x s) := by
  have := F.G28
  simp only [S04_N5, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S04_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 4) : S04_N6 t x (at4 t x s) := by
  simp only [S04_N6, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_alike_hi, K_alike_lo, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S05_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 5) : S05_N1 t x (at5 t x s) := by
  simp only [S05_N1, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S05_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 5) (h0 : t.ends_ready) : S05_N2 t x (at5 t x s) := by
  simp only [S05_N2, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S05_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 5) : S05_N3 t x (at5 t x s) := by
  have := F.G01
  have := F.G03
  have := F.of_depth
  have := F.of_q
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := T781_size t x M F
  have b_free := T781_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S05_N3, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_lines, K_size, bits_body, mix, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : 1 ≤ x.q
  rotate_left
  have := times_pos (show x.q < 1 by grind) hd
  have := times_pos (show x.q < 1 by grind) hs
  grind
  grind
theorem T781_S05_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 5) : S05_N4 t x (at5 t x s) := by
  simp only [S05_N4, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_snap, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S05_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 5) : S05_N5 t x (at5 t x s) := by
  have := F.G01
  have := F.of_a
  have := F.of_depth
  have := F.of_size
  have := F.of_thick
  have := F.above_a
  have := F.above_depth
  have := F.above_size
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := T781_size t x M F
  have b_free := T781_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S05_N5, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_size, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.thick ≤ (((1 / 10) * x.a) * x.size)
  rotate_left
  have := times_pos (show (((1 / 10) * x.a) * x.size) < x.thick by grind) hd
  have := times_pos (show (((1 / 10) * x.a) * x.size) < x.thick by grind) hs
  grind
  grind
theorem T781_S05_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 5) (h0 : t.filled) : S05_N6 t x (at5 t x s) := by
  simp only [S05_N6, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) : ¬ S06_N1 t x (at6 t x s) := by
  have := F.G08
  have := F.of_a
  have := F.of_d
  have := F.of_depth
  have := F.of_gap0
  have := F.above_a
  have := F.above_depth
  have := W.went_S04_if1 (by decide)
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := T781_size t x M F
  have b_free := T781_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S06_N1, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_rest, K_run_hi, K_run_lo,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : (K_run_lo * x.a) ≤ s.gap
  rotate_left
  have := times_pos (show s.gap < (K_run_lo * x.a) by grind) hd
  have := times_pos (show s.gap < (K_run_lo * x.a) by grind) hs
  grind
  by_cases n1 : s.gap ≤ (K_run_hi * x.a)
  rotate_left
  have := times_pos (show (K_run_hi * x.a) < s.gap by grind) hd
  have := times_pos (show (K_run_hi * x.a) < s.gap by grind) hs
  grind
  grind
theorem T781_S06_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) : S06_N2 t x (at6 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S06_N2, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) : S06_N3 t x (at6 t x s) := by
  simp only [S06_N3, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) : S06_N4 t x (at6 t x s) := by
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  simp only [S06_N4, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_high, K_low, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) : ¬ S06_N5 t x (at6 t x s) := by
  have := F.G29
  simp only [S06_N5, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_first, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) (h0 : t.parts_whole) : S06_N6 t x (at6 t x s) := by
  simp only [S06_N6, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N7 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) : S06_N7 t x (at6 t x s) := by
  simp only [S06_N7, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S06_N8 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 6) (h0 : t.sharing_used) : S06_N8 t x (at6 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  simp only [S06_N8, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S07_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 7) : S07_N1 t x (at7 t x s) := by
  have := F.G11
  have := F.G13
  simp only [S07_N1, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S07_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 7) : S07_N2 t x (at7 t x s) := by
  simp only [S07_N2, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_room,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S07_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 7) : ¬ S07_N3 t x (at7 t x s) := by
  simp only [S07_N3, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S07_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 7) : ¬ S07_N4 t x (at7 t x s) := by
  simp only [S07_N4, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S08_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N1 t x (at8 t x s) := by
  have := F.G11
  have := F.G16
  simp only [S08_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_snap, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S08_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N2 t x (at8 t x s) := by
  have := F.G11
  have := F.G16
  have := F.G22
  simp only [S08_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_snap, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S08_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N3 t x (at8 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S08_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S08_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N4 t x (at8 t x s) := by
  have := F.G11
  simp only [S08_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S08_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N5 t x (at8 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S08_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S08_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N6 t x (at8 t x s) := by
  simp only [S08_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S08_N7 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 8) : S08_N7 t x (at8 t x s) := by
  have := F.G11
  have := F.G13
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  have := W.went_S06_if1 (by decide)
  simp only [S08_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S09_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 9) (h0 : t.mouth_held) : S09_N1 t x (at9 t x s) := by
  have := F.G25
  simp only [S09_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_stray, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S09_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 9) : S09_N2 t x (at9 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S09_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_stop, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S09_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 9) : S09_N3 t x (at9 t x s) := by
  simp only [S09_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S10_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N1 t x (at10 t x s) := by
  have := W.went_S06_if1 (by decide)
  simp only [S10_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S10_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N2 t x (at10 t x s) := by
  have := F.G11
  have := F.G16
  have := F.G22
  have := F.G23
  have := F.G24
  simp only [S10_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_snap, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S10_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N3 t x (at10 t x s) := by
  have := F.G11
  simp only [S10_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S10_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N4 t x (at10 t x s) := by
  have := W.went_S05_if1 (by decide)
  simp only [S10_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_steady, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S10_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N6 t x (at10 t x s) := by
  simp only [S10_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S10_N7 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N7 t x (at10 t x s) := by
  simp only [S10_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S10_N8 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N8 t x (at10 t x s) := by
  simp only [S10_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S10_N9 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N9 t x (at10 t x s) := by
  have := F.G11
  have := F.G37
  have := F.G43
  simp only [S10_N9, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_charge, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S10_N10 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 10) : S10_N10 t x (at10 t x s) := by
  have := F.G54
  have := F.G55
  simp only [S10_N10, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_edge, K_lane, K_life, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N1 t x (at11 t x s) := by
  simp only [S11_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_instant, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N2 t x (at11 t x s) := by
  simp only [S11_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N3 t x (at11 t x s) := by
  have := F.G36
  simp only [S11_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N4 t x (at11 t x s) := by
  have := F.G34
  simp only [S11_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_owed, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N5 t x (at11 t x s) := by
  have := F.G35
  simp only [S11_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_owed, K_own, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N6 t x (at11 t x s) := by
  simp only [S11_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N7 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) (h0 : t.waist_is_middle) : S11_N7 t x (at11 t x s) := by
  simp only [S11_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S11_N8 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 11) : S11_N8 t x (at11 t x s) := by
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  have := W.went_S06_if1 (by decide)
  have := W.went_S09_if1 (by decide)
  simp only [S11_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w,
      M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N1 t x (at12 t x s) := by
  simp only [S12_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_white, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N2 t x (at12 t x s) := by
  have := F.G11
  have := F.G37
  simp only [S12_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_charge, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N3 t x (at12 t x s) := by
  have := F.G41
  simp only [S12_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N4 t x (at12 t x s) := by
  have := F.G36
  simp only [S12_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N5 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N5 t x (at12 t x s) := by
  simp only [S12_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_oneway, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N6 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N6 t x (at12 t x s) := by
  have := F.G56
  simp only [S12_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_rest_lo, K_swept, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N7 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N7 t x (at12 t x s) := by
  simp only [S12_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S12_N8 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 12) : S12_N8 t x (at12 t x s) := by
  simp only [S12_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_borne, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S13_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 13) : S13_N1 t x (at13 t x s) := by
  have := F.G57
  simp only [S13_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S13_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 13) : ¬ S13_N2 t x (at13 t x s) := by
  have := F.G11
  have := F.G45
  simp only [S13_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S13_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 13) : S13_N3 t x (at13 t x s) := by
  have := F.G11
  have := F.G57
  simp only [S13_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S13_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 13) : S13_N4 t x (at13 t x s) := by
  have := F.G11
  have := F.G57
  simp only [S13_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S14_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 14) : S14_N1 t x (at14 t x s) := by
  have := W.went_S13_if2 (by decide)
  simp only [S14_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S14_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 14) : S14_N2 t x (at14 t x s) := by
  have := F.G11
  have := F.G13
  have := F.G57
  have := W.went_S13_if2 (by decide)
  simp only [S14_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem T781_S14_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 14) : S14_N3 t x (at14 t x s) := by
  have := F.G01
  have := F.G03
  have := W.went_S05_if1 (by decide)
  simp only [S14_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_lines, K_size, bits_body, mix, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S14_N4 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 14) : S14_N4 t x (at14 t x s) := by
  have := F.G06
  have := F.G44
  simp only [S14_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_lane, K_out_hi, K_out_lo, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S15_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 15) : S15_N1 t x (at15 t x s) := by
  have := F.G57
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S09_if1 (by decide)
  simp only [S15_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S15_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 15) (h0 : t.caught) : S15_N2 t x (at15 t x s) := by
  simp only [S15_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S15_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 15) (h0 : t.passes_by) : S15_N3 t x (at15 t x s) := by
  have := F.G50
  simp only [S15_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, K_dose, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S16_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 16) (h0 : t.brought) : S16_N1 t x (at16 t x s) := by
  have := F.G49
  simp only [S16_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16, S00,
      S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S01_if1, S01_if2, S03_if1, S04_if1,
      S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_cross, K_stock, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem T781_S16_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 16) (h0 : t.one_start) : S16_N2 t x (at16 t x s) := by
  simp only [S16_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16, S00,
      S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S01_if1, S01_if2, S03_if1, S04_if1,
      S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_w, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_cross, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem T781_S17_N1 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 17) : S17_N1 t x (at17 t x s) := by
  have := F.G57
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S09_if1 (by decide)
  have := W.went_S15_if1 (by decide)
  have := W.went_S16_if1 (by decide)
  simp only [S17_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S17_N2 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 17) : ¬ S17_N2 t x (at17 t x s) := by
  have := F.G11
  have := F.G45
  have := W.went_S06_if1 (by decide)
  simp only [S17_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem T781_S17_N3 (t : Things) (x : Amounts R) (s : State R) (M : T781 x) (F : Facts t x) (B : Begin s)
    (W : T781_gone t x s 17) : S17_N3 t x (at17 t x s) := by
  simp only [S17_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_w, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind

/-! ## The shape H823: a hole of E in the tube, a near ring -/
structure H823 (x : Amounts R) : Prop where
  is_bits : x.bits = bits_body
  is_m : x.m = 1
  is_same : ¬ x.same
  is_gather : ¬ x.gather
  is_e_first : ¬ x.e_first
  is_into : ¬ x.into
  is_round : x.round
  is_charge : x.charge
  is_a : x.a = (8 / 5)
  is_b : x.b = (5 / 4)
  is_d : x.d = K_d823
  is_w : x.w * x.depth = (K_ring823 * x.size)
  is_ring_at : x.ring_at = (11 / 4)
  is_e : x.e = 1
  is_flip : x.flip = 2
  is_leave : x.leave = x.T_out
/-- the steps before step k went through -/
structure H823_gone (t : Things) (x : Amounts R) (s : State R) (k : Nat) : Prop where
  went_S01_if1 : 1 < k → S01_if1 t x (at1 t x s)
  went_S01_if2 : 1 < k → S01_if2 t x (at1 t x s)
  went_S03_if1 : 3 < k → S03_if1 t x (at3 t x s)
  went_S04_if1 : 4 < k → S04_if1 t x (at4 t x s)
  went_S05_if1 : 5 < k → S05_if1 t x (at5 t x s)
  went_S06_if1 : 6 < k → S06_if1 t x (at6 t x s)
  went_S07_if1 : 7 < k → S07_if1 t x (at7 t x s)
  went_S09_if1 : 9 < k → S09_if1 t x (at9 t x s)
  went_S11_if1 : 11 < k → S11_if1 t x (at11 t x s)
  went_S12_if1 : 12 < k → S12_if1 t x (at12 t x s)
  went_S13_if1 : 13 < k → S13_if1 t x (at13 t x s)
  went_S13_if2 : 13 < k → S13_if2 t x (at13 t x s)
  went_S15_if1 : 15 < k → S15_if1 t x (at15 t x s)
  went_S16_if1 : 16 < k → S16_if1 t x (at16 t x s)
theorem H823_size (t : Things) (x : Amounts R) (M : H823 x) (F : Facts t x) :
    (424473 / 50000000000000000000000) ≤ x.size ∧ x.size ≤ (106743 / 500000000000000000000) ∧ (424473 /
        50000000000000000000000) * x.size ≤ x.size ^ 2 ∧ x.size ^ 2 ≤ (106743 / 500000000000000000000) * x.size := by
  have := F.G01
  have := F.of_bits
  have := F.of_depth
  have h0 : 0 < x.size := by grind [F.above_size]
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, K_size, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have a : (424473 / 50000000000000000000000) ≤ x.size := by apply up3 <;> grind
  have b : x.size ≤ (106743 / 500000000000000000000) := by apply up3 <;> grind
  have c := times_nonneg a (show (0 : R) ≤ x.size by grind)
  have d := times_nonneg b (show (0 : R) ≤ x.size by grind)
  exact ⟨a, b, by grind, by grind⟩
theorem H823_free (t : Things) (x : Amounts R) (M : H823 x) (F : Facts t x) :
    (335787 / 50000) ≤ x.free ∧ x.free ≤ (26863 / 4000) ∧ (335787 / 50000) * x.free ≤ x.free ^ 2 ∧ x.free ^ 2 ≤
        (26863 / 4000) * x.free := by
  have := F.G08
  have := F.of_a
  have := F.of_b
  have h0 : 0 < x.free := by grind
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_rest, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have a : (335787 / 50000) ≤ x.free := by apply up2 <;> grind
  have b : x.free ≤ (26863 / 4000) := by apply up2 <;> grind
  have c := times_nonneg a (show (0 : R) ≤ x.free by grind)
  have d := times_nonneg b (show (0 : R) ≤ x.free by grind)
  exact ⟨a, b, by grind, by grind⟩
theorem H823_full (t : Things) (x : Amounts R) (M : H823 x) (F : Facts t x) : 871904000000000 ≤ x.full ∧ x.full ≤
    10716800000000000000000 := by
  have := F.G02
  have hd := F.above_depth
  have := F.of_depth
  have := H823_size t x M F
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_full, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  constructor
  · by_cases h : 871904000000000 ≤ x.full
    · exact h
    · have := times_pos (show x.full < 871904000000000 by grind) hd
      grind
  · by_cases h : x.full ≤ 10716800000000000000000
    · exact h
    · have := times_pos (show 10716800000000000000000 < x.full by grind) hd
      grind
theorem H823_q (t : Things) (x : Amounts R) (M : H823 x) (F : Facts t x) : 288815 ≤ x.q ∧ x.q ≤ 3549900000000 := by
  have := F.G03
  have hd := F.above_depth
  have := F.of_depth
  have := H823_size t x M F
  simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_lines, K_ring823, bits_body, mix,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  constructor
  · by_cases h : 288815 ≤ x.q
    · exact h
    · have := times_pos (show x.q < 288815 by grind) hd
      grind
  · by_cases h : x.q ≤ 3549900000000
    · exact h
    · have := times_pos (show 3549900000000 < x.q by grind) hd
      grind
theorem H823_S01_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 1) (h0 : t.entangler) (h1 : t.reaches_both) : S01_N3 t x (at1 t x s) := by
  have := M.is_w
  simp only [S01_N3, at0, at1, S00, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S01_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 1) : S01_N1 t x (at1 t x s) := by
  have := M.is_w
  have := B.of_object
  simp only [S01_N1, at0, at1, S00, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S01_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 1) (h0 : t.reader) : S01_N2 t x (at1 t x s) := by
  have := M.is_w
  simp only [S01_N2, at0, at1, S00, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S02_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 2) (h0 : t.supplied) : S02_N1 t x (at2 t x s) := by
  have := M.is_w
  have := F.G51
  simp only [S02_N1, at0, at1, at2, S00, S01, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S02_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 2) : ¬ S02_N2 t x (at2 t x s) := by
  have := M.is_w
  have := F.G11
  simp only [S02_N2, at0, at1, at2, S00, S01, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S03_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 3) : S03_N1 t x (at3 t x s) := by
  have := M.is_w
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  simp only [S03_N1, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S03_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 3) (h0 : t.writer) : S03_N2 t x (at3 t x s) := by
  have := M.is_w
  simp only [S03_N2, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S03_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 3) : S03_N3 t x (at3 t x s) := by
  have := M.is_w
  have := F.G27
  simp only [S03_N3, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, K_zone, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem H823_S03_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 3) (h0 : t.balanced) : S03_N4 t x (at3 t x s) := by
  have := M.is_w
  simp only [S03_N4, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S03_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 3) (h0 : t.unsettled) : S03_N5 t x (at3 t x s) := by
  have := M.is_w
  simp only [S03_N5, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S03_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 3) : S03_N6 t x (at3 t x s) := by
  have := M.is_w
  simp only [S03_N6, at0, at1, at2, at3, S00, S01, S02, S01_if1, S01_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S04_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 4) (h0 : t.chosen_near) : S04_N1 t x (at4 t x s) := by
  have := M.is_w
  have := F.G52
  simp only [S04_N1, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S04_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 4) (h0 : t.gap_held) : S04_N2 t x (at4 t x s) := by
  have := M.is_w
  simp only [S04_N2, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S04_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 4) : S04_N3 t x (at4 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.of_d
  have := F.of_depth
  have := F.of_size
  have := F.above_depth
  have := F.above_size
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := H823_size t x M F
  have b_free := H823_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S04_N3, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_grav, K_ring823, K_size, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : (x.d * x.size) ≤ K_grav
  rotate_left
  have := times_pos (show K_grav < (x.d * x.size) by grind) hd
  have := times_pos (show K_grav < (x.d * x.size) by grind) hs
  grind
  by_cases n1 : (x.d * x.size) ≤ ((1 / 1000) * x.depth)
  rotate_left
  have := times_pos (show ((1 / 1000) * x.depth) < (x.d * x.size) by grind) hd
  have := times_pos (show ((1 / 1000) * x.depth) < (x.d * x.size) by grind) hs
  grind
  grind
theorem H823_S04_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 4) (h0 : t.drawn_near) : S04_N5 t x (at4 t x s) := by
  have := M.is_w
  have := F.G28
  simp only [S04_N5, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S04_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 4) : S04_N6 t x (at4 t x s) := by
  have := M.is_w
  simp only [S04_N6, at0, at1, at2, at3, at4, S00, S01, S02, S03, S01_if1, S01_if2, S03_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_alike_hi, K_alike_lo, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S05_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 5) : S05_N1 t x (at5 t x s) := by
  have := M.is_w
  simp only [S05_N1, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S05_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 5) (h0 : t.ends_ready) : S05_N2 t x (at5 t x s) := by
  have := M.is_w
  simp only [S05_N2, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S05_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 5) : S05_N3 t x (at5 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.G03
  have := F.of_depth
  have := F.of_q
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := H823_size t x M F
  have b_free := H823_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S05_N3, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_lines, K_ring823, K_size, bits_body, mix,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : 1 ≤ x.q
  rotate_left
  have := times_pos (show x.q < 1 by grind) hd
  have := times_pos (show x.q < 1 by grind) hs
  grind
  grind
theorem H823_S05_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 5) : S05_N4 t x (at5 t x s) := by
  have := M.is_w
  simp only [S05_N4, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, K_snap, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S05_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 5) : S05_N5 t x (at5 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.of_a
  have := F.of_depth
  have := F.of_size
  have := F.of_thick
  have := F.above_a
  have := F.above_depth
  have := F.above_size
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := H823_size t x M F
  have b_free := H823_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S05_N5, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, K_size, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.thick ≤ (((1 / 10) * x.a) * x.size)
  rotate_left
  have := times_pos (show (((1 / 10) * x.a) * x.size) < x.thick by grind) hd
  have := times_pos (show (((1 / 10) * x.a) * x.size) < x.thick by grind) hs
  grind
  grind
theorem H823_S05_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 5) (h0 : t.filled) : S05_N6 t x (at5 t x s) := by
  have := M.is_w
  simp only [S05_N6, at0, at1, at2, at3, at4, at5, S00, S01, S02, S03, S04, S01_if1, S01_if2, S03_if1, S04_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) : S06_N1 t x (at6 t x s) := by
  have := M.is_w
  have := W.went_S04_if1 (by decide)
  simp only [S06_N1, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, K_run_hi, K_run_lo,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) : S06_N2 t x (at6 t x s) := by
  have := M.is_w
  have := W.went_S05_if1 (by decide)
  simp only [S06_N2, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) : S06_N3 t x (at6 t x s) := by
  have := M.is_w
  simp only [S06_N3, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) : ¬ S06_N5 t x (at6 t x s) := by
  have := M.is_w
  have := F.G29
  simp only [S06_N5, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_first, K_ring823, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) (h0 : t.parts_whole) : S06_N6 t x (at6 t x s) := by
  have := M.is_w
  simp only [S06_N6, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N7 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) : S06_N7 t x (at6 t x s) := by
  have := M.is_w
  simp only [S06_N7, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S06_N8 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 6) (h0 : t.sharing_used) : S06_N8 t x (at6 t x s) := by
  have := M.is_w
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  simp only [S06_N8, at0, at1, at2, at3, at4, at5, at6, S00, S01, S02, S03, S04, S05, S01_if1, S01_if2, S03_if1,
      S04_if1, S05_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge,
      M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S07_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 7) (h0 : t.middle_made) : S07_N1 t x (at7 t x s) := by
  have := M.is_w
  simp only [S07_N1, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823,
      K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S07_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 7) : S07_N2 t x (at7 t x s) := by
  have := M.is_w
  simp only [S07_N2, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823,
      K_ring823, K_room, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S07_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 7) : S07_N3 t x (at7 t x s) := by
  have := M.is_w
  simp only [S07_N3, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823,
      K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S07_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 7) : ¬ S07_N4 t x (at7 t x s) := by
  have := M.is_w
  simp only [S07_N4, at0, at1, at2, at3, at4, at5, at6, at7, S00, S01, S02, S03, S04, S05, S06, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into,
      M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823,
      K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S08_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) : S08_N1 t x (at8 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.G03
  have := F.G04
  have := F.G05
  have := F.G06
  have := F.G07
  have := F.G08
  have := F.G09
  have := F.G10
  have := F.G11
  have := F.G12
  have := F.G16
  have := F.G17
  have := F.G18
  have := F.G19
  have := F.G20
  have := F.G58
  have := F.of_depth
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := H823_size t x M F
  have b_free := H823_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S08_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_centre, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_edge, K_high, K_into, K_kinds_hi,
      K_kinds_lo, K_lane, K_life, K_lines, K_low, K_pair, K_rest, K_ring823, K_ring_hi, K_ring_lo, K_share, K_size,
      K_snap, K_tracks, K_wide, K_win_hi, K_win_lo, bits_body, mix, waist_hi, waist_lo, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have e_beside : x.beside = 1 := by grind
  simp only [e_beside] at *
  apply Classical.byContradiction; intro no
  grind
theorem H823_S08_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) (h0 : t.hole_held) (h1 : t.ring_held) : S08_N2 t x (at8 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.G03
  have := F.G04
  have := F.G05
  have := F.G06
  have := F.G07
  have := F.G08
  have := F.G09
  have := F.G10
  have := F.G11
  have := F.G12
  have := F.G16
  have := F.G17
  have := F.G18
  have := F.G19
  have := F.G20
  have := F.G22
  have := F.G58
  have := F.of_depth
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := H823_size t x M F
  have b_free := H823_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S08_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_centre, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_edge, K_high, K_into, K_kinds_hi,
      K_kinds_lo, K_lane, K_life, K_lines, K_low, K_pair, K_rest, K_ring823, K_ring_hi, K_ring_lo, K_share, K_size,
      K_snap, K_tracks, K_wide, K_win_hi, K_win_lo, bits_body, mix, waist_hi, waist_lo, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have e_beside : x.beside = 1 := by grind
  simp only [e_beside] at *
  apply Classical.byContradiction; intro no
  grind
theorem H823_S08_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) (h0 : t.ring_held) : S08_N3 t x (at8 t x s) := by
  have := M.is_w
  simp only [S08_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S08_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) (h0 : t.hole_held) : S08_N4 t x (at8 t x s) := by
  have := M.is_w
  simp only [S08_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S08_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) (h0 : t.ring_no_matter) : S08_N5 t x (at8 t x s) := by
  have := M.is_w
  simp only [S08_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S08_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) : S08_N6 t x (at8 t x s) := by
  have := M.is_w
  simp only [S08_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S08_N7 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 8) : S08_N7 t x (at8 t x s) := by
  have := M.is_w
  have := F.G11
  have := F.G13
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  have := W.went_S06_if1 (by decide)
  have := W.went_S07_if1 (by decide)
  simp only [S08_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, S00, S01, S02, S03, S04, S05, S06, S07, S01_if1,
      S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S09_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 9) (h0 : t.mouth_held) : S09_N1 t x (at9 t x s) := by
  have := M.is_w
  have := F.G25
  simp only [S09_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, K_stray, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem H823_S09_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 9) (h0 : t.ring_lets_by) : S09_N2 t x (at9 t x s) := by
  have := M.is_w
  simp only [S09_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, K_stop, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem H823_S09_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 9) : S09_N3 t x (at9 t x s) := by
  have := M.is_w
  simp only [S09_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, S00, S01, S02, S03, S04, S05, S06, S07, S08,
      S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S10_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N1 t x (at10 t x s) := by
  have := M.is_w
  have := W.went_S06_if1 (by decide)
  simp only [S10_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S10_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) (h0 : t.hole_held) (h1 : t.ring_held) : S10_N2 t x (at10 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.G03
  have := F.G04
  have := F.G05
  have := F.G06
  have := F.G07
  have := F.G08
  have := F.G09
  have := F.G10
  have := F.G11
  have := F.G12
  have := F.G16
  have := F.G17
  have := F.G18
  have := F.G19
  have := F.G20
  have := F.G22
  have := F.G23
  have := F.G24
  have := F.G32
  have := F.G33
  have := F.G53
  have := F.G54
  have := F.G55
  have := F.G58
  have := F.of_T
  have := F.of_depth
  have := F.of_stay
  have := F.above_T
  have := F.above_depth
  have hd := F.above_depth
  have hs := F.above_size
  have b_size := H823_size t x M F
  have b_free := H823_free t x M F
  have := times_nonneg b_size.2.1 (show (0 : R) ≤ x.free by grind)
  have := times_nonneg b_free.2.1 (show (0 : R) ≤ x.size by grind)
  simp only [S10_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_centre, K_core_hi, K_core_lo, K_cross, K_d823, K_d_hi, K_d_lo, K_edge, K_high, K_into,
      K_kinds_hi, K_kinds_lo, K_lane, K_life, K_lines, K_loose, K_low, K_pair, K_rest, K_ring823, K_ring_hi,
      K_ring_lo, K_share, K_size, K_snap, K_tracks, K_wide, K_win_hi, K_win_lo, bits_body, mix, waist_hi, waist_lo,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have e_beside : x.beside = 1 := by grind
  have e_feed : x.feed = 0 := by grind
  have e_glow : x.glow = 0 := by grind
  simp only [e_beside, e_feed, e_glow] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.T ≤ x.stay
  rotate_left
  have := times_pos (show x.stay < x.T by grind) hd
  have := times_pos (show x.stay < x.T by grind) hs
  grind
  grind
theorem H823_S10_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N3 t x (at10 t x s) := by
  have := F.G04
  have := F.G05
  have := F.G06
  have := F.G07
  have := F.G11
  have := F.G12
  have := F.G32
  have := F.G33
  have := F.G58
  have := F.of_T
  have := F.of_beside
  have := F.of_depth
  have := F.of_life
  have := F.above_T
  have := F.above_depth
  have p_T : 0 ≤ x.T := by grind [F.above_T, F.of_T]
  have r_q := H823_q t x M F
  have r_tracks : 1283620 ≤ x.tracks ∧ x.tracks ≤ 30980900000000 := by
    have := F.G04
    have := F.G05
    simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
        M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_kinds_hi, K_kinds_lo, K_ring823,
        K_tracks, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
        not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
        true_implies] at *
    grind
  have := times_nonneg r_tracks.1 p_T
  have := times_nonneg r_tracks.2 p_T
  simp only [S10_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, K_d823, K_edge, K_kinds_hi, K_kinds_lo, K_lane, K_life, K_ring823, K_tracks,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at *
  have e_beside : x.beside = 1 := by grind
  simp only [e_beside] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.T ≤ x.life
  rotate_left
  grind
  grind
theorem H823_S10_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N4 t x (at10 t x s) := by
  have := F.G04
  have := F.G05
  have := F.G06
  have := F.G07
  have := F.G11
  have := F.G12
  have := F.G32
  have := F.G33
  have := F.G58
  have := F.of_depth
  have := F.of_drift
  have := F.of_w
  have := F.above_depth
  have := W.went_S05_if1 (by decide)
  have p_T : 0 ≤ x.T := by grind [F.above_T, F.of_T]
  have r_q := H823_q t x M F
  have r_tracks : 1283620 ≤ x.tracks ∧ x.tracks ≤ 30980900000000 := by
    have := F.G04
    have := F.G05
    simp only [M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
        M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_kinds_hi, K_kinds_lo, K_ring823,
        K_tracks, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
        not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
        true_implies] at *
    grind
  have := times_nonneg r_tracks.1 p_T
  have := times_nonneg r_tracks.2 p_T
  simp only [S10_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, K_d823, K_edge, K_kinds_hi, K_kinds_lo, K_lane, K_life, K_ring823, K_steady,
      K_tracks, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false,
      not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at *
  have e_beside : x.beside = 1 := by grind
  simp only [e_beside] at *
  apply Classical.byContradiction; intro no
  by_cases n0 : x.drift ≤ K_steady
  rotate_left
  have := times_pos (show K_steady < x.drift by grind) (show 0 < x.life by grind)
  grind
  grind
theorem H823_S10_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N6 t x (at10 t x s) := by
  have := M.is_w
  simp only [S10_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S10_N7 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N7 t x (at10 t x s) := by
  have := M.is_w
  simp only [S10_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S10_N8 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N8 t x (at10 t x s) := by
  have := M.is_w
  simp only [S10_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S10_N9 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N9 t x (at10 t x s) := by
  have := M.is_w
  have := F.G11
  have := F.G38
  have := F.G43
  simp only [S10_N9, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_charge, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S10_N10 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 10) : S10_N10 t x (at10 t x s) := by
  have := M.is_w
  have := F.G54
  have := F.G55
  simp only [S10_N10, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, S00, S01, S02, S03, S04, S05, S06, S07,
      S08, S09, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_d823, K_edge, K_lane, K_life, K_ring823, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N1 t x (at11 t x s) := by
  have := M.is_w
  simp only [S11_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_instant, K_ring823, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N2 t x (at11 t x s) := by
  have := M.is_w
  simp only [S11_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N3 t x (at11 t x s) := by
  have := M.is_w
  have := F.G36
  simp only [S11_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N4 t x (at11 t x s) := by
  have := M.is_w
  have := F.G34
  simp only [S11_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_owed, K_ring823, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N5 t x (at11 t x s) := by
  have := M.is_w
  have := F.G35
  simp only [S11_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_owed, K_own, K_ring823, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N6 t x (at11 t x s) := by
  have := M.is_w
  simp only [S11_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N7 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) (h0 : t.waist_is_middle) : S11_N7 t x (at11 t x s) := by
  have := M.is_w
  simp only [S11_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S11_N8 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 11) : S11_N8 t x (at11 t x s) := by
  have := M.is_w
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S04_if1 (by decide)
  have := W.went_S05_if1 (by decide)
  have := W.went_S06_if1 (by decide)
  have := W.went_S09_if1 (by decide)
  simp only [S11_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, S00, S01, S02, S03, S04, S05, S06,
      S07, S08, S09, S10, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, M.is_bits, M.is_m,
      M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at,
      M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N1 t x (at12 t x s) := by
  have := M.is_w
  simp only [S12_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, K_white, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N2 t x (at12 t x s) := by
  have := M.is_w
  have := F.G11
  have := F.G38
  simp only [S12_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_charge, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N3 t x (at12 t x s) := by
  have := M.is_w
  have := F.G41
  simp only [S12_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N4 t x (at12 t x s) := by
  have := M.is_w
  have := F.G36
  simp only [S12_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N5 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N5 t x (at12 t x s) := by
  have := M.is_w
  simp only [S12_N5, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_oneway, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N6 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N6 t x (at12 t x s) := by
  have := M.is_w
  have := F.G56
  simp only [S12_N6, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_rest_lo, K_ring823, K_swept, bits_body,
      true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N7 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N7 t x (at12 t x s) := by
  have := M.is_w
  simp only [S12_N7, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S12_N8 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 12) : S12_N8 t x (at12 t x s) := by
  have := M.is_w
  simp only [S12_N8, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, S00, S01, S02, S03, S04,
      S05, S06, S07, S08, S09, S10, S11, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1,
      S11_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a,
      M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_borne, K_d823, K_ring823, bits_body, true_and,
      and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true,
      true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S13_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 13) : S13_N1 t x (at13 t x s) := by
  have := M.is_w
  have := F.G57
  simp only [S13_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S13_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 13) (h0 : t.let_go) (h1 : t.shut_on_hole) : S13_N2 t x (at13 t x s) := by
  have := M.is_w
  have := F.G11
  have := F.G47
  simp only [S13_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S13_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 13) : ¬ S13_N3 t x (at13 t x s) := by
  have := M.is_w
  have := F.G11
  have := F.G57
  simp only [S13_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S13_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 13) (h0 : t.hole_ended) : S13_N4 t x (at13 t x s) := by
  have := M.is_w
  simp only [S13_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, S00, S01, S02, S03,
      S04, S05, S06, S07, S08, S09, S10, S11, S12, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1, S07_if1,
      S09_if1, S11_if1, S12_if1, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round,
      M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823,
      bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false,
      not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S14_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 14) : S14_N1 t x (at14 t x s) := by
  have := M.is_w
  have := W.went_S13_if1 (by decide)
  have := W.went_S13_if2 (by decide)
  simp only [S14_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_cross, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S14_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 14) : ¬ S14_N2 t x (at14 t x s) := by
  have := M.is_w
  have := F.G11
  have := F.G13
  have := F.G57
  have := W.went_S07_if1 (by decide)
  have := W.went_S13_if1 (by decide)
  have := W.went_S13_if2 (by decide)
  simp only [S14_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_cross, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true, false_or,
      or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true, if_false,
      true_implies] at * <;> grind
theorem H823_S14_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 14) : S14_N3 t x (at14 t x s) := by
  have := M.is_w
  have := F.G01
  have := F.G03
  have := W.went_S05_if1 (by decide)
  simp only [S14_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_cross, K_d823, K_lines, K_ring823, K_size, bits_body, mix, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S14_N4 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 14) : S14_N4 t x (at14 t x s) := by
  have := M.is_w
  have := F.G06
  have := F.G11
  have := F.G33
  have := F.G44
  simp only [S14_N4, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, S00, S01, S02,
      S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1, S06_if1,
      S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first,
      M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave,
      K_cross, K_d823, K_lane, K_out_hi, K_out_lo, K_ring823, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S15_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 15) : S15_N1 t x (at15 t x s) := by
  have := M.is_w
  have := F.G57
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S09_if1 (by decide)
  simp only [S15_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem H823_S15_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 15) (h0 : t.caught) : S15_N2 t x (at15 t x s) := by
  have := M.is_w
  simp only [S15_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or, or_true,
      false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false, if_true,
      if_false, true_implies] at * <;> grind
theorem H823_S15_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 15) (h0 : t.passes_by) : S15_N3 t x (at15 t x s) := by
  have := M.is_w
  have := F.G50
  simp only [S15_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, S00, S01,
      S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S01_if1, S01_if2, S03_if1, S04_if1, S05_if1,
      S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, M.is_bits, M.is_m, M.is_same, M.is_gather,
      M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e, M.is_flip,
      M.is_leave, K_cross, K_d823, K_dose, K_ring823, bits_body, true_and, and_true, false_and, and_false, true_or,
      or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff, iff_false,
      if_true, if_false, true_implies] at * <;> grind
theorem H823_S16_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 16) (h0 : t.brought) : S16_N1 t x (at16 t x s) := by
  have := M.is_w
  have := F.G49
  simp only [S16_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16, S00,
      S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S01_if1, S01_if2, S03_if1, S04_if1,
      S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, K_d823, K_ring823, K_stock, bits_body, true_and, and_true, false_and,
      and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true,
      false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S16_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 16) (h0 : t.one_start) : S16_N2 t x (at16 t x s) := by
  have := M.is_w
  simp only [S16_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16, S00,
      S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S01_if1, S01_if2, S03_if1, S04_if1,
      S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, M.is_bits, M.is_m, M.is_same,
      M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b, M.is_d, M.is_ring_at, M.is_e,
      M.is_flip, M.is_leave, K_cross, K_d823, K_ring823, bits_body, true_and, and_true, false_and, and_false,
      true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff, iff_true, false_iff,
      iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S17_N1 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 17) : S17_N1 t x (at17 t x s) := by
  have := M.is_w
  have := F.G57
  have := W.went_S01_if1 (by decide)
  have := W.went_S01_if2 (by decide)
  have := W.went_S03_if1 (by decide)
  have := W.went_S09_if1 (by decide)
  have := W.went_S15_if1 (by decide)
  have := W.went_S16_if1 (by decide)
  simp only [S17_N1, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S17_N2 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 17) : S17_N2 t x (at17 t x s) := by
  have := M.is_w
  have := W.went_S13_if1 (by decide)
  have := W.went_S13_if2 (by decide)
  simp only [S17_N2, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind
theorem H823_S17_N3 (t : Things) (x : Amounts R) (s : State R) (M : H823 x) (F : Facts t x) (B : Begin s)
    (W : H823_gone t x s 17) : S17_N3 t x (at17 t x s) := by
  have := M.is_w
  simp only [S17_N3, at0, at1, at2, at3, at4, at5, at6, at7, at8, at9, at10, at11, at12, at13, at14, at15, at16,
      at17, S00, S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14, S15, S16, S01_if1, S01_if2,
      S03_if1, S04_if1, S05_if1, S06_if1, S07_if1, S09_if1, S11_if1, S12_if1, S13_if1, S13_if2, S15_if1, S16_if1,
      M.is_bits, M.is_m, M.is_same, M.is_gather, M.is_e_first, M.is_into, M.is_round, M.is_charge, M.is_a, M.is_b,
      M.is_d, M.is_ring_at, M.is_e, M.is_flip, M.is_leave, K_cross, K_d823, K_ring823, bits_body, true_and, and_true,
      false_and, and_false, true_or, or_true, false_or, or_false, not_true_eq_false, not_false_eq_true, true_iff,
      iff_true, false_iff, iff_false, if_true, if_false, true_implies] at * <;> grind

#print axioms M830_START_to_END
#print axioms M830_every_joint
end WarpChain
