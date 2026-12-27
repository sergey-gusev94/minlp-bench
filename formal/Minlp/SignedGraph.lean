module

public import Mathlib.Analysis.Convex.Hull
public import Mathlib.Basic.Real.Basic
public import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected

@[expose] public section

/-!
# Signed box moment hulls on graphs

The notation follows `report/theory/signed-star-hulls/method.tex`. A point
stores means, pair products and squares. An unobserved entry is unrestricted.
Thus the ambient space includes free coordinates for omitted loops and edges.
-/

noncomputable section
namespace Minlp.SignedGraph

abbrev Point (V : Type) := (V → ℝ) × (V → V → ℝ) × (V → ℝ)

variable {V : Type}

def atom (x : V → ℝ) : Point V := (x,fun i j => x i * x j,fun i => (x i)^2)

def box (V : Type) := {x : V → ℝ | ∀ i, x i ∈ Set.Icc (0 : ℝ) 1}

def moments (V : Type) := convexHull ℝ (atom '' box V)

def Signed (G : SimpleGraph V) (P N : Set V) (z : Point V) : Prop :=
  ∃ u ∈ moments V, (∀ i, u.1 i = z.1 i) ∧
    (∀ i j, G.Adj i j → u.2.1 i j = z.2.1 i j) ∧
    (∀ i ∈ P, u.2.2 i ≤ z.2.2 i) ∧ ∀ i ∈ N, z.2.2 i ≤ u.2.2 i

end Minlp.SignedGraph
