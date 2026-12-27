module

public import Minlp.BudgetGapWitness

@[expose] public section

/-!
# Laws for the small projections

Any at most three coordinates can be prescribed arbitrarily in the
unit cube. A distribution on seven atoms supplies the nondeterministic
coordinates. The empty support, three singleton supports and three
doubleton supports have the prescribed rational masses.
-/

noncomputable section
namespace Minlp.BudgetGap

open Finset Matrix

def observed (S : Finset Coord) := univ.filter fun i => leaf i ∈ S

theorem observed_le (S : Finset Coord) : (observed S).card ≤ S.card := by
  apply card_le_card_of_injOn leaf
  · exact fun _ hi => (mem_filter.mp hi).2
  · exact fun _ _ _ _ he => Option.some.inj (Option.some.inj he)

theorem observed_extra {S : Finset Coord} (h : special ∈ S) :
    (observed S).card + 1 ≤ S.card := by
  have le : (observed S).card ≤ (S.erase special).card := by
    apply card_le_card_of_injOn leaf
    · exact fun _ hi => mem_erase.mpr ⟨by simp [leaf,special],(mem_filter.mp hi).2⟩
    · exact fun _ _ _ _ he => Option.some.inj (Option.some.inj he)
  exact (Nat.add_le_add_right le 1).trans (card_erase_add_one h).le

/-- Equal sharing on the unobserved leaves completes the budget. -/
private theorem fill {y t : ℝ} (hy : y ∈ Set.Icc (0:ℝ) 1) (ht : t ∈ Set.Icc (0:ℝ) 1)
    (T : Finset (Fin 7)) (hc : T.card ≤ 3) (h : (T.card:ℝ) ≤ 3+y-t)
    (x : Fin 7 → ℝ) (hx : ∀ i ∈ T, x i ∈ Set.Icc (0:ℝ) 1) :
    ∃ z, feasible z ∧ z center = y ∧ z special = t ∧ ∀ i ∈ T, z (leaf i) = x i := by
  let r := 3+y-t-∑ i ∈ T, x i
  have hr : 0 ≤ r := by
    refine sub_nonneg.mpr (le_trans ?_ h)
    simpa using sum_le_sum (s := T) fun i hi => (hx i hi).2
  have h₄ : 4 ≤ ((Tᶜ).card : ℝ) := by
    have hv : 4 ≤ (Tᶜ).card := by rw [card_compl,Fintype.card_fin]; omega
    exact_mod_cast hv
  have hp : 0 < ((Tᶜ).card : ℝ) := by linarith
  let c := r / (Tᶜ.card : ℝ)
  have hu : c ≤ 1 := by
    apply (div_le_one hp).mpr
    have hn := sum_nonneg (s := T) fun i hi => (hx i hi).1
    unfold r
    linarith only [hn,hy.2,ht.1,h₄]
  let a (i : Fin 7) := if i ∈ T then x i else c
  have ha (i : Fin 7) : a i ∈ Set.Icc (0:ℝ) 1 := by
    unfold a
    split
    · exact hx i ‹_›
    · exact ⟨div_nonneg hr hp.le,hu⟩
  refine ⟨point y t a,point_ok hy ht ha ?_,rfl,rfl,fun i hi => ?_⟩
  · have e : (∑ i ∈ T, a i) = ∑ i ∈ T, x i :=
      sum_congr rfl fun i hi => ite_eq_left hi
    have f : (∑ i ∈ Tᶜ, a i) = ∑ _i ∈ Tᶜ, c :=
      sum_congr rfl fun i hi => ite_eq_right (mem_compl.mp hi)
    rw [← sum_add_sum_compl T,e,f,sum_const,nsmul_eq_mul]
    have k : (Tᶜ.card:ℝ)*c = r := mul_div_cancel₀ _ hp.ne'
    rw [k]
    unfold r
    ring
  · change a i = _
    simp [a,hi]

