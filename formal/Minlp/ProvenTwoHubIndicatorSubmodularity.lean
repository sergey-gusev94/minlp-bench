module

public import Minlp.HubCertificate
public import Minlp.ProvenBorderedZMatrixLifts

@[expose] public section

/-!
# Polynomial-size two-hub certificates

For `report/theory/two-hub-indicator-submodularity/details.tex`.
The rational data have numerators and denominators bounded in magnitude by
two to the power L. We bound each number needed by the certificate with an
explicit polynomial exponent. The bounds use only the dimensions and L.
They include the singular case and do not measure the time to find a proof.
-/

noncomputable section
namespace Minlp

open Matrix Finset BorderedZ
open scoped Classical

variable {I J : Type*} [Fintype I] [Fintype J] {L : ℕ}

/-- Replace nonnegative coordinates while preserving every weak comparison
with the specified linear forms. Equalities are therefore preserved too. -/
private theorem short_nonnegative (A : J → I → ℚ) (b : J → ℚ)
    (ha : ∀ j i, Small L (A j i)) (hb : ∀ j, Small L (b j))
    (x : I → ℚ) (hx : ∀ i, 0 ≤ x i) :
    ∃ y : I → ℚ, (∀ i, Small (solveBits (Fintype.card I) L) (y i)) ∧
      (∀ i, 0 ≤ y i) ∧ (∀ i, x i ≤ 0 → y i ≤ 0) ∧
      ∀ j, (b j ≤ ∑ i, A j i * x i → b j ≤ ∑ i, A j i * y i) ∧
        ((∑ i, A j i * x i) ≤ b j → (∑ i, A j i * y i) ≤ b j) := by
  let B := fromRows (Matrix.of A) (1 : Matrix I I ℚ)
  let d := Sum.elim b (0 : I → ℚ)
  have hB : ∀ j i, Small L (B j i) := by
    rintro (j | j) i
    · exact ha j i
    simp only [B, fromRows_apply_inr, Matrix.one_apply]
    split
    · exact Small.one _
    exact Small.zero _
  have hd : ∀ j, Small L (d j) := by
    rintro (j | j)
    · exact hb j
    exact Small.zero _
  obtain ⟨y,size,ok⟩ := small_point hB hd x
  refine ⟨y,size,fun i => ?_,fun i => ?_,fun j => ok (.inl j)⟩
  · have h : 0 ≤ x i → 0 ≤ y i := by simpa [B,d,fromRows_mulVec] using (ok (.inr i)).1
    exact h (hx i)
  simpa [B,d,fromRows_mulVec] using (ok (.inr i)).2

namespace BoxRational

/-- Bound both the box coordinates and gradient signs by a single system
of linear forms. When a bound was tight it remains tight, so the replacement
cannot activate a previously vacuous gradient comparison. -/
theorem small_certificate {Q : I → I → ℚ} {b u : I → ℚ}
    (hQ : ∀ i j, Small L (Q i j)) (hb : ∀ i, Small L (b i)) (hu : ∀ i, Small L (u i))
    (symm : ∀ i j, Q i j = Q j i) (pos : 0 ≤ u) :
    ∃ y : I → ℚ, Certificate Q b u y ∧
      ∀ i, Small (solveBits (Fintype.card I) L) (y i) := by
  obtain ⟨x,hx⟩ := exists_certificate Q b u symm pos
  let A := Sum.elim Q (fun i j => if i = j then (1 : ℚ) else 0)
  let d := Sum.elim b u
  have ha : ∀ i j, Small L (A i j) := by
    rintro (i | i) j
    · exact hQ i j
    simp only [A,Sum.elim_inr]
    split
    · exact Small.one _
    exact Small.zero _
  have hd : ∀ i, Small L (d i) := by
    rintro (i | i)
    · exact hb i
    exact hu i
  obtain ⟨y,size,nonneg,zero,ok⟩ := short_nonnegative A d ha hd x hx.feasible.1
  have cap (i : I) : (u i ≤ x i → u i ≤ y i) ∧ (x i ≤ u i → y i ≤ u i) := by
    simpa [A,d,ite_mul] using ok (.inr i)
  refine ⟨y,⟨⟨nonneg,fun i => (cap i).2 (hx.feasible.2 i)⟩,fun i hi => ?_,fun i hi => ?_⟩,size⟩
  · have lt : x i < u i := lt_of_not_ge (fun he => hi.not_ge ((cap i).1 he))
    exact sub_nonneg.mpr ((ok (.inl i)).1 (sub_nonneg.mp (hx.lower i lt)))
  · have positive : 0 < x i := lt_of_not_ge (fun he => hi.not_ge (zero i he))
    exact sub_nonpos.mpr ((ok (.inl i)).2 (sub_nonpos.mp (hx.upper i positive)))

