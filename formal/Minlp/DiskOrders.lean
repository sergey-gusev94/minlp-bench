module

public import Mathlib.Analysis.Real.Sqrt
public import Mathlib.Data.List.Perm.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination

@[expose] public section

/-!
# Unequal disks in a narrow strip

The opposite-wall gap and the order theorem of `narrow-strip-disk-orders`.
Lists keep multiplicities, so equal radii are allowed. A permutation of
radii specifies the order, with the labels of equal disks interchangeable.
-/

noncomputable section

namespace Minlp.DiskOrders

open Real List

/-- The strip contains the diameter and has height less than four radii. -/
def Good (H a : ℝ) : Prop := 2 * a ≤ H ∧ H < 4 * a

/-- Horizontal distance between adjacent centers in opposite-wall contact. -/
def gap (H a b : ℝ) : ℝ := √(H * (2 * (a + b) - H))

/-- End radii plus the successive gaps. Extending at the front replaces
the old first radius by the new first radius and one more gap. -/
def rawWidth (f : ℝ → ℝ → ℝ) : List ℝ → ℝ
  | [] => 0
  | [a] => 2 * a
  | a :: b :: l => a + f a b - b + rawWidth f (b :: l)

def width (H : ℝ) (l : List ℝ) : ℝ := rawWidth (gap H) l

theorem width_eq (H : ℝ) : width H = rawWidth (gap H) := rfl

/-- Split the sorted list into its odd and even positions. -/
def rays : List ℝ → List ℝ × List ℝ
  | [] => ([], [])
  | a :: l => (a :: (rays l).2, (rays l).1)

/-- The path left by deleting the dummy from the Supnick tour. -/
def zigzag (l : List ℝ) : List ℝ := (rays l).1.reverse ++ (rays l).2

variable {A B H a b c d : ℝ}

theorem Good.pos (ha : Good H a) : 0 < a := by linarith [ha.1, ha.2]

theorem Good.height_pos (ha : Good H a) : 0 < H := by linarith [ha.1, ha.pos]

theorem Good.between (ha : Good A a) (hb : Good B a) (hl : A ≤ H) (hr : H ≤ B) :
    Good H a :=
  ⟨ha.1.trans hl, hr.trans_lt hb.2⟩

theorem gap_comm (H a b : ℝ) : gap H a b = gap H b a := by
  rw [gap, gap, add_comm a b]

theorem gap_pos (ha : Good H a) (hb : Good H b) : 0 < gap H a b :=
  sqrt_pos.mpr (mul_pos ha.height_pos (by linarith [ha.2, hb.2]))

theorem gap_sq (ha : Good H a) (hb : Good H b) :
    gap H a b ^ 2 = H * (2 * (a + b) - H) :=
  sq_sqrt (mul_nonneg ha.height_pos.le (by linarith [ha.2, hb.2]))

theorem gap_le_sum (ha : Good H a) (hb : Good H b) : gap H a b ≤ a + b := by
  apply le_of_sq_le_sq _ (add_nonneg ha.pos.le hb.pos.le)
  rw [gap_sq ha hb]
  linarith [sq_nonneg (H - (a + b))]

theorem gap_antitone (ha : Good H a) (hb : Good H b) (ha' : Good B a) (hb' : Good B b)
    (h : H ≤ B) : gap B a b ≤ gap H a b := by
  apply le_of_sq_le_sq _ (gap_pos ha hb).le
  rw [gap_sq ha' hb', gap_sq ha hb]
  have := mul_nonneg (sub_nonneg.mpr h)
    (show 0 ≤ B + H - 2 * (a + b) by linarith [ha.1, hb.1])
  linarith

/-- Both wall edges of a disk move forward at each step. -/
theorem gap_diff (ha : Good H a) (hb : Good H b) : a - b ≤ gap H a b := by
  apply le_of_sq_le_sq _ (gap_pos ha hb).le
  rw [gap_sq ha hb]
  have h : 0 ≤ H - (a+b) := by linarith [ha.1, hb.1]
  have hx : (H - (a+b)) ^ 2 ≤ (2*a) * (2*b) := by
    rw [sq]
    apply mul_le_mul _ _ h (by linarith [ha.pos]) <;> linarith [ha.2, hb.2]
  linarith

