module

public import Minlp.PivotOrdering
public import Mathlib.Data.Finset.Max

@[expose] public section

/-!
# Triangle rows, orders and quadratic arc tables

The ascending pair variables and the triangle rows describe precisely the lists
used by the subset recursion. A first object can be found by maximizing the
number of outgoing arcs. The quadratic tables can be formed directly from
the directed comparisons charged at a pivot.
-/

noncomputable section
namespace Minlp.PivotOrdering
open Finset

section Rows

variable {ι : Type*} [LinearOrder ι] {V : Finset ι} {x : ι → ι → ℝ}

/-- Only the upper triangular part of the assignment is stored. -/
structure TriangleRows (V : Finset ι) (x : ι → ι → ℝ) : Prop where
  binary : ∀ i ∈ V, ∀ j ∈ V, i < j → x i j = 0 ∨ x i j = 1
  triangle : ∀ i ∈ V, ∀ j ∈ V, ∀ k ∈ V, i < j → j < k →
    0 ≤ x i j + x j k - x i k ∧ x i j + x j k - x i k ≤ 1

def Realizes (V : Finset ι) (x : ι → ι → ℝ) (P : List ι) :=
  OrderOf V P ∧ ∀ i ∈ V, ∀ j ∈ V, i < j → x i j = bit i j P

private def directed (x : ι → ι → ℝ) (i j : ι) :=
  if i < j then x i j else if j < i then 1 - x j i else 0

private theorem triangle_all (h : TriangleRows V x)
    {i j k : ι} (hi : i ∈ V) (hj : j ∈ V) (hk : k ∈ V) :
    directed x i j + directed x j k - directed x i k ≤ 1 := by
  rcases lt_trichotomy i j with ij | rfl | ji
  · rcases lt_trichotomy j k with jk | rfl | kj
    · simpa [directed, ij, jk, ij.trans jk] using (h.triangle i hi j hj k hk ij jk).2
    · simp [directed]
    rcases lt_trichotomy i k with ik | rfl | ki
    · simp [directed, ij, ik, kj, kj.not_gt]
      linarith [(h.triangle i hi k hk j hj ik kj).1]
    · simp [directed, ij, ij.not_gt]
    · simp [directed, ij, ki, ki.not_gt, kj, kj.not_gt]
      linarith [(h.triangle k hk i hi j hj ki ij).2]
  · simp [directed]
  rcases lt_trichotomy i k with ik | rfl | ki
  · simp [directed, ji, ji.not_gt, ik, ji.trans ik]
    linarith [(h.triangle j hj i hi k hk ji ik).1]
  · simp [directed, ji, ji.not_gt]
  rcases lt_trichotomy j k with jk | rfl | kj
  · simp [directed, ji, ji.not_gt, jk, ki, ki.not_gt]
    linarith [(h.triangle j hj k hk i hi jk ki).2]
  · simp [directed]
  · simp [directed, ji, ji.not_gt, ki, ki.not_gt, kj, kj.not_gt]
    linarith [(h.triangle k hk j hj i hi kj ji).1]

private theorem first (h : TriangleRows V x) (ne : V.Nonempty) :
    ∃ i ∈ V, ∀ j ∈ V, j ≠ i → directed x i j = 1 := by
  obtain ⟨i, hi, best⟩ := V.exists_max_image (fun i => ∑ k ∈ V, directed x i k) ne
  refine ⟨i, hi, fun j hj ji => ?_⟩
  have no : directed x j i ≠ 1 := by
    intro eq
    apply (best j hj).not_gt
    apply sum_lt_sum
    · intro k hk
      linarith [triangle_all h hj hi hk]
    · exact ⟨i, hi, by rw [eq]; simp [directed]⟩
  rcases lt_or_gt_of_ne ji with lt | gt
  · have hx := (h.binary j hj i hi lt).resolve_right (by simpa [directed, lt] using no)
    simp [directed, lt, lt.not_gt, hx]
  · have hx : x i j ≠ 0 := by simpa [directed, gt, gt.not_gt] using no
    simpa [directed, gt] using (h.binary i hi j hj gt).resolve_left hx

