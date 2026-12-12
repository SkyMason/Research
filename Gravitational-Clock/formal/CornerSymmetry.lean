import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Complex
import Mathlib.LinearAlgebra.Eigenspace.Triangularizable
import Mathlib.MeasureTheory.Function.LpSpace.Basic
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# A weak symmetry test for finite clock windows

The result is conditional. Its hypotheses include an identity of realized
operators on dense test sets. The integrated version also uses variational
and spectral data. It does not construct the unbounded focusing field or
produce a nonzero state of finite cost.
-/

set_option autoImplicit false

open Filter MeasureTheory
open scoped InnerProductSpace ComplexConjugate Topology
namespace GravitationalClock

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {Ω S : Type*} [MeasurableSpace Ω] [MeasurableSpace S]
variable {F : Type*} [AddCommGroup F] [Module ℂ F]
variable {μ : Measure Ω} {ν : Measure S}

/-- For J = (1 + X)⁻¹ one has X J v = v - J v. The identity here needs
no assumption that applying C to J v stays in the domain of X. -/
theorem commute_of_dense_imaginary_test
    {C J : H →L[ℂ] H} (hC : C.toLinearMap.IsSymmetric)
    (hJ : J.toLinearMap.IsSymmetric)
    {D : Set H} (hd : Dense D)
    (test : ∀ v ∈ D, (⟪C (J v), v - J v⟫_ℂ).im = 0) :
    Commute C J := by
  have hr : Set.EqOn (fun v => (⟪C (J v), v⟫_ℂ).im) (fun _ => (0 : ℝ)) D := by
    intro v hv
    have hself : (⟪C (J v), J v⟫_ℂ).im = 0 :=
      Complex.conj_eq_iff_im.mp (hC.conj_inner_sym (J v) (J v))
    have h := test v hv
    rw [inner_sub_right, Complex.sub_im, hself, sub_zero] at h
    exact h
  have hall : ∀ v : H, (⟪C (J v), v⟫_ℂ).im = 0 := by
    have hc := hr.closure
      (Complex.continuous_im.comp ((C.continuous.comp J.continuous).inner continuous_id))
      continuous_const
    exact fun v => hc (hd v)
  have hs : (C * J).toLinearMap.IsSymmetric :=
    (LinearMap.isSymmetric_iff_inner_map_self_real _).mpr fun v =>
      Complex.conj_eq_iff_im.mpr (hall v)
  show C * J = J * C
  ext v
  apply ext_inner_right ℂ
  intro u
  change ⟪C (J v), u⟫_ℂ = ⟪J (C v), u⟫_ℂ
  calc
    _ = ⟪v, C (J u)⟫_ℂ := hs v u
    _ = ⟪C v, J u⟫_ℂ := (hC v (J u)).symm
    _ = ⟪J (C v), u⟫_ℂ := (hJ (C v) u).symm

/-- Weak convergence of bounded operators in matrix elements. -/
def WeakLimit (B : ℕ → H →L[ℂ] H) (T : H →L[ℂ] H) : Prop :=
  ∀ x y, Tendsto (fun n => ⟪x, B n y⟫_ℂ) atTop (𝓝 ⟪x, T y⟫_ℂ)

/-- The commutant is closed in the weak operator topology. -/
theorem commute_weak_limit {C T : H →L[ℂ] H} {B : ℕ → H →L[ℂ] H}
    (hC : C.toLinearMap.IsSymmetric) (hc : ∀ n, Commute C (B n))
    (hlim : WeakLimit B T) : Commute C T := by
  show C * T = T * C
  ext y
  apply ext_inner_left ℂ
  intro x
  have hseq : (fun n => ⟪C x, B n y⟫_ℂ) = fun n => ⟪x, B n (C y)⟫_ℂ := by
    funext n
    calc
      _ = ⟪x, C (B n y)⟫_ℂ := hC x (B n y)
      _ = _ := by
        change ⟪x, (C * B n) y⟫_ℂ = ⟪x, (B n * C) y⟫_ℂ
        rw [(hc n).eq]
  have h := hlim (C x) y
  rw [hseq] at h
  calc
    _ = ⟪C x, T y⟫_ℂ := (hC x (T y)).symm
    _ = _ := tendsto_nhds_unique h (hlim x (C y))

theorem commute_polynomial {C T : H →L[ℂ] H} (hc : Commute C T)
    (p : Polynomial ℂ) : Commute C (Polynomial.aeval T p) := by
  induction p using Polynomial.induction_on with
  | C a =>
    rw [Polynomial.aeval_C]
    exact (Algebra.commutes a C).symm
  | add p q hp hq =>
    rw [map_add]
    exact hp.add_right hq
  | monomial n a _ =>
    rw [map_mul, map_pow, Polynomial.aeval_C, Polynomial.aeval_X]
    have h : Commute C (algebraMap ℂ (H →L[ℂ] H) a) := (Algebra.commutes a C).symm
    exact h.mul_right (hc.pow_right _)

