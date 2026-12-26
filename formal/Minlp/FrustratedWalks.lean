module

public import Minlp.FrustratedPacking

@[expose] public section

/-!
# Signed double covers and extraction of simple cycles

An arc records its starting vertex and its traversal label. For packing, the
label is an edge. For separation it also specifies whether to complement
the edge. A sublist certificate preserves multiplicities and all nonnegative
edge prices at once.
-/

noncomputable section
namespace Minlp.Frustrated

variable {V E : Type*} (R : V → E → V → Prop) (b : E → Bool)

def Walk : V → List (V × E) → V → Prop
  | i, [], j => i = j
  | i, (w,e)::l, j => i = w ∧ ∃ k, R i e k ∧ Walk k l j

def Cover : V → Bool → List (V × E) → V → Bool → Prop
  | i, p, [], j, q => i = j ∧ p = q
  | i, p, (w,e)::l, j, q => i = w ∧ ∃ k, R i e k ∧ Cover k (p ^^ b e) l j q

def mask (l : List (V × E)) := ((l.map Prod.snd).map (fun e => mark (b e))).prod
def cost (d : E → ℝ) (l : List (V × E)) := ((l.map Prod.snd).map d).sum

theorem mark_mul (p q : Bool) : mark (p ^^ q) = mark p * mark q := by
  cases p <;> cases q <;> simp [mark]

theorem cover_iff (i : V) (p : Bool) (l : List (V × E)) (j : V) (q : Bool) :
    Cover R b i p l j q ↔ Walk R i l j ∧ mark p * mask b l = mark q := by
  induction l generalizing i p with
  | nil => cases p <;> cases q <;> norm_num [Cover,Walk,mask,mark]
  | cons a l ih =>
    rcases a with ⟨w,e⟩
    simp only [Cover, Walk, ih, mark_mul,mask,List.map_cons,List.prod_cons,mul_assoc]
    grind

theorem opposite (i : V) (l : List (V × E)) :
    Cover R b i false l i true ↔ Walk R i l i ∧ mask b l = -1 := by
  rw [cover_iff]
  simp [mark]

private theorem append_iff (i j : V) (l r : List (V × E)) :
    Walk R i (l++r) j ↔ ∃ k, Walk R i l k ∧ Walk R k r j := by
  induction l generalizing i with
  | nil => simp [Walk]
  | cons a l ih =>
    rcases a with ⟨w,e⟩
    simp only [List.cons_append,Walk,ih]
    grind

private theorem repeated {l : List (V × E)} (h : ¬(l.map Prod.fst).Nodup) :
    ∃ p q r i e f, l = p ++ (i,e) :: q ++ (i,f) :: r := by
  induction l with
  | nil => simp at h
  | cons a l ih =>
    rcases a with ⟨i,e⟩
    by_cases hn : i ∈ l.map Prod.fst
    · obtain ⟨⟨j,f⟩,hf,hj⟩ := List.mem_map.mp hn
      change j = i at hj
      subst j
      obtain ⟨q,r,he⟩ := List.mem_iff_append.mp hf
      exact ⟨[],q,r,i,e,f,by simp [he]⟩
    · have ht : ¬(l.map Prod.fst).Nodup := by simpa [hn] using h
      obtain ⟨p,q,r,j,a,f,he⟩ := ih ht
      exact ⟨(i,e)::p,q,r,j,a,f,by simp [he]⟩

private theorem mask_pm (l : List (V × E)) : mask b l = 1 ∨ mask b l = -1 := by
  induction l with
  | nil => simp [mask]
  | cons a l ih =>
    have h : mask b (a::l) = mark (b a.2) * mask b l := rfl
    rw [h]
    cases b a.2 <;> rcases ih with h1|h1 <;> simp [mark,h1]