private theorem realize_unique (h : TriangleRows V x) : ∃! P, Realizes V x P := by
  induction V using Finset.strongInductionOn with
  | _ V ih =>
    rcases V.eq_empty_or_nonempty with rfl | ne
    · refine ⟨[], by simp [Realizes, OrderOf], fun P hp => ?_⟩
      simpa using hp.1.2
    obtain ⟨i, hi, wins⟩ := first h ne
    have sub := erase_subset i V
    have ht : TriangleRows (V.erase i) x :=
      ⟨fun a ha b hb => h.binary a (sub ha) b (sub hb), fun a ha b hb c hc =>
        h.triangle a (sub ha) b (sub hb) c (sub hc)⟩
    obtain ⟨P, hp, uniq⟩ := ih _ (erase_ssubset hi) ht
    have hn : i ∉ P := by rw [← List.mem_toFinset, hp.1.2]; simp
    refine ⟨i :: P, ⟨⟨List.nodup_cons.mpr ⟨hn, hp.1.1⟩, ?_⟩, ?_⟩, ?_⟩
    · rw [List.toFinset_cons, hp.1.2, insert_erase hi]
    · intro a ha b hb ab
      by_cases ai : a = i
      · subst a
        simpa [directed, ab, bit] using wins b hb ab.ne'
      by_cases bi : b = i
      · subst b
        simpa [directed, ab, ab.not_gt, bit, ai] using wins a ha ai
      simpa [bit, ai, bi] using hp.2 a (mem_erase.mpr ⟨ai, ha⟩) b (mem_erase.mpr ⟨bi, hb⟩) ab
    · rintro (_ | ⟨j, Q⟩) hq
      · have he := hq.1.2
        simp [← he] at hi
      have hj : j ∈ V := by rw [← hq.1.2]; simp
      have ji : j = i := by
        by_contra ji
        have wi := wins j hj ji
        rcases lt_or_gt_of_ne ji with lt | gt
        · have eq := hq.2 j hj i hi lt
          simp [directed, lt, lt.not_gt, eq, bit] at wi
        · have eq := hq.2 i hi j hj gt
          simp [directed, gt, eq, bit, gt.ne] at wi
      subst j
      obtain ⟨hnq, hd⟩ := List.nodup_cons.mp hq.1.1
      refine congrArg (List.cons i) (uniq Q ⟨⟨hd, ?_⟩, ?_⟩)
      · rw [← hq.1.2, List.toFinset_cons, erase_insert (by simpa)]
      · intro a ha b hb ab
        simpa [bit, (mem_erase.mp ha).1, (mem_erase.mp hb).1] using hq.2 a (sub ha) b (sub hb) ab

private theorem bit_binary (i j : ι) (P : List ι) : bit i j P = 0 ∨ bit i j P = 1 := by
  induction P with
  | nil => simp [bit]
  | cons a P ih => rw [bit]; split_ifs <;> simp [ih]

