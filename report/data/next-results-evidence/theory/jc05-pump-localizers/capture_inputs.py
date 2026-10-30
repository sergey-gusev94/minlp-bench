from pathlib import Path
import hashlib,json,subprocess
OUT=Path(__file__).resolve().parent
ROOT=Path('/home/sgusev/repo/minlp-notes')
J=Path('research-20261026-joint-convexification')
paths=[Path('AGENTS.md'),J/'RESULTS.md',J/'PARENT-CHECKS.md']
for d in ['pump-head-band-cuts','pump-order-anchor-strength','pump-band-exact-followup','pump-moment-hull','pump-cubic-ideal-followup']:
 p=J/'directions'/d
 paths += [f.relative_to(ROOT) for f in (ROOT/p).iterdir() if f.is_file() and f.suffix in {'.md','.py','.json'}]
for d in ['pump-head-band-first-r1','pump-head-band-second-r1','pump-order-strength-first-r1','pump-order-strength-second-r1','pump-band-rays-first-r1','pump-band-rays-second-r1']:
 paths += [J/'reviews'/d/'review.md']
paths += [J/'parent-checks/pump-band-rays/certificate.json',J/'parent-checks/pump-band-rays/certificate-current.json',Path('research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms'),Path('results/shared-variable-term-links.md'),Path('paper-open-minlplib/sections/B8-waterno2.tex')]
for d in ['he2024-convexification-techniques-for-fractional-programs','huang2019-optimal-operation-of-water-supply','basu2011-algorithms-in-real-algebraic-geometry']:
 paths.append(Path('literature/papers')/d/'fulltext.md')
items=[]
for rel in sorted(set(paths)):
 src=ROOT/rel
 if not src.is_file(): continue
 data=src.read_bytes(); dst=OUT/'inputs/notes'/rel; dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data)
 items.append(dict(original=str(src),copy=str(dst.relative_to(OUT)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
for src in [Path('/home/sgusev/work/minlp-theory-speed-20261030/handoffs/jc05-theory.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/theory-first-gate.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/root-authorization.json'),Path('/home/sgusev/work/minlp-theory-speed-20261030/protocol-preflight.md'),Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/chapters/theory-roadmap.tex'),Path('/tmp/minlp-audit-joint.md')]:
 data=src.read_bytes();dst=OUT/'inputs/context'/src.name;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(data);items.append(dict(original=str(src),copy=str(dst.relative_to(OUT)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
head=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip()
(OUT/'input-manifest.json').write_text(json.dumps(dict(notes_head_context_only=head,warning='Actual bytes are captured: HEAD alone does not reproduce untracked notes.',files=items),indent=2)+'\n')
print(f'Captured {len(items)} full input files, {sum(i["bytes"] for i in items)} bytes')
