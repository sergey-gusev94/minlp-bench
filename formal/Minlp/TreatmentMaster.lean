module

public import Minlp.FiniteFarkas
public import Minlp.TreatmentPaths

@[expose] public section

/-!
# Restricted treatment masters

A finite master retains the circulation cone. Each column consists of its
entire readout and its source. The readout includes the supply coordinates.
The separate supply box is linked by an equality, so its prices can be
improved when a lower bound applies to every walk from the same source.
-/

noncomputable section
open Finset

namespace Minlp.TreatmentPaths

section Dual
variable {X R I : Type*} [AddCommGroup X] [Module ℝ X]

private def homRow (a : X →ₗ[ℝ] ℝ) (b : ℝ) : X × ℝ →ₗ[ℝ] ℝ :=
  a.comp (LinearMap.fst ℝ X ℝ) - b • LinearMap.snd ℝ X ℝ

private lemma homRow_apply (a : X →ₗ[ℝ] ℝ) (b t : ℝ) (x : X) :
    homRow a b (x,t) = a x - b * t := rfl

/-- Dualize the additional rows only. The bound includes feasible directions
of the retained rows at scale zero. No attainment assumption is needed. -/
theorem partial_duality [Fintype R] [Fintype I] (r : R → X →ₗ[ℝ] ℝ) (b : R → ℝ)
    (a : I → X →ₗ[ℝ] ℝ) (d : I → ℝ) (f : X →ₗ[ℝ] ℝ) {v : ℝ}
    (hv : IsGLB {w | ∃ x, (∀ j, b j ≤ r j x) ∧ (∀ i, d i ≤ a i x) ∧ f x = w} v) :
    ∃ m : I → ℝ, 0 ≤ m ∧ ∀ x t, 0 ≤ t → (∀ j, b j * t ≤ r j x) →
      v * t ≤ f x + ∑ i, m i * (d i * t - a i x) := by
  have pos (x : X) (t : ℝ) (ht : 0 < t) (hr : ∀ j, b j * t ≤ r j x)
      (ha : ∀ i, d i * t ≤ a i x) : v * t ≤ f x := by
    have scale (g : X →ₗ[ℝ] ℝ) (l : ℝ) : l ≤ g (t⁻¹ • x) ↔ l * t ≤ g x := by
      rw [map_smul, smul_eq_mul, ← div_eq_inv_mul, le_div_iff₀ ht]
    exact (scale f v).mp (hv.1 ⟨_, fun j => (scale _ _).mpr (hr j),
      fun i => (scale _ _).mpr (ha i), rfl⟩)
  have all (x : X) (t : ℝ) (ht : 0 ≤ t) (hr : ∀ j, b j * t ≤ r j x)
      (ha : ∀ i, d i * t ≤ a i x) : v * t ≤ f x := by
    rcases ht.eq_or_lt with e | h
    · subst t
      simp only [mul_zero] at *
      obtain ⟨x₀, hr₀, ha₀⟩ : ∃ x₀, (∀ j, b j ≤ r j x₀) ∧ (∀ i, d i ≤ a i x₀) := by
        by_contra h
        have : v + 1 ≤ v := hv.2 (by rintro _ ⟨x₀,hr₀,ha₀,_⟩; exact (h ⟨x₀,hr₀,ha₀⟩).elim)
        linarith
      have h₀ : v ≤ f x₀ := hv.1 ⟨x₀,hr₀,ha₀,rfl⟩
      by_contra! hn
      let z := (-f x) • x₀ + (f x₀ - v + 1) • x
      have row (g : X →ₗ[ℝ] ℝ) (l : ℝ) (h₁ : l ≤ g x₀) (h₂ : 0 ≤ g x) :
          l * (-f x) ≤ g z := by
        simp only [z, map_add, map_smul, smul_eq_mul]
        rw [mul_comm l]
        exact le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left h₁ (by linarith))
          (mul_nonneg (by linarith) h₂)
      have h := pos z _ (neg_pos.mpr hn) (fun j => row _ _ (hr₀ j) (hr j))
        (fun i => row _ _ (ha₀ i) (ha i))
      simp only [z, map_add, map_smul, smul_eq_mul] at h
      linarith
    · exact pos x t h hr ha
  let rows : Unit ⊕ R ⊕ I → X × ℝ →ₗ[ℝ] ℝ := Sum.elim (fun _ => LinearMap.snd ℝ X ℝ)
    (Sum.elim (fun j => homRow (r j) (b j)) (fun i => homRow (a i) (d i)))
  have hrows : ∀ z, (∀ j, (0 : ℝ) = 0 → 0 ≤ rows j z) → 0 ≤ homRow f v z := by
    rintro ⟨x,t⟩ hz
    exact sub_nonneg.mpr (all x t (hz (.inl ()) rfl)
      (fun j => sub_nonneg.mp (hz (.inr (.inl j)) rfl))
      (fun i => sub_nonneg.mp (hz (.inr (.inr i)) rfl)))
  obtain ⟨m, hm, _, he⟩ := Minlp.finite_farkas rows (fun _ => 0) (homRow f v) hrows
  refine ⟨fun i => m (.inr (.inr i)), fun i => hm _, fun x t ht hr => ?_⟩
  have e := he (x,t)
  simp only [Fintype.sum_sum_type, rows, Sum.elim_inl, Sum.elim_inr, homRow_apply,
    Fintype.sum_unique, LinearMap.snd_apply] at e
  have hn : 0 ≤ ∑ j, m (.inr (.inl j)) * (r j x - b j * t) :=
    sum_nonneg fun j _ => mul_nonneg (hm _) (sub_nonneg.mpr (hr j))
  simp_rw [← neg_sub (a _ x), mul_neg, sum_neg_distrib]
  linarith only [e, hn, mul_nonneg (hm (.inl default)) ht]

