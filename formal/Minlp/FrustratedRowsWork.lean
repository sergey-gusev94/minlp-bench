module

public import Minlp.FrustratedRows
public import Minlp.ShortestPathWork

@[expose] public section

/-!
# Linear scans for odd masks and opposite pairs

One step can read a bounded number of indexed entries, compare exact
values and write a bounded number of entries. Insertion into a two-entry
list and inspecting one pair of candidates are constant-size steps.
-/

noncomputable section
namespace Minlp.Frustrated
open ShortestPathWork Finset
open scoped Classical

section Masks

variable {E : Type*} [DecidableEq E] (t : E → ℝ)

structure MaskState (E : Type*) where
  bits : E → Bool
  sign : ℝ
  least : E

def maskPass (i : E) : List E → Run (MaskState E)
  | [] => ⟨⟨fun _ => false,1,i⟩,0⟩
  | e::l =>
    let r := maskPass i l
    let b := nearest t e
    let k := if |1-2*t e| ≤ |1-2*t r.val.least| then e else r.val.least
    ⟨⟨Function.update r.val.bits e b, mark b * r.val.sign,k⟩,r.steps+1⟩

private theorem maskPass_spec (i : E) (l : List E) (nd : l.Nodup) :
    let r := maskPass t i l
    r.steps = l.length ∧ r.val.sign = ∏ e ∈ l.toFinset, mark (nearest t e) ∧
    ∀ e ∈ l, r.val.bits e = nearest t e ∧ |1-2*t r.val.least| ≤ |1-2*t e| := by
  induction l with
  | nil => simp [maskPass]
  | cons a l ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    obtain ⟨work,sign,rest⟩ := ih nd
    have ff : a ∉ l.toFinset := by simpa using fresh
    refine ⟨by simp [maskPass,work],by simp [maskPass,sign,prod_insert ff],fun e he => ?_⟩
    rcases List.mem_cons.mp he with rfl | old
    · simp only [maskPass,Function.update_self,true_and]
      split
      · exact le_rfl
      exact le_of_not_ge ‹_›
    obtain ⟨bit,le⟩ := rest e old
    have ne : e ≠ a := fun h => fresh (h ▸ old)
    simp only [maskPass,Function.update_of_ne ne,bit,true_and]
    split
    · exact le_trans ‹_› le
    exact le

variable [Fintype E]

/-- Any edge of a nonempty cycle can initialize the minimum. -/
def chooseMask (i : E) : Run (E → Bool) :=
  let r := maskPass t i univ.toList
  ⟨if r.val.sign = -1 then r.val.bits else flip r.val.bits r.val.least,r.steps + 1⟩

theorem chooseMask_spec (i : E) :
    let r := chooseMask t i
    r.steps = Fintype.card E + 1 ∧ parity r.val = -1 ∧
      ∀ b, parity b = -1 → score t r.val ≤ score t b := by
  obtain ⟨work,sign,rest⟩ := maskPass_spec t i univ.toList (nodup_toList _)
  rw [toList_toFinset] at sign
  have bits : (maskPass t i univ.toList).val.bits = nearest t :=
    funext fun e => (rest e (by simp)).1
  have h := best_mask t (maskPass t i univ.toList).val.least (fun e => (rest e (by simp)).2)
  have eq : (maskPass t i univ.toList).val.sign = parity (nearest t) := sign
  by_cases test : parity (nearest t) = -1 <;>
    simpa only [chooseMask,bits,work,length_toList,card_univ,true_and,eq,test,ite_true,
      ite_false] using h

end Masks

namespace Short
variable {V : Type*}

def trim (c : V → ℝ) (A : Finset V) :=
  if h : 2 < A.card then
    A.erase (A.exists_max_image c (card_pos.mp (by omega))).choose
  else A

private theorem trim_spec (c : V → ℝ) (A : Finset V) (size : A.card ≤ 3) :
    (trim c A).card ≤ 2 ∧ trim c A ⊆ A ∧
    ∀ x ∈ A, ∀ z, x ≠ z → ∃ y ∈ trim c A, y ≠ z ∧ c y ≤ c x := by
  unfold trim
  split
  next h =>
    let a := (A.exists_max_image c (card_pos.mp (by omega))).choose
    obtain ⟨ha,largest⟩ := (A.exists_max_image c (card_pos.mp (by omega))).choose_spec
    refine ⟨by rw [card_erase_of_mem ha]; omega,erase_subset ..,fun x hx z ne => ?_⟩
    by_cases eq : x = a
    · subst x
      have room : 0 < ((A.erase a).erase z).card := by
        have le := card_le_card (show A.erase a ⊆ insert z ((A.erase a).erase z) from
          fun y hy => by by_cases hh : y = z <;> simp [hh,hy])
        have hi := card_insert_le z ((A.erase a).erase z)
        have cnt : (A.erase a).card = A.card - 1 := card_erase_of_mem ha
        omega
      obtain ⟨y,hy⟩ := card_pos.mp room
      obtain ⟨hz,mem⟩ := mem_erase.mp hy
      exact ⟨y,mem,hz,largest y (mem_erase.mp mem).2⟩
    exact ⟨x,mem_erase.mpr ⟨eq,hx⟩,ne,le_rfl⟩
  next h =>
    exact ⟨by omega,Subset.rfl,fun x hx _ ne => ⟨x,hx,ne,le_rfl⟩⟩

