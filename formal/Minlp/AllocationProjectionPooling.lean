module

public import Minlp.EqualityDefect
public import Minlp.TwoHubWorkTests

@[expose] public section

/-!
# Sparse pooling and the rational matrix test

A customer contributes a weighted outer product to the Gram matrix.
The sparse loop visits just the ordered pairs of its supplied support.
A dense check forms the residual against a proposed diagonal, checks
its signs and uses rational elimination, including singular matrices.

The arithmetic trace charges reads, arithmetic, tests and copies as in
AllocationWorkModel. Writable tables are indexed by coordinates. Missing
entries in the initial sparse table have value zero. A dense residual
entry is read and formed once before elimination.
-/

noncomputable section
namespace Minlp.AllocationProjection.Pooling
open Finset Matrix RationalElimination AllocationWork TwoHub.Work

variable {I J : Type*} [DecidableEq I]

abbrev Table (I : Type*) := I → I → ℚ

/-- Accumulate one contribution in a single indexed cell. -/
def scatter (w : ℚ) (a : I → ℚ) (T : Table I) : List (I × I) → Run (Table I)
  | [] => ⟨T,[]⟩
  | (i,k)::xs =>
    let t := scatter w a T xs
    let y := add (read (t.result i k)) (mul (read w) (mul (read (a i)) (read (a k))))
    ⟨fun u v => if (u,v) = (i,k) then y.result else t.result u v, 0 :: y.trace ++ t.trace⟩

private theorem scatter_time (w : ℚ) (a : I → ℚ) (T : Table I) (xs : List (I × I)) :
    (scatter w a T xs).trace.length = 8*xs.length := by
  induction xs with
  | nil => simp [scatter]
  | cons ik xs ih =>
    obtain ⟨i,k⟩ := ik
    simp [scatter,AllocationWork.add,AllocationWork.mul,binary,AllocationWork.read,ih]
    omega

private theorem scatter_spec (w : ℚ) (a : I → ℚ) (T : Table I)
    (xs : List (I × I)) (hx : xs.Nodup) (i k : I) :
    (scatter w a T xs).result i k =
      T i k + if (i,k) ∈ xs then w*(a i*a k) else 0 := by
  induction xs with
  | nil => simp [scatter]
  | cons uv xs ih =>
    obtain ⟨u,v⟩ := uv
    obtain ⟨ne,nd⟩ := List.nodup_cons.mp hx
    by_cases eq : (i,k) = (u,v)
    · obtain ⟨rfl,rfl⟩ := Prod.mk.inj eq
      simp [scatter,AllocationWork.add,AllocationWork.mul,binary,AllocationWork.read,ih nd,ne]
    · simp only [scatter,ite_false,ih nd,List.mem_cons,eq,false_or]

variable (w : J → ℚ) (a : J → I → ℚ) (s : J → Finset I)

/-- Process a list of customers. One record read per customer suffices
to retrieve its weight and the pointers to its coefficient and index tables. -/
def assemble : List J → Run (Table I)
  | [] => ⟨0,[]⟩
  | j::js =>
    let t := assemble js
    let y := scatter (w j) (a j) t.result (s j ×ˢ s j).toList
    ⟨y.result,0::y.trace ++ t.trace⟩

private theorem assemble_time (js : List J) :
    (assemble w a s js).trace.length = (js.map (fun j => 8*(s j).card^2+1)).sum := by
  induction js with
  | nil => simp [assemble]
  | cons j js ih =>
    simp only [assemble,List.length_append,List.length_cons,scatter_time,length_toList,
      card_product,List.map_cons,List.sum_cons,ih,sq]

private theorem assemble_spec (support : ∀ j i, i ∉ s j → a j i = 0)
    (js : List J) (i k : I) :
    (assemble w a s js).result i k =
      (js.map (fun j => w j*(a j i*a j k))).sum := by
  induction js with
  | nil => simp [assemble]
  | cons j js ih =>
    simp only [assemble,List.map_cons,List.sum_cons,scatter_spec _ _ _ _ (nodup_toList _),
      mem_toList,mem_product,ih]
    by_cases hi : i ∈ s j
    · by_cases hk : k ∈ s j
      · simp [hi,hk,add_comm]
      · simp [hk,support j k hk]
    · simp [hi,support j i hi]

variable [Fintype J]

def pool := assemble w a s univ.toList

theorem pool_time :
    (pool w a s).trace.length = ∑ j, (8*(s j).card^2+1) := by
  rw [pool,assemble_time,sum_map_toList]

theorem pool_entry (support : ∀ j i, i ∉ s j → a j i = 0) (i k : I) :
    (pool w a s).result i k = ∑ j, w j*(a j i*a j k) := by
  rw [pool,assemble_spec _ _ _ support,sum_map_toList]

