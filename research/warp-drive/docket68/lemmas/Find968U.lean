/- Find968U.lean: item 968, helper U.  Lean 4, core only, no gaps.
   What is proved here is algebra and order; which premise each one takes is told in FIND-968-U.md. -/
namespace U968

/-- L048: a mean that the whole's own mirror turns into its own minus is nought. -/
theorem own_minus (x : Int) (h : x = -x) : x = 0 := by omega

/-- the mean of a count over a list of (weight, count) -/
def mean : List (Int × Int) → Int
  | [] => 0
  | (w, c) :: l => w * c + mean l

theorem mean_append (l m : List (Int × Int)) : mean (l ++ m) = mean l + mean m := by
  induction l with
  | nil => simp [mean]
  | cons a l ih => obtain ⟨w, c⟩ := a; simp [mean, ih, Int.add_assoc]

theorem mean_turned (l : List (Int × Int)) : mean (l.map fun a => (a.1, -a.2)) = -mean l := by
  induction l with
  | nil => simp [mean]
  | cons a l ih => obtain ⟨w, c⟩ := a; simp only [List.map, mean, ih, Int.mul_neg]; omega

/-- L048: every arrangement with its mirror at like weight: the mean count is nought -/
theorem fair_start (l : List (Int × Int)) : mean (l ++ l.map fun a => (a.1, -a.2)) = 0 := by
  rw [mean_append, mean_turned]; omega

/-- the charges on a row of places: each is what flows out of it less what flows in -/
def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => total f n + (f (n + 1) - f n)

/-- L048: all charges together are what goes through the ends, and nothing else -/
theorem through_the_ends (f : Nat → Int) (n : Nat) : total f n = f n - f 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih]; omega

/-- L048: a shape that closes on itself has total nought -/
theorem closed_is_nought (f : Nat → Int) (n : Nat) (h : f n = f 0) : total f n = 0 := by
  rw [through_the_ends]; omega

/-- L170: weight r and push p that look the same after one push of 3/5 of light's speed (cosh 5/4, sinh 3/4) -/
theorem look_alike (r p : Int) (h : 25 * r + 9 * p = 16 * r) : r + p = 0 := by omega

/-- L170: and what adds up to nought looks the same to all who move, at any speed -/
theorem alike_to_all (r p c s : Int) (h : r + p = 0) : (c * c) * r + (s * s) * p = (c * c - s * s) * r := by
  have : p = -r := by omega
  subst this; rw [Int.sub_mul, Int.mul_neg]; omega

/-- L047: two yes-or-no things, a b c d the weights of 00 01 10 11: alike in the one way, alike in the other -/
theorem both_settled (a b c d : Int) (h1 : b = -b) (h2 : c = -c) (h3 : a = d) : b = 0 ∧ c = 0 ∧ a = d := by omega

/-- L047: settled in one way only leaves an unshared state open -/
theorem one_is_not_enough : ∃ a b c d : Int, b = -b ∧ c = -c ∧ a ≠ 0 ∧ a * d - b * c = 0 := ⟨1, 0, 0, 0, by decide⟩

theorem square_pos (x : Int) (h : x ≠ 0) : 0 < x * x := by
  rcases Int.lt_or_gt_of_ne h with h | h
  · exact Int.mul_pos_of_neg_of_neg h h
  · exact Int.mul_pos h h

/-- L046: two unlike swings (a tie) lie over the least there can be, two like ones (no tie) on it -/
theorem tie_shares (a b : Int) (h : a ≠ b) : 2 * (a * b) < a * a + b * b := by
  have h1 := square_pos (a - b) (by omega)
  have h2 : (a - b) * (a - b) = a * a + b * b - 2 * (a * b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]; omega
  omega

/-- L055: a chain of steps, each ending where one number is greater than where it began -/
inductive Chain {α : Type} (f : α → Int) : α → α → Prop
  | one {x y} : f x < f y → Chain f x y
  | more {x y z} : Chain f x y → f y < f z → Chain f x z

theorem goes_on {α : Type} (f : α → Int) {x y : α} (h : Chain f x y) : f x < f y := by
  induction h with
  | one h => exact h
  | more _ h ih => omega

/-- L055: nothing comes back to where it left, whatever carries it and however many speeds there are -/
theorem no_way_back {α : Type} (f : α → Int) (x : α) : ¬ Chain f x x := fun h => by
  have := goes_on f h; omega

/-- the size of a sky, told by its logarithm: the paces summed -/
def size (h : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => size h n + h n

/-- L055: a pace that never rises has made at least n times its last value -/
theorem at_least (h : Nat → Int) (down : ∀ n, h (n + 1) ≤ h n) (n : Nat) : (n : Int) * h n ≤ size h n := by
  induction n with
  | zero => simp [size]
  | succ n ih =>
    have h1 : ((n : Int) + 1) * h (n + 1) ≤ ((n : Int) + 1) * h n :=
      Int.mul_le_mul_of_nonneg_left (down n) (by omega)
    have h2 : ((n : Int) + 1) * h n = (n : Int) * h n + h n := by rw [Int.add_mul]; omega
    show ((n + 1 : Nat) : Int) * h (n + 1) ≤ size h n + h n
    rw [Int.natCast_add]; simp only [Int.natCast_one]; omega

/-- L055: a sky that grows, with a pace that never rises, never comes back to the same size at the same pace -/
theorem never_round (h : Nat → Int) (down : ∀ n, h (n + 1) ≤ h n) (n : Nat) (hn : 0 < n) (grows : 0 < h 0)
    (pace : h n = h 0) : size h n ≠ 0 := fun hs => by
  have h1 := at_least h down n
  rw [pace, hs] at h1
  have h2 : 0 < (n : Int) * h 0 := Int.mul_pos (by omega) grows
  omega

/-- L026: gravity off a line of sheets, slopes s: with one constant a second slope of the same size is the same slope or
    its minus, so past our plane no sheet that pushes stands straight behind -/
theorem no_second (s t : Int) (h : s * s = t * t) (hs : 0 < s) (ht : s ≤ t) : t = s := by
  rcases Int.lt_or_eq_of_le ht with h1 | h1
  · have h2 : s * s < s * t := Int.mul_lt_mul_of_pos_left h1 hs
    have h3 : s * t < t * t := Int.mul_lt_mul_of_pos_right h1 (by omega)
    omega
  · exact h1.symm

/-- L028: by gravity's or light's waves the pull of two goes as the product of their strengths: the strongest partner
    draws most, not the likest; only the mean of the two like pairs is never less than the unlike one -/
theorem strong_beats_like : (1 : Int) * 1 < 1 * 2 := by decide
theorem like_pairs_on_the_mean (a b : Int) : 2 * (a * b) ≤ a * a + b * b := by
  by_cases h : a = b
  · subst h; omega
  · have := tie_shares a b h; omega

/-- L015: the six clashes of the list of 744, by number; the readings; each clash holds one -/
def clashes : List (List Nat) := [[27], [2, 6], [2, 17], [12, 13], [13, 107], [20, 25]]
def readings : List Nat := [6, 13, 17, 25, 27, 35, 80]
theorem each_clash_has_a_reading : clashes.all (fun c => c.any (fun x => readings.contains x)) = true := by decide
theorem two_readings_are_in_none : clashes.any (fun c => c.contains 35 || c.contains 80) = false := by decide

end U968
