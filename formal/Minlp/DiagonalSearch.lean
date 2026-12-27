module

public import Minlp.DiagonalAttainment

@[expose] public section

/-!
# Cost and correctness of the diagonal search

For `report/topics/diagonal-attainment/method.tex`. A successful expression
evaluation charges one visit for a leaf lookup or an interval operation.
This assumes a bounded cost per primitive and a tree representation. The
search receives an enumeration of the domain. It keeps the losing entries
so that the certificate test need not look up or reevaluate any interval.
-/

noncomputable section
namespace Minlp.DiagonalAttainment.Search

structure Box where
  lo : ℝ
  hi : ℝ

def Box.holds (b : Box) (x : ℝ) := x ∈ Set.Icc b.lo b.hi

/-- Soundness is required on the operand intervals visited by the evaluation.
A partial operation, such as log, need not work on any other box. -/
inductive Expr where
  | input
  | constant (a : ℝ)
  | unary (f : ℝ → ℝ) (F : Box → Box) (e : Expr)
  | binary (f : ℝ → ℝ → ℝ) (F : Box → Box → Box) (a b : Expr)

inductive Visit where
  | input | constant | unary | binary

namespace Expr

def size : Expr → ℕ
  | .input | .constant _ => 1
  | .unary _ _ e => e.size + 1
  | .binary _ _ a b => a.size + b.size + 1

def value (v : ℝ) : Expr → ℝ
  | .input => v
  | .constant a => a
  | .unary f _ e => f (e.value v)
  | .binary f _ a b => f (a.value v) (b.value v)

/-- The trace is accumulated in reverse evaluation order. -/
def run (v : ℝ) : Expr → List Visit → Box × List Visit
  | .input, s => (⟨v,v⟩, .input :: s)
  | .constant a, s => (⟨a,a⟩, .constant :: s)
  | .unary _ F e, s =>
    let (x,t) := e.run v s
    (F x, .unary :: t)
  | .binary _ F a b, s =>
    let (x,t) := a.run v s
    let (y,u) := b.run v t
    (F x y, .binary :: u)

def box (e : Expr) (v : ℝ) : Box := (e.run v []).1

theorem run_spec (v : ℝ) (e : Expr) (s : List Visit) :
    (e.run v s).1 = e.box v ∧ (e.run v s).2.length = s.length + e.size := by
  induction e generalizing s with
  | input | constant => exact ⟨rfl,rfl⟩
  | unary _ _ e ih =>
    constructor
    · simp only [box, run, (ih s).1]
    · simp only [run, List.length_cons, (ih s).2, size, Nat.add_assoc]
  | binary _ _ a b ha hb =>
    constructor
    · unfold box
      simp only [run]
      rw [(ha s).1, (hb _).1, (hb _).1]
      rfl
    · simp only [run, List.length_cons, (ha _).2, (hb _).2, size, Nat.add_assoc]

def valid (v : ℝ) : Expr → Prop
  | .input | .constant _ => True
  | .unary f F e => e.valid v ∧
      ∀ x, (e.box v).holds x → (F (e.box v)).holds (f x)
  | .binary f F a b => a.valid v ∧ b.valid v ∧
      ∀ x y, (a.box v).holds x → (b.box v).holds y →
        (F (a.box v) (b.box v)).holds (f x y)

theorem encloses {v : ℝ} {e : Expr} (h : e.valid v) : (e.box v).holds (e.value v) := by
  induction e with
  | input | constant => exact ⟨le_rfl,le_rfl⟩
  | unary f F e ih => exact h.2 _ (ih h.1)
  | binary f F a b ha hb =>
    change (F (a.box v) (b.run v _).1).holds _
    rw [(run_spec v b _).1]
    exact h.2.2 _ _ (ha h.1) (hb h.2.1)

end Expr

structure Entry where
  point : ℝ
  band : Box

def entry (e : Expr) (v : ℝ) : Entry := ⟨v,e.box v⟩

def tabulate (e : Expr) : List ℝ → List Visit → List Entry × List Visit
  | [], s => ([],s)
  | v :: vs, s =>
    let (b,u) := e.run v s
    let (rows,t) := tabulate e vs u
    (⟨v,b⟩ :: rows,t)

theorem tabulate_spec (e : Expr) (vs : List ℝ) (s : List Visit) :
    (tabulate e vs s).1 = vs.map (entry e) ∧
    (tabulate e vs s).2.length = s.length + vs.length * e.size := by
  induction vs generalizing s with
  | nil => simp [tabulate]
  | cons v vs ih =>
    simp only [tabulate, List.map_cons, List.length_cons, Nat.succ_mul,
      (ih _).1, (ih _).2, (e.run_spec v s).1, (e.run_spec v s).2, entry]
    exact ⟨trivial,by omega⟩

