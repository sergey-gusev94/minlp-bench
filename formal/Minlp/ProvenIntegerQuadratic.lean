module

public import Minlp.IntegerQuadratic
public import Minlp.IntegerQuadraticError
public import Mathlib.Data.Finset.Sort

@[expose] public section

/-!
# Exact elimination, ellipsoid enumeration and compensated summation

At each level the list of candidate integers is in order of distance
from the conditional center. A failed strict budget test ends the list.
A successful traversal produces a covering trace and a list of excluded
points. Rechecking just the cheaper exclusions is enough even if the
verifier evaluates different expressions from the exact row test.
-/

noncomputable section
open scoped Classical
open scoped Matrix
namespace Minlp.IntegerQuadratic.Search

variable {I R : Type*} [Fintype I] [LinearOrder I] (P : Search I R)

structure State (I : Type*) where
  incumbent : I → ℤ
  excluded : List (I → ℤ)

/-- An improving point with an ambiguous row test stops the attempt. -/
def test (x : I → ℤ) (s : State I) : Option (State I) :=
  if P.cost s.incumbent ≤ P.cost x then some s
  else if P.feasible x then some ⟨x,s.excluded⟩
  else if P.allowed x then none
  else some ⟨s.incumbent,x :: s.excluded⟩

def distance (i : I) (x : I → ℤ) (t : ℤ) : ℝ :=
  |(t : ℝ) - P.M.center (point x) i|

/-- Scan in nondecreasing distance. The callback descends one level
and returns the incumbent to use in the next budget test. -/
def scan (P : Search I R) (i : I) (x : I → ℤ) (child : ℤ → State I → Option (State I)) :
    List ℤ → State I → Option (State I)
  | [], s => some s
  | t :: ts, s =>
    if P.cost s.incumbent - P.M.minimum ≤
        P.M.partialCost (point x) i + P.M.D i * ((t : ℝ) - P.M.center (point x) i)^2
    then some s
    else (child t s).bind (P.scan i x child ts)

/-- The schedule may use the assigned suffix to order each box interval. -/
def enumerate (P : Search I R) (order : I → (I → ℤ) → List ℤ) :
    List I → (I → ℤ) → State I → Option (State I)
  | [], x, s => P.test x s
  | i :: rest, x, s =>
    P.scan i x (fun t => P.enumerate order rest (Function.update x i t)) (order i x) s

/-- Each list covers its interval and orders both sides by distance.
Equal distances may be resolved either way. -/
structure Schedule (D : I → Set ℤ) (order : I → (I → ℤ) → List ℤ) : Prop where
  range : ∀ i x t, t ∈ order i x ↔ t ∈ D i
  sorted : ∀ i x, (order i x).Pairwise (fun a b => P.distance i x a ≤ P.distance i x b)

/-- One concrete ordering of the finitely many integers in each box
interval. The enumeration proof also allows other ways to break ties. -/
def nearest (D : I → Finset ℤ) (i : I) (x : I → ℤ) : List ℤ :=
  (D i).toList.mergeSort (fun a b => decide (P.distance i x a ≤ P.distance i x b))

theorem nearest_schedule (D : I → Finset ℤ) :
    P.Schedule (fun i => D i) (P.nearest D) := by
  constructor
  · intro i x t
    exact List.mem_mergeSort.trans Finset.mem_toList
  · intro i x
    simpa only [nearest,decide_eq_true_eq] using
      List.pairwise_mergeSort (le := fun a b => decide (P.distance i x a ≤ P.distance i x b))
        (by simp; exact fun _ _ _ => le_trans)
        (by simp; exact fun _ _ => le_total _ _) (D i).toList

def run (D : I → Finset ℤ) (seed : I → ℤ) :=
  P.enumerate (P.nearest D) (Finset.univ.sort (· ≥ ·)) seed ⟨seed,[]⟩

private def region (D : I → Set ℤ) (rest : List I) (x : I → ℤ) :=
  {y : I → ℤ | ∀ j, (j ∈ rest → y j ∈ D j) ∧ (j ∉ rest → y j = x j)}

private def branches (D : I → Set ℤ) (rest : List I) (i : I) (x : I → ℤ) (ts : List ℤ) :=
  {y | ∃ t ∈ ts, y ∈ region D rest (Function.update x i t)}

private structure Covered (S : Set (I → ℤ)) (s r : State I) : Prop where
  trace : P.Trace S s.incumbent r.incumbent
  retains : ∀ y ∈ s.excluded, y ∈ r.excluded
  cheaper : ∀ y ∈ S, P.cost y < P.cost r.incumbent → y ∈ r.excluded

variable {P} {D : I → Set ℤ} {order : I → (I → ℤ) → List ℤ} {i : I} {rest : List I}
  {x : I → ℤ} {ts : List ℤ} {s r : State I}

private theorem test_covered (h : P.test x s = some r) : P.Covered {x} s r := by
  unfold test at h
  split_ifs at h with skip ok allowed
  · obtain rfl := Option.some.inj h
    refine ⟨.keep skip,fun _ a => a,?_⟩
    rintro _ rfl cheaper
    exact (skip.not_gt cheaper).elim
  · obtain rfl := Option.some.inj h
    refine ⟨.improve ok (lt_of_not_ge skip),fun _ a => a,?_⟩
    rintro _ rfl cheaper
    exact (lt_irrefl _ cheaper).elim
  · obtain rfl := Option.some.inj h
    unfold Search.allowed at allowed
    push Not at allowed
    obtain ⟨row,bad⟩ := allowed
    refine ⟨.exclude row bad,fun _ a => List.mem_cons_of_mem _ a,?_⟩
    rintro _ rfl _
    exact List.mem_cons_self

private theorem Covered.union {S T : Set (I → ℤ)} {m : State I}
    (a : P.Covered S s m) (b : P.Covered T m r) (seed : P.feasible s.incumbent) :
    P.Covered (S ∪ T) s r := by
  refine ⟨.split a.trace b.trace,fun y hy => b.retains y (a.retains y hy),?_⟩
  rintro y (hy|hy) h
  · have dec := (b.trace.sound (a.trace.sound seed).1).2.1
    exact b.retains y (a.cheaper y hy (h.trans_le dec))
  · exact b.cheaper y hy h

