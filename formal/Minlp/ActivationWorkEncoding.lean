module

public import Minlp.ActivationWorkSigned

@[expose] public section

/-!
# Binary lengths of the activation records

The integer arguments also bound the reduced numerators and denominators
of the actual rational entries. Count the magnitudes and two sign bits
per fraction. The records use fixed slots for finite indices, masks and
tags, so their sizes do not depend on the choice of enumeration order.
-/

noncomputable section
namespace Minlp.ActivationWork
open Finset ActivationCharts

def encoded (q : ℚ) := bits q + 2

theorem log_bound {n k : ℕ} (h : n ≤ 2^k) : n.log2 ≤ k := by
  by_cases hn : n = 0
  · simp [hn]
  exact Nat.le_of_lt_succ ((Nat.log2_lt hn).mpr
    (h.trans_lt (Nat.pow_lt_pow_right (by decide) (Nat.lt_succ_self _))))

/-- Reduction to lowest terms cannot increase either magnitude. -/
theorem Small.encoded {q : ℚ} {k : ℕ} (h : Small k q) : encoded q ≤ word k := by
  obtain ⟨d,hd,a,eq,ha⟩ := h
  have he : (a : ℚ)/d = q := by
    apply Rat.cast_injective (α := ℝ)
    rw [Rat.cast_div,Rat.cast_intCast,Rat.cast_intCast,← eq]
    exact mul_div_cancel_left₀ _ (by exact_mod_cast hd.1)
  obtain ⟨c,hc,he'⟩ := Rat.exists_eq_mul_div_num_and_eq_mul_div_den a hd.1
  rw [he] at hc he'
  have nz : c ≠ 0 := by
    intro e
    exact hd.1 (by rw [he',e,zero_mul])
  have le (t : ℤ) : |t| ≤ |c*t| := by
    rw [abs_mul]
    exact le_mul_of_one_le_left (abs_nonneg _) (Int.one_le_abs nz)
  have hnum : q.num.natAbs ≤ 2^k := by
    have b := le q.num
    rw [← hc,← Int.natCast_natAbs] at b
    exact_mod_cast b.trans ha
  have hden : q.den ≤ 2^k := by
    have b := le (q.den : ℤ)
    rw [← he',abs_of_nonneg (Int.natCast_nonneg _)] at b
    exact_mod_cast b.trans hd.2
  unfold Minlp.ActivationWork.encoded bits word
  have := log_bound hnum
  have := log_bound hden
  omega

def vector {I : Type*} [Fintype I] (x : I → ℚ) := ∑ i, encoded (x i)

theorem vector_le {I : Type*} [Fintype I] {x : I → ℚ} {k : ℕ}
    (h : ∀ i, Small k (x i)) : vector x ≤ Fintype.card I * word k := by
  simpa [vector] using sum_le_card_nsmul univ (fun i => encoded (x i)) (word k)
    (fun i _ => (h i).encoded)

open scoped Classical in
/-- Rows of the lifted table are specified over the reals. On rational
entries this map retrieves their unique reduced representative. -/
def rational (x : ℝ) : ℚ := if e : ∃ q : ℚ, (q : ℝ) = x then e.choose else 0

theorem Small.rational {x : ℝ} {k : ℕ} (h : Small k x) : ((rational x : ℚ) : ℝ) = x := by
  obtain ⟨d,hd,a,eq,_⟩ := h
  have e : ∃ q : ℚ, (q : ℝ) = x := by
    refine ⟨(a : ℚ)/d,?_⟩
    rw [Rat.cast_div,Rat.cast_intCast,Rat.cast_intCast,← eq]
    exact mul_div_cancel_left₀ _ (by exact_mod_cast hd.1)
  rw [Minlp.ActivationWork.rational,dite_eq_left e]
  exact e.choose_spec

def rowBits (r : ActivationCovers.Components.Row 5) :=
  vector (rational ∘ r.slope) + encoded (rational r.intercept)

theorem RowSize.bits {r : ActivationCovers.Components.Row 5} {k : ℕ} (h : RowSize r k) :
    rowBits r ≤ 6 * word k := by
  obtain ⟨d,hd,hs,hi⟩ := h
  have eq {x : ℝ} (he : Scaled d k x) : Small k (rational x) := by
    have hx : Small k x := ⟨_,hd,he⟩
    rw [hx.rational]
    exact hx
  unfold rowBits
  apply (Nat.add_le_add (vector_le (fun i => eq (hs i))) (eq hi).encoded).trans
  rw [Fintype.card_fin]
  omega

def Entry.payload {I : Type*} [Fintype I] (a : Entry I) :=
  3*Fintype.card I + 1 + a.answer.elim vector vector

theorem Entry.space {I : Type*} [Fintype I] [DecidableEq I]
    {r : I → ActivationFaces.Row 5} {k : ℕ} {a : Entry I} (h : a.checked r k) :
    a.payload ≤ 3*Fintype.card I+1+(6+(2*Fintype.card I+1))*word k := by
  unfold payload
  apply Nat.add_le_add_left
  unfold checked at h
  cases e : a.answer with
  | inl y =>
    rw [e] at h
    exact (vector_le h.2).trans (Nat.mul_le_mul_right _ (by
      rw [Fintype.card_option,Fintype.card_fin]; omega))
  | inr w =>
    rw [e] at h
    exact (vector_le h.2).trans (Nat.mul_le_mul_right _ (by
      rw [Fintype.card_option,Fintype.card_prod,Fintype.card_bool]; omega))

def lpBits {I : Type*} [Fintype I]
    (p : TwoHub.MarginLP (Option (I × Bool)) (Option (Fin 5))) :=
  ∑ j, (vector (p.A j) + encoded (p.b j) + encoded (p.c j))

section Components
variable {C : Type*} {J : C → Type*} [Fintype C] [∀ i, Fintype (J i)]
  [∀ i, DecidableEq (J i)] {D : Model J} {m N : ℕ} {d : ℤ}
  (w : Prepared D m N) (hp : Packed D d N)

open scoped Classical in
theorem Prepared.lp_input (a : Entry (Labels C m)) (ha : a ∈ w.log) :
    lpBits (ActivationFaces.margin (ActivationFaces.prefixRows w.cover.record.rows a.domain)
      a.pattern) ≤ (w.stats hp).lpInput := by
  have bounds := (w.trial_bits hp a ha).1
  let H := (w.stats hp).height
  unfold lpBits
  refine (sum_le_card_nsmul _ _ (8*word H) (fun j _ => ?_)).trans_eq ?_
  · obtain ⟨lhs,b,c⟩ := bounds j
    apply (Nat.add_le_add (Nat.add_le_add (vector_le lhs) b.encoded) c.encoded).trans
    rw [Fintype.card_option,Fintype.card_fin]
    unfold H
    omega
  · rw [card_univ,Fintype.card_option,Fintype.card_prod,Fintype.card_bool,label_count,
      nsmul_eq_mul,Nat.mul_comm (rows _ _) 2,← Nat.mul_assoc]
    rfl

theorem Prepared.transcript (w : Prepared D m N) (hp : Packed D d N) :
    (w.log.map Entry.payload).sum ≤ (w.stats hp).t * (w.stats hp).trialSpace := by
  classical
  refine (List.sum_le_length_nsmul _ (w.stats hp).trialSpace ?_).trans_eq ?_
  · intro n hn
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hn
    have e := Entry.space (w.run.valid.2 a ha)
    rw [label_count] at e
    exact e
  · rw [List.length_map,nsmul_eq_mul]; rfl

theorem Prepared.qp_input (i : D.jobs w.cover) :
    (∑ j, vector (D.Q j)) + vector D.b + vector (D.limit i.val) ≤ (w.stats hp).qpInput := by
  obtain ⟨a,b⟩ := w.job_bits hp i
  have v := vector_le (fun j => (b j).1)
  have u := vector_le (fun j => (b j).2)
  have q := sum_le_card_nsmul univ (fun j => vector (D.Q j)) _ (fun j _ => vector_le (a j))
  rw [card_univ,nsmul_eq_mul,← Nat.mul_assoc] at q
  apply (Nat.add_le_add (Nat.add_le_add q v) u).trans
  rw [← Nat.add_mul,← Nat.add_mul]
  apply Nat.mul_le_mul_right
  have e := hp.size
  change _ ≤ N*N+2*N
  exact Nat.add_le_add (Nat.add_le_add (Nat.mul_le_mul e e) e) e |>.trans_eq (by ring)

/-- The transcript stores the occupied rows and answer of each trial.
Each chart slot reserves status bits and an affine candidate row per
coordinate as well as the actual validity rows and cost. -/
def Prepared.tableSpace (w : Prepared D m N) :=
  (∑ i, ∑ j, (2*m + (m*6*word (40*(N+1)^2) +
    rowBits (w.cover.table i j).cost + ∑ l, rowBits ((w.cover.table i j).test l)))) +
    ∑ i, (vector (w.cover.record.rows i).slope + encoded (w.cover.record.rows i).offset)

theorem Prepared.table_storage : w.tableSpace ≤ (w.stats hp).chartSpace := by
  let k := 40*(N+1)^2
  let slot := 2*m + 6*(3*m+1)*word k
  have one (i j) : 2*m + (m*6*word k + rowBits (w.cover.table i j).cost +
      ∑ l, rowBits ((w.cover.table i j).test l)) ≤ slot := by
    have c := ((w.charts i j).1.bits).trans (Nat.mul_le_mul_left 6
      (show word (16*(N+1)^2) ≤ word k by unfold word k; omega))
    have t := sum_le_card_nsmul univ (fun l => rowBits ((w.cover.table i j).test l))
      (6*word k) (fun l _ => (((w.charts i j).2 l).mono (by unfold k; omega)).bits)
    rw [card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_id] at t
    apply Nat.add_le_add_left
    exact (Nat.add_le_add (Nat.add_le_add (le_refl _) c) t).trans_eq (by ring)
  unfold tableSpace
  apply Nat.add_le_add
  · have b := sum_le_card_nsmul univ _ (4^m*slot) (fun i _ => by
      simpa only [card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_id] using
        sum_le_card_nsmul univ _ slot (fun j _ => one i j))
    rw [card_univ,nsmul_eq_mul,← Nat.mul_assoc] at b
    exact b
  · refine (sum_le_card_nsmul _ _ (6*word k) (fun i _ => ?_)).trans_eq ?_
    · apply (Nat.add_le_add (vector_le (w.short i).1) (w.short i).2.encoded).trans
      rw [Fintype.card_fin]; unfold k; omega
    · rw [card_univ,label_count,nsmul_eq_mul,← Nat.mul_assoc]; rfl

def Prepared.payload (w : Prepared D m N) (y : D.jobs w.cover → Coord J → ℚ) :=
  w.tableSpace + (w.log.map Entry.payload).sum +
  (∑ s : w.cover.record.faces, (2*rows (Fintype.card C) m + vector (w.cover.record.point s) +
    1 + 2*Fintype.card C*m + Fintype.card (Coord J))) +
  ∑ j : D.jobs w.cover, (Fintype.card (Coord J) +
    (vector (y j) + encoded (D.price j.val (y j))) + 1)

theorem Prepared.storage (y : D.jobs w.cover → Coord J → ℚ)
    (hc : ∀ i l, Small (3*(N+1)^2) (y i l))
    (hv : ∀ i, Small (20*(N+1)^2) (D.price i.val (y i))) :
    w.payload y ≤ (w.stats hp).storage := by
  unfold payload Stats.storage
  refine Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (w.table_storage hp)
    (w.transcript hp)) ?_) ?_
  · refine (sum_le_card_nsmul _ _ (w.stats hp).faceSpace (fun s _ => ?_)).trans_eq ?_
    · have t := vector_le (w.samples s)
      rw [Fintype.card_fin] at t
      exact Nat.add_le_add (Nat.add_le_add_right (Nat.add_le_add_right
        (Nat.add_le_add_left t _) _) _) hp.size
    · rw [card_univ,Fintype.card_coe,nsmul_eq_mul]; rfl
  · refine (sum_le_card_nsmul _ _ (w.stats hp).jobSpace (fun i _ => ?_)).trans_eq ?_
    · have t := vector_le (fun l => (hc i l).mono (m := 40*(N+1)^2) (by omega))
      have v := ((hv i).mono (m := 40*(N+1)^2) (by omega)).encoded
      refine Nat.add_le_add_right (Nat.add_le_add hp.size ?_) 1
      refine (Nat.add_le_add t v).trans ?_
      rw [← Nat.succ_mul]
      exact Nat.mul_le_mul_right _ (Nat.succ_le_succ hp.size)
    · rw [card_univ,Fintype.card_coe,nsmul_eq_mul]; rfl

end Components

open RationalPolytopeQP

def programBits {I J : Type*} [Fintype I] [Fintype J] (P : Program I J) :=
  (∑ i, vector (P.Q i)) + vector P.b + encoded P.k +
    ∑ j, (vector (P.rows.lhs j) + encoded (P.rows.rhs j))

theorem ProgramSize.encoding {I J : Type*} [Fintype I] [Fintype J]
    {P : Program I J} {k : ℕ} (h : ProgramSize P k) :
    programBits P ≤ (Fintype.card I*Fintype.card I + Fintype.card I + 1 +
      Fintype.card J * (Fintype.card I + 1))*word k := by
  have q := sum_le_card_nsmul univ (fun i => vector (P.Q i)) _ (fun i _ => vector_le (h.q i))
  have rows := sum_le_card_nsmul univ (fun j => vector (P.rows.lhs j) + encoded (P.rows.rhs j))
    _ (fun j _ => Nat.add_le_add (vector_le (h.lhs j)) (h.rhs j).encoded)
  rw [card_univ,nsmul_eq_mul,Nat.cast_id] at q rows
  exact (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add q (vector_le h.b))
    h.constant.encoded) rows).trans_eq (by ring)

