module

public import Minlp.TwoHubWorkCheck

@[expose] public section

/-!
# Structural tests and independent verification for two hubs

The matrix pivots record the work on successive dense residuals.
Every entry in a residual has the uniform size proved in small_residual.
The sign and reachability tests are run even if a width test succeeds.
The same computations assemble the rational LP and verify its multipliers.
-/

noncomputable section
namespace Minlp.TwoHub.Work

open Sum Finset GreedySubmod RationalElimination BorderedZ AllocationWork
open BoxRational.PSDWitness
open scoped Classical

variable {I J : Type*} {n m b k : ℕ}

theorem checked_work {x : Run Bool} (h : Checked b n x) :
    bitWork x.trace ≤ cost b n := Budget.bits h

theorem sized_work {x : Run ℚ} (h : Sized b n x) :
    bitWork x.trace ≤ cost b n := h.paid.bits

theorem visits_work [Fintype I] {f : I → List ℕ} (d : Fintype.card I ≤ n)
    (h : ∀ i, bitWork (f i) ≤ k) : bitWork (visits f) ≤ n*k :=
  (bitWork_visits_le h).trans (Nat.mul_le_mul_right _ d)

theorem copy_work {x : ℚ} (h : Small b x) : bitWork [width x] ≤ unitCost b := by
  simpa [bitWork] using unitCost_mono (width_le h)

/-- Padded counter or index operations in a fixed enumeration. -/
def ticks (n k : ℕ) := List.replicate n k

theorem ticks_work (n k : ℕ) : bitWork (ticks n k) = n * unitCost k := by
  simp [bitWork,ticks]

/-- Length is tested by counting up to the first forbidden index.
No later part of an overlong witness needs examination. -/
def sizedList (count limit : ℕ) (z : Run Bool) : Run Bool :=
  let header := ticks (limit+2) (limit+2)
  if min count (limit+1) ≤ limit then z.prepend header else ⟨false,header⟩

@[simp] theorem sizedList_result (count limit : ℕ) (z : Run Bool) :
    (sizedList count limit z).result = true ↔ count ≤ limit ∧ z.result = true := by
  by_cases h : count ≤ limit <;> simp [sizedList,min_le_iff,Run.prepend,h]

def headerWork (n : ℕ) := (n+2) * unitCost (n+2)

theorem sizedList_work {z : Run Bool} (h : n ≤ m → bitWork z.trace ≤ k) :
    bitWork (sizedList n m z).trace ≤ headerWork m + k := by
  simp only [sizedList,min_le_iff,Nat.not_succ_le_self,or_false,headerWork]
  split
  · next hm =>
    simp only [Run.prepend,bitWork_append,ticks_work]
    exact Nat.add_le_add_left (h hm) _
  simpa only [ticks_work] using (Nat.le_add_right ((m+2)*unitCost (m+2)) k)

section Pivots

variable [Fintype I]

def pivotEntry (Q : I → I → ℚ) (k i j : I) :=
  sub (read (Q i j)) (mul (mul (div (read 1) (read (Q k k))) (read (Q k i))) (read (Q k j)))

omit [Fintype I] in
theorem pivotEntry_result (Q : I → I → ℚ) (k i j : I) :
    (pivotEntry Q k i j).result = step Q k i j := by simp [pivotEntry,step]

def pivots (Q : I → I → ℚ) : List I → Run Bool
  | [] => every fun i => every fun j => eq (read (Q i j)) (read 0)
  | k :: ks =>
    let next := fun i j => (pivotEntry Q k i j).result
    let entries := visits fun ij : I × I => (pivotEntry Q k ij.1 ij.2).trace
    let rest := (pivots next ks).prepend entries
    both (le (read 0) (read (Q k k))) rest

theorem pivots_result (Q : I → I → ℚ) (ks : List I) :
    (pivots Q ks).result = check Q ks := by
  induction ks generalizing Q with
  | nil => apply Bool.eq_iff_iff.mpr; simp [pivots,check]
  | cons k ks ih => simp [pivots,pivotEntry_result,check,both,Run.prepend,ih,le,binary]; rfl

