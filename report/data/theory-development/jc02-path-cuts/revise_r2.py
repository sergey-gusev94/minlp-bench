from pathlib import Path
p=Path(__file__).resolve().parent
f=p/'report-theory.tex';s=f.read_text().replace('ordinary shared Shor PSD and box RLT','full shared Shor PSD and all-pair box RLT')
old='sequentially and reuse storage.'
new=r'''sequentially and reuse storage. A cheaper equivalent organization, adopted
here, shares these reflection passes: for each role-color assignment store
two middle-literal records and both literals of each allowed endpoint,
then scan four middle-literal pairs. The earlier literal-pair proof justifies
every branch, and distinct physical colors exclude repeated indices. Every
selected combination corresponds to one of the consistent reflection maps,
so this organization prices exactly their union without rebuilding all
$16$ transformed queries.'''
assert s.count(old)==1;s=s.replace(old,new)
start=s.index('If claiming validity on the entire unbounded')
end=s.index(' Combine duplicate columns',start)
s=s[:start]+r'''The graph reserve also gives a simple sufficient certificate for the entire
unbounded square-epigraph hull. After every substitution and aggregation,
verify that the \emph{final exported row} has nonnegative action in each
physical square-slack direction. For a direct square carrier this means its
final physical square coefficient is nonnegative. The row is already valid
at every graph atom by (JC02.9); adding square slack changes its left side
by a sum of these nonnegative coefficients times nonnegative slacks.
Linearity then proves validity on their convex hull plus the diagonal cone.
This proof permits downward rounding of a positive square coefficient if
its final recession action stays nonnegative. It does not try to bound the
signed coefficient error on unbounded slack. A transformed column map may
mix directions, so arbitrary LP-column signs alone are not enough: verify
the actual physical recession action. If that action is negative or
uncertified, establish a finite relevant epigraph bound with a directed
reserve or refuse the stronger epigraph claim. Product slack has no such
permission. If no finite valid graph/source range or exact coefficient
conversion is available, refuse.'''+s[end:]
old='carriers and currently supply no justified lower-cost native increment.'
new=old+r'''
A separate supported alternative is fixed-embedding \emph{uniform-scale}
selection under the unreflected coordinate norm $N(U)=1+8U+10U^2$.
On a capped interval, the derivative of
$(1+2DU+AU^2)/N(U)$ has numerator twice
\[
 (4A-10D)U^2+(A-10)U+(D-4).
\]
Thus endpoints and feasible roots of this quadratic give complete normalized
scalar candidates; constant/linear degeneracies use the corresponding
lower-degree equation, and an identically zero derivative makes all scales
tie. This alternative is deferred, rather than called open: generally
irrational roots need root handling and rational recovery or certified
approximation, add no negative-row discovery beyond exact raw scalar pricing,
and optimize a unit-coordinate norm that does not account for source
normalization or directed export loss. No measured benefit justifies that
ranking infrastructure before native qualification. This disposition does not
assert that normalized ranking cannot help later.'''
assert s.count(old)==1;s=s.replace(old,new);f.write_text(s)
f=p/'development.md';s=f.read_text().replace('To claim the whole unbounded epigraph extension, downward square errors additionally need finite epigraph bounds or directed nonnegative error; graph bounds cannot bound arbitrary slack.','To claim the whole unbounded epigraph extension, use the simpler graph-plus-slack proof: the graph reserve proves atom validity, and nonnegative final physical-square recession coefficients preserve it for arbitrary upward slack, even with downward coefficient rounding. Verify the physical recession action after transformed-column conversion; graph bounds alone cannot bound signed error on arbitrary slack.');s += '\nThe final export contract supersedes the conservative direct-error refusal phrasing in the contributor fixed derivation; see revision-history.md. Fixed capped scalar L1-normalized selection has quadratic critical points and is explicitly deferred for its extra radical/recovery and coordinate-ranking costs, separately from the open general normalized oracle. Colored global pricing shares endpoint/middle literal records instead of rebuilding16 reflected queries.\n';f.write_text(s)
f=p/'improvements.csv';s=f.read_text().replace('"Blind complementing repeated canonical roles",disproved,','"Blind complementing repeated canonical roles",deferred,').replace('"Generated bridges as fresh radical carriers",disproved,','"Generated bridges as fresh radical carriers",deferred,');s += '"Graph reserve plus physical recession-sign export",adopted,"Atom reserve and nonnegative FINAL square-slack action prove whole epigraph validity even after downward coefficient rounding; simpler than rejecting every downward error."\n"Shared literal records in colored reflection search",adopted,"Same union as16 consistent maps; reuse2 middle records and both endpoint literals to reduce constant work."\n"Capped fixed unreflected L1 uniform-scale ranking",deferred,"Derivative is explicit quadratic; generally algebraic candidates require recovery and optimize a coordinate norm rather than source/export efficacy; no extra sign discovery beyond raw scalar pricing."\n';f.write_text(s)