namespace Loading
open ActivationCovers.Signed ActivationCovers.Regions
open scoped Classical

def lineSpace (N : ℕ) (i : Line) :=
  2*word (argument N) + 3*word (rowBound N) +
    (encoded i.a + encoded i.b + encoded i.t.c + encoded i.t.k + encoded i.t.d)

def witnessBits {I J : Type*} [Fintype I] [Fintype J] (m : ℕ)
    (P : Program I J) (w : Witness I J) :=
  1+m+(vector w.x + vector w.u)+encoded (P.value w.x)

variable {B C T R : Type*} {J : B → Type*} [Fintype B] [Fintype C]
  [∀ b, Fintype (J b)] [Fintype T] [Fintype R] {D : ActivationCovers.Signed.Model C T R J}
  (g : Diagram D (length D))

/-- The five fixed isolator slots in a line record suffice for the
reduced endpoints and the three signed integer coefficients. -/
theorem Diagram.isolator (i : Line) (hi : i ∈ g.lines) :
    ∃ (l u : ℚ) (θ : ℝ) (z : RootData (rowBound (length D)) l u θ), z.code = i.t ∧
      encoded l + encoded u +
        (z.a.natAbs.log2 + 2 + (z.b.natAbs.log2 + 2) + (z.c.natAbs.log2 + 2)) ≤
          2*word (argument (length D)) + 3*word (rowBound (length D)) := by
  obtain ⟨j,_,rfl⟩ := mem_image.mp hi
  obtain ⟨l,u,hl,hu,θ,z,hz⟩ := g.source j
  refine ⟨l,u,θ,z,hz,?_⟩
  have digit {a : ℤ} (h : |a| ≤ 2^rowBound (length D)) :
      a.natAbs.log2 + 2 ≤ word (rowBound (length D)) := by
    rw [← Int.natCast_natAbs] at h
    have h' : a.natAbs ≤ 2^rowBound (length D) := by exact_mod_cast h
    have e := log_bound h'
    unfold word; omega
  have ha := digit z.ha
  have hb := digit z.hb
  have hc := digit z.hc
  have el := hl.encoded
  have eu := hu.encoded
  omega

