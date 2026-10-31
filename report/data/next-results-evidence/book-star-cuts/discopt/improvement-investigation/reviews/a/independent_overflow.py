"""Pure adverse boundary check, independent of any author reproducer."""
import hashlib
import importlib.util
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
P = HERE.parent.parent
SOURCE = P / 'source/python/discopt/_relax/book_cuts.py'
spec = importlib.util.spec_from_file_location('review_overflow_book', SOURCE)
book = importlib.util.module_from_spec(spec)
spec.loader.exec_module(book)
row = {1: Q(1), 0: Q(-6), -1: Q(9)}
point = [Q(3), Q(0)]
ranges = {0: (-Q(10)**308, Q(10)**308), 1: (Q(0), Q(10)**616)}
normal = {k: v/9 for k, v in row.items()}
coefficient = {k: Q(float(v)) for k, v in normal.items() if k != -1}
target = -normal[-1] + sum(min((coefficient[k]-normal[k])*x for x in ranges[k]) for k in coefficient)
assert max(target.numerator.bit_length(), target.denominator.bit_length()) < book.MAX_BITS
try:
    result = book._export(row, point, ranges, {1})
except OverflowError as exc:
    result = {'exception': type(exc).__name__, 'message': str(exc)}
else:
    raise AssertionError('expected a conversion overflow rather than silent acceptance')
output = {
    'status': 'REPRODUCED_UNCAUGHT_OVERFLOW',
    'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'exception': result,
    'exact_directed_rhs': str(target),
    'rhs_checked_bits': max(target.numerator.bit_length(), target.denominator.bit_length()),
    'scope': 'direct pure exporter boundary only; no admitted producer/default-route native reach established',
    'consequence': 'exception before row return; no invalid row produced',
    'production_authority': False,
}
(HERE/'overflow-results.json').write_text(json.dumps(output, indent=2)+'\n')
print(json.dumps({k:v for k,v in output.items() if k!='exact_directed_rhs'}, indent=2))
