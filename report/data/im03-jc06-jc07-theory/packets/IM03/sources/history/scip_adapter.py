"""Fresh owned SCIP NL solves with optional exact binary box bounds.

Use the pinned consolidated/scip/python launcher. No solver imports occur at
module import. The root row uses SCIP's original objective, before presolve.
Conditional transformed-node publication is deliberately unsupported.
"""
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import hashlib
import math
import time
from .oracle_factory import KINDS


MODES = ("off", "dormant", "recompute", "reuse")
ROOT_METHODS = ("structural", "count-assignment", "energy", "network", "resource-band")


class _UnsafePublication(RuntimeError):
    """Ownership or mutation safety is unknown; discard the owned model."""


@dataclass(frozen=True)
class _PreparedSeed:
    entries: tuple
    objective: Fraction


def _options(mode, time_limit, oracle_budget, seed):
    if mode not in MODES:
        raise ValueError("mode must be off, dormant, recompute or reuse")
    for name, value in (("time_limit", time_limit), ("oracle_budget", oracle_budget)):
        if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
            raise ValueError(name + " must be finite and positive")
    if type(seed) is not int or not 0 <= seed <= 2147483647:
        raise ValueError("seed must be an integer in [0, 2147483647]")


def _check_deadline(deadline):
    if time.perf_counter() >= deadline:
        raise TimeoutError("complete optional setup allowance exhausted")


class _NativeReads:
    """One inherited phase clock for fallible reads, never mutation/cleanup."""
    def __init__(self, deadline):
        self.deadline = deadline

    def check(self):
        _check_deadline(self.deadline)

    def __call__(self, method, *args, **kwargs):
        self.check()
        value = method(*args, **kwargs)
        self.check()
        return value

    def attribute(self, target, name):
        return self(getattr, target, name)

    def view(self, target):
        return _ParserReadView(target, self)


class _ParserReadView:
    """Gate the pinned read-only Parser's native model/row/variable/ABI calls.

    Raw arguments and pointer values keep the existing coordinate/ABI mapping.
    Only returned linear-row variables need views for Parser's own ptr reads.
    No producer globals, native objects or shared library bindings are edited.
    """
    _getters = frozenset((
        "ptr", "getMajorVersion", "getMinorVersion", "getTechVersion", "to_ptr",
        "isModifiable", "isLocal", "isChecked", "isEnforced",
        "getConsVars", "getConsVals", "getLhs", "getRhs",
        "SCIPconsGetHdlr", "SCIPexprGetHdlr", "SCIPgetExprNonlinear", "SCIPgetVarExprVar",
        "SCIPconshdlrGetName", "SCIPexprhdlrGetName", "SCIPexprGetNChildren", "SCIPexprGetChildren",
        "SCIPgetCoefsExprSum", "SCIPgetLhsNonlinear", "SCIPgetRhsNonlinear",
        "SCIPgetConstantExprSum", "SCIPgetCoefExprProduct", "SCIPgetExponentExprPow", "SCIPgetValueExprValue",
    ))

    def __init__(self, target, reads):
        self._target, self._reads = target, reads

    def __getattr__(self, name):
        if name not in self._getters:
            raise AttributeError("outside pinned Parser read surface: " + name)
        method = self._reads.attribute(self._target, name)
        def call(*args, **kwargs):
            raw = lambda x: x._target if isinstance(x, _ParserReadView) else x
            value = self._reads(method, *(raw(x) for x in args),
                                **{k: raw(v) for k, v in kwargs.items()})
            if name == "getConsVars" and value is not None:
                return [self._reads.view(v) for v in value]
            return value
        return call


def _deadlines(started, time_limit, oracle_budget, public_deadline, optional_deadline):
    for name, value in (("public_deadline", public_deadline), ("optional_deadline", optional_deadline)):
        if value is None:
            continue
        valid = type(value) in (int, float)
        if valid:
            try:
                valid = math.isfinite(value) and value > 0
            except OverflowError:
                valid = False
        if not valid:
            raise ValueError(name + " must be None or a finite positive builtin int/float")
    total = started + time_limit
    if public_deadline is not None:
        total = min(total, public_deadline)
    optional = min(total, started + oracle_budget)
    if optional_deadline is not None:
        optional = min(optional, optional_deadline)
    return total, optional


def _identity(path, deadline):
    """Bind both readers to the NL and available column/row sidecar bytes."""
    result = {}
    for item in (path, path.with_suffix(".col"), path.with_suffix(".row")):
        _check_deadline(deadline)
        if item != path and not item.exists():
            result[item.suffix] = None
            continue
        digest = hashlib.sha256()
        with item.open("rb") as stream:
            while True:
                _check_deadline(deadline)
                chunk = stream.read(65536)
                if not chunk:
                    break
                digest.update(chunk)
        result[item.suffix] = digest.hexdigest()
    return result


def _guard(path, identity, source_model, source, deadline):
    if _identity(path, deadline) != identity:
        raise ValueError("NL or sidecar bytes changed between readers and publication")
    if source.revalidate(source_model, deadline=deadline) is False:
        raise ValueError("captured original source changed")
    _check_deadline(deadline)




def _method_options(root_method, oracle_kind):
    if root_method not in ROOT_METHODS:
        raise ValueError("root_method must be one of " + ", ".join(ROOT_METHODS))
    if root_method != "structural" and oracle_kind != "exact":
        raise ValueError("oracle_kind applies only to root_method='structural'")


