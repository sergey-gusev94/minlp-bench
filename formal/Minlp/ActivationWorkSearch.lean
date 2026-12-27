module

public import Minlp.ActivationWorkLP

@[expose] public section

/-!
# A finite transcript of the bounded-component reduction

At each stage the search tests the three extensions of each retained
pattern. Each trial contributes a signed system and either a primal or a
dual vector. The next stage is obtained by filtering these replies.
The transcript and the selected representatives have explicit sizes.
-/

noncomputable section
namespace Minlp.ActivationWork

open Finset ActivationFaces ActivationCharts
open ActivationCovers (Components.Index)

variable {I : Type*} {k : ℕ}

abbrev Reply (I : Type*) := (Option (Fin 5) → ℚ) ⊕ (Option (I × Bool) → ℚ)

def Check [Fintype I] (r : I → Row 5) (s : I → Ordering) (k : ℕ) : Reply I → Prop
  | .inl y => Primal r s y ∧ ∀ j, Small k (y j)
  | .inr w => (margin r s).Dual w ∧ ∀ j, Small k (w j)

structure Entry (I : Type*) where
  domain : Finset I
  pattern : I → Ordering
  answer : Reply I

section Trace
variable [Fintype I] [DecidableEq I]

def Entry.checked (r : I → Row 5) (k : ℕ) (a : Entry I) :=
  Check (prefixRows r a.domain) a.pattern k a.answer

inductive Search (r : I → Row 5) (k : ℕ) :
    Finset I → Finset (I → Ordering) → List (Entry I) → Prop
  | start : Search r k ∅ {fun _ => .eq} []
  | step {S : Finset I} {L : Finset (I → Ordering)} {v : List (Entry I)} {i : I}
      (prev : Search r k S L v) (fresh : i ∉ S)
      (f : (I → Ordering) → Reply I)
      (check : ∀ s ∈ trials L i, Check (prefixRows r (insert i S)) s k (f s)) :
      Search r k (insert i S) ((trials L i).filter (fun s => (f s).isLeft))
        (v ++ (trials L i).toList.map (fun s => ⟨insert i S,s,f s⟩))

variable {r : I → Row 5} {S : Finset I} {L : Finset (I → Ordering)} {v : List (Entry I)}

theorem search (hr : Replies r k) (U : Finset I) : ∃ K log, Search r k U K log := by
  classical
  induction U using Finset.induction_on with
  | empty => exact ⟨_,_,.start⟩
  | @insert i U h ih =>
    obtain ⟨L,v,prev⟩ := ih
    have answer (s : I → Ordering) : ∃ w, Check (prefixRows r (insert i U)) s k w := by
      rcases hr (insert i U) s with ⟨yes,no⟩
      by_cases a : ∃ x, signs (prefixRows r (insert i U)) x = s
      · obtain ⟨y,hy⟩ := yes a
        exact ⟨.inl y,hy⟩
      · obtain ⟨w,hw⟩ := no a
        exact ⟨.inr w,hw⟩
    choose f hf using answer
    exact ⟨_,_,.step prev h f fun s _ => hf s⟩

theorem Search.valid (t : Search r k S L v) :
    Tree r S L v.length ∧ ∀ a ∈ v, a.checked r k := by
  induction t with
  | start => exact ⟨.start,by simp⟩
  | @step S L v i _ fresh f ok ih =>
    constructor
    · rw [List.length_append,List.length_map,length_toList]
      refine .extend ih.1 fresh (filter_subset _ _) ?_ ?_
      · intro s hs
        obtain ⟨h,hf⟩ := mem_filter.mp hs
        have ch := ok _ h
        cases he : f s with
        | inl y =>
          rw [he] at ch
          exact ⟨y,ch.1⟩
        | inr w => simp [he] at hf
      · intro s hs hn
        have ch := ok _ hs
        cases he : f s with
        | inl y => exact (hn (mem_filter.mpr ⟨hs,by simp [he]⟩)).elim
        | inr w =>
          rw [he] at ch
          exact ⟨w,ch.1⟩
    · intro a ha
      rcases List.mem_append.mp ha with h|h
      · exact ih.2 a h
      obtain ⟨s,hs,rfl⟩ := List.mem_map.mp h
      exact ok _ (mem_toList.mp hs)

