module

public import Minlp.PrimePurification
public import Minlp.FiniteFarkas
public import Mathlib.Topology.Order.Compact
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Analysis.Convex.SpecificFunctions.Basic
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Data.Nat.Log

@[expose] public section

/-!
# Certificates and attainment for prime purification

Both signs of each balance enter finite Farkas duality. Attainment follows
by minimizing over a finite union of compact sets of objective values.
The integer boxes alone suffice in the model that admits zero.
-/

noncomputable section
namespace Minlp.PrimePurification
open Finset

variable {ι ρ : Type*} [Fintype ι]

private def form (a : ι → ℤ) : (ι → ℝ) →ₗ[ℝ] ℝ :=
  ∑ i, (a i : ℝ) • LinearMap.proj i

private theorem form_eval (a : ι → ℤ) (v : ι → ℝ) :
    form a v = ∑ i, (a i : ℝ) * v i := by
  simp [form, LinearMap.sum_apply]

/-- The multiplier test is necessary and sufficient for nonnegativity
on the whole nonnegative kernel cone. -/
theorem certificate_iff [Fintype ρ] {A : ρ → ι → ℤ} {β : ι → ℤ} :
    Certificate A β ↔ Admissible A β := by
  classical
  refine ⟨Certificate.admissible, fun h => ?_⟩
  let rows : ι ⊕ ρ ⊕ ρ → (ι → ℝ) →ₗ[ℝ] ℝ :=
    Sum.elim LinearMap.proj (Sum.elim (fun r => form (A r)) (fun r => -form (A r)))
  have hf (v : ι → ℝ) (hv : ∀ j, (0:ℝ) = 0 → 0 ≤ rows j v) : 0 ≤ form β v := by
    rw [form_eval]
    refine h v (fun i => hv (.inl i) rfl) (fun r => ?_)
    rw [← form_eval]
    exact le_antisymm (neg_nonneg.mp (hv (.inr (.inr r)) rfl)) (hv (.inr (.inl r)) rfl)
  obtain ⟨m, hm, _, he⟩ := finite_farkas rows (fun _ => 0) (form β) hf
  refine ⟨fun r => m (.inr (.inl r)) - m (.inr (.inr r)), fun i => ?_⟩
  have eq := he (fun j => if i = j then 1 else 0)
  simp only [Fintype.sum_sum_type, rows, Sum.elim_inl, Sum.elim_inr,
    LinearMap.proj_apply, LinearMap.neg_apply, form_eval, mul_neg,
    sum_neg_distrib, mul_ite, mul_one, mul_zero, sum_ite_eq, mem_univ, ↓reduceIte] at eq
  simp only [sub_mul, sum_sub_distrib]
  linarith only [eq, hm (.inl i)]

private theorem finite_box (cap : ι → ℕ) : (Set.Iic cap).Finite :=
  Set.Finite.pi' (fun i => Set.finite_le_nat (cap i))

section Attainment

variable {C σ ε : Type*} [TopologicalSpace C] {A : ρ → ι → ℤ}

/-- On each integer slice, continuous weights and offset give continuous cost. -/
theorem Cost.continuous_slice (f : Cost A C) {S : Set C} (x : ι → ℕ)
    (ho : ContinuousOn f.offset S)
    (hw : ∀ β ∈ f.terms, ContinuousOn (f.weight β) S) :
    ContinuousOn (fun u => f.value (x,u)) S := by
  exact ho.add (continuousOn_finsetSum _ (fun β hβ => (hw β hβ).mul (continuousOn_const (c := monomial x β))))