/-- An invariant nonzero finite-dimensional range gives an eigenvector. -/
theorem infinite_range_of_commute {C P : H →L[ℂ] H}
    (hc : Commute C P)
    (he : ∀ (z : ℂ) (v : H), C v = z • v → v = 0)
    {ψ : H} (hs : P ψ ≠ 0) :
    ¬FiniteDimensional ℂ (LinearMap.range P.toLinearMap) := by
  intro hfin
  let W := LinearMap.range P.toLinearMap
  have hW : ∀ v ∈ W, C.toLinearMap v ∈ W := by
    rintro _ ⟨u, rfl⟩
    exact ⟨C u, congrArg (fun (B : H →L[ℂ] H) => B u) hc.eq.symm⟩
  let f : Module.End ℂ W := C.toLinearMap.restrict hW
  let _ : Nontrivial W :=
    ⟨⟨⟨P ψ, ψ, rfl⟩, 0, fun h => hs (congrArg Subtype.val h)⟩⟩
  obtain ⟨z, hz⟩ := Module.End.exists_eigenvalue f
  obtain ⟨u, hu⟩ := hz.exists_hasEigenvector
  apply hu.2
  exact Subtype.ext (he z u.val (congrArg Subtype.val hu.apply_eq_smul))

/-- Every level set of the cosine of a diffuse coordinate has measure zero. -/
theorem ae_ne_cos {h : Ω → ℝ} (diffuse : ∀ t, ∀ᵐ x ∂μ, h x ≠ t)
    (z : ℂ) : ∀ᵐ x ∂μ, (Real.cos (h x) : ℂ) ≠ z := by
  by_cases hz : ∃ t : ℝ, (Real.cos t : ℂ) = z
  · obtain ⟨t, rfl⟩ := hz
    have hplus : ∀ᵐ x ∂μ, ∀ k : ℤ, h x ≠ 2 * k * Real.pi + t :=
      ae_all_iff.mpr fun _ => diffuse _
    have hminus : ∀ᵐ x ∂μ, ∀ k : ℤ, h x ≠ 2 * k * Real.pi - t :=
      ae_all_iff.mpr fun _ => diffuse _
    filter_upwards [hplus, hminus] with x hp hm heq
    obtain ⟨k, hk | hk⟩ := Real.cos_eq_cos_iff.mp (Complex.ofReal_inj.mp heq).symm
    · exact hp k hk
    · exact hm k hk
  · exact Eventually.of_forall fun x heq => hz ⟨h x, heq⟩

/-- Representatives in a vector-valued configuration space. Only scalar
multiplication and separation at zero are required of the representatives. -/
structure CosineRepresentation (C : H →L[ℂ] H)
    (μ : Measure Ω) (F : Type*) [AddCommGroup F] [Module ℂ F] where
  h : Ω → ℝ
  diffuse : ∀ t, ∀ᵐ x ∂μ, h x ≠ t
  rep : H → Ω → F
  faithful : ∀ v, (∀ᵐ x ∂μ, rep v x = 0) → v = 0
  scalar : ∀ (z : ℂ) v, ∀ᵐ x ∂μ, rep (z • v) x = z • rep v x
  action : ∀ v, ∀ᵐ x ∂μ, rep (C v) x = (Real.cos (h x) : ℂ) • rep v x

theorem CosineRepresentation.noEigenvector {C : H →L[ℂ] H}
    (r : CosineRepresentation C μ F)
    (z : ℂ) (v : H) (he : C v = z • v) : v = 0 := by
  apply r.faithful v
  filter_upwards [r.action v, r.scalar z v, ae_ne_cos r.diffuse z] with x h1 h2 hn
  have hm : ((Real.cos (r.h x) : ℂ) - z) • r.rep v x = 0 := by
    rw [sub_smul, ← h1, he, h2, sub_self]
  exact (smul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr hn)

