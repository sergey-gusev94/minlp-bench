module

public import Minlp.AnchorBitWorkOutput
public import Minlp.AnchorBitWorkSeparation

@[expose] public section

/-!
# Reciprocal membership, decomposition and separation schedules

For either domain the lower test is a single bounded-width sum over the
stack atoms. On acceptance use the scalar mixture and the rational tails.
On rejection use either an input inequality or one pass over the stack to
emit a strict affine separator.
-/

namespace Minlp.AnchorEnvelope.Sweep
open Finset

variable {n W N k : ℕ} {a b m v t u : ℚ} {q w : Fin n → ℚ} {S : Set ℚ}
  {A : Table k} {D : ℚ → Prop} {L : Atoms} {G : Set (Point n)}
  {f : ℚ → ℚ} {F : ℝ → ℝ} {T : ℚ → Tangent} {test : ℚ → ℚ}

def Evaluates (f : ℚ → ℚ) := ∀ (S : Set ℚ) (x : ℚ), x ∈ S → ∃ i ≤ 62, Code S (f x) i

theorem eval_inv : Evaluates (fun x => 1/x) :=
  fun _ _ hx => ⟨_,by decide,Code.one.div (.read hx)⟩

theorem eval_rounded : Evaluates rounded := by
  intro S x hx
  have u := Code.read hx
  have y := u.sub u.floor
  exact ⟨_,by decide,((Code.one.sub y).mul (Code.one.div u.floor)).add
    (y.mul (Code.one.div u.ceil))⟩

theorem integral_on (hi : Inside a b L)
    (e : ∀ x : ℚ, (x:ℝ) ∈ Set.Icc (a:ℝ) b → (f x:ℝ) = F x) :
    (asLaw L).expect F = (integral L f:ℝ) := by
  refine (law_sum L (fun z => (z.2:ℝ)*F z.1)).trans ?_
  simp only [integral,Rat.cast_list_sum,List.map_map,Function.comp_def,Rat.cast_mul]
  exact congrArg List.sum (List.map_congr_left fun z hz => by rw [e _ (hi z hz)])

theorem integral_emits (hs : Bound S W) (h : Holds S L)
    (hn : L.length ≤ N) (hf : Evaluates f) :
    Emits S (accum W N) (2*N+1) {integral L f} := by
  let g (z : ℚ × ℚ) := z.2*f z.1
  have eq : integral L f = ∑ i, g (L.get i) := by
    rw [← List.sum_ofFn]
    simpa only [List.ofFn_get,Function.comp_def,integral,g] using congrArg List.sum
      (List.map_ofFn (f := L.get) (g := g))
  rw [eq]
  refine (Emits.total hn hs (f := fun i => g (L.get i)) ?_).slots (by omega)
  intro i
  obtain ⟨_,_,code⟩ := hf _ _ (h.get i).1
  exact ((Code.read (h.get i).2).mul code).short (by omega)

def singleStore (S : Set ℚ) (a b m t : ℚ) (q w : Fin n → ℚ) (f : ℚ → ℚ) :=
  let r := integral (build m q w).1.atoms f
  (stackStore S a b m t q w ∪ {r}) ∪ {t-r}

theorem single_emits (hs : Bound S W) (d : Loaded S a b m v t q w) (hf : Evaluates f) :
    Emits S (scanWidth n W) (stackSlots n+2*(n+1)+2) (singleStore S a b m t q w f) := by
  let L := (build m q w).1.atoms
  let R := stackStore S a b m t q w
  let H := grow (grow W)
  let U := R ∪ {integral L f}
  have st := stack_emits hs d
  have hR : Bound R H := st.bound (hs.mono ((grow_le _).trans (grow_le _)))
  have hl : Holds R L := stack_holds
  have e := integral_emits hR hl (build_spec m q w).2.2.1 hf
  have hU : Bound U (scanWidth n W) := e.save.bound
    (hR.mono ((grow_le _).trans ((accum_le _ _).trans (grow_le _))))
  have ht : t ∈ U := Or.inl (Or.inl (Or.inl d.recip))
  have hr : integral L f ∈ U := Or.inr rfl
  have diff := Emits.eval hU ((Code.read ht).sub (.read hr)).short
  exact ((st.raise (scanWidth_le _ _)).seq (e.save.next diff.save)).slots (by omega)

def fillWidth (n W : ℕ) := Table.tableWidth (2*n+4) (grow (grow W))
def fillSlots (n : ℕ) := 4*(2*n+4)+Table.tableSlots (2*n+4) n

theorem fillWidth_le (n W : ℕ) : W ≤ fillWidth n W :=
  (grow_le _).trans ((grow_le _).trans ((grow_le _).trans (Table.tableWidth_le _ _)))