end BoxRational

namespace TwoHub.MarginLP

/-- The multiplier bound depends on the number of inequalities in the
margin LP, including the retained coordinate bounds. -/
theorem small_dual (p : MarginLP J I) (ha : ∀ j i, Small L (p.A j i))
    (hb : ∀ j, Small L (p.b j)) (hc : ∀ j, Small L (p.c j))
    {w : J → ℚ} (hw : p.Dual w) :
    ∃ v, p.Dual v ∧ ∀ j, Small (solveBits (Fintype.card J) L) (v j) := by
  let A : Bool ⊕ I → J → ℚ :=
    Sum.elim (fun z => if z then p.c else p.b) (fun i j => p.A j i)
  let d : Bool ⊕ I → ℚ := Sum.elim (fun z => if z then 1 else 0) (fun _ => 0)
  have hA : ∀ i j, Small L (A i j) := by
    rintro ((_ | _) | i) j
    · exact hb j
    · exact hc j
    exact ha j i
  have hd : ∀ i, Small L (d i) := by
    rintro ((_ | _) | i)
    · exact Small.zero _
    · exact Small.one _
    exact Small.zero _
  obtain ⟨v,size,nonneg,_,ok⟩ := short_nonnegative A d hA hd w hw.1
  have keep (i) (eq : (∑ j, A i j * w j) = d i) : (∑ j, A i j * v j) = d i :=
    le_antisymm ((ok i).2 eq.le) ((ok i).1 eq.ge)
  exact ⟨v,⟨nonneg,keep (.inl true) hw.2.1,fun i => keep (.inr i) (hw.2.2.1 i),
    (ok (.inl false)).2 hw.2.2.2⟩,size⟩

end TwoHub.MarginLP

namespace TwoHub.Data

open Sum

/-- One bound on the rational input entries. -/
structure InputSize (D : Data I) (L : ℕ) : Prop where
  matrix : ∀ i j, Small L (D.Q i j)
  linear : ∀ i, Small L (D.b i)
  width : ∀ i, Small L (D.u i)
  fee : ∀ i, Small L (D.c i)

def inverseBits (L : ℕ) := (L + L + (L + L) + 1) + (L + L + (L + L) + 1)
def reachBits (m L : ℕ) := solveBits ((2 + m) * 2) (L + inverseBits L + 1)
def pointBits (m L : ℕ) := solveBits (2 + m) L

/-- Polynomial bound for a box value including all activation charges. -/
def totalBits (m L : ℕ) :=
  let k := pointBits m L
  let row := (2 + m) * (L + k + 1)
  let cost := (2 + m) * (k + (row + (1 + L) + 1) + 1)
  let fee := (L + L + 1) + m * (L + 1) + 1
  fee + cost + 1

variable {D : Data I}

omit [Fintype I] in
private theorem small_inverse (h : D.InputSize L) (z : Bool) {x y : ℚ}
    (hx : Small L x) (hy : Small L y) : Small (inverseBits L) (D.inverseRow z x y) := by
  let a := h.matrix (.inl false) (.inl false)
  let b := h.matrix (.inl false) (.inl true)
  let c := h.matrix (.inl true) (.inl true)
  dsimp only [inverseRow]
  rw [sq]
  apply Small.div _ ((a.mul c).sub (b.mul b))
  cases z
  · exact (c.mul hx).sub (b.mul hy)
  exact (a.mul hy).sub (b.mul hx)

