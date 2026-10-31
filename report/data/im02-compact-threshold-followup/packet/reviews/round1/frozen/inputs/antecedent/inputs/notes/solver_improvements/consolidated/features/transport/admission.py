"""Optional NL bridge, gated by the shared source_admission capability utility.

No raw NL parser or permissive replacement path is implemented here. An admitted
receipt is only a grammar/identity premise; both model classes and exact stored
consumer semantics are checked separately before replacing a private model.
"""
from fractions import Fraction as F
import hashlib
import time
from .model import Refusal, Row, Source, polynomial, add
from .compiler import compile_plan, compile_model
from .native import _build, _discard, _residual, _work, _call, _get, _check_rows, _CleanupFailure


def _source_from_exact(exact, receipt, deadline):
    """Translate only a FULLY verified raw table to the polynomial class.

    No imported polynomial is evidence for original coefficients or domains.
    Structural raw/imported comparison must have issued the ordinal mapping.
    """
    work = _work(deadline)
    mapping = exact.mapping
    if mapping is None or mapping.original_columns != exact.columns:
        raise Refusal('shared raw checker must issue original ordinal mapping')
    if exact.sense != 'minimize' or any(kind not in ('binary', 'integer') or lo != F(0) or hi != F(1)
                                        for kind, lo, hi in exact.domains):
        raise Refusal('raw complete zero-one minimization domains required')
    n, polys = len(exact.columns), []
    for node in exact.nodes:
        work.check()
        tag = node[0]
        if tag == 'affine':
            poly = {(): node[1]} if node[1] else {}
            for index, coefficient in node[2]:
                add(poly, (index,), coefficient, work)
        elif tag == 'sum':
            poly = {}
            for child in node[1]:
                for mon, coefficient in polys[child].items():
                    add(poly, mon, coefficient, work)
        elif tag == 'neg':
            poly = {mon: -value for mon, value in polys[node[1]].items()}
        elif tag in ('mul', 'div', 'pow'):
            left, right = polys[node[1]], polys[node[2]]
            if tag == 'div':
                # Check the raw denominator node too: no cancellation can erase
                # a variable/nonlinear divisor's original partial domain.
                denominator = exact.nodes[node[2]]
                if denominator[0] != 'affine' or denominator[2] or not denominator[1]:
                    raise Refusal('raw variable/nonconstant divisor unsupported')
                poly = {mon: value/denominator[1] for mon, value in left.items()}
            else:
                if tag == 'pow':
                    exponent = exact.nodes[node[2]]
                    if exponent[0] != 'affine' or exponent[2] or exponent[1] != 2:
                        raise Refusal('only explicit raw square powers are supported')
                    right = left
                if len(left)*len(right) > 100_000:
                    raise Refusal('raw quadratic expansion budget')
                poly = {}
                for a, av in left.items():
                    for b, bv in right.items():
                        work.check()
                        mon = tuple(sorted(a+b))
                        if len(mon) > 2:
                            raise Refusal('raw objective exceeds quadratic class')
                        add(poly, mon, av*bv, work)
        else:
            raise Refusal('raw operator outside transport polynomial class: '+tag)
        work.check(*poly.values())
        polys.append(dict(polynomial(poly, n)))
    rows = tuple(Row(sense, polynomial(polys[index], n, 1)) for sense, index in exact.rows)
    # Bind the original raw operator/domain structure as well as its polynomial.
    work.check()
    structure = hashlib.sha256(repr((exact.domains, exact.nodes, exact.objective, exact.rows)).encode()).hexdigest()
    ordinals = hashlib.sha256(repr(mapping.original_to_model).encode()).hexdigest()
    result = Source(exact.columns, polynomial(polys[exact.objective], n), rows,
        (receipt.nl.path, receipt.nl.resolved_path, receipt.nl.sha256,
         receipt.col.path, receipt.col.resolved_path, receipt.col.sha256,
         repr(receipt.header), structure, ordinals))
    work.check()
    return result


class _RawAuthority:
    """Private checked theorem model; raw/imported proof is repeated, not cached."""
    def __init__(self, receipt, model, deadline):
        work = _work(deadline)
        from source_admission import verify_imported_model
        work.check()
        try:
            exact = verify_imported_model(receipt, model, deadline=deadline)
        except ValueError as exc:
            raise Refusal('shared raw equivalence refused: '+str(exc)) from exc
        work.check()
        if exact.mapping is None or exact.mapping.model_identity != id(model):
            raise Refusal('raw checker did not bind the actual theorem model')
        self.receipt, self.model, self.exact = receipt, model, exact
        self.source = _source_from_exact(exact, receipt, deadline)
        self.mapping = exact.mapping

    def revalidate(self, *, deadline):
        work = _work(deadline)
        from source_admission import verify_imported_model
        work.check()
        try:
            current = verify_imported_model(self.receipt, self.model, deadline=deadline,
                                           original_to_model=self.mapping.original_to_model)
        except ValueError as exc:
            raise Refusal('shared raw equivalence refused: '+str(exc)) from exc
        if current != self.exact or current.mapping != self.mapping:
            raise Refusal('raw theorem model/ordinal authority changed')
        work.check()