def residualBits (n b : ℕ) := n*(b+solveBits n b+1)
def pivotStepWork (n r : ℕ) := unitCost 0 + (cost r 3 + n*n*cost r 9)
def pivotWork (n b : ℕ) :=
  let r := residualBits n b
  n * pivotStepWork n r + cost r (allOps n (allOps n 3))

private theorem pivots_aux {Q : I → I → ℚ} (h : ∀ i j, Small b (Q i j))
    (symm : ∀ i j, Q i j = Q j i) (ks done : List I) :
    let d := Fintype.card I
    let r := residualBits d b
    bitWork (pivots (done.foldl step Q) ks).trace ≤
      ks.length * pivotStepWork d r + cost r (allOps d (allOps d 3)) := by
  let d := Fintype.card I
  let r := residualBits d b
  induction ks generalizing done with
  | nil =>
    have z := Sized.input (Small.zero r)
    have a (i j) := Sized.input (small_residual h symm done i j)
    simp only [pivots,List.length_nil,zero_mul,zero_add]
    exact checked_work (Checked.all le_rfl fun i => Checked.all le_rfl fun j => compare _ (a i j) z)
  | cons k ks ih =>
    let R := done.foldl step Q
    have a (i j) : Sized r 1 (read (R i j)) := Sized.input (small_residual h symm done i j)
    have test : Checked r 3 (le (read 0) (read (R k k))) :=
      compare _ (Sized.input (Small.zero r)) (a _ _)
    have entry (i j) : Sized r 9 (pivotEntry R k i j) :=
      (a i j).minus ((((Sized.input (Small.one r)).divide (a k k)).times (a k i)).times (a k j))
    have all : bitWork (visits fun ij : I × I => (pivotEntry R k ij.1 ij.2).trace) ≤
        d*d*cost r 9 := visits_work (by rw [Fintype.card_prod]) fun ij => sized_work (entry _ _)
    have next := ih (done ++ [k])
    simp only [List.foldl_append,List.foldl_cons,List.foldl_nil] at next
    have consbit (x : List ℕ) : bitWork (0 :: x) = unitCost 0 + bitWork x := rfl
    simp only [pivots,pivotEntry_result,both,Run.prepend,consbit,bitWork_append,List.length_cons,
      Nat.succ_mul]
    exact (Nat.add_le_add_left
      (Nat.add_le_add (checked_work test) (Nat.add_le_add all next)) _).trans
        (by dsimp only [pivotStepWork,d,r]; omega)

def psdRun (Q : I → I → ℚ) (ks : List I) :=
  sizedList ks.length (Fintype.card I) (pivots Q ks)

theorem psd_result (Q : I → I → ℚ) (ks : List I) :
    (psdRun Q ks).result = true ↔ Valid Q ⟨ks⟩ := by
  simp [psdRun,Valid,pivots_result]

theorem psd_work {Q : I → I → ℚ} (h : ∀ i j, Small b (Q i j)) (symm : ∀ i j, Q i j = Q j i)
    (ks : List I) : bitWork (psdRun Q ks).trace ≤
      headerWork (Fintype.card I) + pivotWork (Fintype.card I) b := by
  apply sizedList_work
  intro hk
  exact (pivots_aux h symm ks []).trans (Nat.add_le_add_right (Nat.mul_le_mul_right _ hk) _)

theorem psd_decision {Q : I → I → ℚ} (symm : ∀ i j, Q i j = Q j i) :
    (psdRun Q univ.toList).result = true ↔ BoxRational.PSD Q := by
  rw [psd_result,Valid,check_iff Q symm _ (by simp)]
  simp

end Pivots


section Structure

variable [Fintype I] [DecidableEq I] (Q : (Bool ⊕ I) → (Bool ⊕ I) → ℚ) (u : (Bool ⊕ I) → ℚ)

def determinant :=
  let a := read (Q (inl false) (inl false))
  let b := read (Q (inl false) (inl true))
  let c := read (Q (inl true) (inl true))
  sub (mul a c) (mul b b)

omit [Fintype I] [DecidableEq I] in
theorem det_size (h : ∀ i j, Small b (Q i j)) : Sized b 7 (determinant Q) := by
  have a := Sized.input (h (inl false) (inl false))
  have r := Sized.input (h (inl false) (inl true))
  have c := Sized.input (h (inl true) (inl true))
  exact (a.times c).minus (r.times r)