def _prepared_context(source, result, deadline):
    from .binary_oracle import OracleResult
    context = source.make_context(deadline=deadline)
    if (type(result) is not OracleResult or type(result.bound) is not Fraction
            or result.source_signature != source.signature
            or result.source_domains != source.domains or result.domains != source.domains
            or result.objective_relation != context.objective_relation
            or result.bound_scope != "source_feasible"
            or result.coverage != "complete_query_domain" or result.completion_status != "complete"
            or result.exact_polynomial_optimum is not False):
        raise ValueError("prepared ROOT source/scope/coverage or constrained exactness mismatch")
    return dict(source_signature=result.source_signature, source_domains=result.source_domains,
        domains=result.domains, bound_scope=result.bound_scope,
        objective_relation=result.objective_relation, coverage=result.coverage,
        producer_completion_status=result.completion_status,
        support_completion_status="not_applicable_root_only", point_authority=result.point_authority,
        exact_polynomial_optimum=False)


def _owner_root(source, root_method, mode, deadline, evidence):
    """Prepare portable ROOT data; existing publishers own every native mutation."""
    evidence.update(support_rows_omitted_reason="selected owner provides ROOT only; no conditional one-bit query API",
        queries=0, query_count_status="no structural conditional queries; owner work counted separately",
        owner_import_attempted=False, owner_prepare_attempted=False, owner_prepare_completed=False,
        owner_rechecks_attempted=0, owner_rechecks_completed=0,
        reuse_policy="not_applicable_root_only", producer_interface="prepared_root",
        effective_oracle_kind=None, conditional_query_api=False)
    began = time.perf_counter()
    try:
        _check_deadline(deadline)
        evidence["owner_import_attempted"] = True
        if root_method == "count-assignment":
            import count_assignment_handoff as owner
        elif root_method == "resource-band":
            import resource_band_handoff as owner
        else:
            from energy_oracles import handoff as owner
    finally:
        evidence["owner_import_seconds"] = time.perf_counter()-began
    if mode == "dormant":
        evidence["owner_status"] = "dormant_no_recognition_only_api"
        return None, None
    began = time.perf_counter()
    try:
        _check_deadline(deadline)
        evidence["owner_prepare_attempted"] = True
        if root_method in ("count-assignment", "resource-band"):
            prepared = owner.prepare(source, enabled=True, deadline=deadline)
        else:
            prepared = owner.prepare(source, method=root_method, enabled=True, deadline=deadline)
        _check_deadline(deadline)
        result = prepared.portable_result
        evidence["query_context"] = _prepared_context(source, result, deadline)
        evidence["owner_prepare_completed"] = True
        evidence["owner_status"] = "prepared_not_published"
    except ValueError as exc:
        evidence["owner_refusal"] = dict(phase="prepare", type=type(exc).__name__, reason=str(exc))
        raise
    finally:
        evidence["owner_prepare_seconds"] = time.perf_counter()-began

    def recheck():
        began = time.perf_counter()
        evidence["owner_rechecks_attempted"] += 1
        try:
            _check_deadline(deadline)
            fresh = owner.recheck_for_owner(source, prepared, deadline=deadline)
            _check_deadline(deadline)
            context = _prepared_context(source, fresh, deadline)
            if (context != evidence["query_context"] or fresh.bound != result.bound
                    or fresh.point != result.point or fresh.candidate_value != result.candidate_value):
                raise ValueError("owner recheck changed prepared ROOT data")
            evidence["owner_rechecks_completed"] += 1
            evidence["owner_status"] = "independently_rechecked"
        except ValueError as exc:
            evidence["owner_refusal"] = dict(phase="recheck", type=type(exc).__name__, reason=str(exc))
            raise
        finally:
            evidence["owner_recheck_seconds"] = evidence.get("owner_recheck_seconds", 0.)+time.perf_counter()-began
    return result, recheck


def _context(source, supports, deadline=None):
    """Read proof authority from immutable result fields, never diagnostic stats."""
    from .binary_oracle import OracleResult
    from .conditional_supports import SupportResult
    context = source.make_context(deadline=deadline)
    if type(supports) is not SupportResult:
        raise ValueError("complete contextual support result required")
    root = supports.root_result
    for result in (supports, root):
        if (result.source_signature != source.signature
                or result.source_domains != source.domains or result.domains != source.domains
                or result.objective_relation != context.objective_relation
                or result.bound_scope not in ("box", "source_feasible")
                or result.coverage != "complete_query_domain"
                or result.completion_status not in ("complete", "interrupted_prefix")):
            raise ValueError("query source/domain/coverage context changed")
    if (type(root) is not OracleResult or type(root.bound) is not Fraction
            or root.bound_scope != supports.bound_scope):
        raise ValueError("invalid complete root floor")
    return dict(source_signature=source.signature, source_domains=source.domains,
                domains=root.domains, bound_scope=root.bound_scope,
                objective_relation=root.objective_relation, coverage=root.coverage,
                producer_completion_status=root.completion_status,
                support_completion_status=supports.completion_status,
                point_authority=root.point_authority)


