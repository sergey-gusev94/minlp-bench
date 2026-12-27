module

public import Minlp.ChordalShorErrorsAcceptance
public import Mathlib.Analysis.Convex.Function

@[expose] public section

/-!
# The paid infeasibility margin

On a nonempty expanded domain the real-valued margin is defined where the
network Lagrangian has a finite infimum. Nonnegative combinations preserve
the sign rules, positive semidefiniteness and finiteness. With zero
objective the margin is concave and scales exactly along each ray.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open Matrix Finset
open scoped Classical ComplexOrder

abbrev Prices (I R : Type*) := (R → ℝ) × (I → ℝ)

variable {I R X : Type*} [Fintype R] {M : Model I R X}
  {x y : Prices I R} {a : ℝ} {ε : R → ℝ}

def prices (M : Model I R X) : Set (Prices I R) :=
  {p | M.Signs p.1 ∧ (M.H p.1-diagR p.2).PosSemidef ∧ BddBelow (M.F p.1 '' M.domain)}

def networkInf (M : Model I R X) (m : R → ℝ) := sInf (M.F m '' M.domain)

def margin [Fintype I] (M : Model I R X) (ε : R → ℝ) (x : Prices I R) :=
  networkInf M x.1 + M.omega x.2 - Model.payment x.1 ε

theorem networkInf_le (hx : x ∈ prices M) {q : X} (hq : q ∈ M.domain) :
    networkInf M x.1 ≤ M.F x.1 q := csInf_le hx.2.2 ⟨q,hq,rfl⟩

private theorem F_add (zero : ∀ q, M.obj q = 0) (x y : Prices I R) (q : X) :
    M.F (x+y).1 q = M.F x.1 q + M.F y.1 q := by
  simp [Model.F,zero,add_mul,sum_add_distrib]

private theorem F_scale (zero : ∀ q, M.obj q = 0) (a : ℝ) (x : Prices I R) (q : X) :
    M.F (a • x).1 q = a * M.F x.1 q := by
  simp [Model.F,zero,mul_assoc,Finset.mul_sum]

theorem prices_add (zero : ∀ q, M.obj q = 0) (hx : x ∈ prices M)
    (hy : y ∈ prices M) : x+y ∈ prices M := by
  refine ⟨fun r h => add_nonneg (hx.1 r h) (hy.1 r h),?_,
    ⟨networkInf M x.1+networkInf M y.1,?_⟩⟩
  · change (M.H (x.1+y.1)-diagR (x.2+y.2)).PosSemidef
    have hl : M.H (x.1+y.1) = M.H x.1+M.H y.1 := by
      simp [Model.H,add_smul,sum_add_distrib]
    rw [hl,diagR_add,add_sub_add_comm]
    exact hx.2.1.add hy.2.1
  rintro _ ⟨q,hq,rfl⟩
  rw [F_add zero]
  exact add_le_add (networkInf_le hx hq) (networkInf_le hy hq)

theorem prices_scale (zero : ∀ q, M.obj q = 0) (hx : x ∈ prices M)
    (ha : 0 ≤ a) : a • x ∈ prices M := by
  refine ⟨fun r h => mul_nonneg ha (hx.1 r h),?_,⟨a*networkInf M x.1,?_⟩⟩
  · change (M.H (a • x.1)-diagR (a • x.2)).PosSemidef
    have hl : M.H (a • x.1) = a • M.H x.1 := by
      unfold Model.H
      rw [Finset.smul_sum]
      refine sum_congr rfl fun r _ => ?_
      ext i j
      simp [Complex.real_smul,mul_assoc]
    have hd : diagR (a • x.2) = a • diagR x.2 := by
      ext i j
      by_cases e : i = j <;> simp [diagR,e,Complex.real_smul]
    rw [hl,hd,← smul_sub]
    exact hx.2.1.smul ha
  rintro _ ⟨q,hq,rfl⟩
  rw [F_scale zero]
  exact mul_le_mul_of_nonneg_left (networkInf_le hx hq) ha

theorem payment_scale (a : ℝ) (ha : 0 ≤ a) (m ε : R → ℝ) :
    Model.payment (a • m) ε = a * Model.payment m ε := by
  simp [Model.payment,abs_mul,abs_of_nonneg ha,Finset.mul_sum,mul_assoc]

variable [Fintype I]

omit [Fintype R] in
private theorem omega_scale (a : ℝ) (ha : 0 ≤ a) (δ : I → ℝ) :
    M.omega (a • δ) = a * M.omega δ := by
  simp [Model.omega,Finset.mul_sum,mul_assoc,mul_min_of_nonneg _ _ ha]