end Trace

/-- Each affine candidate itself can be included in a verification record.
Its lifted row is recovered from the same six bounded evaluations. -/
theorem Input.candidate_row [Fintype I] [DecidableEq I] {P : Block I} {d : ℤ} {N : ℕ}
    (hP : Input P d N) (s : P.Description) (i : I) :
    ∃ r : ActivationCovers.Components.Row 5,
      RowSize r (6*(N+1)^2) ∧ (∀ l, 2 ≤ l.val → r.slope l = 0) ∧
      ∀ h, r.eval (ActivationCovers.Components.lift h) = P.candidate s h i := by
  obtain ⟨r,_,lin,eq⟩ := (P.aff_candidate s i).row
  obtain ⟨e,he,h⟩ := hP.candidates s
  have hp : 0 < (N+1)^2 := by positivity
  exact ⟨r,(interpolate he (r := r) (fun t ht => by rw [eq]; exact h t ht i)).mono
    (by omega),lin,eq⟩

section Cover
variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  [∀ i, DecidableEq (J i)] {D : Model J} {m N : ℕ} {d : ℤ}

abbrev Labels (C : Type*) (m : ℕ) := ActivationCovers.Components.Index C (Fin (4^m)) (2*m)

theorem label_count (C : Type*) [Fintype C] (m : ℕ) :
    Fintype.card (Labels C m) = rows (Fintype.card C) m := by
  unfold Labels ActivationCovers.Components.Index
  rw [Fintype.card_prod,Fintype.card_prod,
    Fintype.card_sum,Fintype.card_fin,Fintype.card_fin,rows,Nat.mul_add,← mul_pow]
  rw [Nat.mul_comm (4^m) (2*m)]
  rfl

open scoped Classical in
structure Prepared (D : Model J) (m N : ℕ) where
  cover : Cover D.block m
  log : List (Entry (Labels C m))
  charts : ∀ i j, ChartSize (cover.table i j) (16*(N+1)^2)
  short : Short cover.record.rows (40*(N+1)^2)
  run : Search cover.record.rows (lbits (rows (Fintype.card C) m) (40*(N+1)^2))
    univ cover.record.faces log
  tests : log.length = cover.record.tests
  samples : ∀ s j,
    let k := lbits (rows (Fintype.card C) m) (40*(N+1)^2)
    Small (k+k) (cover.record.point s j)

theorem prepare (hp : Packed D d N) (hm : ∀ i, Fintype.card (J i) ≤ m) :
    Nonempty (Prepared D m N) := by
  classical
  choose a ind rat lin sound complete size using fun i => (hp.block i).table (hm i)
  obtain ⟨v⟩ := record_exists a rat
  have hs : Short v.rows (40*(N+1)^2) := record_size size v
  have hr := replies hs
  rw [label_count C m] at hr
  obtain ⟨L,log,t⟩ := search hr univ
  obtain ⟨z,hz,sz⟩ := points hr t.valid.1
  choose choice best using fun s : {s : L // Usable a (fun j => z s j)} =>
    ActivationCovers.Components.exists_best a _ s.property
  let r : Record a := ⟨v.rows,v.exactRows,L,log.length,by
    have ht := t.valid.1
    rw [Subsingleton.elim (instDecidableEqFin (4^m)) (fun a b => Classical.propDecidable (a = b))] at ht
    exact ht,z,hz,choice,best⟩
  let cover : Cover D.block m := ⟨a,ind,rat,lin,sound,complete,r⟩
  exact ⟨⟨cover,log,size,hs,t,rfl,sz⟩⟩

open scoped Classical in
theorem Prepared.face_bound (w : Prepared D m N) :
    w.cover.record.faces.card ≤ faces (Fintype.card C) m := by
  have h := w.run.valid.1.face_count
  rw [label_count C m] at h
  exact h

end Cover
end Minlp.ActivationWork
