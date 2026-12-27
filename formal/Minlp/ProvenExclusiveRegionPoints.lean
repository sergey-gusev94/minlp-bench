module

public import Minlp.ExclusiveRegions
public import Minlp.OnOffHullCopies
public import Mathlib.Topology.Order.IntermediateValue

@[expose] public section

/-!
# Assignment and ball certificates for exclusive regions

A common point of the projected choice hulls lifts to private witnesses.
With integral choices the row and column margins imply injectivity. This
gives an objective bound even with allowances on the epigraph rows.
For two balls a clipped multiplier supplies both a feasible displacement
and a matching lower bound.
-/

noncomputable section
namespace Minlp.ExclusiveRegions
open Finset

variable {I K D : Type*} [Fintype D]

section Assignment

variable [Fintype I] [Fintype K] [DecidableEq K]

/-- The private variables may differ from one object to another. Only
containment of the choice hull in each projection is required. -/
theorem common_relaxation (C : K → Set (D → ℝ)) (ne : ∀ a, (C a).Nonempty)
    (hn : 0 < Fintype.card I) (hc : Fintype.card I ≤ Fintype.card K)
    {A : I → Type*} (P : ∀ i, (D → ℝ) → (K → ℝ) → A i → Prop)
    (proj : ∀ i, convexHull ℝ {p : (D → ℝ) × (K → ℝ) |
      ∃ a, p.1 ∈ C a ∧ p.2 = Pi.single a 1} ⊆ {p | ∃ u, P i p.1 p.2 u})
    (w : D → ℝ) :
    ∃ x y, ∃ u : ∀ i, A i, (∀ i, P i x y (u i)) ∧
      (∑ a, y a) = 1 ∧ (∀ a, 0 ≤ y a ∧ (∑ _i : I, y a) ≤ 1) ∧
      pairs (univ : Finset I) (fun _ _ => distance w x x) = 0 := by
  obtain ⟨S,hS⟩ := powersetCard_nonempty.mpr
    (show Fintype.card I ≤ (univ : Finset K).card by simpa using hc)
  have card := (mem_powersetCard.mp hS).2
  obtain ⟨x,y,hxy,hy,hs,cap,cost⟩ := relaxed_zero C S (card_pos.mp (card.symm ▸ hn))
    card (fun a _ => ne a) w
  have lift (i : I) : ∃ u, P i x y u := by
    apply proj i (a := (x,y))
    refine convexHull_mono ?_ hxy
    rintro p ⟨a,_,ha,he⟩
    exact ⟨a,ha,he⟩
  choose u hu using lift
  refine ⟨x,y,u,hu,?_,cap,cost⟩
  rw [← hs]
  exact (sum_subset (subset_univ S) fun a _ h => by simp [hy,h]).symm

