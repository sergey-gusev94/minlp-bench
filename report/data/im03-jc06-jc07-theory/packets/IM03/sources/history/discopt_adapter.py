"""Fresh owned Discopt NL solves with optional certified root objective rows.

No Python callback in the pinned generic solver publishes conditional bounds.
This adapter deliberately installs no callback and selects no alternate route.
"""
from collections.abc import Mapping
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from fractions import Fraction
import math
import time
from .oracle_factory import KINDS


MODES = ("off", "dormant", "recompute", "reuse")
ROOT_METHODS = ("structural", "count-assignment", "energy", "network", "resource-band")
_AUGMENTED_DIAGNOSTICS = (
    "constraint_duals", "bound_duals_lower", "bound_duals_upper", "kkt",
    "solve_report", "infeasibility_certificate", "validation_report", "last_iterate_violation",
)


class PublicationRefusal(ValueError):
    """No model mutation or certificate publication is authorized."""


class _UnsafePublication(RuntimeError):
    """Rollback was not proved safe; never return or solve this owned model."""


@dataclass
class OwnedProblem:
    """One finalized private model; do not edit it before its single solve."""
    model: object
    evidence: dict
    started: float
    deadline: float
    original_names: tuple
    source: object = None
    original_rows: tuple = ()
    installed_rows: object = None
    consumed: bool = False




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
        raise PublicationRefusal("prepared ROOT source/scope/coverage or constrained exactness mismatch")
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
        raise PublicationRefusal(str(exc)) from exc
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
                raise PublicationRefusal("owner recheck changed prepared ROOT data")
            evidence["owner_rechecks_completed"] += 1
            evidence["owner_status"] = "independently_rechecked"
        except ValueError as exc:
            evidence["owner_refusal"] = dict(phase="recheck", type=type(exc).__name__, reason=str(exc))
            raise PublicationRefusal(str(exc)) from exc
        finally:
            evidence["owner_recheck_seconds"] = evidence.get("owner_recheck_seconds", 0.)+time.perf_counter()-began
    return result, recheck


def _context(source, supports, deadline=None):
    """Read proof authority from immutable result fields, never diagnostic stats."""
    from .binary_oracle import OracleResult
    from .conditional_supports import SupportResult
    context = source.make_context(deadline=deadline)
    if type(supports) is not SupportResult:
        raise PublicationRefusal("complete contextual support result required")
    root = supports.root_result
    for result in (supports, root):
        if (result.source_signature != source.signature
                or result.source_domains != source.domains or result.domains != source.domains
                or result.objective_relation != context.objective_relation
                or result.bound_scope not in ("box", "source_feasible")
                or result.coverage != "complete_query_domain"
                or result.completion_status not in ("complete", "interrupted_prefix")):
            raise PublicationRefusal("query source/domain/coverage context changed")
    if (type(root) is not OracleResult or type(root.bound) is not Fraction
            or root.bound_scope != supports.bound_scope):
        raise PublicationRefusal("invalid complete root floor")
    return dict(source_signature=source.signature, source_domains=source.domains,
                domains=root.domains, bound_scope=root.bound_scope,
                objective_relation=root.objective_relation, coverage=root.coverage,
                producer_completion_status=root.completion_status,
                support_completion_status=supports.completion_status,
                point_authority=root.point_authority)


class _InstalledRows(list):
    """Owned row objects and complete payload snapshot for the committed prefix."""
    snapshot = None
    file_source = None


def _projected(model, rows, action):
    live = model._constraints
    model._constraints = list(rows)
    try:
        return action()
    finally:
        model._constraints = live


def _check_attainment(model, source, rows, result, deadline):
    # Point checking must use ALL original rows and zero augmentation rows.
    _check_deadline(deadline)
    checked = _projected(model, rows, lambda: source.check_attainment(result, deadline=deadline))
    _check_deadline(deadline)
    return checked


def _positive(value, name):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError(name + " must be positive and finite")


def _check_deadline(deadline):
    if deadline is not None and time.perf_counter() >= deadline:
        raise PublicationRefusal("oracle deadline exhausted")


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


def _check_public_deadline(deadline):
    if time.perf_counter() >= deadline:
        raise TimeoutError("complete public allowance exhausted")