/-- Form all predicates carried by the rational Data type. -/
def structural :=
  let pos := fun h g => lt (read 0) (read (Q (inl h) (inl g)))
  both (every fun i => every fun j => eq (read (Q i j)) (read (Q j i)))
    (both (every fun i => le (read 0) (read (u i)))
      (both (pos false false) (both (pos false true) (both (pos true true)
        (both (lt (read 0) (determinant Q))
          (both (every fun h => every fun i => le (read (Q (inl h) (inr i))) (read 0))
            (every fun i => every fun j =>
              guard (i ≠ j) (le (read (Q (inr i) (inr j))) (read 0)))))))))

theorem structural_result (v c : Bool ⊕ I → ℚ) :
    (structural Q u).result = true ↔
      ∃ D : Data I, D.Q = Q ∧ D.u = u ∧ D.b = v ∧ D.c = c := by
  simp only [structural,both_result,every_result,guard_result,eq_result,le_result,lt_result,
    determinant,sub_val,mul_val,read_val,← sq]
  constructor
  · rintro ⟨s,h,a,b,d,t,x,y⟩
    exact ⟨⟨Q,v,u,c,s,h,a,b,d,t,x,y⟩,rfl,rfl,rfl,rfl⟩
  rintro ⟨D,rfl,rfl,rfl,rfl⟩
  exact ⟨D.symm,D.nonneg,D.ha,D.hb,D.hc,D.det,D.cross,D.off⟩

def structuralOps (m : ℕ) :=
  let n := 2+m
  allOps n (allOps n 3) + allOps n 3 + allOps 2 (allOps m 3) + allOps m (allOps m 4) + 25

variable {Q u}

theorem structural_size (h : ∀ i j, Small b (Q i j)) (hu : ∀ i, Small b (u i)) :
    Checked b (structuralOps (Fintype.card I)) (structural Q u) := by
  have z := Sized.input (Small.zero b)
  have a (i j) := Sized.input (h i j)
  have p (i j) : Checked b 3 (lt (read 0) (read (Q (inl i) (inl j)))) := compare _ z (a _ _)
  have c : Fintype.card Bool ≤ 2 := by simp
  refine Checked.mono ((Checked.all (dim I) fun i => Checked.all (dim I) fun j =>
    compare _ (a i j) (a j i)).conj
    ((Checked.all (dim I) fun i => compare _ z (Sized.input (hu i))).conj
      ((p false false).conj ((p false true).conj ((p true true).conj
        ((compare _ z (det_size _ h)).conj
          ((Checked.all c fun g => Checked.all le_rfl fun i => compare _ (a (inl g) (inr i)) z).conj
            (Checked.all le_rfl fun i => Checked.all le_rfl fun j =>
              Checked.gated _ (compare _ (a (inr i) (inr j)) z))))))))) ?_
  norm_num [structuralOps,allOps]
  omega

end Structure

section Signs

variable (D : Data I)

def v (g : Bool) (i : I) := sub (read 0) (read (D.Q (inl g) (inr i)))

def numerator (g : Bool) (x y : Run ℚ) :=
  let a := read (D.Q (inl false) (inl false))
  let b := read (D.Q (inl false) (inl true))
  let c := read (D.Q (inl true) (inl true))
  if g then sub (mul a y) (mul b x) else sub (mul c x) (mul b y)

def schur (i j : I) :=
  let t := fun g => mul (v D g i) (numerator D g (v D false j) (v D true j))
  sub (mul (read (D.Q (inr i) (inr j))) (determinant D.Q)) (add (t false) (t true))

theorem schur_result (i j : I) : (schur D i j).result = D.schur i j := by
  simp [schur,v,numerator,determinant,Data.schur,sq]

variable {D}

theorem v_size (h : D.InputSize b) (g i) : Sized b 3 (v D g i) :=
  (Sized.input (Small.zero b)).minus (Sized.input (h.matrix _ _))

theorem numerator_size (h : D.InputSize b) (g) {x y : Run ℚ} (hx : Sized b 3 x)
    (hy : Sized b 3 y) : Sized b 11 (numerator D g x y) := by
  have a (i j) := Sized.input (h.matrix (inl i) (inl j))
  cases g
  · exact ((a true true).times hx).minus ((a false true).times hy)
  exact ((a false false).times hy).minus ((a false true).times hx)

