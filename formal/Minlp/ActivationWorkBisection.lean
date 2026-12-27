module

public import Minlp.ActivationWorkOracle

@[expose] public section

/-!
# Recovering the switches of a signed block

Use the full family of descriptions only in the spacing proof. The
arithmetic at a terminal interval consists of the two queried descriptions,
their cost difference and the extraction of its isolated root.
-/

noncomputable section
namespace Minlp.ActivationWork.Loading

open Finset ActivationCovers ActivationCovers.Signed ActivationCovers.Block
open scoped Classical

variable {B C T R : Type*} {J : B → Type*}
  [Fintype B] [Fintype C] [∀ b, Fintype (J b)] (D : Model C T R J)

def run (b : B) (N : ℕ) := (D.block b).bisect (-D.radius b) (D.radius b) (depth N)

def queries (b : B) (N : ℕ) :=
  insert (-D.radius b) (insert (D.radius b) (run D b N).midpoints)

def rowBound (N : ℕ) := 40*(N+1)^2

def cost (b : B) (s : (localBox D b).Description) (t : ℝ) :=
  (localBox D b).objective (axis t) (ActivationCharts.Block.mask s.val)
    ((localBox D b).candidate s (axis t))

/-- An arbitrary description returned by the basic solution at score t. -/
def Matches (b : B) (t : ℚ) (A : Finset (J b)) (s : (localBox D b).Description) :=
  (localBox D b).Pass s (axis t) ∧ ActivationCharts.Block.mask s.val = A

def Terminal (b : B) (w : ℚ × ℚ) (N : ℕ) (θ : ℝ) :=
  θ ∈ Set.Ioc (w.1 : ℝ) w.2 ∧
  (∀ i ∈ (D.block b).switches w.1 w.2, ∀ t, i ∈ (D.block b).greatest t ↔ θ ≤ t) ∧
  ∀ s t, Matches D b w.1 ((D.block b).greatest w.1) s →
    Matches D b w.1 ((D.block b).greatest w.2) t →
    ∃ (z : RootData (rowBound N) w.1 w.2 θ) (e : ℝ), e ≠ 0 ∧
      ∀ u : ℝ, (z.a : ℝ)*u^2+z.b*u+z.c = e * (cost D b s u - cost D b t u)

def Recovered (N : ℕ) (r : Regions.Root) :=
  ∃ l u : ℚ, Small (argument N) l ∧ Small (argument N) u ∧
    ∃ (θ : ℝ) (z : RootData (rowBound N) l u θ), z.code = r

variable {D} {d : ℤ} {N : ℕ} {b : B}

theorem run_count (D : Model C T R J) (b : B) (N : ℕ) :
    (run D b N).leaves.card ≤ Fintype.card (J b) ∧
      (queries D b N).card ≤ depth N * Fintype.card (J b)+2 := by
  obtain ⟨leaves,mids⟩ := (D.block b).query_bound (depth N) (neg_le_self (D.radius_nonneg b))
  exact ⟨leaves.trans (card_le_univ _),(card_insert_le _ _).trans
    (Nat.add_le_add_right ((card_insert_le _ _).trans
      (Nat.add_le_add_right (mids.trans (Nat.mul_le_mul_left _ (card_le_univ _))) 1)) 1)⟩

theorem Sized.arguments (h : Sized D d N) (b : B) :
    (∀ t ∈ queries D b N, Small (argument N) t) ∧
    ∀ w ∈ (run D b N).leaves, Small (argument N) w.1 ∧ Small (argument N) w.2 := by
  obtain ⟨hd,hp⟩ := h.radius b
  have hn := hp.neg
  rw [← Rat.cast_neg] at hn
  obtain ⟨mids,leaves⟩ := bisect_sizes (D.block b) (depth N) hd hn hp
  refine ⟨fun t ht => ?_,leaves⟩
  rcases mem_insert.mp ht with rfl|ht
  · exact (show Small (span N) _ from ⟨_,hd,hn⟩).mono (Nat.le_add_right _ _)
  rcases mem_insert.mp ht with rfl|ht
  · exact (show Small (span N) _ from ⟨_,hd,hp⟩).mono (Nat.le_add_right _ _)
  exact mids _ ht