def _ordinary_read(path, *, deadline=None):
    if deadline is not None:
        _check_public_deadline(deadline)
    from discopt.modeling import from_nl
    if deadline is not None:
        _check_public_deadline(deadline)
    return from_nl(str(path))


def _objective_polynomial(model, deadline):
    # This parser preserves original indices and repeated powers, including an
    # original continuous objective carrier. Do not rebuild this row from the
    # binary-reduced oracle polynomial: its objective coordinates may differ.
    _check_deadline(deadline)
    from discopt._relax.exact_polynomial import parse_expression
    from discopt._relax.rank_one_box import _Decline
    _check_deadline(deadline)
    try:
        return parse_expression(model, model._objective.expression,
                                lambda: time.perf_counter() >= deadline,
                                max_terms=4096, flatten_additions=True)
    except _Decline as exc:
        raise PublicationRefusal("original objective row parser declined") from exc


def _lower_float(exact):
    """Finite binary64 at or below the exact rational, or refuse."""
    try:
        value = float(exact)
    except OverflowError as exc:
        raise PublicationRefusal("bound outside finite binary64 range") from exc
    if not math.isfinite(value):
        raise PublicationRefusal("bound outside finite binary64 range")
    if Fraction(value) > exact:
        value = math.nextafter(value, -math.inf)
    if not math.isfinite(value):
        raise PublicationRefusal("no finite outward bound")
    return value


def _root_row(model, source, bound, deadline, *, bit_index=None, slope=Fraction(0)):
    """Build sign*f_original - sign*constant >= downward(bound-constant).

    Original nonconstant coefficients must encode exactly. An optional support
    bit coefficient may round upward on its nonnegative domain. Subtract the
    constant in rational arithmetic before rounding the RHS downward.
    """
    if source.sign not in (-1, 1):
        raise PublicationRefusal("invalid source objective normalization")
    if type(bound) is not Fraction:
        raise PublicationRefusal("oracle bound must be an exact Fraction")
    _check_deadline(deadline)
    polynomial = _objective_polynomial(model, deadline)
    _check_deadline(deadline)
    polynomial = {key: source.sign * value for key, value in polynomial.items()}
    if bit_index is not None:
        polynomial[(bit_index,)] = polynomial.get((bit_index,), Fraction(0)) - slope
    constant = polynomial.get((), Fraction(0))
    rhs = _lower_float(bound - constant)
    expression = None
    for indices, coefficient in sorted(polynomial.items()):
        _check_deadline(deadline)
        if not indices or not coefficient:
            continue
        exact = coefficient
        try:
            encoded = float(exact)
        except OverflowError as exc:
            raise PublicationRefusal("row coefficient overflow") from exc
        if not math.isfinite(encoded):
            raise PublicationRefusal("row coefficient overflow")
        if bit_index is not None and indices == (bit_index,):
            # This column is binary and nonnegative: increasing a coefficient
            # on the >= row only weakens it. Other coefficients stay exact.
            if Fraction(encoded) < exact:
                encoded = math.nextafter(encoded, math.inf)
        elif Fraction(encoded) != exact:
            raise PublicationRefusal("row coefficient is not exactly representable")
        if not math.isfinite(encoded):
            raise PublicationRefusal("row coefficient overflow")
        term = model._variables[indices[0]]
        for index in indices[1:]:
            term = term * model._variables[index]
        term = encoded * term
        expression = term if expression is None else expression + term
    if expression is None:
        raise PublicationRefusal("constant objective needs no bound row")
    _check_deadline(deadline)
    return expression >= rhs, rhs, constant


def _guard_source(model, source, original_rows, installed_rows, deadline, *, file_source=None):
    """Validate the original projection of this owned augmented model.

    Appended adapter rows are known by identity. Never hide a replaced,
    removed, reordered or foreign row. No original row or graph is edited.
    The source owner checks the original objective, domains, graph and bytes.
    """
    _check_deadline(deadline)
    live_rows = model._constraints
    expected = original_rows + tuple(installed_rows)
    if len(live_rows) != len(expected) or any(a is not b for a, b in zip(live_rows, expected)):
        raise PublicationRefusal("owned original/added row identity changed")
    if isinstance(installed_rows, _InstalledRows) and installed_rows.snapshot is not None:
        installed_rows.snapshot.revalidate(model, deadline=deadline)
        _check_deadline(deadline)
    model._constraints = list(original_rows)
    try:
        if source.revalidate(model, deadline=deadline) is False:
            raise PublicationRefusal("source identity changed before publication")
        _check_deadline(deadline)
        raw_source = file_source if file_source is not None else getattr(installed_rows, "file_source", None)
        if raw_source is not None and raw_source.revalidate(model, deadline=deadline) is False:
            raise PublicationRefusal("raw file-backed source changed before publication")
    finally:
        model._constraints = live_rows
    _check_deadline(deadline)