/-- The common minimum exists whenever the parameter domain is compact
and row and objective data are continuous on it at fixed integers. -/
theorem PositiveModel.common_minimum [T2Space C] (M : PositiveModel A C σ ε)
    (f : Cost A C) {P : Finset ℕ}
    (listed : ∀ r, (M.num r).primeFactors ⊆ P ∧ (M.den r).primeFactors ⊆ P)
    (hc : IsCompact M.domain)
    (hu : ∀ j x, ContinuousOn (fun u => (M.upper j).value (x,u)) M.domain)
    (he : ∀ j, ContinuousOn (M.rhs j) M.domain)
    (hf : ∀ x, ContinuousOn (fun u => f.value (x,u)) M.domain)
    (hne : M.feasible.Nonempty) :
    ∃ v, IsLeast (f.value '' M.feasible) v ∧
      IsLeast (f.value '' (M.feasible ∩ {z | Restricted P z.1})) v := by
  let X := {x : ι → ℕ | (∀ i, 0 < x i ∧ x i ≤ M.cap i) ∧
    ∀ r, monomial x (A r) = (M.num r : ℝ) / M.den r}
  have hx : X.Finite := (finite_box M.cap).subset fun _ h i => (h.1 i).2
  let U (x : ι → ℕ) := M.domain ∩
    ((⋂ j, {u ∈ M.domain | (M.upper j).value (x,u) ≤ 0}) ∩
      ⋂ j, {u ∈ M.domain | monomial x (M.extra j) = M.rhs j u})
  have hU (x : ι → ℕ) : IsCompact (U x) :=
    hc.inter_right ((isClosed_iInter (fun j =>
      hc.isClosed.isClosed_le (hu j x) continuousOn_const)).inter
      (isClosed_iInter fun j => hc.isClosed.isClosed_eq continuousOn_const (he j)))
  have eq : f.value '' M.feasible =
      ⋃ x ∈ X, (fun u => f.value (x,u)) '' U x := by
    ext v
    simp only [Set.mem_image, Set.mem_iUnion, U, X, Set.mem_iInter,
      Set.mem_inter_iff, Set.mem_ofPred_eq, PositiveModel.feasible]
    constructor
    · rintro ⟨⟨x,u⟩,⟨hb,hd,hr,hg,hj⟩,rfl⟩
      exact ⟨x,⟨hb,hr⟩,u,⟨hd,fun j => ⟨hd,hg j⟩,fun j => ⟨hd,hj j⟩⟩,rfl⟩
    · rintro ⟨x,⟨hb,hr⟩,u,⟨hd,hg,hj⟩,rfl⟩
      exact ⟨(x,u),⟨hb,hd,hr,fun j => (hg j).2,fun j => (hj j).2⟩,rfl⟩
  have hvals : IsCompact (f.value '' M.feasible) := by
    rw [eq]
    exact hx.isCompact_biUnion fun x _ =>
      (hU x).image_of_continuousOn ((hf x).mono Set.inter_subset_left)
  obtain ⟨v,hv⟩ := hvals.exists_isLeast (hne.image f.value)
  exact ⟨v,hv,((M.exact listed f).2 v).mpr hv⟩

/-- Every nonempty bounded integer model attains its minimum. -/
theorem ZeroModel.minimum (M : ZeroModel ι ρ) (f : (ι → ℕ) → ℝ)
    (hne : M.feasible.Nonempty) : ∃ v, IsLeast (f '' M.feasible) v := by
  have hfin : M.feasible.Finite := (finite_box M.cap).subset fun _ hx => hx.1
  exact (hfin.image f).isCompact.exists_isLeast (hne.image f)

end Attainment

section Balances

variable {P : Finset ℕ}

/-- The integer recovered from its listed exponents. -/
def rebuild (P : Finset ℕ) (k : ℕ → ℕ) := ∏ p ∈ P, p ^ k p

theorem rebuild_pos (primes : ∀ p ∈ P, Nat.Prime p) (k : ℕ → ℕ) :
    0 < rebuild P k :=
  prod_pos fun p hp => Nat.pow_pos (primes p hp).pos

