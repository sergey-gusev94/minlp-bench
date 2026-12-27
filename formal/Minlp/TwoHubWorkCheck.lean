module

public import Minlp.ProvenTwoHubIndicatorSubmodularity
public import Minlp.GreedySubmodBound
public import Minlp.AllocationWorkModel

@[expose] public section

/-!
# Rational operations in a two-hub branch

The programs below record every rational operation, comparison and read,
including the partial sums used to evaluate the quadratic, gradient and
mixture. We use the padded charges of RationalEliminationBits and the
expression bounds of AllocationWorkModel. Index types describe arrays in
fixed enumerations. A permutation is supplied as a rank array.
-/

noncomputable section
namespace Minlp.TwoHub.Work

open Sum Finset GreedySubmod RationalElimination BorderedZ AllocationWork
open scoped Classical

variable {I J : Type*} {m n b k : ℕ}

def sumOps (d n : ℕ) := d*(n+1)+1
def allOps (d n : ℕ) := (d+1)*(n+1)
def cost (b n : ℕ) := n * unitCost ((b+1)*n)

theorem compare {x y : Run ℚ} (op : ℚ → ℚ → Bool) (hx : Sized b n x) (hy : Sized b m y) :
    Checked b (n+m+1) (binary op x y) := Sized.pair _ hx hy

def lt := binary (fun x y => decide (x < y))

@[simp] theorem lt_result (x y : Run ℚ) :
    (lt x y).result = true ↔ x.result < y.result := decide_eq_true_iff

def implies (x y : Run Bool) : Run Bool :=
  ⟨decide (x.result = true → y.result = true), (both x y).trace⟩

def either (x y : Run Bool) : Run Bool :=
  ⟨x.result || y.result, (both x y).trace⟩

@[simp] theorem implies_result (x y : Run Bool) :
    (implies x y).result = true ↔ (x.result = true → y.result = true) := decide_eq_true_iff

@[simp] theorem either_result (x y : Run Bool) :
    (either x y).result = true ↔ x.result = true ∨ y.result = true := by simp [either]

theorem imply_size {x y : Run Bool} (hx : Checked b n x) (hy : Checked b m y) :
    Checked b (n+m+1) (implies x y) := hx.conj hy

theorem either_size {x y : Run Bool} (hx : Checked b n x) (hy : Checked b m y) :
    Checked b (n+m+1) (either x y) := hx.conj hy

def indicator (a : Bool) (x : ℚ) : Run ℚ :=
  ⟨if a then x else 0, [0,width x]⟩

theorem indicator_size {x : ℚ} (a : Bool) (h : Small b x) :
    Sized b 2 (indicator a x) := by
  refine ⟨?_,((Sized.input h).paid.mono le_rfl (Nat.mul_le_mul_left _ (by decide : 1 ≤ 2))).cons
    (Nat.zero_le _)⟩
  cases a
  · exact Small.zero _
  exact h.mono (by omega)

def negative (x : Run ℚ) := binary min (read 0) x

theorem negative_size {x : Run ℚ} (h : Sized b n x) : Sized b (1+n+1) (negative x) := by
  refine ⟨?_,Sized.pair _ (Sized.input (Small.zero b)) h⟩
  change Small _ (min 0 x.result)
  rcases min_choice 0 x.result with e | e <;> rw [e]
  · exact Small.zero _
  exact h.small.mono (Nat.mul_le_mul_left _ (by omega))

def absolute (x : ℚ) : Run ℚ := ⟨|x|, [width x, width x]⟩

theorem absolute_size {x : ℚ} (h : Small b x) : Sized b 2 (absolute x) := by
  have le : b ≤ (b+1)*2 := by omega
  refine ⟨?_,((Sized.input h).paid.mono le_rfl (Nat.mul_le_mul_left _ (by decide : 1 ≤ 2))).cons
    ((width_le h).trans le)⟩
  change Small _ |x|
  rcases le_total 0 x with hx | hx
  · rw [abs_of_nonneg hx]
    exact h.mono le
  rw [abs_of_nonpos hx]
  exact h.neg.mono le

def two := add (read 1) (read 1)

