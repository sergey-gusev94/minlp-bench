module

public import Minlp.FrustratedWalks
public import Minlp.ShortestPathWork

@[expose] public section

/-!
# Shortest paths in the signed double cover

The graph contains two possible directions and two possible starting
parities per edge. For separation the edge type additionally records the
traversal choice. The query charges both the heap search and the projection
of its returned path to the base graph.
-/

noncomputable section
namespace Minlp.Frustrated
open ShortestPathWork Finset
open scoped Classical

variable {V E : Type*} (u v : E → V) (b : E → Bool) (d : E → ℝ)

abbrev Move (E : Type*) := E × Bool × Bool

def doubleCover : Graph (V × Bool) (Move E) where
  tail a := (if a.2.1 then v a.1 else u a.1, a.2.2)
  head a := (if a.2.1 then u a.1 else v a.1, a.2.2 ^^ b a.1)
  weight a := d a.1

def projectMoves (p : List (Move E)) :=
  (p.map (fun a => (if a.2.1 then v a.1 else u a.1, a.1))).reverse

private theorem cover_append {i j k : V} {s t : Bool} {l : List (V × E)} {e : E}
    (path : Cover (Edge u v) b i s l j t) (edge : Edge u v j e k) :
    Cover (Edge u v) b i s (l ++ [(j,e)]) k (t ^^ b e) := by
  induction l generalizing i s with
  | nil =>
    obtain ⟨rfl,rfl⟩ := path
    exact ⟨rfl,k,edge,rfl,rfl⟩
  | cons a l ih =>
    obtain ⟨w,a⟩ := a
    obtain ⟨rfl,x,hx,tail⟩ := path
    exact ⟨rfl,x,hx,ih tail⟩

theorem project_route {x y : V × Bool} {p : List (Move E)} {a : ℝ}
    (path : (doubleCover u v b d).Route x y p a) :
    Cover (Edge u v) b x.1 x.2 (projectMoves u v p) y.1 y.2 ∧
    cost d (projectMoves u v p) = a := by
  induction path with
  | nil => exact ⟨⟨rfl,rfl⟩,rfl⟩
  | @snoc e p a prev ih =>
    rcases e with ⟨z,f,s⟩
    have he : Edge u v (if f then v z else u z) z (if f then u z else v z) := by
      cases f <;> simp [Edge]
    have step := cover_append u v b ih.1 he
    refine ⟨?_,?_⟩
    · simpa [doubleCover,projectMoves] using step
    have eq := ih.2
    simp only [cost,projectMoves,List.map_cons,List.reverse_cons,List.map_append,
      List.map_nil,List.sum_append,List.sum_singleton,doubleCover] at eq ⊢
    rw [eq]

private theorem lift_from {x : V × Bool} {i j : V} {r s : Bool}
    {p : List (Move E)} {a : ℝ} {l : List (V × E)}
    (prev : (doubleCover u v b d).Route x (i,r) p a)
    (path : Cover (Edge u v) b i r l j s) :
    ∃ q, (doubleCover u v b d).Route x (j,s) q (a + cost d l) := by
  induction l generalizing i r p a with
  | nil =>
    obtain ⟨rfl,rfl⟩ := path
    exact ⟨p,by simpa [cost] using prev⟩
  | cons z l ih =>
    obtain ⟨w,e⟩ := z
    obtain ⟨rfl,k,hk,tail⟩ := path
    obtain ⟨f,hf,hg⟩ : ∃ f : Bool, (if f then v e else u e) = i ∧
        (if f then u e else v e) = k := by
      rcases hk with h | h
      · exact ⟨false,h⟩
      exact ⟨true,h.2,h.1⟩
    have step : (doubleCover u v b d).Route x (k,r ^^ b e) ((e,f,r)::p) (a + d e) := by
      rw [← hf] at prev
      rw [← hg]
      exact .snoc (e,f,r) prev
    simpa [cost,add_assoc] using ih step tail

theorem lift_walk {i j : V} {r s : Bool} {l : List (V × E)}
    (h : Cover (Edge u v) b i r l j s) :
    ∃ q, (doubleCover u v b d).Route (i,r) (j,s) q (cost d l) := by
  simpa using lift_from u v b d .nil h

variable [Fintype V] [Fintype E]