def _rollback_row(model, source, original_rows, installed_rows, row, live_rows, deadline):
    """Remove only this transaction's row and prove the prior source projection.

    Removal is mandatory cleanup even after expiry. Certifying the remaining
    prefix uses the same absolute deadline; unavailable proof requires discard.
    """
    expected = original_rows + tuple(installed_rows)
    if (model._constraints is not live_rows or type(live_rows) is not list
            or any(a is not b for a, b in zip(live_rows, expected))):
        raise _UnsafePublication("row rollback cannot establish the prior row list")
    if len(live_rows) == len(expected) + 1 and live_rows[-1] is row:
        live_rows.pop()
    elif len(live_rows) != len(expected):
        raise _UnsafePublication("row rollback found foreign or missing rows")
    _check_deadline(deadline)
    _guard_source(model, source, original_rows, installed_rows, deadline)


def _publish_row(model, source, row, name, original_rows, installed_rows, deadline, *, recheck=None):
    """Commit one fresh row only after insertion and the final guard complete."""
    _guard_source(model, source, original_rows, installed_rows, deadline)
    if recheck is not None:
        recheck()
        _guard_source(model, source, original_rows, installed_rows, deadline)
    live_rows = model._constraints
    had_source_path = "_source_nl_path" in model.__dict__
    source_path = model.__dict__.get("_source_nl_path")
    try:
        # The pinned subject_to appends a fresh unnamed row by identity.
        model.subject_to(row, name=name)
        if model._constraints is not live_rows:
            raise PublicationRefusal("insertion replaced the owned row list")
        _guard_source(model, source, original_rows, (*installed_rows, row), deadline,
                      file_source=getattr(installed_rows, "file_source", None))
        if isinstance(installed_rows, _InstalledRows):
            # Verify the prior committed augmented prefix before admitting a new one.
            if installed_rows.snapshot is not None:
                _projected(model, original_rows+tuple(installed_rows),
                    lambda: installed_rows.snapshot.revalidate(model, deadline=deadline))
            _check_deadline(deadline)
            from .source_capture import capture_discopt
            snapshot = capture_discopt(model, deadline=deadline)
            _check_deadline(deadline)
            snapshot.revalidate(model, deadline=deadline)
        else:
            snapshot = None
        _check_deadline(deadline)
    except BaseException:
        try:
            try:
                _rollback_row(model, source, original_rows, installed_rows, row, live_rows, deadline)
            finally:
                if had_source_path:
                    model._source_nl_path = source_path
                else:
                    model.__dict__.pop("_source_nl_path", None)
        except BaseException as exc:
            raise _UnsafePublication("row insertion failed and safe rollback could not be proved") from exc
        raise
    try:
        installed_rows.append(row)
        if isinstance(installed_rows, _InstalledRows):
            installed_rows.snapshot = snapshot
    except BaseException as exc:
        raise _UnsafePublication("committed row bookkeeping failed; discard owned model") from exc