theorem two_size (b : ℕ) : Sized b 3 two :=
  (Sized.input (Small.one b)).plus (Sized.input (Small.one b))

@[simp] theorem two_result : two.result = 2 := by simp [two,one_add_one_eq_two]

theorem larger {D : Data I} (h : D.InputSize b) (hle : b ≤ k) : D.InputSize k :=
  ⟨fun i j => (h.matrix i j).mono hle,fun i => (h.linear i).mono hle,
   fun i => (h.width i).mono hle,fun i => (h.fee i).mono hle⟩

section QP

variable [Fintype I] (D : Data I) (δ : Bool × Bool) (a : I → Bool) (x : (Bool ⊕ I) → ℚ)

def cap : (Bool ⊕ I) → Run ℚ
  | inl false => indicator δ.1 (D.u (inl false))
  | inl true => indicator δ.2 (D.u (inl true))
  | inr i => indicator (a i) (D.u (inr i))

def row (i : Bool ⊕ I) := total fun j => mul (read (D.Q i j)) (read (x j))
def slope (i : Bool ⊕ I) := sub (row D x i) (read (D.b i))

def optimal :=
  both (every fun i => le (read 0) (read (x i)))
    (both (every fun i => le (read (x i)) (cap D δ a i))
      (both (every fun i => implies (lt (read (x i)) (cap D δ a i))
          (le (read 0) (slope D x i)))
        (every fun i => implies (lt (read 0) (read (x i)))
          (le (slope D x i) (read 0)))))

def score :=
  add (add (add (indicator δ.1 (D.c (inl false))) (indicator δ.2 (D.c (inl true))))
    (total fun i => indicator (a i) (D.c (inr i))))
    (total fun i => mul (read (x i)) (sub (row D x i) (mul two (read (D.b i)))))

def ceiling :=
  add (add (add
    (total fun i => total fun j => mul (mul (absolute (D.Q i j)) (read (D.u i))) (read (D.u j)))
    (total fun i => mul (mul two (absolute (D.b i))) (read (D.u i))))
    (total fun i => absolute (D.c i))) (read 1)

omit [Fintype I] in
@[simp] theorem cap_result (i) : (cap D δ a i).result = D.limit δ a i := by
  rcases i with (_ | _) | i <;> rfl

theorem optimal_result :
    (optimal D δ a x).result = true ↔ BoxRational.Certificate D.Q D.b (D.limit δ a) x := by
  simp only [optimal,both_result,every_result,implies_result,le_result,lt_result,cap_result,
    slope,row,sub_val,total_result,mul_val,read_val]
  exact ⟨fun h => ⟨⟨h.1,h.2.1⟩,h.2.2.1,h.2.2.2⟩,
    fun h => ⟨h.feasible.1,h.feasible.2,h.lower,h.upper⟩⟩

@[simp] theorem score_result : (score D δ a x).result = D.total δ a x := by
  simp [score,row,indicator,Data.total,Data.charge,BoxRational.value]

@[simp] theorem ceiling_result : (ceiling D).result = D.objectiveBound + 1 := by
  simp [ceiling,absolute,Data.objectiveBound]

def rowOps (m : ℕ) := sumOps (2+m) 3

def optimalOps (m : ℕ) :=
  let n := 2+m
  let step := rowOps m + 1 + 1
  allOps n 3 + (allOps n 4 + (allOps n (4+(1+step+1)+1) + allOps n (3+(step+1+1)+1) + 1) + 1) + 1

def scoreOps (m : ℕ) :=
  (5 + sumOps m 2 + 1) + sumOps (2+m) (1 + (rowOps m+5+1) + 1) + 1

def ceilingOps (m : ℕ) :=
  let n := 2+m
  sumOps n (sumOps n 6) + sumOps n 8 + 1 + sumOps n 2 + 1 + 1 + 1

variable {D x}

theorem dim (I : Type*) [Fintype I] : Fintype.card (Bool ⊕ I) ≤ 2 + Fintype.card I := by
  simp

omit [Fintype I] in
theorem cap_size (h : D.InputSize b) (i) : Sized b 2 (cap D δ a i) := by
  rcases i with (_ | _) | i <;> exact indicator_size _ (h.width _)

