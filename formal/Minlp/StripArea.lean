module

public import Mathlib.Tactic.Choose
public import Minlp.DiskOrders
public import Mathlib.Analysis.Convex.Mul
public import Mathlib.Analysis.Convex.SpecificFunctions.Pow

@[expose] public section

/-!
# Area minimization and certificates for narrow strips

For any fixed order, height times width is concave on the admissible band.
The area lower bound thus needs only the two endpoints. The enclosure lemmas
bound the rounding error in the width and in the minimum over the endpoints.
-/

noncomputable section
namespace Minlp.DiskOrders
open Real Set

variable {A B H a b : ℝ}

private theorem edge_area_concave (ha : ∀ H ∈ Icc A B, Good H a)
    (hb : ∀ H ∈ Icc A B, Good H b) :
    ConcaveOn ℝ (Icc A B) (fun H => H * gap H a b) := by
  have hp (x : ℝ) (hx : x ∈ Icc A B) := (ha x hx).height_pos.le
  have hq (x : ℝ) (hx : x ∈ Icc A B) : 0 ≤ 2 * (a+b) - x := by
    linarith [(ha x hx).2, (hb x hx).2]
  have hI := convex_Icc (𝕜 := ℝ) A B
  have h : ConcaveOn ℝ (Icc A B) (fun x => x * (2 * (a+b) - x)) :=
    (concaveOn_id hI).mul ((concaveOn_const _ hI).sub (convexOn_id hI))
      (fun x hx => hp x hx) (fun x hx => hq x hx)
      (monotoneOn_id.antivaryOn (fun _ _ _ _ hxy => sub_le_sub_left hxy _))
  have hg : ConcaveOn ℝ (Icc A B) (fun x => gap x a b) := by
    refine ⟨hI, ?_⟩
    intro x hx y hy u v hu hv huv
    exact (strictConcaveOn_sqrt.concaveOn.2
      (show x * (2 * (a+b) - x) ∈ Ici 0 from mul_nonneg (hp x hx) (hq x hx))
      (show y * (2 * (a+b) - y) ∈ Ici 0 from mul_nonneg (hp y hy) (hq y hy))
      hu hv huv).trans (sqrt_le_sqrt (h.2 hx hy hu hv huv))
  exact (concaveOn_id hI).mul hg (fun x hx => hp x hx)
    (fun _ _ => sqrt_nonneg _)
    (monotoneOn_id.antivaryOn fun x hx y hy hxy =>
      gap_antitone (ha x hx) (hb x hx) (ha y hy) (hb y hy) hxy)

private theorem linear_area (a : ℝ) : ConcaveOn ℝ (Icc A B) (fun x => x * a) := by
  refine ⟨convex_Icc _ _, ?_⟩
  intro x _ y _ u v _ _ _
  simp only [smul_eq_mul]
  exact le_of_eq (by ring)

/-- Concavity also holds for one disk or a degenerate band. -/
theorem area_concave (l : List ℝ) (h : ∀ a ∈ l, Good A a ∧ Good B a) :
    ConcaveOn ℝ (Icc A B) (fun H => H * width H l) := by
  induction l with
  | nil => exact linear_area 0
  | cons a l ih =>
    cases l with
    | nil => exact linear_area (2*a)
    | cons b l =>
      have hb (x : ℝ) (hx : x ∈ a :: b :: l) (H : ℝ) (hH : H ∈ Icc A B) :=
        (h x hx).1.between (h x hx).2 hH.1 hH.2
      have edge := edge_area_concave (hb a (by simp)) (hb b (by simp))
      refine (((linear_area (a-b)).add edge).add
        (ih (fun x hx => h x (List.mem_cons_of_mem _ hx)))).congr ?_
      intro x _
      simp only [Pi.add_apply, width, rawWidth]
      ring

theorem area_endpoint (l : List ℝ) (h : ∀ a ∈ l, Good A a ∧ Good B a)
    (hH : H ∈ Icc A B) :
    min (A * width A l) (B * width B l) ≤ H * width H l :=
  (area_concave l h).ge_on_segment (left_mem_Icc.mpr (hH.1.trans hH.2))
    (right_mem_Icc.mpr (hH.1.trans hH.2)) (Icc_subset_segment hH)

