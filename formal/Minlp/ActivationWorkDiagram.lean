module

public import Minlp.ActivationWorkLocations

@[expose] public section

/-!
# An order-only construction of the complete signed masks

The two endpoint queries identify the changing coordinates. The
bisection supplies a line for each such coordinate. At every symbolic
cell one comparison per changing coordinate gives a complete private
mask, and the unchanged bits use the left endpoint query.
-/

noncomputable section
namespace Minlp.ActivationWork.Loading
open Finset ActivationCovers ActivationCovers.Signed ActivationCovers.Regions
open scoped Classical

variable {B C T R : Type*} {J : B → Type*}
  [Fintype B] [Fintype C] [∀ b, Fintype (J b)] (D : Model C T R J)

def moving := univ.filter fun i : Sigma J =>
  i.2 ∈ (D.block i.1).switches (-(D.radius i.1 : ℝ)) (D.radius i.1)

def initial := univ.filter fun i : Sigma J =>
  i.2 ∈ (D.block i.1).greatest (-(D.radius i.1 : ℝ))

def lineBits (N : ℕ) := 8*(rowBound N+2)+1 + 2*N

structure Diagram (D : Model C T R J) (N : ℕ) where
  line : moving D → Line
  direction : ∀ j, (line j).test.1 = D.direction j.val.1
  source : ∀ j, Recovered N (line j).t
  size : ∀ j, LineSize (line j) (lineBits N)
  atScore : ∀ j t, j.val.2 ∈ (D.block j.val.1).greatest t ↔ (line j).t.real ≤ t

variable {D} {d : ℤ} {N : ℕ}

theorem Sized.diagram (h : Sized D d N) : Nonempty (Diagram D N) := by
  choose r hr cut using fun j : moving D =>
    h.recover j.val.2 (mem_filter.mp j.property).2
  let line (j : moving D) : Line :=
    ⟨D.factor.v j.val.1 0,D.factor.v j.val.1 1,r j⟩
  refine ⟨⟨line,fun _ => funext (Fin.forall_fin_two.mpr ⟨rfl,rfl⟩),hr,?_,cut⟩⟩
  intro j
  have size : RootSize (r j) (lineBits N) := by
    obtain ⟨_,_,_,_,_,z,hz⟩ := hr j
    rw [← hz]
    exact z.radicals.mono (Nat.le_add_right _ _)
  exact ⟨(h.direction _ 0).mono (Nat.le_add_left _ _),
    (h.direction _ 1).mono (Nat.le_add_left _ _),size⟩

theorem static {j : Sigma J} (hj : j ∉ moving D) (h : Plane) :
    j ∈ D.labels h ↔ j ∈ initial D := by
  obtain ⟨b,i⟩ := j
  let p := D.block b
  let r : ℝ := D.radius b
  let s := max (-r) (min r (score (D.direction b) h))
  have bound : s ≤ r := max_le (neg_le_self (Rat.cast_nonneg.mpr (D.radius_nonneg b)))
    (min_le_left _ _)
  have no : i ∉ p.switches (-r) r := fun e => hj (mem_filter.mpr ⟨mem_univ _,e⟩)
  have eq : i ∈ p.greatest s ↔ i ∈ p.greatest (-r) := by
    refine ⟨fun on => ?_,fun on => p.greatest_mono (le_max_left _ _) on⟩
    exact by_contra fun off => no (mem_sdiff.mpr ⟨p.greatest_mono bound on,off⟩)
  simpa [Model.labels,choice,clamped,initial,p,r,s] using eq

namespace Diagram
variable (g : Diagram D N)

def lines := univ.image g.line

theorem line_count : g.lines.card ≤ Fintype.card (Sigma J) := by
  refine card_image_le.trans ?_
  rw [card_univ,Fintype.card_coe]
  exact card_le_univ _

theorem event_size : ∀ z ∈ Line.xList g.lines, LocationSize z (locationBits (lineBits N)) := by
  apply LineSize.events
  intro i hi
  obtain ⟨j,_,rfl⟩ := mem_image.mp hi
  exact g.size j

