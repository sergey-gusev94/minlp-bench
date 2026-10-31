# Independent whole-feature review: native SCIP finite fibers

Reviewer: required GPT gpt-6.1-sol review. Status: approved for the frozen source commit below; no blocking findings remain. This is an independent whole-feature mathematical and code review, not approval for a server run or merge.

I read PROTOCOL.md, the full production implementation, the tests, all baseline-to-feature integration changes, the campaign report, and the saved numerical witness evidence. I made no production or test edits.

The exact proof is coherent: parsing preserves unsupported domains before cancellation; interval pruning encloses every feasible value; generic search covers every retained integer assignment and accepts only uniquely determined rational lifts; isolated alias/binary decoders preserve exact images and reverse lifts; the objective carrier chooses the correct finite endpoint; product-image search checks endpoints and the two neighbors of the convex vertex; quadratic integer fibers check endpoints and floor/ceiling of the clipped vertex. Incomplete, unsupported or exhausted searches refuse without publishing their partial answer. The live ownership checks establish a restriction of the captured source, positive objective scaling up to constants, and feasibility of the attaining lift before a strong dual integer fixing. Continuous rational coordinates are not fixed.

The new numerical check uses a complete rounded point, checks original and current native feasibility, and frees the temporary SCIP solution on set/check errors. It retains exact representability for integer coordinates only. A second live check and cancellation check precede all fixings. The final source also rechecks strong-dual permission after native callbacks and before any fixing.

Historical producer identity was independently checked with git show: commit 7b85e870a714c2a0243f7cb63b8a83368339598a production source and saved exact-7b85.cpp both have SHA256 f0ba688daa24c31163192c00fa3569186bbb138da31c922e89804827892138e0. The saved exact-old-regression.log reports the nonfinite original-source regression failing because the old feature makes one fixing, while the finite control passes. Initial native evidence reports ORIGINAL_POINT_CHECK feasible=0 with full solve primal 0: this demonstrates a numerical witness publication gap, not a wrong optimum or status.

I raised missing post-callback strong-dual permission revalidation; the implementer accepted that narrow change. I also considered pricing/Benders activation, then independently checked that their public activation APIs reject presolving stage and withdrew that hypothetical concern as a blocker.

Final binding, independently read from the clean worktree:

- Commit: `304aa95078c74478b04279c2d29e9e536c7f2ee8`.
- Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
- Production SHA256 (`src/scip/presol_finitefibers.cpp`): `600b5d39cea1d356a57be9fdf3f22d0e08f59fedaa178c5d9926197a3451785f`.
- Test SHA256 (`tests/src/presol/finitefibers.c`): `3137919508ed661bb8c963bcd95bba90161adbdcc796c3a1f9dce09a9407ad81`.

I independently reran the complete Criterion executable with OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, MKL_NUM_THREADS=1 and BLIS_NUM_THREADS=1. Result: 28 tested, 28 passing, zero failing or crashing. This includes the 100 deterministic constrained integer polynomial instances compared with full enumeration, rational continuous lift coverage, numerical overflow refusal and finite numerical control. My own run log is `review-gpt-6.1-sol-tests.log`, SHA256 `8cfb7cae89507d63aac5f1e7553b1058e6d4e996cd282ffa86a4ef55f7293aff`.

At this independent run the unit executable SHA256 was `47a62ff9baff842bf2f5e8618406bf54ed3546779cd90e8676f2a96c0790b8df` and linked libscip.so SHA256 was `3dc22def034435b98a8b6fb1714f09350013c367c0bbfbf583d6280a9545bfeb`. The implementer states this build contains the frozen production bytes but has the precommit dirty version marker; a clean-marker rebuild is being produced separately. This review binds the exact final source and test hashes above and does not misidentify that precommit marker as clean commit build evidence.

No remaining mathematical or code blocker was found. The feature remains default off, honors strong-dual permission, refuses unsupported ownership and incomplete work, fixes only exactly representable original integer coordinates, and checks the rounded full native witness before publication. Numerical SCIP feasibility is tolerance-based; it supplements the exact rational proof and does not replace it. The historical witness gap is fixed without asserting that the historical fixture had a wrong optimum.


## Clean final build addendum

I independently read and verified every file hash in `clean-build-receipt.json`, verified the worktree remains clean at `304aa95078c74478b04279c2d29e9e536c7f2ee8`, and invoked the final solver to confirm `[GitHash: 304aa95078]`. Final solver executable SHA256 is `b1a1a54528900c2b5972307103f28c1cb67ed2d372efbfe8702212e136589055`; final libscip.so is `99070c02b4f681bfa0cfdafcdade4a103ef5b7762be38deed6656250c97dbff0`; final unit executable remains `47a62ff9baff842bf2f5e8618406bf54ed3546779cd90e8676f2a96c0790b8df`. This clean build supersedes the dirty-marker build qualification above.

I independently reran both original-witness numerical regressions against the final linked library: 2 tested, 2 passing, zero failures or crashes. Own log: `review-gpt-6.1-sol-clean-tests.log`, SHA256 `e19f15c911623e4550032edba38b6711e828ba01e03ed15f4114462093c2c8a1`. The earlier independent complete 28-case pass binds the same final production and test sources. Approval remains unchanged.
