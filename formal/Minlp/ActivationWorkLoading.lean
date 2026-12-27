module

public import Minlp.ActivationWorkMasks
public import Minlp.ActivationWorkVertex

@[expose] public section

/-!
# The signed model's input and its one-dimensional blocks

Count the supplied rational factorization, the complete matrix, fees,
bounds, mode rows and objective coefficients. One common scale covers
all these data. The score enclosure takes only two further products and
finite sums, independently of the core dimension.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationCovers ActivationCovers.Signed

theorem Scaled.abs {x : ℝ} {d : ℤ} {k : ℕ} (h : Scaled d k x) : Scaled d k |x| := by
  rcases le_total 0 x with h0|h0
  · rwa [abs_of_nonneg h0]
  rw [abs_of_nonpos h0]
  exact h.neg

theorem Small.bound {x : ℝ} {k : ℕ} (h : Small k x) : |x| ≤ 2^k := by
  obtain ⟨d,hd,a,he,ha⟩ := h
  have unit : (1 : ℝ) ≤ |(d : ℝ)| := by exact_mod_cast Int.one_le_abs hd.1
  calc
    _ ≤ |(d : ℝ)| * |x| := le_mul_of_one_le_left (abs_nonneg _) unit
    _ ≤ _ := by rw [← abs_mul,he]; exact_mod_cast ha

namespace Loading
open scoped Classical

variable {B C T R : Type*} {J : B → Type*}

abbrev Key (C T R : Type*) (J : B → Type*) :=
  Coord C J × Coord C J ⊕
  ((Fin 2 × C) ⊕ B × Fin 2 ⊕ C) ⊕
  (Sigma J ⊕ Sigma J ⊕ Sigma J ⊕ Sigma J ⊕ Sigma J) ⊕
  (T × R × C ⊕ T × R ⊕ T × C ⊕ T)

variable [Fintype B] [Fintype C] [∀ b, Fintype (J b)] (D : Model C T R J)

def data : Key C T R J → ℚ :=
  Sum.elim (Function.uncurry D.Q) (Sum.elim
    (Sum.elim (fun p => D.factor.T p.1 p.2) (Sum.elim (Function.uncurry D.factor.v) D.cap))
    (Sum.elim
      (Sum.elim D.lo (Sum.elim D.hi (Sum.elim (fun j => D.factor.a j.1 j.2)
        (Sum.elim D.field D.fee))))
      (Sum.elim (fun p => (D.rows p.1).lhs p.2.1 p.2.2)
        (Sum.elim (fun p => (D.rows p.1).rhs p.2)
          (Sum.elim (Function.uncurry D.coreField) D.offset)))))

structure Sized (d : ℤ) (N : ℕ) : Prop where
  den : Den d N
  size : Fintype.card (Coord C J) ≤ N
  blocks : Fintype.card B ≤ N
  raw : ∀ i, Scaled d (2*N) (data D i)

def length [Fintype T] [Fintype R] :=
  Fintype.card (Coord C J) + Fintype.card B + Fintype.card R + Fintype.card T +
    ∑ i, bits (data D i)

theorem pack [Fintype T] [Fintype R] : ∃ d, Sized D d (length D) := by
  obtain ⟨d,hd,h⟩ := clear (data D) (N := length D) (Nat.le_add_left _ _)
  exact ⟨d,hd,by unfold length; omega,by unfold length; omega,h⟩

def localBox (b : B) : ActivationCharts.Block (J b) where
  Q i j := D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩)
  symm _ _ := D.symm _ _
  psd := D.principal b
  lo i := D.lo ⟨b,i⟩
  hi i := D.hi ⟨b,i⟩
  bounds _ := (D.bounds _).2
  c i := D.fee ⟨b,i⟩
  p i h := (D.field ⟨b,i⟩ : ℝ) + h 0 * D.factor.a b i
  affine i := ⟨D.factor.a b i,0,D.field ⟨b,i⟩,fun h => by simp; ring⟩

theorem value (b : B) (s : ℝ) (A : Finset (J b)) :
    (localBox D b).value (Block.axis s) A = (D.block b).value s A := by
  have he : (localBox D b).objective (Block.axis s) A = (D.block b).cost s A := by
    funext x
    simp only [ActivationCharts.Block.objective, ActivationCharts.cost, Block.cost, localBox,
      Model.block, Block.axis, ↓reduceIte, Rat.cast_sum, ← sum_filter, filter_mem_eq_inter,
      univ_inter, mul_sub, sum_sub_distrib, sum_add_distrib, mul_sum]
    rw [← add_assoc, sub_eq_add_neg, ← sum_neg_distrib]
    congr 2
    · exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
    · exact sum_congr rfl fun _ _ => by ring
  rw [ActivationCharts.Block.value, Block.value, he]
  rfl

