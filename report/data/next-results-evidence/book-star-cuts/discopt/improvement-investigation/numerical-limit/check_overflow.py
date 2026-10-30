"""Pure adverse check of a wider frozen-exporter refusal limit; no native call."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "source/python/discopt/_relax/book_cuts.py"
spec = importlib.util.spec_from_file_location("frozen_export_limit", source)
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)
row = {1: Q(1), 0: Q(-6), -1: Q(9)}  # (x - 3)^2 >= 0 on the square graph
point = [Q(3), Q(0)]
ranges = {0: (-Q(10) ** 308, Q(10) ** 308), 1: (Q(0), Q(10) ** 616)}
try:
    result = book._export(row, point, ranges, {1})
except OverflowError as error:
    outcome = {"exception": type(error).__name__, "message": str(error)}
else:
    raise AssertionError(f"expected the frozen refusal edge case, got {result}")
print(json.dumps({
    "status": "REPRODUCED_UNCAUGHT_OVERFLOW",
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "row": "q - 6*x + 9 >= 0",
    "query": {"x": 3, "q": 0},
    "graph_ranges": {"x": "[-10^308, 10^308]", "q": "[0, 10^616]"},
    "no_row_returned": True,
    "actual_native_producer_reach": "UNESTABLISHED",
    "scope": "direct pure _export boundary only; no solver execution or production fix",
    **outcome,
}, indent=2, sort_keys=True))
