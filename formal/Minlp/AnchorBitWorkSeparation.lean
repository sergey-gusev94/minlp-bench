module

public import Minlp.AnchorBitWorkScan
public import Minlp.AnchorBitWorkCut
public import Minlp.DoubleAnchorAffine

@[expose] public section

/-!
# Pairing the computed tests with affine separators

A rejected linear bound or secant has a constant-size expression in the
input registers. For lower tests the schedule computes the two differences
of adjacent tangent coefficients at each retained leaf.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

variable {n W : ℕ} {a b m v t : ℚ} {q w : Fin n → ℚ} {S : Set ℚ}
  {G : Set (Point n)} {z : Point n} {f g : Point n → ℝ}

def Reject (S : Set ℚ) (G : Set (Point n)) (z : Point n) :=
  ∃ f, Priced S f (10*n+12) ∧ (∀ y ∈ G, f y ≤ 0) ∧ 0 < f z

theorem Reject.sub {H : Set (Point n)} (h : Reject S G z) (e : H ⊆ G) : Reject S H z := by
  obtain ⟨f,hf,le,lt⟩ := h
  exact ⟨f,hf,fun y hy => le y (e hy),lt⟩

theorem Reject.certificate (h : Reject S G z) :
    Reciprocal.Separated (convexHull ℝ G) z := by
  obtain ⟨f,hf,le,lt⟩ := h
  refine ⟨f,hf.affine,?_,lt⟩
  have cv : Convex ℝ {y | f y ≤ 0} := by
    intro x hx y hy r s hr hs e
    change f _ ≤ _
    rw [hf.combo _ _ e]
    exact add_nonpos (mul_nonpos_of_nonneg_of_nonpos hr hx)
      (mul_nonpos_of_nonneg_of_nonpos hs hy)
  exact fun _ hy => convexHull_min (fun y h => le y h) cv hy

theorem Reject.passes {i j : ℕ} (h : ¬ Reject S G z)
    (hf : Priced S f i) (hg : Priced S g j) (e : i+j+1 ≤ 12)
    (hle : ∀ y ∈ G, f y ≤ g y) : f z ≤ g z := by
  by_contra! gt
  exact h ⟨_,(hf.sub hg).pad (by omega),fun y hy => sub_nonpos.mpr (hle y hy),sub_pos.mpr gt⟩

def preliminary (a b m t : ℚ) (q w : Fin n → ℚ) :=
  linear a b m q w ∧ t ≤ (a+b-m)/(a*b)

private theorem graph_bounds {y : Point n} (h : y ∈ graph n a b (fun x => 1/x)) :
    Bounds a b y.1 y.2.2.1 y.2.2.2 := by
  refine ⟨h.1.1,h.1.2,fun j => ?_⟩
  obtain ⟨⟨hl,hu⟩,eq⟩ := h.2.2 j
  rw [eq]
  have pos := sub_nonneg.mpr hu
  refine ⟨hl,hu,mul_le_mul_of_nonneg_right h.1.1 hl,
    mul_le_mul_of_nonneg_right h.1.2 hl,?_,?_⟩
  · linarith only [mul_le_mul_of_nonneg_right h.1.1 pos]
  linarith only [mul_le_mul_of_nonneg_right h.1.2 pos]

