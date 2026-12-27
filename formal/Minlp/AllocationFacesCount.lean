module

public import Minlp.AllocationRational

@[expose] public section

/-!
# Number of stationary systems for rational allocation support

For every enumerated face, assign statuses only on its free set. The
uncapped computation omits all upper statuses since its cap of two
cannot bind. Each listed allocation is the unique solution in allocation
coordinates of at least one of the resulting systems.
-/

noncomputable section

open Finset Module
open scoped Classical

namespace Minlp.AllocationSupport.Rational

variable {V J L : Type*} {E : V → V → Prop} [DecidableEq V]

def alphabet (caps : Bool) : Finset (Option Bool) :=
  if caps then univ else {none,some false}

def statuses (caps : Bool) (F : Finset V) : Finset (V → Option Bool) :=
  univ.image (fun a : F → ↥(alphabet caps) =>
    fun i => if hi : i ∈ F then (a ⟨i,hi⟩).val else some false)

theorem mem_statuses {caps : Bool} {F : Finset V} {s : V → Option Bool} :
    s ∈ statuses caps F ↔
      (∀ i ∈ F, s i ∈ alphabet caps) ∧ (∀ i, i ∉ F → s i = some false) := by
  constructor
  · intro h
    obtain ⟨a,_,rfl⟩ := mem_image.mp h
    exact ⟨fun i hi => by simpa only [dite_eq_left hi] using (a ⟨i,hi⟩).property,
      fun i hi => dite_eq_right hi⟩
  rintro ⟨inside,outside⟩
  refine mem_image.mpr ⟨fun i => ⟨s i,inside i i.property⟩,mem_univ _,?_⟩
  funext i
  by_cases h : i ∈ F
  · simp [h]
  simp [h,outside i h]

theorem card_statuses (caps : Bool) (F : Finset V) :
    (statuses caps F).card = (if caps then 3 else 2)^F.card := by
  rw [statuses,card_image_of_injective,card_univ,Fintype.card_fun,Fintype.card_coe,
    Fintype.card_coe]
  · cases caps <;> simp [alphabet,Fintype.card_option]
  intro a b h
  funext i
  exact Subtype.ext (by simpa only [dite_eq_left i.property] using congrFun h i.val)

variable [Fintype V] [Fintype J] [Fintype L] [DecidableRel E]
    (A : J → V → ℚ) (h : J → ℚ) (u : V → ℚ) (D : Direction E L) (ℓ : L → V) (k : ℕ)

open AllocationStationary

/-- The enumeration contains one linear system per face and local status. -/
def systemCount (caps : Bool) : ℕ :=
  ∑ p ∈ faces (rows A) E k, (statuses caps p.2).card

omit [Fintype J] [Fintype L] [DecidableRel E] in
theorem systemCount_le (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (caps : Bool) :
    systemCount (E := E) A k caps ≤ choices (Fintype.card V) k *
      choices (Fintype.card V + (edges E).card) (finrank ℝ (LinearMap.range (rows A))) *
      (if caps then 3 else 2)^(2 * finrank ℝ (LinearMap.range (rows A))) := by
  refine le_trans ?_ (Nat.mul_le_mul_right _ (card_faces (rows A) E k))
  apply sum_le_card_nsmul
  rintro ⟨T,F⟩ hf
  rw [card_statuses]
  exact Nat.pow_le_pow_right (by cases caps <;> decide) (face_bounds color hc hf).1

private theorem list_count (caps : Bool)
    (keep : ∀ T F, (T,F) ∈ faces (rows A) E k → ∀ s y,
      Candidate A h (faceLower u T) (faceUpper u T F) (D.matrix ℓ) D.linear s y →
      ∀ i ∈ F, s i ∈ alphabet caps) :
    (finite_listed A h u D ℓ k).toFinset.card ≤ systemCount (E := E) A k caps := by
  let results := (finite_listed A h u D ℓ k).toFinset
  let solved (p : Finset V × Finset V) (s : V → Option Bool) :=
    results.filter (Candidate A h (faceLower u p.1) (faceUpper u p.1 p.2)
      (D.matrix ℓ) D.linear s)
  let onFace (p : Finset V × Finset V) := (statuses caps p.2).biUnion (solved p)
  have sub : results ⊆ (faces (rows A) E k).biUnion onFace := by
    intro y hy
    obtain ⟨T,F,hp,s,c⟩ := (Set.Finite.mem_toFinset _).mp hy
    have mem : s ∈ statuses caps F := mem_statuses.mpr
      ⟨keep T F hp s y c, fun i hi => c.canonical i (face_fixed u T F i hi)⟩
    exact mem_biUnion.mpr ⟨(T,F),hp,mem_biUnion.mpr ⟨s,mem,mem_filter.mpr ⟨hy,c⟩⟩⟩
  refine (card_le_card sub).trans (card_biUnion_le.trans (sum_le_sum fun p _ => ?_))
  have bound (s) (_ : s ∈ statuses caps p.2) : (solved p s).card ≤ 1 :=
    card_le_one.mpr fun _ hy _ hz => Candidate.unique (mem_filter.mp hy).2 (mem_filter.mp hz).2
  simpa [onFace] using card_biUnion_le_card_mul _ _ _ bound


/-- The capped support search needs at most three choices for each
of at most twice the rank many free coordinates per face. -/
theorem capped_count (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j) :
    (finite_listed A h u D ℓ k).toFinset.card ≤ systemCount (E := E) A k true ∧
    systemCount (E := E) A k true ≤ choices (Fintype.card V) k *
      choices (Fintype.card V + (edges E).card) (finrank ℝ (LinearMap.range (rows A))) *
      3^(2 * finrank ℝ (LinearMap.range (rows A))) :=
  ⟨list_count A h u D ℓ k true (by intros; simp [alphabet]),
    systemCount_le A k color hc true⟩

/-- With conservation, the artificial upper bound of two never binds.
Lower and free statuses suffice on every uncapped slice. -/
theorem uncapped_count (color : V → Bool) (hc : ∀ i j, E i j → color i ≠ color j)
    (hm : ∀ x, rows A x = point h → (∑ i, x i) = 1) :
    (finite_listed A h (fun _ => 2) D ℓ 0).toFinset.card ≤ systemCount (E := E) A 0 false ∧
    systemCount (E := E) A 0 false ≤
      choices (Fintype.card V + (edges E).card) (finrank ℝ (LinearMap.range (rows A))) *
      2^(2 * finrank ℝ (LinearMap.range (rows A))) := by
  constructor
  · apply list_count
    intro T F _ s y c i hi
    have ne : s i ≠ some true := by
      intro upper
      have nonneg (j) (_ : j ∈ (univ : Finset V)) : 0 ≤ point y j := by
        apply le_trans _ (c.feasible.1 j).1
        unfold faceLower
        split <;> norm_num
      have le := single_le_sum (f := point y) nonneg (mem_univ i)
      rw [hm (point y) (funext c.feasible.2)] at le
      have eq : point y i = 2 := by
        simpa [point,faceUpper,hi] using c.stationary.upper i upper
      rw [eq] at le
      exact one_lt_two.not_ge le
    cases e : s i with
    | none => simp [alphabet]
    | some b =>
      cases b with
      | false => simp [alphabet]
      | true => exact (ne e).elim
  have zero : choices (Fintype.card V) 0 = 1 := by simp [choices]
  simpa [zero] using systemCount_le A 0 color hc false

end Minlp.AllocationSupport.Rational
