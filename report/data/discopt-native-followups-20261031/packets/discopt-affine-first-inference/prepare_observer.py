"""Generate an output-local observer from exact frozen units and NEW native readback."""
from pathlib import Path
import json,struct,subprocess,hashlib,difflib
D=Path(__file__).resolve().parent;S=D/'source/crates/discopt-core/src';O=D/'observer';O.mkdir()
for n in ['expr.rs','expand.rs','presolve/fbbt.rs','presolve/directed.rs','presolve/polynomial.rs','presolve/implied_bounds.rs']:
 p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((S/n).read_bytes())
p=O/'presolve/polynomial.rs';s=p.read_text();old='        *combined.entry(key).or_insert(0.0) += m.coeff;';new='''        let debug_key = key.clone();
        let slot = combined.entry(key).or_insert(0.0);
        let before_bits = slot.to_bits();
        *slot += m.coeff;
        println!("MERGE {:?} {} {} {}", debug_key, before_bits, m.coeff.to_bits(), slot.to_bits());''';assert s.count(old)==1;s=s.replace(old,new)
old='    canonicalise(&mut p);\n    Ok(p)';new='    println!("POLY_BEFORE root={} {:?}", root.0, p);\n    canonicalise(&mut p);\n    println!("POLY_AFTER root={} {:?}", root.0, p);\n    Ok(p)';assert s.count(old)==1;s=s.replace(old,new);p.write_text(s)
p=O/'presolve/implied_bounds.rs';s=p.read_text();old='    for c in &model.constraints {';new='    for (row_ordinal, c) in model.constraints.iter().enumerate() {\n        println!("ROW_ENTER {} body={} {:?}", row_ordinal, c.body.0, bounds);';assert s.count(old)==1;s=s.replace(old,new)
old='        propagate_row(&row, c.sense, c.rhs, bounds, &mut stats);';new='''        println!("LINEAR_ROW {} {:?}", row_ordinal, row);
        propagate_row(&row, c.sense, c.rhs, bounds, &mut stats);
        println!("ROW_EXIT {} {:?} {:?}", row_ordinal, bounds, stats);''';assert s.count(old)==1;s=s.replace(old,new);p.write_text(s)
diffs=[]
for n in ['expr.rs','expand.rs','presolve/fbbt.rs','presolve/directed.rs','presolve/polynomial.rs','presolve/implied_bounds.rs']:
 a=(S/n).read_text();b=(O/n).read_text();diffs.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='frozen/'+n,tofile='observer/'+n))
(D/'observer.diff').write_text(''.join(diffs))
j=json.loads((D/'raw/direct-complete/native.json').read_text())
def f(v):return 'f64::from_bits('+str(struct.unpack('<Q',struct.pack('<d',float.fromhex(v['hex'])))[0])+'u64)'
lines=['use crate::expr::*;','pub fn captured_model() -> ModelRepr {','let mut arena = ExprArena::new();']
ops={'+':'Add','-':'Sub','*':'Mul','/':'Div'}
for n in j['nodes']:
 t=n['type']
 if t=='variable':expr=f'ExprNode::Variable {{ name: "{n["name"]}".into(), index: {n["index"]}, size: {n["size"]}, shape: vec![] }}'
 elif t=='constant':expr='ExprNode::Constant('+f(n['value'])+')'
 elif t=='binary_op':expr=f'ExprNode::BinaryOp {{ op: BinOp::{ops[n["op"]]}, left: ExprId({n["left"]}), right: ExprId({n["right"]}) }}'
 else:raise ValueError(t)
 lines.append(f'assert_eq!(arena.add({expr}).0,{n["arena_index"]});')
lines+=['let variables = vec![']
for i,c in enumerate(j['columns']):lines.append(f'VarInfo {{ name: "{c["name"]}".into(), var_type: VarType::{"Continuous" if c["type"]=="continuous" else "Binary"}, offset:{i}, size:1, shape:vec![], lb:vec![{f(c["lb"][0])}], ub:vec![{f(c["ub"][0])}] }},')
lines+= ['];','let constraints = vec![']
for r in j['rows']:
 root,sense,rhs=r['info'];lines.append(f'ConstraintRepr {{ body:ExprId({root}), sense:ConstraintSense::{"Eq" if sense=="==" else "Le"}, rhs:{f(rhs)}, name:None }},')
lines+= ['];',f'ModelRepr {{ arena, objective:ExprId({j["objective"]}), objective_sense:ObjectiveSense::Minimize, constraints, variables, n_vars:6 }}','}']
(O/'input.rs').write_text('\n'.join(lines)+'\n')
(O/'main.rs').write_text('''#![allow(dead_code)]
mod expr;
mod expand;
mod presolve { pub mod directed; pub mod fbbt; pub mod polynomial; pub mod implied_bounds; }
mod input;
fn main() {
 let model=input::captured_model();
 println!("MODEL_BEFORE {:?}",model);
 let mut bounds:Vec<_>=model.variables.iter().map(|v|presolve::fbbt::Interval::new(v.lb[0],v.ub[0])).collect();
 let stats=presolve::implied_bounds::propagate_implied_bounds(&model,&mut bounds);
 println!("FINAL {:?} {:?}",bounds,stats);
 println!("MODEL_AFTER {:?}",model);
}
''')
cmd=['rustc','--edition=2021','-C','opt-level=2',str(O/'main.rs'),'-o',str(D/'native-observer')]
record=dict(command=cmd,compiler_version=subprocess.check_output(['rustc','-vV']).decode(),units=[dict(path=str(p.relative_to(D)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(O.rglob('*.rs'))],input_native_sha256=hashlib.sha256((D/'raw/direct-complete/native.json').read_bytes()).hexdigest())
with (D/'compile.stdout').open('wb') as out,(D/'compile.stderr').open('wb') as err:record['returncode']=subprocess.run(cmd,cwd=O,stdout=out,stderr=err).returncode
if (D/'native-observer').exists():record['binary_sha256']=hashlib.sha256((D/'native-observer').read_bytes()).hexdigest()
(D/'observer-build.json').write_text(json.dumps(record,indent=2)+'\n');print(record['returncode'])
