module

public import Minlp.BudgetGapSupport
public import Mathlib.Analysis.Convex.Extreme

@[expose] public section

/-!
# Vertices of the eight-leaf budget slice

The budget-square row is tight exactly at the vertices of each
fixed-center slice. Every choice of the first leaf among zero, the
center, and one occurs at a vertex. One of these vertices minimizes
the objective at that center.
-/

noncomputable section
namespace Minlp.BudgetGap
open Finset

abbrev LeafPoint := Leaves → ℝ

def slice (y : ℝ) := {x : LeafPoint | (∀ i, x i ∈ Set.Icc 0 1) ∧ ∑ i, x i = 3+y}

def pack (y : ℝ) (x : LeafPoint) : Point := fun i => i.elim y x

theorem slice_feasible {y : ℝ} {x : LeafPoint} :
    feasible (pack y x) ↔ y ∈ Set.Icc (0:ℝ) 1 ∧ x ∈ slice y := by
  simp only [feasible,pack,center,special,leaf,Option.elim_none,Option.elim_some,
    slice,Set.mem_ofPred_eq,Fintype.sum_option]
  constructor
  · exact fun h => ⟨h.1 none,fun i => h.1 (some i),h.2⟩
  · rintro ⟨hy,hx,he⟩
    exact ⟨fun i => by cases i with
      | none => exact hy
      | some j => exact hx j, he⟩

theorem g_pack (y : ℝ) (x : LeafPoint) : g (pack y x) = 3 + y^2 - ∑ i, x i^2 := by
  simp only [g,pack,center,special,leaf,Option.elim_none,Option.elim_some,Fintype.sum_option]
  ring

