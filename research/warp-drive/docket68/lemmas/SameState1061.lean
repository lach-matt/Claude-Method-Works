/- SameState1061.lean (item 1061): the finite part of SAMESTATE-1061.md. Core only. -/
/-- a renaming that changes no amount changes none after any number of turns, for any list of amounts of any kind -/
theorem one_state {S A : Type} (turn : S → S) (amount : S → A) (h : ∀ s, amount (turn s) = amount s) (n : Nat) (s : S) :
    amount (Nat.rec s (fun _ x => turn x) n) = amount s := by
  induction n with
  | zero => rfl
  | succ n ih => exact (h _).trans ih
/-- many amounts at once: no one of them is singled out -/
theorem every_amount {S I A : Type} (turn : S → S) (amount : I → S → A) (h : ∀ i s, amount i (turn s) = amount i s) (s : S) :
    (fun i => amount i (turn s)) = fun i => amount i s := funext fun i => h i s
/-- two sides at rest, and one state of rest but for names: every amount is alike on both -/
theorem sides_from_one_rest {S A : Type} (rest : S → Prop) (names : S → S → Prop) (amount : S → A)
    (blind : ∀ x y, names x y → amount x = amount y) (one : ∀ x y, rest x → rest y → names x y)
    (l r : S) (hl : rest l) (hr : rest r) : amount l = amount r := blind l r (one l r hl hr)
/-- an odd amount (a hand) turns its sign with each renaming that is a mirror: alike in size, and two turns bring it back -/
theorem hand_turns {S : Type} (turn : S → S) (hand : S → Int) (h : ∀ s, hand (turn s) = - hand s) (s : S) :
    hand (turn s) * hand (turn s) = hand s * hand s ∧ hand (turn (turn s)) = hand s := by
  constructor
  · rw [h]; exact Int.neg_mul_neg _ _
  · rw [h, h]; exact Int.neg_neg _
/-- a filling tied to the angle: the turn with its step back is no change -/
theorem home_with_the_step (q u t : Int) : q - u + u * (t + 1) = q + u * t := by rw [Int.mul_add, Int.mul_one]; omega
/-- the turn alone is one, unless nothing is tied -/
theorem home_a_step_off (q u t : Int) (h : u ≠ 0) : q + u * (t + 1) ≠ q + u * t := by rw [Int.mul_add, Int.mul_one]; omega
/-- the angle comes home, another field on the other sheet: two turns bring all back, one doesn't -/
theorem another_sheet (hill : Fin 2 → Int) (uneven : hill 0 ≠ hill 1) :
    hill (0 + 1) ≠ hill 0 ∧ hill (0 + 1 + 1) = hill 0 := ⟨fun h => uneven h.symm, rfl⟩
/-- signs of four fields and the whole product: what keeps the product turns an even number of them -/
def odd (l : List Bool) : Bool := l.foldl xor false
theorem one_turned_is_odd : odd [true, false, false, false] = true := by decide
theorem with_a_mirror_even : odd [true, false, false, false, true] = false := by decide
theorem two_turned_even : odd [true, true, false, false] = false := by decide
theorem never_one_alone : ∀ a b c d : Bool, odd [a, b, c, d] = false → [a, b, c, d] ≠ [true, false, false, false] := by decide
/-- round a thread left must come back as left: a way round crosses an even number of planes that turn the hand. So one such plane can't end on a thread; two can -/
theorem no_thread_for_one (walls : Nat) (round : walls % 2 = 0) : walls ≠ 1 := by omega
/-- the quanta's sign: one kind with an odd number spoils the turn; kinds in twos don't -/
theorem one_kind_spoils : (-1 : Int) ^ 1 ≠ 1 := by decide
theorem kinds_in_twos (i : Nat) : ((-1 : Int) ^ i) * ((-1 : Int) ^ i) = 1 := by
  rw [← Int.mul_pow]; exact Int.one_pow
/-- a plane that is the only one with its two ends, under a law that reads alike in the in-and-out mirror with the turn run back: its halves are alike -/
theorem halves_alike {P A : Type} (flip : P → P) (ends : P → Prop) (left right : P → A) (swap : ∀ p, left (flip p) = right p)
    (keeps : ∀ p, ends p → ends (flip p)) (only : ∀ p q, ends p → ends q → p = q) (p : P) (h : ends p) : left p = right p := by
  have e := only (flip p) p (keeps p h) h
  rw [← swap p, e]
/-- two worlds, alike in the state of rest on one side and in the count of turns, unlike in one yes or no: does something count the turn -/
structure World where
  rest : Int
  counted : Int
def far (w : World) : Int := w.rest + w.counted
def alike (w : World) : Prop := far w = w.rest
theorem two_worlds : ∃ a b : World, a.rest = b.rest ∧ alike a ∧ ¬ alike b :=
  ⟨⟨5, 0⟩, ⟨5, 1⟩, rfl, rfl, by unfold alike far; decide⟩
/-- the way back is not open: sides may be alike by luck though the turn is counted -/
theorem luck : ∃ a b : Int, a ≠ b ∧ a * a = b * b := ⟨1, -1, by decide, by decide⟩
