module

public import Minlp.LinkingPartitionCover
public import Minlp.LinkingRootsCell
public import Minlp.LinkingPerturbFixed

@[expose] public section

/-!
# Root partition for the common-factor linking oracle

The first split fixes the signs choosing nonbasic bounds. Only then are
the Cramer numerators and the two residuals per basic variable formed.
The second split decides feasibility of the candidate throughout each
open interval. All exceptional scalars are kept for conditional solves.
-/

noncomputable section
namespace Minlp.LinkingOracle

open Polynomial Set LinkingRoots
open scoped Classical

/-- Bounds for the number of cuts, including the two endpoints. -/
def residualCuts (k : ℕ) := (1 + 2*k)*(k+1)+2
def signCuts (k n : ℕ) := (1 + n*(k+2))*(k+1)+2

/-- The number of ordered choices of basic columns is at most n^k. -/
def basisBudget (k n : ℕ) :=
  signCuts k n + signCuts k n * (residualCuts k + residualCuts k * 1)

def partitionBound (m k n : ℕ) := m + m * (n^k * basisBudget k n)

variable {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]
  {a b : ℝ} {S T : Set (ℝ × ℝ)} {integer : Bool}

namespace Cell

variable (D : Cell I J) (σ : I ↪ J) (s : J → Prop)

/-- The second family has one denominator and two tests per basic index. -/
def boundTests : Finset ℝ[X] :=
  let B := D.basis σ s
  insert B.denominator
    ((Finset.univ.image fun i => B.residual i (D.L (σ i))) ∪
     (Finset.univ.image fun i => B.residual i (D.U (σ i))))

theorem boundTests_card : (D.boundTests σ s).card ≤ 1 + 2*Fintype.card I := by
  rw [two_mul, add_comm 1]
  exact (Finset.card_insert_le _ _).trans (Nat.add_le_add_right
    ((Finset.card_union_le _ _).trans (Nat.add_le_add
      (Finset.card_image_le.trans Finset.card_univ.le)
      (Finset.card_image_le.trans Finset.card_univ.le))) 1)

theorem boundTests_degree : ∀ p ∈ D.boundTests σ s, p.natDegree ≤ Fintype.card I + 1 := by
  intro p hp
  rcases Finset.mem_insert.mp hp with rfl|h
  · exact (D.basis σ s).denominator_degree
  rcases Finset.mem_union.mp h with lo|hi
  · obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp lo
    exact (D.basis σ s).residual_degree i (D.affL _)
  · obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hi
    exact (D.basis σ s).residual_degree i (D.affU _)

theorem boundTests_rational (h : D.Rational) :
    ∀ p ∈ D.boundTests σ s, RationalPoly p := by
  have rat := h.basis σ s
  intro p hp
  rcases Finset.mem_insert.mp hp with rfl|hr
  · exact rat.denominator
  rcases Finset.mem_union.mp hr with lo|hi
  · obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp lo
    exact rat.residual i (h.L _)
  · obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hi
    exact rat.residual i (h.U _)

private def Selected (x : ℝ) : Prop :=
  ∃ z : J → ℝ, (∀ i, ∑ j, (D.M i j).eval x * z j = (D.h i).eval x) ∧
    (∀ j, z j ∈ Icc ((D.L j).eval x / x) ((D.U j).eval x / x)) ∧
    ∀ j, j ∉ Set.range σ → z j =
      if s j then (D.L j).eval x / x else (D.U j).eval x / x

private def Eligible (x : ℝ) :=
  (basisMat D.M σ).det.eval x ≠ 0 ∧ D.Selected σ (chooseLower D.M D.c σ x) x

private def Regular (a b : ℝ) (integer : Bool) (S : Set (ℝ × ℝ)) :=
  ∀ x ∈ Ioo a b, x ≠ 0 ∧ D.Rank x ∧
    (∀ j, (D.L j).eval x / x ≤ (D.U j).eval x / x) ∧
    (∀ v, (x,v) ∈ S ↔ (integer = true → ∃ n : ℤ, (n : ℝ) = x) ∧ D.Fiber x v)