omit [DecidableEq K] in
/-- Each accepted row has exactly one rounded unit, and the column
margins prevent two rows from choosing the same region. -/
theorem rounded_assignment (y : I → K → ℝ) (z : I → K → ℤ)
    {η : ℝ} {ρ : I → ℝ} {ν : K → ℝ} (nn : ∀ i a, 0 ≤ z i a)
    (near : ∀ i a, |y i a - z i a| ≤ η)
    (row : ∀ i, |∑ a, y i a - 1| ≤ ρ i) (col : ∀ a, ∑ i, y i a ≤ 1 + ν a)
    (rows : ∀ i, Fintype.card K * η + ρ i < 1)
    (cols : ∀ a, Fintype.card I * η + ν a < 1) :
    ∃ f : I → K, Function.Injective f ∧ ∀ i, z i (f i) = 1 := by
  classical
  have one (i : I) : ∃ a, z i a = 1 := by
    obtain ⟨a,h⟩ := OnOffHull.rounded_choice (nn i) (η := fun _ => η) (near i)
      (row i) (by simpa [add_comm] using rows i)
    have he : (z i a : ℝ) = 1 := by simpa [FiniteLog.choice] using congrFun h a
    exact ⟨a,by exact_mod_cast he⟩
  choose f hf using one
  refine ⟨f,?_,hf⟩
  intro i j he
  by_contra ne
  have cap : ∑ k, z k (f i) ≤ 1 := (FiniteLog.packing_margin (ρ := ν (f i)) (ρ' := 0)
    (η := fun _ => η) zero_lt_one (fun k => near k (f i)) (by simpa using col (f i))
    (by simp only [sum_const,card_univ,nsmul_eq_mul,one_mul]; linarith only [cols (f i)])).1
  have low : ∑ k ∈ ({i,j} : Finset I), z k (f i) ≤ 1 :=
    (sum_le_sum_of_subset_of_nonneg (subset_univ _) fun k _ _ => nn k (f i)).trans cap
  have hj : z j (f i) = 1 := he.symm ▸ hf j
  norm_num [ne,hj,hf] at low

/-- A lower bound on every set of occupied regions transfers to the
evaluated objective after subtracting the weighted row errors and the
objective evaluation error. The regions may already include allowances. -/
theorem paid_floor [LinearOrder I] (C : K → Set (D → ℝ)) (a : I → K) (ha : Function.Injective a)
    (x : I → D → ℝ) (hx : ∀ i, x i ∈ C (a i)) (w : D → ℝ) (hw : ∀ k, 0 ≤ w k)
    (L : Finset K → ℝ) (δ : K → K → ℝ)
    (valid : ∀ S ∈ univ.powersetCard (Fintype.card I), ∀ y : K → D → ℝ,
      (∀ k ∈ S, y k ∈ C k) → L S ≤ pairs S (fun i j => distance w (y i) (y j)))
    (improves : ∀ S ∈ univ.powersetCard (Fintype.card I), pairs S δ ≤ L S)
    (t σ : I → I → D → ℝ) (b E result : ℝ)
    (ht : ∀ i j, i < j → ∀ k, |x i k - x j k| ≤ t i j k + σ i j k)
    (eval : b + (∑ i, ∑ j with i < j, ∑ k, w k * t i j k) - E ≤ result) :
    ∃ h : ((univ : Finset K).powersetCard (Fintype.card I)).Nonempty,
      (univ.powersetCard (Fintype.card I)).inf' h (fun S => pairs S δ) ≤
        (univ.powersetCard (Fintype.card I)).inf' h L ∧
      b + (univ.powersetCard (Fintype.card I)).inf' h L -
        (∑ i, ∑ j with i < j, ∑ k, w k * σ i j k) - E ≤ result := by
  obtain ⟨h,hpair,hset⟩ :=
    occupied_floor univ C a ha (fun _ => mem_univ _) x hx w L δ valid improves
  refine ⟨h,hpair,?_⟩
  have he := epigraph hw x (fun i j k => t i j k + σ i j k) b
    (fun i j hij k => abs_sub_le_iff.mp (ht i j hij k))
  simp only [mul_add,sum_add_distrib] at he
  linarith only [hset,he,eval]

end Assignment

section Balls

/-- Euclidean length of a vector in coordinates. -/
def euclid (v : D → ℝ) := √(∑ k, v k ^ 2)

private theorem scale_euclid (v : D → ℝ) (a : ℝ) :
    euclid (fun k => a*v k) = |a| * euclid v := by
  simp only [euclid,mul_pow,← mul_sum,Real.sqrt_mul (sq_nonneg _),Real.sqrt_sq_eq_abs]

private theorem neg_euclid (v : D → ℝ) : euclid (-v) = euclid v := by
  simp [euclid]

/-- A displacement with length at most the sum of the radii can
be shared in proportion to the two radii, including zero radii. -/
private theorem share (c d v : D → ℝ) {r s : ℝ} (hr : 0 ≤ r) (hs : 0 ≤ s)
    (hv : euclid v ≤ r+s) :
    ∃ x y : D → ℝ, euclid (x-c) ≤ r ∧ euclid (y-d) ≤ s ∧
      ∀ k, x k - y k = (c k - d k) - v k := by
  rcases (add_nonneg hr hs).eq_or_lt with e|h
  · have zero : ∑ k, v k ^ 2 = 0 := by
      apply (Real.sqrt_eq_zero (by positivity)).mp
      exact le_antisymm (hv.trans e.ge) (Real.sqrt_nonneg _)
    have hz (k : D) := (sum_sq_eq_zero_iff univ v).mp zero k (mem_univ _)
    exact ⟨c,d,by simpa [euclid] using hr,by simpa [euclid] using hs,by simp [hz]⟩
  have bound (a : ℝ) (ha : 0 ≤ a) : euclid (fun k => (a/(r+s))*v k) ≤ a := by
    rw [scale_euclid,abs_of_nonneg (div_nonneg ha h.le)]
    exact (mul_le_mul_of_nonneg_left hv (div_nonneg ha h.le)).trans_eq (div_mul_cancel₀ a h.ne')
  refine ⟨c - (fun k => (r/(r+s))*v k), d + (fun k => (s/(r+s))*v k),?_,?_,fun k => ?_⟩
  · rw [sub_right_comm,sub_self,zero_sub,neg_euclid]; exact bound r hr
  · rw [add_sub_cancel_left]; exact bound s hs
  · simp only [Pi.sub_apply,Pi.add_apply]
    field_simp
    ring

/-- Attainable weighted distances between two Euclidean balls. -/
def ballValues (w c d : D → ℝ) (r s : ℝ) : Set ℝ :=
  {z | ∃ x y, euclid (x-c) ≤ r ∧ euclid (y-d) ≤ s ∧ distance w x y = z}

theorem intersecting_balls {w c d : D → ℝ} {r s : ℝ}
    (hw : ∀ k, 0 ≤ w k) (hr : 0 ≤ r) (hs : 0 ≤ s) (close : euclid (c-d) ≤ r+s) :
    IsLeast (ballValues w c d r s) 0 := by
  obtain ⟨x,y,hx,hy,he⟩ := share c d _ hr hs close
  refine ⟨⟨x,y,hx,hy,?_⟩,?_⟩
  · simp [distance,he]
  · rintro _ ⟨x,y,_,_,rfl⟩
    exact sum_nonneg fun k _ => mul_nonneg (hw k) (abs_nonneg _)

/-- Clipping z/t to the dual interval. At t = 0 use the signed endpoint,
or zero for zero displacement. -/
def clipped (w z t : ℝ) :=
  if z < -(t*w) then -w else if t*w < z then w else if t = 0 then 0 else z/t

private theorem clipped_spec {w t : ℝ} (hw : 0 ≤ w) (ht : 0 ≤ t) (z : ℝ) :
    let a := clipped w z t
    |a| ≤ w ∧ a*(z-t*a) = w*|z-t*a| ∧ (t*a)^2 = min |z| (t*w) ^ 2 := by
  have h : 0 ≤ t*w := mul_nonneg ht hw
  dsimp only [clipped]
  split
  · next lt =>
    have n : z-t*(-w) < 0 := by linarith
    have le : t*w ≤ |z| := by linarith [neg_le_abs z]
    rw [abs_neg,abs_of_nonneg hw,abs_of_neg n,min_eq_right le]
    exact ⟨le_rfl,by ring,by ring⟩
  split
  · next lt =>
    have p : 0 ≤ z-t*w := by linarith
    have le : t*w ≤ |z| := lt.le.trans (le_abs_self z)
    rw [abs_of_nonneg hw,abs_of_nonneg p,min_eq_right le]
    exact ⟨le_rfl,rfl,rfl⟩
  · next lo hi =>
    have le := abs_le.mpr (And.intro (le_of_not_gt lo) (le_of_not_gt hi))
    rw [min_eq_left le]
    split
    · next e =>
      have hz : z = 0 := by simpa [e] using le
      simp [hz,hw]
    · next e =>
      rw [mul_div_cancel₀ _ e, sub_self, abs_zero, mul_zero, mul_zero, sq_abs]
      exact ⟨by rw [abs_div,abs_of_nonneg ht,div_le_iff₀ (lt_of_le_of_ne ht (Ne.symm e)),mul_comm w]
                exact le,rfl,rfl⟩

private theorem price_exists {w v : D → ℝ} {R : ℝ} (hw : ∀ k, 0 < w k)
    (hn : 0 ≤ R) (h : R ≤ euclid v) :
    ∃ t ≥ 0, (t = 0 ↔ R = 0) ∧ (∑ k, min |v k| (t*w k) ^ 2) = R^2 := by
  let F := fun t : ℝ => ∑ k, min |v k| (t*w k) ^ 2
  have zero : F 0 = 0 := by simp [F]
  by_cases e : R = 0
  · exact ⟨0,le_rfl,iff_of_true rfl e,by simp [e]⟩
  let u := ∑ k, |v k| / w k
  have pos (k : D) : 0 ≤ |v k| / w k := div_nonneg (abs_nonneg _) (hw k).le
  have top : F u = (euclid v)^2 := by
    rw [euclid,Real.sq_sqrt (by positivity)]
    refine sum_congr rfl fun k _ => ?_
    have le : |v k| ≤ u * w k :=
      (div_le_iff₀ (hw k)).mp (single_le_sum (f := fun i => |v i|/w i)
        (fun i _ => pos i) (mem_univ k))
    rw [min_eq_left le,sq_abs]
  have hc : Continuous F := by unfold F; fun_prop
  obtain ⟨t,ht,he⟩ := intermediate_value_Icc (show 0 ≤ u from sum_nonneg fun i _ => pos i)
    hc.continuousOn (show R^2 ∈ Set.Icc (F 0) (F u) by
      rw [zero,top]; exact ⟨sq_nonneg _,pow_le_pow_left₀ hn h 2⟩)
  exact ⟨t,ht.1,⟨fun eq => by rw [eq,zero] at he; exact (sq_eq_zero_iff.mp he.symm),
    fun er => (e er).elim⟩,he⟩

/-- For separated balls, the scalar equation supplies a dual vector and
a feasible pair attaining its support bound. The zero-radius case uses
the signed endpoints of the dual box. -/
theorem separated_balls {w c d : D → ℝ} {r s : ℝ} (hw : ∀ k, 0 < w k)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (far : r+s ≤ euclid (c-d)) :
    ∃ t ≥ 0, (t = 0 ↔ r+s = 0) ∧ (∑ k, min |c k - d k| (t*w k) ^ 2) = (r+s)^2 ∧
      let a := fun k => clipped (w k) (c k - d k) t
      (∀ k, |a k| ≤ w k) ∧
      IsLeast (ballValues w c d r s) (a ⬝ᵥ c - a ⬝ᵥ d - (r+s)*euclid a) := by
  obtain ⟨t,ht,zero,eq⟩ := price_exists hw (add_nonneg hr hs) far
  let a := fun k => clipped (w k) (c k - d k) t
  let v := fun k => t*a k
  have spec (k : D) := clipped_spec (hw k).le ht (c k - d k)
  have box : ∀ k, |a k| ≤ w k := fun k => (spec k).1
  have norm : euclid v = r+s := by
    have h : ∑ k, v k ^ 2 = (r+s)^2 := (sum_congr rfl fun k _ => (spec k).2.2).trans eq
    rw [euclid,h,Real.sqrt_sq (add_nonneg hr hs)]
  have mul : t * euclid a = r+s := by
    rwa [← abs_of_nonneg ht,← scale_euclid]
  obtain ⟨x,y,hx,hy,he⟩ := share c d v hr hs norm.le
  refine ⟨t,ht,zero,eq,box,⟨x,y,hx,hy,?_⟩,?_⟩
  · have scalar (k : D) :
        w k * |x k - y k| = a k*c k - a k*d k - t*(a k)^2 := by
      rw [he]
      exact (spec k).2.1.symm.trans (by unfold a; ring)
    have h : ∑ k, a k ^ 2 = (euclid a)^2 := (Real.sq_sqrt (by positivity)).symm
    change distance w x y = a ⬝ᵥ c - a ⬝ᵥ d - (r+s)*euclid a
    simp only [distance,scalar,sum_sub_distrib,← mul_sum,h,dotProduct]
    rw [sq,← mul_assoc,mul]
  · rintro _ ⟨u,z,hu,hz,rfl⟩
    have h₁ : (-a) ⬝ᵥ u ≤ (-a) ⬝ᵥ c + r*euclid (-a) :=
      ball_support (x := u) (c := c) hu (-a)
    have h₂ : a ⬝ᵥ z ≤ a ⬝ᵥ d + s*euclid a := ball_support (x := z) (c := d) hz a
    rw [neg_euclid,neg_dotProduct,neg_dotProduct] at h₁
    change a ⬝ᵥ c - a ⬝ᵥ d - (r+s)*euclid a ≤ distance w u z
    linarith only [h₁,h₂,linear_le_distance box u z]

end Balls

section Radius

private theorem euclid_add (x y : D → ℝ) : euclid (x+y) ≤ euclid x + euclid y := by
  have h := Real.sum_mul_le_sqrt_mul_sqrt univ x y
  unfold euclid
  rw [Real.sqrt_le_left (by positivity),add_sq,Real.sq_sqrt (by positivity),
    Real.sq_sqrt (by positivity)]
  simp only [Pi.add_apply,add_sq,sum_add_distrib,mul_assoc,← mul_sum]
  linarith only [h]

/-- Radius from a selected big-M row under binary and row errors. -/
theorem bigM_radius {x c : D → ℝ} {y r M η ν : ℝ}
    (hm : 0 ≤ M) (near : |y-1| ≤ η)
    (row : (∑ k, (x k-c k)^2) + M*y ≤ r^2 + M + ν) :
    euclid (x-c) ≤ √(max 0 (r^2 + M*η + ν)) := by
  apply Real.sqrt_le_sqrt
  apply le_max_of_le_right
  simp only [Pi.sub_apply]
  linarith only [row,mul_le_mul_of_nonneg_left (abs_le.mp near).1 hm]

/-- The perspective denominator need not be one at the selected bit. -/
theorem selected_radius {v c : D → ℝ} {y t l u r E η ν : ℝ}
    (near : |y-1| ≤ η) (hn : 0 ≤ ν) (hl : 0 < l) (lo : l ≤ t) (hi : t ≤ u)
    (row : t*((∑ k, (v k/t-c k)^2) - r^2) + E*(y-1) ≤ ν) :
    euclid (v-c) ≤ u * √(max 0 (r^2 + (|E| * η + ν)/l)) +
      max |l-1| |u-1| * euclid c := by
  have ht := hl.trans_le lo
  let z := fun k => v k/t-c k
  have h : euclid z ≤ √(max 0 (r^2 + (|E| * η + ν)/l)) := by
    apply Real.sqrt_le_sqrt
    apply le_max_of_le_right
    rw [← sub_le_iff_le_add',le_div_iff₀ hl]
    have he : |E*(y-1)| ≤ |E| * η := by
      rw [abs_mul]; exact mul_le_mul_of_nonneg_left near (abs_nonneg _)
    rcases le_total (∑ k, z k ^ 2) (r^2) with h|h
    · exact (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h) hl.le).trans
        (add_nonneg ((abs_nonneg _).trans he) hn)
    · have bound := mul_le_mul_of_nonneg_right lo (sub_nonneg.mpr h)
      unfold z at *
      linarith only [bound,row,(abs_le.mp he).1]
  have shift : v-c = (fun k => t*z k) + (fun k => (t-1)*c k) := by
    funext k
    simp only [Pi.sub_apply,Pi.add_apply,z,mul_sub,mul_div_cancel₀ _ ht.ne']
    ring
  have err : |t-1| ≤ max |l-1| |u-1| := by
    apply abs_le.mpr
    exact ⟨by linarith [le_max_left |l-1| |u-1|,neg_le_abs (l-1)],
      by linarith [le_max_right |l-1| |u-1|,le_abs_self (u-1)]⟩
  rw [shift]
  apply (euclid_add _ _).trans
  rw [scale_euclid,scale_euclid,abs_of_pos ht]
  exact add_le_add (mul_le_mul hi h (Real.sqrt_nonneg _) (ht.le.trans hi))
    (mul_le_mul_of_nonneg_right err (Real.sqrt_nonneg _))

/-- Two-sided links at a rounded zero permit bounded leakage. -/
theorem unselected_link {v l u y η ν : ℝ} (near : |y| ≤ η)
    (lo : l*y-ν ≤ v) (hi : v ≤ u*y+ν) :
    |v| ≤ max |l| |u| * η + ν := by
  have left : |l*y| ≤ max |l| |u| * η := by
    rw [abs_mul]
    exact mul_le_mul (le_max_left _ _) near (abs_nonneg _) (le_max_of_le_left (abs_nonneg _))
  have right : |u*y| ≤ max |l| |u| * η := by
    rw [abs_mul]
    exact mul_le_mul (le_max_right _ _) near (abs_nonneg _) (le_max_of_le_left (abs_nonneg _))
  exact abs_le.mpr ⟨by linarith only [lo,(abs_le.mp left).1],
    by linarith only [hi,(abs_le.mp right).2]⟩

/-- The selected copy and the remaining links give a common outer ball
after the aggregation error is included. -/
theorem aggregate_radius [Fintype K] [DecidableEq K] (a : K) {v q : K → D → ℝ}
    {x c σ : D → ℝ} {R : ℝ} (sel : euclid (v a-c) ≤ R)
    (off : ∀ j, j ≠ a → ∀ k, |v j k| ≤ q j k)
    (agg : ∀ k, |x k - ∑ j, v j k| ≤ σ k) :
    euclid (x-c) ≤ R + euclid (fun k => σ k + ∑ j ∈ univ.erase a, q j k) := by
  have bound (k : D) : |x k - v a k| ≤ σ k + ∑ j ∈ univ.erase a, q j k := by
    have he : x k - v a k = (x k - ∑ j, v j k) + ∑ j ∈ univ.erase a, v j k := by
      rw [sum_erase_eq_sub (mem_univ a)]
      ring
    rw [he]
    exact (abs_add_le _ _).trans (add_le_add (agg k) ((abs_sum_le_sum_abs _ _).trans
      (sum_le_sum fun j hj => off j (mem_erase.mp hj).1 k)))
  rw [show x-c = (v a-c)+(x-v a) by abel]
  apply (euclid_add _ _).trans
  refine add_le_add sel (Real.sqrt_le_sqrt (sum_le_sum fun k _ => ?_))
  rw [Pi.sub_apply,← sq_abs (x k-v a k)]
  exact pow_le_pow_left₀ (abs_nonneg _) (bound k) 2

end Radius

section Loss

private theorem euclid_mono {x y : D → ℝ} (h : ∀ k, |x k| ≤ |y k|) :
    euclid x ≤ euclid y := by
  apply Real.sqrt_le_sqrt
  refine sum_le_sum fun k _ => ?_
  rw [← sq_abs (x k),← sq_abs (y k)]
  exact pow_le_pow_left₀ (abs_nonneg _) (h k) 2

/-- If the center lies in the original box, a point in the enlarged
ball at distance e or less from the box can be moved into the original
intersection at cost at most the radius increase plus e. -/
theorem original_position {x c l u : D → ℝ} {r Δ e : ℝ}
    (hr : 0 ≤ r) (hΔ : 0 ≤ Δ) (center : ∀ k, c k ∈ Set.Icc (l k) (u k))
    (ball : euclid (x-c) ≤ r+Δ)
    (box : ∃ v : D → ℝ, (∀ k, v k ∈ Set.Icc (l k) (u k)) ∧ euclid (x-v) ≤ e) :
    ∃ z : D → ℝ, euclid (z-c) ≤ r ∧ (∀ k, z k ∈ Set.Icc (l k) (u k)) ∧
      euclid (x-z) ≤ Δ+e := by
  obtain ⟨v,hv,he⟩ := box
  obtain ⟨y,z,hx,hz,hy⟩ := share x c (x-c) hΔ hr (by rwa [add_comm Δ])
  have yz : y = z := funext fun k => sub_eq_zero.mp ((hy k).trans (sub_self _))
  subst y
  rw [← neg_sub x z,neg_euclid] at hx
  let p := fun (a : D → ℝ) k => max (min (a k) (u k)) (l k)
  have clip (a b : D → ℝ) : euclid (p a-p b) ≤ euclid (a-b) := by
    apply euclid_mono
    intro k
    apply (abs_max_sub_max_le_abs _ _ _).trans
    exact (abs_min_sub_min_le_max _ _ _ _).trans
      (max_le le_rfl (by simp [Pi.sub_apply]))
  have fix : p c = c := funext fun k => by simp [p,min_eq_left (center k).2,max_eq_left (center k).1]
  have near : euclid (x-p x) ≤ e := by
    refine (euclid_mono (y := x-v) ?_).trans he
    intro k
    simp only [p,Pi.sub_apply]
    rcases le_total (x k) (l k) with lo|lo
    · rw [max_eq_right ((min_le_left _ _).trans lo),abs_of_nonpos (sub_nonpos.mpr lo)]
      linarith only [(hv k).1,neg_le_abs (x k-v k)]
    rw [max_eq_left (le_min lo ((hv k).1.trans (hv k).2))]
    rcases le_total (x k) (u k) with hi|hi
    · rw [min_eq_left hi,sub_self,abs_zero]; exact abs_nonneg _
    · rw [min_eq_right hi,abs_of_nonneg (sub_nonneg.mpr hi)]
      linarith only [(hv k).2,le_abs_self (x k-v k)]
  refine ⟨p z,(show euclid (p z-c) ≤ euclid (z-c) from by simpa [fix] using clip z c).trans hz,
    fun k => ⟨le_max_right _ _,max_le (min_le_right _ _) ((center k).1.trans (center k).2)⟩,?_⟩
  rw [show x - p z = (p x - p z) + (x - p x) by abel]
  exact (euclid_add _ _).trans (add_le_add ((clip x z).trans hx) near)

/-- A movement allowance is charged once per endpoint of every unordered
pair. Diagonal terms contribute nothing, even for a single object. -/
theorem movement_loss [Fintype I] {w : D → ℝ} (hw : ∀ k, 0 ≤ w k)
    (x y : I → D → ℝ) {E : ℝ} (move : ∀ i, euclid (x i-y i) ≤ E) :
    let n : ℝ := Fintype.card I
    pairs univ (fun i j => distance w (x i) (x j)) ≤
      pairs univ (fun i j => distance w (y i) (y j)) + n*(n-1)*euclid w*E := by
  classical
  let B := euclid w * E
  have cost (i : I) : distance w (x i) (y i) ≤ B := by
    have h := Real.sum_mul_le_sqrt_mul_sqrt univ w (fun k => |x i k-y i k|)
    simp only [sq_abs] at h
    exact h.trans (mul_le_mul_of_nonneg_left (move i) (Real.sqrt_nonneg _))
  let d := fun i j => distance w (y i) (y j) + (2*B - if i = j then 2*B else 0)
  have pair (i j : I) : distance w (x i) (x j) ≤ d i j := by
    by_cases h : i = j
    · subst j; simp [d,distance]
    have h₁ : distance w (x i) (x j) ≤ distance w (y i) (y j) +
        (distance w (x i) (y i) + distance w (x j) (y j)) := by
      simp only [distance,← sum_add_distrib,← mul_add]
      refine sum_le_sum fun k _ => mul_le_mul_of_nonneg_left ?_ (hw k)
      have a := abs_sub_le (x i k) (y i k) (x j k)
      have b := abs_sub_le (y i k) (y j k) (x j k)
      rw [abs_sub_comm (y j k) (x j k)] at b
      linarith only [a,b]
    simp only [d,ite_eq_right h,sub_zero]
    linarith only [cost i,cost j,h₁]
  refine (pairs_mono univ (e := d) (fun i _ j _ => pair i j)).trans_eq ?_
  simp [pairs,d,sum_add_distrib,sum_sub_distrib,B]
  ring

end Loss
end Minlp.ExclusiveRegions
