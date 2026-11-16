"""The shared proof source and its header dependency invalidate both caches."""
import bench


def test_shared_engine_and_boost_are_in_build_identity(tmp_path, monkeypatch):
    for files in bench.RECIPES.values():
        for name in files:
            target = tmp_path / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(name)
    scip_lock = tmp_path / 'scip-deps.lock'
    discopt_lock = tmp_path / 'discopt-deps.lock'
    scip_lock.write_text('# a comment\n@EXPLICIT\nboost-v1\n')
    discopt_lock.write_text('compiler-v1\n')
    monkeypatch.setattr(bench, 'ROOT', tmp_path)
    monkeypatch.setattr(bench, 'DEPS_LOCK', scip_lock)
    monkeypatch.setattr(bench, 'DISCOPT_DEPS_LOCK', discopt_lock)
    before = {s: bench.recipe(s) for s in ('scip', 'discopt')}
    scip_lock.write_text('# another comment\n@EXPLICIT\nboost-v1\n')
    assert before == {s: bench.recipe(s) for s in before}
    scip_lock.write_text('boost-v2\n')
    after_boost = {s: bench.recipe(s) for s in before}
    assert all(before[s] != after_boost[s] for s in before)
    (tmp_path / 'certified/lowdim/lowdim.cpp').write_text('changed proof code')
    assert all(after_boost[s] != bench.recipe(s) for s in before)
