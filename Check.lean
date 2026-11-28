import MO479805

/-!
# Independent restatement for MathOverflow 479805

`F n p t` is `P(Bin(n, p) ≤ t)`, written out from the definition of the binomial law. The statement is the
question's inequality (1) for `X ~ Bin(n, p)`, `Y ~ Bin(m, p)`, `n > m`, `k ∈ {1, …, m − 1}`, and `0 < p < 1`.
-/

namespace MO479805Check

open Finset

/-- `P(Bin(n, p) ≤ t) = ∑_{i ≤ t} C(n, i) p^i (1 - p)^(n - i)`. -/
noncomputable def F (n : ℕ) (p : ℝ) (t : ℕ) : ℝ :=
  ∑ i ∈ range (t + 1), (n.choose i : ℝ) * p ^ i * (1 - p) ^ (n - i)

theorem as_asked (p : ℝ) (hp0 : 0 < p) (hp1 : p < 1) (n m : ℕ) (hmn : n > m) (k : ℕ)
    (hk : k ∈ Icc 1 (m - 1)) :
    1 / ((m : ℝ) - k) * (F m p k + F m p (k + 1)) / (F m p (k - 1) + F m p k) ≥
      1 / ((n : ℝ) - k) * (F n p k + F n p (k + 1)) / (F n p (k - 1) + F n p k) := by
  rw [Finset.mem_Icc] at hk
  exact MO479805.main p hp0 hp1 n m hmn k hk.1 hk.2

end MO479805Check

#print axioms MO479805Check.as_asked
#print axioms MO479805.main
