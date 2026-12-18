import Std.Tactic

-- Deliberate negative fixture. Lean must reject the false zero case.
theorem rejected_all_squares_pos : ∀ n : Nat, 0 < n * n := by
  intro n
  cases n with
  | zero => decide
  | succ n => exact Nat.mul_pos (Nat.zero_lt_succ n) (Nat.zero_lt_succ n)
