"""Record live byte identities, acceptance scopes, and tracking status. Read-only sources."""
from pathlib import Path
import subprocess,hashlib,json
ROOT=Path('/home/sgusev/repo/minlp-notes');BASE=ROOT/'research-20261026-joint-convexification'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args],text=True).strip()
receipts=['nearlinear-book-acceptance','star3-shor-acceptance','star4-flat-band-acceptance','book-family-four-local-acceptance','book6-family-acceptance','star4-triples-acceptance']
paths={ROOT/'AGENTS.md',BASE/'directions/nearlinear-book-cut-separation/source-manifest.json',BASE/'directions/positive-star-followup/note.md',BASE/'REVIEW-MATRIX.md'}
accept=[]
for name in receipts:
 p=BASE/'parent-checks'/name/'acceptance.json';data=json.loads(p.read_text());paths.add(p)
 checks=[]
 for rel,want in data['pins'].items():
  q=BASE/rel;paths.add(q);got=sha(q);assert got==want,(rel,want,got)
  checks.append({'path':str(q),'expected_sha256':want,'actual_sha256':got,'matches':True})
 accept.append({'receipt':str(p),'sha256':sha(p),'exact_record':data,'current_pin_checks':checks})
# Fixed-book antecedent has two final review reports rather than a standalone acceptance JSON.
for name in ['positive-star-final-first-r3','positive-star-final-second-r3']:
 paths.add(BASE/'reviews'/name/'review.md')
for rec in json.loads((BASE/'directions/nearlinear-book-cut-separation/source-manifest.json').read_text())['inputs']:
 q=ROOT/rec['path'];paths.add(q);assert sha(q)==rec['sha256']
# Classical tetrahedral/CP4 input actually used for the witness implication.
for rel in ['directions/book6-cone-structure/source-manifest.json']:
 paths.add(BASE/rel)
cp=ROOT/'literature/papers/anstreicher2010-computable-representations-for-convex-hulls/fulltext.md'
assert sha(cp)=='ad8db6e7cbd30071175f1ee8bccda3d958f844b9c204e09f07f44961332d377c'
paths.add(cp)
# Current gates and read-only report contracts are also hashed.
extra=[Path('/home/sgusev/work/minlp-theory-speed-20261030')/s for s in ['theory-first-gate.md','root-authorization.json','protocol-preflight.md','cuts-preflight.md']]
extra += [Path('/home/sgusev/worktrees/minlp-campaign-report')/s for s in ['PROTOCOL.md','report/features/TEMPLATE.tex']]
records=[]
for p in sorted(paths):
 rel=str(p.relative_to(ROOT));tracked=bool(git('ls-files','--',rel))
 records.append({'path':str(p),'sha256':sha(p),'tracked':tracked,'git_status':git('status','--porcelain=v1','--untracked-files=all','--',rel)})
print(json.dumps({'notes_root':str(ROOT),'notes_HEAD_context_only':git('rev-parse','HEAD'),'warning':'HEAD does not reproduce untracked/current notes. These SHA256 records identify actual accepted bytes. No commit or source modification made.','sources':records,'acceptances':accept,'fixed_book_acceptance_scope':'Two final r3 whole reviews at 5e802c... cover all six propositions incl exact fixed-embedding book pricing. Their then-open three-leaf-lift status is historical, superseded only by separately pinned R15. This packet uses clipping and cut validity, not their unrelated claims.','gate_sources':[{'path':str(p),'sha256':sha(p)} for p in extra]},indent=2))