end Dual

/-- Linear data after substitution. `D` reads out a circulation described
by the homogeneous rows `T`. Columns are pairs of a readout and a source. -/
structure Master (Q C S I J R : Type*) [AddCommGroup Q] [Module ℝ Q]
    [AddCommGroup C] [Module ℝ C] where
  D : C →ₗ[ℝ] Q
  T : R → C →ₗ[ℝ] ℝ
  A : I → Q →ₗ[ℝ] ℝ
  B : I → J → ℝ
  r : I → ℝ
  w : Q →ₗ[ℝ] ℝ
  v : J → ℝ
  a : S → ℝ
  b : S → ℝ
  l : J → ℝ
  h : J → ℝ
  ha : 0 ≤ a
  hab : a ≤ b
  hlh : l ≤ h

namespace Master

variable {Q C S I J R : Type*} [AddCommGroup Q] [Module ℝ Q]
    [AddCommGroup C] [Module ℝ C] [Fintype S] [Fintype I] [Fintype J]
    [DecidableEq S] (M : Master Q C S I J R) (F : Finset (Q × S))

def cone (c : C) := ∀ j, 0 ≤ M.T j c

def readout (z : Q × S → ℝ) (c : C) : Q := ∑ P ∈ F, z P • P.1 + M.D c

def supplied (z : Q × S → ℝ) (s : S) := ∑ P ∈ F with P.2 = s, z P

def values : Set ℝ :=
  {u | ∃ z c W y, (∀ P ∈ F, 0 ≤ z P) ∧ M.cone c ∧ M.a ≤ W ∧ W ≤ M.b ∧
    M.l ≤ y ∧ y ≤ M.h ∧ (∀ i, M.A i (M.readout F z c) + ∑ j, y j * M.B i j ≤ M.r i) ∧
    supplied F z = W ∧ M.w (M.readout F z c) + ∑ j, y j * M.v j = u}

/-- Finite combinations drawn from an arbitrary set of walk columns. -/
def lifted (walks : Set (Q × S)) : Set ℝ := {u | ∃ G : Finset (Q × S),
  ↑G ⊆ walks ∧ u ∈ M.values G}

def price (φ : I → ℝ) := M.w + ∑ i, φ i • M.A i

def auxPrice (φ : I → ℝ) (j : J) := M.v j + ∑ i, φ i * M.B i j

def bound (φ : I → ℝ) (η : S → ℝ) :=
  boxValue η M.a M.b + boxValue (M.auxPrice φ) M.l M.h - ∑ i, φ i * M.r i

/-- The circulation and walk inequalities are the reduced cost conditions
after minimizing over the retained cone and nonnegative column weights. -/
structure Prices (u : ℝ) (φ : I → ℝ) (σ : S → ℝ) : Prop where
  nonneg : 0 ≤ φ
  circulation : ∀ c, M.cone c → 0 ≤ M.price φ (M.D c)
  column : ∀ P ∈ F, σ P.2 ≤ M.price φ P.1
  value : M.bound φ σ = u

private abbrev Vars (Q C S J : Type*) :=
  (Q × S → ℝ) × C × (S → ℝ) × (J → ℝ)

