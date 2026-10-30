from pathlib import Path
import hashlib,json,subprocess,stat
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/release-35233f68/final-194824b5')
J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();m=J(R/'manifest.json');ready=J(R/'ready.json')
assert m['head']==ready['exact_head'] and m['base']==ready['exact_base'] and m['ready_sha256']==H(R/'ready.json')
assert m['file_count']==len(m['files_sha256'])==131
for fn,h in m['files_sha256'].items():assert H(R/fn)==h
assert {str(p.relative_to(R)) for p in R.rglob('*') if p.is_file() and p.name!='manifest.json'}==set(m['files_sha256'])
writeable=[str(p) for p in [R,*R.rglob('*')] if p.stat().st_mode & 0o222];assert not writeable
bs=J(R/'baseline-source-binding.json');assert bs['source']==ready['exact_base'] and not bs['mismatches'] and not bs['installed_python_mismatches']
count=0;installed=0
for path,h in bs['checked_files_sha256'].items():
 data=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',bs['source']+':'+path]);assert hashlib.sha256(data).hexdigest()==h
 assert H(Path(bs['snapshot'])/path)==h
 count+=1
 if path.startswith('python/discopt/') and path.endswith('.py'):
  assert H(Path(bs['installed_python_path'])/path.removeprefix('python/discopt/'))==h;installed+=1
assert H(Path(bs['extension']))==bs['extension_sha256']
b=J(R/'build-receipt.json')
for k in ['candidate_extension','baseline_extension','baseline_source_receipt']:
 q=b[k];assert H(Path(q['path']))==q['sha256']
result={'manifest_file_count':131,'all_packet_file_hashes_match':True,'manifest_ready_hash_matches':True,'all_packet_files_and_directories_have_no_write_bits':True,'baseline_immutable_git_and_snapshot_files':count,'baseline_installed_python_files':installed,'baseline_extension_sha256':bs['extension_sha256'],'build_nested_extension_and_source_hashes_match':True,'scope':'Read-only local qualification identity checks, not server binary reproduction or new solver execution.'}
(O/'qualification-seals.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
