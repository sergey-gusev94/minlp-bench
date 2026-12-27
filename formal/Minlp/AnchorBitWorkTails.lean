module

public import Minlp.AnchorBitWorkTables

@[expose] public section

/-!
# Rational leaf selection on a common scalar table

Two thresholds suffice for each leaf. Split tied rows proportionally and
interpolate between the high tail and the complement of another high tail.
No distinctness or positive row mass is required.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

variable {k n : ℕ} {A : Table k} {D : ℚ → Prop} {a b m t z : ℚ}
  {q w : Fin n → ℚ} {i j : Fin k}

namespace Table

def above (A : Table k) (i : Fin k) :=
  ∑ j, if A.x i < A.x j then A.p j else 0

def ties (A : Table k) (i : Fin k) :=
  ∑ j, if A.x i = A.x j then A.p j else 0

def Threshold (A : Table k) (z : ℚ) (i : Fin k) :=
  A.above i ≤ z ∧ z ≤ A.above i + A.ties i

theorem band (A : Table k) (i : Fin k) :
    A.above i + A.ties i = ∑ j, if A.x i ≤ A.x j then A.p j else 0 := by
  unfold above ties
  rw [← sum_add_distrib]
  exact sum_congr rfl fun j _ => by
    rcases lt_trichotomy (A.x i) (A.x j) with h|h|h
    · simp [h,h.le,h.ne]
    · simp [h]
    simp [h.not_ge,h.not_gt,h.ne']

/-- The threshold is one of the stored scalar values. Every qualifying row
can be used, so scanning the two inequalities per row suffices. -/
theorem Ready.threshold (h : A.Ready D a b m t q w) (hz : z ∈ Set.Icc 0 1) :
    ∃ i, A.Threshold z i := by
  have nu : (univ : Finset (Fin k)).Nonempty := by
    by_contra e
    have ht := h.total
    rw [not_nonempty_iff_eq_empty.mp e,sum_empty] at ht
    exact zero_ne_one ht
  obtain ⟨u,_,lu⟩ := exists_min_image univ A.x nu
  let E := univ.filter fun i => z ≤ A.above i + A.ties i
  have hu : u ∈ E := by
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [band]
    have eq : (∑ j, if A.x u ≤ A.x j then A.p j else 0) = ∑ j, A.p j :=
      sum_congr rfl fun j hj => ite_eq_left (lu j hj)
    rw [eq,h.total]
    exact hz.2
  obtain ⟨i,hi,li⟩ := exists_max_image E A.x ⟨u,hu⟩
  refine ⟨i,?_,(mem_filter.mp hi).2⟩
  by_contra! gt
  let F := univ.filter fun j => A.x i < A.x j
  have ne : F.Nonempty := by
    by_contra e
    have zero : A.above i = 0 := sum_eq_zero fun j hj => ite_eq_right
      (fun lt => e ⟨j,mem_filter.mpr ⟨hj,lt⟩⟩)
    exact gt.not_ge (zero.trans_le hz.1)
  obtain ⟨j,hj,lj⟩ := exists_min_image F A.x ne
  have ij := (mem_filter.mp hj).2
  have eq : A.above j+A.ties j = A.above i := by
    rw [band,above]
    apply sum_congr rfl
    intro r hr
    have e : A.x j ≤ A.x r ↔ A.x i < A.x r :=
      ⟨fun h => ij.trans_le h,fun h => lj r (mem_filter.mpr ⟨hr,h⟩)⟩
    simp only [e]
  exact ij.not_ge (li j (mem_filter.mpr ⟨mem_univ _,gt.le.trans_eq eq.symm⟩))

def tail (A : Table k) (z : ℚ) (i j : Fin k) :=
  let u := A.above i
  let α := ratio u (u+A.ties i) z
  if A.x i < A.x j then A.p j else if A.x i = A.x j then α*A.p j else 0

def mom (A : Table k) (r : Fin k → ℚ) := ∑ j, r j*A.x j

theorem Threshold.tail_spec (h : A.Threshold z i) (hp : ∀ j, 0 ≤ A.p j) :
    (∀ j, A.tail z i j ∈ Set.Icc 0 (A.p j)) ∧
    ∑ j, A.tail z i j = z ∧
    A.mom (A.tail z i) - z*A.x i = A.call (A.x i) := by
  let α := ratio (A.above i) (A.above i+A.ties i) z
  obtain ⟨⟨ha,hb⟩,eq⟩ := ratio_spec h.1 h.2
  have sum : ∑ j, A.tail z i j = z := by
    calc
      _ = A.above i + α*A.ties i := by
        unfold above ties
        rw [mul_sum,← sum_add_distrib]
        refine sum_congr rfl fun j _ => ?_
        by_cases lt : A.x i < A.x j
        · simp [tail,lt,lt.ne]
        simp only [tail,lt,↓reduceIte,zero_add,α]
        split <;> simp
      _ = z := by unfold α; linarith only [eq]
  refine ⟨fun j => ?_,sum,?_⟩
  · unfold tail
    dsimp only
    split
    · exact ⟨hp _,le_rfl⟩
    split
    · exact ⟨mul_nonneg ha (hp _),(mul_le_of_le_one_left (hp _) hb)⟩
    exact ⟨le_rfl,hp _⟩
  change (∑ j, A.tail z i j*A.x j) - z*A.x i =
    ∑ j, A.p j*max (A.x j-A.x i) 0
  rw [← show (∑ j, A.tail z i j)*A.x i = z*A.x i by rw [sum],
    sum_mul,← sum_sub_distrib]
  refine sum_congr rfl fun j _ => ?_
  rcases lt_trichotomy (A.x i) (A.x j) with lt|e|gt
  · rw [max_eq_left (sub_nonneg.mpr lt.le)]
    simp [tail,lt,mul_sub]
  · rw [e,sub_self,sub_self,max_self,mul_zero]
  simp [tail,gt.not_gt,gt.ne',max_eq_right (sub_nonpos.mpr gt.le)]

def bottom (A : Table k) (z : ℚ) (i j : Fin k) := A.p j - A.tail (1-z) i j

def select (A : Table k) (z y : ℚ) (i j r : Fin k) :=
  let lo := A.bottom z j
  let hi := A.tail z i
  let α := ratio (A.mom lo) (A.mom hi) y
  (1-α)*lo r + α*hi r

theorem Ready.selection (h : A.Ready D a b m t q w) (e : Fin n)
    (hi : A.Threshold (q e) i) (hj : A.Threshold (1-q e) j) :
    let r := A.select (q e) (w e) i j
    (∀ u, r u ∈ Set.Icc 0 (A.p u)) ∧ (∑ u, r u) = q e ∧ A.mom r = w e := by
  intro r
  obtain ⟨hr,sr,mr⟩ := hi.tail_spec h.weight
  obtain ⟨hs,ss,ms⟩ := hj.tail_spec h.weight
  let l := A.bottom (q e) j
  let u := A.tail (q e) i
  have ll : ∀ k, l k ∈ Set.Icc 0 (A.p k) := fun k =>
    ⟨sub_nonneg.mpr (hs k).2,sub_le_self _ (hs k).1⟩
  have sl : (∑ k, l k) = q e := by
    simp only [l,bottom,sum_sub_distrib,h.total,ss]
    ring
  have ml : A.mom l = m - A.mom (A.tail (1-q e) j) := by
    have mean : ∑ i, A.p i*A.x i = m := h.mean
    simp only [l,mom,bottom,sub_mul,sum_sub_distrib,mean]
  have lower : A.mom l ≤ w e := by linarith only [ml,ms,(h.calls e (A.x j)).2]
  have upper : w e ≤ A.mom u := by unfold u; linarith only [mr,(h.calls e (A.x i)).1]
  let α := ratio (A.mom l) (A.mom u) (w e)
  obtain ⟨⟨ha,hb⟩,eq⟩ := ratio_spec lower upper
  have he : ∀ k, r k = (1-α)*l k+α*u k := fun _ => rfl
  refine ⟨fun k => ?_,?_,?_⟩
  · rw [he]
    have ha' : 0 ≤ α := ha
    have hb' : 0 ≤ 1-α := sub_nonneg.mpr hb
    have hk : u k ∈ Set.Icc 0 (A.p k) := hr k
    refine ⟨add_nonneg (mul_nonneg hb' (ll k).1) (mul_nonneg ha' hk.1),?_⟩
    apply (add_le_add (mul_le_mul_of_nonneg_left (ll k).2 hb')
      (mul_le_mul_of_nonneg_left hk.2 ha')).trans_eq
    ring
  · have su : (∑ k, u k) = q e := sr
    simp only [he,sum_add_distrib,← mul_sum,sl,su]
    ring
  unfold mom
  simp only [he,add_mul,mul_assoc,sum_add_distrib,← mul_sum]
  exact eq

end Table

/-- All numerical entries of the returned graph points are output, including
the product coordinates and reciprocal. -/
def Outputs (S : Set ℚ) (G : Set (Point n)) (k : ℕ) (m t : ℚ) (q w : Fin n → ℚ) :=
  ∃ (p x : Fin k → ℚ) (y : Fin k → Fin n → ℚ),
    (∀ i, p i ∈ S ∧ x i ∈ S ∧ 1/x i ∈ S ∧
      ∀ j, y i j ∈ S ∧ x i*y i j ∈ S) ∧
    (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧ (∀ i, rationalPoint (x i) (y i) ∈ G) ∧
    (∑ i, (p i : ℝ) • rationalPoint (x i) (y i)) =
      ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ))

variable {S : Set ℚ} {G : Set (Point n)}

theorem Outputs.decomposition (h : Outputs S G k m t q w) :
    RationalDecomposition G k m t q w := by
  obtain ⟨p,x,y,_,e⟩ := h
  exact ⟨p,x,y,e⟩

def Table.frac (A : Table k) (q w : Fin n → ℚ) (u l : Fin n → Fin k) (i : Fin k) (j : Fin n) :=
  A.select (q j) (w j) (u j) (l j) i/A.p i

def Table.result (A : Table k) (q w : Fin n → ℚ) (u l : Fin n → Fin k) :=
  ⋃ i, ({A.p i,A.x i,1/A.x i} ∪ ⋃ j,
    {A.frac q w u l i j,A.x i*A.frac q w u l i j} : Set ℚ)

def Realizes (G : Set (Point n)) (D : ℚ → Prop) (a b : ℚ) :=
  ∀ x, D x → x ∈ Set.Icc a b → ∀ y : Fin n → ℚ,
    (∀ j, y j ∈ Set.Icc 0 1) → rationalPoint x y ∈ G

theorem Table.Ready.output (h : A.Ready D a b m t q w)
    (hg : Realizes G D a b) {u l : Fin n → Fin k}
    (hu : ∀ j, A.Threshold (q j) (u j)) (hl : ∀ j, A.Threshold (1-q j) (l j))
    (hs : A.result q w u l ⊆ S) : Outputs S G k m t q w := by
  let r (j : Fin n) := A.select (q j) (w j) (u j) (l j)
  let y := A.frac q w u l
  have sel (j) : (∀ i, r j i ∈ Set.Icc 0 (A.p i)) ∧ (∑ i, r j i) = q j ∧
      A.mom (r j) = w j := h.selection j (hu j) (hl j)
  have hy (i j) : y i j ∈ Set.Icc 0 1 := by
    change r j i / A.p i ∈ Set.Icc 0 1
    refine ⟨div_nonneg ((sel j).1 i).1 (h.weight i),?_⟩
    rcases (h.weight i).eq_or_lt with p|p
    · simp [← p]
    exact (div_le_one p).mpr ((sel j).1 i).2
  have eq (i j) : A.p i*y i j = r j i := by
    rcases (h.weight i).eq_or_lt with p|p
    · rw [← p,zero_mul]
      exact ((sel j).1 i).1.antisymm (((sel j).1 i).2.trans_eq p.symm)
    exact mul_div_cancel₀ _ p.ne'
  refine ⟨A.p,A.x,y,fun i => ?_,h.weight,h.total,
    fun i => hg _ (h.allowed i) (h.range i) _ (hy i),?_⟩
  · have e : ({A.p i,A.x i,1/A.x i} : Set ℚ) ⊆ S :=
      fun _ e => hs (Set.mem_iUnion.mpr ⟨i,Or.inl e⟩)
    have r (j) : ({y i j,A.x i*y i j} : Set ℚ) ⊆ S :=
      fun _ e => hs (Set.mem_iUnion.mpr ⟨i,Or.inr (Set.mem_iUnion.mpr ⟨j,e⟩)⟩)
    exact ⟨e (by simp),e (by simp),e (by simp),fun j => ⟨r j (by simp),r j (by simp)⟩⟩
  refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext (funext fun j => ?_) (funext fun j => ?_)))
  · simpa only [rationalPoint,Prod.fst_sum,Prod.smul_fst,smul_eq_mul,Rat.cast_sum,
      Rat.cast_mul,Table.avg,id] using congrArg (Rat.cast : ℚ → ℝ) h.mean
  · simpa only [rationalPoint,Prod.snd_sum,Prod.fst_sum,Prod.smul_fst,Prod.smul_snd,
      smul_eq_mul,Rat.cast_sum,Rat.cast_mul,Table.avg] using congrArg (Rat.cast : ℚ → ℝ) h.cost
  · have e : (∑ i, A.p i*y i j) = q j := by simp_rw [eq,(sel j).2.1]
    simpa only [rationalPoint,Prod.snd_sum,Prod.fst_sum,Prod.smul_fst,Prod.smul_snd,
      Finset.sum_apply,Pi.smul_apply,smul_eq_mul,Rat.cast_sum,Rat.cast_mul] using
      congrArg (Rat.cast : ℚ → ℝ) e
  have e : (∑ i, A.p i*(A.x i*y i j)) = w j := by
    refine Eq.trans (sum_congr rfl fun i _ => ?_) (sel j).2.2
    rw [mul_left_comm,eq,mul_comm]
  simpa only [rationalPoint,Prod.snd_sum,Prod.smul_snd,
    Finset.sum_apply,Pi.smul_apply,smul_eq_mul,Rat.cast_sum,Rat.cast_mul] using
    congrArg (Rat.cast : ℚ → ℝ) e

end Minlp.AnchorEnvelope.Sweep