theorem moving_bit (j : moving D) (h : Plane) :
    j.val ∈ D.labels h ↔ (g.line j).test.2 ≤ score (g.line j).test.1 h := by
  let b := j.val.1
  let r : ℝ := D.radius b
  have sw := (mem_filter.mp j.property).2
  obtain ⟨on,off⟩ := mem_sdiff.mp sw
  have lo : ¬(g.line j).t.real ≤ -r := mt (g.atScore j _).mpr off
  have hi : (g.line j).t.real ≤ r := (g.atScore j _).mp on
  rw [g.direction]
  have mem : j.val ∈ D.labels h ↔ j.val.2 ∈ (D.block b).greatest
      (max (-r) (min r (score (D.direction b) h))) := by
    simp [Model.labels,choice,clamped,b,r]
  rw [mem,g.atScore]
  simp [le_max_iff,lo,hi,Line.test,b]

def mask (c : Slabs.Cell) := univ.filter fun j : Sigma J =>
  if hj : j ∈ moving D then Slabs.active c (g.line ⟨j,hj⟩) = true else j ∈ initial D

def list := (Slabs.cells g.lines).image g.mask

theorem mask_eq (c : Slabs.Cell) (hc : c ∈ Slabs.cells g.lines) :
    g.mask c = D.labels (point (Slabs.witness g.lines c)) := by
  ext j
  rw [mask,mem_filter,and_iff_right (mem_univ _)]
  by_cases hj : j ∈ moving D
  · rw [dite_eq_left hj]
    exact (Slabs.active_spec hc (mem_image_of_mem g.line (mem_univ ⟨j,hj⟩))).trans
      (g.moving_bit ⟨j,hj⟩ _).symm
  rw [dite_eq_right hj]
  exact (static hj _).symm

theorem list_eq : g.list = D.listed g.lines := by
  rw [list,Model.listed,← Slabs.image,image_image]
  exact image_congr (fun c hc => g.mask_eq c hc)

/-- Sampling all the symbolic cells still produces at most the planar
arrangement bound after duplicate masks are removed. -/
theorem cover :
    g.list.card ≤ 1 + g.lines.card * (g.lines.card+1) / 2 ∧
      ∀ t w, w ∈ (D.rows t).domain → ∃ M ∈ g.list,
        Conditional D.block D.direction (D.feature w) M := by
  rw [g.list_eq]
  let U := g.lines.image Line.test
  let idx (i : moving D) : U :=
    ⟨(g.line i).test,mem_image_of_mem _ (mem_image_of_mem g.line (mem_univ i))⟩
  let decode := fun z : Finset U => univ.filter fun j : Sigma J =>
    if hj : j ∈ moving D then idx ⟨j,hj⟩ ∈ z else j ∈ initial D
  have eq (h : Plane) : decode (signature U h) = D.labels h := by
    ext j
    simp only [decode,mem_filter,mem_univ,true_and]
    by_cases hj : j ∈ moving D
    · rw [dite_eq_left hj]
      exact (mem_filter.trans (and_iff_right (mem_univ _))).trans (g.moving_bit ⟨j,hj⟩ h).symm
    · rw [dite_eq_right hj]
      exact (static hj _).symm
  constructor
  · have sub : D.listed g.lines ⊆ (reached (signature U)).image decode := by
      intro M hM
      obtain ⟨q,_,rfl⟩ := mem_image.mp hM
      exact mem_image.mpr ⟨_,(mem_reached _).mpr ⟨point q,rfl⟩,eq _⟩
    have consistent : Consistent (fun i : U => i.val.1) (signature U) := by
      intro i h k a d
      simp only [signature,mem_filter,mem_univ,true_and,not_le] at a d
      exact d.trans_le a
    refine (card_le_card sub).trans (card_image_le.trans ((planar_card _ _ consistent).trans ?_))
    have ub : Fintype.card U ≤ g.lines.card := by rw [Fintype.card_coe]; exact card_image_le
    gcongr
  · intro t w hw
    let l := fun b => -(D.radius b : ℝ)
    let u := fun b => (D.radius b : ℝ)
    obtain ⟨M,hM,win⟩ := transfer U D.labels decode eq
      (winners D.block D.direction l u) (winners_closed _ _ _ _)
      (choice_wins _ _ _ _) (D.feature w)
    choose x hx cost _ using fun b =>
      (D.block b).attained (score (D.direction b) (D.feature w)) (part M b)
    refine ⟨M,hM,x,hx,fun K y hy => sum_le_sum fun b _ => ?_⟩
    have opt := win b
    have bound := D.score_bounds hw b
    rw [clamped,min_eq_right bound.2,max_eq_right bound.1] at opt
    rw [← cost]
    exact (opt _).trans ((D.block b).value_le _ _ (hy b))

end Diagram
end Minlp.ActivationWork.Loading