theorem rebuild_exponents (primes : ∀ p ∈ P, Nat.Prime p) (k : ℕ → ℕ) (q : ℕ) :
    (rebuild P k).factorization q = if q ∈ P then k q else 0 := by
  unfold rebuild
  rw [Nat.factorization_prod_apply (fun p hp => pow_ne_zero _ (primes p hp).ne_zero)]
  calc
    _ = ∑ p ∈ P, if p = q then k p else 0 := by
      apply sum_congr rfl
      intro p hp
      rw [(primes p hp).factorization_pow, Finsupp.single_apply]
    _ = _ := by rw [sum_ite_eq']

private theorem outside {p n : ℕ} (h : n.primeFactors ⊆ P) (hp : p ∉ P) :
    n.factorization p = 0 :=
  Finsupp.notMem_support_iff.mp fun he => hp (h he)

theorem rebuild_exact {n : ℕ} (hn : 0 < n) (h : n.primeFactors ⊆ P) :
    rebuild P n.factorization = n := by
  refine (prod_subset h ?_).symm.trans (Nat.prod_primeFactors_pow_factorization hn.ne').symm
  intro p _ hp
  rw [outside (Finset.Subset.refl _) hp, pow_zero]

theorem rebuild_listed (primes : ∀ p ∈ P, Nat.Prime p) (k : ℕ → ℕ) :
    (rebuild P k).primeFactors ⊆ P := by
  intro p hp
  by_contra h
  have H : (rebuild P k).factorization p ≠ 0 := Finsupp.mem_support_iff.mp hp
  rw [rebuild_exponents primes, ite_eq_right h] at H
  exact H rfl

theorem log_rebuild (primes : ∀ p ∈ P, Nat.Prime p) (k : ℕ → ℕ) :
    Real.log (rebuild P k) = ∑ p ∈ P, Real.log p * k p := by
  simp only [rebuild, Nat.cast_prod, Nat.cast_pow]
  rw [Real.log_prod (fun p hp => pow_ne_zero _ (Nat.cast_ne_zero.mpr (primes p hp).ne_zero))]
  exact sum_congr rfl fun p _ => (Real.log_pow _ _).trans (mul_comm _ _)

private theorem product_exponents {x F : ι → ℕ} (h : support F ⊆ support x) (p : ℕ) :
    (product x F).factorization p = ∑ i, F i * (x i).factorization p := by
  have hp := (product_pos.mpr h).ne'
  unfold product at hp ⊢
  rw [Nat.factorization_prod_apply (prod_ne_zero_iff.mp hp)]
  simp [Nat.factorization_pow]

/-- Inactive binomials impose no prime balance. The equivalence also
covers a constant on either side, with empty product support. -/
theorem conditional_balances {x F G : ι → ℕ} {c d : ℕ}
    (hx : Restricted P x) (hc : 0 < c) (hd : 0 < d)
    (hl : c.primeFactors ⊆ P) (hr : d.primeFactors ⊆ P) :
    d * product x F = c * product x G ↔
    (support F ⊆ support x ↔ support G ⊆ support x) ∧
    (support F ⊆ support x → ∀ p ∈ P,
      ∑ i, ((F i : ℤ) - G i) * ((x i).factorization p : ℤ) =
        (c.factorization p : ℤ) - d.factorization p) := by
  have active (hF : support F ⊆ support x) (hG : support G ⊆ support x) (p : ℕ) :
      (d * product x F).factorization p = (c * product x G).factorization p ↔
      ∑ i, ((F i : ℤ) - G i) * ((x i).factorization p : ℤ) =
        (c.factorization p : ℤ) - d.factorization p := by
    rw [Nat.factorization_mul hd.ne' (product_pos.mpr hF).ne',
      Nat.factorization_mul hc.ne' (product_pos.mpr hG).ne',
      Finsupp.add_apply, Finsupp.add_apply, product_exponents hF, product_exponents hG]
    simp only [sub_mul, sum_sub_distrib]
    rw [← Int.ofNat_inj]
    push_cast
    omega
  constructor
  · intro he
    have hs : support F ⊆ support x ↔ support G ⊆ support x := by
      rw [← product_pos, ← product_pos]
      exact ⟨fun h => Nat.pos_of_mul_pos_left (he ▸ Nat.mul_pos hd h),
        fun h => Nat.pos_of_mul_pos_left (he.symm ▸ Nat.mul_pos hc h)⟩
    exact ⟨hs, fun hF p _ => (active hF (hs.mp hF) p).mp (by rw [he])⟩
  rintro ⟨hs,hb⟩
  by_cases hF : support F ⊆ support x
  · have hG := hs.mp hF
    apply Nat.eq_of_factorization_eq (Nat.mul_pos hd (product_pos.mpr hF)).ne'
      (Nat.mul_pos hc (product_pos.mpr hG)).ne'
    intro p
    apply (active hF hG p).mpr
    by_cases hp : p ∈ P
    · exact hb hF p hp
    simp [outside hl hp, outside hr hp, fun i => outside (hx i) hp]
  have hf := Nat.eq_zero_of_not_pos (mt product_pos.mp hF)
  have hg := Nat.eq_zero_of_not_pos (mt product_pos.mp (mt hs.mpr hF))
  simp [hf,hg]

/-- The signed formulation uses the difference of numerator and
denominator valuations. -/
theorem signed_balances {x : ι → ℕ} {c d : ℕ} (β : ι → ℤ)
    (hx : Restricted P x) (hpos : ∀ i, 0 < x i) (hc : 0 < c) (hd : 0 < d)
    (hl : c.primeFactors ⊆ P) (hr : d.primeFactors ⊆ P) :
    monomial x β = (c : ℝ) / d ↔ ∀ p ∈ P,
      ∑ i, β i * ((x i).factorization p : ℤ) =
        (c.factorization p : ℤ) - d.factorization p := by
  let F i := (β i).toNat
  let G i := (-β i).toNat
  have split (i : ι) : (F i : ℤ) - G i = β i := Int.toNat_sub_toNat_neg _
  have he (i : ι) : (x i : ℝ) ^ β i = (x i : ℝ) ^ F i / (x i : ℝ) ^ G i := by
    rw [← zpow_natCast, ← zpow_natCast, ← zpow_sub₀ (Nat.cast_ne_zero.mpr (hpos i).ne'), split]
  have hF : support F ⊆ support x := fun i _ => hpos i
  have hG : support G ⊆ support x := fun i _ => hpos i
  have hb := conditional_balances (F := F) (G := G) hx hc hd hl hr
  simp only [hF,hG,split,iff_self,true_and,true_implies] at hb
  rw [← hb]
  unfold monomial product
  simp_rw [he]
  rw [prod_div_distrib, div_eq_div_iff
    (prod_ne_zero_iff.mpr (fun i _ => pow_ne_zero _ (Nat.cast_ne_zero.mpr (hpos i).ne')))
    (Nat.cast_ne_zero.mpr hd.ne'), mul_comm _ (d : ℝ)]
  norm_cast

/-- The joint logarithmic inequality limits the whole product. The
individual bounds use the integer logarithm, including at cap zero. -/
def BoxRows (P : Finset ℕ) (U z : ℕ) (k : ℕ → ℕ) : Prop :=
  z ≤ 1 ∧ (U = 0 → z = 0) ∧ (∀ p ∈ P, k p ≤ Nat.log p U * z) ∧
    ∑ p ∈ P, Real.log p * k p ≤ Real.log (max 1 U : ℕ) * z

theorem box_lift (primes : ∀ p ∈ P, Nat.Prime p) {x U : ℕ} (hx : x ≤ U)
    (hl : x.primeFactors ⊆ P) :
    let z := if x = 0 then 0 else 1
    BoxRows P U z x.factorization ∧ z * rebuild P x.factorization = x := by
  rcases Nat.eq_zero_or_pos x with rfl | h
  · simp [BoxRows]
  have hU := h.trans_le hx
  simp only [ite_eq_right h.ne', one_mul, BoxRows, mul_one, Nat.cast_one,
    ← log_rebuild primes, rebuild_exact h hl, max_eq_right (show 1 ≤ U from hU)]
  refine ⟨⟨le_rfl,fun hz => (hU.ne' hz).elim,fun p hp => ?_, ?_⟩,trivial⟩
  · have hd : p ^ x.factorization p ∣ x :=
      ((primes p hp).pow_dvd_iff_le_factorization h.ne').mpr le_rfl
    exact (Nat.le_log_iff_pow_le (primes p hp).one_lt hU.ne').mpr
      ((Nat.le_of_dvd h hd).trans hx)
  · exact Real.log_le_log (Nat.cast_pos.mpr h) (Nat.cast_le.mpr hx)

theorem box_project (primes : ∀ p ∈ P, Nat.Prime p) {U z : ℕ} {k : ℕ → ℕ}
    (h : BoxRows P U z k) :
    let x := z * rebuild P k
    x ≤ U ∧ x.primeFactors ⊆ P ∧ (0 < x ↔ z = 1) ∧
      ∀ p ∈ P, x.factorization p = k p := by
  obtain ⟨hz,hu,hk,ht⟩ := h
  rcases (show z = 0 ∨ z = 1 by omega) with rfl|rfl
  · have hzero (p : ℕ) (hp : p ∈ P) : k p = 0 := by simpa using hk p hp
    simp
    exact fun p hp => (hzero p hp).symm
  have hU : 0 < U := Nat.pos_of_ne_zero (fun h => one_ne_zero (hu h))
  rw [← log_rebuild primes, Nat.cast_one, mul_one, max_eq_right (show 1 ≤ U from hU)] at ht
  have hr := rebuild_pos primes k
  simp only [one_mul]
  refine ⟨Nat.cast_le.mp ((Real.log_le_log_iff (Nat.cast_pos.mpr hr)
    (Nat.cast_pos.mpr hU)).mp ht), rebuild_listed primes k, iff_of_true hr trivial, ?_⟩
  intro p hp
  rw [rebuild_exponents primes, ite_eq_left hp]

/-- The affine residual uses the appropriate endpoint at each sign.
At a binary support flag the two inequalities impose exactly the
conditional equation. -/
theorem conditional_residual (D : ι → ℤ) {k E : ι → ℕ} (hk : k ≤ E)
    (b : ℤ) {g : ℤ} (hg : g = 0 ∨ g = 1) :
    let r := (∑ i, D i * k i) - b
    let l := (∑ i, min 0 (D i * E i)) - b
    let h := (∑ i, max 0 (D i * E i)) - b
    l * (1-g) ≤ r ∧ r ≤ h * (1-g) ↔ (g = 1 → r = 0) := by
  intro r l h
  have bounds (i : ι) :
      min 0 (D i * E i) ≤ D i * k i ∧ D i * k i ≤ max 0 (D i * E i) := by
    have he : (k i : ℤ) ≤ E i := by exact_mod_cast hk i
    rcases le_total 0 (D i) with hp|hn
    · exact ⟨min_le_of_left_le (mul_nonneg hp (Int.natCast_nonneg _)),
        le_max_of_le_right (mul_le_mul_of_nonneg_left he hp)⟩
    exact ⟨min_le_of_right_le (mul_le_mul_of_nonpos_left he hn),
      le_max_of_le_left (mul_nonpos_of_nonpos_of_nonneg hn (Int.natCast_nonneg _))⟩
  rcases hg with rfl|rfl
  · simp only [sub_zero, mul_one, zero_ne_one, false_implies, iff_true]
    exact ⟨sub_le_sub_right (sum_le_sum fun i _ => (bounds i).1) _,
      sub_le_sub_right (sum_le_sum fun i _ => (bounds i).2) _⟩
  simp only [sub_self, mul_zero, true_implies]
  omega

end Balances

section Support

omit [Fintype ι] in
/-- The linear rows for a conjunction remain exact with continuous w,
including the empty conjunction. -/
theorem conjunction (S : Finset ι) {z : ι → ℝ} {w : ℝ}
    (hz : ∀ i ∈ S, z i = 0 ∨ z i = 1) :
    (0 ≤ w ∧ w ≤ 1 ∧ (∀ i ∈ S, w ≤ z i) ∧ 1 - ∑ i ∈ S, (1-z i) ≤ w) ↔
      (w = 1 ∧ ∀ i ∈ S, z i = 1) ∨ (w = 0 ∧ ∃ i ∈ S, z i = 0) := by
  by_cases h : ∀ i ∈ S, z i = 1
  · have he : ∑ i ∈ S, (1-z i) = 0 := sum_eq_zero fun i hi => by rw [h i hi,sub_self]
    constructor
    · rintro ⟨_,hu,_,hl⟩
      rw [he,sub_zero] at hl
      exact .inl ⟨le_antisymm hu hl,h⟩
    · rintro (⟨rfl,_⟩|⟨_,i,hi,h0⟩)
      · exact ⟨zero_le_one,le_rfl,fun i hi => (h i hi).ge,by rw [he,sub_zero]⟩
      · exact (zero_ne_one (h0.symm.trans (h i hi))).elim
  obtain ⟨i,hi,hn⟩ := not_forall.mp h |>.imp fun i hi => not_imp.mp hi
  have h0 := (hz i hi).resolve_right hn
  have hs : 1 ≤ ∑ j ∈ S, (1-z j) := by
    have H := single_le_sum (f := fun j => 1 - z j) (fun j hj =>
      sub_nonneg.mpr (show z j ≤ 1 by rcases hz j hj with h|h <;> simp [h])) hi
    simpa only [h0,sub_zero] using H
  constructor
  · rintro ⟨hl,_,hw,_⟩
    exact .inr ⟨le_antisymm ((hw i hi).trans h0.le) hl,i,hi,h0⟩
  · rintro (⟨_,hall⟩|⟨rfl,_⟩)
    · exact (h hall).elim
    refine ⟨le_rfl,zero_le_one,fun j hj => ?_,sub_nonpos.mpr hs⟩
    rcases hz j hj with h|h <;> simp [h]

/-- On 0 ≤ h ≤ M w the exponential perspective is the intersection
of its supporting half-spaces, including at zero weight. -/
def expEpi (M : ℝ) : Set (ℝ × ℝ × ℝ) :=
  {p | 0 ≤ p.1 ∧ 0 ≤ p.2.1 ∧ p.2.1 ≤ M*p.1 ∧
    ∀ a : ℝ, Real.exp a * (p.2.1 + (1-a)*p.1) ≤ p.2.2}

theorem expEpi_closed (M : ℝ) : IsClosed (expEpi M) := by
  simp only [expEpi, Set.ofPred_and, Set.ofPred_forall]
  exact (isClosed_le continuous_const continuous_fst).inter
    ((isClosed_le continuous_const (by fun_prop)).inter
      ((isClosed_le (by fun_prop) (by fun_prop)).inter
        (isClosed_iInter fun a => isClosed_le (by fun_prop) (by fun_prop))))

theorem expEpi_convex (M : ℝ) : Convex ℝ (expEpi M) := by
  intro p hp q hq s t hs ht _
  simp only [expEpi, Set.mem_ofPred_eq, Prod.fst_add, Prod.snd_add,
    Prod.smul_fst, Prod.smul_snd, smul_eq_mul] at hp hq ⊢
  refine ⟨add_nonneg (mul_nonneg hs hp.1) (mul_nonneg ht hq.1),
    add_nonneg (mul_nonneg hs hp.2.1) (mul_nonneg ht hq.2.1), ?_, fun a => ?_⟩
  · linarith only [mul_le_mul_of_nonneg_left hp.2.2.1 hs,
      mul_le_mul_of_nonneg_left hq.2.2.1 ht]
  · linarith only [mul_le_mul_of_nonneg_left (hp.2.2.2 a) hs,
      mul_le_mul_of_nonneg_left (hq.2.2.2 a) ht]

theorem expEpi_positive {w h v M : ℝ} (hw : 0 < w) (hl : 0 ≤ h) (hu : h ≤ M*w) :
    (w,h,v) ∈ expEpi M ↔ w * Real.exp (h/w) ≤ v := by
  constructor
  · intro hp
    have H := hp.2.2.2 (h/w)
    change Real.exp (h/w) * (h + (1-h/w)*w) ≤ v at H
    rw [sub_mul,div_mul_cancel₀ _ hw.ne',one_mul,add_sub_cancel, mul_comm] at H
    exact H
  · intro hv
    refine ⟨hw.le,hl,hu,fun a => ?_⟩
    change Real.exp a * (h + (1-a)*w) ≤ v
    calc
      _ = w * (Real.exp a * (h/w - a + 1)) := by field_simp; ring
      _ ≤ w * (Real.exp a * Real.exp (h/w-a)) := by
        exact mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (Real.exp_pos a).le) hw.le
      _ ≤ v := by rw [← Real.exp_add, add_sub_cancel]; exact hv

theorem expEpi_zero {h v M : ℝ} : (0,h,v) ∈ expEpi M ↔ h = 0 ∧ 0 ≤ v := by
  constructor
  · intro hp
    have hh : h ≤ M*0 := hp.2.2.1
    rw [mul_zero] at hh
    have he := le_antisymm hh hp.2.1
    subst h
    exact ⟨rfl,by simpa using hp.2.2.2 0⟩
  · rintro ⟨rfl,hv⟩
    simp [expEpi,hv]

open Filter Set
open scoped Topology

theorem expEpi_closure {M : ℝ} (hM : 0 ≤ M) :
    closure {p : ℝ × ℝ × ℝ | 0 < p.1 ∧ 0 ≤ p.2.1 ∧ p.2.1 ≤ M*p.1 ∧
      p.1 * Real.exp (p.2.1/p.1) ≤ p.2.2} = expEpi M := by
  apply Set.Subset.antisymm
  · apply closure_minimal _ (expEpi_closed M)
    rintro ⟨w,h,v⟩ ⟨hw,hl,hu,hv⟩
    exact (expEpi_positive hw hl hu).mpr hv
  rintro ⟨w,h,v⟩ hp
  have hw : 0 ≤ w := hp.1
  rcases hw.eq_or_lt with rfl|hw
  · obtain ⟨rfl,hv⟩ := expEpi_zero.mp hp
    let path (s : ℝ) := (s, (0:ℝ), v+s)
    have ht : Tendsto path (𝓝[>] 0) (𝓝 (0,0,v)) := by
      have hc : Continuous path := by unfold path; fun_prop
      simpa [path] using (hc.continuousWithinAt (s := Ioi 0) (x := 0)).tendsto
    apply mem_closure_of_tendsto ht
    filter_upwards [self_mem_nhdsWithin] with s hs
    have hs' : 0 < s := hs
    exact ⟨hs',le_rfl,mul_nonneg hM hs'.le,by simpa [path] using hv⟩
  · exact subset_closure ⟨hw,hp.2.1,hp.2.2.1,(expEpi_positive hw hp.2.1 hp.2.2.1).mp hp⟩

/-- At a binary product flag the four linear inequalities and the
closed perspective give exactly the stated epigraph. -/
theorem gated_exp {w η M v : ℝ} (hw : w = 0 ∨ w = 1) (hl : 0 ≤ η) (hu : η ≤ M) :
    (∃ h, 0 ≤ h ∧ h ≤ η ∧ h ≤ M*w ∧ η - M*(1-w) ≤ h ∧ (w,h,v) ∈ expEpi M) ↔
      w * Real.exp η ≤ v := by
  rcases hw with rfl|rfl
  · simp only [zero_mul, mul_zero, sub_zero, mul_one, expEpi_zero]
    exact ⟨fun ⟨_,_,_,_,_,_,hv⟩ => hv, fun hv =>
      ⟨0, le_rfl, hl, le_rfl, sub_nonpos.mpr hu, rfl, hv⟩⟩
  simp only [one_mul, mul_one, sub_self, mul_zero, sub_zero]
  have he := expEpi_positive (w := 1) (v := v) zero_lt_one hl
    (show η ≤ M*1 by simpa)
  rw [div_one, one_mul] at he
  constructor
  · rintro ⟨h,_,hu',_,hl',hp⟩
    exact he.mp ((le_antisymm hu' hl') ▸ hp)
  exact fun hv => ⟨η,hl,le_rfl,hu,le_rfl,he.mpr hv⟩

/-- The support flag gates a term with nonnegative real powers.
Using max 1 x inside each logarithm also covers absent coordinates. -/
theorem term_epigraph {x U : ι → ℕ} (hx : x ≤ U) {γ : ι → ℝ}
    (hγ : ∀ i, 0 ≤ γ i) {w v : ℝ}
    (hw : (w = 1 ∧ ∀ i, 0 < γ i → 0 < x i) ∨ (w = 0 ∧ ∃ i, 0 < γ i ∧ x i = 0)) :
    let η := ∑ i, γ i * Real.log (max 1 (x i) : ℕ)
    let M := ∑ i, γ i * Real.log (max 1 (U i) : ℕ)
    (∃ h, 0 ≤ h ∧ h ≤ η ∧ h ≤ M*w ∧ η - M*(1-w) ≤ h ∧ (w,h,v) ∈ expEpi M) ↔
      (∏ i, (x i : ℝ) ^ γ i) ≤ v := by
  intro η M
  have hp (n : ℕ) : (1:ℝ) ≤ (max 1 n : ℕ) := by exact_mod_cast le_max_left (1:ℕ) n
  have hl : 0 ≤ η :=
    sum_nonneg fun i _ => mul_nonneg (hγ i) (Real.log_nonneg (hp _))
  have hu : η ≤ M :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
      (Real.log_le_log (zero_lt_one.trans_le (hp _))
        (Nat.cast_le.mpr (max_le_max_left _ (hx i)))) (hγ i)
  have hb : w = 0 ∨ w = 1 := hw.elim (fun h => .inr h.1) (fun h => .inl h.1)
  rw [gated_exp hb hl hu]
  rcases hw with ⟨rfl,hy⟩|⟨rfl,i,hi,hz⟩
  · unfold η
    rw [one_mul,Real.exp_sum]
    refine iff_of_eq (congrArg (fun s : ℝ => s ≤ v) ?_)
    apply prod_congr rfl
    intro i _
    rcases (hγ i).eq_or_lt with h|h
    · simp [← h]
    rw [max_eq_right (show 1 ≤ x i from hy i h),
      Real.rpow_def_of_pos (Nat.cast_pos.mpr (hy i h)), mul_comm]
  · rw [zero_mul, prod_eq_zero (mem_univ i) (by rw [hz,Nat.cast_zero,Real.zero_rpow hi.ne'])]

/-- A positive sum of monomials with nonnegative powers is monotone,
so its upper sublevel sets are downward closed. -/
theorem posynomial_mono {K : Type*} (T : Finset K) {a : K → ℝ} {γ : K → ι → ℝ}
    (ha : ∀ k ∈ T, 0 ≤ a k) (hγ : ∀ k ∈ T, ∀ i, 0 ≤ γ k i) (c : ℝ) :
    Monotone fun x : ι → ℕ => c + ∑ k ∈ T, a k * ∏ i, (x i : ℝ) ^ γ k i := by
  intro x y h
  refine add_le_add le_rfl (sum_le_sum fun k hk => mul_le_mul_of_nonneg_left ?_ (ha k hk))
  exact prod_le_prod₀ (fun i _ => Real.rpow_nonneg (Nat.cast_nonneg _) _)
    (fun i _ => Real.rpow_le_rpow (Nat.cast_nonneg _) (Nat.cast_le.mpr (h i)) (hγ k hk i))

end Support

section Formulation

variable {P : Finset ℕ} {C σ ε : Type*} {A : ρ → ι → ℤ}

/-- Prime balances with a common vector of exponents for all rows.
The numeric rows are evaluated on the reconstructed coordinates. -/
theorem ZeroModel.lift_iff (M : ZeroModel ι ρ) (primes : ∀ p ∈ P, Nat.Prime p)
    (listed : ∀ r, (M.c r).primeFactors ⊆ P ∧ (M.d r).primeFactors ⊆ P) (x : ι → ℕ) :
    x ∈ M.feasible ∧ Restricted P x ↔
      ∃ (z : ι → ℕ) (k : ι → ℕ → ℕ),
        (∀ i, BoxRows P (M.cap i) (z i) (k i) ∧ z i * rebuild P (k i) = x i) ∧
        {i | z i = 1} ∈ M.supports ∧ x ∈ M.numeric ∧
        ∀ r, support (M.F r) ⊆ {i | z i = 1} → ∀ p ∈ P,
          ∑ i, ((M.F r i : ℤ) - M.G r i) * (k i p : ℤ) =
            ((M.c r).factorization p : ℤ) - (M.d r).factorization p := by
  have bin {y : ι → ℕ} (h : Restricted P y) (r : ρ) :=
    conditional_balances (F := M.F r) (G := M.G r) h
      (M.positive r).1 (M.positive r).2 (listed r).1 (listed r).2
  constructor
  · rintro ⟨hx,hr⟩
    let z i := if x i = 0 then 0 else 1
    have hs : {i | z i = 1} = support x := by
      ext i
      simp [z,support,Nat.pos_iff_ne_zero]
    refine ⟨z,fun i => (x i).factorization,
      fun i => box_lift primes (hx.1 i) (hr i), ?_⟩
    rw [hs]
    exact ⟨M.support_mem hx,hx.2.2.1,fun r => ((bin hr r).mp (hx.2.2.2 r)).2⟩
  rintro ⟨z,k,hbox,hs,hn,hb⟩
  have h (i : ι) := box_project primes (hbox i).1
  simp only [fun i => (hbox i).2] at h
  have he : {i | z i = 1} = support x := Set.ext fun i => (h i).2.2.1.symm
  rw [he] at hs hb
  have hr : Restricted P x := fun i => (h i).2.1
  refine ⟨⟨fun i => (h i).1,hs.1,hn,fun r =>
    (bin hr r).mpr ⟨hs.2.2 r,fun hF p hp => ?_⟩⟩,hr⟩
  simp only [fun i => (h i).2.2.2 p hp]
  exact hb r hF p hp

/-- Linear log coordinates as functions of the listed exponents. -/
def logs (P : Finset ℕ) (k : ι → ℕ → ℕ) (i : ι) :=
  ∑ p ∈ P, Real.log p * k i p

/-- The transformed objective retains its physical units. The parameter
is held fixed here and its weights may include positive continuous factors. -/
def Cost.exponential (f : Cost A C) (t : ι → ℝ) (u : C) :=
  f.offset u + ∑ β ∈ f.terms, f.weight β u * Real.exp (∑ i, (β i : ℝ) * t i)

theorem monomial_exp {x : ι → ℕ} (hx : ∀ i, 0 < x i) {t : ι → ℝ}
    (ht : ∀ i, Real.log (x i) = t i) (β : ι → ℤ) :
    monomial x β = Real.exp (∑ i, (β i : ℝ) * t i) := by
  unfold monomial
  rw [Real.exp_sum]
  refine prod_congr rfl fun i _ => ?_
  rw [← ht i, ← Real.log_zpow, Real.exp_log (zpow_pos (Nat.cast_pos.mpr (hx i)) _)]

theorem Cost.exponential_eq (f : Cost A C) {x : ι → ℕ} (hx : ∀ i, 0 < x i)
    {t : ι → ℝ} (ht : ∀ i, Real.log (x i) = t i) (u : C) :
    f.value (x,u) = f.exponential t u := by
  simp only [value, exponential, monomial_exp hx ht]

/-- For a fixed physical point and objective value, the prime restriction
agrees with the logarithmic formulation including every upper row and
both signs of each additional equality. -/
theorem PositiveModel.lift_iff (M : PositiveModel A C σ ε) (f : Cost A C)
    (primes : ∀ p ∈ P, Nat.Prime p) (hc : ∀ r, 0 < M.num r)
    (listed : ∀ r, (M.num r).primeFactors ⊆ P ∧ (M.den r).primeFactors ⊆ P)
    (x : ι → ℕ) (u : C) (v : ℝ) :
    ((x,u) ∈ M.feasible ∧ Restricted P x ∧ f.value (x,u) = v) ↔
    ∃ k : ι → ℕ → ℕ,
      (∀ i, BoxRows P (M.cap i) 1 (k i) ∧ rebuild P (k i) = x i) ∧ u ∈ M.domain ∧
      (∀ r, ∀ p ∈ P, ∑ i, A r i * (k i p : ℤ) =
        ((M.num r).factorization p : ℤ) - (M.den r).factorization p) ∧
      (∀ j, (M.upper j).exponential (logs P k) u ≤ 0) ∧
      (∀ j, 0 < M.rhs j u ∧
        ∑ i, (M.extra j i : ℝ) * logs P k i = Real.log (M.rhs j u)) ∧
      f.exponential (logs P k) u = v := by
  have row (hr : Restricted P x) (hp : ∀ i, 0 < x i) (r : ρ) :=
    signed_balances (A r) hr hp (hc r) (M.den_pos r) (listed r).1 (listed r).2
  have extra (hp : ∀ i, 0 < x i) {t : ι → ℝ} (ht : ∀ i, Real.log (x i) = t i)
      (j : ε) : monomial x (M.extra j) = M.rhs j u ↔
      0 < M.rhs j u ∧ ∑ i, (M.extra j i : ℝ) * t i = Real.log (M.rhs j u) := by
    rw [monomial_exp hp ht]
    constructor
    · intro he
      rw [← he, Real.log_exp]
      exact ⟨Real.exp_pos _,rfl⟩
    · rintro ⟨h,e⟩
      rw [e,Real.exp_log h]
  constructor
  · rintro ⟨⟨hb,hd,hr,hu,he⟩,hx,hv⟩
    have hp (i : ι) : 0 < x i := (hb i).1
    let k : ι → ℕ → ℕ := fun i => (x i).factorization
    have ht (i : ι) : Real.log (x i) = logs P k i :=
      (congrArg (fun n : ℕ => Real.log n) (rebuild_exact (hp i) (hx i)).symm).trans
        (log_rebuild primes (k i))
    refine ⟨k,fun i => ?_,hd,fun r => (row hx hp r).mp (hr r),fun j => ?_,
      fun j => (extra hp ht j).mp (he j), (f.exponential_eq hp ht u).symm.trans hv⟩
    · simpa only [ite_eq_right (hp i).ne',one_mul] using box_lift primes (hb i).2 (hx i)
    · rw [← Cost.exponential_eq _ hp ht]
      exact hu j
  rintro ⟨k,hb,hd,hr,hu,he,hv⟩
  have h (i : ι) := box_project primes (hb i).1
  simp only [one_mul,fun i => (hb i).2] at h
  have hp (i : ι) : 0 < x i := by rw [← (hb i).2]; exact rebuild_pos primes _
  have hx : Restricted P x := fun i => (h i).2.1
  have ht (i : ι) : Real.log (x i) = logs P k i := by
    rw [← (hb i).2]
    exact log_rebuild primes _
  refine ⟨⟨fun i => ⟨hp i,(h i).1⟩,hd,fun r => (row hx hp r).mpr ?_,fun j => ?_,
    fun j => (extra hp ht j).mpr (he j)⟩,hx,(f.exponential_eq hp ht u).trans hv⟩
  · intro p hmem
    simp only [fun i => (h i).2.2.2 p hmem]
    exact hr r p hmem
  · exact ((M.upper j).exponential_eq hp ht u).le.trans (hu j)

end Formulation
end Minlp.PrimePurification