private theorem propagate (free : ∀ z ∈ Ioo a b, z ∉ events (D.boundTests σ s))
    (reg : ∀ z ∈ Ioo a b, (D.basis σ s).denominator.eval z ≠ 0)
    (ordered : ∀ z ∈ Ioo a b, ∀ j, (D.L j).eval z / z ≤ (D.U j).eval z / z)
    {x y : ℝ} (hx : x ∈ Ioo a b) (hy : y ∈ Ioo a b)
    (sel : D.Selected σ s x) : D.Selected σ s y := by
  have h := (D.basis_feasible σ s (reg x hx) (ordered x hx)).mp sel
  apply (D.basis_feasible σ s (reg y hy) (ordered y hy)).mpr
  intro i
  have hd : (D.basis σ s).denominator ∈ D.boundTests σ s := Finset.mem_insert_self _ _
  have lo := (D.basis σ s).same_bounds i (D.L (σ i)) free reg hd
    (Finset.mem_insert_of_mem (Finset.mem_union_left _
      (Finset.mem_image_of_mem _ (Finset.mem_univ i)))) hx hy
  have hi := (D.basis σ s).same_bounds i (D.U (σ i)) free reg hd
    (Finset.mem_insert_of_mem (Finset.mem_union_right _
      (Finset.mem_image_of_mem _ (Finset.mem_univ i)))) hx hy
  exact ⟨lo.1.mp (h i).1, hi.2.mp (h i).2⟩

/-- On a regular second-stage interval the candidate is either feasible
throughout or absent throughout, even if some bounds coincide. -/
private theorem piece_parts (cell : D.Regular a b integer S) (rat : D.Rational)
    (da : Degree (Fintype.card I + 1) a) (db : Degree (Fintype.card I + 1) b)
    (reg : ∀ x ∈ Ioo a b, (D.basis σ s).denominator.eval x ≠ 0)
    (free : ∀ z ∈ Ioo a b, z ∉ events (D.boundTests σ s))
    (source : ∀ t ∈ T, t ∈ S ∧ t.1 ∈ Ioo a b ∧ D.Selected σ s t.1 ∧
      s = chooseLower D.M D.c σ t.1) :
    Parts S integer (Fintype.card I) T 1 := by
  by_cases h : T.Nonempty
  · obtain ⟨w,hw⟩ := h
    obtain ⟨_,hwx,hs,_⟩ := source w hw
    have sel (x : ℝ) (hx : x ∈ Ioo a b) : D.Selected σ s x :=
      D.propagate σ s free reg (fun y hy => (cell y hy).2.2.1) hwx hx hs
    let B := D.basis σ s
    refine Parts.single (B.piece a b reg) ⟨B.numerator_degree,B.denominator_degree,
      (rat.basis σ s).piece _ _ reg,da,db⟩ ?_ ?_
    · rintro x ⟨hx,hi⟩
      obtain ⟨z,rows,box,pick⟩ := sel x hx
      exact ((cell x hx).2.2.2 _).mpr ⟨hi,z,rows,box,(D.basis_cost σ s reg hx z rows pick).symm⟩
    · intro t ht
      obtain ⟨htS,hx,⟨z,rows,box,pick⟩,eq⟩ := source t ht
      obtain ⟨hi,y,yr,yb,yc⟩ := ((cell t.1 hx).2.2.2 t.2).mp htS
      have hn := ((D.regular_iff σ s t.1).mp (reg _ hx)).2
      rw [← eval_basis_det] at hn
      have opt := lex_optimal D.M D.c t.1 (fun i => (D.h i).eval t.1)
        (fun j => (D.L j).eval t.1 / t.1) (fun j => (D.U j).eval t.1 / t.1) σ z y hn
        ⟨rows,box⟩ (by rw [← eq]; exact pick) ⟨yr,yb⟩
      refine ⟨⟨hx,hi⟩, ?_⟩
      exact (D.basis_cost σ s reg hx z rows pick).trans_le ((add_le_add_right opt _).trans_eq yc)
  · exact Parts.empty fun t ht => h ⟨t,ht⟩