theorem row_size (h : D.InputSize b) (hx : ∀ i, Small b (x i)) (i) :
    Sized b (rowOps (Fintype.card I)) (row D x i) :=
  Sized.sum (dim I) fun j => (Sized.input (h.matrix i j)).times (Sized.input (hx j))

theorem optimal_size (h : D.InputSize b) (hx : ∀ i, Small b (x i)) :
    Checked b (optimalOps (Fintype.card I)) (optimal D δ a x) := by
  have z := Sized.input (Small.zero b)
  have p (i) := Sized.input (hx i)
  have c := cap_size δ a h
  have g (i) := (row_size h hx i).minus (Sized.input (h.linear i))
  exact (Checked.all (dim I) fun i => compare _ z (p i)).conj
    ((Checked.all (dim I) fun i => compare _ (p i) (c i)).conj
      ((Checked.all (dim I) fun i => imply_size (compare _ (p i) (c i)) (compare _ z (g i))).conj
        (Checked.all (dim I) fun i => imply_size (compare _ z (p i)) (compare (n := rowOps (Fintype.card I) + 1 + 1) _ (g i) z))))

theorem score_size (h : D.InputSize b) (hx : ∀ i, Small b (x i)) :
    Sized b (scoreOps (Fintype.card I)) (score D δ a x) :=
  (((indicator_size δ.1 (h.fee (inl false))).plus (indicator_size δ.2 (h.fee (inl true)))).plus
    (Sized.sum le_rfl fun i => indicator_size (a i) (h.fee (inr i)))).plus
    (Sized.sum (dim I) fun i => (Sized.input (hx i)).times
      ((row_size h hx i).minus ((two_size b).times (Sized.input (h.linear i)))))

theorem ceiling_size (h : D.InputSize b) :
    Sized b (ceilingOps (Fintype.card I)) (ceiling D) :=
  (((Sized.sum (dim I) fun i => Sized.sum (dim I) fun j =>
    ((absolute_size (h.matrix i j)).times (Sized.input (h.width i))).times
      (Sized.input (h.width j))).plus
    (Sized.sum (dim I) fun i => ((two_size b).times (absolute_size (h.linear i))).times
      (Sized.input (h.width i)))).plus (Sized.sum (dim I) fun i => absolute_size (h.fee i))).plus
    (Sized.input (Small.one b))

end QP


theorem nat_small {i : ℕ} (h : i ≤ b) : Small b (i : ℚ) := by
  refine ⟨i,1,one_ne_zero,?_,?_,by simp⟩
  · rw [abs_of_nonneg (Int.natCast_nonneg i)]
    exact_mod_cast h.trans (Nat.lt_two_pow_self (n := b)).le
  rw [abs_one]
  exact one_le_pow₀ (by decide)

section Orders

variable [Fintype I]

/-- A pairwise rank test on a supplied array. -/
def permutation (r : I → Fin (Fintype.card I)) :=
  every fun i => every fun j =>
    guard (i ≠ j) (binary (fun x y => decide (x ≠ y)) (read (r i).val) (read (r j).val))

theorem permutation_result (r : I → Fin (Fintype.card I)) :
    (permutation r).result = true ↔ Function.Bijective r := by
  rw [Fintype.bijective_iff_injective_and_card]
  simp only [permutation,every_result,guard_result,binary,read_val,decide_eq_true_iff,
    ne_eq,Nat.cast_inj,Fin.val_inj,Fintype.card_fin,and_true]
  exact ⟨fun h i j e => by_contra fun ne => h i j ne e,fun h _ _ ne e => ne (h e)⟩

def permOps (m : ℕ) := allOps m (allOps m 4)

theorem permutation_size (hd : Fintype.card I ≤ b) (r : I → Fin (Fintype.card I)) :
    Checked b (permOps (Fintype.card I)) (permutation r) :=
  Checked.all le_rfl fun i => Checked.all le_rfl fun j =>
    Checked.gated _ (compare _ (Sized.input (nat_small ((r i).isLt.le.trans hd)))
      (Sized.input (nat_small ((r j).isLt.le.trans hd))))

end Orders

section Mixtures

variable [Fintype I] (D : Data I) (δ : Bool × Bool) (M : Data.Mixture I)

