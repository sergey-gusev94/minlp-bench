"""Fresh private construction/readback, with one checked absolute deadline.

No solver is imported until explicitly requested. Cleanup is permitted after a
refusal/expiry; no later native construction, getter or solve is started then.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import math
import time
from .compiler import compile_model, compile_plan
from .model import Refusal, Row, Source, Work, polynomial


class _CleanupFailure(Refusal):
    """No fallback is safe after uncertain private native release."""


def _work(deadline):
    if type(deadline) not in (int, float) or not math.isfinite(deadline):
        raise Refusal('finite absolute native deadline required')
    work = Work(deadline)
    work.check()
    return work


def _get(work, obj, name):
    work.check()
    return getattr(obj, name)


def _call(work, obj, method_name, *args, **kwargs):
    method = _get(work, obj, method_name)
    work.check()
    return method(*args, **kwargs)


def exact_float(value):
    if type(value) is not F:
        raise Refusal('noncanonical exact native coefficient')
    try:
        native = float(value)
    except OverflowError as exc:
        raise Refusal('coefficient outside binary64') from exc
    if not math.isfinite(native) or F(native) != value:
        raise Refusal('coefficient not exactly binary64 representable')
    return native


def preflight(target, *, deadline):
    work = _work(deadline)
    for _, value in target.objective:
        work.check(); exact_float(value)
    for row in target.rows:
        for _, value in row.polynomial:
            work.check(); exact_float(value)
        work.check(); exact_float(-dict(row.polynomial).get((), F(0)))
    work.check()


def _expression(poly, variables, work, *, constant=True):
    work.check()
    expression = 0 * variables[0]
    for monomial, value in poly:
        work.check()
        if not monomial and not constant:
            continue
        term = exact_float(value)
        for index in monomial:
            work.check(); term = term * variables[index]
        work.check(); expression = expression + term
    work.check()
    return expression


def _constraint(expression, sense, rhs, work):
    work.check()
    return expression == rhs if sense == '==' else expression <= rhs if sense == '<=' else expression >= rhs


def _residual(poly, rhs, n):
    return polynomial([*poly.items(), ((), -rhs)], n)


def _row_key(row):
    # The selected Discopt DSL stores lhs>=rhs as rhs-lhs<=0. Compare
    # coefficient-by-coefficient exact negation, never sense reversal alone.
    return Row('<=', tuple((mon, -value) for mon, value in row.polynomial)) if row.sense == '>=' else row


def _check_rows(expected, actual):
    if len(expected) != len(actual):
        raise Refusal('stored native row count changed')
    for a, b in zip(expected, actual):
        if _row_key(a) != _row_key(b):
            raise Refusal('stored native affine/nonlinear row semantics changed')


def _discopt_readback(model, target, deadline):
    work = _work(deadline)
    from discopt.modeling.core import ObjectiveSense
    from discopt._relax.exact_polynomial import parse_expression
    work.check()
    variables = _get(work, model, '_variables')
    objective = _get(work, model, '_objective')
    names = tuple(_get(work, v, 'name') for v in variables)
    if (len(variables) != len(target.names) or names != target.names
            or _get(work, objective, 'sense') != ObjectiveSense.MINIMIZE
            or _get(work, model, '_parameters') or _call(work, model, '_num_builder_constraint_rows')
            or _get(work, model, '_complementarities') or _get(work, model, '_gdp_factory_disjunctions')
            or _get(work, model, '_gdp_factory_disjuncts')):
        raise Refusal('stored Discopt source envelope changed')
    for index, variable in enumerate(variables):
        kind = _get(work, _get(work, variable, 'var_type'), 'value')
        lower, upper = _get(work, variable, 'lb'), _get(work, variable, 'ub')
        work.check(); lower = F(float(lower))
        work.check(); upper = F(float(upper))
        if (kind != ('binary' if index < target.binary_count else 'continuous')
                or _get(work, variable, 'shape') != () or _get(work, variable, 'model') is not model
                or _get(work, variable, '_index') != index or lower != 0 or upper != 1):
            raise Refusal('stored Discopt variable order/domain changed')
    def parse(expression):
        work.check()
        result = parse_expression(model, expression, lambda: time.perf_counter() >= deadline,
                                  max_terms=65536, max_nodes=65536, max_work=1_000_000,
                                  flatten_additions=True)
        work.check()
        return polynomial(result, len(variables))
    if parse(_get(work, objective, 'expression')) != target.objective:
        raise Refusal('stored Discopt objective differs from exact target')
    actual = []
    for row in _get(work, model, '_constraints'):
        rhs = _get(work, row, 'rhs')
        if type(rhs) not in (int, float) or rhs != 0:
            raise Refusal('Discopt row must be a stored zero residual')
        actual.append(Row(_get(work, row, 'sense'), parse(_get(work, row, 'body'))))
    work.check(); _check_rows(target.rows, actual); work.check()


def _scip_readback(model, target, deadline):
    work = _work(deadline)
    from scip_poly.reader import Parser, Work as ReaderWork
    work.check()
    reader_work = ReaderWork(deadline-time.perf_counter(), max_operations=1_000_000)
    reader_work.deadline = deadline
    variables = _call(work, model, 'getVars', transformed=False)
    epigraph = any(len(mon) == 2 for mon, _ in target.objective)
    names = target.names + (('_transport_objective',) if epigraph else ())
    byname = {_get(work, v, 'name'): v for v in variables}
    if len(variables) != len(names) or len(byname) != len(names) or set(byname) != set(names):
        raise Refusal('stored SCIP variable names changed')
    variables = [byname[name] for name in names]
    for i, variable in enumerate(variables):
        kind = _call(work, variable, 'vtype')
        lower = _call(work, variable, 'getLbOriginal')
        upper = _call(work, variable, 'getUbOriginal')
        if i == len(target.names):
            if (kind != 'CONTINUOUS' or _call(work, variable, 'isIntegral')
                    or not _call(work, model, 'isInfinity', -lower)
                    or not _call(work, model, 'isInfinity', upper)):
                raise Refusal('objective epigraph domain changed')
        elif ((kind != ('BINARY' if i < target.binary_count else 'CONTINUOUS')
               and not (i < target.binary_count and kind == 'INTEGER'))
              or F(lower) != 0 or F(upper) != 1):
            raise Refusal('stored SCIP variable domain changed')
    if (_call(work, model, 'getObjectiveSense') != 'minimize'
            or _call(work, model, 'getParam', 'constraints/countsols/active')):
        raise Refusal('ordinary minimization required')
    expected_objective = {mon: value for mon, value in target.objective if len(mon) <= 1}
    if epigraph:
        expected_objective[(len(target.names),)] = F(1)
    actual_objective = {(): F(_call(work, model, 'getObjoffset', original=True))}
    for i, variable in enumerate(variables):
        value = _call(work, variable, 'getObj')
        if value:
            actual_objective[(i,)] = F(value)
    if polynomial(actual_objective, len(names)) != polynomial(expected_objective, len(names)):
        raise Refusal('stored SCIP objective/offset changed')
    work.check()
    parser = Parser(model, variables, reader_work, max_terms=65536, max_nodes=65536, stream_sums=True)
    expected = list(target.rows)
    if epigraph:
        expected.append(Row('<=', polynomial([*((mon, value) for mon, value in target.objective if len(mon) == 2),
                                                  ((len(target.names),), F(-1))], len(names))))
    constraints = _call(work, model, 'getConss', transformed=False)
    byname = {_get(work, c, 'name'): c for c in constraints}
    row_names = tuple('_transport_row_' + str(i) for i in range(len(target.rows))) + (('_transport_epigraph',) if epigraph else ())
    if len(constraints) != len(row_names) or set(byname) != set(row_names):
        raise Refusal('stored SCIP source/lift row identities changed')
    actual = []
    for name in row_names:
        constraint = byname[name]
        if (not _call(work, constraint, 'isOriginal') or _call(work, constraint, 'isLocal')
                or _call(work, constraint, 'isModifiable') or not _call(work, constraint, 'isChecked')
                or not _call(work, constraint, 'isEnforced')):
            raise Refusal('SCIP constraint lifecycle scope')
        poly, lo, hi = _call(work, parser, 'row', constraint)
        lo_inf = _call(work, model, 'isInfinity', abs(lo))
        hi_inf = _call(work, model, 'isInfinity', abs(hi))
        if not lo_inf and not hi_inf and lo == hi:
            actual.append(Row('==', _residual(poly, F(hi), len(names))))
        elif lo_inf and lo < 0 and not hi_inf:
            actual.append(Row('<=', _residual(poly, F(hi), len(names))))
        elif hi_inf and hi > 0 and not lo_inf:
            actual.append(Row('>=', _residual(poly, F(lo), len(names))))
        else:
            raise Refusal('unexpected native ranged/free row')
    work.check(); _check_rows(expected, actual); work.check()


@dataclass(frozen=True)
class Build:
    status: str
    reason: str
    handle: object = None


def _discard(model, consumer):
    # Cleanup is the only native action allowed after the deadline has expired.
    if model is not None and consumer == 'scip':
        try:
            model.freeProb()
        except Exception as exc:
            raise _CleanupFailure('private native model cleanup failed') from exc


class Native:
    """Single-solve owner. Deadlines are absolute, never renewed after expiry."""
    def __init__(self, model, consumer, source, plan, target, started, *, deadline, raw_authority=None):
        _work(deadline)
        self.model, self.consumer = model, consumer
        self.source, self.plan, self.target, self.started = source, plan, target, started
        self.deadline, self._raw_authority = deadline, raw_authority
        self._closed, self._solve_started = False, False

    def _live(self, deadline=None):
        if self._closed or self.model is None:
            raise Refusal('native owner is closed')
        if deadline is not None:
            _work(deadline)
        return _work(self.deadline if deadline is None else min(self.deadline, deadline))

    def revalidate(self, *, deadline=None):
        try:
            work = self._live(deadline)
            if self._raw_authority is not None:
                self._raw_authority.revalidate(deadline=work.deadline)
            work.check()
            if compile_model(self.source, self.plan, deadline=work.deadline) != self.target:
                raise Refusal('native owner target changed')
            check = _scip_readback if self.consumer == 'scip' else _discopt_readback
            work.check(); check(self.model, self.target, work.deadline)
            if self._raw_authority is not None:
                self._raw_authority.revalidate(deadline=work.deadline)
            work.check()
        except Exception:
            self.close()
            raise

    def close(self):
        if not self._closed:
            self._closed = True
            model, self.model = self.model, None
            self._raw_authority = None
            _discard(model, self.consumer)

    def __enter__(self):
        try:
            self._live()
        except Exception:
            self.close(); raise
        return self

    def __exit__(self, *unused):
        self.close()

    def solve(self, *, time_limit=10., threads=1):
        try:
            return self._solve(time_limit=time_limit, threads=threads)
        except BaseException:
            self.close(); raise

    def _solve(self, *, time_limit, threads):
        self._live()  # Do not revive an already expired owner with a new limit.
        if self._solve_started:
            raise Refusal('native owner supports one solve only')
        if type(time_limit) not in (int, float) or not math.isfinite(time_limit) or time_limit <= 0 or type(threads) is not int or threads != 1:
            raise Refusal('positive complete time limit and one thread required')
        self._live()
        self.deadline = self.started + time_limit
        self._solve_started = True
        work = _work(self.deadline)
        self.revalidate(deadline=self.deadline)
        raw, result, objective, bound = None, None, None, None
        bound_valid = False
        if self.consumer == 'scip':
            _call(work, self.model, 'setIntParam', 'parallel/maxnthreads', 1)
            # Recompute at the solve boundary, after parameter calls/readback.
            work.check()
            _call(work, self.model, 'setRealParam', 'limits/time', self.deadline-time.perf_counter())
            work.check()
            _call(work, self.model, 'optimize')
            status = str(_call(work, self.model, 'getStatus'))
            bound = _call(work, self.model, 'getDualbound')
            bound_valid = math.isfinite(bound) and not _call(work, self.model, 'isInfinity', abs(bound))
            if not bound_valid:
                bound = None
            if _call(work, self.model, 'getNSols'):
                objective = _call(work, self.model, 'getObjVal')
                variables = _call(work, self.model, 'getVars', transformed=False)
                byname = {_get(work, v, 'name'): v for v in variables}
                raw = tuple(float(_call(work, self.model, 'getVal', byname[name])) for name in self.source.names)
        else:
            work.check()
            result = _call(work, self.model, 'solve', time_limit=self.deadline-time.perf_counter(), threads=1)
            status = str(_get(work, result, 'status'))
            objective = _get(work, result, 'objective')
            bound = _get(work, result, 'bound') if _get(work, result, 'bound_valid') else None
            bound_valid = bound is not None and math.isfinite(bound)
            if not bound_valid:
                bound = None
            point = _get(work, result, 'x')
            if point:
                raw = tuple(float(point[name]) for name in self.source.names)
            for name in ('constraint_duals', 'bound_duals_lower', 'bound_duals_upper', 'kkt', 'solve_report', 'infeasibility_certificate'):
                if _get(work, result, name) is not None:
                    work.check(); setattr(result, name, None)
        self.revalidate(deadline=self.deadline)  # No fresh postsolve allowance.
        rounded, residuals = None, None
        if raw is not None and all(math.isfinite(value) for value in raw):
            work.check()
            try:
                residuals = self.source.residuals(tuple(F(value) for value in raw))
            except Refusal as exc:
                residuals = {'refusal': str(exc)}
            work.check()
            point = tuple(F(round(value)) for value in raw)
            try:
                value = self.source.check_point(point)
                rounded = {'point': point, 'objective': value, 'authority': 'exact_source_feasible_rounded_assignment'}
            except Refusal:
                pass
        if self._raw_authority is not None:
            self._raw_authority.revalidate(deadline=self.deadline)
        work.check()
        return {'native_status': status, 'native_result': result, 'raw_original_point': raw,
                'native_objective': objective, 'native_dual_bound': bound,
                'native_bound_valid': bound_valid,
                'raw_source_residuals': residuals, 'rounded_source_assignment': rounded,
                'original_columns': self.source.names,
                'source_authority': 'verified_raw_model' if self._raw_authority is not None else 'declared_exact_problem',
                'source_signature': self.source.signature, 'complete_seconds': time.perf_counter()-self.started,
                'scope': 'Numerical native solve; no exact global optimum or dual certificate claimed.'}


def _build(source, consumer, *, form, deadline, plan):
    started, model = time.perf_counter(), None
    try:
        work = _work(deadline)
        if type(source) is not Source:
            raise Refusal('explicit declared Source required; NL needs exact source admission')
        plan = compile_plan(source, form=form, deadline=deadline) if plan is None else plan
        if plan.form != form:
            raise Refusal('plan form and requested form differ')
        target = compile_model(source, plan, deadline=deadline)
        preflight(target, deadline=deadline)
        if '_transport_objective' in target.names and any(len(mon) == 2 for mon, _ in target.objective):
            raise Refusal('objective auxiliary name collision')
        if consumer == 'scip':
            work.check()
            from scip_runtime import new_model
            work.check(); model = new_model()
            _call(work, model, 'hideOutput')
            variables = []
            for i, name in enumerate(target.names):
                variables.append(_call(work, model, 'addVar', name,
                    vtype='B' if i < target.binary_count else 'C', lb=0, ub=1))
            for i, row in enumerate(target.rows):
                expr = _expression(row.polynomial, variables, work, constant=False)
                work.check(); rhs = exact_float(-dict(row.polynomial).get((), F(0)))
                constraint = _constraint(expr, row.sense, rhs, work)
                _call(work, model, 'addCons', constraint, name='_transport_row_' + str(i))
            linear = tuple((mon, value) for mon, value in target.objective if len(mon) <= 1)
            pairs = tuple((mon, value) for mon, value in target.objective if len(mon) == 2)
            expression = _expression(linear, variables, work)
            if pairs:
                infinity = _call(work, model, 'infinity')
                auxiliary = _call(work, model, 'addVar', '_transport_objective', vtype='C', lb=-infinity, ub=infinity)
                constraint = _constraint(_expression(pairs, variables, work), '<=', auxiliary, work)
                _call(work, model, 'addCons', constraint, name='_transport_epigraph')
                work.check(); expression = expression + auxiliary
            _call(work, model, 'setObjective', expression, 'minimize')
            _scip_readback(model, target, deadline)
        else:
            work.check()
            import discopt.modeling as dm
            model = _call(work, dm, 'Model', 'transport_private')
            variables = []
            for i, name in enumerate(target.names):
                variables.append(_call(work, model, 'binary', name) if i < target.binary_count
                                 else _call(work, model, 'continuous', name, lb=0, ub=1))
            for row in target.rows:
                expression = _expression(row.polynomial, variables, work, constant=False)
                work.check(); rhs = exact_float(-dict(row.polynomial).get((), F(0)))
                _call(work, model, 'subject_to', _constraint(expression, row.sense, rhs, work))
            _call(work, model, 'minimize', _expression(target.objective, variables, work))
            _discopt_readback(model, target, deadline)
        work.check(); source.revalidate(); work.check()
        return Build(plan.status, 'exact source plan and final stored model checked',
                     Native(model, consumer, source, plan, target, started, deadline=deadline))
    except Exception as exc:
        _discard(model, consumer)
        return Build('declined', type(exc).__name__ + ': ' + str(exc))
    except BaseException:
        _discard(model, consumer); raise


def build_scip(source, *, form='monge', deadline=None, plan=None):
    return _build(source, 'scip', form=form, deadline=deadline, plan=plan)


def build_discopt(source, *, form='monge', deadline=None, plan=None):
    return _build(source, 'discopt', form=form, deadline=deadline, plan=plan)
