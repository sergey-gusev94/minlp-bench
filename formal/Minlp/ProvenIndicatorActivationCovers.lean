module

public import Minlp.ActivationChartsGlobal
public import Minlp.ActivationEquality
public import Minlp.ActivationFeatures
public import Minlp.ActivationRegionsAlgebra
public import Minlp.ActivationRegionsCover
public import Minlp.ActivationThresholdHeight
public import Minlp.RationalPolytopeQPMasks
public import Mathlib.Data.Nat.Choose.Bounds

@[expose] public section

/-!
# From signed loading factors to the original rational optimization problem

Each mode restricts the core by rational rows. Fixing a mask keeps those
rows and adds the corresponding private boxes. The recovered quadratic
thresholds give rational line directions and radical offsets. Sampling
those lines and solving only the retained programs preserves all objective
sublevels, including in modes supported entirely on ties.
-/

noncomputable section
namespace Minlp.ActivationCovers.Signed

open Finset Regions RationalPolytopeQP
open scoped Classical

variable {B : Type*} {J : B → Type*} {C T R : Type*}

abbrev Coord (C : Type*) (J : B → Type*) := C ⊕ Sigma J
abbrev Job (T : Type*) (J : B → Type*) := T × Finset (Sigma J)
abbrev Private (J : B → Type*) := ∀ b, J b → ℝ

def join (w : C → ℝ) (x : Private J) : Coord C J → ℝ :=
  Sum.elim w fun j => x j.1 j.2

def crossMatrix (Q : Coord C J → Coord C J → ℚ) :=
  Matrix.of fun i j => -Q (.inl i) (.inr j)

variable [Fintype C] [Fintype B] [∀ b, Fintype (J b)]

/-- The linear term has convention −2 times the field. A single rational
box enclosing all modes can be obtained from the supplied mode bounds. -/
structure Model (C T R : Type*) (J : B → Type*) [Fintype C] [∀ b, Fintype (J b)] where
  Q : Coord C J → Coord C J → ℚ
  symm : ∀ i j, Q i j = Q j i
  psd : BoxRational.PSD Q
  apart : ∀ b b', b ≠ b' → ∀ (i : J b) (j : J b'), Q (.inr ⟨b,i⟩) (.inr ⟨b',j⟩) = 0
  off : ∀ b (i j : J b), i ≠ j → Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩) ≤ 0
  factor : ActivationFeatures.Features (crossMatrix Q) 2
  lo : Sigma J → ℚ
  hi : Sigma J → ℚ
  bounds : ∀ j, 0 ≤ lo j ∧ lo j ≤ hi j
  field : Sigma J → ℚ
  fee : Sigma J → ℚ
  rows : T → Rows C R
  coreField : T → C → ℚ
  offset : T → ℚ
  cap : C → ℚ
  bounded : ∀ t w, w ∈ (rows t).domain → ∀ i, |w i| ≤ cap i

namespace Model
variable (D : Model C T R J)

def direction (b : B) : Plane := fun k => D.factor.v b k

def feature (w : C → ℝ) : Plane := fun k => ∑ i, (D.factor.T k i : ℝ) * w i

def radius (b : B) : ℚ :=
  ∑ k, |D.factor.v b k| * ∑ i, |D.factor.T k i| * |D.cap i|

theorem radius_nonneg (b : B) : 0 ≤ D.radius b :=
  sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _)
    (sum_nonneg fun _ _ => mul_nonneg (abs_nonneg _) (abs_nonneg _))

theorem score_bounds {t : T} {w : C → ℝ} (hw : w ∈ (D.rows t).domain) (b : B) :
    score (D.direction b) (D.feature w) ∈ Set.Icc (-(D.radius b : ℝ)) (D.radius b) := by
  apply abs_le.mp
  unfold radius score direction feature
  push_cast
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun k _ => ?_)
  rw [abs_mul]
  refine mul_le_mul_of_nonneg_left ((abs_sum_le_sum_abs _ _).trans
    (sum_le_sum fun i _ => ?_)) (abs_nonneg _)
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left ((D.bounded t w hw i).trans (le_abs_self _)) (abs_nonneg _)

def block (b : B) : Block (J b) where
  lo i := D.lo ⟨b,i⟩
  hi i := D.hi ⟨b,i⟩
  lo_nonneg _ := Rat.cast_nonneg.mpr (D.bounds _).1
  bounds _ := Rat.cast_le.mpr (D.bounds _).2
  r i j := D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩)
  z i j h := Rat.cast_nonpos.mpr (D.off b i j h)
  a i := D.factor.a b i
  load i := Rat.cast_nonneg.mpr (D.factor.nonneg b i)
  b i := D.field ⟨b,i⟩
  c i := D.fee ⟨b,i⟩

