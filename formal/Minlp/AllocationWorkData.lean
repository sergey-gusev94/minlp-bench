module

public import Minlp.AllocationWorkTrial

@[expose] public section

/-!
# Input to a reduced allocation problem

The graph and square index map specify which inputs to read. An absent
product gives a zero input. Each ordered edge and each square has a single
coefficient. The two orientations of an edge can both be present.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset AllocationSupport AllocationSupport.Rational

variable {V J L I : Type*} {E : V → V → Prop} {b : ℕ}

/-- A table indexed by ordered pairs, extended by zero at absent inputs. -/
def lookup (p q : I → V) (w : I → ℚ) (i j : V) :=
  read (Function.extend (fun a => (p a,q a)) w (fun _ => 0) (i,j))

private theorem lookup_size (p q : I → V) (w : I → ℚ) (i j : V)
    (hw : ∀ i, Small b (w i)) : Sized b 1 (lookup p q w i j) := by
  classical
  unfold lookup
  apply Sized.input
  rw [Function.extend_def]
  split
  · exact hw _
  · exact Small.zero b

private theorem lookup_eq [DecidableEq V] [Fintype I] (p q : I → V) (w : I → ℚ)
    (i j : V) (hf : Function.Injective (fun a => (p a,q a))) :
    (lookup p q w i j).result = Direction.products p q w i j := by
  simp only [lookup,read_val,Direction.products]
  by_cases h : ∃ a, (p a,q a) = (i,j)
  · obtain ⟨a,ha⟩ := h
    obtain ⟨rfl,rfl⟩ := Prod.mk.inj ha
    rw [hf.extend_apply,Finset.sum_eq_single a]
    · simp
    · intro k _ hk
      split_ifs with hp hq
      · exact (hk (hf (Prod.ext hp hq))).elim
      all_goals rfl
    · simp
  · rw [Function.extend_apply' _ _ _ h]
    symm
    apply sum_eq_zero
    intro k _
    split_ifs with hp hq
    · exact (h ⟨k,Prod.ext hp hq⟩).elim
    all_goals rfl

variable (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ) (D : Direction E L) (ℓ : L → V)

structure DataSize (b : ℕ) : Prop where
  positive : 1 ≤ b
  ha : ∀ j i, Small b (A j i)
  hh : ∀ j, Small b (h j)
  hu : ∀ i, Small b (u i)

structure DirectionSize (b : ℕ) : Prop where
  mean : ∀ i, Small b (D.mean i)
  edge : ∀ e, Small b (D.edge e)
  square : ∀ j, Small b (D.square j)

def raw (i j : V) :=
  add (lookup (fun e => e.val.1) (fun e => e.val.2) D.edge i j)
    (lookup ℓ ℓ D.square i j)

def quadratic (i j : V) := div (add (raw D ℓ i j) (raw D ℓ j i)) (read 2)
def linear (i : V) := div (sub (read 0) (read (D.mean i))) (read 2)

variable [DecidableEq V]

/-- T fixes upper coordinates. All coordinates outside the union
are zero, so they contribute nothing to the equality rows. -/
def restrictTo (Q : V → V → Run ℚ) (v : V → Run ℚ) (T F : Finset V) :
    Problem (Coordinates T F) J where
  A j i := read (A j i)
  h j := read (h j)
  l i := read (faceLower u T i)
  u i := read (u i)
  Q i j := Q i j
  v i := v i

def objective := restrictTo A h u (quadratic D ℓ) (linear D)
def zeroCost := restrictTo A h u (fun _ _ => read 0) (fun _ => read 0)

variable {A h u D ℓ} (T F : Finset V)

theorem DataSize.restrictTo (ha : DataSize A h u b)
    {Q : V → V → Run ℚ} {v : V → Run ℚ}
    (hq : ∀ i j, Sized b 9 (Q i j)) (hv : ∀ i, Sized b 9 (v i)) :
    (AllocationWork.restrictTo A h u Q v T F).InputSize b := by
  refine ⟨ha.positive,fun j i => Sized.input (ha.ha j i),fun j => Sized.input (ha.hh j),
    ?_,fun i => Sized.input (ha.hu i),fun i j => hq i j,fun i => hv i⟩
  intro i
  change Sized b 1 (read (faceLower u T i))
  apply Sized.input
  unfold faceLower
  split
  · exact ha.hu _
  · exact Small.zero b

theorem DataSize.objective (ha : DataSize A h u b) (hd : DirectionSize D b) (ℓ : L → V) :
    (AllocationWork.objective A h u D ℓ T F).InputSize b := by
  have hr (i j) : Sized b 3 (raw D ℓ i j) :=
    (lookup_size _ _ _ _ _ hd.edge).plus (lookup_size _ _ _ _ _ hd.square)
  have ht := Sized.input (Problem.two ha.positive)
  exact ha.restrictTo T F (fun i j => ((hr i j).plus (hr j i)).divide ht)
    (fun i => (((Sized.input (Small.zero b)).minus (Sized.input (hd.mean i))).divide ht).mono
      (by decide))

theorem DataSize.zeroCost (ha : DataSize A h u b) :
    (AllocationWork.zeroCost A h u T F).InputSize b :=
  ha.restrictTo T F (fun _ _ => (Sized.input (Small.zero b)).mono (by decide))
    (fun _ => (Sized.input (Small.zero b)).mono (by decide))

variable [Fintype V] [Fintype L] [DecidableRel E]

theorem quadratic_eq (hi : Function.Injective ℓ) (D : Direction E L) (i j : V) :
    (quadratic D ℓ i j).result = D.matrix ℓ i j := by
  have hraw (x y : V) : (raw D ℓ x y).result = D.raw ℓ x y := by
    unfold raw Direction.raw
    rw [add_val,lookup_eq _ _ _ _ _ (fun _ _ e => Subtype.ext e),
      lookup_eq _ _ _ _ _ (fun _ _ e => hi (congrArg Prod.fst e))]
  rw [quadratic,div_val,add_val,hraw,hraw,read_val,Direction.matrix]

omit [Fintype V] [Fintype L] [DecidableRel E] [DecidableEq V] in
theorem linear_eq (D : Direction E L) (i : V) :
    (linear D i).result = D.linear i := by simp [linear,Direction.linear]

end Minlp.AllocationWork
