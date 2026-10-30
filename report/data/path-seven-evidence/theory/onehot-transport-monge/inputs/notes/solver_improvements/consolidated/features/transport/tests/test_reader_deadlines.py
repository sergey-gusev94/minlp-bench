"""TL-R2-01 controlled-clock regressions. Authored only; UNRUN, even collection.

All reader/native boundaries below are spies or inert stand-ins, never solvers.
"""
import builtins
import sys
from types import ModuleType, SimpleNamespace as NS
import pytest
import transport
import transport.admission as admission


class Clock:
    now = 100.
    def __call__(self):return self.now


def native_spies(monkeypatch, consumer, calls):
    if consumer == 'scip':
        module = ModuleType('scip_runtime')
        module.new_model = lambda: calls.append('ordinary')
    else:
        package = ModuleType('discopt');package.__path__ = []
        module = ModuleType('discopt.modeling')
        module.from_nl = lambda path: calls.append('ordinary')
        package.modeling = module
        monkeypatch.setitem(sys.modules, 'discopt', package)
    monkeypatch.setitem(sys.modules, module.__name__, module)
    monkeypatch.setattr(admission, '_build', lambda *a, **kw: calls.append('replacement'))


@pytest.mark.parametrize('consumer', ['scip', 'discopt'])
@pytest.mark.parametrize('enabled', [True, False])
@pytest.mark.parametrize('phase', ['public_entry', 'lazy_import', 'read_entry'])
@pytest.mark.parametrize('late', [0., .01])
def test_inherited_cap_expiry_starts_zero_native_reads(monkeypatch, consumer, enabled, phase, late):
    clock = Clock();monkeypatch.setattr(transport.time, 'perf_counter', clock)
    # Caller sampled duration at 100. The wrapper is entered later, so rebasing
    # this one-second duration would incorrectly permit work beyond cap=101.
    budget, cap = 1., 101.
    clock.now = cap + late if phase == 'public_entry' else 100.4
    calls = [];native_spies(monkeypatch, consumer, calls)
    real_import, real_read = builtins.__import__, admission._read
    def importing(name, globals=None, locals=None, fromlist=(), level=0):
        result = real_import(name, globals, locals, fromlist, level)
        if phase == 'lazy_import' and level == 1 and name == 'admission' and '_read' in fromlist:
            clock.now = cap + late
        return result
    def read_entry(*args, **kwargs):
        if phase == 'read_entry':clock.now = cap + late
        return real_read(*args, **kwargs)
    monkeypatch.setattr(builtins, '__import__', importing)
    monkeypatch.setattr(admission, '_read', read_entry)
    with pytest.raises(transport.Refusal, match='deadline'):
        getattr(transport, 'read_' + consumer)('unused.nl', enabled=enabled, budget=budget, deadline=cap)
    assert calls == []


@pytest.mark.parametrize('consumer', ['scip', 'discopt'])
@pytest.mark.parametrize('inherited,expected', [(None, 101.4), (110., 101.4), (101., 101.)])
def test_relative_budget_uses_original_entry_and_inherited_cap_only_tightens(monkeypatch, consumer, inherited, expected):
    clock = Clock();clock.now = 100.4
    monkeypatch.setattr(transport.time, 'perf_counter', clock)
    seen = [];real_import = builtins.__import__
    def importing(name, globals=None, locals=None, fromlist=(), level=0):
        result = real_import(name, globals, locals, fromlist, level)
        if level == 1 and name == 'admission' and '_read' in fromlist:clock.now = 100.6
        return result
    owner = NS(close=lambda: None)
    def read(path, backend, **kwargs):
        seen.append((backend, kwargs));return owner
    monkeypatch.setattr(builtins, '__import__', importing)
    monkeypatch.setattr(admission, '_read', read)
    # OFF deliberately has no O input: only inherited D can cap it.
    assert getattr(transport, 'read_' + consumer)('unused.nl', enabled=False, budget=1., deadline=inherited) is owner
    assert seen == [(consumer, {'enabled': False, 'form': 'monge', 'deadline': expected, 'started': 100.4})]
    assert getattr(admission, 'read_' + consumer) is getattr(transport, 'read_' + consumer)


@pytest.mark.parametrize('consumer', ['scip', 'discopt'])
def test_relative_only_budget_exhausted_by_lazy_import_is_not_renewed(monkeypatch, consumer):
    clock = Clock();monkeypatch.setattr(transport.time, 'perf_counter', clock)
    calls = [];native_spies(monkeypatch, consumer, calls)
    real_import = builtins.__import__
    def importing(name, globals=None, locals=None, fromlist=(), level=0):
        result = real_import(name, globals, locals, fromlist, level)
        if level == 1 and name == 'admission' and '_read' in fromlist:clock.now = 101.
        return result
    monkeypatch.setattr(builtins, '__import__', importing)
    with pytest.raises(transport.Refusal, match='deadline'):
        getattr(transport, 'read_' + consumer)('unused.nl', enabled=False, budget=1.)
    assert calls == []


@pytest.mark.parametrize('consumer', ['scip', 'discopt'])
@pytest.mark.parametrize('fails', [False, True])
def test_late_admission_does_not_start_ordinary_or_replacement(monkeypatch, consumer, fails):
    clock = Clock();monkeypatch.setattr(transport.time, 'perf_counter', clock)
    module = ModuleType('source_admission')
    module.Capabilities = lambda **kw: object()
    module.revalidate_source = lambda *a, **kw: None
    def admit(*a, **kw):
        assert kw['deadline'] == 101.
        clock.now = 101.
        if fails:raise ValueError('unsupported raw source')
        return object()
    module.admit_source = admit
    monkeypatch.setitem(sys.modules, 'source_admission', module)
    calls = [];native_spies(monkeypatch, consumer, calls)
    with pytest.raises(transport.Refusal, match='deadline'):
        getattr(transport, 'read_' + consumer)('unused.nl', enabled=True, budget=1., deadline=101.)
    assert calls == []


@pytest.mark.parametrize('consumer', ['scip', 'discopt'])
@pytest.mark.parametrize('status', ['off', 'declined', 'no_change', 'applied'])
def test_expiry_before_publication_disposes_every_returned_owner(monkeypatch, consumer, status):
    clock = Clock();monkeypatch.setattr(transport.time, 'perf_counter', clock)
    closed = []
    def read(*a, **kw):
        clock.now = kw['deadline']
        return NS(status=status, close=lambda: closed.append(status))
    monkeypatch.setattr(admission, '_read', read)
    with pytest.raises(transport.Refusal, match='deadline'):
        getattr(transport, 'read_' + consumer)('unused.nl', enabled=status != 'off', budget=1., deadline=101.)
    assert closed == [status]


@pytest.mark.parametrize('consumer', ['scip', 'discopt'])
@pytest.mark.parametrize('cap', [True, float('inf'), float('nan'), '101'])
def test_invalid_inherited_cap_refuses_before_lazy_import(monkeypatch, consumer, cap):
    calls = [];real_import = builtins.__import__
    def importing(name, globals=None, locals=None, fromlist=(), level=0):
        if level == 1 and name == 'admission':calls.append(name)
        return real_import(name, globals, locals, fromlist, level)
    monkeypatch.setattr(builtins, '__import__', importing)
    with pytest.raises(ValueError, match='finite absolute reader deadline'):
        getattr(transport, 'read_' + consumer)('unused.nl', deadline=cap)
    assert calls == []
