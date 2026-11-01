"""Fresh read-only Potts integration checks; outputs only in this directory."""
import collections
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import traceback

O = Path(__file__).parent
P = O.parent
F = P.parents[2]
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
Q = F / 'delegated/potts-elimination-accepted-private-report'
D = R / 'report/data/private-potts-elimination-accepted-41282093488-20261101'
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
ENV.update(GIT_OPTIONAL_LOCKS='0', PYTHONDONTWRITEBYTECODE='1')
BOUND = {}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read(path):
    path = Path(path)
    data = path.read_bytes()
    BOUND[str(path)] = {'path': str(path), 'bytes': len(data), 'sha256': digest(data)}
    return data

def load(path):
    return json.loads(read(path))

def write(name, value):
    with (O / name).open('x') as h:
        h.write(json.dumps(value, indent=2) + '\n')

def run(name, args, cwd=R):
    d = O / name
    d.mkdir()
    write(name + '/command.json', {'argv': args, 'cwd': str(cwd), 'environment': 'All inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0; PYTHONDONTWRITEBYTECODE=1'})
    c = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True)
    (d / 'stdout').write_bytes(c.stdout)
    (d / 'stderr').write_bytes(c.stderr)
    write(name + '/result.json', {'exit_code': c.returncode})
    return c

def git(name, args, root=R):
    return run(name, ['git', '-C', str(root), *args], root)

def guard(name):
    preserved = load('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    results = []
    for rel, expected in preserved['files'].items():
        data = read(R / rel)
        results.append({'path': rel, 'sha256': digest(data), 'expected': expected, 'match': digest(data) == expected})
    staged = git(name + '-staged', ['diff', '--cached', '--name-only', '-z']).stdout.decode().split('\0')
    hh = git(name + '-H-head', ['rev-parse', 'HEAD'], H).stdout.decode().strip()
    hs = git(name + '-H-status', ['status', '--porcelain=v1', '--untracked-files=all'], H)
    out = {'originals': results, 'exact': sum(x['match'] for x in results), 'staged_originals': sorted(set(staged) & set(preserved['files'])), 'H_head': hh, 'H_status': hs.stdout.decode(), 'H_clean': hs.returncode == 0 and not hs.stdout}
    write(name + '-guards.json', out)
    return out

def uncomment(s):
    return '\n'.join(re.split(r'(?<!\\)%', line, 1)[0] for line in s.splitlines())

def graph(main):
    paths, labels, refs, imports = [], collections.Counter(), set(), []
    def walk(path, stack=()):
        assert path not in stack, ('include cycle', path)
        assert path.resolve().is_relative_to(R), ('escaped include', path)
        assert not any(x.is_symlink() for x in [path, *path.parents] if x != Path('/')), ('symlink input', path)
        text = uncomment(main if path == R / 'report/main.tex' else read(path).decode())
        paths.append(str(path.relative_to(R)))
        labels.update(re.findall(r'\\label\s*\{([^}]+)\}', text))
        refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}', text))
        imports.extend({'owner': str(path.relative_to(R)), 'options': a, 'path': b} for a, b in re.findall(r'\\includepdf(?:\[([^]]*)\])?\s*\{([^}]+)\}', text))
        for name in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}', text):
            p = R / 'report' / name
            walk(p if p.suffix else p.with_suffix('.tex'), (*stack, path))
    walk(R / 'report/main.tex')
    return {'paths': paths, 'labels': dict(labels), 'duplicates': {k:v for k,v in labels.items() if v>1}, 'undefined_references': sorted(refs-labels.keys()), 'pdf_imports': imports}

