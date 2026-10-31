Changes requested: **two P2 findings remain at detached replay boundaries**, EC-R3-01 in the energy owner handoff and EC-R3-02 in both chain verifiers. **EC-R1-01 and EC-R2-01 are resolved at the static source level in `energy_oracles.api.verify`.** The two new findings are pre-existing gaps exposed by this round's wider detached-field review; they do not invalidate either API repair.

This is a fresh independent R3 task following `AGENTS.md` and `COORDINATION.md`. I inspected the prior R1/R2 reviews, both repair deltas, preserved preimages, current implementation/handoff/tests and pinned dependencies. I did not repeat unchanged chain mathematics. Repository HEAD is `6b3f53d3b11cd1233c3001ea8c206df2af90a301`; both feature packages are untracked. The adjacent JSON records exact SHA-256 and byte lengths for 47 inputs. All 47 were stable at final verification; all 35 author-delta identity checks and all 23 current implementation/dependency ledger entries matched.

The API is **`fcd9a74bcd67a8a248e6759f5ad5e10a1a623caa813fcfeb26e91981b8fc8e66`**, 6,277 bytes, matching the supplied author hash. Pure tests are `14ef6dde7cc476118dc778c0f635f379b428e16b91fc754985b0d7a76a31fbc9`, 17,721 bytes. Energy kernels, model, guard, handoff, Source handoff tests, all six chain files and the Source dependency match their R2 identities. R2 preimage API/test/ledger bytes and prior review/repair artifacts match the recorded identities.

**Both prior fixes are retained.** At `features/energy_oracles/api.py:48–101`, one Work precedes certificate inspection. Exact tuple and model-dimension checks reject wrong point lengths before traversal; at most 64 coordinates remain, each charged. Validation, direct `_solve` and final comparison share that Work. Static AST inspection finds one Work call, one private `_solve` call and no public `solve` call in verify.

All nine energy Certificate fields now have bounded exact-type contracts before comparison. Digest/method/scope/authority are exact strings, with length checks before string traversal and supported literals before dispatch. Counts/rank and point entries are bounded exact integers. The bound is an exact Fraction whose numerator and denominator must be exact integers, with positive denominator and at most 8,192 bits each, before the arithmetic guard touches them. The final equality is surrounded by allowance checks. I found no remaining detached-field custom equality or unbounded traversal in this pure verifier, assuming stable trusted code and no concurrent mutation.

The five added regression functions declare 39 tiny cases, as claimed. All earlier test function ASTs are unchanged; the old test prefix is preserved except for the budget fixture's replacement of its descriptive digest with 64 zero hexadecimal characters. The nine R1 cases remain present. These are static observations; no test was collected or executed.

**EC-R3-01 (P2): the energy owner replay bypasses detached-field validation.** Location: `features/energy_oracles/handoff.py:114–125`, especially lines 119, 121 and 123.

`recheck_for_owner` checks only the exact Prepared class and its exact Certificate class. It then compares `source.signature != prepared.source_signature` and `model != prepared.model`, passes unchecked `prepared.certificate.method` to `_solve`, and finally compares the whole fresh Prepared with the supplied one. None of those paths uses the repaired API's field validation. The final comparison can reach unchecked certificate metadata, portable-result data and `native_activation`; no trailing Work check follows it.

A source-derived illustration, **not executed**, requires only a valid Source and its valid Prepared:

```python
class EqualityTrap:
    def __eq__(self, other):
        raise RuntimeError("unchecked detached equality")

forged = replace(prepared, source_signature=EqualityTrap())
recheck_for_owner(source, forged)
```

The fresh built-in string comparison at line 119 can dispatch to the trap's reflected equality. A RuntimeError escapes the ValueError handler; a callback that never returns escapes the cooperative allowance. The existing Work does not make arbitrary equality bounded. The handoff explicitly describes Prepared as portable data rather than a capability, so treating its fields as trusted is not its declared contract.

Validate every compared detached field and nested value before equality or dispatch, with exact types and bounded shapes/values inside the same Work. Reuse Certificate validation without starting another allowance. Preserve full source/model/result tamper rejection and check the allowance after final comparison. Tiny trap cases should cover source_signature, model, certificate.method/metadata, portable_result and native_activation, including nested compared values; retain the existing valid roundtrip and coherent result-tampering tests. Root owns execution.

**EC-R3-02 (P2): both chain replay paths compare unchecked detached proof fields.** Locations: `features/chain_certificates/products.py:330–355` and `steady_chain.py:166–195`.

After checking only the outer proof class, both replay paths compare a freshly captured source with unchecked `proof.source`, then compare freshly derived data with unchecked `proof.data`. For either legitimate proof, `replace(proof, source=EqualityTrap())` reaches reflected equality at `products.py:334` or `steady_chain.py:170`. This illustration was not executed. RuntimeError is outside both wrappers' exception tuples; a nonreturning callback has no cooperative checks.

Other unchecked comparison sites include product endpoints, authority and original_point, and steady-chain authority. Checking only nested Captured/Data/ChainData classes would still leave their fields unchecked. Exact Fraction floor/point checks also leave malformed internal component types exposed to equality or the bit-length calls in `_scope.Work.check`. Ordinary point tuple lengths and omitted-row indices already have bounded shape checks; those do not validate the rest of the payload.

Validate all compared proof fields, nested captured/theorem data and exact rational components under the existing Work. Bound dimensions/depth before traversal and admit only supported exact primitives and authority literals. Preserve canonical source/data binding, independent floors and original-attainment checks. Both entry points need tiny outer/nested equality traps, malformed Fraction components and wrong-shape controls. Existing coherent-corruption tests use ordinary well-typed data and do not cover this gap. This finding concerns replay validation, not the unchanged chain proofs.

Neither finding demonstrates acceptance of a false mathematical bound or unsafe native publication. Both show that detached caller data can perform unbounded equality work or raise unrelated exceptions despite the advertised bounded replay contract.

The separate Source guard repair remains accepted in R2. Current Source is `3a90f9cf3ef0d2490a331926bf6b9302e2c97376599eabe9f1cf05cd9f136e44`, matching the author ledger and prior review. The supplied brief and R2 record 67 tests plus 8 subtests passed, excluding energy/bridge tests. I did not rerun or reinspect that receipt. The pre-repair 248-pass batch does not qualify either energy repair. Postrepair energy tests and energy's Source handoff tests remain unrun.

Actual checks were scoped text reads, git HEAD/status, and isolated standard-library SHA-256/JSON/AST processing. All 15 scoped Python files parse; all 11 scoped production files have zero assertions. Thirteen pinned dependency Python files were also parsed as text. Initial filename discovery and some combined reads were too broad for output limits; smaller scoped reads followed. One preliminary ledger-reader schema assumption raised TypeError and was corrected. The JSON records commands and results.

No project/native import, project-code evaluation, reproduction, test collection/execution, build, solver, benchmark or CI inspection ran. Only these two R3 review files were written. Historical evidence, defaults and prior reviews remain preserved. Native qualification, SCIP/Discopt parity, performance, hard wall/memory limits and future publication remain outside this review; root retains targeted execution and release ownership.