/-! ## Gap inequalities including the wall clearances -/

/-- Changing a radius increases its gap by at least the radius increment.
This is the Monge comparison with a wall edge. -/
theorem gap_slope (ha : Good H a) (hb : Good H b) (hc : Good H c) (hab : a ≤ b) :
    b - a ≤ gap H b c - gap H a c := by
  apply le_of_mul_le_mul_left _ (add_pos (gap_pos hb hc) (gap_pos ha hc))
  have hsum : gap H b c + gap H a c ≤ 2 * H := by
    linarith [gap_le_sum hb hc, gap_le_sum ha hc, ha.1, hb.1, hc.1]
  linarith only [mul_le_mul_of_nonneg_right hsum (sub_nonneg.mpr hab),
    gap_sq hb hc, gap_sq ha hc]

private theorem gap_incr (ha : Good H a) (hb : Good H b) (hc : Good H c) (hab : a ≤ b) :
    gap H a c ≤ gap H b c := by linarith [gap_slope ha hb hc hab]

/-- The Monge inequality follows by comparing two differences of squares. -/
theorem gap_monge (ha : Good H a) (hb : Good H b) (hc : Good H c) (hd : Good H d)
    (hab : a ≤ b) (hcd : c ≤ d) :
    gap H a c + gap H b d ≤ gap H a d + gap H b c := by
  have h₁ := gap_incr hc hd ha hcd
  have h₂ := gap_incr hc hd hb hcd
  rw [gap_comm H c, gap_comm H d] at h₁ h₂
  have h := mul_le_mul_of_nonneg_right (add_le_add h₂ h₁)
    (sub_nonneg.mpr (gap_incr ha hb hd hab))
  have hle : gap H b d - gap H a d ≤ gap H b c - gap H a c := by
    apply le_of_mul_le_mul_left _ (add_pos (gap_pos hb hc) (gap_pos ha hc))
    linarith only [h, gap_sq hb hc, gap_sq ha hc, gap_sq hb hd, gap_sq ha hd]
  linarith

/-! ## Optimal permutation

Deleting the smallest disk from any path joins its neighbors. The increase
in width when inserting it back is smallest between the two smallest
remaining radii. The recursive odd/even path has those two radii adjacent.
-/

theorem zigzag_perm (l : List ℝ) : (zigzag l).Perm l := by
  unfold zigzag
  refine ((reverse_perm _).append_right _).trans ?_
  induction l with
  | nil => exact .refl _
  | cons x l ih =>
    simp only [rays, cons_append]
    exact .cons _ (perm_append_comm.trans ih)

private def link (H : ℝ) : List ℝ → List ℝ → ℝ
  | a :: _, b :: _ => gap H a b - a - b
  | _, _ => 0

private lemma link_comm (H : ℝ) (l r : List ℝ) : link H l r = link H r l := by
  cases l with
  | nil => cases r <;> rfl
  | cons a l =>
    cases r with
    | nil => rfl
    | cons b r => simp only [link, gap_comm H a b]; ring

private lemma width_cons (H x : ℝ) (l : List ℝ) :
    width H (x :: l) = 2*x + width H l + link H [x] l := by
  cases l <;> simp only [width, rawWidth, link] <;> ring

private lemma width_join (H : ℝ) (l r : List ℝ) :
    width H (l.reverse ++ r) = width H l + width H r + link H l r := by
  induction l generalizing r with
  | nil => cases r <;> simp [width, rawWidth, link]
  | cons x l ih =>
    rw [reverse_cons, append_assoc, singleton_append, ih,
      width_cons H x l, width_cons H x r, link_comm H [x] l]
    cases l <;> cases r <;> simp only [link] <;> ring

private def insertion (H x : ℝ) (l r : List ℝ) : ℝ :=
  2*x + link H [x] l + link H [x] r - link H l r

