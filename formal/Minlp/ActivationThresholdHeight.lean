module

public import Minlp.ActivationChartsSigned
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Separation of quadratic thresholds

For roots x and y of two integer quadratics, eliminate y after the
substitution x = y + u. The resulting nonzero quartic in u has integer
coefficients. A bound on its four nonconstant coefficients suffices
even when the original polynomials have common or repeated roots.
-/

noncomputable section
namespace Minlp.ActivationCovers.Block

/-- A linear equation can be multiplied by x without increasing its height. -/
def Height (H : ℤ) (x : ℝ) :=
  ∃ a b c : ℤ, a ≠ 0 ∧ |a| ≤ H ∧ |b| ≤ H ∧ |c| ≤ H ∧
    (a : ℝ)*x^2 + b*x + c = 0

theorem clear (a b c : ℚ) :
    ∃ (A B C : ℤ) (d : ℝ), 0 < d ∧
    ∀ x : ℝ, (A : ℝ)*x^2 + B*x + C = d * ((a : ℝ)*x^2 + b*x + c) := by
  have ha : (0 : ℝ) < a.den := by exact_mod_cast a.den_pos
  have hb : (0 : ℝ) < b.den := by exact_mod_cast b.den_pos
  have hc : (0 : ℝ) < c.den := by exact_mod_cast c.den_pos
  refine ⟨a.num*b.den*c.den, b.num*a.den*c.den, c.num*a.den*b.den,
    (a.den : ℝ)*b.den*c.den,by positivity,fun x => ?_⟩
  rw [Rat.cast_def a, Rat.cast_def b, Rat.cast_def c]
  push_cast
  field_simp

/-- Even if the constant coefficient vanishes, cancellation of the
lowest nonzero power gives the same lower bound on nonzero roots. -/
private theorem cancel_tail {z : ℤ} {u t : ℝ} (hu : u ≠ 0)
    (small : |u| * |t| < 1) (e : (z : ℝ) + u*t = 0) : t = 0 := by
  have hz : z = 0 := by
    by_contra ne
    have b : (1 : ℝ) ≤ |(z : ℝ)| := by exact_mod_cast Int.one_le_abs ne
    rw [← abs_mul, eq_neg_of_add_eq_zero_right e, abs_neg] at small
    exact small.not_ge b
  simp only [hz,Int.cast_zero,zero_add] at e
  exact (mul_eq_zero.mp e).resolve_left hu

private theorem quartic {z₀ z₁ z₂ z₃ z₄ B : ℤ} (b : 1 ≤ B) (ne : z₄ ≠ 0)
    (b₁ : |z₁| ≤ B) (b₂ : |z₂| ≤ B) (b₃ : |z₃| ≤ B) (b₄ : |z₄| ≤ B)
    {u : ℝ} (hu : u ≠ 0)
    (root : (z₀ : ℝ) + u*(z₁ + u*(z₂ + u*(z₃ + u*z₄))) = 0) :
    1 / (4*(B : ℝ)) ≤ |u| := by
  have pos : (1 : ℝ) ≤ B := by exact_mod_cast b
  by_contra! lt
  rw [lt_div_iff₀ (by linarith : (0:ℝ) < 4*B)] at lt
  have unit : |u| ≤ 1 := by nlinarith [abs_nonneg u]
  have step {z : ℤ} {t : ℝ} (h : |z| ≤ B) :
      |(z : ℝ) + u*t| ≤ B + |t| := by
    apply (abs_add_le _ _).trans
    rw [abs_mul]
    exact add_le_add (by exact_mod_cast h) (mul_le_of_le_one_left (abs_nonneg _) unit)
  have r₄ : |(z₄ : ℝ)| ≤ B := by exact_mod_cast b₄
  have r₃ := step (t := z₄) b₃
  have r₂ := step (t := z₃ + u*z₄) b₂
  have r₁ := step (t := z₂ + u*(z₃ + u*z₄)) b₁
  have small {t : ℝ} (h : |t| ≤ 4*B) : |u| * |t| < 1 :=
    (mul_le_mul_of_nonneg_left h (abs_nonneg _)).trans_lt lt
  have e₁ := cancel_tail hu (small (by linarith : |(z₁:ℝ) + u*(z₂ + u*(z₃ + u*z₄))| ≤ 4*B)) root
  have e₂ := cancel_tail hu (small (by linarith : |(z₂:ℝ) + u*(z₃ + u*z₄)| ≤ 4*B)) e₁
  have e₃ := cancel_tail hu (small (by linarith : |(z₃:ℝ) + u*z₄| ≤ 4*B)) e₂
  have e₄ := cancel_tail hu (small (by linarith : |(z₄:ℝ)| ≤ 4*B)) e₃
  exact ne (by exact_mod_cast e₄)

