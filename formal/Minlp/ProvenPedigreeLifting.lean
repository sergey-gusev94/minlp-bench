module

public import Minlp.Pedigree
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# The pedigree lift on a selectable submatrix

The quadratic evaluator can see errors at fixed coordinates. The Gram identity
and column parity are checked only on the selectable coordinates. The lift uses
the actual founder facets and child sums, including the linear contribution of
a childless founder. Its error radius is the maximum over each family of facets.
-/

open Finset Matrix
open scoped Matrix Classical
noncomputable section

namespace Minlp.Pedigree

variable {ι κ : Type*}

/-- A singleton load range needs one constant row. -/
def chordIndices (L U : ℤ) := if L = U then {L} else Ico L U

theorem chord_indexing (L U : ℤ) (u s : ℝ) :
    Rows L U u s ↔ ∀ j ∈ chordIndices L U,
      (if L = U then (L : ℝ)^2 else chord j u) ≤ s := by
  by_cases h : L = U
  · subst U
    simp [Rows, chordIndices]
    omega
  simp [Rows, chordIndices, h]

theorem chord_count [Fintype κ] (L U : κ → ℤ) (h : ∀ k, L k ≤ U k) :
    Fintype.card (Σ k, ↥(chordIndices (L k) (U k))) =
      ∑ k, max 1 (U k - L k).toNat := by
  rw [Fintype.card_sigma]
  refine sum_congr rfl fun k _ => ?_
  rw [Fintype.card_coe, chordIndices]
  split
  · simp_all
  rw [Int.card_Ico]
  have := h k
  omega

/-- Away from the binary grid, the diagonal correction determines the
difference between the quadratic in the load variables and the scaled row. -/
theorem continuous_difference [Fintype ι] [Fintype κ] [DecidableEq ι] [DecidableEq κ]
    {ρ : ℝ} (A : Matrix ι ι ℝ) (E : Matrix κ ι ℝ) (w : κ → ℝ)
    (d l x : ι → ℝ) (c : ℝ) (cert : ρ • A = Eᵀ * diagonal w * E + diagonal d) :
    (∑ k, w k * ((E *ᵥ x) k)^2) + (d + ρ • l) ⬝ᵥ x + ρ*c -
      ρ * (quad A x + l ⬝ᵥ x + c) = ∑ i, d i * (x i - (x i)^2) := by
  have he : ρ * quad A x = (∑ k, w k * ((E *ᵥ x) k)^2) + ∑ i, d i * (x i)^2 := by
    rw [← gram, show ρ * quad A x = quad (ρ • A) x by
      unfold quad; rw [smul_mulVec, dotProduct_smul]; rfl]
    rw [cert, quad, add_mulVec, dotProduct_add, quad]
    congr 1
    unfold dotProduct
    refine sum_congr rfl fun i _ => ?_
    rw [mulVec_diagonal]
    ring
  rw [mul_add ρ, mul_add ρ, he, add_dotProduct, smul_dotProduct, smul_eq_mul]
  simp only [mul_sub, sum_sub_distrib, dotProduct]
  ring

/-- Value bounds from the two backend guarantees and the final primal check.
The lower bound applies to every original selection, including those removed
by reductions that used a previous incumbent. -/
theorem final_bounds {X Y : Type*} (feasible : Set X) (z : X → ℝ)
    (lift : X → Y → Prop) (price : Y → ℝ) (pruned : Y → Prop)
    {r : X} (hr : r ∈ feasible) {D E g best : ℝ} (he : |best - z r| ≤ E)
    (extension : ∀ x ∈ feasible, ∃ y, lift x y ∧ price y = z x)
    (bound : ∀ x y, lift x y → ¬ pruned y → D ≤ price y)
    (cut : ∀ x y, lift x y → pruned y → ∃ C, best ≤ C ∧ C - g ≤ price y) :
    (∀ x ∈ feasible, min D (z r - E - g) ≤ z x) ∧
    sInf (z '' feasible) ∈ Set.Icc (min D (z r - E - g)) (z r) := by
  have lo : ∀ x ∈ feasible, min D (z r - E - g) ≤ z x := by
    intro x hx
    obtain ⟨y,hy,eq⟩ := extension x hx
    rw [← eq]
    apply final_check he
    by_cases h : pruned y
    · exact Or.inr (cut x y hy h)
    · exact Or.inl (bound x y hy h)
  have mem : z r ∈ z '' feasible := ⟨r,hr,rfl⟩
  have lower : min D (z r - E - g) ∈ lowerBounds (z '' feasible) := by
    rintro _ ⟨x,hx,rfl⟩
    exact lo x hx
  exact ⟨lo, le_csInf ⟨_,mem⟩ lower, csInf_le ⟨_,lower⟩ mem⟩

