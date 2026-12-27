module

public import Minlp.LinkingPartitionData
public import Minlp.LinkingPerturbDegree

@[expose] public section

/-!
# Finite covers by open intervals and scalar events

A partial cover supplies polynomial quotients on open intervals. It records
exceptional scalar values for separate fixed-scalar minimization. Root sets
need not be disjoint, and no regularity is assumed at an event.
-/

noncomputable section
namespace Minlp.LinkingOracle
open Set Polynomial LinkingRoots
open scoped Classical

structure BoundedPiece (p : Piece) (k : ℕ) : Prop where
  degP : p.P.natDegree ≤ k+2
  degQ : p.Q.natDegree ≤ k+1
  rat : RationalPiece p
  left : Degree (k+1) p.l
  right : Degree (k+1) p.u

/-- A partial cover need only dominate costs on T. All pieces it publishes
must still be feasible in S, even outside T. -/
def Parts (S : Set (ℝ × ℝ)) (integer : Bool) (k : ℕ) (T : Set (ℝ × ℝ)) (N : ℕ) : Prop :=
  ∃ (B : Finset Piece) (A : Finset ℝ), B.card ≤ N ∧ A.card ≤ N ∧
    (∀ x ∈ A, Degree (k+1) x) ∧
    (∀ p ∈ B, BoundedPiece p k ∧
      ∀ x, p.admissible integer x → (x,p.value x) ∈ S) ∧
    ∀ t ∈ T, t.1 ∈ A ∨ ∃ p ∈ B, p.admissible integer t.1 ∧ p.value t.1 ≤ t.2

namespace Parts

variable {S T : Set (ℝ × ℝ)} {integer : Bool} {k N m : ℕ}
  {a b : ℝ} {A : Finset ℝ}

theorem empty (h : ∀ t ∈ T, False) : Parts S integer k T N :=
  ⟨∅, ∅, by simp, by simp, by simp, by simp, fun t ht => (h t ht).elim⟩

theorem single (p : Piece) (deg : BoundedPiece p k)
    (valid : ∀ x, p.admissible integer x → (x,p.value x) ∈ S)
    (hit : ∀ t ∈ T, p.admissible integer t.1 ∧ p.value t.1 ≤ t.2) :
    Parts S integer k T 1 := by
  refine ⟨{p}, ∅, by simp, by simp, by simp, ?_, fun t ht => .inr ⟨p, by simp, hit t ht⟩⟩
  simpa using And.intro deg valid

/-- Combine finitely many subproblems, retaining all exceptional scalars. -/
theorem union {ι : Type*} [Fintype ι] (A : Finset ℝ) (U : ι → Set (ℝ × ℝ))
    (hd : ∀ x ∈ A, Degree (k+1) x)
    (sub : ∀ i, Parts S integer k (U i) N)
    (hit : ∀ t ∈ T, t.1 ∈ A ∨ ∃ i, t ∈ U i)
    (size : A.card + Fintype.card ι * N ≤ m) :
    Parts S integer k T m := by
  unfold Parts at sub
  choose B E h using sub
  have hB := Finset.card_biUnion_le_card_mul Finset.univ B N fun i _ => (h i).1
  have hE := Finset.card_biUnion_le_card_mul Finset.univ E N fun i _ => (h i).2.1
  rw [Finset.card_univ] at hB hE
  refine ⟨Finset.univ.biUnion B, A ∪ Finset.univ.biUnion E,
    hB.trans ((Nat.le_add_left _ _).trans size),
    (Finset.card_union_le _ _).trans ((Nat.add_le_add_left hE _).trans size), ?_, ?_, ?_⟩
  · intro x hx
    rcases Finset.mem_union.mp hx with ha | he
    · exact hd x ha
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp he
    exact (h i).2.2.1 x hi
  · intro p hp
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp hp
    exact (h i).2.2.2.1 p hi
  · intro t ht
    rcases hit t ht with ha | ⟨i, hi⟩
    · exact .inl (Finset.mem_union_left _ ha)
    rcases (h i).2.2.2.2 t hi with he | ⟨p, hp, hh⟩
    · exact .inl (Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, he⟩))
    · exact .inr ⟨p, Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, hp⟩, hh⟩

