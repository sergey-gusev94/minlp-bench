module

public import Minlp.BudgetBitWork

@[expose] public section

/-!
# Arithmetic for preparing a budget-star search

First test both endpoint budgets. The search then builds the arrangement
lines, the affine leaf substitutions, all polygon constraints and the six
objective coefficients. Rows are charged before removing duplicates.
-/

noncomputable section
open Finset Minlp.PolygonMin
open scoped Classical

namespace Minlp.BudgetStar.Model.BitWork

variable {ι : Type*} [Fintype ι] {M : Model ι} {b : ℕ} (d : M.InputBound b)
local notation "N" => Fintype.card ι

theorem rational {k : ℕ} {x : ℝ} (h : Encoded k x) : x ∈ rats := by
  obtain ⟨a,v,_,_,_,rfl⟩ := h
  refine ⟨(a : ℚ) / v,?_⟩
  simp

omit [Fintype ι] in
theorem data (h : M.InputBound b) : M.RationalData :=
  ⟨rational h.L,rational h.U,rational h.β,rational h.γ,rational h.a₀,rational h.a₁,
    rational h.a₂,fun i => rational (h.w i),fun i => rational (h.d i),
    fun i => rational (h.e i),fun i => rational (h.f i)⟩

def endpoint {y : ℝ} (h : Encoded b y) : Calc (3*b+5) (M.budget y) :=
  ((Calc.read d.β).add ((Calc.read d.γ).mul (.read h))).widen (by omega)

/-- Compare each endpoint against both extremes of the total weight.
The two disjunctions implement the min and max feasibility test. -/
def endpointWork :=
  let L := endpoint d d.L
  let U := endpoint d d.U
  let W := Calc.total fun i => Calc.read (d.w i)
  compare L W + compare U W + compare Calc.zero L + compare Calc.zero U

def endpointLimit (n b : ℕ) :=
  2 * slot (3*b+5+(n*(b+2)+1)+1) + 2 * slot (1+(3*b+5)+1)

theorem endpoint_le : endpointWork d ≤ endpointLimit N b := by
  have hl := compare_le (endpoint d d.L) (Calc.total fun i => Calc.read (d.w i))
  have hu := compare_le (endpoint d d.U) (Calc.total fun i => Calc.read (d.w i))
  have zl := compare_le Calc.zero (endpoint d d.L)
  have zu := compare_le Calc.zero (endpoint d d.U)
  simpa only [endpointWork,endpointLimit,two_mul,add_assoc] using
    Nat.add_le_add (Nat.add_le_add hl hu) (Nat.add_le_add zl zu)

/-- Lines for equal-weight comparisons and clipping. -/
def boundary (t : Cut ι) : Line (4*b+8) (M.boundary t) := by
  rcases t with ⟨i,k⟩|⟨i,v⟩
  · exact ⟨((Calc.read (d.e k)).sub (.read (d.e i))).widen (by omega),
      Calc.zero.widen (by omega),
      (((Calc.read (d.d k)).add (.read (d.f k))).sub
        ((Calc.read (d.d i)).add (.read (d.f i)))).widen (by omega)⟩
  · have h : Calc (b+4) (if v then 2*M.d i else 0) := by
      split
      · exact (Calc.two.mul (.read (d.d i))).widen (by omega)
      · exact Calc.zero.widen (by omega)
    exact ⟨(Calc.read (d.e i)).widen (by omega),(Calc.read (d.w i)).widen (by omega),
      ((Calc.read (d.f i)).add h).widen (by omega)⟩

/-- A common expression width for the affine rows. -/
def lineWidth (n b : ℕ) := n*(6*b+20)+4*b+15

local notation "R" => lineWidth N b

def price : Calc R M.bound := by
  let h (i : ι) := (((((Calc.read (d.e i)).abs.mul
    ((Calc.read d.L).abs.add (Calc.read d.U).abs)).add (Calc.read (d.f i)).abs).add
    (Calc.two.mul (Calc.read (d.d i)).abs)).div (.read (d.w i)))
  exact (Calc.total h).widen (by unfold lineWidth; ring_nf; omega)

