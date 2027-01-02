/-  Whole protons along a hole's lines (item 1067, question two). Core Lean, no library.
    Seven small theorems: what can turn back, which counts stay at nought, and the least price. Numbers are in the program.  -/
namespace WholeProtons

/-- One body on a line: its energy and its push toward the hole, in any unit. -/
structure Body where
  energy : Int
  push : Int
  slower : push ≤ energy          -- no body's push outdoes its energy

def energy : List Body → Int
  | [] => 0
  | b :: r => b.energy + energy r
def push : List Body → Int
  | [] => 0
  | b :: r => b.push + push r
/-- The energy of those that do not run toward the hole. -/
def back : List Body → Int
  | [] => 0
  | b :: r => (if b.push ≤ 0 then b.energy else 0) + back r

/-- Whoever runs away from the hole, all together, has no more energy than energy less push of the whole lot. -/
theorem back_bounded : (l : List Body) → back l ≤ energy l - push l
  | [] => by simp [back, energy, push]
  | b :: r => by
    have h := back_bounded r
    have s := b.slower
    simp only [back, energy, push]
    split <;> omega

/-- On even lines energy and push are both kept. So what comes out of any break-up, and runs back, is bounded by what went in. -/
theorem what_turns_back (inn out : List Body) (e : energy out = energy inn) (p : push out = push inn) :
    back out ≤ energy inn - push inn := by
  have h := back_bounded out
  omega

/-- Straight back at light's pace (energy a, push -a), the rest with energy w and push q: then it is half of that at most. -/
theorem straight_back_half (a w q : Int) (h : q ≤ w) : 2 * a ≤ (w + a) - (q - a) := by omega

/-- A count: charge, matter, anything that an opposite has with the other sign. A file: how many of each kind and of its opposite. -/
def total (count : Nat → Int) : List (Nat × Int × Int) → Int
  | [] => 0
  | (k, n, m) :: r => (n * count k - m * count k) + total count r

/-- Halves of opposite sign keep every such count at nought, whichever it is. -/
theorem opposites_keep_nought (count : Nat → Int) : (f : List (Nat × Int × Int)) → (∀ x ∈ f, x.2.1 = x.2.2) → total count f = 0
  | [], _ => rfl
  | (k, n, m) :: r, h => by
    have a : n = m := h (k, n, m) (by simp)
    have b := opposites_keep_nought count r (fun x hx => h x (by simp [hx]))
    simp only [total]
    rw [a, b]
    omega

def charge : Nat → Int | 0 => -1 | _ => 1       -- kind 0: electron, kind 1: proton
def matter : Nat → Int | 0 => 0 | _ => 1
/-- Level in charge isn't level in matter: hydrogen taken apart. -/
theorem hydrogen_leaves_a_count : total charge [(0, 1, 0), (1, 1, 0)] = 0 ∧ total matter [(0, 1, 0), (1, 1, 0)] = 1 := by decide

/-- A proton's three quarks carry its charge and its matter, in thirds: up, up, down. -/
theorem three_quarks : (2 + 2 + (-1) : Int) = 3 * 1 ∧ (1 + 1 + 1 : Int) = 3 * 1 := by decide

/-- The least price. E is three halves of heat times room; the glow carries two in heat-times-bits for each one of energy;
    the hole keeps its size, so as much energy goes in as out; and no more bits go in than glow out. Then the file costs a third of E or more,
    whatever it is made of. -/
theorem a_third_at_least (E bitsIn bitsOut ein eout : Nat) (size : 2 * E = 3 * bitsIn) (glow : bitsOut = 2 * eout) (kept : ein = eout)
    (noMore : bitsIn ≤ bitsOut) : E ≤ 3 * ein := by omega

end WholeProtons
