module

public import Minlp.AnchorBitWorkStack

@[expose] public section

/-!
# A rational scalar table at the requested reciprocal moment

Start with the emitted atoms, rounding each to two adjacent integer slots
when required. Mix them with the endpoint law. The call bounds survive since
the endpoint law dominates every law with that mean on the interval.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

variable {n k : ℕ} {a b m t u : ℚ} {q w : Fin n → ℚ}
  {D : ℚ → Prop} {L : Atoms}

structure Table (k : ℕ) where
  x : Fin k → ℚ
  p : Fin k → ℚ

def raw (L : Atoms) : Table L.length :=
  ⟨fun i => (L.get i).1,fun i => (L.get i).2⟩

def roundTable (L : Atoms) : Table (L.length+L.length) :=
  ⟨Fin.append (fun i => (⌊(L.get i).1⌋:ℚ)) (fun i => (⌈(L.get i).1⌉:ℚ)),
    Fin.append (fun i => (L.get i).2*(1-((L.get i).1-⌊(L.get i).1⌋)))
      (fun i => (L.get i).2*((L.get i).1-⌊(L.get i).1⌋))⟩

noncomputable def Table.law (A : Table k) : Law :=
  ⟨k,fun i => A.p i,fun i => A.x i⟩

theorem round_law (L : Atoms) : (roundTable L).law = (asLaw L).rounded := by
  unfold Table.law Law.rounded roundTable asLaw
  dsimp only
  congr 1
  · funext i
    refine Fin.addCases (fun j => ?_) (fun j => ?_) i <;>
      simp only [Fin.append_left,Fin.append_right,frac,Rat.floor_cast,Rat.cast_mul,
        Rat.cast_sub,Rat.cast_one,Rat.cast_intCast]
  funext i
  refine Fin.addCases (fun j => ?_) (fun j => ?_) i <;>
    simp only [Fin.append_left,Fin.append_right,Rat.floor_cast,Rat.ceil_cast,Rat.cast_intCast]

def Table.avg (A : Table k) (f : ℚ → ℚ) := ∑ i, A.p i*f (A.x i)

def Table.call (A : Table k) (s : ℚ) := A.avg (fun y => max (y-s) 0)

structure Table.Ready (A : Table k) (D : ℚ → Prop) (a b m t : ℚ)
    (q w : Fin n → ℚ) : Prop where
  allowed : ∀ i, D (A.x i)
  range : ∀ i, A.x i ∈ Set.Icc a b
  weight : ∀ i, 0 ≤ A.p i
  total : ∑ i, A.p i = 1
  mean : A.avg id = m
  cost : A.avg (fun x => 1/x) = t
  calls : ∀ j s, w j-q j*s ≤ A.call s ∧ m-w j-(1-q j)*s ≤ A.call s

variable {A : Table k}

theorem ready_of_law (hl : ∀ i, D (A.x i))
    (h : A.law.Fits a b m (fun j => (q j:ℝ)) (fun j => (w j:ℝ)))
    (e : A.law.expect (fun x => 1/x) = t) : A.Ready D a b m t q w := by
  refine ⟨hl,fun i => ⟨Rat.cast_le.mp (h.1 i).2.1,Rat.cast_le.mp (h.1 i).2.2⟩,
    fun i => Rat.cast_nonneg.mp (h.1 i).1,?_,?_,?_,fun j s => ?_⟩
  · have total := h.2.1
    simp only [Law.total,Table.law] at total
    exact_mod_cast total
  · have mean := h.2.2.1
    simp only [Law.mean,Table.law] at mean
    unfold Table.avg
    exact_mod_cast mean
  · simp only [Law.expect,Table.law] at e
    unfold Table.avg
    exact_mod_cast e
  have c := (h.lower s).2.2 j
  simp only [Law.call,Table.law] at c
  unfold Table.call Table.avg
  exact_mod_cast c

theorem raw_ready (lin : linear a b m q w) :
    let L := (build m q w).1.atoms
    (raw L).Ready (fun _ => True) a b m (integral L (fun x => 1/x)) q w := by
  intro L
  exact ready_of_law (fun _ => trivial) (build_envelope (linear_iff.mp lin)).2.2.1
    (integral_eq L _ _ (by simp))

theorem round_ready {l r : ℤ} (lin : linear l r m q w) :
    let L := (build m q w).1.atoms
    (roundTable L).Ready (fun x => ∃ j : ℤ, (x:ℝ) = j) l r m (integral L rounded) q w := by
  intro L
  have h : (asLaw L).Fits l r m (fun j => (q j:ℝ)) (fun j => (w j:ℝ)) := by
    simpa only [Rat.cast_intCast] using (build_envelope (linear_iff.mp lin)).2.2.1
  apply ready_of_law
  · change (roundTable L).law.Integral
    rw [round_law]
    exact Law.rounded_integral _
  · rw [round_law,Rat.cast_intCast,Rat.cast_intCast]
    exact h.rounded
  rw [round_law]
  exact rounded_eq _

/-- Interpolation uses total division, so equal endpoints select the first. -/
def ratio (l h t : ℚ) := (t-l)/(h-l)