def read_nl(path, *, mode="off", time_limit=60.0, oracle_budget=1.0,
            max_support_variables=8, oracle_kind="exact", root_method="structural",
            public_deadline=None, optional_deadline=None):
    """Read and finalize a private model, charging optional work to both clocks.

    Enabled modes use the cheap header hint before importing source/oracle
    modules. A declined optional analysis falls back to the ordinary reader.
    Native read/solve errors remain errors, rather than false mathematical
    refusals. The returned model belongs exclusively to this solve.
    root_method='structural' retains oracle_kind; count-assignment, energy,
    network and resource-band consume owner-rechecked ROOT data without supports.
    public_deadline/optional_deadline are optional absolute perf_counter caps;
    None retains relative clocks. OFF ignores expired O and remains bounded by D.
    """
    _method_options(root_method, oracle_kind)
    if mode not in MODES:
        raise ValueError("mode must be one of " + ", ".join(MODES))
    if oracle_kind not in KINDS:
        raise ValueError("oracle_kind must be one of " + ", ".join(KINDS))
    _positive(time_limit, "time_limit")
    _positive(oracle_budget, "oracle_budget")
    if type(max_support_variables) is not int or not 0 <= max_support_variables <= 256:
        raise ValueError("max_support_variables must be an integer in [0,256]")
    started = time.perf_counter()
    deadline, optional_deadline = _deadlines(started, time_limit, oracle_budget, public_deadline, optional_deadline)
    _check_public_deadline(deadline)
    evidence = {"mode": mode, "oracle_kind": oracle_kind, "root_method": root_method, "integration": "root_objective_row",
                "conditional_node_hook": False, "bound_rows": 0, "support_rows": [],
                "max_support_variables": max_support_variables, "queries": 0,
                "native_options_changed": False, "authority": "none",
                "original_attainment": {"checked": False, "authority": "none"},
                "public_deadline": deadline, "optional_deadline": optional_deadline}
    if root_method != "structural":
        evidence.update(owner_import_attempted=False, owner_prepare_attempted=False,
            owner_prepare_completed=False, owner_status="off" if mode == "off" else "not_reached",
            owner_import_seconds=0., owner_prepare_seconds=0., owner_recheck_seconds=0.,
            owner_rechecks_attempted=0, owner_rechecks_completed=0,
            producer_interface="prepared_root", effective_oracle_kind=None, conditional_query_api=False,
            support_rows_omitted_reason="selected owner provides ROOT only; no conditional one-bit query API")
    model = source = None
    original_rows = ()
    installed_rows = _InstalledRows()
    if mode != "off":
        if time.perf_counter() < optional_deadline:
            from .admission import nl_hint
            hint = (nl_hint(path, deadline=optional_deadline) if time.perf_counter() < optional_deadline
                    else {"eligible": False, "reason": "optional deadline expired during admission import"})
        else:
            hint = {"eligible": False, "reason": "optional deadline expired before admission"}
        evidence["admission"] = hint
        if hint["eligible"]:
            from . import source_capture
            from . import binary_oracle
            # These are the owning modules' explicit no-output exceptions.
            refusals = (PublicationRefusal, source_capture.Refusal,
                        binary_oracle.Refusal)
            try:
                _check_deadline(optional_deadline)
                phase_started = time.perf_counter()
                model, source = source_capture.capture_nl(path, deadline=optional_deadline)
                _check_deadline(optional_deadline)
                evidence["capture_seconds"] = time.perf_counter() - phase_started
                original_rows = tuple(model._constraints)
                installed_rows = _InstalledRows()
                if root_method in ("energy", "network") and mode != "dormant":
                    file_source = source
                    phase_started = time.perf_counter()
                    file_source.revalidate(model, deadline=optional_deadline)
                    source = source_capture.capture_discopt(model, deadline=optional_deadline)
                    file_source.revalidate(model, deadline=optional_deadline)
                    installed_rows.file_source = file_source
                    evidence["portable_source_capture_seconds"] = time.perf_counter()-phase_started
                    evidence["file_source_signature"] = file_source.signature
                    evidence["portable_source_binding"] = "fresh complete capture of same raw-source model; raw Source retained"
                evidence.update(source_signature=source.signature,
                                original_sign=source.sign, oracle_variables=source.n,
                                source_context=dict(source_signature=source.signature,
                                    source_domains=source.domains,
                                    objective_relation=source.make_context(deadline=optional_deadline).objective_relation))
                recheck = None
                if root_method == "structural":
                    _check_deadline(optional_deadline)
                    phase_started = time.perf_counter()
                    from .oracle_factory import make_oracle
                    oracle = make_oracle(source, oracle_kind, deadline=optional_deadline)
                    evidence["compile_seconds"] = time.perf_counter() - phase_started
                    evidence["recognized"] = True
                    if mode != "dormant":
                        from .conditional_supports import build_supports
                        phase_started = time.perf_counter()
                        _check_deadline(optional_deadline)
                        # Keep 20% of the remaining optional allowance for exact
                        # source verification, row encoding and publication. A
                        # support interruption retains the root and complete prefix.
                        query_deadline = phase_started + .8 * (optional_deadline - phase_started)
                        evidence["queries"] = None
                        evidence["query_count_status"] = "unavailable if builder refuses before returning records"
                        supports = build_supports(oracle, source.domains,
                                                  max_variables=max_support_variables,
                                                  reuse=mode == "reuse",
                                                  deadline=query_deadline,
                                                  coordinate_order=tuple(reversed(oracle.order)))
                        evidence["supports_build_seconds"] = time.perf_counter() - phase_started
                        outcome = supports.root_result
                        evidence["query_context"] = _context(source, supports, deadline=optional_deadline)
                else:
                    outcome, recheck = _owner_root(source, root_method, mode, optional_deadline, evidence)
                    _check_deadline(optional_deadline)
                    supports = None
                    if outcome is not None:
                        evidence["recognized"] = True
                if mode != "dormant":
                    try:
                        checked = _check_attainment(model, source, original_rows, outcome, optional_deadline)
                        evidence["original_attainment"] = dict(checked=True, ok=checked.ok,
                            reason=checked.reason, objective=None if checked.objective is None else str(checked.objective),
                            authority="exact_original_attainment" if checked.ok else "none")
                    except source_capture.Refusal as exc:
                        evidence["original_attainment"] = dict(checked=False, refusal=str(exc), authority="none")
                    if supports is not None:
                        evidence["supports"] = supports.stats
                        evidence["queries"] = supports.stats["queries_attempted"]
                        evidence["query_count_status"] = "actual builder records"
                    evidence["oracle"] = outcome.stats
                    evidence["normalized_bound"] = outcome.bound
                    evidence["original_bound"] = source.sign * outcome.bound
                    evidence["bound_direction"] = "lower" if source.sign == 1 else "upper"
                    row, rhs, constant = _root_row(model, source, outcome.bound,
                                                   optional_deadline)
                    # No fixing and no candidate point publication: source rows
                    # need not be satisfied by the unconstrained box minimizer.
                    _publish_row(model, source, row, "structural_oracle_root_bound",
                                 original_rows, installed_rows, optional_deadline, recheck=recheck)
                    # POUNCE's native node path otherwise rereads the original
                    # NL and silently loses appended rows. Match Discopt's own
                    # transformation invalidation; the native builder can emit
                    # the augmented model through its ordinary to_nl fallback.
                    evidence["source_nl_shortcut_cleared"] = bool(
                        model.__dict__.pop("_source_nl_path", None))
                    evidence["native_nlp_input"] = "augmented_in_memory_model"
                    evidence.update(bound_rows=1, authority="root_bound_row",
                                    published_row_rhs=rhs, normalized_constant=constant)
                    if supports is not None and supports.supports:
                        indices = source.binary_indices
                        if (len(indices) != source.n or len(set(indices)) != source.n
                                or len(source.names) != source.n):
                            raise PublicationRefusal("invalid binary coordinate mapping")
                        for support in supports.supports:
                            if (len(support.conditioning) != 1
                                    or set(support.coefficients) != set(support.conditioning)):
                                raise PublicationRefusal("only one-bit complete supports are supported")
                            index = support.conditioning[0]
                            if type(index) is not int or not 0 <= index < source.n:
                                raise PublicationRefusal("support outside source coordinates")
                            column = indices[index]
                            if (type(column) is not int or not 0 <= column < len(model._variables)
                                    or model._variables[column].name != source.names[index]):
                                raise PublicationRefusal("support binary name/index mapping changed")
                            variable = model._variables[column]
                            if (variable.var_type.value not in ("binary", "integer")
                                    or not 0 <= float(variable.lb) <= float(variable.ub) <= 1):
                                raise PublicationRefusal("support column must be original binary domain")
                            row, rhs, constant = _root_row(
                                model, source, support.constant, optional_deadline,
                                bit_index=column, slope=support.coefficients[index])
                            _publish_row(model, source, row, "structural_oracle_support_" + str(index),
                                         original_rows, installed_rows, optional_deadline)
                            evidence["support_rows"].append(dict(
                                binary_index=index, original_index=column,
                                source_constant=support.constant,
                                source_slope=support.coefficients[index],
                                published_row_rhs=rhs, normalized_constant=constant))
            except refusals as exc:
                evidence["refusal"] = {"type": type(exc).__name__, "reason": str(exc)}
                if model is not None and source is not None:
                    try:
                        _guard_source(model, source, original_rows, installed_rows, optional_deadline)
                    except BaseException as failure:
                        error = _UnsafePublication("refused publication lost owned source proof")
                        error.evidence = dict(evidence, owned_model_discarded=True,
                            optional_setup_seconds=time.perf_counter()-started)
                        raise error from failure
            except _UnsafePublication as exc:
                # No OwnedProblem or native solve may escape with uncertain
                # state. Retain completed-publication evidence on the error.
                exc.evidence = dict(evidence, owned_model_discarded=True,
                                    optional_setup_seconds=time.perf_counter() - started)
                raise
        else:
            evidence["refusal"] = {"type": "AdmissionHint", "reason": hint["reason"]}
    optional_finished = time.perf_counter()
    if model is None:
        _check_public_deadline(deadline)
        model = _ordinary_read(path, deadline=deadline)
    _check_public_deadline(deadline)
    names = tuple(variable.name for variable in model._variables)
    evidence["setup_seconds"] = time.perf_counter() - started
    evidence["optional_setup_seconds"] = optional_finished - started if mode != "off" else 0.0
    evidence["optional_budget_overrun"] = mode != "off" and optional_finished > optional_deadline
    evidence["publication_state"] = "root_rows_installed" if evidence["bound_rows"] else "none"
    evidence["native_exposure"] = "unqualified_publication" if evidence["bound_rows"] else "no_publication"
    evidence["useful_native_consumption"] = "unverified"
    if source is not None:
        try:
            _guard_source(model, source, original_rows, installed_rows, optional_deadline)
        except BaseException as failure:
            error = _UnsafePublication("final read lost owned source/deadline proof")
            error.evidence = dict(evidence, owned_model_discarded=True)
            raise error from failure
    _check_public_deadline(deadline)
    return OwnedProblem(model, evidence, started, deadline, names, source, original_rows, installed_rows)


