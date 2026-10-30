from pathlib import Path
import json
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/jc01-exact-resource-control/reviews/a');j=json.loads((P/'independent-results.json').read_text());print(json.dumps({'status':j['status'],'modes':{k:{'objective':v['fixed_price']['objective'],'margin':v['fixed_price']['minimum_strict_vertex_slack'],'DP_edges':v['DP']['finite_edges'],'sweep_comparisons':v['sweep']['sort_comparator_calls']} for k,v in j['modes'].items()},indent=2));print((P/'supplement-results.json').read_text())
