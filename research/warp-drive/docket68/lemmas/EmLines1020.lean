/- EMLINES-1020: whole counts of lines, no pole anywhere.  Second reader: CHECK-EMLINES-1020.md.  a, b: net lines at two mouths in our sky; c: at n's face.
   A sky's count is nought before a hole begins and stays so; an inside keeps what goes in equal to what comes out. -/

def enough (least a : Int) : Prop := 0 < least ∧ (least ≤ a ∨ least ≤ -a)

/-- a hole that opens alone has none, so it isn't loaded -/
theorem alone_not_loaded (least a : Int) (h : a = 0) : ¬ enough least a := by
  intro ⟨p, q⟩; omega

/-- of two that part from one, the one has what the other lacks: both are loaded at once -/
theorem parted_both_loaded (least a b : Int) (h : a + b = 0) (ha : enough least a) :
    enough least a ∧ enough least b := by
  refine ⟨ha, ha.1, ?_⟩; have := ha.2; omega

/-- a loaded hole asks for something else in the same sky with the rest -/
theorem loaded_asks_partner (least a : Int) (ha : enough least a) : ∃ b, b ≠ 0 ∧ a + b = 0 :=
  ⟨-a, by have := ha.1; have := ha.2; omega, by omega⟩

/-- the field was there and the hole parted from another: then it is loaded -/
theorem field_and_twin_load (least drawn a : Int) (p : 0 < least) (field : least ≤ drawn) (twin : a = drawn) :
    enough least a := ⟨p, by omega⟩

/-- two mouths here and a face at n, one inside: n's face has none -/
theorem n_has_none (a b c : Int) (h : a + b = 0) (hc : a + b + c = 0) : c = 0 := by omega

/-- a one-sided way shows the same sign at both mouths; born here it has none -/
theorem one_sided_none (a b : Int) (h : a + b = 0) (same : a = b) : a = 0 := by omega

/-- kept: what no pole crosses doesn't change, step by step -/
theorem kept (q : Nat → Int) (h : ∀ t, q (t + 1) = q t) : ∀ t, q t = q 0
  | 0 => rfl
  | t + 1 => (h t).trans (kept q h t)

/-- begun with none, never loaded, however long and whatever the field does -/
theorem alone_never (least : Int) (q : Nat → Int) (h0 : q 0 = 0) (h : ∀ t, q (t + 1) = q t) (t : Nat) :
    ¬ enough least (q t) := alone_not_loaded least (q t) ((kept q h t).trans h0)
