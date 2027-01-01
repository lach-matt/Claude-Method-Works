/- ALLPLACES-1055: the finite part. Core only. Rooms and waves are numbered 0 to 15 by their four yes-or-noes:
   bit i of a room: on which side of sheet i it lies; bit i of a wave: whether it is cut along way i. 15: cut along all. -/
def par (n : Nat) : Nat := (n % 2 + n / 2 % 2 + n / 4 % 2 + n / 8 % 2) % 2
def sg (A s : Nat) : Int := if par (A &&& s) = 0 then 1 else -1
def total (f : Nat → Int) : Int := ((List.range 16).map f).foldl (· + ·) 0

/-- No wave can be made of the others: each two have sum nought over the rooms, each with itself 16. So rank 16, and 15
    without any one. -/
theorem sixteen_apart : ∀ A < 16, ∀ B < 16, total (fun s => sg A s * sg B s) = if A = B then 16 else 0 := by
  decide +kernel

/-- Every one of the sixteen sums has every room in it, not only the last. -/
theorem every_wave_needs_every_room : ∀ A < 16, ∀ s < 16, sg A s = 1 ∨ sg A s = -1 := by decide +kernel

/-- Two sharings that look alike whenever one way, whichever, is forgotten, differ by the last wave alone. -/
theorem forget_one_way (d : Nat → Int) (h : ∀ i < 4, ∀ s < 16, d s + d (s ^^^ 2 ^ i) = 0) :
    ∀ s < 16, d s = sg 15 s * d 0 := by
  have e0 := h 0 (by decide) 0 (by decide); have e1 := h 1 (by decide) 0 (by decide)
  have e2 := h 2 (by decide) 0 (by decide); have e3 := h 3 (by decide) 0 (by decide)
  have a1 := h 1 (by decide) 1 (by decide); have a2 := h 2 (by decide) 1 (by decide)
  have a3 := h 3 (by decide) 1 (by decide); have b2 := h 2 (by decide) 2 (by decide)
  have b3 := h 3 (by decide) 2 (by decide); have c3 := h 3 (by decide) 4 (by decide)
  have p2 := h 2 (by decide) 3 (by decide); have p3 := h 3 (by decide) 3 (by decide)
  have q3 := h 3 (by decide) 5 (by decide); have r3 := h 3 (by decide) 6 (by decide)
  have t3 := h 3 (by decide) 7 (by decide)
  simp at e0 e1 e2 e3 a1 a2 a3 b2 b3 c3 p2 p3 q3 r3 t3
  intro s hs
  have cases : s = 0 ∨ s = 1 ∨ s = 2 ∨ s = 3 ∨ s = 4 ∨ s = 5 ∨ s = 6 ∨ s = 7 ∨ s = 8 ∨ s = 9 ∨ s = 10 ∨ s = 11 ∨
      s = 12 ∨ s = 13 ∨ s = 14 ∨ s = 15 := by omega
  rcases cases with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h <;> subst h <;>
    simp [sg, par] <;> omega

/-- The other fifteen are known still: each is blind to some way, so nothing of it is lost when that way is forgotten. -/
theorem the_others_stay_known : ∀ A < 15, ∃ i, i < 4 ∧ ∀ s < 16, sg A (s ^^^ 2 ^ i) = sg A s := by decide +kernel

/-- Times the last wave each becomes the wave of the other ways: s with g, p with f, d with d. -/
theorem partner : ∀ A < 16, ∀ s < 16, sg 15 s * sg A s = sg (15 - A) s := by decide +kernel

/-- What crosses one sheet at a time: a wave cut c times loses 2c parts a crossing. Only the whole is kept. -/
theorem crossing : ∀ A < 16, ∀ s < 16,
    sg A (s ^^^ 1) + sg A (s ^^^ 2) + sg A (s ^^^ 4) + sg A (s ^^^ 8) - 4 * sg A s =
      -2 * (A % 2 + A / 2 % 2 + A / 4 % 2 + A / 8 % 2 : Nat) * sg A s := by decide +kernel

/-- Four fields, t: which of them turn, e: their signs on the one side. Their signs multiplied are the wave cut along
    just the ways whose field turns: the g if all four do, an f if one comes home. -/
theorem fields_sign_is_one_wave : ∀ e < 16, ∀ t < 16, ∀ s < 16, sg 15 (e ^^^ (t &&& s)) = sg 15 e * sg t s := by
  decide +kernel

/-- If mirrors hold only two at a time, a wave and the wave of the other ways are one kind. -/
theorem eight_kinds : ∀ A < 16, ∀ s < 16, par s = 0 → sg A s = sg (15 - A) s := by decide +kernel

/-- The product wave at the 81 places. mark i z: 0, 1, 2 for the one side, on the sheet, the other side. Its slope taken
    once across each way in B is nought just if the place lies on a sheet that isn't in B. So on k sheets the k-fold is first. -/
def mark (i z : Nat) : Nat := z / 3 ^ i % 3
def slopeThere (B z : Nat) : Int :=
  ((List.range 4).map (fun i => if B / 2 ^ i % 2 = 1 then 1 else (mark i z : Int) - 1)).foldl (· * ·) 1
theorem slopes : ∀ z < 81, ∀ B < 16, slopeThere B z ≠ 0 ↔ ∀ i < 4, mark i z = 1 → B / 2 ^ i % 2 = 1 := by decide +kernel
theorem our_place : ∀ B < 16, slopeThere B 40 = if B = 15 then 1 else 0 := by decide +kernel

/-- Whatever joins at most two sheets at a time has no part cut along all four, and none cut along three. -/
theorem no_g_from_pairs (a b c d e f : Nat → Nat → Int) :
    let E := fun s => a (s % 2) (s / 2 % 2) + b (s % 2) (s / 4 % 2) + c (s % 2) (s / 8 % 2) +
      d (s / 2 % 2) (s / 4 % 2) + e (s / 2 % 2) (s / 8 % 2) + f (s / 4 % 2) (s / 8 % 2)
    ∀ A ∈ [7, 11, 13, 14, 15], total (fun s => sg A s * E s) = 0 := by
  intro E A hA
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hA
  rcases hA with h | h | h | h | h <;> subst h <;> simp [total, List.range, List.range.loop, sg, par, E] <;> omega

/-- The two g's: the box g of one further square frame, less that of the other, is the four values multiplied (16 × 12). -/
theorem two_gs (x y z w : Int) :
    ((x+y+z+w)^4 + (x+y-z-w)^4 + (x-y+z-w)^4 + (x-y-z+w)^4)
      - ((-x+y+z+w)^4 + (-x+y-z-w)^4 + (-x-y+z-w)^4 + (-x-y-z+w)^4) = 192 * (x * y * z * w) := by grind

#print axioms forget_one_way
#print axioms no_g_from_pairs
#print axioms two_gs
#print axioms partner
