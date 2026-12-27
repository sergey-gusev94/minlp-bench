module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Data.Finset.Prod
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Low-energy moves in bipartite balance systems

See `report/topics/finite-energy-cover/method.tex`. Cells in a finite set
are the edges of a simple bipartite graph. Each used row and column of a
balanced displacement has at least two nonzeros. With fewer than six cells
this forces a full two-by-two rectangle.
-/

noncomputable section
namespace Minlp.EnergyCycle
open Finset
open scoped Classical

variable {U V : Type*} {E : Finset (U × V)} {h : U × V → ℤ}

/-- The displacement is zero off the graph. -/
structure Balanced (E : Finset (U × V)) (h : U × V → ℤ) : Prop where
  outside : ∀ e, e ∉ E → h e = 0
  rows : ∀ i, ∑ e ∈ E with e.1 = i, h e = 0
  cols : ∀ j, ∑ e ∈ E with e.2 = j, h e = 0

def support (E : Finset (U × V)) (h : U × V → ℤ) := E.filter fun e => h e ≠ 0

theorem Balanced.supported (bh : Balanced E h) :
    Balanced (support E h) h := by
  constructor
  · intro e he
    by_contra ne
    have hm : e ∈ E := by_contra fun hm => ne (bh.outside e hm)
    exact he (mem_filter.mpr ⟨hm,ne⟩)
  · intro i
    rw [← bh.rows i]
    apply sum_subset (filter_subset_filter _ (filter_subset _ _))
    intro e he hf
    by_contra ne
    exact hf (mem_filter.mpr ⟨mem_filter.mpr ⟨(mem_filter.mp he).1,ne⟩,(mem_filter.mp he).2⟩)
  · intro j
    rw [← bh.cols j]
    apply sum_subset (filter_subset_filter _ (filter_subset _ _))
    intro e he hf
    by_contra ne
    exact hf (mem_filter.mpr ⟨mem_filter.mpr ⟨(mem_filter.mp he).1,ne⟩,(mem_filter.mp he).2⟩)

