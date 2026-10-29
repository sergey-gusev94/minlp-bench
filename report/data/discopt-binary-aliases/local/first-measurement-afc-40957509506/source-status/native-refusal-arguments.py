"""No-solver reproduction of option-context loss at the alias call boundary."""

import functools
import hashlib
import inspect
import json
from pathlib import Path
import time
import warnings

from discopt import solver
from discopt.modeling.core import Model, SolveResult
from discopt.solvers import binary_aliases

root = Path(__file__).resolve().parent
signature = inspect.signature(solver.solve_model)
model = Model("refusal_argument_probe")
variable = model.continuous("x", lb=0.0, ub=1.0)
model.minimize(variable)
calls = []


@functools.wraps(solver.solve_model)
def fake_body(*args, **kwargs):
    bound = signature.bind(*args, **kwargs)
    bound.apply_defaults()
    request = solver._HIGHS_OPTIONS_REQUEST.get()
    calls.append(
        {
            "positional_count": len(args),
            "keyword_names": sorted(kwargs),
            "body_deterministic": bound.arguments["deterministic"],
            "context_deterministic": solver._tuning().deterministic,
            "body_highs_options": bound.arguments["highs_options"],
            "context_highs_options": None if request is None else list(request[0]),
        }
    )
    return SolveResult("unknown", gap_certified=False)


# These are the ACTUAL ordinary scope decorators, with only the solver body
# replaced by a recording stub. No optimization engine is reached.
ordinary = solver._scoped_determinism(solver._scoped_highs_options(fake_body))
cases = []
for label, options in (
    ("harness_defaults", {"time_limit": 60.0, "threads": 1}),
    (
        "explicit_determinism_and_highs_options",
        {
            "time_limit": 60.0,
            "threads": 1,
            "deterministic": True,
            "highs_options": {"output_flag": False},
        },
    ),
):
    with warnings.catch_warnings(record=True) as recorded:
        warnings.simplefilter("always")
        ordinary(model, **options)
    off = {**calls[-1], "warnings": [str(w.message) for w in recorded]}
    with warnings.catch_warnings(record=True) as recorded:
        warnings.simplefilter("always")
        result = binary_aliases.solve_with_binary_aliases(
            ordinary, (model,), dict(options), time.perf_counter()
        )
    on = {
        **calls[-1],
        "warnings": [str(w.message) for w in recorded],
        "alias_stats": result.solver_stats,
    }
    cases.append({"label": label, "off": off, "on_fast_refusal": on})

assert cases[0]["off"]["context_deterministic"] is False
assert cases[0]["on_fast_refusal"]["context_deterministic"] is False
assert cases[0]["off"]["context_highs_options"] is None
assert cases[0]["on_fast_refusal"]["context_highs_options"] is None
assert cases[1]["off"]["context_deterministic"] is True
assert cases[1]["on_fast_refusal"]["context_deterministic"] is False
assert cases[1]["off"]["context_highs_options"] == [("output_flag", False)]
assert cases[1]["on_fast_refusal"]["context_highs_options"] is None
artifact = {
    "candidate": "afc3234cb8615c9b0d3f06a936f331dda359a23e",
    "no_solver_calls": True,
    "scope": "Actual scope decorators and helper, continuous model, recording solver-body stub.",
    "cases": cases,
    "source_hashes": {
        str(Path(module.__file__)): hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()
        for module in (solver, binary_aliases)
    },
    "causal_limit": (
        "The benchmark harness uses model.solve(time_limit=time_limit, threads=1), "
        "with deterministic=False and highs_options=None. The demonstrated explicit-option "
        "bug therefore does not establish the cause of its outside-cohort regressions."
    ),
}
(root / "native-refusal-arguments.json").write_text(json.dumps(artifact, indent=2, sort_keys=True) + "\n")
print(json.dumps(artifact, indent=2, sort_keys=True))
