module

public import Minlp.ActivationWorkTable

@[expose] public section

/-!
# From a separated quadratic matrix to bounded-size programs

Use the binary length of the matrix and three vectors, plus a slot for
each coordinate and component. The very same scale works for all sign
programs' source data and all final fixed-mask boxes. An independent
application of the determinant argument bounds exact box certificates.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationCharts

variable {I : Type*} [Fintype I] [DecidableEq I] {N : ℕ} {d : ℤ}

/-- A coordinate sign certificate and value with bounded numerator and
denominator. The proof uses a single regular description at the optimum,
without prescribing active-set enumeration as a solution method. -/
theorem box_witness (Q : I → I → ℚ) (b u : I → ℚ) (sym : ∀ i j, Q i j = Q j i)
    (psd : BoxRational.PSD Q) (hu : 0 ≤ u) (hd : Den d N) (hs : Fintype.card I ≤ N)
    (hQ : ∀ i j, Scaled d (2*N) (Q i j))
    (hb : ∀ i, Scaled d (2*N) (b i)) (hU : ∀ i, Scaled d (2*N) (u i)) :
    ∃ y, BoxRational.Certificate Q b u y ∧ (∀ i, Small (3*(N+1)^2) (y i)) ∧
      Small (13*(N+1)^2) (BoxRational.value Q b y) := by
  let P : Block I := {
    Q, lo := fun _ => 0, hi := u, c := fun _ => 0
    symm := sym, psd, bounds := fun i => hu i
    p := fun i _ => b i, affine := fun i => Aff.const _ }
  have hp : Input P d N := ⟨hd,hs,hQ,fun _ => by simpa [P] using
      (Scaled.zero (d := d) (k := 2*N)),hU,fun _ => by simpa [P] using
      (Scaled.zero (d := d) (k := 2*N)),fun _ _ i => (hb i).mono (by omega)⟩
  let z : ActivationCovers.Plane := 0
  have hz : Grid z := fun _ => .inl rfl
  obtain ⟨s,y,t,mask,pass,cy,hy,ev,_⟩ := P.rational_optimum 0 univ
  change P.candidate s (fun _ => ((0 : ℚ) : ℝ)) = _ at cy
  have zero : (fun _ : Fin 2 => ((0 : ℚ) : ℝ)) = z := by ext; simp [z]
  rw [zero] at cy
  have eq (x : I → ℝ) : P.objective z univ x = BoxRational.cost Q b x := by
    simp [Block.objective, cost, BoxRational.cost, P]
  have bounds : Set.Icc (P.lower univ) (P.upper univ) =
      Set.Icc (0 : I → ℝ) (fun i => (u i : ℝ)) := by
    congr 1 <;> ext i <;> simp [P,Block.lower,Block.upper]
  rw [bounds] at hy
  have hmin : IsMinOn (BoxRational.cost Q b)
      (Set.Icc 0 (fun i => (u i : ℝ))) (fun i => (y i : ℝ)) := by
    have h := (P.attained z univ).2
    rw [bounds] at h
    change P.Pass s (fun _ => ((0 : ℚ) : ℝ)) at pass
    rw [zero] at pass
    have he := (P.sound _ _ pass).2
    rw [mask,cy] at he
    exact isMinOn_iff.mpr fun x hx => by rw [← eq,← eq,he]; exact h ⟨x,hx,rfl⟩
  refine ⟨y,(BoxRational.certificate_iff Q b u sym psd y).mpr
    ⟨⟨fun i => Rat.cast_nonneg.mp (hy.1 i),fun i => Rat.cast_le.mp (hy.2 i)⟩,hmin⟩,?_,?_⟩
  · obtain ⟨e,he,h⟩ := hp.candidates s
    intro i
    have h' := h z hz i
    rw [cy] at h'
    exact ⟨e,he,h'⟩
  · obtain ⟨e,he,h⟩ := hp.samples s
    have h' := (h z hz).2
    rw [mask,cy,eq,BoxRational.cost_cast] at h'
    exact ⟨e,he,h'⟩

variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  (D : Model J)

/-- Explicit array of input coefficients in the original coordinates. -/
def data : (Coord J × Coord J ⊕ Coord J ⊕ Coord J ⊕ Coord J) → ℚ :=
  Sum.elim (Function.uncurry D.Q) (Sum.elim D.b (Sum.elim D.c D.u))

def length := Fintype.card C + Fintype.card (Coord J) + ∑ i, bits (data D i)