class _OriginalGuard:
    """One owned original-model prefix, including all committed adapter rows.

    The existing exact reader bridge establishes source equivalence once. This
    guard then freezes full original variable/row payloads, flags and ownership.
    Reader auxiliary names never establish a map or a feasibility certificate.
    """
    def __init__(self, model, path, identity, source_model, source, columns, deadline):
        self.model, self.path, self.identity = model, path, identity
        self.source_model, self.source = source_model, source
        self.columns, self.deadline = tuple(columns), deadline
        self.seed_stored = False
        self.file_source = None
        self.base_columns, self.base_rows = self._state(deadline)
        self.added = ()

    def _state(self, deadline):
        reads = _NativeReads(deadline)
        reads.check()
        from scip_poly.reader import Parser, Work
        reads.check()
        model = self.model
        if reads(model.getStageName) not in ("PROBLEM", "SOLVING", "SOLVED"):
            raise ValueError("original inspection unavailable in current stage")
        variables = tuple(reads(model.getVars, transformed=False))
        if not 1 <= len(variables) <= 4096 or len({reads(v.ptr) for v in variables}) != len(variables):
            raise ValueError("incomplete original native variable universe")
        reads.check()
        remaining = deadline-time.perf_counter()
        if remaining <= 0:
            raise TimeoutError("native inspection allowance exhausted before Parser Work")
        work = reads(Work, remaining, max_operations=200000)
        work.deadline = deadline  # Work's relative constructor cannot renew this clock.
        parser = reads(Parser, reads.view(model), [reads.view(v) for v in variables], work, max_terms=1024)
        parser.abi = reads.view(parser.abi)
        columns = tuple((reads(v.ptr), reads.attribute(v, "name"), reads(v.vtype), bool(reads(v.isIntegral)),
                         float(reads(v.getLbOriginal)).hex(), float(reads(v.getUbOriginal)).hex(),
                         float(reads(v.getObj)).hex()) for v in variables)
        rows = []
        constraints = tuple(reads(model.getConss, transformed=False))
        if len(constraints) > 2048 or len({reads(c.ptr) for c in constraints}) != len(constraints):
            raise ValueError("original row universe cap or duplicate")
        for row in constraints:
            polynomial, lower, upper = reads(parser.row, reads.view(row))  # Same static/pricing/flag guards.
            rows.append((reads(row.ptr), tuple(sorted(polynomial.items())),
                         float(lower).hex(), float(upper).hex()))
        _check_deadline(deadline)
        sense = reads(model.getObjectiveSense)
        offset = float(reads(model.getObjoffset, original=True)).hex()
        _check_deadline(deadline)
        return (columns, sense, offset), tuple(rows)

    def __call__(self, *, candidate=None, deadline=None):
        deadline = self.deadline if deadline is None else deadline
        _guard(self.path, self.identity, self.source_model, self.source, deadline)
        if self.file_source is not None:
            self.file_source.revalidate(self.source_model, deadline=deadline)
        columns, rows = self._state(deadline)
        expected = self.base_rows+self.added
        if candidate is not None:
            if len(rows) != len(expected)+1 or rows[:-1] != expected or rows[-1][0] != _NativeReads(deadline)(candidate.ptr):
                raise ValueError("unknown or reordered original row insertion")
        elif rows != expected:
            raise ValueError("native original row payload/membership changed")
        if columns != self.base_columns:
            raise ValueError("native original variable/objective/domain changed")
        _check_deadline(deadline)
        return rows[-1] if candidate is not None else None

    def commit(self, descriptor):
        self.added += (descriptor,)


def _row_rhs(normalized_bound, sign, offset):
    """Subtract the stored offset exactly, then round the row outward."""
    if sign not in (1, -1):
        raise ValueError("source sign must be +1 or -1")
    exact = sign * Fraction(normalized_bound) - Fraction(float(offset))
    try:
        value = float(exact)
    except OverflowError:
        return None
    if not math.isfinite(value):
        return None
    if sign * (Fraction(value) - exact) > 0:
        value = math.nextafter(value, -math.inf if sign == 1 else math.inf)
    return value if math.isfinite(value) else None


def _add_checked_row(model, expression, name, guard, coefficients, direction, side, *, deadline, recheck=None):
    reads = _NativeReads(deadline)
    guard()
    if recheck is not None:
        recheck()
        guard()
    reads.check()
    try:
        row = model.addCons(expression, name=name)
    except Exception as exc:
        # Native insertion can precede fallible Python wrapper allocation.
        # Without a returned handle, safe rollback cannot be established.
        raise _UnsafePublication("native objective row insertion failed; acceptance is unknown") from exc
    try:
        # The handle is already assigned: expiry here must remove this row.
        reads.check()
        variables = reads(model.getConsVars, row)
        values = reads(model.getConsVals, row)
        if variables is None or values is None or len(variables) != len(values):
            raise ValueError("cannot inspect the stored objective bound row")
        actual = {}
        for variable, value in zip(variables, values):
            pointer = reads(variable.ptr)
            actual[pointer] = actual.get(pointer, Fraction(0)) + Fraction(value)
        actual = {key: value for key, value in actual.items() if value}
        expected = {reads(v.ptr): Fraction(c) for v, c in coefficients if c}
        lhs, rhs = reads(model.getLhs, row), reads(model.getRhs, row)
        sides_match = ((lhs == side and reads(model.isInfinity, rhs)) if direction == ">="
                       else (rhs == side and reads(model.isInfinity, -lhs)))
        if actual != expected or not sides_match:
            raise ValueError("SCIP changed the stored row coefficients or sides")
        if isinstance(guard, _OriginalGuard):
            descriptor = guard(candidate=row)
            guard.commit(descriptor)
        else:
            guard()
    except BaseException:
        # A changed source or expired insertion is never left installed.
        try:
            model.delCons(row)
            if isinstance(guard, _OriginalGuard):
                guard()
        except BaseException as exc:
            raise _UnsafePublication("objective row rollback failed") from exc
        raise


