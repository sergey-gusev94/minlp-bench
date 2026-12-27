module

public import Minlp.ActivationFaces
public import Minlp.ActivationCovers

@[expose] public section

/-!
# A certified list of simultaneous component descriptions

Each face has one rational representative, even when it has dimension
zero. Test the chart rows there and select a cheapest valid description
for each component. Only the signs of validity rows and pairwise cost
differences matter, so the same choice works at every point of the face.
-/

noncomputable section
open Finset
open scoped Classical

namespace Minlp.ActivationFaces
open ActivationCovers

variable {C D : Type*} [Fintype C] [Fintype D] {d q : ℕ}

def RationalRow (r : Components.Row d) :=
  (∀ i, ∃ z : ℚ, (z : ℝ) = r.slope i) ∧ ∃ z : ℚ, (z : ℝ) = r.intercept

def RationalChart (c : Components.Chart d q) :=
  RationalRow c.cost ∧ ∀ i, RationalRow (c.test i)

private theorem represent {u : Components.Row d} (hu : RationalRow u) :
    ∃ r : Row d, ∀ x, r.eval x = u.eval x := by
  choose v hv using hu.1
  obtain ⟨b,hb⟩ := hu.2
  exact ⟨⟨v,b⟩, fun x => by simp only [Row.eval, Components.Row.eval, score, hv, hb]⟩

variable (a : C → D → Components.Chart d q)

omit [Fintype C] [Fintype D] in
private theorem rational_test (ha : ∀ i j, RationalChart (a i j)) (k : Components.Index C D q) :
    RationalRow (Components.row a k) := by
  obtain ⟨i,j,l|m⟩ := k
  · exact (ha i j).2 l
  have sub {x y : ℝ} (hx : ∃ t : ℚ, (t : ℝ) = x) (hy : ∃ t : ℚ, (t : ℝ) = y) :
      ∃ t : ℚ, (t : ℝ) = x - y := by
    obtain ⟨u,rfl⟩ := hx
    obtain ⟨v,rfl⟩ := hy
    exact ⟨u-v, by simp⟩
  exact ⟨fun l => sub ((ha i m).1.1 l) ((ha i j).1.1 l), sub (ha i m).1.2 (ha i j).1.2⟩

def Usable (x : Fin d → ℝ) : Prop :=
  ∀ i, ∃ j, Components.Valid (a i j) x

/-- A complete verification record for the chart-selection stage.
Only faces where all components have a valid chart contribute choices. -/
structure Record where
  rows : Components.Index C D q → Row d
  exactRows : ∀ k x, (rows k).eval x = (Components.row a k).eval x
  faces : Finset (Components.Index C D q → Ordering)
  tests : ℕ
  tree : Tree rows univ faces tests
  point : faces → Fin d → ℚ
  witness : ∀ s : faces, signs rows (fun j => point s j) = s.val
  choice : {s : faces // Usable a (fun j => point s j)} → C → D
  best : ∀ s, Components.Best a (fun j => point s.val j) (choice s)

theorem record_exists (ha : ∀ i j, RationalChart (a i j)) : Nonempty (Record a) := by
  choose rows eq using fun k => represent (rational_test a ha k)
  obtain ⟨L,n,t⟩ := exists_tree rows univ
  obtain ⟨p,hp⟩ := t.samples
  choose z hz using fun s : {s : L // Usable a (fun j => p s j)} =>
    Components.exists_best a _ s.property
  exact ⟨⟨rows, eq, L, n, t, p, hp, z, hz⟩⟩

namespace Record

variable {a} (v : Record a)

def selected := univ.image v.choice

theorem test_count :
    v.tests ≤ Fintype.card (Components.Index C D q) *
      ((∑ j ∈ range (d+1), 2^j * (Fintype.card (Components.Index C D q)).choose j) * 3) := by
  simpa only [card_univ] using v.tree.test_count

theorem selected_count : v.selected.card ≤ v.faces.card := by
  apply card_image_le.trans
  rw [card_univ]
  exact (Fintype.card_subtype_le _).trans_eq (Fintype.card_coe _)

private theorem same {x y : Fin d → ℝ} (h : signs v.rows x = signs v.rows y) :
    Components.signs a x = Components.signs a y := by
  ext i
  have he : compare ((Components.row a i).eval x) 0 =
      compare ((Components.row a i).eval y) 0 := by
    rw [← v.exactRows, ← v.exactRows]
    exact congrFun h i
  simp only [Components.signs, mem_filter, mem_univ, true_and, ← not_lt,
    ← compare_lt_iff_lt, he]

/-- A rational face sample suffices to choose the optimal chart tuple for
every actual lifted point on that face, with no general-position hypothesis. -/
theorem cover (x : Fin d → ℝ) (good : Usable a x) :
    ∃ z ∈ v.selected, Components.Best a x z := by
  let s : v.faces := ⟨signs v.rows x, (v.tree.full _).mpr ⟨_,rfl⟩⟩
  have he : Components.signs a (fun j => v.point s j) = Components.signs a x :=
    v.same (v.witness s)
  obtain ⟨z,hz⟩ := Components.exists_best a _ good
  have ok := Components.transfer a he.symm hz
  let u : {s : v.faces // Usable a (fun j => v.point s j)} :=
    ⟨s,fun i => ⟨_, (ok i).1⟩⟩
  exact ⟨v.choice u, mem_image_of_mem _ (mem_univ u), Components.transfer a he (v.best u)⟩

variable {M : C → Type*} (ind : ∀ i, D → M i)

/-- Decode the actual selected descriptions into combined private masks. -/
def masks := v.selected.image fun z i => ind i (z i)

theorem mask_count :
    (v.masks ind).card ≤ ∑ j ∈ range (d+1),
      2^j * (Fintype.card C * (Fintype.card D * (q + Fintype.card D))).choose j := by
  refine card_image_le.trans (v.selected_count.trans ?_)
  simpa only [Components.Index, Fintype.card_prod, Fintype.card_sum, Fintype.card_fin]
    using v.tree.face_count

/-- As in `Components.two_hub`, a valid chart bounds its mask cost from
above and one chart per mask gives the reverse bound. Here the masks
come from the signed enumeration record and minimize componentwise. -/
theorem mask_cover [∀ i, Nonempty (M i)] {H : Type*} (lift : H → Fin d → ℝ)
    (value : ∀ i, H → M i → ℝ) (domain : Set H)
    (sound : ∀ h ∈ domain, ∀ i j, Components.Valid (a i j) (lift h) →
      value i h (ind i j) ≤ (a i j).cost.eval (lift h))
    (complete : ∀ h ∈ domain, ∀ i (A : M i), ∃ j,
      Components.Valid (a i j) (lift h) ∧ ind i j = A ∧
        (a i j).cost.eval (lift h) ≤ value i h A) :
    ∀ h ∈ domain, ∃ A ∈ v.masks ind, ∀ i B, value i h (A i) ≤ value i h B := by
  intro h hh
  have good : Usable a (lift h) := by
    intro i
    obtain ⟨j,hj,_⟩ := complete h hh i (Classical.arbitrary (M i))
    exact ⟨j,hj⟩
  obtain ⟨z,hz,best⟩ := v.cover _ good
  refine ⟨_,mem_image_of_mem _ hz,fun i B => ?_⟩
  obtain ⟨j,hj,_,le⟩ := complete h hh i B
  exact (sound h hh i (z i) (best i).1).trans (((best i).2 j hj).trans le)

end Record
end Minlp.ActivationFaces
