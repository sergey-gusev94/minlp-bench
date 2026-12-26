module

public import Mathlib.Analysis.Convex.SpecificFunctions.Pow
public import Mathlib.Analysis.Convex.Join
public import Mathlib.Analysis.Convex.Topology
public import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Real powers on a ratio wedge

Supplement B, "Envelopes of real-exponent monomials on a ratio wedge".
For nonzero degree, two scalar power curves give exact formulas for both
the input hull and the graph hull. Their interval overlap test handles
all sign patterns, including zero exponents and coincident bounds.

At degree zero the ordinary hull is the convex join of two
rays. The weights that interpolate the height can be chosen independently
of the weights on the input slopes when both weights are positive. At the
boundary this independence holds only after taking the closure.
-/

noncomputable section
open Set

namespace Minlp.WedgeEnvelopes

abbrev Point := ℝ × ℝ × ℝ

def graph (p q l u a₁ a₂ : ℝ) : Set Point :=
  {v | 0 < v.1 ∧ v.2.1 / v.1 ∈ Icc p q ∧ v.2.2 ∈ Icc l u ∧
    v.2.2 = v.1 ^ a₁ * v.2.1 ^ a₂}

/-- The lifted point of height A at positive scale t on the ray of slope a. -/
def lift (a A t : ℝ) : Point := (t, a * t, A)

private def ray (a A : ℝ) : Set Point := {v | ∃ t : ℝ, 0 < t ∧ lift a A t = v}

private theorem ray_convex (a A : ℝ) : Convex ℝ (ray a A) := by
  rintro _ ⟨t, ht, rfl⟩ _ ⟨s, hs, rfl⟩ c d hc hd hcd
  refine ⟨c * t + d * s, ?_, ?_⟩
  · rcases hc.eq_or_lt with h | h
    · rw [← h, zero_add] at hcd
      simpa [← h, hcd] using hs
    · exact add_pos_of_pos_of_nonneg (mul_pos h ht) (mul_nonneg hd hs.le)
  · simp only [lift, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.mk.injEq]
    exact ⟨trivial, by ring, by linear_combination -A * hcd⟩

/-- The open segment of heights is a singleton if both boundary heights agree. -/
def ordinary (a b A B : ℝ) : Set Point :=
  {v | 0 < v.1 ∧ ((v.2.1 = a * v.1 ∧ v.2.2 = A) ∨
    (v.2.1 = b * v.1 ∧ v.2.2 = B) ∨
    (a * v.1 < v.2.1 ∧ v.2.1 < b * v.1 ∧ v.2.2 ∈ openSegment ℝ A B))}

def slab (a b A B : ℝ) : Set Point :=
  {v | 0 ≤ v.1 ∧ a * v.1 ≤ v.2.1 ∧ v.2.1 ≤ b * v.1 ∧
    min A B ≤ v.2.2 ∧ v.2.2 ≤ max A B}

private def mix (a b A B x y c d : ℝ) : Point := (x+y, a*x+b*y, c*A+d*B)

variable {a b A B : ℝ}

private theorem mix_mem {x y c d : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hc : 0 < c) (hd : 0 < d) (hcd : c+d = 1) :
    mix a b A B x y c d ∈ convexJoin ℝ (ray a A) (ray b B) := by
  refine mem_convexJoin.mpr ⟨_, ⟨x/c, div_pos hx hc, rfl⟩, _, ⟨y/d, div_pos hy hd, rfl⟩,
    c, d, hc.le, hd.le, hcd, ?_⟩
  simp only [mix, lift, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.mk.injEq]
  refine ⟨?_, ?_, trivial⟩ <;> field_simp

private theorem join_eq (hab : a ≤ b) (same : a = b → A = B) :
    convexJoin ℝ (ray a A) (ray b B) = ordinary a b A B := by
  apply Set.Subset.antisymm
  · intro v hv
    obtain ⟨_, ⟨x,hx,rfl⟩, _, ⟨y,hy,rfl⟩, c,d,hc,hd,hcd,rfl⟩ := mem_convexJoin.mp hv
    rcases hc.eq_or_lt with h | h
    · rw [← h, zero_add] at hcd
      rw [← h, hcd, zero_smul, one_smul, zero_add]
      exact ⟨hy, .inr (.inl ⟨rfl,rfl⟩)⟩
    rcases hd.eq_or_lt with i | i
    · rw [← i, add_zero] at hcd
      rw [← i, hcd, zero_smul, one_smul, add_zero]
      exact ⟨hx, .inl ⟨rfl,rfl⟩⟩
    simp only [ordinary, mem_ofPred_eq, lift, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul]
    refine ⟨add_pos (mul_pos h hx) (mul_pos i hy), ?_⟩
    rcases hab.eq_or_lt with hh | hh
    · have eq := same hh
      subst b; subst B
      exact Or.inl ⟨by ring, by linear_combination A * hcd⟩
    right; right
    refine ⟨?_, ?_, c,d,h,i,hcd,rfl⟩
    · linear_combination mul_pos (mul_pos i hy) (sub_pos.mpr hh)
    · linear_combination mul_pos (mul_pos h hx) (sub_pos.mpr hh)
  · rintro ⟨t,y,z⟩ ⟨ht,left | right | mid⟩
    · dsimp at left; obtain ⟨rfl,rfl⟩ := left
      exact mem_convexJoin.mpr ⟨_, ⟨t,ht,rfl⟩, _, ⟨1,one_pos,rfl⟩, left_mem_segment ..⟩
    · dsimp at right; obtain ⟨rfl,rfl⟩ := right
      exact mem_convexJoin.mpr ⟨_, ⟨1,one_pos,rfl⟩, _, ⟨t,ht,rfl⟩, right_mem_segment ..⟩
    · obtain ⟨lo,hi,c,d,hc,hd,hcd,hz⟩ := mid
      have rat : y / t ∈ Ioo a b := ⟨(lt_div_iff₀ ht).mpr lo, (div_lt_iff₀ ht).mpr hi⟩
      obtain ⟨r,s,hr,hs,hrs,he⟩ := (Convex.mem_Ioo (rat.1.trans rat.2)).mp rat
      have he' := (eq_div_iff ht.ne').mp he
      have eq : mix a b A B (r*t) (s*t) c d = (t,y,z) := by
        change c*A+d*B = z at hz
        refine Prod.ext ?_ (Prod.ext ?_ hz)
        · change r*t+s*t=t
          rw [← add_mul, hrs, one_mul]
        · change a*(r*t)+b*(s*t)=y
          linear_combination he'
      rw [← eq]
      exact mix_mem (mul_pos hr ht) (mul_pos hs ht) hc hd hcd

