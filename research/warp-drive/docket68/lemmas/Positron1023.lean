/- Item 1023, the books and the counts (Lean core only). Books: charge, electrons' count, nuclei's count.
   Second reader: CHECK-POSITRON-1023.md; its corrections are worked in (the last four theorems and two notes). -/
structure Books where
  q : Int      -- charge
  l : Int      -- electrons and neutrinos, less their opposites
  b : Int      -- protons and neutrons, less their opposites
deriving DecidableEq

def electron : Books := ⟨-1, 1, 0⟩
def positron : Books := ⟨1, -1, 0⟩
def proton : Books := ⟨1, 0, 1⟩
def neutron : Books := ⟨0, 0, 1⟩
def neutrino : Books := ⟨0, 1, 0⟩

/-- what a heap of each kind sums to -/
def sum (e p n a v : Int) : Books :=
  ⟨e * electron.q + p * proton.q + n * neutron.q + a * positron.q + v * neutrino.q,
   e * electron.l + p * proton.l + n * neutron.l + a * positron.l + v * neutrino.l,
   e * electron.b + p * proton.b + n * neutron.b + a * positron.b + v * neutrino.b⟩

/-- as many opposites close the electrons' books, and no other number does -/
theorem as_many (e a : Int) : sum e 0 0 a 0 = ⟨0, 0, 0⟩ ↔ a = e := by
  simp [sum, electron, positron, proton, neutron, neutrino]; omega

/-- no number of positrons, electrons or neutrinos closes the books of nuclei -/
theorem never_the_nuclei (e p n a v : Int) (h : p + n ≠ 0) : sum e p n a v ≠ ⟨0, 0, 0⟩ := by
  simp [sum, electron, positron, proton, neutron, neutrino]; omega

/-- the count of heavies less lights: a positron and a proton are one and the same to it, and to charge -/
theorem same_to_the_count : positron.q = proton.q ∧ positron.b - positron.l = proton.b - proton.l := by decide
theorem not_to_the_nuclei : positron.b ≠ proton.b := by decide

/-- a proton that turns into a neutron gives off one positron and one neutrino: all three books are kept -/
theorem proton_to_neutron : sum 0 1 0 0 0 = sum 0 0 1 1 1 := by decide

/-- so a stock of hydrogen, A of it, that has to become Z protons and A - Z neutrons, gives A - Z positrons,
    and they meet just the electrons that the body doesn't need -/
theorem hydrogen_stock (A Z : Int) : sum A A 0 0 0 = sum A Z (A - Z) (A - Z) (A - Z) := by
  simp [sum, electron, positron, proton, neutron, neutrino]; omega
theorem left_over (A Z : Int) : A - (A - Z) = Z := by omega

/-- magnetic lines, NET (out less in): what carries no end of a line changes that number by nought. That a positron
    carries none is put in here (the 0), and is known law; lines that only run through have no such count, see below. -/
def lines (start ends_in ends_out others : Nat) : Int := (start : Int) + ends_in - ends_out + 0 * others
theorem charges_cant_unload (s k : Nat) : lines s 0 0 k = s := by simp [lines]

/-- a reading that can't tell a thing from its turned self gives the same for both skies -/
theorem blind_reading {α β : Type} (turn : α → α) (read : α → β) (h : ∀ x, read (turn x) = read x) (sky : α) :
    read (turn sky) = read sky := h sky
/-- and a reading that turns its sign with the thing tells them apart whenever it isn't nought -/
theorem telling_reading {α : Type} (turn : α → α) (read : α → Int) (h : ∀ x, read (turn x) = - read x) (sky : α)
    (n : read sky ≠ 0) : read (turn sky) ≠ read sky := by rw [h]; omega

/-- a field that stands still, of any shape and strength: an electron's step squared is its rest energy squared and a
    square beside it, so no step lies between minus and plus the rest energy -/
theorem still_field_keeps_the_gap (m s e : Int) (h : e * e = m * m + s * s) : m * m ≤ e * e := by
  have h0 : 0 ≤ s * s := by
    rcases Int.le_total 0 s with k | k
    · exact Int.mul_nonneg k k
    · have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos k) (Int.neg_nonneg_of_nonpos k)
      rwa [Int.neg_mul_neg] at this
  omega
/-- the W's step squared has the field taken off: past its weight squared it lies below nought -/
theorem the_w_falls (m2 f : Int) (h : m2 < f) : m2 - f < 0 := by omega
/-- lines that only run through: any number of them, k in and k out, leaves the net count as it was -/
theorem through_is_silent (n k : Nat) : ((n + k : Nat) : Int) - k = n := by omega
/-- c(n) under «of our kinds turned»: one body's count less here and a turned body there is two bodies' count short -/
theorem turned_kind_breaks_A (body : Int) (h : body ≠ 0) : (-body) + (-body) ≠ 0 := by omega