private theorem degrees {I J : Type*} {s : Finset I} {g : I → ℤ}
    (a : I → J) (hn : ∀ e ∈ s, g e ≠ 0)
    (hb : ∀ i, ∑ e ∈ s with a e = i, g e = 0) :
    2 * (s.image a).card ≤ s.card := by
  have hm : Set.MapsTo a (s : Set I) (s.image a) := fun e he => mem_image_of_mem _ he
  conv => rhs; rw [card_eq_sum_card_fiberwise hm]
  rw [mul_comm, ← Nat.nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun i hi => ?_
  obtain ⟨e, he, eq⟩ := mem_image.mp hi
  have em : e ∈ s.filter (fun x => a x = i) := mem_filter.mpr ⟨he,eq⟩
  by_contra! small
  have one : (s.filter fun x => a x = i) = {e} :=
    (eq_of_subset_of_card_le (singleton_subset_iff.mpr em) (by rw [card_singleton]; omega)).symm
  exact hn e he (by simpa only [one, sum_singleton] using hb i)

/-- A nonempty balanced support with at most five edges is a rectangle. -/
theorem rectangle (bh : Balanced E h) (ne : (support E h).Nonempty)
    (small : (support E h).card < 6) :
    ∃ u v : U, ∃ k l : V, u ≠ v ∧ k ≠ l ∧ support E h = ({u,v} : Finset U) ×ˢ {k,l} := by
  let s := support E h
  have hn : ∀ e ∈ s, h e ≠ 0 := fun _ he => (mem_filter.mp he).2
  have a := degrees Prod.fst hn bh.supported.rows
  have b := degrees Prod.snd hn bh.supported.cols
  have sub : s ⊆ (s.image Prod.fst) ×ˢ (s.image Prod.snd) :=
    fun _ he => mem_product.mpr ⟨mem_image_of_mem _ he, mem_image_of_mem _ he⟩
  have ab := card_le_card sub
  rw [card_product] at ab
  have pos : 0 < s.card := card_pos.mpr ne
  change s.card < 6 at small
  have ha : (s.image Prod.fst).card = 2 := by
    by_contra h'
    have t := Nat.mul_le_mul_right (s.image Prod.snd).card
      (show (s.image Prod.fst).card ≤ 1 by omega)
    rw [one_mul] at t
    omega
  rw [ha] at ab a
  have hb : (s.image Prod.snd).card = 2 := by omega
  obtain ⟨u,v,hu,hrow⟩ := card_eq_two.mp ha
  obtain ⟨k,l,hk,hcol⟩ := card_eq_two.mp hb
  refine ⟨u,v,k,l,hu,hk,?_⟩
  rw [← hrow, ← hcol]
  exact eq_of_subset_of_card_le sub (by rw [card_product, ha, hb]; exact a)

def energy (E : Finset (U × V)) (w : U × V → ℝ) (h : U × V → ℤ) :=
  ∑ e ∈ E, w e * (h e : ℝ)^2

/-- Equivalent to being below both thresholds, with no condition
for a cardinality exceeding the number of available edges. -/
structure Below (E : Finset (U × V)) (w : U × V → ℝ) (B : ℝ) : Prop where
  nonneg : 0 ≤ B
  weights : ∀ e ∈ E, 0 ≤ w e
  six : ∀ s ⊆ E, s.card = 6 → B < ∑ e ∈ s, w e
  four : ∀ s ⊆ E, s.card = 4 → B < 4 * ∑ e ∈ s, w e

variable {w : U × V → ℝ} {B : ℝ}

private theorem small_support (low : Below E w B) (fit : energy E w h ≤ B) :
    (support E h).card < 6 := by
  by_contra! large
  obtain ⟨t, sub, size⟩ := exists_subset_card_eq large
  have he : t ⊆ E := sub.trans (filter_subset _ _)
  apply (low.six t he size).not_ge
  calc
    _ ≤ ∑ e ∈ t, w e * (h e : ℝ)^2 := by
      apply sum_le_sum
      intro e et
      have e1 : 1 ≤ |(h e : ℝ)| := by exact_mod_cast Int.one_le_abs (mem_filter.mp (sub et)).2
      have hpow := one_le_pow₀ e1 (n := 2)
      rw [sq_abs] at hpow
      exact le_mul_of_one_le_right (low.weights e (he et)) hpow
    _ ≤ energy E w h :=
      sum_le_sum_of_subset_of_nonneg he fun i hi _ => mul_nonneg (low.weights i hi) (sq_nonneg _)
    _ ≤ B := fit

def signPair {I : Type*} (u v i : I) : ℤ :=
  if i = u then 1 else if i = v then -1 else 0

def move (u v : U) (k l : V) (e : U × V) : ℤ :=
  signPair u v e.1 * signPair k l e.2

variable {u v : U} {k l : V}

theorem outside_move {e : U × V} (he : e ∉ ({u,v} : Finset U) ×ˢ {k,l}) :
    move u v k l e = 0 := by
  simp only [mem_product, mem_insert, mem_singleton] at he
  unfold move signPair
  split_ifs <;> simp <;> tauto

theorem sum_rectangle {M : Type*} [AddCommMonoid M] (f : U × V → M)
    (hu : u ≠ v) (hk : k ≠ l) :
    ∑ e ∈ ({u,v} : Finset U) ×ˢ {k,l}, f e =
      f (u,k) + f (u,l) + (f (v,k) + f (v,l)) := by
  rw [sum_product]
  simp [hu,hk]

private theorem signs (bh : Balanced E h) (hu : u ≠ v) (hk : k ≠ l)
    (rect : support E h = ({u,v} : Finset U) ×ˢ {k,l}) :
    h (u,l) = -h (u,k) ∧ h (v,k) = -h (u,k) ∧ h (v,l) = h (u,k) := by
  have row := bh.supported.rows u
  have left := bh.supported.cols k
  have right := bh.supported.cols l
  simp only [rect, sum_filter, sum_rectangle _ hu hk] at row left right
  simp [hu.symm,hk,hk.symm] at row left right
  omega

def charge (w : U × V → ℝ) (u v : U) (k : V) := w (u,k) + w (v,k)

private theorem magnitude (bh : Balanced E h) (low : Below E w B) (fit : energy E w h ≤ B)
    (hu : u ≠ v) (hk : k ≠ l)
    (rect : support E h = ({u,v} : Finset U) ×ˢ {k,l}) :
    h (u,k) = 1 ∨ h (u,k) = -1 := by
  have nz : h (u,k) ≠ 0 := (mem_filter.mp
    (show (u,k) ∈ support E h by simp [rect])).2
  by_contra bad
  have two : 2 ≤ |(h (u,k) : ℝ)| := by
    exact_mod_cast (show 2 ≤ |h (u,k)| by rw [le_abs]; omega)
  have four : (4:ℝ) ≤ (h (u,k) : ℝ)^2 := by nlinarith [sq_abs (h (u,k) : ℝ)]
  have sub : support E h ⊆ E := filter_subset _ _
  have card : (support E h).card = 4 := by rw [rect,card_product,card_pair hu,card_pair hk]
  obtain ⟨a,b,c⟩ := signs bh hu hk rect
  apply (low.four _ sub card).not_ge
  calc
    _ ≤ (h (u,k) : ℝ)^2 * ∑ e ∈ support E h, w e :=
      mul_le_mul_of_nonneg_right four (sum_nonneg fun e he => low.weights e (sub he))
    _ = ∑ e ∈ support E h, w e * (h e : ℝ)^2 := by
      simp only [rect, sum_rectangle _ hu hk, a,b,c, Int.cast_neg]
      ring
    _ ≤ energy E w h :=
      sum_le_sum_of_subset_of_nonneg sub fun i hi _ => mul_nonneg (low.weights i hi) (sq_nonneg _)
    _ ≤ B := fit

theorem energy_move (hu : u ≠ v) (hk : k ≠ l)
    (sub : ({u,v} : Finset U) ×ˢ {k,l} ⊆ E) :
    energy E w (move u v k l) = charge w u v k + charge w u v l := by
  unfold energy
  rw [← sum_subset sub (fun e _ he => by rw [outside_move he]; simp),
    sum_rectangle _ hu hk]
  simp [move,signPair,hu.symm,hk.symm,charge]
  ring

theorem balanced_move (hu : u ≠ v) (hk : k ≠ l)
    (sub : ({u,v} : Finset U) ×ˢ {k,l} ⊆ E) :
    Balanced E (move u v k l) := by
  constructor
  · exact fun _ he => outside_move fun hm => he (sub hm)
  · intro i
    rw [sum_filter, ← sum_subset sub (fun e _ he => by rw [outside_move he]; simp),
      sum_rectangle _ hu hk]
    simp [move,signPair,hu.symm,hk.symm]
    split_ifs <;> norm_num
  · intro i
    rw [sum_filter, ← sum_subset sub (fun e _ he => by rw [outside_move he]; simp),
      sum_rectangle _ hu hk]
    simp [move,signPair,hu.symm,hk.symm]
    split_ifs <;> norm_num

/-- For either sign of a unit move one can choose an orientation
with a positive first corner. -/
private theorem oriented (bh : Balanced E h) (hu : u ≠ v) (hk : k ≠ l)
    (rect : support E h = ({u,v} : Finset U) ×ˢ {k,l}) (pos : h (u,k) = 1) :
    h = move u v k l := by
  obtain ⟨a,b,c⟩ := signs bh hu hk rect
  funext e
  by_cases he : e ∈ support E h
  · rw [rect] at he
    obtain ⟨i,j⟩ := e
    simp only [mem_product, mem_insert, mem_singleton] at he
    rcases he with ⟨rfl|rfl,rfl|rfl⟩ <;> simp [move,signPair,hu.symm,hk.symm,a,b,c,pos]
  · rw [bh.supported.outside e he, outside_move (rect ▸ he)]

def Eligible (E : Finset (U × V)) (w : U × V → ℝ) (B : ℝ) (u v : U) (k l : V) :=
  u ≠ v ∧ k ≠ l ∧ ({u,v} : Finset U) ×ˢ {k,l} ⊆ E ∧
    charge w u v k + charge w u v l ≤ B

/-- The four-cycle cover is exact for the energy and balance rows.
Other model rows may still reject a member of the cover. -/
theorem fourcycle (low : Below E w B) :
    Balanced E h ∧ energy E w h ≤ B ↔
    h = 0 ∨ ∃ u v k l, Eligible E w B u v k l ∧ h = move u v k l := by
  constructor
  · rintro ⟨bh, fit⟩
    by_cases ne : (support E h).Nonempty
    · obtain ⟨u,v,k,l,hu,hk,rect⟩ := rectangle bh ne (small_support low fit)
      have sub : ({u,v} : Finset U) ×ˢ {k,l} ⊆ E := rect ▸ filter_subset _ _
      right
      rcases magnitude bh low fit hu hk rect with pos | neg
      · have eq := oriented bh hu hk rect pos
        rw [eq,energy_move hu hk sub] at fit
        exact ⟨u,v,k,l,⟨hu,hk,sub,fit⟩,eq⟩
      · have sw : ({u,v} : Finset U) ×ˢ {l,k} ⊆ E := by rw [pair_comm l k]; exact sub
        have eq := oriented bh hu hk.symm (by rw [pair_comm l k]; exact rect)
          (by rw [(signs bh hu hk rect).1, neg]; decide)
        rw [eq,energy_move hu hk.symm sw] at fit
        exact ⟨u,v,l,k,⟨hu,hk.symm,sw,fit⟩,eq⟩
    · left
      exact funext fun e => bh.supported.outside e fun he => ne ⟨e,he⟩
  · rintro (rfl | ⟨u,v,k,l,⟨hu,hk,sub,fit⟩,rfl⟩)
    · exact ⟨⟨by simp, by simp, by simp⟩, by simpa [energy] using low.nonneg⟩
    · exact ⟨balanced_move hu hk sub, by rw [energy_move hu hk sub]; exact fit⟩

private theorem potential_sum {I J : Type*} (s : Finset I) (g : I → ℤ)
    (a : I → J) (p : J → ℝ) (balance : ∀ i, ∑ e ∈ s with a e = i, g e = 0) :
    (∑ e ∈ s, p (a e) * (g e : ℝ)) = 0 := by
  rw [← sum_fiberwise_of_maps_to (t := s.image a) (g := a)
    (fun e he => mem_image_of_mem a he)]
  refine sum_eq_zero fun i _ => ?_
  calc
    _ = ∑ e ∈ s with a e = i, p i * (g e : ℝ) :=
      sum_congr rfl fun e he => by rw [(mem_filter.mp he).2]
    _ = 0 := by rw [← mul_sum, ← Int.cast_sum, balance, Int.cast_zero, mul_zero]

def resource (E : Finset (U × V)) (w a : U × V → ℝ) (d : ℝ) (x : U × V → ℤ) :=
  d + ∑ e ∈ E, (w e * (x e : ℝ)^2 + a e * x e)

variable {a : U × V → ℝ} {d : ℝ} {c : U × V → ℤ} {p : U → ℝ} {q : V → ℝ}

theorem cancellation (bh : Balanced E h)
    (grad : ∀ e ∈ E, 2*w e*c e + a e = p e.1 + q e.2) :
    resource E w a d (c+h) = resource E w a d c + energy E w h := by
  have aux (e) (he : e ∈ E) :
      w e * ((c+h) e : ℝ)^2 + a e * (c+h) e =
      w e * (c e : ℝ)^2 + a e*c e + w e*(h e : ℝ)^2 + p e.1*h e + q e.2*h e := by
    simp only [Pi.add_apply, Int.cast_add]
    rw [show a e = p e.1 + q e.2 - 2*w e*c e by linarith [grad e he]]
    ring
  unfold resource energy
  rw [sum_congr rfl aux]
  simp only [sum_add_distrib, potential_sum E h Prod.fst p bh.rows,
    potential_sum E h Prod.snd q bh.cols, add_zero]
  ring

theorem resource_iff (bh : Balanced E h)
    (grad : ∀ e ∈ E, 2*w e*c e + a e = p e.1 + q e.2)
    (low : Below E w (-resource E w a d c)) :
    resource E w a d (c+h) ≤ 0 ↔
      h = 0 ∨ ∃ u v k l, Eligible E w (-resource E w a d c) u v k l ∧ h = move u v k l := by
  rw [← fourcycle low, and_iff_right bh, cancellation bh grad]
  constructor <;> intro <;> linarith

end Minlp.EnergyCycle