/-- Splitting at a repeated start leaves an odd part. A return along a
single edge is handled separately below, depending on the oracle. -/
theorem split_odd {l : List (V × E)} {i : V} (w : Walk R i l i) (h : mask b l = -1) :
    ∃ k t, Walk R k t k ∧ mask b t = -1 ∧ (t.map Prod.fst).Nodup ∧ t.Sublist l := by
  by_cases nd : (l.map Prod.fst).Nodup
  · exact ⟨i,l,w,h,nd,List.Sublist.refl _⟩
  obtain ⟨p,q,r,j,e,f,he⟩ := repeated nd
  subst l
  obtain ⟨k,hw,hr⟩ := (append_iff R _ _ _ _).mp w
  have eq : k = j := hr.1
  subst k
  obtain ⟨a,hp,hq⟩ := (append_iff R _ _ _ _).mp hw
  have eq : a = j := hq.1
  subst a
  rcases mask_pm b ((j,e)::q) with good|bad
  · have hs : mask b (p ++ (j,f)::r) = -1 := by
      have hh : mask b (p ++ (j,e)::q ++ (j,f)::r) =
          mask b p * mask b ((j,e)::q) * mask b ((j,f)::r) := by
        simp only [mask,List.map_append,List.prod_append]
      rw [hh,good,mul_one] at h
      simpa only [mask,List.map_append,List.prod_append] using h
    have wh := (append_iff R _ _ _ _).mpr ⟨j,hp,hr⟩
    obtain ⟨k,t,wt,ht,nt,sub⟩ := split_odd wh hs
    exact ⟨k,t,wt,ht,nt,sub.trans ((List.sublist_append_left _ _).append_right _)⟩
  · obtain ⟨k,t,wt,ht,nt,sub⟩ := split_odd hq bad
    exact ⟨k,t,wt,ht,nt,sub.trans ((List.sublist_append_right _ _).trans
      (List.sublist_append_left _ _))⟩
termination_by l.length
decreasing_by all_goals subst_vars; simp_all only [List.length_append,List.length_cons]; omega

theorem cheaper {l t : List (V × E)} {d : E → ℝ} (nn : ∀ e, 0 ≤ d e)
    (hs : t.Sublist l) : cost d t ≤ cost d l := by
  apply ((hs.map Prod.snd).map d).sum_le_sum
  intro x hx
  obtain ⟨e,_,rfl⟩ := List.mem_map.mp hx
  exact nn e

def Cycle (k : V) (t : List (V × E)) :=
  Walk R k t k ∧ mask b t = -1 ∧ (t.map Prod.fst).Nodup ∧ 3 ≤ t.length

/-- The only shorter odd closed walk in a loopless graph would be
an odd pair of opposite traversals. -/
private theorem short {l : List (V × E)} {i : V} (w : Walk R i l i)
    (h : mask b l = -1) (loopless : ∀ u e, ¬R u e u) (hs : l.length < 3) :
    ∃ j e f, l = [(i,e),(j,f)] ∧ R i e j ∧ R j f i ∧ b e ≠ b f := by
  match l with
  | [] => norm_num [mask] at h
  | [(j,e)] =>
    simp only [Walk,exists_eq_right] at w
    exact False.elim (loopless i e w.2)
  | [(j,e),(k,f)] =>
    obtain ⟨rfl,y,he,rfl,z,hf,hz⟩ := w
    change z = i at hz
    subst z
    refine ⟨y,e,f,rfl,he,hf,?_⟩
    intro heq
    cases hx : b f <;> norm_num [mask,heq,hx,mark] at h
  | _::_::_::_ => simp at hs; omega

/-- For packing, reversed traversals have the same mark. An opposite-copy
path therefore contains a simple odd cycle no longer than it. -/
theorem packing_oracle (loopless : ∀ u e, ¬R u e u)
    (rev : ∀ i e j f, R i e j → R j f i → b e = b f)
    {d : E → ℝ} (nn : ∀ e, 0 ≤ d e) {l : List (V × E)} {i : V}
    (hw : Cover R b i false l i true) :
    ∃ k t, Cycle R b k t ∧ t.Sublist l ∧ cost d t ≤ cost d l := by
  obtain ⟨w,h⟩ := (opposite R b i l).mp hw
  obtain ⟨k,t,wt,ht,nt,sub⟩ := split_odd R b w h
  refine ⟨k,t,⟨wt,ht,nt,?_⟩,sub,cheaper nn sub⟩
  by_contra! hs
  obtain ⟨j,e,f,_,he,hf,ne⟩ := short R b wt ht loopless hs
  exact ne (rev k e j f he hf)