def gap {X : ι → Row} (h : ∀ i, Line (2*b+7) (X i)) :
    Line (N*(3*b+10)+b+3) (M.gap X) := by
  refine ⟨((Calc.read d.γ).sub
    (Calc.total fun i => (Calc.read (d.w i)).mul (h i).a)).widen ?_,
    (Calc.total fun i => (Calc.read (d.w i)).mul (h i).b').neg.widen ?_,
    ((Calc.read d.β).sub (Calc.total fun i => (Calc.read (d.w i)).mul (h i).c)).widen ?_⟩
  all_goals ring_nf; omega

variable [DecidableEq ι]

def clip (u : ↥M.regions) (i : ι) : Line (2*b+7) (M.clipRow u i) := by
  unfold clipRow
  split
  · exact ⟨Calc.zero.widen (by omega),Calc.zero.widen (by omega),Calc.zero.widen (by omega)⟩
  split
  · let h := Calc.two.mul (.read (d.d i))
    exact ⟨((Calc.read (d.e i)).neg.div h).widen (by omega),
      ((Calc.read (d.w i)).neg.div h).widen (by omega),
      ((Calc.read (d.f i)).neg.div h).widen (by omega)⟩
  · exact ⟨Calc.zero.widen (by omega),Calc.zero.widen (by omega),Calc.one.widen (by omega)⟩

def base (u : ↥M.regions) (s : Finset ι) (i : ι) : Line (2*b+7) (M.baseRows u s i) := by
  unfold baseRows
  split
  · exact clip d u i
  refine ⟨Calc.zero.widen (by omega),Calc.zero.widen (by omega),?_⟩
  split
  · exact Calc.one.widen (by omega)
  · exact Calc.zero.widen (by omega)

def forced (u : ↥M.regions) (s : Finset ι) (j : ι) :
    Line (N*(3*b+10)+b+3+(b+1)+1) (M.forced j (M.baseRows u s)) :=
  let v := gap d (base d u s)
  ⟨v.a.div (.read (d.w j)),v.b'.div (.read (d.w j)),v.c.div (.read (d.w j))⟩

def leaves (u : ↥M.regions) (c : M.Choice) (i : ι) : Line R (M.leafRows u c i) := by
  rcases c with _|⟨j,k⟩
  · exact (clip d u i).widen (by unfold lineWidth; omega)
  simp only [leafRows]
  by_cases he : i = j.val
  · rw [he,Function.update_self]
    have := Nat.mul_le_mul_left N (show 3*b+10 ≤ 6*b+20 by omega)
    exact (forced d u _ _).widen (by unfold lineWidth; omega)
  · rw [Function.update_of_ne he]
    exact (base d u _ _).widen (by unfold lineWidth; omega)

def side (u : ↥M.regions) (t : Cut ι) : Line R (M.side u t) := by
  unfold Model.side
  split
  · exact (Line.read (d.boundary t)).widen (by unfold lineWidth; omega)
  · exact (Line.read (d.boundary t)).opposite.widen (by unfold lineWidth; omega)

abbrev Packet (k : ℕ) := Σ r, Line k r

def box : List (Packet R) :=
  let z := Calc.zero.widen (show 1 ≤ R by unfold lineWidth; omega)
  let o := Calc.one.widen (show 1 ≤ R by unfold lineWidth; omega)
  let no := Calc.one.neg.widen (show 1+1 ≤ R by unfold lineWidth; omega)
  [⟨⟨1,0,-M.L⟩,o,z,(Calc.read d.L).neg.widen (by unfold lineWidth; omega)⟩,
   ⟨⟨-1,0,M.U⟩,no,z,(Calc.read d.U).widen (by unfold lineWidth; omega)⟩,
   ⟨⟨0,1,M.bound⟩,z,o,price d⟩,
   ⟨⟨0,-1,M.bound⟩,z,no,price d⟩]

def balance (u : ↥M.regions) : M.Choice → List (Packet R)
  | none =>
    let g := gap d (clip d u)
    have := Nat.mul_le_mul_left N (show 3*b+10 ≤ 6*b+20 by omega)
    [⟨_,g.widen (by unfold lineWidth; omega)⟩,
     ⟨_,g.opposite.widen (by unfold lineWidth; omega)⟩]
  | some (j,k) =>
    let X := M.baseRows u (M.selected u j k)
    let r := M.forced j X
    let g := forced d u (M.selected u j k) j
    have := Nat.mul_le_mul_left N (show 3*b+10 ≤ 6*b+20 by omega)
    [⟨_,g.widen (by unfold lineWidth; omega)⟩,
     ⟨⟨-r.a,-r.b,1-r.c⟩,g.a.neg.widen (by unfold lineWidth; omega),
       g.b'.neg.widen (by unfold lineWidth; omega),
       (Calc.one.sub g.c).widen (by unfold lineWidth; omega)⟩]

def rows (u : ↥M.regions) (c : M.Choice) : List (Packet R) :=
  (M.verticals ∪ M.breaks).toList.map (fun t => ⟨_,side d u t⟩) ++ box d ++ balance d u c

theorem rows_eq (u : ↥M.regions) (c : M.Choice) :
    ((rows d u c).map Sigma.fst).toFinset = M.constraints u c := by
  rw [rows,List.map_append,List.map_append,List.toFinset_append,List.toFinset_append,
    List.map_map,constraints]
  refine congrArg₂ (· ∪ ·) (congrArg₂ (· ∪ ·) ?_ ?_) ?_
  · change ((M.verticals ∪ M.breaks).toList.map (M.side u)).toFinset = _
    ext r
    simp
  · simp only [box,rectangle,List.map_cons,List.map_nil,List.toFinset_cons,List.toFinset_nil,
      insert_empty_eq]
  · rcases c with _|⟨j,k⟩ <;>
      simp only [balance,budgetRows,List.map_cons,List.map_nil,List.toFinset_cons,
        List.toFinset_nil,insert_empty_eq]

def lineCount (M : Model ι) := (M.verticals ∪ M.breaks).card

theorem rows_length (u : ↥M.regions) (c : M.Choice) :
    (rows d u c).length = lineCount M + 6 := by
  rcases c with _|⟨j,k⟩ <;> simp [rows,box,balance,lineCount]

def leafTerms (u : ↥M.regions) (c : M.Choice) (i : ι) :
    Quadratic (3*b + 4*rowBits N b + 16) (M.leafQuad i (M.leafRows u c i)) := by
  let r := Line.read (d.leaves u c i)
  let di := Calc.read (d.d i)
  let ei := Calc.read (d.e i)
  let fi := Calc.read (d.f i)
  let di₂ := Calc.two.mul di
  exact ⟨(((di.mul r.a).mul r.a).add (ei.mul r.a)).widen (by omega),
    (((di₂.mul r.a).mul r.b').add (ei.mul r.b')).widen (by omega),
    ((di.mul r.b').mul r.b').widen (by omega),
    ((((di₂.mul r.a).mul r.c).add (ei.mul r.c)).add (fi.mul r.a)).widen (by omega),
    (((di₂.mul r.b').mul r.c).add (fi.mul r.b')).widen (by omega),
    (((di.mul r.c).mul r.c).add (fi.mul r.c)).widen (by omega)⟩

def objectiveWidth (n b : ℕ) := n*(3*b+4*rowBits n b+17)+b+3

def quadratic (u : ↥M.regions) (c : M.Choice) :
    Quadratic (objectiveWidth N b) (M.objective u c) := by
  let h := leafTerms d u c
  refine ⟨((Calc.read d.a₂).add (Calc.total fun i => (h i).xx)).widen ?_,
    (Calc.total fun i => (h i).xy).widen ?_,
    (Calc.total fun i => (h i).yy).widen ?_,
    ((Calc.read d.a₁).add (Calc.total fun i => (h i).x)).widen ?_,
    (Calc.total fun i => (h i).y).widen ?_,
    ((Calc.read d.a₀).add (Calc.total fun i => (h i).c)).widen ?_⟩
  all_goals unfold objectiveWidth; ring_nf; omega

theorem list_scan_le {α : Type*} {c : ℕ} (l : List α) (f : α → ℕ)
    (h : ∀ x, f x ≤ c) : (l.map f).sum ≤ l.length*c := by
  induction l with
  | nil => simp
  | cons x l ih =>
    rw [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul,Nat.add_comm]
    exact Nat.add_le_add ih (h x)

/-- Read all pairs of rows and compare all three entries and the
strictness flag. Reserve that bit even for weak polygon rows. -/
def dedup (h k : ℕ) := h*h*(3*fee (k+k+1)+1)

theorem dedup_mono {h H k : ℕ} (le : h ≤ H) : dedup h k ≤ dedup H k :=
  Nat.mul_le_mul_right _ (Nat.mul_le_mul le le)

def prepareWork (u : ↥M.regions) (c : M.Choice) :=
  let l := rows d u c
  (l.map fun t => t.2.work).sum + dedup l.length R +
    (∑ i, (leaves d u c i).work) + (quadratic d u c).work

def prepareLimit (n b h : ℕ) :=
  h * (3 * slot (lineWidth n b)) + dedup h (lineWidth n b) +
    n * (3 * slot (lineWidth n b)) + 6 * slot (objectiveWidth n b)

theorem prepare_le (u : ↥M.regions) (c : M.Choice) {h : ℕ} (hl : lineCount M + 6 ≤ h) :
    prepareWork d u c ≤ prepareLimit N b h := by
  have hw := list_scan_le (rows d u c) (fun t => t.2.work) (fun t => t.2.work_le)
  have le := (rows_length d u c).le.trans hl
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (hw.trans (Nat.mul_le_mul_right _ le))
    (dedup_mono le)) (scan_le (card_univ.le) fun i _ => (leaves d u c i).work_le))
    (quadratic d u c).work_le

end Minlp.BudgetStar.Model.BitWork