/-- Each pair records the two endpoints actually compared. -/
abbrev Comparisons := List (ℝ × ℝ)

structure Choice where
  winner : Entry
  others : List Entry
  trace : Comparisons

def choose (a : Entry) : List Entry → Choice
  | [] => ⟨a,[],[]⟩
  | b :: bs =>
    let r := choose a bs
    let trace := (r.winner.band.hi,b.band.hi) :: r.trace
    if r.winner.band.hi ≤ b.band.hi then ⟨r.winner,b :: r.others,trace⟩
    else ⟨b,r.winner :: r.others,trace⟩

theorem choose_spec (a : Entry) (bs : List Entry) :
    let r := choose a bs
    r.trace.length = bs.length ∧
    (r.winner :: r.others).Perm (a :: bs) ∧
    ∀ z ∈ a :: bs, r.winner.band.hi ≤ z.band.hi := by
  induction bs with
  | nil => simp [choose]
  | cons b bs ih =>
    obtain ⟨len,perm,low⟩ := ih
    have rearrange := (perm.cons b).trans (List.Perm.swap a b bs)
    rw [choose]
    dsimp only
    split
    · rename_i h
      refine ⟨congrArg Nat.succ len, (List.Perm.swap _ _ _).trans rearrange, ?_⟩
      intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact low _ (by simp)
      rcases List.mem_cons.mp hz with rfl | hz
      · exact h
      exact low _ (List.mem_cons_of_mem _ hz)
    · rename_i h
      refine ⟨congrArg Nat.succ len, rearrange, ?_⟩
      intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact (le_of_not_ge h).trans (low _ (by simp))
      rcases List.mem_cons.mp hz with rfl | hz
      · exact le_rfl
      exact (le_of_not_ge h).trans (low _ (List.mem_cons_of_mem _ hz))

/-- Stop at the first failed strict comparison. -/
def verify (u : ℝ) : List Entry → Bool × Comparisons
  | [] => (true,[])
  | b :: bs =>
    let step := (u,b.band.lo)
    if u < b.band.lo then
      let r := verify u bs
      (r.1,step :: r.2)
    else (false,[step])

theorem verify_spec (u : ℝ) (bs : List Entry) :
    (verify u bs).2.length ≤ bs.length ∧
    ((verify u bs).1 = true ↔ ∀ b ∈ bs, u < b.band.lo) := by
  induction bs with
  | nil => simp [verify]
  | cons b bs ih =>
    by_cases h : u < b.band.lo
    · simp [verify, h, ih.1, ih.2]
    · simp [verify, h]

structure Result where
  winner : Entry
  accepted : Bool
  visits : List Visit
  selection : Comparisons
  strict : Comparisons

/-- The domain is supplied as a head and a tail, with no repeated entries. -/
def search (e : Expr) (v : ℝ) (vs : List ℝ) : Result :=
  let (b,s) := e.run v []
  let (rows,t) := tabulate e vs s
  let c := choose ⟨v,b⟩ rows
  let (ok,trace) := verify c.winner.band.hi c.others
  ⟨c.winner,ok,t,c.trace,trace⟩