variable [DecidableEq I]

/-- Supply small multipliers exactly when the structural test needs them. -/
theorem small_test (h : D.InputSize L) (sub : D.problem.Submodular) :
    ∃ w, D.Test w ∧ ∀ j, Small (reachBits (Fintype.card I) L) (w j) := by
  obtain ⟨w,pass⟩ := D.test_iff.mp sub
  rcases pass with easy | easy | easy | dual
  · exact ⟨0,Or.inl easy,fun _ => Small.zero _⟩
  · exact ⟨0,Or.inr (Or.inl easy),fun _ => Small.zero _⟩
  · exact ⟨0,Or.inr (Or.inr (Or.inl easy)),fun _ => Small.zero _⟩
  let B := L + inverseBits L + 1
  have le : inverseBits L ≤ B := by unfold B; omega
  have ha (j i) : Small B (D.reachLP.A j i) := by
    have coeff : Small B (D.coefficient j.1 i) := by
      rcases j with ⟨z | k,_⟩
      · exact (small_inverse h z (h.matrix _ _).neg (h.matrix _ _).neg).mono le
      simp only [coefficient, Sum.elim_inr]
      split
      · exact Small.one _
      exact Small.zero _
    unfold reachLP
    dsimp only
    split
    · exact coeff.neg
    exact coeff
  have hb (j) : Small B (D.reachLP.b j) := by
    have k : Small (inverseBits L) (D.constTerm j.1) := by
      rcases j with ⟨z | i,_⟩
      · exact small_inverse h z (h.linear _) (h.linear _)
      exact Small.zero _
    unfold reachLP
    dsimp only
    split
    · exact (h.width _).sub k
    exact k.mono le
  have hc (j) : Small B (D.reachLP.c j) := by
    rcases j with ⟨z | i,_⟩
    · exact Small.one _
    exact Small.zero _
  obtain ⟨v,hv,size⟩ := D.reachLP.small_dual ha hb hc dual
  refine ⟨v,Or.inr (Or.inr (Or.inr hv)),?_⟩
  simpa only [Fintype.card_prod,Fintype.card_sum,Fintype.card_bool,reachBits,B] using size

omit [DecidableEq I] in
/-- Uniform optimizer bound over all four branches and all prefix queries. -/
theorem small_point_query (h : D.InputSize L) (δ : Bool × Bool) (a : I → Bool) :
    ∃ x, BoxRational.Certificate D.Q D.b (D.limit δ a) x ∧
      ∀ i, Small (pointBits (Fintype.card I) L) (x i) := by
  have hu (i) : Small L (D.limit δ a i) := by
    rcases i with (_ | _) | i <;> simp only [limit] <;> split
    all_goals first | exact h.width _ | exact Small.zero _
  simpa only [Fintype.card_sum,Fintype.card_bool,pointBits] using BoxRational.small_certificate
    h.matrix h.linear hu D.symm (D.limit_nonneg δ a)

omit [DecidableEq I] in
theorem small_total (h : D.InputSize L) (δ : Bool × Bool) (a : I → Bool)
    {x : (Bool ⊕ I) → ℚ} (hx : ∀ i, Small (pointBits (Fintype.card I) L) (x i)) :
    Small (totalBits (Fintype.card I) L) (D.total δ a x) := by
  have bit (i) (z : Bool) : Small L (if z then D.c i else 0) := by
    cases z
    · exact Small.zero _
    exact h.fee i
  have two : Small 1 2 := by simpa [one_add_one_eq_two] using (Small.one 0).add (Small.one 0)
  have row (i) := Small.sum_all fun j => (h.matrix i j).mul (hx j)
  have cost := Small.sum_all fun i => (hx i).mul ((row i).sub (two.mul (h.linear i)))
  rw [Fintype.card_sum,Fintype.card_bool] at cost
  exact (((bit (.inl false) δ.1).add (bit (.inl true) δ.2)).add
    (Small.sum_all fun i => bit (.inr i) (a i))).add cost

end TwoHub.Data

