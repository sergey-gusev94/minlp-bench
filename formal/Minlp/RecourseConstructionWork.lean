module

public import Minlp.RecourseEncoding

@[expose] public section

/-!
# Bit work and output length at fixed loading rank

The only external algorithm is the solver of individual compact rational
LPs. The construction charges its actual queries, all rational traces,
sign-vector processing, factorization of every surviving Hessian and
the serialization of the computed rows.
-/

noncomputable section
namespace Minlp.RecourseWork

open Finset RationalElimination BorderedZ AllocationWork
open scoped Classical

variable {I K V D : Type} [Fintype I] [Fintype K] [Fintype V] [Fintype D] {n b : ℕ}

namespace Poly

omit [Fintype K] [Fintype V] in
theorem Fits.widen {P : Poly K V} (h : P.Fits b) (le : b ≤ n) : P.Fits n :=
  ⟨fun i j => (h.1 i j).mono le,fun i => (h.2 i).mono le⟩

end Poly

namespace Data

def thresholdWidth (n b : ℕ) := (b+1)*(1 + Poly.entry n + 1 + 3 + 1)

def recordWidth (n b : ℕ) :=
  b + thresholdWidth n b + cellWidth n b + solveBits (n+1) (cellWidth n b)

def prepBound (n b : ℕ) :=
  let d := Poly.entry n
  n*(n*d+d) * unitCost ((b+1)*d) +
  n*(1+n*d+n+2*(1+d+1+3+1)) * unitCost (thresholdWidth n b)

def rowsBound (n b r : ℕ) :=
  Binary.outputSize n (recordWidth n b) (Tests.patternBound n r)

def bodyBound (O : LP) (n b r : ℕ) :=
  let C := Tests.patternBound n r
  prepBound n b + Tests.signBound O n (thresholdWidth n b) r +
  Tests.listWork (2*n) C + C * (cellBound n b + 1) + rowsBound n b r

variable (S : Data I V) (P : Poly K V) (p : V → ℚ) (T : D → V → ℚ)

def prepWork := bitWork (P.projectTrace p T) + bitWork (S.inspect p T)

theorem prepare (hk : Fintype.card K ≤ n) (hv : Fintype.card V ≤ n)
    (hi : Fintype.card I ≤ n) (hd : Fintype.card D ≤ n) (ha : P.Fits b)
    (hs : S.Fits b) (hp : ∀ i, Small b (p i)) (ht : ∀ j i, Small b (T j i)) :
    (S.tests p T (P.project p T)).Fits (thresholdWidth n b) ∧ S.prepWork P p T ≤ prepBound n b := by
  obtain ⟨rows,project⟩ := P.project_bound p T hv hd hk ha hp ht
  obtain ⟨ld,off,inspect⟩ := S.inspect_bound p T hi hv hd hs hp ht
  have hle : (b+1)*Poly.entry n ≤ thresholdWidth n b :=
    Nat.mul_le_mul_left _ (by omega)
  exact ⟨⟨rows.widen hle,fun j k => ld j.1 k,fun j => off j.1 j.2⟩,
    Nat.add_le_add project.bits inspect.bits⟩

theorem slots (hi : Fintype.card I ≤ n) : Fintype.card (S.Active T × Bool) ≤ 2*n := by
  rw [Fintype.card_prod,Fintype.card_bool,Nat.mul_comm]
  exact Nat.mul_le_mul_left _ ((Fintype.card_subtype_le _).trans hi)

variable (Y : Poly K D) (O : LP) (flags : V → Bool)

