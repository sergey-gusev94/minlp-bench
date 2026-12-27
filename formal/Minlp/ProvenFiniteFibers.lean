module

public import Minlp.EnergyCycleSearch
public import Minlp.FiniteImages
public import Mathlib.Tactic.Inclusion.Extension.Interval

@[expose] public section

/-!
# Exact bisection for monomial images and quadratic fibers

See `report/topics/finite-fibers/method.tex`. A single prefix search
locates both neighbors of a vertex in the sorted table. On an integer
interval, one search splits a quadratic by the sign of its derivative.
One further search per piece finds its feasible interval.
-/

noncomputable section
namespace Minlp.FiniteImages

open Finset
open scoped Classical

/-- Each level of the binary search tests at most one index. -/
def prefixSize (p : ℕ → Prop) (n : ℕ) :=
  EnergyCycle.Prefix.bisect p (Nat.clog 2 (n + 1)) 0 n

theorem prefixSize_spec (p : ℕ → Prop) (n : ℕ)
    (hp : ∀ i j, i ≤ j → j < n → p j → p i) :
    prefixSize p n ≤ n ∧ ∀ i < n, p i ↔ i < prefixSize p n := by
  have ex : ∃ i, i = n ∨ ¬p i := ⟨n, Or.inl rfl⟩
  have hi : Nat.find ex ≤ n := Nat.find_min' ex (Or.inl rfl)
  have ok (i : ℕ) (h : i < n) : p i ↔ i < Nat.find ex := by
    constructor
    · intro pi
      by_contra! he
      rcases Nat.find_spec ex with hn | hn
      · omega
      · exact hn (hp _ _ he h pi)
    · exact fun lt => by_contradiction fun he => Nat.find_min ex lt (Or.inr he)
  have eq : prefixSize p n = Nat.find ex := by
    apply EnergyCycle.Prefix.bisect_eq ok (Nat.zero_le _) hi
    rw [Nat.sub_zero]
    exact Nat.le_pow_clog (by decide : 1 < 2) (n + 1)
  rw [eq]
  exact ⟨hi,ok⟩

