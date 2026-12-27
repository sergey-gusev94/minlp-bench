module

public import Minlp.AnchorRationalLaw

@[expose] public section

/-!
# Rational graph decompositions for reciprocal anchors

A positive rational retraction preserves the masses, their selected parts,
the unused parts, and the slack in a target reciprocal upper bound. This
works because the atom locations are rational. Interpolate the result with
the two endpoints over ℚ and divide each selected mass by its atom mass.
-/

noncomputable section
namespace Minlp.AnchorEnvelope
open Finset

variable {n k l : ℕ} {q w : Fin n → ℚ} {a b m t u v : ℚ} {S : ℚ → Prop}

/-- Rational scalar locations, masses and selected submasses. The predicate S
can enforce a closed interval or its consecutive integer points. -/
def RationalFits (S : ℚ → Prop) (k : ℕ) (m t : ℚ) (q w : Fin n → ℚ) : Prop :=
  ∃ (p x : Fin k → ℚ) (r : Fin n → Fin k → ℚ),
    (∀ i, S (x i) ∧ 0 ≤ p i ∧ ∀ j, 0 ≤ r j i ∧ r j i ≤ p i) ∧
    (∑ i, p i) = 1 ∧ (∑ i, x i * p i) = m ∧ (∑ i, (1/x i) * p i) = t ∧
    ∀ j, (∑ i, r j i) = q j ∧ (∑ i, x i * r j i) = w j