def _import_frozen(receipt, deadline):
    work = _work(deadline)
    from discopt._rust import parse_nl_string
    from discopt.modeling.core import model_from_repr
    work.check()
    representation = parse_nl_string(receipt.nl.data.decode('ascii'))
    work.check()
    model = model_from_repr(representation, 'transport_raw_theorem')
    work.check()
    return model


def _check_scip_original(model, source, deadline):
    """Native comparison is additional to the mandatory shared raw proof."""
    work = _work(deadline)
    from scip_poly.reader import Parser, Work as ReaderWork
    work.check()
    reader_work = ReaderWork(deadline-time.perf_counter(), max_operations=1_000_000)
    reader_work.deadline = deadline
    allvars = _call(work, model, 'getVars', transformed=False)
    byname = {_get(work, variable, 'name'): variable for variable in allvars}
    if len(byname) != len(allvars) or not set(source.names) <= set(byname):
        raise Refusal('original SCIP column map mismatch')
    extras = [variable for variable in allvars if _get(work, variable, 'name') not in source.names]
    if len(extras) > 1:
        raise Refusal('multiple reader auxiliaries')
    variables = [byname[name] for name in source.names] + extras
    n = len(source.names)
    for variable in variables[:n]:
        kind = _call(work, variable, 'vtype')
        lo = _call(work, variable, 'getLbOriginal')
        hi = _call(work, variable, 'getUbOriginal')
        if kind not in ('BINARY', 'INTEGER') or F(lo) != 0 or F(hi) != 1:
            raise Refusal('original SCIP binary domains changed')
    if (_call(work, model, 'getObjectiveSense') != 'minimize'
            or _call(work, model, 'getParam', 'constraints/countsols/active')):
        raise Refusal('ordinary native minimization required')
    if extras:
        auxiliary = extras[0]
        lo = _call(work, auxiliary, 'getLbOriginal')
        hi = _call(work, auxiliary, 'getUbOriginal')
        if (_call(work, auxiliary, 'vtype') != 'CONTINUOUS'
                or _call(work, auxiliary, 'isIntegral')
                or not _call(work, model, 'isInfinity', -lo)
                or not _call(work, model, 'isInfinity', hi)
                or F(_call(work, auxiliary, 'getObj')) <= 0):
            raise Refusal('unproved original objective carrier')
    work.check()
    parser = Parser(model, variables, reader_work, max_terms=65536, max_nodes=65536, stream_sums=True)
    objective = {(): F(_call(work, model, 'getObjoffset', original=True))}
    for i, variable in enumerate(variables[:n]):
        value = _call(work, variable, 'getObj')
        if value:
            objective[(i,)] = F(value)
    rows, carrier = [], False
    for constraint in _call(work, model, 'getConss', transformed=False):
        if (not _call(work, constraint, 'isOriginal') or _call(work, constraint, 'isLocal')
                or _call(work, constraint, 'isModifiable') or not _call(work, constraint, 'isChecked')
                or not _call(work, constraint, 'isEnforced')):
            raise Refusal('original native constraint scope')
        poly, lo, hi = _call(work, parser, 'row', constraint)
        poly = dict(poly)
        lo_inf = _call(work, model, 'isInfinity', abs(lo))
        hi_inf = _call(work, model, 'isInfinity', abs(hi))
        if extras and any(n in mon for mon in poly):
            if (carrier or (n,) not in poly or any(n in mon and mon != (n,) for mon in poly)
                    or not lo_inf or lo >= 0 or hi_inf):
                raise Refusal('ambiguous objective carrier')
            coefficient = poly.pop((n,))
            if coefficient >= 0:
                raise Refusal('not a lower objective carrier')
            scale = F(_call(work, extras[0], 'getObj')) / -coefficient
            for mon, value in poly.items():
                work.check()
                objective[mon] = objective.get(mon, F(0)) + scale*value
            objective[()] = objective.get((), F(0))-scale*F(hi)
            carrier = True
        elif not lo_inf and not hi_inf and lo == hi:
            rows.append(Row('==', _residual(poly, F(hi), n)))
        elif lo_inf and lo < 0 and not hi_inf:
            rows.append(Row('<=', _residual(poly, F(hi), n)))
        elif hi_inf and hi > 0 and not lo_inf:
            rows.append(Row('>=', _residual(poly, F(lo), n)))
        else:
            raise Refusal('unsupported original native row')
    work.check()
    _check_rows(source.rows, rows)
    if bool(extras) != carrier or polynomial(objective, n) != source.objective:
        raise Refusal('original SCIP objective differs from verified raw source')
    work.check()


