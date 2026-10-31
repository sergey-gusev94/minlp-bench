#![allow(dead_code)]
mod expr;
mod expand;
mod presolve { pub mod directed; pub mod fbbt; pub mod polynomial; pub mod implied_bounds; }
mod input;
fn main() {
 std::fs::write(std::path::Path::new(&std::env::var("DIAG_FOLDER").unwrap()).join("maps"),std::fs::read("/proc/self/maps").unwrap()).unwrap();
 let model=input::captured_model();
 println!("MODEL_BEFORE {:?}",model);
 let mut bounds:Vec<_>=model.variables.iter().map(|v|presolve::fbbt::Interval::new(v.lb[0],v.ub[0])).collect();
 let stats=presolve::implied_bounds::propagate_implied_bounds(&model,&mut bounds);
 println!("FINAL {:?} {:?}",bounds,stats);
 println!("MODEL_AFTER {:?}",model);
}
