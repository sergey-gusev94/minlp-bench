"""Replay captured author checks with writes confined to receipts/. Not a review."""
from pathlib import Path
import contextlib,io,json,runpy,hashlib
P=Path(__file__).resolve().parent
N=P/'inputs/notes'
J=N/'research-20261026-joint-convexification/directions'
R=P/'receipts';R.mkdir(exist_ok=True)
write=Path.write_text
for name,filename in [('pump-head-band-cuts','check_exact.py'),('pump-order-anchor-strength','check.py'),('pump-band-exact-followup','check_exact.py')]:
 source=J/name/filename
 stream=io.StringIO()
 def restricted(self,data,*args,**kwargs):
  if self.resolve()!=(source.parent/'certificate.json').resolve(): raise RuntimeError(f'Unexpected write {self}')
  return write(R/(name+'-replay-certificate.json'),data,*args,**kwargs)
 try:
  Path.write_text=restricted
  with contextlib.redirect_stdout(stream):runpy.run_path(str(source),run_name='__main__')
 finally:Path.write_text=write
 (R/(name+'-stdout.txt')).write_text(stream.getvalue())
 print(name+': PASS')