def span (N : ℕ) := 7*N+2

namespace Sized
variable {D} {N : ℕ} {d : ℤ}

theorem core (h : Sized D d N) : Fintype.card C ≤ N := by
  have t := h.size
  unfold Coord at t
  rw [Fintype.card_sum] at t
  omega

theorem private_count (h : Sized D d N) : Fintype.card (Sigma J) ≤ N := by
  have t := h.size
  unfold Coord at t
  rw [Fintype.card_sum] at t
  omega

theorem local_count (h : Sized D d N) (b : B) : Fintype.card (J b) ≤ N := by
  apply le_trans _ h.private_count
  apply Fintype.card_le_of_injective (Sigma.mk b)
  intro i j e
  simpa using e

theorem direction (h : Sized D d N) (b : B) (j : Fin 2) :
    Small (2*N) (D.factor.v b j) :=
  ⟨d,h.den.mono (by omega),h.raw (.inr (.inl (.inr (.inl (b,j)))))⟩

theorem radius (h : Sized D d N) (b : B) :
    Den (d*(d*d)) (span N) ∧ Scaled (d*(d*d)) (span N) (D.radius b) := by
  have inner (j : Fin 2) : Scaled (d*d) (2*N+2*N+N)
      (∑ i, |(D.factor.T j i : ℝ)| * |(D.cap i : ℝ)|) :=
    Scaled.sum (card_univ.trans_le h.core) fun i =>
      (h.raw (.inr (.inl (.inl (j,i))))).abs.mul
        (h.raw (.inr (.inl (.inr (.inr i))))).abs
  have term (j : Fin 2) := (h.raw (.inr (.inl (.inr (.inl (b,j)))))).abs.mul (inner j)
  refine ⟨(h.den.mul (h.den.mul h.den)).mono (by unfold span; omega),?_⟩
  simp only [Model.radius,Rat.cast_sum,Rat.cast_abs,Rat.cast_mul]
  exact (Scaled.sum (s := univ) (m := 2) (by simp) term).mono (by unfold span; omega)

theorem input (h : Sized D d N) (b : B) : Input (localBox D b) d N := by
  refine ⟨h.den,h.local_count b, fun i j => h.raw (.inl (.inr ⟨b,i⟩,.inr ⟨b,j⟩)),
    fun i => h.raw (.inr (.inr (.inl (.inl ⟨b,i⟩)))),
    fun i => h.raw (.inr (.inr (.inl (.inr (.inl ⟨b,i⟩))))),
    fun i => h.raw (.inr (.inr (.inl (.inr (.inr (.inr (.inr ⟨b,i⟩))))))),?_⟩
  intro t ht i
  have f : Scaled d (2*N) (D.field ⟨b,i⟩) :=
    h.raw (.inr (.inr (.inl (.inr (.inr (.inr (.inl ⟨b,i⟩)))))))
  have a : Scaled d (2*N) (D.factor.a b i) :=
    h.raw (.inr (.inr (.inl (.inr (.inr (.inl ⟨b,i⟩))))))
  simp only [localBox, mul_comm (t 0)]
  exact (f.add (ht.mul 0 a)).mono (by omega)

theorem fixed (h : Sized D d N) (j : Job T J) :
    ProgramSize (D.fixed j) (maskBits (Fintype.card (Sigma J)) (2*N)) := by
  have base : ProgramSize (D.base j.1) (2*N) := by
    have raw (i) : Small (2*N) (data D i) := ⟨d,h.den.mono (by omega),h.raw _⟩
    constructor
    · rintro r (i|i)
      · exact raw (.inr (.inr (.inr (.inl (j.1,r,i)))))
      · change Small _ ((0 : ℚ) : ℝ)
        rw [Rat.cast_zero]
        exact Small.zero
    · exact fun r => raw (.inr (.inr (.inr (.inr (.inl (j.1,r))))))
    · exact fun i k => raw (.inl (i,k))
    · rintro (i|i)
      · exact raw (.inr (.inr (.inr (.inr (.inr (.inl (j.1,i)))))))
      · exact raw (.inr (.inr (.inl (.inr (.inr (.inr (.inl i)))))))
    · exact raw (.inr (.inr (.inr (.inr (.inr (.inr j.1))))))
  have hk := h.den.mono (m := 2*N) (by omega)
  exact base.mask Sum.inr
    (lo := D.lo) (hi := D.hi) (fee := D.fee)
    (fun i => ⟨d,hk,h.raw (.inr (.inr (.inl (.inl i))))⟩)
    (fun i => ⟨d,hk,h.raw (.inr (.inr (.inl (.inr (.inl i)))))⟩)
    (fun i => ⟨d,hk,h.raw (.inr (.inr (.inl (.inr (.inr (.inr (.inr i)))))))⟩) _

end Sized
end Loading
end Minlp.ActivationWork
