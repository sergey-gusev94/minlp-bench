module

public import Minlp.RecourseLPWork

@[expose] public section

/-!
# A size-controlled affine chart

A slack LP marks each row that is tight on the whole polytope. In their
common kernel, maximize coordinate i in the unit box after fixing all
earlier coordinates to zero. Retain the optimum vector if its i-th entry
is positive. These columns are in echelon form and span the kernel.
-/

noncomputable section
namespace Minlp.RecourseWork.Poly

open Finset Filter Topology RationalElimination BorderedZ ReachableCurvature.Model
open scoped Classical

variable {K V : Type} [Fintype K] [Fintype V] (P : Poly K V) (O : LP)
  {n b : ℕ}

def tight (k : K) := ¬ O.above P (-P.A k) (-P.rhs k)

theorem tight_iff (hc : IsCompact P.rows.domain) (k : K) :
    P.tight O k ↔ ∀ x ∈ P.rows.domain, P.rows.lhs k x = P.rows.rhs k := by
  have neg (x) : lin (-P.A k) x = -lin (P.A k) x := by simp [lin,neg_mul]
  rw [tight,O.above_iff _ _ hc]
  simp only [neg,Rat.cast_neg,neg_lt_neg_iff,not_exists,not_and,not_lt]
  exact ⟨fun h x hx => le_antisymm (hx k) (h x hx),fun h x hx => (h x hx).ge⟩

def kernel (x : V → ℝ) := ∀ k, P.tight O k → P.rows.lhs k x = 0

variable [LinearOrder V]

def unit (i : V) (j : V) : ℚ := if j = i then 1 else 0

private theorem unit_eval (i : V) (v : V → ℝ) : lin (unit i) v = v i := by
  simp [unit,lin,apply_ite Rat.cast]

def radius (i j : V) : ℚ := if j < i then 0 else 1

def sectionLP (i : V) : Poly ((K ⊕ V) × Bool) V where
  A := Matrix.of fun z j =>
    let a := match z.1 with
      | .inl k => if P.tight O k then P.A k j else 0
      | .inr k => unit k j
    if z.2 then -a else a
  rhs := fun z => match z.1 with
    | .inl _ => 0
    | .inr k => radius i k

theorem section_mem (i : V) (v : V → ℝ) :
    v ∈ (P.sectionLP O i).rows.domain ↔
      P.kernel O v ∧ (∀ j, |v j| ≤ 1) ∧ ∀ j, j < i → v j = 0 := by
  have hk (k : K) (s : Bool) :
      lin ((P.sectionLP O i).A (.inl k,s)) v =
        if P.tight O k then (if s then -P.rows.lhs k v else P.rows.lhs k v) else 0 := by
    by_cases ht : P.tight O k <;> cases s <;>
      simp [sectionLP,ht,lin,rows,linear,neg_mul]
  have hj (j : V) (s : Bool) :
      lin ((P.sectionLP O i).A (.inr j,s)) v = if s then -v j else v j := by
    cases s <;> simp [sectionLP,lin,unit,neg_mul,apply_ite Rat.cast]
  rw [mem]
  constructor
  · intro h
    have box (j : V) : |v j| ≤ (radius i j : ℝ) := by
      have lo := h (.inr j,true)
      have hi := h (.inr j,false)
      rw [hj] at lo hi
      exact abs_le.mpr ⟨neg_le.mp lo,hi⟩
    refine ⟨fun k ht => ?_,fun j => (box j).trans ?_,fun j lt => ?_⟩
    · have lo := h (.inl k,true)
      have hi := h (.inl k,false)
      rw [hk,ite_eq_left ht] at lo hi
      simp only [sectionLP,Rat.cast_zero,Bool.false_eq_true,↓reduceIte] at lo hi
      exact le_antisymm hi (neg_nonpos.mp lo)
    · unfold radius
      split <;> simp
    · simpa [radius,lt] using box j
  rintro ⟨ht,hb,he⟩ ⟨k|j,s⟩
  · rw [hk]
    by_cases h : P.tight O k
    · simp [sectionLP,h,ht _ h]
    simp [sectionLP,h]
  · rw [hj]
    have h : |v j| ≤ (radius i j : ℝ) := by
      by_cases lt : j < i
      · simp [radius,lt,he j lt]
      simpa [radius,lt] using hb j
    split
    · exact neg_le.mpr (abs_le.mp h).1
    exact (abs_le.mp h).2

theorem section_compact (i : V) : IsCompact (P.sectionLP O i).rows.domain := by
  refine (isCompact_Icc (a := fun _ : V => (-1:ℝ)) (b := fun _ => 1)).of_isClosed_subset
    (P.sectionLP O i).closed ?_
  intro v hv
  have h := (P.section_mem O i v).mp hv
  exact ⟨fun j => (abs_le.mp (h.2.1 j)).1,fun j => (abs_le.mp (h.2.1 j)).2⟩