/-- A nonzero window cannot have finite rank under the stated operator tests.
The polynomial approximation is an explicit hypothesis on the window.
The test sets may change with the approximating resolvent. -/
theorem infinite_window
    {C T P : H →L[ℂ] H} {J : ℕ → H →L[ℂ] H} {D : ℕ → Set H}
    (r : CosineRepresentation C μ F)
    (hC : C.toLinearMap.IsSymmetric)
    (hJ : ∀ n, (J n).toLinearMap.IsSymmetric)
    (hd : ∀ n, Dense (D n))
    (test : ∀ n v, v ∈ D n → (⟪C (J n v), v - J n v⟫_ℂ).im = 0)
    (hl : WeakLimit J T)
    (hp : ∃ p : ℕ → Polynomial ℂ, WeakLimit (fun n => Polynomial.aeval T (p n)) P)
    {ψ : H} (survives : P ψ ≠ 0) :
    ¬FiniteDimensional ℂ (LinearMap.range P.toLinearMap) := by
  obtain ⟨p, hp⟩ := hp
  have ht := commute_weak_limit hC
    (fun n => commute_of_dense_imaginary_test hC (hJ n) (hd n) (test n)) hl
  exact infinite_range_of_commute
    (commute_weak_limit hC (fun n => commute_polynomial ht (p n)) hp)
    r.noEigenvector survives

/-! ## Integrated rows and the variational identity -/
open scoped ENNReal

/-- The index s can comprise both angle and time. The input weights Y need
only be defined correctly on start. Values outside start play no role.
The polynomials approximate the positive exponential in resolvent variables. -/
structure Rows (S H : Type*) [NormedAddCommGroup H] [InnerProductSpace ℂ H] where
  start : Set H
  Y : S → H → H
  J : S → H →L[ℂ] H
  p : ℕ → S → Polynomial ℂ

namespace Rows

noncomputable def row (r : Rows S H) (n : ℕ) (s : S) (x : H) : H :=
  Polynomial.aeval (r.J s) (r.p n s) (r.Y s x)

noncomputable def energy (r : Rows S H) (ν : Measure S) (x : H) : ℝ≥0∞ :=
  ⨆ n : ℕ, ∫⁻ s, ENNReal.ofReal (‖r.row n s x‖ ^ 2) ∂ν

def domain (r : Rows S H) (ν : Measure S) : Set H :=
  {x | x ∈ r.start ∧ r.energy ν x < ⊤}

/-- Variational identity for the resolvent of a closed form extended by zero
on the orthogonal complement of the closure of the form domain. -/
structure Resolves (r : Rows S H) (ν : Measure S) (T : H →L[ℂ] H) : Prop where
  lands : ∀ x, T x ∈ r.domain ν
  pairing : ∀ x y, x ∈ r.domain ν →
    Tendsto (fun n => ⟪x, T y⟫_ℂ +
      ∫ s, ⟪r.row n s x, r.row n s (T y)⟫_ℂ ∂ν) atTop (𝓝 ⟪x, y⟫_ℂ)

/-- Local hypotheses. The imaginary-part identity only needs a dense family
at almost every s. No joint core or invariant domain of an unbounded operator
is assumed for the tests. -/
structure Tests (r : Rows S H) (ν : Measure S) (C : H →L[ℂ] H) : Prop where
  symmetric : C.toLinearMap.IsSymmetric
  contracts : ∀ x, ‖C x‖ ≤ ‖x‖
  initial : ∀ x ∈ r.start, C x ∈ r.start
  weights : ∀ x ∈ r.start, ∀ᵐ s ∂ν, r.Y s (C x) = C (r.Y s x)
  localTest : ∀ᵐ s ∂ν, (r.J s).toLinearMap.IsSymmetric ∧
    ∃ D : Set H, Dense D ∧
      ∀ v ∈ D, (⟪C (r.J s v), v - r.J s v⟫_ℂ).im = 0

variable {r : Rows S H} {C T : H →L[ℂ] H}

/-- Symmetry of the extended resolvent follows from the variational identity. -/
theorem Resolves.symmetric (ht : r.Resolves ν T) : T.toLinearMap.IsSymmetric := by
  intro u v
  have h := ht.pairing (T u) v (ht.lands u)
  have h' := (Complex.continuous_conj.tendsto _).comp (ht.pairing (T v) u (ht.lands v))
  rw [inner_conj_symm] at h'
  apply tendsto_nhds_unique h
  refine h'.congr' (Eventually.of_forall fun n => ?_)
  simp only [Function.comp_apply, map_add, inner_conj_symm, ← integral_conj]

theorem Tests.row_commutes (h : r.Tests ν C) (x : H) (hx : x ∈ r.start) :
    ∀ᵐ s ∂ν, ∀ n, r.row n s (C x) = C (r.row n s x) := by
  filter_upwards [h.localTest, h.weights x hx] with s hs hw
  obtain ⟨hsym, D, hd, hid⟩ := hs
  have commute := commute_of_dense_imaginary_test h.symmetric hsym hd hid
  intro n
  unfold row
  rw [hw]
  exact congrArg (fun (A : H →L[ℂ] H) => A (r.Y s x))
    (commute_polynomial commute (r.p n s)).eq.symm

