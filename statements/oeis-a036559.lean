import Mathlib

/-!
# Squared distances missing from all Barlow packings

Source: https://oeis.org/A036559 (J. H. Conway and N. J. A. Sloane).
Credit: @StevenKulesza

For sphere diameter √3, a triangular layer has basis vectors of squared length
3 and mutual inner product 3/2. Successive layers are √2 apart. The three
possible horizontal offsets are 0 and ±(e₁+e₂)/3 modulo the layer lattice.
The two signs yield identical sets of squared lengths by inversion.

At layer separation 0 the offsets coincide. At separation 1 they differ.
At separation 2 either case occurs (ABA or ABC), and both remain possible
at every larger separation by extending a path on the three offsets.
-/

namespace OMA.S_oeis_a036559

def occurs (n : ℕ) : Prop :=
  ∃ (h : ℕ) (u v : ℤ),
    (h ≠ 1 ∧ (n : ℤ) = 2 * (h : ℤ)^2 + 3 * (u^2 + u*v + v^2)) ∨
    (0 < h ∧ (n : ℤ) = 2 * (h : ℤ)^2 + 3 * (u^2 + u*v + v^2) + 3 * (u+v) + 1)

theorem main : ∀ n : ℕ, 0 < n → (¬ occurs n ↔
    n = 2 ∨ n = 5 ∨ n = 14 ∨ n = 23 ∨ n = 38 ∨ n = 230 ∨
    ∃ e m : ℕ, n = 4^e * m ∧ (m = 1 ∨ m = 7 ∨ m = 13 ∨ ∃ k : ℕ, m = 16*k + 10)) := by
  sorry

end OMA.S_oeis_a036559