private theorem adjacent (ha : a ∈ A) (hb : b ∈ A) {x : ℝ}
    (hx : x ∈ Icc a b) (he : x ∉ A) :
    ∃ l ∈ A, ∃ u ∈ A, a ≤ l ∧ u ≤ b ∧ x ∈ Ioo l u ∧ ∀ y ∈ Ioo l u, y ∉ A := by
  have h₁ : a < x := lt_of_le_of_ne hx.1 (by rintro rfl; contradiction)
  have h₂ : x < b := lt_of_le_of_ne hx.2 (by rintro rfl; contradiction)
  obtain ⟨l,hl,hl'⟩ := Finset.exists_max_image (A.filter (· < x)) id
    ⟨a, Finset.mem_filter.mpr ⟨ha, h₁⟩⟩
  obtain ⟨u,hu,hu'⟩ := Finset.exists_min_image (A.filter (x < ·)) id
    ⟨b, Finset.mem_filter.mpr ⟨hb, h₂⟩⟩
  obtain ⟨hl,hx₁⟩ := Finset.mem_filter.mp hl
  obtain ⟨hu,hx₂⟩ := Finset.mem_filter.mp hu
  refine ⟨l, hl, u, hu, hl' _ (Finset.mem_filter.mpr ⟨ha, h₁⟩),
    hu' _ (Finset.mem_filter.mpr ⟨hb, h₂⟩), ⟨hx₁,hx₂⟩, ?_⟩
  intro y hy hyA
  rcases lt_trichotomy y x with h|rfl|h
  · exact hy.1.not_ge (hl' _ (Finset.mem_filter.mpr ⟨hyA,h⟩))
  · exact he hyA
  · exact hy.2.not_ge (hu' _ (Finset.mem_filter.mpr ⟨hyA,h⟩))

theorem split (ha : a ∈ A) (hb : b ∈ A) (size : A.card ≤ m) (hd : ∀ x ∈ A, Degree (k+1) x)
    (bound : ∀ t ∈ T, t.1 ∈ Icc a b)
    (sub : ∀ l ∈ A, ∀ u ∈ A, a ≤ l → u ≤ b → l < u → (∀ x ∈ Ioo l u, x ∉ A) →
      Parts S integer k {t ∈ T | t.1 ∈ Ioo l u} N) :
    Parts S integer k T (m + m * N) := by
  let G := (A ×ˢ A).filter fun p =>
    a ≤ p.1 ∧ p.2 ≤ b ∧ p.1 < p.2 ∧ ∀ y ∈ Ioo p.1 p.2, y ∉ A
  have mem (p : G) := Finset.mem_filter.mp p.2
  have ends_ (p : G) := Finset.mem_product.mp (mem p).1
  have card : Fintype.card G ≤ m := by
    let left : G → A := fun p => ⟨p.val.1, (ends_ p).1⟩
    have inj : Function.Injective left := by
      intro p q eq
      have he : p.val.1 = q.val.1 := congrArg Subtype.val eq
      apply Subtype.ext
      refine Prod.ext he (le_antisymm ?_ ?_)
      · by_contra! h
        exact (mem p).2.2.2.2 q.val.2 ⟨he.trans_lt (mem q).2.2.2.1, h⟩ (ends_ q).2
      · by_contra! h
        exact (mem q).2.2.2.2 p.val.2 ⟨he.symm.trans_lt (mem p).2.2.2.1, h⟩ (ends_ p).2
    exact (Fintype.card_le_of_injective left inj).trans (by simpa using size)
  refine union A (fun p : G => {t ∈ T | t.1 ∈ Ioo p.val.1 p.val.2}) hd ?_ ?_
    (Nat.add_le_add size (Nat.mul_le_mul_right N card))
  · intro p
    exact sub _ (ends_ p).1 _ (ends_ p).2 (mem p).2.1 (mem p).2.2.1
      (mem p).2.2.2.1 (mem p).2.2.2.2
  · intro t ht
    by_cases he : t.1 ∈ A
    · exact .inl he
    obtain ⟨l, hl, u, hu, al, ub, h, free⟩ := adjacent ha hb (bound t ht) he
    exact .inr ⟨⟨(l,u), Finset.mem_filter.mpr ⟨Finset.mem_product.mpr ⟨hl,hu⟩,
      al, ub, h.1.trans h.2, free⟩⟩, ht, h⟩

/-- Split at all roots of the supplied tests. The degree and test count
control both the number of new endpoints and the number of open intervals. -/
theorem roots {P : Finset ℝ[X]} (count : P.card ≤ m)
    (degree : ∀ p ∈ P, p.natDegree ≤ k+1) (rat : ∀ p ∈ P, RationalPoly p)
    (left : Degree (k+1) a) (right : Degree (k+1) b)
    (bound : ∀ t ∈ T, t.1 ∈ Icc a b)
    (sub : ∀ l u, a ≤ l → u ≤ b → l < u → Degree (k+1) l → Degree (k+1) u →
      (∀ x ∈ Ioo l u, x ∉ events P) →
      Parts S integer k {t ∈ T | t.1 ∈ Ioo l u} N) :
    Parts S integer k T (m*(k+1)+2 + (m*(k+1)+2)*N) := by
  let A := insert a (insert b (events P))
  have size : A.card ≤ m*(k+1)+2 :=
    (Finset.card_insert_le _ _).trans <| Nat.add_le_add_right ((Finset.card_insert_le _ _).trans
      (Nat.add_le_add_right ((event_count degree).trans (Nat.mul_le_mul_right (k+1) count)) 1)) 1
  have deg (x : ℝ) (hx : x ∈ A) : Degree (k+1) x := by
    simp only [A, Finset.mem_insert] at hx
    rcases hx with rfl|rfl|h
    · exact left
    · exact right
    · exact event_degree rat degree h
  refine split (Finset.mem_insert_self _ _ : a ∈ A) (by simp) size deg bound ?_
  intro l hl u hu al ub lu free
  exact sub l u al ub lu (deg l hl) (deg u hu) fun x hx he => free x hx (Finset.mem_insert_of_mem
    (Finset.mem_insert_of_mem he))

/-- A compact attainable set has a minimizer in every nonempty closed
scalar fiber. Just one such conditional optimum per event is needed. -/
theorem finish (h : Parts S integer k S N) (hc : IsCompact S) :
    ∃ B E, Cover B E integer S ∧ B.card ≤ N ∧ E.card ≤ N ∧
      (∀ p ∈ B, p.P.natDegree ≤ k+2 ∧ p.Q.natDegree ≤ k+1) ∧
      (tests B E integer).card ≤ N + N * (4*k+6) ∧
      ∀ t ∈ tests B E integer, Degree ((2*k+2)+(k+1)^2) t.1 := by
  obtain ⟨B,A,hB,hA,hd,hv,hh⟩ := h
  let F := A.filter fun x => ∃ v, (x,v) ∈ S
  have pick (x : F) : ∃ t ∈ S, t.1 = x.val ∧ ∀ v, (x.val,v) ∈ S → t.2 ≤ v := by
    obtain ⟨v,hv⟩ := (Finset.mem_filter.mp x.2).2
    have hs : IsCompact (S ∩ {t | t.1 = x.val}) :=
      hc.inter_right (isClosed_eq continuous_fst continuous_const)
    obtain ⟨t, ht, hmin⟩ := hs.exists_isMinOn ⟨(x.val,v),hv,rfl⟩ continuous_snd.continuousOn
    exact ⟨t,ht.1,ht.2,fun w hw => hmin (show (x.val,w) ∈ _ from ⟨hw,rfl⟩)⟩
  choose t ht using pick
  let E := Finset.univ.image t
  have hE : E.card ≤ N :=
    Finset.card_image_le.trans (by
      rw [Finset.card_univ, Fintype.card_coe]
      exact (Finset.card_filter_le _ _).trans hA)
  have deg : ∀ p ∈ B, p.P.natDegree ≤ k+2 ∧ p.Q.natDegree ≤ k+1 :=
    fun p hp => ⟨(hv p hp).1.degP, (hv p hp).1.degQ⟩
  have degree (y : ℝ × ℝ) (hy : y ∈ tests B E integer) :
      Degree ((2*k+2)+(k+1)^2) y.1 := by
    rcases Finset.mem_union.mp hy with he | hw
    · obtain ⟨x,_,rfl⟩ := Finset.mem_image.mp he
      rw [(ht x).2.1]
      have dx := hd x (Finset.mem_filter.mp x.2).1
      exact ⟨dx.1, dx.2.trans (by omega)⟩
    obtain ⟨p,hp,hmem⟩ := Finset.mem_biUnion.mp hw
    have d := (hv p hp).1
    exact trial_degree p d.rat d.degP d.degQ d.left d.right hmem
  refine ⟨B,E,?_,hB,hE,deg,(tests_card E integer deg).trans
    (Nat.add_le_add hE (Nat.mul_le_mul_right _ hB)),degree⟩
  refine ⟨?_, fun p hp => (hv p hp).2, ?_⟩
  · intro y hy
    obtain ⟨x,_,rfl⟩ := Finset.mem_image.mp hy
    exact (ht x).1
  · intro y hy
    rcases hh y hy with he|hp
    · let x : F := ⟨y.1, Finset.mem_filter.mpr ⟨he, y.2, hy⟩⟩
      refine .inl ⟨(t x).2, (ht x).2.2 y.2 hy, ?_⟩
      exact Finset.mem_image.mpr ⟨x, Finset.mem_univ _, Prod.ext (ht x).2.1 rfl⟩
    · exact .inr hp

end Parts
end Minlp.LinkingOracle