theorem vertex_fraction {y : ℝ} {x : LeafPoint} (hx : x ∈ (slice y).extremePoints ℝ)
    {i j : Leaves} (hi : x i ∈ Set.Ioo (0:ℝ) 1) (hj : x j ∈ Set.Ioo (0:ℝ) 1) : i = j := by
  by_contra hne
  let d := min (min (x i) (1 - x i)) (min (x j) (1 - x j))
  have hd : 0 < d := lt_min (lt_min hi.1 (sub_pos.mpr hi.2)) (lt_min hj.1 (sub_pos.mpr hj.2))
  let v (k : Leaves) := (if k=i then d else 0) - (if k=j then d else 0)
  have hv : ∑ k, v k = 0 := by simp [v,sum_sub_distrib]
  have hi₀ : d ≤ x i := (min_le_left _ _).trans (min_le_left _ _)
  have hi₁ : d ≤ 1-x i := (min_le_left _ _).trans (min_le_right _ _)
  have hj₀ : d ≤ x j := (min_le_right _ _).trans (min_le_left _ _)
  have hj₁ : d ≤ 1-x j := (min_le_right _ _).trans (min_le_right _ _)
  have both (k : Leaves) :
      (x+v) k ∈ Set.Icc (0:ℝ) 1 ∧ (x-v) k ∈ Set.Icc (0:ℝ) 1 := by
    by_cases h : k=i
    · subst k
      simp only [Pi.add_apply,Pi.sub_apply,v,ite_true,ite_eq_right hne,sub_zero,Set.mem_Icc]
      constructor <;> constructor <;> linarith only [hd,hi₀,hi₁]
    by_cases h' : k=j
    · subst k
      simp only [Pi.add_apply,Pi.sub_apply,v,ite_true,ite_eq_right h,Set.mem_Icc]
      constructor <;> constructor <;> linarith only [hd,hj₀,hj₁]
    simp [v,h,h',hx.1.1 k]
  have hp : x+v ∈ slice y :=
    ⟨fun k => (both k).1,by simp only [Pi.add_apply,sum_add_distrib,hv,add_zero,hx.1.2]⟩
  have hm : x-v ∈ slice y :=
    ⟨fun k => (both k).2,by simp only [Pi.sub_apply,sum_sub_distrib,hv,sub_zero,hx.1.2]⟩
  have e : x+v = x := hx.2 hp hm ⟨1/2,1/2,by norm_num,by norm_num,by norm_num,by
    ext k
    simp only [Pi.add_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul]
    ring⟩
  have hi' := congrFun e i
  simp [v,hne] at hi'
  exact hd.ne' hi'

def ones (x : LeafPoint) := univ.filter fun i => x i = 1

private theorem endpoints_or_interior {t : ℝ} (h : t ∈ Set.Icc (0:ℝ) 1)
    (hn : t ∉ Set.Ioo (0:ℝ) 1) : t = 0 ∨ t = 1 := by
  rcases h.1.eq_or_lt with h₁|h₁
  · exact .inl h₁.symm
  exact .inr (h.2.eq_or_lt.resolve_right (fun h₂ => hn ⟨h₁,h₂⟩))

/-- There are exactly three ones except at the upper endpoint.
An interior center gives precisely one fractional leaf. -/
theorem vertex_shape {y : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1)
    {x : LeafPoint} (hx : x ∈ (slice y).extremePoints ℝ) :
    (ones x).card = (if y = 1 then 4 else 3) ∧
    (∀ i, x i = 0 ∨ x i = y ∨ x i = 1) ∧
    (y ∈ Set.Ioo (0:ℝ) 1 → ∃! i, x i = y) ∧ g (pack y x) = 0 := by
  classical
  have hc : (∑ i, if x i = 1 then (1:ℝ) else 0) = (ones x).card := by
    simp [ones]
  rw [g_pack]
  by_cases h : ∃ j, x j ∈ Set.Ioo (0:ℝ) 1
  · obtain ⟨j,hj⟩ := h
    have bin (i) (hn : i ≠ j) : x i = 0 ∨ x i = 1 :=
      endpoints_or_interior (hx.1.1 _) (fun hi => hn (vertex_fraction hx hi hj))
    have split_sum (f : ℝ → ℝ) (f₀ : f 0 = 0) (f₁ : f 1 = 1) :
        ∑ i, f (x i) = ((ones x).card:ℝ) + f (x j) := by
      have hrep (i) : f (x i) = (if x i = 1 then 1 else 0) + if i=j then f (x j) else 0 := by
        by_cases e : i=j
        · simp [e,hj.2.ne]
        rcases bin i e with e'|e' <;> simp [e',e,f₀,f₁]
      rw [sum_congr rfl (fun i _ => hrep i),sum_add_distrib,hc]
      simp
    have he := split_sum id rfl rfl
    simp only [id_eq,hx.1.2] at he
    have hlo : (2:ℝ) < (ones x).card := by linarith only [hy.1,hj.2,he]
    have hhi : ((ones x).card:ℝ) < 4 := by linarith only [hy.2,hj.1,he]
    have k : (ones x).card = 3 := by
      have lo : 2 < (ones x).card := by exact_mod_cast hlo
      have hi : (ones x).card < 4 := by exact_mod_cast hhi
      omega
    rw [k] at he
    norm_num at he
    have heq : x j = y := by linarith only [he]
    have hy' : y ∈ Set.Ioo (0:ℝ) 1 := heq ▸ hj
    refine ⟨by simp [hy'.2.ne,k],?_,?_,?_⟩
    · intro i
      by_cases e : i=j
      · exact .inr (.inl (e ▸ heq))
      exact (bin i e).imp_right Or.inr
    · intro _
      exact ⟨j,heq,fun i hi => vertex_fraction hx (hi.symm ▸ hy') hj⟩
    · rw [split_sum (fun t => t^2) (by norm_num) (by norm_num),k,heq]
      norm_num
  · have bin (i) : x i = 0 ∨ x i = 1 :=
      endpoints_or_interior (hx.1.1 _) (fun hi => h ⟨i,hi⟩)
    have he : 3+y = ((ones x).card:ℝ) := by
      rw [← hx.1.2,← hc]
      exact sum_congr rfl fun i _ => by rcases bin i with e'|e' <;> simp [e']
    have hsq : (∑ i, x i^2) = 3+y := by
      rw [← hx.1.2]
      exact sum_congr rfl fun i _ => by rcases bin i with e'|e' <;> simp [e']
    have hlo : (3:ℝ) ≤ (ones x).card := by linarith only [hy.1,he]
    have hhi : ((ones x).card:ℝ) ≤ 4 := by linarith only [hy.2,he]
    have k : (ones x).card = 3 ∨ (ones x).card = 4 := by
      have lo : 3 ≤ (ones x).card := by exact_mod_cast hlo
      have hi : (ones x).card ≤ 4 := by exact_mod_cast hhi
      omega
    refine ⟨?_,fun i => (bin i).imp_right Or.inr,?_,?_⟩
    all_goals rcases k with k|k <;> rw [k] at he <;> norm_num at he
    all_goals simp [k,hsq,he,Set.mem_Ioo]
    all_goals have h₁ : y = 1 := by linarith only [he]
    all_goals norm_num [h₁]


/-- Equality in the square bound forces extremality because the sum
of squares is strictly convex. -/
theorem tight_vertex {y : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1)
    {x : LeafPoint} (hx : x ∈ slice y) (he : g (pack y x) = 0) :
    x ∈ (slice y).extremePoints ℝ := by
  refine ⟨hx,?_⟩
  rintro u hu v hv ⟨a,b,ha,hb,hab,hm⟩
  have upper {p : LeafPoint} (hp : p ∈ slice y) : ∑ i, p i^2 ≤ 3+y^2 := by
    have hs := budget_square (slice_feasible.mpr ⟨hy,hp⟩)
    rw [g_pack] at hs
    exact sub_nonneg.mp hs
  rw [g_pack] at he
  let w (i : Leaves) := a*(u i-x i)^2+b*(v i-x i)^2
  have nw (i) : 0 ≤ w i :=
    add_nonneg (mul_nonneg ha.le (sq_nonneg _)) (mul_nonneg hb.le (sq_nonneg _))
  have hw (i) : w i = a*u i^2+b*v i^2-x i^2 := by
    have hi : a*u i + b*v i = x i := congrFun hm i
    unfold w
    linarith only [congrArg (fun t => t*x i) hi,congrArg (fun t => t*x i^2) hab]
  have hs : ∑ i, w i = 0 := by
    refine le_antisymm ?_ (sum_nonneg fun i _ => nw i)
    simp only [hw,sum_sub_distrib,sum_add_distrib,← mul_sum]
    linarith only [he, mul_le_mul_of_nonneg_left (upper hu) ha.le,
      mul_le_mul_of_nonneg_left (upper hv) hb.le,congrArg (fun t => t*(3+y^2)) hab]
  funext i
  have hz := (sum_eq_zero_iff_of_nonneg (fun k _ => nw k)).mp hs i (mem_univ _)
  have hz' : a*(u i-x i)^2 = 0 := by
    unfold w at hz
    linarith only [hz,mul_nonneg ha.le (sq_nonneg (u i-x i)),mul_nonneg hb.le (sq_nonneg (v i-x i))]
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp hz').resolve_left ha.ne'))

theorem vertex_iff {y : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1) (x : LeafPoint) :
    x ∈ (slice y).extremePoints ℝ ↔ x ∈ slice y ∧ g (pack y x) = 0 :=
  ⟨fun hx => ⟨hx.1,(vertex_shape hy hx).2.2.2⟩,fun h => tight_vertex hy h.1 h.2⟩

theorem vertex_choices {y t : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1) :
    (∃ x ∈ (slice y).extremePoints ℝ, x none = t) ↔ t = 0 ∨ t = y ∨ t = 1 := by
  constructor
  · rintro ⟨x,hx,rfl⟩
    exact (vertex_shape hy hx).2.1 _
  · intro ht
    obtain ⟨z,hz,he,h₁,hg⟩ := endpoints hy ht
    let x : LeafPoint := fun i => z (some i)
    have ep : pack y x = z := by
      funext i
      cases i with
      | none => exact he.symm
      | some _ => rfl
    rw [← ep] at hz hg
    exact ⟨x,tight_vertex hy (slice_feasible.mp hz).2 hg,h₁⟩

theorem fixed_min {y : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1) :
    ∃ x ∈ (slice y).extremePoints ℝ, IsLeast ((fun u => q (pack y u)) '' slice y)
      (q (pack y x)) := by
  have best : ∃ t, (t = 0 ∨ t = y ∨ t = 1) ∧ penalty y t ≤ penalty y 0 ∧
      penalty y t ≤ penalty y y ∧ penalty y t ≤ penalty y 1 := by
    rcases le_total (penalty y 0) (penalty y y) with h|h
    · rcases le_total (penalty y 0) (penalty y 1) with e|e
      · exact ⟨0,.inl rfl,le_rfl,h,e⟩
      · exact ⟨1,.inr (.inr rfl),e,e.trans h,le_rfl⟩
    · rcases le_total (penalty y y) (penalty y 1) with e|e
      · exact ⟨y,.inr (.inl rfl),h,le_rfl,e⟩
      · exact ⟨1,.inr (.inr rfl),e.trans h,e,le_rfl⟩
  obtain ⟨t,ht,h₀,hm,h₁⟩ := best
  obtain ⟨x,hx,he⟩ := (vertex_choices hy).mpr ht
  refine ⟨x,hx,⟨x,hx.1,rfl⟩,?_⟩
  rintro _ ⟨u,hu,rfl⟩
  rw [q,(vertex_iff hy x).mp hx |>.2,zero_add]
  change penalty y (x none) ≤ q (pack y u)
  rw [he]
  exact lower_of_endpoints (slice_feasible.mpr ⟨hy,hu⟩) h₀ hm h₁

end Minlp.BudgetGap