private theorem mix_closure {x y c d : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hcd : c+d = 1) :
    mix a b A B x y c d ∈ closure (convexJoin ℝ (ray a A) (ray b B)) := by
  let w := mix a b A B 1 1 (1/2) (1/2)
  refine closure_mono ?_ (segment_subset_closure_openSegment
    (left_mem_segment ℝ (mix a b A B x y c d) w))
  rintro _ ⟨s,t,hs,ht,hst,rfl⟩
  have eq : s • mix a b A B x y c d + t • w =
      mix a b A B (s*x+t) (s*y+t) (s*c+t/2) (s*d+t/2) := by
    simp only [mix, w, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.mk.injEq]
    constructor
    · ring
    constructor <;> ring
  rw [eq]
  exact mix_mem (by positivity) (by positivity) (by positivity) (by positivity)
    (by linear_combination s * hcd + hst)

private theorem join_closure (hab : a ≤ b) :
    closure (convexJoin ℝ (ray a A) (ray b B)) = slab a b A B := by
  apply Set.Subset.antisymm
  · apply closure_minimal
    · intro v hv
      obtain ⟨_, ⟨x,hx,rfl⟩, _, ⟨y,hy,rfl⟩, c,d,hc,hd,hcd,rfl⟩ := mem_convexJoin.mp hv
      have hz : c*A+d*B ∈ segment ℝ A B := ⟨c,d,hc,hd,hcd,rfl⟩
      rw [segment_eq_Icc'] at hz
      simp only [slab, mem_ofPred_eq, lift, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul]
      refine ⟨by positivity, ?_, ?_, hz⟩
      · linear_combination mul_nonneg (mul_nonneg hd hy.le) (sub_nonneg.mpr hab)
      · linear_combination mul_nonneg (mul_nonneg hc hx.le) (sub_nonneg.mpr hab)
    · change IsClosed ({v : Point | 0 ≤ v.1} ∩ ({v | a*v.1 ≤ v.2.1} ∩ (
        {v | v.2.1 ≤ b*v.1} ∩ ({v | min A B ≤ v.2.2} ∩ {v | v.2.2 ≤ max A B}))))
      repeat' first | apply IsClosed.inter | apply isClosed_le | fun_prop
  · rintro ⟨t,y,z⟩ ⟨ht,lo,hi,hz⟩
    have hv : z ∈ segment ℝ A B := by rw [segment_eq_Icc']; exact hz
    obtain ⟨c,d,hc,hd,hcd,hv⟩ := hv
    change c*A+d*B = z at hv
    have hp : y ∈ Icc (a*t) (b*t) := ⟨lo,hi⟩
    obtain ⟨r,s,hr,hs,hrs,e⟩ := (Convex.mem_Icc (mul_le_mul_of_nonneg_right hab ht)).mp hp
    have eq : mix a b A B (r*t) (s*t) c d = (t,y,z) := by
      refine Prod.ext ?_ (Prod.ext ?_ hv)
      · change r*t+s*t=t
        rw [← add_mul, hrs, one_mul]
      · change a*(r*t)+b*(s*t)=y
        linear_combination e
    rw [← eq]
    exact mix_closure (mul_nonneg hr ht) (mul_nonneg hs ht) hc hd hcd

/-- The ratio interval after clipping the height of a degree-zero monomial. -/
def ratios (p q l u k : ℝ) := Icc p q ∩ {r : ℝ | r^k ∈ Icc l u}

variable {p q l u k : ℝ}

/-- If any slope survives, the retained slopes form a closed positive interval.
The intersection formulas apply to coincident endpoints too. -/
theorem ratios_interval (hp : 0 < p) (hl : 0 < l) (hu : 0 < u)
    (ne : (ratios p q l u k).Nonempty) :
    ∃ a b, 0 < a ∧ a ≤ b ∧ ratios p q l u k = Icc a b := by
  suffices ∃ a b, ratios p q l u k = Icc a b by
    obtain ⟨a,b,e⟩ := this
    have hab : a ≤ b := nonempty_Icc.mp (e ▸ ne)
    have ha : a ∈ ratios p q l u k := e.symm ▸ left_mem_Icc.mpr hab
    exact ⟨a,b,hp.trans_le ha.1.1,hab,e⟩
  rcases lt_trichotomy k 0 with hk | hk | hk
  · refine ⟨p ⊔ u^k⁻¹, q ⊓ l^k⁻¹, ?_⟩
    rw [← Icc_inter_Icc]
    ext r
    by_cases h : r ∈ Icc p q
    · have hr := hp.trans_le h.1
      simp only [ratios, mem_inter_iff, h, true_and, mem_ofPred_eq, mem_Icc,
        Real.rpow_inv_le_iff_of_neg hu hr hk, Real.le_rpow_inv_iff_of_neg hr hl hk, and_comm]
    · simp [ratios, h]
  · subst k
    obtain ⟨r, _, h⟩ := ne
    have one : (1 : ℝ) ∈ Icc l u := by simpa using (show r^(0:ℝ) ∈ Icc l u from h)
    exact ⟨p,q, by simp [ratios, one]⟩
  · refine ⟨p ⊔ l^k⁻¹, q ⊓ u^k⁻¹, ?_⟩
    rw [← Icc_inter_Icc]
    ext r
    by_cases h : r ∈ Icc p q
    · have hr := hp.trans_le h.1
      simp only [ratios, mem_inter_iff, h, true_and, mem_ofPred_eq, mem_Icc,
        Real.rpow_inv_le_iff_of_pos hl.le hr.le hk, Real.le_rpow_inv_iff_of_pos hr.le hu.le hk]
    · simp [ratios, h]

private theorem zero_iff (hp : 0 < p) (t y z : ℝ) :
    (t,y,z) ∈ graph p q l u (-k) k ↔
    0 < t ∧ y/t ∈ ratios p q l u k ∧ z = (y/t)^k := by
  have id (ht : 0 < t) (hr : y/t ∈ Icc p q) : t ^ (-k) * y ^ k = (y/t)^k := by
    have hy := (div_pos_iff_of_pos_right ht).mp (hp.trans_le hr.1)
    rw [Real.div_rpow hy.le ht.le, Real.rpow_neg ht.le, div_eq_mul_inv, mul_comm]
  constructor
  · rintro ⟨ht,hr,hz,he⟩
    have eq : z = (y/t)^k := he.trans (id ht hr)
    exact ⟨ht, ⟨hr, show (y/t)^k ∈ Icc l u from eq ▸ (show z ∈ Icc l u from hz)⟩, eq⟩
  · rintro ⟨ht,⟨hr,hz⟩, rfl⟩
    exact ⟨ht,hr,hz,(id ht hr).symm⟩

theorem degree_zero_empty (hp : 0 < p) (h : ratios p q l u k = ∅) :
    convexHull ℝ (graph p q l u (-k) k) = ∅ := by
  have e : graph p q l u (-k) k = ∅ := by
    ext ⟨t,y,z⟩
    simp [zero_iff hp, h]
  simp [e]

private theorem inside {r : ℝ} (ha : 0 < a) (hr : r ∈ Ioo a b) :
    r ^ k ∈ openSegment ℝ (a^k) (b^k) := by
  rcases lt_trichotomy k 0 with hk | hk | hk
  · have lo := Real.rpow_lt_rpow_of_neg (ha.trans hr.1) hr.2 hk
    have hi := Real.rpow_lt_rpow_of_neg ha hr.1 hk
    rw [openSegment_symm]
    exact Ioo_subset_openSegment ⟨lo,hi⟩
  · simp [hk]
  · exact Ioo_subset_openSegment
      ⟨Real.rpow_lt_rpow ha.le hr.1 hk, Real.rpow_lt_rpow (ha.trans hr.1).le hr.2 hk⟩

/-- The fiber over each interior slope is the open segment between the two
endpoint heights. Each boundary slope permits only its own height. In the
closure both intervals are closed and independent, even at the origin. -/
theorem degree_zero (hp : 0 < p) (hab : a ≤ b) (e : ratios p q l u k = Icc a b) :
    convexHull ℝ (graph p q l u (-k) k) = ordinary a b (a^k) (b^k) ∧
    closure (convexHull ℝ (graph p q l u (-k) k)) = slab a b (a^k) (b^k) := by
  have ha : a ∈ ratios p q l u k := e.symm ▸ left_mem_Icc.mpr hab
  have hb : b ∈ ratios p q l u k := e.symm ▸ right_mem_Icc.mpr hab
  have ray_sub {r : ℝ} (hr : r ∈ ratios p q l u k) :
      ray r (r^k) ⊆ graph p q l u (-k) k := by
    rintro _ ⟨t,ht,rfl⟩
    apply (zero_iff hp _ _ _).mpr
    rw [mul_div_cancel_right₀ _ ht.ne']
    exact ⟨ht, hr, rfl⟩
  have expr := join_eq (A := a^k) (B := b^k) hab (by intro h; rw [h])
  have eq : convexHull ℝ (graph p q l u (-k) k) =
      convexJoin ℝ (ray a (a^k)) (ray b (b^k)) := by
    refine Set.Subset.antisymm (convexHull_min ?_ ((ray_convex ..).convexJoin (ray_convex ..)))
      (convexJoin_subset ((ray_sub ha).trans (subset_convexHull ..))
        ((ray_sub hb).trans (subset_convexHull ..)) (convex_convexHull ..))
    rw [expr]
    rintro ⟨t,y,z⟩ h
    obtain ⟨ht,hr,rfl⟩ := (zero_iff hp _ _ _).mp h
    rw [e] at hr
    refine ⟨ht, ?_⟩
    rcases hr.1.eq_or_lt with h1 | h1
    · exact .inl ⟨((eq_div_iff ht.ne').mp h1).symm, congrArg (fun r : ℝ => r^k) h1.symm⟩
    rcases hr.2.eq_or_lt with h2 | h2
    · exact .inr (.inl ⟨(div_eq_iff ht.ne').mp h2, congrArg (fun r : ℝ => r^k) h2⟩)
    exact .inr (.inr ⟨(lt_div_iff₀ ht).mp h1, (div_lt_iff₀ ht).mp h2,
      inside (hp.trans_le ha.1.1) ⟨h1,h2⟩⟩)
  rw [eq]
  exact ⟨expr, join_closure hab⟩

/-! ## Nonzero degree via two one-dimensional power graphs

Let β = a₁ + a₂, δ = 1/β and η = a₂/β. On the graph,
x (y/x)^η = z^δ. Introduce a common value t for both sides.
Convexifying the two power curves separately is exact here. For each
fixed height, a change of weights recovers the perspective. The second
mixture then varies the height with the angular coordinates fixed.
-/

private def curve (a b e : ℝ) : Set (ℝ × ℝ) :=
  {w | w.1 ∈ Icc a b ∧ w.2 = w.1 ^ e}

private def tube (a b e : ℝ) := convexHull ℝ (curve a b e)

private theorem tube_pos (ha : 0 < a) {e : ℝ} {w : ℝ × ℝ} (hw : w ∈ tube a b e) :
    0 < w.2 := by
  have inc : tube a b e ⊆ {v | 0 < v.2} := by
    refine convexHull_min ?_ ?_
    · rintro v ⟨hv,eq⟩
      change 0 < v.2
      rw [eq]
      exact Real.rpow_pos_of_pos (ha.trans_le hv.1) _
    · exact (convex_Ioi (0:ℝ)).linear_preimage (LinearMap.snd ℝ ℝ ℝ)
  exact inc hw

private def lifted (p q l u η δ : ℝ) : Set Point :=
  {v | 0 < v.1 ∧ ∃ t, (v.2.1/v.1, t/v.1) ∈ tube p q η ∧ (v.2.2,t) ∈ tube l u δ}

private theorem combo_pos {x y c d : ℝ} (hx : 0 < x) (hy : 0 < y)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hcd : c+d=1) : 0 < c*x+d*y := by
  rcases hc.eq_or_lt with h | h
  · rw [← h, zero_add] at hcd
    simpa [← h, hcd] using hy
  exact add_pos_of_pos_of_nonneg (mul_pos h hx) (mul_nonneg hd hy.le)

private theorem lifted_convex (p q l u η δ : ℝ) : Convex ℝ (lifted p q l u η δ) := by
  rintro ⟨x,y,z⟩ ⟨hx,t,ht,ht'⟩ ⟨X,Y,Z⟩ ⟨hX,T,hT,hT'⟩ c d hc hd hcd
  dsimp at hx ht ht' hX hT hT'
  have hs := combo_pos hx hX hc hd hcd
  refine ⟨hs, c*t+d*T, ?_, (convex_convexHull ℝ _ ) ht' hT' hc hd hcd⟩
  have step := (convex_convexHull ℝ (curve p q η)) ht hT
    (show 0 ≤ c*x/(c*x+d*X) from div_nonneg (mul_nonneg hc hx.le) hs.le)
    (show 0 ≤ d*X/(c*x+d*X) from div_nonneg (mul_nonneg hd hX.le) hs.le)
    (by rw [← add_div, div_self hs.ne'])
  have id (v w : ℝ) :
      c*x/(c*x+d*X)*(v/x) + d*X/(c*x+d*X)*(w/X) = (c*v+d*w)/(c*x+d*X) := by
    field_simp
  simp only [Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, id] at step
  exact step

private theorem root_iff {x y z α k : ℝ} (hx : 0 < x) (hr : 0 < y/x)
    (hz : 0 < z) (hne : α+k ≠ 0) :
    z = x^α * y^k ↔ z^((α+k)⁻¹) = x * (y/x)^(k/(α+k)) := by
  have hy := (div_pos_iff_of_pos_right hx).mp hr
  have eq : (x * (y/x)^(k/(α+k)))^(α+k) = x^α * y^k := by
    rw [Real.mul_rpow hx.le (Real.rpow_nonneg hr.le _), ← Real.rpow_mul hr.le,
      div_mul_cancel₀ _ hne, Real.div_rpow hy.le hx.le, Real.rpow_add hx]
    have h := Real.rpow_pos_of_pos hx k
    field_simp
  rw [← eq]
  constructor
  · intro h
    rw [h, Real.rpow_rpow_inv (mul_pos hx (Real.rpow_pos_of_pos hr _)).le hne]
  · intro h
    rw [← h, Real.rpow_inv_rpow hz.le hne]

variable {α : ℝ}

/-- Reconstruct a graph point from a slope and a height. -/
private theorem along (hp : 0 < p) (hl : 0 < l) (hne : α+k ≠ 0)
    {r z : ℝ} (hr : r ∈ Icc p q) (hz : z ∈ Icc l u) :
    lift r z (z^((α+k)⁻¹) / r^(k/(α+k))) ∈ graph p q l u α k := by
  have hr' := hp.trans_le hr.1
  have hz' := hl.trans_le hz.1
  let t := z^((α+k)⁻¹) / r^(k/(α+k))
  have ht : 0 < t := div_pos (Real.rpow_pos_of_pos hz' _) (Real.rpow_pos_of_pos hr' _)
  have ratio : r*t/t=r := mul_div_cancel_right₀ _ ht.ne'
  refine ⟨ht, ratio.symm ▸ hr, hz, ?_⟩
  change z = t^α * (r*t)^k
  rw [root_iff ht (ratio.symm ▸ hr') hz' hne, ratio]
  exact (div_mul_cancel₀ _ (Real.rpow_pos_of_pos hr' _).ne').symm

private theorem angular (hp : 0 < p) (hl : 0 < l) (hne : α+k ≠ 0)
    {z : ℝ} (hz : z ∈ Icc l u) :
    tube p q (k/(α+k)) ⊆ {v | 0 < v.2 ∧
      lift v.1 z (z^((α+k)⁻¹) / v.2) ∈ convexHull ℝ (graph p q l u α k)} := by
  refine convexHull_min ?_ ?_
  · rintro ⟨r,s⟩ ⟨hr,he⟩
    change s = r^(k/(α+k)) at he
    subst s
    exact ⟨Real.rpow_pos_of_pos (hp.trans_le hr.1) _, subset_convexHull _ _ (along hp hl hne hr hz)⟩
  · rintro ⟨x,s⟩ ⟨hs,hx⟩ ⟨y,t⟩ ⟨ht,hy⟩ c d hc hd hcd
    dsimp at hs ht hx hy
    have hu := combo_pos hs ht hc hd hcd
    refine ⟨hu, ?_⟩
    have step := (convex_convexHull ℝ (graph p q l u α k)) hx hy
      (show 0 ≤ c*s/(c*s+d*t) from div_nonneg (mul_nonneg hc hs.le) hu.le)
      (show 0 ≤ d*t/(c*s+d*t) from div_nonneg (mul_nonneg hd ht.le) hu.le)
      (by rw [← add_div, div_self hu.ne'])
    convert step using 1
    simp only [lift, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.mk.injEq]
    refine ⟨?_, ?_, ?_⟩ <;> field_simp
    · linear_combination -(z ^ (1 / (α + k))) * hcd

private theorem height_mix (hp : 0 < p) (hl : 0 < l) (hne : α+k ≠ 0)
    {r s : ℝ} (angle : (r,s) ∈ tube p q (k/(α+k))) :
    tube l u ((α+k)⁻¹) ⊆ {v | lift r v.1 (v.2/s) ∈ convexHull ℝ (graph p q l u α k)} := by
  refine convexHull_min ?_ ?_
  · rintro ⟨z,t⟩ ⟨hz,he⟩
    change t = z^((α+k)⁻¹) at he
    subst t
    exact (angular hp hl hne hz angle).2
  · rintro ⟨x,t⟩ hx ⟨y,T⟩ hy c d hc hd hcd
    have step := (convex_convexHull ℝ (graph p q l u α k)) hx hy hc hd hcd
    change lift r (c*x+d*y) ((c*t+d*T)/s) ∈ convexHull ℝ (graph p q l u α k)
    change c • lift r x (t/s) + d • lift r y (T/s) ∈ convexHull ℝ (graph p q l u α k) at step
    convert step using 1
    simp only [lift, Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.mk.injEq]
    exact ⟨by ring, by ring, trivial⟩

private theorem nonzero_lift (hp : 0 < p) (hl : 0 < l) (hne : α+k ≠ 0) :
    convexHull ℝ (graph p q l u α k) = lifted p q l u (k/(α+k)) ((α+k)⁻¹) := by
  refine Set.Subset.antisymm (convexHull_min ?_ (lifted_convex ..)) ?_
  · rintro ⟨x,y,z⟩ ⟨hx,hr,hz,he⟩
    have eq := (root_iff (x := x) (y := y) (z := z) hx (hp.trans_le hr.1)
      (hl.trans_le hz.1) hne).mp he
    exact ⟨hx, z^((α+k)⁻¹), subset_convexHull ℝ _ ⟨hr, (div_eq_iff hx.ne').mpr
      (eq.trans (mul_comm ..))⟩, subset_convexHull ℝ _ ⟨hz, rfl⟩⟩
  · rintro ⟨x,y,z⟩ ⟨hx,t,hr,hz⟩
    dsimp at hx hr hz
    have ht : 0 < t := tube_pos hl hz
    have result := height_mix hp hl hne hr hz
    change lift (y/x) z (t/(t/x)) ∈ convexHull ℝ (graph p q l u α k) at result
    rw [div_div_cancel₀ ht.ne'] at result
    simpa only [lift, div_mul_cancel₀ _ hx.ne'] using result

/-! ## Eliminating the two scalar hulls -/

/-- The secant of a real power on a positive interval. For a singleton
interval it reduces to a constant. -/
def secant (a b e x : ℝ) : ℝ := a^e + (b^e - a^e)/(b-a) * (x-a)

private theorem secant_mix {c d : ℝ} (hcd : c+d = 1) (a b e x y : ℝ) :
    secant a b e (c*x+d*y) = c*secant a b e x + d*secant a b e y := by
  unfold secant
  linear_combination (a * ((b^e - a^e)/(b-a)) - a^e) * hcd

private theorem secant_endpoints {c d : ℝ} (hcd : c+d=1) (a b e : ℝ) :
    secant a b e (c*a+d*b) = c*a^e + d*b^e := by
  have left : secant a b e a = a^e := by simp [secant]
  have right : secant a b e b = b^e := by
    by_cases eq : b=a
    · subst b; exact left
    unfold secant
    rw [div_mul_cancel₀ _ (sub_ne_zero.mpr eq)]
    ring
  rw [secant_mix hcd, left, right]

private theorem convex_negative (ha : 0 < a) {e : ℝ} (he' : e < 0) :
    ConvexOn ℝ (Icc a b) (fun r : ℝ => r^e) := by
  refine ⟨convex_Icc .., ?_⟩
  intro x hx y hy c d hc hd hcd
  have hxp := ha.trans_le hx.1
  have hyp := ha.trans_le hy.1
  have hxy := combo_pos hxp hyp hc hd hcd
  simp only [smul_eq_mul, Real.rpow_def_of_pos hxy, Real.rpow_def_of_pos hxp,
    Real.rpow_def_of_pos hyp]
  calc
    _ ≤ Real.exp ((c * Real.log x + d * Real.log y) * e) :=
      Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_right
        (strictConcaveOn_log_Ioi.concaveOn.2 hxp hyp hc hd hcd) he'.le)
    _ = Real.exp (c*(Real.log x*e)+d*(Real.log y*e)) := by congr 1; ring
    _ ≤ _ := convexOn_exp.2 (Set.mem_univ _) (Set.mem_univ _) hc hd hcd

private theorem curvature (ha : 0 < a) (b e : ℝ) :
    ConvexOn ℝ (Icc a b) (fun r : ℝ => r^e) ∨
    ConcaveOn ℝ (Icc a b) (fun r : ℝ => r^e) := by
  have inc : Icc a b ⊆ Ici 0 := fun _ h => (ha.trans_le h.1).le
  rcases le_or_gt 1 e with he | he
  · exact .inl ((convexOn_rpow he).subset inc (convex_Icc ..))
  rcases le_or_gt 0 e with he' | he'
  · exact .inr ((Real.concaveOn_rpow he' he.le).subset inc (convex_Icc ..))
  left
  exact convex_negative ha he'

private theorem sandwich {f g : ℝ → ℝ} {e : ℝ}
    (hf : ConvexOn ℝ (Icc a b) f) (hg : ConcaveOn ℝ (Icc a b) g)
    (h : ∀ r ∈ Icc a b, f r ≤ r^e ∧ r^e ≤ g r) :
    tube a b e ⊆ {w | w.1 ∈ Icc a b ∧ f w.1 ≤ w.2 ∧ w.2 ≤ g w.1} := by
  refine convexHull_min ?_ ?_
  · rintro w ⟨hw,he⟩
    exact ⟨hw, he.symm ▸ h _ hw⟩
  · rintro x ⟨hx,hx₁,hx₂⟩ y ⟨hy,hy₁,hy₂⟩ c d hc hd hcd
    exact ⟨hf.1 hx hy hc hd hcd,
      (hf.2 hx hy hc hd hcd).trans (add_le_add (mul_le_mul_of_nonneg_left hx₁ hc)
        (mul_le_mul_of_nonneg_left hy₁ hd)),
      (add_le_add (mul_le_mul_of_nonneg_left hx₂ hc)
        (mul_le_mul_of_nonneg_left hy₂ hd)).trans (hg.2 hx hy hc hd hcd)⟩

private theorem tube_eq (ha : 0 < a) (hab : a ≤ b) (e : ℝ) :
    tube a b e = {w | w.1 ∈ Icc a b ∧ w.2 ∈ uIcc (w.1^e) (secant a b e w.1)} := by
  have ha' := left_mem_Icc.mpr hab
  have hb' := right_mem_Icc.mpr hab
  apply Set.Subset.antisymm
  · intro w hw
    rcases curvature ha b e with hf | hf
    · have hg : ConcaveOn ℝ (Icc a b) (secant a b e) :=
        ⟨convex_Icc .., fun x _ y _ _ _ _ _ hcd => (secant_mix hcd a b e x y).ge⟩
      have h := sandwich hf hg (e := e) (by
        intro r hr
        obtain ⟨c,d,hc,hd,hcd,rfl⟩ := (Convex.mem_Icc hab).mp hr
        rw [secant_endpoints hcd]
        exact ⟨le_rfl,hf.2 ha' hb' hc hd hcd⟩) hw
      exact ⟨h.1, mem_uIcc.mpr (.inl h.2)⟩
    · have hg : ConvexOn ℝ (Icc a b) (secant a b e) :=
        ⟨convex_Icc .., fun x _ y _ _ _ _ _ hcd => (secant_mix hcd a b e x y).le⟩
      have h := sandwich hg hf (e := e) (by
        intro r hr
        obtain ⟨c,d,hc,hd,hcd,rfl⟩ := (Convex.mem_Icc hab).mp hr
        rw [secant_endpoints hcd]
        exact ⟨hf.2 ha' hb' hc hd hcd,le_rfl⟩) hw
      exact ⟨h.1, mem_uIcc.mpr (.inr h.2)⟩
  · rintro ⟨r,z⟩ ⟨hr,hz⟩
    dsimp at hr hz
    have vertex (x : ℝ) (hx : x ∈ Icc a b) : (x,x^e) ∈ tube a b e :=
      subset_convexHull ℝ _ ⟨hx, rfl⟩
    have cv := convex_convexHull ℝ (curve a b e)
    have edge : (r,secant a b e r) ∈ tube a b e := by
      obtain ⟨c,d,hc,hd,hcd,rfl⟩ := (Convex.mem_Icc hab).mp hr
      rw [secant_endpoints hcd]
      exact cv (vertex a ha') (vertex b hb') hc hd hcd
    rw [← segment_eq_uIcc] at hz
    obtain ⟨c,d,hc,hd,hcd,rfl⟩ := hz
    convert cv (vertex r hr) edge hc hd hcd using 1
    · rfl
    simp only [Prod.smul_mk, Prod.mk_add_mk, smul_eq_mul, Prod.mk.injEq, and_true]
    linear_combination -r*hcd

/-- The two closed intervals with the given endpoints have a common point. -/
def overlap (A B C D : ℝ) : Prop :=
  max (min A B) (min C D) ≤ min (max A B) (max C D)

private theorem overlap_iff {x C D : ℝ} (hx : 0 < x) :
    overlap (A*x) (B*x) C D ↔ ∃ t, t/x ∈ uIcc A B ∧ t ∈ uIcc C D := by
  have eq (t : ℝ) : t/x ∈ uIcc A B ↔ t ∈ uIcc (A*x) (B*x) := by
    simp only [mem_uIcc, le_div_iff₀ hx, div_le_iff₀ hx]
  simp_rw [eq]
  change _ ↔ (uIcc (A*x) (B*x) ∩ uIcc C D).Nonempty
  rw [uIcc, uIcc, Icc_inter_Icc, nonempty_Icc]
  rfl

/-- A single graph-hull formula for all nonzero degrees. The first pair
of endpoints are the degree-one function g and its boundary chord s.
The second pair are the inverse power and the inverse of the secant B.
This formulation also works when either interval is a singleton. -/
theorem nonzero (hp : 0 < p) (hpq : p ≤ q) (hl : 0 < l) (hlu : l ≤ u)
    (hne : α+k ≠ 0) :
    convexHull ℝ (graph p q l u α k) =
      {v | 0 < v.1 ∧ v.2.1/v.1 ∈ Icc p q ∧ v.2.2 ∈ Icc l u ∧
        overlap ((v.2.1/v.1)^(k/(α+k)) * v.1) (secant p q (k/(α+k)) (v.2.1/v.1) * v.1)
          (v.2.2^((α+k)⁻¹)) (secant l u ((α+k)⁻¹) v.2.2)} := by
  rw [nonzero_lift hp hl hne]
  unfold lifted
  rw [tube_eq hp hpq, tube_eq hl hlu]
  apply Set.Subset.antisymm
  · rintro v ⟨hx,t,⟨hr,ht⟩,hz,ht'⟩
    exact ⟨hx,hr,hz,(overlap_iff hx).mpr ⟨t,ht,ht'⟩⟩
  · rintro v ⟨hx,hr,hz,h⟩
    obtain ⟨t,ht,ht'⟩ := (overlap_iff hx).mp h
    exact ⟨hx,t,⟨hr,ht⟩,hz,ht'⟩

/-- The graph is a continuous image of the rectangle of slopes and heights. -/
theorem graph_compact (hp : 0 < p) (hl : 0 < l) (hne : α+k ≠ 0) :
    IsCompact (graph p q l u α k) := by
  let F := fun w : ℝ × ℝ => lift w.1 w.2 (w.2^((α+k)⁻¹) / w.1^(k/(α+k)))
  have eq : graph p q l u α k = F '' (Icc p q ×ˢ Icc l u) := by
    apply Set.Subset.antisymm
    · rintro ⟨x,y,z⟩ ⟨hx,hr,hz,h⟩
      dsimp at hx hr hz h
      have hr' := hp.trans_le hr.1
      have he := (root_iff hx hr' (hl.trans_le hz.1) hne).mp h
      refine ⟨(y/x,z), ⟨hr,hz⟩, ?_⟩
      dsimp [F,lift]
      rw [he, mul_div_cancel_right₀ _ (Real.rpow_pos_of_pos hr' _).ne', div_mul_cancel₀ _ hx.ne']
    · rintro _ ⟨w,⟨hr,hz⟩,rfl⟩
      exact along hp hl hne hr hz
  rw [eq]
  apply (isCompact_Icc.prod isCompact_Icc).image_of_continuousOn
  intro w hw
  have h₁ := hp.trans_le hw.1.1
  have h₂ := hl.trans_le hw.2.1
  apply ContinuousAt.continuousWithinAt
  unfold F lift
  fun_prop (disch := first | positivity | exact Or.inl h₁.ne' | exact Or.inl h₂.ne')

private def inputs : Point →ₗ[ℝ] ℝ × ℝ :=
  { toFun := fun v => (v.1,v.2.1)
    map_add' := fun _ _ => rfl
    map_smul' := fun _ _ => rfl }

/-- Projecting out the height gives the restricted domain D. -/
def domain (p q l u α k : ℝ) : Set (ℝ × ℝ) :=
  {v | 0 < v.1 ∧ v.2/v.1 ∈ Icc p q ∧ v.1^α * v.2^k ∈ Icc l u}

private theorem inputs_image :
    inputs '' graph p q l u α k = domain p q l u α k := by
  apply Set.Subset.antisymm
  · rintro _ ⟨v,⟨hx,hr,hz,he⟩,rfl⟩
    exact ⟨hx,hr,he ▸ hz⟩
  · rintro v ⟨hx,hr,hz⟩
    exact ⟨(v.1,v.2,v.1^α*v.2^k),⟨hx,hr,hz,rfl⟩,rfl⟩

theorem domain_compact (hp : 0 < p) (hl : 0 < l) (hne : α+k ≠ 0) :
    IsCompact (domain p q l u α k) := by
  rw [← inputs_image]
  exact (graph_compact hp hl hne).image
    (show Continuous inputs from continuous_fst.prodMk continuous_snd.fst)

private theorem tube_range (hl : 0 < l) (hlu : l ≤ u) {e t : ℝ} :
    (∃ z, (z,t) ∈ tube l u e) ↔ t ∈ uIcc (l^e) (u^e) := by
  constructor
  · rintro ⟨z,hz⟩
    have inc : tube l u e ⊆ {v | v.2 ∈ uIcc (l^e) (u^e)} := by
      refine convexHull_min ?_ ((convex_uIcc ..).linear_preimage (LinearMap.snd ℝ ℝ ℝ))
      rintro v ⟨hv,he⟩
      rw [mem_ofPred_eq, he, mem_uIcc]
      rcases le_total 0 e with he | he
      · exact .inl ⟨Real.rpow_le_rpow hl.le hv.1 he,
          Real.rpow_le_rpow (hl.trans_le hv.1).le hv.2 he⟩
      · exact .inr ⟨Real.rpow_le_rpow_of_nonpos (hl.trans_le hv.1) hv.2 he,
          Real.rpow_le_rpow_of_nonpos hl hv.1 he⟩
    exact inc hz
  · rw [← segment_eq_uIcc]
    rintro ⟨c,d,hc,hd,hcd,rfl⟩
    have vertex (x : ℝ) (hx : x ∈ Icc l u) : (x,x^e) ∈ tube l u e :=
      subset_convexHull ℝ _ ⟨hx, rfl⟩
    exact ⟨c*l+d*u, (convex_convexHull ℝ (curve l u e))
      (vertex l (left_mem_Icc.mpr hlu)) (vertex u (right_mem_Icc.mpr hlu)) hc hd hcd⟩

/-- The same overlap criterion gives the input hull when the height is
free to vary over the full interval. -/
theorem domain_hull (hp : 0 < p) (hpq : p ≤ q) (hl : 0 < l) (hlu : l ≤ u)
    (hne : α+k ≠ 0) :
    convexHull ℝ (domain p q l u α k) =
      {v | 0 < v.1 ∧ v.2/v.1 ∈ Icc p q ∧
        overlap ((v.2/v.1)^(k/(α+k)) * v.1) (secant p q (k/(α+k)) (v.2/v.1) * v.1)
          (l^((α+k)⁻¹)) (u^((α+k)⁻¹))} := by
  rw [← inputs_image, ← inputs.image_convexHull, nonzero_lift hp hl hne]
  unfold lifted
  rw [tube_eq hp hpq]
  apply Set.Subset.antisymm
  · rintro _ ⟨v,⟨hx,t,⟨hr,ht⟩,hz⟩,rfl⟩
    exact ⟨hx,hr,(overlap_iff hx).mpr ⟨t,ht,(tube_range hl hlu).mp ⟨v.2.2,hz⟩⟩⟩
  · rintro v ⟨hx,hr,h⟩
    obtain ⟨t,ht,ht'⟩ := (overlap_iff hx).mp h
    obtain ⟨z,hz⟩ := (tube_range hl hlu).mpr ht'
    exact ⟨(v.1,v.2,z),⟨hx,t,⟨hr,ht⟩,hz⟩,rfl⟩

/-! ## The envelope heights in the original coordinates -/

/-- The scalar secant B for the power β, parameterized by its two
output values l and u. Its slope is negative for negative degree. -/
def chord (l u β t : ℝ) :=
  l + (u-l)/(u^β⁻¹-l^β⁻¹) * (t-l^β⁻¹)

/-- Evaluate the lower and upper envelopes given g and s, then clip them
to the prescribed height interval. Sorting g and s replaces the separate
sign cases for the two monomial exponents. -/
def heights (l u β g s : ℝ) : Set ℝ :=
  if β < 0 then Icc (max l ((max g s)^β)) (min u (chord l u β (min g s)))
  else if β < 1 then Icc (max l (chord l u β (min g s))) (min u ((max g s)^β))
  else Icc (max l ((min g s)^β)) (min u (chord l u β (max g s)))

private theorem chord_inverse {β : ℝ} (hlu : l < u) (hne : u^β⁻¹ ≠ l^β⁻¹) (z : ℝ) :
    chord l u β (secant l u β⁻¹ z) = z := by
  have h₁ := sub_ne_zero.mpr hne
  have h₂ := sub_ne_zero.mpr hlu.ne'
  unfold chord secant
  rw [add_sub_cancel_left, ← mul_assoc, div_mul_div_comm, mul_comm (u-l),
    div_self (mul_ne_zero h₁ h₂), one_mul, add_sub_cancel]

private theorem overlap_cross {C D : ℝ} :
    overlap A B C D ↔ min A B ≤ max C D ∧ min C D ≤ max A B := by
  simp only [overlap, max_le_iff, le_min_iff, min_le_max, true_and, and_true]
  exact and_comm

private theorem clip_iff {r s z : ℝ} :
    z ∈ Icc (max l r) (min u s) ↔ z ∈ Icc l u ∧ r ≤ z ∧ z ≤ s := by
  simp only [mem_Icc, max_le_iff, le_min_iff, and_assoc, and_left_comm]

private theorem height_iff {β g s z : ℝ} (hl : 0 < l) (hlu : l < u)
    (hβ : β ≠ 0) (hg : 0 < g) (hs : 0 < s) :
    (z ∈ Icc l u ∧ overlap g s (z^β⁻¹) (secant l u β⁻¹ z)) ↔
    z ∈ heights l u β g s := by
  have hm := lt_min hg hs
  have hM := hg.trans_le (le_max_left g s)
  have pl := left_mem_Icc.mpr hlu.le
  have pu := right_mem_Icc.mpr hlu.le
  unfold heights
  split_ifs with hn hsml <;> rw [clip_iff, overlap_cross] <;> apply and_congr_right <;> intro hz
  · have h := Real.rpow_lt_rpow_of_neg hl hlu (inv_lt_zero.mpr hn)
    have anti : StrictAnti (chord l u β) := by
      intro x y hxy
      exact add_lt_add_right (mul_lt_mul_of_neg_left (sub_lt_sub_right hxy _)
        (div_neg_of_pos_of_neg (sub_pos.mpr hlu) (sub_neg.mpr h))) _
    have hz' : z^β⁻¹ ≤ secant l u β⁻¹ z := by
      obtain ⟨c,d,hc,hd,hcd,rfl⟩ := (Convex.mem_Icc hlu.le).mp hz
      rw [secant_endpoints hcd]
      exact (convex_negative hl (inv_lt_zero.mpr hn)).2 pl pu hc hd hcd
    rw [max_eq_right hz', min_eq_left hz',
      ← anti.le_iff_ge (a := secant l u β⁻¹ z) (b := min g s),
      chord_inverse hlu h.ne, Real.rpow_inv_le_iff_of_neg (hl.trans_le hz.1) hM hn, and_comm]
  · have hp := lt_of_le_of_ne (le_of_not_gt hn) hβ.symm
    have h := Real.rpow_lt_rpow hl.le hlu (inv_pos.mpr hp)
    have mono : StrictMono (chord l u β) := by
      intro x y hxy
      exact add_lt_add_right (mul_lt_mul_of_pos_left (sub_lt_sub_right hxy _)
        (div_pos (sub_pos.mpr hlu) (sub_pos.mpr h))) _
    have hz' : z^β⁻¹ ≤ secant l u β⁻¹ z := by
      obtain ⟨c,d,hc,hd,hcd,rfl⟩ := (Convex.mem_Icc hlu.le).mp hz
      rw [secant_endpoints hcd]
      exact (convexOn_rpow ((one_lt_inv₀ hp).mpr hsml).le).2 hl.le (hl.trans hlu).le hc hd hcd
    rw [max_eq_right hz', min_eq_left hz',
      ← mono.le_iff_le (a := min g s) (b := secant l u β⁻¹ z),
      chord_inverse hlu h.ne', Real.rpow_inv_le_iff_of_pos (hl.trans_le hz.1).le hM.le hp]
  · have hp : 0 < β := lt_of_le_of_ne (le_of_not_gt hn) hβ.symm
    have h := Real.rpow_lt_rpow hl.le hlu (inv_pos.mpr hp)
    have mono : StrictMono (chord l u β) := by
      intro x y hxy
      exact add_lt_add_right (mul_lt_mul_of_pos_left (sub_lt_sub_right hxy _)
        (div_pos (sub_pos.mpr hlu) (sub_pos.mpr h))) _
    have hz' : secant l u β⁻¹ z ≤ z^β⁻¹ := by
      obtain ⟨c,d,hc,hd,hcd,rfl⟩ := (Convex.mem_Icc hlu.le).mp hz
      rw [secant_endpoints hcd]
      exact (Real.concaveOn_rpow (inv_pos.mpr hp).le (inv_le_one_of_one_le₀
        (le_of_not_gt hsml))).2 hl.le (hl.trans hlu).le hc hd hcd
    rw [max_eq_left hz', min_eq_right hz',
      ← mono.le_iff_le (a := secant l u β⁻¹ z) (b := max g s),
      chord_inverse hlu h.ne', Real.le_rpow_inv_iff_of_pos hm.le (hl.trans_le hz.1).le hp]

/-- Exact interval of heights in the graph hull. For a strict pair of
height bounds, this gives both envelopes directly, for every nonzero
total degree and every admissible ratio. The interval is empty outside
the convex hull of the restricted domain. -/
theorem envelopes (hp : 0 < p) (hpq : p ≤ q) (hl : 0 < l) (hlu : l < u)
    (hne : α+k ≠ 0) :
    convexHull ℝ (graph p q l u α k) =
      {v | 0 < v.1 ∧ v.2.1/v.1 ∈ Icc p q ∧
        v.2.2 ∈ heights l u (α+k) ((v.2.1/v.1)^(k/(α+k)) * v.1)
          (secant p q (k/(α+k)) (v.2.1/v.1) * v.1)} := by
  rw [nonzero hp hpq hl hlu.le hne]
  ext v
  simp only [mem_ofPred_eq]
  refine and_congr_right fun hx => and_congr_right fun hr => ?_
  have h : (v.2.1/v.1,secant p q (k/(α+k)) (v.2.1/v.1)) ∈ tube p q (k/(α+k)) := by
    rw [tube_eq hp hpq]
    exact ⟨hr,right_mem_uIcc⟩
  exact height_iff hl hlu hne (mul_pos (Real.rpow_pos_of_pos (hp.trans_le hr.1) _) hx)
    (mul_pos (tube_pos hp h) hx)

end Minlp.WedgeEnvelopes
