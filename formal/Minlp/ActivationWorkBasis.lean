module

public import Minlp.ActivationWorkBits

@[expose] public section

/-!
# Size of nonnegative solutions to rational linear equations

Among feasible nonnegative vectors, one of minimum support has independent
active columns. Use the normal equations on those columns and identity
rows elsewhere. This bounds primal and dual sign certificates even if the
original system is degenerate or its feasible set is unbounded.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset Matrix

variable {I J : Type*} [Fintype I] [Fintype J] {k : ℕ}

omit [Fintype J] in
theorem common (x : I → ℝ) (h : ∀ i, Small k (x i)) :
    ∃ d, Den d (Fintype.card I*k) ∧ ∀ i, Scaled d (Fintype.card I*k) (x i) := by
  classical
  unfold Small at h
  choose d hd hx using h
  have all (S : Finset I) : Den (∏ i ∈ S, d i) (S.card*k) := by
    induction S using Finset.induction_on with
    | empty => simp [Den]
    | @insert i S hi ih =>
      rw [prod_insert hi,card_insert_of_notMem hi, Nat.succ_mul,add_comm]
      exact (hd i).mul ih
  refine ⟨∏ i, d i,by simpa using all univ,?_⟩
  intro i
  have hs := (hx i).padLeft (all (univ.erase i))
  rw [prod_erase_mul _ _ (mem_univ i), ← Nat.succ_mul, Nat.succ_eq_add_one,
    card_erase_add_one (mem_univ i),card_univ] at hs
  exact hs

section Basis

variable (A : Matrix I J ℚ) (b : I → ℚ)

def support (x : J → ℚ) : Finset J := univ.filter (fun j => 0 < x j)

omit [Fintype I] in
/-- Move to the first zero coordinate in a feasible null direction. -/
private theorem move {x v : J → ℚ} (hx : 0 ≤ x) (eq : A *ᵥ x = b)
    (fix : ∀ j, x j = 0 → v j = 0) (null : A *ᵥ v = 0) (neg : ∃ j, v j < 0) :
    ∃ y, 0 ≤ y ∧ A *ᵥ y = b ∧ support y ⊂ support x := by
  let S := univ.filter (fun j => v j < 0)
  obtain ⟨a,ha⟩ := neg
  have hS : S.Nonempty := ⟨a,mem_filter.mpr ⟨mem_univ _,ha⟩⟩
  obtain ⟨j,hj,hmin⟩ := S.exists_min_image (fun i => x i / -v i) hS
  have hv : v j < 0 := (mem_filter.mp hj).2
  have hp : 0 < x j := lt_of_le_of_ne (hx j) (fun h => hv.ne (fix j h.symm))
  let t := x j / -v j
  have ht : 0 < t := div_pos hp (neg_pos.mpr hv)
  let y := x + t • v
  have zero (i : J) (h : x i = 0) : y i = 0 := by simp [y,h,fix i h]
  have yj : y j = 0 := by
    have h : t * -v j = x j := div_mul_cancel₀ _ (neg_ne_zero.mpr hv.ne)
    simp only [y,Pi.add_apply,Pi.smul_apply,smul_eq_mul]
    linarith
  refine ⟨y,?_,?_,?_,?_⟩
  · intro i
    change 0 ≤ x i + t * v i
    rcases lt_or_ge (v i) 0 with h|h
    · have hti : t ≤ x i / -v i := hmin i (mem_filter.mpr ⟨mem_univ _,h⟩)
      linarith [(le_div_iff₀ (neg_pos.mpr h)).mp hti]
    · exact add_nonneg (hx i) (mul_nonneg ht.le h)
  · simp [y, mulVec_add, mulVec_smul, eq, null]
  · intro i hi
    have h := (mem_filter.mp hi).2
    exact mem_filter.mpr ⟨mem_univ _,lt_of_le_of_ne (hx i) fun he => h.ne (zero i he.symm).symm⟩
  · intro h
    exact (mem_filter.mp (h (mem_filter.mpr ⟨mem_univ _,hp⟩))).2.ne yj.symm