private theorem prod_abs {a b A B : ℤ} (ha : |a| ≤ A) (hb : |b| ≤ B) :
    |a*b| ≤ A*B := by
  rw [abs_mul]
  exact mul_le_mul ha hb (abs_nonneg b) ((abs_nonneg a).trans ha)

private theorem sub_abs {a b A B : ℤ} (ha : |a| ≤ A) (hb : |b| ≤ B) :
    |a-b| ≤ A+B := (abs_sub _ _).trans (add_le_add ha hb)

private theorem sum_abs {a b A B : ℤ} (ha : |a| ≤ A) (hb : |b| ≤ B) :
    |a+b| ≤ A+B := (abs_add_le _ _).trans (add_le_add ha hb)

/-- The coefficients here come from the resultant
(AF − CD)² − (AE − BD)(BF − CE) after shifting the first quadratic. -/
theorem Height.distance {x y : ℝ} {H : ℤ} (h : 1 ≤ H)
    (left : Height H x) (right : Height H y) (diff : x ≠ y) :
    1 / (64*(H:ℝ)^4) ≤ |x-y| := by
  obtain ⟨a,b,c,na,ha,hb,hc,eq₁⟩ := left
  obtain ⟨d,e,f,nd,hd,he,hf,eq₂⟩ := right
  let v₀ := a*f-c*d
  let v₁ := -(b*d)
  let v₂ := -(a*d)
  let w₀ := a*e-b*d
  let w₁ := -(2*a*d)
  let z₀ := b*f-c*e
  let z₁ := 2*a*f-b*e
  let z₂ := -(a*e)
  let u := x-y
  let v : ℝ := v₀ + u*(v₁ + u*v₂)
  let w : ℝ := w₀ + u*w₁
  let z : ℝ := z₀ + u*(z₁ + u*z₂)
  have ve : v = -w*y := by
    dsimp only [v,w,v₀,v₁,v₂,w₀,w₁,u]
    push_cast
    linear_combination a*eq₂ - d*eq₁
  have ze : z = w*y^2 := by
    dsimp only [z,w,z₀,z₁,z₂,w₀,w₁,u]
    push_cast
    linear_combination (2*a*(x-y)+b)*eq₂ - e*eq₁
  let r₀ := v₀*v₀ - w₀*z₀
  let r₁ := 2*v₀*v₁ - (w₀*z₁ + w₁*z₀)
  let r₂ := 2*v₀*v₂ + v₁*v₁ - (w₀*z₂ + w₁*z₁)
  let r₃ := 2*v₁*v₂ - w₁*z₂
  let r₄ := v₂*v₂
  have root : (r₀ : ℝ) + u*(r₁ + u*(r₂ + u*(r₃ + u*r₄))) = 0 := by
    calc
      _ = v^2 - w*z := by
        dsimp only [v,w,z,r₀,r₁,r₂,r₃,r₄]
        push_cast
        ring
      _ = 0 := by rw [ve,ze]; ring
  have two : |(2 : ℤ)| ≤ 2 := by norm_num
  have V₀ : |v₀| ≤ H*H+H*H := sub_abs (prod_abs ha hf) (prod_abs hc hd)
  have V₁ : |v₁| ≤ H*H := by rw [show v₁ = -(b*d) from rfl,abs_neg]; exact prod_abs hb hd
  have V₂ : |v₂| ≤ H*H := by rw [show v₂ = -(a*d) from rfl,abs_neg]; exact prod_abs ha hd
  have W₀ : |w₀| ≤ H*H+H*H := sub_abs (prod_abs ha he) (prod_abs hb hd)
  have W₁ : |w₁| ≤ 2*H*H := by
    rw [show w₁ = -(2*a*d) from rfl,abs_neg]
    exact prod_abs (prod_abs two ha) hd
  have Z₀ : |z₀| ≤ H*H+H*H := sub_abs (prod_abs hb hf) (prod_abs hc he)
  have Z₁ : |z₁| ≤ 2*H*H+H*H := sub_abs (prod_abs (prod_abs two ha) hf) (prod_abs hb he)
  have Z₂ : |z₂| ≤ H*H := by rw [show z₂ = -(a*e) from rfl,abs_neg]; exact prod_abs ha he
  have ne : r₄ ≠ 0 := mul_ne_zero (neg_ne_zero.mpr (mul_ne_zero na nd))
    (neg_ne_zero.mpr (mul_ne_zero na nd))
  have h4 : 1 ≤ H^4 := one_le_pow₀ h
  have hB : 1 ≤ 16*H^4 := by linarith
  suffices 1 / (4*((16*H^4 : ℤ) : ℝ)) ≤ |u| by
    push_cast at this
    rw [show 4 * (16 * (H:ℝ)^4) = 64 * (H:ℝ)^4 by ring] at this
    exact this
  refine quartic hB ne ?_ ?_ ?_ ?_ (sub_ne_zero.mpr diff) root
  · exact (sub_abs (prod_abs (prod_abs two V₀) V₁)
      (sum_abs (prod_abs W₀ Z₁) (prod_abs W₁ Z₀))).trans (by linarith)
  · exact (sub_abs (sum_abs (prod_abs (prod_abs two V₀) V₂) (prod_abs V₁ V₁))
      (sum_abs (prod_abs W₀ Z₂) (prod_abs W₁ Z₁))).trans (by linarith)
  · exact (sub_abs (prod_abs (prod_abs two V₁) V₂) (prod_abs W₁ Z₂)).trans (by linarith)
  · exact (prod_abs V₂ V₂).trans (by linarith)

