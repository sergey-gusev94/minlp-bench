module

public import Minlp.ActivationWorkCharts

@[expose] public section

/-!
# Size of the activation table and of each sign test

Index all status vectors, including singular ones. A singular or unused
slot duplicates the all-off vector. This indexes the bounded-component
search and also bounds the implicit charts used for scalar separation.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationCharts ActivationCovers ActivationCovers.Components
open ActivationFaces (RationalChart)

variable {I : Type*} [Fintype I] {m N k : ℕ} {d : ℤ}

/-- The index at a padded position, if present. -/
def slot (I : Type*) [Fintype I] (j : Fin m) : Option I :=
  if h : j.val < Fintype.card I then some ((Fintype.equivFin I).symm ⟨j,h⟩) else none

theorem slot_covers (hm : Fintype.card I ≤ m) (i : I) : ∃ j : Fin m, slot I j = some i := by
  let a := Fintype.equivFin I i
  refine ⟨a.castLE hm, ?_⟩
  simp [slot, a, (Fintype.equivFin I i).isLt]

namespace Input
variable [DecidableEq I] {P : ActivationCharts.Block I}

def off (P : ActivationCharts.Block I) : P.Description :=
  ⟨fun _ => .off, by
    have he : P.matrix (fun _ => .off) = 1 := by
      ext i j
      simp [Block.matrix, Matrix.one_apply]
    rw [he, Matrix.det_one]
    exact isUnit_one⟩

def desc (P : ActivationCharts.Block I) (j : Fin (4^m)) : P.Description :=
  match slot (I → Status) j with
  | none => off P
  | some t => if h : (P.matrix t).det ≠ 0 then ⟨t, isUnit_iff_ne_zero.mpr h⟩ else off P

theorem desc_covers (hm : Fintype.card I ≤ m) (s : P.Description) :
    ∃ j : Fin (4^m), desc P j = s := by
  have hc : Fintype.card (I → Status) ≤ 4^m := by
    rw [Fintype.card_fun, status_count]
    exact Nat.pow_le_pow_right (by decide) hm
  obtain ⟨j,hj⟩ := slot_covers hc s.val
  exact ⟨j,by simp [desc,hj,s.property.ne_zero]⟩

private def test (s : P.Description) (j : Fin (2*m)) (h : Plane) : ℝ :=
  match slot (Bool × I) j with
  | none => 0
  | some (k,i) => P.test s h i k

private theorem affine (s : P.Description) (j : Fin (2*m)) : Aff (test s j) := by
  unfold test
  cases slot (Bool × I) j with
  | none => exact Aff.zero
  | some t => exact P.aff_test s _ _

/-- A chart for each slot with a single integer scale per lifted row. -/
theorem full_table (hP : Input P d N) (hm : Fintype.card I ≤ m) :
    ∃ (a : Fin (4^m) → Chart 5 (2*m)) (ind : Fin (4^m) → Finset I),
      (∀ j, RationalChart (a j)) ∧
      (∀ j k i, 2 ≤ i.val → ((a j).test k).slope i = 0) ∧
      (∀ h j, Valid (a j) (lift h) → (a j).cost.eval (lift h) = P.value h (ind j)) ∧
      (∀ h A, ∃ j, Valid (a j) (lift h) ∧ ind j = A) ∧
      (∀ j, ChartSize (a j) (16*(N+1)^2)) ∧
      ∀ s : P.Description, ∃ j, ind j = Block.mask s.val ∧
        (∀ h, Valid (a j) (lift h) ↔ P.Pass s h) ∧
        ∀ h, (a j).cost.eval (lift h) = P.objective h (Block.mask s.val) (P.candidate s h) := by
  choose r hr lin er using fun (s : P.Description) (j : Fin (2*m)) => (affine s j).row
  choose c hc ec using fun s => (P.quad_cost s).row
  let a (j : Fin (4^m)) : Chart 5 (2*m) := ⟨c (desc P j), r (desc P j)⟩
  have valid (j h) : Valid (a j) (lift h) ↔ P.Pass (desc P j) h := by
    change (∀ k, 0 ≤ (r (desc P j) k).eval (lift h)) ↔ _
    simp only [er, test]
    constructor
    · intro hv i k
      have ht : Fintype.card (Bool × I) ≤ 2*m := by
        rw [Fintype.card_prod, Fintype.card_bool]
        exact Nat.mul_le_mul_left 2 hm
      obtain ⟨l,hl⟩ := slot_covers ht (k,i)
      simpa only [hl] using hv l
    · intro hv l
      cases slot (Bool × I) l
      · exact le_rfl
      · exact hv _ _
  refine ⟨a, fun j => Block.mask (desc P j).val, fun _ => ⟨hc _,hr _⟩, fun _ => lin _,
    ?_,?_,?_,?_⟩
  · intro h j hv
    exact (ec _ h).trans (P.sound _ _ ((valid j h).mp hv)).2
  · intro h A
    obtain ⟨s,hv,he⟩ := P.complete h A
    obtain ⟨j,rfl⟩ := desc_covers hm s
    exact ⟨j,(valid j h).mpr hv,he⟩
  · intro j
    obtain ⟨e,he,hs⟩ := hP.samples (desc P j)
    have bound : 13*(N+1)^2+3 ≤ 16*(N+1)^2 := by
      have hpos : 0 < (N+1)^2 := by positivity
      omega
    constructor
    · refine (interpolate he ?_).mono bound
      intro h hh
      change Scaled e _ ((c (desc P j)).eval (lift h))
      rw [ec]
      exact (hs h hh).2
    · intro l
      refine (interpolate he ?_).mono bound
      intro h hh
      change Scaled e _ ((r (desc P j) l).eval (lift h))
      rw [er, test]
      cases slot (Bool × I) l
      · exact Scaled.zero
      · exact (hs h hh).1 _ _
  · intro s
    obtain ⟨j,rfl⟩ := desc_covers hm s
    exact ⟨j,rfl,valid j,ec _⟩