theorem principal (b : B) :
    BoxRational.PSD (fun i j : J b => D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩)) := by
  have h : (Matrix.of fun j k => (D.Q j k : ℝ)).PosSemidef := by
    apply Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
    · ext j k
      simp [D.symm k j]
    · exact D.psd
  exact (h.submatrix (fun i : J b => .inr ⟨b,i⟩)).dotProduct_mulVec_nonneg

def base (t : T) : Program (Coord C J) R where
  Q := D.Q
  b := Sum.elim (D.coreField t) D.field
  k := D.offset t
  rows := ⟨fun r => Sum.elim ((D.rows t).lhs r) 0, (D.rows t).rhs⟩

def fixed (j : Job T J) : Program (Coord C J) (R ⊕ Sigma J ⊕ Sigma J) :=
  (D.base j.1).mask Sum.inr D.lo D.hi D.fee j.2

theorem base_domain (t : T) (y : Coord C J → ℝ) :
    y ∈ (D.base t).rows.domain ↔ (fun i => y (.inl i)) ∈ (D.rows t).domain := by
  simp [base, Rows.domain, Fintype.sum_sum_type]

theorem fixed_domain (t : T) (M : Finset (Sigma J)) (w : C → ℝ) (x : Private J) :
    join w x ∈ (D.fixed (t,M)).rows.domain ↔ w ∈ (D.rows t).domain ∧ Feasible D.block M x := by
  rw [fixed, Program.mask_domain, base_domain]
  simp [join, Feasible, Block.box, block, Set.mem_Icc, Pi.le_def, Sigma.forall, part, forall_and]

theorem bounded_fixed (j : Job T J) : Bornology.IsBounded (D.fixed j).rows.domain := by
  apply Program.mask_bounded
  rintro (i|p)
  · exact .inl ⟨_,_,fun y hy =>
      abs_le.mp (D.bounded j.1 _ ((D.base_domain j.1 y).mp hy) i)⟩
  exact .inr ⟨p,rfl⟩

def cross (w : C → ℝ) (b : B) (i : J b) :=
  ∑ k, (D.Q (.inr ⟨b,i⟩) (.inl k) : ℝ) * w k

theorem cross_eq (w : C → ℝ) (b : B) (i : J b) :
    D.cross w b i = -((D.factor.a b i : ℝ) * score (D.direction b) (D.feature w)) := by
  have e := D.factor.score_eq w b i
  simp only [crossMatrix, Matrix.of_apply, Rat.cast_neg, neg_mul, sum_neg_distrib,
    D.symm (.inl _) (.inr _)] at e
  change -D.cross w b i = (D.factor.a b i : ℝ) * score (D.direction b) (D.feature w) at e
  rw [← e,neg_neg]

private theorem private_row (w : C → ℝ) (x : Private J) (b : B) (i : J b) :
    (∑ j, (D.Q (.inr ⟨b,i⟩) j : ℝ) * join w x j) = D.cross w b i +
      ∑ j, (D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩) : ℝ) * x b j := by
  rw [Fintype.sum_sum_type, Fintype.sum_sigma]
  congr 1
  rw [sum_eq_single b]
  · rfl
  · intro b' _ ne
    exact sum_eq_zero fun j _ => by rw [D.apart _ _ ne.symm, Rat.cast_zero, zero_mul]
  · simp

def core (t : T) (w : C → ℝ) :=
  BoxRational.cost (fun i j => D.Q (.inl i) (.inl j)) (D.coreField t) w + D.offset t

