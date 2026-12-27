module

public import Minlp.LogSpaceTables
public import Minlp.AllocationVertex
public import Minlp.AllocationFaces

@[expose] public section

/-!
# The vertex-pair linear relaxation

A symmetric nonnegative matrix of unit mass in vertex coordinates
projects to precisely the convex hull of symmetrized vertex pairs.
Every graph point is included by the rank-one barycentric matrix.
-/

namespace Minlp.AllocationPath.Pairs
noncomputable section
open Finset FiniteLog AllocationSupport
open scoped Classical

variable {I V E : Type*} [Fintype I] (left right : E → V) (v : I → V → ℝ)

abbrev Point (V E : Type*) := (V → ℝ) × (E → ℝ)

def atom (x : V → ℝ) : Point V E := (x, fun e => x (left e) * x (right e))

def ordered (p : I × I) : Point V E :=
  (v p.1,fun e => v p.1 (left e) * v p.2 (right e))

def pair (p : I × I) : Point V E :=
  (2 : ℝ)⁻¹ • (ordered left right v p + ordered left right v p.swap)

def lp : Set (Point V E) :=
  {z | ∃ W : I × I → ℝ, Weights W ∧ (∀ p, W p.swap = W p) ∧
    (∑ p, W p • ordered left right v p) = z}

omit [Fintype I] in
theorem pair_coordinates (p : I × I) :
    (∀ i, (pair left right v p).1 i = (v p.1 i + v p.2 i)/2) ∧
    ∀ e, (pair left right v p).2 e =
      (v p.1 (left e)*v p.2 (right e) + v p.2 (left e)*v p.1 (right e))/2 := by
  constructor <;> intro i <;> simp [pair,ordered,div_eq_mul_inv,mul_comm,add_mul]

private theorem symmetrize (w : I × I → ℝ) :
    (∑ p, w p • pair left right v p) =
      ∑ p, ((w p + w p.swap)/2) • ordered left right v p := by
  have hs := (Equiv.prodComm I I).sum_comp
    (fun p => w p.swap • (2 : ℝ)⁻¹ • ordered left right v p)
  change (∑ p : I × I, w p • (2 : ℝ)⁻¹ • ordered left right v p.swap) = _ at hs
  simp only [pair, smul_add, div_eq_mul_inv, add_mul, add_smul, mul_smul,
    sum_add_distrib]
  rw [hs]

theorem lp_eq : lp left right v = convexHull ℝ (Set.range (pair left right v)) := by
  rw [LogSpace.finite_graph]
  ext z
  constructor
  · rintro ⟨W,hw,hs,rfl⟩
    refine ⟨W,hw,?_⟩
    rw [symmetrize]
    simp [hs,add_div]
  · rintro ⟨w,hw,rfl⟩
    refine ⟨fun p => (w p + w p.swap)/2, ⟨fun p =>
      div_nonneg (add_nonneg (hw.1 _) (hw.1 _)) two_pos.le,?_⟩,
      fun p => by simp [add_comm],(symmetrize left right v w).symm⟩
    have hs : (∑ p : I × I, w p.swap) = ∑ p, w p := (Equiv.prodComm I I).sum_comp w
    simp only [div_eq_mul_inv, ← sum_mul,sum_add_distrib,hs,hw.2]
    norm_num