private def read : Vars Q C S J →ₗ[ℝ] Q where
  toFun x := M.readout F x.1 x.2.1
  map_add' x y := by simp [readout, add_smul, sum_add_distrib, add_add_add_comm]
  map_smul' a x := by simp [readout, smul_add, Finset.smul_sum, mul_smul]

private def link (s : S) : Vars Q C S J →ₗ[ℝ] ℝ where
  toFun x := supplied F x.1 s - x.2.2.1 s
  map_add' x y := by simp [supplied, sum_add_distrib, add_sub_add_comm]
  map_smul' a x := by simp [supplied, mul_sum, mul_sub]

private def aux (v : J → ℝ) : Vars Q C S J →ₗ[ℝ] ℝ where
  toFun x := ∑ j, x.2.2.2 j * v j
  map_add' x y := by simp [add_mul, sum_add_distrib]
  map_smul' a x := by simp [mul_sum, mul_assoc]

private def objective := M.w.comp (M.read F) + aux M.v

private def base : ↥F ⊕ R ⊕ S ⊕ S ⊕ J ⊕ J → Vars Q C S J →ₗ[ℝ] ℝ :=
  let rest := LinearMap.snd ℝ (Q × S → ℝ) (C × (S → ℝ) × (J → ℝ))
  let boxes := (LinearMap.snd ℝ C ((S → ℝ) × (J → ℝ))).comp rest
  let W := (LinearMap.fst ℝ (S → ℝ) (J → ℝ)).comp boxes
  let y := (LinearMap.snd ℝ (S → ℝ) (J → ℝ)).comp boxes
  Sum.elim (fun P => (LinearMap.proj P.val).comp (LinearMap.fst ℝ _ _))
    (Sum.elim (fun j => (M.T j).comp ((LinearMap.fst ℝ _ _).comp rest))
      (Sum.elim (fun s => (LinearMap.proj s).comp W)
        (Sum.elim (fun s => -((LinearMap.proj s).comp W))
          (Sum.elim (fun j => (LinearMap.proj j).comp y)
            (fun j => -((LinearMap.proj j).comp y))))))

private def rhs : ↥F ⊕ R ⊕ S ⊕ S ⊕ J ⊕ J → ℝ :=
  Sum.elim 0 (Sum.elim 0 (Sum.elim M.a (Sum.elim (-M.b) (Sum.elim M.l (-M.h)))))

private def rows : I ⊕ S ⊕ S → Vars Q C S J →ₗ[ℝ] ℝ :=
  Sum.elim (fun i => -((M.A i).comp (M.read F) + aux (M.B i)))
    (Sum.elim (link F) (fun s => -link F s))

private def limits : I ⊕ S ⊕ S → ℝ := Sum.elim (-M.r) 0

omit [Fintype S] [Fintype I] [Fintype J] [DecidableEq S] in
private lemma base_iff (z c W y) (t : ℝ) :
    (∀ j, M.rhs F j * t ≤ M.base F j (z,c,W,y)) ↔
    (∀ P ∈ F, 0 ≤ z P) ∧ M.cone c ∧ (∀ s, M.a s * t ≤ W s) ∧
      (∀ s, W s ≤ M.b s * t) ∧ (∀ j, M.l j * t ≤ y j) ∧ (∀ j, y j ≤ M.h j * t) := by
  simp [rhs, base, cone, Sum.forall, Subtype.forall, neg_mul]

omit [AddCommGroup Q] [Module ℝ Q] [Fintype S] [Fintype I] [Fintype J] in
private lemma link_apply (z) (c : C) (W) (y : J → ℝ) (s) :
    link F s (z,c,W,y) = supplied F z s - W s := rfl

omit [Fintype S] [Fintype I] [Fintype J] [DecidableEq S] in
private lemma read_apply (z c) (W : S → ℝ) (y : J → ℝ) :
    M.read F (z,c,W,y) = M.readout F z c := rfl