theorem schur_size (h : D.InputSize b) (i j) : Sized b 41 (schur D i j) := by
  have t (g) := (v_size h g i).times (numerator_size h g (v_size h false j) (v_size h true j))
  exact ((Sized.input (h.matrix (inr i) (inr j))).times (det_size _ h.matrix)).minus
    ((t false).plus (t true))

variable [Fintype I] [DecidableEq I] (D)

def signs :=
  let pos := fun i => lt (read 0) (read (D.u (inr i)))
  every fun i => every fun j =>
    guard (i ≠ j) (implies (pos i) (implies (pos j) (le (schur D i j) (read 0))))

def easy :=
  either (eq (read (D.u (inl false))) (read 0))
    (either (eq (read (D.u (inl true))) (read 0)) (signs D))

theorem easy_result : (easy D).result = true ↔
    D.u (inl false) = 0 ∨ D.u (inl true) = 0 ∨ D.SignTest := by
  simp only [easy,either_result,eq_result,signs,every_result,guard_result,implies_result,
    lt_result,le_result,read_val,schur_result,Data.SignTest]

def easyOps (m : ℕ) := 3 + (3 + allOps m (allOps m 52) + 1) + 1

variable {D}

theorem easy_size (h : D.InputSize b) : Checked b (easyOps (Fintype.card I)) (easy D) := by
  have z := Sized.input (Small.zero b)
  have t (i) := Sized.input (h.width i)
  exact either_size (compare _ (t _) z) (either_size (compare _ (t _) z)
    (Checked.all le_rfl fun i => Checked.all le_rfl fun j => Checked.gated _
      (imply_size (compare _ z (t _)) (imply_size (compare _ z (t _))
        (compare _ (schur_size h i j) z)))))

end Signs

section Reach

abbrev Side (I : Type*) := (Bool ⊕ I) × Bool

variable [DecidableEq I] (D : Data I)

def inverse (g : Bool) (x y : Run ℚ) := div (numerator D g x y) (determinant D.Q)

def constant : Bool ⊕ I → Run ℚ
  | inl h => inverse D h (read (D.b (inl false))) (read (D.b (inl true)))
  | inr _ => read 0

def coeff : Bool ⊕ I → I → Run ℚ
  | inl h,i => inverse D h (v D false i) (v D true i)
  | inr j,i => indicator (decide (j = i)) 1

def mat (j : Side I) (i : I) :=
  if j.2 then sub (read 0) (coeff D j.1 i) else coeff D j.1 i

def rhs (j : Side I) :=
  if j.2 then sub (read (D.u j.1)) (constant D j.1) else constant D j.1

def margin (j : Side I) := read (Data.marginWeight j.1)

omit [DecidableEq I] in
theorem inverse_result (g) (x y) :
    (inverse D g x y).result = D.inverseRow g x.result y.result := by
  cases g <;> simp [inverse,numerator,determinant,Data.inverseRow,sq]

omit [DecidableEq I] in
theorem constant_result (j) : (constant D j).result = D.constTerm j := by
  cases j <;> simp [constant,inverse_result,Data.constTerm]

theorem coeff_result (j i) : (coeff D j i).result = D.coefficient j i := by
  cases j <;> simp [coeff,inverse_result,Data.coefficient,v,indicator]

theorem mat_result (j i) : (mat D j i).result = D.reachLP.A j i := by
  rcases j with ⟨j,_ | _⟩ <;> simp [mat,coeff_result,Data.reachLP]

theorem rhs_result (j) : (rhs D j).result = D.reachLP.b j := by
  rcases j with ⟨j,_ | _⟩ <;> simp [rhs,constant_result,Data.reachLP]

variable {D}

omit [DecidableEq I] in
theorem inverse_size (h : D.InputSize b) (g) {x y : Run ℚ}
    (hx : Sized b 3 x) (hy : Sized b 3 y) : Sized b 19 (inverse D g x y) :=
  (numerator_size h g hx hy).divide (det_size _ h.matrix)

