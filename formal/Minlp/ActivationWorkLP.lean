module

public import Minlp.ActivationWorkBasis
public import Minlp.ActivationWorkModel

@[expose] public section

/-!
# Exact sizes for sign witnesses and the enumeration record

An accepted sign vector needs an unrestricted feasible point. A rejected
one needs nonnegative multipliers satisfying the normalized dual equations.
Reduce both to nonnegative systems and bound the dehomogenized points used
to select the private masks.
-/

noncomputable section
namespace Minlp.ActivationWork
open Finset ActivationFaces Matrix

variable {k : ℕ}

theorem Small.div {x y : ℝ} (hx : Small k x) (hy : Small k y) (ne : y ≠ 0) :
    Small (k+k) (x/y) := by
  obtain ⟨d,hd,a,ha,ba⟩ := hx
  obtain ⟨e,he,b,hb,bb⟩ := hy
  have bn : (b : ℝ) ≠ 0 := hb ▸ mul_ne_zero (by exact_mod_cast he.1) ne
  have den : Den b k := ⟨by exact_mod_cast bn,bb⟩
  refine ⟨d*b,hd.mul den,a*e,?_,?_⟩
  · push_cast
    rw [← ha,← hb]
    field_simp
  · rw [abs_mul, pow_add]
    exact mul_le_mul ba he.2 (abs_nonneg _) (by positivity)

section Feasible

variable {J K : Type*} [Fintype J] [Fintype K]

def primalSize (r n k : ℕ) := 3*(order r (n+(n+r)) k+1)^2

def dualSize (r n k : ℕ) := 3*(order (n+1) r k+1)^2

def replySize (r n k : ℕ) := primalSize r n k + primalSize r n k + 1 + dualSize r n k

/-- Replace an unrestricted variable by a difference and introduce a slack
for each inequality. -/
theorem primal (A : J → K → ℚ) (b : J → ℚ)
    (hA : ∀ j l, Small k (A j l)) (hb : ∀ j, Small k (b j))
    (ok : ∃ y : K → ℚ, ∀ j, b j ≤ ∑ l, A j l * y l) :
    ∃ z : K → ℚ, (∀ j, b j ≤ ∑ l, A j l * z l) ∧
      ∀ l, Small (replySize (Fintype.card J) (Fintype.card K) k) (z l) := by
  classical
  let M : Matrix J (K ⊕ K ⊕ J) ℚ := Matrix.of fun j =>
    Sum.elim (A j) (Sum.elim (fun l => -A j l) (fun i => if i = j then -1 else 0))
  have hm (i l) : Small k (M i l) := by
    rcases l with l|l|l
    · exact hA i l
    · simpa [M] using (hA i l).neg
    · by_cases h : l = i
      · simpa [M,h] using (Small.one (k := k)).neg
      · simpa [M,h] using (Small.zero (k := k))
  let decode := fun (x : K ⊕ K ⊕ J → ℚ) (l : K) => x (.inl l) - x (.inr (.inl l))
  have eq (x : K ⊕ K ⊕ J → ℚ) (i) :
      (M *ᵥ x) i = (∑ l, A i l * decode x l) - x (.inr (.inr i)) := by
    simp [M, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, decode, mul_sub, ite_mul,
      sum_sub_distrib, ← sub_eq_add_neg]
    ring
  have feasible : ∃ x, 0 ≤ x ∧ M *ᵥ x = b := by
    obtain ⟨y,hy⟩ := ok
    let x : K ⊕ K ⊕ J → ℚ := Sum.elim (fun l => y l + |y l|)
      (Sum.elim (fun l => |y l|) (fun i => (∑ l, A i l * y l) - b i))
    have he : decode x = y := by ext; simp [decode,x]
    refine ⟨x,?_,?_⟩
    · rintro (l|l|i)
      · change 0 ≤ y l + |y l|
        linarith [neg_le_abs (y l)]
      · exact abs_nonneg _
      · exact sub_nonneg.mpr (hy i)
    · funext i
      simp [eq,he,x]
  obtain ⟨x,hx,he,hs⟩ := nonnegative_solution M b hm hb feasible
  simp only [Fintype.card_sum] at hs
  refine ⟨decode x,fun i => ?_,fun l => ?_⟩
  · rw [← he,eq]
    exact sub_le_self _ (hx _)
  · simp only [decode,Rat.cast_sub]
    exact ((hs _).sub (hs _)).mono (Nat.le_add_right _ _)

