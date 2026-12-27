module

public import Minlp.StageInterpolationWork

@[expose] public section

/-!
# Rational stage data, sign checks and scalar cutoff bounds

A run carries its exact rational result and the arithmetic operations that
produce it. Each occurrence pays for evaluating its inputs, even if the
same value was used before. The common scales below bound both the
operation count and every operand width by polynomials in the dimensions
and the input widths. This gives a polynomial schoolbook bit charge.
-/

noncomputable section
namespace Minlp.StageBounds.Work
open Matrix Finset RationalElimination BorderedZ
open AllocationWork (Budget Sized Checked read add sub mul div le total every guard)

variable {n m d L H k : ℕ} {x y : Run ℚ}

def bigger (x y : Run ℚ) := AllocationWork.binary max x y

@[simp] theorem bigger_result (x y : Run ℚ) : (bigger x y).result = max x.result y.result := rfl

theorem bigger_cost (hx : Cost L x) (hy : Cost H y) : Cost (L+H+1) (bigger x y) := by
  refine ⟨?_,Sized.pair max hx hy⟩
  rw [bigger_result]
  rcases le_total x.result y.result with h | h
  · rw [max_eq_right h]
    exact (atCost hy).1.mono (by omega)
  · rw [max_eq_left h]
    exact (atCost hx).1.mono (by omega)

def opposite (x : Run ℚ) := sub (read 0) x

@[simp] theorem opposite_result (x : Run ℚ) : (opposite x).result = -x.result := by
  simp [opposite]

theorem opposite_cost (h : Cost L x) : Cost (1+L+1) (opposite x) :=
  (constant (Small.zero _)).minus h

def absolute (x : Run ℚ) := bigger x (opposite x)

@[simp] theorem absolute_result (x : Run ℚ) : (absolute x).result = |x.result| := by
  simp [absolute,abs_eq_max_neg]

theorem absolute_cost (h : Cost L x) : Cost (2*L+3) (absolute x) :=
  (bigger_cost h (opposite_cost h)).mono (by omega)

/-- With a nonempty index type the first entry can serve as a seed. -/
def maximumList [NeZero n] (f : Fin n → Run ℚ) : List (Fin n) → Run ℚ
  | [] => f 0
  | i :: is => bigger (f i) (maximumList f is)

def maximum [NeZero n] (f : Fin n → Run ℚ) := maximumList f univ.toList

theorem maximum_iff [NeZero n] (f : Fin n → Run ℚ) (u : ℚ) :
    (maximum f).result ≤ u ↔ ∀ i, (f i).result ≤ u := by
  have aux (is : List (Fin n)) :
      (maximumList f is).result ≤ u ↔ (f 0).result ≤ u ∧ ∀ i ∈ is, (f i).result ≤ u := by
    induction is with
    | nil => simp [maximumList]
    | cons i is ih =>
      simp only [maximumList,bigger_result,max_le_iff,ih,List.forall_mem_cons]
      tauto
  simp only [maximum,aux,mem_toList,mem_univ,true_implies]
  exact ⟨And.right,fun h => ⟨h 0,h⟩⟩

@[simp] theorem maximum_result [NeZero n] (f : Fin n → Run ℚ) :
    (maximum f).result = univ.sup' univ_nonempty (fun i => (f i).result) := by
  apply le_antisymm
  · exact (maximum_iff _ _).mpr fun i => Finset.le_sup' (fun i => (f i).result) (mem_univ i)
  · exact Finset.sup'_le _ _ (fun i _ => (maximum_iff _ _).mp le_rfl i)

def maxScale (d L : ℕ) := d*(L+1)+L

theorem maximum_cost [NeZero n] {f : Fin n → Run ℚ}
    (hd : n ≤ d) (h : ∀ i, Cost L (f i)) : Cost (maxScale d L) (maximum f) := by
  have aux (is : List (Fin n)) : Cost (maxScale is.length L) (maximumList f is) := by
    induction is with
    | nil => simpa [maximumList,maxScale] using h 0
    | cons i is ih =>
      rw [maximumList]
      exact (bigger_cost (h i) ih).mono (by
        unfold maxScale
        rw [List.length_cons,Nat.succ_mul]
        omega)
  exact (aux univ.toList).mono (by
    unfold maxScale
    rw [length_toList,card_univ,Fintype.card_fin]
    gcongr)

def minimum [NeZero n] (f : Fin n → Run ℚ) := opposite (maximum (fun i => opposite (f i)))