omit [Fintype S] [Fintype I] in
private lemma values_eq :
    M.values F = {u | ∃ x, (∀ j, M.rhs F j ≤ M.base F j x) ∧
      (∀ i, M.limits i ≤ M.rows F i x) ∧ M.objective F x = u} := by
  ext u
  simp only [values, Set.mem_ofPred_eq, Prod.exists]
  have hb (z c W y) := M.base_iff F z c W y 1
  simp only [mul_one] at hb
  simp only [hb, Sum.forall, limits, rows, objective, read_apply, link_apply, aux, Sum.elim_inl,
    Sum.elim_inr, Pi.neg_apply, Pi.zero_apply, LinearMap.neg_apply, LinearMap.add_apply,
    LinearMap.comp_apply, LinearMap.coe_mk, AddHom.coe_mk, neg_le_neg_iff, neg_nonneg,
    sub_nonneg, sub_nonpos, Pi.le_def, and_assoc]
  simp only [← Pi.le_def, le_antisymm_iff, and_assoc, and_left_comm, and_comm]

omit [Fintype S] [DecidableEq S] in
private lemma side (φ : I → ℝ) (q : Q) (y : J → ℝ) (t : ℝ) :
    M.w q + (∑ j, y j * M.v j) +
      (∑ i, φ i * (-M.r i * t - -(M.A i q + ∑ j, y j * M.B i j))) =
    M.price φ q + (∑ j, y j * M.auxPrice φ j) - (∑ i, φ i * M.r i) * t := by
  simp only [price, auxPrice, LinearMap.add_apply, LinearMap.sum_apply, LinearMap.smul_apply,
    smul_eq_mul, sub_neg_eq_add, neg_mul, mul_neg, mul_add, mul_sum, sum_mul, sum_add_distrib,
    sum_neg_distrib, mul_assoc]
  rw [sum_comm (f := fun j i => y j * (φ i * M.B i j))]
  simp_rw [mul_left_comm (y _) (φ _)]
  ring

private lemma lagrange (m : I ⊕ S ⊕ S → ℝ) (z c W y) (t : ℝ) :
    M.objective F (z,c,W,y) + (∑ i, m i * (M.limits i * t - M.rows F i (z,c,W,y))) =
      M.price (fun i => m (.inl i)) (M.readout F z c) +
      (∑ j, y j * M.auxPrice (fun i => m (.inl i)) j) -
      (∑ i, m (.inl i) * M.r i) * t +
      ∑ s, (W s - supplied F z s) * (m (.inr (.inl s)) - m (.inr (.inr s))) := by
  simp only [Fintype.sum_sum_type, limits, rows, objective, read_apply, link_apply, aux,
    Sum.elim_inl, Sum.elim_inr, Pi.neg_apply, Pi.zero_apply, LinearMap.neg_apply,
    LinearMap.add_apply, LinearMap.comp_apply, LinearMap.coe_mk, AddHom.coe_mk]
  rw [← add_assoc, M.side (fun i => m (.inl i)), ← sum_add_distrib]
  congr 1
  exact sum_congr rfl fun s _ => by ring

omit [Fintype S] [Fintype I] [DecidableEq S] in
private lemma box_min (p l h : J → ℝ) (hlh : l ≤ h) :
    ∃ y, l ≤ y ∧ y ≤ h ∧ (∑ j, y j * p j) = boxValue p l h := by
  refine ⟨fun j => if 0 ≤ p j then l j else h j, fun j => ?_, fun j => ?_,
    sum_congr rfl fun j _ => ?_⟩
  · dsimp only
    split <;> simp [hlh j]
  · dsimp only
    split <;> simp [hlh j]
  · dsimp only
    split
    · exact (min_eq_left (mul_le_mul_of_nonneg_right (hlh j) ‹_›)).symm
    · exact (min_eq_right (mul_le_mul_of_nonpos_right (hlh j) (le_of_not_ge ‹_›))).symm

