module

public import Minlp.AssignmentFlow
public import Minlp.ShortestAugment
public import Mathlib.Data.Fintype.BigOperators

@[expose] public section

/-!
# Network equivalence and residual prices

This is the actual unit network for `assignment-flow`. A feasible flow
is represented by its set of unit arcs and tested against arbitrary
vertex potentials. Full throughput forces every item to be selected
once, and permits arbitrary parallel sink arcs of the required count.
-/

noncomputable section
open Finset
open scoped Classical
namespace Minlp.AssignmentFlow.Model

abbrev Vertex (I G : Type*) := Unit ⊕ I ⊕ G ⊕ Unit

variable {I G : Type*} [Fintype I] [Fintype G] (M : Model I G)

def source : Vertex I G := .inl ()
def item (i : I) : Vertex I G := .inr (.inl i)
def group (g : G) : Vertex I G := .inr (.inr (.inl g))
def sink : Vertex I G := .inr (.inr (.inr ()))

abbrev Arc := I ⊕ (Σ i, ↥(M.allowed i)) ⊕ (Σ g, ↥(range (M.cap g)))

def network : ShortestAugment.Network (Vertex I G) M.Arc where
  s := source
  t := sink
  src := Sum.elim (fun _ => source) (Sum.elim (fun e => item e.1) (fun e => group e.1))
  dst := Sum.elim item (Sum.elim (fun e => group e.2.val) (fun _ => sink))
  cost := Sum.elim (fun _ => 0)
    (Sum.elim (fun e => M.unary e.1 e.2.val) (fun e => M.pair e.1 * e.2.val))

theorem sizes :
    Fintype.card (Vertex I G) = Fintype.card I + Fintype.card G + 2 ∧
    Fintype.card M.Arc = Fintype.card I + 2 * ∑ i, (M.allowed i).card := by
  have eq : (∑ g, M.cap g) = ∑ i, (M.allowed i).card := by
    simp only [cap, card_filter]
    rw [sum_comm]
    simp
  simp only [Vertex, Arc, Fintype.card_sum, Fintype.card_sigma, Fintype.card_unit,
    Fintype.card_coe, card_range, eq]
  omega

variable {M}

def selected {A B : Type*} (f : Finset B) (s : Finset A) (e : ↥s → B) :=
  (univ.filter (fun x => e x ∈ f)).image Subtype.val

private theorem selected_iff {A B : Type*} {f : Finset B} {s : Finset A} {e : ↥s → B} {a : A} :
    a ∈ selected f s e ↔ ∃ ha : a ∈ s, e ⟨a, ha⟩ ∈ f := by
  simp [selected]

private theorem sum_selected {A B : Type*} (f : Finset B) (s : Finset A)
    (e : ↥s → B) (c : A → ℚ) :
    (∑ x ∈ selected f s e, c x) = ∑ x : ↥s, if e x ∈ f then c x.val else 0 := by
  rw [selected, sum_image (fun _ _ _ _ h => Subtype.ext h), sum_filter]

def active (f : Finset M.Arc) := univ.filter (fun i => Sum.inl i ∈ f)
def choices (f : Finset M.Arc) (i : I) :=
  selected f (M.allowed i) fun g => .inr (.inl ⟨i,g⟩)
def used (f : Finset M.Arc) (g : G) :=
  selected f (range (M.cap g)) fun j => .inr (.inr ⟨g,j⟩)

omit [Fintype G] in
theorem choices_iff {f : Finset M.Arc} {i : I} {g : G} :
    g ∈ choices f i ↔ ∃ hg : g ∈ M.allowed i, Sum.inr (Sum.inl ⟨i,⟨g,hg⟩⟩) ∈ f := selected_iff

omit [Fintype G] in
theorem used_iff {f : Finset M.Arc} {g : G} {j : ℕ} :
    j ∈ used f g ↔ ∃ hj : j ∈ range (M.cap g), Sum.inr (Sum.inr ⟨g,⟨j,hj⟩⟩) ∈ f := selected_iff

private theorem decompose (f : Finset M.Arc) (a : I → ℚ) (b : I → G → ℚ) (d : G → ℕ → ℚ) :
    (∑ e ∈ f, Sum.elim a
      (Sum.elim (fun e => b e.1 e.2.val) (fun e => d e.1 e.2.val)) e) =
    ∑ i ∈ active f, a i + ((∑ i, ∑ g ∈ choices f i, b i g) + ∑ g, ∑ j ∈ used f g, d g j) := by
  rw [← univ_inter f, ← sum_ite_mem]
  simp only [Fintype.sum_sum_type, Fintype.sum_sigma, Sum.elim_inl, Sum.elim_inr,
    active, choices, used, univ_inter, sum_filter, sum_selected]
  refine congrArg₂ (· + ·) (sum_congr rfl fun i _ => ?_) (congrArg₂ (· + ·)
    (sum_congr rfl fun i _ => sum_congr rfl fun g _ => ?_)
    (sum_congr rfl fun g _ => sum_congr rfl fun j _ => ?_))
  all_goals split_ifs <;> rfl