def _json_safe(value):
    if isinstance(value, Fraction):
        return {"rational": str(value)}
    if isinstance(value, Enum):
        return _json_safe(value.value)
    if is_dataclass(value):
        return {field.name: _json_safe(getattr(value, field.name))
                for field in fields(value) if not field.name.startswith("_")}
    if isinstance(value, Mapping):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_json_safe(item) for item in value]
    if hasattr(value, "tolist"):
        return _json_safe(value.tolist())
    if isinstance(value, float) and not math.isfinite(value):
        return {"nonfinite": str(value)}
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return {"withheld": "unsupported JSON representation", "type": type(value).__name__}



def _native_point_check(problem, public):
    """Check only an actual complete scalar original result; never a witness substitute."""
    raw = public.get("x")
    if raw is None:
        return dict(checked=False, authority="none", reason="no_native_point")
    if problem.source is None:
        return dict(checked=False, authority="none", reason="no_captured_source_projection")
    names = problem.original_names
    if not isinstance(raw, dict) or len(set(names)) != len(names) or set(raw) != set(names):
        return dict(checked=False, authority="none", reason="incomplete_or_foreign_original_columns")
    values = []
    for name in names:
        value = raw[name]
        kind = type(value)
        # The captured model has scalar variables. Accept only the pinned
        # scalar result shape, not flattened vectors or name-prefix guesses.
        if kind.__module__ == "numpy" and getattr(value, "shape", None) == ():
            value = value.item()
        if type(value) not in (int, float, Fraction) or not math.isfinite(value):
            return dict(checked=False, authority="none", reason="unsupported_or_nonfinite_original_coordinate")
        values.append(value)
    from .source_capture import Refusal
    try:
        checked = _projected(problem.model, problem.original_rows,
            lambda: problem.source.check_point(tuple(values), deadline=problem.deadline))
    except Refusal as exc:
        return dict(checked=False, authority="none", reason=str(exc))
    return dict(checked=True, ok=checked.ok, reason=checked.reason,
                objective=None if checked.objective is None else str(checked.objective),
                authority="exact_original_feasibility" if checked.ok else "none")


