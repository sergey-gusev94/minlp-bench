module

public import Minlp.AllocationWorkData

@[expose] public section

/-!
# Comparing stationary values

The running maximum is either absent or a score already computed. Its
width bound stays independent of the number of faces and statuses.
-/

noncomputable section
namespace Minlp.AllocationWork
open BorderedZ RationalElimination Finset Problem

structure Trial where
  ok : Run Bool
  value : Run ℚ

def trial {V J : Type*} [Fintype V] [Fintype J] [DecidableEq V] [DecidableEq J]
    (P : Problem V J) (s : V → Option Bool) : Trial :=
  ⟨P.keep s,P.score s⟩

namespace Trial
variable {t : Trial} {b d : ℕ}

def Fits (b d : ℕ) (t : Trial) :=
  Checked b (keepNodes d) t.ok ∧ Sized b (scoreNodes d) t.value

theorem fits {V J : Type*} [Fintype V] [Fintype J] [DecidableEq V] [DecidableEq J]
    {P : Problem V J} (hp : P.InputSize b) (hd : Fintype.card (V ⊕ J) ≤ d)
    (s : V → Option Bool) : Fits b d (trial P s) :=
  ⟨hp.keep s hd,hp.score s hd⟩

def nodes (d : ℕ) := keepNodes d + scoreNodes d + 2

def insert (t : Trial) (v : Option ℚ) :=
  if t.ok.result then some (v.elim t.value.result (max t.value.result)) else v

def cost (t : Trial) (v : Option ℚ) :=
  0 :: max (width t.value.result) (width (v.getD 0)) :: (t.ok.trace ++ t.value.trace)

def aggregate : List Trial → Run (Option ℚ)
  | [] => ⟨none,[]⟩
  | t :: l =>
    let r := aggregate l
    ⟨t.insert r.result,t.cost r.result ++ r.trace⟩

theorem aggregate_eq (l : List Trial) (p : Prop) (β : ℚ) :
    (∀ v, (aggregate l).result = some v → p ∧ v ≤ β) ↔
      ∀ t ∈ l, t.ok.result = true → p ∧ t.value.result ≤ β := by
  induction l with
  | nil => simp [aggregate]
  | cons t l ih =>
    rw [List.forall_mem_cons,← ih]
    simp only [aggregate,insert]
    cases h : t.ok.result <;> cases e : (aggregate l).result <;>
      simp [Option.elim]
    tauto

private theorem Fits.insert (ht : t.Fits b d) (v : Option ℚ)
    (hv : ∀ q, v = some q → Small ((b+1)*nodes d) q) :
    Budget (nodes d) ((b+1)*nodes d) (t.cost v) ∧
      ∀ q, t.insert v = some q → Small ((b+1)*nodes d) q := by
  have hq := ht.2.small.mono (Nat.mul_le_mul_left (b+1)
    (show scoreNodes d ≤ nodes d by unfold nodes; omega))
  have hm : Small ((b+1)*nodes d) (v.getD 0) := by
    cases v with
    | none => exact Small.zero _
    | some v => exact hv _ rfl
  constructor
  · have h1 := Budget.mono ht.1 le_rfl (Nat.mul_le_mul_left (b+1)
      (show keepNodes d ≤ nodes d by unfold nodes; omega))
    have h2 := ht.2.paid.mono le_rfl (Nat.mul_le_mul_left (b+1)
      (show scoreNodes d ≤ nodes d by unfold nodes; omega))
    exact ((h1.append h2).cons (max_le (width_le hq) (width_le hm))).cons (Nat.zero_le _)
  intro q hq'
  unfold Trial.insert at hq'
  split at hq'
  · rw [← Option.some.inj hq']
    cases v with
    | none => exact hq
    | some z =>
      change Small _ (max _ z)
      rcases le_total t.value.result z with h | h
      · rw [max_eq_right h]
        exact hv _ rfl
      · rwa [max_eq_left h]
  exact hv _ hq'

theorem aggregate_size {l : List Trial} (h : ∀ t ∈ l, Fits b d t) :
    Budget (l.length * nodes d) ((b+1)*nodes d) (aggregate l).trace ∧
      ∀ q, (aggregate l).result = some q → Small ((b+1)*nodes d) q := by
  induction l with
  | nil => exact ⟨⟨by simp [aggregate],by simp [aggregate]⟩,by simp [aggregate]⟩
  | cons t l ih =>
    obtain ⟨ht,hl⟩ := List.forall_mem_cons.mp h
    obtain ⟨hb,hv⟩ := ih hl
    obtain ⟨hc,hs⟩ := ht.insert _ hv
    rw [List.length_cons,Nat.succ_mul,Nat.add_comm]
    exact ⟨hc.append hb,hs⟩

end Trial

inductive Answer
  | empty
  | unbounded
  | finite (q : ℚ)

def Answer.below (β : ℚ) : Answer → Prop
  | .empty => True
  | .unbounded => False
  | .finite q => q ≤ β

/-- Negative square weights only imply unboundedness if a feasible
allocation exists. -/
def report (signs : Run Bool) (l : List Trial) : Run Answer :=
  let r := Trial.aggregate l
  let a := match r.result with
    | none => Answer.empty
    | some q => if signs.result then Answer.finite q else Answer.unbounded
  ⟨a,0 :: 0 :: (signs.trace ++ r.trace)⟩

theorem report_eq (signs : Run Bool) (l : List Trial) (β : ℚ) :
    Answer.below β (report signs l).result ↔
      ∀ t ∈ l, t.ok.result = true → signs.result = true ∧ t.value.result ≤ β := by
  rw [← Trial.aggregate_eq]
  simp only [report]
  cases (Trial.aggregate l).result <;> cases signs.result <;> simp [Answer.below]

theorem report_size {b d n : ℕ} {l : List Trial} {signs : Run Bool}
    (hs : Budget n (b+1) signs.trace) (h : ∀ t ∈ l, Trial.Fits b d t) :
    Budget (n+l.length * Trial.nodes d+2) ((b+1)*Trial.nodes d) (report signs l).trace := by
  have m : 0 < Trial.nodes d := by unfold Trial.nodes; omega
  have hb := hs.mono le_rfl (Nat.le_mul_of_pos_right _ m)
  exact ((hb.append (Trial.aggregate_size h).1).cons (Nat.zero_le _)).cons (Nat.zero_le _)

end Minlp.AllocationWork