def weight (s t : ℚ) (u : I → ℚ) (v : G → ℚ) : Vertex I G → ℚ :=
  Sum.elim (fun _ => s) (Sum.elim u (Sum.elim v (fun _ => t)))

private theorem balance (f : Finset M.Arc) (p : Vertex I G → ℚ) :
    (∑ e ∈ f, (p (M.network.src e) - p (M.network.dst e))) =
      (∑ i ∈ active f, (p source - p (item i))) +
      ((∑ i, ∑ g ∈ choices f i, (p (item i) - p (group g))) +
      ∑ g, ∑ _ ∈ used f g, (p (group g) - p sink)) := by
  rw [← decompose]
  refine sum_congr rfl fun e _ => ?_
  rcases e with i | (e|e) <;> rfl

private theorem test {f : Finset M.Arc} (hf : M.network.feasible (Fintype.card I) f)
    (s t : ℚ) (u : I → ℚ) (v : G → ℚ) :
    (∑ i ∈ active f, (s - u i)) +
      ((∑ i, ∑ g ∈ choices f i, (u i - v g)) + ∑ g, ∑ _ ∈ used f g, (v g - t)) =
    Fintype.card I * (s - t) := by
  have e := hf (weight s t u v)
  rw [balance] at e
  exact e

/-- Assignments decode full flows, even before their sink arcs have
been sorted by marginal cost. -/
structure Decodes (f : Finset M.Arc) (x : I → G) : Prop where
  allowed : M.valid x
  all_active : active f = univ
  unique : ∀ i, choices f i = {x i}
  conserved : ∀ g, (used f g).card = count x g

theorem decode {f : Finset M.Arc} (hf : M.network.feasible (Fintype.card I) f) :
    ∃ x, Decodes f x := by
  have ha : active f = univ := by
    have e := test hf 1 0 (fun _ => 0) (fun _ => 0)
    simp at e
    exact eq_of_subset_of_card_le (subset_univ _) (by simpa using e.ge)
  have hc (j : I) : ∃ g, choices f j = {g} := by
    have e := test hf 0 0 (fun i => if j = i then 1 else 0) (fun _ => 0)
    simp [ha] at e
    exact card_eq_one.mp (by exact_mod_cast (show ((choices f j).card : ℚ) = 1 by linarith))
  choose x hx using hc
  refine ⟨x, fun i => ?_, ha, hx, fun g => ?_⟩
  · exact (choices_iff.mp (show x i ∈ choices f i by simp [hx])).choose
  · let p : G → ℚ := fun h => if g = h then 1 else 0
    have e := test hf 0 0 (fun _ => 0) p
    simp only [hx, sum_singleton, sub_zero, zero_sub, sum_neg_distrib, price_sum x p,
      sum_const, nsmul_eq_mul] at e
    simp [p, mul_ite, ite_mul] at e
    exact_mod_cast (show ((used f g).card : ℚ) = count x g by linarith)

theorem Decodes.feasible {f : Finset M.Arc} {x : I → G} (h : Decodes f x) :
    M.network.feasible (Fintype.card I) f := by
  intro p
  rw [balance]
  simp only [h.all_active, h.unique, sum_singleton]
  simp only [sum_sub_distrib,
    sum_const, nsmul_eq_mul, h.conserved, card_univ]
  have lhs := price_sum x (fun g => p (group g))
  have rhs := price_sum x (fun _ => p (sink (I := I) (G := G)))
  rw [sum_const, nsmul_eq_mul, card_univ] at rhs
  simp only [mul_comm (count x _ : ℚ)] at *
  change _ = _ * (p source - p sink)
  linarith

/-- The canonical flow uses the cheapest prefix for each group. -/
def encode (M : Model I G) (x : I → G) : Finset M.Arc :=
  univ.filter (Sum.elim (fun _ => True) (Sum.elim (fun e => e.2.val = x e.1)
    (fun e => e.2.val < count x e.1)))

theorem used_encode {x : I → G} (hx : M.valid x) (g : G) :
    used (M.encode x) g = range (count x g) := by
  ext j
  simp [used_iff, encode]
  exact fun h => h.trans_le (M.capacity hx g)

