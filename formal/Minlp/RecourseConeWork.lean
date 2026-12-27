module

public import Minlp.RecourseCellWork
public import Minlp.RecourseSignWork

@[expose] public section

/-!
# The cone rows produced by the rational construction

The local record stores the copied polytope, signed thresholds, square
factors, linear cost and constant. Its interpretation is a system of
linear and rotated cone inequalities. Linking the records gives the
epigraph in the original shared coordinates.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset RationalElimination BorderedZ ReachableCurvature ReachableCurvature.Model
open scoped Classical

variable {K I V J M D : Type} [Fintype V] [Fintype D]

structure Block (K J D : Type) where
  region : Poly K D
  cuts : Poly J D
  line : D → ℚ
  height : ℚ
  squares : List (Square D)

namespace Block
variable (B : Block K J D)

abbrev Index := Fin B.squares.length

def cone (w : ℝ) (z : D → ℝ) (t : ℝ) :=
  ∃ u : B.Index → ℝ, (∀ k, 0 ≤ u k) ∧
    (∀ k : B.Index, (lin (B.squares.get k).2 z)^2 ≤ 2*w*u k) ∧
    lin B.line z + w * (B.height : ℝ) + ∑ k : B.Index, ((B.squares.get k).1 : ℝ)*u k ≤ t

def feasible (w : ℝ) (z : D → ℝ) (t : ℝ) :=
  0 ≤ w ∧ (∀ i, B.region.rows.lhs i z ≤ w * B.region.rows.rhs i) ∧
    (∀ j, B.cuts.rows.lhs j z ≤ w * B.cuts.rows.rhs j) ∧ B.cone w z t

def value (x : D → ℝ) := expansion B.squares x / 2 + lin B.line x + (B.height : ℝ)

