import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# A shift obstruction on the incoming space and in an enlargement

All inputs from the physics are explicit. No extra hypotheses of continuity
on the entire enlarged space, or on a parameter indexing the histories,
are needed. The countability result allows a proper clock domain closure.
-/

set_option autoImplicit false

open Filter TopologicalSpace
open scoped InnerProductSpace ComplexConjugate Topology

namespace GravitationalClock.Shifts

variable {H I : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- The shifts only have to approach the identity on the two external
vectors. The operations A and B need not be isometries. -/
theorem separated
    (W : ℕ → H ≃ₗᵢ[ℂ] H)
    {A B : H →L[ℂ] H} {u v : H}
    (hu : Tendsto (fun n => W n u) atTop (𝓝 u))
    (hv : Tendsto (fun n => W n v) atTop (𝓝 v))
    {a b : ℂ} (hab : conj a * b ≠ 1)
    (ha : ∀ n, W n (A u) = a • A (W n u))
    (hb : ∀ n, W n (B v) = b • B (W n v)) :
    ⟪A u, B v⟫_ℂ = 0 := by
  have h := ((A.continuous.continuousAt.tendsto.comp hu).inner (𝕜 := ℂ)
    (B.continuous.continuousAt.tendsto.comp hv)).const_mul (conj a * b)
  have he : (conj a * b) * ⟪A u, B v⟫_ℂ = ⟪A u, B v⟫_ℂ := by
    apply tendsto_nhds_unique h
    apply tendsto_const_nhds.congr'
    filter_upwards with n
    change ⟪A u, B v⟫_ℂ = conj a * b * ⟪A (W n u), B (W n v)⟫_ℂ
    rw [← (W n).inner_map_map (A u) (B v), ha, hb, inner_smul_left,
      inner_smul_right, mul_assoc]
  exact (mul_eq_zero.mp (show (conj a * b - 1) * ⟪A u, B v⟫_ℂ = 0 by
    rw [sub_mul, one_mul, he, sub_self])).resolve_left (sub_ne_zero.mpr hab)

/-- No nonzero bounded operation can have a nontrivial scalar shift
character if all shifts approach identity throughout the space. -/
theorem vanishes
    (W : ℕ → H ≃ₗᵢ[ℂ] H)
    (hW : ∀ u, Tendsto (fun n => W n u) atTop (𝓝 u))
    {A : H →L[ℂ] H} {b : ℂ} (hb : b ≠ 1)
    (hA : ∀ v n, W n (A v) = b • A (W n v)) :
    A = 0 := by
  ext v
  have h := separated W (A := ContinuousLinearMap.id ℂ H) (B := A)
    (a := 1) (b := b) (hW (A v)) (hW v) (by simpa using hb)
    (by intro n; simp) (hA v)
  exact inner_self_eq_zero.mp h

/-- A separable set of tests can see only countably many members of an
orthonormal family, even when the ambient space is not separable. -/
theorem countable_visible {e : I → H} (he : Orthonormal ℂ e)
    {S : Set H} (hS : IsSeparable S) :
    Set.Countable {i | ∃ w ∈ S, ⟪e i, w⟫_ℂ ≠ 0} := by
  obtain ⟨D, hD, hdense⟩ := hS
  have hc : (⋃ w ∈ D, Function.support (fun i => ‖⟪e i, w⟫_ℂ‖ ^ 2)).Countable :=
    hD.biUnion fun w _ => (he.inner_products_summable w).countable_support
  apply hc.mono
  rintro i ⟨w, hw, hn⟩
  by_contra hi
  have hz : Set.EqOn (fun z => ⟪e i, z⟫_ℂ) (fun _ => (0 : ℂ)) D := by
    intro z hz
    by_contra h
    apply hi
    exact Set.mem_biUnion hz (show ‖⟪e i, z⟫_ℂ‖ ^ 2 ≠ 0 from pow_ne_zero 2
      (norm_ne_zero_iff.mpr h))
  exact hn (hz.closure (continuous_const.inner continuous_id) continuous_const (hdense hw))

/-- Countably many bounded windows suffice, and an individual orthogonal
state need only have one nonzero overlap at one threshold. -/
theorem large_window [Uncountable I] {e : I → H} (he : Orthonormal ℂ e)
    {S : ℕ → Set H}
    (visible : ∀ i, ∃ n, ∃ w ∈ S n, ⟪e i, w⟫_ℂ ≠ 0) :
    ∃ n, ¬IsSeparable (S n) := by
  by_contra! hs
  apply Set.not_countable_univ (α := I)
  apply (countable_visible he (IsSeparable.iUnion hs)).mono
  intro i _
  obtain ⟨n, w, hw, hn⟩ := visible i
  exact ⟨w, Set.mem_iUnion.mpr ⟨n, hw⟩, hn⟩

theorem separable_of_finite (S : Submodule ℂ H) [FiniteDimensional ℂ S] :
    IsSeparable (S : Set H) := by
  let e := (Module.finBasis ℂ S).equivFun.toContinuousLinearEquiv
  let _ : SecondCountableTopology S := e.toHomeomorph.secondCountableTopology
  exact IsSeparable.of_subtype _

/-- This version allows the witnessing sequence of small shifts to
depend on the pair of histories. -/
theorem infinite_window [Uncountable I]
    (A : I → H →L[ℂ] H) (u : H)
    (unit : ∀ i, ‖A i u‖ = 1)
    (shifts : ∀ i j, i ≠ j →
      ∃ (W : ℕ → H ≃ₗᵢ[ℂ] H) (a b : ℂ),
        Tendsto (fun n => W n u) atTop (𝓝 u) ∧ conj a * b ≠ 1 ∧
        (∀ n, W n (A i u) = a • A i (W n u)) ∧
        (∀ n, W n (A j u) = b • A j (W n u)))
    (S : ℕ → Submodule ℂ H)
    (visible : ∀ i, ∃ n, ∃ w ∈ S n, ⟪A i u, w⟫_ℂ ≠ 0) :
    ∃ n, ¬FiniteDimensional ℂ (S n) := by
  have he : Orthonormal ℂ (fun i => A i u) := by
    refine ⟨unit, ?_⟩
    intro i j h
    obtain ⟨W, a, b, hu, hab, ha, hb⟩ := shifts i j h
    exact separated W (A := A i) (B := A j) hu hu hab ha hb
  obtain ⟨n, hn⟩ := large_window he (S := fun n => (S n : Set H)) visible
  exact ⟨n, fun hd => hn (separable_of_finite (S n))⟩

end GravitationalClock.Shifts

#print axioms GravitationalClock.Shifts.separated
#print axioms GravitationalClock.Shifts.vanishes
#print axioms GravitationalClock.Shifts.countable_visible
#print axioms GravitationalClock.Shifts.large_window
#print axioms GravitationalClock.Shifts.infinite_window