theorem block_bound (hk : Fintype.card K ≤ n) (hv : Fintype.card V ≤ n)
    (hi : Fintype.card I ≤ n) (hd : Fintype.card D ≤ n) (hb : 1 ≤ b)
    (hs : S.Fits b) (hp : ∀ i, Small b (p i)) (ht : ∀ j i, Small b (T j i))
    (rows : (S.tests p T Y).Fits (thresholdWidth n b)) (m : S.Active T → ReachableCurvature.Mode) :
    (Binary.block (S.block p T Y m)).length ≤ Binary.blockSize n (recordWidth n b) ∧
    S.cellWork p T m ≤ cellBound n b := by
  obtain ⟨l,c,_,fac,work⟩ := S.cell_bound p T m hi hv hd hb hs hp ht
  have r : thresholdWidth n b ≤ recordWidth n b := by unfold recordWidth; omega
  have v : cellWidth n b ≤ recordWidth n b := by unfold recordWidth; omega
  have f : solveBits (n+1) (cellWidth n b) ≤ recordWidth n b := Nat.le_add_left _ _
  have cuts : (S.cuts p T m).Fits (recordWidth n b) := by
    constructor
    · intro j k
      have coeff : Small (recordWidth n b) (S.load T j.1 k).result :=
        (rows.2.1 j k).mono r
      simp only [Data.cuts,Matrix.of_apply]
      split
      · exact coeff
      exact coeff.neg
    intro j
    have coeff : Small (recordWidth n b) (S.offset p j.1 j.2).result :=
      (rows.2.2 j).mono r
    simp only [Data.cuts]
    split
    · exact coeff.neg
    exact coeff
  have sq : (S.block p T Y m).squares.length ≤ n ∧
      ∀ a ∈ (S.block p T Y m).squares,
        Small (recordWidth n b) a.1 ∧ ∀ j, Small (recordWidth n b) (a.2 j) := by
    simp only [block]
    cases e : (S.squares T m).result with
    | none => simp
    | some s =>
      rw [e] at fac
      exact ⟨fac.1.trans hd,fun a h =>
        ⟨(fac.2 a h).1.mono f,fun j => ((fac.2 a h).2 j).mono f⟩⟩
  exact ⟨Binary.block_size hk (S.slots T hi) hd (rows.1.widen r) cuts
    (fun j => (l j).mono v) (c.mono v) sq.1 sq.2,work⟩

def stageWork :=
  let U := S.tests p T Y
  let F := S.modes p T Y O
  (U.signs O).work +
  Tests.listWork (Fintype.card (S.Active T × Bool)) (U.signs O).patterns.card +
  ∑ m ∈ F, (S.cellWork p T m + 1)

def bodyWork :=
  let Y := P.project p T
  S.prepWork P p T + S.stageWork p T Y O + (Binary.encode (S.emit p T Y O P flags)).length

