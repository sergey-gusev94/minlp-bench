module

public import Minlp.ActivationRegions

@[expose] public section

/-!
# Conditional optimality at threshold ties

The sampled masks are evaluated at clamped scores. Fixed-mask optimality
is closed, so a finite union of their optimality sets covers the entire
plane once it covers the open slabs. This remains valid when the
attainable feature set lies wholly on a threshold line.
-/

noncomputable section
namespace Minlp.ActivationCovers.Regions
open Finset

private theorem dense_outside (E : Finset ℝ) : Dense (↑E : Set ℝ)ᶜ := by
  induction E using Finset.induction_on with
  | empty => simp
  | insert a E _ ih =>
    rw [coe_insert, ← Set.singleton_union, Set.compl_union]
    exact (dense_compl_singleton a).inter_of_isOpen_left ih isOpen_compl_singleton

/-- Extend the open-slab property first in each vertical fiber, then
across the exceptional abscissae. -/
theorem extend (L : Finset Test) {S : Set Plane} (hs : IsClosed S)
    (good : ∀ h : Plane, h 0 ∉ events L → h 1 ∉ heights L (h 0) → h ∈ S) :
    ∀ h, h ∈ S := by
  have fiber (x : ℝ) (hx : x ∉ events L) (y : ℝ) : ![x,y] ∈ S := by
    have cont : Continuous (fun z : ℝ => (![x,z] : Plane)) := by
      rw [continuous_pi_iff,Fin.forall_fin_two]
      exact ⟨continuous_const,continuous_id⟩
    exact closure_minimal (s := (↑(heights L x) : Set ℝ)ᶜ)
      (fun z hz => good ![x,z] hx hz) (hs.preimage cont) (dense_outside _ y)
  have row (y : ℝ) (x : ℝ) : ![x,y] ∈ S := by
    have cont : Continuous (fun z : ℝ => (![z,y] : Plane)) := by
      rw [continuous_pi_iff,Fin.forall_fin_two]
      exact ⟨continuous_id,continuous_const⟩
    exact closure_minimal (s := (↑(events L) : Set ℝ)ᶜ)
      (fun z hz => fiber z hz y) (hs.preimage cont) (dense_outside _ x)
  intro h
  have eq : ![h 0,h 1] = h := funext (Fin.forall_fin_two.mpr ⟨rfl,rfl⟩)
  exact eq ▸ row (h 1) (h 0)

/-- For any finite collection of labels determined by the threshold
signatures, it suffices to retain only labels attained at the samples
whenever each label's validity set is closed. -/
theorem transfer {I : Type*} [DecidableEq I] (L : Finset Test) (m : Plane → I)
    (decode : Finset L → I) (hd : ∀ h, decode (signature L h) = m h)
    (valid : I → Set Plane) (closed : ∀ i, IsClosed (valid i)) (best : ∀ h, h ∈ valid (m h)) :
    ∀ h, ∃ i ∈ (samples L).image (m ∘ point), h ∈ valid i := by
  let T := (samples L).image (m ∘ point)
  have hs : IsClosed (⋃ i ∈ T, valid i) := isClosed_biUnion_finset (fun i _ => closed i)
  intro h
  have open_cover : h ∈ ⋃ i ∈ T, valid i := by
    refine extend L hs (fun z hx hy => ?_) h
    obtain ⟨q,hq,eq⟩ := representative z hx hy
    have same : m (point q) = m z := by rw [← hd, ← hd z, eq]
    exact Set.mem_iUnion₂.mpr ⟨m z,mem_image.mpr ⟨q,hq,same⟩,best z⟩
  obtain ⟨i,hi,good⟩ := Set.mem_iUnion₂.mp open_cover
  exact ⟨i,hi,good⟩

/-- No sample lies on a nonconstant threshold line. -/
theorem samples_strict {L : Finset Test} {q : ℚ × ℚ} (hq : q ∈ samples L)
    (i : Test) (hi : i ∈ L) (nz : i.1 ≠ 0) : i.2 ≠ score i.1 (point q) := by
  obtain ⟨u,hu,hq⟩ := mem_biUnion.mp hq
  obtain ⟨v,hv,rfl⟩ := mem_image.mp hq
  simp only [score,Fin.sum_univ_two,point,Matrix.cons_val_zero,Matrix.cons_val_one]
  intro eq
  by_cases hb : i.1 1 = 0
  · have ha : i.1 0 ≠ 0 := fun e => nz (funext (Fin.forall_fin_two.mpr ⟨e,hb⟩))
    refine gaps_avoid hu (mem_union_left _ (mem_image.mpr
      ⟨i,mem_filter.mpr ⟨hi,hb,ha⟩,?_⟩))
    exact (div_eq_iff ha).mpr (by rw [hb] at eq; linarith)
  · refine gaps_avoid hv (mem_image.mpr ⟨i,mem_filter.mpr ⟨hi,hb⟩,?_⟩)
    rw [height,slope,offset,div_mul_eq_mul_div,← add_div]
    exact (div_eq_iff hb).mpr (by linarith)