/-- The secant is written without division by multiplying by ab. Thus all
coefficients of the early certificates are input registers. -/
theorem early (d : Loaded S a b m v t q w) (ha : 0 < a) (hab : a < b)
    (h : ¬ preliminary a b m t q w) :
    Reject S (graph n a b (fun x => 1/x)) (candidate m t q w) := by
  by_contra hn
  have z : Priced (n := n) S (fun _ => 0) 1 := by
    simpa using (Priced.constant (n := n) d.zero)
  have o : Priced (n := n) S (fun _ => 1) 1 := by
    simpa using (Priced.constant (n := n) d.one)
  apply h
  refine ⟨linear_iff.mpr ?_,?_⟩
  · refine ⟨Reject.passes hn (.constant d.left) .mean (by decide)
      (fun _ hy => (graph_bounds hy).1),
      Reject.passes hn .mean (.constant d.right) (by decide)
        (fun _ hy => (graph_bounds hy).2.1),fun j => ?_⟩
    have hj y (hy : y ∈ graph n a b (fun x => 1/x)) := (graph_bounds hy).2.2 j
    exact ⟨Reject.passes hn z (.mass j) (by decide) (fun _ hy => (hj _ hy).1),
      Reject.passes hn (.mass j) o (by decide) (fun _ hy => (hj _ hy).2.1),
      Reject.passes hn (.scale d.left (.mass j)) (.moment j) (by decide)
        (fun _ hy => (hj _ hy).2.2.1),
      Reject.passes hn (.moment j) (.scale d.right (.mass j)) (by decide)
        (fun _ hy => (hj _ hy).2.2.2.1),
      Reject.passes hn (.scale d.left (.sub o (.mass j))) (.sub .mean (.moment j)) (by decide)
        (fun _ hy => (hj _ hy).2.2.2.2.1),
      Reject.passes hn (.sub .mean (.moment j)) (.scale d.right (.sub o (.mass j))) (by decide)
        (fun _ hy => (hj _ hy).2.2.2.2.2)⟩
  have e := Reject.passes hn (.add (.scale d.left (.scale d.right .anchor)) .mean)
    (.add (.constant d.left) (.constant d.right)) (by decide) (by
      intro y hy
      have hp := (Rat.cast_pos (K := ℝ) |>.mpr ha).trans_le hy.1.1
      rw [hy.2.1]
      field_simp
      linarith only [mul_nonneg (sub_nonneg.mpr hy.1.1) (sub_nonneg.mpr hy.1.2)])
  have r : a*(b*t)+m ≤ a+b := by
    simp only [candidate] at e
    exact_mod_cast e
  exact (le_div_iff₀ (mul_pos ha (ha.trans hab))).mpr (by linarith)

def projection (y : DoubleAnchor.Point n) : Point n := (y.1,y.2.2.1,y.2.2.2)

def JointReject (S : Set ℚ) (G : Set (DoubleAnchor.Point n)) (z : DoubleAnchor.Point n) :=
  ∃ (f : Point n → ℝ) (c : ℚ), Priced S f (10*n+12) ∧ c ∈ S ∧
    (∀ y ∈ G, f (projection y) + c*y.2.1 ≤ 0) ∧ 0 < f (projection z) + c*z.2.1

noncomputable def jointCandidate (m v t : ℚ) (q w : Fin n → ℚ) : DoubleAnchor.Point n :=
  ((m:ℝ),(v:ℝ),(t:ℝ),fun j => (q j:ℝ),fun j => (w j:ℝ))

theorem Reject.joint (h : Reject S (graph n a b (fun x => 1/x)) (candidate m t q w))
    (hz : 0 ∈ S) (v : ℚ) :
    JointReject S (DoubleAnchor.graph n a b) (jointCandidate m v t q w) := by
  obtain ⟨f,hf,le,lt⟩ := h
  refine ⟨f,0,hf,hz,fun y hy => ?_,?_⟩
  · rw [Rat.cast_zero,zero_mul,add_zero]
    exact le _ ⟨hy.1,hy.2.2⟩
  rw [Rat.cast_zero,zero_mul,add_zero]
  exact lt

theorem JointReject.certificate {G : Set (DoubleAnchor.Point n)} {z : DoubleAnchor.Point n}
    (h : JointReject S G z) : DoubleAnchor.Separated (convexHull ℝ G) z := by
  obtain ⟨f,c,hf,_,le,lt⟩ := h
  refine ⟨_,.add (.reciprocal hf.affine) (.scale c (.square .anchor)),?_,lt⟩
  have cv : Convex ℝ {y | f (projection y) + c*y.2.1 ≤ 0} := by
    intro x hx y hy r s hr hs e
    change f (r • projection x + s • projection y) + c*(r*x.2.1 + s*y.2.1) ≤ 0
    rw [hf.combo _ _ e]
    change f (projection x) + c*x.2.1 ≤ 0 at hx
    change f (projection y) + c*y.2.1 ≤ 0 at hy
    linarith only [mul_nonpos_of_nonneg_of_nonpos hr hx,mul_nonpos_of_nonneg_of_nonpos hs hy]
  exact fun _ hy => convexHull_min (fun y h => le y h) cv hy

variable {F : ℝ → ℝ} {T : ℚ → Tangent} {test : ℚ → ℚ}