@[simp] theorem minimum_result [NeZero n] (f : Fin n → Run ℚ) :
    (minimum f).result = univ.inf' univ_nonempty (fun i => (f i).result) := by
  have h (u : ℚ) : u ≤ (minimum f).result ↔ ∀ i, u ≤ (f i).result := by
    simp only [minimum,opposite_result,le_neg,maximum_iff,neg_le_neg_iff]
  apply le_antisymm
  · exact Finset.le_inf' _ _ fun i _ => (h _).mp le_rfl i
  · exact (h _).mpr fun i => Finset.inf'_le _ (mem_univ i)

def minScale (d L : ℕ) := 1+maxScale d (1+L+1)+1

theorem minimum_cost [NeZero n] {f : Fin n → Run ℚ}
    (hd : n ≤ d) (h : ∀ i, Cost L (f i)) : Cost (minScale d L) (minimum f) :=
  opposite_cost (maximum_cost hd fun i => opposite_cost (h i))

def sumScale (d L : ℕ) := d*(L+1)+1

theorem total_cost {f : Fin n → Run ℚ} (hd : n ≤ d)
    (h : ∀ i, Cost L (f i)) : Cost (sumScale d L) (total f) :=
  Sized.sum (by simpa using hd) h

def normRow (w : Fin n → Run ℚ) := total fun j => absolute (w j)

def normGrid [NeZero n] (A : Grid n) := maximum fun i => normRow (A i)

@[simp] theorem normRow_result (w : Fin n → Run ℚ) :
    (normRow w).result = ∑ j, |(w j).result| := by simp [normRow]

@[simp] theorem normGrid_result [NeZero n] (A : Grid n) :
    (normGrid A).result = qNorm (values A) := by simp [normGrid,qNorm,values]

def rowScale (d L : ℕ) := sumScale d (2*L+3)
def normScale (d L : ℕ) := maxScale d (rowScale d L)

theorem normRow_cost {w : Fin n → Run ℚ} (hd : n ≤ d)
    (h : ∀ j, Cost L (w j)) : Cost (rowScale d L) (normRow w) :=
  total_cost hd fun j => absolute_cost (h j)

theorem normGrid_cost [NeZero n] {A : Grid n} (hd : n ≤ d)
    (h : ∀ i j, Cost L (A i j)) : Cost (normScale d L) (normGrid A) :=
  maximum_cost hd fun i => normRow_cost hd (h i)

/-- Work bounds are uniform over intervals of different sizes. -/
theorem solveScale_mono (h : n ≤ d) (k : L ≤ H) : solveScale n L ≤ solveScale d H := by
  have hop := operation_mono h
  have hw := detWidth_mono h k
  unfold solveScale
  gcongr

theorem coefficientScale_mono (h : n ≤ d) (k : L ≤ H) :
    coefficientScale n L ≤ coefficientScale d H := by
  apply solveScale_mono (Nat.succ_le_succ h)
  have hs : n+L+4 ≤ d+H+4 := by omega
  have hop := operation_mono h
  have hw := detWidth_mono h hs
  unfold minorScale detOps
  gcongr

def loadGrid (A : QMat n) : Grid n := fun i j => read (A i j)

@[simp] theorem load_values (A : QMat n) : values (loadGrid A) = A := rfl

def inverse (A : Grid n) : Grid n :=
  fun i j => solveAt A (fun k => read ((Pi.single j 1 : Fin n → ℚ) k)) i

theorem inverse_result (A : Grid n) (ha : (values A).det ≠ 0) :
    values (inverse A) = (values A)⁻¹ := by
  ext i j
  change solve (values A) (Pi.single j 1) i = (values A)⁻¹ i j
  rw [solve_eq_inv _ _ ha,mulVec_single_one]
  rfl

def inverseScale (d L : ℕ) := solveScale d (L+1)

theorem inverse_cost {A : Grid n} (hd : n ≤ d) (ha : ∀ i j, Cost L (A i j)) (i j : Fin n) :
    Cost (inverseScale d L) (inverse A i j) :=
  (solve_cost (fun u v => (ha u v).mono (Nat.le_succ _))
    (fun k => (constant (small_unit 0 j k)).mono (Nat.succ_pos L)) i).mono
      (solveScale_mono hd le_rfl)

def rowTimes (w : Fin n → Run ℚ) (A : Grid n) (j : Fin n) :=
  total fun k => mul (w k) (A k j)

def times (A B : Grid n) : Grid n := fun i => rowTimes (A i) B

