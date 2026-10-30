# Every nonzero-return or killed name

The full JSON retains both raw counterparts and every available output tail. No RSS, OOM or feature attribution is inferred.

| Name | Arm | wall | rc | killed | status | incumbent | bound | nodes |
|---|---|---:|---:|---|---|---:|---:|---:|
| acopf_case13659pegase_qcqp | base | 120.063325716 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full/work/acopf_case13659pegase_qcqp.base/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/acopf_case13659pegase_qcqp.nl>
============

original problem has 199281 variables (0 bin, 0 int, 199281 cont) and 191097 constraints

  [linear] <lc84932>:  +0.43633075<x56308>[C] (+0.81) -0.444263972<x100347>[C] (+0) -24.7870322<x100348>[C] (+0) -<x100350>[C] (+0) == 0;
;
violation: right hand side is violated by 0.35342790732775
all 1 solutions given by solution candidate storage are infeasible

presolving:
(round 1, fast)       107644 del vars, 107643 del conss, 0 add conss, 199925 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 2, fast)       115521 del vars, 107925 del conss, 0 add conss, 212787 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 3, fast)       115526 del vars, 107930 del conss, 0 add conss, 215733 chg bounds, 67 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
   (8.7s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| acopf_case13659pegase_qcqp | cand | 120.080851181 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/41010769189-scip-full/work/acopf_case13659pegase_qcqp.cand/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/acopf_case13659pegase_qcqp.nl>
============

original problem has 199281 variables (0 bin, 0 int, 199281 cont) and 191097 constraints

  [linear] <lc84932>:  +0.43633075<x56308>[C] (+0.81) -0.444263972<x100347>[C] (+0) -24.7870322<x100348>[C] (+0) -<x100350>[C] (+0) == 0;
;
violation: right hand side is violated by 0.35342790732775
all 1 solutions given by solution candidate storage are infeasible

presolving:
(round 1, fast)       107644 del vars, 107643 del conss, 0 add conss, 199925 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 2, fast)       115521 del vars, 107925 del conss, 0 add conss, 212787 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 3, fast)       115526 del vars, 107930 del conss, 0 add conss, 215733 chg bounds, 67 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
   (9.9s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| acopf_caseactivsg25k_qcqp | base | 118.159456667 | 0 | False | time_limit | None | None | 0.0 |
| acopf_caseactivsg25k_qcqp | cand | 120.161525140 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/41010769189-scip-full/work/acopf_caseactivsg25k_qcqp.cand/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/acopf_caseactivsg25k_qcqp.nl>
============

original problem has 328044 variables (0 bin, 0 int, 328044 cont) and 365035 constraints

  [linear] <lc162235>:  -<x19373>[C] (+0) +0.04463979<x189239>[C] (+0.81) -0.04463979<x189248>[C] (+0) -1.34121967<x189249>[C] (+0) == 0;
;
violation: right hand side is violated by 0.0361582299280353
all 1 solutions given by solution candidate storage are infeasible

presolving:
(round 1, fast)       99327 del vars, 99701 del conss, 0 add conss, 242329 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 2, fast)       99883 del vars, 99926 del conss, 0 add conss, 269060 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 3, fast)       99883 del vars, 99996 del conss, 0 add conss, 280482 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 4, fast)       99883 del vars, 100004 del conss, 0 add conss, 283925 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
   (23.3s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| arki0018 | base | 120.014669949 | -9 | True | None | None | None | None |

```text
+1.27986589<x9678>[C] (+8.64644914e-05) +1.27986589<x9680>[C] (+8.64644914e-05) +1.27986589<x9681>[C] (+8.64865093e-05) +1.27986589<x9682>[C] (+8.64644914e-05) +1.27986589<x9683>[C] (+8.64865093e-05) +1.27986589<x9685>[C] (+8.64865093e-05) +2.55973178<x9686>[C] (+8.64644914e-05) +1.27986589<x9687>[C] (+8.64865093e-05) +2.55973178<x9688>[C] (+8.64644914e-05) +1.27986589<x9689>[C] (+8.64865093e-05) +1.27986589<x9690>[C] (+8.64644914e-05) +1.27986589<x9691>[C] (+8.64644914e-05) +2.55973178<x9692>[C] (+8.64865093e-05) +1.27986589<x9693>[C] (+8.64644914e-05) +1.27986589<x9694>[C] (+8.64865093e-05) +1.27986589<x9695>[C] (+8.64644914e-05) +1.27986589<x9696>[C] (+8.64865093e-05) +1.27986589<x9697>[C] (+8.64644914e-05) +3.83959767<x9698>[C] (+8.64865093e-05) +1.27986589<x9699>[C] (+8.64644914e-05) +2.55973178<x9700>[C] (+8.64865093e-05) +1.27986589<x9703>[C] (+8.64644914e-05) +2.55973178<x9704>[C] (+8.64865093e-05) +1.27986589<x9705>[C] (+8.64644914e-05) +1.27986589<x9706>[C] (+8.64644914e-05) +1.27986589<x9707>[C] (+8.64865093e-05) +3.83959767<x9709>[C] (+8.64865093e-05) +2.55973178<x9712>[C] (+8.64644914e-05) +2.55973178<x9713>[C] (+8.64865093e-05) +1.27986589<x9714>[C] (+8.64644914e-05) +1.27986589<x9715>[C] (+8.64865093e-05) +2.55973178<x9720>[C] (+8.64644914e-05) +1.27986589<x9721>[C] (+8.64865093e-05) +1.27986589<x9724>[C] (+8.64644914e-05) +1.27986589<x9725>[C] (+8.64865093e-05) +1.27986589<x9726>[C] (+8.64644914e-05) +1.27986589<x9727>[C] (+8.64865093e-05) +2.55973178<x9732>[C] (+8.64644914e-05) +1.27986589<x9733>[C] (+8.64865093e-05) +1.27986589<x9734>[C] (+8.64644914e-05) +1.27986589<x9735>[C] (+8.64865093e-05) +1.27986589<x9740>[C] (+8.64644914e-05) +2.55973178<x9741>[C] (+8.64865093e-05) +1.27986589<x9742>[C] (+8.64644914e-05) +3.83959767<x9743>[C] (+8.64644914e-05) +2.55973178<x9745>[C] (+8.64644914e-05) +2.55973178<x9746>[C] (+8.64644914e-05) +1.27986589<x9747>[C] (+8.64865093e-05) +1.27986589<x9748>[C] (+8.64644914e-05) +3.83959767<x9749>[C] (+8.64865093e-05) +1.27986589<x9750>[C] (+8.64644914e-05) +1.27986589<x9751>[C] (+8.64865093e-05) +1.27986589<x9768>[C] (+8.64644914e-05) +1.27986589<x9769>[C] (+8.64865093e-05) +1.27986589<x9770>[C] (+8.64644914e-05) +1.27986589<x9772>[C] (+8.64644914e-05) +3.83959767<x9773>[C] (+8.64865093e-05) +1.27986589<x9775>[C] (+8.64865093e-05) +1.27986589<x9776>[C] (+8.64644914e-05) +2.55973178<x9777>[C] (+8.64865093e-05) +2.55973178<x9778>[C] (+8.64644914e-05) +1.27986589<x9779>[C] (+8.64865093e-05) +1.27986589<x9781>[C] (+8.64865093e-05) +1.27986589<x9782>[C] (+8.64644914e-05) +2.55973178<x9783>[C] (+8.64644914e-05) == 1;
;
violation: right hand side is violated by 0.0717239224259707
all 1 solutions given by solution candidate storage are infeasible

presolving:
(round 1, fast)       0 del vars, 0 del conss, 0 add conss, 14731 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
   (0.7s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| arki0018 | cand | 120.021806767 | -9 | True | None | None | None | None |

```text
+1.27986589<x9678>[C] (+8.64644914e-05) +1.27986589<x9680>[C] (+8.64644914e-05) +1.27986589<x9681>[C] (+8.64865093e-05) +1.27986589<x9682>[C] (+8.64644914e-05) +1.27986589<x9683>[C] (+8.64865093e-05) +1.27986589<x9685>[C] (+8.64865093e-05) +2.55973178<x9686>[C] (+8.64644914e-05) +1.27986589<x9687>[C] (+8.64865093e-05) +2.55973178<x9688>[C] (+8.64644914e-05) +1.27986589<x9689>[C] (+8.64865093e-05) +1.27986589<x9690>[C] (+8.64644914e-05) +1.27986589<x9691>[C] (+8.64644914e-05) +2.55973178<x9692>[C] (+8.64865093e-05) +1.27986589<x9693>[C] (+8.64644914e-05) +1.27986589<x9694>[C] (+8.64865093e-05) +1.27986589<x9695>[C] (+8.64644914e-05) +1.27986589<x9696>[C] (+8.64865093e-05) +1.27986589<x9697>[C] (+8.64644914e-05) +3.83959767<x9698>[C] (+8.64865093e-05) +1.27986589<x9699>[C] (+8.64644914e-05) +2.55973178<x9700>[C] (+8.64865093e-05) +1.27986589<x9703>[C] (+8.64644914e-05) +2.55973178<x9704>[C] (+8.64865093e-05) +1.27986589<x9705>[C] (+8.64644914e-05) +1.27986589<x9706>[C] (+8.64644914e-05) +1.27986589<x9707>[C] (+8.64865093e-05) +3.83959767<x9709>[C] (+8.64865093e-05) +2.55973178<x9712>[C] (+8.64644914e-05) +2.55973178<x9713>[C] (+8.64865093e-05) +1.27986589<x9714>[C] (+8.64644914e-05) +1.27986589<x9715>[C] (+8.64865093e-05) +2.55973178<x9720>[C] (+8.64644914e-05) +1.27986589<x9721>[C] (+8.64865093e-05) +1.27986589<x9724>[C] (+8.64644914e-05) +1.27986589<x9725>[C] (+8.64865093e-05) +1.27986589<x9726>[C] (+8.64644914e-05) +1.27986589<x9727>[C] (+8.64865093e-05) +2.55973178<x9732>[C] (+8.64644914e-05) +1.27986589<x9733>[C] (+8.64865093e-05) +1.27986589<x9734>[C] (+8.64644914e-05) +1.27986589<x9735>[C] (+8.64865093e-05) +1.27986589<x9740>[C] (+8.64644914e-05) +2.55973178<x9741>[C] (+8.64865093e-05) +1.27986589<x9742>[C] (+8.64644914e-05) +3.83959767<x9743>[C] (+8.64644914e-05) +2.55973178<x9745>[C] (+8.64644914e-05) +2.55973178<x9746>[C] (+8.64644914e-05) +1.27986589<x9747>[C] (+8.64865093e-05) +1.27986589<x9748>[C] (+8.64644914e-05) +3.83959767<x9749>[C] (+8.64865093e-05) +1.27986589<x9750>[C] (+8.64644914e-05) +1.27986589<x9751>[C] (+8.64865093e-05) +1.27986589<x9768>[C] (+8.64644914e-05) +1.27986589<x9769>[C] (+8.64865093e-05) +1.27986589<x9770>[C] (+8.64644914e-05) +1.27986589<x9772>[C] (+8.64644914e-05) +3.83959767<x9773>[C] (+8.64865093e-05) +1.27986589<x9775>[C] (+8.64865093e-05) +1.27986589<x9776>[C] (+8.64644914e-05) +2.55973178<x9777>[C] (+8.64865093e-05) +2.55973178<x9778>[C] (+8.64644914e-05) +1.27986589<x9779>[C] (+8.64865093e-05) +1.27986589<x9781>[C] (+8.64865093e-05) +1.27986589<x9782>[C] (+8.64644914e-05) +2.55973178<x9783>[C] (+8.64644914e-05) == 1;
;
violation: right hand side is violated by 0.0717239224259707
all 1 solutions given by solution candidate storage are infeasible

presolving:
(round 1, fast)       0 del vars, 0 del conss, 0 add conss, 14731 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
   (0.9s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| batchs201210m | base | 21.394977678 | 255 | False | None | 2295891.0 | 2287345.0 | None |

```text
2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.1s|     1 |     0 | 34925 |     - |    22M |   0 | 410 |1327 |1756 | 217 |  6 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.2s|     1 |     0 | 37045 |     - |    23M |   0 | 410 |1327 |1792 | 253 |  7 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.3s|     1 |     0 | 39238 |     - |    23M |   0 | 410 |1327 |1828 | 289 |  8 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.4s|     1 |     0 | 41411 |     - |    23M |   0 | 410 |1327 |1859 | 320 |  9 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.5s|     1 |     0 | 44848 |     - |    23M |   0 | 410 |1327 |1891 | 352 | 10 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.6s|     1 |     0 | 46834 |     - |    23M |   0 | 410 |1327 |1930 | 391 | 11 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  6.3s|     1 |     2 | 46840 |     - |    23M |   0 | 410 |1327 |1930 | 391 | 11 |  15 |  59 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  9.8s|   100 |    57 |157918 |1145.0 |    29M |  21 | 410 |1405 |1639 |2588 |  3 | 123 | 354 | 2.270297e+06 | 2.296898e+06 |   1.17%|  25.26%
 11.2s|   200 |    93 |188823 | 729.1 |    35M |  21 | 410 |1420 |1424 |4529 |  0 | 161 | 409 | 2.279897e+06 | 2.296898e+06 |   0.75%|  48.26%
 time | node  | left  |LP iter|LP it/n|mem/heur|mdpt |vars |cons |rows |cuts |sepa|confs|strbr|  dualbound   | primalbound  |  gap   | compl. 
 15.9s|   300 |   129 |205265 | 541.5 |    38M |  22 | 410 |1398 |1643 |6125 |  2 | 188 | 447 | 2.282994e+06 | 2.296898e+06 |   0.61%|  56.57%
*18.4s|   393 |   156 |213443 | 434.4 |    LP  |  23 | 410 |1411 |1663 |7479 |  4 | 213 | 459 | 2.284524e+06 | 2.296800e+06 |   0.54%|  59.73%
 18.5s|   400 |   161 |214066 | 428.4 |    42M |  23 | 410 |1411 |1600 |7599 |  2 | 216 | 460 | 2.284524e+06 | 2.296800e+06 |   0.54%|  59.76%
 20.5s|   500 |   172 |221336 | 357.4 |    46M |  23 | 410 |1402 |1594 |8947 |  3 | 240 | 478 | 2.285406e+06 | 2.296800e+06 |   0.50%|  66.13%
 20.9s|   600 |   181 |226754 | 306.9 |    48M |  26 | 410 |1401 |1606 |9945 |  2 | 251 | 489 | 2.286298e+06 | 2.296800e+06 |   0.46%|  70.66%
*21.2s|   661 |   153 |231887 | 286.4 |    LP  |  26 | 410 |1405 |1656 |  10k|  4 | 259 | 499 | 2.287345e+06 | 2.295891e+06 |   0.37%|  74.52%
(node 688) forcing the solution of an LP (last LP 2020)...
[solve.c:4207] ERROR: (node 688) unresolved numerical troubles in LP 2021 cannot be dealt with
[solve.c:4498] ERROR: Error <-6> in function call
[solve.c:5335] ERROR: Error <-6> in function call
[scip_solve.c:2763] ERROR: Error <-6> in function call
[dialog_default.c:2297] ERROR: Error <-6> in function call
[dialog.c:969] ERROR: Error <-6> in function call
[dialog.c:402] ERROR: Error <-6> in function call
[scip_dialog.c:252] ERROR: Error <-6> in function call
[scipshell.c:632] ERROR: Error <-6> in function call
[scipshell.c:689] ERROR: Error <-6> in function call
SCIP Error (-6): error in LP solver

```

| batchs201210m | cand | 23.306272193 | 255 | False | None | 2295891.0 | 2287345.0 | None |

```text
2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.6s|     1 |     0 | 34925 |     - |    22M |   0 | 410 |1327 |1756 | 217 |  6 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.7s|     1 |     0 | 37045 |     - |    23M |   0 | 410 |1327 |1792 | 253 |  7 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.8s|     1 |     0 | 39238 |     - |    23M |   0 | 410 |1327 |1828 | 289 |  8 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  5.9s|     1 |     0 | 41411 |     - |    23M |   0 | 410 |1327 |1859 | 320 |  9 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  6.0s|     1 |     0 | 44848 |     - |    23M |   0 | 410 |1327 |1891 | 352 | 10 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  6.1s|     1 |     0 | 46834 |     - |    23M |   0 | 410 |1327 |1930 | 391 | 11 |  15 |  23 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
  6.9s|     1 |     2 | 46840 |     - |    23M |   0 | 410 |1327 |1930 | 391 | 11 |  15 |  59 | 2.270297e+06 | 2.296898e+06 |   1.17%| unknown
 10.6s|   100 |    57 |157918 |1145.0 |    29M |  21 | 410 |1405 |1639 |2588 |  3 | 123 | 354 | 2.270297e+06 | 2.296898e+06 |   1.17%|  25.26%
 12.1s|   200 |    93 |188823 | 729.1 |    35M |  21 | 410 |1420 |1424 |4529 |  0 | 161 | 409 | 2.279897e+06 | 2.296898e+06 |   0.75%|  48.26%
 time | node  | left  |LP iter|LP it/n|mem/heur|mdpt |vars |cons |rows |cuts |sepa|confs|strbr|  dualbound   | primalbound  |  gap   | compl. 
 17.3s|   300 |   129 |205265 | 541.5 |    38M |  22 | 410 |1398 |1643 |6125 |  2 | 188 | 447 | 2.282994e+06 | 2.296898e+06 |   0.61%|  56.57%
*20.0s|   393 |   156 |213443 | 434.4 |    LP  |  23 | 410 |1411 |1663 |7479 |  4 | 213 | 459 | 2.284524e+06 | 2.296800e+06 |   0.54%|  59.73%
 20.1s|   400 |   161 |214066 | 428.4 |    42M |  23 | 410 |1411 |1600 |7599 |  2 | 216 | 460 | 2.284524e+06 | 2.296800e+06 |   0.54%|  59.76%
 22.3s|   500 |   172 |221336 | 357.4 |    46M |  23 | 410 |1402 |1594 |8947 |  3 | 240 | 478 | 2.285406e+06 | 2.296800e+06 |   0.50%|  66.13%
 22.8s|   600 |   181 |226754 | 306.9 |    48M |  26 | 410 |1401 |1606 |9945 |  2 | 251 | 489 | 2.286298e+06 | 2.296800e+06 |   0.46%|  70.66%
*23.1s|   661 |   153 |231887 | 286.4 |    LP  |  26 | 410 |1405 |1656 |  10k|  4 | 259 | 499 | 2.287345e+06 | 2.295891e+06 |   0.37%|  74.52%
(node 688) forcing the solution of an LP (last LP 2020)...
[solve.c:4207] ERROR: (node 688) unresolved numerical troubles in LP 2021 cannot be dealt with
[solve.c:4498] ERROR: Error <-6> in function call
[solve.c:5335] ERROR: Error <-6> in function call
[scip_solve.c:2763] ERROR: Error <-6> in function call
[dialog_default.c:2297] ERROR: Error <-6> in function call
[dialog.c:969] ERROR: Error <-6> in function call
[dialog.c:402] ERROR: Error <-6> in function call
[scip_dialog.c:252] ERROR: Error <-6> in function call
[scipshell.c:632] ERROR: Error <-6> in function call
[scipshell.c:689] ERROR: Error <-6> in function call
SCIP Error (-6): error in LP solver

```

| parabol_p | base | 120.017185001 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full/work/parabol_p.base/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/parabol_p.nl>
============

original problem has 12097 variables (0 bin, 0 int, 12097 cont) and 11906 constraints

presolving:
   (0.4s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)
   (0.7s) no symmetry present (symcode time: 0.01)
presolving (1 rounds: 1 fast, 1 medium, 1 exhaustive):
 0 deleted vars, 0 deleted constraints, 0 added constraints, 0 tightened bounds, 0 added holes, 0 changed sides, 0 changed coefficients
 0 implications, 0 cliques, 0 implied integral variables (0 bin, 0 int, 0 cont)
presolved problem has 12097 variables (0 bin, 0 int, 12097 cont) and 11906 constraints
  11713 constraints of type <linear>
    193 constraints of type <nonlinear>
Presolving Time: 0.62

```

| parabol_p | cand | 120.015368945 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/41010769189-scip-full/work/parabol_p.cand/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/parabol_p.nl>
============

original problem has 12097 variables (0 bin, 0 int, 12097 cont) and 11906 constraints

presolving:
   (0.5s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)
   (0.7s) no symmetry present (symcode time: 0.02)
presolving (1 rounds: 1 fast, 1 medium, 1 exhaustive):
 0 deleted vars, 0 deleted constraints, 0 added constraints, 0 tightened bounds, 0 added holes, 0 changed sides, 0 changed coefficients
 0 implications, 0 cliques, 0 implied integral variables (0 bin, 0 int, 0 cont)
presolved problem has 12097 variables (0 bin, 0 int, 12097 cont) and 11906 constraints
  11713 constraints of type <linear>
    193 constraints of type <nonlinear>
Presolving Time: 0.67

```

| radar-3000-10-a-8_lat_7 | base | 120.008115088 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/40779254550-scip-full/work/radar-3000-10-a-8_lat_7.base/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/radar-3000-10-a-8_lat_7.nl>
============

original problem has 15000 variables (3000 bin, 0 int, 12000 cont) and 12001 constraints

presolving:
(round 1, fast)       6000 del vars, 6000 del conss, 0 add conss, 9000 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 2, exhaustive) 6000 del vars, 6000 del conss, 0 add conss, 9000 chg bounds, 0 chg sides, 0 chg coeffs, 3000 upgd conss, 0 impls, 0 clqs, 0 implints
   (0.5s) probing: 51/3000 (1.7%) - 0 fixings, 0 aggregations, 0 implications, 0 bound changes
   (0.5s) probing aborted: 50/50 successive totally useless probings
   (0.5s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| radar-3000-10-a-8_lat_7 | cand | 120.014675629 | -9 | True | None | None | None | None |

```text
SCIP version 10.1.0 [precision: 8 byte] [memory: block] [mode: optimized] [LP solver: SoPlex 8.1.0] [GitHash: NoGitInfo]
Copyright (c) 2002-2026 Zuse Institute Berlin (ZIB)

External libraries: 
  SoPlex 8.1.0         Linear programming solver developed at Zuse Institute Berlin (soplex.zib.de) [GitHash: NoGitInf]
  CppAD 20180000.0     Algorithmic Differentiation of C++ algorithms developed by B. Bell (github.com/coin-or/CppAD)
  ZLIB 1.3.2           General purpose compression library by J. Gailly and M. Adler (zlib.net)
  AMPL/MP 4.0.4        AMPL .nl file reader library (github.com/ampl/mp)
  PaPILO 3.0.2         parallel presolve for integer and linear optimization (github.com/scipopt/papilo)
  Nauty 2.8.8          Computing Graph Automorphism Groups by Brendan D. McKay (users.cecs.anu.edu.au/~bdm/nauty)
  sassy 2.1            Symmetry preprocessor by Markus Anders (github.com/markusa4/sassy)
  Ipopt 3.14.20        Interior Point Optimizer developed by A. Waechter et.al. (github.com/coin-or/Ipopt)

reading user parameter file </local/scratch/a/sgusev/minlp-bench-data/runs/41010769189-scip-full/work/radar-3000-10-a-8_lat_7.cand/scip.set>


read problem </local/scratch/a/sgusev/minlp-bench-data/minlplib/nl/radar-3000-10-a-8_lat_7.nl>
============

original problem has 15000 variables (3000 bin, 0 int, 12000 cont) and 12001 constraints

presolving:
(round 1, fast)       6000 del vars, 6000 del conss, 0 add conss, 9000 chg bounds, 0 chg sides, 0 chg coeffs, 0 upgd conss, 0 impls, 0 clqs, 0 implints
(round 2, exhaustive) 6000 del vars, 6000 del conss, 0 add conss, 9000 chg bounds, 0 chg sides, 0 chg coeffs, 3000 upgd conss, 0 impls, 0 clqs, 0 implints
   (0.5s) probing: 51/3000 (1.7%) - 0 fixings, 0 aggregations, 0 implications, 0 bound changes
   (0.5s) probing aborted: 50/50 successive totally useless probings
   (0.5s) symmetry computation started: requiring (bin +, int +, cont +), (fixed: bin -, int -, cont -)

```

| saa_2 | base | 120.240121306 | -9 | True | None | None | None | None |

```text
[B] (+0) +<b4239>[B] (+0) +<b4240>[B] (+0) +<b4241>[B] (+0) +<b4242>[B] (+0) +<b4243>[B] (+0) +<b4244>[B] (+0) +<b4245>[B] (+0) +<b4246>[B] (+0) +<b4247>[B] (+0) +<b4248>[B] (+0) +<b4249>[B] (+0) +<b4250>[B] (+0) +<b4251>[B] (+0) +<b4252>[B] (+0) +<b4253>[B] (+0) +<b4254>[B] (+0) +<b4255>[B] (+0) +<b4256>[B] (+0) +<b4257>[B] (+0) +<b4258>[B] (+0) +<b4259>[B] (+0) +<b4260>[B] (+0) +<b4261>[B] (+0) +<b4262>[B] (+0) +<b4263>[B] (+0) +<b4264>[B] (+0) +<b4265>[B] (+0) +<b4266>[B] (+0) +<b4267>[B] (+0) +<b4268>[B] (+0) +<b4269>[B] (+0) +<b4270>[B] (+0) +<b4271>[B] (+0) +<b4272>[B] (+0) +<b4273>[B] (+0) +<b4274>[B] (+0) +<b4275>[B] (+0) +<b4276>[B] (+0) +<b4277>[B] (+0) +<b4278>[B] (+0) +<b4279>[B] (+0) +<b4280>[B] (+0) +<b4281>[B] (+0) +<b4282>[B] (+0) +<b4283>[B] (+0) +<b4284>[B] (+0) +<b4285>[B] (+0) +<b4286>[B] (+0) +<b4287>[B] (+0) +<b4288>[B] (+0) +<b4289>[B] (+0) +<b4290>[B] (+0) +<b4291>[B] (+0) +<b4292>[B] (+0) +<b4293>[B] (+0) +<b4294>[B] (+0) +<b4295>[B] (+0) +<b4296>[B] (+0) +<b4297>[B] (+0) +<b4298>[B] (+0) +<b4299>[B] (+0) +<b4300>[B] (+0) +<b4301>[B] (+0) +<b4302>[B] (+0) +<b4303>[B] (+0) +<b4304>[B] (+0) +<b4305>[B] (+0) +<b4306>[B] (+0) +<b4307>[B] (+0) +<b4308>[B] (+0) +<b4309>[B] (+0) +<b4310>[B] (+0) +<b4311>[B] (+0) +<b4312>[B] (+0) +<b4313>[B] (+0) +<b4314>[B] (+0) +<b4315>[B] (+0) +<b4316>[B] (+0) +<b4317>[B] (+0) +<b4318>[B] (+0) +<b4319>[B] (+0) +<b4320>[B] (+0) +<b4321>[B] (+0) +<b4322>[B] (+0) +<b4323>[B] (+0) +<b4324>[B] (+0) +<b4325>[B] (+0) +<b4326>[B] (+0) +<b4327>[B] (+0) +<b4328>[B] (+0) +<b4329>[B] (+0) +<b4330>[B] (+0) +<b4331>[B] (+0) +<b4332>[B] (+0) +<b4333>[B] (+0) +<b4334>[B] (+0) +<b4335>[B] (+0) +<b4336>[B] (+0) +<b4337>[B] (+0) +<b4338>[B] (+0) +<b4339>[B] (+0) +<b4340>[B] (+0) +<b4341>[B] (+0) +<b4342>[B] (+0) +<b4343>[B] (+0) +<b4344>[B] (+0) +<b4345>[B] (+0) +<b4346>[B] (+0) +<b4347>[B] (+0) +<b4348>[B] (+0) +<b4349>[B] (+0) +<b4350>[B] (+0) +<b4351>[B] (+0) +<b4352>[B] (+0) +<b4353>[B] (+0) +<b4354>[B] (+0) +<b4355>[B] (+0) +<b4356>[B] (+0) +<b4357>[B] (+0) +<b4358>[B] (+0) +<b4359>[B] (+0) +<b4360>[B] (+0) +<b4361>[B] (+0) +<b4362>[B] (+0) +<b4363>[B] (+0) +<b4364>[B] (+0) +<b4365>[B] (+0) +<b4366>[B] (+0) +<b4367>[B] (+0) +<b4368>[B] (+0) +<b4369>[B] (+0) +<b4370>[B] (+0) +<b4371>[B] (+0) +<b4372>[B] (+0) +<b4373>[B] (+0) +<b4374>[B] (+0) +<b4375>[B] (+0) +<b4376>[B] (+0) +<b4377>[B] (+0) +<b4378>[B] (+0) +<b4379>[B] (+0) +<b4380>[B] (+0) +<b4381>[B] (+0) +<b4382>[B] (+0) +<b4383>[B] (+0) +<b4384>[B] (+0) +<b4385>[B] (+0) +<b4386>[B] (+0) +<b4387>[B] (+0) +<b4388>[B] (+0) +<b4389>[B] (+0) +<b4390>[B] (+0) +<b4391>[B] (+0) +<b4392>[B] (+0) +<b4393>[B] (+0) +<b4394>[B] (+0) +<b4395>[B] (+0) +<b4396>[B] (+0) +<b4397>[B] (+0) +<b4398>[B] (+0) +<b4399>[B] (+0) +<b4400>[B] (+0) +<b4401>[B] (+0) +<b4402>[B] (+0) +<b4403>[B] (+0) +<b4404>[B] (+0) +<b4405>[B] (+0) +<b4406>[B] (+0) >= 180;
;
violation: left hand side is violated by 180
all 1 solutions given by solution candidate storage are infeasible

presolving:

```

| saa_2 | cand | 120.156626062 | -9 | True | None | None | None | None |

```text
[B] (+0) +<b4239>[B] (+0) +<b4240>[B] (+0) +<b4241>[B] (+0) +<b4242>[B] (+0) +<b4243>[B] (+0) +<b4244>[B] (+0) +<b4245>[B] (+0) +<b4246>[B] (+0) +<b4247>[B] (+0) +<b4248>[B] (+0) +<b4249>[B] (+0) +<b4250>[B] (+0) +<b4251>[B] (+0) +<b4252>[B] (+0) +<b4253>[B] (+0) +<b4254>[B] (+0) +<b4255>[B] (+0) +<b4256>[B] (+0) +<b4257>[B] (+0) +<b4258>[B] (+0) +<b4259>[B] (+0) +<b4260>[B] (+0) +<b4261>[B] (+0) +<b4262>[B] (+0) +<b4263>[B] (+0) +<b4264>[B] (+0) +<b4265>[B] (+0) +<b4266>[B] (+0) +<b4267>[B] (+0) +<b4268>[B] (+0) +<b4269>[B] (+0) +<b4270>[B] (+0) +<b4271>[B] (+0) +<b4272>[B] (+0) +<b4273>[B] (+0) +<b4274>[B] (+0) +<b4275>[B] (+0) +<b4276>[B] (+0) +<b4277>[B] (+0) +<b4278>[B] (+0) +<b4279>[B] (+0) +<b4280>[B] (+0) +<b4281>[B] (+0) +<b4282>[B] (+0) +<b4283>[B] (+0) +<b4284>[B] (+0) +<b4285>[B] (+0) +<b4286>[B] (+0) +<b4287>[B] (+0) +<b4288>[B] (+0) +<b4289>[B] (+0) +<b4290>[B] (+0) +<b4291>[B] (+0) +<b4292>[B] (+0) +<b4293>[B] (+0) +<b4294>[B] (+0) +<b4295>[B] (+0) +<b4296>[B] (+0) +<b4297>[B] (+0) +<b4298>[B] (+0) +<b4299>[B] (+0) +<b4300>[B] (+0) +<b4301>[B] (+0) +<b4302>[B] (+0) +<b4303>[B] (+0) +<b4304>[B] (+0) +<b4305>[B] (+0) +<b4306>[B] (+0) +<b4307>[B] (+0) +<b4308>[B] (+0) +<b4309>[B] (+0) +<b4310>[B] (+0) +<b4311>[B] (+0) +<b4312>[B] (+0) +<b4313>[B] (+0) +<b4314>[B] (+0) +<b4315>[B] (+0) +<b4316>[B] (+0) +<b4317>[B] (+0) +<b4318>[B] (+0) +<b4319>[B] (+0) +<b4320>[B] (+0) +<b4321>[B] (+0) +<b4322>[B] (+0) +<b4323>[B] (+0) +<b4324>[B] (+0) +<b4325>[B] (+0) +<b4326>[B] (+0) +<b4327>[B] (+0) +<b4328>[B] (+0) +<b4329>[B] (+0) +<b4330>[B] (+0) +<b4331>[B] (+0) +<b4332>[B] (+0) +<b4333>[B] (+0) +<b4334>[B] (+0) +<b4335>[B] (+0) +<b4336>[B] (+0) +<b4337>[B] (+0) +<b4338>[B] (+0) +<b4339>[B] (+0) +<b4340>[B] (+0) +<b4341>[B] (+0) +<b4342>[B] (+0) +<b4343>[B] (+0) +<b4344>[B] (+0) +<b4345>[B] (+0) +<b4346>[B] (+0) +<b4347>[B] (+0) +<b4348>[B] (+0) +<b4349>[B] (+0) +<b4350>[B] (+0) +<b4351>[B] (+0) +<b4352>[B] (+0) +<b4353>[B] (+0) +<b4354>[B] (+0) +<b4355>[B] (+0) +<b4356>[B] (+0) +<b4357>[B] (+0) +<b4358>[B] (+0) +<b4359>[B] (+0) +<b4360>[B] (+0) +<b4361>[B] (+0) +<b4362>[B] (+0) +<b4363>[B] (+0) +<b4364>[B] (+0) +<b4365>[B] (+0) +<b4366>[B] (+0) +<b4367>[B] (+0) +<b4368>[B] (+0) +<b4369>[B] (+0) +<b4370>[B] (+0) +<b4371>[B] (+0) +<b4372>[B] (+0) +<b4373>[B] (+0) +<b4374>[B] (+0) +<b4375>[B] (+0) +<b4376>[B] (+0) +<b4377>[B] (+0) +<b4378>[B] (+0) +<b4379>[B] (+0) +<b4380>[B] (+0) +<b4381>[B] (+0) +<b4382>[B] (+0) +<b4383>[B] (+0) +<b4384>[B] (+0) +<b4385>[B] (+0) +<b4386>[B] (+0) +<b4387>[B] (+0) +<b4388>[B] (+0) +<b4389>[B] (+0) +<b4390>[B] (+0) +<b4391>[B] (+0) +<b4392>[B] (+0) +<b4393>[B] (+0) +<b4394>[B] (+0) +<b4395>[B] (+0) +<b4396>[B] (+0) +<b4397>[B] (+0) +<b4398>[B] (+0) +<b4399>[B] (+0) +<b4400>[B] (+0) +<b4401>[B] (+0) +<b4402>[B] (+0) +<b4403>[B] (+0) +<b4404>[B] (+0) +<b4405>[B] (+0) +<b4406>[B] (+0) >= 180;
;
violation: left hand side is violated by 180
all 1 solutions given by solution candidate storage are infeasible

presolving:

```

| wastewater12m2 | base | 9.525454703 | 255 | False | None | 2354.342 | 693.0847 | None |

```text
480000e+02 | 5.651869e+03 | 772.20%|  15.62%
 time | node  | left  |LP iter|LP it/n|mem/heur|mdpt |vars |cons |rows |cuts |sepa|confs|strbr|  dualbound   | primalbound  |  gap   | compl. 
* 2.8s|   272 |   193 | 36852 | 133.4 |    LP  |  23 | 846 | 287 | 190 |2758 |  2 |   1 |   0 | 6.480000e+02 | 2.354342e+03 | 263.32%|  16.99%
  2.9s|   300 |   219 | 39068 | 128.3 |    13M |  23 | 846 | 287 | 225 |3191 |  4 |   1 |   0 | 6.480000e+02 | 2.354342e+03 | 263.32%|  17.23%
  3.2s|   400 |   317 | 47230 | 116.6 |    15M |  23 | 846 | 287 | 267 |4598 |  9 |   1 |   0 | 6.480000e+02 | 2.354342e+03 | 263.32%|  17.33%
  3.5s|   500 |   413 | 58196 | 115.2 |    16M |  23 | 846 | 287 | 303 |6565 |  5 |   1 |   0 | 6.619533e+02 | 2.354342e+03 | 255.67%|  17.41%
  3.8s|   600 |   513 | 67700 | 111.8 |    18M |  31 | 846 | 287 | 283 |8150 |  5 |   1 |   0 | 6.655458e+02 | 2.354342e+03 | 253.75%|  17.50%
  4.2s|   700 |   611 | 77953 | 110.5 |    20M |  31 | 846 | 287 | 251 |  10k|  2 |   1 |   0 | 6.680361e+02 | 2.354342e+03 | 252.43%|  17.53%
  4.6s|   800 |   705 | 89315 | 110.9 |    21M |  31 | 846 | 287 | 285 |  12k|  2 |   1 |   0 | 6.702109e+02 | 2.354342e+03 | 251.28%|  17.57%
  6.7s|   900 |   805 |100906 | 111.5 |    23M |  31 | 846 | 287 | 293 |  14k|  2 |   1 |   0 | 6.827943e+02 | 2.354342e+03 | 244.81%|  17.61%
  7.1s|  1000 |   899 |112527 | 111.9 |    25M |  31 | 846 | 288 | 283 |  17k|  7 |   2 |   0 | 6.883973e+02 | 2.354342e+03 | 242.00%|  17.65%
  7.5s|  1100 |   999 |122304 | 110.6 |    28M |  31 | 846 | 288 | 350 |  19k|  9 |   2 |   0 | 6.894421e+02 | 2.354342e+03 | 241.49%|  17.65%
  7.8s|  1200 |  1091 |132030 | 109.5 |    28M |  33 | 846 | 289 | 334 |  21k|  7 |   3 |   0 | 6.923777e+02 | 2.354342e+03 | 240.04%|  18.10%
  8.2s|  1300 |  1187 |140918 | 107.9 |    30M |  33 | 846 | 291 | 315 |  23k|  2 |   5 |   0 | 6.928694e+02 | 2.354342e+03 | 239.80%|  18.12%
  8.6s|  1400 |  1283 |150869 | 107.3 |    31M |  33 | 846 | 291 | 248 |  25k|  3 |   5 |   0 | 6.930847e+02 | 2.354342e+03 | 239.69%|  18.13%
  9.0s|  1500 |  1377 |160681 | 106.7 |    34M |  33 | 846 | 292 | 349 |  27k|  7 |   6 |   0 | 6.930847e+02 | 2.354342e+03 | 239.69%|  18.13%
  9.4s|  1600 |  1465 |169469 | 105.5 |    34M |  33 | 846 | 292 | 275 |  29k|  3 |   6 |   0 | 6.930847e+02 | 2.354342e+03 | 239.69%|  18.14%
(node 1616) forcing the solution of an LP (last LP 8015)...
[solve.c:4207] ERROR: (node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with
[solve.c:4498] ERROR: Error <-6> in function call
[solve.c:5335] ERROR: Error <-6> in function call
[scip_solve.c:2763] ERROR: Error <-6> in function call
[dialog_default.c:2297] ERROR: Error <-6> in function call
[dialog.c:969] ERROR: Error <-6> in function call
[dialog.c:402] ERROR: Error <-6> in function call
[scip_dialog.c:252] ERROR: Error <-6> in function call
[scipshell.c:632] ERROR: Error <-6> in function call
[scipshell.c:689] ERROR: Error <-6> in function call
SCIP Error (-6): error in LP solver

```

| wastewater12m2 | cand | 10.830154168 | 255 | False | None | 2354.342 | 693.0847 | None |

```text
480000e+02 | 5.651869e+03 | 772.20%|  15.62%
 time | node  | left  |LP iter|LP it/n|mem/heur|mdpt |vars |cons |rows |cuts |sepa|confs|strbr|  dualbound   | primalbound  |  gap   | compl. 
* 3.3s|   272 |   193 | 36852 | 133.4 |    LP  |  23 | 846 | 287 | 190 |2758 |  2 |   1 |   0 | 6.480000e+02 | 2.354342e+03 | 263.32%|  16.99%
  3.4s|   300 |   219 | 39068 | 128.3 |    13M |  23 | 846 | 287 | 225 |3191 |  4 |   1 |   0 | 6.480000e+02 | 2.354342e+03 | 263.32%|  17.23%
  3.7s|   400 |   317 | 47230 | 116.6 |    15M |  23 | 846 | 287 | 267 |4598 |  9 |   1 |   0 | 6.480000e+02 | 2.354342e+03 | 263.32%|  17.33%
  4.1s|   500 |   413 | 58196 | 115.2 |    16M |  23 | 846 | 287 | 303 |6565 |  5 |   1 |   0 | 6.619533e+02 | 2.354342e+03 | 255.67%|  17.41%
  4.5s|   600 |   513 | 67700 | 111.8 |    18M |  31 | 846 | 287 | 283 |8150 |  5 |   1 |   0 | 6.655458e+02 | 2.354342e+03 | 253.75%|  17.50%
  4.9s|   700 |   611 | 77953 | 110.5 |    20M |  31 | 846 | 287 | 251 |  10k|  2 |   1 |   0 | 6.680361e+02 | 2.354342e+03 | 252.43%|  17.53%
  5.4s|   800 |   705 | 89315 | 110.9 |    21M |  31 | 846 | 287 | 285 |  12k|  2 |   1 |   0 | 6.702109e+02 | 2.354342e+03 | 251.28%|  17.57%
  7.6s|   900 |   805 |100906 | 111.5 |    23M |  31 | 846 | 287 | 293 |  14k|  2 |   1 |   0 | 6.827943e+02 | 2.354342e+03 | 244.81%|  17.61%
  8.1s|  1000 |   899 |112527 | 111.9 |    25M |  31 | 846 | 288 | 283 |  17k|  7 |   2 |   0 | 6.883973e+02 | 2.354342e+03 | 242.00%|  17.65%
  8.5s|  1100 |   999 |122304 | 110.6 |    28M |  31 | 846 | 288 | 350 |  19k|  9 |   2 |   0 | 6.894421e+02 | 2.354342e+03 | 241.49%|  17.65%
  9.0s|  1200 |  1091 |132030 | 109.5 |    28M |  33 | 846 | 289 | 334 |  21k|  7 |   3 |   0 | 6.923777e+02 | 2.354342e+03 | 240.04%|  18.10%
  9.4s|  1300 |  1187 |140918 | 107.9 |    30M |  33 | 846 | 291 | 315 |  23k|  2 |   5 |   0 | 6.928694e+02 | 2.354342e+03 | 239.80%|  18.12%
  9.8s|  1400 |  1283 |150869 | 107.3 |    31M |  33 | 846 | 291 | 248 |  25k|  3 |   5 |   0 | 6.930847e+02 | 2.354342e+03 | 239.69%|  18.13%
 10.3s|  1500 |  1377 |160681 | 106.7 |    34M |  33 | 846 | 292 | 349 |  27k|  7 |   6 |   0 | 6.930847e+02 | 2.354342e+03 | 239.69%|  18.13%
 10.7s|  1600 |  1465 |169469 | 105.5 |    34M |  33 | 846 | 292 | 275 |  29k|  3 |   6 |   0 | 6.930847e+02 | 2.354342e+03 | 239.69%|  18.14%
(node 1616) forcing the solution of an LP (last LP 8015)...
[solve.c:4207] ERROR: (node 1616) unresolved numerical troubles in LP 8016 cannot be dealt with
[solve.c:4498] ERROR: Error <-6> in function call
[solve.c:5335] ERROR: Error <-6> in function call
[scip_solve.c:2763] ERROR: Error <-6> in function call
[dialog_default.c:2297] ERROR: Error <-6> in function call
[dialog.c:969] ERROR: Error <-6> in function call
[dialog.c:402] ERROR: Error <-6> in function call
[scip_dialog.c:252] ERROR: Error <-6> in function call
[scipshell.c:632] ERROR: Error <-6> in function call
[scipshell.c:689] ERROR: Error <-6> in function call
SCIP Error (-6): error in LP solver

```

