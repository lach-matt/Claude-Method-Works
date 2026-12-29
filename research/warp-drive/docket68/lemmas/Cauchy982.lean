/- Item 982: what a moment settles, for a hole, for a sheet in a whole, for many sheets. Core only.
   U, V: the two light ways' counts at an event, both rising along every track; U + V is the time, V - U the place.
   The moment is U + V = 0. The hole's own shape has room where U * V < k; the end lies at U * V = k. -/

/-- Going back from an event, down to the moment, no track of an empty round hole runs into the end. -/
theorem back_to_the_moment (k u v U V : Int) (hk : 0 < k) (h : U * V < k) (hu : u ≤ U) (hv : v ≤ V)
    (ht : 0 ≤ u + v) : u * v < k := by
  rcases Int.lt_or_le u 0 with a | a
  · have b : 0 ≤ v := by omega
    have : u * v ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg (by omega) b
    omega
  · rcases Int.lt_or_le v 0 with c | c
    · have : u * v ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos a (by omega)
      omega
    · have : u * v ≤ U * V := Int.mul_le_mul hu hv c (by omega)
      omega

/-- What lies outside on our side is settled by our side of the moment alone. -/
theorem outside_by_our_side (u v U : Int) (hU : U < 0) (hu : u ≤ U) (h0 : u + v = 0) : 0 < v - u := by omega

/-- What lies inside isn't: some way back to the moment comes out on the other side. -/
theorem inside_needs_both (U V : Int) (hU : 0 < U) (hV : 0 < V) :
    ∃ u v : Int, u ≤ U ∧ v ≤ V ∧ u + v = 0 ∧ v - u < 0 := ⟨U, -U, by omega, by omega, by omega, by omega⟩

/-- And some way comes out on ours, so the other side alone doesn't do either. -/
theorem inside_needs_ours_too (U V : Int) (hU : 0 < U) (hV : 0 < V) :
    ∃ u v : Int, u ≤ U ∧ v ≤ V ∧ u + v = 0 ∧ 0 < v - u := ⟨-V, V, by omega, by omega, by omega, by omega⟩

/-- A moment that settles all: each track meets it, and just once. -/
def Settles {E : Type} (tracks : (E → Prop) → Prop) (S : E → Prop) : Prop :=
  ∀ t, tracks t → ∃ e, t e ∧ S e ∧ ∀ e', t e' → S e' → e' = e

/-- A sheet none of whose tracks breaks off inside it takes over the whole's moment. -/
theorem whole_sheet_has_the_moment {E : Type} (W N : (E → Prop) → Prop) (on : E → Prop) (S : E → Prop)
    (closed : ∀ t, N t → W t) (stays : ∀ t, N t → ∀ e, t e → on e) (h : Settles W S) :
    Settles N (fun e => S e ∧ on e) := by
  intro t ht
  obtain ⟨e, he, hs, hu⟩ := h t (closed t ht)
  exact ⟨e, he, ⟨hs, stays t ht e he⟩, fun e' h1 h2 => hu e' h1 h2.1⟩

/-- So a sheet that has no such moment lies in a whole that has none. -/
theorem sheets_edge_is_the_wholes {E : Type} (W N : (E → Prop) → Prop) (on : E → Prop)
    (closed : ∀ t, N t → W t) (stays : ∀ t, N t → ∀ e, t e → on e) (h : ¬ ∃ S, Settles N S) :
    ¬ ∃ S, Settles W S :=
  fun ⟨S, hS⟩ => h ⟨_, whole_sheet_has_the_moment W N on S closed stays hS⟩

/-- A track that lies all after a moment isn't settled by it: a second endless sheet, later than ours. -/
theorem a_later_endless_track {E : Type} (W : (E → Prop) → Prop) (S : E → Prop) (time : E → Int)
    (hS : ∀ e, S e → time e = 0) (t : E → Prop) (ht : W t) (late : ∀ e, t e → 0 < time e) : ¬ Settles W S := by
  intro h
  obtain ⟨e, he, hs, _⟩ := h t ht
  have a := hS e hs; have b := late e he; omega

/-- One hidden step: what the sheet reads next is what the hidden place holds now. The sheet's own start doesn't
    tell it, the whole's does. -/
def step (x : Int × Int) : Int × Int := (x.2, x.1)
theorem sheet_cant_tell : ∃ x y : Int × Int, x.1 = y.1 ∧ (step x).1 ≠ (step y).1 := ⟨(0, 0), (0, 1), rfl, by decide⟩
theorem whole_tells (x y : Int × Int) (h : x = y) : step x = step y := by rw [h]

/-- A moment that settles all doesn't keep any watch going: here every track has a last event. -/
theorem settled_and_yet_an_end : ∃ W : (Int → Prop) → Prop, (∃ S, Settles W S) ∧ (∃ t, W t) ∧
    ∀ t, W t → ∃ last, t last ∧ ∀ e, t e → e ≤ last := by
  refine ⟨fun t => t = fun e => -1 ≤ e ∧ e ≤ 1, ⟨fun e => e = 0, ?_⟩, ⟨_, rfl⟩, ?_⟩
  · intro t ht; subst ht
    exact ⟨0, by simp, rfl, fun e' _ h => h⟩
  · intro t ht; subst ht
    exact ⟨1, by simp, fun e h => h.2⟩

/-- Two faces a, b of r r - 2 M r + c: where the pull c = a b is below nought, only one lies at a size above nought. -/
theorem one_face_if_c_below_nought (a b : Int) (h : a * b < 0) : ¬ (0 < a ∧ 0 < b) := by
  intro ⟨p, q⟩; have := Int.mul_pos p q; omega

/-- With heat and no lines the bulk's far face is one: r r = m has one size above nought. -/
theorem heat_one_face (x y m : Nat) (hx : x * x = m) (hy : y * y = m) : x = y :=
  Nat.mul_self_inj.mp (hx.trans hy.symm)

/-- "In" stays time all the way just if the slope never comes back to nought: no second face. -/
theorem time_all_the_way (f : Nat → Int) (n : Nat) : (∀ d, d < n → f d < 0) ↔ ¬ ∃ d, d < n ∧ 0 ≤ f d :=
  ⟨fun h ⟨d, a, b⟩ => by have := h d a; omega, fun h d a => by
    rcases Int.lt_or_le (f d) 0 with c | c
    · exact c
    · exact absurd ⟨d, a, c⟩ h⟩
