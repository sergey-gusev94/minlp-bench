module

public import Minlp.Depletion
public import Minlp.TerminalBands

@[expose] public section

/-!
# Exact support and fractional optimization for the terminal power bounds

A single mass interval and signed coordinate bounds include both terminal
power polytopes. A common fraction of all capacities tied at the cutoff
ratio gives a finite family of maximizers over all linear objectives.
Dinkelbach's iteration terminates even if a different maximizer is selected
at a tie. The final estimate on logarithmic loss also applies without a
conservative reload.
-/

noncomputable section
namespace Minlp.TerminalBound

open Finset Filter Topology Matrix
open scoped Classical
variable {I : Type*} [Fintype I]

/-- The capacity strictly above the cutoff fits. Including the tied
items gives enough capacity to reach the required mass. -/
private theorem cutoff [Nonempty I] (r c : I → ℝ) {m : ℝ} (hm : 0 ≤ m)
    (hu : m ≤ ∑ i, c i) :
    ∃ β, (∑ i ∈ univ.filter (fun i => β < r i), c i) ≤ m ∧
      m ≤ (∑ i ∈ univ.filter (fun i => β < r i), c i) +
        ∑ i ∈ univ.filter (fun i => r i = β), c i := by
  let enough := univ.filter fun j => m ≤ ∑ i ∈ univ.filter (fun i => r j ≤ r i), c i
  obtain ⟨l,_,least⟩ := exists_min_image univ r univ_nonempty
  have good : l ∈ enough := by
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rwa [filter_true_of_mem least]
  obtain ⟨j,hj,best⟩ := exists_max_image enough r ⟨l,good⟩
  refine ⟨r j,?_,?_⟩
  · let H := univ.filter (fun i => r j < r i)
    rcases H.eq_empty_or_nonempty with empty|ne
    · change (∑ i ∈ H, c i) ≤ m
      rwa [empty,sum_empty]
    obtain ⟨a,ha,minimal⟩ := exists_min_image H r ne
    have gt := (mem_filter.mp ha).2
    have eq : univ.filter (fun i => r a ≤ r i) = H := by
      ext i
      exact ⟨fun hi => mem_filter.mpr ⟨mem_univ _,gt.trans_le (mem_filter.mp hi).2⟩,
        fun hi => mem_filter.mpr ⟨mem_univ _,minimal i hi⟩⟩
    by_contra! lt
    exact gt.not_ge (best a (mem_filter.mpr ⟨mem_univ _, by rw [eq]; exact lt.le⟩))
  · have eq : univ.filter (fun i => r j ≤ r i) =
        univ.filter (fun i => r j < r i) ∪ univ.filter (fun i => r i = r j) := by
      ext i
      simp [le_iff_lt_or_eq,eq_comm]
    have dis : Disjoint (univ.filter (fun i => r j < r i))
        (univ.filter (fun i => r i = r j)) :=
      disjoint_left.mpr fun _ h₁ h₂ => (mem_filter.mp h₁).2.ne (mem_filter.mp h₂).2.symm
    rw [← sum_union dis,← eq]
    exact (mem_filter.mp hj).2

private def mass (W l u : I → ℝ) (s : Finset I) := ∑ i ∈ s, W i * (u i-l i)

private def fill (W l u : I → ℝ) (z : ℝ) (s : Finset I × Finset I) (i : I) :=
  let θ := (z - W ⬝ᵥ l - mass W l u s.1) / mass W l u s.2
  l i + (if i ∈ s.1 then u i-l i else 0) + θ * (if i ∈ s.2 then u i-l i else 0)