omit [DecidableEq I] in
theorem constant_size (h : D.InputSize b) (j) : Sized b 19 (constant D j) := by
  cases j
  · exact inverse_size h _ ((Sized.input (h.linear _)).mono (by decide))
      ((Sized.input (h.linear _)).mono (by decide))
  exact (Sized.input (Small.zero b)).mono (by decide)

theorem coeff_size (h : D.InputSize b) (j i) : Sized b 19 (coeff D j i) := by
  cases j
  · exact inverse_size h _ (v_size h _ _) (v_size h _ _)
  exact (indicator_size _ (Small.one b)).mono (by decide)

theorem mat_size (h : D.InputSize b) (j i) : Sized b 21 (mat D j i) := by
  unfold mat
  split
  · exact (Sized.input (Small.zero b)).minus (coeff_size h _ _)
  exact (coeff_size h _ _).mono (by decide)

omit [DecidableEq I] in
theorem rhs_size (h : D.InputSize b) (j) : Sized b 21 (rhs D j) := by
  unfold rhs
  split
  · exact (Sized.input (h.width _)).minus (constant_size h _)
  exact (constant_size h _).mono (by decide)

omit [DecidableEq I] in
theorem margin_size (b) (j : Side I) : Sized b 21 (margin j) := by
  rcases j with ⟨g | i,_⟩
  · exact (Sized.input (Small.one b)).mono (by decide)
  exact (Sized.input (Small.zero b)).mono (by decide)

variable [Fintype I] (D)

/-- The LP is supplied by dense arrays. -/
def assemble : Run (MarginLP (Side I) I) :=
  ⟨⟨fun j i => (mat D j i).result,fun j => (rhs D j).result,fun j => (margin j).result⟩,
   visits fun j : Side I =>
     (visits fun i => (mat D j i).trace) ++ (rhs D j).trace ++ (margin j).trace⟩

theorem assemble_result : (assemble D).result = D.reachLP := by
  simp only [assemble,mat_result,rhs_result]
  rfl

def sideCount (m : ℕ) := (2+m)*2
def assembleWork (m b : ℕ) := sideCount m * (m * cost b 21 + cost b 21 + cost b 21)
def reachHeight (b : ℕ) := (b+1)*21

structure DenseSize (p : MarginLP J I) (b : ℕ) : Prop where
  A : ∀ j i, Small b (p.A j i)
  B : ∀ j, Small b (p.b j)
  C : ∀ j, Small b (p.c j)

variable {D}

omit [DecidableEq I] in
theorem side_count (I : Type*) [Fintype I] : Fintype.card (Side I) = sideCount (Fintype.card I) := by
  simp [Side,sideCount]

theorem assemble_size (h : D.InputSize b) :
    DenseSize (assemble D).result (reachHeight b) ∧
    bitWork (assemble D).trace ≤ assembleWork (Fintype.card I) b := by
  refine ⟨⟨fun j i => (mat_size h j i).small,fun j => (rhs_size h j).small,
    fun j => (margin_size b j).small⟩,?_⟩
  apply visits_work (side_count I).le
  intro j
  rw [bitWork_append,bitWork_append]
  exact Nat.add_le_add (Nat.add_le_add (bitWork_visits_le fun i => sized_work (mat_size h j i))
    (sized_work (rhs_size h j))) (sized_work (margin_size b j))

end Reach

section Dual

variable [Fintype I] [Fintype J] (p : MarginLP J I) (w : J → ℚ)

def checkDual :=
  let dot := fun r : J → ℚ => total fun j => mul (read (r j)) (read (w j))
  both (every fun j => le (read 0) (read (w j)))
    (both (eq (dot p.c) (read 1))
      (both (every fun i => eq (dot fun j => p.A j i) (read 0)) (le (dot p.b) (read 0))))

theorem dual_result : (checkDual p w).result = true ↔ p.Dual w := by
  simp [checkDual,MarginLP.Dual]

def dualOps (n m : ℕ) :=
  let t := sumOps n 3 + 1 + 1
  allOps n 3 + (t + (allOps m t + t + 1) + 1) + 1

variable {p w}