theorem Tests.domain_invariant (h : r.Tests ν C) (x : H) (hx : x ∈ r.domain ν) :
    C x ∈ r.domain ν := by
  refine ⟨h.initial x hx.1, lt_of_le_of_lt ?_ hx.2⟩
  unfold energy
  apply iSup_mono
  intro n
  apply lintegral_mono_ae
  filter_upwards [h.row_commutes x hx.1] with s hs
  rw [hs n]
  exact ENNReal.ofReal_le_ofReal (pow_le_pow_left₀ (norm_nonneg _) (h.contracts _) 2)

theorem Tests.transfer (h : r.Tests ν C) (ht : r.Resolves ν T) : Commute C T := by
  have hx : ∀ u v : H, ⟪C (T u), v⟫_ℂ = ⟪u, C (T v)⟫_ℂ := by
    intro u v
    have hu := h.domain_invariant (T u) (ht.lands u)
    have hv := h.domain_invariant (T v) (ht.lands v)
    have ha := ht.pairing (C (T u)) v hu
    have hb := (Complex.continuous_conj.tendsto _).comp (ht.pairing (C (T v)) u hv)
    rw [inner_conj_symm] at hb
    apply tendsto_nhds_unique ha
    refine hb.congr' (Eventually.of_forall fun n => ?_)
    simp only [Function.comp_apply, map_add, inner_conj_symm, ← integral_conj]
    congr 1
    · exact (h.symmetric (T u) (T v)).symm
    · apply integral_congr_ae
      filter_upwards [h.row_commutes (T u) (ht.lands u).1,
        h.row_commutes (T v) (ht.lands v).1] with s h1 h2
      rw [h1 n, h2 n]
      exact (h.symmetric _ _).symm
  show C * T = T * C
  ext u
  apply ext_inner_right ℂ
  intro v
  calc
    _ = ⟪u, C (T v)⟫_ℂ := hx u v
    _ = ⟪C u, T v⟫_ℂ := (h.symmetric u (T v)).symm
    _ = _ := (ht.symmetric (C u) v).symm

end Rows
/-! ## Spectral support and invariant subspaces -/

