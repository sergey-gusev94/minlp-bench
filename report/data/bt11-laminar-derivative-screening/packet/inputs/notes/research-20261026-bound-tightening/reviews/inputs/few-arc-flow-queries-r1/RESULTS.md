# Exact joint costs for small groups of original TTSP flow arcs

2026-10-28. **Author candidate GQ0–GQ12. Every new result, helper,
map, boundary, cost, bit, output and whole-composition statement is 0/2
independent full reviews.** The four source/design notes at the END of
`sources.sha256` supply provenance and ZERO votes, not premises. This
packet proves its bridges and direct engine below; it assumes no open
engine interface. No scientific program, worked example or checker ran.

One fixed complete integer-data ordinary continuous flow LP with a supplied
verified physical binary two-terminal series-parallel (TTSP) decomposition
supports exact joint conditional minima at small groups of original arcs.
The answer immediately retains minimizing choices. Rational targets use
joint integer-corner mixtures, rather than separate scalar interpolation.
The state method is pseudopolynomial and can be enormous. The contribution
candidate is this particular complete acquisition/query/output ledger;
the mathematical and data-structure techniques are classical. No native
usefulness, empirical speed, alternative-algorithm lower bound or priority
claim is made.

## GQ0. Complete contract, statuses and theorem

Use the complete original LP

```
F = { f : div_v(f)=b_raw,v for EVERY original vertex v,
          l_e <= f_e <= u_e for EVERY original arc ID e },
v(f)=c0+sum_e c_e f_e,
div_v(f)=sum_(e out of v) f_e-sum_(e into v) f_e.                 (1)
```

Every original bound endpoint and balance is an integer, including all
unselected wide arcs. Costs c_e, c0, query targets and cutoff U are signed
rationals. Variables are continuous. Finite bounds may be negative or
singletons. Physical parallel and antiparallel IDs stay distinct.

Admission is exactly frozen SP0–SP3/RF0 with the stronger integer-data
hypothesis: supplied binary ownership tree, physical ordered ports, leaf
signs, fresh series joins, all original arc/vertex coverage, one edge-bearing
component, and separately checked isolates. Decomposition discovery is not
free. If a raw/source LP is supplied, its COMPLETE row/column/constant/
scaling/source map must cover all actual rows and fields. Read repetitions,
zeros and cancelled entries before aggregation. Explicit source evaluation,
external indexing and implicit expansion pay their actual costs and resulting
encodings. Extra cuts, objective floors, shared capacities, gains, potential
laws, other commodities, nonlinear rows, loops and unrepresented components
are unsupported; none is silently omitted. U is an external comparison,
not an extra optimized tree row.

Fix nonnegative integers k and r_max, read at their full binary lengths.
Check an owned universe of eligible ORIGINAL IDs against their DECLARED
widths u_e-l_e<=k. No projected-width substitution is made. A query supplies
a raw list of ID/target pairs and optionally U. After explicit coalescing,
G has g<=r_max distinct eligible IDs, with a target on ALL of them. The
answer is the attained value

```
q_G(t)=min {v(f): f in F, f_e=t_e for ALL e in G},                (2)
```

or TARGET EMPTY, plus an immediately acquired minimizing-choice handle
when finite. A finite value above U is FINITE ABOVE U, never emptiness;
equality passes. q_G(t)<=U is exactly joint cutoff feasibility for this
same LP and given targets. It is not a group-selection objective.
Even above U, return the promised EXACT value and minimizing handle;
an early cutoff flag does not replace this value-query contract.

INPUT INVALID (malformed/nonrational/nonfinite fields, bad IDs/parameters
or excessive distinct group size), UNSUPPORTED admission, UNCUT EMPTY,
TARGET EMPTY and finite above U remain distinct. Nonintegral original
bounds/balances are unsupported here. SP's validated legitimate box,
isolate, total-balance and partial/root contradictions establish uncut
emptiness; failed topology does not. Read/check all submitted fields even
when an earlier field determines an exit. Validate syntax/IDs/eligibility/
group size before using a target contradiction as an empty-fiber answer.

For a raw list of length h_in, sort by valid indexed ID and coalesce equal
rational targets in O(h_in log(2+h_in)) comparisons/index work plus actual
input, canonicalization and operand-bit costs. A conflicting pair on one
valid ID gives TARGET EMPTY after full validation. Arbitrarily many repeated
pairs do not receive the g-sized bound. Check original target bounds before
making corners; a valid outside-box target gives TARGET EMPTY. Empty groups
return the paid uncut optimum and a charged handle. Exact equality of targets
means rational equality, not identical unreduced strings.

Let H count one plus all actual fixed raw/evaluated/source/index records,
numeric fields, certificate links and linear-size SP records BEFORE
cancellation; let L_fixed count their full binary encodings. H excludes
the later state/history tables. Actual expansion or indexing beyond that
explicit convention is additional work. Write lambda=log(2+H),
R=r_max*k and D=2R+1. For m>0, the following candidate theorem holds by
GQ1–GQ11:

* Once-paid complete acquisition has O(H lambda+H D^3) rational/integer/
  comparison/index work AND TOTAL allocated records, plus actual extra
  source/index/encoding costs. Retained BASE state tables have O(H D^2) cells;
  TOTAL records are a different measure.
* For a valid query, let d be its number of noninteger target coordinates.
  At most 2^d DISTINCT integer-corner calls, from the SAME base, acquire
  the exact value/empty status and actual minimizing choices. Its charge is
  the raw-list charge above plus

```
2^d [ O(1+g D^3 lambda^2) + O(g) ] + C(d),                      (3)
```

  plus actual ID/target/U/source/index/copy/byte work. C(0)=0; GQ9 gives
  an explicit finite C(d)=O(T_d B_d) for d>=1, with no small-LP oracle.
* EACH requested complete original rational minimizer from a saved handle
  takes O((d+1)H) scalar work AND TOTAL new records, plus actual source,
  encoding, replay, copying and serialized output. It follows already
  acquired choices and weights. Old answers decode independently.
* These bounds sum over EVERY finite arbitrary nonmonotone history, as
  stated in GQ11, with all obsolete/discarded/intermediate records counted.
  Bit work and encoded storage are polynomial in the explicit charged
  work and actual encodings, by the separate GQ10 proof; no constant-bit
  or near-linear bit-time interpretation is intended.

