"""The new observable native regression must fail on the unchanged old exporter."""
import importlib.util
from pathlib import Path
import pytest
from discopt._relax import book_cuts
frozen=Path(__file__).resolve().parents[1]/'source/book/python/discopt/_relax/book_cuts.py'
spec=importlib.util.spec_from_file_location('old_exporter',frozen)
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
book_cuts._export=old._export
raise SystemExit(pytest.main(['python/tests/test_book_cuts.py::test_native_fixed_source_with_large_graph_reserve_refuses','-q']))