omit [DecidableEq I] in
private theorem restrict {l u : ℝ} (cell : D.Regular a b integer S)
    (al : a ≤ l) (ub : u ≤ b) : D.Regular l u integer S :=
  fun x hx => cell x (Ioo_subset_Ioo al ub hx)

/-- A sign interval determines one choice of nonbasic bounds. Its second
partition only needs the basic residuals and common denominator. -/
private theorem residual_parts (cell : D.Regular a b integer S) (rat : D.Rational)
    (da : Degree (Fintype.card I + 1) a) (db : Degree (Fintype.card I + 1) b)
    (free : ∀ z ∈ Ioo a b, z ∉ events (redTests D.M D.c σ))
    (source : ∀ t ∈ T, t ∈ S ∧ t.1 ∈ Ioo a b ∧ D.Eligible σ t.1) :
    Parts S integer (Fintype.card I) T
      (residualCuts (Fintype.card I) + residualCuts (Fintype.card I) * 1) := by
  by_cases h : T.Nonempty
  · obtain ⟨w,hw⟩ := h
    obtain ⟨_,hwx,hd,_⟩ := source w hw
    let s := chooseLower D.M D.c σ w.1
    have eq (x : ℝ) (hx : x ∈ Ioo a b) : s = chooseLower D.M D.c σ x :=
      funext fun j => propext (chooseLower_iff D.M D.c σ free hwx hx j)
    have nonzero : (basisMat D.M σ).det ≠ 0 := by
      intro e
      exact hd (by rw [e,eval_zero])
    have reg (x : ℝ) (hx : x ∈ Ioo a b) : (D.basis σ s).denominator.eval x ≠ 0 := by
      rw [D.regular_iff, ← eval_basis_det]
      refine ⟨(cell x hx).1, fun hdet => free x hx ?_⟩
      exact Finset.mem_biUnion.mpr ⟨_, det_mem_redTests D.M D.c σ,
        Multiset.mem_toFinset.mpr ((mem_roots nonzero).mpr hdet)⟩
    refine Parts.roots (D.boundTests_card σ s) (D.boundTests_degree σ s)
      (D.boundTests_rational σ s rat) da db
      (fun t ht => Ioo_subset_Icc_self (source t ht).2.1) ?_
    intro l u al ub _ dl du hf
    refine D.piece_parts σ s (D.restrict cell al ub) rat dl du
      (fun x hx => reg x (Ioo_subset_Ioo al ub hx)) hf ?_
    rintro t ⟨ht,hx⟩
    obtain ⟨htS,hxt,_,sel⟩ := source t ht
    exact ⟨htS,hx,by rw [eq _ hxt]; exact sel,eq _ hxt⟩
  · exact Parts.empty fun t ht => h ⟨t,ht⟩

private theorem sign_parts (cell : D.Regular a b integer S) (rat : D.Rational)
    (da : Degree (Fintype.card I + 1) a) (db : Degree (Fintype.card I + 1) b) :
    Parts S integer (Fintype.card I)
      {t ∈ S | t.1 ∈ Ioo a b ∧ D.Eligible σ t.1}
      (basisBudget (Fintype.card I) (Fintype.card J)) := by
  refine Parts.roots (redTests_card D.M D.c σ)
    (redTests_degree D.M D.c σ D.affM D.affc) (rat.red σ) da db
    (fun _ ht => Ioo_subset_Icc_self ht.2.1) ?_
  intro l u al ub _ dl du hf
  exact D.residual_parts σ (D.restrict cell al ub) rat dl du hf
    fun _ ht => ⟨ht.1.1,ht.2,ht.1.2.2⟩

