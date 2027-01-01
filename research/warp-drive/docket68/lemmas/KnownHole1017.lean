/- KnownHole1017 (item 1017).  Core Lean, no library.  Second reader: CHECK-KNOWNHOLE-1017.md; K18 put in, and 4.
   1. On a plane with a mirror a hole that leaves falls in two: face to the 2 as weight to the 3 in five directions.
      One hole of weight M, or two of weight m with as much face in all: 4 m^3 = M^3.  Then two weigh more than one.
   2. What doesn't tell our plane's two sides apart keeps what lies on the plane on it, step by step, for ever: so the
      plane runs on through a hole whose inside turns without an end, and out with it.
   4. One plane and one push don't fix the gravity at n: it takes n's bulk, too (two worlds, in whole numbers).
   3. Of the kinds in KNOWNHOLE-1017.tsv none has all seven marks; two do together, if halves count. -/

theorem two_weigh_more (m M : Nat) (hm : 0 < m) (h : 4 * m ^ 3 = M ^ 3) : M < 2 * m := by
  apply Nat.lt_of_not_le
  intro hle
  have h1 : (2 * m) ^ 3 ≤ M ^ 3 := Nat.pow_le_pow_left hle 3
  rw [Nat.mul_pow, ← h] at h1
  have h2 : 0 < m ^ 3 := Nat.pow_pos hm
  omega

def steps {X : Type} (f : X → X) : Nat → X → X
  | 0, x => x
  | n + 1, x => f (steps f n x)

theorem plane_runs_on {X : Type} (mirror law : X → X) (alike : ∀ x, law (mirror x) = mirror (law x))
    (x : X) (on : mirror x = x) : ∀ n, mirror (steps law n x) = steps law n x := by
  intro n
  induction n with
  | zero => exact on
  | succ n ih => show mirror (law (steps law n x)) = law (steps law n x); rw [← alike, ih]

/- marks in the order made, plane, room, stays, turns, white, glow; 0 no, 1 half, 2 yes -/
def kinds : List (List Nat) :=
  [[1,2,2,1,0,0,2],[1,2,2,2,0,0,2],[0,2,2,0,0,0,2],[0,2,2,0,0,0,2],[1,2,0,1,0,0,2],[2,0,1,0,0,0,2],[0,0,2,0,0,0,2],
   [0,0,2,0,0,0,2],[1,0,2,0,2,2,2],[0,0,2,0,2,2,2],[0,0,2,0,2,2,2],[0,2,2,0,2,2,2],[0,2,2,0,1,0,2],[1,0,2,0,2,1,2],
   [0,2,1,0,0,0,0],[0,0,2,0,0,2,0],[0,0,2,0,0,1,2],[0,1,2,0,2,2,2],
   [0,2,2,1,0,0,2],[0,2,2,1,0,0,1],[0,1,2,0,0,0,0],[0,0,2,0,0,0,1],
   [1,0,2,0,0,0,2]]

theorem none_has_all : ∀ k ∈ kinds, ∃ x ∈ k, x = 0 := by decide

theorem two_together : ∃ a ∈ kinds, ∃ b ∈ kinds, (List.zipWith Nat.max a b).all (fun x => decide (0 < x)) = true := by
  decide

/-- gravity's strength at n in hundredths: the bulk's over what its wave fills; the push is the same in both -/
def gravity (_push fills : Nat) : Nat := 10000 / fills

theorem one_push_two_gravities : ∃ push a b : Nat, gravity push a ≠ gravity push b := ⟨1, 100, 50, by decide⟩
