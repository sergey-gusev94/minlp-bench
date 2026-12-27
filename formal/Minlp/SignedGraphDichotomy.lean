module

public import Minlp.SignedGraph
public import Mathlib.Combinatorics.SimpleGraph.Hasse
public import Mathlib.Combinatorics.SimpleGraph.Star

@[expose] public section

/-!
# The forbidden subgraphs for signed box moment lifts

Containment means an injective homomorphism, so extra edges are permitted.
A connected graph on at least four vertices with no four-vertex path must
be a star. A larger star contains the second obstruction.
-/

namespace Minlp.SignedGraph

open SimpleGraph
open scoped Classical

variable {V W : Type} {G : SimpleGraph V} {H : SimpleGraph W}

def Allowed (G : SimpleGraph V) : Prop :=
  Nat.card V ≤ 3 ∨ (Nat.card V = 4 ∧ ∃ c, G = starGraph c)

def ComponentsAllowed (G : SimpleGraph V) : Prop :=
  ∀ C : G.ConnectedComponent, Allowed C.toSimpleGraph

def Forbidden (G : SimpleGraph V) : Prop :=
  pathGraph 4 ⊑ G ∨ starGraph (0 : Fin 5) ⊑ G

private theorem path {a b c d : V} (ab : G.Adj a b) (bc : G.Adj b c)
    (cd : G.Adj c d) (ac : a ≠ c) (ad : a ≠ d) (bd : b ≠ d) : pathGraph 4 ⊑ G := by
  let p := Walk.cons ab (Walk.cons bc (Walk.cons cd Walk.nil))
  have hp : p.IsPath := Walk.IsPath.mk' (by simp [p,ab.ne,bc.ne,cd.ne,ac,ad,bd])
  exact hp.isContained_pathGraph

/-- Any walk from inside to outside crosses the boundary. -/
private theorem crossing (conn : G.Preconnected) (S : V → Prop)
    {u v : V} (hu : S u) (hv : ¬ S v) : ∃ i j, S i ∧ ¬ S j ∧ G.Adj i j := by
  have reach := (reachable_iff_reflTransGen u v).mp (conn u v)
  induction reach with
  | refl => contradiction
  | @tail i j _ edge ih =>
    by_cases h : S i
    · exact ⟨i,j,h,hv,edge⟩
    · exact ih h

private theorem outside [Finite V] (s : Finset V) (h : s.card < Nat.card V) :
    ∃ i, i ∉ s := by
  let _ := Fintype.ofFinite V
  by_contra! all
  have sub : Finset.univ ⊆ s := fun i _ => all i
  exact h.not_ge (by simpa [Nat.card_eq_fintype_card] using Finset.card_le_card sub)

/-- A length-two path is enough to identify the only possible star center. -/
private theorem fork [Finite V] (conn : G.Connected) (size : 3 < Nat.card V) :
    ∃ c a b, G.Adj c a ∧ G.Adj c b ∧ a ≠ b := by
  obtain ⟨u⟩ := conn.nonempty
  obtain ⟨v,hv⟩ := outside ({u} : Finset V) (by simp; omega)
  obtain ⟨w,hw⟩ := (conn u v).nonempty_neighborSet_left
    (fun h => hv (by simp [h]))
  have uw : G.Adj u w := hw
  obtain ⟨z,hz⟩ := outside ({u,w} : Finset V) (by rw [Finset.card_pair uw.ne]; omega)
  simp only [Finset.mem_insert,Finset.mem_singleton] at hz
  obtain ⟨i,j,hi,hj,edge⟩ := crossing conn.preconnected
    (fun x => x = u ∨ x = w) (Or.inl (rfl : u = u)) hz
  rcases hi with rfl|rfl
  · exact ⟨_,_,_,uw,edge,fun eq => hj (.inr eq.symm)⟩
  · exact ⟨_,_,_,uw.symm,edge,fun eq => hj (.inl eq.symm)⟩

private theorem center {c a b : V} (conn : G.Preconnected) (no : ¬ pathGraph 4 ⊑ G)
    (ca : G.Adj c a) (cb : G.Adj c b) (ab : a ≠ b) : G.IsUniversal c := by
  intro v cv
  by_contra miss
  obtain ⟨i,j,hi,hj,edge⟩ := crossing conn (fun x => x = c ∨ G.Adj c x)
    (Or.inl (rfl : c = c)) (not_or.mpr ⟨cv.symm,miss⟩)
  have cj : c ≠ j := fun h => hj (.inl h.symm)
  have ci : G.Adj c i := hi.resolve_left fun h => hj (.inr (h ▸ edge))
  by_cases eq : a = i
  · exact no (path cb.symm ci edge (eq ▸ ab.symm) (fun h => hj (.inr (h ▸ cb))) cj)
  · exact no (path ca.symm ci edge eq (fun h => hj (.inr (h ▸ ca))) cj)