private theorem cell_parts (cell : D.Regular a b integer S) (rat : D.Rational)
    (da : Degree (Fintype.card I + 1) a) (db : Degree (Fintype.card I + 1) b) :
    Parts S integer (Fintype.card I) {t ∈ S | t.1 ∈ Ioo a b}
      (Fintype.card J ^ Fintype.card I * basisBudget (Fintype.card I) (Fintype.card J)) := by
  refine Parts.union ∅ _ (by simp) (fun σ => D.sign_parts σ cell rat da db) ?_ ?_
  · rintro t ⟨ht,hx⟩
    obtain ⟨_,rank,_,fiber⟩ := cell t.1 hx
    obtain ⟨z,rows,box,_⟩ := ((fiber t.2).mp ht).2
    obtain ⟨σ,y,nonzero,hy,sel⟩ := lex_complete D.M D.c t.1 (fun i => (D.h i).eval t.1)
      (fun j => (D.L j).eval t.1 / t.1) (fun j => (D.U j).eval t.1 / t.1) rank
      ⟨z,rows,box⟩
    exact .inr ⟨σ, ht, hx, nonzero, y, hy.1, hy.2, sel⟩
  · rw [Finset.card_empty, zero_add]
    apply Nat.mul_le_mul_right
    rw [← Fintype.card_fun]
    exact Fintype.card_le_of_injective (fun σ : I ↪ J => (σ : I → J))
      fun _ _ h => Function.Embedding.ext (congrFun h)

theorem Ready.parts (h : Ready I J a b integer S)
    (da : Degree (Fintype.card I + 1) a) (db : Degree (Fintype.card I + 1) b) :
    Parts S integer (Fintype.card I) {t ∈ S | t.1 ∈ Ioo a b}
      (Fintype.card J ^ Fintype.card I * basisBudget (Fintype.card I) (Fintype.card J)) := by
  rcases h with empty|⟨D,rat,cell⟩
  · exact Parts.empty fun t ht => empty t.1 ht.2 t.2 ht.1
  · exact D.cell_parts cell rat da db

end Cell

/-- The initial open cells and compact attainable set suffice for the
finite search. Singular bases, zero, and singleton domains are covered by
the endpoint solves. The count is polynomial in the column count and
the number of initial cuts for each fixed number of linking rows. -/
theorem cover_of_cells {A : Finset ℝ} (ha : a ∈ A) (hb : b ∈ A) (hc : IsCompact S)
    (bound : ∀ t ∈ S, t.1 ∈ Icc a b)
    (cells : ∀ l ∈ A, ∀ u ∈ A, a ≤ l → u ≤ b → l < u → (∀ x ∈ Ioo l u, x ∉ A) →
      Cell.Ready I J l u integer S)
    (hdeg : ∀ x ∈ A, Degree (Fintype.card I + 1) x) :
    ∃ B E, Cover B E integer S ∧ B.card ≤ partitionBound A.card (Fintype.card I) (Fintype.card J) ∧
      E.card ≤ partitionBound A.card (Fintype.card I) (Fintype.card J) ∧
      (∀ p ∈ B, p.P.natDegree ≤ Fintype.card I+2 ∧ p.Q.natDegree ≤ Fintype.card I+1) ∧
      (tests B E integer).card ≤ partitionBound A.card (Fintype.card I) (Fintype.card J) +
        partitionBound A.card (Fintype.card I) (Fintype.card J) * (4*Fintype.card I+6) ∧
      ∀ t ∈ tests B E integer, Degree ((2*Fintype.card I+2)+(Fintype.card I+1)^2) t.1 := by
  exact (Parts.split ha hb le_rfl hdeg bound
    (fun l hl u hu al ub lu free => (cells l hl u hu al ub lu free).parts
      (hdeg l hl) (hdeg u hu))).finish hc

end Minlp.LinkingOracle
