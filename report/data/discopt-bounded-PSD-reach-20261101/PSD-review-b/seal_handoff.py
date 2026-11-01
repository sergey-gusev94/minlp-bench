"""Fresh terminal publisher: writes only this review's receipt and seal."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path(__file__).resolve().parent

def sha(b):
    return hashlib.sha256(b).hexdigest()

def read(name):
    return json.loads((OUT/name).read_bytes())

def dump(name, value):
    with (OUT/name).open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')

def record(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(OUT)), bytes=len(b), sha256=sha(b))

def main():
    review = read('review.json')
    check = read('exact-checks.json')
    first = read('integrity-before.json')
    last = read('integrity-final.json')
    before = read('preservation-before.json')
    after = read('preservation-final.json')
    assert review['verdict'] == 'PASS' and review['full_scope']
    assert check['status'] == first['status'] == last['status'] == 'PASS'
    for field in ['candidate_manifest_sha256','manifest_checks','retained_bindings','raw_originals','reused_DD_reviews','source_git_blob_checks']:
        assert first[field] == last[field], field
    assert before['files'] == after['files'] and before['manifest_sha256'] == after['manifest_sha256']
    assert after['protected_count'] == 476 and not after['protected_staged']
    handoff = '''Review B is complete and sealed: **PASS for the complete assigned new PSD diagnostic scope**, with no blocking finding or required correction. The supported disposition remains **DEFER**, `ready_for_code=false`, with no production seed.

Read `review.md`, `review.json`, `exact-checks.json` and `receipt.json`. Fresh stdlib arithmetic verifies all 33 matrices: 26 cross forms are indefinite and seven diagonal forms have a negative entry. Every matrix has independently checked published and reviewer-selected witnesses, exact negative principal minors and source-AST second differences. The prior DD reviews are reused only for unchanged identity-bound source/mathematics/history coverage.

One nonblocking observation concerns research allocation accounting: row allocation precedes its charge and positive-pivot temporary slices lack separate reservations. The packet already withholds native cost qualification; the exact negative result and DEFER are unaffected. The complete review also preserves the D=0 versus clipped-producer distinction, all refusals/failures, 84 unexamined candidates, unknown working boxes and numerical/backend/speed limits.

The candidate manifest remains `fd16cfdf6682b85687969dc4503f5f8ddb48c6ce95bdcbc902969cc40f645608`. Initial and terminal binding checks pass. All 476 original protected report files remain byte-exact and unstaged. Harness HEAD and cached measured-runner ref remain `255831890a6a446257916e8f9e2df039976a9456`; no live remote read occurred.

Only this assigned output directory was written. No sibling current PSD review was read, no child was started, no saved program was executed/imported, no native/solver/build/server or new corpus investigation occurred, and no source/runtime/shared-report/index/ref/PR change or deletion occurred. The resolved fresh-checker assertion incident and exact failed version/log remain retained.

`MANIFEST.json` hashes every output payload except itself and `SEAL.json`. `SEAL.json` binds the manifest and receipt. ROOT owns reconciliation and actual report adoption; neither production nor report readiness is granted here. Work stops at this handoff.
'''
    with (OUT/'HANDOFF.md').open('x') as f:
        f.write(handoff)
    payload = [record(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name not in ['receipt.json','MANIFEST.json','SEAL.json']]
    receipt = dict(utc=datetime.now(timezone.utc).isoformat(), reviewer='PSD-review-b', verdict='PASS', full_scope=True, complete_assigned_scope=True, diagnostic_decision='DEFER', blocking_findings=0, required_corrections=[], nonblocking_cost_observations=1, candidate_root=review['candidate_root'], candidate_manifest_sha256=last['candidate_manifest_sha256'], task_sha256=sha((OUT/'TASK.md').read_bytes()), source_head='3af5f78725ad300f6a569a054a960e03374d55cd', reused_DD_reviews=last['reused_DD_reviews'], scope=review['scope'], checks=check['totals'], exact_source_max_integer_bits=check['independent_source_arithmetic_max_bits'], reviewer_operations=check['independent_checked_operations'], terminal_input_integrity_sha256=sha((OUT/'integrity-final.json').read_bytes()), terminal_preservation_sha256=sha((OUT/'preservation-final.json').read_bytes()), protected_originals_exact_unstaged=476, writes_only=str(OUT), current_PSD_sibling_reviews_read=False, children=0, historical_or_author_programs_executed_or_imported=0, native_solver_server_calls=0, builds=0, new_corpus_investigations=0, mutations_to_source_runtime_report_index_registry_ledger_pins_refs_PRs=False, external_messages=0, deletions=[], ready_for_code=False, production_seed=None, actual_report_gate='PENDING_ROOT_ADOPTION_AND_REVIEW', artifacts=payload)
    dump('receipt.json', receipt)
    rows = [record(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json']]
    dump('MANIFEST.json', dict(schema=1, scope='Complete private independent scoped PSD diagnostic review B', exclusions=['MANIFEST.json','SEAL.json'], task_sha256=receipt['task_sha256'], candidate_manifest_sha256=receipt['candidate_manifest_sha256'], files=rows))
    dump('SEAL.json', dict(schema=1, utc=datetime.now(timezone.utc).isoformat(), status='SEALED_COMPLETE_INDEPENDENT_PSD_REVIEW_B_PASS_DEFER', full_scope=True, verdict='PASS', diagnostic_decision='DEFER', manifest='MANIFEST.json', manifest_sha256=sha((OUT/'MANIFEST.json').read_bytes()), receipt_sha256=sha((OUT/'receipt.json').read_bytes()), review_sha256=sha((OUT/'review.md').read_bytes()), task_sha256=receipt['task_sha256'], candidate_manifest_sha256=receipt['candidate_manifest_sha256'], payload_files=len(rows), payload_bytes=sum(r['bytes'] for r in rows), protected_originals_exact_unstaged=476, ready_for_code=False, production_seed=None, actual_report_gate='PENDING_ROOT_ADOPTION_AND_REVIEW'))
    # Readback closure, including every member, without executing any evidence.
    seal = read('SEAL.json')
    assert seal['manifest_sha256'] == sha((OUT/'MANIFEST.json').read_bytes())
    assert seal['receipt_sha256'] == sha((OUT/'receipt.json').read_bytes())
    assert {r['path'] for r in rows} | {'MANIFEST.json','SEAL.json'} == {str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file()}
    for r in read('MANIFEST.json')['files']:
        p = OUT/r['path']
        assert record(p) == r
    print(json.dumps(seal))

if __name__ == '__main__':
    main()