namespace Founder

abbrev Line := ℝ × ℝ × ℝ

/-- Coefficients of x, N and the constant in each affine lower bound. -/
def facets (sel : Bool) (n : ℕ) : Finset Line :=
  if n = 0 then {(4,0,0)}
  else if sel then
    insert (4,1,0) (insert (4*(n:ℝ)+4,2*(n:ℝ)+3,-((n:ℝ)*(n+3)))
      (if n = 1 then ∅ else (Icc (1:ℤ) n).image fun t : ℤ =>
        (4*(t:ℝ)+2,2*(t:ℝ)+1,-((t:ℝ)*(t+1)))))
  else (Ico (0:ℤ) n).image fun t : ℤ => (0,2*(t:ℝ)+1,-((t:ℝ)*(t+1)))

lemma nonempty (sel : Bool) (n : ℕ) : (facets sel n).Nonempty := by
  unfold facets
  split
  · simp
  split
  · simp
  exact ⟨_,mem_image_of_mem _ (mem_Ico.mpr ⟨le_rfl, show (0:ℤ) < n by omega⟩)⟩

theorem facet_count (sel : Bool) (n : ℕ) : (facets sel n).card ≤ n + 2 := by
  unfold facets
  split
  · simp
  split
  · refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
    refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
    split
    · simp
    refine card_image_le.trans ?_
    rw [Int.card_Icc]
    omega
  exact card_image_le.trans (by rw [Int.card_Ico]; omega)

private theorem slopes {sel : Bool} {n : ℕ} {l : Line} (h : l ∈ facets sel n) :
    0 ≤ l.1 ∧ 0 ≤ l.2.1 := by
  unfold facets at h
  split at h
  · rw [mem_singleton] at h
    simp [h]
  split at h
  · rcases mem_insert.mp h with h | h
    · simp [h]
    rcases mem_insert.mp h with h | h
    · subst l
      exact ⟨by dsimp; positivity,by dsimp; positivity⟩
    split at h
    · simp at h
    obtain ⟨t,ht,rfl⟩ := mem_image.mp h
    have ht' : (0:ℝ) ≤ t := by exact_mod_cast (show 0 ≤ t by have := mem_Icc.mp ht; omega)
    exact ⟨by dsimp; positivity,by dsimp; positivity⟩
  obtain ⟨t,ht,rfl⟩ := mem_image.mp h
  have ht' : (0:ℝ) ≤ t := by exact_mod_cast (mem_Ico.mp ht).1
  exact ⟨le_rfl,by dsimp; positivity⟩

def height (sel : Bool) (n : ℕ) (x N : ℝ) :=
  (facets sel n).sup' (nonempty sel n) fun l => l.1*x + l.2.1*N + l.2.2