theorem fill_schedule (hs : Bound S W) (d : Loaded S a b m v t q w)
    (ha : 0 < a) (hab : a < b) (lin : linear a b m q w)
    (hl : D a) (hr : D b) (hg : Realizes G D a b)
    (h : A.Ready D a b m u q w) (hn : k+2 ≤ 2*n+4)
    (em : Emits S W (k*2) A.cells) (hu : u ∈ S)
    (lo : u ≤ t) (up : t ≤ (a+b-m)/(a*b)) :
    ∃ R, Emits S (fillWidth n W) (fillSlots n) R ∧ Outputs R G (k+2) m t q w := by
  let U := S ∪ A.cells
  let B := A.mix a b m (ratio u ((a+b-m)/(a*b)) t)
  let V := U ∪ B.cells
  have hU : Bound U (grow W) := em.save.bound (hs.mono (grow_le _))
  have d' := d.extend (show S ⊆ U from Set.subset_union_left)
  have h' : A.Stored U := Table.stored Set.subset_union_right
  have e := Table.mix_emits hU d' h' (show u ∈ U from Or.inl hu)
  have hV : Bound V (grow (grow W)) := e.save.bound (hU.mono (grow_le _))
  have d'' := d'.extend (show U ⊆ V from Set.subset_union_left)
  have h'' : B.Stored V := Table.stored Set.subset_union_right
  have ready := h.mix ha hab hl hr ⟨lin.1,lin.2.1⟩ lo up
  obtain ⟨R,run,_,_,out⟩ := ready.output_schedule hg hn hV d'' h'' lin
  have wd : grow W ≤ fillWidth n W := (grow_le _).trans
    ((grow_le _).trans (Table.tableWidth_le _ _))
  refine ⟨R,(((em.save.next e.save).raise wd).seq run).slots ?_,out⟩
  unfold fillSlots
  omega

def singleSlots (n : ℕ) := stackSlots n+2*(n+1)+2+fillSlots n
def singleWidth (n W : ℕ) := fillWidth n (grow (scanWidth n W))

/-- The domain-specific part is the starting scalar table. -/
def Prepared (D : ℚ → Prop) (N : ℕ) (a b m : ℚ) (q w : Fin n → ℚ) (f : ℚ → ℚ) :=
  let L := (build m q w).1.atoms
  ∃ (k : ℕ) (A : Table k), k+2 ≤ N ∧ A.Ready D a b m (integral L f) q w ∧
    ∀ {S W}, Bound S W → Holds S L → Emits S W (k*2) A.cells

