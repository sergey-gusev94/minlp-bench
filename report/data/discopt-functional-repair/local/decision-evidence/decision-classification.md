# Independent raw classification audit: run 40571357218

Candidate `6bdece656942eb755e4657dfc6ae60424de5ac58`; baseline `8740242d1688072bd9b444cc106a5b2370ccad86`.

Reclassified 3218 raw records and checked 1609 CSV instances.
Mechanical classification/export consistency: PASS.
Process flags: none flagged by the stated mechanical checks.
Wrong/error attribution: no wrong/error records.

JSON receipt SHA-256: `fe86867cd81cc207083310b9d2cdbfc77c5d80af0ca3ae56386a3d0def296aff`.
Audit script SHA-256: `9c79a2533158da32492c98f209d9852ccc3b30e9793ce556e6667e9932c31460`.

The exact executed harness checker AST matches the inspected rules; no harness code was imported or executed.
References use pinned senses and bounds, and every exported scalar is checked against its raw record.
Blank senses on pinned zero constant-objective feasibility sources are inventoried explicitly: camcns, gancns, korcns.

| Arm | Solved | Unverified | Limit | Wrong | Error |
| --- | ---: | ---: | ---: | ---: | ---: |
| base | 604 | 1 | 1004 | 0 | 0 |
| cand | 604 | 1 | 1004 | 0 | 0 |

Classification mismatches: 0; scalar mismatches: 0; schema issues: 0.
Frozen-base CSV differences: 0; raw base comparison: 0 differences.
Hard kills: 8; unusual process records: 0; nonfinite exported scalar records: 0.

## Wrong results

None.


## Errors

None.


## Hard kills

- `watercontamination0303` / base: status `None`, objective `None`, bound `None`, wall `123.3380699090194`, rc `-9`, killed `True`; hard_kill.
- `acopf_caseactivsg70k_qcqp` / base: status `None`, objective `None`, bound `None`, wall `120.44851882290095`, rc `-9`, killed `True`; hard_kill.
- `watercontamination0202` / base: status `None`, objective `None`, bound `None`, wall `124.407582443906`, rc `-9`, killed `True`; hard_kill.
- `parabol_p` / base: status `None`, objective `None`, bound `None`, wall `120.05988272698596`, rc `-9`, killed `True`; hard_kill.
- `watercontamination0303` / cand: status `None`, objective `None`, bound `None`, wall `123.38946804986335`, rc `-9`, killed `True`; hard_kill.
- `acopf_caseactivsg70k_qcqp` / cand: status `None`, objective `None`, bound `None`, wall `120.33188661700115`, rc `-9`, killed `True`; hard_kill.
- `watercontamination0202` / cand: status `None`, objective `None`, bound `None`, wall `124.10698777507059`, rc `-9`, killed `True`; hard_kill.
- `parabol_p` / cand: status `None`, objective `None`, bound `None`, wall `120.04692737711594`, rc `-9`, killed `True`; hard_kill.

## Unusual processes

None.


## Limits

- Classifications use the pinned MINLPLib numerical reference and harness tolerance; they do not independently certify a solution vector.
- Wrong/error records and process anomalies require solver/reference attribution outside this mechanical audit.
- A hard kill always prevents a finished class, but wrong values and explicit errors retain precedence.
- No timing aggregate, paired-quality comparison, statistical conclusion or decision recommendation is computed.