theorem encode_decodes {x : I → G} (hx : M.valid x) : Decodes (M.encode x) x := by
  refine ⟨hx, ?_, fun i => ?_, fun g => ?_⟩
  · ext i
    simp [active, encode]
  · ext g
    simp [choices_iff, encode]
    rintro rfl
    exact hx i
  · rw [used_encode hx, card_range]

theorem Decodes.cost {f : Finset M.Arc} {x : I → G} (h : Decodes f x) :
    M.network.value f = (∑ i, M.unary i (x i)) + ∑ g, ∑ j ∈ used f g, M.pair g * j := by
  simpa only [ShortestAugment.Network.value, network, sum_const_zero, zero_add, h.unique,
    sum_singleton] using decompose f (fun _ => 0) M.unary (fun g j => M.pair g * j)

theorem encode_cost {x : I → G} (hx : M.valid x) :
    M.constant + M.network.value (M.encode x) = M.value x := by
  rw [(encode_decodes hx).cost, value, add_assoc]
  simp only [used_encode hx, M.marginal]

theorem Decodes.le_cost {f : Finset M.Arc} {x : I → G} (h : Decodes f x) :
    M.value x ≤ M.constant + M.network.value f := by
  rw [h.cost, value, add_assoc]
  refine add_le_add le_rfl (add_le_add le_rfl (sum_le_sum fun g _ => ?_))
  have mono : Monotone (fun j : ℕ => M.pair g * j) := fun a b le =>
    mul_le_mul_of_nonneg_left (by exact_mod_cast le) (M.nonneg g)
  simpa only [h.conserved, M.marginal] using ResourceBand.prefix_le mono (used f g)

theorem network_min (M : Model I G) : ∃ f, M.network.Optimal (Fintype.card I) f := by
  obtain ⟨x, hx, h⟩ := M.minimizer
  refine ⟨M.encode x, (encode_decodes hx).feasible, fun f hf => ?_⟩
  obtain ⟨y, hy⟩ := decode hf
  have e := (h y hy.allowed).trans hy.le_cost
  rw [← encode_cost hx] at e
  exact le_of_add_le_add_left e

/-- Any optimal flow decodes to a minimizer with the same cost up to the constant. -/
theorem optimal_decode {f : Finset M.Arc} (opt : M.network.Optimal (Fintype.card I) f) :
    ∃ x, Decodes f x ∧ M.constant + M.network.value f = M.value x ∧
      ∀ y, M.valid y → M.value x ≤ M.value y := by
  obtain ⟨x,hx⟩ := decode opt.1
  have low (y) (hy : M.valid y) : M.constant + M.network.value f ≤ M.value y := by
    rw [← encode_cost hy]
    exact add_le_add le_rfl (opt.2 _ (encode_decodes hy).feasible)
  exact ⟨x, hx, le_antisymm (low x hx.allowed) hx.le_cost,
    fun y hy => hx.le_cost.trans (low y hy)⟩

def prices (π : Vertex I G → ℚ) (g : G) := π sink - π (group g)