/-- Even a point whose abscissa is an unrelated crossing has a sampled
representative in its own open region. -/
theorem open_region (L : Finset Test) (h : Plane)
    (strict : ∀ i ∈ L, i.1 ≠ 0 → i.2 ≠ score i.1 h) :
    ∃ q ∈ samples L, signature L (point q) = signature L h := by
  classical
  let W (s : Finset L) : Set Plane := {z | ∀ i : L,
    if i ∈ s then i.val.2 ≤ score i.val.1 z else score i.val.1 z ≤ i.val.2}
  have closed (s : Finset L) : IsClosed (W s) := by
    simp only [W,Set.ofPred_forall]
    refine isClosed_iInter fun i => ?_
    have c : Continuous (score i.val.1) := by unfold score; fun_prop
    by_cases hi : i ∈ s
    · simp only [ite_eq_left hi]
      exact isClosed_le continuous_const c
    · simp only [ite_eq_right hi]
      exact isClosed_le c continuous_const
  have best (z : Plane) : z ∈ W (signature L z) := by
    intro i
    simp only [signature,mem_filter,mem_univ,true_and]
    split
    · assumption
    · exact le_of_not_ge ‹_›
  obtain ⟨s,hs,valid⟩ := transfer L (signature L) id (fun _ => rfl) W closed best h
  obtain ⟨q,hq,rfl⟩ := mem_image.mp hs
  refine ⟨q,hq,?_⟩
  ext i
  by_cases e : i.val.1 = 0
  · simp [signature,score,e]
  have weak := valid i
  simp only [Function.comp_apply] at weak
  rw [show i ∈ signature L h ↔ i.val.2 ≤ score i.val.1 h by simp [signature]]
  split at weak
  next hi => exact iff_of_true hi weak
  next hi => exact iff_of_false hi (not_le.mpr (weak.lt_of_ne (strict _ i.property e).symm))

section Signed

variable {B : Type*} [Fintype B] [DecidableEq B]
    {J : B → Type*} [∀ b, Fintype (J b)] [∀ b, DecidableEq (J b)]
    (p : ∀ b, Block (J b)) (v : B → Plane) (l u : B → ℝ)

def clamped (b : B) (h : Plane) := max (l b) (min (u b) (score (v b) h))

def choice (h : Plane) : Finset (Sigma J) :=
  univ.sigma fun b => (p b).greatest (clamped v l u b h)

omit [DecidableEq B] in
private theorem bits (i : Sigma J) :
    (∀ h, i ∈ choice p v l u h ↔ i ∈ choice p v l u 0) ∨
    (∃ θ, ∀ h, i ∈ choice p v l u h ↔ θ ≤ score (v i.1) h) := by
  obtain ⟨b,i⟩ := i
  rcases (p b).threshold i with never|always|⟨θ,ht⟩
  · left; simp [choice,never]
  · left; simp [choice,always]
  by_cases low : θ ≤ l b
  · left; simp [choice,ht,clamped,le_max_iff,low]
  by_cases high : θ ≤ u b
  · right; exact ⟨θ,by simp [choice,ht,clamped,le_max_iff,low,high]⟩
  left; simp [choice,ht,clamped,le_max_iff,low,high]

def winners (M : Finset (Sigma J)) : Set Plane :=
  {h | ∀ b, (p b).Optimal (clamped v l u b h) (part M b)}

omit [Fintype B] in
theorem winners_closed (M : Finset (Sigma J)) : IsClosed (winners p v l u M) := by
  simp only [winners, Block.Optimal, Set.ofPred_forall]
  refine isClosed_iInter fun b => isClosed_iInter fun A => ?_
  have hc : Continuous (clamped v l u b) := by
    unfold clamped score
    fun_prop
  exact isClosed_le (((p b).continuous_value _).comp hc) (((p b).continuous_value _).comp hc)

theorem choice_wins (h : Plane) : h ∈ winners p v l u (choice p v l u h) := by
  intro b
  have eq : part (choice p v l u h) b = (p b).greatest (clamped v l u b h) := by
    ext i
    simp [part,choice]
  rw [eq]
  exact (p b).greatest_optimal _

private theorem conditional_of_wins {h : Plane} {M : Finset (Sigma J)}
    (hw : h ∈ winners p v l u M) (hs : ∀ b, score (v b) h ∈ Set.Icc (l b) (u b)) :
    Conditional p v h M := by
  choose x hx heq _ using fun b => (p b).attained (score (v b) h) (part M b)
  refine ⟨x,hx,fun N y hy => sum_le_sum fun b _ => ?_⟩
  have opt := hw b
  rw [clamped,min_eq_right (hs b).2,max_eq_right (hs b).1] at opt
  rw [← heq]
  exact (opt _).trans ((p b).value_le _ _ (hy b))

/-- Evaluate the clamped greatest masks at the rational samples and
deduplicate. At ties the listed conditional optimizer can differ from
the greatest mask at the target point. -/
theorem sampled_cover :
    ∃ L : Finset Test,
      L.card ≤ ∑ b, Fintype.card (J b) ∧
      ((samples L).image (choice p v l u ∘ point)).card ≤ 1 + L.card * (L.card + 1) / 2 ∧
      ∀ h, (∀ b, score (v b) h ∈ Set.Icc (l b) (u b)) →
        ∃ M ∈ (samples L).image (choice p v l u ∘ point), Conditional p v h M := by
  obtain ⟨L,decode,hn,hd,hc⟩ := compress (choice p v l u) (fun i => v i.1) (bits p v l u)
  rw [Fintype.card_sigma] at hn
  refine ⟨L,hn,(card_le_card ?_).trans hc,fun h hs => ?_⟩
  · intro M hM
    obtain ⟨q,_,rfl⟩ := mem_image.mp hM
    exact (mem_reached _).mpr ⟨point q,rfl⟩
  obtain ⟨M,hM,win⟩ := transfer L _ decode hd _ (winners_closed p v l u) (choice_wins p v l u) h
  exact ⟨M,hM,conditional_of_wins p v l u win hs⟩

end Signed
end Minlp.ActivationCovers.Regions