No-arc, r_max=0 and k=0 branches are specified in GQ12. There is no numeric
cap D<=H, no PL-piece cap, automatic method selector or uncharged fallback.
Choosing this state branch pays its actual build, even if later abandoned.

Scientific premises are the frozen accepted SP, RF, FB, FCERT and SA RESULTS
in `reviews/inputs/`, pinned in the ledger. The parent supplied their 2/2
accepted status; historical author-time 0/2 headers remain unchanged.
Other frozen sources in the ledger are comparators/consumer context, not
new inference rules. No CURRENT, review report or parent ledger is a proof
premise. Named primary texts provide attribution; all new helpers are
proved here. The four final design/source entries are provenance only.

## GQ1. Paid integral anchor and the actual old tree

Pay SP1–SP3 validation/compilation and FB's exact minimum/full primal on
the actual generated tree. Use RF6's specified additional acquisition,
not rounding that possibly fractional FB primal: FCERT2/4 recovers checked
complementary equality prices on the transposed forest. With old augmented
system Az=0, old boxes I_i and residual coefficients
rho_i=c_i+(A^T pi)_i, complementary optimality gives

```
b=c0+sum_i min_(z_i in I_i) rho_i z_i,
v(z)-b=sum_i [rho_i z_i-min_(u in I_i) rho_i u] >=0.             (4)
```

For completeness, (4) follows by pi^T Az=0, expanding the objective,
and using equality of primal and complementary lower value at the paid
optimum. Every term is nonnegative on its box. Thus fixing an old lower
endpoint when rho_i>0, upper when rho_i<0, and retaining the WHOLE interval
when rho_i=0 gives exactly the whole optimal face in BOTH directions.
Do not fix every bound active at the fractional optimum. Old nonzero RHS
slacks contribute to (4) and cannot be dropped. No dense objective row is
added. FCERT's actual prices and identity scans are paid.

SP2's integer signed interval sums/shifts/intersections make all old ends,
root and normalization slacks integers. The narrowed optimal-face boxes
therefore have integer ends. FRESH SA1 calibration on those boxes has
integer cavity endpoints because every old coefficient is a unit sign.
Choose an integer root endpoint and use SA4's descending allocation: the
required signed child sum and lower contributions are integers; distribute
integer residual demand in stable order using min(remaining, integer
capacity), then undo unit signs. All assignments are integer and remain
in their cavities. This is an actual constructive integral optimum a,
with checked original value b, and its unique full old extension alpha.
All old auxiliaries and slacks are included. RF6 proves the acquisition
and O(H) additional work/TOTAL records; prior FB histories are retained in
the charge. RF10/SP6/FB5/FCERT4/SA6 supply its actual encoding bounds.

Keep the ORIGINAL old SP boxes unchanged. The face-narrowed boxes are
separate paid copies used ONLY to acquire a and alpha. Retain both
histories and their costs. The common translated model and C_R below
use the ORIGINAL old boxes, NEVER the optimal-face copies: queries may
require off-face conditional optima. No face restriction survives as
a query constraint.

Here is the precise SP model to which the new argument applies. For each
of the 2m-1 decomposition nodes keep x_N, each original f_e literally,
its ORIGINAL c_e, and rows

```
leaf:      x_N-epsilon_e f_e=0;
parallel:  x_P-x_L-x_R=0;
series:    x_P-x_L=0,       x_R-x_P=d_P,  d_P=B_L+b_raw,j.        (5)
```

Use SP2's finite integer J_N boxes and fixed root x_root=b_raw,s. Each
old row has ONE old fixed normalization slack, coefficient +1, value
minus its RHS (0 or -d_P). Thus the once-augmented old model is Az=0.
SP3 proves the equal-cost pointwise bijection T(f), with
x_N(f)=div_(s_N,E_N)(f): divergence at ONE actual physical first port
over that component's actual incident ORIGINAL-ID subset. It also proves
unique inverse/source coverage; no descendant-ID sets must be enumerated.

Translate EVERY old coordinate y=z-alpha using the ORIGINAL old SP boxes.
All old equations become Ay=0;
old slack DIFFERENCES and root difference are fixed zero, even where their
untranslated fields are nonzero. Bounds are old translated integer boxes
containing zero, and objective is

```
V(y)=b+sum_(original e) c_e y_e.                                (6)
```

Only original variable nodes own unaries, b once. For p parallel and s
series nodes p+s=m-1, row count rho=m+p+2s=2m-1+s, old variable count
N_old=3m-1+rho=5m-2+s, and old incidence-tree node count

```
n=N_old+rho=7m-3+2s <=9m-5.                                    (7)
```

These counts follow by counting (5), then one old slack per row. They
count old VARIABLE plus ROW nodes for the direct DP, not BW's doubly
normalized coordinates. SP's one-point grafts make this a tree: a parallel
graft adds one row and two x children; series adds two pairwise row/x
paths; a leaf adds row/f; each old slack adds a leaf. A partial x has at
most one parent row and two own rows, hence variable degree<=3; root
degree<=2, f/slack degree one; row degree<=4 with two or three structural
(f/x) incidences and its slack. Fixed fields do not change the topology.

Define ONE common C_R by intersecting EVERY original-f and partial-x
translated box with [-R,R], keeping the old boxes, root singleton and
every old zero slack. It contains zero, lifts to a subset of F with
identical cost, and has unmasked minimum b. Translation/clipping/tree
arrays take O(H) work/records plus actual endpoint/parameter arithmetic.
No HG layer, new slack, second FB or free reoptimization is used.

## GQ2. Common clipping preserves ALL real joint targets

Let f be any original feasible flow at valid targets. About optimal a,
use the canonical residual difference: original ID e contributes only
e,+ of amount f_e-a_e if positive, only e,- of amount a_e-f_e if
negative, and neither if zero. Its physical capacities are respectively
u_e-a_e and a_e-l_e, its costs +c_e and -c_e. This is a nonnegative
circulation h_res of cost v(f)-b, with NO opposite slots for the same ID.
RF1 also has a direct proof here: every positive-capacity directed simple
residual cycle has nonnegative cost, since a sufficiently small positive
augmentation would otherwise improve a while preserving every original
balance and box. Edges individually may have negative costs. No potentials
or nonnegative reduced-edge oracle is acquired or used.

