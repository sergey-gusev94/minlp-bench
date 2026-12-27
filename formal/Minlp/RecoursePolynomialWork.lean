module

public import Minlp.RecourseConstructionWork
public import Mathlib.Algebra.Polynomial.Eval.Defs

@[expose] public section

/-!
# Polynomial work at every fixed recourse rank

The two explicit bounds are evaluations of polynomials over the natural
numbers for each fixed rank and each fixed polynomial-time LP oracle.
-/

noncomputable section
namespace Minlp.RecourseWork

open Polynomial BorderedZ RationalElimination Data
open scoped Classical

private def PolyFn (f : ℕ → ℕ) := ∃ p : Polynomial ℕ, ∀ n, p.eval n = f n

namespace PolyFn

variable {f g : ℕ → ℕ}

private theorem scalar (c : ℕ) : PolyFn (fun _ => c) := ⟨C c,fun _ => eval_C⟩

private theorem arg : PolyFn (fun n => n) := ⟨X,fun _ => eval_X⟩

private theorem plus (h : PolyFn f) (k : PolyFn g) : PolyFn (fun n => f n + g n) := by
  obtain ⟨p,hp⟩ := h
  obtain ⟨q,hq⟩ := k
  exact ⟨p+q,fun n => by rw [eval_add,hp,hq]⟩

private theorem times (h : PolyFn f) (k : PolyFn g) : PolyFn (fun n => f n * g n) := by
  obtain ⟨p,hp⟩ := h
  obtain ⟨q,hq⟩ := k
  exact ⟨p*q,fun n => by rw [eval_mul,hp,hq]⟩

private theorem power (d : ℕ) (h : PolyFn f) : PolyFn (fun n => f n ^ d) := by
  obtain ⟨p,hp⟩ := h
  exact ⟨p^d,fun n => by rw [eval_pow,hp]⟩