theorem cone_iff (h : ∀ a ∈ B.squares, 0 < a.1)
    {w t : ℝ} (hw : 0 ≤ w) (x : D → ℝ) :
    B.cone w (w • x) t ↔ w * B.value x ≤ t := by
  let u (i : B.Index) := w * (lin (B.squares.get i).2 x)^2 / 2
  have e : ∑ i : B.Index, ((B.squares.get i).1 : ℝ) * u i =
      w * (expansion B.squares x / 2) := by
    have eq : expansion B.squares x = ∑ i : B.Index,
        ((B.squares.get i).1 : ℝ) * (lin (B.squares.get i).2 x)^2 := by
      rw [← List.sum_ofFn]
      rw [List.ofFn_comp' B.squares.get (fun a => (a.1 : ℝ) * (lin a.2 x)^2),List.ofFn_get]
      rfl
    rw [eq,sum_div,mul_sum]
    exact sum_congr rfl fun i _ => by unfold u; ring
  have sm (a : D → ℚ) : lin a (w • x) = w * lin a x := map_smul (linear a) w x
  rw [value,mul_add,mul_add,← e,← sm,add_comm (∑ _ : B.Index, _),add_assoc,add_comm
    (∑ _ : B.Index, _),← add_assoc]
  constructor
  · rintro ⟨v,hv,hc,ht⟩
    refine le_trans (add_le_add le_rfl (sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ ?_)) ht
    · rcases hw.eq_or_lt with rfl | hp
      · simpa [u] using hv i
      have hcon := hc i
      rw [sm] at hcon
      apply le_of_mul_le_mul_left _ hp
      unfold u
      linarith only [hcon]
    exact Rat.cast_nonneg.mpr (h _ (List.get_mem _ i)).le
  intro ht
  refine ⟨u,fun i => by unfold u; positivity,fun i => ?_,ht⟩
  rw [sm]
  exact le_of_eq (by unfold u; ring)

end Block

structure Output (K V D J M : Type) where
  shared : Poly K V
  integer : V → Bool
  origin : V → ℚ
  columns : D → V → ℚ
  blocks : M → Block K J D

/-- The linking coefficients are the fixed integers 0 and ±1. The
integrality flags apply only to the original variables. -/
def Output.accepts [Fintype M] (B : Output K V D J M) (x : V → ℝ) (t : ℝ) :=
  (∀ i, B.integer i = true → ∃ z : ℤ, x i = z) ∧ x ∈ B.shared.rows.domain ∧
  ∃ (y : D → ℝ) (w : M → ℝ) (z : M → D → ℝ) (h : M → ℝ),
    x = liftQ B.origin + chartMap B.columns y ∧
    (∀ m, (B.blocks m).feasible (w m) (z m) (h m)) ∧
    (∑ m, w m) = 1 ∧ (∑ m, z m) = y ∧ (∑ m, h m) ≤ t

private def combine {A : Type} [Fintype A]
    (r : A → ℝ → (D → ℝ) → ℝ → Prop) (y : D → ℝ) (t : ℝ) :=
  ∃ (w : A → ℝ) (z : A → D → ℝ) (h : A → ℝ),
    (∀ a, r a (w a) (z a) (h a)) ∧ (∑ a, w a) = 1 ∧ (∑ a, z a) = y ∧ (∑ a, h a) ≤ t

omit [Fintype D] in
private theorem transport {A B : Type} [Fintype A] [Fintype B] (e : A ≃ B)
    (r : A → ℝ → (D → ℝ) → ℝ → Prop) (s : B → ℝ → (D → ℝ) → ℝ → Prop)
    (h : ∀ a w z u, r a w z u ↔ s (e a) w z u) (y : D → ℝ) (t : ℝ) :
    combine r y t ↔ combine s y t := by
  constructor
  · rintro ⟨w,z,u,hb,hw,hz,hu⟩
    refine ⟨w ∘ e.symm,z ∘ e.symm,u ∘ e.symm,fun a => ?_,
      (e.symm.sum_comp w).trans hw,(e.symm.sum_comp z).trans hz,(e.symm.sum_comp u).trans_le hu⟩
    have h' := (h (e.symm a) _ _ _).mp (hb _)
    rw [e.apply_symm_apply] at h'
    exact h'
  rintro ⟨w,z,u,hb,hw,hz,hu⟩
  exact ⟨w ∘ e,z ∘ e,u ∘ e,fun a => (h a _ _ _).mpr (hb _),
    (e.sum_comp w).trans hw,(e.sum_comp z).trans hz,(e.sum_comp u).trans_le hu⟩

private theorem reproject {A : Type} [Fintype A] (N : Model A (D → ℝ))
    (Y : Poly K D) (s : Finset (A → Mode)) (B : (A → Mode) → Block K J D)
    (hc : IsCompact Y.rows.domain) (hi : (interior Y.rows.domain).Nonempty)
    (pass : N.passes Y.rows.domain) (mem : ∀ a, a ∈ s ↔ N.reachable Y.rows.domain a)
    (eq : ∀ a, N.reachable Y.rows.domain a → ∀ P : N.Piece Y.rows.domain a,
      ∀ w z t, (B a).feasible w z t ↔ P.lift w z t) (y : D → ℝ) (t : ℝ) :
    combine (fun a : s => (B a).feasible) y t ↔ y ∈ Y.rows.domain ∧ N.marginal y ≤ t := by
  let e : ↥s ≃ N.Patterns Y.rows.domain := Equiv.subtypeEquivRight mem
  let P (a : N.Patterns Y.rows.domain) := (N.piece_exists pass a.property).some
  have h (a : s) := eq a.val ((mem _).mp a.property) (P (e a))
  exact (transport e (fun a => (B a).feasible) (fun a => (P a).lift) h y t).trans
    (N.projection Y.rows hc.isBounded hi pass P y t)

namespace Data
variable [Fintype I] (S : Data I V) (p : V → ℚ) (T : D → V → ℚ) (Y : Poly K D)
  (m : S.Active T → Mode)

def cuts : Poly (S.Active T × Bool) D where
  A := Matrix.of fun j k =>
    let a := (S.load T j.1 k).result
    if (m j.1).signs j.2 = .lt then a else -a
  rhs := fun j =>
    let b := (S.offset p j.1 j.2).result
    if (m j.1).signs j.2 = .lt then -b else b

theorem cuts_iff (x : D → ℝ) :
    x ∈ (S.cuts p T m).rows.domain ↔ x ∈ (S.reduced p T).cell m := by
  let A := S.cuts p T m
  let M := S.reduced p T
  have row (i : S.Active T) (u : Bool) :
      lin (A.A (i,u)) x ≤ (A.rhs (i,u) : ℝ) ↔
      if (m i).signs u = .lt then (M.q i).b x + (M.q i).offset u ≤ 0
      else 0 ≤ (M.q i).b x + (M.q i).offset u := by
    have ev : lin (fun j => (S.load T i j).result) x = (M.q i).b x := S.load_eval T i x
    have off : ((S.offset p i u).result : ℝ) = (M.q i).offset u := S.offset_cast p T i u
    have neg : lin (fun j => -(S.load T i j).result) x = -(M.q i).b x := by
      rw [← ev]
      simp [lin,neg_mul]
    change lin (fun j => if (m i).signs u = .lt then (S.load T i j).result else
      -(S.load T i j).result) x ≤ (↑(if (m i).signs u = .lt then -(S.offset p i u).result
        else (S.offset p i u).result) : ℝ) ↔ _
    by_cases h : (m i).signs u = .lt
    · simp only [h,↓reduceIte,Rat.cast_neg,ev,off]
      constructor <;> intro he <;> linarith
    simp only [h,↓reduceIte,neg,off]
    constructor <;> intro he <;> linarith
  rw [Poly.mem,Prod.forall]
  change _ ↔ ∀ i, (M.q i).weak x (m i)
  apply forall_congr'
  intro i
  rw [Bool.forall_bool,row,row]
  have h := mul_lt_mul_of_pos_right (M.q i).bounds (M.q i).pos
  cases m i <;> simp only [Mode.signs,Term.offset,Term.weak,Term.raw,
    div_le_iff₀ (M.q i).pos,le_div_iff₀ (M.q i).pos,show Ordering.gt ≠ Ordering.lt by decide,Bool.false_eq_true,↓reduceIte]
  all_goals constructor <;> intro he <;> (try constructor) <;> linarith

def block : Block K (S.Active T × Bool) D where
  region := Y
  cuts := S.cuts p T m
  line := fun i => (S.linEntry p T m i).result
  height := (S.constant p T m).result
  squares := (S.squares T m).result.getD []

theorem block_exact (hp : ∀ v, 0 ≤ (S.reduced p T).hessian m v) :
    (∀ a ∈ (S.block p T Y m).squares, 0 < a.1) ∧
    ∀ x ∈ (S.reduced p T).cell m, (S.block p T Y m).value x = (S.reduced p T).marginal x := by
  have e : Correct (S.H T m) (S.squares T m).result := factor_correct _ (S.H_symmetric T m)
  have h := (S.accept_iff p T m).mpr hp
  cases eq : (S.squares T m).result <;> rw [eq] at e h
  · contradiction
  rename_i a
  have ha : (S.block p T Y m).squares = a := by simp [block,eq]
  refine ⟨by rw [ha]; exact e.2.1,fun x hx => ?_⟩
  rw [Block.value,ha,← e.2.2,S.polynomial p T m hx]
  rfl

theorem block_iff (hb : Bornology.IsBounded Y.rows.domain)
    (hp : ∀ v, 0 ≤ (S.reduced p T).hessian m v)
    (P : (S.reduced p T).Piece Y.rows.domain m) (w : ℝ) (z : D → ℝ) (t : ℝ) :
    (S.block p T Y m).feasible w z t ↔ P.lift w z t := by
  obtain ⟨pos,eq⟩ := S.block_exact p T Y m hp
  constructor
  · rintro ⟨hw,hr,hc,hcone⟩
    obtain ⟨x,hx,hm,hz⟩ : ∃ x ∈ Y.rows.domain, x ∈ (S.reduced p T).cell m ∧ z = w • x := by
      rcases hw.eq_or_lt with rfl | hw
      · exact ⟨P.center,P.inDomain,P.inCell,by
          rw [zero_smul]
          exact Y.rows.noRay hb P.inDomain (by simpa only [block,zero_mul] using hr)⟩
      have he : z = w • (w⁻¹ • z) := (smul_inv_smul₀ hw.ne' z).symm
      refine ⟨w⁻¹ • z,fun i => ?_,(S.cuts_iff p T m _).mp (fun i => ?_),he⟩
      · apply le_of_mul_le_mul_left _ hw
        rw [← smul_eq_mul,← map_smul,← he]
        exact hr i
      apply le_of_mul_le_mul_left _ hw
      rw [← smul_eq_mul,← map_smul,← he]
      exact hc i
    subst z
    exact P.upper hw hx hm (by rw [← eq _ hm]; exact (Block.cone_iff _ pos hw x).mp hcone)
  intro h
  obtain ⟨x,_,hm,rfl,ht⟩ := P.lower hb h
  refine ⟨h.1,h.2.1,fun i => ?_,(Block.cone_iff _ pos h.1 _).mpr (by rw [eq _ hm]; exact ht)⟩
  rw [map_smul,smul_eq_mul]
  exact mul_le_mul_of_nonneg_left ((S.cuts_iff p T m x).mpr hm i) h.1

/-- Two signs determine a mode. The impossible pair cannot survive the LP. -/
def decode (u : S.Active T × Bool → Ordering) (i : S.Active T) : Mode :=
  if u (i,false) = .lt then .low else if u (i,true) = .gt then .high else .free

variable [Fintype K] (O : LP)

def modes := ((S.tests p T Y).signs O).patterns.image (S.decode T)

theorem modes_exact (hc : IsCompact Y.rows.domain) (hi : (interior Y.rows.domain).Nonempty) :
    m ∈ S.modes p T Y O ↔ (S.reduced p T).reachable Y.rows.domain m := by
  have left (u : S.Active T × Bool → Ordering) (a : S.Active T → Mode)
      (h : ∀ i j, u (i,j) = (a i).signs j) : S.decode T u = a := by
    funext i
    rw [decode,h,h]
    cases a i <;> rfl
  rw [modes,mem_image]
  constructor
  · rintro ⟨u,hu,rfl⟩
    obtain ⟨a,⟨ha,e⟩,_⟩ := (S.signs_exact p T Y O hc hi u).mp hu
    rw [left u a e]
    exact ha
  intro h
  let u (j : S.Active T × Bool) := (m j.1).signs j.2
  refine ⟨u,(S.signs_exact p T Y O hc hi u).mpr ⟨m,⟨h,fun _ _ => rfl⟩,?_⟩,
    left u m (fun _ _ => rfl)⟩
  exact fun a e => (left u a e.2).symm.trans (left u m (fun _ _ => rfl))

def succeeds := ∀ a ∈ S.modes p T Y O, (S.squares T a).result.isSome = true

theorem succeeds_iff (hc : IsCompact Y.rows.domain) (hi : (interior Y.rows.domain).Nonempty) :
    S.succeeds p T Y O ↔ (S.reduced p T).passes Y.rows.domain := by
  simp only [succeeds,S.modes_exact p T Y _ O hc hi,S.accept_iff p T,passes]

/-- Each block is indexed by one actual survivor of the sign tests. -/
def emit (P : Poly K V) (flags : V → Bool) :
    Output K V D (S.Active T × Bool) ↥(S.modes p T Y O) :=
  ⟨P,flags,p,T,fun a => S.block p T Y a.val⟩

theorem local_projection (hc : IsCompact Y.rows.domain)
    (hi : (interior Y.rows.domain).Nonempty) (ok : S.succeeds p T Y O) (y : D → ℝ) (t : ℝ) :
    let M := S.reduced p T
    let R := ↥(S.modes p T Y O)
    (∃ (w : R → ℝ) (z : R → D → ℝ) (h : R → ℝ),
       (∀ a : R, (S.block p T Y a.val).feasible (w a) (z a) (h a)) ∧
       (∑ a, w a) = 1 ∧ (∑ a, z a) = y ∧ (∑ a, h a) ≤ t) ↔
    y ∈ Y.rows.domain ∧ M.marginal y ≤ t := by
  have pass := (S.succeeds_iff p T Y O hc hi).mp ok
  exact reproject (S.reduced p T) Y (S.modes p T Y O) (S.block p T Y) hc hi pass
    (fun a => S.modes_exact p T Y a O hc hi)
    (fun a ha => S.block_iff p T Y a hc.isBounded (pass _ ha)) y t

variable [LinearOrder V] (P : Poly K V)

abbrev chartDomain := P.project (P.origin O) (P.columns O)

theorem chart_properties (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty) :
    IsCompact (chartDomain O P).rows.domain ∧ (interior (chartDomain O P).rows.domain).Nonempty := by
  refine ⟨Metric.isCompact_iff_isClosed_bounded.mpr ⟨(chartDomain O P).closed,?_⟩,?_⟩
  · rw [chartDomain,Poly.project_rows]
    exact P.rows.pull_bounded hc.isBounded _ (P.chart_injective O)
  rw [chartDomain,Poly.project_rows]
  exact P.chart_full O hc hne

def check := S.succeeds (P.origin O) (P.columns O) (chartDomain O P) O

def formulation (flags : V → Bool) :=
  S.emit (P.origin O) (P.columns O) (chartDomain O P) O P flags

theorem check_iff (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty) :
    S.check O P ↔ ConvexOn ℝ P.rows.domain S.source.marginal := by
  obtain ⟨cy,iy⟩ := chart_properties O P hc hne
  rw [check,succeeds_iff _ _ _ _ _ cy iy,← convexOn_iff _ (chartDomain O P).rows.convex iy,
    P.rows.convexOn_iff_pull _ _ _ (P.chart_surjective O hc),chartDomain,Poly.project_rows]
  simp only [Source.reduce_marginal,reduced]

theorem formulation_exact (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty)
    (ok : S.check O P) (flags : V → Bool) (x : V → ℝ) (t : ℝ) :
    (S.formulation O P flags).accepts x t ↔
      (∀ i, flags i = true → ∃ z : ℤ, x i = z) ∧ x ∈ P.rows.domain ∧ S.source.marginal x ≤ t := by
  obtain ⟨cy,iy⟩ := chart_properties O P hc hne
  have h := S.local_projection _ _ _ O cy iy ok
  constructor
  · rintro ⟨hz,hx,y,w,z,u,rfl,hb,hw,he,hu⟩
    exact ⟨hz,hx,by
      rw [Source.reduce_marginal]
      exact ((h y t).mp ⟨w,z,u,hb,hw,he,hu⟩).2⟩
  rintro ⟨hz,hx,ht⟩
  obtain ⟨y,rfl⟩ := P.chart_surjective O hc x hx
  have hy : y ∈ (chartDomain O P).rows.domain := by
    rw [chartDomain,Poly.project_rows,Rows.mem_pull]
    exact hx
  rw [Source.reduce_marginal] at ht
  obtain ⟨w,z,u,hb,hw,he,hu⟩ := (h y t).mpr ⟨hy,ht⟩
  exact ⟨hz,hx,y,w,z,u,rfl,hb,hw,he,hu⟩

end Data
end Minlp.RecourseWork