A finite positive circulation decomposes into finitely many simple
directed cycles gamma_j of positive masses mu_j: follow positive arcs
until a vertex repeats, subtract the minimum on the resulting simple
cycle, and repeat. At least one positive slot disappears at each step,
none is created; the remainder is a circulation. This proves finite
termination for real amounts, not only rational amounts. It is solely an
existence proof; the acquisition/query algorithms NEVER execute it.

For each selected e with delta_e=t_e-a_e!=0, let own(e) be its canonical
slot. Retain the UNION of all cycles meeting any such slot. For delta_e=0
both slots were absent, so none can be introduced. Every changed selected
slot retains all its mass, because all cycles using it were retained;
its opposite remains absent. Thus the retained circulation g' preserves
ALL selected values, including mixed signs, zero changes and cycles
shared by several selected IDs. With M its total retained cycle mass,

```
M <= sum_(e in G,delta_e!=0) sum_(j: own(e) in gamma_j) mu_j
  = sum_(e in G) |t_e-a_e| <= g k <= R.                         (8)
```

A shared cycle is counted several times only on the upper-bound side.
Slotwise 0<=g'<=h_res; removing complete cycles releases capacity. Hence
f'=a+physical(g') satisfies all original bounds and balances and has
v(f')<=v(f), because only nonnegative-CYCLE-cost terms were removed.
Zero-cost cycles may be removed without strictness. Parallel/antiparallel
IDs, including a two-edge cycle, remain separate slots throughout.

Each retained simple cycle changes any original coordinate by at most its
mass. To bound partial x, use its actual one-port incidence-subset identity
from GQ1. At a physical vertex a simple residual cycle has at most one
incoming and one outgoing slot. A reverse slot's original signed change
has exactly the residual direction's divergence. Restricting those two
incidences to ANY original-ID subset gives divergence 0, +mu_j or -mu_j.
Therefore each cycle's partial-x change is at most mu_j, and every old
original/partial difference of T(f')-alpha has absolute value<=M<=R.
Its old boxes hold because f' is feasible; root and slack differences are
zero. Thus T(f')-alpha belongs to C_R, with all targets unchanged.

If the original target fiber is nonempty, compactness gives a conditional
minimizer f*. Apply this construction to f*: conditional optimality forces
v(f')=q_G(t). Conversely every clipped fiber point lifts to an original
fiber point of the same cost. This proves equality of minima and BOTH
empty-fiber directions for EVERY REAL in-box target, in the SAME C_R.
If all deltas vanish or G is empty, retain no cycle; a attains b. The
restriction can exclude feasible unselected wide values. It is not an
all-F bijection, a safe new bound on an unselected arc, independent scalar
compatibility, or a Cartesian feasible-box certificate.

## GQ3. Integer-box integrality and integral clipped corner minima

We prove the needed ordinary-flow integrality explicitly. In ANY finite
bounded ordinary flow polytope with integer balances and integer arc
intervals, possibly further integer singletons/intervals, take any real
feasible f. If some arcs are noninteger, form their undirected multigraph
with distinct original IDs. No nonisolated vertex has degree one: its
single noninteger signed term plus all other integer terms could not sum
to its integer balance. With no loops, a finite such graph has an
undirected simple cycle (possibly a two-ID parallel cycle): extend a
nonbacktracking walk until its first repeated vertex and retain that
cycle. Let d have coefficient +1/-1 on the cycle according to agreement
with a chosen traversal. Then div(d)=0.

Every touched f_e lies strictly between its floor and ceiling. In the
+d and -d directions take the positive first distances eta_+,eta_-
to one of those integer endpoints. Both f^+=f+eta_+ d and
f^-=f-eta_- d stay inside those floor/ceiling intervals, hence the
integer actual bounds, preserve balances, and have fewer noninteger
IDs. Existing integer IDs are untouched. Moreover

```
f = eta_-/(eta_++eta_-) f^+ + eta_+/(eta_++eta_-) f^-.            (9)
```

Repeat on each noninteger descendant. Each branch has depth<=m, so this
gives a FINITE convex decomposition into integral feasible flows even
for irrational f. The tree might be exponential; it is an existence
proof NEVER enumerated in setup, corners or output.

An integer-target fiber is such an integer-box polytope. Decompose its
attained conditional optimum. Every positive leaf has cost>=q_G(t);
their average is q_G(t), so every positive leaf is an integral optimum.
Choose one. Its residual amounts about integral a are integers; cycle
subtraction in GQ2 has integer masses. Retaining the union gives an
integral clipped conditional optimum. Partial x is an integer signed
incidence sum; all translated old slacks/root are zero. Consequently

```
q_G(t)= b+min {sum_e c_e y_e: y in C_R integral,
                              y_e=t_e-a_e for ALL e in G},      (10)
```

with both empty directions. An arbitrary continuous solver's optimizer
need not itself be integral. GQ3 is not an additional query-time solve.

## GQ4. Direct scalar boundaries and heavy chains

Root the OLD incidence tree at x_root. Every row's parent is structural,
its children are one or two structural variables and its old slack leaf.
Choose a maximum-subtree-size heavy child at each nonleaf, breaking ROW
ties in favor of structural children, then fixed ID. A row has a
structural child of size>=1 and a slack of size exactly one, so its heavy
child is ALWAYS structural. It has at most one other structural LIGHT
child plus its old slack. A variable's heavy child is a row. A bottom
has no children and is a variable. This avoids a hidden two-light-variable
convolution. For a light child c of v, a heavy child has size>=size(c),
so size(v)>=1+2 size(c). Thus any upward path crosses O(log(2+n)) light
edges, even on a physically deep tree. Compute parent/subtree/heavy/light/
chain/head/position/chain-parent arrays in O(n) work/TOTAL records using
explicit stacks. There are at most n chains and boundedly many light
children per old node; retain slack chains too.

The shared scalar alphabet is {-R,...,R}, D=2R+1. Index i means
val(i)=i-R; PHYSICAL ZERO has index zeta=R. Every incidence edge at a
variable v carries y_v. Thus a variable head's incoming boundary fixes
ITS OWN coordinate; a row head's incoming boundary fixes its EXTERNAL
PARENT variable, whose unary it does NOT own. For a head h, E_h(i) is
the exact minimum of descendant original unaries conditional on that
boundary; absent extension is a blocked flag. A row head additionally
checks the parent's fixed clipped interval, a redundant feasibility check.
At the root use a formal incoming boundary on x_root itself; its domain
is {0}, so the answer uses zeta, with no minimization over root states.

Here are direct D-by-D operators T_v(i,j), output i at the parent edge
and input j at the heavy edge. The cost of v and its entire light subtrees
is included; the heavy subtree is excluded. Every FINITE cell stores each
forced light-boundary index and a direct pointer to the EXACT immutable
light-child chain record used to obtain its value.

For a variable with heavy row child, let u_v(q)=c_e q for literal f_e,
zero otherwise. If val(i) belongs to its current box/mask and i=j, set

```
T_v(i,j)=u_v(val(i))+sum_(light row children h) E_h(i),            (11)
```

provided all terms are finite; otherwise block. Its finite choices pass
i to every light child. A bottom variable has ONLY dummy column d0=0:

```
T_v(i,d0)=u_v(val(i)) if allowed; all other cells block.          (12)
```

The dummy column has NO physical meaning; index 0 on an actual incidence
edge means -R, while physical zero is zeta=R. They coincide numerically
when R=0 but have different roles. No dummy is emitted as a coordinate.
An old slack bottom permits only zeta and owns zero cost. An original f
bottom uses its actual clipped box and, when selected, its singleton mask.

For a row with structural parent p, structural heavy child h, old slack
ell and optional other structural light child w, its ACTUAL unit signs give

```
a_p y_p+a_h y_h+[a_w y_w]+a_ell y_ell=0.                         (13)
```

First check val(i) in fixed I_p and val(j) in fixed I_h. Their own node
operators enforce any masks. With no w require a_p val(i)+a_h val(j)=0
and set T_row(i,j)=E_ell(zeta) if finite. With w, compute
q=-(a_p val(i)+a_h val(j))/a_w; division is only a unit sign. Check q
in [-R,R] AND actual I_w BEFORE forming/accessing index q+R. If both
E_w(q+R) and E_ell(zeta) are finite, set

```
T_row(i,j)=E_w(q+R)+E_ell(zeta);                                (14)
```

otherwise block. Store q+R when present and zeta, with exact child
records. Blocked cells store NO CHOICE, not a numerical infinity/big-M.
There is no parent/heavy unary or row unary here. Old slack difference
zero is retained regardless of its original nonzero RHS value.

Local exactness follows directly: a variable must broadcast one coordinate
to all incident edges. A row parent/heavy pair uniquely forces its only
remaining structural child, or must obey the binary equality. Disjoint
light subtrees meet only at these forced boundaries and attain their
finite E values. These conditions are necessary and sufficient, with
signed costs unchanged and each unary owned once. The full table and all
forced choices take O(D^2) work/TOTAL records once the constant many child
records are available. A temporary q lies in [-2R,2R] and is checked
before indexing. Recompute light sums in full; never subtract a blocked
old message. No min-normalization or unrecorded offset is used.

## GQ5. Chain products, attained messages and base acquisition

Along each chain, store balanced midpoint segment products of its local
operators in top-to-bottom order, under

```
(P*Q)(i,j)=min_t [P(i,t)+Q(t,j)],                               (15)
```

omitting blocked operands. Enumerate all D candidates at each cell,
retaining the least minimizing split t, or NO CHOICE when blocked.
Each multiplication takes O(D^3) work AND TOTAL records, including
discarded candidates, arithmetic/comparison scratch and split choices;
retained tables/argmins have O(D^2) entries. No fast multiplication or
choice oracle is assumed. A whole chain ends at a variable bottom, so
its head vector is EXACTLY

```
F_h(i)=P_h(i,d0)=E_h(i).                                        (16)
```

Proof of (16) and attainment: each split in an expanded product labels
the actual connecting incidence edge by the same physical value in both
operators. GQ4 enforces each variable/equality and glues its attained
light assignments. Only the bottom uses dummy d0. Conversely a feasible
subtree assignment induces these labels and candidates, and its cost is
at least their minimum. Induction on products and chain hierarchy proves
both directions, including blocked iff no extension. There is no extra
head-state min, pairwise M/J conversion or tuple state: a row head's i
still means its parent variable; a variable head's i means itself.

For a chain interval, its Owned region is its old nodes plus all full
light subtrees attached there. Adjacent intervals' Owned regions are
disjoint. A variable unary belongs only where its variable NODE occurs;
a row can check its external boundary box without owning that unary.
Every finite cell/candidate is a sum of distinct owned original unaries.
This proves absolute single ownership throughout (15), not just at root.
The whole answer is P_root(zeta,d0). The base zero difference is feasible;
optimal a and GQ1's lift imply its unmasked root value is zero. This
constant check after the paid build is not another optimizer. Local and
intermediate values can be negative.

Immutable records are explicit. A chain segment leaf holds its local
table/choices, box/mask identity and exact child-chain record pointers.
An internal segment record holds its interval, two child pointers,
product and EVERY finite split. A chain record holds chain ID, segment
root and copied head vector (16); the global root record fixes zeta and
its finite value/blocked flag. A persistent indexed chain directory is
a fixed balanced full binary tree on the next-power-of-two padded chain-ID
range, with explicit unused sentinels. Lookup follows one path; set copies
one path and reuses untouched child pointers. Each costs O(log(2+n))
index work/records; no constant-time persistent dictionary or full-array
copy is hidden. Actual pointers/history IDs have paid encodings.

Build chains bottom-up in the light hierarchy, using a temporary indexed
base array for already built child records; then build the base directory
once. A chain of q old nodes has q leaves and q-1 products; total q=n.
Head copies cost O(D) per chain. Local construction O(nD^2), products
O(nD^3), topology/domain/directory O(n), give O(HD^3) base work AND
TOTAL records after GQ1. Include every slack, blocked flag, source/domain
record, temporary path/array and discarded scalar candidate. Retained
BASE tables use O(HD^2) cells separately. Permanently retain D_base;
retained later versions are counted by the history ledger, not this base bound.

## GQ6. Serial masks, complete propagation and saved histories

An integer corner target fixes original leaf e to delta_e=t_e-a_e.
Validate its actual encoding/eligible ID and domain; legitimate outside
domain is TARGET EMPTY. Start each integer group with directory D_cur:=D_base. For
each of its g distinct original leaves, build (12) permitting only
delta_e+R and its original unary. Fetch its current chain record, copy
the segment-tree path to that leaf, and recompute every product/split
on the path. Copy its new head column into a new chain record and set
that chain's directory entry by a copied directory path.

If this is not the root chain, its head has one light parent p. Fetch
ALL constant many current light-child chain records of p from the updated
directory ONCE, before any cell/product loop; rebuild p's operator using
(11) or (13)–(14) and their exact child links. Fetch its current chain
record once and repeat the segment update/head copy/directory set.
Continue to the global root EVEN IF numerical head values are unchanged.
Row-head and variable-head meanings are precisely GQ4's; no boundary
conversion is needed. Slack head uses physical zeta. Ancestors of an
original f leaf cannot be other original f leaves, so these ancestor
unaries/boxes are the fixed base data; masks previously installed at
other leaves remain in current child records or reused segment subtrees.

Proof of coherence: after updating a chain it is exact for its processed
descendants. Only its light-parent chain sequence can be stale. Rebuilding
the parent from all current child records makes its local message exact;
upward induction replaces every affected ancestor. The completed root
and directory therefore describe precisely the full installed mask set.
Induct over serial edits. Intermediate directories can contain stale
ancestors and are not returned as answer handles; their records still
count. Propagating equal-valued updates matters because their minimizing
child choices and masks can differ.

After all g edits, retain zeta, exact root-chain record/value or blocked
flag, directory pointer, fixed model/source/base identity and actual ordered
group/corner targets. Every finite split and light choice is already
acquired. Blocked means no clipped integer extension; (10) transfers it
exactly to original integer-target emptiness. Empty groups use a charged
base handle. One may continue all edits even on blocked prefixes, which
the bound permits. No later optimization is promised in a finite handle.

All records are immutable and every leaf's child pointer binds the exact
child vector, products, splits and descendant links used then. A newer
directory cannot change it. New queries select the SAME D_base pointer,
without an H-sized reset/restore. Hence saved answers decode independently
for arbitrary nonmonotone targets/U. New NUMERICAL versions DO depend on
integer corner masks; only the base/universe/costs/source/anchor are fixed.

One edit visits O(lambda) chains by GQ4. In a visited chain, constant many
directory reads occur once, O(lambda); an operator is O(D^2); the copied
balanced segment path has O(lambda) products of O(D^3) work/TOTAL records;
head copy O(D) and directory set O(lambda). Summing gives
O(D^3 lambda^2) per edit and O(1+gD^3 lambda^2) per integer group,
plus actual validation/ID/target/encoding/handle costs. Directory reads
outside table loops do not add a third logarithm. Copy paths, discarded
tables/candidates, all split/forced choices and old versions are included.

## GQ7. No-search linear traceback and exact original replay

A finite integer handle starts its saved root product at (zeta,d0).
At an internal segment entry read its acquired split, then visit the two
child entries. At a variable leaf assign val(i); a heavy edge, if any,
has the same label by (11). At a row leaf, use its retained forced light
index and old-slack zeta. For EACH light child follow the EXACT saved
child-chain record and decode its whole product at that boundary and d0.
No directory lookup, argmin scan, future conditional solve or inferred
choice occurs. Every child entry is finite because it supported the
finite parent candidate. GQ4–GQ5's attainment induction yields the full
integer assignment, all masks, and exact saved difference objective.
Dummy d0 is never emitted as physical -R or zero.

Within one handle, each nonroot physical chain has one light parent; it
and the root chain are each visited once. Its segment tree has at most
2q-1 nodes; sum q=n. Sharing with OTHER
handles does not repeat a physical subtree here. Explicit traversal stacks,
dense assignment buffers and all copies take O(n)=O(H) work AND TOTAL new
records. No fast arbitrary-coordinate/cross-read API for a common full
minimizer is asserted.

Check ALL C_R boxes/equalities/root/zero slack differences. Restore EVERY
old coordinate by adding alpha, including every partial x and originally
nonzero equality slack/root. Check the full old fields/boxes/rows and
SP3 inverse, then project literal f. Replay every raw original balance,
bound, fixed/source/map field and this corner's ALL original targets;
recompute c0+sum_e c_e f_e and check equality to b+DP value, not merely
an inequality to U. Single ownership (6) proves that equality. Each pass
is O(H) on explicit indexed source, plus actual external source expansion,
copying/encoding/output. Every requested decode pays again. Raw rows are
replayed even though equivalent SP rows were used for optimization.

## GQ8. Rational local-cube equality and BOTH empty directions

For an in-box rational group let d count noninteger coordinates. Fix
each integer target as is; write other targets t_e=n_e+theta_e with
n_e=floor(t_e), 0<theta_e<1. The cube has exactly 2^d DISTINCT integer
corners w in {0,1}^d, giving group targets n_e+w_e on those coordinates.
Every corner is inside original integer bounds. Integer coordinates are
NOT doubled. Acquire EVERY corner through GQ6, from D_base, with its
whole g targets. Let W be feasible corners, q_w their ABSOLUTE original
conditional costs (b added once), and define

```
P(theta)={lambda>=0: sum_W lambda_w=1, sum_W lambda_w w=theta},
C(theta)=min_(lambda in P(theta)) sum_W lambda_w q_w.             (17)
```

For any feasible weights, their actual corner minimizers mix to an original
feasible flow at ALL targets and affine cost sum lambda_w q_w. Hence the
original fiber exists and q_G(t)<=C(theta). Conversely any original flow
at t belongs to the narrower ordinary polytope with selected integer
intervals [floor t_e,ceil t_e] and integer target singletons. Apply GQ3's
finite convex decomposition to THAT polytope. Its integer components have
joint targets at local corners and preserve every other original bound
and balance. Grouping weights by corner gives P(theta); replacing each
component cost by q_w cannot increase their average. Applying this to an
attained original conditional optimum proves C(theta)<=q_G(t). Thus

```
C(theta)=q_G(t), and P(theta) is nonempty iff the target fiber is. (18)
```

Both empty directions follow from the two constructions, even if the
feasible corner hull has deficient dimension. GQ2–GQ3 ensure every needed
corner minimizer is acquired in the SAME C_R. Convex mixing stays inside
C_R as well. Separate scalar interpolation or adding scalar penalties
does not establish (18); it uses joint barycentric equations and integrality
of the full integer-interval original flow polytope. No exponential original
flow decomposition is executed. For d=0, the single integer call suffices.

## GQ9. Explicit weight acquisition, rank and deficient hulls

Let K_f=|W|. If K_f=0 return TARGET EMPTY. Otherwise (17) is a compact
subset of a finite simplex. Among its cost minimizers choose one with the
fewest positive entries. Its columns a_w=(1,w) must be linearly independent:
if a dependence eta existed on its positive support, sum eta=0 forces
both signs. Small steps in either direction preserve nonnegativity and
barycenter. Nonzero q dot eta would reduce cost in one direction; if
zero, move until one weight vanishes without changing cost. Both contradict
minimality. Thus some optimum uses <=d+1 independent positive corners.
The same support-reduction argument, without cost, shows any nonempty P
has an independent feasible support. It includes singleton and arbitrary
lower-dimensional hulls; there is no full-dimensionality premise.

Enumerate ALL supports S subset W with 1<=s<=min(d+1,K_f), ordered by
corner IDs. The following finite exact method acquires, rather than assumes,
their candidate weights. Put beta=(1,theta), let D_t be the product of
denominators of theta, and h=D_t beta, an integer vector. Enumerate row
subsets J of size s in fixed order; compute each determinant of the 0/1
matrix A_(J,S) by its signed PERMUTATION SUM. If all vanish, columns are
dependent and S can be skipped. Otherwise use first nonzero delta. For
each column i compute n_i=det(A_(J,S) with column i replaced by h_J) by
the same rule, and set

```
lambda_i=n_i/(D_t delta).                                      (19)
```

The minor test detects independence in both directions. A dependent
column family has every square minor zero by multilinearity/alternation.
Conversely induct on s independent columns. A nonzero (s-1)-row minor
exists for the first s-1. Subtract their unique linear combination from
the last column so it vanishes on those rows. Independence leaves a
nonzero residual on some other row. Adding that row gives determinant
equal, up to sign, to the old nonzero minor times that residual. The
s=1 case is a nonzero entry. This is an existence proof for the test,
not an executed elimination routine or uncharged acquisition operation.

Cramer's identity follows by determinant multilinearity/alternation:
if B u=h_J, substitution in a replaced column leaves only u_i det B.
Dividing u by D_t gives the weights for beta. Thus (19) is the unique
candidate on independent S. Test EVERY d+1 equation A_S lambda=beta,
not just pivot rows, and nonnegativity. Evaluate each passing objective;
keep a deterministic minimum by objective then fixed support order. Drop
zero weights from the retained handle. If no candidate passes, support
reduction above proves P empty. Enumerating only supports of size d+1
would lose valid deficient-hull and singleton answers.

For d>=1 define the conservative finite bounds

```
T_d=sum_(s=1)^min(d+1,K_f) binom(K_f,s)
   <=(d+1) 2^(d(d+1)),
B_d=(2^(d+1)+d+1)(d+1)!(d+1)^2+(d+1)^2,
C(d)=O(T_d B_d).                                               (20)
```

One support has at most binom(d+1,s) rank determinants and s numerator
determinants. A permutation sum uses O(s! s) operations and records,
including permutation generation, products and partial sums. Full consistency,
sign checks, objective accumulation and candidate/weight copies cost
O((d+1)^2) more. This proves (20) for work AND TOTAL records, including
ALL failed supports, rejected matrices, permutations, divisions, comparisons
and discarded arithmetic buffers. Denominator clearing adds O(d) arithmetic
and actual target lengths, absorbed by the displayed bound for d>=1.
This deliberately large rule is analyzed in prose only; no rank search,
determinant program, small LP or optimizer is executed in this work.

Construct all corner vectors in O(2^d g) scalar work/TOTAL records plus
their actual encodings. ALL integer calls and unused/infeasible versions
are paid separately in (3). For d=0 return the one integer handle directly,
without this support enumeration; C(0)=0. Empty groups return a,b.

A finite rational handle immediately retains actual model/query/group/
target IDs, exact q_G(t), <=d+1 positive corner-version/root references,
their SOLVED rational weights and acquired split/light records. It does
not store only a promise to optimize weights later. Since sum lambda=1,
sum lambda q_w=b+sum lambda(DP_w); b and c0 each occur once. A later U
comparison is terminal scalar work at its actual input length and does
not alter base geometry or an existing handle's choices.

## GQ10. Actual numeric, bit, index and output bounds

All arithmetic uses canonical reduced rationals, with gcd/reduction paid
after each primitive. Integer input parsing, exact floors (including
negative rationals), denominator clearing, signs and domain comparisons
pay their actual binary lengths. Computing R,D and all allocation products
uses full binary r_max,k, not an assumed machine-word width. Enumerating
D^2/D^3 state cells remains numeric, not logarithmic. Forced row q is a
unit-signed sum of two bounded integers and has O(log(2+R)) bits before
domain checking/index construction.

Retain the ACTUAL SP6/RF10 generated-model and acquisition bit composition.
For h=2+H and ell=1+L_fixed+ceil(log2 h), SP gives H_F=O(H),
L_F=O(h^2 ell). FB5's N_FB=O(H_F log(2+H_F)),
B_FB=O(H_F^2(L_F+log(2+H_F)+1)),
Q_FB=O((N_FB+H_F+1)^2 B_FB) cover its full history/primal, not just a
semantic final vertex. FCERT4 adds
O(H_F^2(L_F+Q_FB+log(2+H_F)+1)) per-number allowance. Activity/identity
checks are bounded products and H_F-term sums. Whole-face restriction
selects existing endpoints, not price divisions. Fresh integer-SA's
unit-coefficient linear circuit and integer filling have polynomial
encodings by SA6. RF10's loose Q_pre=O(h^26 ell) dominates these actual
compiler/FB/FCERT/SA, alpha and b stages. External source/evaluation work
and any actually larger explicit input encodings remain additional; no
compressed circuit receives a bound in a smaller unevaluated description.
Translation uses actual alpha/endpoints; all old nonzero fields stay owned.
Integrality existence alone is not a substitute for these acquisition bits.

For the NEW engine, let L_c be the TOTAL encoding of original rational
costs and Delta_c the product of their denominators, used as a proof
device only. By the Owned invariant EVERY finite operator/product/message
entry or discarded candidate is a sum of terms c_e*y_e for DISTINCT
owned original IDs, |y_e|<=R integral. Its denominator divides Delta_c,
and its magnitude is <=mR max_e |c_e|. Thus reduced numerators/denominators
and one-operation unreduced addition/comparison temporaries have

```
Q_DP=O(1+L_c+log(2+m)+log(2+R)) bits.                            (21)
```

This holds in OLD, incomplete and discarded versions: stale mask messages
can differ numerically but their physical Owned regions remain disjoint.
Masks select existing finite unaries, never feed new finite coefficients
back into base tables. No artificial denominator multiplication over
padded states or query versions occurs. R=0 makes all difference costs
zero and still obeys (21). Negative costs/ties do not change it. Absolute
corner values add b once with its actual Q_pre encoding; alternatively
their semantic integral original bound gives polynomial source lengths,
but that does not replace the transient proof (21).

For weights, let L_t be total actual query-target encoding. log D_t=O(L_t)
and |h_i|<=D_t. Rank determinants have at most s! terms of 0/1 products;
numerator determinants have one h column, so each term has magnitude<=D_t.
All permutation products/partial sums, including rejected supports, have
O(L_t+s log(2+s)) bits. delta and D_t delta satisfy that bound; weights
from (19) and their gcd reductions do too. Within each support all weights
share denominator D_t delta; exact equation/objective sums after reduction
have denominator dividing its product with the fixed source/DP cost
denominator. Accumulating <=d+1 terms adds only logarithmic magnitude
bits, not a new exponential denominator at each step. Comparing DIFFERENT
supports cross-multiplies two such bounded numbers once; it does not feed
one candidate into another. Include actual b/c0 encodings and L_U in a
cutoff comparison. A safe common wrapper bound is

```
Q_wrap=O(Q_pre+Q_DP+L_fixed+L_t+L_U
          +(d+1)log(2+d)+log(2+H)).                             (22)
```

For full rational output decode the <=d+1 retained corners by GQ7, EACH
checking C_R, restoring ALL alpha fields, inverting SP and replaying its
raw original rows/bounds/group corner/cost. Mix their y (or restored f)
with the solved weights. Their shared D_t delta and bounded integer y
give polynomial per-coordinate lengths in (22), actual alpha and log R.
Weights sum to one, so restoring alpha commutes with mixing and every
old root/slack/source field is restored. The mixed original vector obeys
all actual bounds/balances and targets. Replay the FULL source and raw
objective AGAIN on it, checking exact equality to q_G(t)=sum lambda q_w,
not just <=U. Original H-term row/objective evaluation uses bounded
source coefficients and coordinates: a product of their primitive
denominators and a sum of H bounded numerators give polynomial lengths.
Copies, decoded/discarded vectors, mixture products/partial sums and
serialized bytes all count. Streamed accumulation can reduce live space
but cannot erase TOTAL records. This proves O((d+1)H) scalar work/records
plus actual source/output and encoding work, not free dense random reads.

Let W_total be actual cumulative work/record count in GQ11 including
separate paid work, and Q a conservative maximum of the APPLICABLE actual
setup/query/output operand bounds above, enlarged polynomially for raw
H-term replay. State/forced indices need O(log(2+D)) bits; old/source IDs
retain their actual input lengths. Growing pointers/query/history counters
need O(log(2+W_total)) bits, not constant-size byte words. Blocked/NO CHOICE
are logical fields, never arithmetic infinities. Schoolbook integer and
Euclidean gcd arithmetic has the safe loose O(Q^3) bit charge per rational
primitive/comparison, plus applicable integer/index/input lengths. Hence
bit work is polynomial in W_total, all actual encodings and log W_total;
numeric/history storage is bounded by
O(W_total[Q+log(2+D)+log(2+W_total)]) bits plus actual source/ID/input/output
encodings. This includes discarded arithmetic, all old versions and
serialization/history buffers. It asserts polynomial closure only, not
near-linear bit time, practical memory or numerical stability. Long invalid
inputs pay their actual parsing/validation lengths even on early exits.

## GQ11. Whole theorem and arbitrary finite history

The fixed session owns source, physical certificate, compiler, anchor,
alpha, b, eligible universe, r_max,k, C_R and D_base. Only targets and
cutoffs vary. Changing original rows, costs, balances, bounds, source map,
certificate, universe or parameters requires paid reacquisition. A hash
identifies owned bytes; hashing unowned bytes pays the full read. Masked
tables are charged target-dependent versions, not immutable target-free
geometry.

Let P be full GQ1 acquisition O(H lambda) work/TOTAL records, with all
actual source/evaluation/index/copy/encoding costs. For query j let h_j
be RAW list length, g_j distinct valid group size and d_j noninteger count.
For a finite history and any number of dense output requests o, the ledger
is

```
P + O(H D^3)
 + sum_j { O(h_j log(2+h_j))
           + 2^d_j [O(1+g_j D^3 lambda^2)+O(g_j)] + C(d_j) }
 + sum_o O((d_o+1)H) + V_actual.                               (23)
```

V_actual includes actual ID/target/U/index/source validation, external
evaluation, canonicalization, copying, replay, byte input/output and all
associated records not already included in those scalar orders. Invalid,
unsupported or empty early branches pay their ACTUAL validation/input
and any completed partial construction, not fictional calls that did not
run. Display (23) upper-bounds completed valid numerical queries; actual
shorter exits are charged by their executed work. Sum all requested
decodes separately even for one saved answer repeatedly requested.

Proof of whole composition: GQ1 produces the actual integral center and
old bijection. GQ2 transfers EVERY real group fiber's conditional optimum
and both empty directions to ONE C_R. GQ3 transfers integer corner minima
to integral points there. GQ4–GQ6 acquire their exact values and actual
coherent choice records at the stated costs from the same base. GQ8
proves joint corner equality for continuous rational targets; GQ9 obtains
an actual optimal independent support and weights, including deficient
hulls. GQ7/GQ10 follow those choices, restore the full source and prove
exact optimal cost/output. Their costs add to (23). For arbitrary finite
nonmonotone histories, immutability prevents old choices from changing;
each new edit/support/decode allocates only its proved charged records.
Thus induction over history length proves BOTH work and TOTAL allocation
claims without reclamation or amortizing away discarded records. GQ10
separately proves bits for all those operations.

In particular (23) includes old/intermediate/incomplete directories and
tables, all copied paths, head vectors, link/split/ID/group fields,
unused/infeasible integer corners, failed supports, discarded comparisons,
arithmetic temporaries, traversal stacks, all decoded/mixture buffers and
emitted histories. Retained-space-only accounting would not prove it.
No open clipping/engine/corner interface remains in this candidate theorem.
Every component and this composition still require two fresh reviews.

## GQ12. Boundaries, comparison and exact authority

For m=0 check all isolated balances and constant/source rows. If feasible
the empty vector has value c0; no tree, state setup or fictitious root is
needed. There are no valid arc IDs. Still read parameters/query/U and all
raw fields. For r_max=0 only empty groups are valid. For k=0 eligible arcs
are declared fixed; consistent targets return the paid a,b and anchor
handle, other valid targets give TARGET EMPTY, without state construction.
D=1 also obeys the general formulas. Fixed selected arcs with k>0 need
no special math. Empty groups have d=g=0 and b; anchor dense output still
costs O(H) plus actual replay/output. All-flat optima, singleton domains,
zero-cost cycles, negative/signed literal costs and c0/U, zero displacement,
mixed signs, structural zero slacks and deterministic ties are covered.
Literal all-zero costs admit simpler fresh-SA feasibility with value c0;
detecting hidden objective constancy from nonzero costs is not free.

The fair comparator retains complete source admission and SP compiler ONCE
too. For each group fix ALL target singleton boxes in that uncut compiled
model and run fresh exact FB: O(H log(2+H)) work/TOTAL records, already
supporting rational targets and a full primal. It does not need this new
integral anchor or state setup. Rational FB target encodings and raw replay
are paid at their actual lengths, just as here. Constant-cost feasibility
has fresh SA O(H). Do not repeatedly charge source discovery/compilation
to FB while treating it as free for this method. Compare compact output
with compact output, and dense with dense; fresh FB already includes its
primal while this method pays requested corner decodes/mixture explicitly.

CB0/CB4 compute actual joint economic costs for node/common-row groups,
with favorable path-core contracts; BC's one-hub/boundary-product promises
give other local groups. Original leaves at arbitrary positions need not
satisfy those shapes. JA5 already forces a chosen union and solves it,
and T5 already identifies its fixed-input-slice economic consumer. This
packet queries a GIVEN group of ARCS and does not solve selecting a best
label group. RF/BW/IR exact scalar responses and cached full points can
be stronger in their own scopes. Any scalar conditional value is a lower
bound on a joint cost, since the joint fiber is a subset; a scalar failure
can reject the group, but scalar passes are not a joint witness. A cached
full point meeting all targets gives a sufficient upper value after paid
replay. No independent-penalty sum is justified. Unit-width scalar RF
and scalar bounded-width BW are not uniformly beaten by this engine;
BW's scalar clipping theorem alone does not imply joint preservation.

For fixed small r_max,k, D and C(d) are fixed constants. (23) gives
O(log^2(2+H)) compact group-query H-order after setup, compared with the
fresh-FB O(H log(2+H)) uniform guarantee. Sufficiently many compact queries
can amortize extra anchor/state setup in these FORMULAS. Numeric D may
instead be enormous; few queries, larger groups/widths or dense outputs
can make this method worse. No alternative-algorithm lower bound,
automatic selector, useful native frequency/crossover, observed runtime,
uniform advantage, search-time gain or publication priority follows.

Direct retained primary attribution: Almoghrabi–Skutella–Warode,
introduction fulltext 1–65, states classical single-commodity integrality/
convex decomposition. Its following displayed formula is MISSING from OCR;
no formula is quoted or relied on. Its multiflow theorem is not our group
clipping. Wainwright–Jaakkola–Willsky fulltext 385–413 discusses classical
exact tree max-marginals/min-sum and offsets. De Givry–Schiex–Verfaillie
39–90 discusses separator-conditioned independence and cached optima;
its bounded nonnegative hard-limit convention is not imported as big-M
for signed costs. Végh 179–209 gives classical residual negative-cycle
optimality with different antiparallel/capacity conventions; our original-ID
argument is explicit. Heavy paths, balanced products, path copying and
finite-state DP are classical. A matching dynamic-tree theorem could
subsume the algorithmic core; bounded local reading cannot settle priority.

Mandatory direct comparison preserves earlier authority limits:
`paper-adaptive-obbt/sections/constraints.tex` 26–75 distinguishes frozen
LPs from rebuilt rows; `certificates.tex` 127–160 distinguishes primal
current-round ceilings from installable variable bounds and charges finding/
checking points; `cutoff.tex` 112–139 mixes KNOWN points in one relaxation,
without (18)'s reverse inequality or corner acquisition; `effort.tex` 1–43
charges admission/construction/checking/bookkeeping and rejects solver-time
inference from LP counts. October 3 `theory/remaining-benefit.md` 68–138
requires separate protected-box hypotheses for all-future ceilings;
September 22 `iterated-obbt/theory.md` 31–90 distinguishes Jacobi/frozen
supports from sequential rebuilding and iterated limits. None supplies
this sparse group-query acquisition or permits stronger authority here.

A native T5 application additionally requires the ACTUAL complete product/
input-to-arc, row, cost and source map with <=r_max touched ARCS per action.
None is established; one label can touch many arcs. The application
contract here is exact cost/attainer and cutoff feasibility on
the same admitted LP. No nonlinear/integer incumbent, integer-rounding
rule, raw potential/dual/LVB/Farkas certificate, safe unselected bound,
Cartesian feasible region, protected rebuilt box, all-future benefit or
dynamic changed-model reuse is supplied.

The matrix and helper review register is exhaustive in VERIFICATION.md.
Text/metadata identity checks are not mathematical verification. All new
GQ0–GQ12 statements, including the whole theorem, remain **0/2**.
