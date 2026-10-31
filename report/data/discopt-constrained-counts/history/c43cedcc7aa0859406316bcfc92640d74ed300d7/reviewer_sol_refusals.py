"""Independent source and publication challenges for the reviewed commit."""
import importlib.util
import time
import numpy as np
from discopt.modeling.core import BinaryOp, Constant, ObjectiveSense
from discopt.solvers import constrained_counts as cc

spec = importlib.util.spec_from_file_location('review_build', '/home/sgusev/worktrees/minlp-discopt-constrained-counts/python/tests/test_constrained_counts.py')
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)

def solve(m):
    return cc.solve_constrained_counts(m, started=time.perf_counter(), deadline=time.perf_counter()+10)

refusals = 0
for mode in ('nonliteral_division', 'nonliteral_power', 'nan', 'infinity', 'tiny_literal', 'big_coefficient', 'cubic_cancelled', 'hidden_function', 'shaped', 'cycle'):
    m, x, _, _ = fixtures.build()
    if mode == 'nonliteral_division':
        hidden = BinaryOp('/', Constant(1), BinaryOp('+', Constant(1), Constant(1)))
    elif mode == 'nonliteral_power':
        hidden = BinaryOp('**', x[0,0], BinaryOp('+', Constant(1), Constant(1)))
    elif mode in ('nan', 'infinity', 'tiny_literal', 'big_coefficient'):
        hidden = Constant({'nan': float('nan'), 'infinity': float('inf'), 'tiny_literal': 2.0**-600, 'big_coefficient': 2.0**600}[mode])
    elif mode == 'cubic_cancelled':
        cubic = BinaryOp('*', BinaryOp('*', x[0,0], x[1,0]), x[2,0])
        hidden = BinaryOp('-', cubic, cubic)
    elif mode == 'hidden_function':
        hidden = BinaryOp('*', Constant(0), fixtures.dm.sin(x[0,0]))
    elif mode == 'shaped':
        hidden = Constant(np.array([0.0]))
    else:
        hidden = BinaryOp('+', x[0,0], Constant(0))
        hidden.left = hidden
    m._objective.expression = BinaryOp('+', m._objective.expression, hidden)
    assert solve(m) is None, mode
    refusals += 1

for attr in cc._ADDITIONAL_SEMANTICS:
    m, _, _, _ = fixtures.build()
    setattr(m, attr, [object()])
    assert solve(m) is None, attr
    refusals += 1

original_search = cc._best_counts
for mode in ('literal', 'name', 'column_list', 'row_append', 'row_rhs', 'sense'):
    m, x, _, _ = fixtures.build()
    def mutate(*args):
        result = original_search(*args)
        if mode == 'literal':
            # Change a retained literal in the already audited objective DAG.
            nodes = list(args[0].nodes.values())
            literal = next(node for node, sig in nodes if type(node) is Constant and float(node.value) == 7)
            literal.value[...] = 8
        elif mode == 'name':
            x[0,0].name = 'changed_name'
        elif mode == 'column_list':
            m._variables.reverse()
        elif mode == 'row_append':
            m.subject_to(x[0,0] >= 0)
        elif mode == 'row_rhs':
            m._constraints[0].rhs = 1
        else:
            m._objective.sense = ObjectiveSense.MAXIMIZE
        return result
    cc._best_counts = mutate
    try:
        assert solve(m) is None, mode
    finally:
        cc._best_counts = original_search
    refusals += 1
print(f'{refusals} independent refusal/publication challenges passed')