def evaluate (q : Data.Query M.orders) := score D δ (Data.pattern q) (M.point q)

def lower :=
  add (evaluate D δ M none)
    (total fun i => negative (total fun σ : M.orders =>
      mul (read (M.weight σ))
        (sub (evaluate D δ M (some (σ,σ.val i))) (evaluate D δ M (Data.prior σ (σ.val i))))))

/-- Explicit permutation, normalization and box tests. -/
def inspect :=
  both (every fun σ : M.orders => permutation σ.val)
    (both (every fun σ => le (read 0) (read (M.weight σ)))
      (both (eq (total fun σ => read (M.weight σ)) (read 1))
        (every fun q => optimal D δ (Data.pattern q) (M.point q))))

def few := M.orders.card ≤ Fintype.card I + 1

@[simp] theorem lower_result : (lower D δ M).result = M.lowerBound D δ := by
  simp only [lower,Data.Mixture.lowerBound,Data.Mixture.difference,Data.Mixture.evaluate,
    negative,evaluate,total_result,score_result,add_val,read_val,binary,mul_val,sub_val]

theorem inspect_result (hf : few M) : (inspect D δ M).result = true ↔ M.Valid D δ := by
  have bij (σ : M.orders) : Function.Bijective σ.val := σ.val.bijective
  simp only [inspect,both_result,every_result,permutation_result,bij,le_result,eq_result,
    read_val,total_result,optimal_result,Data.Mixture.Valid,show M.orders.card ≤ _ from hf,
    implies_true,true_and]

def queryCount (m : ℕ) := (m+1)*m+1

def lowerOps (m : ℕ) :=
  let e := scoreOps m
  let weighted := sumOps (m+1) (1+(e+e+1)+1)
  e + sumOps m (1+weighted+1) + 1

def inspectOps (m : ℕ) :=
  allOps (m+1) (permOps m) + (allOps (m+1) 3 +
    (sumOps (m+1) 1 + 1 + 1 + allOps (queryCount m) (optimalOps m) + 1) + 1) + 1

structure MixtureSize (M : Data.Mixture I) (b : ℕ) : Prop where
  points : ∀ q i, Small b (M.point q i)
  weights : ∀ σ, Small b (M.weight σ)

variable {D M}

theorem order_count (hf : few M) : Fintype.card M.orders ≤ Fintype.card I + 1 := by
  simpa only [Fintype.card_coe] using (show M.orders.card ≤ _ from hf)

theorem query_count (hf : few M) :
    Fintype.card (Data.Query M.orders) ≤ queryCount (Fintype.card I) := by
  unfold Data.Query
  rw [Fintype.card_option,Fintype.card_prod,Fintype.card_fin]
  exact Nat.add_le_add_right (Nat.mul_le_mul_right _ (order_count hf)) _

theorem inspect_size (hd : Fintype.card I ≤ b) (h : D.InputSize b) (hm : MixtureSize M b)
    (hf : few M) : Checked b (inspectOps (Fintype.card I)) (inspect D δ M) := by
  have hw (σ) := Sized.input (hm.weights σ)
  have d := order_count hf
  exact (Checked.all d fun σ => permutation_size hd σ.val).conj
    ((Checked.all d fun σ => compare _ (Sized.input (Small.zero b)) (hw σ)).conj
      ((compare _ (Sized.sum d hw) (Sized.input (Small.one b))).conj
        (Checked.all (query_count hf) fun q => optimal_size δ _ h (hm.points q))))

theorem lower_size (h : D.InputSize b) (hm : MixtureSize M b) (hf : few M) :
    Sized b (lowerOps (Fintype.card I)) (lower D δ M) := by
  have he (q) : Sized b (scoreOps (Fintype.card I)) (evaluate D δ M q) :=
    score_size δ _ h (hm.points q)
  exact (he none).plus (Sized.sum le_rfl fun i => negative_size (Sized.sum (order_count hf)
    fun σ => (Sized.input (hm.weights σ)).times
      ((he (some (σ,σ.val i))).minus (he (Data.prior σ (σ.val i))))))

end Mixtures

end Minlp.TwoHub.Work