/-- A large scaling cannot turn a nonpositive paid margin into a
strictly positive one. -/
theorem margin_scale (zero : ∀ q, M.obj q = 0) (hne : M.domain.Nonempty)
    (hx : x ∈ prices M) (ha : 0 ≤ a) (ε : R → ℝ) :
    margin M ε (a • x) = a * margin M ε x := by
  have hinf : networkInf M (a • x).1 = a*networkInf M x.1 := by
    apply le_antisymm
    · rcases ha.eq_or_lt with e|p
      · obtain ⟨q,hq⟩ := hne
        exact (networkInf_le (prices_scale zero hx ha) hq).trans
          (by rw [F_scale zero,← e,zero_mul,zero_mul])
      rw [mul_comm,← div_le_iff₀ p]
      refine le_csInf (hne.image _) ?_
      rintro _ ⟨q,hq,rfl⟩
      rw [div_le_iff₀ p,mul_comm,← F_scale zero]
      exact networkInf_le (prices_scale zero hx ha) hq
    refine le_csInf (hne.image _) ?_
    rintro _ ⟨q,hq,rfl⟩
    rw [F_scale zero]
    exact mul_le_mul_of_nonneg_left (networkInf_le hx hq) ha
  unfold margin
  rw [hinf,Prod.smul_fst,Prod.smul_snd,payment_scale a ha,omega_scale a ha]
  ring


omit [Fintype R] in
private theorem omega_add (d e : I → ℝ) : M.omega d + M.omega e ≤ M.omega (d+e) := by
  unfold Model.omega
  rw [← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  simp only [Pi.add_apply,add_mul]
  exact le_min (add_le_add (min_le_left _ _) (min_le_left _ _))
    (add_le_add (min_le_right _ _) (min_le_right _ _))

theorem margin_add (zero : ∀ q, M.obj q = 0) (hne : M.domain.Nonempty)
    (cost : ∀ r, 0 ≤ ε r) (hx : x ∈ prices M) (hy : y ∈ prices M) :
    margin M ε x + margin M ε y ≤ margin M ε (x+y) := by
  have inf : networkInf M x.1 + networkInf M y.1 ≤ networkInf M (x+y).1 := by
    refine le_csInf (hne.image _) ?_
    rintro _ ⟨q,hq,rfl⟩
    rw [F_add zero]
    exact add_le_add (networkInf_le hx hq) (networkInf_le hy hq)
  have pay : Model.payment (x+y).1 ε ≤ Model.payment x.1 ε + Model.payment y.1 ε := by
    unfold Model.payment
    rw [← sum_add_distrib]
    refine sum_le_sum fun i _ => ?_
    rw [← add_mul]
    exact mul_le_mul_of_nonneg_right (abs_add_le _ _) (cost i)
  have diagonal : M.omega x.2 + M.omega y.2 ≤ M.omega (x+y).2 := omega_add _ _
  unfold margin
  linarith only [inf,pay,diagonal]

theorem margin_concave (zero : ∀ q, M.obj q = 0) (hne : M.domain.Nonempty)
    (cost : ∀ r, 0 ≤ ε r) : ConcaveOn ℝ (prices M) (margin M ε) := by
  constructor
  · exact fun _ hx _ hy _ _ ha hb _ =>
      prices_add zero (prices_scale zero hx ha) (prices_scale zero hy hb)
  intro x hx y hy a b ha hb _
  rw [smul_eq_mul,smul_eq_mul,← margin_scale zero hne hx ha,← margin_scale zero hne hy hb]
  exact margin_add zero hne cost (prices_scale zero hx ha) (prices_scale zero hy hb)

section Native
variable {J K : Type*} [Fintype K] {C : K → Set I} {M : Model I R (J → ℝ)}

/-- At the exact network infimum, the margin pays the native row
allowances. The bound on the computed objective also pays its own error. -/
theorem margin_price {p : J → ℝ} {W : Mat I} {f A E : ℝ}
    (h : Native M ε p W) (hw : LocalPSD C W) (hs : M.Signs x.1)
    (lower : BddBelow (M.F x.1 '' M.domain)) (hc : Split C (M.H x.1) x.2)
    (value : Binary (M.obj p) f A E) :
    margin M ε x ≤ M.obj p ∧ margin M ε x - E ≤ f :=
  native_price h hw hs (φ := networkInf M x.1)
    (fun q hq => csInf_le lower ⟨q,hq,rfl⟩) hc value

theorem margin_exclusion (zero : ∀ q, M.obj q = 0) (hs : M.Signs x.1)
    (lower : BddBelow (M.F x.1 '' M.domain)) (hc : Split C (M.H x.1) x.2)
    (positive : 0 < margin M ε x) :
    ¬ ∃ q V, Native M ε q V ∧ LocalPSD C V :=
  native_exclusion zero hs (φ := networkInf M x.1)
    (fun q hq => csInf_le lower ⟨q,hq,rfl⟩) hc positive

end Native

end Minlp.ChordalShor.Error