def query (H : ℕ) (i : V) : Run (Option (ℝ × List (V × E))) :=
  let r := (doubleCover u v b d).dijkstra H {(i,false)}
  match r.val (i,true) with
  | none => ⟨none,r.steps+1⟩
  | some (a,p) => ⟨some (a,projectMoves u v p),r.steps + 1 + 2*p.length⟩

/-- An indexed queue needs at most 2V slots. H pays for a queue
operation. With a binary heap H grows logarithmically in 2V. -/
theorem query_spec (nn : ∀ e, 0 ≤ d e) (H : ℕ) (i : V) :
    (query u v b d H i).steps ≤ 16 * (Fintype.card V + Fintype.card E) * (1+H) ∧
    match (query u v b d H i).val with
    | none => ∀ l, ¬Cover (Edge u v) b i false l i true
    | some (a,l) => Cover (Edge u v) b i false l i true ∧ cost d l = a ∧
        ∀ q, Cover (Edge u v) b i false q i true → a ≤ cost d q := by
  let L := doubleCover u v b d
  obtain ⟨ok,best,le⟩ := Graph.dijkstra_spec (G := L) (fun e => nn e.1) H {(i,false)}
  have upper {q : List (V × E)} (h : Cover (Edge u v) b i false q i true) :
      Below (L.dijkstra H {(i,false)}).val (i,true) (cost d q) := by
    obtain ⟨p,path⟩ := lift_walk u v b d h
    exact best _ (mem_singleton_self _) _ _ _ path
  have large : 0 < Fintype.card V := Fintype.card_pos_iff.mpr ⟨i⟩
  have work : (L.dijkstra H {(i,false)}).steps + 1 + 2 * Fintype.card (V × Bool) ≤
      16 * (Fintype.card V + Fintype.card E) * (1+H) := by
    simp only [Move,Fintype.card_prod,Fintype.card_bool] at le ⊢
    nlinarith [Nat.zero_le (Fintype.card V * H), Nat.zero_le (Fintype.card E * H)]
  unfold query
  change _ ∧ _
  cases eq : (L.dijkstra H {(i,false)}).val (i,true) with
  | none =>
    simp only [L] at eq
    simp only [eq]
    refine ⟨?_,fun l hl => ?_⟩
    · exact le_trans (Nat.le_add_right ..) work
    obtain ⟨_,_,hit,_⟩ := upper hl
    rw [eq] at hit
    contradiction
  | some a =>
    obtain ⟨a,p⟩ := a
    have short := ok.length eq
    obtain ⟨x,hx,path,_⟩ := ok _ _ _ eq
    rw [mem_singleton] at hx
    subst x
    have projected := project_route u v b d path
    simp only [L] at eq
    simp only [eq]
    refine ⟨(Nat.add_le_add_left (Nat.mul_le_mul_left 2 (Nat.le_of_succ_le short)) _).trans work,
      projected.1,projected.2,fun q hq => ?_⟩
    obtain ⟨c,r,hit,bound⟩ := upper hq
    rw [eq,Option.some.injEq,Prod.mk.injEq] at hit
    rwa [hit.1]

/-- A strict threshold test is exact even if the opposite copy is
unreachable or there are multiple shortest walks. -/
theorem query_cutoff (nn : ∀ e, 0 ≤ d e) (H : ℕ) (i : V) (r : ℝ) :
    (∃ a l, (query u v b d H i).val = some (a,l) ∧ a < r) ↔
    ∃ l, Cover (Edge u v) b i false l i true ∧ cost d l < r := by
  have q := (query_spec u v b d nn H i).2
  cases eq : (query u v b d H i).val with
  | none =>
    rw [eq] at q
    simp [show ∀ l, ¬Cover (Edge u v) b i false l i true from q]
  | some a =>
    obtain ⟨a,l⟩ := a
    rw [eq] at q
    obtain ⟨path,price,best⟩ := q
    constructor
    · rintro ⟨a',l',he,lt⟩
      rw [Option.some.injEq,Prod.mk.injEq] at he
      exact ⟨l,path,by rwa [price,he.1]⟩
    rintro ⟨q,hq,lt⟩
    exact ⟨a,l,rfl,(best q hq).trans_lt lt⟩

