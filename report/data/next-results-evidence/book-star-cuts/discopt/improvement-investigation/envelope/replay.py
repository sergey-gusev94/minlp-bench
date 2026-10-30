"""Frozen complete production callback replay, using cached numbers only."""
import sys
sys.dont_write_bytecode=True
from time import perf_counter
from fractions import Fraction as F
from statistics import median
import compare as c

def key(row):return (tuple(row[0]),tuple(row[1]),row[2])

def main():
 s,point=c.authenticate()
 expected=c.run('sampled',s,point,256,30)
 source_seconds=c.book.MAX_SECONDS;c.book.MAX_SECONDS=30
 measurements=[]
 original=c.book._reprice
 try:
  for repeat in range(3):
   attempts=[]
   def counted(*args):attempts.append(1);return original(*args)
   c.book._reprice=counted
   t=perf_counter();callback=c.book.make_separator(s);assert callback is not None
   rows=callback(point);elapsed=perf_counter()-t
   assert callback(point)==[]
   actual={key(r) for r in rows};want={key(r['export']) for r in expected['retained']}
   assert actual==want,(actual-want,want-actual)
   measurements.append({'repeat':repeat,'elapsed_s':elapsed,'fixed_repricings':len(attempts),'rows':len(rows),'retained_row_set_equals_independent_adapter':True})
 finally:c.book._reprice=original;c.book.MAX_SECONDS=source_seconds
 # Time first-negative discovery then exact all-scale oracle where positive;
 # exceptional rays already have exact direct row validation. Same60 jobs.
 primary=[]
 for positive_only in (True,False):
  for repeat in range(3):
   t=perf_counter();rs=c.primary_exceptional(s,point,positive_only);elapsed=perf_counter()-t
   primary.append({'positive_only':positive_only,'repeat':repeat,'elapsed_s':elapsed,'families':len(rs),'negative':sum(r['cut'] for r in rs),'exported':sum(r.get('exported',False) for r in rs),'best_score':max((r.get('score_float') or 0 for r in rs),default=0)})
 c.dump('production-replay.json',{'frozen_file_sha256':c.sha(c.SOURCE/'python/discopt/_relax/book_cuts.py'),'source_changes':False,'research_only_soft_seconds_override':30,'production_original_soft_seconds':source_seconds,'measurements':measurements,'median_elapsed_s':median(r['elapsed_s'] for r in measurements),'timing_scope':'complete frozen pure callback and map construction only, no native solver, coarse local arithmetic repeat; nonbinding soft30s diagnostic override avoids selection by local noise','semantic_comparison':'exact retained8 row set equals adapter for this completed220-repricing cached case. Adapter precomputes all nine assignments per family before checking cap, while production checks every sample; no claim of identical partial traversal or soft-deadline timing.','first_negative_with_export_and_independent_validation':primary})
 print('production replay PASS, rows',len(rows),'repricings',len(attempts),'median seconds',median(r['elapsed_s'] for r in measurements))
if __name__=='__main__':main()
