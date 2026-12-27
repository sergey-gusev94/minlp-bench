module

public import Minlp.ActivationWorkLoading

@[expose] public section

/-!
# Rational queries in the signed search

A query fixes the score. The field then becomes a rational vector,
so one can bound the QP value, its common response at all optima and
the additional linear system for a basic point. Neither the oracle nor
the basic-point extraction has to enumerate masks or descriptions.
-/

noncomputable section
namespace Minlp.ActivationWork.Loading
open Finset ActivationCovers ActivationCovers.Signed ActivationCovers.Block
open scoped Classical

variable {B C T R : Type*} {J : B → Type*}
  [Fintype B] [Fintype C] [∀ b, Fintype (J b)] {D : Model C T R J}

def depth (N : ℕ) := span N + 1 + 1000*(span N+1)^2

def argument (N : ℕ) := span N + depth N

def fieldBound (N : ℕ) := 2*N+argument N+1

def oracleBound (N : ℕ) := 13*(fieldBound N+1)^2

def frozen (D : Model C T R J) (b : B) (t : ℚ) : ActivationCharts.Block (J b) :=
  { localBox D b with
    p := fun i _ => (localBox D b).p i (axis t)
    affine := fun i => by
      have h := ActivationCharts.Aff.const (D.field ⟨b,i⟩ + t * D.factor.a b i)
      simpa [localBox,axis] using h }

variable {d : ℤ} {N : ℕ} {t : ℚ} {b : B}

theorem Sized.freeze (h : Sized D d N) (ht : Small (argument N) t) (b : B) :
    ∃ e, Input (frozen D b t) e (fieldBound N) := by
  obtain ⟨e,he,hs⟩ := ht
  have hp := h.input b
  have hn : N ≤ fieldBound N := by unfold fieldBound; omega
  have pad {x : ℝ} (hx : Scaled d (2*N) x) :
      Scaled (d*e) (2*fieldBound N) x := (hx.pad he).mono (by unfold fieldBound; omega)
  refine ⟨d*e, (h.den.mul he).mono (by unfold fieldBound; omega),
    hp.size.trans hn,fun i j => pad (hp.q i j),fun i => pad (hp.lo i),fun i => pad (hp.hi i),
    fun i => pad (hp.fee i),?_⟩
  intro x _ i
  have f : Scaled d (2*N) (D.field ⟨b,i⟩) :=
    h.raw (.inr (.inr (.inl (.inr (.inr (.inr (.inl ⟨b,i⟩)))))))
  have a : Scaled d (2*N) (D.factor.a b i) :=
    h.raw (.inr (.inr (.inl (.inr (.inr (.inl ⟨b,i⟩))))))
  simp only [frozen,localBox,axis,↓reduceIte,mul_comm (t : ℝ)]
  exact ((f.pad he).add (a.mul hs)).mono (by unfold fieldBound; omega)

structure Query (D : Model C T R J) (b : B) (t : ℚ) (A : Finset (J b)) (H : ℕ) : Prop where
  field : ∀ i, Small H ((localBox D b).p i (axis t))
  value : Small H ((D.block b).value t A)
  solution : ∃ x : J b → ℚ,
    Optimal (localBox D b) (axis t) A (fun i => x i) ∧ ∀ i, Small H (x i)
  basic : ∀ y, Optimal (localBox D b) (axis t) A y →
    (∀ i, Small H (response (localBox D b) y i)) ∧
      ∃ x : J b → ℚ, Basic (localBox D b) (axis t) A (response (localBox D b) y)
        (fun i => x i)
  read : ∀ q x, Basic (localBox D b) (axis t) A q x →
    (∀ i, Small H (x i)) ∧
    ∃ s : (localBox D b).Description, (localBox D b).Pass s (axis t) ∧
      ActivationCharts.Block.mask s.val = A ∧ (localBox D b).candidate s (axis t) = x

/-- All arguments and answers for a value query are small. The linear
system for chart recovery only needs to be solved at terminal intervals. -/
theorem Sized.query (h : Sized D d N) (ht : Small (argument N) t) (A : Finset (J b)) :
    Query D b t A (oracleBound N) := by
  obtain ⟨e,hp⟩ := h.freeze ht b
  let P := frozen D b t
  let F := fieldBound N
  have hF : F+1 ≤ (F+1)^2 := by nlinarith
  let z : Plane := 0
  have hz : Grid z := fun _ => .inl rfl
  obtain ⟨s,x,v,mask,pass,cy,hx,ev,valeq⟩ := P.rational_optimum 0 A
  let y := fun i => (x i : ℝ)
  change P.candidate s z = y at cy
  change P.Pass s z at pass
  have opt : Optimal P z A y := ⟨hx,ev.trans valeq.symm⟩
  obtain ⟨g,hg,hc⟩ := hp.candidates s
  have small (i) : Scaled g (3*(F+1)^2) (y i) := cy ▸ hc z hz i
  have rsp (i) : Small (13*(F+1)^2) (response P y i) := by
    have he : Den e F := hp.den
    refine ⟨e*g,(he.mul hg).mono (by unfold F at *; omega),?_⟩
    exact (Scaled.sum (s := univ) (card_univ.trans_le hp.size)
      (fun j => (hp.q i j).mul (small j))).mono (by unfold F at *; omega)
  constructor
  · intro i
    exact ⟨e,hp.den.mono (by unfold oracleBound; unfold F at *; omega),
      (hp.field z hz i).mono (by unfold oracleBound; unfold F at *; omega)⟩
  · obtain ⟨g',hg',ho⟩ := hp.samples s
    have bound := (ho z hz).2
    rw [show ActivationCharts.Block.mask s.val = A from mask,cy,opt.2] at bound
    rw [← value D b t A]
    exact ⟨g',hg',bound⟩
  · exact ⟨x,opt,fun i => ⟨g,hg.mono (by unfold oracleBound; omega),
      (small i).mono (by unfold oracleBound F; omega)⟩⟩
  · intro u hu
    have hu' : Optimal P z A u := hu
    have he : response (localBox D b) u = response P y := same_response P z A hu' opt
    rw [he]
    have basic := basic_of_pass (localBox D b) (axis t) (s := s) pass
    change Basic (localBox D b) (axis t) (ActivationCharts.Block.mask s.val) (response P (P.candidate s z))
      (P.candidate s z) at basic
    rw [mask,cy] at basic
    exact ⟨rsp,x,basic⟩
  · intro q v hv
    obtain ⟨a,ok,ma,eq⟩ := pass_of_basic (localBox D b) (axis t) A (q := q) (x := v) hv
    obtain ⟨f,hf,hs⟩ := hp.candidates a
    refine ⟨fun i => ?_,a,ok,ma,eq⟩
    rw [← eq]
    exact ⟨f,hf.mono (by unfold oracleBound; omega),
      (hs z hz i).mono (by unfold oracleBound; omega)⟩

end Minlp.ActivationWork.Loading