omit [Fintype J] in
/-- Sum a walk certificate over any finite nonnegative mixture and add the
circulation. The column set need not be the one used to obtain prices. -/
theorem cut {φ : I → ℝ} {η : S → ℝ}
    (hc : ∀ c, M.cone c → 0 ≤ M.price φ (M.D c))
    (hη : ∀ P ∈ F, η P.2 ≤ M.price φ P.1)
    {z : Q × S → ℝ} {c : C} {W : S → ℝ}
    (hz : ∀ P ∈ F, 0 ≤ z P) (hc' : M.cone c) (hw : supplied F z = W) :
    ∑ s, W s * η s ≤ M.price φ (M.readout F z c) := by
  subst W
  have e : (∑ s, supplied F z s * η s) = ∑ P ∈ F, z P * η P.2 := by
    simp only [supplied, sum_filter, sum_mul, ite_mul, zero_mul]
    rw [sum_comm]
    simp
  rw [e, readout, map_add, map_sum]
  refine le_add_of_le_of_nonneg (sum_le_sum fun P hP => ?_) (hc _ hc')
  rw [map_smul, smul_eq_mul]
  exact mul_le_mul_of_nonneg_left (hη P hP) (hz P hP)

omit [DecidableEq S] in
/-- Any relaxation containing the cut, the boxes and the side rows with
positive multipliers inherits the bound. -/
theorem cut_lower {φ : I → ℝ} {η W : S → ℝ} {q : Q} {y : J → ℝ}
    (hφ : 0 ≤ φ) (ha : M.a ≤ W) (hb : W ≤ M.b) (hl : M.l ≤ y) (hh : y ≤ M.h)
    (hrow : ∀ i, 0 < φ i → M.A i q + ∑ j, y j * M.B i j ≤ M.r i)
    (hcut : ∑ s, W s * η s ≤ M.price φ q) :
    M.bound φ η ≤ M.w q + ∑ j, y j * M.v j := by
  have hw := (box_le η ha hb).trans hcut
  have hy := box_le (M.auxPrice φ) hl hh
  calc
    _ ≤ M.price φ q + (∑ j, y j * M.auxPrice φ j) - (∑ i, φ i * M.r i) * 1 := by
      rw [mul_one]
      exact sub_le_sub (add_le_add hw hy) le_rfl
    _ ≤ _ := by
      rw [← M.side]
      refine add_le_of_nonpos_right (sum_nonpos fun i _ => ?_)
      rcases (show 0 ≤ φ i from hφ i).eq_or_lt with he|hp
      · simp [← he]
      · rw [mul_one]
        exact mul_nonpos_of_nonneg_of_nonpos hp.le (sub_nonpos.mpr (neg_le_neg (hrow i hp)))

/-- Weak duality for one finite set of walks. -/
theorem lower {φ : I → ℝ} {η : S → ℝ}
    (hφ : 0 ≤ φ) (hc : ∀ c, M.cone c → 0 ≤ M.price φ (M.D c))
    (hη : ∀ P ∈ F, η P.2 ≤ M.price φ P.1) :
    M.bound φ η ∈ lowerBounds (M.values F) := by
  rintro _ ⟨z,c,W,y,hz,hc',ha,hb,hl,hh,hrow,hw,rfl⟩
  exact M.cut_lower hφ ha hb hl hh (fun i _ => hrow i) (M.cut F hc hη hz hc' hw)

/-- Every finite restricted value admits exact prices. Varying circulation
and column weights at scale zero gives their reduced costs. At scale one
we can set all these variables to zero and attain both box minima. -/
theorem prices [Fintype R] {u : ℝ} (hu : IsGLB (M.values F) u) :
    ∃ φ σ, M.Prices F u φ σ := by
  classical
  have h := hu
  rw [M.values_eq] at h
  obtain ⟨m,hm,hdual⟩ := partial_duality _ _ _ _ _ h
  let φ := fun i => m (.inl i)
  let σ := fun s => m (.inr (.inl s)) - m (.inr (.inr s))
  have hφ : 0 ≤ φ := fun i => hm _
  have dual (z : Q × S → ℝ) (c : C) (W : S → ℝ) (y : J → ℝ) (t : ℝ)
      (ht : 0 ≤ t) (hz : ∀ P ∈ F, 0 ≤ z P) (hc : M.cone c)
      (ha : ∀ s, M.a s * t ≤ W s) (hb : ∀ s, W s ≤ M.b s * t)
      (hl : ∀ j, M.l j * t ≤ y j) (hh : ∀ j, y j ≤ M.h j * t) :
      u * t ≤ M.price φ (M.readout F z c) + (∑ j, y j * M.auxPrice φ j) -
        (∑ i, φ i * M.r i) * t + ∑ s, (W s - supplied F z s) * σ s := by
    have e := hdual _ t ht ((M.base_iff F z c W y t).mpr ⟨hz,hc,ha,hb,hl,hh⟩)
    rw [M.lagrange] at e
    exact e
  have hzero : M.cone 0 := fun j => by simp
  have ray (z c) (hz : ∀ P ∈ F, 0 ≤ z P) (hc : M.cone c) :
      (∑ s, supplied F z s * σ s) ≤ M.price φ (M.readout F z c) := by
    have d := dual z c 0 0 0 le_rfl hz hc (by simp) (by simp) (by simp) (by simp)
    simpa [neg_mul, ← sub_eq_add_neg] using d
  have hc (c) (hc : M.cone c) : 0 ≤ M.price φ (M.D c) := by
    simpa [readout, supplied] using ray 0 c (by simp) hc
  have hP (P) (hp : P ∈ F) : σ P.2 ≤ M.price φ P.1 := by
    let z : Q × S → ℝ := fun p => if p = P then 1 else 0
    have he (s) : supplied F z s = if P.2 = s then 1 else 0 := by
      simp [supplied, z, hp]
    have d := ray z 0 (fun p _ => by unfold z; split <;> simp) hzero
    simp_rw [he] at d
    simpa [readout, z, hp, ite_smul, ite_mul] using d
  refine ⟨φ,σ,hφ,hc,hP,le_antisymm (hu.2 (M.lower F hφ hc hP)) ?_⟩
  obtain ⟨W,ha,hb,hW⟩ := box_min σ _ _ M.hab
  obtain ⟨y,hl,hh,hy⟩ := box_min (M.auxPrice φ) _ _ M.hlh
  have d := dual 0 0 W y 1 zero_le_one (by simp) hzero
    (fun s => by simpa using ha s) (fun s => by simpa using hb s)
    (fun j => by simpa using hl j) (fun j => by simpa using hh j)
  simp only [readout, supplied, Pi.zero_apply, zero_smul, sum_const_zero, map_zero,
    zero_add, sub_zero, mul_one, hW, hy] at d
  unfold bound
  linarith only [d]

variable {M F} {φ : I → ℝ} {σ η : S → ℝ} {u : ℝ} {walks : Set (Q × S)}

/-- Any lower bounds certified on the full set of walks yield a valid
lower bound, whether or not they dominate the linking prices. -/
theorem Prices.lifted_lower (hp : M.Prices F u φ σ)
    (hη : ∀ P ∈ walks, η P.2 ≤ M.price φ P.1) :
    M.bound φ η ∈ lowerBounds (M.lifted walks) := by
  rintro _ ⟨G,hG,h⟩
  exact M.lower G hp.nonneg hp.circulation (fun P hP => hη P (hG hP)) h

/-- If the walk certificates dominate the linking prices, the bound,
restricted optimum and lifted optimum coincide. -/
theorem Prices.exact (hp : M.Prices F u φ σ) (hu : IsGLB (M.values F) u)
    (hF : ↑F ⊆ walks) (hη : ∀ P ∈ walks, η P.2 ≤ M.price φ P.1) (hσ : σ ≤ η) :
    IsGLB (M.lifted walks) u ∧ M.bound φ η = u := by
  have low := hp.lifted_lower hη
  have upper (l : ℝ) (hl : l ∈ lowerBounds (M.lifted walks)) : l ≤ u :=
    hu.2 (fun _ hv => hl ⟨F,hF,hv⟩)
  have value := master_exact σ η M.a M.b
    (boxValue (M.auxPrice φ) M.l M.h - ∑ i, φ i * M.r i) (M.bound φ η) u
    M.ha M.hab hσ (by rw [← hp.value, bound, add_sub_assoc])
    (by rw [bound, add_sub_assoc]) (upper _ low)
  exact ⟨⟨value.1 ▸ low, fun l hl => upper l hl⟩,value.1⟩

omit [Fintype S] [Fintype J] [DecidableEq S] in
/-- An empty source needs no pricing call. Replace its bound by the
linking price, preserving validity and the dominance test. -/
theorem empty_sources
    (hη : ∀ P ∈ walks, η P.2 ≤ M.price φ P.1)
    (hσ : ∀ P ∈ walks, σ P.2 ≤ η P.2) :
    ∃ η' : S → ℝ, σ ≤ η' ∧ (∀ P ∈ walks, η' P.2 ≤ M.price φ P.1) ∧
      (∀ P ∈ walks, η' P.2 = η P.2) ∧
      (∀ s, (∀ P ∈ walks, P.2 ≠ s) → η' s = σ s) := by
  classical
  let b := fun s => if ∃ P ∈ walks, P.2 = s then η s else σ s
  have same (P) (h : P ∈ walks) : b P.2 = η P.2 := ite_eq_left ⟨P,h,rfl⟩
  refine ⟨b,fun s => ?_,fun P h => (same P h).le.trans (hη P h),same,fun s h => ?_⟩
  · unfold b
    split
    · rename_i h
      obtain ⟨P,hP,rfl⟩ := h
      exact hσ P hP
    · exact le_rfl
  · exact ite_eq_right (by rintro ⟨P,hP,e⟩; exact h P hP e)

end Master
end Minlp.TreatmentPaths