def _ordinary(path, consumer, deadline):
    work = _work(deadline)
    if consumer == 'scip':
        from scip_runtime import new_model
        work.check(); model = new_model()
        try:
            _call(work, model, 'hideOutput')
            _call(work, model, 'readProblem', str(path))
            work.check()
        except BaseException:
            _discard(model, consumer); raise
        return model
    import discopt.modeling as dm
    model = _call(work, dm, 'from_nl', str(path))
    work.check()
    return model


class Read:
    """Owner of either the unchanged ordinary model or a checked replacement.

    Close this object explicitly or use a context manager. On an applied result,
    drive the replacement through handle.solve; raw models retain ordinary APIs.
    """
    def __init__(self, consumer, model, status, reason, *, handle=None, receipt=None, mapping=None):
        self.consumer, self._model = consumer, model
        self.status, self.reason = status, reason
        self.handle, self.receipt, self.mapping = handle, receipt, mapping
        self._closed = False

    @property
    def model(self):
        return self.handle.model if self.handle is not None else self._model

    def close(self):
        if not self._closed:
            self._closed = True
            model, self._model = self.model, None
            if self.handle is not None:
                self.handle.close()
            else:
                _discard(model, self.consumer)

    def __enter__(self):
        if self._closed:
            raise Refusal('NL owner is closed')
        if self.handle is not None:
            try:
                self.handle._live()
            except Exception:
                self.close(); raise
        return self

    def __exit__(self, *unused):
        self.close()


def _read(path, consumer, *, enabled, form, deadline, started):
    # The public entry owns both values; no relative budget is rebased here.
    work = _work(deadline)
    if not enabled:
        return Read(consumer, _ordinary(path, consumer, deadline), 'off', 'ordinary reader; transport disabled')
    try:
        work.check()
        from source_admission import Capabilities, admit_source, revalidate_source
        work.check()
        receipt = admit_source(path, capabilities=Capabilities(affine_rows=True, powers=True), deadline=deadline)
    except (ImportError, ValueError, OSError) as exc:
        return Read(consumer, _ordinary(path, consumer, deadline), 'declined', 'raw source admission: '+str(exc))
    original, replacement, releasing_original = None, None, False
    try:
        original = _ordinary(path, consumer, deadline)
        work.check(); revalidate_source(receipt, deadline=deadline)
        theorem_model = original if consumer == 'discopt' else _import_frozen(receipt, deadline)
        # Mandatory FULL raw equivalence, including original ordinals, before
        # polynomial extraction, recognition or any replacement work.
        authority = _RawAuthority(receipt, theorem_model, deadline)
        source = authority.source
        if consumer == 'scip':
            _check_scip_original(original, source, deadline)
        plan = compile_plan(source, form=form, deadline=deadline)
        authority.revalidate(deadline=deadline)
        if plan.status == 'no_change':
            return Read(consumer, original, 'no_change', 'verified raw nonmatch; original model untouched',
                        receipt=receipt, mapping=authority.mapping)
        result = _build(source, consumer, form=form, deadline=deadline, plan=plan)
        replacement = result.handle
        authority.revalidate(deadline=deadline)
        if replacement is None:
            return Read(consumer, original, 'declined', result.reason, receipt=receipt)
        replacement.started = started
        replacement._raw_authority = authority
        replacement.revalidate(deadline=deadline)
        work.check()
        releasing_original = True
        _discard(original, consumer); original = None
        authority.revalidate(deadline=deadline)
        work.check()
        return Read(consumer, replacement.model, 'applied', result.reason,
                    handle=replacement, receipt=receipt, mapping=authority.mapping)
    except Exception as exc:
        if replacement is not None:
            replacement.close()
        if releasing_original:
            raise Refusal('ordinary-model release/publication failed; no model returned') from exc
        if original is None:
            raise
        if isinstance(exc, _CleanupFailure):
            _discard(original, consumer)
            raise
        try:
            work.check(); revalidate_source(receipt, deadline=deadline)
        except Exception as changed:
            _discard(original, consumer)
            raise Refusal('source changed or deadline expired; private models discarded') from changed
        return Read(consumer, original, 'declined', type(exc).__name__+': '+str(exc), receipt=receipt)
    except BaseException:
        if replacement is not None:
            replacement.close()
        _discard(original, consumer); raise


# Keep direct admission imports on the same public pre-import entry clock.
from . import read_scip, read_discopt
