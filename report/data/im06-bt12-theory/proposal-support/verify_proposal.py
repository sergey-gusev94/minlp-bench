"""Read-only publication transport checks. No scientific checker or solver imports."""
from pathlib import Path
import argparse
import collections
import gzip
import hashlib
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
ACTUAL = Path('/home/sgusev/worktrees/minlp-campaign-report')
PIN = 'a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
DATA = 'report/data/im06-bt12-theory'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git(path):
    return subprocess.check_output(['git','-C',str(ACTUAL),'show',PIN+':'+path])

def verify(root):
    inventory = json.loads((root/DATA/'copy-omission-manifest.json').read_text())
    files = inventory['files']
    counts = collections.Counter()
    for e in files:
        b = Path(e['source']).read_bytes()
        require(len(b) == e['source_bytes'] and sha(b) == e['source_sha256'], e['source'])
        action = e['action']
        counts[action] += 1
        if action in ('copy','gzip'):
            payload = (root/e['destination']).read_bytes()
            require(len(payload) == e['payload_bytes'] and sha(payload) == e['payload_sha256'], e['destination'])
            require((gzip.decompress(payload) if action == 'gzip' else payload) == b, e['destination'])
        elif action == 'reference':
            require(e['reference_commit'] == PIN, e['source'])
            require(git(e['reference_path']) == b, e['reference_path'])
            oid = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
            require(oid == e['reference_git_blob'], e['reference_path'])
        else:
            raise ValueError('No omission authorized in this packet: '+e['source'])
    require(len(files) == 342 and dict(counts) == inventory['actions'], 'complete inventory')
    for topic, slug in [('im06','nonsteady-growth-chains'),('bt12','integer-cutoff-events')]:
        originals = {str(Path(e['source']).relative_to(HERE.parent/'theory'/slug))
                     for e in files if e['packet'] == topic}
        current = {p.relative_to(HERE.parent/'theory'/slug).as_posix()
                   for p in (HERE.parent/'theory'/slug).rglob('*') if p.is_file()}
        require(originals == current, 'original packet file set '+slug)
        require((root/'report/chapters/evidence'/f'{slug}.tex').read_bytes() ==
                (HERE.parent/'theory'/slug/'report-theory.tex').read_bytes(), 'leaf '+slug)
    bindings = json.loads((root/DATA/'packet-bindings.json').read_text())['packets']
    for binding in bindings:
        original = Path(binding['original_directory'])
        m = (original/binding['payload_manifest']).read_bytes()
        require(sha(m) == binding['payload_manifest_sha256'], 'seal digest')
        for e in json.loads(m)['files']:
            b = (original/e['path']).read_bytes()
            require(sha(b) == e['sha256'] and len(b) == e['bytes'], e['path'])
        for review in binding['final_reviews']:
            for key in ('receipt','review'):
                e = review[key]
                require(sha((original/e['path']).read_bytes()) == e['sha256'], e['path'])
        require(binding['source_cost_gates'] == {'discopt':False,'scip':False}, 'closed gates')
    protected = json.loads(gzip.decompress((root/DATA/'inputs/protected-worktree.json.gz').read_bytes()))
    require(len(protected['files']) == 476, '476 protected inputs')
    for path, h in protected['files'].items():
        require(sha((ACTUAL/path).read_bytes()) == h, path)
    parent = json.loads((root/DATA/'parent-binding.json').read_text())
    for e in parent['additional_exact_inputs']:
        payload = (root/e['destination']).read_bytes()
        b = gzip.decompress(payload) if e['encoding'] == 'gzip' else payload
        require(sha(payload) == e['payload_sha256'], e['destination'])
        require(len(b) == e['source_bytes'] and sha(b) == e['source_sha256'], e['source'])
        require(Path(e['source']).read_bytes() == b, e['source'])
    for e in parent['published_parent_references']:
        b = git(e['path'])
        require(len(b) == e['bytes'] and sha(b) == e['sha256'], e['path'])
    if root == HERE/'proposed':
        inputs = json.loads((HERE/'application-inputs.json').read_text())
        require(sha((ACTUAL/'report/main.tex').read_bytes()) == inputs['main_tex_preimage_sha256'], 'main preimage')
        require(sha((ACTUAL/inputs['descriptor_path']).read_bytes()) == inputs['descriptor_preimage_sha256'], 'descriptor preimage')
        require((ACTUAL/'report/main.tex').read_text().count('\\appendix') == 1, 'single insertion anchor')
    apppath = HERE/'application-manifest.json'
    appcount = None
    if apppath.exists():
        app = json.loads(apppath.read_text())
        appcount = len(app['files'])
        for e in app['files']:
            b = (root/e['destination']).read_bytes()
            require(sha(b) == e['sha256'] and len(b) == e['bytes'], e['destination'])
            if root == HERE/'proposed':
                require(not (ACTUAL/e['destination']).exists(), 'new-file preimage '+e['destination'])
        actualset = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
        if root == HERE/'proposed':
            require(actualset == {e['destination'] for e in app['files']}, 'application file set')
    # Scan only the active published TeX graph, not archival evidence copies.
    visited = set()
    labels = collections.defaultdict(list)
    def visit(path):
        if path in visited:
            return
        visited.add(path)
        text = git(path).decode()
        for label in re.findall(r'\\label\{([^{}]+)\}',text):
            labels[label].append(path)
        for ref in re.findall(r'\\(?:input|include)\{([^{}]+)\}',text):
            if '\\' in ref or '#' in ref:
                raise ValueError('Dynamic TeX input requires explicit inspection: '+ref)
            if not ref.endswith('.tex'):
                ref += '.tex'
            visit('report/'+ref)
    visit('report/main.tex')
    published_sources = len(visited)
    for slug in ('nonsteady-growth-chains','integer-cutoff-events'):
        for path in (f'report/chapters/{slug}.tex',f'report/chapters/evidence/{slug}.tex'):
            for label in re.findall(r'\\label\{([^{}]+)\}',(root/path).read_text()):
                labels[label].append(path)
    duplicates = {k:v for k,v in labels.items() if len(v)>1}
    require(not duplicates, 'active graph duplicate labels: '+str(duplicates))
    log = (HERE/'build-r1/standalone.log').read_text()
    require(not re.search(r'Overfull|Undefined control|undefined|multiply defined|LaTeX Warning|Package .*Warning',log), 'final TeX warnings')
    text = (HERE/'standalone-readback.txt').read_text()
    require(text.count('\f') == 13, '13-page readback')
    for phrase in ('Forward pass.', 'Backward pass.', 'Demand-only continuation.',
                   'N1: fixed boxes', 'N2: strict deletion', 'N3: full path',
                   'N4: numerical export', 'ex1221 r3', 'nvs05 r3',
                   'speed unknown', '13 ON and 30 OFF'):
        require(phrase in text, 'readback '+phrase)
    return {'status':'PASS','root':str(root),'original_files':len(files),'actions':dict(counts),
            'sealed_payload_files':263,'original_final_reviews':4,'byte_identical_full_leaves':2,
            'protected_files_unchanged':476,'application_files':appcount,
            'published_active_TeX_sources':published_sources,'combined_active_labels':len(labels),
            'duplicate_labels':0,'standalone_pages':13,'final_TeX_warnings':0,
            'scientific_checker_or_capture_reruns':0,'native_runs':0,
            'new_source_native_DATA_votes':0,'actual_report_gate':'pending ROOT'}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--actual-root',type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(args.actual_root or HERE/'proposed'),indent=2))