/-- For separation, odd opposite traversals cost one at the clipped
point. Scanning every start detects a violation iff a violated cycle exists. -/
theorem separation_oracle (loopless : ∀ u e, ¬R u e u)
    {d : E → ℝ} (nn : ∀ e, 0 ≤ d e)
    (back : ∀ i e j f, R i e j → R j f i → b e ≠ b f → 1 ≤ d e+d f)
    {r : ℝ} (hr : r ≤ 1) :
    (∃ i l, Cover R b i false l i true ∧ cost d l < r) ↔
    ∃ k t, Cycle R b k t ∧ cost d t < r := by
  constructor
  · rintro ⟨i,l,hw,hl⟩
    obtain ⟨w,h⟩ := (opposite R b i l).mp hw
    obtain ⟨k,t,wt,ht,nt,sub⟩ := split_odd R b w h
    have small := lt_of_le_of_lt (cheaper nn sub) hl
    refine ⟨k,t,⟨wt,ht,nt,?_⟩,small⟩
    by_contra! hs
    obtain ⟨j,e,f,rfl,he,hf,ne⟩ := short R b wt ht loopless hs
    have big := back k e j f he hf ne
    simp [cost] at small
    linarith
  · rintro ⟨k,t,⟨wt,ht,_⟩,h⟩
    exact ⟨k,t,(opposite R b k t).mpr ⟨wt,ht⟩,h⟩

section Multisets

variable (u v : E → V)

def Edge (i : V) (e : E) (j : V) :=
  (u e = i ∧ v e = j) ∨ (u e = j ∧ v e = i)

private def boundary (l : List E) (z : V → ℝ) :=
  (l.map (fun e => z (u e)*z (v e))).prod

private def Signs (z : V → ℝ) := ∀ i, z i = -1 ∨ z i = 1

private theorem Signs.sq {z : V → ℝ} (h : Signs z) (i : V) : z i * z i = 1 := by
  rcases h i with hi|hi <;> simp [hi]

private theorem Signs.cancel {z : V → ℝ} (h : Signs z) {i j k : V} {p : ℝ}
    (hp : z i * z k * p = z i * z j) : p = z k * z j := by
  rcases h i with hi|hi <;> rcases h k with hk|hk <;> rw [hi,hk] at hp <;> rw [hk] <;> linarith

private theorem next_edge {l : List E} {i j : V} (ne : i ≠ j)
    (h : ∀ z, Signs z → boundary u v l z = z i * z j) :
    ∃ e ∈ l, ∃ k, Edge u v i e k := by
  classical
  by_contra! hn
  let z : V → ℝ := fun a => if i = a then -1 else 1
  have hz : Signs z := fun a => by dsimp [z]; split <;> simp
  have he : boundary u v l z = 1 := by
    apply List.prod_eq_one
    intro x hx
    obtain ⟨e,he,rfl⟩ := List.mem_map.mp hx
    have h1 : i ≠ u e := fun h' => hn e he (v e) (Or.inl ⟨h'.symm,rfl⟩)
    have h2 : i ≠ v e := fun h' => hn e he (u e) (Or.inr ⟨rfl,h'.symm⟩)
    simp [z,h1,h2]
  rw [h z hz] at he
  norm_num [z,ne] at he

/-- Remove a trail between the two odd endpoints, leaving an even remainder. -/
private theorem trail {l : List E} {i j : V}
    (h : ∀ z, Signs z → boundary u v l z = z i * z j) :
    ∃ t r, Walk (Edge u v) i t j ∧ l.Perm (t.map Prod.snd ++ r) ∧
      ∀ z, Signs z → boundary u v r z = 1 := by
  classical
  by_cases ne : i = j
  · subst j
    exact ⟨[],l,rfl,List.Perm.refl _,fun z hz => (h z hz).trans (hz.sq i)⟩
  obtain ⟨e,he,k,hek⟩ := next_edge u v ne h
  have hp := List.perm_cons_erase he
  have hr (z : V → ℝ) (hz : Signs z) : boundary u v (l.erase e) z = z k * z j := by
    apply hz.cancel (i := i)
    have hm := (hp.map (fun a => z (u a) * z (v a))).prod_eq
    change boundary u v l z = z (u e)*z (v e)*boundary u v (l.erase e) z at hm
    have eq : z (u e)*z (v e) = z i*z k := by
      rcases hek with ⟨h1,h2⟩|⟨h1,h2⟩ <;> simp [h1,h2,mul_comm]
    rw [← eq,← hm,h z hz]
  obtain ⟨t,r,wt,perm,rest⟩ := trail hr
  exact ⟨(i,e)::t,r,⟨rfl,k,hek,wt⟩,hp.trans (perm.cons e),rest⟩
termination_by l.length
decreasing_by
  have hh := hp.length_eq
  simp only [List.length_cons] at hh
  omega

