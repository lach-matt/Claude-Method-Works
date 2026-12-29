/-  HowMuch943: how much, when and by whose measure n's sky weighs on ours (item 943).  Lean 4 core only, no axioms
added.
    Weights are whole numbers here; a reading is a fraction (top, bottom).  Put in by hand, as in CheckNear938: a step
    of the law leaves the skies standing; a README needs its sky.  New: how much a sky weighs may change from step to
    step. -/
namespace HowMuch943

/-! ### 1. two readings of one pair of weights -/

/-- same fraction -/
def same (a b : Int × Int) : Prop := a.1 * b.2 = b.1 * a.2

/-- t: theirs, u: ours, by marks both have; s: what turns those marks into theirs.  Theirs over ours, read here, and
    ours over theirs, read there, are each other turned over, whatever s is -/
theorem readings_turn_over (t u s : Int) : same (u * s, t * s) (u, t) := by
  show u * s * t = u * (t * s)
  rw [Int.mul_assoc, Int.mul_comm s t]

/-! ### 2. what depth does: a clock factor a (own depth), a grain of light with count k, a grain of rest weight m -/

/-- light's own reading is k over a; by our marks it is that times a: k again, at any depth -/
theorem light_blind_to_depth (k a b : Int) : same (k * a, a) (k * b, b) := by
  show k * a * b = k * b * a
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_comm a b]

/-- matter weighs m a: the deeper (smaller a), the less -/
theorem matter_lighter_down {m a b : Int} (hm : 0 < m) (h : a < b) : m * a < m * b :=
  Int.mul_lt_mul_of_pos_left h hm

/-- so a sky that is over the most at one depth is over it at every depth: light's count k, not the depth, decides -/
theorem born_warm_stays_warm (most k a : Int) (h : most < k) (ha : 0 < a) : most * a < k * a :=
  Int.mul_lt_mul_of_pos_right h ha

/-! ### 3. a floor between two tops: slope^2 = (a/l)^2 + pace^2, times whole numbers -/

/-- a sky that grows: the depth factor's slope is never nought, so there is no floor, and no second top beyond it -/
theorem no_floor_if_it_grows (a p : Int) (hp : p ≠ 0) : a * a + p * p ≠ 0 := by
  have h1 : 0 ≤ a * a := by
    rcases Int.le_total 0 a with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have h2 : 0 < p * p := by
    rcases Int.lt_or_gt_of_ne hp with h | h
    · exact Int.mul_pos_of_neg_of_neg h h
    · exact Int.mul_pos h h
  omega

/-- a sky that falls back has one, where a = p -/
theorem floor_if_it_falls_back (p : Int) (hp : 0 < p) : ∃ a : Int, 0 < a ∧ a * a - p * p = 0 := ⟨p, hp, by omega⟩

/-! ### 4. a push doesn't thin -/

/-- a push that takes off a weight at two moments has met the same weight twice: so it hides nothing that thins -/
theorem push_hides_only_push (w1 w2 push : Int) (h1 : w1 + push = 0) (h2 : w2 + push = 0) : w1 = w2 := by omega

/-! ### 5. the superposition: every branch in which a README arrives has their sky in it, with its whole weight -/

inductive Side | ours | theirs deriving DecidableEq

structure Arr where
  a : Bool
  b : Bool
  at_ : Side
  w : Nat          -- what their sky weighs on us in this arrangement, if it stands

def fits (x : Arr) : Prop :=
  (x.at_ = Side.ours → x.a = true) ∧ (x.at_ = Side.theirs → x.b = true) ∧ (x.b = true → 0 < x.w)

structure Step (x y : Arr) : Prop where
  fx : fits x
  fy : fits y
  ka : x.a = y.a
  kb : x.b = y.b   -- the skies stay; w may change

inductive Leads : Arr → Arr → Prop
  | refl (x) : Leads x x
  | step {x y z} : Leads x y → Step y z → Leads x z

def weighs (x : Arr) : Nat := if x.b then x.w else 0

theorem kept {x y : Arr} (h : Leads x y) : x.b = y.b := by
  induction h with
  | refl => rfl
  | step _ s ih => exact ih.trans s.kb

/-- a README that has arrived: their sky weighs then, and weighed all along, though not the same -/
theorem arrives_then_weighs {x y : Arr} (h : Leads x y) (fx : fits x) (fy : fits y) (hy : y.at_ = Side.theirs) :
    0 < weighs x ∧ 0 < weighs y := by
  have b := fy.2.1 hy
  have c := (kept h).trans b
  exact ⟨by simp [weighs, c, fx.2.2 c], by simp [weighs, b, fy.2.2 b]⟩

/-- in a sum over many branches: wherever one ends at n, that branch weighs; where their sky isn't, none ends at n -/
theorem each_branch (bs : List (Arr × Arr)) (h : ∀ p ∈ bs, Leads p.1 p.2 ∧ fits p.1 ∧ fits p.2) :
    ∀ p ∈ bs, (p.2.at_ = Side.theirs → 0 < weighs p.1) ∧ (p.1.b = false → p.2.at_ = Side.ours) := by
  intro p hp
  obtain ⟨l, f, g⟩ := h p hp
  refine ⟨fun e => (arrives_then_weighs l f g e).1, fun e => ?_⟩
  cases hs : p.2.at_ with
  | ours => rfl
  | theirs =>
    have b := g.2.1 hs
    rw [← kept l, e] at b
    exact absurd b (by decide)

/-- and the proof puts no size on it: any weight over nought, now this and then that, will do -/
theorem any_weight_will_do (v w : Nat) (hv : 0 < v) (hw : 0 < w) :
    ∃ x y : Arr, Leads x y ∧ x.at_ = Side.ours ∧ y.at_ = Side.theirs ∧ weighs x = v ∧ weighs y = w := by
  refine ⟨⟨true, true, .ours, v⟩, ⟨true, true, .theirs, w⟩, .step (.refl _) ?_, rfl, rfl, rfl, rfl⟩
  exact ⟨⟨fun _ => rfl, fun _ => rfl, fun _ => hv⟩, ⟨fun _ => rfl, fun _ => rfl, fun _ => hw⟩, rfl, rfl⟩

end HowMuch943