/-- Fix the positive-mass locations of a real law. A rational law on those
locations realizes the same leaf moments within any rational upper budget. -/
theorem rationalize {μ : Law} {c d : ℝ}
    (h : μ.Fits c d (m : ℝ) (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (ha : S a)
    (hx : ∀ i, 0 < μ.p i → ∃ x : ℚ, μ.x i = (x : ℝ) ∧ S x)
    (ht : μ.expect (fun x => 1/x) ≤ (t : ℝ)) :
    ∃ u : ℚ, u ≤ t ∧ RationalFits S μ.size m u q w := by
  choose r hr hq hw using h.2.2.2
  have all (i) : ∃ x : ℚ, S x ∧ (0 < μ.p i → μ.x i = (x : ℝ)) := by
    rcases (h.1 i).1.eq_or_lt with hi|hi
    · exact ⟨a,ha,fun h' => absurd hi h'.ne⟩
    obtain ⟨x,he,hx'⟩ := hx i hi
    exact ⟨x,hx',fun _ => he⟩
  choose x hS loc using all
  let slack : Option (Fin μ.size ⊕ (Fin n × Fin μ.size) ⊕ (Fin n × Fin μ.size)) → ℝ
    | none => t - μ.expect (fun y => 1/y)
    | some (.inl i) => μ.p i
    | some (.inr (.inl (j,i))) => r j i
    | some (.inr (.inr (j,i))) => μ.p i - r j i
  have ok (i) : 0 ≤ slack i := by
    rcases i with _|i
    · exact sub_nonneg.mpr ht
    rcases i with i|⟨j,i⟩|⟨j,i⟩
    · exact (h.1 i).1
    · exact (hr j i).1
    exact sub_nonneg.mpr (hr j i).2
  obtain ⟨L,one,pos⟩ := positive_retraction slack ok
  have lin (p : Fin μ.size → ℝ) (hp : ∀ i, μ.p i = 0 → p i = 0)
      (f : ℝ → ℝ) (g : ℚ → ℚ) (hfg : ∀ y : ℚ, f y = (g y : ℝ)) :
      L (∑ i, p i * f (μ.x i)) = ∑ i, g (x i) * L (p i) := by
    rw [map_sum]
    refine sum_congr rfl fun i _ => ?_
    rcases (h.1 i).1.eq_or_lt with hi|hi
    · simp [hp i hi.symm]
    rw [loc i hi,hfg,mul_comm,retract_mul]
  have exp : L (μ.expect (fun y => 1/y)) = ∑ i, (1/x i)*L (μ.p i) :=
    lin μ.p (fun _ => id) (fun y => 1/y) (fun y => 1/y) (by simp)
  refine ⟨L (μ.expect (fun y => 1/y)),?_,fun i => L (μ.p i),x,fun j i => L (r j i),fun i => ?_,
    ?_,?_,exp.symm,fun j => ⟨?_,?_⟩⟩
  · simpa only [slack,map_sub,retract_rat L one,sub_nonneg] using pos none
  · refine ⟨hS i,pos (some (.inl i)),fun j => ⟨pos (some (.inr (.inl (j,i)))),?_⟩⟩
    simpa only [slack,map_sub,sub_nonneg] using pos (some (.inr (.inr (j,i))))
  · simpa only [Law.total,map_sum,one] using congrArg L h.2.1
  · exact (lin μ.p (fun _ => id) id id (fun _ => rfl)).symm.trans
      ((congrArg L h.2.2.1).trans (retract_rat L one _))
  · simpa only [map_sum,retract_rat L one] using congrArg L (hq j)
  · have hz (i) (hi : μ.p i = 0) : r j i = 0 :=
      ((hr j i).2.trans_eq hi).antisymm (hr j i).1
    exact (lin (r j) hz id id (fun _ => rfl)).symm.trans
      ((congrArg L (hw j)).trans (retract_rat L one _))

/-- The two endpoint slots solve the moment equations, including zero weights. -/
theorem endpoint_rational (ha : S a) (hb : S b) (pa : 0 < a) (hab : a < b)
    (h : Bounds (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ))) :
    RationalFits S 2 m ((a+b-m)/(a*b)) q w := by
  have pb := pa.trans hab
  have hd := sub_pos.mpr hab
  have hm : a ≤ m ∧ m ≤ b := by exact_mod_cast And.intro h.1 h.2.1
  let A := (b-m)/(b-a)
  let B := (m-a)/(b-a)
  let r j := (b*q j-w j)/(b-a)
  let s j := (w j-a*q j)/(b-a)
  have bound (j) : (0 ≤ r j ∧ r j ≤ A) ∧ (0 ≤ s j ∧ s j ≤ B) := by
    have hj : a*q j ≤ w j ∧ w j ≤ b*q j ∧ a*(1-q j) ≤ m-w j ∧
        m-w j ≤ b*(1-q j) := by
      have e := (h.2.2 j).2.2
      dsimp only at e
      exact_mod_cast e
    exact ⟨⟨div_nonneg (sub_nonneg.mpr hj.2.1) hd.le,
      div_le_div_of_nonneg_right (by linarith [hj.2.2.2]) hd.le⟩,
      ⟨div_nonneg (sub_nonneg.mpr hj.1) hd.le,
      div_le_div_of_nonneg_right (by linarith [hj.2.2.1]) hd.le⟩⟩
  refine ⟨fun i => if i = 0 then A else B,fun i => if i = 0 then a else b,
    fun j i => if i = 0 then r j else s j,fun i => ?_,?_,?_,?_,fun j => ?_⟩
  · by_cases hi : i = 0 <;> simp only [hi,↓reduceIte]
    · exact ⟨ha,div_nonneg (sub_nonneg.mpr hm.2) hd.le,fun j => (bound j).1⟩
    exact ⟨hb,div_nonneg (sub_nonneg.mpr hm.1) hd.le,fun j => (bound j).2⟩
  all_goals simp [Fin.sum_univ_two,A,B,r,s]
  all_goals (try constructor) <;> field_simp <;> ring

/-- Interpolating submasses preserves both leaf moments exactly. The
interpolation coefficient is rational even when the two endpoints agree. -/
theorem RationalFits.interpolate (hu : RationalFits S k m u q w)
    (hv : RationalFits S l m v q w) (hl : u ≤ t) (hh : t ≤ v) :
    RationalFits S (k+l) m t q w := by
  obtain ⟨z,hz,hz',he⟩ : ∃ z : ℚ, 0 ≤ z ∧ 0 ≤ 1-z ∧ (1-z)*u + z*v = t := by
    rcases hl.eq_or_lt with h|h
    · exact ⟨0,le_rfl,by norm_num,by simpa using h⟩
    have hp := sub_pos.mpr (h.trans_le hh)
    refine ⟨(t-u)/(v-u),div_nonneg (sub_nonneg.mpr hl) hp.le,
      sub_nonneg.mpr ((div_le_one hp).mpr (by linarith)),?_⟩
    field_simp
    ring
  obtain ⟨p,x,r,hp,h₀,hm,ht,hq⟩ := hu
  obtain ⟨p',x',r',hp',h₀',hm',ht',hq'⟩ := hv
  let mix (f : Fin k → ℚ) (g : Fin l → ℚ) := Fin.append (fun i => (1-z)*f i) (fun i => z*g i)
  have scale {a b : ℚ} {r : Fin n → ℚ} (hb : 0 ≤ b)
      (h : 0 ≤ a ∧ ∀ j, 0 ≤ r j ∧ r j ≤ a) :
      0 ≤ b*a ∧ ∀ j, 0 ≤ b*r j ∧ b*r j ≤ b*a :=
    ⟨mul_nonneg hb h.1,fun j => ⟨mul_nonneg hb (h.2 j).1,
      mul_le_mul_of_nonneg_left (h.2 j).2 hb⟩⟩
  refine ⟨mix p p',Fin.append x x',fun j => mix (r j) (r' j),fun i => ?_,?_,?_,?_,
    fun j => ⟨?_,?_⟩⟩
  · refine Fin.addCases (fun i => ?_) (fun i => ?_) i
    · simp only [mix,Fin.append_left]
      exact ⟨(hp i).1,scale (r := fun j => r j i) hz' (hp i).2⟩
    simp only [mix,Fin.append_right]
    exact ⟨(hp' i).1,scale (r := fun j => r' j i) hz (hp' i).2⟩
  · simp [mix,Fin.sum_univ_add,← mul_sum,h₀,h₀']
  · simp only [mix,Fin.sum_univ_add,Fin.append_left,Fin.append_right,
      mul_left_comm _ (1-z),mul_left_comm _ z,← mul_sum,hm,hm']
    ring
  · simp only [mix,Fin.sum_univ_add,Fin.append_left,Fin.append_right,
      mul_left_comm _ (1-z),mul_left_comm _ z,← mul_sum,ht,ht',he]
  · simp only [mix,Fin.sum_univ_add,Fin.append_left,Fin.append_right,
      ← mul_sum,(hq j).1,(hq' j).1]
    ring
  · simp only [mix,Fin.sum_univ_add,Fin.append_left,Fin.append_right,
      mul_left_comm _ (1-z),mul_left_comm _ z,← mul_sum,(hq j).2,(hq' j).2]
    ring

/-- A reciprocal graph point specified entirely by rational data. -/
def rationalPoint (x : ℚ) (y : Fin n → ℚ) : Point n :=
  ((x : ℝ), ((1/x : ℚ) : ℝ), fun j => (y j : ℝ), fun j => ((x * y j : ℚ) : ℝ))

/-- A convex combination of rational reciprocal graph points, with rational
weights. All four coordinates agree with the prescribed tuple over ℝ. -/
def RationalDecomposition (G : Set (Point n)) (k : ℕ) (m t : ℚ) (q w : Fin n → ℚ) : Prop :=
  ∃ (p x : Fin k → ℚ) (y : Fin k → Fin n → ℚ),
    (∀ i, 0 ≤ p i) ∧ (∑ i, p i) = 1 ∧ (∀ i, rationalPoint (x i) (y i) ∈ G) ∧
    (∑ i, (p i : ℝ) • rationalPoint (x i) (y i)) =
      ((m : ℝ),(t : ℝ),fun j => (q j : ℝ), fun j => (w j : ℝ))

/-- Every rational certificate witnesses membership in the real hull. -/
theorem RationalDecomposition.mem {G : Set (Point n)} (h : RationalDecomposition G k m t q w) :
    ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈ convexHull ℝ G := by
  obtain ⟨p,x,y,hp,h₀,hG,e⟩ := h
  exact mem_convexHull_of_exists_fintype (fun i => (p i : ℝ))
    (fun i => rationalPoint (x i) (y i)) (fun i => Rat.cast_nonneg.mpr (hp i))
    (by exact_mod_cast h₀) hG e

theorem RationalFits.decomposition {G : Set (Point n)} (h : RationalFits S k m t q w)
    (hG : ∀ x, S x → ∀ y : Fin n → ℚ, (∀ j, 0 ≤ y j ∧ y j ≤ 1) → rationalPoint x y ∈ G) :
    RationalDecomposition G k m t q w := by
  obtain ⟨p,x,r,hp,h₀,hm,ht,hq⟩ := h
  let y i j := r j i / p i
  have hy (i j) : 0 ≤ y i j ∧ y i j ≤ 1 := by
    obtain ⟨_,hi,hj⟩ := hp i
    refine ⟨div_nonneg (hj j).1 hi,?_⟩
    rcases hi.eq_or_lt with hi|hi
    · simp [y,← hi]
    exact (div_le_one hi).mpr (hj j).2
  have eq (i j) : p i * y i j = r j i := by
    rcases (hp i).2.1.eq_or_lt with hi|hi
    · rw [← hi,zero_mul]
      exact (hp i).2.2 j |>.1.antisymm (((hp i).2.2 j).2.trans_eq hi.symm)
    exact mul_div_cancel₀ _ hi.ne'
  refine ⟨p,x,y,fun i => (hp i).2.1,h₀,fun i => hG _ (hp i).1 _ (hy i),?_⟩
  refine Prod.ext ?_ (Prod.ext ?_ (Prod.ext (funext fun j => ?_) (funext fun j => ?_)))
  · simpa only [rationalPoint,Prod.fst_sum,Prod.smul_fst,smul_eq_mul,Rat.cast_sum,
      Rat.cast_mul,mul_comm] using congrArg (Rat.cast : ℚ → ℝ) hm
  · simpa only [rationalPoint,Prod.snd_sum,Prod.fst_sum,Prod.smul_fst,Prod.smul_snd,
      smul_eq_mul,Rat.cast_sum,Rat.cast_mul,mul_comm] using congrArg (Rat.cast : ℚ → ℝ) ht
  · have e : (∑ i, p i * y i j) = q j := by simp_rw [eq,(hq j).1]
    simpa only [rationalPoint,Prod.snd_sum,Prod.fst_sum,Prod.smul_fst,Prod.smul_snd,
      Finset.sum_apply,Pi.smul_apply,smul_eq_mul,Rat.cast_sum,Rat.cast_mul] using
      congrArg (Rat.cast : ℚ → ℝ) e
  · have e : (∑ i, p i * (x i * y i j)) = w j := by
      refine Eq.trans (sum_congr rfl fun i _ => ?_) (hq j).2
      rw [mul_left_comm,eq]
    simpa only [rationalPoint,Prod.snd_sum,Prod.smul_snd,Finset.sum_apply,
      Pi.smul_apply,smul_eq_mul,Rat.cast_sum,Rat.cast_mul] using
      congrArg (Rat.cast : ℚ → ℝ) e

private theorem graph_mem {x : ℚ} {c d : ℝ} (hx : (x : ℝ) ∈ Set.Icc c d)
    (y : Fin n → ℚ) (hy : ∀ j, 0 ≤ y j ∧ y j ≤ 1) :
    rationalPoint x y ∈ graph n c d (fun x => 1/x) := by
  refine ⟨hx,by simp [rationalPoint],fun j => ⟨?_,by simp [rationalPoint]⟩⟩
  exact ⟨Rat.cast_nonneg.mpr (hy j).1, by simpa [rationalPoint] using (Rat.cast_le (K := ℝ)).mpr (hy j).2⟩

private theorem rational_fill {μ : Law}
    (ha : S a) (hb : S b) (pa : 0 < a) (hab : a < b)
    (h : μ.Fits (a : ℝ) b m (fun j => (q j : ℝ)) (fun j => (w j : ℝ)))
    (hx : ∀ i, 0 < μ.p i → ∃ x : ℚ, μ.x i = (x : ℝ) ∧ S x)
    (ht : μ.expect (fun x => 1/x) ≤ (t : ℝ) ∧
      (t : ℝ) ≤ secantValue a b m (fun x => 1/x)) :
    RationalFits S (μ.size+2) m t q w := by
  obtain ⟨u,hu,low⟩ := rationalize h ha hx ht.1
  have high := endpoint_rational ha hb pa hab h.bounds
  refine low.interpolate high hu ?_
  have hh := ht.2
  rw [(reciprocal (Rat.cast_pos.mpr pa) (Rat.cast_lt.mpr hab)).2] at hh
  exact_mod_cast hh

/-- Every rational point in the continuous reciprocal hull is a rational
convex combination of at most n+3 rational graph points. -/
theorem rational_hull_witness (pa : 0 < a) (hab : a < b)
    (h : ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈
      convexHull ℝ (graph n a b (fun x => 1/x))) :
    ∃ k ≤ n+3, RationalDecomposition (graph n a b (fun x => 1/x)) k m t q w := by
  have lt : (a : ℝ) < b := Rat.cast_lt.mpr hab
  have cv := (reciprocal (m := m) (Rat.cast_pos.mpr pa) lt).1
  have data := (hull_witness lt cv h).1
  obtain ⟨μ,hn,hμ,he,test⟩ := hull_interval lt data
  let S (x : ℚ) := (x : ℝ) ∈ Set.Icc (a : ℝ) b
  have loc (i) (hi : 0 < μ.p i) : ∃ x : ℚ, μ.x i = (x : ℝ) ∧ S x := by
    obtain ⟨x,hx⟩ := he.rational_atom hμ i hi
    exact ⟨x,hx,by unfold S; rw [← hx]; exact (hμ.1 i).2⟩
  have sol := rational_fill (S := S) ⟨le_rfl,lt.le⟩ ⟨lt.le,le_rfl⟩ pa hab hμ loc
    ((test _ cv t).mp h)
  exact ⟨_,by omega,sol.decomposition (fun _ h => graph_mem h)⟩

/-- For a consecutive integer domain, the scalar slots remain integral.
The number of rational graph points is independent of the interval width. -/
theorem rational_integer_witness {L U : ℤ} (pL : 0 < L) (hLU : L < U)
    (h : ((m : ℝ),(t : ℝ),fun j => (q j : ℝ),fun j => (w j : ℝ)) ∈
      convexHull ℝ (integerGraph n L U (fun x => 1/x))) :
    ∃ k ≤ 2*n+4, RationalDecomposition (integerGraph n L U (fun x => 1/x)) k m t q w := by
  have lt : (L : ℝ) < U := Int.cast_lt.mpr hLU
  have cv := (reciprocal (m := m) (Int.cast_pos.mpr pL) lt).1
  have data := (integer_hull_witness hLU cv h).1
  obtain ⟨μ,_,_,_,hn,hμ,test⟩ := integer_hull_interval hLU data
  let S (x : ℚ) := (x : ℝ) ∈ Set.Icc (L : ℝ) U ∧ ∃ z : ℤ, (x : ℝ) = z
  have loc (i) (_ : 0 < μ.rounded.p i) : ∃ x : ℚ, μ.rounded.x i = (x : ℝ) ∧ S x := by
    obtain ⟨z,hz⟩ := μ.rounded_integral i
    refine ⟨z,by simpa using hz,?_,z,by simp⟩
    simpa [hz] using (hμ.1 i).2
  have sl : S L := ⟨by simpa only [Rat.cast_intCast] using Set.left_mem_Icc.mpr lt.le,L,by simp⟩
  have su : S U := ⟨by simpa only [Rat.cast_intCast] using Set.right_mem_Icc.mpr lt.le,U,by simp⟩
  have sol := rational_fill (q := q) (w := w) (m := m) (t := t) (μ := μ.rounded)
    sl su (by exact_mod_cast pL) (by exact_mod_cast hLU)
    (by simpa using hμ) loc (by simpa using (test _ cv t).mp h)
  exact ⟨_,by omega,sol.decomposition (fun _ h y hy => ⟨graph_mem h.1 y hy,h.2⟩)⟩

end Minlp.AnchorEnvelope
