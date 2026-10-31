"""Print an exact preserved native packet or ROOT record, without executing it."""
from pathlib import Path
import argparse,gzip,hashlib,json,subprocess,sys
O=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--packet');g.add_argument('--root-record');a.add_argument('--actual-root',type=Path);x=a.parse_args()
base=x.actual_root if x.actual_root else O/'apply';d=base/'report/data/scip-jc04-implementation';root='/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/'
ids=json.loads((d/('original-input-identities.json' if x.packet else 'ROOT-checkpoint-identities.json')).read_text());name=x.packet or x.root_record;h=ids['packet_files' if x.packet else 'separate_ROOT_files'][name]
e=next(e for e in json.loads((d/'copy-omission-manifest.json').read_text())['files'] if e['source']==root+name and e['source_sha256']==h)
raw=(base/e['destination']).read_bytes() if 'destination' in e else subprocess.check_output(['git','-C',e['repository'],'show',e['commit']+':'+e['path']]);b=gzip.decompress(raw) if e['encoding']=='gzip' else raw;assert hashlib.sha256(b).hexdigest()==h;sys.stdout.buffer.write(b)
