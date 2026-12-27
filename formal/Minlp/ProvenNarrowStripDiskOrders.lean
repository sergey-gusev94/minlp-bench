module

public import Minlp.StripArea
public import Mathlib.Data.List.Sort
public import Mathlib.Tactic.FieldSimp

@[expose] public section

/-!
# Horizontal order and rational precision in a narrow strip

Sorting a packing by horizontal position gives an ordered feasible packing.
At any bisection depth the two endpoints have a common dyadic grid relative
to the initial gap bound. Explicit size bounds for exact rational arithmetic
are separate from the cost of performing that arithmetic.
-/

noncomputable section
namespace Minlp.DiskOrders
open List

/-- The geometric input need not already be in horizontal order. -/
theorem order_packing {H W : ℝ} {ps : List Disk}
    (hw : ∀ p ∈ ps, p.InStrip H ∧ p.r ≤ p.x ∧ p.x + p.r ≤ W)
    (hs : ps.Pairwise (fun p q => (p.r + q.r)^2 ≤ (p.x-q.x)^2 + (p.y-q.y)^2)) :
    ∃ l, l.Perm (ps.map Disk.r) ∧ Fits H W l := by
  let qs := ps.mergeSort (fun p q => decide (p.x ≤ q.x))
  have hp : qs.Perm ps := mergeSort_perm _ _
  have ho : qs.Pairwise (fun p q => p.x ≤ q.x) := by
    simpa using pairwise_mergeSort (le := fun p q => decide (p.x ≤ q.x))
      (by simp; exact fun i j k => le_trans) (by simp; exact fun i j => le_total _ _) ps
  refine ⟨qs.map Disk.r, hp.map Disk.r, qs, rfl, fun p h => hw p (hp.subset h), ?_⟩
  exact ho.and (hs.perm hp.symm (fun {_ _} h => by linarith only [h]))

/-- The width uses precisely the n-1 adjacent gaps and the two end radii. -/
theorem adjacent_gaps (f : ℝ → ℝ → ℝ) (a : ℝ) (l : List ℝ) :
    let edges := (a :: l).zip l
    edges.length = l.length ∧
      rawWidth f (a :: l) = a + l.getLastD a + (edges.map (fun e => f e.1 e.2)).sum := by
  induction l generalizing a with
  | nil => exact ⟨rfl,by simp [rawWidth, two_mul]⟩
  | cons r l ih =>
    obtain ⟨hlen,hw⟩ := ih r
    simp only [zip_cons_cons, length_cons, hlen, getLastD_cons, map_cons, sum_cons,
      rawWidth, hw, true_and]
    ring

/-- Replacing unused gaps has no effect on any reconstructed center. -/
theorem place_adjacent {f g : ℝ → ℝ → ℝ} (H x a : ℝ) (lo : Bool) (l : List ℝ)
    (h : ∀ e ∈ (a :: l).zip l, f e.1 e.2 = g e.1 e.2) :
    place f H x lo a l = place g H x lo a l := by
  induction l generalizing a x lo with
  | nil => rfl
  | cons r l ih =>
    rw [zip_cons_cons] at h
    have he : f a r = g a r := h _ (mem_cons_self ..)
    rw [place, place, he, ih _ _ _ (fun e he => h e (mem_cons_of_mem _ he))]

private theorem width_snoc (H a b : ℝ) (l : List ℝ) :
    width H (l ++ [a,b]) = width H (l ++ [a]) - a + gap H a b + b := by
  induction l with
  | nil => simp only [nil_append, width, rawWidth]; ring
  | cons x l ih =>
    cases l <;> simp only [cons_append, nil_append, width, rawWidth] at ih ⊢ <;> linarith only [ih]

/-- Reading the optimal path from its other end preserves its cost. -/
theorem width_reverse (H : ℝ) (l : List ℝ) : width H l.reverse = width H l := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    cases l with
    | nil => simp
    | cons y l =>
      rw [reverse_cons, reverse_cons, append_assoc, singleton_append, width_snoc,
        gap_comm H y x, ← reverse_cons, ih]
      simp only [width, rawWidth]
      ring