private theorem odd_closed {l : List E} (h : ∀ z, Signs z → boundary u v l z = 1)
    (odd : (l.map (fun e => mark (b e))).prod = -1) :
    ∃ i t, Cover (Edge u v) b i false t i true ∧ (t.map Prod.snd).Subperm l := by
  cases l with
  | nil => norm_num at odd
  | cons e l =>
    have hr (z : V → ℝ) (hz : Signs z) : boundary u v l z = z (v e) * z (u e) := by
      apply hz.cancel (i := u e)
      rw [hz.sq]
      exact h z hz
    obtain ⟨t,r,wt,perm,rest⟩ := trail u v hr
    let w := (u e,e)::t
    have hp : (e::l).Perm (w.map Prod.snd ++ r) := perm.cons e
    rcases mask_pm b w with even|hw
    · have eq := (hp.map (fun a => mark (b a))).prod_eq
      rw [List.map_append,List.prod_append, odd, show
        ((w.map Prod.snd).map (fun a => mark (b a))).prod = 1 from even,one_mul] at eq
      obtain ⟨j,p,hp',sub⟩ := odd_closed rest eq.symm
      exact ⟨j,p,hp',sub.trans ((List.sublist_append_right _ _).subperm.trans hp.symm.subperm)⟩
    · have walk : Walk (Edge u v) (u e) w (u e) :=
        ⟨rfl,v e,Or.inl ⟨rfl,rfl⟩,wt⟩
      exact ⟨u e,w,(opposite _ _ _ _).mpr ⟨walk,hw⟩,
        (List.sublist_append_left _ _).subperm.trans hp.symm.subperm⟩
termination_by l.length
decreasing_by
  have hh := perm.length_eq
  simp only [List.length_append,List.length_map] at hh
  subst_vars
  simp only [List.length_cons]
  omega

private theorem list_prod [Fintype E] [DecidableEq E] (l : List E) (z : E → ℝ) :
    (l.map z).prod = ∏ e, z e ^ l.count e := by
  induction l with
  | nil => simp
  | cons e l ih =>
    simp only [List.map_cons,List.prod_cons,ih,List.count_cons,pow_add,
      Finset.prod_mul_distrib]
    simp [mul_comm]

open Finset

private theorem realize [DecidableEq E] (s : Finset E) (m : E → ℕ) :
    ∃ l : List E, (∀ e, l.count e = if e ∈ s then m e else 0) ∧
      l.length = ∑ e ∈ s, m e := by
  induction s using Finset.induction_on with
  | empty => exact ⟨[],by simp⟩
  | @insert a s ha ih =>
    obtain ⟨l,hc,hl⟩ := ih
    refine ⟨List.replicate (m a) a ++ l,?_,by simp [hl,sum_insert ha]⟩
    intro e
    by_cases he : e = a
    · subst e
      simp [hc,ha]
    · simp [List.count_replicate,he,Ne.symm he,hc]

