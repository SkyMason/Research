import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.LinearAlgebra.Eigenspace.Triangularizable
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Filter MeasureTheory
open scoped InnerProductSpace ComplexConjugate Topology

/-!
# The normalized area column and a finite clock window

This file proves an abstract conditional obstruction. The hypotheses include
a realized bounded moment identity for the tilt, closable density columns
and a clock symmetry. No separability or continuity in a pulse parameter
is assumed. Existence of a nonzero clock window is a separate question.
-/

set_option autoImplicit false
noncomputable section

namespace GravitationalClock.AreaTilt

variable {H F Ω : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F]
    [MeasurableSpace Ω] {μ : Measure Ω}

/-- The closed graphs may vary with the point. For a closable initial
operator one uses its graph closure here. The null set in 'represents' is
allowed to depend on the vector. -/
structure Column (μ : Measure Ω) (H F : Type*) [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [NormedAddCommGroup F] [InnerProductSpace ℂ F] where
  graph : Ω → Submodule ℂ (H × F)
  closed : ∀ᵐ y ∂μ, IsClosed (graph y : Set (H × F))
  vertical : ∀ᵐ y ∂μ, ∀ u : F, (0, u) ∈ graph y → u = 0
  rep : H → Ω → F
  represents : ∀ x : H, ∀ᵐ y ∂μ, (x, rep x y) ∈ graph y
  integrable : ∀ x : H, Integrable (fun y => ‖rep x y‖ ^ 2) μ
  normalized : ∀ x : H, (∫ y, ‖rep x y‖ ^ 2 ∂μ) = ‖x‖ ^ 2

/-- A bounded positive dipole weight after rescaling to the unit interval. -/
structure Weight (μ : Measure Ω) where
  g : Ω → ℝ
  bounds : ∀ᵐ y ∂μ, g y ∈ Set.Icc 0 1
  diffuse : ∀ r : ℝ, ∀ᵐ y ∂μ, g y ≠ r

/-- At degree n this gives the coefficients of (1 - (X-r)^2)^n X^k
applied to the moment sequence v. -/
def localize (v : ℕ → H) (r : ℝ) : ℕ → ℕ → H
  | 0, k => v k
  | n + 1, k =>
    (1 - (r : ℂ) ^ 2) • localize v r n k +
    (2 * (r : ℂ)) • localize v r n (k + 1) - localize v r n (k + 2)

theorem localize_graph {G : Submodule ℂ (H × F)}
    {v : ℕ → H} {u : F} {s : ℝ}
    (h : ∀ k : ℕ, (v k, (s : ℂ) ^ k • u) ∈ G)
    (r : ℝ) (n k : ℕ) :
    (localize v r n k, (((1 - (s - r)^2 : ℝ) : ℂ)^n * (s : ℂ)^k) • u) ∈ G := by
  induction n generalizing k with
  | zero => simpa [localize] using h k
  | succ n ih =>
    have hsum := G.sub_mem
      (G.add_mem (G.smul_mem (1 - (r : ℂ) ^ 2) (ih k))
        (G.smul_mem (2 * (r : ℂ)) (ih (k + 1)))) (ih (k + 2))
    rw [localize]
    simp only [Prod.smul_mk, Prod.mk_add_mk, Prod.mk_sub_mk, smul_smul,
      ← add_smul, ← sub_smul] at hsum
    have he :
        (1 - (r : ℂ)^2) * (((1 - (s-r)^2 : ℝ) : ℂ)^n * (s : ℂ)^k) +
        (2 * (r : ℂ)) * (((1 - (s-r)^2 : ℝ) : ℂ)^n * (s : ℂ)^(k+1)) -
        ((1 - (s-r)^2 : ℝ) : ℂ)^n * (s : ℂ)^(k+2) =
        ((1 - (s-r)^2 : ℝ) : ℂ)^(n+1) * (s : ℂ)^k := by
      push_cast
      ring
    rw [he] at hsum
    exact hsum

namespace Column

variable (C : Column μ H F) (w : Weight μ)

theorem agree {x : H} {f : Ω → F} (h : ∀ᵐ y ∂μ, (x, f y) ∈ C.graph y) :
    C.rep x =ᵐ[μ] f := by
  filter_upwards [h, C.represents x, C.vertical] with y hy hx hv
  apply sub_eq_zero.mp
  apply hv
  simpa using (C.graph y).sub_mem hx hy

theorem localized_values {v : ℕ → H}
    (h : ∀ᵐ y ∂μ, ∀ k : ℕ,
      (v k, (w.g y : ℂ)^k • C.rep (v 0) y) ∈ C.graph y)
    (r : ℝ) (n : ℕ) :
    ∀ᵐ y ∂μ, C.rep (localize v r n 0) y =
      (((1 - (w.g y-r)^2 : ℝ) : ℂ)^n) • C.rep (v 0) y := by
  apply C.agree
  filter_upwards [h] with y hy
  simpa using localize_graph hy r n 0



/-- Each fixed scalar threshold gives a norm limit of zero by the
column norm identity and dominated convergence. -/
theorem localize_tendsto {v : ℕ → H}
    (h : ∀ᵐ y ∂μ, ∀ k : ℕ,
      (v k, (w.g y : ℂ)^k • C.rep (v 0) y) ∈ C.graph y)
    (r : ℝ) (hr : r ∈ Set.Icc (0 : ℝ) 1) :
    Tendsto (fun n => localize v r n 0) atTop (𝓝 0) := by
  have hb : ∀ᵐ y ∂μ, 1 - (w.g y - r)^2 ∈ Set.Icc (0 : ℝ) 1 := by
    filter_upwards [w.bounds] with y hy
    have hle : -1 ≤ w.g y - r := by linarith [hr.2, hy.1]
    have hge : w.g y - r ≤ 1 := by linarith [hr.1, hy.2]
    constructor <;> nlinarith [sq_nonneg (w.g y - r)]
  let f : ℕ → Ω → ℝ := fun n y => ‖C.rep (localize v r n 0) y‖ ^ 2
  have hint : Tendsto (fun n => ∫ y, f n y ∂μ) atTop (𝓝 (∫ _ : Ω, (0 : ℝ) ∂μ)) := by
    apply tendsto_integral_of_dominated_convergence
      (F := f) (f := fun _ : Ω => (0 : ℝ)) (fun y => ‖C.rep (v 0) y‖ ^ 2)
      (fun n => (C.integrable _).aestronglyMeasurable) (C.integrable (v 0))
    · intro n
      filter_upwards [hb, C.localized_values w h r n] with y hy he
      dsimp [f]
      rw [abs_of_nonneg (sq_nonneg _), he, norm_smul, norm_pow,
        Complex.norm_real, Real.norm_of_nonneg hy.1]
      have hh : (1 - (w.g y-r)^2)^n * ‖C.rep (v 0) y‖ ≤ ‖C.rep (v 0) y‖ :=
        mul_le_of_le_one_left (norm_nonneg _) (pow_le_one₀ hy.1 hy.2)
      exact pow_le_pow_left₀ (mul_nonneg (pow_nonneg hy.1 _) (norm_nonneg _)) hh _
    · have ha := ae_all_iff.mpr (C.localized_values w h r)
      filter_upwards [hb, ha, w.diffuse r] with y hy he hn
      have hlt : 1 - (w.g y-r)^2 < 1 := by
        linarith [sq_pos_of_ne_zero (sub_ne_zero.mpr hn)]
      have ht := tendsto_pow_atTop_nhds_zero_of_lt_one hy.1 hlt
      have htt := (ht.mul_const ‖C.rep (v 0) y‖).pow 2
      simp only [zero_mul, zero_pow (by decide : 2 ≠ 0)] at htt
      simpa only [f, he, norm_smul, norm_pow, Complex.norm_real,
        Real.norm_of_nonneg hy.1] using htt
  simp only [f, C.normalized, integral_zero] at hint
  have hs := (Real.continuous_sqrt.tendsto _).comp hint
  rw [tendsto_zero_iff_norm_tendsto_zero]
  simpa only [Function.comp_def, Real.sqrt_sq (norm_nonneg _), Real.sqrt_zero] using hs

/-- The threshold may now be selected separately at each point.
The common conull set was taken only over the countable moments. -/
theorem moments_force_zero {v : ℕ → H}
    (h : ∀ᵐ y ∂μ, ∀ k : ℕ,
      (v k, (w.g y : ℂ)^k • C.rep (v 0) y) ∈ C.graph y) :
    v 0 = 0 := by
  have ha : ∀ᵐ y ∂μ, C.rep (v 0) y = 0 := by
    filter_upwards [h, w.bounds, C.closed, C.vertical] with y hy hb hc hv
    apply hv
    have ht := C.localize_tendsto w h _ hb
    have hl := ht.prodMk_nhds (tendsto_const_nhds (x := C.rep (v 0) y))
    apply hc.mem_of_tendsto hl
    exact Eventually.of_forall fun n => by simpa using localize_graph hy (w.g y) n 0
  have hi : (∫ y, ‖C.rep (v 0) y‖ ^ 2 ∂μ) = 0 := by
    have he : (fun y => ‖C.rep (v 0) y‖ ^ 2) =ᵐ[μ] (fun _ => (0 : ℝ)) := by
      filter_upwards [ha] with y hy
      simp [hy]
    rw [integral_congr_ae he, integral_zero]
  rw [C.normalized, sq_eq_zero_iff, norm_eq_zero] at hi
  exact hi

end Column

/-- The bounded tilt identity in factored, weak form. For the normalized
area moment Z, take B=Z^(-1/2). Only injectivity of the factor is needed
in this factored formulation. -/
def defect (C : Column μ H F) (w : Weight μ) (Z B : H →L[ℂ] H)
    (x : H) (y : Ω) : F :=
  C.rep (B (Z x)) y - (w.g y : ℂ) • C.rep (B x) y

structure Tilt (C : Column μ H F) (w : Weight μ) (S : H ≃ₗᵢ[ℂ] H)
    (Z B : H →L[ℂ] H) : Prop where
  injective : Function.Injective B
  integrable : ∀ x, Integrable (fun y => ‖defect C w Z B x y‖^2) μ
  identity : ∀ x u, ⟪u, S (Z (S.symm x)) - Z x⟫_ℂ =
    ∫ y, ⟪defect C w Z B u y, defect C w Z B x y⟫_ℂ ∂μ

namespace Tilt

variable {C : Column μ H F} {w : Weight μ}
    {S : H ≃ₗᵢ[ℂ] H} {Z B : H →L[ℂ] H} (d : Tilt C w S Z B)
include d

/-- Vanishing of the diagonal deficit on an eigenvector. -/
theorem defect_zero {x : H} {z : ℂ} (hx : S x = z • x) :
    ∀ᵐ y ∂μ, defect C w Z B x y = 0 := by
  by_cases hv : x = 0
  · subst x
    have hr : ∀ᵐ y ∂μ, C.rep 0 y = 0 := by
      filter_upwards [C.represents 0, C.vertical] with y hy hy'
      exact hy' _ hy
    filter_upwards [hr] with y hy
    simp [defect, hy]
  have hn : ‖z‖ = 1 := by
    have hh := S.norm_map x
    rw [hx, norm_smul] at hh
    exact (mul_right_cancel₀ (norm_ne_zero_iff.mpr hv) (hh.trans (one_mul ‖x‖).symm))
  have hs : S.symm x = z⁻¹ • x := by
    apply S.injective
    rw [S.apply_symm_apply, map_smul, hx, inv_smul_smul₀]
    intro hz
    simp [hz] at hn
  have hh : ⟪x, S (Z (S.symm x)) - Z x⟫_ℂ = 0 := by
    rw [inner_sub_right, sub_eq_zero]
    have h := S.inner_map_map (S.symm x) (Z (S.symm x))
    rw [S.apply_symm_apply] at h
    rw [h, hs, map_smul, inner_smul_left, inner_smul_right, ← mul_assoc]
    have hi : conj z⁻¹ * z⁻¹ = 1 := by
      rw [Complex.conj_mul', norm_inv, hn]
      norm_num
    rw [hi, one_mul]
  have hi : (∫ y, ‖defect C w Z B x y‖^2 ∂μ) = 0 := by
    rw [d.identity] at hh
    simp only [inner_self_eq_norm_sq_to_K] at hh
    have hcc := integral_complex_ofReal (μ := μ)
      (f := fun y => ‖defect C w Z B x y‖ ^ 2)
    simp only [Complex.ofReal_pow] at hcc
    exact Complex.ofReal_eq_zero.mp (hcc.symm.trans hh)
  have ha := (integral_eq_zero_iff_of_nonneg_ae
    (ae_of_all μ fun _ => sq_nonneg _) (d.integrable x)).mp hi
  filter_upwards [ha] with y hy
  simpa using hy


/-- A zero deficit forces the eigenspace to be preserved by Z. -/
theorem eigen_step {x : H} {z : ℂ} (hx : S x = z • x) :
    S (Z x) = z • Z x := by
  have hv : S (S x) = z • S x := by rw [hx, map_smul, hx]
  have ht : S (Z (S.symm (S x))) - Z (S x) = 0 := by
    apply ext_inner_left ℂ
    intro u
    rw [d.identity, inner_zero_right]
    have he : (fun y => ⟪defect C w Z B u y, defect C w Z B (S x) y⟫_ℂ)
        =ᵐ[μ] (fun _ => (0 : ℂ)) := by
      filter_upwards [d.defect_zero hv] with y hy
      simp [hy]
    rw [integral_congr_ae he, integral_zero]
  rw [S.symm_apply_apply, hx, map_smul, sub_eq_zero] at ht
  exact ht

/-- An eigenvector would supply a sequence of moments concentrated at
the value of the diffuse weight. -/
theorem eigen_moments {x : H} {z : ℂ} (hx : S x = z • x) :
    ∀ k : ℕ, S ((Z ^ k) x) = z • (Z ^ k) x ∧
      ∀ᵐ y ∂μ, C.rep (B ((Z ^ k) x)) y = (w.g y : ℂ)^k • C.rep (B x) y := by
  intro k
  induction k with
  | zero => simp [hx]
  | succ k ih =>
    rw [pow_succ']
    constructor
    · exact d.eigen_step ih.1
    · filter_upwards [ih.2, d.defect_zero ih.1] with y hy hz
      change C.rep (B (Z ((Z^k) x))) y = _
      unfold defect at hz
      rw [sub_eq_zero] at hz
      rw [hz, hy, smul_smul, pow_succ']

theorem no_eigenvector {x : H} {z : ℂ} (hx : S x = z • x) : x = 0 := by
  let v := fun n : ℕ => B ((Z ^ n) x)
  have ha : ∀ᵐ y ∂μ, ∀ k : ℕ,
      (v k, (w.g y : ℂ)^k • C.rep (v 0) y) ∈ C.graph y := by
    refine ae_all_iff.mpr ?_
    intro k
    filter_upwards [C.represents (v k), (d.eigen_moments hx k).2] with y hy he
    have hv : v 0 = B x := by simp [v]
    rw [hv, ← he]
    exact hy
  have hz := C.moments_force_zero w ha
  apply d.injective
  simpa [v] using hz

/-- S R = R T is the algebraic action of the shear. A finite clock
space invariant under T must be zero, even if R moves it. -/
theorem infinite_if_nonzero {R : H ≃ₗᵢ[ℂ] H} {T : H →L[ℂ] H}
    (shear : ∀ x : H, S (R x) = R (T x)) {W : Submodule ℂ H}
    (invariant : ∀ x ∈ W, T x ∈ W) {x : H} (accepted : x ∈ W)
    (nonzero : x ≠ 0) : ¬FiniteDimensional ℂ W := by
  intro hfin
  let f : Module.End ℂ W := T.toLinearMap.restrict invariant
  let _ : Nontrivial W :=
    ⟨⟨⟨x, accepted⟩, 0, fun h => nonzero (congrArg Subtype.val h)⟩⟩
  obtain ⟨z, hz⟩ := Module.End.exists_eigenvalue f
  obtain ⟨v, hv⟩ := hz.exists_hasEigenvector
  have ht : T v.val = z • v.val := congrArg Subtype.val hv.apply_eq_smul
  have he : S (R v.val) = z • R v.val := by rw [shear, ht, map_smul]
  have h0 := d.no_eigenvector he
  apply hv.2
  apply Subtype.ext
  apply R.injective
  simpa using h0

end Tilt

/-! ## From two bounded moments to the factored identity -/

def kernel (C : Column μ H F) (w : Weight μ) (n : ℕ) (u x : H) (y : Ω) : ℂ :=
  (w.g y : ℂ)^n * ⟪C.rep u y, C.rep x y⟫_ℂ

/-- 'zero', 'one' and 'two' express the column moments weakly. 'B' plays
the role of the inverse square root of Z. 'translation' is the single
additional bounded covariance identity under test. -/
structure Moments (C : Column μ H F) (w : Weight μ) (S : H ≃ₗᵢ[ℂ] H)
    (Z Z₂ B : H →L[ℂ] H) : Prop where
  weight_measurable : AEStronglyMeasurable w.g μ
  rep_measurable : ∀ u, AEStronglyMeasurable (C.rep u) μ
  zero : ∀ u x, (∫ y, kernel C w 0 u x y ∂μ) = ⟪u, x⟫_ℂ
  one : ∀ u x, (∫ y, kernel C w 1 u x y ∂μ) = ⟪u, Z x⟫_ℂ
  two : ∀ u x, (∫ y, kernel C w 2 u x y ∂μ) = ⟪u, Z₂ x⟫_ℂ
  symmetric : ∀ u x, ⟪B u, x⟫_ℂ = ⟪u, B x⟫_ℂ
  commute : ∀ x, B (Z x) = Z (B x)
  inverse : ∀ x, B (B (Z x)) = x
  translation : ∀ x, S (Z (S.symm x)) = B (Z₂ (B x))

theorem defect_pair (C : Column μ H F) (w : Weight μ) (Z B : H →L[ℂ] H)
    (u x : H) (y : Ω) :
    ⟪defect C w Z B u y, defect C w Z B x y⟫_ℂ =
      kernel C w 0 (B (Z u)) (B (Z x)) y -
      kernel C w 1 (B (Z u)) (B x) y -
      (kernel C w 1 (B u) (B (Z x)) y -
      kernel C w 2 (B u) (B x) y) := by
  simp only [defect, kernel, inner_sub_left, inner_sub_right,
    inner_smul_left, inner_smul_right, Complex.conj_ofReal, pow_zero, pow_one]
  ring

namespace Moments

variable {C : Column μ H F} {w : Weight μ}
    {S : H ≃ₗᵢ[ℂ] H} {Z Z₂ B : H →L[ℂ] H} (m : Moments C w S Z Z₂ B)
include m

theorem kernel_integrable (n : ℕ) (u x : H) : Integrable (kernel C w n u x) μ := by
  have hi := (C.integrable u).add (C.integrable x)
  refine hi.mono' ?_ ?_
  · have ha := (Complex.continuous_ofReal.comp_aestronglyMeasurable m.weight_measurable).pow n
    have hb := (continuous_fst.inner continuous_snd :
      Continuous (fun z : F × F => ⟪z.1, z.2⟫_ℂ)).comp_aestronglyMeasurable
        ((m.rep_measurable u).prodMk (m.rep_measurable x))
    exact ha.mul hb
  · filter_upwards [w.bounds] with y hy
    change ‖kernel C w n u x y‖ ≤ ‖C.rep u y‖ ^ 2 + ‖C.rep x y‖ ^ 2
    rw [kernel, norm_mul, norm_pow, Complex.norm_real, Real.norm_of_nonneg hy.1]
    apply le_trans (mul_le_of_le_one_left (norm_nonneg _) (pow_le_one₀ hy.1 hy.2))
    apply le_trans (norm_inner_le_norm _ _)
    nlinarith [sq_nonneg (‖C.rep u y‖ - ‖C.rep x y‖)]

theorem factored : Tilt C w S Z B where
  injective := by
    intro x y h
    have hx := m.inverse x
    have hy := m.inverse y
    rw [m.commute, h] at hx
    rw [m.commute] at hy
    exact hx.symm.trans hy
  integrable := by
    intro x
    have hint : Integrable
        (fun y => ⟪defect C w Z B x y, defect C w Z B x y⟫_ℂ) μ := by
      simp only [defect_pair]
      exact ((m.kernel_integrable _ _ _).sub (m.kernel_integrable _ _ _)).sub
        ((m.kernel_integrable _ _ _).sub (m.kernel_integrable _ _ _))
    have hr := hint.re
    simp only [inner_self_eq_norm_sq] at hr
    exact hr
  identity := by
    intro x u
    simp only [defect_pair]
    have ha : Integrable (fun y => kernel C w 0 (B (Z u)) (B (Z x)) y -
        kernel C w 1 (B (Z u)) (B x) y) μ :=
      (m.kernel_integrable _ _ _).sub (m.kernel_integrable _ _ _)
    have hb : Integrable (fun y => kernel C w 1 (B u) (B (Z x)) y -
        kernel C w 2 (B u) (B x) y) μ :=
      (m.kernel_integrable _ _ _).sub (m.kernel_integrable _ _ _)
    rw [integral_sub ha hb,
        integral_sub (m.kernel_integrable _ _ _) (m.kernel_integrable _ _ _),
        integral_sub (m.kernel_integrable _ _ _) (m.kernel_integrable _ _ _)]
    rw [m.zero, m.one, m.one, m.two, m.translation, inner_sub_right,
        m.commute x, sub_self, m.symmetric, m.symmetric, ← m.commute x,
        ← m.commute (Z x), m.inverse]
    ring

theorem no_eigenvector {x : H} {z : ℂ} (hx : S x = z • x) : x = 0 :=
  m.factored.no_eigenvector hx

theorem infinite_if_nonzero {R : H ≃ₗᵢ[ℂ] H} {T : H →L[ℂ] H}
    (shear : ∀ x : H, S (R x) = R (T x)) {W : Submodule ℂ H}
    (invariant : ∀ x ∈ W, T x ∈ W) {x : H} (accepted : x ∈ W)
    (nonzero : x ≠ 0) : ¬FiniteDimensional ℂ W :=
  m.factored.infinite_if_nonzero shear invariant accepted nonzero

end Moments
end GravitationalClock.AreaTilt

#print axioms GravitationalClock.AreaTilt.Column.moments_force_zero
#print axioms GravitationalClock.AreaTilt.Tilt.no_eigenvector
#print axioms GravitationalClock.AreaTilt.Tilt.infinite_if_nonzero
#print axioms GravitationalClock.AreaTilt.Moments.factored
#print axioms GravitationalClock.AreaTilt.Moments.no_eigenvector
#print axioms GravitationalClock.AreaTilt.Moments.infinite_if_nonzero