omit [Fintype G] in
/-- Valid residual potentials give certificate prices directly. Sink arcs
need not be sorted and groups can have zero charge. -/
theorem Decodes.certificate {f : Finset M.Arc} {x : I → G} (h : Decodes f x)
    {π : Vertex I G → ℚ} (v : M.network.Valid f π) : M.Certificate x (prices π) := by
  refine ⟨fun i g hg => ?_, fun g hk => ?_, fun g hk => ?_⟩
  · by_cases eq : g = x i
    · exact eq.symm ▸ le_rfl
    obtain ⟨hx, used⟩ := choices_iff.mp (show x i ∈ choices f i by rw [h.unique]; simp)
    have unused : Sum.inr (Sum.inl ⟨i,⟨g,hg⟩⟩) ∉ f := by
      intro mem
      exact eq (mem_singleton.mp (h.unique i ▸ choices_iff.mpr ⟨hg,mem⟩))
    have a := v (.inr (.inl ⟨i,⟨x i,hx⟩⟩))
    have b := v (.inr (.inl ⟨i,⟨g,hg⟩⟩))
    simp only [ShortestAugment.Network.reduced, ite_eq_left used, ite_eq_right unused, network,
      Sum.elim_inr, Sum.elim_inl] at a b
    unfold prices
    linarith
  · obtain ⟨j, hj, out⟩ := exists_mem_notMem_of_card_lt_card
      (s := range (count x g - 1)) (t := used f g) (by rw [card_range, h.conserved]; omega)
    obtain ⟨hj', mem⟩ := used_iff.mp hj
    have a := v (.inr (.inr ⟨g,⟨j,hj'⟩⟩))
    simp only [ShortestAugment.Network.reduced, ite_eq_left mem, network, Sum.elim_inr] at a
    have hjk : count x g ≤ j + 1 := by simp only [mem_range] at out; omega
    have cast : (count x g : ℚ) ≤ j + 1 := by exact_mod_cast hjk
    refine (mul_le_mul_of_nonneg_left (show (count x g : ℚ)-1 ≤ j by linarith)
      (M.nonneg g)).trans ?_
    unfold prices
    linarith
  · obtain ⟨j, hj, out⟩ := exists_mem_notMem_of_card_lt_card
      (s := used f g) (t := range (count x g + 1)) (by rw [card_range, h.conserved]; omega)
    have hj' : j ∈ range (M.cap g) := mem_range.mpr ((mem_range.mp hj).trans_le hk)
    have unused : Sum.inr (Sum.inr ⟨g,⟨j,hj'⟩⟩) ∉ f := fun m => out (used_iff.mpr ⟨hj',m⟩)
    have a := v (.inr (.inr ⟨g,⟨j,hj'⟩⟩))
    simp only [ShortestAugment.Network.reduced, ite_eq_right unused, network, Sum.elim_inr] at a
    have le := Nat.le_of_lt_succ (mem_range.mp hj)
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (show (j : ℚ) ≤ count x g by exact_mod_cast le)
      (M.nonneg g))
    unfold prices
    linarith

variable (M)

/-- Initial Dijkstra labels. Empty groups and the empty instance also have
well-defined labels, since zero is always a candidate. -/
def initialGroup (g : G) :=
  (insert (0 : ℚ) ((univ.filter (fun i => g ∈ M.allowed i)).image
    (fun i => M.unary i g))).min' (insert_nonempty _ _)

def initialSink :=
  (insert (0 : ℚ) (univ.image M.initialGroup)).min' (insert_nonempty _ _)

def initial : Vertex I G → ℚ := weight 0 M.initialSink (fun _ => 0) M.initialGroup

theorem initial_valid : M.network.Valid ∅ M.initial := by
  intro e
  rcases e with i | (⟨i,⟨g,hg⟩⟩|⟨g,⟨j,hj⟩⟩)
  · simp [ShortestAugment.Network.reduced, network, initial, weight, source, item]
  · have le : M.initialGroup g ≤ M.unary i g :=
      min'_le _ _ (mem_insert_of_mem (mem_image.mpr ⟨i, mem_filter.mpr ⟨mem_univ _, hg⟩, rfl⟩))
    simpa [ShortestAugment.Network.reduced, network, initial, weight, item, group] using le
  · have le : M.initialSink ≤ M.initialGroup g :=
      min'_le _ _ (mem_insert_of_mem (mem_image_of_mem _ (mem_univ g)))
    simpa [ShortestAugment.Network.reduced, network, initial, weight, group, sink] using
      le.trans (le_add_of_nonneg_left (mul_nonneg (M.nonneg g) (Nat.cast_nonneg j)))

theorem run_exists : ∃ f, M.network.Run (Fintype.card I) f := by
  choose x hx using M.options
  exact ShortestAugment.Network.finish M.initial_valid (encode_decodes (x := x) hx).feasible

/-- Even when several optimum flows exist, every one of them has a certificate. -/
theorem prices_of_optimum {f : Finset M.Arc} (opt : M.network.Optimal (Fintype.card I) f) :
    ∃ x π, Decodes f x ∧ M.network.Valid f π ∧ M.Certificate x (prices π) ∧
      M.constant + M.network.value f = M.value x ∧ M.value x = M.bound (prices π) ∧
      ∀ y, M.valid y → M.value x ≤ M.value y := by
  obtain ⟨x,hx,eq,minimal⟩ := optimal_decode opt
  obtain ⟨π,v⟩ := ShortestAugment.Network.optimum_potentials M.initial_valid opt
  have cert := hx.certificate v
  exact ⟨x, π, hx, v, cert, eq, (M.certificate hx.allowed cert).1, minimal⟩

/-- A complete run always returns an optimal assignment with zero price gap. -/
theorem solve {f : Finset M.Arc} (run : M.network.Run (Fintype.card I) f) :
    ∃ x p, Decodes f x ∧ M.Certificate x p ∧ M.value x = M.bound p ∧
      ∀ y, M.valid y → M.value x ≤ M.value y := by
  obtain ⟨opt, π, v⟩ := ShortestAugment.Network.ssp M.initial_valid run
  obtain ⟨x,hx⟩ := decode opt.1
  have cert := hx.certificate v
  exact ⟨x, prices π, hx, cert, M.certificate hx.allowed cert⟩

end Minlp.AssignmentFlow.Model