private theorem core_rows (t : T) (w : C → ℝ) (x : Private J) :
    (∑ k, w k * ((∑ j, (D.Q (.inl k) j : ℝ) * join w x j) - 2 * D.coreField t k)) =
      BoxRational.cost (fun i j => D.Q (.inl i) (.inl j)) (D.coreField t) w +
      ∑ b, ∑ i, x b i * D.cross w b i := by
  have swap : (∑ k, w k * ∑ b, ∑ i, (D.Q (.inl k) (.inr ⟨b,i⟩) : ℝ) * x b i) =
      ∑ b, ∑ i, x b i * D.cross w b i := by
    simp only [cross,mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun b _ => ?_
    rw [sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun k _ => ?_
    rw [D.symm]
    ring
  rw [← swap, BoxRational.cost, ← sum_add_distrib]
  refine sum_congr rfl fun k _ => ?_
  rw [Fintype.sum_sum_type,Fintype.sum_sigma]
  simp only [join,Sum.elim_inl,Sum.elim_inr]
  ring

private theorem block_cost (M : Finset (Sigma J)) (w : C → ℝ) (x : Private J) (b : B) :
    (D.block b).cost (score (D.direction b) (D.feature w)) (part M b) (x b) =
      (∑ i, x b i * D.cross w b i) +
      (∑ i, x b i * ((∑ j, (D.Q (.inr ⟨b,i⟩) j : ℝ) * join w x j) - 2 * D.field ⟨b,i⟩)) +
      ∑ i, if (⟨b,i⟩ : Sigma J) ∈ M then (D.fee ⟨b,i⟩ : ℝ) else 0 := by
  simp only [Block.cost, block, part, mem_filter, mem_univ, true_and, sum_add_distrib]
  rw [← add_assoc]
  congr 1
  rw [← sum_add_distrib,← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [D.private_row,D.cross_eq]
  simp only [mul_add,mul_sub,mul_sum]
  have e : (∑ j, (D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩) : ℝ) * (x b i * x b j)) =
      ∑ j, x b i * ((D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩) : ℝ) * x b j) :=
    sum_congr rfl fun j _ => by ring
  rw [e]
  ring

/-- The core rows are unchanged. The two symmetric off-block terms
together give exactly the signed scalar field in each private block. -/
theorem split_cost (t : T) (M : Finset (Sigma J)) (w : C → ℝ) (x : Private J) :
    (D.fixed (t,M)).eval (join w x) = D.core t w + total D.block D.direction (D.feature w) M x := by
  have fee : (∑ j ∈ M, (D.fee j : ℝ)) =
      ∑ b, ∑ i, if (⟨b,i⟩ : Sigma J) ∈ M then (D.fee ⟨b,i⟩ : ℝ) else 0 := by
    rw [← Fintype.sum_sigma (f := fun j => if j ∈ M then (D.fee j : ℝ) else 0)]
    simp
  rw [fixed, Program.mask_cost, Program.eval, BoxRational.cost, Fintype.sum_sum_type,
    Fintype.sum_sigma]
  simp only [total, D.block_cost, sum_add_distrib, core, base, fee, join, Sum.elim_inl,
    Sum.elim_inr]
  have h := D.core_rows t w x
  simp only [join] at h
  rw [h]
  ring

/-- Bisection and the isolating polynomial give an exact radical for
every nonconstant indicator on the enclosing score interval. -/
theorem switch_root (b : B) (i : J b)
    (hi : i ∈ (D.block b).switches (-(D.radius b : ℝ)) (D.radius b)) :
    ∃ r : Root, ∀ s, i ∈ (D.block b).greatest s ↔ r.real ≤ s := by
  obtain ⟨_,_,_,recoveries⟩ := (D.block b).signed_thresholds
    (fun i j => D.Q (.inr ⟨b,i⟩) (.inr ⟨b,j⟩))
    (fun i => D.lo ⟨b,i⟩) (fun i => D.hi ⟨b,i⟩) (D.factor.a b)
    (fun i => D.field ⟨b,i⟩) (fun i => D.fee ⟨b,i⟩)
    (fun _ _ => rfl) (fun _ => rfl) (fun _ => rfl) (fun _ => rfl)
    (fun _ => rfl) (fun _ => rfl) (fun _ _ => D.symm _ _) (D.principal b)
    (l := -D.radius b) (r := D.radius b) (neg_le_self (D.radius_nonneg b))
  rw [Rat.cast_neg] at recoveries
  obtain ⟨w,_,hs,θ,⟨lt,le⟩,change,a,d,c,strict,unique⟩ := recoveries i hi
  have zero := (unique θ ⟨lt.le,le⟩).mpr rfl
  have nonzero : (a : ℚ) ≠ 0 ∨ (d : ℚ) ≠ 0 := by
    by_contra! h
    have ha := Int.cast_eq_zero.mp h.1
    have hd := Int.cast_eq_zero.mp h.2
    simp [ha,hd] at strict zero
    linarith
  use recover a d c w.1 w.2
  have eq : (recover a d c w.1 w.2).real = θ := by
    refine recover_spec nonzero (by simpa [sq] using zero) lt le fun y hy hy' e => ?_
    exact (unique y ⟨hy.le,hy'⟩).mp (by simpa [sq] using e)
  rw [eq]
  exact change i hs

def labels : Plane → Finset (Sigma J) :=
  choice D.block D.direction (fun b => -(D.radius b : ℝ)) (fun b => D.radius b)

theorem threshold_line (j : Sigma J) (changes : ¬∀ h, j ∈ D.labels h ↔ j ∈ D.labels 0) :
    ∃ e : Line, e.test.1 = D.direction j.1 ∧ e.test.1 ≠ 0 ∧
      ∀ h, j ∈ D.labels h ↔ e.test.2 ≤ score e.test.1 h := by
  obtain ⟨b,i⟩ := j
  let p := D.block b
  let r : ℝ := D.radius b
  have hr : 0 ≤ r := Rat.cast_nonneg.mpr (D.radius_nonneg b)
  let s (h : Plane) := max (-r) (min r (score (D.direction b) h))
  have mem (h : Plane) : (⟨b,i⟩ : Sigma J) ∈ D.labels h ↔ i ∈ p.greatest (s h) := by
    simp [labels,choice,clamped,s,p,r]
  simp only [mem] at changes
  have nz : D.direction b ≠ 0 := fun eq => changes (by simp [s,eq,score])
  have on : i ∈ p.greatest r := by
    by_contra off
    have no (h) : i ∉ p.greatest (s h) :=
      fun yes => off (p.greatest_mono (max_le (neg_le_self hr) (min_le_left _ _)) yes)
    exact changes (by simp [no])
  have off : i ∉ p.greatest (-r) := by
    intro yes
    have all (h) : i ∈ p.greatest (s h) := p.greatest_mono (le_max_left _ _) yes
    exact changes (by simp [all])
  obtain ⟨root,hs⟩ := D.switch_root b i (mem_sdiff.mpr ⟨on,off⟩)
  let e : Line := ⟨D.factor.v b 0,D.factor.v b 1,root⟩
  have dir : e.test.1 = D.direction b := funext (Fin.forall_fin_two.mpr ⟨rfl,rfl⟩)
  refine ⟨e,dir,dir ▸ nz,fun h => ?_⟩
  rw [mem,dir]
  change i ∈ (D.block b).greatest (s h) ↔ root.real ≤ _
  rw [hs]
  have lo : ¬ root.real ≤ -r := mt (hs _).mpr off
  simp [s,le_max_iff,lo,(hs _).mp on]

def listed (L : Finset Line) :=
  (samples (L.image Line.test)).image (D.labels ∘ point)

/-- The number of distinct tests bounds the complete mask list, even
when two lines are coincident or have opposite orientations. -/
theorem masks :
    ∃ L : Finset Line, L.card ≤ ∑ b, Fintype.card (J b) ∧
      (D.listed L).card ≤ 1 + (L.image Line.test).card * ((L.image Line.test).card + 1) / 2 ∧
      ∀ t w, w ∈ (D.rows t).domain → ∃ M ∈ D.listed L,
        Conditional D.block D.direction (D.feature w) M := by
  let S := univ.filter fun i : Sigma J => ¬ ∀ h, i ∈ D.labels h ↔ i ∈ D.labels 0
  choose f _ _ hf using fun i : S => D.threshold_line i (mem_filter.mp i.property).2
  let L := univ.image f
  let U := L.image Line.test
  let idx (i : S) : U := ⟨(f i).test,mem_image_of_mem _ (mem_image_of_mem f (mem_univ i))⟩
  let decode := fun z : Finset U => univ.filter fun j : Sigma J =>
    if h : j ∈ S then idx ⟨j,h⟩ ∈ z else j ∈ D.labels 0
  have eq (h : Plane) : decode (signature U h) = D.labels h := by
    ext j
    simp only [decode,mem_filter,mem_univ,true_and]
    by_cases hj : j ∈ S
    · rw [dite_eq_left hj]
      exact (mem_filter.trans (and_iff_right (mem_univ _))).trans (hf ⟨j,hj⟩ h).symm
    · rw [dite_eq_right hj]
      simp only [S,mem_filter,mem_univ,true_and,not_not] at hj
      exact (hj h).symm
  refine ⟨L,?_,?_,fun t w hw => ?_⟩
  · refine card_image_le.trans ?_
    simpa [Fintype.card_sigma] using S.card_le_univ
  · have sub : D.listed L ⊆ (reached (signature U)).image decode := by
      intro M hM
      obtain ⟨q,_,rfl⟩ := mem_image.mp hM
      exact mem_image.mpr ⟨_,(mem_reached _).mpr ⟨point q,rfl⟩,eq _⟩
    have consistent : Consistent (fun i : U => i.val.1) (signature U) := by
      intro i h k a d
      simp only [signature,mem_filter,mem_univ,true_and,not_le] at a d
      exact d.trans_le a
    apply (card_le_card sub).trans (card_image_le.trans _)
    simpa only [Fintype.card_coe] using planar_card _ _ consistent
  · let l := fun b => -(D.radius b : ℝ)
    let u := fun b => (D.radius b : ℝ)
    obtain ⟨M,hM,win⟩ := transfer U D.labels decode eq
      (winners D.block D.direction l u) (winners_closed _ _ _ _)
      (choice_wins _ _ _ _) (D.feature w)
    choose x hx cost _ using fun b =>
      (D.block b).attained (score (D.direction b) (D.feature w)) (part M b)
    refine ⟨M,hM,x,hx,fun N y hy => sum_le_sum fun b _ => ?_⟩
    have opt := win b
    have bound := D.score_bounds hw b
    rw [clamped,min_eq_right bound.2,max_eq_right bound.1] at opt
    rw [← cost]
    exact (opt _).trans ((D.block b).value_le _ _ (hy b))

/-- Sublevels of the original objective with all masks available. -/
def Below (a : ℝ) := ∃ (t : T) (w : C → ℝ) (M : Finset (Sigma J)) (x : Private J),
  w ∈ (D.rows t).domain ∧ Feasible D.block M x ∧
    D.core t w + total D.block D.direction (D.feature w) M x ≤ a

variable [Fintype T]

def jobs (L : Finset Line) : Finset (Job T J) := univ ×ˢ D.listed L

theorem sublevels {L : Finset Line}
    (cover : ∀ t w, w ∈ (D.rows t).domain → ∃ M ∈ D.listed L,
      Conditional D.block D.direction (D.feature w) M) (a : ℝ) :
    D.Below a ↔ ∃ j ∈ D.jobs L, ∃ y ∈ (D.fixed j).rows.domain, (D.fixed j).eval y ≤ a := by
  constructor
  · rintro ⟨t,w,M,x,hw,hx,le⟩
    obtain ⟨N,hN,y,hy,best⟩ := cover t w hw
    refine ⟨(t,N),mem_product.mpr ⟨mem_univ _,hN⟩,join w y,
      (D.fixed_domain _ _ _ _).mpr ⟨hw,hy⟩,?_⟩
    rw [D.split_cost]
    exact (add_le_add_right (best M x hx) _).trans le
  · rintro ⟨⟨t,M⟩,_,y,hy,le⟩
    let w (i : C) := y (.inl i)
    let x : Private J := fun b i => y (.inr ⟨b,i⟩)
    have e : y = join w x := by funext i; cases i <;> rfl
    rw [e,D.fixed_domain] at hy
    rw [e,D.split_cost] at le
    exact ⟨t,w,M,x,hy.1,hy.2,le⟩

variable [Fintype R]

/-- The mask list and the checked rational programs use the same real
thresholds. A winner supplies a point in an original mode and its exact
least objective value. With no feasible job the original model is empty. -/
theorem solve :
    ∃ (L : Finset Line) (r : D.jobs L → Witness (Coord C J) (R ⊕ Sigma J ⊕ Sigma J)),
      L.card ≤ ∑ b, Fintype.card (J b) ∧
      (D.listed L).card ≤ 1 + L.card * (L.card + 1) / 2 ∧
      (D.jobs L).card ≤ Fintype.card T * (1 + L.card * (L.card + 1) / 2) ∧
      (∀ t w, w ∈ (D.rows t).domain → ∃ M ∈ D.listed L,
        Conditional D.block D.direction (D.feature w) M) ∧
      Valid D.fixed (D.jobs L) r ∧
      (((∀ j, (r j).feasible = false) ∧ ∀ a, ¬ D.Below a) ∨
        ∃ j : D.jobs L, Winner D.fixed (D.jobs L) r j ∧
          (fun i => ((r j).x i : ℝ)) ∈ (D.fixed j).rows.domain ∧
          ∀ a, D.Below a ↔ ((D.fixed j).value (r j).x : ℝ) ≤ a) := by
  obtain ⟨L,lines,count,cover⟩ := D.masks
  have small : (D.listed L).card ≤ 1 + L.card * (L.card + 1) / 2 := by
    apply count.trans
    have h := card_image_le (s := L) (f := Line.test)
    gcongr
  obtain ⟨r,hr⟩ := valid_exists D.fixed (D.jobs L) (fun _ _ => D.symm)
    (fun j _ => D.bounded_fixed j)
  refine ⟨L,r,lines,small,?_,cover,hr,hr.solve (fun _ _ => D.symm)
    (fun _ _ => D.psd) D.Below (D.sublevels cover)⟩
  rw [jobs,card_product,card_univ]
  exact Nat.mul_le_mul_left _ small

end Model
end Minlp.ActivationCovers.Signed

namespace Minlp.ActivationCovers.Block
open Finset

variable {I : Type*} [Fintype I] [DecidableEq I] (p : Block I)

private theorem cost_change (A : Finset I) {x : I → ℝ} (hx : x ∈ p.box A) (s t : ℝ) :
    p.cost s A x - p.cost t A x ≤ 2 * (∑ i, p.a i * p.hi i) * |s-t| := by
  have bounds (i : I) : 0 ≤ x i ∧ x i ≤ p.hi i := by
    by_cases hi : i ∈ A
    · exact ⟨(p.lo_nonneg i).trans (by simpa [hi] using hx.1 i),by simpa [hi] using hx.2 i⟩
    exact ⟨by simpa [hi] using hx.1 i,(show x i ≤ 0 by simpa [hi] using hx.2 i).trans
      ((p.lo_nonneg i).trans (p.bounds i))⟩
  rw [cost,cost,add_sub_add_left_eq_sub,← sum_sub_distrib,mul_sum,sum_mul]
  refine sum_le_sum fun i _ => ?_
  rw [add_sub_add_right_eq_sub]
  calc
    _ = 2 * (p.a i * x i) * (t - s) := by ring
    _ ≤ 2 * (p.a i * x i) * |s-t| := mul_le_mul_of_nonneg_left
      (by rw [abs_sub_comm]; exact le_abs_self _)
      (mul_nonneg (by norm_num) (mul_nonneg (p.load i) (bounds i).1))
    _ ≤ _ := by have := p.load i; have := (bounds i).2; gcongr

theorem mask_lipschitz (A : Finset I) (s t : ℝ) :
    |p.value s A - p.value t A| ≤ 2 * (∑ i, p.a i * p.hi i) * |s-t| := by
  have upper (u v : ℝ) : p.value u A - p.value v A ≤ 2 * (∑ i, p.a i * p.hi i) * |u-v| := by
    obtain ⟨x,hx,e,_⟩ := p.attained v A
    rw [e]
    exact (sub_le_sub (p.value_le u A hx) le_rfl).trans (p.cost_change A hx u v)
  have rev := upper t s
  rw [abs_sub_comm t s] at rev
  exact abs_le.mpr ⟨by linarith,upper s t⟩

theorem minimum_lipschitz (s t : ℝ) :
    |p.value s (p.greatest s) - p.value t (p.greatest t)| ≤
      2 * (∑ i, p.a i * p.hi i) * |s-t| := by
  have a := abs_le.mp (p.mask_lipschitz (p.greatest s) s t)
  have b := abs_le.mp (p.mask_lipschitz (p.greatest t) s t)
  exact abs_le.mpr ⟨by linarith [p.greatest_optimal t (p.greatest s)],
    by linarith [p.greatest_optimal s (p.greatest t)]⟩

end Minlp.ActivationCovers.Block

namespace Minlp.ActivationCharts
open Finset

private theorem rows_bound (b d : ℕ) : rows b d + 1 ≤ (3*b+1)*16^d := by
  have h : d * 4^d ≤ 16^d := by
    calc
      _ ≤ 2^d * 4^d := Nat.mul_le_mul_right _ d.lt_two_pow_self.le
      _ = 8^d := (mul_pow 2 4 d).symm
      _ ≤ _ := Nat.pow_le_pow_left (by decide) _
  have k : 1 ≤ 16^d := Nat.one_le_pow _ _ (by decide)
  unfold rows
  calc
    _ ≤ b * (3 * 16^d) + 16^d := by
      apply Nat.add_le_add _ k
      apply Nat.mul_le_mul_left
      rw [mul_assoc]
      omega
    _ = _ := by ring

private theorem faces_bound (b d : ℕ) : faces b d ≤ 192 * (rows b d + 1)^5 := by
  let n := rows b d
  have le (j : ℕ) (hj : j ∈ range 6) : 2^j * n.choose j ≤ 2^5 * (n+1)^5 := by
    have e : j ≤ 5 := Nat.le_of_lt_succ (mem_range.mp hj)
    refine Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) e) ((Nat.choose_le_pow _ _).trans ?_)
    exact (Nat.pow_le_pow_left (Nat.le_succ n) j).trans
      (Nat.pow_le_pow_right (Nat.succ_pos _) e)
  exact (sum_le_sum le).trans_eq (by rw [sum_const,card_range,smul_eq_mul,← mul_assoc]; rfl)

variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  [∀ i, DecidableEq (J i)] {D : Model J} {d : ℕ}

/-- A bound on the number of linear sign tests plus the number of final
box QPs. The bit cost of one test or one solve is separate. -/
theorem solve_count (v : Cover D.block d) :
    v.record.tests + (D.jobs v).card ≤ 768 * (3 * Fintype.card C + 1)^6 * 2^(24*d) := by
  let b := Fintype.card C
  let n := rows b d
  calc
    _ ≤ n * (faces b d * 3) + 4 * faces b d := Nat.add_le_add v.test_count (D.jobs_bound v)
    _ = (3*n+4)*faces b d := by ring
    _ ≤ (4*(n+1)) * (192*(n+1)^5) := Nat.mul_le_mul (by omega) (faces_bound b d)
    _ = 768*(n+1)^6 := by ring
    _ ≤ 768*((3*b+1)*16^d)^6 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (rows_bound b d) _)
    _ = _ := by
      rw [mul_pow, ← pow_mul, show (16:ℕ) = 2^4 by rfl, ← pow_mul,
        show 4 * (d * 6) = 24*d by ring, ← mul_assoc]

end Minlp.ActivationCharts

namespace Minlp.ActivationEquality
open Finset

variable {I : Type*} (a : I → ℕ) (D : ℕ)

