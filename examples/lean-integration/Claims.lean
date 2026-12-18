import Std.Tactic

namespace CompoundMathematics

/-- The sum of the first n odd natural numbers, defined by recurrence. -/
def sumOdd : Nat → Nat
  | 0 => 0
  | n + 1 => sumOdd n + (2 * n + 1)

/-- C-001 r1: the recurrence gives a square, including at zero. -/
theorem sumOdd_eq_square (n : Nat) : sumOdd n = n * n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumOdd, ih, Nat.succ_mul, Nat.mul_succ]
    omega

/-- C-002 r2: strict positivity needs a positive input. -/
theorem square_pos_of_pos (n : Nat) (hn : 0 < n) : 0 < n * n := by
  exact Nat.mul_pos hn hn

/-- C-004 r1: the recurrence is positive for positive input. -/
theorem sumOdd_pos_of_pos (n : Nat) (hn : 0 < n) : 0 < sumOdd n := by
  rw [sumOdd_eq_square]
  exact square_pos_of_pos n hn

/-- C-003 r1: zero refutes the original universal strict-positivity claim. -/
theorem not_all_squares_pos : ¬ (∀ n : Nat, 0 < n * n) := by
  intro h
  have hzero := h 0
  exact (Nat.lt_irrefl 0) hzero

end CompoundMathematics
