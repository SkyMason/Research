import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# A Hilbert-space obstruction for the reflected velocity

Input: a sequence of orthonormal tests and a lower bound on mixed
amplitudes. The latter is a test of a proposed realization. The PDE,
finite Weyl calculations and trace identifications are outside Lean.
-/

set_option autoImplicit false

open Filter Finset
open scoped InnerProductSpace Topology

namespace GravitationalClock.Column

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- Even an eventual lower bound of order 1 / (2n+1) on the squared
amplitudes contradicts summability. We use successive blocks [n,2n). -/
theorem harmonic_blocks {f : ℕ → ℝ} (hf : Summable f)
    {c : ℝ} (hc : 0 < c)
    (h : ∀ᶠ n : ℕ in atTop, c ≤ (2 * (n : ℝ) + 1) * f n) :
    False := by
  have ht := hf.hasSum.tendsto_sum_nat
  have hb : Tendsto (fun n : ℕ => ∑ k ∈ range n, f (n+k)) atTop (𝓝 0) := by
    have hn : Tendsto (fun n : ℕ => n+n) atTop atTop :=
      tendsto_id.atTop_add_atTop tendsto_id
    simpa only [Function.comp_def, sum_range_add, sub_self, add_sub_cancel_left]
      using (ht.comp hn).sub ht
  have hlo : ∀ᶠ n : ℕ in atTop, c / 4 ≤ ∑ k ∈ range n, f (n+k) := by
    obtain ⟨m, hm⟩ := eventually_atTop.1 h
    filter_upwards [eventually_ge_atTop m, eventually_gt_atTop 0] with n hn hn0
    have hn' : 0 < (n : ℝ) := by exact_mod_cast hn0
    calc
      c / 4 = ∑ _ ∈ range n, c / (4 * (n : ℝ)) := by
        rw [sum_const, card_range, nsmul_eq_mul]
        field_simp
      _ ≤ ∑ k ∈ range n, f (n+k) := by
        refine sum_le_sum ?_
        intro k hk
        have hk' : (k : ℝ) + 1 ≤ n := by exact_mod_cast Nat.succ_le_of_lt (mem_range.mp hk)
        have hnk := hm (n+k) (by omega)
        push_cast at hnk
        have hp : 0 < f (n+k) := pos_of_mul_pos_right (lt_of_lt_of_le hc hnk) (by positivity)
        rw [div_le_iff₀ (by positivity : 0 < 4 * (n : ℝ))]
        calc
          c ≤ (2 * ((n : ℝ) + k) + 1) * f (n+k) := hnk
          _ ≤ 4 * (n : ℝ) * f (n+k) := mul_le_mul_of_nonneg_right (by linarith) hp.le
          _ = f (n+k) * (4 * (n : ℝ)) := mul_comm _ _
  have hz : c / 4 ≤ (0 : ℝ) := le_of_tendsto_of_tendsto tendsto_const_nhds hb hlo
  linarith

theorem no_column {g : ℕ → H} (hg : Orthonormal ℂ g)
    {c : ℝ} (hc : 0 < c) :
    ¬∃ u : H, ∀ᶠ n : ℕ in atTop, c ≤ (2 * (n : ℝ) + 1) * ‖⟪g n, u⟫_ℂ‖ ^ 2 := by
  rintro ⟨u, hu⟩
  exact harmonic_blocks (hg.inner_products_summable u) hc hu

/-- Interpret u and v as the two outputs on a ket and its reflection.
This only needs a tested weak difference. It does not assume that the
outputs themselves are given by a particular basis expansion. -/
theorem no_reflected_columns {g : ℕ → H} (hg : Orthonormal ℂ g)
    (R : H ≃ₗᵢ[ℂ] H) {c : ℝ} (hc : 0 < c) :
    ¬∃ u v : H, ∀ᶠ n : ℕ in atTop,
      c ≤ (2 * (n : ℝ) + 1) * ‖⟪g n, u⟫_ℂ - ⟪R (g n), v⟫_ℂ‖ ^ 2 := by
  rintro ⟨u, v, huv⟩
  refine no_column hg hc ⟨u - R.symm v, ?_⟩
  filter_upwards [huv] with n hn
  rw [inner_sub_right, ← R.inner_map_map (g n) (R.symm v), R.apply_symm_apply]
  exact hn

/-- A scalar parity calculation needs only a single eigenvector test
and a candidate output. Both choices of common parity sign are covered. -/
theorem no_odd_row {g : ℕ → H} (hg : Orthonormal ℂ g)
    (R : H ≃ₗᵢ[ℂ] H) {c : ℝ} (hc : 0 < c) (a : ℂ) :
    ¬∃ u : H, ∀ᶠ n : ℕ in atTop,
      c ≤ (2 * (n : ℝ) + 1) * ‖⟪g n, u⟫_ℂ - a * ⟪R (g n), u⟫_ℂ‖ ^ 2 := by
  rintro ⟨u, hu⟩
  refine no_reflected_columns hg R hc ⟨u, a • u, ?_⟩
  simpa only [inner_smul_right] using hu

/-- In particular, constant nonzero two-quantum amplitudes cannot
occur in any vector. This covers the simpler current test. -/
theorem no_constant_row {g : ℕ → H} (hg : Orthonormal ℂ g)
    {c : ℝ} (hc : 0 < c) :
    ¬∃ u : H, ∀ᶠ n : ℕ in atTop, c ≤ ‖⟪g n, u⟫_ℂ‖ ^ 2 := by
  rintro ⟨u, hu⟩
  refine no_column hg hc ⟨u, ?_⟩
  filter_upwards [hu] with n hn
  exact hn.trans (le_mul_of_one_le_left (by positivity) (by simp))

end GravitationalClock.Column

#print axioms GravitationalClock.Column.harmonic_blocks
#print axioms GravitationalClock.Column.no_column
#print axioms GravitationalClock.Column.no_reflected_columns
#print axioms GravitationalClock.Column.no_odd_row
#print axioms GravitationalClock.Column.no_constant_row