/-- The margin LP has zero constant vector. Its dual equations are already
a nonnegative system, with one extra equation fixing the scale. -/
theorem dual (p : TwoHub.MarginLP J K) (zero : ∀ j, p.b j = 0)
    (hA : ∀ j l, Small k (p.A j l)) (hc : ∀ j, Small k (p.c j))
    (ok : ∃ w, p.Dual w) :
    ∃ w, p.Dual w ∧ ∀ j, Small (replySize (Fintype.card J) (Fintype.card K) k) (w j) := by
  let M : Matrix (Option K) J ℚ := Matrix.of fun l j => l.elim (p.c j) (p.A j)
  let b := fun l : Option K => l.elim (1 : ℚ) (fun _ => 0)
  have hm (l j) : Small k (M l j) := by
    cases l
    · exact hc _
    · exact hA _ _
  have hb (l) : Small k (b l) := by
    cases l
    · simpa [b] using (Small.one (k := k))
    · simpa [b] using (Small.zero (k := k))
  have iff (w : J → ℚ) : p.Dual w ↔ 0 ≤ w ∧ M *ᵥ w = b := by
    simp [TwoHub.MarginLP.Dual,zero,funext_iff,Option.forall,M,b,Matrix.mulVec,
      dotProduct,Pi.le_def]
  obtain ⟨v,hv⟩ := ok
  obtain ⟨w,hw,eq,sz⟩ := nonnegative_solution M b hm hb ⟨v,(iff v).mp hv⟩
  simp only [Fintype.card_option] at sz
  exact ⟨w,(iff w).mpr ⟨hw,eq⟩,fun i => (sz i).mono (Nat.le_add_left _ _)⟩

end Feasible

section Signs
variable {I : Type*} [Fintype I] [DecidableEq I]

def lbits (L k : ℕ) := replySize (L * 2 + 1) 6 k

def Short (r : I → Row 5) (k : ℕ) :=
  ∀ i, (∀ j, Small k ((r i).slope j)) ∧ Small k (r i).offset

/-- Sizes of all certificates for all prefixes. Only the extensions of
retained prefixes need to be generated. -/
def Replies (r : I → Row 5) (b : ℕ) :=
  ∀ (S : Finset I) (s : I → Ordering),
    let v := prefixRows r S
    ((∃ x, signs v x = s) → ∃ y, Primal v s y ∧ ∀ j, Small b (y j)) ∧
    ((¬ ∃ x, signs v x = s) → ∃ w, (margin v s).Dual w ∧ ∀ i, Small b (w i))

theorem replies {r : I → Row 5} (hr : Short r k) :
    Replies r (lbits (Fintype.card I) k) := by
  intro S s v
  let p := margin v s
  have hs := lp_size _ hr S s
  have hA : ∀ j l, Small k (p.A j l) := fun j => (hs j).1
  have hc : ∀ j, Small k (p.c j) := fun j => (hs j).2.2
  constructor
  · intro h
    simpa only [p,Primal,lbits, Fintype.card_option, Fintype.card_prod, Fintype.card_bool,
      Fintype.card_fin] using primal p.A p.c hA hc ((accepted v s).mpr h)
  · intro h
    simpa only [lbits, Fintype.card_option, Fintype.card_prod, Fintype.card_bool,
      Fintype.card_fin] using dual p (fun _ => rfl) hA hc ((rejected v s).mpr h)

theorem points {r : I → Row 5} (hr : Replies r k) {L : Finset (I → Ordering)} {n : ℕ}
    (t : Tree r univ L n) :
    ∃ z : L → Fin 5 → ℚ, (∀ s : L, signs r (fun j => z s j) = s.val) ∧
      ∀ s j, Small (k+k) (z s j) := by
  have he : prefixRows r univ = r := by ext i; simp [prefixRows]
  have hp (s : L) : ∃ y, Primal r s.val y ∧ ∀ j, Small k (y j) := by
    have h := (hr univ s.val).1
    rw [he] at h
    exact h ((t.full _).mp s.property)
  choose y hy hs using hp
  refine ⟨fun s j => y s (some j) / y s none,fun s => sample _ _ (hy s),?_⟩
  intro s j
  have h : 1 ≤ y s none := by simpa [margin,Fintype.sum_option] using hy s none
  rw [Rat.cast_div]
  exact (hs s _).div (hs s _) (Rat.cast_ne_zero.mpr (zero_lt_one.trans_le h).ne')

end Signs
end Minlp.ActivationWork
