from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import subprocess

R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-result-certificate-integration-20261031')
O = D / 'actual-review'
records = []

def check(name, ok):
    records.append({'name': name, 'passed': bool(ok)})
    if not ok:
        raise AssertionError(name)

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

check('frozen-subject', sha(D/'review-input.json') == '64a609587209622e84eb007fccd01ac5f002a3b44207ce63776a7d331c804d2b')
j = json.loads((D/'review-input.json').read_text())
for f, v in {**j['files'], **j['unchanged_controls']}.items():
    check('final-binding:'+f, (R/f).stat().st_size == v['bytes'] and sha(R/f) == v['sha256'])
p = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
for f, h in p.items():
    check('final-protected:'+f, sha(R/f) == h)
staged = subprocess.check_output(['git','diff','--cached','--name-only','-z'], cwd=R).decode().strip('\0').split('\0')
check('all-protected-UNSTAGED', not set(p)&set(staged))
check('st_miqp3-original-point', -4*1+4 == 0 and 6*1**2-3*4 == -6)
check('st_miqp3-distinct-box-floor', -3*12 == -36 and -36 < -6)
check('st_miqp3-checked-price-floor', 6*1**2-12*1 == -6)
check('st_miqp2-continuous-floor', -F(9,16)-F(100,8) == -F(209,16))
check('st_miqp2-integer-floor', (4*0**2-3*0)+(2*2**2-10*2) == -12)
check('st_miqp2-independent-coordinate-ceiling', F(1)-8+4*F(1,10)+5*F(1,5) == -F(28,5))
check('st_miqp2-disjoint-block-comparator', 30+(4+4*1**2-9*1)+(5+2*4**2-16*4) == 2)
check('st_miqp2-exact-witness', 4*1**2-3*1+2*4**2-10*4+4+5 == 2 and 1<=10 and 4<=20 and 1+4>=5)
check('max-normalization-once', -1*(-7) == 7 and 1-(-1) > 0)
for label, roles in [('owner',['scoped-owner']),('certificate',['math','source'])]:
    root=R/'report/data/discopt-miqp-result-certificate-20261031'/label/'packet'
    for role in roles:
        receipt=json.loads((root/'reviews'/role/'receipt-r2.json').read_text())
        verdict=receipt.get('verdict',receipt.get('status',receipt.get('vote')))
        check(label+':'+role+':final-PASS', verdict=='PASS')
        check(label+':'+role+':same-final-subject', receipt['subject']['sha256']==sha(root/'REVIEW-SUBJECT-r2.json'))
out={'status':'PASS','checks':len(records),'scope':'final frozen-input readback plus affected arithmetic; repeated bindings are final continuity checks, not new distinct scientific tests','records':records}
(O/'final-checks-r1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'checks':len(records)}))