private lemma width_insert (H x : ℝ) (l r : List ℝ) :
    width H (l.reverse ++ x :: r) = width H (l.reverse ++ r) + insertion H x l r := by
  rw [width_join, width_join, width_cons H x r, insertion, link_comm H [x] l]
  cases l <;> cases r <;> simp only [link] <;> ring

private lemma zigzag_cons (H x : ℝ) (l : List ℝ) :
    width H (zigzag (x :: l)) =
      width H (zigzag l) + insertion H x (rays l).1 (rays l).2 := by
  simp only [zigzag, rays, reverse_cons, append_assoc, singleton_append]
  rw [width_insert, width_join, width_join, insertion, insertion, link_comm H (rays l).2]
  ring

private def extra (H x a b : ℝ) := gap H x a + gap H x b - gap H a b

private lemma extra_comm (H x a b : ℝ) : extra H x a b = extra H x b a := by
  simp only [extra, gap_comm H a b]
  ring

private lemma extra_mono {x : ℝ} (hx : Good H x) (ha : Good H a) (hb : Good H b)
    (hc : Good H c) (hd : Good H d) (hxb : x ≤ b) (hxc : x ≤ c)
    (hac : a ≤ c) (hbd : b ≤ d) : extra H x a b ≤ extra H x c d := by
  have h := gap_monge hx hb ha hc hxb hac
  rw [gap_comm H b a, gap_comm H b c] at h
  unfold extra
  linarith only [h, gap_monge hx hc hb hd hxc hbd]

private lemma extra_end {x : ℝ} (hx : Good H x) (ha : Good H a) (hb : Good H b)
    (hc : Good H c) (hxa : x ≤ a) (hac : a ≤ c) :
    extra H x a b ≤ x + gap H x c - c := by
  have h := gap_slope ha hc hx hac
  rw [gap_comm H a x, gap_comm H c x] at h
  unfold extra
  linarith only [h, gap_slope hx ha hb hxa]

private theorem smallest_two {l r : List ℝ} (hs : (a :: b :: l).Pairwise (· ≤ ·))
    (hp : (c :: d :: r).Perm (a :: b :: l)) :
    (a ≤ c ∧ b ≤ d) ∨ (a ≤ d ∧ b ≤ c) := by
  have ha (i) (hi : i ∈ a :: b :: l) : a ≤ i :=
    (mem_cons.mp hi).elim (fun he ↦ he.ge) ((pairwise_cons.mp hs).1 i)
  have hb (i) (hi : i ∈ b :: l) : b ≤ i :=
    (mem_cons.mp hi).elim (fun he ↦ he.ge) ((pairwise_cons.mp (pairwise_cons.mp hs).2).1 i)
  rcases mem_cons.mp (hp.subset (mem_cons_self ..)) with rfl | hc
  · exact Or.inl ⟨le_rfl, hb d (hp.cons_inv.subset (mem_cons_self ..))⟩
  · exact Or.inr ⟨ha d (hp.subset (by simp)), hb c hc⟩