/-- This is the same real Gram matrix used in both remainder proofs. -/
theorem pool_gram (support : ∀ j i, i ∉ s j → a j i = 0) :
    Matrix.of (fun i k => ((pool w a s).result i k : ℝ)) =
      EqualityDefect.gram (fun j => (w j : ℝ)) (fun j i => (a j i : ℝ)) := by
  ext i k
  simp [pool_entry _ _ _ support,EqualityDefect.gram,Matrix.sum_apply,vecMulVec,
    Rat.cast_sum]

variable [Fintype I]

omit [DecidableEq I] in
private theorem every_length {f : I → Run Bool} (n : ℕ)
    (h : ∀ i, (f i).trace.length = n) :
    (every f).trace.length = Fintype.card I * (n+1) :=
  visits_length fun i => congrArg Nat.succ (h i)

omit [DecidableEq I] in
theorem elimination_time (Q : Table I) (ks : List I) :
    (pivots Q ks).trace.length =
      ks.length * (9*(Fintype.card I)^2 + 4) + Fintype.card I * (4*Fintype.card I + 1) := by
  induction ks generalizing Q with
  | nil =>
    rw [pivots,every_length (Fintype.card I * (3+1))
      (fun _ => every_length 3 (fun _ => rfl))]
    simp [mul_comm]
  | cons k ks ih =>
    have entries : (visits (fun ij : I × I => (pivotEntry Q k ij.1 ij.2).trace)).length =
        Fintype.card (I × I) * 9 := visits_length (fun _ => rfl)
    simp only [pivots,both,Run.prepend,List.length_cons,List.length_append,entries,ih,
      Fintype.card_prod]
    simp [AllocationWork.le,AllocationWork.read,binary]
    ring

/-- Form a dense residual from the sparse table, with a sign check on
every proposed diagonal entry. -/
def residual (T : Table I) (d : I → ℚ) (i k : I) :=
  sub (read (T i k)) (read (if i = k then d i else 0))

def certify (d : I → ℚ) : Run Bool :=
  let g := pool w a s
  let r := residual g.result d
  let init := visits fun ik : I × I => 0 :: (r ik.1 ik.2).trace
  let signs := every fun i => AllocationWork.le (read 0) (read (d i))
  let ok := pivots (fun i k => (r i k).result) univ.toList
  (both signs ok).prepend (g.trace ++ init)

theorem certificate_time (d : I → ℚ) :
    (certify w a s d).trace.length =
      (∑ j, (8*(s j).card^2+1)) +
        9*(Fintype.card I)^3 + 8*(Fintype.card I)^2 + 9*Fintype.card I + 1 := by
  have init : (visits (fun ik : I × I =>
      0 :: (residual (pool w a s).result d ik.1 ik.2).trace)).length =
      Fintype.card (I × I)*4 := visits_length (fun _ => rfl)
  simp only [certify,Run.prepend,both,List.length_append,pool_time,init,List.length_cons,
    elimination_time,length_toList,card_univ,Fintype.card_prod]
  rw [every_length 3 (fun _ => rfl)]
  ring

theorem certificate_iff (d : I → ℚ) (support : ∀ j i, i ∉ s j → a j i = 0) :
    (certify w a s d).result = true ↔
      (∀ i, 0 ≤ d i) ∧
      (EqualityDefect.gram (fun j => (w j : ℝ)) (fun j i => (a j i : ℝ)) -
        diagonal (fun i => (d i : ℝ))).PosSemidef := by
  let Q := fun i k => (residual (pool w a s).result d i k).result
  have eq (i k : I) : Q i k = (∑ j, w j*(a j i*a j k)) - (if i = k then d i else 0) := by
    simp [Q,residual,AllocationWork.sub,binary,AllocationWork.read,pool_entry _ _ _ support]
  have symm (i k : I) : Q i k = Q k i := by
    rw [eq,eq]
    by_cases h : i = k
    · rw [h]
    · simp only [ite_eq_right h,ite_eq_right (Ne.symm h),sub_zero]
      exact sum_congr rfl fun j _ => by rw [mul_comm (a j i)]
  have matrix : (EqualityDefect.gram (fun j => (w j : ℝ)) (fun j i => (a j i : ℝ)) -
      diagonal (fun i => (d i : ℝ))) = Matrix.of (fun i k => (Q i k : ℝ)) := by
    rw [← pool_gram w a s support]
    ext i k
    by_cases h : i = k <;> simp [h,Q,residual,AllocationWork.sub,binary,AllocationWork.read]
  simp only [certify,Run.prepend,both_result,every_result,le_result,AllocationWork.read,pivots_result,matrix]
  rw [BoxRational.PSDWitness.check_iff Q symm _ (by simp)]
  refine and_congr_right fun _ => ⟨fun h => ?_, fun h x => ?_⟩
  · apply PosSemidef.of_dotProduct_mulVec_nonneg
    · ext i k
      simp [symm k i]
    · intro x
      simpa [dotProduct,mulVec] using h x
  · simpa [dotProduct,mulVec] using h.dotProduct_mulVec_nonneg x

end Minlp.AllocationProjection.Pooling