structure Packed (d : ℤ) (N : ℕ) : Prop where
  den : Den d N
  comp : Fintype.card C ≤ N
  size : Fintype.card (Coord J) ≤ N
  q : ∀ i j, Scaled d (2*N) (D.Q i j)
  b : ∀ i, Scaled d (2*N) (D.b i)
  c : ∀ i, Scaled d (2*N) (D.c i)
  u : ∀ i, Scaled d (2*N) (D.u i)

theorem pack : ∃ d, Packed D d (length D) := by
  obtain ⟨d,hd,h⟩ := clear (data D) (N := length D) (Nat.le_add_left _ _)
  exact ⟨d,hd,by unfold length; omega,by unfold length; omega,
    fun i j => h (.inl (i,j)),fun i => h (.inr (.inl i)),
    fun i => h (.inr (.inr (.inl i))),fun i => h (.inr (.inr (.inr i)))⟩

namespace Packed
variable {D}

theorem private_size (h : Packed D d N) (i : C) : Fintype.card (J i) ≤ N := by
  apply le_trans _ h.size
  apply Fintype.card_le_of_injective (atBlock i)
  intro x y e
  simpa [atBlock] using e

theorem block (h : Packed D d N) (i : C) : Input (D.block i) d N := by
  refine ⟨h.den,h.private_size i,fun j k => h.q _ _,
    fun j => by simpa [Model.block] using (Scaled.zero (d := d) (k := 2*N)),
    fun j => h.u _,fun j => h.c _,?_⟩
  intro t ht j
  change Scaled _ _ (D.field i j t)
  rw [Model.field,Fin.sum_univ_two]
  have q (l) := ht.mul l (h.q (atBlock i j) (.inl l))
  exact (((h.b _).mono (Nat.le_succ _)).sub ((q 0).add (q 1))).mono (by omega)

variable [∀ i, DecidableEq (J i)]

theorem limit (h : Packed D d N) (A : Job J) (i : Coord J) :
    Scaled d (2*N) (D.limit A i) := by
  rcases i with i | ⟨i,j⟩ <;> simp only [Model.limit, apply_ite Rat.cast, Rat.cast_zero] <;>
    split <;> first | exact h.u _ | exact Scaled.zero

omit [∀ i, DecidableEq (J i)] in
theorem charge (h : Packed D d N) (A : Job J) : Scaled d (4*N+3) (D.charge A) := by
  have hub := Scaled.sum (s := A.1) (m := 2) (by simpa using card_le_univ A.1)
    (fun i => h.c (.inl i))
  have block (i : C) := Scaled.sum (s := A.2 i) ((card_le_univ _).trans (h.private_size i))
    (fun k => h.c (atBlock i k))
  have priv := Scaled.sum (s := univ) (card_univ.trans_le h.comp) block
  simp only [Model.charge, Rat.cast_add, Rat.cast_sum]
  exact (hub.mono (m := 4*N+2) (by omega)).add (priv.mono (by omega))

theorem qp (h : Packed D d N) (A : Job J) :
    ∃ y, BoxRational.Certificate D.Q D.b (D.limit A) y ∧
      (∀ i, Small (3*(N+1)^2) (y i)) ∧ Small (20*(N+1)^2) (D.price A y) := by
  classical
  obtain ⟨y,hy,hc,e,he,hv⟩ := box_witness _ _ _ D.symm D.psd (D.limit_nonneg A)
    h.den h.size h.q h.b (h.limit A)
  have hN : N+1 ≤ (N+1)^2 := by nlinarith
  refine ⟨y,hy,hc,e*d,(he.mul h.den).mono (by omega),?_⟩
  rw [Model.price,Rat.cast_add]
  have hp := (hv.pad h.den).mono (m := 18*(N+1)^2) (by omega)
  exact (hp.add (((h.charge A).padLeft he).mono (by omega))).mono (by omega)

theorem records (h : Packed D d N) {m : ℕ} (v : Cover D.block m) :
    ∃ (r : D.jobs v → Coord J → ℚ) (j : D.jobs v),
      D.Checked v r ∧ D.Winner v r j ∧
      (∀ i l, Small (3*(N+1)^2) (r i l)) ∧
      (∀ i, Small (20*(N+1)^2) (D.price i.val (r i))) := by
  choose r hr hx hv using fun j : D.jobs v => h.qp j.val
  obtain ⟨A,hA,_⟩ := v.optimal 0
  have he : (univ : Finset (D.jobs v)).Nonempty :=
    ⟨⟨(∅,A),mem_product.mpr ⟨mem_univ _,hA⟩⟩,mem_univ _⟩
  obtain ⟨j,_,hj⟩ := univ.exists_min_image (fun j : D.jobs v => D.price j.val (r j)) he
  exact ⟨r,j,hr,fun k => hj k (mem_univ k),hx,hv⟩

end Packed
end Minlp.ActivationWork
