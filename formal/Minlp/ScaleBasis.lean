module

public import Minlp.ScaleBasisExtract
public import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

@[expose] public section

/-!
# A finite family with distinct growth classes

Take the leading scale and continue in the kernel of its ratio
functional. Its growth class cannot occur again because every member
of the kernel has ratio tending to zero. The process ends once all
remaining sequences vanish along the ultrafilter.
-/

noncomputable section
namespace Minlp.Scale
open Filter

private def prepend {V : Submodule ℝ Seq} {g : Seq} {L : Seq →ₗ[ℝ] ℝ}
    (hg : g ∈ V) (ng : NZ g) (lg : L g = 1)
    (lz : ∀ f : Seq, f =ᶠ[U] 0 → L f = 0)
    (lt : ∀ f ∈ V, Tendsto (fun n => f n / g n) U (nhds (L f)))
    {m : ℕ} (B : Adapted (V ⊓ LinearMap.ker L) (Fin m)) :
    Adapted V (Fin (m+1)) := by
  let R : Seq →ₗ[ℝ] Seq := LinearMap.id - L.smulRight g
  let C : Seq →ₗ[ℝ] (Fin (m+1) → ℝ) := LinearMap.pi fun i =>
    Fin.cases L (fun j => (LinearMap.proj j).comp (B.coeff.comp R)) i
  let v : Fin (m+1) → Seq := Fin.cons g B.v
  have diff (j : Fin m) : wt (B.v j) ≠ wt g := by
    intro h
    obtain ⟨c,nc,hc⟩ := (wt_eq_iff (B.nz j) ng).mp h
    exact nc ((tendsto_nhds_unique hc (lt (B.v j) (B.mem j).1)).trans (B.mem j).2)
  refine ⟨v,?_,?_,?_,C,?_,?_⟩
  · intro i
    cases i using Fin.cases with
    | zero => exact ng
    | succ j => exact B.nz j
  · intro i j h
    cases i using Fin.cases <;> cases j using Fin.cases
    · rfl
    · exact False.elim (diff _ h.symm)
    · exact False.elim (diff _ h)
    · exact congrArg Fin.succ (B.inj h)
  · intro i
    cases i using Fin.cases with
    | zero => exact hg
    | succ j => exact (B.mem j).1
  · intro f hf
    have rf : R f = f := by
      change f - L f • g = f
      rw [lz f hf,zero_smul,sub_zero]
    ext i
    cases i using Fin.cases with
    | zero => exact lz f hf
    | succ j =>
      change B.coeff (R f) j = 0
      rw [rf,B.zero f hf]
      rfl
  · intro f hf
    have rf : R f ∈ V ⊓ LinearMap.ker L := by
      refine ⟨V.sub_mem hf (V.smul_mem (L f) hg),?_⟩
      change L (f - L f • g) = 0
      rw [map_sub,map_smul,lg,smul_eq_mul,mul_one,sub_self]
    rw [Fin.sum_univ_succ]
    change f =ᶠ[U] L f • g + ∑ i, B.coeff (R f) i • B.v i
    have e : f = L f • g + R f := (add_sub_cancel _ _).symm
    exact (EventuallyEq.of_eq e).trans (EventuallyEq.rfl.add (B.repr (R f) rf))

theorem adapted (V : Submodule ℝ Seq) [FiniteDimensional ℝ V] :
    ∃ n : ℕ, Nonempty (Adapted V (Fin n)) := by
  by_cases h : ∃ f ∈ V, NZ f
  · obtain ⟨g,L,hg,ng,lg,lz,lt⟩ := extract V h
    have drop : V ⊓ LinearMap.ker L < V := by
      refine lt_of_le_not_ge inf_le_left fun s => ?_
      have hz : L g = 0 := (s hg).2
      exact one_ne_zero (lg.symm.trans hz)
    have := Submodule.finrank_lt_finrank_of_lt drop
    obtain ⟨m,⟨B⟩⟩ := adapted (V ⊓ LinearMap.ker L)
    exact ⟨m+1,⟨prepend hg ng lg lz lt B⟩⟩
  · refine ⟨0,⟨⟨Fin.elim0,fun i => Fin.elim0 i,fun i => Fin.elim0 i,fun i => Fin.elim0 i,0,
      fun _ _ => rfl,?_⟩⟩⟩
    intro f hf
    simpa using (nz_or_zero f).resolve_left (fun nf => h ⟨f,hf,nf⟩)
termination_by Module.finrank ℝ V

end Minlp.Scale