theorem dual_size (h : DenseSize p b) (hw : ∀ j, Small b (w j)) :
    Checked b (dualOps (Fintype.card J) (Fintype.card I)) (checkDual p w) := by
  have dot {r : J → ℚ} (hs : ∀ j, Small b (r j)) :=
    Sized.sum le_rfl fun j => (Sized.input (hs j)).times (Sized.input (hw j))
  have z := Sized.input (Small.zero b)
  exact (Checked.all le_rfl fun j => compare _ z (Sized.input (hw j))).conj
    ((compare _ (dot h.C) (Sized.input (Small.one b))).conj
      ((Checked.all le_rfl fun i => compare _ (dot fun j => h.A j i) z).conj
        (compare _ (dot h.B) z)))

end Dual

section Verify

variable [Fintype I] [DecidableEq I] (D : Data I) (w : Side I → ℚ)

def structuralTest := (either (easy D) (checkDual (assemble D).result w)).prepend (assemble D).trace

theorem test_result : (structuralTest D w).result = true ↔ D.Test w := by
  simp [structuralTest,Run.prepend,assemble_result,dual_result,easy_result,Data.Test,Data.ReachDual,
    or_assoc]

def testWork (m b : ℕ) :=
  assembleWork m b + (unitCost 0 + (cost b (easyOps m) +
    cost (reachHeight b + b) (dualOps (sideCount m) m)))

variable {D w}

theorem test_work (h : D.InputSize b) (hw : ∀ j, Small b (w j)) :
    bitWork (structuralTest D w).trace ≤ testWork (Fintype.card I) b := by
  obtain ⟨hp,ha⟩ := assemble_size h
  have big : DenseSize (assemble D).result (reachHeight b+b) :=
    ⟨fun j i => (hp.A j i).mono (Nat.le_add_right _ _),
      fun j => (hp.B j).mono (Nat.le_add_right _ _),fun j => (hp.C j).mono (Nat.le_add_right _ _)⟩
  have dual := checked_work (dual_size big (fun j => (hw j).mono (Nat.le_add_left _ _)))
  rw [side_count] at dual
  have consbit (x : List ℕ) : bitWork (0 :: x) = unitCost 0 + bitWork x := rfl
  simp only [structuralTest,Run.prepend,either,both,bitWork_append,consbit]
  exact Nat.add_le_add ha (Nat.add_le_add_left (Nat.add_le_add (checked_work (easy_size h)) dual) _)

variable (D) (δ : Bool × Bool) (C : Data.Certificate I)

omit [DecidableEq I] in
/-- Each prefix flag is a comparison of a rank and a length. -/
def flags (σ : OrderIndex I) (k : Fin (Fintype.card I + 1)) : Run (I → Bool) :=
  let test := fun i => lt (read (σ i).val) (read k.val)
  ⟨fun i => (test i).result,visits fun i => (test i).trace⟩

omit [DecidableEq I] in
theorem flags_result (σ : OrderIndex I) (k : Fin (Fintype.card I + 1)) :
    {i | (flags σ k).result i} = first σ k.val := by
  ext i
  simp [flags,first]

def flagWork (m : ℕ) := m * cost m 3

omit [DecidableEq I] in
theorem flags_work (σ : OrderIndex I) (k : Fin (Fintype.card I + 1)) :
    bitWork (flags σ k).trace ≤ flagWork (Fintype.card I) :=
  bitWork_visits_le fun i => checked_work (compare (fun x y => decide (x < y))
    (Sized.input (nat_small (σ i).isLt.le)) (Sized.input (nat_small (Nat.le_of_lt_succ k.isLt))))

def prepare {S : Finset (OrderIndex I)} : Data.Query S → Run (I → Bool)
  | none => ⟨fun _ => false,ticks (Fintype.card I) 0⟩
  | some (σ,k) => flags σ.val k.succ

omit [DecidableEq I] in
theorem prepare_result {S : Finset (OrderIndex I)} (q : Data.Query S) :
    (prepare q).result = Data.pattern q := by
  rcases q with _ | ⟨σ,k⟩
  · rfl
  funext i
  apply Bool.eq_iff_iff.mpr
  simp only [prepare,flags,lt_result,read_val,Nat.cast_lt,Data.pattern,decide_eq_true_iff,Fin.val_succ]

def prepareWork (m : ℕ) := m * unitCost 0 + flagWork m