/-- Rational representation by a numerator of absolute value at most 2^b
and a positive denominator at most 2^b. Reduction is unnecessary. -/
def Encoded (b : ℕ) (x : ℝ) : Prop :=
  ∃ z : ℤ, ∃ d : ℕ, 0 < d ∧ z.natAbs ≤ 2^b ∧ d ≤ 2^b ∧ x*d = z

variable {x y : ℝ} {b c : ℕ}

theorem encoded_cast (q : ℚ) (hn : q.num.natAbs ≤ 2^b) (hd : q.den ≤ 2^b) :
    Encoded b q := by
  refine ⟨q.num,q.den,q.den_pos,hn,hd,?_⟩
  exact_mod_cast Rat.mul_den_eq_num q

theorem Encoded.rational (h : Encoded b x) : ∃ q : ℚ, (q : ℝ) = x := by
  obtain ⟨z,d,hd,_,_,he⟩ := h
  refine ⟨z / (d : ℚ), ?_⟩
  push_cast
  exact (div_eq_iff (by positivity : (d : ℝ) ≠ 0)).mpr he.symm

theorem Encoded.le (h : Encoded b x) : x ≤ 2^b := by
  obtain ⟨z,d,hd,hz,_,he⟩ := h
  have hz' : z ≤ (2:ℤ)^b := by
    exact (Int.le_natAbs : z ≤ (z.natAbs : ℤ)).trans (by exact_mod_cast hz)
  have hd' : (1 : ℝ) ≤ d := by exact_mod_cast hd
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (d : ℝ))
  rw [he]
  exact (show (z : ℝ) ≤ 2^b by exact_mod_cast hz').trans
    (le_mul_of_one_le_right (by positivity) hd')

theorem Encoded.mono (h : Encoded b x) (hbc : b ≤ c) : Encoded c x := by
  obtain ⟨z,d,hd,hz,hb,he⟩ := h
  have hp : 2^b ≤ (2:ℕ)^c := Nat.pow_le_pow_right (by decide) hbc
  exact ⟨z,d,hd,hz.trans hp,hb.trans hp,he⟩

theorem Encoded.neg (h : Encoded b x) : Encoded b (-x) := by
  obtain ⟨z,d,hd,hz,hb,he⟩ := h
  exact ⟨-z,d,hd,by simpa using hz,hb,by rw [neg_mul, he, Int.cast_neg]⟩

theorem Encoded.mul (h : Encoded b x) (g : Encoded c y) : Encoded (b+c) (x*y) := by
  obtain ⟨z,d,hd,hz,hb,he⟩ := h
  obtain ⟨w,e,hp,hw,hc,hf⟩ := g
  refine ⟨z*w,d*e,Nat.mul_pos hd hp,?_,?_,?_⟩
  · rw [Int.natAbs_mul, pow_add]
    exact Nat.mul_le_mul hz hw
  · rw [pow_add]
    exact Nat.mul_le_mul hb hc
  · rw [Nat.cast_mul, Int.cast_mul, ← he, ← hf]
    ring

theorem Encoded.add (h : Encoded b x) (g : Encoded c y) : Encoded (b+c+1) (x+y) := by
  obtain ⟨z,d,hd,hz,hb,he⟩ := h
  obtain ⟨w,e,hp,hw,hc,hf⟩ := g
  refine ⟨z*e+w*d,d*e,Nat.mul_pos hd hp,?_,?_,?_⟩
  · apply (Int.natAbs_add_le _ _).trans
    rw [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast, Int.natAbs_natCast,
      pow_succ, pow_add, Nat.mul_two]
    exact Nat.add_le_add (Nat.mul_le_mul hz hc) (by rw [Nat.mul_comm]; exact Nat.mul_le_mul hb hw)
  · rw [pow_succ, pow_add]
    exact (Nat.mul_le_mul hb hc).trans (Nat.le_mul_of_pos_right _ (by decide))
  · push_cast
    rw [← he, ← hf]
    ring

theorem Encoded.sub (h : Encoded b x) (g : Encoded c y) : Encoded (b+c+1) (x-y) := by
  rw [sub_eq_add_neg]
  exact h.add g.neg

/-- Every intermediate bracket has two consecutive grid indices. -/
theorem bisect_grid (p l u : ℚ) (n : ℕ) :
    ∃ j : ℕ, j < 2^n ∧
      (bisect p n l u).1 = l + (u-l)*j/2^n ∧
      (bisect p n l u).2 = l + (u-l)*(j+1)/2^n := by
  induction n generalizing l u with
  | zero => exact ⟨0, by simp, by simp [bisect], by simp [bisect]⟩
  | succ n ih =>
    rw [bisect]
    split
    · obtain ⟨j,hj,h₁,h₂⟩ := ih ((l+u)/2) u
      refine ⟨2^n+j, by rw [pow_succ]; omega, ?_, ?_⟩
      · rw [h₁, pow_succ]; push_cast; field_simp; ring
      · rw [h₂, pow_succ]; push_cast; field_simp; ring
    · obtain ⟨j,hj,h₁,h₂⟩ := ih l ((l+u)/2)
      refine ⟨j, by rw [pow_succ]; omega, ?_, ?_⟩
      · rw [h₁, pow_succ]; field_simp; ring
      · rw [h₂, pow_succ]; field_simp; ring

theorem bisect_size {u : ℚ} (hu : Encoded b u) (p : ℚ) (n : ℕ) :
    Encoded (b+n) (bisect p n 0 u).1 ∧ Encoded (b+n) (bisect p n 0 u).2 := by
  have piece (j : ℕ) (hj : j ≤ 2^n) :
      Encoded (b+n) (((u*j/2^n : ℚ) : ℝ)) := by
    push_cast
    rw [mul_div_assoc]
    refine hu.mul ⟨j,2^n,by positivity,by simpa using hj,le_rfl,?_⟩
    push_cast
    field_simp
  obtain ⟨j,hj,h₁,h₂⟩ := bisect_grid p 0 u n
  rw [h₁,h₂,sub_zero,zero_add,zero_add]
  exact ⟨piece j hj.le,by simpa only [Nat.cast_add, Nat.cast_one] using piece (j+1) hj⟩

/-- One square-root enclosure using exactly n midpoint tests. -/
theorem gap_certificate {H a r : ℚ} (ha : Good H a) (hr : Good H r)
    (sa : Encoded b a) (sr : Encoded b r) (sh : Encoded b H) (n : ℕ) :
    let e := bisect (H*(2*(a+r)-H)) n 0 (a+r)
    Encoded (b+b+1+n) e.1 ∧ Encoded (b+b+1+n) e.2 ∧
      (e.1 : ℝ) ≤ gap H a r ∧ gap H a r ≤ e.2 ∧ (e.2 : ℝ) ≤ a+r ∧
      (e.2 : ℝ) - e.1 ≤ (2:ℝ)^b/2^n := by
  let p := H*(2*(a+r)-H)
  have hp : (p : ℝ) = gap H a r ^ 2 := by
    rw [gap_sq ha hr]
    simp [p]
  have h₀ : 0 ≤ p := by exact_mod_cast (show (0:ℝ) ≤ p by rw [hp]; positivity)
  have h₁ : p ≤ (a+r)^2 := by
    unfold p
    linarith [sq_nonneg (H - (a+r))]
  have hu : 0 ≤ a+r := by exact_mod_cast (add_pos ha.pos hr.pos).le
  have su : Encoded (b+b+1) ((a+r : ℚ) : ℝ) := by rw [Rat.cast_add]; exact sa.add sr
  obtain ⟨sl,st⟩ := bisect_size su p n
  obtain ⟨_,ht,_,ht₀,hlp,htp,he⟩ :=
    bisect_bounds (le_refl (0:ℚ)) hu (by simpa using h₀ : (0:ℚ)^2 ≤ p) h₁ n
  refine ⟨sl,st,le_of_sq_le_sq ?_ (gap_pos ha hr).le,le_of_sq_le_sq ?_
    (by exact_mod_cast ht₀),by exact_mod_cast ht,?_⟩
  · rw [← hp]
    exact_mod_cast hlp
  · rw [← hp]
    exact_mod_cast htp
  · rw [← Rat.cast_sub, he]
    push_cast
    rw [one_div, inv_pow, ← div_eq_inv_mul]
    exact div_le_div_of_nonneg_right (by linarith [ha.1, hr.1, sh.le]) (by positivity)

variable {f : ℝ → ℝ → ℝ} {l : List ℝ} {H a : ℝ}

theorem rawWidth_size (hr : ∀ a ∈ l, Encoded b a)
    (hf : ∀ a ∈ l, ∀ r ∈ l, Encoded b (f a r)) :
    Encoded ((3*b+3)*l.length) (rawWidth f l) := by
  induction l with
  | nil => exact ⟨0,1,by decide,by simp,by simp,by simp [rawWidth]⟩
  | cons a l ih =>
    have ha := hr a (by simp)
    cases l with
    | nil =>
      rw [rawWidth, two_mul, length_cons, length_nil, Nat.mul_one]
      exact (ha.add ha).mono (by omega)
    | cons r l =>
      have h := ih (fun x hx => hr x (mem_cons_of_mem _ hx)) (fun x hx y hy =>
        hf x (mem_cons_of_mem _ hx) y (mem_cons_of_mem _ hy))
      rw [rawWidth, length_cons, Nat.mul_succ]
      exact (((ha.add (hf a (by simp) r (by simp))).sub (hr r (by simp))).add h).mono
        (by omega)

/-- The horizontal coordinate accumulates at most one gap per step. -/
theorem place_size (hH : Encoded b H) (hx : Encoded c x) (lo : Bool)
    (hr : ∀ i ∈ a :: l, Encoded b i)
    (hf : ∀ i ∈ a :: l, ∀ j ∈ a :: l, Encoded b (f i j)) :
    ∀ p ∈ place f H x lo a l,
      Encoded (c + (b+1)*l.length) p.x ∧ Encoded (b+b+1) p.y := by
  have wall (p : ℝ) (hp : Encoded b p) (z : ℝ) (s : Bool) :
      Encoded (b+b+1) (contact H z s p).y := by
    cases s
    · exact hH.sub hp
    · exact hp.mono (by omega)
  induction l generalizing a x c lo with
  | nil =>
    intro p h
    rw [place, mem_singleton] at h
    subst p
    exact ⟨hx.mono (Nat.le_add_right _ _), wall a (hr a (by simp)) _ _⟩
  | cons r l ih =>
    intro p h
    rw [place, mem_cons] at h
    rcases h with rfl | h
    · exact ⟨hx.mono (Nat.le_add_right _ _), wall a (hr a (by simp)) _ _⟩
    · obtain ⟨hs,ht⟩ := ih (hx.add (hf a (by simp) r (by simp))) (!lo)
        (fun i hi => hr i (mem_cons_of_mem _ hi)) (fun i hi j hj =>
          hf i (mem_cons_of_mem _ hi) j (mem_cons_of_mem _ hj)) p h
      exact ⟨hs.mono (by rw [length_cons, Nat.mul_succ]; omega),ht⟩

/-- A uniform depth serves all gaps. The factor M is one for width and
the upper band endpoint for area. Precision p means ε is at least 2^(-p). -/
theorem depth_error {p : ℕ} {M ε : ℝ} (hMb : M ≤ 2^b)
    (hn : ((l.length-1 : ℕ) : ℝ) ≤ 2^b) (he : 1 ≤ ε*2^p) :
    M * (((l.length-1 : ℕ) : ℝ) * (2^b/2^(3*b+p))) ≤ ε := by
  rw [← mul_div_assoc, ← mul_div_assoc, div_le_iff₀ (by positivity)]
  calc
    _ ≤ 2^b * ((2:ℝ)^b * 2^b) := mul_le_mul hMb
      (mul_le_mul_of_nonneg_right hn (by positivity)) (by positivity) (by positivity)
    _ ≤ ε * 2^(3*b+p) := by
      have h := mul_le_mul_of_nonneg_right he (by positivity : 0 ≤ (2:ℝ)^(3*b))
      rw [pow_add]
      rw [one_mul, mul_assoc, mul_comm (2^p : ℝ)] at h
      rw [show 3*b = b+(b+b) by omega, pow_add, pow_add] at h ⊢
      exact h

/-- A common size bound for the width and all coordinates. -/
def sizeBound (b p n : ℕ) := (3*(b+b+1+(3*b+p))+3)*n

def SmallPacking (s : ℕ) (H W : ℝ) (l : List ℝ) : Prop :=
  ∃ ps : List Disk, ps.map Disk.r = l ∧
    (∀ d ∈ ps, d.InStrip H ∧ d.r ≤ d.x ∧ d.x+d.r ≤ W) ∧ ps.Pairwise Before ∧
    ∀ d ∈ ps, Encoded s d.x ∧ Encoded s d.y

theorem SmallPacking.fits {s : ℕ} {W : ℝ} (h : SmallPacking s H W l) : Fits H W l := by
  obtain ⟨ps,hr,hw,hs,_⟩ := h
  exact ⟨ps,hr,hw,hs⟩

private theorem small_packing (hH : Encoded b H) (hne : l ≠ []) (ht : Test H l)
    (hg : ∀ i ∈ l, Good H i) (hr : ∀ i ∈ l, Encoded b i)
    (hf : ∀ i ∈ l, ∀ j ∈ l, Encoded b (f i j)) (hm : Majorizes f H l) :
    SmallPacking ((3*b+3)*l.length) H (rawWidth f l) l := by
  cases l with
  | nil => contradiction
  | cons a l =>
    refine ⟨place f H a true a l, place_radii .., ?_, place_separated hg hm ht _ _, ?_⟩
    · intro d hd
      obtain ⟨hy,hl,hu⟩ := place_walls hg hm a true d hd
      exact ⟨hy,by linarith,by linarith⟩
    · intro d hd
      obtain ⟨hx,hy⟩ := place_size hH (hr a (by simp)) true hr hf d hd
      rw [length_cons, Nat.mul_succ]
      have hu : (b+1)*l.length ≤ (3*b+3)*l.length := Nat.mul_le_mul_right _ (by omega)
      exact ⟨hx.mono (by omega),hy.mono (by omega)⟩

variable {p : ℕ} {M ε : ℝ}

/-- The bisection enclosures for a prescribed order give a rational lower
bound and a feasible rational packing with explicit size bounds. -/
theorem width_with_size (hH : Encoded b H) (hne : l ≠ []) (ht : Test H l)
    (hg : ∀ i ∈ l, Good H i) (hr : ∀ i ∈ l, Encoded b i)
    (hn : ((l.length-1 : ℕ) : ℝ) ≤ 2^b) (hM : 0 ≤ M) (hMb : M ≤ 2^b)
    (he : 1 ≤ ε*2^p) :
    let s := sizeBound b p l.length
    ∃ v w : ℝ, Encoded s v ∧ Encoded s w ∧ SmallPacking s H w l ∧
      w ≤ 2*l.sum ∧ v ≤ width H l ∧ width H l ≤ w ∧ M*(w-v) ≤ ε := by
  let n := 3*b+p
  let k := b+b+1+n
  have aux (i j : ℝ) : ∃ u v : ℝ, i ∈ l → j ∈ l →
      Encoded k u ∧ Encoded k v ∧ u ≤ gap H i j ∧ gap H i j ≤ v ∧ v ≤ i+j ∧
        v-u ≤ (2:ℝ)^b/2^n := by
    by_cases hi : i ∈ l
    · by_cases hj : j ∈ l
      · obtain ⟨a,rfl⟩ := (hr i hi).rational
        obtain ⟨r,rfl⟩ := (hr j hj).rational
        obtain ⟨h,rfl⟩ := hH.rational
        exact ⟨_,_,fun _ _ => gap_certificate (hg _ hi) (hg _ hj) (hr _ hi) (hr _ hj) hH n⟩
      · exact ⟨0,0,fun _ h => (hj h).elim⟩
    · exact ⟨0,0,fun h => (hi h).elim⟩
  choose lo up h using aux
  have hk : b ≤ k := by unfold k; omega
  have sizes : ∀ i ∈ l, Encoded k i := fun i hi => (hr i hi).mono hk
  have lower := rawWidth_size (f := lo) sizes (fun i hi j hj => (h i j hi hj).1)
  have upper : ∀ i ∈ l, ∀ j ∈ l, Encoded k (up i j) :=
    fun i hi j hj => (h i j hi hj).2.1
  have covers (i) (hi : i ∈ l) (j) (hj : j ∈ l) := (h i j hi hj).2.2
  obtain ⟨hl,hu,hw⟩ := width_enclosure l (L := lo) (U := up) (δ := (2:ℝ)^b/2^n)
    (fun i hi j hj => ⟨(covers i hi j hj).1, (covers i hi j hj).2.1, (covers i hi j hj).2.2.2⟩)
  exact ⟨_,_,lower,rawWidth_size sizes upper,
    small_packing (hH.mono hk) hne ht hg sizes upper (fun i hi j hj => (covers i hi j hj).2.1),
    rawWidth_le (fun i hi j hj => (covers i hi j hj).2.2.1),hl,hu,
    (mul_le_mul_of_nonneg_left hw hM).trans (depth_error hMb hn he)⟩

/-- At a fixed height the lower bound from the odd-even order applies to
all packings, even if the centers were not given in horizontal order. -/
theorem optimal_width_with_size (hH : Encoded b H) (hne : l ≠ [])
    (hs : l.Pairwise (· ≤ ·)) (ht : Test H l) (hg : ∀ i ∈ l, Good H i)
    (hr : ∀ i ∈ l, Encoded b i) (hn : ((l.length-1 : ℕ) : ℝ) ≤ 2^b)
    (he : 1 ≤ ε*2^p) :
    let s := sizeBound b p l.length
    ∃ v w : ℝ, Encoded s v ∧ Encoded s w ∧ SmallPacking s H w (zigzag l) ∧
      w ≤ 2*l.sum ∧ w-v ≤ ε ∧
      ∀ W : ℝ, ∀ ps : List Disk, (ps.map Disk.r).Perm l →
        (∀ d ∈ ps, d.InStrip H ∧ d.r ≤ d.x ∧ d.x+d.r ≤ W) →
        ps.Pairwise (fun d e => (d.r+e.r)^2 ≤ (d.x-e.x)^2 + (d.y-e.y)^2) → v ≤ W := by
  have hz := zigzag_perm l
  have zn : zigzag l ≠ [] := by intro h; rw [h] at hz; exact hne hz.nil_eq.symm
  have nr : (((zigzag l).length-1 : ℕ) : ℝ) ≤ 2^b := by rwa [hz.length_eq]
  obtain ⟨v,w,sv,sw,hw,hc,hv,_,err⟩ := width_with_size hH zn (ht.perm hz)
    (fun i h => hg i (hz.subset h)) (fun i h => hr i (hz.subset h)) nr
    zero_le_one (one_le_pow₀ (by norm_num)) he
  rw [hz.length_eq] at sv sw hw
  rw [hz.sum_eq] at hc
  refine ⟨v,w,sv,sw,hw,hc,by simpa using err,?_⟩
  intro W ps hp hwall hsep
  obtain ⟨r,hperm,hfits⟩ := order_packing hwall hsep
  exact hv.trans ((optimal_strip hne hs hg hg ht le_rfl le_rfl).2
    ⟨r,hperm.trans hp,hfits⟩)

/-- Endpoint selection preserves polynomial size. Both objective values
use at most two more input factors, for height and the constant offset. -/
theorem area_with_size {A B C : ℝ} (hA : Encoded b A) (hB : Encoded b B) (hC : Encoded b C)
    (hne : l ≠ []) (hs : l.Pairwise (· ≤ ·))
    (ha : ∀ i ∈ l, Good A i) (hb : ∀ i ∈ l, Good B i)
    (ht : Test B l) (hab : A ≤ B) (hr : ∀ i ∈ l, Encoded b i)
    (hn : ((l.length-1 : ℕ) : ℝ) ≤ 2^b) (he : 1 ≤ ε*2^p) :
    let s := sizeBound b p l.length
    ∃ v H W : ℝ, (H = A ∨ H = B) ∧ Encoded s W ∧ SmallPacking s H W (zigzag l) ∧
      W ≤ 2*l.sum ∧ Encoded (b+s+b+1) v ∧ Encoded (b+s+b+1) (H*W-C) ∧
      (∀ h ∈ Set.Icc A B, ∀ w (r : List ℝ), r.Perm l → Fits h w r → v ≤ h*w - C) ∧
      H*W-C-v ≤ ε := by
  obtain ⟨i,hi⟩ := List.exists_mem_of_ne_nil l hne
  have h₀ := (ha i hi).height_pos.le
  have h₁ := h₀.trans hab
  have hz := zigzag_perm l
  have zn : zigzag l ≠ [] := by intro h; rw [h] at hz; exact hne hz.nil_eq.symm
  have nr : (((zigzag l).length-1 : ℕ) : ℝ) ≤ 2^b := by rwa [hz.length_eq]
  have zr := fun i h => hr i (hz.subset h)
  obtain ⟨x,v,sx,sv,hv,cv,hx,hx',ev⟩ := width_with_size hA zn ((ht.lower ha hb hab).perm hz)
    (fun i h => ha i (hz.subset h)) zr nr h₁ hB.le he
  obtain ⟨y,w,sy,sw,hw,cw,hy,hy',ew⟩ := width_with_size hB zn (ht.perm hz)
    (fun i h => hb i (hz.subset h)) zr nr h₁ hB.le he
  rw [hz.length_eq] at sx sy sv sw hv hw
  rw [hz.sum_eq] at cv cw
  obtain ⟨low,_,err⟩ := min_enclosure (ε := ε)
    ⟨mul_le_mul_of_nonneg_left hx h₀, mul_le_mul_of_nonneg_left hx' h₀,
      by rw [← mul_sub]; exact (mul_le_mul_of_nonneg_right hab
        (sub_nonneg.mpr (hx.trans hx'))).trans ev⟩
    ⟨mul_le_mul_of_nonneg_left hy h₁, mul_le_mul_of_nonneg_left hy' h₁,
      by rw [← mul_sub]; exact ew⟩ C
  let L := min (A*x) (B*y) - C
  have small : Encoded (b+sizeBound b p l.length+b+1) L := by
    unfold L
    rcases le_total (A*x) (B*y) with h|h
    · rw [min_eq_left h]
      exact (hA.mul sx).sub hC
    · rw [min_eq_right h]
      exact (hB.mul sy).sub hC
  have bound (h : ℝ) (hH : h ∈ Set.Icc A B) (u : ℝ) (r : List ℝ)
      (hp : r.Perm l) (hf : Fits h u r) : L ≤ h*u - C :=
    low.trans ((least_area hne hs ha hb ht hab C).2 ⟨h,hH,u,r,hp,hf,rfl⟩)
  rcases le_total (A*v) (B*w) with h|h
  · rw [min_eq_left h] at err
    exact ⟨L,A,v,Or.inl rfl,sv,hv,cv,small,(hA.mul sv).sub hC,bound,err⟩
  · rw [min_eq_right h] at err
    exact ⟨L,B,w,Or.inr rfl,sw,hw,cw,small,(hB.mul sw).sub hC,bound,err⟩

end Minlp.DiskOrders
