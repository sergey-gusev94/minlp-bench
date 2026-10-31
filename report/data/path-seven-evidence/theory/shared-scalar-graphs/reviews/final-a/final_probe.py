"""Renewed reviewer A probes; never writes sealed or earlier review bytes."""
from decimal import Decimal
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import math
import runpy
import sys

D = Path(__file__).resolve().parent
R = D.parents[1]
CURRENT = '2af304c720030fd407a052fb7c7f034cb41d4b523a0f69561066a9138153e25c'
PREVIOUS = '5ac59b2fb2b30545b95175214c7c3cc4aa8e4aabfa0cd496b77e5e78212ee7ea'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(R/'content-manifest.json') == CURRENT
prior_files = {p: sha(D/p) for p in ('review.md', 'receipt.json', 'verification.json',
               'independent_probe.py', 'independent-results.json',
               'source-check.json', 'helper-boundary.json')}

# Rerun the complete independently authored prior probes against current code.
# Only its expected manifest and result destination are changed in memory.
source = (D/'independent_probe.py').read_text()
assert source.count(PREVIOUS) == 1
assert source.count("OUT/'independent-results.json'") == 1
source = source.replace(PREVIOUS, CURRENT).replace(
    "OUT/'independent-results.json'", "OUT/'final-recheck-results.json'")
exec(compile(source, str(D/'independent_probe.py'), 'exec'),
     {'__file__': str(D/'independent_probe.py'), '__name__': 'reviewer_a_renewed'})

export = runpy.run_path(str(R/'check.py'))['export_leq']
max64 = Q(sys.float_info.max)
tiny64 = Q(math.nextafter(0.0, 1.0))
refusals = [
    ('original missing-box witness', [Q(1, 3)], -1, []),
    ('extra box', [1], 0, [(0, 1), (0, 1)]),
    ('box supplied for empty row', [], 0, [(0, 1)]),
    ('zero endpoint count', [1], 0, [()]),
    ('one endpoint', [1], 0, [(0,)]),
    ('three endpoints', [1], 0, [(0, 1, 2)]),
    ('reversed box', [1], 0, [(3, -1)]),
    ('no coefficient iterable', None, 0, []),
    ('no boxes iterable', [1], 0, None),
    ('scalar box', [1], 0, [1]),
    ('null coefficient', [None], 0, [(0, 1)]),
    ('null RHS', [1], None, [(0, 1)]),
    ('null endpoint', [1], 0, [(None, 1)]),
    ('complex coefficient', [1+1j], 0, [(0, 1)]),
    ('bad endpoint text', [1], 0, [('broken', 1)]),
    ('coefficient conversion overflow', [10**1000], 0, [(0, 1)]),
    ('RHS conversion overflow', [1], 10**1000, [(0, 1)]),
    ('RHS final upward overflow', [1], max64+1, [(0, 1)]),
    ('compensation RHS final upward overflow', [Q(1, 3)], max64, [(-10, -10)]),
    ('large compensation overflow', [Q(1, 3)], 0, [(-10**1000, 0)]),
]
for bad in (float('nan'), float('inf'), -float('inf'),
            Decimal('NaN'), Decimal('Infinity'), -Decimal('Infinity')):
    refusals.extend([
        ('nonfinite coefficient '+str(bad), [bad], 0, [(0, 1)]),
        ('nonfinite RHS '+str(bad), [1], bad, [(0, 1)]),
        ('nonfinite lower '+str(bad), [1], 0, [(bad, 1)]),
        ('nonfinite upper '+str(bad), [1], 0, [(0, bad)]),
    ])
outcomes = []
for label, c, b, box in refusals:
    try:
        export(c, b, box)
    except ValueError as exc:
        outcomes.append({'case': label, 'status': 'REFUSED', 'exception': str(exc)})
    else:
        raise AssertionError(('unsafe/malformed export accepted', label))

valid = [
    ('normal negative RHS', [Q(1, 3)], Q(-1), [(Q(-3), Q(4))]),
    ('exact max coefficient', [max64], 0, [(Q(-1), Q(1))]),
    ('finite rounded coefficient above max', [max64+1], 0, [(Q(-1), Q(1))]),
    ('exact max RHS', [1], max64, [(Q(0), Q(1))]),
    ('negative below-max RHS rounds upward', [1], -max64-1, [(Q(0), Q(1))]),
    ('positive tiny RHS rounds upward', [1], tiny64/4, [(Q(-1), Q(1))]),
    ('negative tiny RHS rounds upward', [1], -tiny64/4, [(Q(-1), Q(1))]),
    ('underflowed coefficient compensation', [tiny64/64], 0, [(Q(-7), Q(5))]),
    ('fixed box', [Q(-2, 7)], Q(-3, 11), [(Q(9), Q(9))]),
    ('empty coefficient row', [], Q(-1, 3), []),
    ('three dimensions mixed signs', [Q(1, 3), Q(-2, 7), Q(1, 2**1080)],
       Q(-5, 11), [(Q(-4), Q(2)), (Q(-8), Q(-3)), (Q(1), Q(5))]),
]
accepted = []
for label, c, b, boxes in valid:
    C, B = export(c, b, boxes)
    assert len(C) == len(c)
    assert math.isfinite(float(B)) and all(math.isfinite(float(cc)) for cc in C)
    assert all(Q(float(cc)) == cc for cc in C) and Q(float(B)) == B
    error = sum(max((cc-rr)*lo, (cc-rr)*hi)
                for cc, rr, (lo, hi) in zip(C, c, boxes))
    assert B >= b+error
    for point in product(*boxes):
        assert sum((cc-rr)*x for cc, rr, x in zip(C, c, point)) <= B-b
    accepted.append({'case': label, 'status': 'FINITE_CERTIFIED'})

for p, digest in prior_files.items():
    assert sha(D/p) == digest, ('earlier review overwritten', p)
manifest = json.loads((R/'content-manifest.json').read_text())
for rel, digest in manifest['files'].items():
    assert sha(R/rel) == digest, ('sealed file changed', rel)
results = {'status': 'PASS', 'content_manifest_sha256': CURRENT,
           'refusal_cases': len(outcomes), 'refusals': outcomes,
           'accepted_finite_cases': len(accepted), 'accepted': accepted,
           'original_A_N1': 'RESOLVED: missing box now raises ValueError',
           'outward_overflow': 'REFUSED for direct and compensated RHS',
           'earlier_review_artifacts_unchanged': prior_files,
           'sealed_content_unchanged': True}
(D/'final-export-results.json').write_text(json.dumps(results, indent=2)+'\n')
print(json.dumps({k: v for k, v in results.items() if k not in ('refusals', 'accepted',
                  'earlier_review_artifacts_unchanged')}, indent=2))