def _publish_row(model, bound, sign, guard, stats, *, deadline, recheck=None):
    """Publish only in original coordinates; roll back a failed final guard."""
    reads = _NativeReads(deadline)
    reads.check()
    from pyscipopt import quicksum
    reads.check()
    if reads(model.getStageName) != "PROBLEM":
        raise ValueError("root publication requires a fresh untransformed problem")
    expected = "minimize" if sign == 1 else "maximize"
    if reads(model.getObjectiveSense) != expected:
        raise ValueError("source and SCIP objective senses disagree")
    offset = reads(model.getObjoffset, original=True)
    rhs = _row_rhs(bound, sign, offset)
    if rhs is None or reads(model.isInfinity, abs(rhs)):
        stats["publication_refusal"] = "objective row RHS outside finite SCIP range"
        return
    coefficients = [(v, reads(v.getObj)) for v in reads(model.getVars, transformed=False)]
    coefficients = [(v, c) for v, c in coefficients if c]
    if not coefficients:
        stats["publication_refusal"] = "constant SCIP objective needs no objective row"
        return
    if any(not math.isfinite(c) or reads(model.isInfinity, abs(c)) for _, c in coefficients):
        raise ValueError("objective row coefficient outside finite SCIP range")
    expression = reads(quicksum, (c * v for v, c in coefficients))
    _add_checked_row(model, expression >= rhs if sign == 1 else expression <= rhs,
                     "structural_oracle_original_objective_bound", guard,
                     coefficients, ">=" if sign == 1 else "<=", rhs, deadline=deadline, recheck=recheck)
    stats.update(root_row_installed=True, published_rhs=rhs,
                 objective_offset=offset,
                 published_direction="lower" if sign == 1 else "upper")


def _publish_support(model, source, columns, index, intercept, slope, guard, *, deadline):
    """Merge the bit coefficient exactly; compensate encoding over [0,1]."""
    reads = _NativeReads(deadline)
    reads.check()
    from pyscipopt import quicksum
    reads.check()
    if type(index) is not int or not 0 <= index < source.n:
        raise ValueError("support index outside binary source coordinates")
    variable = columns[source.binary_indices[index]]
    if (reads(variable.vtype) not in ("BINARY", "INTEGER") or
            not 0 <= reads(variable.getLbOriginal) <= reads(variable.getUbOriginal) <= 1):
        raise ValueError("support column is not an original [0,1] integer")
    coefficients = {}
    for v in reads(model.getVars, transformed=False):
        c = reads(v.getObj)
        if c:
            coefficients[reads(v.ptr)] = (v, source.sign * Fraction(c))
    exact = source.sign * Fraction(reads(variable.getObj)) - slope
    try:
        encoded = float(exact)
    except OverflowError as exc:
        raise ValueError("support bit coefficient outside finite SCIP range") from exc
    if not math.isfinite(encoded) or reads(model.isInfinity, abs(encoded)):
        raise ValueError("support bit coefficient outside finite SCIP range")
    # A negative encoding error can decrease the left side by at most -error
    # on the containing binary box. Lower the RHS by exactly that amount.
    correction = min(Fraction(0), Fraction(encoded) - exact)
    coefficients[reads(variable.ptr)] = (variable, Fraction(encoded))
    rhs_exact = intercept - source.sign * Fraction(reads(model.getObjoffset, original=True)) + correction
    rhs = _row_rhs(rhs_exact, 1, 0.)
    if rhs is None or reads(model.isInfinity, abs(rhs)):
        raise ValueError("support RHS outside finite SCIP range")
    encoded_coefficients = [(v, float(c)) for v, c in coefficients.values() if c]
    if any(not math.isfinite(c) or reads(model.isInfinity, abs(c)) for _, c in encoded_coefficients):
        raise ValueError("support objective coefficient outside finite SCIP range")
    terms = [c * v for v, c in encoded_coefficients]
    if not terms:
        return None
    _add_checked_row(model, reads(quicksum, terms) >= rhs,
                     "structural_oracle_support_" + str(index), guard,
                     encoded_coefficients, ">=", rhs, deadline=deadline)
    return dict(index=index, original_column=source.binary_indices[index],
                rhs=rhs, intercept=str(intercept), slope=str(slope),
                coefficient_encoding_correction=str(correction))