/-- Keep the best two distinct middle vertices for a fixed parity.
Only three entries can be present before trimming. -/
def keep (c : V → ℝ) : List V → Run (Finset V)
  | [] => ⟨∅,0⟩
  | q::l =>
    let r := keep c l
    ⟨trim c (insert q r.val),r.steps+1⟩

theorem keep_spec (c : V → ℝ) (l : List V) :
    let r := keep c l
    r.steps = l.length ∧ r.val.card ≤ 2 ∧ (∀ q ∈ r.val, q ∈ l) ∧
      ∀ q ∈ l, ∀ z, q ≠ z → ∃ x ∈ r.val, x ≠ z ∧ c x ≤ c q := by
  induction l with
  | nil => simp [keep]
  | cons a l ih =>
    obtain ⟨work,size,sub,good⟩ := ih
    obtain ⟨small,subset,cover⟩ := trim_spec c (insert a (keep c l).val)
      ((card_insert_le ..).trans (Nat.succ_le_succ size))
    refine ⟨by simp [keep,work],small,fun q hq => ?_,fun q hq z ne => ?_⟩
    · rcases mem_insert.mp (subset hq) with rfl | old
      · exact List.mem_cons_self
      exact List.mem_cons_of_mem _ (sub _ old)
    rcases List.mem_cons.mp hq with rfl | old
    · exact cover _ (mem_insert_self ..) z ne
    obtain ⟨x,hx,hz,le⟩ := good q old z ne
    obtain ⟨y,hy,ne',le'⟩ := cover x (mem_insert_of_mem hx) z hz
    exact ⟨y,hy,ne',le'.trans le⟩

def pairs (s t : Finset V) := (s ×ˢ t).filter (fun a => a.1 ≠ a.2)

def bestPair (a b : V → ℝ) (l : List V) : Run (Option (V × V)) :=
  let s := keep a l
  let t := keep b l
  let C := pairs s.val t.val
  let w p := a p.1 + b p.2
  let pick := if h : C.Nonempty then some (C.exists_min_image w h).choose else none
  ⟨pick,s.steps + t.steps + s.val.card * t.val.card + C.card + 1⟩

/-- All distinct pairs are covered, including ties. The returned pair
itself minimizes the sum among the possible distinct middle vertices. -/
theorem bestPair_spec (a b : V → ℝ) (l : List V) :
    (bestPair a b l).steps ≤ 2*l.length + 9 ∧
    match (bestPair a b l).val with
    | none => ∀ x ∈ l, ∀ y ∈ l, x = y
    | some (x,y) => x ∈ l ∧ y ∈ l ∧ x ≠ y ∧
      ∀ i ∈ l, ∀ j ∈ l, i ≠ j → a x + b y ≤ a i + b j := by
  obtain ⟨wa,sa,suba,ca⟩ := keep_spec a l
  obtain ⟨wb,sb,subb,cb⟩ := keep_spec b l
  let C := pairs (keep a l).val (keep b l).val
  have test (i) (hi : i ∈ l) (j) (hj : j ∈ l) (ne : i ≠ j) :
      ∃ p ∈ C, a p.1 + b p.2 ≤ a i + b j := by
    obtain ⟨x,hx,hj',le⟩ := ca i hi j ne
    obtain ⟨y,hy,hx',le'⟩ := cb j hj x hj'.symm
    exact ⟨(x,y),mem_filter.mpr ⟨mem_product.mpr ⟨hx,hy⟩,hx'.symm⟩,add_le_add le le'⟩
  constructor
  · have small := Nat.mul_le_mul sa sb
    have sz : C.card ≤ (keep a l).val.card * (keep b l).val.card := by
      rw [← card_product]
      exact card_le_card (filter_subset ..)
    unfold C at sz
    simp only [bestPair,wa,wb]
    omega
  unfold bestPair
  dsimp only
  by_cases h : C.Nonempty
  · rw [dite_eq_left h]
    obtain ⟨hp,best⟩ := (C.exists_min_image (fun p => a p.1 + b p.2) h).choose_spec
    obtain ⟨mem,ne⟩ := mem_filter.mp hp
    obtain ⟨ha,hb⟩ := mem_product.mp mem
    refine ⟨suba _ ha,subb _ hb,ne,fun i hi j hj hne => ?_⟩
    obtain ⟨p,hp,le⟩ := test i hi j hj hne
    exact (best p hp).trans le
  · rw [dite_eq_right h]
    intro i hi j hj
    by_contra ne
    obtain ⟨p,hp,_⟩ := test i hi j hj ne
    exact h ⟨p,hp⟩

end Short
end Minlp.Frustrated