/-- In particular the full cube is the projection of the feasible
set on every set of at most three coordinates. -/
theorem cube (S : Finset Coord) (hs : S.card ≤ 3)
    (x : Point) (hx : ∀ i ∈ S, x i ∈ Set.Icc (0:ℝ) 1) :
    ∃ z, feasible z ∧ ∀ i ∈ S, z i = x i := by
  let v (j : Coord) := if j ∈ S then x j else 0
  have hv (j : Coord) : v j ∈ Set.Icc (0:ℝ) 1 := by
    unfold v
    split
    · exact hx j ‹_›
    · simp
  have ht := (observed_le S).trans hs
  have h : ((observed S).card:ℝ) ≤ 3+v center-v special := by
    by_cases h₁ : special ∈ S
    · have h₂ : ((observed S).card:ℝ) ≤ 2 := by
        exact_mod_cast (show (observed S).card ≤ 2 by have := observed_extra h₁; omega)
      linarith only [h₂,(hv center).1,(hv special).2]
    · have h₂ : ((observed S).card:ℝ) ≤ 3 := by exact_mod_cast ht
      rw [show v special = 0 by simp [v,h₁]]
      linarith only [h₂,(hv center).1]
  obtain ⟨z,hz,hy,h₁,he⟩ := fill (hv center) (hv special) _ ht h (fun i => v (leaf i))
    (fun i _ => hv _)
  refine ⟨z,hz,?_⟩
  intro i hi
  suffices z i = v i by simpa [v,hi] using this
  rcases i with _|_|i
  · exact hy
  · exact h₁
  · exact he i (mem_filter.mpr ⟨mem_univ _,hi⟩)

/-- None denotes the zero pattern. False selects a singleton and
true selects the complement of a singleton. -/
abbrev Atom := Option (Bool × Fin 3)

def mass : Atom → ℝ
  | none => 37207/277207
  | some (false,_) => 35625/277207
  | some (true,_) => 44375/277207

def sample (i : Fin 3) : Atom → ℝ
  | none => 0
  | some (false,j) => if i=j then 199/200 else 0
  | some (true,j) => if i=j then 0 else 199/200

theorem mass_nonneg (ω : Atom) : 0 ≤ mass ω := by
  rcases ω with _|⟨_|_,j⟩ <;> norm_num [mass]

theorem total_mass : ∑ ω, mass ω = 1 := by
  norm_num [Fintype.sum_option,Fintype.sum_prod_type,Fintype.sum_bool,mass]

theorem sample_box (i : Fin 3) (ω : Atom) : sample i ω ∈ Set.Icc (0:ℝ) 1 := by
  rcases ω with _|⟨_|_,j⟩
  · norm_num [sample,Set.mem_Icc]
  all_goals simp only [sample]; split <;> norm_num [Set.mem_Icc]

def avg (f : Atom → ℝ) := ∑ ω, mass ω * f ω

theorem avg_const (c : ℝ) : avg (fun _ => c) = c := by
  rw [avg,← sum_mul,total_mass,one_mul]

theorem avg_right (f : Atom → ℝ) (c : ℝ) : avg (fun ω => f ω * c) = avg f * c := by
  simp only [avg,sum_mul,mul_assoc]

theorem avg_left (c : ℝ) (f : Atom → ℝ) : avg (fun ω => c * f ω) = c * avg f := by
  rw [mul_comm,← avg_right]
  exact congrArg avg (funext fun ω => mul_comm _ _)

theorem sample_mean (i : Fin 3) : avg (sample i) = 25/56 := by
  fin_cases i <;>
    norm_num [avg,Fintype.sum_option,Fintype.sum_prod_type,Fintype.sum_bool,
      Fin.sum_univ_succ,mass,sample]

theorem sample_pair (i j : Fin 3) :
    avg (fun ω => sample i ω * sample j ω) = if i=j then 199/448 else 71/448 := by
  fin_cases i <;> fin_cases j <;>
    norm_num [avg,Fintype.sum_option,Fintype.sum_prod_type,Fintype.sum_bool,
      Fin.sum_univ_succ,mass,sample]

def raw (label : Fin 7 → Fin 3) (ω : Atom) : Point :=
  point (1/2) (3/8) (fun i => sample (label i) ω)

theorem raw_box (label : Fin 7 → Fin 3) (ω : Atom) (i : Coord) :
    raw label ω i ∈ Set.Icc (0:ℝ) 1 := by
  rcases i with _|_|i
  · norm_num [raw,point,Set.mem_Icc]
  · norm_num [raw,point,Set.mem_Icc]
  · exact sample_box (label i) ω

