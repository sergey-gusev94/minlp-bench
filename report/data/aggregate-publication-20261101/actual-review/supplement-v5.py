from common import *
# Authoritative original science/narrative and canonical admission metadata are unchanged at HEAD.
z=cmd('tracked-changes-02',['git','diff','--name-only']);changed=z.stdout.decode().splitlines()
protected=set(J('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files']);assert set(changed)-protected==set(['report/main.pdf','report/main.tex','report/features/generated/decision-impact-final.tex']),changed
z=cmd('final-whole-report-check',[sys.executable,'-B','report/tools/check_topic_report.py','--out',str(O/'current-report-check.json')]);assert z.returncode==1
assert b"'duplicate labels', 'main.tex'" in z.stderr and b"'decision-and-scope': 2" in z.stderr
W('current-whole-check-disposition.json',{'actual_result':'FAIL','exit':1,'same_inherited_groups':J(O/'source-guard-proof.json')['duplicates_actual_FAIL'],'no_global_PASS_or_waiver':True})
print('import paint, prior advice, tracked scope, actual whole-check failure verified')