/-- Without a four-vertex path the center is universal, and an edge
between two leaves would extend through the center to a third leaf. -/
theorem star_of_no_path [Finite V] (conn : G.Connected) (size : 3 < Nat.card V)
    (no : ¬ pathGraph 4 ⊑ G) : ∃ c, G = starGraph c := by
  obtain ⟨c,a,b,ca,cb,ab⟩ := fork conn size
  have all := center conn.preconnected no ca cb ab
  refine ⟨c,le_antisymm ?_ (starGraph_le_iff.mpr all)⟩
  intro u v uv
  refine starGraph_adj.mpr ⟨uv.ne,?_⟩
  by_contra! h
  obtain ⟨w,hw⟩ := outside ({c,u,v} : Finset V) (by
    have lim := Finset.card_insert_le c ({u,v} : Finset V)
    rw [Finset.card_pair uv.ne] at lim
    exact lt_of_le_of_lt lim size)
  simp only [Finset.mem_insert,Finset.mem_singleton,not_or] at hw
  exact no (path (all (Ne.symm hw.1)).symm (all h.1.symm) uv hw.2.1 hw.2.2 h.2.symm)

private theorem four_leaves [Finite V] (c : V) (size : 5 ≤ Nat.card V) :
    starGraph (0 : Fin 5) ⊑ starGraph c := by
  let _ := Fintype.ofFinite V
  obtain ⟨f⟩ := Function.Embedding.nonempty_of_card_le (α := Fin 5) (β := V)
    (by simpa [Nat.card_eq_fintype_card] using size)
  let g := (Equiv.swap (f 0) c) ∘ f
  have inj : Function.Injective g := (Equiv.swap _ _).injective.comp f.injective
  have zero : g 0 = c := Equiv.swap_apply_left _ _
  refine ⟨⟨⟨g,?_⟩,inj⟩⟩
  intro x y xy
  obtain ⟨ne,eq⟩ := starGraph_adj.mp xy
  refine starGraph_adj.mpr ⟨inj.ne ne,?_⟩
  rcases eq with rfl|rfl
  · exact Or.inl zero
  · exact Or.inr zero

private theorem copy_size [Finite V] {n : ℕ} {K : SimpleGraph (Fin n)}
    (f : Copy K G) : n ≤ Nat.card V := by
  simpa [Nat.card_fin] using Nat.card_le_card_of_injective _ f.injective

theorem Allowed.excludes [Finite V] (ok : Allowed G) : ¬ Forbidden G := by
  have bound : Nat.card V ≤ 4 := ok.elim (fun h => by omega) (fun h => h.1.le)
  rintro (h|h)
  · obtain ⟨f⟩ := h
    have lo := copy_size f
    obtain ⟨_,c,rfl⟩ := ok.resolve_left (by omega)
    have a := (starGraph_adj.mp (f.toHom.map_adj
      (show (pathGraph 4).Adj 0 1 from pathGraph_adj.mpr (by decide)))).2
    have b := (starGraph_adj.mp (f.toHom.map_adj
      (show (pathGraph 4).Adj 2 3 from pathGraph_adj.mpr (by decide)))).2
    rcases a with a | a <;> rcases b with b | b <;>
      have con := f.injective (a.trans b.symm) <;> contradiction
  · obtain ⟨f⟩ := h
    have lo := copy_size f
    omega

theorem dichotomy [Finite V] (conn : G.Connected) : ¬ Allowed G ↔ Forbidden G := by
  refine ⟨fun bad => ?_,fun h ok => ok.excludes h⟩
  have big : 3 < Nat.card V := lt_of_not_ge (fun h => bad (.inl h))
  by_cases h : pathGraph 4 ⊑ G
  · exact .inl h
  have star := star_of_no_path conn big h
  have size : 5 ≤ Nat.card V := by
    have : Nat.card V ≠ 4 := fun eq => bad (.inr ⟨eq,star⟩)
    omega
  obtain ⟨c,rfl⟩ := star
  exact .inr (four_leaves c size)

private theorem in_component (conn : H.Connected) (h : H ⊑ G) :
    ∃ C : G.ConnectedComponent, H ⊑ C.toSimpleGraph := by
  obtain ⟨f⟩ := h
  obtain ⟨v⟩ := conn.nonempty
  let C := G.connectedComponentMk (f v)
  have mem (x : W) : f x ∈ C :=
    ConnectedComponent.sound ((conn x v).map f.toHom)
  let g : W → C := fun x => ⟨f x,mem x⟩
  exact ⟨C,⟨⟨⟨g,fun h => f.toHom.map_adj h⟩,
    fun _ _ h => f.injective (congr_arg Subtype.val h)⟩⟩⟩

theorem forbidden_iff_component : Forbidden G ↔
    ∃ C : G.ConnectedComponent, Forbidden C.toSimpleGraph := by
  constructor
  · rintro (h|h)
    · obtain ⟨C,hC⟩ := in_component (connected_pathGraph.mpr (by decide)) h
      exact ⟨C,.inl hC⟩
    · obtain ⟨C,hC⟩ := in_component (connected_starGraph _) h
      exact ⟨C,.inr hC⟩
  · rintro ⟨C,h⟩
    have sub : C.toSimpleGraph ⊑ G := ⟨Copy.induce G C.supp⟩
    exact h.imp (·.trans sub) (·.trans sub)

/-- Applied to `G.induce P`, this is the exact graph test for positive components. -/
theorem components_iff [Finite V] : ComponentsAllowed G ↔ ¬ Forbidden G := by
  simp only [ComponentsAllowed,forbidden_iff_component (G := G),not_exists]
  exact forall_congr' fun C => not_iff_not.mp
    (by simpa only [not_not] using dichotomy C.connected_toSimpleGraph)

end Minlp.SignedGraph
