/- Item 1013: what if the README is the second body?  Lean 4, core only.
   A count is any amount that adds up (protons and neutrons; electrons and neutrinos; heavies less lights; charge).
   A thing of the opposite kind counts below nought.  U0, U1: our side before and after.  S, S': what is at n before, and
   what is there after beside the body b and the opposite o that is left over.  The corridor is empty before and after.
   U is all that isn't n: our sky and the bulk; with_the_bulk has the two apart (second reader). -/
namespace SecondBody1013

/-- Four purses and no fifth: n's own matter, an opposite left over, what our side has less, what a law that breaks the
    count made.  Together they are the body. -/
theorem four_purses (U0 U1 S S' b o made : Int) (sum : U1 + (S' + b - o) = U0 + S + made) :
    b = (S - S') + o + (U0 - U1) + made := by omega

/-- Our sky U and the bulk W told apart: then there are five. -/
theorem with_the_bulk (U0 U1 W0 W1 S S' b o made : Int) (sum : U1 + W1 + (S' + b - o) = U0 + W0 + S + made) :
    b = (S - S') + o + (U0 - U1) + (W0 - W1) + made := by omega

/-- Light that ends as p protons, p electrons and m neutrons, the count kept: m neutrinos are left over, and no more. -/
theorem a_puff_is_left (p m nu : Int) (light : (p + m) - (p + nu) = 0) : nu = m := by omega

/-- So four sentences can't all be true of a body with a count: n gave nothing, nothing is left over, nothing that has a
    count came over, the count is kept. -/
theorem one_of_four_goes (U0 U1 S S' b o made : Int) (sum : U1 + (S' + b - o) = U0 + S + made) (hb : b ≠ 0) :
    ¬ (S = S' ∧ o = 0 ∧ U0 = U1 ∧ made = 0) := by
  rintro ⟨h1, h2, h3, h4⟩; omega

/-- And each of the four can go by itself. -/
theorem each_may_go : ∀ k : Fin 4, ∃ U0 U1 S S' b o made : Int, U1 + (S' + b - o) = U0 + S + made ∧ b = 1 ∧
    (S ≠ S' ↔ k = 0) ∧ (o ≠ 0 ↔ k = 1) ∧ (U0 ≠ U1 ↔ k = 2) ∧ (made ≠ 0 ↔ k = 3) := by
  intro k
  match k with
  | 0 => exact ⟨0, 0, 1, 0, 1, 0, 0, by decide⟩
  | 1 => exact ⟨0, 0, 0, 0, 1, 1, 0, by decide⟩
  | 2 => exact ⟨1, 0, 0, 0, 1, 0, 0, by decide⟩
  | 3 => exact ⟨0, 0, 0, 0, 1, 0, 1, by decide⟩

/-- Reading (A) is "the body's count goes over": where the count is kept, n gives nothing and nothing is left over just if
    our side ends with the whole of the body's count less. -/
theorem A_is_the_count_going_over (U0 U1 S S' b o : Int) (kept : U1 + (S' + b - o) = U0 + S) (gives : 0 ≤ S - S')
    (left : 0 ≤ o) : U0 - U1 = b ↔ S = S' ∧ o = 0 :=
  ⟨fun h => by omega, fun ⟨h1, h2⟩ => by omega⟩

/-- A stream of things with no count brings none, however many. -/
theorem light_brings_none : ∀ l : List Int, (∀ x ∈ l, x = 0) → l.sum = 0
  | [], _ => rfl
  | x :: l, h => by
    rw [List.sum_cons, h x (by simp), light_brings_none l (fun y hy => h y (by simp [hy]))]; rfl

/-- The line run backward: f of the kind going over and g of the opposite kind coming back leave the same books on both
    sides as f + g going over. -/
theorem turned_line (U W f g : Int) : U - f + -g = U - (f + g) ∧ W + f - -g = W + (f + g) := by omega

/-- But not the same energy: e comes as light, m is a body's.  First telling: the pair is made at n, the opposite comes
    back and ends here against the body.  Second: the body goes over with its own energy.  In sum alike; told apart by two
    bodies' worth. -/
theorem told_apart_by_energy (e m here1 there1 here2 there2 : Int) (h1 : here1 = m + m) (t1 : there1 = e - m)
    (h2 : here2 = 0) (t2 : there2 = e + m) :
    here1 + there1 = here2 + there2 ∧ here1 - here2 = 2 * m ∧ there2 - there1 = 2 * m := by omega

/-- What n has to give, where the light E pays: w for each grain whose count came over, twice w for each one made with its
    opposite.  Coming over helps, and never more than E is worth. -/
theorem what_n_still_gives (b s q o w E : Nat) (body : b = s + q + o) (pay : w * q + 2 * (w * o) ≤ E) :
    w * b ≤ w * s + E := by
  have h : w * b = w * s + w * q + w * o := by rw [body, Nat.mul_add, Nat.mul_add]
  omega

/-- With pairs alone it is half as much help. -/
theorem by_pairs_half_the_help (b s o w E : Nat) (body : b = s + o) (pay : 2 * (w * o) ≤ E) :
    2 * (w * b) ≤ 2 * (w * s) + E := by
  have h : w * b = w * s + w * o := by rw [body, Nat.mul_add]
  omega

/-- What a hole of weight E can give back of a kind whose lightest grain weighs w. -/
theorem a_light_hole_gives_back_few (b s h w E : Nat) (body : b = s + h) (weighs : w * h ≤ E) (light : E < w * b) :
    0 < s := by
  rcases Nat.eq_zero_or_pos s with h0 | h0
  · exfalso; rw [body, h0, Nat.zero_add] at light; omega
  · exact h0

/-- At a place where the body is of the opposite kind (n ends b lower) the count runs the other way: our side ends with one
    body more, not less. -/
theorem at_the_turned_place (U0 U1 W0 W1 b : Int) (kept : U0 + W0 = U1 + W1) (there : W1 = W0 - b) : U1 = U0 + b := by
  omega

/-- If our body were used up as well, something in between would be left with the count of two. -/
theorem the_rim_holds_two (U0 U1 W0 W1 rim b : Int) (kept : U0 + W0 = U1 + W1 + rim) (there : W1 = W0 - b)
    (here : U1 = U0 - b) : rim = 2 * b := by omega

/-- Light that makes the body here and one of the same kind there breaks the count. -/
theorem two_of_one_kind_never (U0 U1 W0 W1 b : Int) (kept : U0 + W0 = U1 + W1) (here : U1 = U0 + b) (there : W1 = W0 + b) :
    b = 0 := by omega

/-- Two halves that began at nought: for each grain we have there is one of the opposite kind at the other. -/
theorem one_for_one_since_the_start (ours theirs body : Int) (start : ours + theirs = 0) (has : body ≤ ours) :
    body ≤ -theirs := by omega

/-- Half-turns: a body of Z protons, N neutrons and Z electrons, and k more things of half a turn, out of light (an even
    number): k is odd just if N is. -/
theorem odd_body_needs_one (Z N k : Nat) (light : (Z + N + Z + k) % 2 = 0) : k % 2 = N % 2 := by omega

/-- To say how many protons, neutrons and electrons a body of 70 kg has takes under 96 bits each. -/
theorem how_many_takes_few_bits : (43 * 10 ^ 27 : Nat) < 2 ^ 96 := by decide

end SecondBody1013
