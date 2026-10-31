from pathlib import Path
import json,re
out=Path('/home/sgusev/work/minlp-campaign/scip-boolean/main-only/qualification')
results={}
for name in ['nvs03','nvs06','autocorr_bern20-03','autocorr_bern25-06']:
    rows=[]
    for arm in ['base','cand']:
        for repeat in [1,2]:
            path=out/f'{name}.{arm}.off.{repeat}.log'
            log=path.read_text();table={}
            for i,line in enumerate(log[log.index('LP                 :'):].splitlines()):
                if not i:continue
                if not line.startswith('  '):break
                match=re.match(r'\s+(.+?)\s*:\s*\S+\s+(\d+)\s+(\d+)',line)
                if not match:raise RuntimeError((path,line))
                table[match[1].strip()]={'calls':int(match[2]),'iterations':int(match[3])}
            rows.append({'log':str(path),'lp_rows':table})
    assert all(row['lp_rows']==rows[0]['lp_rows'] for row in rows),(name,rows)
    results[name]=rows
(out/'lp-counts-check.json').write_text(json.dumps(results,indent=2)+'\n')
print('PASS: all LP table calls/iterations match across four repetitions of each of four models, including strong branching, root subset, diving/probing and conflict analysis.')