namespace TwoHub.Data

open GreedySubmod

variable {D : Data I}

/-- One sorted order needs only the m + 1 prefix values. Their differences
give a separating row whose coefficients also have polynomial size. -/
theorem small_oracle (h : D.InputSize L) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) (δ : Bool × Bool) (σ : OrderIndex I)
    {ρ : I → ℝ} (ord : Sorted σ ρ) (cube : ∀ i, ρ i ∈ Set.Icc (0 : ℝ) 1) :
    ∃ q : Fin (Fintype.card I + 1) → ℚ,
      (∀ k, D.branch δ (first σ k.val) = q k ∧ Small (totalBits (Fintype.card I) L) (q k)) ∧
      let w := fun i => q (σ i).succ - q (σ i).castSucc
      (∀ i, Small (totalBits (Fintype.card I) L + totalBits (Fintype.card I) L + 1) (w i)) ∧
      ∀ η : ℝ, (∀ τ, plane (D.branch δ) τ ρ ≤ η) ↔
        (q 0 : ℝ) + (∑ i, (w i : ℝ) * ρ i) ≤ η := by
  let a (k : Fin (Fintype.card I + 1)) (i : I) := decide (i ∈ first σ k.val)
  choose x hx size using fun k => small_point_query h δ (a k)
  let q k := D.total δ (a k) (x k)
  have eq (k) : D.branch δ (first σ k.val) = (q k : ℝ) := by
    have e := D.certified δ psd (hx k)
    rw [show {i | a k i} = first σ k.val by ext; simp [a]] at e
    exact e
  have bits k := small_total h δ (a k) (size k)
  refine ⟨q,fun k => ⟨eq k,bits k⟩,fun i => (bits _).sub (bits _),fun η => ?_⟩
  rw [separate _ _ (D.branch_submodular δ sub) ord cube,plane]
  have empty : D.branch δ ∅ = (q 0 : ℝ) := by simpa only [Fin.val_zero,first_zero] using eq 0
  have diff (i) : greedy (D.branch δ) σ i = ((q (σ i).succ - q (σ i).castSucc : ℚ) : ℝ) := by
    rw [greedy_first,Rat.cast_sub,← eq,← eq]
    rfl
  simp only [empty,diff]

/-- The sum of negative parts is the least sum over subsets.
Writing the condition this way gives a linear system in the weights. -/
private theorem negative_parts (w : I → ℚ) (r : ℚ) :
    r ≤ (∑ i, min 0 (w i)) ↔ ∀ S : Finset I, r ≤ ∑ i ∈ S, w i := by
  constructor
  · intro h S
    refine h.trans ((sum_le_sum_of_subset_of_nonpos (subset_univ S)
      (fun _ _ _ => min_le_left _ _)).trans (sum_le_sum fun _ _ => min_le_right _ _))
  intro h
  have eq : (∑ i, min 0 (w i)) = ∑ i with w i < 0, w i := by
    rw [sum_filter]
    exact sum_congr rfl fun i _ => by
      split
      · exact min_eq_right (by order)
      · exact min_eq_left (by order)
  rw [eq]
  apply h

/-- The order weights use at most m + 1 coordinates. The number of subset
inequalities does not enter the bound on the size of a solution. -/
def weightBits (m L : ℕ) := solveBits (m + 1) (m * (L + 1) + L)