/-- The entry at d uses two entries of the preceding row at most. -/
def mark (i : I) (old : Fin (D+1) → Bool) (d : Fin (D+1)) :=
  old d || if a i ≤ d.val then old ⟨d.val - a i,by omega⟩ else false

def initial (d : Fin (D+1)) : Bool := decide (d.val = 0)

variable [DecidableEq I]

theorem marked (xs : List I) (nd : xs.Nodup) (d : Fin (D+1)) :
    xs.foldr (mark a D) (initial D) d = true ↔
      ∃ S ⊆ xs.toFinset, ∑ i ∈ S, a i = d.val := by
  induction xs generalizing d with
  | nil => simp [initial,eq_comm]
  | cons i xs ih =>
    obtain ⟨ne,tail⟩ := List.nodup_cons.mp nd
    let e : Fin (D+1) := ⟨d.val-a i,by omega⟩
    have ee : e.val = d.val-a i := rfl
    simp only [List.foldr_cons,mark,Bool.or_eq_true,List.toFinset_cons]
    constructor
    · rintro (skip|take)
      · obtain ⟨S,sub,eq⟩ := (ih tail d).mp skip
        exact ⟨S,sub.trans (subset_insert _ _),eq⟩
      split at take
      next le =>
        obtain ⟨S,sub,eq⟩ := (ih tail e).mp take
        have outside : i ∉ S := fun h => ne (List.mem_toFinset.mp (sub h))
        refine ⟨insert i S,insert_subset_insert i sub,?_⟩
        rw [sum_insert outside,eq,ee,Nat.add_sub_of_le le]
      contradiction
    · rintro ⟨S,sub,eq⟩
      by_cases h : i ∈ S
      · right
        have sum := (add_sum_erase S a h).trans eq
        rw [ite_eq_left (show a i ≤ d.val by omega)]
        refine (ih tail e).mpr ⟨S.erase i,?_,by omega⟩
        intro j hj
        exact (mem_insert.mp (sub (mem_of_mem_erase hj))).resolve_left (mem_erase.mp hj).1
      left
      refine (ih tail d).mpr ⟨S,?_,eq⟩
      intro j hj
      exact (mem_insert.mp (sub hj)).resolve_left fun e => h (e ▸ hj)

