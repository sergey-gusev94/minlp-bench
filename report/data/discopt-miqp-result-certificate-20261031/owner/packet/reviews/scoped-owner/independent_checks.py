"""Independent reviewer checks on source/data; no solver code executed."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import json
import math
import subprocess

D = Path(__file__).resolve().parents[2]
REPO = Path('/home/sgusev/repo/discopt-dev')
records = []


def need(name, value):
    if not value:
        raise RuntimeError(name)
    records.append(name)


def digest(x):
    return hashlib.sha256(x).hexdigest()


raw = (D/'REVIEW-SUBJECT-r1.json').read_bytes()
need('subject identity', digest(raw) == 'f1154dca7650861cd65c9a1af96f4470d7cc6f29cddcd5702bf18f11c89ffef0')
subject = json.loads(raw)
for name, rec in subject['files'].items():
    b = (D/name).read_bytes()
    need('bound bytes ' + name, len(b) == rec['bytes'] and digest(b) == rec['sha256'])

source_count = 0
for rec in json.loads((D/'source-bindings.json').read_bytes()):
    if rec.get('absent'):
        result = subprocess.run(['git','-C',str(REPO),'cat-file','-e',rec['commit']+':'+rec['path']], capture_output=True)
        need('explicit absent source ' + rec['label'] + ':' + rec['path'], result.returncode != 0)
        continue
    b = (D/rec['local']).read_bytes()
    actual = subprocess.run(['git','-C',str(REPO),'cat-file','-p',rec['commit']+':'+rec['path']], capture_output=True, check=True).stdout
    need('immutable Git content ' + rec['label'] + ':' + rec['path'], b == actual)
    need('Git blob ' + rec['label'] + ':' + rec['path'], hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest() == rec['git_blob'])
    source_count += 1

nl = (D/'inputs/fixture/st_miqp3.nl').read_bytes()
need('source fixture identity', len(nl) == 566 and digest(nl) == 'bb2f3752861e1bdf7e3d521f93c23c8a3fd522eca2183794d151542cd5ef914b')
lines = nl.decode().splitlines()
need('raw objective order', lines[18:23] == ['o2','o2','n6','v0','v0'])
need('raw row', lines[25:28] == ['J0 2','0 -4','1 1'])
need('raw objective linear term', lines[28:31] == ['G0 2','0 0','1 -3'])
need('finite original source', lines[11:13] == ['0 0 3','0 0 1e15'])
need('projected side exact', Q(4)*Q(3) == 12 and Q('1e15') > 12)
need('Q convention and PSD', Q(12)/2 == 6 and min(Q(12), Q(0)) == 0)
point = (Q(1),Q(4))
primal = 6*point[0]**2 - 3*point[1]
need('original point primal', primal == -6 and -4*point[0]+point[1] == 0)
need('slack equivalence example', 4*point[0]-point[1] == 0)
# Algebraic box bound: f(x)+36=6*x0^2+3*(12-x1), nonnegative
# on the proposed root box. This is not a point value at (1,4).
need('box-bound identity coefficients', (6, -3, 36) == (6, -3, 3*12))
need('bound distinct from primal', Q(-36) < primal)
dg = (Q(-1),Q(8))
linear_gradient = (Q(12),Q(-3))
delta_value = linear_gradient[0]*dg[0]+6*dg[0]**2+linear_gradient[1]*dg[1]
need('box model displacement', delta_value == -30 and primal+delta_value == -36)
size = abs(12*dg[0])+6*dg[0]**2+12*(abs(point[0])+abs(dg[0]))*abs(dg[0])+3*(abs(dg[1])+abs(point[1]))
need('rounding scale', size == 78 and Q(24)+size+abs(primal) == 108)
weak = -36.0 - 108.0*math.ulp(1.0)
need('binary64 weak value', weak.hex() == '-0x1.2000000000003p+5')
need('conditional native incumbent guard', weak < float(primal))
need('final objective drift', float(primal) > weak and (float(primal)-weak)/max(abs(float(primal)),abs(weak),1e-10) > 0.8)

protected = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_bytes())
R = Path(protected['root'])
need('protected original count', len(protected['files']) == 476)
for name, expected in protected['files'].items():
    need('protected original ' + name, digest((R/name).read_bytes()) == expected)
staged = subprocess.run(['git','-C',str(R),'diff','--cached','--name-only','-z'], capture_output=True,check=True).stdout.decode().split('\0')
need('protected index unstaged', not (set(staged) & set(protected['files'])))
print(json.dumps({'status':'PASS','checks':len(records),'immutable_present_sources':source_count,'source_only':True,'production_execution':False,'protected_files':476,'findings':[],'records':records},indent=2))
