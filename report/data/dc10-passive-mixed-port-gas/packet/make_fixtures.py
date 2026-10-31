"""New bounded fixture authoring; every input is synthetic, not an instance claim."""
import json,copy
from pathlib import Path
P=Path(__file__).resolve().parent
base=dict(n=3,ports={'0':'0','2':'2'},injections={'1':'0'},potential_boxes=[['0','0'],['0','2'],['2','2']],edges=[[0,1,'1','-2','0'],[1,2,'2','-2','0']],bits=24,mode='comparison',lower=['0','2/3','2'],upper=['0','2/3','2'])
fs=[]
def add(id,expected,**kw):
 f=copy.deepcopy(base);f.update(kw);f.update(id=id,expected=expected);fs.append(f)
add('irrational-state-cancelled-radicals','ENCLOSED_PASSIVE_STATE')
add('conditional-global-flow-prune','PRUNE',mode='residual',candidate=['0','2/3','2'],edges=[[0,1,'1','-7/10','0'],[1,2,'2','-2','0']])
add('unresolved-face-contact','UNRESOLVED',lower=['0','1/2','2'],upper=['0','1','2'],potential_boxes=[['0','0'],['2/3','2/3'],['2','2']])
add('refuse-uncertified-comparison','REFUSE',lower=['0','1','2'],upper=['0','1','2'])
add('coarse-residual-remains-unresolved','UNRESOLVED',n=2,ports={'0':'0'},injections={'1':'1'},potential_boxes=[['0','0'],['4','5']],edges=[[1,0,'1','0','3']],mode='residual',candidate=['0','4'])
add('sign-and-injection','ENCLOSED_PASSIVE_STATE',ports={'0':'9','2':'0'},injections={'1':'-1'},potential_boxes=[['9','9'],['0','9'],['0','0']],edges=[[0,1,'1','0','4'],[1,2,'5','0','4']],lower=['9','5','0'],upper=['9','5','0'])
add('reversed-orientations','ENCLOSED_PASSIVE_STATE',edges=[[1,0,'1','0','2'],[2,1,'2','0','2']])
add('zero-flow-degeneracy','ENCLOSED_PASSIVE_STATE',ports={'0':'0','2':'0'},potential_boxes=[['0','0'],['0','0'],['0','0']],lower=['0','0','0'],upper=['0','0','0'])
add('singleton','ENCLOSED_PASSIVE_STATE',n=1,ports={'0':'7'},injections={},potential_boxes=[['7','7']],edges=[],lower=['7'],upper=['7'])
add('all-dirichlet-edge','ENCLOSED_PASSIVE_STATE',n=2,ports={'0':'0','1':'2'},injections={},potential_boxes=[['0','0'],['2','2']],edges=[[0,1,'1','-2','0']],lower=['0','2'],upper=['0','2'])
add('fixed-port-prune','PRUNE',potential_boxes=[['1','1'],['0','2'],['2','2']])
add('missing-dirichlet','REFUSE',ports={},injections={'0':'0','1':'0','2':'0'})
add('fixed-boundary-injection-refused','REFUSE',injections={'0':'0','1':'0'})
add('zero-resistance-refused','REFUSE',edges=[[0,1,'0','-2','0'],[1,2,'2','-2','0']])
add('disconnected-refused','REFUSE',edges=[[0,1,'1','-2','0']])
add('precision-budget-refused','REFUSE',bits=257)
add('parallel-cycle','ENCLOSED_PASSIVE_STATE',ports={'0':'4','2':'0'},potential_boxes=[['4','4'],['0','4'],['0','0']],injections={'1':'2'},edges=[[0,1,'1','-4','4'],[0,1,'1','-4','4'],[1,2,'1','-4','4'],[0,2,'1','-4','4']],lower=['4','4','0'],upper=['4','4','0'])
add('positive-residual-potential-prune','PRUNE',n=2,ports={'0':'0'},injections={'1':'0'},potential_boxes=[['0','0'],['100','101']],edges=[[1,0,'1','0','20']],mode='residual',candidate=['0','1/10000'])
add('fractional-vertex-refused','REFUSE',edges=[[0.5,1,'1','-2','0'],[1,2,'2','-2','0']])
add('port-key-alias-refused','REFUSE',ports={'0':'0','00':'1','2':'2'})
add('injection-key-alias-refused','REFUSE',injections={'1':'0','01':'1'})
(P/'fixtures.json').write_text(json.dumps(fs,indent=2)+'\n')