theorem Diagram.input (j : D.jobs g.lines) :
    programBits (D.fixed j.val) ≤ g.stats.originalInput :=
  ((pack D).choose_spec.fixed j.val).encoding

def Diagram.payload (r : D.jobs g.lines →
    Witness (ActivationCovers.Signed.Coord C J) (R ⊕ Sigma J ⊕ Sigma J)) :=
  (∑ i ∈ g.lines, lineSpace (length D) i) +
  (Slabs.cells g.lines).card * Fintype.card (Sigma J) +
  ∑ j : D.jobs g.lines, witnessBits (Fintype.card (Sigma J)) (D.fixed j.val) (r j)

theorem Diagram.storage {r : D.jobs g.lines →
    Witness (ActivationCovers.Signed.Coord C J) (R ⊕ Sigma J ⊕ Sigma J)}
    (hr : ShortRecord g r) : g.payload r ≤ g.stats.record := by
  unfold payload Counts.record
  refine Nat.add_le_add (Nat.add_le_add ?_ le_rfl) ?_
  · have bound (i) (hi : i ∈ g.lines) :
        lineSpace (length D) i ≤ 2*word (argument (length D)) + 3*word (rowBound (length D)) +
          5*word (lineBits (length D)) := by
      obtain ⟨j,_,rfl⟩ := mem_image.mp hi
      have h := g.size j
      have a := h.a.encoded
      have b := h.b.encoded
      have c := h.root.c.encoded
      have t := h.root.coeff.encoded
      have d := h.root.rad.encoded
      unfold lineSpace
      omega
    have h := sum_le_card_nsmul _ _ _ bound
    rw [nsmul_eq_mul,Nat.cast_id] at h
    exact h
  · refine (sum_le_card_nsmul _ _ (1+g.stats.indicators+
      (g.stats.dim+g.stats.rows)*word g.stats.proofBits+word g.stats.outputBits)
      (fun j _ => ?_)).trans_eq ?_
    · obtain ⟨x,u,v⟩ := hr j
      unfold witnessBits
      apply Nat.add_le_add _ v.encoded
      rw [Nat.add_mul]
      exact Nat.add_le_add_left (Nat.add_le_add (vector_le x) (vector_le u)) _
    · rw [card_univ,Fintype.card_coe,nsmul_eq_mul]; rfl

end Loading
end Minlp.ActivationWork