/-- The two ordered off-diagonal entries combine to weight twice the
product, whereas the diagonal weight is the square. -/
theorem graph_mem {x : V → ℝ} (hx : x ∈ convexHull ℝ (Set.range v)) :
    atom left right x ∈ lp left right v := by
  rw [LogSpace.finite_graph] at hx
  obtain ⟨w,hw,rfl⟩ := hx
  refine ⟨fun p => w p.1 * w p.2, ⟨fun p => mul_nonneg (hw.1 _) (hw.1 _),?_⟩,
    fun p => mul_comm _ _,?_⟩
  · simp only [Fintype.sum_prod_type, ← mul_sum, hw.2,mul_one]
  ext i
  · simp only [Prod.fst_sum, Prod.smul_fst,atom,ordered,Finset.sum_apply,Pi.smul_apply,smul_eq_mul,
      Fintype.sum_prod_type]
    refine sum_congr rfl fun a _ => ?_
    rw [← sum_mul, ← mul_sum,hw.2,mul_one]
  · simp only [Prod.snd_sum,Prod.smul_snd,atom,ordered,Finset.sum_apply,Pi.smul_apply,smul_eq_mul,
      Fintype.sum_prod_type,sum_mul,mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

theorem relaxation :
    convexHull ℝ (atom left right '' convexHull ℝ (Set.range v)) ⊆ lp left right v := by
  refine convexHull_min ?_ (by rw [lp_eq]; exact convex_convexHull _ _)
  rintro _ ⟨_,hx,rfl⟩
  exact graph_mem left right v hx

variable [Fintype V] {r : ℕ}

/-- In a mass-conserving allocation polytope, at most one vertex has each
given support, and that support has cardinality at most the number of rows. -/
theorem vertex_count (A : (V → ℝ) →ₗ[ℝ] (Fin r → ℝ)) (b : Fin r → ℝ)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1) :
    ∃ R : Finset (V → ℝ), R.card ≤ choices (Fintype.card V) r ∧
      (∀ x ∈ R, (support x).card ≤ r) ∧
      (R : Set (V → ℝ)) = Set.extremePoints ℝ {x | A x = b ∧ 0 ≤ x} ∧
      convexHull ℝ (R : Set (V → ℝ)) = {x | A x = b ∧ 0 ≤ x} := by
  let U : V → ℝ := fun _ => 2
  have lt (x) (he : A x = b) (hh : 0 ≤ x) (i : V) : x i < U i := by
    have hi := single_le_sum (f := x) (fun j _ => hh j) (mem_univ i)
    rw [hmass x he] at hi
    exact hi.trans_lt one_lt_two
  have eq : {x | A x = b ∧ x ∈ Set.Icc 0 U} = {x | A x = b ∧ 0 ≤ x} := by
    ext x
    exact ⟨fun h => ⟨h.1,h.2.1⟩,fun h => ⟨h.1,h.2,fun i => (lt x h.1 h.2 i).le⟩⟩
  obtain ⟨R,_,hr,hull⟩ := vertex_list A b 0 U univ (by simp)
  have detail (x) (hx : x ∈ R) :
      A x = b ∧ x ∈ Set.Icc 0 U ∧ pinned A b 0 U x := by
    rw [← face_extreme_iff, ← hr]
    exact hx
  have hsize (x) (hx : x ∈ R) : (support x).card ≤ r := by
    obtain ⟨he,hh,hp⟩ := detail x hx
    have hd : Admissible A (fun _ _ => False) (support x) := by
      intro d hA hS _
      apply (pinned_iff A b 0 U he).mp hp d hA
      rintro i (hz|hu)
      · by_contra hn
        exact (mem_filter.mp (hS i hn)).2.ne' hz
      · exact ((lt x he hh.1 i).ne hu).elim
    have hi := independent_card hd (Finset.Subset.refl _) (by simp)
    exact hi.trans ((LinearMap.range (columns A (support x))).finrank_le.trans
      (by simp))
  have hinj : Set.InjOn support (R : Set (V → ℝ)) := by
    intro x hx y hy hs
    obtain ⟨he,hh,hp⟩ := detail x hx
    obtain ⟨he',hh',_⟩ := detail y hy
    symm
    refine hp y he' ?_
    rintro i (hz|hu)
    · refine le_antisymm (le_of_not_gt ?_) (hz.le.trans (hh'.1 i))
      intro h
      have hyi : i ∈ support y := mem_filter.mpr ⟨mem_univ _,hz.symm.trans_lt h⟩
      rw [← hs] at hyi
      exact (mem_filter.mp hyi).2.ne' hz
    · exact ((lt x he hh.1 i).ne hu).elim
  rw [eq] at hr hull
  refine ⟨R,?_,hsize,hr,hull⟩
  rw [← card_image_of_injOn hinj, ← card_univ, ← card_small]
  apply card_le_card
  intro s hs
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hs
  exact mem_small.mpr ⟨subset_univ _,hsize x hx⟩

omit [Fintype I] in
/-- Only support coordinates and cross-products of the two supports can
contribute to a column of the vertex-pair formulation. -/
theorem sparse_column [Fintype E] (hedges : Function.Injective (fun e => (left e,right e)))
    (hn : ∀ i, 0 ≤ v i) (hs : ∀ i, (support (v i)).card ≤ r) (p : I × I) :
    (support (pair left right v p).1).card ≤ r+r ∧
    (support (pair left right v p).2).card ≤ r*r+r*r := by
  obtain ⟨hx,hz⟩ := pair_coordinates left right v p
  constructor
  · refine (card_le_card (t := support (v p.1) ∪ support (v p.2)) ?_).trans
      ((card_union_le _ _).trans (Nat.add_le_add (hs _) (hs _)))
    intro i hi
    have h := (mem_filter.mp hi).2
    rw [hx] at h
    simp only [mem_union,support,mem_filter,mem_univ,true_and]
    by_contra! h'
    linarith
  · let T := support (v p.1) ×ˢ support (v p.2)
    let U := support (v p.2) ×ˢ support (v p.1)
    rw [← card_image_of_injective _ hedges]
    refine (card_le_card (t := T ∪ U) ?_).trans ((card_union_le _ _).trans ?_)
    · intro t ht
      obtain ⟨e,he,rfl⟩ := mem_image.mp ht
      have h := (mem_filter.mp he).2
      rw [hz] at h
      have pos {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hp : 0 < x*y) :
          0 < x ∧ 0 < y := by
        exact ⟨hx.lt_of_ne (fun eq => by rw [← eq,zero_mul] at hp; exact hp.false),
          hy.lt_of_ne (fun eq => by rw [← eq,mul_zero] at hp; exact hp.false)⟩
      simp only [T,U,support,mem_union,mem_product,mem_filter,mem_univ,true_and]
      rcases lt_or_ge 0 (v p.1 (left e)*v p.2 (right e)) with h' | h'
      · exact Or.inl (pos (hn _ _) (hn _ _) h')
      · exact Or.inr (pos (hn _ _) (hn _ _) (by linarith))
    · unfold T U
      rw [card_product,card_product]
      exact Nat.add_le_add (Nat.mul_le_mul (hs _) (hs _)) (Nat.mul_le_mul (hs _) (hs _))

/-- A quadratic vertex bound gives a quartic bound on ordered pairs. -/
theorem rank_two_count (A : (V → ℝ) →ₗ[ℝ] (Fin 2 → ℝ)) (b : Fin 2 → ℝ)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1) :
    ∃ R : Finset (V → ℝ),
      Fintype.card (R × R) ≤ (1 + Fintype.card V + (Fintype.card V).choose 2)^2 ∧
      (∀ x ∈ R, 0 ≤ x ∧ (support x).card ≤ 2) ∧
      convexHull ℝ (R : Set (V → ℝ)) = {x | A x = b ∧ 0 ≤ x} := by
  obtain ⟨R,hc,hs,_,hh⟩ := vertex_count A b hmass
  refine ⟨R,?_,fun x hx => ⟨?_,hs x hx⟩,hh⟩
  · have h (n : ℕ) : choices n 2 ≤ 1 + n + n.choose 2 := by
      unfold choices
      calc
        _ ≤ ∑ j ∈ range (2+1), n.choose j := sum_le_sum_of_subset
          (range_mono (Nat.succ_le_succ (min_le_left _ _)))
        _ = _ := by simp [sum_range_succ]
    rw [Fintype.card_prod, Fintype.card_coe, sq]
    exact Nat.mul_le_mul (hc.trans (h _)) (hc.trans (h _))
  · have hm := subset_convexHull ℝ (R : Set (V → ℝ)) hx
    rw [hh] at hm
    exact hm.2


/-- Rank-two specialization. The ordered pairs give a quartic-size
relaxation whose columns use at most four means and eight edge coordinates. -/
theorem rank_two_relaxation [Fintype E] (hedges : Function.Injective (fun e => (left e,right e)))
    (A : (V → ℝ) →ₗ[ℝ] (Fin 2 → ℝ)) (b : Fin 2 → ℝ)
    (hmass : ∀ x, A x = b → (∑ i, x i) = 1) :
    ∃ R : Finset (V → ℝ), let verts := fun x : R => x.val
      Fintype.card (R × R) ≤ (1 + Fintype.card V + (Fintype.card V).choose 2)^2 ∧
      convexHull ℝ (atom left right '' {x | A x = b ∧ 0 ≤ x}) ⊆ lp left right verts ∧
      lp left right verts = convexHull ℝ (Set.range (pair left right verts)) ∧
      ∀ p, (univ.filter fun i => (pair left right verts p).1 i ≠ 0).card ≤ 4 ∧
        (univ.filter fun e => (pair left right verts p).2 e ≠ 0).card ≤ 8 := by
  obtain ⟨R,hc,hs,hh⟩ := rank_two_count A b hmass
  let verts := fun x : R => x.val
  have hn (i : R) := (hs i.val i.property).1
  refine ⟨R,hc,?_,lp_eq left right verts,fun p => ?_⟩
  · have he : Set.range verts = (R : Set (V → ℝ)) := Subtype.range_val
    rw [← hh,← he]
    exact relaxation left right verts
  · obtain ⟨hm,hp⟩ := sparse_column left right verts hedges hn
      (fun i => (hs i.val i.property).2) p
    obtain ⟨hx,hz⟩ := pair_coordinates left right verts p
    constructor
    · refine le_trans (card_le_card ?_) hm
      intro i hi
      refine mem_filter.mpr ⟨mem_univ _,lt_of_le_of_ne ?_ (mem_filter.mp hi).2.symm⟩
      rw [hx]
      exact div_nonneg (add_nonneg (hn _ _) (hn _ _)) two_pos.le
    · refine le_trans (card_le_card ?_) hp
      intro e he
      refine mem_filter.mpr ⟨mem_univ _,lt_of_le_of_ne ?_ (mem_filter.mp he).2.symm⟩
      rw [hz]
      exact div_nonneg (add_nonneg (mul_nonneg (hn _ _) (hn _ _))
        (mul_nonneg (hn _ _) (hn _ _))) two_pos.le

end
end Minlp.AllocationPath.Pairs