/-- The minimum over all successful starts gives a globally shortest
frustrated simple cycle, even when the extracted cycle misses the start. -/
theorem packing_minimum (nn : ∀ e, 0 ≤ d e) (H : ℕ)
    (loopless : ∀ i e, ¬Edge u v i e i)
    (rev : ∀ i e j f, Edge u v i e j → Edge u v j f i → b e = b f)
    (existsCycle : ∃ k t, Cycle (Edge u v) b k t) :
    ∃ i a l k t, (query u v b d H i).val = some (a,l) ∧
      Cycle (Edge u v) b k t ∧ t.Sublist l ∧ cost d t ≤ a ∧
      ∀ j q, Cycle (Edge u v) b j q → a ≤ cost d q := by
  let result i := (query u v b d H i).val
  let starts := univ.filter (fun i => (result i).isSome)
  let key i := ((result i).getD (0,[])).1
  have seen (j q) (h : Cycle (Edge u v) b j q) : j ∈ starts ∧ key j ≤ cost d q := by
    have walk := (opposite (Edge u v) b j q).mpr ⟨h.1,h.2.1⟩
    have out := (query_spec u v b d nn H j).2
    cases eq : (query u v b d H j).val with
    | none =>
      rw [eq] at out
      exact (out q walk).elim
    | some pair =>
      obtain ⟨a,l⟩ := pair
      rw [eq] at out
      simpa [key,starts,result,eq] using out.2.2 q walk
  obtain ⟨j,q,hq⟩ := existsCycle
  obtain ⟨i,hi,least⟩ := starts.exists_min_image key ⟨_,(seen j q hq).1⟩
  obtain ⟨⟨a,l⟩,eq⟩ := Option.isSome_iff_exists.mp (mem_filter.mp hi).2
  have out := (query_spec u v b d nn H i).2
  unfold result at eq
  rw [eq] at out
  obtain ⟨k,t,cycle,sub,le⟩ := packing_oracle (Edge u v) b loopless rev nn out.1
  refine ⟨i,a,l,k,t,eq,cycle,sub,le.trans_eq out.2.1,fun x p h => ?_⟩
  simpa [key,result,eq] using (least x (seen x p h).1).trans (seen x p h).2

/-- Each product edge offers two traversal choices. This doubles the
arc count of the packing search while leaving the vertex count fixed. -/
theorem separation_pass (ht : Box d) (H : ℕ)
    (loopless : ∀ i e, ¬Edge u v i e i)
    (simple : ∀ i e j f, Edge u v i e j → Edge u v j f i → e = f)
    {r : ℝ} (hr : r ≤ 1) :
    let U : E × Bool → V := fun a => u a.1
    let W : E × Bool → V := fun a => v a.1
    let w : E × Bool → ℝ := fun a => atom a.2 (d a.1)
    (∀ i, (query U W Prod.snd w H i).steps ≤
      32 * (Fintype.card V + Fintype.card E) * (1+H)) ∧
    ((∃ i a l, (query U W Prod.snd w H i).val = some (a,l) ∧ a < r) ↔
    ∃ k t, Cycle (Edge U W) Prod.snd k t ∧ cost w t < r) := by
  intro U W w
  have nn (a) : 0 ≤ w a := by
    obtain ⟨e,s⟩ := a
    cases s
    · exact (ht e).1
    exact sub_nonneg.mpr (ht e).2
  have back (i e j f) (he : Edge U W i e j) (hf : Edge U W j f i)
      (dif : e.2 ≠ f.2) : 1 ≤ w e + w f := by
    have eq := simple i e.1 j f.1 he hf
    have flip : f.2 = !e.2 := by
      cases a : e.2 <;> cases b : f.2 <;> simp [a,b] at dif ⊢
    unfold w
    rw [← eq,flip]
    cases e.2 <;> simp [atom]
  constructor
  · intro i
    refine (query_spec U W Prod.snd w nn H i).1.trans (Nat.mul_le_mul_right _ ?_)
    rw [Fintype.card_prod,Fintype.card_bool]
    omega
  rw [← separation_oracle (Edge U W) Prod.snd (fun i e => loopless i e.1) nn back hr]
  exact exists_congr fun i => query_cutoff U W Prod.snd w nn H i r

end Minlp.Frustrated
