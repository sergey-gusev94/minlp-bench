module

public import Minlp.ActivationWorkSchedule

@[expose] public section

/-!
# A polynomial bound for the signed activation search

All sizes refer to the arrays of the factored signed model, including
the supplied bounds and every mode. The bisection, symbolic cells and
fixed-mask solves use the same lines. Exact convex QP, rational LP with
basic solutions, determinants, submodular minimization and comparison
of fixed-degree radical expressions have external per-call prices.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset RationalPolytopeQP ActivationCovers ActivationCovers.Signed
open scoped Classical

theorem ProgramSize.mono {I J : Type*} {P : Program I J} {k l : ℕ}
    (h : ProgramSize P k) (le : k ≤ l) : ProgramSize P l :=
  ⟨fun j i => (h.lhs j i).mono le,fun j => (h.rhs j).mono le,
    fun i j => (h.q i j).mono le,fun i => (h.b i).mono le,h.constant.mono le⟩

namespace Loading

variable {B C T R : Type*} {J : B → Type*} [Fintype B] [Fintype C]
  [∀ b, Fintype (J b)] [Fintype T] [Fintype R] {D : Model C T R J}

def ShortRecord (g : Diagram D (length D))
    (r : D.jobs g.lines → Witness (Coord C J) (R ⊕ Sigma J ⊕ Sigma J)) :=
  ∀ j, (∀ i, Small g.stats.proofBits ((r j).x i)) ∧
    (∀ i, Small g.stats.proofBits ((r j).u i)) ∧
    Small g.stats.outputBits ((D.fixed j.val).value (r j).x)

theorem Diagram.records (g : Diagram D (length D)) :
    ∃ r, RationalPolytopeQP.Valid D.fixed (D.jobs g.lines) r ∧ ShortRecord g r := by
  obtain ⟨d,h⟩ := pack D
  choose r check point dual using fun j : D.jobs g.lines =>
    (h.fixed j.val).check D.symm (D.bounded_fixed j.val)
  refine ⟨r,check,fun j => ⟨point j,dual j,?_⟩⟩
  have p := (h.fixed j.val).mono (Nat.le_add_right _ g.stats.proofBits)
  exact p.value (fun i => (point j i).mono (Nat.le_add_left _ _))

/-- Every box oracle invocation is on a bounded rational instance. At
the terminal intervals any two regular descriptions give the isolator. -/
def Survey (D : Model C T R J) (N : ℕ) :=
  ∀ b, (run D b N).leaves.card ≤ Fintype.card (J b) ∧
    (queries D b N).card ≤ depth N * Fintype.card (J b)+2 ∧
    (∀ t ∈ queries D b N, Small (argument N) t ∧
      ∀ A, Query D b t A (oracleBound N)) ∧
    ∀ w ∈ (run D b N).leaves, Small (argument N) w.1 ∧ Small (argument N) w.2 ∧
      ∃ θ, Terminal D b w N θ

omit [Fintype R] [Fintype T] in
theorem Sized.survey {d : ℤ} {N : ℕ} (h : Sized D d N) : Survey D N := by
  intro b
  obtain ⟨l,q⟩ := run_count D b N
  obtain ⟨all,leaf⟩ := h.arguments b
  exact ⟨l,q,fun t ht => ⟨all t ht,(h.forced b t ht).2.2.2⟩,
    fun w hw => ⟨(leaf w hw).1,(leaf w hw).2,h.terminal b w hw⟩⟩

/-- For any fixed exponent on the individual primitive prices, one
polynomial suffices in every dimension. The certified output includes
all primal or dual witnesses, whether or not a feasible mode exists. -/
theorem signed_bound (e : ℕ) : ∃ a, ∀ {B C T R : Type*} {J : B → Type*}
    [Fintype B] [Fintype C] [∀ b, Fintype (J b)] [Fintype T] [Fintype R]
    (D : Model C T R J),
    Survey D (length D) ∧
    ∃ (g : Diagram D (length D)) (r : D.jobs g.lines →
        Witness (Coord C J) (R ⊕ Sigma J ⊕ Sigma J)),
      g.stats.record ≤ Counts.work e g.stats ∧ Counts.work e g.stats ≤ (length D+2)^a ∧
      g.lines.card ≤ Fintype.card (Sigma J) ∧
      g.list.card ≤ 1 + g.lines.card * (g.lines.card+1) / 2 ∧
      (D.jobs g.lines).card ≤ Fintype.card T * (1 + g.lines.card * (g.lines.card+1) / 2) ∧
      (∀ t w, w ∈ (D.rows t).domain → ∃ M ∈ g.list,
        Conditional D.block D.direction (D.feature w) M) ∧
      ShortRecord g r ∧ RationalPolytopeQP.Valid D.fixed (D.jobs g.lines) r ∧
      (((∀ j, (r j).feasible = false) ∧ ∀ z, ¬D.Below z) ∨
        ∃ j : D.jobs g.lines, Winner D.fixed (D.jobs g.lines) r j ∧
          (fun i => ((r j).x i : ℝ)) ∈ (D.fixed j).rows.domain ∧
          ∀ z, D.Below z ↔ ((D.fixed j).value (r j).x : ℝ) ≤ z) := by
  obtain ⟨a,ha⟩ := Counts.work_poly e
  refine ⟨a,?_⟩
  intro B C T R J _ _ _ _ _ D
  obtain ⟨d,h⟩ := pack D
  obtain ⟨g⟩ := h.diagram
  obtain ⟨r,valid,short⟩ := g.records
  obtain ⟨count,cover⟩ := g.cover
  refine ⟨h.survey,g,r,?_,ha g.stats,g.line_count,count,g.job_count,cover,short,valid,?_⟩
  · unfold Counts.work
    omega
  · rw [g.list_eq] at cover
    exact valid.solve (fun _ _ => D.symm) (fun _ _ => D.psd) D.Below (D.sublevels cover)

end Loading
end Minlp.ActivationWork