/-- The insertion index and its predecessor contain the two required
extrema. An exact hit and an empty half of the table are allowed. -/
theorem sorted_tips {K : Type*} [LinearOrder K] (s : Finset K) (x : ℕ → K)
    (ord : ∀ i j, i ≤ j → j < s.card → x i ≤ x j)
    (table : ∀ z, z ∈ s ↔ ∃ i < s.card, x i = z) (v : K) :
    let k := prefixSize (fun i => x i < v) s.card
    tips (s.filter fun z => z ≤ v) (s.filter fun z => v ≤ z) ⊆
      (({k-1,k} : Finset ℕ).filter fun i => i < s.card).image x := by
  intro k
  obtain ⟨hk,hcut⟩ := prefixSize_spec (fun i => x i < v) s.card
    (fun i j hij hj hv => (ord i j hij hj).trans_lt hv)
  change k ≤ s.card at hk
  change ∀ i < s.card, x i < v ↔ i < k at hcut
  have mem (i : ℕ) (hi : i < s.card) := (table _).mpr ⟨i,hi,rfl⟩
  intro z hz
  rcases mem_union.mp hz with h | h
  · split at h
    next hne =>
      obtain rfl := mem_singleton.mp h
      obtain ⟨hz,hle⟩ := mem_filter.mp (max'_mem _ hne)
      obtain ⟨i,hi,eq⟩ := (table _).mp hz
      by_cases ilt : i < k
      · have hlt : k - 1 < s.card := by omega
        have hle' := ((hcut (k-1) hlt).mpr (by omega)).le
        refine mem_image.mpr ⟨k-1, mem_filter.mpr ⟨mem_insert_self ..,hlt⟩, le_antisymm ?_ ?_⟩
        · exact le_max' _ _ (mem_filter.mpr ⟨mem _ hlt,hle'⟩)
        · exact eq.ge.trans (ord i _ (by omega) hlt)
      · have hlt : k < s.card := by omega
        have hlo := le_of_not_gt (mt (hcut k hlt).mp (lt_irrefl _))
        refine mem_image.mpr ⟨k, mem_filter.mpr ⟨by simp,hlt⟩, le_antisymm ?_ (hle.trans hlo)⟩
        exact (ord k i (by omega) hi).trans_eq eq
    · exact (notMem_empty _ h).elim
  · split at h
    next hne =>
      obtain rfl := mem_singleton.mp h
      obtain ⟨hz,hle⟩ := mem_filter.mp (min'_mem _ hne)
      obtain ⟨i,hi,eq⟩ := (table _).mp hz
      have hki := le_of_not_gt (mt (hcut i hi).mpr (hle.trans_eq eq.symm).not_gt)
      have hlt := hki.trans_lt hi
      have hlo := le_of_not_gt (mt (hcut k hlt).mp (lt_irrefl _))
      exact mem_image.mpr ⟨k, mem_filter.mpr ⟨by simp,hlt⟩,
        le_antisymm ((ord k i hki hi).trans_eq eq)
          (min'_le _ _ (mem_filter.mpr ⟨mem _ hlt,hlo⟩))⟩
    · exact (notMem_empty _ h).elim

/-- The first index after an integer prefix, including the empty prefix. -/
def boundary (p : ℤ → Prop) (l u : ℤ) : ℤ :=
  l + prefixSize (fun i => p (l+i)) (u+1-l).toNat

private theorem boundary_spec (p : ℤ → Prop) (l u : ℤ) (h : l ≤ u+1)
    (hp : ∀ i j, l ≤ i → i ≤ j → j ≤ u → p j → p i) :
    l ≤ boundary p l u ∧ boundary p l u ≤ u+1 ∧
    ∀ i ∈ Icc l u, p i ↔ i < boundary p l u := by
  obtain ⟨hk,hcut⟩ := prefixSize_spec (fun i => p (l+i)) (u+1-l).toNat
    (fun i j hij hj => hp _ _ (by omega) (by omega) (by omega))
  unfold boundary
  refine ⟨by omega, by omega, ?_⟩
  intro i hi
  rw [mem_Icc] at hi
  have hc := hcut (i-l).toNat (by omega)
  rw [show l + ((i-l).toNat : ℤ) = i by omega] at hc
  rw [hc]
  omega

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

/-- On an increasing piece search for the first infeasible integer.
On a decreasing piece search for the first feasible one. -/
def piece (f : ℤ → K) (up : Prop) (l u : ℤ) : ℤ × ℤ :=
  if up then (l, boundary (fun i => f i ≤ 0) l u - 1)
  else (boundary (fun i => 0 < f i) l u, u)

private theorem piece_spec (a b c : K) (up : Prop) (l u : ℤ) (h : l ≤ u+1)
    (hs : ∀ i ∈ Icc l u, if up then 0 ≤ 2*a*(i:K)+b else 2*a*(i:K)+b ≤ 0) :
    let p := piece (fun i => quad a b c (i:K)) up l u
    ∀ x, x ∈ Icc p.1 p.2 ↔ x ∈ Icc l u ∧ quad a b c (x:K) ≤ 0 := by
  dsimp only [piece]
  split
  next hup =>
    simp only [ite_eq_left hup] at hs
    have mono (i j : ℤ) (hi : l ≤ i) (hij : i ≤ j) (hj : j ≤ u) :
        quad a b c (i:K) ≤ quad a b c (j:K) := by
      apply (Quadratic.mk a b c).fromLeft (by exact_mod_cast hij)
      dsimp
      linarith only [hs i (mem_Icc.mpr ⟨hi,hij.trans hj⟩),hs j (mem_Icc.mpr ⟨hi.trans hij,hj⟩)]
    obtain ⟨_,hk,hcut⟩ := boundary_spec (fun i => quad a b c (i:K) ≤ 0) l u h
      (fun i j hi hij hj hq => (mono i j hi hij hj).trans hq)
    intro x
    by_cases hx : x ∈ Icc l u
    · rw [hcut x hx, mem_Icc]
      rw [mem_Icc] at hx ⊢
      omega
    · rw [mem_Icc] at hx
      simp only [mem_Icc]
      omega
  next hup =>
    simp only [ite_eq_right hup] at hs
    have mono (i j : ℤ) (hi : l ≤ i) (hij : i ≤ j) (hj : j ≤ u) :
        quad a b c (j:K) ≤ quad a b c (i:K) := by
      apply (Quadratic.mk a b c).fromRight (by exact_mod_cast hij)
      dsimp
      linarith only [hs i (mem_Icc.mpr ⟨hi,hij.trans hj⟩),hs j (mem_Icc.mpr ⟨hi.trans hij,hj⟩)]
    obtain ⟨hk,_,hcut⟩ := boundary_spec (fun i => 0 < quad a b c (i:K)) l u h
      (fun i j hi hij hj hq => hq.trans_le (mono i j hi hij hj))
    intro x
    by_cases hx : x ∈ Icc l u
    · rw [← not_lt, hcut x hx, mem_Icc]
      rw [mem_Icc] at hx ⊢
      omega
    · rw [mem_Icc] at hx
      simp only [mem_Icc]
      omega

/-- Three prefix searches suffice, each on at most `u-l+1` integers.
The derivative test also handles affine and constant rows. -/
theorem segments_exact (a b c : K) (l u : ℤ) (h : l ≤ u+1) :
    let first := fun i : ℤ => if 0 ≤ a then 2*a*(i:K)+b ≤ 0 else 0 ≤ 2*a*(i:K)+b
    let k := boundary first l u
    let p := piece (fun i => quad a b c (i:K)) (¬0 ≤ a) l (k-1)
    let q := piece (fun i => quad a b c (i:K)) (0 ≤ a) k u
    l ≤ k ∧ k ≤ u+1 ∧
      ((Icc l u).filter fun i : ℤ => quad a b c (i:K) ≤ 0) =
        Icc p.1 p.2 ∪ Icc q.1 q.2 := by
  intro first k p q
  have mono (i j : ℤ) (_ : l ≤ i) (hij : i ≤ j) (_ : j ≤ u) : first j → first i := by
    have he : (i:K) ≤ j := by exact_mod_cast hij
    dsimp only [first]
    split
    next ha =>
      exact fun hj => (add_le_add_left
        (mul_le_mul_of_nonneg_left he (mul_nonneg zero_le_two ha)) b).trans hj
    next ha =>
      exact fun hj => hj.trans (add_le_add_left
        (mul_le_mul_of_nonpos_left he (mul_nonpos_of_nonneg_of_nonpos zero_le_two
          (le_of_not_ge ha))) b)
  obtain ⟨hl,hu,hcut⟩ := boundary_spec first l u h mono
  change l ≤ k at hl
  change k ≤ u+1 at hu
  change ∀ i ∈ Icc l u, first i ↔ i < k at hcut
  have left : ∀ x, x ∈ Icc p.1 p.2 ↔ x ∈ Icc l (k-1) ∧ quad a b c (x:K) ≤ 0 := by
    apply piece_spec a b c (¬0 ≤ a) l (k-1) (by omega)
    intro i hi
    rw [mem_Icc] at hi
    have hs := (hcut i (mem_Icc.mpr (by omega))).mpr (by omega)
    by_cases ha : 0 ≤ a <;> simpa [first,ha] using hs
  have right : ∀ x, x ∈ Icc q.1 q.2 ↔ x ∈ Icc k u ∧ quad a b c (x:K) ≤ 0 := by
    apply piece_spec a b c (0 ≤ a) k u hu
    intro i hi
    rw [mem_Icc] at hi
    have hs := mt (hcut i (mem_Icc.mpr (by omega))).mp hi.1.not_gt
    by_cases ha : 0 ≤ a
    · simp [first,ha] at hs
      simpa [ha] using hs.le
    · simp [first,ha] at hs
      simpa [ha] using hs.le
  refine ⟨hl,hu,?_⟩
  ext i
  rw [mem_union, left, right, mem_filter, ← or_and_right]
  simp only [mem_Icc]
  refine and_congr_left fun _ => ?_
  omega

/-- Recover a global minimum with the outer denominator test, all quadratic
rows and the optional exclusion of zero imposed together. -/
theorem exact_fibers [FloorRing K] {X ι : Type*} (S : Finset X) (allowed : X → Prop)
    (rows : Finset ι) (a b c : X → ι → K) (A B C : X → K) (l u : ℤ) (pole : Bool) :
    let feasible := fun x (t : ℤ) => x ∈ S ∧ allowed x ∧ t ∈ Icc l u ∧
      (pole = true → t ≠ 0) ∧ ∀ i ∈ rows, quad (a x i) (b x i) (c x i) (t:K) ≤ 0
    (∃ x t, feasible x t) →
    ∃ s : X → Finset (ℤ × ℤ), (∀ x t, t ∈ points (s x) ↔ feasible x t) ∧
      ∃ x t, t ∈ fiberTests (A x) (B x) (s x) ∧ feasible x t ∧
        ∀ y z, feasible y z → quad (A x) (B x) (C x) (t:K) ≤ quad (A y) (B y) (C y) (z:K) := by
  intro feasible h
  choose intervals hrows using fun x => fiber_intervals rows (a x) (b x) (c x) l u pole
  let s := fun x => if x ∈ S ∧ allowed x then intervals x else ∅
  have hs (x : X) (t : ℤ) : t ∈ points (s x) ↔ feasible x t := by
    dsimp only [s,feasible]
    split
    next hx => simp only [hrows,hx.1,hx.2,true_and]
    next hx =>
      simp only [points, biUnion_empty, notMem_empty, false_iff]
      exact fun ht => hx ⟨ht.1,ht.2.1⟩
  obtain ⟨x,t,ht⟩ := h
  obtain ⟨y,_,z,hz,hy,hm⟩ := quadratic_fibers S s A B C
    ⟨x,ht.1,t,(hs x t).mpr ht⟩
  exact ⟨s,hs,y,z,hz,(hs y z).mp hy,fun v w hw => hm v hw.1 w ((hs v w).mpr hw)⟩

/-- Omitting a coordinate with the largest domain leaves the fewest
assignments of the other coordinates. -/
theorem widest {ι : Type*} [DecidableEq ι] (S : Finset ι) (width : ι → ℕ)
    (i j : ι) (hi : i ∈ S) (hj : j ∈ S) (pos : 0 < width i) (h : width j ≤ width i) :
    ∏ k ∈ S.erase i, width k ≤ ∏ k ∈ S.erase j, width k := by
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [mul_prod_erase S width hi, ← mul_prod_erase S width hj]
  exact Nat.mul_le_mul_right _ h

omit [IsStrictOrderedRing K] in
/-- The order in which the affine rows determine the continuous variables
can depend on the core assignment. -/
theorem reordered_lifts {X J ι : Type*} [LinearOrder ι] [WellFoundedLT ι]
    (S : Finset X) (P : X → (J → K) → Prop) (w : X → J → K) (obj : X → (J → K) → K)
    (order : X → ι ≃ J)
    (h : ∀ x ∈ S, (∀ y, ¬P x y) ∨ Forced (fun z => P x (z ∘ (order x).symm)) (w x ∘ order x))
    (ok : ∃ x ∈ S, P x (w x)) :
    ∃ x ∈ S, P x (w x) ∧ ∀ u ∈ S, ∀ y, P u y → obj x (w x) ≤ obj u y := by
  have eq (x : X) (z : J → K) : (z ∘ order x) ∘ (order x).symm = z := by
    ext i
    simp
  obtain ⟨x,hx,hp,hm⟩ := lift_search S (fun x z => P x (z ∘ (order x).symm))
    (fun x => w x ∘ order x) (fun x z => obj x (z ∘ (order x).symm))
    (fun x hx => (h x hx).imp_left fun he z => he _) (by simpa only [eq] using ok)
  rw [eq] at hp
  refine ⟨x,hx,hp,fun u hu y hy => ?_⟩
  simpa only [eq] using hm u hu (y ∘ order u) (by rwa [eq])

/-- A bound on row movement at the exact lift and a separate coefficient
bound give the radius of a completed column, even if its coefficient varies. -/
theorem lift_radius {a b a' b' y y' r s m ε : K} (hy : a*y+b = r)
    (ha : |a-a'| ≤ s) (hs : s < |a|) (hm : |a'*y+b'-(a*y+b)| ≤ m)
    (he : |a'*y'+b'-r| ≤ ε) : |y'-y| ≤ (ε+m) / (|a|-s) := by
  rw [le_div_iff₀ (sub_pos.mpr hs), mul_comm]
  have hlo : |a|-s ≤ |a'| := by linarith only [ha, abs_sub_abs_le_abs_sub a a']
  refine (mul_le_mul_of_nonneg_right hlo (abs_nonneg _)).trans ?_
  rw [← abs_mul, show a'*(y'-y) = a'*y'+b'-(a'*y+b') by ring]
  rw [hy, abs_sub_comm] at hm
  exact (abs_sub_le _ r _).trans (add_le_add he hm)

namespace Box

/-- Negative exponents first invert a box that misses zero. -/
def power (l u : K) : ℤ → Inclusion.Interval K
  | .ofNat n => (Inclusion.Interval.Icc (α := K) l u).pow n
  | .negSucc n => (Inclusion.Interval.Icc (α := K) (u⁻¹ : K) (l⁻¹ : K)).pow (n+1)

private theorem power_mem {l x u : K} (e : ℤ) (hx : x ∈ Set.Icc l u)
    (safe : e < 0 → 0 < l ∨ u < 0) :
    x ^ e ∈ (power l u e).map id := by
  have pow (n : ℕ) {v w z : K} (h : z ∈ Set.Icc v w) :
      z ^ n ∈ ((Inclusion.Interval.Icc (α := K) v w).pow n).map id :=
    Inclusion.Interval.pow_mem (OrderIso.refl K).toOrderEmbedding rfl rfl (fun _ => rfl)
      (fun _ _ => rfl) n (Inclusion.Interval.mem_map_Icc id h.1 h.2)
  cases e with
  | ofNat n => simpa [power] using pow n hx
  | negSucc n =>
    rw [zpow_negSucc, ← inv_pow]
    apply pow
    rcases safe (by omega) with h | h
    · exact ⟨inv_anti₀ (h.trans_le hx.1) hx.2, inv_anti₀ h hx.1⟩
    · have neg := hx.2.trans_lt h
      exact ⟨(inv_le_inv_of_neg h neg).mpr hx.2, (inv_le_inv_of_neg neg
        (hx.1.trans_lt neg)).mpr hx.1⟩

variable {I : Type*} (l u x : I → K)

def term (c : K) (factors : List (I × ℤ)) :=
  factors.foldr (fun z r => (power (l z.1) (u z.1) z.2).mul r) (Inclusion.Interval.singleton c)

private theorem term_mem (hx : ∀ i, x i ∈ Set.Icc (l i) (u i))
    (c : K) (factors : List (I × ℤ))
    (safe : ∀ z ∈ factors, z.2 < 0 → 0 < l z.1 ∨ u z.1 < 0) :
    (factors.map fun z => x z.1 ^ z.2).prod * c ∈ (term l u c factors).map id := by
  induction factors with
  | nil => simpa [term] using Inclusion.Interval.mem_map_singleton c id
  | cons z zs ih =>
    rw [List.forall_mem_cons] at safe
    rw [List.map_cons, List.prod_cons, mul_assoc]
    exact Inclusion.Interval.mul_mem (OrderIso.refl K).toOrderEmbedding rfl (fun _ _ => rfl)
      (power_mem z.2 (hx _) safe.1) (ih safe.2)

def enclosure (p : List (K × List (I × ℤ))) :=
  p.foldr (fun t r => (term l u t.1 t.2).add r) (Inclusion.Interval.singleton 0)

/-- Termwise evaluation encloses every row value. A variable can occur
repeatedly, including in powers with opposite signs. -/
theorem enclosed (p : List (K × List (I × ℤ))) (hx : ∀ i, x i ∈ Set.Icc (l i) (u i))
    (safe : ∀ t ∈ p, ∀ z ∈ t.2, z.2 < 0 → 0 < l z.1 ∨ u z.1 < 0) :
    (p.map fun t => (t.2.map fun z => x z.1 ^ z.2).prod * t.1).sum ∈
      (enclosure l u p).map id := by
  induction p with
  | nil => exact Inclusion.Interval.mem_map_singleton 0 id
  | cons t ts ih =>
    rw [List.forall_mem_cons] at safe
    rw [List.map_cons, List.sum_cons]
    exact Inclusion.Interval.add_mem (AddMonoidHom.id K)
      (term_mem l u x hx t.1 t.2 safe.1) (ih safe.2)

end Box
end Minlp.FiniteImages
