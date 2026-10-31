from pathlib import Path
import contextlib,shutil,importlib.util
p=Path(__file__).resolve().parent
raw=p.parent/'download/bench-41010769189';out=p/'report-replay';out.mkdir(exist_ok=True)
for n in ('run.json','results.jsonl'):shutil.copyfile(raw/n,out/n)
spec=importlib.util.spec_from_file_location('bench_data_replay',p/'inputs/bench-pinned.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
mod.DATA=Path('/home/sgusev/minlp-bench-data/minlplib')
with (p/'report-replay.stdout').open('w') as f,contextlib.redirect_stdout(f):mod.report(out)
for n in ('summary.json','instances.csv','report.md'):assert (out/n).read_bytes()==(raw/n).read_bytes(),n
