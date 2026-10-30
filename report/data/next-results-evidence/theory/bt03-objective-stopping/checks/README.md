# Exact mathematical checks for BT03

Run `python3 check_af1.py` in this directory. The checker uses only the Python
standard library and `fractions.Fraction`. `results.json` preserves its output;
`receipt.json` records the executed command and source/output SHA256 identities.
It imports no solver modules and performs no solver build or solve.

The checker independently enumerates vertices of the small explicit rational
LP fixtures and checks exact nonnegative dual combinations for the coupled
fixture's current and frozen objective floors. This is targeted mathematical
evidence, not a generic LP implementation or native source-admission checker.

Distinct checks cover:

- The AF1 coupled fixture, exact support endpoints, actual rebuilt objective
  values and the stronger direct-fiber ceiling versus an exact graph repair.
- A stale lift that passes the frozen LP but fails a rebuilt LP; a current
  outer lift that fails the inner diagnostic LP until it is refibered.
- Cutoff failure returning UNKNOWN while a true original feasible point exists.
- Signed square fibers, optional square nonnegativity, and zero-width factors.
- Mixed-sign repeated monomials: combining after freezing changes the LP.
- 9,072 exact nested-fiber configurations for the AF2 inequality, with both
  objective signs, squares, optional square clipping and degenerate intervals.
- Initially empty diagnostic information made nonempty by a validated point,
  with inexact support endpoints strictly between the true support and B0.
- A zero objective-loss certificate whose diagnostic box deletes another
  original optimum if installed as search bounds. Installation is forbidden.
- A second exact round whose total gain exceeds the first-round certificate,
  preventing reuse of the one-round statement as an all-future ceiling.
- The cheap frozen-point/floor extension: the old lift need not survive the
  outer rebuild if the new complete diagnostic witness passes; the valid
  inherited floor can make the resulting certificate much weaker.
- A concrete extra product row that an independently refibered point violates,
  demonstrating why the automatic source grammar must refuse product coupling.

Finite grid checks do not prove AF1 or AF2 for all data. The accompanying theory
supplies those proofs. These checks do not validate a production implementation,
native activation, probe savings, solver correctness, runtime or future-round
stopping authority.