def main():
    entry = guard('entry')
    head = git('R-head', ['rev-parse', 'HEAD']).stdout.decode().strip()
    git('R-status', ['status', '--porcelain=v1', '--untracked-files=all'])
    git('R-diff', ['diff', '--', 'report/main.tex'])
    head_main = git('HEAD-main', ['show', 'HEAD:report/main.tex']).stdout.decode()
    actual = read(R/'report/main.tex').decode()
    before = read(P/'potts-semantic-01/main-before.tex').decode()
    after = read(P/'potts-semantic-01/main-after.tex').decode()
    wrapper = read(P/'potts-integration-preview-01/wrapper.tex').decode()
    expected = before.replace('\\include{topics/potts-elimination}', '\\include{topics/potts-elimination}\n\\clearpage\n\\input{chapters/evidence/scip-potts-elimination-b4-report-integration-41282093488}\n\\clearpage')
    preamble = actual.split('\\begin{document}')[0]
    bgraph, agraph = graph(before), graph(actual)
    write('graph-before.json', bgraph)
    write('graph-current.json', agraph)
    plan = load(Q/'APPLICATION.json')
    paths = load(P/'potts-owned.json')
    owned = []
    for rel in paths:
        p = R / rel
        owned.append({**BOUND.get(str(p), {}), 'path': rel, 'sha256': digest(read(p)), 'symlink_components': [str(x) for x in [p,*p.parents] if x.is_symlink()]})
    seven = []
    for e in plan['create_only_payload']:
        rel=e['destination_relative_to_R']; src=Q/e['source']; current=R/rel; retained=P/'potts-application-01/postimages'/rel
        seven.append({'path':rel,'expected':e['sha256'],'original_payload':digest(read(src)),'retained_postimage':digest(read(retained)),'actual':digest(read(current)), 'bytes':current.stat().st_size})
    prepared=load(P/'potts-application-01/prepared.json')
    labels = {e['label']: {'before': bgraph['labels'].get(e['label'],0), 'current': agraph['labels'].get(e['label'],0)} for e in plan['labels']['existing_frozen_labels']}
    inactive = [x for x in paths if ('complete-intake' in x or 'b4-current-advice' in x or x.endswith('current-advice-source.tex')) and x in agraph['paths']]
    write('semantic.json', {'R_head':head,'expected_head':'e343c6b7bbb07942ac5c9187a91ebd9aa2ace460','before_matches_HEAD':before==head_main,'captured_after_matches_minimal_edit':after==expected,'actual_matches_captured_after':actual==after,'preamble_sha256':digest(preamble.encode()),'preview_preamble_exact':wrapper.split('\\begin{document}')[0]==preamble,'preamble_change_from_private':digest(preamble.encode())!=plan['preamble_guard']['observed_sha256'],'preamble_dependency':BOUND[str(R/'report/preamble/ot05-calibration.tex')],'new_paths':[x for x in agraph['paths'] if x not in bgraph['paths']],'new_labels': sorted(set(agraph['labels'])-set(bgraph['labels'])),'removed_labels':sorted(set(bgraph['labels'])-set(agraph['labels'])),'same_duplicate_groups':agraph['duplicates']==bgraph['duplicates'],'affected_label_counts':labels,'inactive_original_advice_in_active_graph':inactive,'seven_payloads':seven,'create_preimages_null':all(e['before'] is None for e in prepared.values()),'owned':owned})
    manifest=load(Q/'MANIFEST.json'); verified=[]
    for e in manifest['files']:
        d=read(Q/e['path']);verified.append({'path':e['path'],'match':digest(d)==e['sha256'] and len(d)==e['bytes']})
    custody=load(D/'CUSTODY.json'); checked=[]
    for e in custody['files']:
        p=Path(e['path'])
        try:
            data=read(p); checked.append({'path':str(p),'match':digest(data)==e['sha256'] and len(data)==e['bytes'],'symlink':p.is_symlink(),'link':str(p.readlink()) if p.is_symlink() else None,'actual_sha256':digest(data),'expected':e['sha256'],'roles':e['roles']})
        except OSError as exc:
            checked.append({'path':str(p),'match':False,'error':str(exc),'roles':e['roles']})
    write('private-manifest-verification.json',verified)
    write('custody-verification.json',checked)
    write('custody-summary.json',{'total':len(checked),'matched':sum(x['match'] for x in checked),'nonmatches':[x for x in checked if not x['match']],'symlinks':[x for x in checked if x.get('symlink')]})
    # These are the current, expressly permitted report validators, not saved private programs.
    loader = "import sys,json; from pathlib import Path; sys.path.insert(0,str(Path('report/tools').resolve())); from measured_extension import load_campaign; c=load_campaign(Path('report').resolve()); print(json.dumps({'matrix':len(c['matrix']),'ledger':len(c['ledger']),'keys':list(c),'latest_potts': [x for x in c['matrix'] if x['feature']=='scip-potts-elimination']},indent=2,default=str))"
    run('current-loader',['python','-B','-c',loader])
    run('current-whole-check',['python','-B','report/tools/check_topic_report.py'])
    from pypdf import PdfReader
    for name,pdf in [('original',D/'component-original.pdf'),('preview',P/'potts-integration-preview-01/wrapper.pdf'),('historical-advice',D/'current-advice.pdf')]:
        read(pdf)
        c=run(name+'-pdfinfo',['pdfinfo',str(pdf)])
        run(name+'-pdftotext',['pdftotext','-layout',str(pdf),str(O/(name+'.txt'))])
    run('advice-render',['pdftoppm','-f','13','-l','14','-r','125','-png',str(P/'potts-integration-preview-01/wrapper.pdf'),str(O/'advice')])
    run('advice-bbox',['pdftotext','-f','13','-l','14','-bbox',str(P/'potts-integration-preview-01/wrapper.pdf'),str(O/'advice-bbox.html')])
    original=PdfReader(D/'component-original.pdf'); preview=PdfReader(P/'potts-integration-preview-01/wrapper.pdf')
    pages=[]
    for i,page in enumerate(preview.pages):
        stream=page.get_contents()
        forms=[]
        for key,obj in page.get('/Resources',{}).get('/XObject',{}).items():
            x=obj.get_object();forms.append({'name':str(key),'type':str(x.get('/Subtype')),'bbox':list(x.get('/BBox',[])),'matrix':list(x.get('/Matrix',[])),'stream_sha256':digest(x.get_data())})
        pages.append({'page':i+1,'mediabox':list(page.mediabox),'cropbox':list(page.cropbox),'rotation':page.rotation,'user_unit':page.user_unit,'stream':stream.get_data().decode('latin1') if i<12 else None,'forms':forms,'links':[a.get_object().get('/A',{}) for a in page.get('/Annots',[])]})
    write('pdf-structure.json',{'original_pages':len(original.pages),'preview_pages':len(preview.pages),'pages':pages,'original_stream_hashes':[digest(p.get_contents().get_data()) for p in original.pages],'original_geometry':[{'mediabox':list(p.mediabox),'cropbox':list(p.cropbox),'rotation':p.rotation,'user_unit':p.user_unit} for p in original.pages]})
    write('input-bindings-entry.json',list(BOUND.values()))
    write('checks-complete.json',{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'guard_exact':entry['exact'],'R_head':head})

if __name__=='__main__':
    try:
        main()
    except BaseException:
        with (O/'checks-failure.txt').open('x') as f:
            traceback.print_exc(file=f)
        write('input-bindings-failed.json',list(BOUND.values()))
        raise