local macro "poly_ops" : tactic =>
  `(tactic| with_reducible (repeat' first | assumption | exact arg | exact scalar _ | apply plus | apply times | apply power))

private theorem solve (hf : PolyFn f) (hg : PolyFn g) :
    PolyFn (fun n => solveBits (f n) (g n)) := by
  unfold solveBits detBits
  poly_ops

private theorem cost (hf : PolyFn f) : PolyFn (fun n => unitCost (f n)) := by
  unfold unitCost
  poly_ops

private theorem lp (O : LP) (hf : PolyFn f) (hg : PolyFn g) :
    PolyFn (fun n => O.queryBound (f n) (g n)) := by
  have h := solve (hf.plus (scalar 1)) hg
  have q := cost hg
  have a : PolyFn (fun n => ((g n + solveBits (f n+1) (g n))+1)*(f n*4+1)) := by poly_ops
  have t := cost a
  unfold LP.queryBound
  poly_ops

private theorem factors (hf : PolyFn f) (hg : PolyFn g) :
    PolyFn (fun n => factorWork (f n) (g n)) := by
  have a := cost ((scalar 3).times (solve (hf.plus (scalar 1)) hg))
  unfold factorWork passOps
  poly_ops

private theorem width (hf : PolyFn f) (hg : PolyFn g) :
    PolyFn (fun n => thresholdWidth (f n) (g n)) := by
  unfold thresholdWidth Poly.entry
  poly_ops

private theorem cells (hf : PolyFn f) : PolyFn (fun n => cellOps (f n)) := by
  unfold cellOps
  poly_ops

private theorem chart (O : LP) : PolyFn (fun n => Poly.chartBound O n n) := by
  have h := lp O ((arg.plus arg).times (scalar 2)) arg
  unfold Poly.chartBound
  poly_ops

private theorem source : PolyFn sourceWidth := by
  have h := solve (arg.plus (scalar 1)) arg
  change PolyFn (fun n => sourceWidth n)
  unfold sourceWidth
  poly_ops

private theorem matrix (hg : PolyFn g) : PolyFn (fun n => cellWidth n (g n)) :=
  (hg.plus (scalar 1)).times (cells arg)

private theorem record (hg : PolyFn g) : PolyFn (fun n => recordWidth n (g n)) := by
  have a := matrix hg
  have t := solve (arg.plus (scalar 1)) a
  have w := width arg hg
  unfold recordWidth
  poly_ops

private theorem prepare (hg : PolyFn g) : PolyFn (fun n => prepBound n (g n)) := by
  have d : PolyFn (fun n => Poly.entry n) := by unfold Poly.entry; poly_ops
  have h := cost ((hg.plus (scalar 1)).times d)
  have t := cost (width arg hg)
  unfold prepBound
  poly_ops

private theorem patterns (r : ℕ) : PolyFn (fun n => Tests.patternBound n r) := by
  unfold Tests.patternBound
  poly_ops

private theorem signs (O : LP) (r : ℕ) (hg : PolyFn g) :
    PolyFn (fun n => Tests.signBound O n (g n) r) := by
  have t := patterns r
  have h := lp O ((arg.plus ((scalar 2).times arg)).plus (scalar 2)) hg
  unfold Tests.signBound Tests.roundBound Tests.listWork
  poly_ops

private theorem rows (r : ℕ) (hg : PolyFn g) : PolyFn (fun n => rowsBound n (g n) r) := by
  have h := record hg
  have t := patterns r
  unfold rowsBound Binary.outputSize Binary.blockSize Binary.polySize Binary.field
  poly_ops

private theorem localWork (hg : PolyFn g) : PolyFn (fun n => cellBound n (g n)) := by
  have a := cells arg
  have h := factors arg (matrix hg)
  have t := cost (matrix hg)
  unfold cellBound
  poly_ops

private theorem body (O : LP) (r : ℕ) (hg : PolyFn g) : PolyFn (fun n => bodyBound O n (g n) r) := by
  have a := prepare hg
  have h := signs O r (width arg hg)
  have p := patterns r
  have c := localWork hg
  have t := rows r hg
  unfold bodyBound Tests.listWork
  poly_ops

end PolyFn

/-- The bounds are literal polynomials, uniform over all finite input
dimensions, data and integrality flags for the chosen rank and LP solver. -/
theorem fixed_rank_polynomials (O : LP) (r : ℕ) :
    ∃ p q : Polynomial ℕ, ∀ n, p.eval n = fixedRankBound O n r ∧ q.eval n = encodingBound n r := by
  obtain ⟨p,hp⟩ := (PolyFn.arg.plus (PolyFn.chart O)).plus (PolyFn.body O r PolyFn.source)
  obtain ⟨q,hq⟩ := PolyFn.rows r PolyFn.source
  exact ⟨p,q,fun n => ⟨hp n,hq n⟩⟩

theorem rank_mono (O : LP) (n : ℕ) {r R : ℕ} (hr : r ≤ R) :
    fixedRankBound O n r ≤ fixedRankBound O n R ∧ encodingBound n r ≤ encodingBound n R := by
  have hp : Tests.patternBound n r ≤ Tests.patternBound n R :=
    Nat.pow_le_pow_right (by omega : 1 ≤ 2*n+1) hr
  have out (b : ℕ) : rowsBound n b r ≤ rowsBound n b R := by
    unfold rowsBound Binary.outputSize
    gcongr
  have signs (b : ℕ) : Tests.signBound O n b r ≤ Tests.signBound O n b R := by
    unfold Tests.signBound Tests.roundBound Tests.listWork
    dsimp only
    gcongr
  refine ⟨Nat.add_le_add le_rfl ?_,out _⟩
  unfold bodyBound
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add le_rfl (signs _)) ?_) (Nat.mul_le_mul_right _ hp)) (out _)
  unfold Tests.listWork
  gcongr

/-- Polynomial bit work and binary output length starting at the original
source, uniformly for all projected loading ranks up to the given bound. -/
theorem fixed_rank (O : LP) (r : ℕ) :
    ∃ p q : Polynomial ℕ, ∀ {K V I : Type} [Fintype K] [Fintype V] [Fintype I] [LinearOrder V]
      (P : Poly K V) (S : Data I V) (flags : V → Bool), IsCompact P.rows.domain →
      P.rows.domain.Nonempty → S.loadingRank P O ≤ r →
      let N := (Binary.input P S flags).length
      S.totalWork P O flags ≤ p.eval N ∧
      (Binary.encode (S.formulation O P flags)).length ≤ q.eval N := by
  obtain ⟨p,q,h⟩ := fixed_rank_polynomials O r
  refine ⟨p,q,?_⟩
  intro K V I _ _ _ _ P S flags hc hn hr
  dsimp only
  rw [(h _).1,(h _).2]
  obtain ⟨bound,size⟩ := S.construction_bound P O flags hc hn
  obtain ⟨w,b⟩ := rank_mono O (Binary.input P S flags).length hr
  exact ⟨bound.trans w,size.trans b⟩

end Minlp.RecourseWork
