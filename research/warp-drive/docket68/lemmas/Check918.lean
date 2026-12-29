/- Check918.lean: second reader of TIME-917.md and ROUND-918.md.  Lean 4, core only, no gaps. -/
open Lean.Grind
namespace Check918

/-- The long way (919): if our clock rises on each step as long as one is on our side, then whoever comes home, pushed
or let go, has been off our side on the way. -/
theorem long_way_leaves {A : Type} (ours : A → Prop) (clock : A → Int) (f : Nat → A) (T : Nat) (hT : 0 < T)
    (up : ∀ n, n < T → ours (f n) → clock (f n) < clock (f (n + 1))) (home : f T = f 0) : ∃ n, n < T ∧ ¬ ours (f n) := by
  apply Classical.byContradiction
  intro h
  have all : ∀ n, n < T → ours (f n) := fun n hn => Classical.byContradiction fun g => h ⟨n, hn, g⟩
  have r : ∀ k, k ≤ T → clock (f 0) + k ≤ clock (f k) := by
    intro k
    induction k with
    | zero => intro _; simp
    | succ k ih => intro hk; have a := ih (by omega); have b := up k (by omega) (all k (by omega)); omega
  have e := r T (Nat.le_refl T)
  rw [home] at e; omega

/-- 97 to the letter on a ring of T beats: a spot is (place, beat). -/
def track (p T n : Nat) : Nat × Nat := (p, n % T)
/-- a joint takes one from any place to any other at one and the same beat -/
def joint (q : Nat) (s : Nat × Nat) : Nat × Nat := (q, s.2)
theorem ring_keeps_97 (p q T n : Nat) (s : Nat × Nat) :
    (joint q s).2 = s.2 ∧ (track p T (n + 1)).2 = ((track p T n).2 + 1) % T ∧ track p T (n + T) = track p T n := by
  refine ⟨rfl, ?_, ?_⟩ <;> simp [track]

/-- 97 to the letter with a far side whose clock runs back: out at beat 0, wait w there, home at the beat one leaves
the far side: before the start. -/
theorem same_beat_yet_early (w : Int) (h : 0 < w) (out there back : Int) (h1 : out = 0) (h2 : there = out)
    (h3 : back = there - w) : there = out ∧ back < out := by omega

/-- What does shut it: a beat that never falls along any step and rises on one of them. -/
theorem beat_up_no_loop {A : Type} (beat : A → Int) (f : Nat → A) (T k : Nat) (hk : k < T)
    (up : ∀ n, beat (f n) ≤ beat (f (n + 1))) (one : beat (f k) < beat (f (k + 1))) : f T ≠ f 0 := by
  have r : ∀ a d, beat (f a) ≤ beat (f (a + d)) := by
    intro a d
    induction d with
    | zero => simp
    | succ d ih => have := up (a + d); rw [← Nat.add_assoc]; omega
  intro e
  have x := r 0 k; have y := r (k + 1) (T - (k + 1))
  rw [show k + 1 + (T - (k + 1)) = T by omega, e] at y; rw [Nat.zero_add] at x; omega

section Rulers
variable {R : Type} [CommRing R]
/-- T(a) by whole moves: a push (c, s) about one cut, then back about the cut d beside it: a step on by s d in time and
aside by (1 - c) d.  Ruler less ruler is time alone; whole push less whole push isn't. -/
theorem whole_moves_aslant (c s d t x : R) (h : c * c - s * s = 1) :
    c * (c * t + s * x) - s * ((s * t + c * x) - d) = t + s * d ∧
    d - s * (c * t + s * x) + c * ((s * t + c * x) - d) = x + (1 - c) * d := by constructor <;> grind
/-- The count of a share in a whole that is one state: with the thing and with the rest, always twice the partner's. -/
theorem share_sum (r t e rt re : R) (h1 : rt = e) (h2 : re = t) : (r + t - rt) + (r + e - re) = 2 * r := by grind
end Rulers

section Side
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]
/-- Half a round takes X to -X; a move that keeps our plane keeps x = n.X, and on our side x > 0: no half round. -/
theorem no_half_round (x y : R) (ours : 0 < x) (keeps : y = x) (half : y = -x) : False := by grind
end Side
end Check918
#print axioms Check918.long_way_leaves
#print axioms Check918.ring_keeps_97
#print axioms Check918.same_beat_yet_early
#print axioms Check918.beat_up_no_loop
#print axioms Check918.whole_moves_aslant
#print axioms Check918.share_sum
#print axioms Check918.no_half_round
