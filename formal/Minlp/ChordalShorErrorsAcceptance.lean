module

public import Minlp.ChordalShorErrorsBoxes

@[expose] public section

/-!
# Native acceptance, objective allowances and strict exclusion

A network coordinate is bounded by declared endpoints, a singleton or a
defining row. A bus interval comes from a signed magnitude or the rounded
norm row. A retained row includes its identity with the native expression
before rounding. No reported residual allowance is assumed to hold at the
exact activity.
-/

noncomputable section
namespace Minlp.ChordalShor.Error
open Matrix SafetyAffine
open SafetyActivity (roundoff underflow)
open scoped Classical ComplexOrder

variable {a b l h ε : ℝ} {I J R K : Type*}

/-- Production rules for one coordinate in the expanded network box.
All stored endpoint comparisons refer to the original bounds. -/
inductive Axis (x : ℝ) : Set ℝ → Prop
  | free : Axis x Set.univ
  | declared {l h L H : ℝ}
      (path : x ∈ Set.Icc (l-0.000001) (h+0.000001) ∨
        x ∈ Set.Icc (l-boundWidth l) (h+boundWidth h) ∨ x ∈ Set.Icc L H) :
      Axis x (expanded l h L H)
  | singleton {l h y A E σ τ : ℝ} (trace : Binary x y A E)
      (lo : Pass (-y) (-l) σ) (hi : Pass y h τ) :
      Axis x (Set.Icc (l-(σ+E)) (h+(τ+E)))
  | defined {c y a z A E r b τ : ℝ}
      (mul : Rounded roundoff underflow (c*x) y)
      (other : Binary a z A E) (add : Rounded roundoff underflow (y+z) r)
      (lo : Pass (-r) (-b) τ) (hi : Pass r b τ) (gap : linearRate c < |c|) :
      Axis x {v | |v| ≤ (|b|+A+τ+linearError A E)/(|c|-linearRate c)}
  | dependent {P : Rates} {c y a z A E r b Z S d Δ : ℝ}
      (mul : Rounded roundoff underflow (c*x) y)
      (other : Binary a z A E) (add : Rounded roundoff underflow (y+z) r)
      (hd : 0 ≤ d) (hz : Z ≤ S+d* |x|)
      (lo : Pass (-r) (-b) (P.threshold (-b) Z+Δ))
      (hi : Pass r b (P.threshold b Z+Δ)) (gap : linearRate c+P.slope d < |c|) :
      Axis x {v | |v| ≤ (|b|+A+(P.threshold b S+Δ)+linearError A E)/
        (|c|-(linearRate c+P.slope d))}
  | inter {L U : Set ℝ} (left : Axis x L) (right : Axis x U) : Axis x (L ∩ U)
  | widen {L U : Set ℝ} (prev : Axis x L) (more : L ⊆ U) : Axis x U

theorem Axis.mem {D : Set ℝ} (h : Axis a D) : a ∈ D := by
  induction h with
  | free => exact Set.mem_univ _
  | declared path => exact expanded_box path
  | singleton trace lo hi => exact singleton_box trace lo hi
  | defined mul other add lo hi gap => exact defining_box mul other add lo hi gap
  | dependent mul other add hd hz lo hi gap =>
    exact implicit_definition mul other add hd hz lo hi gap
  | inter _ _ i j => exact ⟨i,j⟩
  | widen _ e i => exact e i

