module

public import Minlp.BudgetBitWorkForms

@[expose] public section

/-!
# Charging all polygon candidates

A probe is an instruction to intersect the two derivative lines, a side
and its tangential stationarity line, or two sides. Different probes can
produce the same point. We charge every probe, every row test and every
objective evaluation, including probes rejected by the polygon test.
-/

noncomputable section
open Finset Minlp.PolygonMin
open scoped Classical

namespace Minlp.BudgetStar.Model.BitWork

structure Point (k : ℕ) (p : ℝ × ℝ) where
  x : Calc k p.1
  y : Calc k p.2

namespace Point
variable {k : ℕ} {p : ℝ × ℝ}

def work (v : Point k p) := v.x.work + v.y.work

theorem work_le (v : Point k p) : v.work ≤ 2 * slot k := by
  rw [work,two_mul]
  exact Nat.add_le_add v.x.work_le v.y.work_le

def reload (v : Point k p) : Point (k+1) p := ⟨.read v.x.encoded,.read v.y.encoded⟩

end Point

variable {a b : ℕ} {p : ℝ × ℝ} {r s : Row} {q : Quad}

def cross (l : Line a r) (m : Line a s) : Point (8*a+7) (intersect r s) :=
  let det := (l.a.mul m.b').sub (l.b'.mul m.a)
  ⟨(((l.b'.mul m.c).sub (l.c.mul m.b')).div det).widen (by omega),
    (((l.c.mul m.a).sub (l.a.mul m.c)).div det).widen (by omega)⟩