private theorem small_weights (g : J → I → ℚ) (hg : ∀ j i, Small L (g j i))
    (r : ℚ) (hr : Small L r) (few : Fintype.card J ≤ Fintype.card I + 1)
    (w : J → ℚ) (nonneg : ∀ j, 0 ≤ w j) (mass : ∑ j, w j = 1)
    (low : r ≤ ∑ i, min 0 (∑ j, w j * g j i)) :
    ∃ v : J → ℚ, (∀ j, 0 ≤ v j) ∧ (∑ j, v j) = 1 ∧
      r ≤ (∑ i, min 0 (∑ j, v j * g j i)) ∧
      ∀ j, Small (weightBits (Fintype.card I) L) (v j) := by
  let B := Fintype.card I * (L + 1) + L
  let A : Option (Finset I) → J → ℚ := fun s j => s.elim 1 (fun S => ∑ i ∈ S, g j i)
  let d : Option (Finset I) → ℚ := fun s => s.elim 1 (fun _ => r)
  have ha : ∀ s j, Small B (A s j) := by
    rintro (_ | S) j
    · exact Small.one _
    exact (Small.sum S (fun i _ => hg j i)).mono
      ((Nat.mul_le_mul_right _ (card_le_univ S)).trans (Nat.le_add_right _ _))
  have hd : ∀ s, Small B (d s) := by
    rintro (_ | S)
    · exact Small.one _
    exact hr.mono (Nat.le_add_left _ _)
  obtain ⟨v,size,pos,_,keep⟩ := short_nonnegative A d ha hd w nonneg
  have unit : (∑ j, v j) = 1 := by
    have eq : (∑ j, A none j * w j) = d none := by simpa [A,d] using mass
    simpa [A,d] using le_antisymm ((keep none).2 eq.le) ((keep none).1 eq.ge)
  refine ⟨v,pos,unit,(negative_parts _ _).mpr ?_,fun j => (size j).mono ?_⟩
  · have swap (S : Finset I) (x : J → ℚ) :
        (∑ i ∈ S, ∑ j, x j * g j i) = ∑ j, A (some S) j * x j := by
      rw [sum_comm]
      simp [A, mul_sum, mul_comm]
    intro S
    rw [swap]
    apply (keep (some S)).1
    rw [← swap]
    exact (negative_parts _ _).mp low S
  unfold weightBits B solveBits detBits
  gcongr

def mixtureBits (m L : ℕ) := weightBits m (totalBits m L + totalBits m L + 1)

def Mixture.Sized (M : Mixture I) (L : ℕ) : Prop :=
  (∀ q i, Small (pointBits (Fintype.card I) L) (M.point q i)) ∧
  ∀ σ, Small (mixtureBits (Fintype.card I) L) (M.weight σ)