theorem ratio_spec {l h : ℚ} (lo : l ≤ t) (up : t ≤ h) :
    ratio l h t ∈ Set.Icc 0 1 ∧ (1-ratio l h t)*l + ratio l h t*h = t := by
  rcases (lo.trans up).eq_or_lt with rfl|lt
  · have e := lo.antisymm up
    simp [ratio,e]
  have e := sub_pos.mpr lt
  unfold ratio
  exact ⟨⟨div_nonneg (sub_nonneg.mpr lo) e.le,
    (div_le_one e).mpr (by linarith)⟩,by field_simp; ring⟩

def Table.mix (A : Table k) (a b m r : ℚ) : Table (k+2) :=
  ⟨Fin.cons b (Fin.cons a A.x),
    Fin.cons (r*((m-a)/(b-a))) (Fin.cons (r*((b-m)/(b-a))) (fun i => (1-r)*A.p i))⟩

theorem Table.mix_avg (A : Table k) (a b m r : ℚ) (f : ℚ → ℚ) :
    (A.mix a b m r).avg f = (1-r)*A.avg f +
      r*(((b-m)/(b-a))*f a+((m-a)/(b-a))*f b) := by
  simp [avg,mix,Fin.sum_univ_succ,mul_assoc,← mul_sum]
  ring

private theorem call_upper (h : A.Ready D a b m u q w) (hab : a < b) (s : ℚ) :
    A.call s ≤ ((b-m)/(b-a))*max (a-s) 0 + ((m-a)/(b-a))*max (b-s) 0 := by
  have gap := sub_pos.mpr hab
  let f (x : ℚ) := ((b-x)*max (a-s) 0+(x-a)*max (b-s) 0)/(b-a)
  have le (i : Fin k) : max (A.x i-s) 0 ≤ f (A.x i) := by
    obtain ⟨lo,up⟩ := h.range i
    apply (le_div_iff₀ gap).mpr
    rcases le_total 0 (A.x i-s) with g|g
    · rw [max_eq_left g]
      have l := mul_le_mul_of_nonneg_left (le_max_left (a-s) 0) (sub_nonneg.mpr up)
      have r := mul_le_mul_of_nonneg_left (le_max_left (b-s) 0) (sub_nonneg.mpr lo)
      linarith
    rw [max_eq_right g,zero_mul]
    exact add_nonneg (mul_nonneg (sub_nonneg.mpr up) (le_max_right _ _))
      (mul_nonneg (sub_nonneg.mpr lo) (le_max_right _ _))
  have cmp : A.call s ≤ A.avg f :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (le i) (h.weight i)
  have mean : ∑ i, A.p i*A.x i = m := h.mean
  apply cmp.trans_eq
  simp only [Table.avg,f,div_eq_mul_inv,mul_add,← mul_assoc,mul_sub,
    sum_add_distrib,← sum_mul,sum_sub_distrib,h.total,mean]
  ring

theorem Table.Ready.mix (h : A.Ready D a b m u q w)
    (ha : 0 < a) (hab : a < b) (hl : D a) (hr : D b)
    (hm : a ≤ m ∧ m ≤ b) (lo : u ≤ t) (up : t ≤ (a+b-m)/(a*b)) :
    (A.mix a b m (ratio u ((a+b-m)/(a*b)) t)).Ready D a b m t q w := by
  let r := ratio u ((a+b-m)/(a*b)) t
  obtain ⟨⟨nonneg,one⟩,val⟩ := ratio_spec lo up
  have gap := sub_pos.mpr hab
  have hb := ha.trans hab
  refine ⟨?_,?_,?_,?_,?_,?_,fun j s => ?_⟩
  · intro i
    refine Fin.cases ?_ (fun l => Fin.cases ?_ (fun j => ?_) l) i <;> simp [Table.mix,hl,hr,h.allowed]
  · intro i
    refine Fin.cases ?_ (fun l => Fin.cases ?_ (fun j => ?_) l) i <;>
      simp [Table.mix,hab.le,h.range]
  · intro i
    refine Fin.cases ?_ (fun l => Fin.cases ?_ (fun j => ?_) l) i <;> simp [Table.mix]
    · exact mul_nonneg nonneg (div_nonneg (sub_nonneg.mpr hm.1) gap.le)
    · exact mul_nonneg nonneg (div_nonneg (sub_nonneg.mpr hm.2) gap.le)
    exact mul_nonneg (sub_nonneg.mpr one) (h.weight _)
  · simp [Table.mix,Fin.sum_univ_succ,← mul_sum,h.total]
    field_simp
    ring
  · rw [mix_avg,h.mean]
    simp only [id]
    field_simp
    ring
  · rw [mix_avg,h.cost,show (b-m)/(b-a)*(1/a)+(m-a)/(b-a)*(1/b) = (a+b-m)/(a*b)
      by field_simp; ring]
    exact val
  have e : A.call s ≤ (A.mix a b m r).call s := by
    unfold call
    rw [mix_avg]
    have le := mul_le_mul_of_nonneg_left (call_upper h hab s) nonneg
    unfold call at le
    unfold r
    linarith only [le]
  exact ⟨(h.calls j s).1.trans e,(h.calls j s).2.trans e⟩

end Minlp.AnchorEnvelope.Sweep