theorem single_schedule (hs : Bound S W) (d : Loaded S a b m v t q w)
    (ha : 0 < a) (hab : a < b) (hl : D a) (hr : D b)
    (hg : Realizes G D a b) (sub : G ⊆ graph n a b (fun x => 1/x))
    (hv : ∀ y ∈ G, F y.1 ≤ y.2.1) (hf : Evaluates f)
    (he : ∀ x : ℚ, (x:ℝ) ∈ Set.Icc (a:ℝ) b → (f x:ℝ) = F x)
    (hc : Touch a b F T) (cost : ∀ S, Cheap S T test)
    (hn : N ≤ 2*n+4) (prep : linear a b m q w → Prepared D N a b m q w f) :
    ∃ R, Emits S (singleWidth n W) (singleSlots n) R ∧
      singleStore S a b m t q w f ⊆ R ∧
      (accepts a b m t q w f → ∃ k ≤ N, Outputs R G k m t q w) ∧
      (¬ accepts a b m t q w f → Reject R G (candidate m t q w)) := by
  let U := singleStore S a b m t q w f
  let H := grow (scanWidth n W)
  let L := (build m q w).1.atoms
  have e := single_emits hs d hf
  have hU : Bound U H := e.bound
    (hs.mono ((grow_le _).trans ((scanWidth_le _ _).trans (grow_le _))))
  have e₀ : S ⊆ U := fun _ e => Or.inl (Or.inl (Or.inl (Or.inl e)))
  have d' := d.extend e₀
  have hx : Holds U L := (stack_holds (a := a) (b := b) (t := t) (S := S)).extend
    (fun _ e => Or.inl (Or.inl e))
  have hu : integral L f ∈ U := Or.inl (Or.inr rfl)
  have wd : scanWidth n W ≤ singleWidth n W := (grow_le _).trans (fillWidth_le _ _)
  by_cases yes : accepts a b m t q w f
  · obtain ⟨k,A,hk,hA,init⟩ := prep yes.1
    obtain ⟨R,em,out⟩ := fill_schedule hU d' ha hab yes.1 hl hr hg hA
      (hk.trans hn) (init hU hx) hu yes.2.1 yes.2.2
    refine ⟨U ∪ R,(e.raise wd).seq em.save,Set.subset_union_left,fun _ => ⟨k+2,hk,?_⟩,
      fun h => (h yes).elim⟩
    obtain ⟨p,x,y,h,e⟩ := out
    exact ⟨p,x,y,fun i => ⟨Or.inr (h i).1,Or.inr (h i).2.1,Or.inr (h i).2.2.1,
      fun j => ⟨Or.inr ((h i).2.2.2 j).1,Or.inr ((h i).2.2.2 j).2⟩⟩,e⟩
  by_cases pass : preliminary a b m t q w
  · have hi := Inside.of_valid (build_envelope (linear_iff.mp pass.1)).2.2.1.1
    have low : t < integral L f := lt_of_not_ge (fun h => yes ⟨pass.1,h,pass.2⟩)
    have bad : (t:ℝ) < (asLaw L).expect F := by
      rw [integral_on hi he]
      exact Rat.cast_lt.mpr low
    obtain ⟨R,em,sub',cut⟩ := lower_reject (G := G) hU d'.one hx hi hc (cost U)
      (fun y hy => ⟨(sub hy).2.2,(sub hy).1,hv y hy⟩) bad
    refine ⟨R,((e.raise wd).seq (em.raise (fillWidth_le _ _))).slots ?_,
      sub',fun h => (yes h).elim,fun _ => cut⟩
    unfold singleSlots fillSlots
    omega
  exact ⟨U,(e.raise wd).slots (Nat.le_add_right _ _),Set.Subset.refl _,
    fun h => (yes h).elim,fun _ => (early d' ha hab pass).sub sub⟩

theorem reciprocal_graph {x : ℚ} {y : Fin n → ℚ} (hx : x ∈ Set.Icc a b)
    (hy : ∀ j, y j ∈ Set.Icc 0 1) :
    rationalPoint x y ∈ graph n a b (fun u => 1/u) := by
  refine ⟨⟨Rat.cast_le.mpr hx.1,Rat.cast_le.mpr hx.2⟩,by simp [rationalPoint],fun j => ?_⟩
  have e := Rat.cast_le (K := ℝ) |>.mpr (hy j).2
  exact ⟨⟨Rat.cast_nonneg.mpr (hy j).1,by simpa [rationalPoint] using e⟩,
    by simp [rationalPoint]⟩

theorem continuous_schedule (hs : Bound S W) (d : Loaded S a b m v t q w)
    (ha : 0 < a) (hab : a < b) :
    let G := graph n a b (fun x => 1/x)
    let yes := accepts a b m t q w (fun x => 1/x)
    ∃ R, Emits S (singleWidth n W) (singleSlots n) R ∧
      singleStore S a b m t q w (fun x => 1/x) ⊆ R ∧
      (yes → ∃ k ≤ n+3, Outputs R G k m t q w) ∧
      (¬ yes → Reject R G (candidate m t q w)) := by
  intro G yes
  refine single_schedule (D := fun _ => True) hs d ha hab trivial trivial
    (fun _ _ h _ hy => reciprocal_graph h hy) (Set.Subset.refl _)
    (fun _ h => h.2.1.symm.le) eval_inv (by simp) (inv_touch ha b)
    (fun _ => inv_cheap) (by omega) (fun lin => ?_)
  have len := (build_spec m q w).2.2.1
  exact ⟨_,_,by omega,raw_ready lin,fun _ h => raw_emits h⟩

theorem integer_schedule {l r : ℤ} (hs : Bound S W) (d : Loaded S l r m v t q w)
    (ha : 0 < l) (hab : l < r) :
    let G := integerGraph n l r (fun x => 1/x)
    let yes := accepts l r m t q w rounded
    ∃ R, Emits S (singleWidth n W) (singleSlots n) R ∧
      singleStore S l r m t q w rounded ⊆ R ∧
      (yes → ∃ k ≤ 2*n+4, Outputs R G k m t q w) ∧
      (¬ yes → Reject R G (candidate m t q w)) := by
  intro G yes
  have h₁ : (1:ℚ) ≤ l := by exact_mod_cast (show (1:ℤ) ≤ l by omega)
  refine single_schedule (D := fun x => ∃ j : ℤ, (x:ℝ) = j) hs d
    (Int.cast_pos.mpr ha) (Int.cast_lt.mpr hab) ⟨l,by simp⟩ ⟨r,by simp⟩
    (fun x h hx y hy => ?_) (fun y hy => ?_) (fun y hy => ?_)
    eval_rounded (fun x hx => interp_eq (h₁.trans (Rat.cast_le.mp hx.1)))
    (integer_touch h₁ _) (fun _ => integer_cheap) le_rfl (fun lin => ?_)
  · refine ⟨?_,h⟩
    simpa only [Rat.cast_intCast] using reciprocal_graph hx hy
  · simpa only [Rat.cast_intCast] using hy.1
  · obtain ⟨e,j,h⟩ := hy
    have hj : 0 < j := Int.cast_pos.mp
      (((Int.cast_pos (R := ℝ)).mpr ha).trans_le (e.1.1.trans_eq h))
    rw [e.2.1,h,interp_int hj]
  have len := (build_spec m q w).2.2.1
  exact ⟨_,_,by omega,round_ready lin,fun b h => round_emits h b⟩

end Minlp.AnchorEnvelope.Sweep