def edge (l : Line a r) (u : Quadratic b q) : Line (2*a+2*b+6) (q.edge r) :=
  ⟨(((Calc.two.mul l.b').mul u.xx).sub (l.a.mul u.xy)).widen (by omega),
    ((l.b'.mul u.xy).sub ((Calc.two.mul l.a).mul u.yy)).widen (by omega),
    ((l.b'.mul u.x).sub (l.a.mul u.y)).widen (by omega)⟩

def affine (l : Line a r) (v : Point b p) : Calc (3*a+2*b+4) (r.eval p) :=
  (((l.a.mul v.x).add (l.b'.mul v.y)).add l.c).widen (by omega)

def evaluate (u : Quadratic a q) (v : Point b p) : Calc (6*a+8*b+13) (q.eval p) := by
  rw [Quad.eval,sq,sq]
  exact ((((((u.xx.mul (v.x.mul v.x)).add ((u.xy.mul v.x).mul v.y)).add
    (u.yy.mul (v.y.mul v.y))).add (u.x.mul v.x)).add (u.y.mul v.y)).add u.c).widen (by omega)

abbrev Probe (S : Finset Row) := Option (↥S ⊕ (↥S × ↥S))

def probe {S : Finset Row} (q : Quad) : Probe S → ℝ × ℝ
  | none => intersect q.dx q.dy
  | some (.inl l) => intersect l (q.edge l)
  | some (.inr (l,m)) => intersect l m

theorem probe_count (S : Finset Row) :
    Fintype.card (Probe S) = S.card + S.card*S.card + 1 := by
  simp [Probe]

theorem probe_iff {S : Finset Row} :
    p ∈ candidates S q ↔ ∃ k : Probe S, probe q k = p := by
  constructor
  · intro h
    rcases mem_insert.mp h with rfl|h
    · exact ⟨none,rfl⟩
    rcases mem_union.mp h with h|h
    · obtain ⟨l,hl,rfl⟩ := mem_image.mp h
      exact ⟨some (.inl ⟨l,hl⟩),rfl⟩
    · obtain ⟨⟨l,m⟩,hlm,rfl⟩ := mem_image.mp h
      have he : l ∈ S ∧ m ∈ S := mem_product.mp hlm
      exact ⟨some (.inr (⟨l,he.1⟩,⟨m,he.2⟩)),rfl⟩
  · rintro ⟨_|(l|⟨l,m⟩),rfl⟩
    · exact mem_insert_self _ _
    · exact mem_insert_of_mem (mem_union_left _ (mem_image_of_mem _ l.property))
    · exact mem_insert_of_mem (mem_union_right _ (mem_image.mpr
        ⟨(l.val,m.val),mem_product.mpr ⟨l.property,m.property⟩,rfl⟩))

def probePlan {S : Finset Row} (h : ∀ r ∈ S, RowBound a r) (g : QuadBound b q)
    (k : Probe S) : Point (8*(2*(a+1)+2*(b+1)+6)+7) (probe q k) := by
  let u := Quadratic.read g
  let read (l : ↥S) := Line.read (h l l.property)
  rcases k with _|(l|⟨l,m⟩)
  · exact cross (r := q.dx) (s := q.dy)
      ⟨(Calc.two.mul u.xx).widen (by omega),u.xy.widen (by omega),u.x.widen (by omega)⟩
      ⟨u.xy.widen (by omega),(Calc.two.mul u.yy).widen (by omega),u.y.widen (by omega)⟩
  · exact cross ((read l).widen (by omega)) (edge (read l) u)
  · exact cross ((read l).widen (by omega)) ((read m).widen (by omega))

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {M : Model ι} (d : M.InputBound b)
local notation "N" => Fintype.card ι

def pointWidth (n b : ℕ) := 8*(2*(rowBits n b+1)+2*(quadBits n b+1)+6)+7
def affineWidth (n b : ℕ) := 3*(rowBits n b+1)+2*(pointWidth n b+1)+4
def valueWidth (n b : ℕ) := 6*(quadBits n b+1)+8*(pointWidth n b+1)+13

/-- The last fee covers comparison with the current least feasible
value. It is paid even for the first value and rejected probes. -/
def probeWork (u : ↥M.regions) (c : M.Choice) (k : Probe (M.constraints u c)) :=
  let w := probePlan (d.constraints u c) (d.objective u c) k
  let xy := w.reload
  w.work +
    (∑ r : ↥(M.constraints u c), compare Calc.zero
      (affine (Line.read (d.constraints u c r r.property)) xy)) +
    (∑ i, (affine (Line.read (d.leaves u c i)) xy).work) +
    (evaluate (Quadratic.read (d.objective u c)) xy).work +
    fee (valueWidth N b + valueWidth N b + 1)

def probeLimit (n b h : ℕ) :=
  2 * slot (pointWidth n b) + h * slot (1 + affineWidth n b + 1) +
    n * slot (affineWidth n b) + slot (valueWidth n b) +
    fee (valueWidth n b + valueWidth n b + 1)

theorem probe_le (u : ↥M.regions) (c : M.Choice) (k : Probe (M.constraints u c))
    {h : ℕ} (hc : (M.constraints u c).card ≤ h) :
    probeWork d u c k ≤ probeLimit N b h := by
  let w := probePlan (d.constraints u c) (d.objective u c) k
  have hr : (univ : Finset ↥(M.constraints u c)).card ≤ h := by simpa using hc
  refine Nat.add_le_add_right (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add w.work_le
    (scan_le hr ?_)) (scan_le card_univ.le ?_))
    (evaluate (Quadratic.read (d.objective u c)) w.reload).work_le) _
  · exact fun r _ => compare_le Calc.zero
      (affine (Line.read (d.constraints u c r r.property)) w.reload)
  · exact fun i _ => (affine (Line.read (d.leaves u c i)) w.reload).work_le

def polygonWork (u : ↥M.regions) (c : M.Choice) :=
  prepareWork d u c + ∑ k, probeWork d u c k

def polygonLimit (n b h : ℕ) :=
  prepareLimit n b h + (h+h*h+1) * probeLimit n b h

theorem polygon_le (u : ↥M.regions) (c : M.Choice) {h : ℕ} (hl : lineCount M + 6 ≤ h) :
    polygonWork d u c ≤ polygonLimit N b h := by
  have hc : (M.constraints u c).card ≤ h := by
    rw [← rows_eq d u c]
    refine (List.toFinset_card_le _).trans ?_
    rw [List.length_map,rows_length]
    exact hl
  refine Nat.add_le_add (prepare_le d u c hl) (scan_le ?_ fun k _ => probe_le d u c k hc)
  rw [card_univ,probe_count]
  exact Nat.add_le_add_right (Nat.add_le_add hc (Nat.mul_le_mul hc hc)) _

/-- Forgetting duplicates and filtering the charged probes produces
exactly the trial set of the search. -/
theorem probes_exact {z : ℝ × (ι → ℝ)} :
    z ∈ M.trials ↔ ∃ u : ↥M.regions, ∃ c ∈ M.choices, ∃ k : Probe (M.constraints u c),
      let p := probe (M.objective u c) k
      p ∈ polygon (M.constraints u c) ∧ (p.1,M.liftPoint u c p) = z := by
  rw [M.mem_trials]
  constructor
  · rintro ⟨u,c,hc,p,hp,he⟩
    obtain ⟨h,hf⟩ := mem_filter.mp hp
    obtain ⟨k,rfl⟩ := probe_iff.mp h
    exact ⟨u,c,hc,k,hf,he⟩
  · rintro ⟨u,c,hc,k,hf,he⟩
    exact ⟨u,c,hc,_,mem_filter.mpr ⟨probe_iff.mpr ⟨k,rfl⟩,hf⟩,he⟩

end Minlp.BudgetStar.Model.BitWork