theorem height_le_iff {n : ℕ} (hz : n ≠ 0) {x N : ℝ} (hb : x ∈ Set.Icc (0:ℝ) 1)
    (hn : N ∈ Set.Icc (0:ℝ) n) (sel : Bool) (s : ℝ) :
    height sel n x N ≤ s ↔ if sel then JointRows n x N s else Rows 0 n N s := by
  rw [height, Finset.sup'_le_iff]
  cases sel with
  | false =>
    simp only [facets, hz, Bool.false_eq_true, ↓reduceIte, forall_mem_image]
    simp [Rows, chord, show (0:ℤ) ≠ n by omega, sub_eq_add_neg]
  | true =>
    by_cases h : n = 1
    · subst n
      simp only [↓reduceIte,Int.natCast_one,singleton_joint]
      norm_num [facets,hb, hn.1, show N ≤ 1 by simpa using hn.2, sub_eq_add_neg]
    simp only [facets, hz, h, ↓reduceIte, forall_mem_insert, forall_mem_image]
    simp [JointRows, hb, hn.1, hn.2, chord, sub_eq_add_neg]
    intro _
    constructor
    · rintro ⟨hl,ht⟩
      exact ⟨fun t h₁ h₂ => by linarith only [ht h₁ h₂],hl⟩
    · rintro ⟨ht,hl⟩
      exact ⟨hl,fun {t} h₁ h₂ => by linarith only [ht t h₁ h₂]⟩

theorem grid {sel : Bool} {x : ℝ} (hx : x = 0 ∨ x = 1)
    (fixed : sel = false → x = 0) {n : ℕ} {m : ℤ} (hm : 0 ≤ m) (hu : m ≤ n) :
    height sel n x m = (2*x + m)^2 := by
  have hb : x ∈ Set.Icc (0:ℝ) 1 := by rcases hx with rfl | rfl <;> simp
  have hn : (m:ℝ) ∈ Set.Icc (0:ℝ) n :=
    ⟨by exact_mod_cast hm, by exact_mod_cast hu⟩
  by_cases hz : n = 0
  · subst n
    have : m = 0 := by omega
    subst m
    rcases hx with rfl | rfl <;> norm_num [facets,height]
  apply eq_of_forall_ge_iff
  intro s
  rw [height_le_iff hz hb hn]
  cases sel with
  | false => simpa [fixed rfl] using rows_iff hm hu s
  | true => exact joint_exact hx hm hu s

theorem height_dominates {n : ℕ} {x N : ℝ} {sel : Bool}
    (hb : x ∈ Set.Icc (0:ℝ) 1) (hn : N ∈ Set.Icc (0:ℝ) n)
    (fixed : sel = false → x = 0) : (2*x+N)^2 ≤ height sel n x N := by
  by_cases hz : n = 0
  · subst n
    have hn0 : N = 0 := by simpa using hn
    simp [height,facets,hn0]
    nlinarith [hb.1,hb.2]
  set s := height sel n x N
  have hs := (height_le_iff hz hb hn sel s).mp le_rfl
  cases sel with
  | false =>
    have h : Rows 0 n N s := hs
    rw [fixed rfl, mul_zero, zero_add]
    have hu : N ≤ (n : ℤ) := by simpa using hn.2
    rcases hu.eq_or_lt with he | hlt
    · rw [he] at h ⊢
      exact (rows_iff (Int.natCast_nonneg n) le_rfl s).mp h
    have hl : (0:ℤ) ≤ ⌊N⌋ := Int.le_floor.mpr (by simpa using hn.1)
    exact (sub_nonneg.mp (chord_excess _ (Int.floor_le N) (Int.lt_floor_add_one N).le).2.1).trans
      (h.2 _ hl (Int.floor_lt.mpr hlt))
  | true =>
    have h := (joint_hull _ _ _ _).mpr (show JointRows n x N s from hs)
    let t := 2*x+N
    let T : Set (ℝ × ℝ × ℝ) := {p | 2*t*(2*p.1+p.2.1) - t^2 ≤ p.2.2}
    have sub : Grid n ⊆ T := by
      intro p hp
      unfold T
      exact le_trans (by nlinarith [sq_nonneg (t - (2*p.1+p.2.1))]) hp.2.2
    have cv : Convex ℝ T := by
      intro p hp q hq a b ha hb hab
      simp only [T,Set.mem_ofPred_eq,Prod.fst_add,Prod.snd_add,Prod.smul_fst,
        Prod.smul_snd,smul_eq_mul] at *
      linarith only [mul_le_mul_of_nonneg_left hp ha, mul_le_mul_of_nonneg_left hq hb,
        congrArg (fun v => v*t^2) hab]
    have ht : 2*t*(2*x+N) - t^2 ≤ s := convexHull_min sub cv h
    unfold t at ht
    linarith

/-- A missing founder coordinate is identically zero in the lift. The child
indices in a family are the selectable children of this founder. -/
structure Family (ι : Type*) where
  owner : Option ι
  kids : Finset ι

namespace Family

variable (F : Family ι)

def own (x : ι → ℝ) := (F.owner.map x).getD 0
def count (x : ι → ℝ) := ∑ i ∈ F.kids, x i
def load (x : ι → ℝ) := 2 * F.own x + F.count x
def value (x : ι → ℝ) := height F.owner.isSome F.kids.card (F.own x) (F.count x)
def radius (e : ι → ℝ) :=
  (facets F.owner.isSome F.kids.card).sup' (nonempty _ _) fun l =>
    |l.1| * F.own e + |l.2.1| * F.count e

theorem exact_value {r : ι → ℝ} (hr : Binary r) : F.value r = (F.load r)^2 := by
  have h : F.own r = 0 ∨ F.own r = 1 := by
    cases ho : F.owner with
    | none => simp [own, ho]
    | some i => simpa [own, ho] using hr i
  let K := F.kids.filter fun i => r i = 1
  have hc : F.count r = ((K.card : ℤ) : ℝ) := by
    have e (i : ι) : r i = if r i = 1 then (1:ℝ) else 0 := by
      rcases hr i with hi | hi <;> simp [hi]
    unfold count
    rw [sum_congr rfl (fun i _ => e i), ← sum_filter]
    simp [K]
  unfold value load
  rw [hc]
  apply grid h _ (by omega) (by exact_mod_cast card_filter_le F.kids (fun i => r i = 1))
  cases ho : F.owner <;> simp [own,ho]

theorem perturb {x r e : ι → ℝ} (hx : ∀ i, |x i - r i| ≤ e i) :
    F.value x ≤ F.value r + F.radius e := by
  have ho : |F.own x - F.own r| ≤ F.own e := by
    cases h : F.owner with
    | none => simp [own,h]
    | some i => simpa [own,h] using hx i
  have hc : |F.count x - F.count r| ≤ F.count e := by
    unfold count
    rw [← sum_sub_distrib]
    exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => hx i)
  rw [value, height, Finset.sup'_le_iff]
  intro l hl
  apply facet_error ho hc
  · exact le_sup' (fun u : Line => u.1 * F.own r + u.2.1 * F.count r + u.2.2) hl
  · exact le_sup' (fun u : Line => |u.1| * F.own e + |u.2.1| * F.count e) hl

theorem monotone_value : Monotone F.value := by
  intro x y h
  have ho : F.own x ≤ F.own y := by
    cases e : F.owner with
    | none => simp [own,e]
    | some i => simpa [own,e] using h i
  have hc : F.count x ≤ F.count y := sum_le_sum fun i _ => h i
  simp only [value,height]
  apply Finset.sup'_le
  intro l hl
  obtain ⟨ha,hb⟩ := slopes hl
  exact (add_le_add (add_le_add (mul_le_mul_of_nonneg_left ho ha)
    (mul_le_mul_of_nonneg_left hc hb)) le_rfl).trans
    (le_sup' (fun u : Line => u.1 * F.own y + u.2.1 * F.count y + u.2.2) hl)

/-- All slopes are nonnegative, so every facet attains its minimum at the
lower corner of the enlarged box and its maximum at the upper corner. -/
theorem auxiliary_bounds {x r e : ι → ℝ} (hr : Binary r)
    (hx : ∀ i, |x i - r i| ≤ e i) :
    F.count x ∈ Set.Icc (-F.count e) (F.kids.card + F.count e) ∧
      F.value x ∈ Set.Icc (F.value (-e)) (F.value (1+e)) := by
  have box (i) : -e i ≤ x i ∧ x i ≤ 1 + e i := by
    obtain ⟨hl,hu⟩ := abs_le.mp (hx i)
    rcases hr i with h | h <;> constructor <;> linarith
  refine ⟨⟨?_,?_⟩,F.monotone_value (fun i => (box i).1),F.monotone_value (fun i => (box i).2)⟩
  · simpa [count] using sum_le_sum (s := F.kids) (fun i _ => (box i).1)
  · simpa [count,sum_add_distrib] using sum_le_sum (s := F.kids) (fun i _ => (box i).2)

def coeff (i : ι) : ℤ :=
  (if F.owner = some i then 2 else 0) + (if i ∈ F.kids then 1 else 0)

theorem eval [Fintype ι] (x : ι → ℝ) :
    (∑ i, (F.coeff i : ℝ) * x i) = F.load x := by
  simp only [coeff, Int.cast_add, add_mul, sum_add_distrib, load]
  congr 1
  · cases ho : F.owner with
    | none => simp [own,ho]
    | some j => simp [own,ho,ite_mul]
  · simp [ite_mul, count]

end Family

/-- All rows of the evaluator are retained in A. S lists the selectable
individuals, C the selectable children. Only the submatrix on S is certified. -/
structure Data (ι κ : Type*) where
  A : Matrix ι ι ℝ
  S : Finset ι
  C : Finset ι
  F : κ → Family ι

namespace Data

variable (D : Data ι κ)

def Selection (x : ι → ℝ) := Binary x ∧ ∀ i ∉ D.S, x i = 0

def E : Matrix κ ι ℤ := Matrix.of fun k => (D.F k).coeff
def ER : Matrix κ ι ℝ := Matrix.of fun k i => (D.E k i : ℝ)

variable [Fintype κ]

def H (x : ι → ℝ) := (∑ k, (D.F k).value x) + 2 * ∑ i ∈ D.C, x i
def Δ (e : ι → ℝ) := (∑ k, (D.F k).radius e) + 2 * ∑ i ∈ D.C, e i

def Lift (x : ι → ℝ) (B : ℝ) :=
  ∃ s : κ → ℝ, (∀ k, ∀ l ∈ facets (D.F k).owner.isSome (D.F k).kids.card,
      l.1 * (D.F k).own x + l.2.1 * (D.F k).count x + l.2.2 ≤ s k) ∧
    (∑ k, s k) + 2 * ∑ i ∈ D.C, x i ≤ B

theorem lift_iff (x : ι → ℝ) (B : ℝ) : D.Lift x B ↔ D.H x ≤ B := by
  simp only [Lift, ← Finset.sup'_le_iff (nonempty _ _)]
  constructor
  · rintro ⟨s,hs,hb⟩
    exact (add_le_add (sum_le_sum fun k _ => hs k) le_rfl).trans hb
  · intro h
    exact ⟨fun k => (D.F k).value x, fun _ => le_rfl, h⟩

theorem perturb {x r e : ι → ℝ} (hx : ∀ i, |x i - r i| ≤ e i) :
    D.H x ≤ D.H r + D.Δ e := by
  have hp := sum_le_sum (s := univ) fun k _ => (D.F k).perturb hx
  have hc := sum_le_sum (s := D.C) fun i _ => (abs_le.mp (hx i)).2
  rw [sum_add_distrib] at hp
  rw [sum_sub_distrib] at hc
  unfold H Δ
  linarith

/-- Column sums are checked even for founders with no selectable children. -/
structure Certificate : Prop where
  symmetric : ∀ i j, D.A i j = D.A j i
  submatrix : ∀ i ∈ D.S, ∀ j ∈ D.S, 4*D.A i j =
    (D.ERᵀ * diagonal (fun _ => (1:ℝ)) * D.ER +
      diagonal (fun i => if i ∈ D.C then (2:ℝ) else 0) : Matrix ι ι ℝ) i j
  even : ∀ i ∈ D.S, (2:ℤ) ∣ ∑ k, D.E k i

variable [Fintype ι]

theorem expansion (h : D.Certificate) (r : ι → ℝ) (hz : ∀ i ∉ D.S, r i = 0) :
    4 * quad D.A r = (∑ k, ((D.F k).load r)^2) + 2 * ∑ i ∈ D.C, (r i)^2 := by
  let G := D.ERᵀ * diagonal (fun _ => (1:ℝ)) * D.ER
  let d (i : ι) : ℝ := if i ∈ D.C then 2 else 0
  have row : 4 * quad D.A r = quad (G + diagonal d) r := by
    simp only [quad, dotProduct, mulVec, mul_sum]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    by_cases hi : i ∈ D.S
    · by_cases hj : j ∈ D.S
      · change 4 * (r i * (D.A i j * r j)) = r i * ((G + diagonal d) i j * r j)
        rw [← show 4 * D.A i j = (G + diagonal d) i j from h.submatrix i hi j hj]
        ring
      simp [hz j hj]
    simp [hz i hi]
  rw [row,quad,add_mulVec,dotProduct_add,← quad]
  unfold G
  rw [gram]
  congr 1
  · refine sum_congr rfl fun k _ => ?_
    rw [one_mul]
    exact congrArg (fun t : ℝ => t^2) ((D.F k).eval r)
  · unfold dotProduct
    simp [mulVec_diagonal, d, ite_mul, mul_ite, sq, mul_left_comm, mul_sum]

/-- A lift with either the original or the even rounded side implies
the continuous quadratic inequality on the box. -/
theorem continuous_row (h : D.Certificate) {x : ι → ℝ} (hx : ∀ i, x i ∈ Set.Icc (0:ℝ) 1)
    (hz : ∀ i ∉ D.S, x i = 0) {B b : ℝ} (hs : B ≤ 4*b) (hl : D.Lift x B) :
    quad D.A x ≤ b := by
  have bound (k : κ) : ((D.F k).load x)^2 ≤ (D.F k).value x := by
    apply height_dominates
    · cases ho : (D.F k).owner with
      | none => simp [Family.own,ho]
      | some i => simpa [Family.own,ho] using hx i
    · refine ⟨sum_nonneg (fun i _ => (hx i).1), ?_⟩
      simpa [Family.count] using sum_le_sum (s := (D.F k).kids) (fun i _ => (hx i).2)
    · cases ho : (D.F k).owner <;> simp [Family.own,ho]
  have hc := sum_le_sum (s := D.C) (fun i _ =>
    show (x i)^2 ≤ x i by nlinarith [(hx i).1,(hx i).2])
  have hb := (D.lift_iff x B).mp hl
  unfold H at hb
  linarith only [D.expansion h x hz, sum_le_sum (s := univ) (fun k _ => bound k), hc, hb, hs]

theorem identity (h : D.Certificate) {r : ι → ℝ} (hr : D.Selection r) :
    D.H r = 4 * quad D.A r := by
  rw [D.expansion h r hr.2, H]
  congr 1
  · exact sum_congr rfl fun k _ => (D.F k).exact_value hr.1
  · congr 1
    refine sum_congr rfl fun i _ => ?_
    rcases hr.1 i with hi | hi <;> simp [hi]

theorem lattice (h : D.Certificate) {r : ι → ℝ} (hr : D.Selection r) :
    ∃ m : ℤ, 4*quad D.A r = 2*m := by
  let x (i : ι) : ℤ := if r i = 1 then 1 else 0
  let M : Matrix κ ι ℤ := Matrix.of fun k i => if i ∈ D.S then D.E k i else 0
  have hx (i : ι) : (x i : ℝ) = r i := by
    rcases hr.1 i with hi | hi <;> simp [x,hi]
  have hm (k : κ) : (((M *ᵥ x) k : ℤ) : ℝ) = (D.F k).load r := by
    rw [← (D.F k).eval]
    simp only [M, mulVec, dotProduct, Int.cast_sum, Int.cast_mul, Matrix.of_apply, hx]
    refine sum_congr rfl fun i _ => ?_
    by_cases hi : i ∈ D.S
    · simp [hi,E]
    simp [hr.2 i hi]
  apply real_parity M x (∑ i ∈ D.C, x i)
  · intro i
    by_cases hi : i ∈ D.S
    · simpa [M,hi] using h.even i hi
    simp [M,hi]
  rw [← D.identity h hr, H]
  simp only [hm, Int.cast_sum, hx, Family.exact_value _ hr.1]

/-- Only the first-order part can ignore fixed coordinates in its inner sum. -/
def R (e : ι → ℝ) (τ β : ℝ) :=
  4 * (2 * (∑ i, e i * ∑ j ∈ D.S, |D.A i j|) +
    (∑ i, ∑ j, |D.A i j| * e i * e j) + τ + β)

theorem rounded_error (h : D.Certificate) {x r e : ι → ℝ} (hr : D.Selection r)
    (hx : ∀ i, |x i - r i| ≤ e i) {b τ β : ℝ} (accepted : quad D.A x ≤ b + τ + β) :
    4 * quad D.A r ≤ 4*b + D.R e τ β := by
  have err := quadratic_error D.A h.symmetric hx
  have hsum : (∑ i, ∑ j, |D.A i j| * e i * |r j|) ≤
      (∑ i, e i * ∑ j ∈ D.S, |D.A i j|) := by
    refine sum_le_sum fun i _ => ?_
    rw [← sum_subset (subset_univ D.S) (fun j _ hj => by simp [hr.2 j hj]), mul_sum]
    refine sum_le_sum fun j _ => ?_
    have he := (abs_nonneg _).trans (hx i)
    rcases hr.1 j with hj | hj
    · simp [hj,mul_nonneg he]
    simp [hj,mul_comm]
  unfold R
  linarith only [err, hsum, accepted]

/-- The facet maxima pay the exact radii of the stated lift. The selection
and its extension are certified from the entrywise matrix and parity checks.
No assumptions on the matrix entries outside the selectable submatrix are
needed beyond symmetry. -/
theorem certified_tolerance (h : D.Certificate) {x r e : ι → ℝ} (hr : D.Selection r)
    (hx : ∀ i, |x i - r i| ≤ e i) {b τ β : ℝ} (accepted : quad D.A x ≤ b + τ + β)
    (margin : D.R e τ β < budget b + 2 - 4*b) (gap : D.Δ e < 2) :
    quad D.A r ≤ b ∧ D.Lift x (budget b + D.Δ e) ∧
      ∀ z, D.Selection z → (D.Lift z (budget b + D.Δ e) ↔ quad D.A z ≤ b) := by
  have he (i) : |r i - r i| ≤ e i := by
    simpa using (abs_nonneg _).trans (hx i)
  have hΔ : 0 ≤ D.Δ e := by linarith only [D.perturb he]
  have hp := D.perturb hx
  rw [D.identity h hr] at hp
  obtain ⟨hq,hl,heq⟩ := tolerance (D.lattice h hr)
    (D.rounded_error h hr hx accepted) margin hp hΔ gap
  refine ⟨hq, (D.lift_iff _ _).mpr hl, fun z hz => ?_⟩
  rw [D.lift_iff, D.identity h hz]
  exact heq _ (D.lattice h hz)

/-- In the reverse direction a row slack can include an allowance for an
inexact count link. The budget has already been enlarged by one radius. -/
theorem rounding_guard (h : D.Certificate) {x r e : ι → ℝ} (hr : D.Selection r)
    (hx : ∀ i, |x i - r i| ≤ e i) {b σb : ℝ} (s σ : κ → ℝ)
    (facets_ok : ∀ k, ∀ l ∈ facets (D.F k).owner.isSome (D.F k).kids.card,
      l.1 * (D.F k).own x + l.2.1 * (D.F k).count x + l.2.2 ≤ s k + σ k)
    (budget_ok : (∑ k, s k) + 2 * ∑ i ∈ D.C, x i ≤ budget b + D.Δ e + σb)
    (gap : 2*D.Δ e + (∑ k, σ k) + σb < 2) : quad D.A r ≤ b := by
  have hl : D.Lift x (budget b + D.Δ e + σb + ∑ k, σ k) := by
    refine ⟨fun k => s k + σ k, facets_ok, ?_⟩
    rw [sum_add_distrib]
    linarith only [budget_ok]
  have hp := D.perturb (r := x) (x := r) (e := e) (fun i => by
    rw [abs_sub_comm]
    exact hx i)
  rw [D.identity h hr] at hp
  have hr' := even_gap (b := b) (D.lattice h hr)
    (by linarith only [hp, gap, (D.lift_iff _ _).mp hl])
  linarith only [hr',budget_le b]

end Data
end Founder
end Minlp.Pedigree