variable [Fintype I]

/-- Row zero here is the final row of the recurrence, after all the
selection variables have been processed. -/
def table := (univ : Finset I).toList.scanr (mark a D) (initial D)

omit [DecidableEq I] in
theorem table_size : (table a D).length * Fintype.card (Fin (D+1)) =
    (Fintype.card I + 1) * (D+1) := by
  simp [table]

/-- The last target entry decides the zero threshold of the quadratic
instance. The reduction allows any natural weights and target. -/
theorem table_decides :
    (table a D).head (by simp [table]) ⟨D,by omega⟩ = true ↔
      ∃ v ∈ values a D, v ≤ 0 := by
  have eq : (∃ v ∈ values a D, v ≤ 0) ↔ HasSelection a D := by
    constructor
    · rintro ⟨v,hv,h⟩
      have le := lower a D hv
      exact le.2 (le_antisymm h le.1)
    exact fun h => ⟨0,(zero_iff a D).mpr h,le_rfl⟩
  have first : (table a D).head (by simp [table]) =
      (univ : Finset I).toList.foldr (mark a D) (initial D) :=
    List.head_scanr (f := mark a D) (l := (univ : Finset I).toList) (b := initial D)
      List.scanr_ne_nil
  rw [eq,first,marked _ _ _ (nodup_toList _)]
  simp [HasSelection]