private theorem fill_mass (W l u : I → ℝ) (z : ℝ) (A B : Finset I) :
    W ⬝ᵥ fill W l u z (A,B) =
      W ⬝ᵥ l + mass W l u A +
      ((z - W ⬝ᵥ l - mass W l u A) / mass W l u B) * mass W l u B := by
  let θ := (z - W ⬝ᵥ l - mass W l u A) / mass W l u B
  have sum (s : Finset I) :
      ∑ i, W i * (if i ∈ s then u i-l i else 0) = mass W l u s := by
    simp only [mul_ite,mul_zero,← sum_filter,mass]
    simp
  simp only [dotProduct,fill,mul_add,sum_add_distrib,sum A]
  congr 1
  change ∑ i, W i * (θ * (if i ∈ B then u i-l i else 0)) = θ * mass W l u B
  rw [← sum B,mul_sum]
  exact sum_congr rfl fun _ _ => mul_left_comm _ _ _

/-- The sign of the reduced cost fixes a bound off the tied group. -/
private theorem fill_spec [Nonempty I] {W l u q : I → ℝ} {z : ℝ}
    (hw : ∀ i, 0 < W i) (hq : q ∈ Set.Icc l u) (hz : W ⬝ᵥ q = z) (h : I → ℝ) :
    ∃ s β, let p := fill W l u z s
      p ∈ Set.Icc l u ∧ W ⬝ᵥ p = z ∧
      ∀ i, (β * W i < h i → p i = u i) ∧ (h i < β * W i → p i = l i) := by
  let r (i : I) := h i / W i
  have le (i : I) := (hq.1 i).trans (hq.2 i)
  have low : W ⬝ᵥ l ≤ z := hz ▸ sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hq.1 i) (hw i).le
  have high : z ≤ W ⬝ᵥ u := hz ▸ sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hq.2 i) (hw i).le
  obtain ⟨β,ha,hb⟩ := cutoff r (fun i => W i * (u i-l i)) (sub_nonneg.mpr low)
    (by simp only [mul_sub,sum_sub_distrib]; exact sub_le_sub high le_rfl)
  let A := univ.filter fun i => β < r i
  let B := univ.filter fun i => r i = β
  let rem := z - W ⬝ᵥ l - mass W l u A
  let θ := rem / mass W l u B
  have h₀ : 0 ≤ rem := sub_nonneg.mpr ha
  have h₁ : rem ≤ mass W l u B := sub_le_iff_le_add'.mpr hb
  have frac : 0 ≤ θ ∧ θ ≤ 1 ∧ θ * mass W l u B = rem := by
    rcases (h₀.trans h₁).eq_or_lt with eq|pos
    · have hz' : rem = 0 := le_antisymm (h₁.trans eq.ge) h₀
      simp [θ,hz',← eq]
    exact ⟨div_nonneg h₀ pos.le,(div_le_one pos).mpr h₁,div_mul_cancel₀ _ pos.ne'⟩
  let p := fill W l u z (A,B)
  have plus (i : I) (gt : β < r i) : p i = u i := by
    simp [p,fill,A,B,gt,gt.ne']
  have minus (i : I) (lt : r i < β) : p i = l i := by
    simp [p,fill,A,B,lt.not_gt,lt.ne]
  have box (i : I) : l i ≤ p i ∧ p i ≤ u i := by
    rcases lt_trichotomy (r i) β with lt|eq|gt
    · rw [minus i lt]; exact ⟨le_rfl,le i⟩
    · have he : p i = l i + θ * (u i-l i) := by simp [p,fill,θ,rem,A,B,eq]
      rw [he]
      exact ⟨le_add_of_nonneg_right (mul_nonneg frac.1 (sub_nonneg.mpr (le i))),
        by linarith only [mul_le_of_le_one_left (sub_nonneg.mpr (le i)) frac.2.1]⟩
    rw [plus i gt]; exact ⟨le i,le_rfl⟩
  refine ⟨(A,B),β,⟨fun i => (box i).1,fun i => (box i).2⟩,?_,
    fun i => ⟨fun gt => plus i ((lt_div_iff₀ (hw i)).mpr gt),
      fun lt => minus i ((div_lt_iff₀ (hw i)).mpr lt)⟩⟩
  rw [fill_mass,show (z - W ⬝ᵥ l - mass W l u A) / mass W l u B * mass W l u B = rem from frac.2.2]
  unfold rem
  ring

/-- A signed box of powers and an interval of total masses. -/
def band (W l u : I → ℝ) (a b : ℝ) :=
  Set.Icc l u ∩ {p | W ⬝ᵥ p ∈ Set.Icc a b}

def dualPrice (W l u : I → ℝ) (a b : ℝ) (h : I → ℝ) (β : ℝ) :=
  max (β*a) (β*b) + ∑ i, max ((h i-β*W i)*l i) ((h i-β*W i)*u i)

variable {W l u p : I → ℝ} {a b : ℝ}

private theorem term_le {L U x : ℝ} (w : ℝ) (hl : L ≤ x) (hu : x ≤ U) :
    w*x ≤ max (w*L) (w*U) := by
  rcases le_total w 0 with hw|hw
  · exact (mul_le_mul_of_nonpos_left hl hw).trans (le_max_left _ _)
  exact (mul_le_mul_of_nonneg_left hu hw).trans (le_max_right _ _)

private theorem term_eq {L U x w : ℝ} (hl : L ≤ x) (hu : x ≤ U)
    (lo : w < 0 → x = L) (hi : 0 < w → x = U) :
    w*x = max (w*L) (w*U) := by
  refine le_antisymm (term_le w hl hu) (max_le ?_ ?_)
  · rcases lt_or_ge w 0 with h|h
    · rw [lo h]
    exact mul_le_mul_of_nonneg_left hl h
  rcases lt_or_ge 0 w with h|h
  · rw [hi h]
  exact mul_le_mul_of_nonpos_left hu h

private theorem expand (W h p : I → ℝ) (β : ℝ) :
    h ⬝ᵥ p = β * (W ⬝ᵥ p) + ∑ i, (h i-β*W i)*p i := by
  simp only [dotProduct,mul_sum,← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

theorem dualPrice_bound (h : I → ℝ) (β : ℝ) (hp : p ∈ band W l u a b) :
    h ⬝ᵥ p ≤ dualPrice W l u a b h β := by
  rw [expand W h p β]
  exact add_le_add (term_le β hp.2.1 hp.2.2)
    (sum_le_sum fun i _ => term_le _ (hp.1.1 i) (hp.1.2 i))

private def augment (v : ℝ) (p : I → ℝ) (i : Option I) := i.elim v p

private theorem mass_eq (x : Option I → ℝ) :
    augment 1 W ⬝ᵥ x = x none + W ⬝ᵥ (x ∘ some) := by
  simp [dotProduct,Fintype.sum_option,augment]

/-- A finite set suffices for every support direction. One extra
coordinate with bounds [-b,-a] turns the mass interval into an equality.
The price is exact even for zero widths and tied ratios. -/
theorem finite_prices (hw : ∀ i, 0 < W i) (ne : (band W l u a b).Nonempty) :
    ∃ S : Finset (I → ℝ), (S : Set (I → ℝ)) ⊆ band W l u a b ∧
      ∀ h, ∃ p ∈ S, ∃ β, h ⬝ᵥ p = dualPrice W l u a b h β := by
  obtain ⟨q,hq,hm⟩ := ne
  let W' := augment 1 W
  let L := augment (-b) l
  let U := augment (-a) u
  let y := augment (-(W ⬝ᵥ q)) q
  have wy : W' ⬝ᵥ y = 0 := by
    rw [mass_eq]
    exact neg_add_cancel _
  have box : y ∈ Set.Icc L U := by
    constructor
    · rintro (_|i)
      · exact neg_le_neg hm.2
      exact hq.1 i
    · rintro (_|i)
      · exact neg_le_neg hm.1
      exact hq.2 i
  have wt : ∀ i, 0 < W' i := by
    rintro (_|i)
    · exact one_pos
    exact hw i
  let F := fun s => (fill W' L U 0 s) ∘ some
  let S := (univ.image F).filter (· ∈ band W l u a b)
  refine ⟨S,fun _ h => (mem_filter.mp h).2,fun h => ?_⟩
  obtain ⟨s,β,hx,hz,pick⟩ := fill_spec wt box wy (augment 0 h)
  let x := fill W' L U 0 s
  let p := F s
  have mass : x none + W ⬝ᵥ p = 0 := (mass_eq x).symm.trans hz
  have mlo : -b ≤ x none := hx.1 none
  have mhi : x none ≤ -a := hx.2 none
  have hp : p ∈ band W l u a b :=
    ⟨⟨fun i => hx.1 (some i),fun i => hx.2 (some i)⟩,by linarith only [mass,mhi],
      by linarith only [mass,mlo]⟩
  refine ⟨p,mem_filter.mpr ⟨mem_image_of_mem F (mem_univ s),hp⟩,β,?_⟩
  rw [expand W h p β,dualPrice]
  congr 1
  · refine term_eq hp.2.1 hp.2.2 (fun hn => ?_) (fun hp => ?_)
    · have h' : x none = -a := (pick none).1 (by simpa [augment,W'] using hn)
      linarith only [mass,h']
    have h' : x none = -b := (pick none).2 (by simpa [augment,W'] using hp)
    linarith only [mass,h']
  exact sum_congr rfl fun i _ => term_eq (hp.1.1 i) (hp.1.2 i)
    (fun hn => (pick (some i)).2 (sub_neg.mp hn))
    (fun hp => (pick (some i)).1 (sub_pos.mp hp))

/-- The price in the exact peaking certificate attains the support.
The same holds for the minimum by reversing the objective. -/
theorem price_attained {c : I → ℝ} (hw : ∀ i, 0 < W i) (ne : (powers W c).Nonempty)
    (h : I → ℝ) : ∃ p ∈ powers W c, ∃ β, h ⬝ᵥ p = price W c h β := by
  have eq : band W 0 c 1 1 = powers W c := by ext; simp [band,powers]
  obtain ⟨S,sub,all⟩ := finite_prices hw (eq.symm ▸ ne)
  obtain ⟨p,hp,β,he⟩ := all h
  refine ⟨p,eq ▸ sub hp,β,?_⟩
  simp only [dualPrice,mul_one,max_self,Pi.zero_apply,mul_zero] at he
  rw [he,price]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  have hc : 0 ≤ c i := (sub hp).1.1 i |>.trans ((sub hp).1.2 i)
  rw [mul_max_of_nonneg _ _ hc,mul_zero,mul_comm (c i)]

/-- A finite family representing all residual maxima. The iteration
itself can choose any maximizer in P. -/
structure RatioSearch {X : Type*} (P : Set X) (n d : X → ℝ) where
  S : Finset X
  valid : ∀ q ∈ S, q ∈ P
  positive : ∀ q ∈ P, 0 < d q
  hit : ∀ t : ℝ, ∃ p ∈ S, ∀ q ∈ P, n q - t*d q ≤ n p - t*d p

/-- Both affine constants are allowed, including a negative offset
for the reserve in the signed denominator. -/
theorem band_search (hw : ∀ i, 0 < W i) (ne : (band W l u a b).Nonempty)
    (n d : I → ℝ) (r s : ℝ) (hd : ∀ q ∈ band W l u a b, 0 < s + d ⬝ᵥ q) :
    Nonempty (RatioSearch (band W l u a b) (fun q => r + n ⬝ᵥ q) (fun q => s + d ⬝ᵥ q)) := by
  obtain ⟨S,sub,hS⟩ := finite_prices hw ne
  refine ⟨S,fun _ hp => sub hp,hd,fun t => ?_⟩
  obtain ⟨p,hp,β,he⟩ := hS (n - t • d)
  refine ⟨p,hp,fun q hq => ?_⟩
  have le := (dualPrice_bound (n - t • d) β hq).trans_eq he.symm
  simp only [sub_dotProduct,smul_dotProduct,smul_eq_mul] at le
  linarith only [le]

namespace RatioSearch

variable {X : Type*} {P : Set X} {n d : X → ℝ} (s : RatioSearch P n d)

theorem nonempty : s.S.Nonempty :=
  let ⟨p,hp,_⟩ := s.hit 0
  ⟨p,hp⟩

/-- A finite maximum of affine functions of the trial value. -/
def profile (t : ℝ) := s.S.sup' s.nonempty (fun q => n q - t*d q)

theorem attained (t : ℝ) : ∃ p ∈ s.S, n p - t*d p = s.profile t := by
  obtain ⟨p,hp,h⟩ := s.hit t
  exact ⟨p,hp,le_antisymm (le_sup' (f := fun q => n q - t*d q) hp)
    (sup'_le _ _ fun q hq => h q (s.valid _ hq))⟩

theorem upper (t : ℝ) (q : X) (hq : q ∈ P) : n q - t*d q ≤ s.profile t := by
  obtain ⟨p,hp,h⟩ := s.hit t
  exact (h q hq).trans (le_sup' (f := fun q => n q - t*d q) hp)

theorem profile_continuous : Continuous s.profile :=
  Continuous.finset_sup'_apply (f := fun q t => n q - t*d q)
    s.nonempty fun _ _ => by fun_prop

theorem decreasing : StrictAnti s.profile := by
  intro u v huv
  obtain ⟨p,hp,h⟩ := s.attained v
  rw [← h]
  exact (sub_lt_sub_left (mul_lt_mul_of_pos_right huv (s.positive p (s.valid p hp))) _).trans_le
    (s.upper u p (s.valid p hp))

/-- At any maximizing point p there is a maximizing member of the finite
family with at least as large a denominator. Otherwise p would beat the
whole family immediately to the left of t. -/
theorem large_denominator {t : ℝ} {p : X} (hp : p ∈ P)
    (best : n p - t*d p = s.profile t) :
    ∃ q ∈ s.S, n q - t*d q = s.profile t ∧ d p ≤ d q := by
  by_contra! fail
  have all : ∀ᶠ u in 𝓝[<] t, ∀ q ∈ s.S, n q - u*d q < n p - u*d p := by
    refine (eventually_all_finset s.S).mpr fun q hq => ?_
    rcases (s.upper t q (s.valid q hq)).lt_or_eq with lt|eq
    · have op := isOpen_lt (f := fun u : ℝ => n q - u*d q)
        (g := fun u : ℝ => n p - u*d p) (by fun_prop) (by fun_prop)
      exact mem_nhdsWithin_of_mem_nhds (op.mem_nhds (lt.trans_eq best.symm))
    filter_upwards [self_mem_nhdsWithin] with u hu
    have ht : u < t := hu
    linarith only [best,eq,mul_pos (sub_pos.mpr ht) (sub_pos.mpr (fail q hq eq))]
  obtain ⟨u,hu⟩ := all.exists
  obtain ⟨q,hq,le⟩ := s.hit u
  exact (hu q hq).not_ge (le p hp)

def active (t : ℝ) := s.S.filter fun q => 0 < n q - t*d q

theorem progress {t v : ℝ} {p : X} (ht : 0 ≤ t) (h : 0 < s.profile t)
    (hp : p ∈ P) (best : n p - t*d p = s.profile t)
    (update : v = max 0 (n p / d p)) :
    t < v ∧ (s.active v).card < (s.active t).card := by
  have dp := s.positive p hp
  have step : t < n p/d p := (lt_div_iff₀ dp).mpr (sub_pos.mp (h.trans_eq best.symm))
  rw [update,max_eq_right (ht.trans step.le)]
  refine ⟨step,card_lt_card ⟨?_,?_⟩⟩
  · intro q hq
    obtain ⟨hs,gt⟩ := mem_filter.mp hq
    exact mem_filter.mpr ⟨hs,gt.trans (sub_lt_sub_left
      (mul_lt_mul_of_pos_right step (s.positive _ (s.valid _ hs))) _)⟩
  obtain ⟨q,hq,eq,le⟩ := s.large_denominator hp best
  intro sub
  have pos := (mem_filter.mp (sub (mem_filter.mpr ⟨hq,h.trans_eq eq.symm⟩))).2
  have prod := mul_nonneg (sub_nonneg.mpr step.le) (sub_nonneg.mpr le)
  linarith only [pos,prod,best,eq,div_mul_cancel₀ (n p) dp.ne']

/-- From zero, any sequence of maximizing choices reaches the least
nonnegative upper bound on the ratio in at most cardinality S updates. -/
theorem termination (u : ℕ → ℝ) (init : u 0 = 0)
    (step : ∀ i, 0 < s.profile (u i) → ∃ p ∈ P,
      n p - u i*d p = s.profile (u i) ∧ u (i+1) = max 0 (n p/d p)) :
    ∃ i ≤ s.S.card, (∀ j < i, u j < u (j+1)) ∧ s.profile (u i) ≤ 0 ∧
      IsLeast {t : ℝ | 0 ≤ t ∧ ∀ q ∈ P, n q/d q ≤ t} (u i) := by
  have bound (i : ℕ) (hi : ∀ j < i, 0 < s.profile (u j)) :
      0 ≤ u i ∧ ∀ t : ℝ, 0 ≤ t → (∀ q ∈ P, n q / d q ≤ t) → u i ≤ t := by
    cases i with
    | zero => rw [init]; exact ⟨le_rfl,fun _ ht _ => ht⟩
    | succ j =>
      obtain ⟨q,hq,_,he⟩ := step j (hi j (Nat.lt_succ_self j))
      rw [he]
      exact ⟨le_max_left _ _,fun _ ht h => max_le ht (h q hq)⟩
  have stop : ∃ i, i ≤ s.S.card ∧ s.profile (u i) ≤ 0 := by
    by_contra! h
    have count (i : ℕ) (hi : i ≤ s.S.card+1) : (s.active (u i)).card+i ≤ s.S.card := by
      induction i with
      | zero => exact card_filter_le _ _
      | succ j ih =>
        have pos := h j (by omega)
        obtain ⟨q,hq,best,update⟩ := step j pos
        have less := (s.progress (bound j (fun l hl => h l (by omega))).1 pos hq best update).2
        have prev := ih (by omega)
        omega
    have := count (s.S.card+1) le_rfl
    omega
  let i := Nat.find stop
  obtain ⟨le,done⟩ := Nat.find_spec stop
  have before (j : ℕ) (hj : j < i) : 0 < s.profile (u j) :=
    lt_of_not_ge fun bad => Nat.find_min stop hj ⟨hj.le.trans le,bad⟩
  obtain ⟨nonneg,least⟩ := bound i before
  refine ⟨i,le,fun j hj => ?_,done,⟨nonneg,fun q hq => ?_⟩,fun t ht => least t ht.1 ht.2⟩
  · obtain ⟨q,hq,best,update⟩ := step j (before j hj)
    exact (s.progress (bound j (fun l hl => before l (hl.trans hj))).1
      (before j hj) hq best update).1
  exact (div_le_iff₀ (s.positive q hq)).mpr (sub_nonpos.mp ((s.upper _ q hq).trans done))

/-- The finite family supplies a maximizing choice at every iterate. -/
theorem exists_run :
    ∃ u : ℕ → ℝ, u 0 = 0 ∧ ∀ i, 0 < s.profile (u i) → ∃ p ∈ P,
      n p - u i*d p = s.profile (u i) ∧ u (i+1) = max 0 (n p/d p) := by
  choose f hf he using s.attained
  let u : ℕ → ℝ := Nat.rec 0 (fun _ t => max 0 (n (f t)/d (f t)))
  exact ⟨u,rfl,fun i _ => ⟨f (u i),s.valid _ (hf _),he _,rfl⟩⟩

end RatioSearch

theorem peaking_search {c : I → ℝ} (hw : ∀ i, 0 < W i) (ne : (powers W c).Nonempty)
    (K : ℝ) (G : Matrix I I ℝ) (y : I → ℝ) (hd : ∀ q ∈ powers W c, 0 < y ⬝ᵥ q) :
    Nonempty (RatioSearch (powers W c) (fun q => K*(y ⬝ᵥ (G *ᵥ q))) (fun q => y ⬝ᵥ q)) := by
  have eq : band W 0 c 1 1 = powers W c := by ext; simp [band,powers]
  have h := band_search hw (eq.symm ▸ ne) (K • (Gᵀ *ᵥ y)) y 0 0 (by simpa [eq] using hd)
  simpa only [eq,zero_add,smul_dotProduct,smul_eq_mul,dotProduct_comm (Gᵀ *ᵥ y),
    dotProduct_transpose_mulVec] using h

end Minlp.TerminalBound

namespace Minlp.TerminalBands.Terminal
open Minlp.TerminalBound Matrix

theorem robust_search {I : Type*} [Fintype I] (t : Terminal I)
    (ne : t.polytope.Nonempty) (y : I → ℝ) (hd : ∀ q ∈ t.polytope, t.loss y < y ⬝ᵥ q) :
    Nonempty (RatioSearch t.polytope (fun q => t.K * (y ⬝ᵥ (t.G *ᵥ q) + t.extra y))
      (fun q => y ⬝ᵥ q - t.loss y)) := by
  have h := band_search t.b.weight (l := t.b.lo t.floorPower) (u := t.b.upper)
    (a := 1-t.b.η t.floorPower) (b := 1+t.b.η t.floorPower) ne
    (t.K • (t.Gᵀ *ᵥ y)) y (t.K*t.extra y) (-t.loss y)
    (fun q hq => by rw [neg_add_eq_sub]; exact sub_pos.mpr (hd q hq))
  simpa only [polytope,Bands.enlarged,band,smul_dotProduct,smul_eq_mul,dotProduct_comm (t.Gᵀ *ᵥ y),
    dotProduct_transpose_mulVec,neg_add_eq_sub,mul_add,add_comm (t.K*t.extra y)] using h

end Minlp.TerminalBands.Terminal

namespace Minlp.Depletion
open Real Finset

/-- The weaker logarithmic loss floor needs only the cap and monotone
positive fuel. No reload conservation or eigenvalue comparison enters. -/
theorem conservation_free {I : Type*} [Fintype I] {V initial terminal : I → ℝ}
    {K : ℝ} (hv : ∀ i, 0 ≤ V i) (ht : ∀ i, 0 < terminal i)
    (hd : ∀ i, terminal i ≤ initial i) (hk : ∀ i, initial i ≤ K) :
    (∑ i, V i * (initial i - terminal i)) / K ≤
      ∑ i, V i * log (initial i / terminal i) := by
  rw [div_eq_mul_inv,Finset.sum_mul]
  refine sum_le_sum fun i _ => ?_
  have hi := (ht i).trans_le (hd i)
  have he := log_le_sub_one_of_pos (div_pos (ht i) hi)
  rw [log_div (ht i).ne' hi.ne',div_sub_one hi.ne'] at he
  rw [← div_eq_mul_inv,mul_div_assoc,log_div hi.ne' (ht i).ne']
  apply mul_le_mul_of_nonneg_left _ (hv i)
  refine (div_le_div_of_nonneg_left (sub_nonneg.mpr (hd i)) hi (hk i)).trans ?_
  rw [← neg_sub (terminal i),neg_div]
  linarith only [he]

end Minlp.Depletion