omit [Fintype I] in
private theorem sparse (feas : ∃ x, 0 ≤ x ∧ A *ᵥ x = b) :
    ∃ x, 0 ≤ x ∧ A *ᵥ x = b ∧
      ∀ v, (∀ j, x j = 0 → v j = 0) → A *ᵥ v = 0 → v = 0 := by
  classical
  let T := (univ : Finset (Finset J)).filter (fun S => ∃ y, 0 ≤ y ∧ A *ᵥ y = b ∧ support y = S)
  obtain ⟨u,hu,eu⟩ := feas
  have ht : T.Nonempty := ⟨support u,mem_filter.mpr ⟨mem_univ _,u,hu,eu,rfl⟩⟩
  obtain ⟨S,hs,hmin⟩ := T.exists_min_image card ht
  obtain ⟨x,hx,ex,rfl⟩ := (mem_filter.mp hs).2
  have aux (v : J → ℚ) (fix : ∀ j, x j = 0 → v j = 0) (null : A *ᵥ v = 0) (i : J) :
      0 ≤ v i := by
    by_contra! hi
    obtain ⟨y,hy,ey,sub⟩ := move A b hx ex fix null ⟨i,hi⟩
    exact (card_lt_card sub).not_ge (hmin _ (mem_filter.mpr ⟨mem_univ _,y,hy,ey,rfl⟩))
  refine ⟨x,hx,ex,fun v fix null => ?_⟩
  funext i
  exact le_antisymm (neg_nonneg.mp <| aux (-v) (by intro j hj; simp [fix j hj]) (by rw [mulVec_neg, null, neg_zero]) i)
    (aux v fix null i)

def normal [DecidableEq J] (x : J → ℚ) : Matrix J J ℚ :=
  Matrix.of fun j l => if x j = 0 then (if j = l then 1 else 0) else
    ∑ i, A i j * A i l

def rhs (x : J → ℚ) (j : J) := if x j = 0 then 0 else ∑ i, A i j * b i

private theorem normal_eq [DecidableEq J] (x v : J → ℚ) (j : J) :
    (normal A x *ᵥ v) j = if x j = 0 then v j else ∑ i, A i j * (A *ᵥ v) i := by
  by_cases h : x j = 0
  · simp [normal, mulVec, dotProduct, h, ite_mul]
  simp only [normal,mulVec,dotProduct,Matrix.of_apply,h,↓reduceIte,sum_mul,mul_sum,mul_assoc]
  rw [sum_comm]

private theorem regular [DecidableEq J] (x : J → ℚ)
    (indep : ∀ v, (∀ j, x j = 0 → v j = 0) → A *ᵥ v = 0 → v = 0) :
    IsUnit (normal A x).det := by
  rw [← isUnit_iff_isUnit_det, ← mulVec_injective_iff_isUnit]
  intro u w eq
  let v := u-w
  have eqn (j : J) : (if x j = 0 then v j else ∑ i, A i j * (A *ᵥ v) i) = 0 := by
    rw [← normal_eq]
    simp [v,mulVec_sub,eq]
  have fix (j : J) (h : x j = 0) : v j = 0 := by simpa [h] using eqn j
  have orth : ∑ j, v j * ∑ i, A i j * (A *ᵥ v) i = 0 := by
    refine sum_eq_zero fun j _ => ?_
    by_cases h : x j = 0
    · exact mul_eq_zero_of_left (fix j h) _
    · exact mul_eq_zero_of_right _ (by simpa [h] using eqn j)
  have sq : ∑ i, ((A *ᵥ v) i)^2 = 0 := by
    rw [← orth]
    simp only [mul_sum]
    rw [sum_comm (f := fun j i => v j * (A i j * (A *ᵥ v) i))]
    refine sum_congr rfl fun i _ => ?_
    rw [sq]
    change (∑ j, A i j * v j) * (A *ᵥ v) i = _
    rw [sum_mul]
    exact sum_congr rfl fun _ _ => by ring
  apply sub_eq_zero.mp
  apply indep v fix
  funext i
  have hi := (sum_eq_zero_iff_of_nonneg (s := univ) (f := fun j => ((A *ᵥ v) j)^2)
    (fun _ _ => sq_nonneg _)).mp sq i (mem_univ i)
  simpa using hi

