/-  CheckNear938: what STATE-938's proof says when there is no gap; one plane, one light (items 938, 940).
    Lean 4 core only, no axioms added.  An arrangement: does our sky stand in it, does theirs, where is the README,
    how wide
    is the gap between the planes (0: one plane carries both).  Premises, put in by hand as in State938: a step of the
    law
    leaves the skies standing; a README needs its sky. -/
namespace CheckNear938

inductive Side | ours | theirs deriving DecidableEq

structure Arr where
  a : Bool
  b : Bool
  at_ : Side
  gap : Nat

def fits (x : Arr) : Prop := (x.at_ = Side.ours → x.a = true) ∧ (x.at_ = Side.theirs → x.b = true)

structure Step (x y : Arr) : Prop where
  fx : fits x
  fy : fits y
  ka : x.a = y.a
  kb : x.b = y.b

inductive Leads : Arr → Arr → Prop
  | refl (x) : Leads x x
  | step {x y z} : Leads x y → Step y z → Leads x z

theorem skies_kept {x y : Arr} (h : Leads x y) : x.a = y.a ∧ x.b = y.b := by
  induction h with
  | refl => exact ⟨rfl, rfl⟩
  | step _ s ih => exact ⟨ih.1.trans s.ka, ih.2.trans s.kb⟩

/-- a trip needs both skies at both its ends, whatever the gap -/
theorem trip_needs_both_skies {x y : Arr} (h : Leads x y) (fx : fits x) (fy : fits y) (hx : x.at_ = Side.ours)
    (hy : y.at_ = Side.theirs) : (x.a = true ∧ x.b = true) ∧ (y.a = true ∧ y.b = true) := by
  have k := skies_kept h
  have p := fx.1 hx
  have q := fy.2 hy
  exact ⟨⟨p, k.2.trans q⟩, ⟨k.1.symm.trans p, q⟩⟩

/-- the push of the bulk between two planes, and with it the bill for the dark energy: asks both, and a gap -/
def push (v : Int) (x : Arr) : Int := if x.a && x.b && x.gap != 0 then v else 0

/-- what their sky weighs on ours in one gravity: asks both, and no gap -/
def weight (w : Int) (x : Arr) : Int := if x.a && x.b then w else 0

/-- no gap: no push, no bill -/
theorem no_gap_no_push (v : Int) (x : Arr) (h : x.gap = 0) : push v x = 0 := by simp [push, h]

/-- **the weight is there at both ends of every trip, gap or none** -/
theorem trip_weighs {w : Int} (hw : w ≠ 0) {x y : Arr} (h : Leads x y) (fx : fits x) (fy : fits y)
    (hx : x.at_ = Side.ours) (hy : y.at_ = Side.theirs) : weight w x ≠ 0 ∧ weight w y ≠ 0 := by
  have t := trip_needs_both_skies h fx fy hx hy
  constructor
  · simp [weight, t.1.1, t.1.2, hw]
  · simp [weight, t.2.1, t.2.2, hw]

/-- a trip with no gap: it can go, nothing pushes, their sky weighs -/
theorem no_gap_trip (v w : Int) (hw : w ≠ 0) : ∃ x y : Arr, Leads x y ∧ x.at_ = Side.ours ∧ y.at_ = Side.theirs ∧
    push v x = 0 ∧ push v y = 0 ∧ weight w x ≠ 0 :=
  ⟨⟨true, true, .ours, 0⟩, ⟨true, true, .theirs, 0⟩,
   .step (.refl _) ⟨⟨fun _ => rfl, fun _ => rfl⟩, ⟨fun _ => rfl, fun _ => rfl⟩, rfl, rfl⟩, rfl, rfl,
   no_gap_no_push v _ rfl, no_gap_no_push v _ rfl, by simp [weight, hw]⟩

/-! ### one plane, one light.  a: a wave of light over the depth, spot by spot; c: light's strength between spot and
spot -/

/-- where the strength is nowhere nought, a wave that costs nothing is alike all through: there is one light -/
theorem one_light (c a : Nat → Int) (hc : ∀ i, c i ≠ 0) (free : ∀ i, c i * (a (i + 1) - a i) = 0) : ∀ n, a n = a 0 := by
  intro n
  induction n with
  | zero => rfl
  | succ k ih =>
    have h := (Int.mul_eq_zero.mp (free k)).resolve_left (hc k)
    omega

/-- where it is nought at one spot, a second one costs nothing either -/
theorem two_lights (c : Nat → Int) (k : Nat) (hk : c k = 0) :
    ∃ a : Nat → Int, (∀ i, c i * (a (i + 1) - a i) = 0) ∧ a (k + 1) ≠ a 0 := by
  refine ⟨fun i => if i ≤ k then 0 else 1, ?_, ?_⟩
  · intro i
    by_cases h1 : i = k
    · subst h1; simp [hk]
    · by_cases h2 : i ≤ k
      · have h3 : i + 1 ≤ k := by omega
        simp [h2, h3]
      · have h3 : ¬ i + 1 ≤ k := by omega
        simp [h2, h3]
  · have h3 : ¬ k + 1 ≤ k := by omega
    simp

/-- one light: what goes in at a ring and out at the same ring is no line -/
theorem one_light_no_line (p : Int) : p + -p = 0 := by omega

/-- two sets of leaks on one plane, the one turned: nothing swings -/
theorem turned_sets_cancel (s z : Int) : s * z + -s * z = 0 := by rw [Int.neg_mul]; omega

/-- a pull that doesn't fade (m = 0) and any push that does: steady (MATCH's rule, stiffness M * push - m * pull) -/
theorem flat_pull_steady (M push pull : Int) (hM : 0 < M) (hp : 0 < push) : 0 < M * push - 0 * pull := by
  have := Int.mul_pos hM hp; omega

end CheckNear938