/-- A bound on all moments of a finite positive measure detects its upper
support, including an atom at the threshold. -/
theorem support_of_moments {μ : Measure ℝ} [IsFiniteMeasure μ]
    (hpos : ∀ᵐ x ∂μ, 0 ≤ x)
    (hi : ∀ n : ℕ, Integrable (fun x => x ^ n) μ)
    {r M : ℝ} (hr : 0 < r)
    (hb : ∀ n : ℕ, (∫ x, x ^ n ∂μ) ≤ M * r ^ n) :
    ∀ᵐ x ∂μ, x ≤ r := by
  have hq : ∀ q : ℚ, ∀ᵐ x ∂μ, r < (q : ℝ) → x ≤ (q : ℝ) := by
    intro q
    by_cases hrq : r < (q : ℝ)
    · have hzero : μ (Set.Ioi (q : ℝ)) = 0 := by
        by_contra hn
        have hm : 0 < μ.real (Set.Ioi (q : ℝ)) :=
          ENNReal.toReal_pos hn (measure_ne_top μ _)
        obtain ⟨n, hn'⟩ := pow_unbounded_of_one_lt (M / μ.real (Set.Ioi (q : ℝ)))
          ((one_lt_div hr).mpr hrq)
        rw [div_pow, div_lt_div_iff₀ hm (pow_pos hr n), mul_comm _ (μ.real _)] at hn'
        apply (not_le_of_gt hn')
        calc
          _ = ∫ _ in Set.Ioi (q : ℝ), (q : ℝ) ^ n ∂μ := by
            rw [setIntegral_const, smul_eq_mul]
          _ ≤ ∫ x in Set.Ioi (q : ℝ), x ^ n ∂μ := by
            apply setIntegral_mono_on (integrable_const _).integrableOn (hi n).integrableOn
              measurableSet_Ioi
            exact fun x hx => pow_le_pow_left₀ (le_of_lt (hr.trans hrq))
              (le_of_lt (Set.mem_Ioi.mp hx)) n
          _ ≤ ∫ x, x ^ n ∂μ := setIntegral_le_integral (hi n)
            (hpos.mono fun x h => pow_nonneg h n)
          _ ≤ _ := hb n
      rw [ae_iff]
      simp only [hrq, true_implies, not_le]
      exact hzero
    · exact Eventually.of_forall fun _ hx => (hrq hx).elim
  filter_upwards [ae_all_iff.mpr hq] with x hx
  by_contra hn
  obtain ⟨q, hrq, hqx⟩ := exists_rat_btwn (lt_of_not_ge hn)
  exact (not_le_of_gt hqx) (hx q hrq)

/-- Scalar spectral laws of (1 - T)^2, where T is the extended positive
resolvent. The window includes the upper endpoint r. -/
structure Window (T : H →L[ℂ] H) (W : Submodule ℂ H) (r : ℝ) where
  pos : 0 < r
  law : H → Measure ℝ
  finite : ∀ u, IsFiniteMeasure (law u)
  nonneg : ∀ u, ∀ᵐ x ∂law u, 0 ≤ x
  integrable : ∀ u (n : ℕ), Integrable (fun x => x ^ n) (law u)
  moments : ∀ u (n : ℕ), ‖((1 - T)^n) u‖^2 = ∫ x, x ^ n ∂law u
  mem : ∀ u, u ∈ W ↔ ∀ᵐ x ∂law u, x ≤ r

theorem Window.invariant {T C : H →L[ℂ] H} {W : Submodule ℂ H} {r : ℝ}
    (w : Window T W r) (hc : Commute C T) (hbound : ∀ v, ‖C v‖ ≤ ‖v‖) :
    ∀ x ∈ W, C x ∈ W := by
  intro x hx
  let _ := w.finite x
  let _ := w.finite (C x)
  apply (w.mem (C x)).mpr
  apply support_of_moments (w.nonneg (C x)) (w.integrable (C x)) (M := (w.law x).real Set.univ)
    w.pos
  intro n
  have he : ((1 - T)^n) (C x) = C (((1 - T)^n) x) :=
    congrArg (fun (A : H →L[ℂ] H) => A x)
      (((Commute.one_right C).sub_right hc).pow_right n).eq.symm
  calc
    _ = ‖((1 - T)^n) (C x)‖^2 := (w.moments _ _).symm
    _ ≤ ‖((1 - T)^n) x‖^2 := by
      rw [he]
      exact pow_le_pow_left₀ (norm_nonneg _) (hbound _) _
    _ = ∫ t, t ^ n ∂w.law x := w.moments _ _
    _ ≤ ∫ _ : ℝ, r ^ n ∂w.law x := by
      apply integral_mono_ae (w.integrable x n) (integrable_const _)
      filter_upwards [w.nonneg x, (w.mem x).mp hx] with t ht0 ht
      exact pow_le_pow_left₀ ht0 ht n
    _ = _ := by rw [integral_const, smul_eq_mul]

/-- Conditional obstruction to finite rank for an integrated clock. Only the
local imaginary-part identity, the variational and spectral data, and a
surviving vector are used in addition to the coordinate and weight hypotheses.
The initial set and the finite-energy domain need not be dense. -/
theorem infinite_integrated_window
    {C T : H →L[ℂ] H} {rows : Rows S H} {W : Submodule ℂ H} {r : ℝ}
    (coord : CosineRepresentation C μ F)
    (tests : rows.Tests ν C) (variational : rows.Resolves ν T)
    (w : Window T W r)
    {ψ : H} (survives : ψ ∈ W) (nonzero : ψ ≠ 0) :
    ¬FiniteDimensional ℂ W := by
  intro hfinite
  have inv := w.invariant (tests.transfer variational) tests.contracts
  let f : Module.End ℂ W := C.toLinearMap.restrict (p := W) (q := W) inv
  let _ : Nontrivial W :=
    ⟨⟨⟨ψ, survives⟩, 0, fun h => nonzero (congrArg Subtype.val h)⟩⟩
  obtain ⟨z, hz⟩ := Module.End.exists_eigenvalue f
  obtain ⟨u, hu⟩ := hz.exists_hasEigenvector
  apply hu.2
  exact Subtype.ext (coord.noEigenvector z u.val (congrArg Subtype.val hu.apply_eq_smul))

/-! ## Trial vectors and inclusive thresholds -/

variable {r : Rows S H} {T : H →L[ℂ] H}

private theorem twice_pair_le (a b : H) :
    2 * (⟪a, b⟫_ℂ).re ≤ (⟪a, a⟫_ℂ).re + (⟪b, b⟫_ℂ).re := by
  have h := sq_nonneg ‖a - b‖
  rw [norm_sub_sq (𝕜 := ℂ)] at h
  change 2 * RCLike.re (⟪a, b⟫_ℂ) ≤ RCLike.re (⟪a, a⟫_ℂ) + RCLike.re (⟪b, b⟫_ℂ)
  rw [inner_self_eq_norm_sq, inner_self_eq_norm_sq]
  linarith

private theorem twice_integral_pair_le {f g : S → H}
    (hfg : Integrable (fun s => ⟪f s, g s⟫_ℂ) ν)
    (hff : Integrable (fun s => ⟪f s, f s⟫_ℂ) ν)
    (hgg : Integrable (fun s => ⟪g s, g s⟫_ℂ) ν) :
    2 * (∫ s, ⟪f s, g s⟫_ℂ ∂ν).re ≤
      (∫ s, ⟪f s, f s⟫_ℂ ∂ν).re + (∫ s, ⟪g s, g s⟫_ℂ ∂ν).re := by
  have h := integral_mono (hfg.re.const_mul (2 : ℝ)) (hff.re.add hgg.re)
    (fun s => twice_pair_le (f s) (g s))
  simp only [Pi.add_apply] at h
  rw [integral_const_mul, integral_add hff.re hgg.re, integral_re hfg,
      integral_re hff, integral_re hgg] at h
  exact h

/-- A unit vector of cost at most L gives a lower bound on the expectation
of the extended resolvent T. The vector can have components outside the
desired spectral window. -/
theorem Rows.Resolves.trial_bound (ht : r.Resolves ν T)
    (int : ∀ n x y, x ∈ r.domain ν → y ∈ r.domain ν →
      Integrable (fun s => ⟪r.row n s x, r.row n s y⟫_ℂ) ν)
    {v : H} (hv : v ∈ r.domain ν) (unit : ‖v‖ = 1)
    {L : ℝ} (hL : 0 < L)
    (budget : ∀ n, (∫ s, ⟪r.row n s v, r.row n s v⟫_ℂ ∂ν).re ≤ L) :
    1 ≤ (1 + L) * (⟪T v, v⟫_ℂ).re := by
  let u := (((1 + L : ℝ) : ℂ)) • v
  have hb : 2 * (⟪v, u⟫_ℂ).re ≤ (1 + L) + (⟪T u, u⟫_ℂ).re := by
    have h1 := (Complex.continuous_re.tendsto _).comp (ht.pairing v u hv)
    have h2 := (Complex.continuous_re.tendsto _).comp (ht.pairing (T u) u (ht.lands u))
    refine le_of_tendsto_of_tendsto' (h1.const_mul 2) (h2.const_add (1 + L)) ?_
    intro n
    have h3 := twice_pair_le v (T u)
    have h4 := twice_integral_pair_le
      (f := fun s => r.row n s v) (g := fun s => r.row n s (T u))
      (int n _ _ hv (ht.lands u)) (int n _ _ hv hv)
      (int n _ _ (ht.lands u) (ht.lands u))
    have h5 : (⟪v, v⟫_ℂ).re = 1 := by
      rw [← RCLike.re_to_complex, inner_self_eq_norm_sq, unit, one_pow]
    simp only [Function.comp_apply, Complex.add_re]
    linarith [budget n]
  have hp : 0 < 1 + L := by positivity
  unfold u at hb
  rw [map_smul, inner_smul_left, inner_smul_right, inner_smul_right,
      inner_self_eq_norm_sq_to_K, unit] at hb
  simp only [RCLike.ofReal_one, one_pow, mul_one, Complex.conj_ofReal,
    Complex.mul_re, Complex.ofReal_im, Complex.ofReal_re, zero_mul, sub_zero] at hb
  apply le_of_mul_le_mul_left _ hp
  linarith

/-- A probability measure with mean square root at most d has positive mass
on the closed lower interval, even when the mean equals the threshold. -/
theorem lower_mass_of_sqrt_integral {μ : Measure ℝ} [IsFiniteMeasure μ]
    (mass : μ.real Set.univ = 1) (hi : Integrable Real.sqrt μ)
    {d : ℝ} (hd : 0 ≤ d) (hb : (∫ t, Real.sqrt t ∂μ) ≤ d) :
    μ.real (Set.Iic (d ^ 2)) ≠ 0 := by
  intro hz
  rw [measureReal_eq_zero_iff (measure_ne_top μ _)] at hz
  have hgt : ∀ᵐ x ∂μ, d ^ 2 < x := by
    rw [ae_iff]
    simp only [not_lt]
    exact hz
  have hs : ∀ᵐ x ∂μ, 0 < Real.sqrt x - d := by
    filter_upwards [hgt] with x hx
    have hh := Real.sqrt_lt_sqrt (sq_nonneg d) hx
    rw [Real.sqrt_sq hd] at hh
    exact sub_pos.mpr hh
  have he : Function.support (fun x => Real.sqrt x - d) =ᵐ[μ] (Set.univ : Set ℝ) := by
    filter_upwards [hs] with x hx
    simp [Function.mem_support, hx.ne']
  have hp : 0 < ∫ t, Real.sqrt t - d ∂μ := by
    apply (integral_pos_iff_support_of_nonneg_ae (hs.mono fun _ h => h.le)
      (hi.sub (integrable_const d))).mpr
    rw [measure_congr he]
    apply pos_iff_ne_zero.mpr
    intro hn
    rw [Measure.real, hn, ENNReal.toReal_zero] at mass
    exact zero_ne_one mass
  rw [integral_sub hi (integrable_const _), integral_const, smul_eq_mul, mass, one_mul] at hp
  exact (not_lt_of_ge hb) (sub_pos.mp hp)

/-- A single normalized trial vector suffices. The square-root and projection
identities are additional scalar data for this vector alone. -/
theorem infinite_of_trial
    {C T : H →L[ℂ] H} {rows : Rows S H} {W : Submodule ℂ H}
    (coord : CosineRepresentation C μ F)
    (tests : rows.Tests ν C) (variational : rows.Resolves ν T)
    (int : ∀ n x y, x ∈ rows.domain ν → y ∈ rows.domain ν →
      Integrable (fun s => ⟪rows.row n s x, rows.row n s y⟫_ℂ) ν)
    {v : H} (hv : v ∈ rows.domain ν) (unit : ‖v‖ = 1)
    {L : ℝ} (hL : 0 < L)
    (budget : ∀ n, (∫ s, ⟪rows.row n s v, rows.row n s v⟫_ℂ ∂ν).re ≤ L)
    (w : Window T W ((L / (1 + L)) ^ 2))
    (introot : Integrable Real.sqrt (w.law v))
    (root : (∫ t, Real.sqrt t ∂w.law v) = 1 - (⟪T v, v⟫_ℂ).re)
    (proj : ∃ ψ ∈ W, ‖ψ‖ ^ 2 = (w.law v).real (Set.Iic ((L / (1 + L)) ^ 2))) :
    ¬FiniteDimensional ℂ W := by
  let _ := w.finite v
  have hmass : (w.law v).real Set.univ = 1 := by
    have h := w.moments v 0
    simp [unit, integral_const] at h
    exact h.symm
  have hbound : (∫ t, Real.sqrt t ∂w.law v) ≤ L / (1 + L) := by
    rw [root]
    apply (le_div_iff₀ (by positivity : 0 < 1 + L)).mpr
    nlinarith [variational.trial_bound int hv unit hL budget]
  have hne := lower_mass_of_sqrt_integral hmass introot (by positivity) hbound
  obtain ⟨ψ, hψ, he⟩ := proj
  apply infinite_integrated_window coord tests variational w hψ
  intro hz
  apply hne
  rw [← he, hz, norm_zero]
  norm_num

/-! ## The form domain dichotomy -/

variable {rows : Rows S H}

theorem Rows.cost_le_energy {v : H} (hv : v ∈ rows.domain ν)
    (n : ℕ) (hi : Integrable (fun s => ⟪rows.row n s v, rows.row n s v⟫_ℂ) ν) :
    (∫ s, ⟪rows.row n s v, rows.row n s v⟫_ℂ ∂ν).re ≤ (rows.energy ν v).toReal := by
  have he : (fun s => RCLike.re ⟪rows.row n s v, rows.row n s v⟫_ℂ) =
      (fun s => ‖rows.row n s v‖ ^ 2) := by
    funext s
    exact inner_self_eq_norm_sq (𝕜 := ℂ) _
  have hr := hi.re
  rw [he] at hr
  rw [← RCLike.re_to_complex, ← integral_re hi, he, ← ENNReal.ofReal_le_iff_le_toReal hv.2.ne,
    ofReal_integral_eq_lintegral_ofReal hr (ae_of_all _ fun _ => sq_nonneg _)]
  exact le_iSup (fun m => ∫⁻ s, ENNReal.ofReal (‖rows.row m s v‖ ^ 2) ∂ν) n

theorem Rows.Resolves.unit_of_nonzero (ht : rows.Resolves ν T)
    {x : H} (hx : x ∈ rows.domain ν) (hne : x ≠ 0) :
    ∃ v ∈ rows.domain ν, ‖v‖ = 1 := by
  have htx : T x ≠ 0 := by
    intro hz
    have h := ht.pairing x x hx
    rw [hz, inner_zero_right] at h
    have h0 := ht.pairing x 0 hx
    rw [map_zero, inner_zero_right] at h0
    exact hne (inner_self_eq_zero.mp (tendsto_nhds_unique h h0))
  refine ⟨_, ht.lands ((↑‖T x‖ : ℂ)⁻¹ • x), ?_⟩
  rw [map_smul]
  exact norm_smul_inv_norm htx

/-- A family of closed windows of the extended positive resolvent. -/
structure Windows (T : H →L[ℂ] H) (W : ℝ → Submodule ℂ H) where
  data : ∀ L, 0 < L → Window T (W L) ((L / (1 + L)) ^ 2)
  introot : ∀ L (hL : 0 < L) v, Integrable Real.sqrt ((data L hL).law v)
  root : ∀ L (hL : 0 < L) v, ‖v‖ = 1 →
    (∫ t, Real.sqrt t ∂(data L hL).law v) = 1 - (⟪T v, v⟫_ℂ).re
  proj : ∀ L (hL : 0 < L) v, ∃ ψ ∈ W L,
    ‖ψ‖ ^ 2 = ((data L hL).law v).real (Set.Iic ((L / (1 + L)) ^ 2))

theorem infinite_above_some_threshold
    {C : H →L[ℂ] H} {W : ℝ → Submodule ℂ H}
    (coord : CosineRepresentation C μ F)
    (tests : rows.Tests ν C) (variational : rows.Resolves ν T)
    (int : ∀ n x y, x ∈ rows.domain ν → y ∈ rows.domain ν →
      Integrable (fun s => ⟪rows.row n s x, rows.row n s y⟫_ℂ) ν)
    (windows : Windows T W) {x : H} (hx : x ∈ rows.domain ν) (hne : x ≠ 0) :
    ∃ b : ℝ, 0 < b ∧ ∀ L : ℝ, b ≤ L → ¬FiniteDimensional ℂ (W L) := by
  obtain ⟨v, hv, hu⟩ := variational.unit_of_nonzero hx hne
  let b := 1 + (rows.energy ν v).toReal
  have hb : 0 < b := by unfold b; positivity
  refine ⟨b, hb, fun L h => ?_⟩
  have hL := hb.trans_le h
  refine infinite_of_trial coord tests variational int hv hu hL ?_
    (windows.data _ hL) (windows.introot _ hL _) (windows.root _ hL _ hu) (windows.proj _ hL _)
  intro n
  exact (Rows.cost_le_energy hv n (int n v v hv hv)).trans
    ((le_add_of_nonneg_left zero_le_one).trans h)

theorem window_trivial_of_zero {W : Submodule ℂ H} {r : ℝ}
    (w : Window T W r) (hr : r < 1) (hT : T = 0) : W = ⊥ := by
  apply W.eq_bot_iff.mpr
  intro v hv
  let _ := w.finite v
  have hmass : ‖v‖ ^ 2 = (w.law v).real Set.univ := by
    have h := w.moments v 0
    simpa [integral_const] using h
  have h : ‖v‖ ^ 2 ≤ ‖v‖ ^ 2 * r := by
    calc
      _ = ∫ t, t ^ 1 ∂w.law v := by simpa [hT] using w.moments v 1
      _ ≤ ∫ _ : ℝ, r ∂w.law v := by
        apply integral_mono_ae (w.integrable v 1) (integrable_const _)
        filter_upwards [(w.mem v).mp hv] with x hx
        simpa using hx
      _ = _ := by rw [integral_const, smul_eq_mul, hmass]
  by_contra hn
  have hh := mul_lt_mul_of_pos_left hr (sq_pos_of_pos (norm_pos_iff.mpr hn))
  rw [mul_one] at hh
  exact (not_lt_of_ge h) hh

/-- Finiteness of all positive incoming windows is equivalent, under the
specified row, coordinate and spectral data, to a trivial form domain. -/
theorem finite_iff_trivial
    {C : H →L[ℂ] H} {W : ℝ → Submodule ℂ H}
    (coord : CosineRepresentation C μ F)
    (tests : rows.Tests ν C) (variational : rows.Resolves ν T)
    (int : ∀ n x y, x ∈ rows.domain ν → y ∈ rows.domain ν →
      Integrable (fun s => ⟪rows.row n s x, rows.row n s y⟫_ℂ) ν)
    (windows : Windows T W) :
    (∀ L : ℝ, 0 < L → FiniteDimensional ℂ (W L)) ↔
      (∀ x ∈ rows.domain ν, x = 0) := by
  constructor
  · intro h x hx
    by_contra hn
    obtain ⟨b, hb, hl⟩ := infinite_above_some_threshold coord tests variational int windows hx hn
    exact hl b le_rfl (h b hb)
  · intro h L hL
    have hT : T = 0 := by
      ext v
      exact h (T v) (variational.lands v)
    have hr : (L / (1 + L)) ^ 2 < 1 :=
      pow_lt_one₀ (by positivity) ((div_lt_one (by positivity)).mpr (by linarith)) (by decide)
    rw [window_trivial_of_zero (windows.data L hL) hr hT]
    exact Module.Finite.bot ℂ H

end GravitationalClock

#print axioms GravitationalClock.infinite_window
#print axioms GravitationalClock.Rows.Tests.transfer
#print axioms GravitationalClock.infinite_integrated_window
#print axioms GravitationalClock.Rows.Resolves.trial_bound
#print axioms GravitationalClock.infinite_of_trial
#print axioms GravitationalClock.infinite_above_some_threshold
#print axioms GravitationalClock.finite_iff_trivial