end Minlp.ActivationEquality

/-! ## Exact penalty for the continuous formulation of a private block -/
namespace Minlp.ActivationCharts.Penalty
open Finset BoxRational

variable {I : Type*} [Fintype I] [DecidableEq I] (Q : I → I → ℚ) (b u c : I → ℚ)

def limit (i : I) := 2 * (|(b i : ℝ)| + ∑ j, |(Q i j : ℝ)| * (u j : ℝ))

def Box (x z : I → ℝ) := ∀ i, z i ∈ Set.Icc (0 : ℝ) 1 ∧ x i ∈ Set.Icc 0 ((u i : ℝ) * z i)

def objective (A : ℝ) (x z : I → ℝ) :=
  BoxRational.cost Q b x + ∑ i, ((c i : ℝ) * z i + A * z i * (1-z i))

variable {Q b u c} {x z : I → ℝ} {A : ℝ}

private theorem zero_cost (symm : ∀ i j, Q i j = Q j i) (psd : PSD Q)
    (cap : ∀ i, 0 ≤ u i) (hx : Box u x z) (i : I) :
    BoxRational.cost Q b (Function.update x i 0) ≤
      BoxRational.cost Q b x + limit Q b u i * x i := by
  let y := Function.update x i 0
  have upper (j) : |y j| ≤ (u j : ℝ) := by
    have hu := Rat.cast_nonneg (K := ℝ) |>.mpr (cap j)
    by_cases ne : j = i
    · simpa [y,ne] using hu
    simp only [y,Function.update_of_ne ne,abs_of_nonneg (hx j).2.1]
    exact (hx j).2.2.trans (mul_le_of_le_one_right hu (hx j).1.2)
  have hg : |grad Q b y i| ≤ |(b i : ℝ)| + ∑ j, |(Q i j : ℝ)| * (u j : ℝ) := by
    rw [grad,add_comm]
    refine (abs_sub _ _).trans (add_le_add_left ((abs_sum_le_sum_abs _ _).trans
      (sum_le_sum fun j _ => ?_)) _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (upper j) (abs_nonneg _)
  have delta : (∑ j, (x-y) j * grad Q b y j) = x i * grad Q b y i := by
    rw [sum_eq_single_of_mem i (mem_univ i)]
    · simp [y]
    exact fun j _ ne => by simp [y,ne]
  have e := expand Q b symm y (x-y)
  rw [add_sub_cancel,delta] at e
  unfold limit
  change BoxRational.cost Q b y ≤ _
  linarith only [e,psd (x-y),mul_le_mul_of_nonneg_left (abs_le.mp hg).1 (hx i).2.1]

/-- Every fractional private indicator has a strictly improving rounding
that changes neither the hub values nor any other indicators. Binary
coordinates contribute zero penalty, so hub indicators may be kept fixed. -/
theorem improve (symm : ∀ i j, Q i j = Q j i) (psd : PSD Q)
    (cap : ∀ i, 0 ≤ u i) (hx : Box u x z) (i : I) (frac : z i ∈ Set.Ioo (0 : ℝ) 1)
    (large : 2 * (limit Q b u i * (u i : ℝ) + |(c i : ℝ)|) < A) :
    ∃ t : ℝ, (t = 0 ∨ t = 1) ∧
      Box u (Function.update x i (t*x i)) (Function.update z i t) ∧
      objective Q b c A (Function.update x i (t*x i)) (Function.update z i t) <
        objective Q b c A x z := by
  have hu : ∀ j, 0 ≤ (u j : ℝ) := fun j => Rat.cast_nonneg.mpr (cap j)
  have step (t : ℝ) (ht : t = 0 ∨ t = 1) :
      Box u (Function.update x i (t*x i)) (Function.update z i t) ∧
      objective Q b c A (Function.update x i (t*x i)) (Function.update z i t) -
        objective Q b c A x z =
      BoxRational.cost Q b (Function.update x i (t*x i)) - BoxRational.cost Q b x +
        (c i : ℝ)*(t-z i) - A * z i * (1-z i) := by
    constructor
    · intro j
      by_cases ne : j = i
      · subst j
        rw [Function.update_self,Function.update_self]
        rcases ht with rfl|rfl
        · simp
        · simpa using And.intro (show (1:ℝ) ∈ Set.Icc (0:ℝ) 1 by simp)
            (And.intro (hx i).2.1 ((hx i).2.2.trans (mul_le_of_le_one_right (hu i) (hx i).1.2)))
      simpa only [Function.update_of_ne ne] using hx j
    unfold objective
    rw [add_sub_add_comm, ← sum_sub_distrib, sum_eq_single_of_mem i (mem_univ i)]
    · rw [Function.update_self]
      rcases ht with rfl|rfl <;> ring
    exact fun j _ ne => by rw [Function.update_of_ne ne,sub_self]
  have hl : 0 ≤ limit Q b u i := mul_nonneg zero_le_two
    (add_nonneg (abs_nonneg _) (sum_nonneg fun j _ => mul_nonneg (abs_nonneg _) (hu j)))
  have ha : 0 ≤ A := (mul_nonneg zero_le_two
    (add_nonneg (mul_nonneg hl (hu i)) (abs_nonneg _))).trans large.le
  by_cases low : z i ≤ 1/2
  · obtain ⟨h,e⟩ := step 0 (.inl rfl)
    refine ⟨0,.inl rfl,h,sub_neg.mp ?_⟩
    rw [e,zero_mul]
    have le := zero_cost (b := b) symm psd cap hx i
    have charge := mul_le_mul_of_nonneg_right (neg_le_abs (c i : ℝ)) frac.1.le
    linarith only [le,charge,mul_le_mul_of_nonneg_left (hx i).2.2 hl,
      mul_lt_mul_of_pos_right large frac.1,
      mul_le_mul_of_nonneg_left low (mul_nonneg ha frac.1.le)]
  obtain ⟨h,e⟩ := step 1 (.inr rfl)
  refine ⟨1,.inr rfl,h,sub_neg.mp ?_⟩
  rw [e,one_mul,Function.update_eq_self,sub_self]
  have lt : (c i : ℝ) < A * z i := by
    linarith [mul_nonneg hl (hu i),le_abs_self (c i : ℝ),
      mul_le_mul_of_nonneg_left (not_le.mp low).le ha]
  linarith only [mul_lt_mul_of_pos_right lt (sub_pos.mpr frac.2)]

end Minlp.ActivationCharts.Penalty