/-- Replace the query points without changing the greedy rows. Then
replace the weights while keeping the requested branch lower bound. -/
theorem small_mixture (h : D.InputSize L) (psd : BoxRational.PSD D.Q)
    (δ : Bool × Bool) (M : Mixture I) (hm : M.Valid D δ)
    {u : ℚ} (hu : Small (totalBits (Fintype.card I) L) u) (cut : u ≤ M.lowerBound D δ) :
    ∃ N : Mixture I, N.Valid D δ ∧ u ≤ N.lowerBound D δ ∧ N.Sized L := by
  choose x hx size using fun q : Query M.orders => small_point_query h δ (pattern q)
  let P : Mixture I := {M with point := x}
  have eql (q : Query M.orders) : P.evaluate D δ q = M.evaluate D δ q :=
    Rat.cast_injective ((D.certified δ psd (hx q)).symm.trans (D.certified δ psd (hm.2.2.2 q)))
  have val (q : Query M.orders) :
      Small (totalBits (Fintype.card I) L) (P.evaluate D δ q) :=
    small_total h δ (pattern q) (size q)
  let g : M.orders → I → ℚ := P.difference D δ
  have diff (σ : M.orders) (i : I) : Small (totalBits (Fintype.card I) L +
      totalBits (Fintype.card I) L + 1) (g σ i) :=
    (val (some (σ,σ.val i))).sub (val (prior σ (σ.val i)))
  have low : u - P.evaluate D δ none ≤ ∑ i, min 0 (∑ σ, M.weight σ * g σ i) := by
    rw [sub_le_iff_le_add']
    unfold Mixture.lowerBound Mixture.difference at cut
    simpa only [g,Mixture.difference,eql] using cut
  have few : Fintype.card M.orders ≤ Fintype.card I + 1 := by
    simpa only [Fintype.card_coe] using hm.1
  obtain ⟨v,pos,mass,le,bits⟩ :=
    small_weights g diff _ (hu.sub (val none)) few M.weight hm.2.1 hm.2.2.1 low
  exact ⟨{P with weight := v},⟨hm.1,pos,mass,hx⟩,sub_le_iff_le_add'.mp le,size,bits⟩

namespace Certificate

/-- The witness contains four sparse lists of permutations. This bound
accounts for all rational data in addition to the pivot and order lists. -/
def Sized (C : Certificate I) (L : ℕ) : Prop :=
  (∀ i, Small (pointBits (Fintype.card I) L) (C.point i)) ∧
  (∀ j, Small (reachBits (Fintype.card I) L) (C.dual j)) ∧
  ∀ δ, (C.branch δ).Sized L

end Certificate

/-- A polynomial-size independently verified rational optimum exists
whenever the exact submodularity criterion holds. -/
theorem small_solution [DecidableEq I] (h : D.InputSize L) (psd : BoxRational.PSD D.Q)
    (sub : D.problem.Submodular) :
    ∃ C : Certificate I, C.verify D = true ∧ C.Sized L ∧
      Small (totalBits (Fintype.card I) L) (C.value D) ∧ IsLeast D.values (C.value D : ℝ) := by
  obtain ⟨C,pass,_⟩ := D.solve psd sub
  have ok : C.Valid D := of_decide_eq_true pass
  obtain ⟨w,hw,dual⟩ := small_test h sub
  obtain ⟨x,hx,point⟩ := small_point_query h C.hubs C.active
  have eq : D.total C.hubs C.active x = C.value D :=
    Rat.cast_injective ((D.certified C.hubs psd hx).symm.trans (D.certified C.hubs psd ok.2.2.1))
  have val := small_total h C.hubs C.active point
  choose M hm le bits using fun δ => small_mixture h psd δ (C.branch δ) (ok.2.2.2 δ).1 val
    (eq.le.trans (ok.2.2.2 δ).2)
  let W : Certificate I := ⟨C.psd,w,M,C.hubs,C.active,x⟩
  have valid : W.Valid D := ⟨ok.1,hw,hx,fun δ => ⟨hm δ,le δ⟩⟩
  have yes : W.verify D = true := decide_eq_true valid
  exact ⟨W,yes,⟨point,dual,bits⟩,val,(W.sound D yes).2⟩

end TwoHub.Data

namespace BoxRational.PSDWitness

variable {Q : I → I → ℚ}

/-- A residual column is the original matrix times a vector that coincides
with its coordinate vector outside the pivots. The residual vanishes at
the pivots. A zero pivot leaves the two conditions unchanged. -/
private theorem eliminated (symm : ∀ i j, Q i j = Q j i) (ks : List I) :
    let R := ks.foldl step Q
    (∀ i j, R i j = R j i) ∧ ∃ S : Finset I, ∀ j, ∃ x : I → ℚ,
      (∀ i, (Matrix.of Q *ᵥ x) i = R i j) ∧ (∀ i ∈ S, R i j = 0) ∧
      ∀ i ∉ S, x i = (Pi.single j 1 : I → ℚ) i := by
  induction ks using List.reverseRecOn with
  | nil =>
    refine ⟨symm,∅,fun j => ⟨Pi.single j 1,fun i => ?_,by simp,fun _ _ => rfl⟩⟩
    rw [mulVec_single_one]
    rfl
  | append_singleton ks k ih =>
    let R := ks.foldl step Q
    rw [List.foldl_append]
    dsimp only [List.foldl]
    by_cases hk : R k k = 0
    · have eq : step R k = R := by ext i j; simp [step,hk]
      rw [eq]
      exact ih
    obtain ⟨hs,S,cols⟩ := ih
    refine ⟨fun i j => ?_,insert k S,fun j => ?_⟩
    · rw [step,step,hs i j]
      ring
    obtain ⟨x,hx,zx,ex⟩ := cols j
    obtain ⟨y,hy,zy,ey⟩ := cols k
    refine ⟨x - ((R k k)⁻¹ * R k j) • y,fun i => ?_,fun i hi => ?_,fun i hi => ?_⟩
    · rw [mulVec_sub,mulVec_smul,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,hx,hy,step,hs i k]
      ring
    · rcases mem_insert.mp hi with rfl | old
      · rw [step,inv_mul_cancel₀ hk,one_mul,sub_self]
      rw [step,zx i old,hs k i,zy i old,mul_zero,zero_mul,sub_zero]
    · have ne : i ≠ k := fun e => hi (mem_insert.mpr (.inl e))
      have out : i ∉ S := fun h => hi (mem_insert_of_mem h)
      rw [Pi.sub_apply,Pi.smul_apply,ex i out,ey i out,Pi.single_eq_of_ne ne,smul_zero,sub_zero]

/-- A uniform polynomial bound for *every intermediate entry* of the PSD
check. The required vector solves a system with rows from Q and the identity.
Any two such vectors give the same column by symmetry. -/
theorem small_residual (hQ : ∀ i j, Small L (Q i j)) (symm : ∀ i j, Q i j = Q j i)
    (ks : List I) (i j : I) :
    Small (Fintype.card I * (L + solveBits (Fintype.card I) L + 1))
      (ks.foldl step Q i j) := by
  let R := ks.foldl step Q
  let A := Matrix.of Q
  have hA : A.IsSymm := by ext i j; exact symm j i
  obtain ⟨hs,S,cols⟩ := eliminated symm ks
  obtain ⟨x,hx,zx,ex⟩ := cols j
  let B := Matrix.of (fun k l => if k ∈ S then Q k l else (1 : Matrix I I ℚ) k l)
  let d : I → ℚ := fun k => if k ∈ S then 0 else (Pi.single j 1 : I → ℚ) k
  have hb (k l) : Small L (B k l) := by
    simp only [B,of_apply,Matrix.one_apply]
    split
    · exact hQ k l
    split
    · exact Small.one _
    exact Small.zero _
  have hd (k) : Small L (d k) := by
    simp only [d,Pi.single_apply]
    split
    · exact Small.zero _
    split
    · exact Small.one _
    exact Small.zero _
  have row (y : I → ℚ) (k) : (B *ᵥ y) k = if k ∈ S then (A *ᵥ y) k else y k := by
    by_cases h : k ∈ S <;> simp [mulVec,dotProduct,B,A,h,Matrix.one_apply,ite_mul]
  have eq (k) : (B *ᵥ x) k = d k := by
    rw [row]
    by_cases h : k ∈ S
    · exact (ite_eq_left h).trans ((hx k).trans ((zx k h).trans (ite_eq_left h).symm))
    exact (ite_eq_right h).trans ((ex k h).trans (ite_eq_right h).symm)
  obtain ⟨y,size,keep⟩ := small_point hb hd x
  have same (k) : (if k ∈ S then (A *ᵥ y) k else y k) = d k :=
    (row y k).symm.trans (le_antisymm ((keep k).2 (eq k).le) ((keep k).1 (eq k).ge))
  obtain ⟨z,hz,zz,ez⟩ := cols i
  have pair (k : I) {u v : I → ℚ} (unit : ∀ l ∉ S, u l = (Pi.single k 1 : I → ℚ) l)
      (zero : ∀ l ∈ S, v l = 0) : u ⬝ᵥ v = v k := by
    rw [← single_one_dotProduct k v]
    refine sum_congr rfl fun l _ => ?_
    by_cases h : l ∈ S
    · rw [zero l h,mul_zero,mul_zero]
    rw [unit l h]
  have val : (A *ᵥ y) i = R i j := by
    have zy (k) (hk : k ∈ S) : (A *ᵥ y) k = 0 := by simpa [d,hk] using same k
    have uy (k) (hk : k ∉ S) : y k = (Pi.single j 1 : I → ℚ) k := by simpa [d,hk] using same k
    have zz' (k) (hk : k ∈ S) : (A *ᵥ z) k = 0 := (hz k).trans (zz k hk)
    rw [← pair i ez zy,hA.dotProduct_mulVec_comm,pair j uy zz',hz,hs j i]
  unfold R at val
  rw [← val]
  exact Small.sum_all fun k => (hQ i k).mul (size k)

end BoxRational.PSDWitness
end Minlp