def solve_nl(path, *, mode="off", time_limit=60.0, oracle_budget=1.0,
             seed=None, max_support_variables=8, oracle_kind="exact", root_method="structural",
             public_deadline=None, optional_deadline=None, **solve_options):
    """Return JSON-safe native result and integration evidence.

    The pinned generic solver has no seed option. An explicit seed refuses;
    accepting it as silently unused metadata would misstate the experiment.
    Optional absolute D/O caps clip the relative clocks without renewal. O ends
    at feature acceptance before native solve; the combined return checks D.
    """
    started = time.perf_counter()
    _positive(time_limit, "time_limit")
    _positive(oracle_budget, "oracle_budget")
    deadline, feature_deadline = _deadlines(started, time_limit, oracle_budget, public_deadline, optional_deadline)
    absolute = public_deadline is not None or optional_deadline is not None
    _check_public_deadline(deadline)
    if seed is not None:
        raise ValueError("the pinned generic Discopt route exposes no seed option; use seed=None")
    for option in ("lazy_constraints", "incumbent_callback", "node_callback", "cut_callback",
                   "initial_solution", "warm_start"):
        if solve_options.get(option) is not None:
            raise ValueError(option + " is outside the owned single-result contract")
    if solve_options.get("stream"):
        raise ValueError("stream is outside the owned single-result contract")
    if solve_options.get("sensitivity"):
        raise ValueError("sensitivity requires an original-row diagnostic mapping")
    problem = read_nl(path, mode=mode, time_limit=time_limit, oracle_budget=oracle_budget,
                      max_support_variables=max_support_variables, oracle_kind=oracle_kind, root_method=root_method,
                      public_deadline=deadline if absolute else None,
                      optional_deadline=feature_deadline if absolute else None)
    if absolute:
        # Preserve the solve-entry cap even if an owning reader returns late.
        problem.deadline = min(problem.deadline, deadline)
        _check_public_deadline(problem.deadline)
    if problem.consumed:
        raise ValueError("owned problem already consumed")
    problem.consumed = True
    if problem.source is not None:
        _guard_source(problem.model, problem.source, problem.original_rows,
                      problem.installed_rows, problem.deadline)
    remaining = problem.deadline - time.perf_counter()
    if remaining <= 0:
        if absolute:
            raise TimeoutError("complete public allowance exhausted before solve")
        # Preserve the explicitly relative-only pre-native timeout result.
        return _json_safe({"result": {"status": "time_limit", "termination": "time_limit"},
                           "evidence": dict(problem.evidence, total_seconds=time.perf_counter()-problem.started,
                                            solve_started=False)})
    solve_started = time.perf_counter()
    if absolute:
        _check_public_deadline(problem.deadline)
        remaining = problem.deadline - time.perf_counter()
        if remaining <= 0:
            raise TimeoutError("complete public allowance exhausted before solve")
    result = problem.model.solve(time_limit=remaining, **solve_options)
    if absolute:
        _check_public_deadline(problem.deadline)
    solve_seconds = time.perf_counter() - solve_started
    if problem.source is not None:
        _guard_source(problem.model, problem.source, problem.original_rows,
                      problem.installed_rows, problem.deadline)
    # Export public fields only: private fields include the augmented Model.
    public = {field.name: getattr(result, field.name) for field in fields(result)
              if not field.name.startswith("_")}
    problem.evidence["returned_original_point_check"] = _native_point_check(problem, public)
    problem.evidence["last_iterate_authority"] = (
        "native_nonincumbent_iterate" if public.get("last_iterate") is not None else "none")
    withheld = []
    if problem.evidence["bound_rows"]:
        for name in _AUGMENTED_DIAGNOSTICS:
            if public.get(name) is not None:
                public[name] = None
                withheld.append(name)
    problem.evidence.update(augmented_diagnostics_withheld=withheld,
                            original_columns=problem.original_names,
                            solve_started=True, native_solve_seconds=solve_seconds,
                            total_seconds=time.perf_counter() - problem.started)
    output = _json_safe({"result": public, "evidence": problem.evidence})
    if problem.source is not None:
        _guard_source(problem.model, problem.source, problem.original_rows,
                      problem.installed_rows, problem.deadline)
    if absolute:
        _check_public_deadline(problem.deadline)
    return output
