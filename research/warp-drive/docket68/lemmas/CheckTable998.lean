/- CHECK-TABLE-998: what the page's `encode` takes for granted, and what its table can't tell. Core Lean only. -/

inductive Led {X : Type} (step : X → X → Prop) : X → X → Prop
  | rest (x) : Led step x x
  | go {x y z} : Led step x y → step y z → Led step x z
  | back {x y z} : Led step x y → step z y → Led step x z

/-- The page's `Table` has a field `keeps`: no step changes the side of a wall. It is no hidden premise. Take any walls
    (any whole-number functions at all) and any moves, and let only those moves count that keep every side. -/
theorem keeps_is_free {X : Type} (walls : List (X → Int)) (move : X → X → Prop) :
    ∀ a b, (move a b ∧ ∀ w ∈ walls, (w a).sign = (w b).sign) → ∀ w ∈ walls, (w a).sign = (w b).sign :=
  fun _ _ h => h.2

/-- And then what can be led into each other lies on one side of each wall, nought being a side of its own. -/
theorem one_side {X : Type} (walls : List (X → Int)) (move : X → X → Prop) {a b : X}
    (h : Led (fun a b => move a b ∧ ∀ w ∈ walls, (w a).sign = (w b).sign) a b) :
    ∀ w ∈ walls, (w a).sign = (w b).sign := by
  intro w m
  induction h with
  | rest => rfl
  | go _ s ih => exact ih.trans (s.2 w m)
  | back _ s ih => exact ih.trans (s.2 w m).symm

/-- What is left to be said: the page's drawings are whole numbers, a body's places aren't. The bridge is this: if near
    every thing that lies on no wall there is a whole-number drawing of it (`play`), the code names the thing as well. -/
theorem bridge {Real Draw : Type} (same : Draw → Draw → Prop) (of : Draw → Real → Prop) (c : Draw → Nat)
    (code : ∀ a b, c a = c b ↔ same a b) (play : ∀ x, ∃ d, of d x) (one : ∀ x a b, of a x → of b x → same a b) :
    ∃ name : Real → Nat, ∀ x d, of d x → name x = c d :=
  ⟨fun x => c (Classical.choose (play x)), fun x _ h => (code _ _).2 (one x _ _ (Classical.choose_spec (play x)) h)⟩

/-- A program that looks only at some words of a drawing gives two things with the same words one string, so it is not
    the code as soon as there are two such things. -/
theorem words_are_less {D W : Type} (words : D → W) (same : D → D → Prop) (prog : W → Nat) (a b : D)
    (w : words a = words b) (u : ¬ same a b) : ¬ ∀ x y, prog (words x) = prog (words y) ↔ same x y :=
  fun h => u ((h a b).1 (by rw [w]))

/-! Line t2 tells the side at a flat join by e·e (p·q) − (e·p)(e·q), line t3 left or right by the volume of e, p, q. -/

abbrev P := Int × Int × Int
def dot (u v : P) : Int := u.1 * v.1 + u.2.1 * v.2.1 + u.2.2 * v.2.2
def vol (u v w : P) : Int :=
  u.1 * (v.2.1 * w.2.2 - v.2.2 * w.2.1) + u.2.1 * (v.2.2 * w.1 - v.1 * w.2.2) + u.2.2 * (v.1 * w.2.1 - v.2.1 * w.1)
def glass (u : P) : P := (u.1, u.2.1, -u.2.2)
def side (e p q : P) : Int := dot e e * dot p q - dot e p * dot e q

/-- The side is blind to the mirror: where a flat join is told by nothing else, left and right have one string. -/
theorem side_is_blind (e p q : P) : side (glass e) (glass p) (glass q) = side e p q := by
  simp only [side, dot, glass, Int.neg_mul, Int.mul_neg, Int.neg_neg]

/-- The volume isn't: with line t3's sign added the two are told apart wherever it isn't nought. -/
theorem volume_sees (e p q : P) (h : vol e p q ≠ 0) :
    (vol (glass e) (glass p) (glass q)).sign ≠ (vol e p q).sign := by
  have m : vol (glass e) (glass p) (glass q) = -vol e p q := by
    simp only [vol, glass, Int.neg_mul, Int.mul_neg, Int.sub_eq_add_neg, Int.mul_add, Int.neg_neg]
    omega
  rw [m, Int.sign_neg]
  intro k
  have z : (vol e p q).sign ≠ 0 := fun z => h (Int.sign_eq_zero_iff_zero.1 z)
  omega

/-- Four fluorines round xenon make a square: the four ends lie in one plane, right on line h1's wall. -/
theorem square_on_the_wall : vol (-1 - 1, 0, 0) (0 - 1, 1, 0) (0 - 1, -1, 0) = 0 := by decide

/-- A hydrogen in the middle between two fluorines is as near to one as to the other, right on line w2's wall. -/
theorem middle_on_the_wall (a : Int) : a * a - -a * -a = 0 := by
  rw [Int.neg_mul_neg]; omega

/-- A water's third ends: with the middle of the two, and no volume, the side of one taken hydrogen has a nought. -/
theorem flat_is_reached : vol (1, 0, 0) (0, 1, 0) (-1, -1, 0) = 0 := by decide

#print axioms one_side
#print axioms bridge
#print axioms words_are_less
#print axioms side_is_blind
#print axioms volume_sees