theorem Sized.forced (h : Sized D d N) (b : B) (t : ℚ) (ht : t ∈ queries D b N) :
    let p := D.block b
    Fintype.card (Option (J b)) = Fintype.card (J b) + 1 ∧
    univ.filter (fun i => p.query t (some i) = p.query t none) = p.greatest t ∧
    (∀ A K L, p.forced t A (K ∩ L) + p.forced t A (K ∪ L) ≤
      p.forced t A K + p.forced t A L) ∧
    ∀ A, Query D b t A (oracleBound N) := by
  obtain ⟨sz,ok⟩ := (D.block b).discover t
  exact ⟨sz,ok,(D.block b).forced_submodular t,h.query ((h.arguments b).1 t ht)⟩

/-- The scaled data determine both the height and width hypotheses of
the separation argument. The root equation is for the two descriptions
actually read at the leaf, up to a nonzero factor. -/
theorem Sized.terminal (h : Sized D d N) (b : B) (w : ℚ × ℚ)
    (hw : w ∈ (run D b N).leaves) : ∃ θ, Terminal D b w N θ := by

  let p := D.block b
  obtain ⟨a,ind,_,_,sound,complete,size,all⟩ := (h.input b).full_table (m := N) (h.local_count b)
  have charts : Charts a ind p :=
    ⟨fun t j hj => (sound _ _ hj).trans (value D b t _),fun t => complete (axis t)⟩
  have width : (D.radius b : ℝ) - ((-D.radius b : ℚ) : ℝ) ≤ 2^(span N+1) := by
    obtain ⟨hd,hr⟩ := h.radius b
    have e := (show Small (span N) (D.radius b) from ⟨_,hd,hr⟩).bound
    rw [Rat.cast_neg,sub_neg_eq_add,pow_succ,mul_two]
    exact add_le_add ((le_abs_self _).trans e) ((le_abs_self _).trans e)
  have heights : ∀ t ∈ Block.events a, Height (2^(40*(span N+1)^2)) t := by
    intro t ht
    apply (height size t ht).mono
    have hn : N ≤ span N := by unfold span; omega
    gcongr
    norm_num
  obtain ⟨θ,iso⟩ := charts.depth (neg_le_self (D.radius_nonneg b)) (span N) width heights w hw
  refine ⟨θ,iso.bounds,iso.changes,?_⟩
  intro s t hs ht
  obtain ⟨i,ei,vi,fi⟩ := all s
  obtain ⟨j,ej,vj,fj⟩ := all t
  obtain ⟨_,tie⟩ := iso.root i j ((vi _).mpr hs.1) (ei.trans hs.2) ((vj _).mpr ht.1)
    (ej.trans ht.2)
  obtain ⟨a',b',c,ha,hb,hc,e,ne,form⟩ := (comparison_size size i j).form
  refine ⟨⟨a',b',c,ha,hb,hc,iso.bounds,?_⟩,e,ne,fun u => ?_⟩
  · intro u hu
    rw [form,diff_eval,mul_eq_zero,or_iff_right ne,sub_eq_zero,tie u hu]
  · change (a' : ℝ)*u^2+b'*u+c = _
    rw [form,diff_eval,fi,fj]
    rfl

theorem Sized.recover (h : Sized D d N) (i : J b)
    (hi : i ∈ (D.block b).switches (-(D.radius b : ℝ)) (D.radius b)) :
    ∃ r : Regions.Root, Recovered N r ∧
      ∀ t, i ∈ (D.block b).greatest t ↔ r.real ≤ t := by
  rw [← Rat.cast_neg] at hi
  obtain ⟨w,hw,hs⟩ := (D.block b).covers_switch (depth N) (neg_le_self (D.radius_nonneg b)) hi
  obtain ⟨hl,hu⟩ := (h.arguments b).2 w hw
  obtain ⟨θ,_,changes,form⟩ := h.terminal b w hw
  obtain ⟨s,ok,es⟩ := (localBox D b).complete (axis w.1) ((D.block b).greatest w.1)
  obtain ⟨t,ot,et⟩ := (localBox D b).complete (axis w.1) ((D.block b).greatest w.2)
  obtain ⟨z,_⟩ := form s t ⟨ok,es⟩ ⟨ot,et⟩
  exact ⟨z.code,⟨w.1,w.2,hl,hu,θ,z,rfl⟩,by rw [z.exact]; exact changes i hs⟩

end Minlp.ActivationWork.Loading
