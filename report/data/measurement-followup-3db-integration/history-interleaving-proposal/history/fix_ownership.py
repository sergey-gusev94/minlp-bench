from pathlib import Path
import ast
import io
import json
import shutil
import tokenize

B=Path(__file__).parent
old=json.loads((B/'payload-manifest.json').read_bytes())
archive=B/'history/reviewed-v1'
for name in [*old['files'],'payload-manifest.json','freeze.json']:
 p=archive/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(B/name,p)
p=B/'proposed/report/tools/source_history.py';s=p.read_text().replace("            record = matrix[position['matrix_index']]\n", "            record = matrix[position['matrix_index']]\n            event = ledger[position['ledger_index']]\n            v1.require(record['feature'] == position['feature']\n                       and event['solver'] + '-' + event['name'] == position['feature'], 'physical first row ownership')\n",1);p.write_text(s)
p=B/'proposed/report/tools/test_measured_extension.py';s=p.read_text();a=s.index('    def valid_addition(self):');b=s.index('    def reseal_source',a)
function=s[a:b]
# Parameterize only the existing fixture identities, not acceptance semantics.
function=function.replace('def valid_addition(self):', "def valid_addition(self, name='synthetic-extension', run='999999', candidate='a' * 40):")
lines=function.splitlines(True)
offsets=[0]
for line in lines:offsets.append(offsets[-1]+len(line))
changes=[]
for token in tokenize.generate_tokens(io.StringIO(function).readline):
 if token.type!=tokenize.STRING or token.start[0]==1:continue
 value=ast.literal_eval(token.string)
 if 'synthetic-extension' in value:
  # repr keeps the existing literal backslashes; f-strings escape TeX braces.
  value=value.replace('{','{{').replace('}','}}').replace('synthetic-extension','{name}')
  text='f'+repr(value)
 elif value=='999999':text='run'
 else:continue
 changes.append((offsets[token.start[0]-1]+token.start[1],offsets[token.end[0]-1]+token.end[1],text))
for start,end,text in reversed(changes):function=function[:start]+text+function[end:]
function=function.replace("'a' * 40",'candidate')
function=function.replace('candidate=candidate',"candidate='a' * 40",1)
# Canonical artifact paths must use the parameterized run, including path suffixes.
function=function.replace('/999999', '/{run}')
function=function.replace("f'report/data/{name}/review-'", "f'report/data/{name}/review-'")
s=s[:a]+function+s[b:];p.write_text(s)
p=B/'proposed/report/tools/test_interleaving.py';s=p.read_text();pos=s.index('    def test_positions_reject')
s=s[:pos]+'''    def add_second_first(self, run='999998'):
        self.valid_addition(name='synthetic-second', run=run, candidate='d' * 40)
        self.descriptor['positions'].append({'kind': 'first', 'feature': 'discopt-synthetic-second',
                                             'matrix_index': 66, 'ledger_index': 77})
        self.approve_history()

    def test_two_later_first_admissions_bind_both_physical_rows_under_unchanged_pins(self):
        self.add_second_first()
        self.assertEqual(checker.check(self.report)['current']['documents']['main']['solver_features'], 45)
        matrix = self.read(ext.REGISTRIES[2])
        ledger_bytes = (self.root / ext.REGISTRIES[3]).read_bytes()
        ledger_lines = ledger_bytes.splitlines(keepends=True)
        for change_matrix, change_ledger in ((True, False), (False, True), (True, True)):
            if change_matrix:
                rows = copy.deepcopy(matrix);rows[-2:] = rows[-2:][::-1]
                self.write(ext.REGISTRIES[2], rows)
            if change_ledger:
                rows = ledger_lines[:-2] + ledger_lines[-2:][::-1]
                self.write(ext.REGISTRIES[3], b''.join(rows))
            with self.subTest(matrix=change_matrix, ledger=change_ledger), self.assertRaisesRegex(ValueError, 'physical first row ownership'):
                checker.check(self.report)
            self.write(ext.REGISTRIES[2], matrix);self.write(ext.REGISTRIES[3], ledger_bytes)
        first, second = self.descriptor['positions'][-2:]
        first['feature'], second['feature'] = second['feature'], first['feature']
        self.tranche['admissions'][-2:] = self.tranche['admissions'][-2:][::-1]
        self.approve_descriptor();self.approve_history()
        with self.assertRaisesRegex(ValueError, 'physical first row ownership'): checker.check(self.report)

    def test_later_first_admissions_cannot_count_one_workflow_twice(self):
        self.add_second_first(run='999999')
        with self.assertRaisesRegex(ValueError, 'first admission requires unused measurement'):
            checker.check(self.report)

''' + s[pos:];p.write_text(s)
