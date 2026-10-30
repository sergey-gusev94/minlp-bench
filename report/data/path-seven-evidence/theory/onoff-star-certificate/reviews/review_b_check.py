"""Independent reviewer B checks. Writes only this review directory."""
from pathlib import Path
import hashlib,json,runpy,sys,random,types
from fractions import Fraction as F
R=Path(__file__).resolve().parents[1]
def require(v,m):
 if not v:raise RuntimeError(m)
manifest=R/'subject-hashes.json';digest=hashlib.sha256(manifest.read_bytes()).hexdigest()
require(digest=='e05d50152eeb0e409149a956640161c2d49d33c443eccef589c69dec57cd4100','subject manifest')
files=json.loads(manifest.read_text())['files']
for row in files:
 raw=(R/row['path']).read_bytes();require(len(raw)==row['bytes']and hashlib.sha256(raw).hexdigest()==row['sha256'],'subject content '+row['path'])
print('SUBJECT PASS',digest,len(files))
# Rerun the whole pure checker, redirecting only its result write away from sealed evidence.
old_write=Path.write_text
expected=R/'evidence/math-results.json'
def redirected_write(path,data,*args,**kwargs):
 require(path==expected,'unexpected write by math checker')
 return old_write(R/'reviews/review-b-math-results.json',data,*args,**kwargs)
Path.write_text=redirected_write
try:runpy.run_path(str(R/'checks/run_math.py'),run_name='review_b_math')
finally:Path.write_text=old_write
sys.path.insert(0,str(R/'checks'));from research import point_interval
from onoff_star import certify,Refused
# Additional arbitrary all-active points: zero/interior/capacity, tight/slack/infeasible coupling.
rng=random.Random(101003);comparisons=0;contains=0;slack=0
for j in range(80):
 feeds=tuple((rng.randint(1,3),rng.randint(-5,4),rng.randint(-2,3),rng.randint(1,4),rng.randint(1,2))for _ in range(1+j%2))
 sink=(rng.randint(1,3),rng.randint(-7,3),rng.randint(-2,3),rng.randint(1,4))
 p=(feeds,sink,rng.randint(-2,2),F(1,7),())
 for k in range(10):
  point=tuple((F(b[3])*rng.choice([F(0),F(1,2),F(1)]),1)for b in feeds+(sink,))
  interval=point_interval(p,point)
  residual=point[-1][0]-sum((F(b[4])*point[i][0]for i,b in enumerate(feeds)),F(0))-p[2]
  slack+=residual<0
  for lam in (F(0),F(1,3),F(1),F(2),F(3),F(6)):
   member=interval is not None and interval[0]<=lam and(interval[1]is None or lam<=interval[1])
   try:certify(p,lam,point);accepted=True
   except Refused:accepted=False
   require(member==accepted,'arbitrary all-active interval disagreement')
   comparisons+=1;contains+=member
print('INDEPENDENT INTERVAL PASS',comparisons,'comparisons',contains,'accepted multiplier-point pairs',slack,'slack point cases')
# Read-only artifact/corpus and immutable source checks, no solver processes.
runpy.run_path(str(R/'checks/verify_artifacts.py'),run_name='review_b_artifacts')
# Ensure test execution has not modified any sealed content.
for row in files:
 raw=(R/row['path']).read_bytes();require(len(raw)==row['bytes']and hashlib.sha256(raw).hexdigest()==row['sha256'],'post-test subject content '+row['path'])
print('POST-TEST SUBJECT PASS')