/-- The traversal computes one interval for each domain element. Selection
uses exactly one comparison per loser, and certification uses at most one. -/
theorem search_spec (e : Expr) (v : ℝ) (vs : List ℝ) (nd : (v :: vs).Nodup) :
    let D := (v :: vs).toFinset
    let r := search e v vs
    let w := r.winner.point
    r.visits.length = D.card * e.size ∧ r.selection.length = D.card - 1 ∧
    r.strict.length ≤ D.card - 1 ∧ w ∈ D ∧ r.winner.band = e.box w ∧
    (∀ z ∈ D, (e.box w).hi ≤ (e.box z).hi) ∧
    (r.accepted = true ↔ ∀ z ∈ D, z ≠ w → (e.box w).hi < (e.box z).lo) := by
  intro D
  let c := choose (entry e v) (vs.map (entry e))
  let w := c.winner.point
  have len : D.card = vs.length + 1 := List.toFinset_card_of_nodup nd
  have sel : c.trace.length = vs.length ∧
      (c.winner :: c.others).Perm ((v :: vs).map (entry e)) ∧
      ∀ z ∈ (v :: vs).map (entry e), c.winner.band.hi ≤ z.band.hi := by
    simpa only [c, List.map_cons, List.length_map] using
      choose_spec (entry e v) (vs.map (entry e))
  obtain ⟨nsel, hperm, hlow⟩ := sel
  have used : c.winner ∈ (v :: vs).map (entry e) := hperm.mem_iff.mp (by simp)
  obtain ⟨z,hz,hz'⟩ := List.mem_map.mp used
  have zw : z = w := congrArg Entry.point hz'
  have within : w ∈ D := List.mem_toFinset.mpr (zw ▸ hz)
  have won : entry e w = c.winner := zw ▸ hz'
  have bw : c.winner.band = e.box w := congrArg Entry.band won.symm
  have other : ∀ z ∈ D, z ≠ w → entry e z ∈ c.others := by
    intro z hz ne
    have mem := hperm.mem_iff.mpr (List.mem_map_of_mem (f := entry e) (List.mem_toFinset.mp hz))
    exact (List.mem_cons.mp mem).resolve_left (fun he => ne (congrArg Entry.point he))
  have uniq : c.winner ∉ c.others := by
    have inj : Function.Injective (entry e) := fun _ _ he => congrArg Entry.point he
    exact (List.nodup_cons.mp (hperm.nodup_iff.mpr (nd.map inj))).1
  have olen : c.others.length = vs.length := by simpa using hperm.length_eq
  have ev : (tabulate e vs (e.run v []).2).2.length = D.card * e.size := by
    rw [(tabulate_spec _ _ _).2, (e.run_spec _ _).2, len, Nat.succ_mul]
    simp [Nat.add_comm]
  have test := verify_spec c.winner.band.hi c.others
  have same : search e v vs =
      ⟨c.winner,(verify c.winner.band.hi c.others).1,(tabulate e vs (e.run v []).2).2,
        c.trace,(verify c.winner.band.hi c.others).2⟩ := by
    simp only [search, (tabulate_spec e vs _).1]
    rfl
  rw [same]
  dsimp only
  rw [len] at ev
  rw [len, Nat.add_sub_cancel]
  refine ⟨ev, nsel, test.1.trans_eq olen, within, bw, ?_, test.2.trans ?_⟩
  · intro y hy
    rw [← bw]
    exact hlow _ (List.mem_map_of_mem (f := entry e) (List.mem_toFinset.mp hy))
  constructor
  · intro h y hy ne
    rw [← bw]
    exact h _ (other y hy ne)
  · intro h b hb
    have mem := hperm.mem_iff.mp (List.mem_cons_of_mem _ hb)
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp mem
    have ne : y ≠ w := by
      intro he
      rw [he, won] at hb
      exact uniq hb
    rw [bw]
    exact h _ (List.mem_toFinset.mpr hy) ne

variable {I J : Type*} [Fintype I] [Nonempty I] [Fintype J]

/-- The only numerical hypotheses are the expression identity on the
domain and sound interval primitives there. The selected point passes
exactly when some interval certifies a strict winner. -/
theorem certificate (M : Model J) (e : Expr) (v : ℝ) (vs : List ℝ)
    (nd : (v :: vs).Nodup) (pos : ∀ z ∈ (v :: vs).toFinset, 0 < z)
    (source : ∀ z ∈ (v :: vs).toFinset, e.value z = diagonal M I z)
    (safe : ∀ z ∈ (v :: vs).toFinset, e.valid z) :
    let D := (v :: vs).toFinset
    let r := search e v vs
    let w := r.winner.point
    (r.accepted = true ↔ ∃ z ∈ D, ∀ t ∈ D, t ≠ z → (e.box z).hi < (e.box t).lo) ∧
    (r.accepted = true → w ∈ D ∧ r.winner.band.holds (diagonal M I w) ∧
      ∀ x : I → ℝ, (∀ i, x i ∈ D) → x ≠ (fun _ => w) → diagonal M I w < objective M x) := by
  intro D r w
  obtain ⟨_,_,_,hw,band,low,ok⟩ := search_spec e v vs nd
  have bound (z : ℝ) (hz : z ∈ D) :
      diagonal M I z ∈ Set.Icc (e.box z).lo (e.box z).hi := by
    rw [← source z hz]
    exact Expr.encloses (safe z hz)
  constructor
  · refine ⟨fun h => ⟨w,hw,ok.mp h⟩, ?_⟩
    rintro ⟨z,hz,h⟩
    have eq : w = z := selection (U := fun t => (e.box t).hi) (L := fun t => (e.box t).lo)
      hw hz (fun t ht => (bound t ht).1.trans (bound t ht).2) low h
    rw [← eq] at h
    exact ok.mpr h
  · intro h
    refine ⟨hw,?_,fun x hx hne => strict_certificate M pos hw bound (ok.mp h) hx hne⟩
    rw [band]
    exact bound w hw

end Minlp.DiagonalAttainment.Search