def _prepare_seed(model, source, columns, result, deadline, stats):
    native_read = _NativeReads(deadline)

    _check_deadline(deadline)
    checked = source.check_attainment(result, deadline=deadline)
    _check_deadline(deadline)
    full = checked.original_point
    stats["source_attainment"] = dict(ok=checked.ok, reason=checked.reason)
    if not checked.ok:
        return None
    stats["source_attainment"]["objective"] = str(checked.objective)
    try:
        values = [float(value) for value in full]
        objective = float(checked.objective)
    except OverflowError:
        stats["seed_refusal"] = "exact attained point/objective is outside binary64 range"
        return None
    if (not math.isfinite(objective) or Fraction(objective) != checked.objective
            or any(not math.isfinite(x) or Fraction(x) != exact for x, exact in zip(values, full))):
        stats["seed_refusal"] = "exact attained point/objective is not binary64 representable"
        return None
    encoded_check = source.check_point(values, bound=result.bound, deadline=deadline)
    _check_deadline(deadline)
    if not encoded_check.ok:
        stats["seed_refusal"] = "actual encoded original point failed exact validation"
        return None
    entries = list(zip(columns, values))
    # The pre-publication exact bridge proves any extras independently of names.
    # Keep originally fixed reader columns separate from the sole free epigraph.
    pointers = {native_read(v.ptr) for v in columns}
    extras = [v for v in native_read(model.getVars, transformed=False)
              if native_read(v.ptr) not in pointers]
    fixed, free = [], []
    for variable in extras:
        _check_deadline(deadline)
        lower = float(native_read(variable.getLbOriginal))
        upper = float(native_read(variable.getUbOriginal))
        if native_read(variable.vtype) != "CONTINUOUS" or native_read(variable.isIntegral):
            raise ValueError("reader-only seed column is not genuinely continuous")
        if math.isfinite(lower) and lower == upper and not native_read(model.isInfinity, abs(lower)):
            fixed.append((variable, lower))
        else:
            free.append(variable)
    if len(fixed) > 8 or len(free) > 1:
        raise ValueError("unsupported fixed/free reader seed columns")
    entries.extend(fixed)
    if free:
        auxiliary = free[0]
        if (not native_read(model.isInfinity, -native_read(auxiliary.getLbOriginal))
                or not native_read(model.isInfinity, native_read(auxiliary.getUbOriginal))
                or not native_read(auxiliary.getObj)):
            raise ValueError("reader epigraph seed domain/objective changed")
        remaining = checked.objective - Fraction(native_read(model.getObjoffset, original=True))
        for variable, value in entries:
            remaining -= Fraction(native_read(variable.getObj)) * Fraction(value)
        exact = remaining / Fraction(native_read(auxiliary.getObj))
        try:
            value = float(exact)
        except OverflowError:
            stats["seed_refusal"] = "reader objective auxiliary is outside binary64 range"
            return None
        if not math.isfinite(value) or Fraction(value) != exact:
            stats["seed_refusal"] = "reader objective auxiliary is not exactly representable"
            return None
        entries.append((auxiliary, value))
    native_objective = Fraction(native_read(model.getObjoffset, original=True))
    for variable, value in entries:
        native_objective += Fraction(native_read(variable.getObj)) * Fraction(value)
    if native_objective != checked.objective:
        raise ValueError("native seed original objective differs from exact checked objective")
    _check_deadline(deadline)
    return _PreparedSeed(tuple(entries), checked.objective)


def _store_seed(model, seed, guard, stats, *, deadline, recheck=None):
    """Known candidate rejection is harmless only after cleanup and ownership proof.

    Optional native work uses the inherited absolute deadline. Temporary-solution
    cleanup is mandatory even after expiry; expiry never grants a fresh proof
    allowance. Unknown native failure or unavailable final proof is fatal.
    """
    if seed is None:
        return
    if not isinstance(seed, _PreparedSeed):
        raise _UnsafePublication("seed publication lacks its exact checked original objective")
    solution = None
    try:
        _check_deadline(deadline)
        guard()
        _check_deadline(deadline)
        solution = model.createOrigSol()
        _check_deadline(deadline)
        for variable, value in seed.entries:
            _check_deadline(deadline)
            model.setSolVal(solution, variable, value)
            _check_deadline(deadline)
        _check_deadline(deadline)
        checked = model.checkSol(solution, original=True, completely=True, printreason=False)
        _check_deadline(deadline)
        stats["native_seed_checked"] = bool(checked)
        if not checked:
            return
        _check_deadline(deadline)
        actual = float(model.getSolObjVal(solution, original=True))
        _check_deadline(deadline)
        stats["native_seed_objective"] = actual if math.isfinite(actual) else None
        stats["expected_seed_objective"] = str(seed.objective)
        if not math.isfinite(actual) or Fraction(actual) != seed.objective:
            stats["seed_refusal"] = "actual native original objective differs from exact checked objective"
            return
        guard()
        if recheck is not None:
            _check_deadline(deadline)
            recheck()
            guard()
        _check_deadline(deadline)
        # trySol requires a transformed stage. In PROBLEM, checkSolOrig plus
        # addSol queues the complete original candidate for ordinary presolve.
        try:
            stored = bool(model.addSol(solution, free=False))
            # Preserve returned acceptance even if a subsequent guard discards
            # the model; acceptance is never a source or optimality certificate.
            stats["seed_stored"] = stored
            if isinstance(guard, _OriginalGuard):
                guard.seed_stored |= stored
        except Exception as exc:
            raise _UnsafePublication("native seed insertion failed; acceptance is unknown") from exc
        try:
            _check_deadline(deadline)
            guard()
        except Exception as exc:
            if stored:
                # The pinned API exposes no safe removal of an accepted
                # original candidate. Its entire owned model must be discarded.
                raise _UnsafePublication("accepted seed failed final source/deadline guard") from exc
            raise
    except _UnsafePublication:
        raise
    except Exception as exc:
        raise _UnsafePublication("native seed work failed or lost owned source/deadline proof") from exc
    finally:
        try:
            if solution is not None:
                model.freeSol(solution)
        except Exception as exc:
            raise _UnsafePublication("native seed solution cleanup failed") from exc
        # Also covers checkSol=False, objective mismatch and freeSol mutations.
        try:
            _check_deadline(deadline)
            guard()
            _check_deadline(deadline)
        except Exception as exc:
            raise _UnsafePublication("seed cleanup lost owned source/deadline proof") from exc