private theorem bit_triangle {i j k : ι} (ij : i < j) (jk : j < k) (P : List ι) :
    0 ≤ bit i j P + bit j k P - bit i k P ∧ bit i j P + bit j k P - bit i k P ≤ 1 := by
  induction P with
  | nil => simp [bit]
  | cons a P ih =>
    by_cases ai : i = a
    · subst a
      rcases bit_binary j k P with h | h <;> simp [bit, ij.ne', (ij.trans jk).ne', h]
    by_cases aj : j = a
    · subst a
      rcases bit_binary i k P with h | h <;> simp [bit, ai, jk.ne', h]
    by_cases ak : k = a
    · subst a
      rcases bit_binary i j P with h | h <;> simp [bit, ai, aj, h]
    simpa [bit, ai, aj, ak] using ih

theorem rows_of_realizes {P : List ι} (h : Realizes V x P) : TriangleRows V x := by
  obtain ⟨_, hp⟩ := h
  constructor
  · intro i hi j hj ij
    rw [hp i hi j hj ij]
    exact bit_binary i j P
  · intro i hi j hj k hk ij jk
    rw [hp i hi j hj ij, hp j hj k hk jk, hp i hi k hk (ij.trans jk)]
    exact bit_triangle ij jk P

/-- The triangle formulation and the list representation agree bijectively. -/
theorem triangle_iff : TriangleRows V x ↔ ∃! P, Realizes V x P :=
  ⟨realize_unique, fun h => rows_of_realizes h.exists.choose_spec⟩

/-- Traceback minimizes over the original binary model for any objective that
uses only the stored pairs and admits the given predecessor costs. -/
theorem rows_optimal (f : (ι → ι → ℝ) → ℝ)
    (uses : ∀ x y, (∀ i ∈ V, ∀ j ∈ V, i < j → x i j = y i j) → f x = f y)
    (c : ℝ) (w : Finset ι → ι → ℝ)
    (rep : ∀ P, OrderOf V P → f (fun i j => bit i j P) = c + path w ∅ P)
    {P : List ι} (h : Trace w V P) :
    let sol := fun i j => bit i j P
    TriangleRows V sol ∧ f sol = c + value w V ∧
      ∀ x, TriangleRows V x → f sol ≤ f x := by
  intro sol
  obtain ⟨hp, he, hm⟩ := optimal_order w (f := fun L => f (fun i j => bit i j L)) rep h
  refine ⟨rows_of_realizes (P := P) ⟨hp, fun _ _ _ _ _ => rfl⟩, he, ?_⟩
  intro x hx
  obtain ⟨L, hl, _⟩ := triangle_iff.mp hx
  exact (hm L hl.1).trans_eq (uses x (fun i j => bit i j L) hl.2).symm

end Rows

section Arcs

variable {ι : Type*} [DecidableEq ι]

private def AffineArc (f : Finset ι → ℝ) :=
  ∃ (c : ℝ) (l : ι → ℝ), ∀ S, f S = c + ∑ i ∈ S, l i

private def QuadraticArc (f : Finset ι → ℝ) :=
  ∃ (c : ℝ) (l : ι → ℝ) (a : ι → ι → ℝ), (∀ i j, a i j = a j i) ∧
    ∀ S, f S = c + withinHalf l a S

private theorem local_affine (x : ι) (p : ι × ι) : AffineArc (fun S => localBit S x p) := by
  by_cases hp : p.1 = x
  · refine ⟨1, fun i => if i = p.2 then -1 else 0, fun S => ?_⟩
    by_cases h : p.2 ∈ S <;> simp [localBit, hp, h]
  · exact ⟨0, fun i => if i = p.1 then 1 else 0, fun S => by simp [localBit, hp]⟩

omit [DecidableEq ι] in
private theorem multiply_arcs (r : ℝ) {f g : Finset ι → ℝ} (hf : AffineArc f) (hg : AffineArc g) :
    QuadraticArc (fun S => r * (f S * g S)) := by
  obtain ⟨c, b, hb⟩ := hf
  obtain ⟨d, l, hl⟩ := hg
  refine ⟨r*c*d, fun i => r*(c*l i + d*b i), fun i j => r*(b i*l j + l i*b j),
    fun _ _ => by ring, fun S => ?_⟩
  simp only [hb, hl, withinHalf, sum_add_distrib, ← mul_sum, ← sum_mul]
  ring

private theorem product_arc (x : ι) (r : ℝ) {E : Finset (ι × ι)} (h : E.card ≤ 2) :
    QuadraticArc (fun S => r * ∏ p ∈ E, localBit S x p) := by
  have one : AffineArc (fun _ : Finset ι => 1) := ⟨1, fun _ => 0, by simp⟩
  rcases (show E.card = 0 ∨ E.card = 1 ∨ E.card = 2 by omega) with he | he | he
  · rw [card_eq_zero.mp he]
    simpa using multiply_arcs r one one
  · obtain ⟨p, rfl⟩ := card_eq_one.mp he
    simpa using multiply_arcs r (local_affine x p) one
  · obtain ⟨p, q, ne, rfl⟩ := card_eq_two.mp he
    simpa [ne] using multiply_arcs r (local_affine x p) (local_affine x q)

omit [DecidableEq ι] in
private theorem sum_arcs {τ : Type*} (T : Finset τ) (f : τ → Finset ι → ℝ)
    (h : ∀ t ∈ T, QuadraticArc (f t)) : QuadraticArc (fun S => ∑ t ∈ T, f t S) := by
  classical
  induction T using Finset.induction_on with
  | empty => exact ⟨0, fun _ => 0, fun _ _ => 0, by simp [withinHalf]⟩
  | @insert t T ht ih =>
    obtain ⟨c, b, a, ha, he⟩ := h t (mem_insert_self ..)
    obtain ⟨d, l, m, hm, hd⟩ := ih (fun u hu => h u (mem_insert_of_mem hu))
    refine ⟨c+d, fun i => b i + l i, fun i j => a i j + m i j,
      fun i j => congrArg₂ (· + ·) (ha i j) (hm i j), fun S => ?_⟩
    dsimp only at hd ⊢
    rw [sum_insert ht, he, hd]
    simp only [withinHalf, sum_add_distrib]
    ring

/-- For folded monomials of degree at most two, the actual arc of the
pivot construction has the balanced-table form. Any disjoint split works.
The symmetric matrix may keep diagonal entries, counted with weight one half. -/
theorem quadratic_arc_table {τ : Type*} (terms : Finset τ) (coeff : τ → ℝ)
    (pairs : τ → Finset (ι × ι)) (pivot : τ → ι) (x : ι)
    (degree : ∀ t ∈ terms, (pairs t).card ≤ 2) :
    ∃ (c : ℝ) (l : ι → ℝ) (a : ι → ι → ℝ), (∀ i j, a i j = a j i) ∧
      ∀ A B, Disjoint A B →
        (∑ t ∈ terms, if pivot t = x then
          coeff t * ∏ p ∈ pairs t, localBit (A ∪ B) (pivot t) p else 0) =
          c + (withinHalf l a A + withinHalf l a B + cross a A B) := by
  let T := terms.filter fun t => pivot t = x
  obtain ⟨c, l, a, sym, he⟩ := sum_arcs T
    (fun t S => coeff t * ∏ p ∈ pairs t, localBit S (pivot t) p)
    (fun t ht => product_arc (pivot t) (coeff t) (degree t (mem_filter.mp ht).1))
  refine ⟨c, l, a, sym, fun A B h => ?_⟩
  rw [← split_arc l a sym h, ← he]
  simp only [T, sum_filter]

end Arcs
end Minlp.PivotOrdering
