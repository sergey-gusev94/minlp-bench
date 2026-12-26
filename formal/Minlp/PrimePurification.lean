module

public import Mathlib.Algebra.Order.Group.Indicator
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Data.Nat.Factorization.Defs

@[expose] public section

/-!
# Prime purification for integer monomial systems

Theorem and proposition of `report/theory/prime-purification/method.tex`.
The finite set of allowed primes is given. The projection is multiplicative,
including at zero. After applying it to the equations, the log difference
of the two positive vectors is a nonnegative kernel direction. This proves
the term comparison simultaneously for all the removed coordinates.
-/

namespace Minlp.PrimePurification

open Finset

noncomputable section

/-- Retain factors in P with their original multiplicities. Zero stays zero. -/
def retain (P : Finset ℕ) : ℕ →*₀ ℕ where
  toFun n := if n = 0 then 0 else (n.factorization.filter (· ∈ P)).prod (· ^ ·)
  map_zero' := by simp
  map_one' := by simp [Finsupp.filter_zero]
  map_mul' a b := by
    by_cases ha : a = 0
    · simp [ha]
    by_cases hb : b = 0
    · simp [hb]
    simp only [ite_eq_right ha, ite_eq_right hb, ite_eq_right (mul_ne_zero ha hb), Nat.factorization_mul ha hb,
      Finsupp.filter_add, Finsupp.prod_add_index' (fun i => pow_zero i) Nat.pow_add]

variable {P : Finset ℕ} {n : ℕ}

private lemma filter_le (P : Finset ℕ) (n : ℕ) :
    n.factorization.filter (· ∈ P) ≤ n.factorization := by
  intro p
  simp only [Finsupp.filter_apply]
  split <;> simp

theorem retain_dvd (P : Finset ℕ) (n : ℕ) : retain P n ∣ n := by
  by_cases hn : n = 0
  · simp [hn]
  simpa [retain, hn] using Nat.prod_pow_dvd_of_le_factorization (filter_le P n)

theorem retain_pos (P : Finset ℕ) (hn : 0 < n) : 0 < retain P n :=
  Nat.pos_of_dvd_of_pos (retain_dvd P n) hn

theorem retain_le (P : Finset ℕ) (n : ℕ) : retain P n ≤ n := by
  rcases Nat.eq_zero_or_pos n with h | h
  · simp [h]
  exact Nat.le_of_dvd h (retain_dvd P n)

theorem retain_factors (P : Finset ℕ) (n : ℕ) : (retain P n).primeFactors ⊆ P := by
  rcases Nat.eq_zero_or_pos n with h | h
  · simp [h]
  have eq : (retain P n).factorization = n.factorization.filter (· ∈ P) := by
    simpa [retain, h.ne'] using Nat.factorization_prod_pow_eq_self_of_le_factorization (filter_le P n)
  rw [← Nat.support_factorization, eq, Finsupp.support_filter]
  exact fun _ hp => (mem_filter.mp hp).2

theorem retain_eq (h : n.primeFactors ⊆ P) : retain P n = n := by
  rcases Nat.eq_zero_or_pos n with hn | hn
  · simp [hn]
  have eq : n.factorization.filter (· ∈ P) = n.factorization :=
    (Finsupp.filter_eq_self_iff _ _).mpr fun _ hp => h (Finsupp.mem_support_iff.mpr hp)
  simp [retain, hn.ne', eq, Nat.prod_factorization_pow_eq_self hn.ne']

variable {ι ρ : Type*} [Fintype ι] [Fintype ρ]

/-- Nonnegative integer powers, including absent factors with exponent zero. -/
def product (x e : ι → ℕ) := ∏ i, x i ^ e i

theorem product_retain (P : Finset ℕ) (x e : ι → ℕ) :
    product (retain P ∘ x) e = retain P (product x e) := by
  simp [product, map_prod]

/-- A rational equation written after clearing its denominator. -/
theorem retain_binomial {c d : ℕ} {x F G : ι → ℕ}
    (hc : c.primeFactors ⊆ P) (hd : d.primeFactors ⊆ P)
    (he : d * product x F = c * product x G) :
    d * product (retain P ∘ x) F = c * product (retain P ∘ x) G := by
  rw [product_retain, product_retain]
  simpa only [map_mul, retain_eq hc, retain_eq hd] using congrArg (retain P) he

/-- Signed integer exponents act on real casts of positive integer inputs. -/
def monomial (x : ι → ℕ) (β : ι → ℤ) : ℝ := ∏ i, (x i : ℝ) ^ β i

private theorem mono_pos {x : ι → ℕ} (hx : ∀ i, 0 < x i) (β : ι → ℤ) :
    0 < monomial x β :=
  prod_pos fun i _ => zpow_pos (Nat.cast_pos.mpr (hx i)) _

private theorem clear {x : ι → ℕ} (hx : ∀ i, 0 < x i) (β : ι → ℤ) {c d : ℕ} (hd : 0 < d) :
    monomial x β = (c : ℝ) / d ↔
      d * product x (fun i => (β i).toNat) = c * product x (fun i => (-β i).toNat) := by
  have eq (i : ι) : (x i : ℝ)^β i =
      (x i : ℝ)^(β i).toNat / (x i : ℝ)^(-β i).toNat := by
    rw [← zpow_natCast, ← zpow_natCast, ← zpow_sub₀ (Nat.cast_ne_zero.mpr (hx i).ne'),
      Int.toNat_sub_toNat_neg]
  have hn : (∏ i, (x i : ℝ)^(-β i).toNat) ≠ 0 :=
    prod_ne_zero_iff.mpr fun i _ => pow_ne_zero _ (Nat.cast_ne_zero.mpr (hx i).ne')
  unfold monomial product
  simp_rw [eq]
  rw [prod_div_distrib, div_eq_div_iff hn (Nat.cast_ne_zero.mpr hd.ne'), mul_comm _ (d : ℝ)]
  norm_cast

theorem retain_monomial {x : ι → ℕ} (hx : ∀ i, 0 < x i)
    {β : ι → ℤ} {c d : ℕ} (hd : 0 < d)
    (hcP : c.primeFactors ⊆ P) (hdP : d.primeFactors ⊆ P)
    (he : monomial x β = (c : ℝ) / d) :
    monomial (retain P ∘ x) β = (c : ℝ) / d :=
  (clear (fun i => retain_pos P (hx i)) β hd).mpr
    (retain_binomial hcP hdP ((clear hx β hd).mp he))

private theorem log_diff {x y : ι → ℕ} (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (β : ι → ℤ) :
    Real.log (monomial x β) - Real.log (monomial y β) =
      ∑ i, (β i : ℝ) * (Real.log (x i) - Real.log (y i)) := by
  unfold monomial
  rw [Real.log_prod (fun i _ => (zpow_pos (Nat.cast_pos.mpr (hx i)) (β i)).ne'),
    Real.log_prod (fun i _ => (zpow_pos (Nat.cast_pos.mpr (hy i)) (β i)).ne'),
    ← sum_sub_distrib]
  simp only [Real.log_zpow, mul_sub]

def Certificate (A : ρ → ι → ℤ) (β : ι → ℤ) : Prop :=
  ∃ w : ρ → ℝ, ∀ i, ∑ r, w r * A r i ≤ (β i : ℝ)

/-- The intrinsic cone condition, independent of how one certifies it. -/
def Admissible (A : ρ → ι → ℤ) (β : ι → ℤ) : Prop :=
  ∀ v : ι → ℝ, (∀ i, 0 ≤ v i) → (∀ r, ∑ i, (A r i : ℝ) * v i = 0) →
    0 ≤ ∑ i, (β i : ℝ) * v i

theorem Certificate.admissible {A : ρ → ι → ℤ} {β : ι → ℤ}
    (cert : Certificate A β) : Admissible A β := by
  intro v hv hker
  obtain ⟨w, hw⟩ := cert
  refine le_trans ?_ (sum_le_sum (s := univ) fun i _ =>
    mul_le_mul_of_nonneg_right (hw i) (hv i))
  simp_rw [sum_mul, mul_assoc]
  rw [sum_comm]
  simp_rw [← mul_sum, hker, mul_zero, sum_const_zero, le_refl]

omit [Fintype ρ]
/-- Componentwise reduction along an exact balance fiber improves every
certified monomial, including those with negative exponents. -/
theorem term_le {x y : ι → ℕ} {A : ρ → ι → ℤ}
    (hy : ∀ i, 0 < y i) (hle : y ≤ x)
    (he : ∀ r, monomial x (A r) = monomial y (A r))
    {β : ι → ℤ} (cert : Admissible A β) :
    monomial y β ≤ monomial x β := by
  have hx i := lt_of_lt_of_le (hy i) (hle i)
  apply (Real.log_le_log_iff (mono_pos hy β) (mono_pos hx β)).mp
  rw [← sub_nonneg, log_diff hx hy]
  refine cert _ (fun i => sub_nonneg.mpr
    (Real.log_le_log (Nat.cast_pos.mpr (hy i)) (Nat.cast_le.mpr (hle i)))) ?_
  intro r
  rw [← log_diff hx hy, he r, sub_self]

/-- Opposite signs give invariance for an extra monomial equality. -/
theorem term_eq {x y : ι → ℕ} {A : ρ → ι → ℤ}
    (hy : ∀ i, 0 < y i) (hle : y ≤ x)
    (he : ∀ r, monomial x (A r) = monomial y (A r))
    {β : ι → ℤ} (pos : Admissible A β) (neg : Admissible A (-β)) :
    monomial y β = monomial x β := by
  refine le_antisymm (term_le hy hle he pos) ?_
  have h := term_le hy hle he neg
  have inv (z : ι → ℕ) : monomial z (-β) = (monomial z β)⁻¹ := by
    simp [monomial, zpow_neg]
  rw [inv, inv] at h
  exact (inv_le_inv₀ (mono_pos hy β) (mono_pos (fun i => (hy i).trans_le (hle i)) β)).mp h

/-- A restriction is exact if feasibility and every claim of an attained
minimum agree on both domains. This does not require compactness. -/
def Exact {X : Type*} (F S : Set X) (f : X → ℝ) : Prop :=
  ((F ∩ S).Nonempty ↔ F.Nonempty) ∧
    ∀ v, IsLeast (f '' (F ∩ S)) v ↔ IsLeast (f '' F) v

theorem exact_of_representative {X : Type*} {F S : Set X} {f : X → ℝ}
    (rep : ∀ x ∈ F, ∃ y ∈ F ∩ S, f y ≤ f x) : Exact F S f := by
  have sub := Set.inter_subset_left (s := F) (t := S)
  constructor
  · refine ⟨fun h => h.mono sub, ?_⟩
    rintro ⟨x,hx⟩
    obtain ⟨y, hy, _⟩ := rep x hx
    exact ⟨y,hy⟩
  intro v
  have incl := Set.image_mono (f := f) sub
  constructor
  · intro h
    refine ⟨incl h.1, ?_⟩
    rintro _ ⟨x,hx,rfl⟩
    obtain ⟨y,hy,le⟩ := rep x hx
    exact (h.2 ⟨y,hy,rfl⟩).trans le
  · intro h
    refine ⟨?_, fun _ ha => h.2 (incl ha)⟩
    obtain ⟨x,hx,rfl⟩ := h.1
    obtain ⟨y,hy,le⟩ := rep x hx
    exact ⟨y, hy, le_antisymm le (h.2 ⟨y,hy.1,rfl⟩)⟩

def Restricted (P : Finset ℕ) (x : ι → ℕ) := ∀ i, (x i).primeFactors ⊆ P

section Positive
variable {C σ ε : Type*} {A : ρ → ι → ℤ}

/-- The unchanged parameter u : C may include continuous variables.
The coefficient can be any nonnegative function of u. -/
structure Cost (A : ρ → ι → ℤ) (C : Type*) where
  terms : Finset (ι → ℤ)
  weight : (ι → ℤ) → C → ℝ
  offset : C → ℝ
  nonneg : ∀ β ∈ terms, ∀ u, 0 ≤ weight β u
  ok : ∀ β ∈ terms, Admissible A β

def Cost.value (f : Cost A C) (z : (ι → ℕ) × C) : ℝ :=
  f.offset z.2 + ∑ β ∈ f.terms, f.weight β z.2 * monomial z.1 β

theorem Cost.improves (f : Cost A C) {x y : ι → ℕ} (u : C)
    (hy : ∀ i, 0 < y i) (hle : y ≤ x)
    (he : ∀ r, monomial x (A r) = monomial y (A r)) :
    f.value (y,u) ≤ f.value (x,u) :=
  add_le_add le_rfl (sum_le_sum fun β hβ =>
    mul_le_mul_of_nonneg_left (term_le hy hle he (f.ok β hβ)) (f.nonneg β hβ u))

/-- Upper rows are normalized to have right side zero. For each additional
equality the right side may depend on u, which stays fixed. -/
structure PositiveModel (A : ρ → ι → ℤ) (C σ ε : Type*) where
  cap : ι → ℕ
  domain : Set C
  num : ρ → ℕ
  den : ρ → ℕ
  den_pos : ∀ r, 0 < den r
  upper : σ → Cost A C
  extra : ε → ι → ℤ
  rhs : ε → C → ℝ
  both : ∀ j, Admissible A (extra j) ∧ Admissible A (-extra j)

variable (M : PositiveModel A C σ ε)

def PositiveModel.feasible : Set ((ι → ℕ) × C) :=
  {z | (∀ i, 0 < z.1 i ∧ z.1 i ≤ M.cap i) ∧ z.2 ∈ M.domain ∧
    (∀ r, monomial z.1 (A r) = (M.num r : ℝ) / M.den r) ∧
    (∀ j, (M.upper j).value z ≤ 0) ∧
    (∀ j, monomial z.1 (M.extra j) = M.rhs j z.2)}

theorem PositiveModel.representative
    (listed : ∀ r, (M.num r).primeFactors ⊆ P ∧ (M.den r).primeFactors ⊆ P)
    (f : Cost A C) {z} (hz : z ∈ M.feasible) :
    let y := (retain P ∘ z.1, z.2)
    y ∈ M.feasible ∧ Restricted P y.1 ∧ f.value y ≤ f.value z := by
  obtain ⟨bounds, domain, rows, upper, extra⟩ := hz
  have pos i := (bounds i).1
  have small : retain P ∘ z.1 ≤ z.1 := fun i => retain_le _ _
  have ypos : ∀ i, 0 < (retain P ∘ z.1) i := fun i => retain_pos _ (pos i)
  have eq r := retain_monomial pos (M.den_pos r) (listed r).1 (listed r).2 (rows r)
  have same r := (rows r).trans (eq r).symm
  exact ⟨⟨fun i => ⟨ypos i, (small i).trans (bounds i).2⟩, domain, eq,
      fun j => ((M.upper j).improves z.2 ypos small same).trans (upper j),
      fun j => (term_eq ypos small same (M.both j).1 (M.both j).2).trans (extra j)⟩,
    fun i => retain_factors _ _, f.improves z.2 ypos small same⟩

/-- Removing primes absent from the equation constants preserves feasibility
and the minimum of the full signed monomial model. -/
theorem PositiveModel.exact
    (listed : ∀ r, (M.num r).primeFactors ⊆ P ∧ (M.den r).primeFactors ⊆ P)
    (f : Cost A C) : Exact M.feasible {z | Restricted P z.1} f.value := by
  apply exact_of_representative
  intro z hz
  obtain ⟨feas, restr, cost⟩ := M.representative listed f hz
  exact ⟨_, ⟨feas, restr⟩, cost⟩

end Positive

section Zeros

/-- The support of an integer point, or the coordinates used by a product. -/
def support (x : ι → ℕ) := {i | 0 < x i}

theorem product_pos {x e : ι → ℕ} : 0 < product x e ↔ support e ⊆ support x := by
  rw [Nat.pos_iff_ne_zero, product, prod_ne_zero_iff]
  constructor
  · intro h i hi
    exact Nat.pos_iff_ne_zero.mpr fun hz =>
      h i (mem_univ _) (by rw [hz, zero_pow (Nat.ne_of_gt hi)])
  · intro h i _
    by_cases he : e i = 0
    · simp [he]
    exact pow_ne_zero _ (Nat.ne_of_gt (h (Nat.pos_of_ne_zero he)))

theorem product_mono (e : ι → ℕ) : Monotone fun x => product x e := by
  intro x y h
  exact prod_le_prod fun i _ => Nat.pow_le_pow_left (h i) _

/-- A Horn clause is an implication with a conjunction of positive premises.
An absent head forbids the conjunction. -/
def Horn (rules : Set (Set ι)) : Prop :=
  ∃ clauses : Set (Set ι × Option ι), ∀ S, S ∈ rules ↔
    ∀ c ∈ clauses, c.1 ⊆ S → ∃ i ∈ S, c.2 = some i

omit [Fintype ι] in
theorem Horn.inter {rules : Set (Set ι)} (h : Horn rules) {B : Set (Set ι)}
    (hne : B.Nonempty) (hsub : B ⊆ rules) : ⋂₀ B ∈ rules := by
  obtain ⟨clauses, h⟩ := h
  apply (h _).mpr
  intro c hc body
  have holds (T : Set ι) (hT : T ∈ B) :=
    (h T).mp (hsub hT) c hc (body.trans (Set.sInter_subset_of_mem hT))
  obtain ⟨S,hS⟩ := hne
  obtain ⟨i,_,eq⟩ := holds S hS
  refine ⟨i, Set.mem_sInter.mpr ?_, eq⟩
  intro T hT
  obtain ⟨j,hj,eq'⟩ := holds T hT
  exact Option.some.inj (eq.symm.trans eq') ▸ hj

/-- The upper rows may be any downward-closed numeric conditions.
The two positive coefficients of each row encode the cleared ratio. -/
structure ZeroModel (ι ρ : Type*) where
  cap : ι → ℕ
  F : ρ → ι → ℕ
  G : ρ → ι → ℕ
  c : ρ → ℕ
  d : ρ → ℕ
  positive : ∀ r, 0 < c r ∧ 0 < d r
  rules : Set (Set ι)
  numeric : Set (ι → ℕ)
  down : ∀ {x y}, x ∈ numeric → y ≤ x → y ∈ numeric

namespace ZeroModel

variable (M : ZeroModel ι ρ)

def supports : Set (Set ι) :=
  {S | S ∈ M.rules ∧ S ⊆ support M.cap ∧
    ∀ r, support (M.F r) ⊆ S ↔ support (M.G r) ⊆ S}

def feasible : Set (ι → ℕ) :=
  {x | x ≤ M.cap ∧ support x ∈ M.rules ∧ x ∈ M.numeric ∧
    ∀ r, M.d r * product x (M.F r) = M.c r * product x (M.G r)}

theorem support_mem {x} (hx : x ∈ M.feasible) : support x ∈ M.supports := by
  refine ⟨hx.2.1, fun i hi => lt_of_lt_of_le hi (hx.1 i), ?_⟩
  intro r
  rw [← product_pos, ← product_pos]
  have ⟨hc, hd⟩ := M.positive r
  have h := hx.2.2.2 r
  exact ⟨fun ha => Nat.pos_of_mul_pos_left (h ▸ Nat.mul_pos hd ha),
    fun hb => Nat.pos_of_mul_pos_left (h.symm ▸ Nat.mul_pos hc hb)⟩

omit [Fintype ι] in
/-- The least support is the intersection of all satisfying supports.
If none satisfies the rules, `support_mem` already excludes feasibility. -/
theorem least_support (h : Horn M.rules) (hne : M.supports.Nonempty) :
    IsLeast M.supports (⋂₀ M.supports) := by
  refine ⟨⟨h.inter hne (fun _ hS => hS.1), ?_, ?_⟩,
    fun _ hS => Set.sInter_subset_of_mem hS⟩
  · obtain ⟨S,hS⟩ := hne
    exact (Set.sInter_subset_of_mem hS).trans hS.2.1
  · intro r
    simp only [Set.subset_sInter_iff]
    exact ⟨fun hf T hT => (hT.2.2 r).mp (hf T hT), fun hg T hT => (hT.2.2 r).mpr (hg T hT)⟩

private theorem keep_product {x e : ι → ℕ} {S : Set ι} (h : support e ⊆ S) :
    product (S.indicator x) e = product x e := by
  refine prod_congr rfl fun i _ => ?_
  rcases Nat.eq_zero_or_pos (e i) with he | he
  · simp [he]
  rw [Set.indicator_of_mem (h he)]

/-- Project to any smaller satisfying support and delete unlisted factors.
Only constants from equations active on the target support are required. -/
theorem representative {x : ι → ℕ} (hx : x ∈ M.feasible)
    {S : Set ι} (hs : S ∈ M.supports) (sub : S ⊆ support x)
    (listed : ∀ r, support (M.F r) ⊆ S →
      (M.c r).primeFactors ⊆ P ∧ (M.d r).primeFactors ⊆ P) :
    ∃ y ∈ M.feasible, support y = S ∧ Restricted P y ∧ y ≤ x := by
  let z := S.indicator x
  let y := retain P ∘ z
  have sy : support y = S := by
    ext i
    change 0 < retain P (S.indicator x i) ↔ i ∈ S
    by_cases hi : i ∈ S
    · rw [Set.indicator_of_mem hi]
      exact iff_of_true (retain_pos P (sub hi)) hi
    simp [hi]
  have small : y ≤ x := fun i =>
    (retain_le P (z i)).trans (Set.indicator_le_self' (fun _ _ => Nat.zero_le _) i)
  refine ⟨y, ⟨small.trans hx.1, sy.symm ▸ hs.1, M.down hx.2.2.1 small, ?_⟩,
    sy, fun i => retain_factors _ _, small⟩
  intro r
  by_cases hF : support (M.F r) ⊆ S
  · have hG := (hs.2.2 r).mp hF
    apply retain_binomial (x := z) (listed r hF).1 (listed r hF).2
    rw [show product z (M.F r) = product x (M.F r) from keep_product hF,
      show product z (M.G r) = product x (M.G r) from keep_product hG]
    exact hx.2.2.2 r
  · have hG := mt (hs.2.2 r).mpr hF
    have zF : product y (M.F r) = 0 := Nat.eq_zero_of_not_pos (by rw [product_pos, sy]; exact hF)
    have zG : product y (M.G r) = 0 := Nat.eq_zero_of_not_pos (by rw [product_pos, sy]; exact hG)
    simp [zF,zG]

theorem exact {f : (ι → ℕ) → ℝ} (hf : Monotone f)
    (listed : ∀ r, (M.c r).primeFactors ⊆ P ∧ (M.d r).primeFactors ⊆ P) :
    Exact M.feasible {x | Restricted P x} f := by
  apply exact_of_representative
  intro x hx
  obtain ⟨y, hy, _, restr, le⟩ := M.representative hx (M.support_mem hx)
    (Set.Subset.refl _) (fun r _ => listed r)
  exact ⟨y, ⟨hy, restr⟩, hf le⟩

theorem horn_exact {f : (ι → ℕ) → ℝ} (hf : Monotone f) (horn : Horn M.rules)
    (listed : ∀ r, support (M.F r) ⊆ ⋂₀ M.supports →
      (M.c r).primeFactors ⊆ P ∧ (M.d r).primeFactors ⊆ P) :
    Exact M.feasible {x | support x = ⋂₀ M.supports ∧ Restricted P x} f := by
  apply exact_of_representative
  intro x hx
  have h := M.support_mem hx
  have least := M.least_support horn ⟨_,h⟩
  obtain ⟨y, hy, eq, restr, le⟩ := M.representative hx least.1 (least.2 h) listed
  exact ⟨y, ⟨hy, eq, restr⟩, hf le⟩

end ZeroModel
end Zeros
end
end Minlp.PrimePurification