/-- A squared voltage can be certified using a magnitude predicate, a
two-sided norm test, or only its upper side. -/
inductive Bus : ℝ → ℝ → ℝ → Prop
  | magnitude {a l h : ℝ} (valid : Axis a (Set.Icc l h)) :
      Bus (a^2) (squareLo l h) (max (l^2) (h^2))
  | norm {a b x y z l h σ τ : ℝ} (hx : Squared a x) (hy : Squared b y)
      (add : Rounded roundoff underflow (x+y) z)
      (lo : Pass (-z) (-l) σ) (hi : Pass z h τ) :
      Bus (a^2+b^2) (normLower l σ) (normUpper h τ)
  | upper {a b x y z h τ : ℝ} (hx : Squared a x) (hy : Squared b y)
      (add : Rounded roundoff underflow (x+y) z) (hi : Pass z h τ) :
      Bus (a^2+b^2) 0 (normUpper h τ)
  | dependent {P : Rates} {a b x y z h Z S d Δ : ℝ}
      (hx : Squared a x) (hy : Squared b y)
      (add : Rounded roundoff underflow (x+y) z)
      (hd : 0 ≤ d) (hz : Z ≤ S+d*(a^2+b^2))
      (hi : Pass z h (P.threshold h Z+Δ))
      (small : normRelative+P.slope d < 1) :
      Bus (a^2+b^2) 0 ((h+P.threshold h S+Δ+normAbsolute)/(1-(normRelative+P.slope d)))
  | widen {a l h l' h' : ℝ} (prev : Bus a l h) (lo : l' ≤ l) (hi : h ≤ h') :
      Bus a l' h'

theorem Bus.mem (proof : Bus a l h) : a ∈ Set.Icc l h := by
  induction proof with
  | magnitude p => exact square_range p.mem.1 p.mem.2
  | norm x y add lo hi => exact norm_box x y add lo hi
  | upper x y add hi => exact ⟨by positivity,norm_upper x y add hi⟩
  | dependent x y add hd hz hi small => exact ⟨by positivity,implicit_norm x y add hd hz hi small⟩
  | widen _ lo hi i => exact ⟨lo.trans i.1,i.2.trans hi⟩

theorem Bus.polar {v θ : I → ℝ} {i : I} (proof : Axis (v i) (Set.Icc l h)) :
    Bus ((ChordalShor.polar v θ) i i).re (squareLo l h) (max (l^2) (h^2)) := by
  simpa [ChordalShor.polar,sq] using Bus.magnitude proof

theorem Bus.rectangular {v : I → ℂ} {i : I}
    (proof : Bus ((v i).re^2+(v i).im^2) l h) :
    Bus ((vecMulVec v (star v)) i i).re l h := by
  rw [rank_one_diag,← Complex.normSq_eq_norm_sq,Complex.normSq_apply]
  simpa only [sq] using proof

/-- The two sides of an equality need not have equal comparison budgets.
A missing lower test is permitted only for a one-sided row. -/
def Row (equality : Prop) (residual ε : ℝ) : Prop :=
  ∃ a x b A E σ τ : ℝ, residual = a-b ∧ Binary a x A E ∧ Pass x b τ ∧
    (equality → Pass (-x) (-b) σ) ∧ τ+E ≤ ε ∧ (equality → σ+E ≤ ε)

theorem Row.upper {eq : Prop} (h : Row eq a ε) : a ≤ ε := by
  obtain ⟨_,_,_,_,_,_,_,rfl,t,p,_,e,_⟩ := h
  exact (p.upper t).trans e

theorem Row.both {eq : Prop} (h : Row eq a ε) (e : eq) : |a| ≤ ε := by
  obtain ⟨_,_,_,_,_,_,_,rfl,t,p,q,d,f⟩ := h
  exact (p.equality (q e) t).trans (by rw [← max_add_add_right]; exact max_le d (f e))

section Acceptance
variable [Fintype I] {M : Model I R (J → ℝ)}
  {p : J → ℝ} {W : Mat I} {err : R → ℝ}

/-- The domain in the network minimization must contain the Cartesian
product of the derived coordinate intervals. -/
structure Native (M : Model I R (J → ℝ)) (err : R → ℝ) (p : J → ℝ) (W : Mat I) : Prop where
  network : ∃ D : J → Set ℝ, (∀ i, Axis (p i) (D i)) ∧ {y | ∀ i, y i ∈ D i} ⊆ M.domain
  voltage : ∀ i, Bus (W i i).re (M.lo i) (M.hi i)
  rows : ∀ r, Row (M.equality r) (M.residual p W r) (err r)

theorem Native.accepted (h : Native M err p W) : M.Accepted err p W := by
  obtain ⟨_,axis,domain⟩ := h.network
  refine ⟨domain (fun i => (axis i).mem),fun i => (h.voltage i).mem,fun r => ?_⟩
  split
  · exact (h.rows r).both ‹_›
  exact (h.rows r).upper