/-- Replace a multiset packing column by one simple cycle without
increasing the load on *any* edge. The sign consistency premise holds
for a simple undirected atom graph. -/
theorem extract [Fintype E] [DecidableEq E] [Fintype V] [DecidableEq V] (m : E → ℕ)
    (loopless : ∀ e, u e ≠ v e)
    (rev : ∀ i e j f, Edge u v i e j → Edge u v j f i → b e = b f)
    (h : Eulerian u v m) (odd : OddMask m b) :
    3 ≤ ∑ e, m e ∧ ∃ k t, Cycle (Edge u v) b k t ∧
      ∀ e, (t.map Prod.snd).count e ≤ m e := by
  obtain ⟨l,hc,hl⟩ := realize univ m
  simp only [mem_univ,ite_true] at hc
  have h0 (z : V → ℝ) (hz : Signs z) : boundary u v l z = 1 := by
    unfold boundary
    rw [list_prod]
    simp_rw [hc]
    exact even_prod u v m h z hz
  have ho : (l.map (fun e => mark (b e))).prod = -1 := by
    rw [list_prod]
    simp_rw [hc]
    exact odd_prod m b odd
  obtain ⟨i,w,hw,hs⟩ := odd_closed b u v h0 ho
  have ln (i e) : ¬Edge u v i e i := by
    rintro (⟨g,k⟩|⟨g,k⟩) <;> exact loopless e (g.trans k.symm)
  obtain ⟨k,t,ht,hs',_⟩ := packing_oracle (Edge u v) b ln rev (d := fun _ => 0)
    (fun _ => le_rfl) hw
  have sp := (hs'.map Prod.snd).subperm.trans hs
  have sl := sp.length_le
  rw [List.length_map,hl] at sl
  exact ⟨ht.2.2.2.trans sl,k,t,ht,fun e => (List.subperm_iff_count.mp sp e).trans (hc e).le⟩


private theorem walk_boundary {l : List (V × E)} {i j : V}
    (hw : Walk (Edge u v) i l j) {z : V → ℝ} (hz : Signs z) :
    boundary u v (l.map Prod.snd) z = z i * z j := by
  induction l generalizing i with
  | nil =>
    change i = j at hw
    subst j
    exact (hz.sq i).symm
  | cons p l ih =>
    obtain ⟨x,e⟩ := p
    obtain ⟨rfl,k,he,hk⟩ := hw
    change (z (u e)*z (v e))*boundary u v (l.map Prod.snd) z = _
    have hpair : z (u e)*z (v e) = z i*z k := by
      rcases he with ⟨g,h⟩|⟨g,h⟩ <;> simp [g,h,mul_comm]
    rw [ih hk,hpair]
    rw [← mul_assoc, mul_assoc (z i), hz.sq, mul_one]

variable [Fintype E] [DecidableEq E] [Fintype V] [DecidableEq V]

/-- Conversely, every frustrated closed walk has the degree and parity
certificates used by the multiset checker. -/
theorem checked_walk {l : List (V × E)} {i : V}
    (hw : Walk (Edge u v) i l i) (ho : mask b l = -1) :
    let m := fun e => (l.map Prod.snd).count e
    Eulerian u v m ∧ OddMask m b := by
  intro m
  constructor
  · intro j
    let z : V → ℝ := fun a => if j = a then -1 else 1
    have hz : Signs z := fun a => by dsimp [z]; split <;> simp
    have hh := (walk_boundary u v hw hz).trans (hz.sq i)
    unfold boundary at hh
    rw [list_prod, pair_prod u v m z] at hh
    by_contra hn
    have odd := Nat.not_even_iff_odd.mp hn
    rw [← mul_prod_erase _ _ (mem_univ j)] at hh
    have rem : ∏ a ∈ univ.erase j, z a ^ degree u v m a = 1 :=
      prod_eq_one fun a ha => by simp [z, Ne.symm (mem_erase.mp ha).1]
    rw [rem,mul_one,show z j = -1 by simp [z],odd.neg_one_pow] at hh
    norm_num at hh
  · unfold OddMask
    by_contra hn
    have he := Nat.not_odd_iff_even.mp hn
    unfold mask at ho
    rw [list_prod] at ho
    have heq : ∏ e, mark (b e) ^ m e =
        ∏ e, (-1 : ℝ) ^ (if b e then m e else 0) :=
      prod_congr rfl fun e _ => by cases b e <;> simp [mark]
    rw [heq,prod_pow_eq_pow_sum,he.neg_one_pow] at ho
    norm_num at ho

/-- For every finite support and every fixed choice of nonnegative
weights, both column families admit exactly the same feasible weights.
Duplicate simple cycles may of course retain separate indices. -/
theorem equivalent {C : Type*} [Fintype C] (θ : C → ℝ) (c : E → ℝ)
    (loopless : ∀ e, u e ≠ v e)
    (rev : ∀ i e j f, Edge u v i e j → Edge u v j f i → b e = b f)
    (nn : ∀ j, 0 ≤ θ j) :
    (∃ m : C → E → ℕ, (∀ j, Eulerian u v (m j) ∧ OddMask (m j) b) ∧
       ∀ e, load m θ e ≤ c e) ↔
    (∃ t : C → List (V × E), (∀ j, ∃ i, Cycle (Edge u v) b i (t j)) ∧
       ∀ e, load (fun j a => ((t j).map Prod.snd).count a) θ e ≤ c e) := by
  constructor
  · rintro ⟨m,h,hc⟩
    have hx (j) := (extract b u v (m j) loopless rev (h j).1 (h j).2).2
    choose k t ht hs using hx
    refine ⟨t,fun j => ⟨k j,ht j⟩,fun e => le_trans ?_ (hc e)⟩
    exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (Nat.cast_le.mpr (hs j e)) (nn j)
  · rintro ⟨t,h,hc⟩
    refine ⟨fun j a => ((t j).map Prod.snd).count a,?_,hc⟩
    intro j
    obtain ⟨i,w,odd,_⟩ := h j
    exact checked_walk b u v w odd

end Multisets
end Minlp.Frustrated
