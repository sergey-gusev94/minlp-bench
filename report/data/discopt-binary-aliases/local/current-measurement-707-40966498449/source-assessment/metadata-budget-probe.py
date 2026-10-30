"""Source bindings and pure result-metadata probes; never invokes a solver."""

import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from discopt import solver
from discopt.modeling.core import SolveResult
from discopt.solvers import binary_aliases

root = Path(__file__).resolve().parent
repo = Path('/home/sgusev/worktrees/minlp-discopt-binary-aliases')
paths = {
    'helper': repo / 'python/discopt/solvers/binary_aliases.py',
    'solver': repo / 'python/discopt/solver.py',
    'model_core': repo / 'python/discopt/modeling/core.py',
    'run': Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-binary-aliases/40966498449/run.json'),
    'raw_results': Path('/home/sgusev/work/minlp-campaign/downloads/40966498449/bench-40966498449/results.jsonl'),
    'independent_nontiming_audit': root / 'metadata-nontiming-source-audit.json',
}
original = object()
fingerprint = ('preserved-original-stamp',)
point = {'x': [0.0]}
result = SolveResult(
    'feasible', objective=1.0, bound=0.0, gap=1.0, x=point,
    wall_time=59.9, node_count=7, mip_count=2, root_time=5.0,
    rust_time=20.0, python_time=39.9, pounce_time=18.0, jax_time=4.0,
    gap_certified=False, bound_valid=True, bound_source='bnb_tree',
)
result._problem_fingerprint = fingerprint
unchanged_fields = ('status', 'objective', 'bound', 'gap', 'gap_certified', 'bound_valid', 'bound_source', 'node_count', 'mip_count', 'root_time')
before = {name: getattr(result, name) for name in unchanged_fields}
with patch.object(binary_aliases.time, 'perf_counter', return_value=60.1):
    finished = binary_aliases._finish(
        result, 0.0, [result], {'binary_aliases/activated': 0}, original,
        changed_model=False,
    )
after = {name: getattr(finished, name) for name in unchanged_fields}
assert before == after
assert finished.x is point and finished._problem_fingerprint is fingerprint
assert finished._model is original
assert finished.rust_time + finished.python_time == finished.wall_time

assessment = {
    'candidate': '707e35972e940c53ed439eb907aa02fabc95d846',
    'scope': 'Read-only current-source metadata and downstream-budget diagnosis. No aggregate benchmark analysis, solver calls, source edits, server actions or speed claim.',
    'source_hashes': {name: {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()} for name, path in paths.items()},
    'bounded_verdict': 'No remaining metadata-driven feedback into ordinary solving was found after a no-plan return. This does not explain the measured outside-exposure losses and does not exclude ordinary elapsed-time or system-load variation.',
    'known_fixed_issues': {
        'keyword_context_loss': 'Current ordinary_call preserves the original call shape and changes only model/time/node/extension values (helper805-825). This is not an open finding.',
        'duplicate_no_plan_fingerprint': 'Current _finish recomputes the original fingerprint only when changed_model=True (helper760-767). No-plan returns use False.',
    },
    'wall_and_budget_consumers': [
        {'source': 'modeling/core.py:10808-10811,10863,10883-10910', 'finding': 'Primary remaining time is computed from actual perf_counter elapsed before solve_model. The alias helper separately deducts its own actual preparation elapsed before the ordinary call; result.wall_time is not this allocation input.'},
        {'source': 'modeling/core.py:11014-11017', 'finding': 'The no-incumbent LP-spatial fallback gate uses reserved budget, status/certificate and missing objective. No-plan _finish changes none of those fields.'},
        {'source': 'modeling/core.py:11025-11040', 'finding': 'Fallback budget is max(0,time_limit-(perf_counter()-_t_solve0)), not time_limit-result.wall_time. Changing reported wall_time alone cannot change this budget.'},
        {'source': 'modeling/core.py:10975-10978,11194-11201', 'finding': 'Reported timing fields are incremented for convex-kernel and fallback work. These timing-field reads are accounting operations, not work dispatch.'},
        {'source': 'modeling/core.py:11231-11305,11344-11394', 'finding': 'Declined-kernel incumbent/bound adoption compares objective, bound, validity and certification. Helper no-plan metadata does not change those inputs.'},
        {'source': 'modeling/core.py:6209-6220', 'finding': 'Post-solve absolute gap tolerance reads _judged_gap_tolerances, otherwise the caller tolerance. It does not read modified timing/node/model fields.'},
    ],
    'nontiming_consumers': [
        {'source': 'modeling/core.py:11149', 'finding': 'Known integer node count is preserved by the single-phase helper finish. Model.solve only adds the LP-spatial tally after that engine has already run.'},
        {'source': 'modeling/core.py:11397,11419-11489', 'finding': 'Model.solve assigns result._model=self before final incumbent/certificate guards and derived result methods. The helper earlier assigns the same original model; no earlier consumer of result._model was found.'},
        {'source': 'modeling/core.py:11764-11791', 'finding': 'Fingerprint and last-result storage serve later sensitivity/reference handling and occur after ordinary solving. No-plan helper preserves the existing stamp; these do not allocate or seed more solving in the current call.'},
        {'source': 'Model.solve full-method AST, independent metadata-nontiming-source-audit.json', 'finding': 'No post-primary reads of root_time or mip_count; no fingerprint read or _model read before the ordinary assignment. No timing diagnostic subset is used to choose adoption or a native pair.'},
    ],
    'bounded_exception': {
        'source': 'modeling/core.py:4621-4659; solver.py:4866-4877',
        'finding': 'When an exit-gate-refused incumbent remains unrepaired, withdrawal selects the final resource label using result.wall_time and node_count. A more complete wall may change unknown to time_limit at the threshold. The refusal/repair decision has already been made; this cannot launch work, alter a bound, or explain a weaker search bound.',
        'constructed_label_probe': {
            'ordinary_inner_wall_59_9_limit_60_nodes_7_limit_100': solver._status_without_incumbent(59.9, 60.0, 7, 100),
            'whole_wrapper_wall_60_1_limit_60_nodes_7_limit_100': solver._status_without_incumbent(60.1, 60.0, 7, 100),
        },
        'actual_run_applicability': 'Not established; this is a constructed status-label boundary, not an observed regression attribution.',
    },
    'pure_finish_probe': {
        'before': before, 'after': after,
        'point_identity_preserved': finished.x is point,
        'fingerprint_identity_preserved': finished._problem_fingerprint is fingerprint,
        'original_model_attached': finished._model is original,
        'whole_wall': finished.wall_time,
        'rust_plus_python': finished.rust_time + finished.python_time,
    },
    'no_solver_calls': True,
    'no_source_edits': True,
    'no_server_actions': True,
}
(root / 'metadata-budget-source-assessment.json').write_text(json.dumps(assessment, indent=2, sort_keys=True) + '\n')
print(json.dumps(assessment, indent=2, sort_keys=True))