omit [DecidableEq I] in
theorem prepare_work {S : Finset (OrderIndex I)} (q : Data.Query S) :
    bitWork (prepare q).trace ≤ prepareWork (Fintype.card I) := by
  rcases q with _ | ⟨σ,k⟩
  · simp [prepare,prepareWork,ticks_work]
  exact (flags_work _ _).trans (Nat.le_add_left _ _)

def branchCheck :=
  let M := C.branch δ
  let checks := both (inspect D δ M) (le (score D C.hubs C.active C.point) (lower D δ M))
  let patterns := visits fun q : Data.Query M.orders => (prepare q).trace
  sizedList M.orders.card (Fintype.card I + 1) (checks.prepend patterns)

def verify :=
  both (psdRun D.Q C.psd.order) (both (structuralTest D C.dual)
    (both (optimal D C.hubs C.active C.point) (every fun t => branchCheck D t C)))

omit [DecidableEq I] in
theorem branchCheck_result : (branchCheck D δ C).result = true ↔
    (C.branch δ).Valid D δ ∧ C.value D ≤ (C.branch δ).lowerBound D δ := by
  simp only [branchCheck,sizedList_result,Run.prepend,both_result,le_result,score_result,
    lower_result,Data.Certificate.value]
  by_cases hf : few (C.branch δ)
  · rw [inspect_result _ _ _ hf]
    exact and_iff_right hf
  exact iff_of_false (fun h => hf h.1) (fun h => hf h.1.1)

theorem verify_result : (verify D C).result = C.verify D := by
  apply Bool.eq_iff_iff.mpr
  simp only [verify,both_result,psd_result,test_result,optimal_result,every_result,
    branchCheck_result,Data.Certificate.verify,decide_eq_true_iff,Data.Certificate.Valid]

/-- Arbitrary typed certificates, including those with failing tests. -/
structure CertSize (C : Data.Certificate I) (b : ℕ) : Prop where
  point : ∀ i, Small b (C.point i)
  dual : ∀ j, Small b (C.dual j)
  mixture : ∀ t, MixtureSize (C.branch t) b

def branchWork (m b : ℕ) :=
  headerWork (m+1) + (queryCount m * prepareWork m +
    cost b (inspectOps m + (scoreOps m + lowerOps m + 1) + 1))

def checkWork (m b : ℕ) :=
  let n := 2 + m
  unitCost 0 + ((headerWork n + pivotWork n b) + (unitCost 0 + (testWork m b +
    (unitCost 0 + (cost b (optimalOps m) + 4*(unitCost 0 + branchWork m b))))))

variable {D C}

omit [DecidableEq I] in
theorem branchCheck_work (hd : Fintype.card I ≤ b) (h : D.InputSize b) (hc : CertSize C b) :
    bitWork (branchCheck D δ C).trace ≤ branchWork (Fintype.card I) b := by
  apply sizedList_work
  intro hf
  have s := score_size C.hubs C.active h hc.point
  have low := lower_size δ h (hc.mixture δ) hf
  have ok := inspect_size δ hd h (hc.mixture δ) hf
  simp only [Run.prepend,bitWork_append]
  exact Nat.add_le_add (visits_work (query_count (M := C.branch δ) hf) fun q => prepare_work q)
    (checked_work (ok.conj (compare _ s low)))

/-- The work bound applies on rejection as well as acceptance. -/
theorem verify_work (hd : Fintype.card I ≤ b) (h : D.InputSize b) (hc : CertSize C b) :
    bitWork (verify D C).trace ≤ checkWork (Fintype.card I) b := by
  have ps := psd_work h.matrix D.symm C.psd.order
  rw [Fintype.card_sum,Fintype.card_bool] at ps
  have consbit (x : List ℕ) : bitWork (0 :: x) = unitCost 0 + bitWork x := rfl
  simp only [verify,both,every,consbit,bitWork_append]
  refine Nat.add_le_add_left (Nat.add_le_add ps (Nat.add_le_add_left
    (Nat.add_le_add (test_work h hc.dual) (Nat.add_le_add_left
      (Nat.add_le_add (checked_work (optimal_size _ _ h hc.point)) ?_) _)) _)) _
  exact visits_work (by simp) fun t =>
    Nat.add_le_add_left (branchCheck_work t hd h hc) _

end Verify

end Minlp.TwoHub.Work