/-- The test needs only comparisons and products of the radicands, even at equality. -/
theorem two_roots_test {p q t : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (ht : 0 ≤ t) :
    t ≤ √p + √q ↔ t^2 - p - q ≤ 0 ∨ (t^2 - p - q)^2 ≤ 4*p*q := by
  have e : (2*√p*√q)^2 = 4*p*q := by
    rw [mul_pow, mul_pow, sq_sqrt hp, sq_sqrt hq]
    ring
  have h := add_nonneg (sqrt_nonneg p) (sqrt_nonneg q)
  have ht' : 0 ≤ 2*√p*√q := by positivity
  rw [← sq_le_sq₀ ht h, add_sq, sq_sqrt hp, sq_sqrt hq, ← e]
  constructor
  · intro hle
    by_cases h' : t^2 - p - q ≤ 0
    · exact Or.inl h'
    · exact Or.inr ((sq_le_sq₀ (le_of_not_ge h') ht').mpr (by linarith))
  · rintro (h'|h')
    · linarith
    · linarith [le_of_sq_le_sq h' ht']


/-- Bisect by a rational test on the squared midpoint. -/
def bisect (p : ℚ) : ℕ → ℚ → ℚ → ℚ × ℚ
  | 0, l, u => (l,u)
  | n+1, l, u =>
    let m := (l+u)/2
    if m^2 ≤ p then bisect p n m u else bisect p n l m

theorem bisect_bounds {p l u : ℚ} (hl : 0 ≤ l) (hu : 0 ≤ u)
    (hlp : l^2 ≤ p) (hup : p ≤ u^2) (n : ℕ) :
    let (v,w) := bisect p n l u
    l ≤ v ∧ w ≤ u ∧ 0 ≤ v ∧ 0 ≤ w ∧ v^2 ≤ p ∧ p ≤ w^2 ∧ w - v = (1/2)^n * (u-l) := by
  induction n generalizing l u with
  | zero => simp [bisect, hl, hu, hlp, hup]
  | succ n ih =>
    have hlu := (sq_le_sq₀ hl hu).mp (hlp.trans hup)
    have hm : 0 ≤ (l+u)/2 := by linarith
    rw [bisect]
    dsimp only
    split
    · rename_i h
      obtain ⟨hv, hw, hv₀, hw₀, hvp, hwp, he⟩ := ih hm hu h hup
      exact ⟨le_trans (by linarith : l ≤ (l+u)/2) hv, hw, hv₀, hw₀, hvp, hwp,
        he.trans (by rw [pow_succ]; ring)⟩
    · rename_i h
      obtain ⟨hv, hw, hv₀, hw₀, hvp, hwp, he⟩ := ih hl hm hlp (le_of_not_ge h)
      exact ⟨hv, hw.trans (by linarith), hv₀, hw₀, hvp, hwp,
        he.trans (by rw [pow_succ]; ring)⟩

/-- For rational data, arbitrarily small gap enclosures have rational ends. -/
theorem rational_gap {H a b : ℚ} (ha : Good H a) (hb : Good H b)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ l u : ℚ, 0 ≤ l ∧ u ≤ a+b ∧ (l : ℝ) ≤ gap H a b ∧ gap H a b ≤ u ∧
      (u : ℝ) - l ≤ ε := by
  let p := H * (2 * (a+b) - H)
  have hp : (p : ℝ) = gap H a b ^ 2 := by rw [gap_sq ha hb]; unfold p; push_cast; ring
  have h₀ : 0 ≤ p := by exact_mod_cast (show (0:ℝ) ≤ p by rw [hp]; positivity)
  have h₁ : p ≤ (a+b)^2 := by
    unfold p
    linarith [sq_nonneg (H - (a+b))]
  have hs : 0 < ((a+b : ℚ) : ℝ) := by push_cast; exact add_pos ha.pos hb.pos
  have hs' : 0 < a+b := by exact_mod_cast hs
  obtain ⟨n, hn⟩ := exists_pow_lt_of_lt_one (div_pos hε hs) (by norm_num : (1:ℝ)/2 < 1)
  obtain ⟨hl, hu, _, hu₀, hlp, hup, he⟩ :=
    bisect_bounds (le_refl (0:ℚ)) hs'.le (by simpa using h₀ : (0:ℚ)^2 ≤ p) h₁ n
  refine ⟨_, _, hl, hu, le_of_sq_le_sq ?_ (gap_pos ha hb).le,
    le_of_sq_le_sq ?_ (by exact_mod_cast hu₀), ?_⟩
  · rw [← hp]
    exact_mod_cast hlp
  · rw [← hp]
    exact_mod_cast hup
  · rw [← Rat.cast_sub, he]
    simp only [sub_zero, Rat.cast_mul, Rat.cast_pow, Rat.cast_div, Rat.cast_one, Rat.cast_ofNat]
    exact ((lt_div_iff₀ hs).mp hn).le

/-- A bound on each consecutive gap sums to a bound on the end-wall width. -/
theorem width_enclosure (l : List ℝ) {L U : ℝ → ℝ → ℝ} {δ : ℝ}
    (bounds : ∀ a ∈ l, ∀ b ∈ l, L a b ≤ gap H a b ∧ gap H a b ≤ U a b ∧ U a b - L a b ≤ δ) :
    rawWidth L l ≤ width H l ∧ width H l ≤ rawWidth U l ∧
    rawWidth U l - rawWidth L l ≤ (↑(l.length - 1) : ℝ) * δ := by
  induction l with
  | nil => simp [width, rawWidth]
  | cons a l ih =>
    cases l with
    | nil => simp [width, rawWidth]
    | cons b l =>
      obtain ⟨bl,bu,bd⟩ := bounds a (by simp) b (by simp)
      obtain ⟨il,iu,id⟩ := ih (fun x hx y hy =>
        bounds x (List.mem_cons_of_mem _ hx) y (List.mem_cons_of_mem _ hy))
      simp only [width, rawWidth, List.length_cons, Nat.add_sub_cancel, Nat.cast_add,
        Nat.cast_one] at il iu id ⊢
      exact ⟨by linarith, by linarith, by linarith⟩

/-- The lower and upper endpoints may be minimized at different heights.
This includes any constant offset in the area objective. -/
theorem min_enclosure {x y l u r v ε : ℝ}
    (h₁ : l ≤ x ∧ x ≤ u ∧ u - l ≤ ε) (h₂ : r ≤ y ∧ y ≤ v ∧ v - r ≤ ε) (C : ℝ) :
    min l r - C ≤ min x y - C ∧ min x y - C ≤ min u v - C ∧
    (min u v - C) - (min l r - C) ≤ ε := by
  refine ⟨sub_le_sub_right ?_ C, sub_le_sub_right ?_ C, ?_⟩
  · exact min_le_min h₁.1 h₂.1
  · exact min_le_min h₁.2.1 h₂.2.1
  · rcases le_total l r with h | h
    · rw [min_eq_left h]
      linarith [min_le_left u v, h₁.2.2]
    · rw [min_eq_right h]
      linarith [min_le_right u v, h₂.2.2]

/-- Rational gaps give a rational width for a list of rational radii. -/
theorem rawWidth_rational {l : List ℝ} (hr : ∀ a ∈ l, ∃ q : ℚ, (q : ℝ) = a)
    (f : ℝ → ℝ → ℚ) : ∃ q : ℚ, (q : ℝ) = rawWidth (fun a b => f a b) l := by
  induction l with
  | nil => exact ⟨0, by simp [rawWidth]⟩
  | cons a l ih =>
    obtain ⟨x,rfl⟩ := hr a (by simp)
    cases l with
    | nil => exact ⟨2*x, by simp [rawWidth]⟩
    | cons b l =>
      obtain ⟨y,rfl⟩ := hr b (by simp)
      obtain ⟨w,hw⟩ := ih (fun a ha => hr a (List.mem_cons_of_mem _ ha))
      exact ⟨x + f x y - y + w, by push_cast; rw [hw]; rfl⟩

/-- Simultaneous rational bounds for the width. The upper gaps also lie
below the sum of the radii, so the width cannot exceed the sum of diameters. -/
theorem rational_width {H : ℚ} {l : List ℝ} (hr : ∀ a ∈ l, ∃ q : ℚ, (q : ℝ) = a)
    (hg : ∀ a ∈ l, Good H a) {δ : ℝ} (hd : 0 < δ) :
    ∃ (u : ℝ → ℝ → ℚ) (v w : ℚ),
      (∀ a ∈ l, ∀ b ∈ l, gap H a b ≤ u a b ∧ (u a b : ℝ) ≤ a+b) ∧
      (w : ℝ) = rawWidth (fun a b => u a b) l ∧
      (v : ℝ) ≤ width H l ∧ width H l ≤ w ∧
      (w : ℝ) - v ≤ (↑(l.length - 1) : ℝ) * δ := by
  have aux (a b : ℝ) : ∃ t u : ℚ, a ∈ l → b ∈ l →
      (t : ℝ) ≤ gap H a b ∧ gap H a b ≤ u ∧ (u : ℝ) - t ≤ δ ∧ (u : ℝ) ≤ a+b := by
    by_cases ha : a ∈ l
    · by_cases hb : b ∈ l
      · obtain ⟨x,rfl⟩ := hr a ha
        obtain ⟨y,rfl⟩ := hr b hb
        obtain ⟨t,u,_,hu,ht,hg',he⟩ := rational_gap (hg x ha) (hg y hb) hd
        exact ⟨t,u,fun _ _ => ⟨ht,hg',he,by exact_mod_cast hu⟩⟩
      · exact ⟨0,0,fun _ h => (hb h).elim⟩
    · exact ⟨0,0,fun h => (ha h).elim⟩
  choose t u h using aux
  obtain ⟨v,hv⟩ := rawWidth_rational hr t
  obtain ⟨w,hw⟩ := rawWidth_rational hr u
  refine ⟨u,v,w,fun a ha b hb => ⟨(h a b ha hb).2.1, (h a b ha hb).2.2.2⟩,hw,?_⟩
  rw [hv,hw]
  exact width_enclosure l (fun a ha b hb =>
    ⟨(h a b ha hb).1, (h a b ha hb).2.1, (h a b ha hb).2.2.1⟩)

/-- Error budget for the whole band, using enclosures at just two heights. -/
theorem area_enclosure {l : List ℝ} (h : ∀ a ∈ l, Good A a ∧ Good B a)
    (hA : 0 ≤ A) (hH : H ∈ Icc A B) {x y v w δ ε : ℝ}
    (hε : B * ((↑(l.length - 1) : ℝ) * δ) ≤ ε)
    (hx : x ≤ width A l ∧ width A l ≤ v ∧ v-x ≤ (↑(l.length - 1) : ℝ) * δ)
    (hy : y ≤ width B l ∧ width B l ≤ w ∧ w-y ≤ (↑(l.length - 1) : ℝ) * δ) (C : ℝ) :
    min (A*x) (B*y) - C ≤ H * width H l - C ∧
    min (A * width A l) (B * width B l) - C ≤ min (A*v) (B*w) - C ∧
    (min (A*v) (B*w) - C) - (min (A*x) (B*y) - C) ≤ ε := by
  have mul {a X V : ℝ} (ha : 0 ≤ a) (hb : a ≤ B)
      (hh : X ≤ width a l ∧ width a l ≤ V ∧ V-X ≤ (↑(l.length - 1) : ℝ) * δ) :
      a*X ≤ a * width a l ∧ a * width a l ≤ a*V ∧ a*V-a*X ≤ ε := by
    refine ⟨mul_le_mul_of_nonneg_left hh.1 ha, mul_le_mul_of_nonneg_left hh.2.1 ha, ?_⟩
    rw [← mul_sub]
    exact (mul_le_mul hb hh.2.2 (sub_nonneg.mpr (hh.1.trans hh.2.1)) (ha.trans hb)).trans hε
  have hAB := hH.1.trans hH.2
  obtain ⟨hl,hu⟩ := min_enclosure (mul hA hAB hx) (mul (hA.trans hAB) le_rfl hy) C
  exact ⟨hl.trans (sub_le_sub_right (area_endpoint l h hH) C),hu⟩

variable {l : List ℝ}

/-- Minimum area over all heights and permutations. -/
theorem least_area (hne : l ≠ []) (hs : l.Pairwise (· ≤ ·))
    (ha : ∀ i ∈ l, Good A i) (hb : ∀ i ∈ l, Good B i)
    (ht : Test B l) (hab : A ≤ B) (C : ℝ) :
    IsLeast {v : ℝ | ∃ H ∈ Icc A B, ∃ (W : ℝ) (p : List ℝ), p.Perm l ∧ Fits H W p ∧ v = H*W-C}
      (min (A * width A (zigzag l)) (B * width B (zigzag l)) - C) := by
  have opt {H : ℝ} (h : H ∈ Icc A B) := optimal_strip hne hs ha hb ht h.1 h.2
  constructor
  · have atEnd {H : ℝ} (h : H ∈ Icc A B) :
        ∃ p : List ℝ, p.Perm l ∧ Fits H (width H (zigzag l)) p := (opt h).1
    rcases le_total (A * width A (zigzag l)) (B * width B (zigzag l)) with h|h
    · rw [min_eq_left h]
      obtain ⟨p,hp,hf⟩ := atEnd (left_mem_Icc.mpr hab)
      exact ⟨A,left_mem_Icc.mpr hab,_,p,hp,hf,rfl⟩
    · rw [min_eq_right h]
      obtain ⟨p,hp,hf⟩ := atEnd (right_mem_Icc.mpr hab)
      exact ⟨B,right_mem_Icc.mpr hab,_,p,hp,hf,rfl⟩
  · rintro _ ⟨H,hH,W,p,hp,hf,rfl⟩
    obtain ⟨i,hi⟩ := List.exists_mem_of_ne_nil l hne
    have hz := (zigzag_perm l).subset
    refine sub_le_sub_right ((area_endpoint (zigzag l)
      (fun j h => ⟨ha j (hz h), hb j (hz h)⟩) hH).trans ?_) _
    exact mul_le_mul_of_nonneg_left ((opt hH).2 ⟨p,hp,hf⟩)
      ((ha i hi).height_pos.le.trans hH.1)

/-- The placement itself has rational centers. -/
def RationalFits (H W : ℚ) (l : List ℝ) : Prop :=
  ∃ ps : List Disk, ps.map Disk.r = l ∧
    (∀ p ∈ ps, p.InStrip H ∧ p.r ≤ p.x ∧ p.x + p.r ≤ W) ∧ ps.Pairwise Before ∧
    ∀ p ∈ ps, ∃ x y : ℚ, (x : ℝ) = p.x ∧ (y : ℝ) = p.y

theorem RationalFits.fits {H W : ℚ} (h : RationalFits H W l) : Fits H W l := by
  obtain ⟨ps,he,hw,ho,_⟩ := h
  exact ⟨ps,he,hw,ho⟩

/-- A redundant lower bound on width can be as large as the largest diameter. -/
theorem Fits.diameter {W : ℝ} (h : Fits H W l) (ha : a ∈ l) : 2*a ≤ W := by
  obtain ⟨ps,rfl,hw,_⟩ := h
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp ha
  linarith only [(hw p hp).2.1,(hw p hp).2.2]

private theorem rational_centers (H x : ℚ) (f : ℝ → ℝ → ℚ) (lo : Bool)
    (hr : ∀ i ∈ a :: l, ∃ q : ℚ, (q : ℝ) = i) :
    ∀ p ∈ place (fun i j => f i j) H x lo a l, ∃ X Y : ℚ, (X : ℝ) = p.x ∧ (Y : ℝ) = p.y := by
  induction l generalizing a x lo with
  | nil =>
    obtain ⟨z,rfl⟩ := hr a (by simp)
    intro p hp
    rw [place,List.mem_singleton] at hp
    subst p
    exact ⟨x, if lo then z else H-z, rfl, by cases lo <;> simp [contact]⟩
  | cons b l ih =>
    obtain ⟨z,rfl⟩ := hr a (by simp)
    intro p hp
    rw [place,List.mem_cons] at hp
    rcases hp with rfl | h
    · exact ⟨x, if lo then z else H-z, rfl, by cases lo <;> simp [contact]⟩
    · apply ih (x + f z b) (!lo) (fun i hi => hr i (List.mem_cons_of_mem _ hi)) p
      simpa only [Rat.cast_add] using h

/-- Rational width certificate at a specified height, with a feasible packing. -/
theorem width_certificate {H : ℚ} (hne : l ≠ []) (hr : ∀ a ∈ l, ∃ q : ℚ, (q : ℝ) = a)
    (hg : ∀ a ∈ l, Good H a) (ht : Test H l) {ε : ℝ} (he : 0 < ε) :
    ∃ v w : ℚ, RationalFits H w l ∧ (w : ℝ) ≤ 2*l.sum ∧ (v : ℝ) ≤ width H l ∧
      width H l ≤ w ∧ (w : ℝ) - v ≤ ε := by
  let n := (↑(l.length - 1) : ℝ)
  have h : 0 < max 1 n := lt_max_of_lt_left one_pos
  obtain ⟨u,v,w,hu,hw,hv,hw',hd⟩ := rational_width hr hg (div_pos he h)
  have hcap : (w : ℝ) ≤ 2*l.sum := by
    rw [hw]
    exact rawWidth_le fun i hi j hj => (hu i hi j hj).2
  refine ⟨v,w,?_,hcap,hv,hw',hd.trans ?_⟩
  · have hmaj : Majorizes (fun i j => u i j) H l := fun i hi j hj => (hu i hi j hj).1
    cases l with
    | nil => contradiction
    | cons a l =>
      obtain ⟨x,rfl⟩ := hr a (by simp)
      refine ⟨place (fun i j => u i j) H x true x l,place_radii ..,?_,
        place_separated hg hmaj ht _ _,rational_centers H x u true hr⟩
      intro p hp
      obtain ⟨hy,hl,hr'⟩ := place_walls hg hmaj _ _ p hp
      exact ⟨hy,by linarith,by rw [hw]; linarith⟩
  · exact (mul_le_mul_of_nonneg_right (le_max_right 1 n) (div_pos he h).le).trans
      (le_of_eq (mul_div_cancel₀ ε h.ne'))

/-- A rational lower bound and a rational feasible endpoint packing within
the prescribed area tolerance of that bound. -/
theorem area_certificate {A B C : ℚ} (hne : l ≠ []) (hs : l.Pairwise (· ≤ ·))
    (hr : ∀ i ∈ l, ∃ q : ℚ, (q : ℝ) = i)
    (ha : ∀ i ∈ l, Good A i) (hb : ∀ i ∈ l, Good B i)
    (ht : Test B l) (hab : (A : ℝ) ≤ B) {ε : ℝ} (he : 0 < ε) :
    ∃ v H W : ℚ, (H = A ∨ H = B) ∧ RationalFits H W (zigzag l) ∧
      (W : ℝ) ≤ 2*l.sum ∧
      (∀ h ∈ Icc (A : ℝ) B, ∀ w (p : List ℝ), p.Perm l → Fits h w p → (v : ℝ) ≤ h*w - C) ∧
      (H : ℝ)*W - C - v ≤ ε := by
  obtain ⟨i,hi⟩ := List.exists_mem_of_ne_nil l hne
  have hA := (ha i hi).height_pos
  have hB := (hb i hi).height_pos
  have hz := zigzag_perm l
  have zn : zigzag l ≠ [] := by intro h; rw [h] at hz; exact hne hz.nil_eq.symm
  have zr := fun i h => hr i (hz.subset h)
  have hd := div_pos he hB
  obtain ⟨x,v,hf,capA,hx,hv,hdv⟩ := width_certificate zn zr
    (fun i h => ha i (hz.subset h)) ((ht.lower ha hb hab).perm hz) hd
  obtain ⟨y,w,hg,capB,hy,hw,hdw⟩ := width_certificate zn zr
    (fun i h => hb i (hz.subset h)) (ht.perm hz) hd
  rw [hz.sum_eq] at capA capB
  have err {u t : ℝ} (hu : 0 ≤ u) (hut : u ≤ B) (hd' : t ≤ ε/B) : u*t ≤ ε :=
    (mul_le_mul_of_nonneg_left hd' hu).trans
      ((mul_le_mul_of_nonneg_right hut hd.le).trans (le_of_eq (mul_div_cancel₀ ε hB.ne')))
  obtain ⟨hl,_,hu⟩ := min_enclosure (ε := ε)
    ⟨mul_le_mul_of_nonneg_left hx hA.le, mul_le_mul_of_nonneg_left hv hA.le,
      by rw [← mul_sub]; exact err hA.le hab hdv⟩
    ⟨mul_le_mul_of_nonneg_left hy hB.le, mul_le_mul_of_nonneg_left hw hB.le,
      by rw [← mul_sub]; exact err hB.le le_rfl hdw⟩ (C : ℝ)
  let L := min (A*x) (B*y) - C
  have hL : (L : ℝ) = min ((A : ℝ)*x) ((B : ℝ)*y) - C := by unfold L; push_cast; rfl
  have bound (h : ℝ) (hH : h ∈ Icc (A : ℝ) B) (u : ℝ) (p : List ℝ)
      (hp : p.Perm l) (hf' : Fits h u p) : (L : ℝ) ≤ h*u - C := by
    rw [hL]
    exact hl.trans ((least_area hne hs ha hb ht hab C).2 ⟨h,hH,u,p,hp,hf',rfl⟩)
  rcases le_total ((A : ℝ)*v) ((B : ℝ)*w) with h|h
  · rw [min_eq_left h] at hu
    exact ⟨L,A,v,Or.inl rfl,hf,capA,bound,by rw [hL]; exact hu⟩
  · rw [min_eq_right h] at hu
    exact ⟨L,B,w,Or.inr rfl,hg,capB,bound,by rw [hL]; exact hu⟩

end Minlp.DiskOrders