private theorem scan_covered (suffix : ∀ j ∈ rest, j < i)
    {child : ℤ → State I → Option (State I)}
    (descend : ∀ t s r, P.feasible s.incumbent → child t s = some r →
      P.Covered (region D rest (Function.update x i t)) s r)
    (sorted : ts.Pairwise (fun a b => P.distance i x a ≤ P.distance i x b))
    (seed : P.feasible s.incumbent) (h : P.scan i x child ts s = some r) :
    P.Covered (branches D rest i x ts) s r := by
  induction ts generalizing s with
  | nil =>
    obtain rfl := Option.some.inj h
    rw [show branches D rest i x [] = ∅ by ext; simp [branches]]
    exact ⟨.empty _,fun _ a => a,by simp⟩
  | cons t ts ih =>
    obtain ⟨first,tail⟩ := List.pairwise_cons.mp sorted
    rw [scan] at h
    split at h
    next stop =>
      obtain rfl := Option.some.inj h
      have fixed (y) (hy : y ∈ branches D rest i x (t :: ts)) (j : I) (hj : i < j) :
          point y j = point x j := by
        obtain ⟨v,_,h⟩ := hy
        have hn : j ∉ rest := fun a => hj.not_ge (suffix j a).le
        simp [point,(h j).2 hn,Function.update_of_ne hj.ne']
      have far (y) (hy : y ∈ branches D rest i x (t :: ts)) :
          P.distance i x t ≤ |point y i - P.M.center (point x) i| := by
        obtain ⟨v,hv,h⟩ := hy
        have hn : i ∉ rest := fun a => lt_irrefl _ (suffix i a)
        have he : y i = v := by simpa using (h i).2 hn
        change P.distance i x t ≤ P.distance i x (y i)
        rw [he]
        rcases List.mem_cons.mp hv with rfl|hv
        · exact le_rfl
        · exact first _ hv
      refine ⟨.stop (point x) i t fixed far stop,fun _ a => a,fun y hy cheap => ?_⟩
      exact (cheap.not_ge (P.M.prune (fixed _ hy) (far _ hy) stop)).elim
    next =>
      cases call : child t s with
      | none => simp [call] at h
      | some m =>
        have a := descend _ _ _ seed call
        have b := ih tail (a.trace.sound seed).1 (by simpa [call] using h)
        have union : branches D rest i x (t :: ts) =
            region D rest (Function.update x i t) ∪ branches D rest i x ts := by
          ext y
          simp [branches,or_and_right,exists_or]
        rw [union]
        exact a.union b seed

private theorem split_region (schedule : P.Schedule D order)
    (suffix : ∀ j ∈ rest, j < i) (x : I → ℤ) :
    region D (i :: rest) x = branches D rest i x (order i x) := by
  have hn : i ∉ rest := fun a => lt_irrefl _ (suffix i a)
  ext y
  constructor
  · intro h
    refine ⟨y i,(schedule.range _ _ _).mpr ((h i).1 List.mem_cons_self),fun j => ?_⟩
    by_cases eq : j = i
    · subst j
      simp [hn]
    · simpa [eq] using h j
  · rintro ⟨t,ht,h⟩ j
    by_cases eq : j = i
    · subst j
      have hy : y i = t := by simpa using (h i).2 hn
      simp [hy,(schedule.range _ _ _).mp ht]
    · simpa [eq] using h j

private theorem enum_covered (schedule : P.Schedule D order)
    (decreasing : rest.Pairwise (· > ·)) (seed : P.feasible s.incumbent)
    (h : P.enumerate order rest x s = some r) : P.Covered (region D rest x) s r := by
  induction rest generalizing x s r with
  | nil =>
    rw [show region D [] x = {x} by ext y; simp [region,funext_iff]]
    exact test_covered h
  | cons i rest ih =>
    obtain ⟨suffix,tail⟩ := List.pairwise_cons.mp decreasing
    rw [split_region schedule suffix]
    exact scan_covered suffix (fun _ _ _ ok a => ih tail ok a) (schedule.sorted i x) seed h

/-- A completed ordered enumeration generates a trace covering the entire
search box. Every cheaper integer was explicitly excluded by a row test. -/
theorem enumeration (schedule : P.Schedule D order)
    (box : P.box = {y | ∀ i, y i ∈ D i})
    (decreasing : rest.Pairwise (· > ·)) (all : ∀ i, i ∈ rest)
    (seed : P.feasible s.incumbent) (h : P.enumerate order rest x s = some r) :
    P.Trace P.box s.incumbent r.incumbent ∧
      ∀ y ∈ P.box, P.cost y < P.cost r.incumbent → y ∈ r.excluded := by
  have covered := enum_covered schedule decreasing seed h
  have eq : region D rest x = P.box := by rw [box]; ext y; simp [region,all]
  rw [eq] at covered
  exact ⟨covered.trace,covered.cheaper⟩

/-- From just the integer domains and a feasible seed, every successful
result of the finite scan is optimal, including for arbitrary nonconvex
row functions. The allowance premise concerns solver acceptance only. -/
theorem run_complete {D : I → Finset ℤ}
    (box : P.box = {y | ∀ i, y i ∈ D i}) (seed : P.feasible x)
    (done : P.run D x = some r) :
    P.feasible r.incumbent ∧ (∀ y, P.feasible y → P.cost r.incumbent ≤ P.cost y) ∧
      ∀ accepted : (I → ℤ) → Prop, (∀ y ∈ P.box, accepted y → P.allowed y) →
        ∀ y ∈ P.box, accepted y → P.cost r.incumbent ≤ P.cost y := by
  have tr := enumeration (s := ⟨x,[]⟩) (x := x) (P.nearest_schedule D) box
    Finset.univ.sortedGT_sort.pairwise (by simp) seed done
  exact complete tr.1 seed

/-- The integer verifier need only reject the cheaper points on the
exclusion list. This does not assume validity of the verifier allowance
at every point in the box. -/
theorem rechecked (schedule : P.Schedule D order)
    (box : P.box = {y | ∀ i, y i ∈ D i})
    (decreasing : rest.Pairwise (· > ·)) (all : ∀ i, i ∈ rest)
    (seed : P.feasible s.incumbent) (h : P.enumerate order rest x s = some r)
    (accepted : (I → ℤ) → Prop)
    (checked : ∀ y ∈ r.excluded, P.cost y < P.cost r.incumbent → ¬ accepted y) :
    P.feasible r.incumbent ∧ (∀ y, P.feasible y → P.cost r.incumbent ≤ P.cost y) ∧
      ∀ y ∈ P.box, accepted y → P.cost r.incumbent ≤ P.cost y := by
  obtain ⟨tr,cheaper⟩ := enumeration schedule box decreasing all seed h
  have result := complete tr seed
  exact ⟨result.1,result.2.1,fun y hy ok => le_of_not_gt fun lt =>
    checked y (cheaper y hy lt) lt ok⟩

/-- Apply the two objective error bounds after rechecking the lower-cost
exclusions. A larger error outside the smaller box is harmless. -/
theorem published_rechecked (schedule : P.Schedule D order)
    (box : P.box = {y | ∀ i, y i ∈ D i})
    (decreasing : rest.Pairwise (· > ·)) (all : ∀ i, i ∈ rest)
    (seed : P.feasible s.incumbent) (h : P.enumerate order rest x s = some r)
    (accepted : (I → ℤ) → Prop)
    (checked : ∀ y ∈ r.excluded, P.cost y < P.cost r.incumbent → ¬ accepted y)
    {native : (I → ℤ) → ℝ} {e₀ e : ℝ} (he : 0 ≤ e)
    (v : I → I → ℝ) (columns : ∀ i, P.M.Q *ᵥ v i = Pi.single i 1)
    (coarse : ∀ y ∈ P.box, |native y - P.cost y| ≤ e₀)
    (tight : ∀ y ∈ P.box, (∀ i, (point y i - P.M.u i)^2 ≤
      v i i * (P.cost r.incumbent + e₀ - P.M.minimum)) → |native y - P.cost y| ≤ e)
    {y : I → ℤ} (hy : y ∈ P.box) (ok : accepted y) :
    P.cost r.incumbent - e ≤ native y := by
  have lower := (rechecked schedule box decreasing all seed h accepted checked).2.2 y hy ok
  rcases le_or_gt (P.cost y) (P.cost r.incumbent + e₀) with hs|hs
  · have ha := tight y hy fun i => P.M.extent (columns i) hs
    linarith only [lower, (abs_le.mp ha).1]
  · linarith only [he, hs, (abs_le.mp (coarse y hy)).1]

end Minlp.IntegerQuadratic.Search

namespace Minlp.IntegerQuadratic.Evaluation

/-- The exact and computed value of one summand with both error majorants. -/
structure Part where
  x : ℝ
  y : ℝ
  A : ℝ
  R : ℝ
  nonneg : 0 ≤ R

/-- Recover the residual by subtracting the computed sum from the
operand of larger magnitude and adding the other operand. Both
operations may incur relative errors. -/
def recover (a b v α β : ℝ) :=
  if |b| ≤ |a| then ((a-v)*(1+α)+b)*(1+β) else ((b-v)*(1+α)+a)*(1+β)

/-- After the first input, each step adds one operand and accumulates
the recovered residual. The list records the summands in reverse order. -/
inductive Compensated (u : ℝ) : ℕ → List Part → ℝ → ℝ → Prop where
  | first (a : Part) : Compensated u 0 [a] a.y 0
  | add {n xs s c} (h : Compensated u n xs s c) (a : Part) {δ ξ α β : ℝ}
      (hd : |δ| ≤ u) (hx : |ξ| ≤ u) (ha : |α| ≤ u) (hb : |β| ≤ u) :
      Compensated u (n+1) (a :: xs) ((s+a.y)*(1+δ))
        ((c+recover s a.y ((s+a.y)*(1+δ)) α β)*(1+ξ))

def total (xs : List Part) (f : Part → ℝ) := (xs.map f).sum

private def mass (xs : List Part) := total xs fun a => |a.y|

variable {u η s c : ℝ} {n k : ℕ} {xs : List Part}

private theorem mass_bound (xs : List Part) : |total xs Part.y| ≤ mass xs := by
  induction xs with
  | nil => simp [mass,total]
  | cons a xs ih =>
    exact (abs_add_le a.y (total xs Part.y)).trans (add_le_add le_rfl ih)

private theorem mass_nonneg (xs : List Part) : 0 ≤ mass xs :=
  (abs_nonneg _).trans (mass_bound xs)

theorem Compensated.count (h : Compensated u n xs s c) : xs.length = n+1 := by
  induction h with
  | first => rfl
  | add _ _ _ _ _ _ ih => simp [ih]

private theorem residual_bound {a b v α β m : ℝ} (hu : 0 ≤ u) (unit : u ≤ 1/64)
    (hm : 0 ≤ m) (hab : |a| + |b| ≤ 4/3*m) (hv : |a+b-v| ≤ 4/3*u*m)
    (ha : |α| ≤ u) (hb : |β| ≤ u) :
    |recover a b v α β - (a+b-v)| ≤ 3/4*u*m := by
  have aux (x y : ℝ) (small : |y| ≤ 2/3*m) (e : |x+y-v| ≤ 4/3*u*m) :
      |((x-v)*(1+α)+y)*(1+β) - (x+y-v)| ≤ 3/4*u*m := by
    have hsub : |x-v| ≤ 11/16*m := by
      have h := (abs_sub (x+y-v) y).trans (add_le_add e small)
      rw [show x+y-v-y = x-v by ring] at h
      linarith only [h,mul_le_mul_of_nonneg_right unit hm]
    have h₁ : |(x-v)*α| ≤ 11/16*u*m := by
      rw [abs_mul]
      exact (mul_le_mul hsub ha (abs_nonneg _) (by positivity)).trans_eq (by ring)
    have hsum : |(x-v)*(1+α)+y| ≤ 3*u*m := by
      rw [show (x-v)*(1+α)+y = x+y-v+(x-v)*α by ring]
      exact ((abs_add_le _ _).trans (add_le_add e h₁)).trans
        (by linarith only [mul_nonneg hu hm])
    have h₂ : |((x-v)*(1+α)+y)*β| ≤ 3*u*m*(1/64) := by
      rw [abs_mul]
      exact mul_le_mul hsum (hb.trans unit) (abs_nonneg _) (by positivity)
    rw [show ((x-v)*(1+α)+y)*(1+β) - (x+y-v) =
      (x-v)*α + ((x-v)*(1+α)+y)*β by ring]
    exact ((abs_add_le _ _).trans (add_le_add h₁ h₂)).trans
      (by linarith only [mul_nonneg hu hm])
  unfold recover
  split
  · exact aux a b (by linarith) hv
  · rw [add_comm a b] at hv ⊢
    exact aux b a (by linarith) hv

/-- Bounds on the ordinary running sum, the accumulated correction,
and the error before the final rounding. -/
private theorem Compensated.bounds (h : Compensated u n xs s c) (hu : 0 ≤ u)
    (unit : u ≤ 1/64) (small : (n:ℝ) * u ≤ 1/4) :
    |s| ≤ (1 + 4/3 * (n*u)) * mass xs ∧
    |c| ≤ 3 * (n*u) * mass xs ∧
    |s+c-total xs Part.y| ≤ (3/4*(n*u) + 9/4*(n*u)^2) * mass xs := by
  induction h with
  | first a => simp [mass,total]
  | @add n xs s c h a δ ξ α β hd hx ha hb ih =>
    rw [Nat.cast_succ] at small ⊢
    obtain ⟨hs,hc,he⟩ := ih (by linarith only [small,hu])
    let d := (n:ℝ)*u
    let m := mass (a :: xs)
    have hd0 : 0 ≤ d := by unfold d; positivity
    have md : 0 ≤ m := mass_nonneg _
    have meq : m = |a.y| + mass xs := rfl
    have mle : mass xs ≤ m := by rw [meq]; exact le_add_of_nonneg_left (abs_nonneg _)
    have ds : d + u ≤ 1/4 := by unfold d; linarith only [small]
    have terms : |s| + |a.y| ≤ (1+4/3*d)*m := by
      refine (add_le_add hs le_rfl).trans ?_
      change (1+4/3*d)*mass xs + |a.y| ≤ _
      rw [meq]
      linarith only [mul_nonneg hd0 (abs_nonneg a.y)]
    have sum := (abs_add_le s a.y).trans terms
    have cap : |s| + |a.y| ≤ 4/3*m := terms.trans
      (mul_le_mul_of_nonneg_right (by linarith only [ds,hu]) md)
    have residual : |(s+a.y)*δ| ≤ 4/3*u*m := by
      rw [abs_mul]
      exact (mul_le_mul ((abs_add_le _ _).trans cap) hd (abs_nonneg _) (by positivity)).trans_eq
        (by ring)
    let v := (s+a.y)*(1+δ)
    let r := recover s a.y v α β
    have hv : |s+a.y-v| ≤ 4/3*u*m := by
      rw [show s+a.y-v = -((s+a.y)*δ) by unfold v; ring,abs_neg]
      exact residual
    have hr : |r-(s+a.y-v)| ≤ 3/4*u*m := residual_bound hu unit md cap hv ha hb
    have hr' : |r| ≤ 25/12*u*m := by
      have h := (abs_add_le (r-(s+a.y-v)) (s+a.y-v)).trans (add_le_add hr hv)
      rw [sub_add_cancel] at h
      exact h.trans_eq (by ring)
    have comp : |c+r| ≤ (3*d + 25/12*u)*m := by
      refine (abs_add_le _ _).trans ?_
      rw [add_mul (3*d) _ m]
      exact add_le_add (hc.trans (mul_le_mul_of_nonneg_left mle (by positivity))) hr'
    have corr : |(c+r)*ξ| ≤ u*(3*d + 25/12*u)*m := by
      rw [abs_mul]
      exact (mul_le_mul comp hx (abs_nonneg _) (by positivity)).trans_eq (by ring)
    have update : ((n:ℝ)+1)*u = d+u := by unfold d; ring
    rw [update]
    refine ⟨?_,?_,?_⟩
    · rw [mul_add,mul_one]
      exact ((abs_add_le _ _).trans (add_le_add sum residual)).trans_eq (by unfold m; ring)
    · rw [mul_add,mul_one]
      refine ((abs_add_le _ _).trans (add_le_add comp corr)).trans ?_
      change _ ≤ 3*(d+u)*m
      rw [← add_mul]
      apply mul_le_mul_of_nonneg_right _ md
      linarith only [hu,mul_le_mul_of_nonneg_left ds hu,sq_nonneg u]
    · change |v + (c+r)*(1+ξ) - total (a::xs) Part.y| ≤ _
      have eq : v + (c+r)*(1+ξ) - total (a::xs) Part.y =
          s+c-total xs Part.y + (r-(s+a.y-v)) + (c+r)*ξ := by
        simp only [total,List.map_cons,List.sum_cons]
        ring
      rw [eq]
      have he' : |s+c-total xs Part.y| ≤ (3/4*d + 9/4*d^2)*m :=
        he.trans (mul_le_mul_of_nonneg_left mle (by positivity))
      have prev := (abs_add_le _ _).trans (add_le_add he' hr)
      refine ((abs_add_le _ _).trans (add_le_add prev corr)).trans ?_
      change _ ≤ (3/4*(d+u) + 9/4*(d+u)^2)*m
      rw [← add_mul,← add_mul]
      apply mul_le_mul_of_nonneg_right _ md
      linarith only [mul_nonneg hd0 hu,sq_nonneg u]

private theorem Compensated.error (h : Compensated u n xs s c) (hu : 0 ≤ u)
    (unit : u ≤ 1/64) (pos : 0 < n) (small : (n:ℝ)*u ≤ 1/4) {δ : ℝ} (hd : |δ| ≤ u) :
    |(s+c)*(1+δ) - total xs Part.y| ≤ (↑(2*n) : ℝ)*u*mass xs := by
  let d := (n:ℝ)*u
  have hd0 : 0 ≤ d := by unfold d; positivity
  have hm := mass_nonneg xs
  let b := 3/4*d + 9/4*d^2
  have hb : 0 ≤ b := by unfold b; positivity
  have he : |s+c-total xs Part.y| ≤ b*mass xs := (h.bounds hu unit small).2.2
  have ht : |s+c| ≤ (1+b)*mass xs := by
    have ha := (abs_add_le (s+c-total xs Part.y) (total xs Part.y)).trans
      (add_le_add he (mass_bound xs))
    rw [sub_add_cancel] at ha
    exact ha.trans_eq (by ring)
  have hmul := mul_le_mul ht hd (abs_nonneg _) (by positivity)
  rw [show (s+c)*(1+δ) - total xs Part.y = s+c-total xs Part.y + (s+c)*δ by ring]
  rw [← abs_mul] at hmul
  refine ((abs_add_le _ _).trans (add_le_add he hmul)).trans ?_
  have hcap : d ≤ 1/4 := small
  have coef : b + (1+b)*u ≤ 2*d := by
    have hdu : u ≤ d := le_mul_of_one_le_left hu (by exact_mod_cast pos)
    have bcap : b ≤ 21/16*d := by
      unfold b
      linarith only [mul_le_mul_of_nonneg_right hcap hd0]
    have extra := mul_le_mul bcap unit hu (by positivity)
    rcases le_or_gt d (1/16) with low|high
    · unfold b at extra ⊢
      linarith only [hd0,extra,hdu,mul_le_mul_of_nonneg_right low hd0]
    · linarith only [extra,unit,high,bcap]
  push_cast
  exact (show _ = (b + (1+b)*u)*mass xs by ring).le.trans
    ((mul_le_mul_of_nonneg_right coef hm).trans_eq (by unfold d; ring))

/-- Distribute a signed perturbation over the absolute term magnitudes. -/
private theorem perturb {a : Part} {r : ℕ} (ev : Evaluation u η k a.x a.y a.A a.R)
    (he : 0 ≤ η) (pos : 0 < r) {α : ℝ} (hα : |α| ≤ r*u) :
    Evaluation u η (k+r) a.x (a.y + α*|a.y|) a.A a.R := by
  have hz : |(0:ℝ)| ≤ 4*η*a.R := by
    rw [abs_zero]
    exact mul_nonneg (by positivity) a.nonneg
  rcases le_total 0 a.y with h|h
  · rw [abs_of_nonneg h,show a.y+α*a.y = a.y*(1+α)+0 by ring]
    exact .charge r pos ev hα hz
  · rw [abs_of_nonpos h,show a.y+α*(-a.y) = a.y*(1+(-α))+0 by ring]
    exact .charge r pos ev (by rwa [abs_neg]) hz

private theorem Compensated.perturb_all (h : Compensated u n xs s c)
    (inputs : ∀ a ∈ xs, Evaluation u η k a.x a.y a.A a.R)
    (he : 0 ≤ η) {r : ℕ} (pos : 0 < r) {α : ℝ} (hα : |α| ≤ r*u) :
    Evaluation u η (k+r) (total xs Part.x) (total xs Part.y + α*mass xs)
      (total xs Part.A) (total xs Part.R) := by
  induction h with
  | first a => simpa [total,mass] using perturb (inputs a (by simp)) he pos hα
  | @add n xs s c _ a _ _ _ _ _ _ _ _ ih =>
    have h₁ := perturb (inputs a (by simp)) he pos hα
    have h₂ := ih (fun b hb => inputs b (List.mem_cons_of_mem _ hb))
    have eq : total (a::xs) Part.y + α*mass (a::xs) =
        (a.y + α*|a.y|) + (total xs Part.y + α*mass xs) := by
      simp only [mass,total,List.map_cons,List.sum_cons]
      ring
    rw [eq]
    exact .add h₁ h₂

/-- A compensated sum of n+1 operands fits the same majorants as a
plain sum with 2n rounding charges, even allowing relative rounding
errors in both operations that recover the residual. -/
theorem compensated_sum (h : Compensated u n xs s c)
    (inputs : ∀ a ∈ xs, Evaluation u η k a.x a.y a.A a.R)
    (hu : 0 ≤ u) (unit : u ≤ 1/64) (he : 0 ≤ η) (pos : 0 < n) (small : (n:ℝ)*u ≤ 1/4)
    {δ : ℝ} (hd : |δ| ≤ u) :
    Evaluation u η (k+2*n) (total xs Part.x) ((s+c)*(1+δ))
      (total xs Part.A) (total xs Part.R) := by
  have bound := h.error hu unit pos small hd
  have pos' : 0 < 2*n := by omega
  rcases (mass_nonneg xs).eq_or_lt with hz|hp
  · rw [← hz,mul_zero,abs_nonpos_iff,sub_eq_zero] at bound
    rw [bound]
    simpa using h.perturb_all inputs he pos' (α := 0) (by rw [abs_zero]; positivity)
  let α := ((s+c)*(1+δ)-total xs Part.y) / mass xs
  have hα : |α| ≤ (↑(2*n) : ℝ)*u := by
    rw [show |α| = _ from abs_div _ _,abs_of_pos hp]
    exact (div_le_iff₀ hp).mpr bound
  have adj := h.perturb_all inputs he pos' hα
  rw [show α * mass xs = _ from div_mul_cancel₀ _ hp.ne',add_sub_cancel] at adj
  exact adj

/-- The global charge budget implies the local size condition of the
compensated sum proof and gives the stated two-majorant error bound. -/
theorem compensated_native_error (h : Compensated u n xs s c)
    (inputs : ∀ a ∈ xs, Evaluation u η k a.x a.y a.A a.R)
    (unit : u ≤ 1/64) (he : 0 ≤ η) (tiny : 4*η ≤ u) (pos : 0 < n)
    (budget : ((k+2*n : ℕ) : ℝ)*u < 1/2) {δ : ℝ} (hd : |δ| ≤ u) :
    let K : ℝ := ↑(k+2*n)
    |(s+c)*(1+δ) - total xs Part.x| ≤
      K / (1 - K*u) * (u*total xs Part.A + 256*η*total xs Part.R) := by
  have hu : 0 ≤ u := by linarith only [he,tiny]
  have localBudget : (n:ℝ)*u ≤ 1/4 := by
    push_cast at budget
    linarith only [budget,mul_nonneg (Nat.cast_nonneg k) hu]
  exact (compensated_sum h inputs hu unit he pos localBudget hd).native_error he tiny budget

private theorem majorants {x y A R : ℝ} (ev : Evaluation u η k x y A R) :
    |x| ≤ A ∧ A ≤ R := by
  induction ev with
  | input size major => exact ⟨size,major⟩
  | neg _ h => simpa only [abs_neg] using h
  | add _ _ h g =>
    exact ⟨(abs_add_le _ _).trans (add_le_add h.1 g.1),add_le_add h.2 g.2⟩
  | mul _ _ h g =>
    exact ⟨by rw [abs_mul]; exact mul_le_mul h.1 g.1 (abs_nonneg _) ((abs_nonneg _).trans h.1),
      mul_le_mul h.2 g.2 ((abs_nonneg _).trans g.1) ((abs_nonneg _).trans (h.1.trans h.2))⟩
  | charge _ _ _ _ _ h => exact h

/-- At a node with the stated majorant, even a factor of two in the
symmetric read-out leaves the magnitude below two to the power 503. -/
theorem overflow_margin {x y A R r : ℝ} (ev : Evaluation u η k x y A R)
    (he : 0 ≤ η) (tiny : 256*η ≤ u) (budget : (k:ℝ)*u < 1/2)
    (guard : R ≤ 2^500) (scale : |r| ≤ 2) : |r*y| < 2^503 := by
  obtain ⟨hx,ha⟩ := ev.majorants
  have hr := (abs_nonneg _).trans (hx.trans ha)
  have hu : 0 ≤ u := by linarith
  have hd : 0 < 1 - k*u := by linarith
  have err : |y-x| ≤ 2*R := by
    refine (ev.native_error he (by linarith) budget).trans ?_
    rw [div_mul_eq_mul_div,div_le_iff₀ hd]
    have h₁ := mul_le_mul_of_nonneg_left ha hu
    have h₂ := mul_le_mul_of_nonneg_right tiny hr
    have h₃ : u*A + 256*η*R ≤ 2*u*R := by linarith only [h₁,h₂]
    linarith only [mul_le_mul_of_nonneg_left h₃ (Nat.cast_nonneg k),
      mul_le_mul_of_nonneg_right budget.le hr]
  have bound := (abs_add_le (y-x) x).trans (add_le_add err (hx.trans ha))
  rw [sub_add_cancel] at bound
  rw [abs_mul]
  refine (mul_le_mul scale bound (abs_nonneg _) (by norm_num)).trans_lt ?_
  rw [show 503 = 500 + 3 by rfl,pow_add]
  have hp : (0:ℝ) < 2^500 := by positivity
  generalize (2:ℝ)^500 = z at guard hp ⊢
  linarith only [guard,hp]

end Minlp.IntegerQuadratic.Evaluation

/-! ## Rational elimination before enumeration

At each pivot, divide the leading row by the pivot, update the trailing
matrix and right side, and solve the smaller system. Back substitution
uses the stored ratios. The arithmetic count includes all entries of
the trailing matrix even though symmetry could save work.
-/

namespace Minlp.IntegerQuadratic.Elimination
open Finset

abbrev Vec (n : ℕ) := Fin n → ℚ
abbrev Mat (n : ℕ) := Fin n → Fin n → ℚ

structure Answer (n : ℕ) where
  T : Mat n
  D : Vec n
  u : Vec n

structure Work (α : Type) where
  val : α
  ops : ℕ

variable {n : ℕ}

def batch {α : Type} (f : Fin n → Work α) : Work (Fin n → α) :=
  ⟨fun i => (f i).val, ∑ i, (f i).ops⟩

def divide (a b : ℚ) : Work ℚ := ⟨a / b, 1⟩
def reduce (x a b : ℚ) : Work ℚ := ⟨x - a*b, 2⟩

def ratios (Q : Mat (n+1)) := batch fun i : Fin n => divide (Q 0 i.succ) (Q 0 0)

def trailing (Q : Mat (n+1)) (a : Vec n) := batch fun i : Fin n => batch fun j : Fin n =>
  reduce (Q i.succ j.succ) (a i) (Q 0 j.succ)

def right (b : Vec (n+1)) (a : Vec n) := batch fun i : Fin n =>
  reduce (b i.succ) (a i) (b 0)

def subtract : (n : ℕ) → ℚ → Vec n → Vec n → Work ℚ
  | 0, x, _, _ => ⟨x,0⟩
  | n+1, x, a, u =>
    let first := reduce x (a 0) (u 0)
    let rest := subtract n first.val (a ∘ Fin.succ) (u ∘ Fin.succ)
    ⟨rest.val, first.ops + rest.ops⟩

private theorem subtract_eq (x : ℚ) (a u : Vec n) :
    subtract n x a u = ⟨x - ∑ i, a i * u i, 2*n⟩ := by
  induction n generalizing x with
  | zero => simp [subtract]
  | succ n ih =>
    rw [subtract,Fin.sum_univ_succ]
    simp only [ih,reduce,Function.comp_apply,sub_sub]
    congr 1
    omega

/-- One division followed by a subtraction of each scaled coordinate. -/
def recover (b d : ℚ) (a u : Vec n) : Work ℚ :=
  let start := divide b d
  let rest := subtract n start.val a u
  ⟨rest.val, start.ops + rest.ops⟩

def join (d : ℚ) (a : Vec n) (first : ℚ) (sub : Answer n) : Answer (n+1) :=
  ⟨Fin.cons (Fin.cons 1 a) (fun i => Fin.cons 0 (sub.T i)),
   Fin.cons d sub.D, Fin.cons first sub.u⟩

def solve : (n : ℕ) → Mat n → Vec n → Work (Answer n)
  | 0, _, _ => ⟨⟨0,0,0⟩,0⟩
  | n+1, Q, b =>
    let a := ratios Q
    let M := trailing Q a.val
    let r := right b a.val
    let sub := solve n M.val r.val
    let first := recover (b 0) (Q 0 0) a.val sub.val.u
    ⟨join (Q 0 0) a.val first.val sub.val,
      a.ops + M.ops + r.ops + sub.ops + first.ops⟩

/-- Each step costs two operations per trailing entry, five per
remaining coordinate and one division for the leading unknown. -/
theorem step_cost (Q : Mat (n+1)) (b : Vec (n+1)) :
    (solve (n+1) Q b).ops =
      (solve n (trailing Q (ratios Q).val).val (right b (ratios Q).val).val).ops +
        (2*n^2 + 5*n + 1) := by
  rw [solve]
  simp [ratios,trailing,right,recover,subtract_eq,batch,divide,reduce]
  ring

/-- The rational factorization and solve use at most twice n cubed arithmetic
operations when the right side is supplied. -/
theorem cubic (Q : Mat n) (b : Vec n) : (solve n Q b).ops ≤ 2*n^3 := by
  induction n with
  | zero => exact le_rfl
  | succ n ih =>
    rw [step_cost]
    refine (Nat.add_le_add_right (ih _ _) _).trans ?_
    nlinarith

def row (Q : Mat n) (x : Vec n) (i : Fin n) := ∑ j, Q i j * x j

def Positive (Q : Mat n) := ∀ x : Vec n, x ≠ 0 → 0 < ∑ i, x i * row Q x i

structure Valid (Q : Mat n) (b : Vec n) (out : Answer n) : Prop where
  factor : ∀ i j, Q i j = ∑ k, out.T k i * out.D k * out.T k j
  upper : ∀ i j, j < i → out.T i j = 0
  unit : ∀ i, out.T i i = 1
  pivot : ∀ i, 0 < out.D i
  solved : ∀ i, row Q out.u i = b i

variable {Q : Mat (n+1)} {b : Vec (n+1)}

private theorem pivot (pd : Positive Q) : 0 < Q 0 0 := by
  let x : Vec (n+1) := Fin.cons 1 0
  have hn : x ≠ 0 := fun h => by simpa [x] using congrFun h 0
  simpa [Fin.sum_univ_succ,x,row] using pd x hn

private theorem scaled (pos : 0 < Q 0 0) (i : Fin n) :
    (ratios Q).val i * Q 0 0 = Q 0 i.succ :=
  div_mul_cancel₀ _ pos.ne'

private theorem top_row (pos : 0 < Q 0 0) (r : ℚ) (u : Vec n) :
    row Q (Fin.cons (recover r (Q 0 0) (ratios Q).val u).val u) 0 = r := by
  rw [row,Fin.sum_univ_succ,Fin.cons_zero]
  simp only [Fin.cons_succ,recover,subtract_eq,divide,mul_sub,mul_div_cancel₀ _ pos.ne',mul_sum]
  have eq (i : Fin n) : Q 0 0 * ((ratios Q).val i * u i) = Q 0 i.succ * u i := by
    rw [← mul_assoc,mul_comm (Q 0 0),scaled pos]
  simp only [eq,sub_add_cancel]

private theorem lower_row (pos : 0 < Q 0 0) (sym : ∀ i j, Q i j = Q j i)
    (z : ℚ) (u : Vec n) (i : Fin n) :
    row Q (Fin.cons z u) i.succ = (ratios Q).val i * row Q (Fin.cons z u) 0 +
      row (trailing Q (ratios Q).val).val u i := by
  rw [row,Fin.sum_univ_succ,row,Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, mul_add, ← mul_assoc,scaled pos,
    sym i.succ 0,row,trailing,batch,reduce,sub_mul,sum_sub_distrib,mul_sum]
  simp only [mul_assoc]
  ring

private theorem smaller (pos : 0 < Q 0 0) (sym : ∀ i j, Q i j = Q j i)
    (pd : Positive Q) : Positive (trailing Q (ratios Q).val).val := by
  intro u hu
  let z := (recover 0 (Q 0 0) (ratios Q).val u).val
  have hn : (Fin.cons z u : Vec (n+1)) ≠ 0 := by
    intro h
    exact hu (funext fun i => by simpa using congrFun h i.succ)
  have h := pd _ hn
  have hz : row Q (Fin.cons z u) 0 = 0 := top_row pos 0 u
  rw [Fin.sum_univ_succ] at h
  simpa only [Fin.cons_succ,lower_row pos sym,hz,mul_zero,add_zero,zero_add] using h

private theorem symmetric (sym : ∀ i j, Q i j = Q j i) (i j : Fin n) :
    (trailing Q (ratios Q).val).val i j = (trailing Q (ratios Q).val).val j i := by
  change Q i.succ j.succ - Q 0 i.succ / Q 0 0 * Q 0 j.succ =
    Q j.succ i.succ - Q 0 j.succ / Q 0 0 * Q 0 i.succ
  rw [sym i.succ j.succ]
  ring

private theorem extend (pos : 0 < Q 0 0) (sym : ∀ i j, Q i j = Q j i)
    {sub : Answer n}
    (ok : Valid (trailing Q (ratios Q).val).val (right b (ratios Q).val).val sub) :
    Valid Q b (join (Q 0 0) (ratios Q).val
      (recover (b 0) (Q 0 0) (ratios Q).val sub.u).val sub) := by
  constructor
  · intro i j
    rw [Fin.sum_univ_succ]
    cases i using Fin.cases <;> cases j using Fin.cases
    · simp [join]
    · simp only [join,Fin.cons_zero,Fin.cons_succ,zero_mul,sum_const_zero,add_zero,one_mul]
      rw [mul_comm,scaled pos]
    · rename_i i
      simp [join,scaled pos,sym i.succ 0]
    · rename_i i j
      simp only [join,Fin.cons_zero,Fin.cons_succ,← ok.factor,scaled pos]
      change Q i.succ j.succ = Q 0 i.succ * (Q 0 j.succ / Q 0 0) +
        (Q i.succ j.succ - Q 0 i.succ / Q 0 0 * Q 0 j.succ)
      ring
  · intro i j h
    cases i using Fin.cases <;> cases j using Fin.cases <;> simp [join] at h ⊢
    exact ok.upper _ _ h
  · intro i
    cases i using Fin.cases <;> simp [join,ok.unit]
  · intro i
    cases i using Fin.cases
    · exact pos
    · exact ok.pivot _
  · intro i
    cases i using Fin.cases
    · exact top_row pos _ _
    · rename_i i
      simp only [join,lower_row pos sym,top_row pos,ok.solved,right,batch,reduce]
      ring

/-- Symmetric positive definite rational data suffice for the recursion
to produce every factorization and solve identity. -/
theorem correct {n : ℕ} (Q : Mat n) (b : Vec n)
    (sym : ∀ i j, Q i j = Q j i) (pd : Positive Q) : Valid Q b (solve n Q b).val := by
  induction n with
  | zero => constructor <;> intro i <;> exact Fin.elim0 i
  | succ n ih =>
    have p := pivot pd
    rw [solve]
    exact extend p sym (ih _ _ (symmetric sym) (smaller p sym pd))

/-- A successful pivot test suffices. No positive definiteness
hypothesis is needed when the computed pivots are checked. -/
theorem validated {n : ℕ} (Q : Mat n) (b : Vec n)
    (sym : ∀ i j, Q i j = Q j i) (pos : ∀ i, 0 < (solve n Q b).val.D i) :
    Valid Q b (solve n Q b).val := by
  induction n with
  | zero => constructor <;> intro i <;> exact Fin.elim0 i
  | succ n ih =>
    rw [solve] at pos ⊢
    have p : 0 < Q 0 0 := by simpa only [join,Fin.cons_zero] using pos 0
    exact extend p sym (ih _ _ (symmetric sym) fun i => by
      simpa only [join,Fin.cons_succ] using pos i.succ)

/-- The rational calculation supplies the real model used for the
square decomposition and the search. -/
def model (Q : Mat n) (b : Vec n) (c : ℚ)
    (sym : ∀ i j, Q i j = Q j i)
    (pos : ∀ i, 0 < (solve n Q (fun j => (-1/2:ℚ) * b j)).val.D i) : Model (Fin n) :=
  let rhs := fun i => (-1/2:ℚ) * b i
  let sol := (solve n Q rhs).val
  let valid := validated Q rhs sym pos
  { Q := Matrix.of fun i j => (Q i j : ℝ)
    b := fun i => b i
    c := c
    T := Matrix.of fun i j => (sol.T i j : ℝ)
    D := fun i => sol.D i
    u := fun i => sol.u i
    factor := by
      ext i j
      rw [Matrix.mul_apply]
      simp only [Matrix.mul_diagonal, Matrix.transpose_apply, Matrix.of_apply]
      exact_mod_cast valid.factor i j
    upper := by
      intro i j h
      simp [sol,valid.upper i j h]
    unit := by
      intro i
      simp [sol,valid.unit i]
    pivot := by
      intro i
      exact_mod_cast valid.pivot i
    stationary := by
      funext i
      simp only [Matrix.mulVec,dotProduct,Matrix.of_apply,Pi.smul_apply,smul_eq_mul]
      have h := congrArg (fun q : ℚ => (q : ℝ)) (valid.solved i)
      simpa [row,rhs,sol] using h }

private theorem rational_positive (Q : Mat n)
    (h : ∀ x : Fin n → ℝ, x ≠ 0 → 0 < Pedigree.quad (Matrix.of fun i j => (Q i j : ℝ)) x) :
    Positive Q := by
  intro x hx
  have hn : (fun i => (x i : ℝ)) ≠ 0 := by
    intro hzero
    apply hx
    funext i
    simpa using congrFun hzero i
  have hpos := h _ hn
  simp only [Pedigree.quad,dotProduct,Matrix.mulVec,Matrix.of_apply] at hpos
  unfold row
  exact_mod_cast hpos

/-- The pivot test decides real positive definiteness of the input. -/
theorem pivots_iff_positive (Q : Mat n) (b : Vec n) (sym : ∀ i j, Q i j = Q j i) :
    (∀ i, 0 < (solve n Q (fun j => (-1/2:ℚ) * b j)).val.D i) ↔
    ∀ x : Fin n → ℝ, x ≠ 0 → 0 < Pedigree.quad (Matrix.of fun i j => (Q i j : ℝ)) x := by
  constructor
  · intro h x hx
    exact (model Q b 0 sym h).positive hx
  · intro h
    exact (correct Q _ sym (rational_positive Q h)).pivot

/-- One solve for each coordinate supplies the columns in the
sublevel bounds used by the second error calculation. -/
theorem columns (Q : Mat n) (b : Vec n) (c : ℚ)
    (sym : ∀ i j, Q i j = Q j i)
    (pos : ∀ i, 0 < (solve n Q (fun j => (-1/2:ℚ) * b j)).val.D i)
    (i : Fin n) :
    (model Q b c sym pos).Q *ᵥ (fun j => ((solve n Q (Pi.single i 1)).val.u j : ℝ)) =
      Pi.single i 1 := by
  have pd := rational_positive Q ((pivots_iff_positive Q b sym).mp pos)
  funext j
  have h := congrArg (fun q : ℚ => (q : ℝ)) ((correct Q (Pi.single i 1) sym pd).solved j)
  simp only [model,Matrix.mulVec,dotProduct,Matrix.of_apply]
  by_cases eq : j = i <;> simpa [row,Pi.single_apply,eq] using h

end Minlp.IntegerQuadratic.Elimination