/-- This estimate includes the unsuccessful case. A rejected block can
still be serialized with its missing square list replaced by the empty list. -/
theorem body_bound (hk : Fintype.card K ≤ n) (hv : Fintype.card V ≤ n)
    (hi : Fintype.card I ≤ n) (hd : Fintype.card D ≤ n) (hb : 1 ≤ b)
    (ha : P.Fits b) (hs : S.Fits b) (hp : ∀ i, Small b (p i)) (ht : ∀ j i, Small b (T j i))
    (hc : IsCompact (P.project p T).rows.domain) (hne : (P.project p T).rows.domain.Nonempty) :
    let Y := P.project p T
    let r := (S.tests p T Y).rank
    S.bodyWork P p T O flags ≤ bodyBound O n b r ∧
    (Binary.encode (S.emit p T Y O P flags)).length ≤ rowsBound n b r := by
  let Y := P.project p T
  let U := S.tests p T Y
  let F := S.modes p T Y O
  let C := Tests.patternBound n U.rank
  obtain ⟨rows,prep⟩ := S.prepare P p T hk hv hi hd ha hs hp ht
  have hj := S.slots T hi
  have signs := U.signs_bound O hc hne rows hk hj hd
  have count : (U.signs O).patterns.card ≤ C :=
    U.enumerate_count O hc hne univ.toList (nodup_toList _) hj
  have card : F.card ≤ C := card_image_le.trans count
  have decode : Tests.listWork (Fintype.card (S.Active T × Bool)) (U.signs O).patterns.card ≤
      Tests.listWork (2*n) C := by unfold Tests.listWork; gcongr
  have cell := S.block_bound p T Y hk hv hi hd hb hs hp ht rows
  have work : (∑ m ∈ F, (S.cellWork p T m + 1)) ≤ C * (cellBound n b + 1) := by
    refine (sum_le_sum (g := fun _ => cellBound n b + 1)
      (fun m _ => Nat.add_le_add (cell m).2 le_rfl)).trans ?_
    rw [sum_const,smul_eq_mul]
    exact Nat.mul_le_mul_right _ card
  have w : b ≤ recordWidth n b := by unfold recordWidth; omega
  have out : (Binary.encode (S.emit p T Y O P flags)).length ≤ rowsBound n b U.rank :=
    Binary.encoding_bound hk hv hd hj (by rw [Fintype.card_coe]; exact card)
      (ha.widen w) (fun i => (hp i).mono w) (fun i j => (ht i j).mono w)
      (fun i => (cell i.val).1)
  have stages := Nat.add_le_add (Nat.add_le_add signs decode) work
  refine ⟨Nat.add_le_add ?_ out,out⟩
  rw [add_assoc (prepBound n b),add_assoc (prepBound n b)]
  exact Nat.add_le_add prep stages

variable [LinearOrder V]

/-- The rank in the bound is the rank of the projected active loadings,
without the repeated copy for the second threshold. -/
def loadingRank :=
  let M := S.reduced (P.origin O) (P.columns O)
  Module.finrank ℝ (Submodule.span ℝ (Set.range fun i => (M.q i).b.toLinearMap))

def sourceWidth (L : ℕ) := L + solveBits (L+1) L + 1

def totalWork :=
  let N := (Binary.input P S flags).length
  N + P.chartWork O + S.bodyWork P (P.origin O) (P.columns O) O flags

def fixedRankBound (O : LP) (L r : ℕ) :=
  L + Poly.chartBound O L L + bodyBound O L (sourceWidth L) r

def encodingBound (L r : ℕ) := rowsBound L (sourceWidth L) r

/-- Bounds from the original binary input length, for all compact nonempty
shared domains. The constants and degree of the individual LP solver are
fixed, and the only input-dependent exponent is the loading rank. -/
theorem construction_bound (hc : IsCompact P.rows.domain) (hne : P.rows.domain.Nonempty) :
    let N := (Binary.input P S flags).length
    let r := S.loadingRank P O
    S.totalWork P O flags ≤ fixedRankBound O N r ∧
    (Binary.encode (S.formulation O P flags)).length ≤ encodingBound N r := by
  let N := (Binary.input P S flags).length
  let p := P.origin O
  let T := P.columns O
  let Y := chartDomain O P
  obtain ⟨hk,hv,hi,ha,hs⟩ := Binary.input_bound P S flags
  obtain ⟨hp,ht,hd⟩ := P.chart_size O hc ha hv
  obtain ⟨cy,iy⟩ := chart_properties O P hc hne
  have b : 1 ≤ sourceWidth N := Nat.le_add_left _ _
  have w : N ≤ sourceWidth N := by unfold sourceWidth; omega
  have c : solveBits (N+1) N ≤ sourceWidth N := by unfold sourceWidth; omega
  have h := S.body_bound P p T O flags hk hv hi hd b (ha.widen w) (hs.mono w)
    (fun j => (hp j).mono c) (fun j i => (ht j i).mono c) cy (iy.mono interior_subset)
  dsimp only at h
  rw [S.rank_eq] at h
  exact ⟨Nat.add_le_add (Nat.add_le_add le_rfl (P.chart_bound O hc ha hv hk)) h.1,h.2⟩

end Data
end Minlp.RecourseWork