theorem section_fits (h : P.Fits b) (i : V) : (P.sectionLP O i).Fits b := by
  constructor
  · intro z j
    have m : Small b (match z.1 with
        | .inl k => if P.tight O k then P.A k j else 0
        | .inr k => unit k j) := by
      cases z.1 <;> simp only [unit] <;> split
      all_goals first | exact h.1 _ _ | exact Small.zero _ | exact Small.one _
    change Small b (if _ then _ else _)
    split
    · exact m.neg
    exact m
  · rintro ⟨k|j,s⟩
    · exact Small.zero _
    change Small b (radius i j)
    unfold radius
    split
    · exact Small.zero _
    exact Small.one _

def column (i : V) := O.point (P.sectionLP O i) (unit i)

def selected (i : V) := O.above (P.sectionLP O i) (unit i) 0

abbrev Axis := {i // P.selected O i}

def columns (i : P.Axis O) := P.column O i.val

private theorem column_spec (i : V) :
    P.kernel O (liftQ (P.column O i)) ∧ (∀ j, j < i → liftQ (P.column O i) j = 0) ∧
    (P.selected O i ↔ 0 < liftQ (P.column O i) i) := by
  have hc := P.section_compact O i
  have hne : (P.sectionLP O i).rows.domain.Nonempty :=
    ⟨0,by simp [section_mem,kernel]⟩
  obtain ⟨_,hm,ho⟩ := O.optimum _ (unit i) hc hne
  obtain ⟨hk,_,hv⟩ := (P.section_mem O i _).mp hm
  refine ⟨hk,hv,?_⟩
  rw [selected,O.above_iff _ _ hc,Rat.cast_zero]
  simp only [unit_eval] at ho ⊢
  exact ⟨fun ⟨x,hx,h⟩ => h.trans_le (ho x hx),fun h => ⟨_,hm,h⟩⟩

/-- Any possible leading coordinate is detected by the boxed LP, including
when the direction needs rescaling or reversal. -/
private theorem detect {x : V → ℝ} {i : V} (hk : P.kernel O x)
    (hv : ∀ j, j < i → x j = 0) (hi : x i ≠ 0) : P.selected O i := by
  have aux (v : V → ℝ) (h : P.kernel O v) (z : ∀ j, j < i → v j = 0)
      (hp : 0 < v i) : P.selected O i := by
    let t := (‖v‖+1)⁻¹
    have ht : 0 < t := by unfold t; positivity
    rw [selected,O.above_iff _ _ (P.section_compact O i)]
    refine ⟨t • v,(P.section_mem O _ _).mpr ⟨fun k hk => ?_,fun j => ?_,fun j hj => ?_⟩,?_⟩
    · rw [map_smul,h k hk,smul_zero]
    · rw [Pi.smul_apply,smul_eq_mul,abs_mul,abs_of_pos ht]
      exact (inv_mul_le_iff₀ (by positivity : 0 < ‖v‖+1)).mpr
        (by rw [mul_one,← Real.norm_eq_abs]; linarith [norm_le_pi_norm v j])
    · simp [z _ hj]
    · rw [unit_eval,Pi.smul_apply,smul_eq_mul,Rat.cast_zero]
      exact mul_pos ht hp
  rcases hi.lt_or_gt with h | h
  · exact aux (-x) (fun k h => by simp [hk _ h]) (fun j hj => by simp [hv _ hj])
      (neg_pos.mpr h)
  exact aux x hk hv h

theorem chart_injective : Function.Injective (chartMap (P.columns O)) := by
  suffices h : ∀ y, chartMap (P.columns O) y = 0 → y = 0 from
    fun x y e => sub_eq_zero.mp (h (x-y) (by rw [map_sub,e,sub_self]))
  intro y hy
  by_contra ne
  let s := univ.filter fun i => y i ≠ 0
  have f : s.Nonempty := by
    by_contra he
    apply ne
    ext i
    by_contra hi
    exact he ⟨i,mem_filter.mpr ⟨mem_univ i,hi⟩⟩
  let i := s.min' f
  have h := congrFun hy i.val
  rw [chart_apply,sum_eq_single i] at h
  · have hpos := (P.column_spec O i.val).2.2.mp i.property
    exact mul_ne_zero hpos.ne' (mem_filter.mp (s.min'_mem f)).2 h
  · intro j _ hji
    by_cases z : y j = 0
    · rw [z,mul_zero]
    have lt : i < j := lt_of_le_of_ne (s.min'_le _ (mem_filter.mpr ⟨mem_univ _,z⟩)) hji.symm
    exact mul_eq_zero_of_left ((P.column_spec O j.val).2.1 i.val lt) _
  simp

theorem chart_range (x : V → ℝ) :
    P.kernel O x ↔ ∃ y, x = chartMap (P.columns O) y := by
  constructor
  · intro hk
    suffices aux : ∀ s : Finset V, ∀ u : V → ℝ, P.kernel O u →
        (∀ i, i ∉ s → u i = 0) → (∀ i ∈ s, ∀ j, i < j → j ∈ s) →
        ∃ y, u = chartMap (P.columns O) y from
      aux univ x hk (by simp) (by simp)
    intro s
    induction s using Finset.strongInductionOn with
    | _ s ih =>
      intro u hu hz upper
      by_cases hs : s.Nonempty
      · let i := s.min' hs
        have mi : i ∈ s := s.min'_mem hs
        have prior (j) (hj : j < i) : u j = 0 :=
          hz _ (fun hj' => hj.not_ge (s.min'_le _ hj'))
        have step (w : V → ℝ) (hw : P.kernel O w) (h : ∀ j, j ≤ i → w j = 0) :
            ∃ y, w = chartMap (P.columns O) y := by
          refine ih (s.erase i) (erase_ssubset mi) w hw (fun j e => h j ?_) ?_
          · exact le_of_not_gt fun hj => e (mem_erase.mpr ⟨hj.ne',upper _ mi _ hj⟩)
          · intro j hj k lt
            obtain ⟨ne,hj⟩ := mem_erase.mp hj
            exact mem_erase.mpr ⟨((s.min'_le _ hj).trans_lt lt).ne',upper _ hj _ lt⟩
        by_cases hi : u i = 0
        · exact step _ hu (fun j hj => hj.eq_or_lt.elim (fun e => e.symm ▸ hi) (prior j))
        let a : P.Axis O := ⟨i,P.detect O hu prior hi⟩
        let v := liftQ (P.columns O a)
        have hv : 0 < v i := (P.column_spec O i).2.2.mp a.property
        let c := u i / v i
        have hker : P.kernel O (u - c • v) := by
          intro k h
          have h0 : P.rows.lhs k v = 0 := (P.column_spec O i).1 k h
          rw [map_sub,map_smul,h0,hu _ h,smul_zero,sub_zero]
        obtain ⟨y,hy⟩ := step _ hker (by
          intro j hj
          rcases hj.eq_or_lt with rfl | lt
          · exact sub_eq_zero.mpr (div_mul_cancel₀ _ hv.ne').symm
          have h0 : v j = 0 := (P.column_spec O i).2.1 j lt
          simp [h0,prior _ lt])
        have col : chartMap (P.columns O) (Pi.single a 1) = v := by
          rw [chart_sum]
          simp [Pi.single_apply,v,ite_smul]
        exact ⟨y + c • Pi.single a 1,by rw [map_add,map_smul,col,← hy,sub_add_cancel]⟩
      exact ⟨0,by rw [map_zero]; exact funext fun i => hz _ (fun h => hs ⟨i,h⟩)⟩
  rintro ⟨y,rfl⟩ k h
  rw [chart_sum,map_sum]
  apply sum_eq_zero
  intro j _
  rw [map_smul,show P.rows.lhs k (liftQ (P.columns O j)) = 0 from
    (P.column_spec O j.val).1 k h,smul_zero]

def origin := O.point P 0

omit [LinearOrder V] in
theorem origin_mem (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty) :
    liftQ (P.origin O) ∈ P.rows.domain := (O.optimum _ _ hc hne).2.1

theorem chart_surjective (hc : IsCompact P.rows.domain) (x : V → ℝ) (hx : x ∈ P.rows.domain) :
    ∃ y, x = liftQ (P.origin O) + chartMap (P.columns O) y := by
  have h : P.kernel O (x - liftQ (P.origin O)) := by
    intro k h
    have e := (P.tight_iff O hc k).mp h
    rw [map_sub,e _ hx,e _ (P.origin_mem O hc ⟨_,hx⟩),sub_self]
  obtain ⟨y,hy⟩ := (P.chart_range O _).mp h
  exact ⟨y,by rw [← hy,add_sub_cancel]⟩

omit [LinearOrder V] in
private theorem strict_point (hne : P.rows.domain.Nonempty) :
    ∃ w ∈ P.rows.domain, ∀ k, P.rows.lhs k w = P.rows.rhs k →
      ∀ x ∈ P.rows.domain, P.rows.lhs k x = P.rows.rhs k := by
  suffices h : ∀ s : Finset K, ∃ w ∈ P.rows.domain, ∀ k ∈ s,
      P.rows.lhs k w = P.rows.rhs k → ∀ x ∈ P.rows.domain, P.rows.lhs k x = P.rows.rhs k by
    simpa using h univ
  intro s
  induction s using Finset.induction_on with
  | empty => exact ⟨_,hne.choose_spec,by simp⟩
  | @insert i s _ ih =>
    obtain ⟨w,hw,he⟩ := ih
    by_cases h : ∀ x ∈ P.rows.domain, P.rows.lhs i x = P.rows.rhs i
    · exact ⟨_,hw,fun k hk e => (mem_insert.mp hk).elim (by rintro rfl; exact h)
        (fun a => he _ a e)⟩
    push Not at h
    obtain ⟨v,hv,ne⟩ := h
    refine ⟨_,P.rows.convex hw hv (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (0:ℝ) ≤ 1/2)
      (by norm_num),fun k hk e => ?_⟩
    rw [map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul] at e
    rcases mem_insert.mp hk with rfl | a
    · exact (ne (by linarith only [e,hw k,hv k])).elim
    exact he _ a (by linarith only [e,hw k,hv k])

theorem chart_full (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty) :
    (interior (P.rows.pull (liftQ (P.origin O)) (chartMap (P.columns O))).domain).Nonempty := by
  obtain ⟨w,hw,he⟩ := P.strict_point hne
  obtain ⟨y,rfl⟩ := P.chart_surjective O hc w hw
  let T := chartMap (P.columns O)
  let p := liftQ (P.origin O)
  refine ⟨y,mem_interior_iff_mem_nhds.mpr ?_⟩
  change ∀ᶠ x in 𝓝 y, x ∈ (P.rows.pull p T).domain
  simp only [Rows.mem_pull]
  simp only [Rows.domain,Set.mem_ofPred_eq]
  apply eventually_all.mpr
  intro k
  rcases (hw k).eq_or_lt with h | h
  · have ht := (P.tight_iff O hc k).mpr (he _ h)
    refine Eventually.of_forall fun x => ?_
    have hz : P.rows.lhs k (T x) = 0 := (P.chart_range O _).mpr ⟨x,rfl⟩ k ht
    rw [map_add,hz,add_zero]
    exact P.origin_mem O hc hne k
  have cont : Continuous fun x => P.rows.lhs k (p + T x) :=
    (P.rows.lhs k).continuous_of_finiteDimensional.comp (continuous_const.add T.continuous)
  exact (cont.continuousAt.eventually (gt_mem_nhds h)).mono fun _ e => le_of_lt e

theorem chart_size (hc : IsCompact P.rows.domain) (hp : P.Fits b)
    (hv : Fintype.card V ≤ n) :
    (∀ i, Small (solveBits (n+1) b) (P.origin O i)) ∧
    (∀ j i, Small (solveBits (n+1) b) (P.columns O j i)) ∧
    Fintype.card (P.Axis O) ≤ n :=
  ⟨O.small P 0 hp hv hc,fun _ => O.small _ _ (P.section_fits O hp _) hv (P.section_compact O _),
    (Fintype.card_subtype_le _).trans hv⟩

/-- The tight-row flags are stored once and reused in every coordinate query. -/
def chartWork := O.queryWork P 0 0 + (∑ k, O.queryWork P (-P.A k) (-P.rhs k)) +
  ∑ i : V, O.queryWork (P.sectionLP O i) (unit i) 0

def chartBound (O : LP) (N L : ℕ) := let q := O.queryBound ((N+N)*2) L
  q + N*q + N*q

theorem chart_bound (hc : IsCompact P.rows.domain) (hp : P.Fits b)
    (hv : Fintype.card V ≤ n) (hk : Fintype.card K ≤ n) :
    P.chartWork O ≤ chartBound O n b := by
  let q := O.queryBound ((n+n)*2) b
  have each {I : Type} [Fintype I] (f : I → ℕ) (hi : Fintype.card I ≤ n)
      (hf : ∀ i, f i ≤ q) : (∑ i, f i) ≤ n*q :=
    (by simpa using (sum_le_sum (s := univ) fun i _ => hf i) :
      (∑ i, f i) ≤ Fintype.card I*q).trans (Nat.mul_le_mul_right _ hi)
  refine Nat.add_le_add (Nat.add_le_add (O.query_bound _ _ _ hc (by omega) (by omega) hp
    (fun _ => Small.zero _) (Small.zero _)) (each _ hk fun k => O.query_bound _ _ _ hc
      (by omega) (by omega) hp (fun j => (hp.1 k j).neg) (hp.2 k).neg)) (each _ hv fun i => ?_)
  refine O.query_bound _ _ _ (P.section_compact O i) (by omega) ?_ (P.section_fits O hp i)
    (fun j => ?_) (Small.zero _)
  · rw [Fintype.card_prod,Fintype.card_sum,Fintype.card_bool]
    omega
  unfold unit
  split
  · exact Small.one _
  exact Small.zero _

end Minlp.RecourseWork.Poly
