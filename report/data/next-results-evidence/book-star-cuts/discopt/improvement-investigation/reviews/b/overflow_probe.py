"""Pure frozen-exporter edge case; no solver package or native execution."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Q
from pathlib import Path
import hashlib, importlib.util, json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent.parent/'source/python/discopt/_relax/book_cuts.py'
loader=importlib.util.spec_from_file_location('frozen_pure_export',SOURCE)
book=importlib.util.module_from_spec(loader)
loader.loader.exec_module(book)
R=Q(10)**308
row={2:Q(1),0:Q(-6),-1:Q(9)}
point=[Q(3),Q(0),Q(0)]
ranges={0:(-R,R),2:(Q(0),R*R)}
scale=Q(9)
diagonal_error=Q(float(Q(1)/scale))-Q(1)/scale
assert diagonal_error<0
result={
    'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'exact_row':'q - 6*x + 9 >= 0',
    'graph_identity':'(x - 3)^2 >= 0',
    'query':{'x':3,'q':0},
    'graph_ranges':{'x':['-10^308','10^308'],'q':['0','10^616']},
    'rational_bit_cap':book.MAX_BITS,
    'normalized_square_coefficient_error':str(diagonal_error),
    'expected_safe_behavior':'refuse row without proof consequence',
    'native_producer_or_default_route_exposure':'not established; no solver run',
    'invalid_row_exported':False,
    'scope':'pre-existing pure-helper numerical limit; no production change or native qualification',
}
try:
    returned=book._export(row,point,ranges,{2})
except Exception as error:
    result['observed_exception']=type(error).__name__
    result['message']=str(error)
    assert isinstance(error,OverflowError)
else:
    raise AssertionError('expected frozen-source OverflowError, got '+repr(returned))
(HERE/'overflow-evidence.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
