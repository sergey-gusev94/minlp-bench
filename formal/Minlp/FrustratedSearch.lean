module

public import Minlp.FrustratedScan

@[expose] public section

/-!
# Triangle and four-cycle separation

Each marked neighbour encountered at the end of a two-edge walk gives
a triangle. For an ordered opposite pair, the two lists of parity minima
give one cheapest odd mask if distinct middle vertices exist. Output is
streamed to the caller, so storage of rows retained by the caller is separate.
-/

noncomputable section
namespace Minlp.Frustrated.Short
open ShortestPathWork Finset
open scoped Classical

variable {V X : Type*}

def bits (x y : ℝ) (p : Bool) :=
  if atom false x + atom p y ≤ atom true x + atom (!p) y then (false,p)
  else (true,!p)

theorem bits_spec (x y : ℝ) (p : Bool) :
    let b := bits x y p
    b.1 ^^ b.2 = p ∧ atom b.1 x + atom b.2 y = two x y p := by
  rw [two_exact]
  dsimp only [bits]
  split
  next le => simp [min_eq_left le]
  next gt => simp [min_eq_right (le_of_not_ge gt)]

private theorem two_le (x y : ℝ) (a b : Bool) :
    two x y (a ^^ b) ≤ atom a x + atom b y := by
  rw [two_exact]
  cases a <;> simp

def h (t : V → V → ℝ) (u v : V) (p : Bool) (q : V) :=
  two (t u q) (t q v) p

/-- For fixed opposite vertices, the winning even and odd paths give
a minimum over all four-edge odd masks, in either order. -/
theorem four_minimum (t : V → V → ℝ) (u v : V) (l : List V) {x y : V}
    (win : (bestPair (h t u v false) (h t u v true) l).val = some (x,y)) :
    x ∈ l ∧ y ∈ l ∧ x ≠ y ∧
    ∀ i ∈ l, ∀ j ∈ l, i ≠ j → ∀ a b c d : Bool, (a ^^ b) ^^ (c ^^ d) = true →
      h t u v false x + h t u v true y ≤
        (atom a (t u i) + atom b (t i v)) + (atom c (t u j) + atom d (t j v)) := by
  have s := (bestPair_spec (h t u v false) (h t u v true) l).2
  rw [win] at s
  obtain ⟨hx,hy,ne,best⟩ := s
  refine ⟨hx,hy,ne,fun i hi j hj ij a b c d odd => ?_⟩
  have left := two_le (t u i) (t i v) a b
  have right := two_le (t u j) (t j v) c d
  cases p : a ^^ b <;> cases q : c ^^ d <;> simp only [p,q] at odd left right
  · contradiction
  · exact (best i hi j hj ij).trans (add_le_add left right)
  · rw [add_comm (atom a _ + _)]
    exact (best j hj i hi ij.symm).trans (add_le_add right left)
  contradiction

inductive Row (V : Type*)
  | triangle (u q v : V) (mask : Fin 3 → Bool)
  | square (u q v r : V) (even odd : Bool × Bool)

def tri (t : V → V → ℝ) (u q v : V) (k : Fin 3) : ℝ :=
  if k = 0 then t u q else if k = 1 then t q v else t v u

def triangles (t : V → V → ℝ) (emit : Row V → X → X) (u v : V) (x : X) :
    List V → Run X
  | [] => ⟨x,0⟩
  | q::l =>
    let r := triangles t emit u v x l
    let a := chooseMask (tri t u q v) 0
    ⟨emit (.triangle u q v a.val) r.val,r.steps+a.steps+1⟩

private theorem triangles_steps (t : V → V → ℝ) (emit : Row V → X → X)
    (u v : V) (x : X) (l : List V) : (triangles t emit u v x l).steps = 5*l.length := by
  induction l with
  | nil => simp [triangles]
  | cons q l ih =>
    simp only [triangles,ih,(chooseMask_spec (tri t u q v) 0).1,
      Fintype.card_fin,List.length_cons]
    omega

variable [LinearOrder V]

/-- Emit is a constant-time handoff. The test v ∈ adj u looks up the
neighbour mark of the current start. Only v > u needs an opposite-pair scan. -/
def inspect (N : Lists V) (t : V → V → ℝ) (emit : Row V → X → X) : Job V X :=
  fun u v l x =>
    let s := if v ∈ N.adj u then triangles t emit u v x l else ⟨x,0⟩
    if u < v then
      let q := bestPair (h t u v false) (h t u v true) l
      let y := match q.val with
        | none => s.val
        | some (i,j) => emit (.square u i v j (bits (t u i) (t i v) false)
            (bits (t u j) (t j v) true)) s.val
      ⟨y,s.steps + q.steps + 2⟩
    else ⟨s.val,s.steps+1⟩

private theorem inspect_bound (N : Lists V) (t : V → V → ℝ) (emit : Row V → X → X) :
    Bound N (inspect N t emit) (fun _ => True) 11 := by
  intro u v l _ x _
  refine ⟨trivial,?_⟩
  have le := (bestPair_spec (h t u v false) (h t u v true) l).1
  by_cases adj : v ∈ N.adj u <;> by_cases lt : u < v <;>
    simp only [inspect,adj,lt,ite_true,ite_false,triangles_steps] <;> omega

variable [Fintype V]

/-- This counts generation of the paths, the mark and reset scans,
both parity searches, mask selection and handoff of the candidate rows. -/
theorem separation_work (N : Lists V) (t : V → V → ℝ)
    (emit : Row V → X → X) (x : X) :
    (N.pass (inspect N t emit) x).steps ≤ 29 * N.W :=
  (N.pass_bound (inspect_bound N t emit) (x := x) trivial).2

end Minlp.Frustrated.Short
