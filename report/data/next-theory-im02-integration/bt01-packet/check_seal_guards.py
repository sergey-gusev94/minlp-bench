#!/usr/bin/env python3
"""Regression for A1: real helpers must reject altered/missing/extra input evidence."""
from pathlib import Path
import tempfile,importlib.util,json,hashlib
P=Path(__file__).resolve().parent

def load(name):
 spec=importlib.util.spec_from_file_location('tested_'+name,P/(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def run():
 seal=load('seal');integrity=load('integrity');rejected=0
 (P/'scratch').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(dir=P/'scratch',prefix='seal-regression-') as tmp:
  root=Path(tmp);f=root/'inputs/notes/reviews/historical.md';f.parent.mkdir(parents=True);f.write_text('historical failure retained\n')
  seal.P=root;integrity.P=root
  def reset():
   f.write_text('historical failure retained\n');inv={'files':[seal.rec(f)]};(root/'input-inventory.json').write_text(json.dumps(inv))
   m={'files':[seal.rec(f),seal.rec(root/'input-inventory.json')]};(root/'content-manifest.json').write_text(json.dumps(m));return m
  def refuse(call):
   nonlocal rejected
   try:call()
   except (AssertionError,FileNotFoundError):rejected+=1;return
   raise AssertionError('tampered evidence was accepted')
  m=reset();seal.check(m);assert integrity.run()['status']=='PASS'
  assert 'inputs/notes/reviews/historical.md' in {str(p.relative_to(root)) for p in seal.content_files()}
  f.write_text('changed historical verdict\n');refuse(lambda:seal.check(m));refuse(integrity.run)
  # Defense in depth: inventory verification must reject the original indirect-only defect too.
  m=reset();m['files']=[seal.rec(root/'input-inventory.json')];(root/'content-manifest.json').write_text(json.dumps(m));seal.check(m);integrity.run()
  f.write_text('changed indirect verdict\n');refuse(lambda:seal.check(m));refuse(integrity.run)
  m=reset();f.unlink();refuse(lambda:seal.check(m));refuse(integrity.run)
  m=reset();extra=f.with_name('unlisted.md');extra.write_text('extra evidence\n');refuse(lambda:seal.check(m));refuse(integrity.run)
 return {'status':'PASS','tamper_missing_extra_refusals':rejected,'scope':'actual corrected seal/integrity helpers on isolated local fixture','independent_final_review':False}
if __name__=='__main__':print(json.dumps(run(),indent=2))
