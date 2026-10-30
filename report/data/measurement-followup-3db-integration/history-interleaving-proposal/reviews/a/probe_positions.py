"""Independent disposable adversarial probe: declared first owner vs physical row."""
from pathlib import Path
import copy
import csv
import io
import inspect
import json
import os
import subprocess
import sys
import textwrap

B = Path(__file__).resolve().parents[2]
os.environ['GIT_DIR'] = subprocess.check_output(['git','-C','/home/sgusev/repo/minlp-bench','rev-parse','--absolute-git-dir'],text=True).strip()
sys.path.insert(0,str(B/'proposed/report/tools'))
import check_topic_report as checker
import measured_extension as ext
import source_history as history
import test_measured_extension as admissions
from test_interleaving import InterleavingTests

InterleavingTests.setUpClass()
case = InterleavingTests('test_schema2_identity_and_noop_schema3_migration')
try:
    case.setUp()
    try:
        source = textwrap.dedent(inspect.getsource(admissions.ExtensionTests.valid_addition))
        source = source.replace('synthetic-extension','synthetic-second').replace('999999','999998').replace("'a' * 40", "'d' * 40")
        scope = dict(admissions.__dict__)
        exec(source,scope)
        scope['valid_addition'](case)
        case.descriptor['positions'].append({'kind':'first','feature':'discopt-synthetic-second','matrix_index':66,'ledger_index':77})
        case.approve_history()
        assert checker.check(case.report)['current']['documents']['main']['solver_features'] == 45
        original_matrix = (case.root / ext.REGISTRIES[2]).read_bytes()
        original_ledger = (case.root / ext.REGISTRIES[3]).read_bytes()
        matrix = case.read(ext.REGISTRIES[2]);matrix[-2:] = reversed(matrix[-2:])
        case.write(ext.REGISTRIES[2], matrix)
        fields,rows = ext.ledger_bytes(original_ledger)
        out = io.StringIO(newline='');writer = csv.DictWriter(out,fields,lineterminator='\n')
        writer.writerows(rows[-2:]);suffix = out.getvalue().encode()
        assert original_ledger.endswith(suffix)
        out = io.StringIO(newline='');writer = csv.DictWriter(out,fields,lineterminator='\n')
        writer.writerows(reversed(rows[-2:]))
        case.write(ext.REGISTRIES[3], original_ledger[:-len(suffix)] + out.getvalue().encode())
        # Do not repin or alter either descriptor after this physical reorder.
        result = checker.check(case.report)
        print(json.dumps({'unapproved_physical_reorder_accepted': True,
                          'history_pin_unchanged': history.HISTORY_SHA256,
                          'tranche_pin_unchanged': ext.TRANCHE_SHA256}))
        case.write(ext.REGISTRIES[2], original_matrix)
        case.write(ext.REGISTRIES[3], original_ledger)
        # Preserve physical matrix/ledger and all receipt/source/data bytes; forge
        # plan ownership while maintaining both admitted features and counts.
        last = case.descriptor['positions'][-2:]
        last[0]['feature'],last[1]['feature'] = last[1]['feature'],last[0]['feature']
        case.tranche['admissions'][-2:] = reversed(case.tranche['admissions'][-2:])
        case.approve_descriptor()
        case.approve_history()
        result = checker.check(case.report)
        matrix = case.read(ext.REGISTRIES[2])
        _,ledger = ext.ledger_bytes((case.root/ext.REGISTRIES[3]).read_bytes())
        output = {'unexpected_acceptance':True,'claims_vs_physical':[{'claim':p,'matrix_feature':matrix[p['matrix_index']]['feature'],'ledger_feature':ledger[p['ledger_index']]['solver']+'-'+ledger[p['ledger_index']]['name']} for p in last],'current':result['current']}
        print(json.dumps(output,indent=2))
    finally: case.tearDown()
finally: InterleavingTests.tearDownClass()
