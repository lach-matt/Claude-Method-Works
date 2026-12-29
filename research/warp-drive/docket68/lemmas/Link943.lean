/-  Link943: one law, two faces (items 943, 945).  "n's sky weighs on ours" and "the README's weight can go to n".
    Lean 4 core only, no axioms added.
    G: gravities of full reach.  c g p: how hard one unit of weight at place p draws by gravity g, seen from afar.
    s p: the weight at p.  Premises, put in by hand and named where used:
    (K) a step leaves the far pull of every gravity as it is;  (E) E is not nought and only E moves;
    (O) each place has one gravity only (used for one way round and nowhere else). -/
namespace Link943

inductive Place | ours | theirs deriving DecidableEq
open Place

variable {G : Type}

/-- far pull of gravity g: both places summed -/
def far (c : G → Place → Int) (g : G) (s : Place → Int) : Int := c g ours * s ours + c g theirs * s theirs

/-- the move: E less with us, E more at n -/
def go (E : Int) (s : Place → Int) : Place → Int
  | ours => s ours - E
  | theirs => s theirs + E

/-- (K) for a move: every gravity's far pull stays -/
def Allowed (c : G → Place → Int) (E : Int) : Prop := ∀ g s, far c g (go E s) = far c g s

/-- what unit weights at p and q do to each other from afar: all gravities summed (each draws, none pushes) -/
def weigh (c : G → Place → Int) (gs : List G) (p q : Place) : Int := gs.foldr (fun g t => c g p * c g q + t) 0

theorem far_change (c : G → Place → Int) (E : Int) (g : G) (s : Place → Int) :
    far c g (go E s) - far c g s = E * (c g theirs - c g ours) := by
  simp only [far, go, Int.mul_sub, Int.mul_add]
  rw [Int.mul_comm E (c g theirs), Int.mul_comm E (c g ours)]
  omega

/-- **the one equation**: E can go over just if every gravity draws alike on both -/
theorem allowed_iff_alike (c : G → Place → Int) {E : Int} (hE : E ≠ 0) :
    Allowed c E ↔ ∀ g, c g theirs = c g ours := by
  constructor
  · intro h g
    have k := far_change c E g (fun _ => 0)
    rw [h g (fun _ => 0), Int.sub_self] at k
    have := (Int.mul_eq_zero.mp k.symm).resolve_left hE
    omega
  · intro h g s
    have k := far_change c E g s
    rw [h g, Int.sub_self, Int.mul_zero] at k
    omega

theorem square_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

theorem square_pos {x : Int} (h : x ≠ 0) : 0 < x * x := by
  have h1 := square_nonneg x
  have h2 : x * x ≠ 0 := fun k => (Int.mul_eq_zero.mp k).elim h h
  omega

theorem weigh_self_nonneg (c : G → Place → Int) (gs : List G) (p : Place) : 0 ≤ weigh c gs p p := by
  induction gs with
  | nil => simp [weigh]
  | cons g t ih =>
    have := square_nonneg (c g p)
    simp only [weigh, List.foldr] at ih ⊢
    omega

theorem weigh_self_pos (c : G → Place → Int) (gs : List G) (p : Place) (g : G) (hg : g ∈ gs) (h : c g p ≠ 0) :
    0 < weigh c gs p p := by
  induction gs with
  | nil => cases hg
  | cons a t ih =>
    have ht := weigh_self_nonneg c t p
    have ha := square_nonneg (c a p)
    cases hg with
    | head =>
      have := square_pos h
      simp only [weigh, List.foldr] at ht ⊢
      omega
    | tail _ hm =>
      have := ih hm
      simp only [weigh, List.foldr] at this ⊢
      omega

/-- alike in every gravity: a unit at n weighs on us just what a unit of our own does -/
theorem alike_weighs_as_ours (c : G → Place → Int) (gs : List G) (h : ∀ g, c g theirs = c g ours) :
    weigh c gs ours theirs = weigh c gs ours ours := by
  simp only [weigh, h]

/-- **face one gives face two**: if E can go over, n's sky weighs on ours, unit for unit as our own matter does.
    Asked: that our matter weighs at all. (O) is not used. -/
theorem goes_then_weighs (c : G → Place → Int) (gs : List G) {E : Int} (hE : E ≠ 0) (g : G) (hg : g ∈ gs)
    (hw : c g ours ≠ 0) (h : Allowed c E) :
    weigh c gs ours theirs = weigh c gs ours ours ∧ 0 < weigh c gs ours theirs := by
  have k := alike_weighs_as_ours c gs ((allowed_iff_alike c hE).mp h)
  exact ⟨k, k ▸ weigh_self_pos c gs ours g hg hw⟩

/-- both ways alike: what theirs does to ours, ours does to theirs (945) -/
theorem weigh_symm (c : G → Place → Int) (gs : List G) (p q : Place) : weigh c gs p q = weigh c gs q p := by
  simp only [weigh, Int.mul_comm]