def _feature(model, path, mode, identity, deadline, stats, max_support_variables, oracle_kind, ownership, root_method):
    from .source_capture import capture_nl
    from .oracle_factory import make_oracle
    # These pinned read-only helpers check original names/domains/sense and
    # exact elimination of SCIP's sole NL objective auxiliary. They also check
    # all original rows and reject pricing, unsafe row flags and unknown forms.
    from fresh_nl import _columns, _extra_solution_values
    _check_deadline(deadline)
    began = time.perf_counter()
    source_model, source = capture_nl(path, deadline=deadline)
    _check_deadline(deadline)
    stats["capture_seconds"] = time.perf_counter() - began
    file_source = None
    if root_method in ("energy", "network") and mode != "dormant":
        from .source_capture import capture_discopt
        file_source = source
        began = time.perf_counter()
        file_source.revalidate(source_model, deadline=deadline)
        source = capture_discopt(source_model, deadline=deadline)
        file_source.revalidate(source_model, deadline=deadline)
        stats["portable_source_capture_seconds"] = time.perf_counter()-began
        stats["file_source_signature"] = file_source.signature
        stats["portable_source_binding"] = "fresh complete capture of same raw-source model; raw Source retained"
    stats["source_signature"] = str(source.signature)
    stats["binary_variables"] = source.n
    stats["binary_indices"] = list(source.binary_indices)
    stats["original_source_names"] = list(source.original_names)
    stats["source_context"] = dict(source_signature=source.signature,
        source_domains=source.domains, objective_relation=source.make_context(deadline=deadline).objective_relation)
    _guard(path, identity, source_model, source, deadline)
    began = time.perf_counter()
    columns = _columns(model, source_model, path)
    _check_deadline(deadline)
    reads = _NativeReads(deadline)
    stats["original_scip_columns"] = [reads.attribute(v, "name") for v in columns]
    _extra_solution_values(model, source_model, columns, None, deadline,
                           diagnostics=stats)
    _check_deadline(deadline)
    guard = _OriginalGuard(model, path, identity, source_model, source, columns, deadline)
    guard.file_source = file_source
    ownership.append(guard)
    stats["bridge_seconds"] = time.perf_counter() - began
    guard()
    recheck = None
    if root_method == "structural":
        began = time.perf_counter()
        oracle = make_oracle(source, oracle_kind, deadline=deadline)
        stats["compile_seconds"] = time.perf_counter() - began
        _check_deadline(deadline)
        stats["admitted"] = True
        if mode == "dormant":
            return
        from .conditional_supports import build_supports
        began = time.perf_counter()
        query_deadline = began + .8 * max(0., deadline - began)
        stats["publication_reserve_seconds"] = deadline - query_deadline
        stats["queries"] = None  # A pre-root refusal exposes no exact query count.
        try:
            supports = build_supports(oracle, source.domains, max_variables=max_support_variables,
                                       reuse=mode == "reuse", deadline=query_deadline,
                                       coordinate_order=tuple(reversed(oracle.order)))
        finally:
            stats["query_seconds"] = time.perf_counter() - began
        result = supports.root_result
        stats["query_context"] = _context(source, supports, deadline=deadline)
        stats["original_attainment"] = {"checked": False, "authority": "none"}
        stats.update(query_stats=result.stats, normalized_bound=str(result.bound),
                     oracle_point=list(result.point),
                     queries=supports.stats["queries_attempted"],
                     supports=supports.stats)
    else:
        result, recheck = _owner_root(source, root_method, mode, deadline, stats)
        _check_deadline(deadline)
        if result is None:
            return
        supports = None
        stats.update(admitted=True, normalized_bound=str(result.bound),
                     oracle_point=list(result.point), query_stats=result.stats)
    began = time.perf_counter()
    try:
        guard()
        _publish_row(model, result.bound, source.sign, guard, stats, deadline=deadline, recheck=recheck)
        for support in (() if supports is None else supports.supports):
            if len(support.conditioning) != 1 or set(support.coefficients) != set(support.conditioning):
                raise ValueError("only complete one-bit affine supports are supported")
            index = support.conditioning[0]
            publication = _publish_support(model, source, columns, index,
                                            support.constant, support.coefficients[index], guard, deadline=deadline)
            if publication is not None:
                stats["support_rows"].append(publication)
    finally:
        stats["publication_seconds"] = time.perf_counter() - began
    began = time.perf_counter()
    stats["seed_attempted"] = True
    try:
        entries = _prepare_seed(model, source, columns, result, deadline, stats)
        stats["original_attainment"] = dict(stats.get("source_attainment", {}), checked=True,
                                             authority="exact_original_attainment" if stats.get("source_attainment", {}).get("ok") else "none")
        _store_seed(model, entries, guard, stats, deadline=deadline, recheck=recheck)
        guard()
    except _UnsafePublication:
        raise
    except Exception as exc:
        # Nonattainment/nonrepresentability return None. Exceptions cannot be
        # classified as harmless candidate refusal after native publication.
        raise _UnsafePublication("seed preparation lost owned source/native safety") from exc
    finally:
        stats["seed_seconds"] = time.perf_counter() - began


