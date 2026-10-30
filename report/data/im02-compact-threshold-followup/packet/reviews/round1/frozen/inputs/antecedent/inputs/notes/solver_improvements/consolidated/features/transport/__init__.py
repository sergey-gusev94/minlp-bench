"""Optional exact transport/Monge compiler; no defaults or NL reader installed."""
import math
import time
from .model import Source, Row, Refusal, Work, evaluate
from .compiler import compile_plan, verify_plan, compile_model, center, metric, monge
from .hall import projection, verify_projection, admits

__all__ = ('Source', 'Row', 'Refusal', 'evaluate', 'compile_plan', 'verify_plan',
           'compile_model', 'center', 'metric', 'monge', 'projection',
           'verify_projection', 'admits', 'build_scip', 'build_discopt',
           'read_scip', 'read_discopt')


def build_scip(*args, **kwargs):
    from .native import build_scip as build
    return build(*args, **kwargs)


def build_discopt(*args, **kwargs):
    from .native import build_discopt as build
    return build(*args, **kwargs)


def _read_public(path, consumer, *, enabled, form, budget, deadline):
    # This clock precedes lazy imports. A sampled caller duration alone cannot
    # preserve its earlier O/D; callers pass that absolute cap explicitly.
    started = time.perf_counter()
    if type(enabled) is not bool or type(budget) not in (int, float) or not math.isfinite(budget) or budget <= 0:
        raise ValueError('boolean enabled and positive finite preprocessing budget required')
    if deadline is not None and (type(deadline) not in (int, float) or not math.isfinite(deadline)):
        raise ValueError('finite absolute reader deadline required')
    cap = started + budget
    if deadline is not None:
        cap = min(cap, deadline)
    if not math.isfinite(cap):
        raise ValueError('finite absolute reader deadline required')
    work = Work(cap)
    work.check()
    from .admission import _read
    work.check()
    result = _read(path, consumer, enabled=enabled, form=form, deadline=cap, started=started)
    try:
        work.check()
    except BaseException:
        result.close()
        raise
    return result


def read_scip(path, *, enabled=False, form='monge', budget=.5, deadline=None):
    return _read_public(path, 'scip', enabled=enabled, form=form, budget=budget, deadline=deadline)


def read_discopt(path, *, enabled=False, form='monge', budget=.5, deadline=None):
    return _read_public(path, 'discopt', enabled=enabled, form=form, budget=budget, deadline=deadline)