@[simp] theorem rowTimes_result (w : Fin n → Run ℚ) (A : Grid n) (j : Fin n) :
    (rowTimes w A j).result = ((fun i => (w i).result) ᵥ* values A) j := by
  simp only [rowTimes,AllocationWork.total_result,AllocationWork.mul_val]
  rfl

@[simp] theorem times_result (A B : Grid n) : values (times A B) = values A * values B := by
  ext i j
  exact rowTimes_result (A i) B j

def timesScale (d L H : ℕ) := sumScale d (L+H+1)

theorem rowTimes_cost {w : Fin n → Run ℚ} {A : Grid n} (hd : n ≤ d)
    (hw : ∀ i, Cost L (w i)) (ha : ∀ i j, Cost H (A i j)) (j : Fin n) :
    Cost (timesScale d L H) (rowTimes w A j) :=
  total_cost hd fun k => (hw k).times (ha k j)

theorem times_cost {A B : Grid n} (hd : n ≤ d)
    (ha : ∀ i j, Cost L (A i j)) (hb : ∀ i j, Cost H (B i j)) (i j : Fin n) :
    Cost (timesScale d L H) (times A B i j) := rowTimes_cost hd (ha i) hb j

/-- The constant term is one. Test all other coefficients. -/
def signCheck (A : Grid n) :=
  every fun k : Fin (n+1) => guard (0 < k.val) (le (read 0) (coefficient A none k))

theorem signCheck_result (A : Grid n) :
    (signCheck A).result = true ↔
    ∀ k ∈ range (n+1), 0 < k → 0 ≤ (detSamples (values A)).coeff k := by
  simp only [signCheck,AllocationWork.every_result,AllocationWork.guard_result,
    AllocationWork.le_result,determinant_coefficient,AllocationWork.read_val,mem_range]
  exact ⟨fun h k hk => h ⟨k,hk⟩,fun h i => h i.val i.isLt⟩

def checkScale (d L : ℕ) := (d+1+1)*(1+coefficientScale d L+1+1+1)

theorem signCheck_cost {A : Grid n} (hd : n ≤ d) (ha : ∀ i j, Cost L (A i j)) :
    Checked 0 (checkScale d L) (signCheck A) := by
  apply Checked.all (show Fintype.card (Fin (n+1)) ≤ d+1 by simpa using hd)
  intro k
  apply Checked.gated
  exact Sized.pair (fun a b => decide (a ≤ b)) (constant (Small.zero _))
    ((coefficient_cost ha none k).mono (coefficientScale_mono hd le_rfl))

def adjugateGrid (A : Grid n) (k : Fin n) : Grid n :=
  fun i j => coefficient A (some (i,j)) k.castSucc

def interval [NeZero n] (A : Grid n) (K μ : Run ℚ) :=
  div (total fun k : Fin n => mul (normGrid (adjugateGrid A k)) (power K k.val)) μ

theorem interval_result [NeZero n] (A : Grid n) (K μ : Run ℚ) :
    (interval A K μ).result = intervalBound (values A) K.result μ.result := by
  simp only [interval,AllocationWork.div_val,AllocationWork.total_result,AllocationWork.mul_val,
    normGrid_result,power_result,intervalBound,← Fin.sum_univ_eq_sum_range]
  congr 1
  apply Finset.sum_congr rfl
  intro k _
  congr 2
  ext i j
  exact cofactor_coefficient A i j k.castSucc

def intervalScale (d L H k : ℕ) :=
  sumScale d (normScale d (coefficientScale d L) + (d*(H+1)+1) + 1) + k + 1

theorem interval_cost [NeZero n] {A : Grid n} (hd : n ≤ d) (ha : ∀ i j, Cost L (A i j))
    {K μ : Run ℚ} (hK : Cost H K) (hμ : Cost k μ) :
    Cost (intervalScale d L H k) (interval A K μ) := by
  have hc (r : Fin n) (i j : Fin n) :
      Cost (coefficientScale d L) (adjugateGrid A r i j) :=
    (coefficient_cost ha (some (i,j)) r.castSucc).mono (coefficientScale_mono hd le_rfl)
  exact (total_cost hd fun r => (normGrid_cost hd (hc r)).times
    (power_cost hK (r.isLt.le.trans hd))).divide hμ

/-- With μ = 1, the computed sign test and interval bound suffice
for the real operator inequality in the cutoff-box theorem. -/
theorem checked_resolvent [NeZero n] (A : Grid n) {K : Run ℚ} (hK : 0 ≤ K.result)
    (ok : (signCheck A).result = true) :
    Resolvent ((values A).map (algebraMap ℚ ℝ)) K.result
      (interval A K (read 1)).result := by
  rw [interval_result,AllocationWork.read_val]
  exact sign_test _ hK ((signCheck_result A).mp ok)