def _read_nl(path, *, mode="off", time_limit=60.0, oracle_budget=1.0, seed=0,
            max_support_variables=8, oracle_kind="exact", root_method="structural",
            public_deadline=None, optional_deadline=None):
    """Return (fresh owned model, evidence, original guard), without optimizing.

    The model is finalized for this input: consume it with optimize/freeProb.
    Changes to the objective, original bounds/rows, pricing or solve lifecycle
    require a fresh read. Optional failures leave ordinary SCIP available.
    """
    _options(mode, time_limit, oracle_budget, seed)
    _method_options(root_method, oracle_kind)
    if oracle_kind not in KINDS:
        raise ValueError("oracle_kind must be one of " + ", ".join(KINDS))
    if type(max_support_variables) is not int or not 0 <= max_support_variables <= 256:
        raise ValueError("max_support_variables must be an integer in [0,256]")
    started = time.perf_counter()
    solve_deadline, deadline = _deadlines(started, time_limit, oracle_budget, public_deadline, optional_deadline)
    _check_deadline(solve_deadline)
    path = Path(path).resolve(strict=True)
    stats = dict(mode=mode, oracle_kind=oracle_kind, root_method=root_method, admitted=False, root_row_installed=False, queries=0,
                 coordinate_fixings=0, seed_stored=False, seed_attempted=False,
                 support_rows=[],
                 max_support_variables=max_support_variables,
                 conditional_node_publication="unsupported: no verified original-domain/objective transform",
                 original_attainment={"checked": False, "authority": "none"},
                 authority="none", public_deadline=solve_deadline, optional_deadline=deadline)
    if root_method != "structural":
        stats.update(owner_import_attempted=False, owner_prepare_attempted=False,
            owner_prepare_completed=False, owner_status="off" if mode == "off" else "not_reached",
            owner_import_seconds=0., owner_prepare_seconds=0., owner_recheck_seconds=0.,
            owner_rechecks_attempted=0, owner_rechecks_completed=0,
            producer_interface="prepared_root", effective_oracle_kind=None, conditional_query_api=False,
            support_rows_omitted_reason="selected owner provides ROOT only; no conditional one-bit query API")
    identity = None
    if mode != "off":
        try:
            _check_deadline(deadline)
            from .admission import nl_hint
            _check_deadline(deadline)
            stats["hint"] = nl_hint(path, deadline=deadline)
            if stats["hint"]["eligible"]:
                identity = _identity(path, deadline)
                stats["input_identity"] = identity
            else:
                stats["refusal"] = "admission hint: " + stats["hint"]["reason"]
        except (OSError, TimeoutError) as exc:
            stats["refusal"] = str(exc)
    _check_deadline(solve_deadline)
    from scip_runtime import new_model, runtime_info
    _check_deadline(solve_deadline)
    model = new_model()
    ownership = []
    try:
        _check_deadline(solve_deadline)
        model.hideOutput()
        _check_deadline(solve_deadline)
        began = time.perf_counter()
        model.readProblem(str(path))
        _check_deadline(solve_deadline)
        stats["native_read_seconds"] = time.perf_counter() - began
        if mode != "off" and identity is not None:
            began = time.perf_counter()
            try:
                _check_deadline(deadline)
                _feature(model, path, mode, identity, deadline, stats, max_support_variables, oracle_kind, ownership, root_method)
            except Exception as exc:
                if isinstance(exc, _UnsafePublication):
                    raise
                expected = isinstance(exc, (ValueError, OSError, TimeoutError)) or type(exc).__name__ in ("Refusal", "Decline", "CaptureRefusal")
                stats["refusal" if expected else "feature_error"] = type(exc).__name__ + ": " + str(exc)
                if ownership and not expected and (ownership[0].added or ownership[0].seed_stored):
                    raise _UnsafePublication("unexpected feature failure after native publication") from exc
                if ownership:
                    try:
                        ownership[0]()
                    except BaseException as failure:
                        raise _UnsafePublication("feature failure lost owned original proof") from failure
            finally:
                stats["feature_seconds"] = time.perf_counter() - began
        stats["authority"] = "original_objective_bound_rows" if stats["root_row_installed"] or stats["support_rows"] else "none"
        remaining = solve_deadline - time.perf_counter()
        if remaining <= 0:
            raise TimeoutError("reading and optional setup exhausted complete solve budget")
        model.setIntParam("randomization/randomseedshift", seed)
        _check_deadline(solve_deadline)
        model.setRealParam("limits/time", remaining)
        _check_deadline(solve_deadline)
        stats["runtime"] = runtime_info(model)
        _check_deadline(solve_deadline)
        stats["setup_seconds"] = time.perf_counter() - started
        stats["optional_budget_overrun"] = mode != "off" and time.perf_counter() > deadline
        stats["remaining_native_seconds"] = max(0., solve_deadline - time.perf_counter())
        rows_published = stats["authority"] != "none"
        stats["publication_state"] = ("root_rows_and_checked_seed" if rows_published and stats["seed_stored"]
            else "root_rows_installed" if rows_published
            else "checked_original_seed_stored" if stats["seed_stored"] else "none")
        stats["native_exposure"] = "unqualified_publication" if rows_published or stats["seed_stored"] else "no_publication"
        stats["useful_native_consumption"] = "unverified"
        if ownership:
            try:
                # Finalization itself can be fallible or mutate native state.
                # Never renew the feature allowance to authorize this return.
                _check_deadline(deadline)
                ownership[0]()
                _check_deadline(deadline)
            except Exception as exc:
                raise _UnsafePublication("final read lost owned source/native/deadline proof") from exc
        _check_deadline(solve_deadline)
        return model, stats, ownership[0] if ownership else None
    except BaseException as exc:
        try:
            exc.adapter_evidence = dict(stats, owned_model_discarded=True,
                failed_setup_seconds=time.perf_counter()-started)
        except BaseException:
            pass
        model.freeProb()
        raise