/-- In particular the separation used in the supplement is valid. -/
theorem separation {E : Set ℝ} {H : ℤ} (h : 1 ≤ H) (he : ∀ x ∈ E, Height H x) :
    Separated E (1 / (64*(H:ℝ)^11)) := by
  intro x hx y hy lt
  have pos : (1 : ℝ) ≤ H := by exact_mod_cast h
  have dist := (he y hy).distance h (he x hx) lt.ne'
  rw [abs_of_pos (sub_pos.mpr lt)] at dist
  apply le_trans _ dist
  apply one_div_le_one_div_of_le (by positivity)
  exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ pos (by decide : 4 ≤ 11)) (by norm_num)

private theorem height_of_root {a b c : ℚ} {x y : ℝ}
    (zero : (a : ℝ)*x^2 + b*x + c = 0)
    (nz : (a : ℝ)*y^2 + b*y + c ≠ 0) : ∃ H, Height H x := by
  obtain ⟨A,B,C,d,hd,eq⟩ := clear a b c
  have ex : (A : ℝ)*x^2 + B*x + C = 0 := by rw [eq,zero,mul_zero]
  have ha := abs_nonneg A
  have hb := abs_nonneg B
  have hc := abs_nonneg C
  have h0 := abs_zero (α := ℤ)
  refine ⟨|A|+|B|+|C|,?_⟩
  by_cases h : A = 0
  · have ne : B ≠ 0 := by
      intro e
      have ey := eq y
      simp only [h,e,Int.cast_zero,zero_mul,zero_add] at ex ey
      exact (mul_ne_zero hd.ne' nz) (ey.symm.trans ex)
    refine ⟨B,C,0,ne,by omega,by omega,by omega,?_⟩
    simp only [h,Int.cast_zero,zero_mul,zero_add] at ex
    push_cast
    linear_combination x*ex
  exact ⟨A,B,C,h,by omega,by omega,by omega,ex⟩

theorem Height.mono {H G : ℤ} {x : ℝ} (hx : Height H x) (le : H ≤ G) : Height G x := by
  obtain ⟨a,b,c,ne,ha,hb,hc,e⟩ := hx
  exact ⟨a,b,c,ne,ha.trans le,hb.trans le,hc.trans le,e⟩

open Components Polynomial

variable {I D : Type*} [Fintype I] [DecidableEq I] {q : ℕ}
    {table : D → Chart 5 q} {ind : D → Finset I} {p : Block I}

theorem event_height (rat : ∀ j, ActivationFaces.RationalChart (table j))
    {x : ℝ} (hx : x ∈ events table) : ∃ H, Height H x := by
  obtain ⟨j,hj⟩ := Set.mem_iUnion.mp hx
  rcases hj with test|cmp
  · obtain ⟨k,hk⟩ := Set.mem_iUnion.mp test
    obtain ⟨y,hy⟩ := (roots_finite _).exists_notMem (s := rootsOf (poly ((table j).test k)))
    obtain ⟨a,b,c,e⟩ := rational_poly ((rat j).2 k)
    apply height_of_root (a := a) (b := b) (c := c) (y := y)
    · rw [← e, ← eval_poly]; exact hk.1
    rw [← e, ← eval_poly]
    exact fun eq => hy ⟨eq,hk.2⟩
  obtain ⟨k,hk⟩ := Set.mem_iUnion.mp cmp
  let P := poly (table j).cost - poly (table k).cost
  obtain ⟨y,hy⟩ := (roots_finite P).exists_notMem
  obtain ⟨a,b,c,h⟩ := rational_poly (rat j).1
  obtain ⟨d,e,f,g⟩ := rational_poly (rat k).1
  have eq (t : ℝ) : P.eval t = ((a-d : ℚ) : ℝ)*t^2 + ((b-e : ℚ) : ℝ)*t + ((c-f : ℚ) : ℝ) := by
    unfold P
    rw [eval_sub,eval_poly,eval_poly,h,g]
    push_cast
    ring
  exact height_of_root ((eq x).symm.trans hk.1) (fun he => hy ⟨(eq y).trans he,hk.2⟩)

/-- The rational table admits a single height bound for all events. -/
theorem uniform_height [Fintype D] (rat : ∀ j, ActivationFaces.RationalChart (table j)) :
    ∃ H : ℤ, 1 ≤ H ∧ ∀ x ∈ events table, Height H x := by
  have heights : ∀ x, ∃ H, x ∈ events table → Height H x := by
    intro x
    by_cases hx : x ∈ events table
    · obtain ⟨H,hh⟩ := event_height rat hx
      exact ⟨H,fun _ => hh⟩
    exact ⟨0,fun h => (hx h).elim⟩
  choose f hf using heights
  obtain ⟨G,hG⟩ := ((events_finite table).image f).bddAbove
  exact ⟨max 1 G,le_max_left _ _,fun x hx =>
    (hf x hx).mono ((hG ⟨x,hx,rfl⟩).trans (le_max_right _ _))⟩

theorem Isolated.integer (T : Charts table ind p)
    (rat : ∀ j, ActivationFaces.RationalChart (table j)) {l r θ : ℝ}
    (iso : Isolated table ind p l r θ) :
    ∃ a b c : ℤ, (a : ℝ) * l^2 + b*l + c < 0 ∧
      ∀ x ∈ Set.Icc l r, (a : ℝ) * x^2 + b*x + c = 0 ↔ x = θ := by
  obtain ⟨a,b,c,strict,tie⟩ := iso.quadratic T rat
  obtain ⟨A,B,C,d,hd,eq⟩ := clear a b c
  refine ⟨A,B,C,(eq l).trans_lt (mul_neg_of_pos_of_neg hd strict),fun x hx => ?_⟩
  rw [eq,mul_eq_zero,or_iff_right hd.ne',tie x hx]

/-- With the supplement's height and score-width bounds, a fixed
quadratic number of levels suffices. No event list is needed to split. -/
theorem Charts.depth [Fintype D] (T : Charts table ind p)
    {l r : ℚ} (h : l ≤ r) (N : ℕ) (width : (r : ℝ)-l ≤ 2^(N+1))
    (height : ∀ x ∈ events table, Height (2^(40*(N+1)^2)) x) :
    ∀ w ∈ (p.bisect l r (N+1+1000*(N+1)^2)).leaves, ∃ θ, Isolated table ind p w.1 w.2 θ := by
  apply T.recover h (separation (one_le_pow₀ (by decide : (1:ℤ) ≤ 2)) height)
  push_cast
  refine width.trans_lt ?_
  rw [one_div, inv_mul_eq_div, lt_div_iff₀ (by positivity),pow_add _ (N+1)]
  apply mul_lt_mul_of_pos_left _ (by positivity)
  rw [← pow_mul,show (64:ℝ) = 2^6 by norm_num,← pow_add]
  have pos : 0 < (N+1)^2 := by positivity
  exact pow_lt_pow_right₀ (by norm_num) (by omega)

/-- The greatest mask is constant on a right neighborhood of each score. -/
theorem Charts.right_constant [Fintype D] (T : Charts table ind p) (s : ℝ) :
    ∃ t > s, ∀ x ∈ Set.Ico s t, p.greatest x = p.greatest s := by
  obtain ⟨δ,pos,sep⟩ := spacing ((events_finite table).insert s)
  refine ⟨s+δ,by linarith,fun x hx => Finset.Subset.antisymm ?_ (p.greatest_mono hx.1)⟩
  intro i hi
  by_contra off
  obtain ⟨θ,⟨lt,le⟩,cut⟩ := (p.switch_iff (l := s) (r := x)).mp
    (Finset.mem_sdiff.mpr ⟨hi,off⟩)
  have gap := sep s (Set.mem_insert _ _) θ (Set.mem_insert_of_mem _ (T.switch_event cut)) lt
  linarith [hx.2]

/-- From a rational signed block to all its threshold certificates.
The same rational search supplies an isolating interval and a polynomial
for all coordinates that switch together. -/
theorem signed_thresholds (p : Block I) (Q : I → I → ℚ) (lo hi a b c : I → ℚ)
    (hr : ∀ i j, p.r i j = Q i j) (hl : ∀ i, p.lo i = lo i) (hu : ∀ i, p.hi i = hi i)
    (ha : ∀ i, p.a i = a i) (hb : ∀ i, p.b i = b i) (hc : ∀ i, p.c i = c i)
    (symm : ∀ i j, Q i j = Q j i) (psd : BoxRational.PSD Q) {l r : ℚ} (h : l ≤ r) :
    ∃ n, (p.bisect l r n).leaves.card ≤ Fintype.card I ∧
      (p.bisect l r n).midpoints.card ≤ n * Fintype.card I ∧
      ∀ i ∈ p.switches l r, ∃ w ∈ (p.bisect l r n).leaves,
        i ∈ p.switches w.1 w.2 ∧ ∃ θ ∈ Set.Ioc (w.1 : ℝ) w.2,
          (∀ j ∈ p.switches w.1 w.2, ∀ s, j ∈ p.greatest s ↔ θ ≤ s) ∧
          ∃ A B C : ℤ, (A : ℝ) * (w.1 : ℝ)^2 + B*w.1 + C < 0 ∧
            ∀ x ∈ Set.Icc (w.1 : ℝ) w.2, (A : ℝ)*x^2 + B*x + C = 0 ↔ x = θ := by
  obtain ⟨table,ind,T,rat,_⟩ := p.signed_charts Q lo hi a b c hr hl hu ha hb hc symm psd
  obtain ⟨n,all⟩ := T.construct h
  obtain ⟨leaves,mids⟩ := p.query_bound n h
  have bound := (p.switches l r).card_le_univ
  refine ⟨n,leaves.trans bound,mids.trans (Nat.mul_le_mul_left n bound),fun i on => ?_⟩
  obtain ⟨w,hw,e,θ,iso⟩ := all i on
  exact ⟨w,hw,e,θ,iso.bounds,iso.changes,iso.integer T rat⟩

end Minlp.ActivationCovers.Block