theorem lower_reject (hs : Bound S W) (ho : 1 ∈ S)
    (hl : Holds S (build m q w).1.atoms) (hi : Inside a b (build m q w).1.atoms)
    (hc : Touch a b F T) (cost : Cheap S T test)
    (hv : ∀ y ∈ G, Box y ∧ y.1 ∈ Set.Icc (a:ℝ) b ∧ F y.1 ≤ y.2.1)
    (fail : (t:ℝ) < (asLaw (build m q w).1.atoms).expect F) :
    ∃ R, Emits S W (3*(n+1)) R ∧ S ⊆ R ∧ Reject R G (candidate m t q w) := by
  obtain ⟨R,f,em,fr,eq,lo⟩ := lower_cut hs ho hl hi hc cost t
  refine ⟨S ∪ R,em.save,Set.subset_union_left,_,((fr.extend Set.subset_union_right).sub
    Priced.anchor).pad (by omega),fun y hy => ?_,sub_pos.mpr (fail.trans_eq eq.symm)⟩
  obtain ⟨h₁,h₂,h₃⟩ := hv y hy
  exact sub_nonpos.mpr ((lo y h₁ h₂).trans h₃)

theorem mixed_reject {c d : ℚ} (hs : Bound S W) (ho : 1 ∈ S)
    (hl : Holds S (build m q w).1.atoms) (hi : Inside a b (build m q w).1.atoms)
    (hc : Touch a b F T) (cost : Cheap S T test)
    (h₁ : Short S c) (h₂ : Short S d)
    (hv : ∀ y ∈ Set.Icc (a:ℝ) b, F y ≤ d*(1/y)-c*y^2)
    (fail : (d:ℝ)*t-c*(v:ℝ) < (asLaw (build m q w).1.atoms).expect F) :
    ∃ R, Emits S W (3*(n+1)+2) R ∧
      JointReject R (DoubleAnchor.graph n a b) (jointCandidate m v t q w) := by
  obtain ⟨R,f,em,fr,eq,lo⟩ := lower_cut hs ho hl hi hc cost t
  have pc : c ∈ R ∪ ({c,d} : Set ℚ) := by simp
  have pd : d ∈ R ∪ ({c,d} : Set ℚ) := by simp
  refine ⟨_,em.keep (Emits.pair hs h₁ h₂),_,
    c,((fr.extend Set.subset_union_left).sub (Priced.scale pd Priced.anchor)).pad
      (by omega),pc,fun y hy => ?_,?_⟩
  · have le := (lo (projection y) hy.2.2.2 hy.1).trans (hv _ hy.1)
    change f (projection y) - d*y.2.2.1 + c*y.2.1 ≤ 0
    rw [hy.2.1,hy.2.2.1]
    exact by change f (projection y) ≤ d*(1/y.1)-c*y.1^2 at le; linarith
  change 0 < f (candidate m t q w) - d*(t:ℝ) + c*(v:ℝ)
  rw [eq]
  linarith

open DoubleAnchor.Sweep

theorem inside_support {L : Atoms} (hi : Inside a b L) :
    ∀ x ∈ support L, x ∈ Set.Icc a b := by
  intro x hx
  obtain ⟨i,_,rfl⟩ := mem_image.mp hx
  have h := hi _ (List.get_mem L i)
  exact ⟨Rat.cast_le.mp h.1,Rat.cast_le.mp h.2⟩