def read_nl(path, *, mode="off", time_limit=60.0, oracle_budget=1.0, seed=0,
            max_support_variables=8, oracle_kind="exact", root_method="structural",
            public_deadline=None, optional_deadline=None):
    """Read one fresh finalized owned model; root publication defaults off.

    Caller owns optimize/freeProb and must make no source/native model edits.
    Use solve_nl for guarded result reads and the complete owning lifecycle.
    root_method='structural' retains oracle_kind; count-assignment, energy,
    network and resource-band consume owner-rechecked ROOT data without supports.
    public_deadline/optional_deadline are optional absolute perf_counter caps;
    None retains relative clocks. The caller must honor D after ownership transfer.
    """
    model, evidence, _ = _read_nl(path, mode=mode, time_limit=time_limit,
        oracle_budget=oracle_budget, seed=seed, max_support_variables=max_support_variables,
        oracle_kind=oracle_kind, root_method=root_method,
        public_deadline=public_deadline, optional_deadline=optional_deadline)
    return model, evidence


def _finite(model, value):
    value = float(value)
    return value if math.isfinite(value) and not model.isInfinity(abs(value)) else None


def solve_nl(path, *, mode="off", time_limit=60.0, oracle_budget=1.0, seed=0,
             max_support_variables=8, oracle_kind="exact", root_method="structural",
             public_deadline=None, optional_deadline=None):
    """Own read/solve/free; optional absolute D/O caps never renew across reads.

    Feature acceptance uses O; native work and final return use D. None retains
    the relative API. Cleanup remains mandatory after either deadline expires.
    """
    started = time.perf_counter()
    _options(mode, time_limit, oracle_budget, seed)
    deadline, feature_deadline = _deadlines(started, time_limit, oracle_budget, public_deadline, optional_deadline)
    absolute = public_deadline is not None or optional_deadline is not None
    _check_deadline(deadline)
    model, evidence, guard = _read_nl(path, mode=mode, time_limit=time_limit,
                              oracle_budget=oracle_budget, seed=seed,
                              max_support_variables=max_support_variables, oracle_kind=oracle_kind, root_method=root_method,
                              public_deadline=deadline if absolute else None,
                              optional_deadline=feature_deadline if absolute else None)
    native_read = (_NativeReads(deadline) if guard is not None or absolute
                   else lambda method, *args, **kwargs: method(*args, **kwargs))

    def finite(value):
        return native_read(_finite, model, value)

    try:
        remaining = deadline - time.perf_counter()
        if remaining <= 0:
            raise TimeoutError("complete solve allowance exhausted before optimize")
        if guard is not None:
            guard(deadline=deadline)
        _check_deadline(deadline)
        remaining = deadline-time.perf_counter()
        if remaining <= 0:
            raise TimeoutError("complete solve allowance exhausted before native limit")
        model.setRealParam("limits/time", remaining)
        _check_deadline(deadline)
        model.optimize()
        if guard is not None or absolute:
            _check_deadline(deadline)
        if guard is not None:
            guard(deadline=deadline)
        solution = native_read(model.getBestSol)
        point = None if solution is None else {
            native_read(getattr, v, "name"): finite(native_read(model.getSolVal, solution, v))
            for v in native_read(model.getVars, transformed=False)}
        output = dict(status=str(native_read(model.getStatus)),
                    objective=None if solution is None else finite(native_read(model.getSolObjVal, solution)),
                    bound=finite(native_read(model.getDualbound)),
                    gap=finite(native_read(model.getGap)), point=point,
                    nodes=native_read(model.getNNodes), native_seconds=native_read(model.getSolvingTime),
                    presolve_seconds=native_read(model.getPresolvingTime),
                    evidence=evidence,
                    point_validation="raw native coordinates; source projection checked separately when available",
                    original_point=None, reader_auxiliary_point=None,
                    point_projection_authority="none")
        if point is not None and guard is not None:
            columns = guard.columns
            original_names = tuple(native_read(getattr, v, "name") for v in columns)
            projected = {name: point[name] for name in original_names}
            extras = {name: value for name, value in point.items() if name not in projected}
            output.update(original_point=projected, reader_auxiliary_point=extras,
                          point_projection_authority="verified_original_reader_bridge")
            checked = guard.source.check_point(tuple(projected[name] for name in original_names),
                                               deadline=deadline)
            evidence["returned_original_point_check"] = dict(ok=checked.ok, reason=checked.reason,
                objective=None if checked.objective is None else str(checked.objective),
                authority="exact_original_feasibility" if checked.ok else "none")
        if guard is not None:
            _check_deadline(deadline)
            guard(deadline=deadline)
            _check_deadline(deadline)
        if guard is not None or absolute:
            _check_deadline(deadline)
    finally:
        model.freeProb()
    output["elapsed_seconds"] = time.perf_counter() - started
    if guard is not None or absolute:
        _check_deadline(deadline)
    return output