/-- S_n(x), with every power evaluated from its base. -/
def geometric (x : Run ℚ) (n : ℕ) := total fun k : Fin n => power x k.val

theorem geometric_result (x : Run ℚ) (n : ℕ) :
    (geometric x n).result = ∑ i ∈ range n, x.result^i := by
  simp only [geometric,AllocationWork.total_result,power_result,← Fin.sum_univ_eq_sum_range]

def geometricScale (d L : ℕ) := sumScale d (d*(L+1)+1)

theorem geometric_cost (hd : n ≤ d) (hx : Cost L x) :
    Cost (geometricScale d L) (geometric x n) :=
  total_cost hd fun i => power_cost hx (i.isLt.le.trans hd)

def envelope (W B K G : Run ℚ) (n : ℕ) :=
  mul (mul (mul W B) G) (geometric (add (read 1) (mul (mul W B) K)) n)

theorem envelope_result (W B K G : Run ℚ) (n : ℕ) :
    ((envelope W B K G n).result : ℝ) =
    Mesh.envelope W.result B.result K.result G.result n := by
  simp [envelope,Mesh.envelope,geometric_result]

def envelopeScale (d L : ℕ) := 3*L+2 + geometricScale d (3*L+4) + 1

theorem envelope_cost (hd : n ≤ d) {W B K G : Run ℚ}
    (hw : Cost L W) (hb : Cost L B) (hk : Cost L K) (hg : Cost L G) :
    Cost (envelopeScale d L) (envelope W B K G n) := by
  have h := hw.times hb
  have hr := ((constant (Small.one _)).plus (h.times hk)).mono
    (by omega : 1+(L+L+1+L+1)+1 ≤ 3*L+4)
  exact ((h.times hg).mono (by omega : L+L+1+L+1 ≤ 3*L+2)).times (geometric_cost hd hr)

def rate (W Γ G T δ : Run ℚ) (q : ℕ) :=
  let g := add Γ Γ
  let v := mul T g
  let h := add (mul (add (read 1) v) (envelope W g (read 1) G q)) (mul v G)
  bigger g (div h δ)

theorem rate_result (W Γ G T δ : Run ℚ) (q : ℕ) :
    ((rate W Γ G T δ q).result : ℝ) =
    Mesh.rateCap W.result Γ.result G.result T.result δ.result q := by
  simp [rate,Mesh.rateCap,envelope_result,two_mul]

def rateScale (d L : ℕ) := 12*L+16+envelopeScale d (2*L+1)

theorem rate_cost (hd : n ≤ d) {W Γ G T δ : Run ℚ}
    (hw : Cost L W) (hΓ : Cost L Γ) (hg : Cost L G) (ht : Cost L T) (hδ : Cost L δ) :
    Cost (rateScale d L) (rate W Γ G T δ n) := by
  have h := (hΓ.plus hΓ).mono (by omega : L+L+1 ≤ 2*L+1)
  have hv := ht.times h
  have h1 := constant (Small.one 0)
  have he := envelope_cost hd (hw.mono (by omega : L ≤ 2*L+1)) h
    (h1.mono (by omega)) (hg.mono (by omega))
  have hh := ((h1.plus hv).times he).plus (hv.times hg)
  exact (bigger_cost h (hh.divide hδ)).mono (by unfold rateScale; omega)

def uniform (W B K G A : Run ℚ) (n : ℕ) :=
  mul B (add (envelope W B K G n) (mul A G))

theorem uniform_result (W B K G A : Run ℚ) (n : ℕ) :
    ((uniform W B K G A n).result : ℝ) =
    Mesh.uniformStage W.result B.result K.result G.result A.result n := by
  simp [uniform,Mesh.uniformStage,envelope_result]

def uniformScale (d L : ℕ) := envelopeScale d L + 3*L+3

theorem uniform_cost (hd : n ≤ d) {W B K G A : Run ℚ}
    (hw : Cost L W) (hb : Cost L B) (hk : Cost L K) (hg : Cost L G) (ha : Cost L A) :
    Cost (uniformScale d L) (uniform W B K G A n) :=
  (hb.times ((envelope_cost hd hw hb hk hg).plus (ha.times hg))).mono
    (by unfold uniformScale; omega)

end Minlp.StageBounds.Work