/-- Covers the denominator product, normal matrix and vector as well as
the dimension of the square system. -/
def order (r n k : ℕ) := 2*((r*n+r)*k)+r+n

theorem nonnegative_solution (hA : ∀ i j, Small k (A i j)) (hb : ∀ i, Small k (b i))
    (feas : ∃ x, 0 ≤ x ∧ A *ᵥ x = b) :
    ∃ x, 0 ≤ x ∧ A *ᵥ x = b ∧
      ∀ j, Small (3*(order (Fintype.card I) (Fintype.card J) k+1)^2) (x j) := by
  classical
  obtain ⟨x,hx,he,hi⟩ := sparse A b feas
  let r := Fintype.card I
  let n := Fintype.card J
  let N := order r n k
  let z : I × J ⊕ I → ℝ := Sum.elim (fun ij => A ij.1 ij.2) (fun i => b i)
  obtain ⟨d,hd,h⟩ := common z (k := k) (by rintro (⟨i,j⟩|i); exact hA i j; exact hb i)
  simp only [Fintype.card_sum,Fintype.card_prod] at hd h
  have hg : (r*n+r)*k + (r*n+r)*k + r ≤ N := by unfold N order; omega
  have hn : n ≤ N := by unfold N order; omega
  have den := (hd.mul hd).mono (m := N) (by unfold r n at hg; omega)
  have mat (j l : J) : Scaled (d*d) (2*(N+1)) (normal A x j l) := by
    simp only [normal,Matrix.of_apply,apply_ite Rat.cast,Rat.cast_zero,Rat.cast_one,
      Rat.cast_sum,Rat.cast_mul]
    split
    · split
      · exact den.one.mono (by omega)
      · exact Scaled.zero
    · exact (Scaled.sum (s := univ) (card_univ.le) (fun i =>
        (h (.inl (i,j))).mul (h (.inl (i,l))))).mono (by unfold r n at hg; omega)
  have vec (j : J) : Scaled (d*d) (2*(N+1)) (rhs A b x j) := by
    simp only [rhs,apply_ite Rat.cast,Rat.cast_zero,Rat.cast_sum,Rat.cast_mul]
    split
    · exact Scaled.zero
    · exact (Scaled.sum (s := univ) (card_univ.le) (fun i =>
        (h (.inl (i,j))).mul (h (.inr i)))).mono (by unfold r n at hg; omega)
  have sys : normal A x *ᵥ x = rhs A b x := by
    funext j
    rw [normal_eq,rhs,he]
    split <;> simp_all only
  let C := (Rat.castHom ℝ).mapMatrix (m := J)
  have cast : C (normal A x) *ᵥ (fun j => (x j : ℝ)) = fun j => (rhs A b x j : ℝ) := by
    funext j
    simpa [C,mulVec,dotProduct] using congrArg (Rat.cast : ℚ → ℝ) (congrFun sys j)
  have hr := regular A x hi
  obtain ⟨e,hd,hy⟩ := systems hn den _ hr mat (fun _ : Unit => fun j => (rhs A b x j : ℝ))
    (fun _ => vec)
  refine ⟨x,hx,he,fun j => ⟨e,hd,?_⟩⟩
  have t := hy () j
  change Scaled _ _ ((C _ *ᵥ (fun l => (rhs A b x l : ℝ))) j) at t
  rw [← cast,mulVec_mulVec,← map_mul,Matrix.nonsing_inv_mul _ hr,map_one,one_mulVec] at t
  exact t

end Basis
end Minlp.ActivationWork