private lemma insertion_min {x : ℝ} {s l r : List ℝ}
    (hs : (x :: s).Pairwise (· ≤ ·)) (hg : ∀ i ∈ x :: s, Good H i)
    (hp : (l ++ r).Perm s) :
    insertion H x (rays s).1 (rays s).2 ≤ insertion H x l r := by
  cases s with
  | nil =>
    obtain ⟨rfl, rfl⟩ := append_eq_nil_iff.mp hp.eq_nil
    exact le_rfl
  | cons a s =>
    cases s with
    | nil =>
      have h := hp.eq_singleton
      cases l <;> simp at h
      · subst r; simp [insertion, rays, link, sub_eq_add_neg]
      · obtain ⟨rfl, rfl, rfl⟩ := h
        exact le_rfl
    | cons b s =>
      have hx := hg x (by simp)
      have ha := hg a (by simp)
      have hb := hg b (by simp)
      obtain ⟨lower, hs'⟩ := pairwise_cons.mp hs
      have hxa := lower a (by simp)
      have hxb := lower b (by simp)
      have get (u) (hu : u ∈ l ++ r) : Good H u ∧ a ≤ u := by
        have hu' := hp.subset hu
        refine ⟨hg u (mem_cons_of_mem _ hu'), ?_⟩
        rcases mem_cons.mp hu' with rfl | h
        · exact le_rfl
        · exact (pairwise_cons.mp hs').1 u h
      have hrays : insertion H x (rays (a :: b :: s)).1 (rays (a :: b :: s)).2 =
          extra H x a b := by simp only [insertion, rays, link, extra]; ring
      rw [hrays]
      cases l with
      | nil =>
        cases r with
        | nil => exact (not_perm_nil_cons _ _ hp).elim
        | cons c r =>
          obtain ⟨hc, hac⟩ := get c (by simp)
          refine (extra_end hx ha hb hc hxa hac).trans_eq ?_
          simp only [insertion, link]
          ring
      | cons c l =>
        obtain ⟨hc, hac⟩ := get c (by simp)
        cases r with
        | nil =>
          refine (extra_end hx ha hb hc hxa hac).trans_eq ?_
          simp only [insertion, link]
          ring
        | cons d r =>
          obtain ⟨hd, had⟩ := get d (by simp)
          have hperm : (c :: d :: (l ++ r)).Perm (a :: b :: s) :=
            ((perm_middle.symm).cons c).trans hp
          suffices extra H x a b ≤ extra H x c d by
            refine this.trans_eq ?_
            simp only [insertion, link, extra]
            ring
          rcases smallest_two hs' hperm with h | h
          · exact extra_mono hx ha hb hc hd hxb (hxa.trans hac) h.1 h.2
          · rw [extra_comm H x c d]
            exact extra_mono hx ha hb hd hc hxb (hxa.trans had) h.1 h.2

/-- The same odd/even order minimizes the width expression at every admissible
height. This comparison itself does not require the triple test. -/
theorem zigzag_optimal {s p : List ℝ} (hs : s.Pairwise (· ≤ ·)) (hg : ∀ i ∈ s, Good H i)
    (hp : p.Perm s) : width H (zigzag s) ≤ width H p := by
  induction s generalizing p with
  | nil => rw [hp.eq_nil]; exact le_rfl
  | cons x s ih =>
    obtain ⟨l,r,rfl⟩ := mem_iff_append.mp (hp.symm.subset (mem_cons_self ..))
    have hrest : (l ++ r).Perm s := (perm_middle.symm.trans hp).cons_inv
    have h := insertion_min (l := l.reverse) hs hg (((reverse_perm _).append_right _).trans hrest)
    rw [zigzag_cons]
    have hi := ih (pairwise_cons.mp hs).2 (fun i hi ↦ hg i (mem_cons_of_mem _ hi)) hrest
    have he := width_insert H x l.reverse r
    rw [reverse_reverse] at he
    rw [he]
    exact add_le_add hi h

/-! ## Ordered geometry and attainment -/

/-- The triple test ranges over three different positions of the input list. -/
def Test (H : ℝ) (l : List ℝ) : Prop :=
  ∀ a b c t, (a :: b :: c :: t).Perm l → a + c ≤ gap H a b + gap H b c

theorem Test.perm {l p : List ℝ} (ht : Test H l) (hp : p.Perm l) : Test H p :=
  fun a b c t h ↦ ht a b c t (h.trans hp)

theorem Test.tail {l : List ℝ} (ht : Test H (a :: l)) : Test H l := by
  intro u v w t h
  have move : (u :: v :: w :: a :: t).Perm (a :: u :: v :: w :: t) :=
    perm_middle (l₁ := [u,v,w])
  exact ht _ _ _ _ (move.trans (h.cons a))

/-- Checking the test at the upper height suffices. -/
theorem Test.lower {l : List ℝ} (ht : Test B l) (hg : ∀ i ∈ l, Good H i)
    (hb : ∀ i ∈ l, Good B i) (h : H ≤ B) : Test H l := by
  intro i j k t p
  have hi : i ∈ l := p.subset (by simp)
  have hj : j ∈ l := p.subset (by simp)
  have hk : k ∈ l := p.subset (by simp)
  exact (ht _ _ _ _ p).trans (add_le_add
    (gap_antitone (hg _ hi) (hg _ hj) (hb _ hi) (hb _ hj) h)
    (gap_antitone (hg _ hj) (hg _ hk) (hb _ hj) (hb _ hk) h))

structure Disk where
  r : ℝ
  x : ℝ
  y : ℝ

def Disk.InStrip (H : ℝ) (p : Disk) : Prop := p.r ≤ p.y ∧ p.y ≤ H - p.r

def Before (p q : Disk) : Prop :=
  p.x ≤ q.x ∧ (p.r + q.r) ^ 2 ≤ (p.x - q.x) ^ 2 + (p.y - q.y) ^ 2

/-- Centers in left-to-right order, with both wall clearances and all
pairwise squared-distance constraints. -/
def Fits (H W : ℝ) (l : List ℝ) : Prop :=
  ∃ ps : List Disk, ps.map Disk.r = l ∧
    (∀ p ∈ ps, p.InStrip H ∧ p.r ≤ p.x ∧ p.x + p.r ≤ W) ∧ ps.Pairwise Before

theorem gap_necessary {p q : Disk} (hp : p.InStrip H) (hq : q.InStrip H) (h : Before p q) :
    gap H p.r q.r ≤ q.x - p.x := by
  have hs := sq_le_sq' (a := p.y - q.y) (b := H - (p.r + q.r))
    (by linarith [hp.1, hq.2]) (by linarith [hp.2, hq.1])
  exact (sqrt_le_left (sub_nonneg.mpr h.1)).mpr (by linarith only [hs, h.2])

private lemma suffix_lower {W : ℝ} {p : Disk} {ps : List Disk}
    (inside : ∀ q ∈ p :: ps, q.InStrip H ∧ q.r ≤ q.x ∧ q.x + q.r ≤ W)
    (ordered : (p :: ps).Pairwise Before) :
    p.x - p.r + width H ((p :: ps).map Disk.r) ≤ W := by
  induction ps generalizing p with
  | nil =>
    simp only [map_cons, map_nil, width, rawWidth]
    linarith [(inside p (by simp)).2.2]
  | cons q ps ih =>
    have h := ih (p := q) (fun t ht ↦ inside t (mem_cons_of_mem _ ht))
      (pairwise_cons.mp ordered).2
    have hgap := gap_necessary (inside p (by simp)).1 (inside q (by simp)).1
      ((pairwise_cons.mp ordered).1 q (by simp))
    simp only [map_cons, width, rawWidth] at h ⊢
    linarith only [h,hgap]

/-- End clearances and the consecutive contacts lower-bound every packing. -/
theorem Fits.lower {W : ℝ} {l : List ℝ} (pack : Fits H W l) (hne : l ≠ []) : width H l ≤ W := by
  obtain ⟨ps, rfl, h, ho⟩ := pack
  cases ps with
  | nil => exact (hne rfl).elim
  | cons p ps => linarith only [suffix_lower h ho, (h p (by simp)).2.1]

/-- The Boolean selects the lower or upper wall. -/
def contact (H x : ℝ) (lo : Bool) (a : ℝ) : Disk :=
  ⟨a, x, if lo then a else H-a⟩

def place (f : ℝ → ℝ → ℝ) (H x : ℝ) (lo : Bool) (a : ℝ) : List ℝ → List Disk
  | [] => [contact H x lo a]
  | b :: l => contact H x lo a :: place f H (x + f a b) (!lo) b l

variable {f : ℝ → ℝ → ℝ} {l : List ℝ} {x : ℝ} {lo : Bool}

theorem place_radii (f : ℝ → ℝ → ℝ) (H x : ℝ) (lo : Bool) (a : ℝ) (l : List ℝ) :
    (place f H x lo a l).map Disk.r = a :: l := by
  induction l generalizing x lo a with
  | nil => rfl
  | cons b l ih => rw [place, map_cons, ih]; rfl

theorem contact_mem (f : ℝ → ℝ → ℝ) (H x : ℝ) (lo : Bool) (a : ℝ) (l : List ℝ) :
    contact H x lo a ∈ place f H x lo a l := by
  cases l <;> rw [place] <;> exact mem_cons_self ..

/-- Gaps may be rounded upwards. -/
def Majorizes (f : ℝ → ℝ → ℝ) (H : ℝ) (l : List ℝ) : Prop :=
  ∀ i ∈ l, ∀ j ∈ l, gap H i j ≤ f i j

theorem Majorizes.tail (hf : Majorizes f H (a :: l)) : Majorizes f H l :=
  fun i h j k ↦ hf i (mem_cons_of_mem _ h) j (mem_cons_of_mem _ k)

private lemma singleton_wall (ha : Good H a) (x : ℝ) (lo : Bool) :
    (contact H x lo a).InStrip H := by
  cases lo <;> simp [contact, Disk.InStrip] <;> linarith [ha.1]

theorem place_walls (hg : ∀ i ∈ a :: l, Good H i) (hf : Majorizes f H (a :: l))
    (x : ℝ) (lo : Bool) (p : Disk) (hp : p ∈ place f H x lo a l) :
    p.InStrip H ∧ x - a ≤ p.x - p.r ∧ p.x + p.r ≤ x - a + rawWidth f (a :: l) := by
  induction l generalizing a x lo p with
  | nil =>
    rw [place, mem_singleton] at hp
    subst p
    refine ⟨singleton_wall (hg a (by simp)) _ _, le_rfl, ?_⟩
    simp only [contact, rawWidth]
    linarith
  | cons b l ih =>
    have ha := hg a (by simp)
    have hb := hg b (by simp)
    have hab := hf a (by simp) b (by simp)
    have hg' : ∀ i ∈ b :: l, Good H i := fun i h ↦ hg i (mem_cons_of_mem _ h)
    have hba := gap_diff hb ha
    rw [gap_comm H b a] at hba
    rw [place, mem_cons] at hp
    rw [rawWidth]
    rcases hp with rfl | hp
    · have h := ih hg' hf.tail (x + f a b) (!lo) _ (contact_mem ..)
      refine ⟨singleton_wall ha _ _, le_rfl, ?_⟩
      simp only [contact] at h ⊢
      linarith only [h.2.2, gap_diff ha hb, hab]
    · obtain ⟨hy, hl, hr⟩ := ih hg' hf.tail (x + f a b) (!lo) p hp
      exact ⟨hy, by linarith, by linarith⟩

private lemma contact_pair (ha : Good H a) (hb : Good H b) (h : gap H a b ≤ f a b)
    (x : ℝ) (lo : Bool) :
    Before (contact H x lo a) (contact H (x + f a b) (!lo) b) := by
  have hsq := pow_le_pow_left₀ (gap_pos ha hb).le h 2
  rw [gap_sq ha hb] at hsq
  have hf := (gap_pos ha hb).le.trans h
  cases lo <;> simp [Before, contact] <;> constructor <;> linarith

private lemma horizontal_pair {p q : Disk} (hp : 0 < p.r) (hq : 0 < q.r)
    (h : p.x + p.r ≤ q.x - q.r) : Before p q := by
  have h' : p.r + q.r ≤ q.x - p.x := by linarith
  refine ⟨by linarith, ?_⟩
  rw [sub_sq_comm p.x q.x]
  exact (pow_le_pow_left₀ (add_pos hp hq).le h' 2).trans (le_add_of_nonneg_right (sq_nonneg _))

/-- The triple condition gives horizontal clearance to the second successor.
Every later left edge is at least that far from the initial center. -/
theorem place_separated (hg : ∀ i ∈ a :: l, Good H i) (hf : Majorizes f H (a :: l))
    (ht : Test H (a :: l)) (x : ℝ) (lo : Bool) :
    (place f H x lo a l).Pairwise Before := by
  induction l generalizing a x lo with
  | nil => simp [place]
  | cons b l ih =>
    have ha := hg a (by simp)
    have hb := hg b (by simp)
    have hab := hf a (by simp) b (by simp)
    have hg' : ∀ i ∈ b :: l, Good H i := fun i h ↦ hg i (mem_cons_of_mem _ h)
    rw [place, pairwise_cons]
    refine ⟨?_, ih hg' hf.tail ht.tail _ _⟩
    intro p hp
    cases l with
    | nil =>
      rw [place, mem_singleton] at hp
      subst p
      exact contact_pair ha hb hab _ _
    | cons c t =>
      rw [place, mem_cons] at hp
      rcases hp with rfl | hp
      · exact contact_pair ha hb hab _ _
      have hgap := ht a b c t (.refl _)
      have hbc := hf b (by simp) c (by simp)
      have hg'' : ∀ i ∈ c :: t, Good H i := fun i h ↦ hg' i (mem_cons_of_mem _ h)
      have hp' : p.r ∈ c :: t := by
        rw [← place_radii f H (x + f a b + f b c) (!(!lo)) c t]
        exact mem_map_of_mem hp
      have hw := place_walls hg'' hf.tail.tail _ _ p hp
      refine horizontal_pair ha.pos (hg'' _ hp').pos ?_
      simp only [contact]
      linarith only [hgap, hab, hbc, hw.2.1]

/-- Upward-rounded gaps give feasible placements at their computed widths. -/
theorem fits_rawWidth (hne : l ≠ []) (hg : ∀ i ∈ l, Good H i)
    (ht : Test H l) (hf : Majorizes f H l) : Fits H (rawWidth f l) l := by
  cases l with
  | nil => contradiction
  | cons a l =>
    refine ⟨place f H a true a l, place_radii .., ?_, place_separated hg hf ht _ _⟩
    intro p hp
    obtain ⟨hy, hl, hr⟩ := place_walls hg hf a true p hp
    exact ⟨hy, by linarith, by linarith⟩

/-- Exact width for a fixed left-to-right order. -/
theorem least_width (hne : l ≠ []) (hg : ∀ i ∈ l, Good H i) (ht : Test H l) :
    IsLeast {W : ℝ | Fits H W l} (width H l) :=
  ⟨fits_rawWidth hne hg ht (fun _ _ _ _ ↦ le_rfl), fun _ p ↦ Fits.lower p hne⟩

/-- The odd/even order attains the smallest width over all labeled orders.
One test at B gives optimality throughout the whole band. -/
theorem optimal_strip (hne : l ≠ []) (hs : l.Pairwise (· ≤ ·))
    (ha : ∀ i ∈ l, Good A i) (hb : ∀ i ∈ l, Good B i)
    (ht : Test B l) (hl : A ≤ H) (hr : H ≤ B) :
    IsLeast {W : ℝ | ∃ p, p.Perm l ∧ Fits H W p} (width H (zigzag l)) := by
  have hg (i) (hi : i ∈ l) := (ha i hi).between (hb i hi) hl hr
  have not_nil (p : List ℝ) (hp : p.Perm l) : p ≠ [] := by
    rintro rfl
    exact hne hp.nil_eq.symm
  have hz := zigzag_perm l
  refine ⟨⟨zigzag l, hz, (least_width (not_nil _ hz) (fun i h ↦ hg i (hz.subset h))
    ((ht.lower hg hb hr).perm hz)).1⟩, ?_⟩
  rintro W ⟨p,hp,hfit⟩
  exact (zigzag_optimal hs hg hp).trans (hfit.lower (not_nil _ hp))

/-- The natural upper bound is preserved when each gap enclosure stops
at the sum of its radii. -/
theorem rawWidth_le (hf : ∀ i ∈ l, ∀ j ∈ l, f i j ≤ i + j) :
    rawWidth f l ≤ 2 * l.sum := by
  induction l with
  | nil => simp [rawWidth]
  | cons a l ih =>
    cases l with
    | nil => simp [rawWidth]
    | cons b l =>
      have h := ih (fun i hi j hj ↦ hf i (mem_cons_of_mem _ hi) j (mem_cons_of_mem _ hj))
      rw [rawWidth, sum_cons]
      linarith only [h, hf a (by simp) b (by simp)]

theorem Fits.diameter_le {W : ℝ} (pack : Fits H W l) (ha : a ∈ l) : 2*a ≤ W := by
  obtain ⟨ps, rfl, h, _⟩ := pack
  obtain ⟨p, hp, rfl⟩ := mem_map.mp ha
  linarith [(h p hp).2.1, (h p hp).2.2]

/-- For fixed middle radius, increasing either end can only increase
the slack of a pair of successive contacts. -/
private lemma raise_ends {u v x y : ℝ} (ha : Good H a)
    (hu : Good H u) (hv : Good H v) (hx : Good H x) (hy : Good H y)
    (hu' : u ≤ x) (hv' : v ≤ y) (h : u + v ≤ gap H u a + gap H v a) :
    x + y ≤ gap H x a + gap H y a := by
  linarith only [h, gap_slope hu hx ha hu', gap_slope hv hy ha hv']

/-- Test all distinct triples by putting the smallest disk between
the second and third smallest. This works with equal radii. -/
theorem test_iff (hs : (a :: b :: c :: l).Pairwise (· ≤ ·))
    (hg : ∀ i ∈ a :: b :: c :: l, Good H i) :
    Test H (a :: b :: c :: l) ↔ b + c ≤ gap H a b + gap H a c := by
  constructor
  · intro h
    rw [gap_comm H a b]
    exact h b a c l (.swap _ _ _)
  intro h x y z t hp
  rw [gap_comm H a b, gap_comm H a c] at h
  have ha := hg a (by simp)
  have hb := hg b (by simp)
  have hc := hg c (by simp)
  have hx := hg x (hp.subset (by simp))
  have hy := hg y (hp.subset (by simp))
  have hz := hg z (hp.subset (by simp))
  have hay : a ≤ y := by
    rcases mem_cons.mp (hp.subset (show y ∈ x :: y :: z :: t by simp)) with heq | hy'
    · exact heq.ge
    · exact (pairwise_cons.mp hs).1 _ hy'
  have pairs (u v : ℝ) (hu : Good H u) (hv : Good H v) {s : List ℝ}
      (p : (u :: v :: s).Perm (b :: c :: l)) : u + v ≤ gap H u a + gap H v a := by
    rcases smallest_two (pairwise_cons.mp hs).2 p with h' | h'
    · exact raise_ends ha hb hc hu hv h'.1 h'.2 h
    · linarith only [raise_ends ha hb hc hv hu h'.1 h'.2 h]
  by_cases hxa : x = a
  · subst x
    have h' := pairs y z hy hz hp.cons_inv
    rw [gap_comm H a y]
    have hz' := gap_incr ha hy hz hay
    rw [gap_comm H a z] at hz'
    linarith only [hay,h',hz']
  have hp' : (x :: z :: y :: t).Perm (a :: b :: c :: l) :=
    ((Perm.swap _ _ _).cons x).trans hp
  by_cases hza : z = a
  · subst z
    have hp'' : (a :: x :: y :: t).Perm (a :: b :: c :: l) := (Perm.swap _ _ _).trans hp'
    have h' := pairs x y hx hy hp''.cons_inv
    have hx' := gap_incr ha hy hx hay
    rw [gap_comm H a x, gap_comm H y x] at hx'
    linarith only [hay,h',hx']
  have htail : a ∈ y :: t := by
    have h₀ := hp'.symm.subset (show a ∈ a :: b :: c :: l by simp)
    simpa only [mem_cons, Ne.symm hxa, Ne.symm hza, false_or] using h₀
  obtain ⟨u,v,heq⟩ := mem_iff_append.mp htail
  rw [heq] at hp'
  have move : (x :: z :: (u ++ a :: v)).Perm (a :: x :: z :: (u ++ v)) :=
    perm_middle (l₁ := x :: z :: u)
  have h' := pairs x z hx hz (move.symm.trans hp').cons_inv
  have hx' := gap_incr ha hy hx hay
  have hz' := gap_incr ha hy hz hay
  rw [gap_comm H a x, gap_comm H y x] at hx'
  rw [gap_comm H a z] at hz'
  linarith only [hx',hz',h']

end Minlp.DiskOrders