theorem failed_mixed (hs : Bound S W) (d : Loaded S a b m v t q w)
    (hl : Holds S (build m q w).1.atoms) (hi : Inside a b (build m q w).1.atoms)
    (htrace : scanTrace (support (build m q w).1.atoms) (mass (build m q w).1.atoms)
      a b v t ⊆ S) (ha : 0 < a) (hab : a < b)
    (fail : ¬ scan (support (build m q w).1.atoms) (mass (build m q w).1.atoms) a b v t) :
    ∃ R, Emits S W (3*(n+1)+2) R ∧
      JointReject R (DoubleAnchor.graph n a b) (jointCandidate m v t q w) := by
  let L := (build m q w).1.atoms
  have known : ∀ x ∈ support L, x ∈ S := by
    intro x hx
    obtain ⟨i,_,rfl⟩ := mem_image.mp hx
    exact (hl.get i).1
  obtain ⟨z,hz,hz',bad⟩ := failed_scan ha hab.le (inside_support hi) known
    d.left d.right (representation L) fail
  have e : z ∈ S := hz.elim id (fun h => htrace h)
  have a' := Rat.cast_pos (K := ℝ) |>.mpr ha
  have b' := Rat.cast_lt (K := ℝ) |>.mpr hab
  rcases bad with bad|bad
  · refine mixed_reject hs d.one hl hi (first_touch ha hz') (first_cheap d.left e)
      Code.one.neg.short (((Code.read d.left).mul (Code.read e).sq).neg.short) ?_ ?_
    · intro y hy
      apply (DoubleAnchor.A_le a' b' hz' hy).trans_eq
      push_cast
      ring
    push_cast
    exact (show -(a*(z:ℝ)^2)*(t:ℝ)- -1*(v:ℝ) = v-a*(z:ℝ)^2*t by ring).trans_lt bad
  refine mixed_reject hs d.one hl hi (second_touch ha hz') (second_cheap d.right e)
    Code.one.short (((Code.read d.right).mul (Code.read e).sq).short) ?_ ?_
  · intro y hy
    apply (DoubleAnchor.B_le a' b' hz' hy).trans_eq
    push_cast
    ring
  push_cast
  exact (show b*(z:ℝ)^2*(t:ℝ)-1*(v:ℝ) = -(v:ℝ)+b*(z:ℝ)^2*t by ring).trans_lt bad

/-- The reciprocal interval and mixed tests suffice for both anchors. -/
def jointAccept (a b m v t : ℚ) (q w : Fin n → ℚ) :=
  let L := (build m q w).1.atoms
  preliminary a b m t q w ∧ recip (support L) (mass L) ≤ t ∧
    scan (support L) (mass L) a b v t

theorem recip_value (L : Atoms) :
    (asLaw L).expect (fun x => 1/x) = (recip (support L) (mass L) : ℝ) := by
  rw [representation,recip]
  push_cast
  exact sum_congr rfl fun _ _ => by ring

theorem joint_correct (ha : 0 < a) (hab : a < b) (m v t : ℚ) (q w : Fin n → ℚ) :
    jointAccept a b m v t q w ↔
      jointCandidate m v t q w ∈ convexHull ℝ (DoubleAnchor.graph n a b) := by
  let L := (build m q w).1.atoms
  have a' := Rat.cast_pos (K := ℝ) |>.mpr ha
  have b' := Rat.cast_lt (K := ℝ) |>.mpr hab
  constructor
  · rintro ⟨⟨lin,up⟩,lo,checks⟩
    have fit := (build_envelope (linear_iff.mp lin)).2.2.1
    refine DoubleAnchor.sufficient a' b' fit ⟨?_,?_⟩ ?_
    · rw [recip_value]
      exact Rat.cast_le.mpr lo
    · rw [(reciprocal a' b').2]
      exact_mod_cast up
    exact (scan_iff _ _ _ _ _ _ ha hab.le (inside_support (Inside.of_valid fit.1))
      (representation L)).mp checks
  intro hy
  obtain ⟨μ,hμ,_,_⟩ := DoubleAnchor.hull_law hy
  have test := ((joint_test ha hab hμ.bounds v t).2.mp hy)
  exact ⟨⟨linear_iff.mpr hμ.bounds,test.2.1.2⟩,test.2.1.1,test.2.2⟩

def jointStore (S : Set ℚ) (a b m v t : ℚ) (q w : Fin n → ℚ) : Set ℚ :=
  let L := (build m q w).1.atoms
  (stackStore S a b m t q w ∪ (moments (support L) (mass L) ∪ boundaries (support L) a b)) ∪
    scanTrace (support L) (mass L) a b v t

def scanWidth (n W : ℕ) := grow (accum (grow (grow W)) (n+1))

theorem scanWidth_le (n W : ℕ) : grow W ≤ scanWidth n W :=
  (grow_le _).trans ((grow_le _).trans ((accum_le _ _).trans (grow_le _)))

theorem Holds.extend {R : Set ℚ} {L : Atoms} (h : Holds S L) (e : S ⊆ R) : Holds R L :=
  fun x hx => ⟨e (h x hx).1,e (h x hx).2⟩

theorem joint_emits (hs : Bound S W) (d : Loaded S a b m v t q w) :
    Emits S (scanWidth n W) (stackSlots n+24*(n+1)+19) (jointStore S a b m v t q w) := by
  let L := (build m q w).1.atoms
  let U := stackStore S a b m t q w
  have st := stack_emits hs d
  have hU : Bound U (grow (grow W)) := st.bound (hs.mono ((grow_le _).trans (grow_le _)))
  have d' := d.extend (show S ⊆ U from fun _ e => Or.inl (Or.inl e))
  obtain ⟨_,_,_,ord⟩ := final_stack m q w
  have hl : Holds U L := stack_holds
  have cn : (support L).card ≤ n+1 :=
    card_image_le.trans (by rw [card_univ,Fintype.card_fin]; exact (build_spec m q w).2.2.1)
  have scan := scan_emits hU d' (fun _ hx => hl.support ord hx) cn
  rw [Nat.add_assoc]
  exact (st.raise (scanWidth_le n W)).seq scan

theorem joint_cut (hs : Bound S W) (d : Loaded S a b m v t q w)
    (ha : 0 < a) (hab : a < b) (fail : ¬ jointAccept a b m v t q w)
    (hl : Holds S (build m q w).1.atoms)
    (htrace : scanTrace (support (build m q w).1.atoms) (mass (build m q w).1.atoms)
      a b v t ⊆ S) :
    ∃ R, Emits S W (3*(n+1)+2) R ∧
      JointReject R (DoubleAnchor.graph n a b) (jointCandidate m v t q w) := by
  by_cases h : preliminary a b m t q w
  · have fit := (build_envelope (linear_iff.mp h.1)).2.2.1
    have hi := Inside.of_valid fit.1
    let L := (build m q w).1.atoms
    by_cases low : recip (support L) (mass L) ≤ t
    · exact failed_mixed hs d hl hi htrace ha hab (fun r => fail ⟨h,low,r⟩)
    have ne : (t:ℝ) < (asLaw L).expect (fun z => 1/z) := by
      rw [recip_value]
      exact Rat.cast_lt.mpr (lt_of_not_ge low)
    obtain ⟨R,em,e,hR⟩ := lower_reject (G := graph n a b (fun z => 1/z)) hs d.one hl hi
      (inv_touch ha b) inv_cheap (fun _ hy => ⟨hy.2.2,hy.1,hy.2.1.symm.le⟩) ne
    exact ⟨R,em.slots (by omega),hR.joint (e d.zero) v⟩
  exact ⟨S,(Emits.read (Set.Subset.refl _)).slots (Nat.zero_le _),
    (early d ha hab h).joint d.zero v⟩

def jointSlots (n : ℕ) := n*Nat.clog 2 (n+2)+41*n+57

theorem joint_schedule (hs : Bound S W) (d : Loaded S a b m v t q w)
    (ha : 0 < a) (hab : a < b) :
    ∃ R, Emits S (grow (scanWidth n W)) (jointSlots n) R ∧
      jointStore S a b m v t q w ⊆ R ∧
      (¬ jointAccept a b m v t q w →
        JointReject R (DoubleAnchor.graph n a b) (jointCandidate m v t q w)) := by
  let U := jointStore S a b m v t q w
  have init := joint_emits hs d
  have cost : stackSlots n+24*(n+1)+19+(3*(n+1)+2) = jointSlots n := by
    unfold stackSlots jointSlots
    omega
  by_cases h : jointAccept a b m v t q w
  · exact ⟨U,(init.raise (grow_le _)).slots (by omega),Set.Subset.refl _,fun e => (e h).elim⟩
  have hU : Bound U (grow (scanWidth n W)) :=
    init.bound (hs.mono ((grow_le _).trans ((scanWidth_le _ _).trans (grow_le _))))
  have d' := d.extend (show S ⊆ U from fun _ e => Or.inl (Or.inl (Or.inl (Or.inl e))))
  have hl : Holds U (build m q w).1.atoms :=
    (stack_holds (a := a) (b := b) (t := t) (S := S)).extend
      (fun _ e => Or.inl (Or.inl e))
  obtain ⟨R,em,cut⟩ := joint_cut hU d' ha hab h hl (fun _ e => Or.inr e)
  exact ⟨U ∪ R,((init.raise (grow_le _)).seq em.save).slots cost.le,
    Set.subset_union_left,fun _ => by
      obtain ⟨f,c,hf,hc,le,lt⟩ := cut
      exact ⟨f,c,hf.extend Set.subset_union_right,Or.inr hc,le,lt⟩⟩

end Minlp.AnchorEnvelope.Sweep