/-! ### the way back needs (O): one gravity a place, all of one strength k -/

def one (k : Int) [DecidableEq G] (own : Place → G) : G → Place → Int := fun g p => if g = own p then k else 0

theorem apart_no_weight [DecidableEq G] (k : Int) (own : Place → G) (gs : List G) (h : own ours ≠ own theirs) :
    weigh (one k own) gs ours theirs = 0 := by
  induction gs with
  | nil => simp [weigh]
  | cons g t ih =>
    simp only [weigh, List.foldr] at ih ⊢
    rw [ih]
    by_cases h1 : g = own ours
    · have h2 : g ≠ own theirs := fun e => h (h1.symm.trans e)
      simp [one, h2]
    · simp [one, h1]

/-- **face two gives face one, on (O)**: if n's sky weighs on ours at all, E can go over -/
theorem weighs_then_goes [DecidableEq G] (k : Int) (own : Place → G) (gs : List G) {E : Int} (hE : E ≠ 0)
    (h : weigh (one k own) gs ours theirs ≠ 0) : Allowed (one k own) E := by
  rw [allowed_iff_alike _ hE]
  intro g
  by_cases e : own ours = own theirs
  · simp [one, e]
  · exact absurd (apart_no_weight k own gs e) h

/-- **one law, two faces** -/
theorem two_faces [DecidableEq G] {k : Int} (hk : k ≠ 0) (own : Place → G) (gs : List G) (hg : own ours ∈ gs) {E : Int}
    (hE : E ≠ 0) : Allowed (one k own) E ↔ weigh (one k own) gs ours theirs ≠ 0 := by
  constructor
  · intro h
    have := (goes_then_weighs (one k own) gs hE (own ours) hg (by simp [one, hk]) h).2
    omega
  · exact weighs_then_goes k own gs hE

/-- without (O) the way back fails: n draws on ours and has one more of its own -/
theorem private_gravity_breaks_it : ∃ c : Bool → Place → Int,
    weigh c [true, false] ours theirs ≠ 0 ∧ ¬ Allowed c 1 := by
  refine ⟨fun g p => match g, p with | true, _ => 1 | false, ours => 0 | false, theirs => 1, by decide, ?_⟩
  rw [allowed_iff_alike _ (by decide)]
  intro h
  exact absurd (h false) (by decide)

/-- a trade of equals keeps every far pull, whatever the gravities: the one way past, shut only by "nothing comes
back" -/
theorem trade_passes (c : G → Place → Int) (E : Int) (g : G) (s : Place → Int) :
    far c g (go (-E) (go E s)) = far c g s := by
  have a := far_change c (-E) g (go E s)
  have b := far_change c E g s
  rw [Int.neg_mul] at a
  omega

/-! ### the third face: "here" and "at n" look alike from afar just if E can go -/

theorem alike_from_afar_iff (c : G → Place → Int) {E : Int} (hE : E ≠ 0) (s : Place → Int) :
    (∀ g, far c g (go E s) = far c g s) ↔ ∀ g, c g theirs = c g ours := by
  constructor
  · intro h g
    have k := far_change c E g s
    rw [h g, Int.sub_self] at k
    have := (Int.mul_eq_zero.mp k.symm).resolve_left hE
    omega
  · intro h g
    have k := far_change c E g s
    rw [h g, Int.sub_self, Int.mul_zero] at k
    omega

/-! ### whatever our energy can ever get to, by any number of hands -/

/-- T: any things at all.  d g x: how hard gravity g draws x.  A hand-over of f from x to y keeps the far pull. -/
inductive Reached {T : Type} (hand : T → T → Prop) (a : T) : T → Prop
  | self : Reached hand a a
  | next {x y} : Reached hand a x → hand x y → Reached hand a y

theorem reached_weighs {T : Type} (d : G → T → Int) (f : T → T → Int) (hand : T → T → Prop)
    (hf : ∀ x y, hand x y → f x y ≠ 0)
    (keep : ∀ g x y, hand x y → d g x * (- f x y) + d g y * f x y = 0)
    {a b : T} (h : Reached hand a b) : ∀ g, d g b = d g a := by
  induction h with
  | self => intro _; rfl
  | next _ hxy ih =>
    rename_i x y _
    intro g
    have k := keep g x y hxy
    have k2 : (d g y - d g x) * f x y = 0 := by
      rw [Int.sub_mul]
      rw [Int.mul_neg] at k
      omega
    have := (Int.mul_eq_zero.mp k2).resolve_right (hf x y hxy)
    rw [← ih g]
    omega

/-! ### sums can't be taken apart: weight names nobody -/

/-- one sky of a + b, or two of a and b: the same pull; and a turned sign counts the same, for weight is no charge -/
theorem split_unseen (k a b : Int) : k * (a + b) = k * a + k * b := Int.mul_add k a b

end Link943