private theorem fixed {i : H} (h : ¬ ∃ k, i = some (leaf k)) (label : Fin 7 → Fin 3) :
    (∀ ω, hom (raw label ω) i = mean i) ∧
      ∀ j, deviation i j = 0 ∧ deviation j i = 0 := by
  rcases i with _|_|_|i
  all_goals try exact (h ⟨_,rfl⟩).elim
  all_goals exact ⟨fun _ => rfl,fun j => by rcases j with _|_|_|j <;> exact ⟨rfl,rfl⟩⟩

theorem raw_mean (label : Fin 7 → Fin 3) (i : H) :
    avg (fun ω => hom (raw label ω) i) = mean i := by
  by_cases h : ∃ k, i = some (leaf k)
  · obtain ⟨k,rfl⟩ := h
    exact sample_mean (label k)
  simp_rw [(fixed h label).1,avg_const]

/-- Only an observed pair of distinct variable leaves requires two
different labels. All other entries follow from the first moments. -/
theorem raw_pair (label : Fin 7 → Fin 3) (i j : H)
    (h : ∀ u v, i = some (leaf u) → j = some (leaf v) → label u = label v → u = v) :
    avg (fun ω => hom (raw label ω) i * hom (raw label ω) j) = witness i j := by
  by_cases hi : ∃ k, i = some (leaf k)
  · by_cases hj : ∃ k, j = some (leaf k)
    · obtain ⟨a,rfl⟩ := hi
      obtain ⟨b,rfl⟩ := hj
      change avg (fun ω => sample (label a) ω * sample (label b) ω) = _
      rw [sample_pair]
      by_cases hab : a=b
      · subst b
        rw [diagonal,ite_eq_left rfl]
      · rw [off_diagonal hab,ite_eq_right (fun e => hab (h a b rfl rfl e))]
    · obtain ⟨hv,hd⟩ := fixed hj label
      simp_rw [hv]
      rw [avg_right,raw_mean,entry,(hd i).2,add_zero]
  · obtain ⟨hv,hd⟩ := fixed hi label
    simp_rw [hv]
    rw [avg_left,raw_mean,entry,(hd j).1,add_zero]

private theorem indexed {S : Finset Coord} (i : Option ↥S) (k : Fin 7)
    (h : index S i = some (leaf k)) : k ∈ observed S := by
  rcases i with _|⟨i,hi⟩
  · contradiction
  · change some i = some (leaf k) at h
    exact mem_filter.mpr ⟨mem_univ _,Option.some.inj h ▸ hi⟩

/-- For each projection we use the same seven masses. Assign distinct
labels to the observed exchangeable leaves and complete each atom on
the original budget slice. This gives actual convex hull membership. -/
theorem small_projections (S : Finset Coord) (hs : S.card ≤ 3) :
    block S witness ∈ projected S := by
  obtain ⟨f⟩ : Nonempty (↥(observed S) ↪ Fin 3) :=
    Function.Embedding.nonempty_of_card_le (by simpa using (observed_le S).trans hs)
  let label (i : Fin 7) := if h : i ∈ observed S then f ⟨i,h⟩ else 0
  have inj {i j : Fin 7} (hi : i ∈ observed S) (hj : j ∈ observed S)
      (h : label i = label j) : i = j := by
    simp only [label,dite_eq_left hi,dite_eq_left hj] at h
    exact congrArg Subtype.val (f.injective h)
  choose z hz he using fun ω => cube S hs (raw label ω) (fun i _ => raw_box label ω i)
  have eq (ω : Atom) (i : Option ↥S) :
      hom (z ω) (index S i) = hom (raw label ω) (index S i) := by
    rcases i with _|⟨i,hi⟩
    · rfl
    · exact he ω i hi
  have hm : (∑ ω, mass ω • block S (lift (z ω))) = block S witness := by
    ext i j
    simp only [Matrix.sum_apply,Matrix.smul_apply,smul_eq_mul,block,submatrix_apply,
      lift,vecMulVec_apply,eq]
    exact raw_pair label _ _ (fun u v hu hv => inj (indexed i u hu) (indexed j v hv))
  rw [← hm]
  exact (convex_convexHull ℝ _).sum_mem (fun ω _ => mass_nonneg ω) total_mass
    (fun ω _ => subset_convexHull ℝ _ ⟨z ω,hz ω,rfl⟩)

end Minlp.BudgetGap