variable [Fintype R] [Fintype K] {C : K → Set I}
  {m : R → ℝ} {δ : I → ℝ} {φ f A E : ℝ}

/-- The returned price pays for the native objective evaluation as well
as for the accepted row errors. -/
theorem native_price (h : Native M err p W) (hw : LocalPSD C W)
    (hs : M.Signs m) (hφ : ∀ q ∈ M.domain, φ ≤ M.F m q) (hc : Split C (M.H m) δ)
    (value : Binary (M.obj p) f A E) :
    let B := φ + M.omega δ - Model.payment m err
    B ≤ M.obj p ∧ B-E ≤ f := by
  have le := M.acceptance hs h.accepted hw hφ hc
  exact ⟨le,by linarith only [le,(abs_le.mp (binary_enclosure value).error).1]⟩

/-- Strict positivity of the paid zero-objective certificate excludes all
points passing the covered native checks. -/
theorem native_exclusion (zero : ∀ q, M.obj q = 0) (hs : M.Signs m)
    (hφ : ∀ q ∈ M.domain, φ ≤ M.F m q) (hc : Split C (M.H m) δ)
    (positive : 0 < φ + M.omega δ - Model.payment m err) :
    ¬ ∃ q V, Native M err q V ∧ LocalPSD C V := by
  rintro ⟨q,V,h,v⟩
  exact M.infeasible zero hs hφ hc positive ⟨q,V,h.accepted,v⟩

end Acceptance

/-- The angle subtraction rounds before the library call. Either orientation
is allowed, including repeated angle variables. -/
theorem angle_error {s x y z a b A B E F : ℝ}
    (sign : s = -1 ∨ s = 1) (ha : Binary a x A E) (hb : Binary b y B F)
    (op : Rounded roundoff underflow (s*(x-y)) z) :
    Binary (s*(a-b)) z (A+B) (E+F+roundoff*(A+B+(E+F))+underflow) := by
  have arg : Binary (s*(a-b)) (s*(x-y)) (A+B) (E+F) := by
    rcases sign with rfl|rfl
    · simpa using (ha.minus hb).neg
    simpa using (ha.minus hb)
  exact arg.basic op

def productStep (A B E F : ℝ) :=
  productError A B E F + roundoff*(A+E)*(B+F)+underflow

/-- One common evaluation order for a polar pair. The trace rules also
cover other parenthesizations and errors in reconstructed fixed inputs. -/
theorem polar_term {v θ : I → ℝ} {i j : I} {s : ℝ}
    {x y α β A B C D E F G H d r c t q z : ℝ}
    (sign : s = -1 ∨ s = 1)
    (a : Binary (v i) x A E) (b : Binary (v j) y B F)
    (f : Binary (θ i) α C G) (g : Binary (θ j) β D H)
    (sub : Rounded roundoff underflow (s*(α-β)) d)
    (mul : Rounded roundoff underflow (x*y) r)
    (cos : Ulps 4 (Real.cos d) c) (sin : Ulps 4 (Real.sin d) t)
    (cosTerm : Rounded roundoff underflow (r*c) q)
    (sinTerm : Rounded roundoff underflow (r*t) z) :
    let arg := G+H+roundoff*(C+D+(G+H))+underflow
    let error := productStep (A*B) 1 (productStep A B E F) (arg+4*(1/2^52))
    Binary (polar v θ i j).re q (A*B) error ∧
      Binary (s*(polar v θ i j).im) z (A*B) error := by
  intro arg error
  have angle := angle_error sign f g sub
  have mag := a.product_step b mul
  obtain ⟨realPart,imagPart⟩ := polar_signed v θ i j sign
  rw [← realPart,← imagPart]
  exact ⟨by simpa only [mul_one,error,arg,productStep,Binary] using mag.product_step (angle.cosine cos) cosTerm,
    by simpa only [mul_one,error,arg,productStep,Binary] using mag.product_step (angle.sine sin) sinTerm⟩

end Minlp.ChordalShor.Error
