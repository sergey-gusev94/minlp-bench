module

public import Minlp.LinkingRootsEndpoint
public import Minlp.LinkingPartitionData

@[expose] public section

/-!
# Initial partition for the common factor

Each leaf contributes four possible numerators after multiplying its
bounds by the common factor. Cutting at the roots of their pairwise
differences and at zero fixes every comparison. Redundant comparisons
keep the same linear bound on the number of cuts.
-/

noncomputable section
namespace Minlp.LinkingOracle.Model
open Polynomial Set
open LinkingRoots (RationalPoly Degree)
variable {I J : Type*} (m : Model I J)

def forms (j : J) : Finset ℝ[X] :=
  {affine 0 (m.l j), affine 0 (m.u j), affine (m.p j) 0, affine (m.q j) 0}

theorem form_props {j : J} {p : ℝ[X]} (hp : p ∈ m.forms j) :
    p.natDegree ≤ 1 ∧ RationalPoly p := by
  simp only [forms, Finset.mem_insert, Finset.mem_singleton] at hp
  rcases hp with rfl | rfl | rfl | rfl <;> exact ⟨degree_affine _ _, LinkingRoots.affine _ _⟩

theorem form_count (j : J) : (m.forms j).card ≤ 4 := by
  unfold forms
  refine (Finset.card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  refine (Finset.card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  exact (Finset.card_insert_le _ _).trans (by simp)

variable [Fintype J]

def initialTests : Finset ℝ[X] :=
  insert X (Finset.univ.biUnion fun j : J =>
    (m.forms j ×ˢ m.forms j).image fun t => t.1 - t.2)

def cuts : Finset ℝ := insert (m.a : ℝ) (insert (m.b : ℝ) (events m.initialTests))

theorem test_props : ∀ p ∈ m.initialTests, p.natDegree ≤ 1 ∧ RationalPoly p := by
  intro p hp
  rcases Finset.mem_insert.mp hp with rfl|hp
  · exact ⟨natDegree_X_le, RationalPoly.var⟩
  obtain ⟨j,_,h⟩ := Finset.mem_biUnion.mp hp
  obtain ⟨⟨f,g⟩,hg,rfl⟩ := Finset.mem_image.mp h
  obtain ⟨hf,hg⟩ := Finset.mem_product.mp hg
  obtain ⟨df,rf⟩ := m.form_props hf
  obtain ⟨dg,rg⟩ := m.form_props hg
  exact ⟨(natDegree_sub_le _ _).trans (max_le df dg), rf.sub rg⟩

theorem cut_degree {d : ℕ} (hd : 1 ≤ d) : ∀ x ∈ m.cuts, Degree d x := by
  intro x hx
  simp only [cuts, Finset.mem_insert] at hx
  rcases hx with rfl|rfl|hx
  · exact Degree.rat _ hd
  · exact Degree.rat _ hd
  exact LinkingRoots.event_degree (fun p hp => (m.test_props p hp).2)
    (fun p hp => (m.test_props p hp).1.trans hd) hx

theorem cut_count : m.cuts.card ≤ Fintype.card J * 16 + 3 := by
  have sz : m.initialTests.card ≤ Fintype.card J * 16 + 1 := by
    refine (Finset.card_insert_le _ _).trans (Nat.succ_le_succ ?_)
    rw [← Finset.card_univ]
    refine Finset.card_biUnion_le_card_mul _ _ _ fun j _ => Finset.card_image_le.trans ?_
    rw [Finset.card_product]
    exact Nat.mul_le_mul (m.form_count j) (m.form_count j)
  have bound := event_count (fun p hp => (m.test_props p hp).1)
  rw [mul_one] at bound
  refine (Finset.card_insert_le _ _).trans (Nat.succ_le_succ ?_)
  exact (Finset.card_insert_le _ _).trans (Nat.succ_le_succ (bound.trans sz))

private theorem cut_zero : 0 ∈ m.cuts := by
  refine Finset.mem_insert_of_mem (Finset.mem_insert_of_mem
    (Finset.mem_biUnion.mpr ⟨X, Finset.mem_insert_self _ _, ?_⟩))
  simp

variable {l u : ℝ}

private def Stable (F : Finset ℝ[X]) (l u : ℝ) :=
  ∀ p ∈ F, ∀ q ∈ F, ∀ x ∈ Ioo l u, ∀ y ∈ Ioo l u,
    p.eval x / x ≤ q.eval x / x ↔ p.eval y / y ≤ q.eval y / y

private theorem stable (free : ∀ t ∈ Ioo l u, t ∉ m.cuts) (j : J) :
    Stable (m.forms j) l u := by
  intro p hp q hq x hx y hy
  have ev : ∀ t ∈ Ioo l u, t ∉ events m.initialTests :=
    fun t ht h => free t ht (Finset.mem_insert_of_mem (Finset.mem_insert_of_mem h))
  have diff : p - q ∈ m.initialTests := by
    refine Finset.mem_insert_of_mem (Finset.mem_biUnion.mpr ⟨j,Finset.mem_univ _,?_⟩)
    exact Finset.mem_image.mpr ⟨(p,q),Finset.mem_product.mpr ⟨hp,hq⟩,rfl⟩
  have ord := event_sign ev hx hy diff
  simp only [eval_sub, sub_nonneg, sub_nonpos] at ord
  have sg := event_sign ev hx hy (show X ∈ m.initialTests from Finset.mem_insert_self _ _)
  simp only [eval_X] at sg
  have nz (t : ℝ) (ht : t ∈ Ioo l u) : t ≠ 0 := fun e => free t ht (e ▸ m.cut_zero)
  rcases (nz x hx).lt_or_gt with hn|hp
  · have yn := lt_of_le_of_ne (sg.2.mp hn.le) (nz y hy)
    rw [div_le_iff_of_neg hn, div_mul_cancel₀ _ hn.ne,
      div_le_iff_of_neg yn, div_mul_cancel₀ _ yn.ne]
    exact ord.1
  · have yp := lt_of_le_of_ne (sg.1.mp hp.le) (nz y hy).symm
    rw [div_le_div_iff_of_pos_right hp, div_le_div_iff_of_pos_right yp]
    exact ord.2

private def Form (F : Finset ℝ[X]) (l u : ℝ) (f : ℝ → ℝ) :=
  ∃ p ∈ F, ∀ x ∈ Ioo l u, f x = p.eval x / x

private theorem extreme {F : Finset ℝ[X]} {f g : ℝ → ℝ}
    (h : Stable F l u) (lt : l < u) (hf : Form F l u f) (hg : Form F l u g) :
    Form F l u (fun x => min (f x) (g x)) ∧ Form F l u (fun x => max (f x) (g x)) := by
  obtain ⟨p,hp,ep⟩ := hf
  obtain ⟨q,hq,eq⟩ := hg
  obtain ⟨t,ht⟩ := nonempty_Ioo.mpr lt
  rcases le_total (p.eval t / t) (q.eval t / t) with a|a
  · have cmp x hx := (h _ hp _ hq t ht x hx).mp a
    exact ⟨⟨p,hp,fun x hx => by simp only [ep x hx, eq x hx, min_eq_left (cmp x hx)]⟩,
      ⟨q,hq,fun x hx => by simp only [ep x hx, eq x hx, max_eq_right (cmp x hx)]⟩⟩
  · have cmp x hx := (h _ hq _ hp t ht x hx).mp a
    exact ⟨⟨q,hq,fun x hx => by simp only [ep x hx, eq x hx, min_eq_right (cmp x hx)]⟩,
      ⟨p,hp,fun x hx => by simp only [ep x hx, eq x hx, max_eq_left (cmp x hx)]⟩⟩

private theorem bounds (lt : l < u) (free : ∀ t ∈ Ioo l u, t ∉ m.cuts) (j : J ⊕ I) :
    ∃ p q : ℝ[X], p.natDegree ≤ 1 ∧ q.natDegree ≤ 1 ∧ RationalPoly p ∧ RationalPoly q ∧
      (∀ x ∈ Ioo l u, m.lo x j = p.eval x / x ∧ m.hi x j = q.eval x / x) ∧
      (∀ x ∈ Ioo l u, ∀ y ∈ Ioo l u, m.lo x j ≤ m.hi x j ↔ m.lo y j ≤ m.hi y j) := by
  have nz (t : ℝ) (ht : t ∈ Ioo l u) : t ≠ 0 := fun e => free t ht (e ▸ m.cut_zero)
  cases j with
  | inr i =>
    refine ⟨0,affine 0 (m.cap i), by simp, degree_affine _ _,
      RationalPoly.zero, LinkingRoots.affine _ _, fun x hx => ?_,
      fun _ _ _ _ => Iff.rfl⟩
    simp [lo, hi, nz x hx]
  | inl j =>
    have h := m.stable free j
    have low : Form (m.forms j) l u (fun _ => (m.l j : ℝ)) :=
      ⟨affine 0 (m.l j), by simp [forms], fun x hx => by simp [nz x hx]⟩
    have high : Form (m.forms j) l u (fun _ => (m.u j : ℝ)) :=
      ⟨affine 0 (m.u j), by simp [forms], fun x hx => by simp [nz x hx]⟩
    have pr : Form (m.forms j) l u (fun x => (m.p j : ℝ) / x) :=
      ⟨affine (m.p j) 0, by simp [forms], fun _ _ => by simp⟩
    have qr : Form (m.forms j) l u (fun x => (m.q j : ℝ) / x) :=
      ⟨affine (m.q j) 0, by simp [forms], fun _ _ => by simp⟩
    obtain ⟨sm,lg⟩ := extreme h lt pr qr
    obtain ⟨p,hp,ep⟩ := (extreme h lt low sm).2
    obtain ⟨q,hq,eq⟩ := (extreme h lt high lg).1
    have both (x : ℝ) (hx : x ∈ Ioo l u) :
        m.lo x (.inl j) = p.eval x / x ∧ m.hi x (.inl j) = q.eval x / x := by
      simp only [lo, hi, Sum.elim_inl, lower, upper, ite_eq_right (nz x hx)]
      exact ⟨ep x hx, eq x hx⟩
    refine ⟨p,q,(m.form_props hp).1,(m.form_props hq).1,(m.form_props hp).2,
      (m.form_props hq).2,both,fun x hx y hy => ?_⟩
    rw [(both x hx).1, (both x hx).2, (both y hy).1, (both y hy).2]
    exact h _ hp _ hq x hx y hy

variable [Fintype I] [DecidableEq I]

/-- On each initial open interval either a bound conflict excludes the
entire interval or one bounded parametric LP represents every fiber. -/
theorem ready (integer : Bool) (a : (m.a : ℝ) ≤ l) (b : u ≤ (m.b : ℝ)) (lt : l < u)
    (free : ∀ t ∈ Ioo l u, t ∉ m.cuts) :
    Cell.Ready I (J ⊕ I) l u integer (m.attained integer) := by
  have nz (t : ℝ) (ht : t ∈ Ioo l u) : t ≠ 0 := fun e => free t ht (e ▸ m.cut_zero)
  have box (t : ℝ) (ht : t ∈ Ioo l u) : t ∈ Icc (m.a : ℝ) m.b :=
    ⟨a.trans ht.1.le, ht.2.le.trans b⟩
  choose L U dL dU rL rU eq order using m.bounds lt free
  obtain ⟨t,ht⟩ := nonempty_Ioo.mpr lt
  by_cases ok : ∀ j, m.lo t j ≤ m.hi t j
  · let D : Cell I (J ⊕ I) := {
      M := m.M, h := m.h, c := m.cost, e := m.offset, L := L, U := U
      affM := by
        rintro i (j|k)
        · exact degree_affine _ _
        · simp only [M, Sum.elim_inr]
          split <;> simp
      affh := fun _ => degree_affine _ _
      affc := by
        rintro (j|i)
        · exact degree_affine _ _
        · simp [cost]
      affe := degree_affine _ _
      affL := dL
      affU := dU }
    have rat : D.Rational := ⟨LinkingRoots.model_M m, fun _ => LinkingRoots.affine _ _,
      LinkingRoots.model_cost m, LinkingRoots.affine _ _, rL, rU⟩
    refine Or.inr ⟨D,rat,fun x hx => ⟨nz x hx, m.rank x, fun j => ?_, fun v => ?_⟩⟩
    · change (L j).eval x / x ≤ (U j).eval x / x
      rw [← (eq j x hx).1, ← (eq j x hx).2]
      exact (order j _ ht _ hx).mp (ok j)
    · have hz : m.zeroOK x := fun e => (nz x hx e).elim
      simp only [attained, mem_ofPred_eq, box x hx, true_and, allowed, m.conditional (box x hx),
        hz, LP, D, Cell.Fiber, fun j => (eq j x hx).1, fun j => (eq j x hx).2]
  · refine Or.inl fun x hx v hv => ok fun j => ?_
    obtain ⟨z,_,hz,_⟩ := ((m.conditional (box x hx) v).mp hv.2.2).2
    exact (order j _ hx _ ht).mp ((hz j).1.trans (hz j).2)

end Minlp.LinkingOracle.Model
