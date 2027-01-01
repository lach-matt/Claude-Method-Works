/- Second reading of 1013 and 1022. Lean 4, core only.
   U: our side, W: the bulk and what is left of the hole, S: what n has. Before 0, after 1. b: the body, o: an opposite
   left at n, made: what a law that breaks the count makes. -/
namespace CheckSB

/-- With the bulk in the books there are five purses, not four. -/
theorem five_purses (U0 U1 W0 W1 S0 S1 b o made : Int) (sum : U1 + W1 + (S1 + b - o) = U0 + W0 + S0 + made) :
    b = (S0 - S1) + o + (U0 - U1) + (W0 - W1) + made := by omega

/-- So a body can stand at n with n giving nothing, nothing left there, the count kept, and our side as it was: the bulk
    pays. "Just if our side ends with the whole of a body's count less" wants "our side" to mean all that isn't n. -/
theorem the_bulk_can_pay : ∃ U0 U1 W0 W1 S0 S1 b o : Int, U1 + W1 + (S1 + b - o) = U0 + W0 + S0 ∧ b = 1 ∧ S0 = S1 ∧
    o = 0 ∧ U0 = U1 := ⟨0, 0, 1, 0, 0, 0, 1, 0, by decide⟩

/-- Where all that isn't n is one side, the page's sentence holds. -/
theorem all_that_is_not_n (U0 U1 W0 W1 S0 S1 b o : Int) (kept : U1 + W1 + (S1 + b - o) = U0 + W0 + S0)
    (gives : 0 ≤ S0 - S1) (left : 0 ≤ o) : (U0 + W0) - (U1 + W1) = b ↔ S0 = S1 ∧ o = 0 :=
  ⟨fun h => by omega, fun ⟨h1, h2⟩ => by omega⟩

/-- Our side can lose count and no matter at all: light here makes k neutrinos and k opposite ones, and the opposite ones
    go over. H: our heavies, L: our lights; the count is heavies less lights. -/
theorem count_goes_matter_stays (H L k : Int) :
    let H' := H; let L' := L + k - k - -k
    H' = H ∧ (H - L) - (H' - L') = k := by
  constructor
  · rfl
  · show (H - L) - (H - (L + k - k - -k)) = k
    omega

/-- And nothing need cross: where heavies can come of light and the count is kept, light makes a body of p protons, p
    electrons and m neutrons with just m neutrinos left over. -/
theorem a_puff_is_left (p m nu : Int) (light : (p + m) - (p + nu) = 0) : nu = m := by omega

/-- The pair made here: the partner goes in, the opposite ends against the body here. Our side ends a body lower, as if
    the body had gone; nothing came back from n. -/
theorem pair_made_here (ours b : Int) : ours + (b - b) - b + 0 = ours - b ∧ (ours + (b + -b)) - b = ours - b := by omega

/-- What n gives, where E pays w for each heavy whose count comes from elsewhere, at the least. -/
theorem ninety_in_a_hundred (b s q w E : Nat) (body : b = s + q) (pay : w * q ≤ E) : w * b ≤ w * s + E := by
  rw [body, Nat.mul_add]; omega

/-- The three parts are one way to have TAKER, and not TAKER: here every README comes out as its own body, with nothing
    written in matter at all. -/
theorem taker_without_writes : ∃ (turn : Bool → Bool) (write : Bool → Bool), (∀ s, turn s = s) ∧
    (∀ s s', write s = write s') ∧ ¬ (∀ s, write s = s) :=
  ⟨fun l => l, fun _ => true, by decide, by decide, by decide⟩

/-- So a theorem that asks for the parts says less than one that asks for TAKER only: whatever has the parts has TAKER. -/
theorem parts_give_taker {I L P B : Type} (name : B → I) (light : I → L) (list : I → P) (write : L → P) (grow : P → B)
    (rest : L → B → B) (writes : ∀ s, write (light s) = list s) (grows : ∀ s, name (grow (list s)) = s)
    (gentle : ∀ s b, rest (light s) b = b) : ∃ turn : L → B, ∀ s, name (turn (light s)) = s :=
  ⟨fun l => rest l (grow (write l)), fun s => by show name (rest (light s) (grow (write (light s)))) = s
                                                 rw [gentle, writes, grows]⟩

/-- PAIRS: light alone needn't tell. Share and light together tell s, and neither does by itself; so "that light leaves
    the list" asks too much of the light. -/
theorem light_alone_need_not_tell : ∃ (light : Bool → Bool → Bool), (∀ k s, xor k (light k s) = s) ∧
    (∀ l s, ∃ k, light k s = l) :=
  ⟨fun k s => xor k s, by decide, by decide⟩

/-- Fed with count, heat where the weak force turns leans by itself: q, l, h the pushes of quarks, lights and the Higgs
    field, three families. Of each 79 of the count 28 come out as heavies. -/
theorem twenty_eight_in_seventy_nine (q l h heavies lights : Int) (turns : 3 * q + l = 0)
    (charge : 3 * (q + 2 * (q + h) - (q - h) - l - (l - h)) + 2 * h = 0)
    (hB : heavies = 3 * (2 * q + (q + h) + (q - h))) (hL : lights = 3 * (2 * l + (l - h))) :
    79 * heavies = 28 * (heavies - lights) := by omega

end CheckSB