theorem table (hP : Input P d N) (hm : Fintype.card I ≤ m) :
    ∃ (a : Fin (4^m) → Chart 5 (2*m)) (ind : Fin (4^m) → Finset I),
      (∀ j, RationalChart (a j)) ∧
      (∀ j k i, 2 ≤ i.val → ((a j).test k).slope i = 0) ∧
      (∀ h j, Valid (a j) (lift h) → (a j).cost.eval (lift h) = P.value h (ind j)) ∧
      (∀ h A, ∃ j, Valid (a j) (lift h) ∧ ind j = A) ∧
      (∀ j, ChartSize (a j) (16*(N+1)^2)) := by
  obtain ⟨a,ind,rat,lin,ok,all,hs,_⟩ := hP.full_table hm
  exact ⟨a,ind,rat,lin,ok,all,hs⟩

end Input

variable {C D : Type*} [Fintype C] [Fintype D] {q : ℕ}
  {a : C → D → Chart 5 q}

omit [Fintype C] [Fintype D] in
theorem rows_size (hs : ∀ i j, ChartSize (a i j) (16*(N+1)^2)) (i : Index C D q) :
    RowSize (row a i) (40*(N+1)^2) := by
  obtain ⟨i,j,l|u⟩ := i
  · exact ((hs i j).2 l).mono (by omega)
  · exact (RowSize.diff (hs i u).1 (hs i j).1).mono (by
      have hpos : 0 < (N+1)^2 := by positivity
      omega)

theorem record_size (hs : ∀ i j, ChartSize (a i j) (16*(N+1)^2))
    (v : ActivationFaces.Record a) (i : Index C D q) :
    (∀ j, Small (40*(N+1)^2) ((v.rows i).slope j)) ∧
      Small (40*(N+1)^2) (v.rows i).offset := by
  obtain ⟨e,he,hl,hr⟩ := rows_size hs i
  have h0 : ((v.rows i).offset : ℝ) = (row a i).intercept := by
    simpa [ActivationFaces.Row.eval, Row.eval, score] using v.exactRows i 0
  refine ⟨fun j => ?_,⟨e,he,h0.symm ▸ hr⟩⟩
  have hj : ((v.rows i).slope j : ℝ) = (row a i).slope j := by
    simpa [ActivationFaces.Row.eval, Row.eval, score, Pi.single_apply, mul_ite, h0] using
      v.exactRows i (Pi.single j 1)
  exact ⟨e,he,hj.symm ▸ hl j⟩

theorem Small.zero : Small k 0 :=
  ⟨1,⟨one_ne_zero,by rw [abs_one]; exact one_le_pow₀ (by decide)⟩, Scaled.zero⟩

theorem Small.one : Small k 1 := by
  have h : Den 1 k := ⟨one_ne_zero,by rw [abs_one]; exact one_le_pow₀ (by decide)⟩
  exact ⟨1,h,h.one⟩

theorem Small.neg {x : ℝ} (h : Small k x) : Small k (-x) := by
  obtain ⟨d,hd,hx⟩ := h
  exact ⟨d,hd,hx.neg⟩

omit [Fintype I] in
/-- Applies to every prefix and every proposed extension, including rejected
ones. There are six homogeneous variables and two inequalities per row plus
one inequality for the homogeneous scale. -/
theorem lp_size [DecidableEq I] (r : I → ActivationFaces.Row 5)
    (hr : ∀ i, (∀ j, Small k ((r i).slope j)) ∧ Small k (r i).offset)
    (S : Finset I) (s : I → Ordering) :
    let p := ActivationFaces.margin (ActivationFaces.prefixRows r S) s
    ∀ j, (∀ l, Small k (p.A j l)) ∧ Small k (p.b j) ∧ Small k (p.c j) := by
  intro p j
  have z : Small k ((0 : ℚ) : ℝ) := by simpa using (Small.zero (k := k))
  have u : Small k ((1 : ℚ) : ℝ) := by simpa using (Small.one (k := k))
  rcases j with _ | ⟨i,t⟩
  · exact ⟨fun l => by cases l; exact u; exact z,z,u⟩
  refine ⟨fun l => ?_,z,?_⟩
  · have h : Small k ((l.elim (ActivationFaces.prefixRows r S i).offset
        (ActivationFaces.prefixRows r S i).slope : ℚ) : ℝ) := by
      by_cases hi : i ∈ S
      · rw [ActivationFaces.prefixRows, ite_eq_left hi]
        cases l
        · exact (hr i).2
        · exact (hr i).1 _
      · rw [ActivationFaces.prefixRows, ite_eq_right hi]
        cases l <;> exact z
    change Small k ((ActivationFaces.coeff _ (s i) t l : ℚ) : ℝ)
    cases s i <;> cases t <;> simp only [ActivationFaces.coeff, ActivationFaces.orient,
      Bool.false_eq_true, ↓reduceIte, neg_mul, one_mul, Rat.cast_neg] <;> first | exact h | exact h.neg
  · change Small k ((if s i = .eq then 0 else 1 : ℚ) : ℝ)
    split
    · exact z
    · exact u

end Minlp.ActivationWork
