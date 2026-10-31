use crate::expr::*;
pub fn captured_model() -> ModelRepr {
let mut arena = ExprArena::new();
assert_eq!(arena.add(ExprNode::Variable { name: "x0".into(), index: 0, size: 1, shape: vec![] }).0,0);
assert_eq!(arena.add(ExprNode::Variable { name: "a0".into(), index: 1, size: 1, shape: vec![] }).0,1);
assert_eq!(arena.add(ExprNode::Variable { name: "b0".into(), index: 2, size: 1, shape: vec![] }).0,2);
assert_eq!(arena.add(ExprNode::Variable { name: "x1".into(), index: 3, size: 1, shape: vec![] }).0,3);
assert_eq!(arena.add(ExprNode::Variable { name: "a1".into(), index: 4, size: 1, shape: vec![] }).0,4);
assert_eq!(arena.add(ExprNode::Variable { name: "b1".into(), index: 5, size: 1, shape: vec![] }).0,5);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4663319084467748864u64))).0,6);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Div, left: ExprId(6), right: ExprId(0) }).0,7);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4667822684095119360u64))).0,8);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Div, left: ExprId(8), right: ExprId(3) }).0,9);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(7), right: ExprId(9) }).0,10);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(1), right: ExprId(2) }).0,11);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4607182418800017408u64))).0,12);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(11), right: ExprId(12) }).0,13);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4613937818241073152u64))).0,14);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Mul, left: ExprId(14), right: ExprId(1) }).0,15);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4618441417868443648u64))).0,16);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Mul, left: ExprId(16), right: ExprId(2) }).0,17);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(15), right: ExprId(17) }).0,18);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(0), right: ExprId(18) }).0,19);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(4), right: ExprId(5) }).0,20);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(20), right: ExprId(12) }).0,21);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Mul, left: ExprId(14), right: ExprId(4) }).0,22);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Mul, left: ExprId(16), right: ExprId(5) }).0,23);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(22), right: ExprId(23) }).0,24);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(3), right: ExprId(24) }).0,25);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(0), right: ExprId(3) }).0,26);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4621256167635550208u64))).0,27);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(26), right: ExprId(27) }).0,28);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(4845873199050653696u64))).0,29);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Mul, left: ExprId(29), right: ExprId(1) }).0,30);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Add, left: ExprId(30), right: ExprId(1) }).0,31);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(31), right: ExprId(30) }).0,32);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(32), right: ExprId(1) }).0,33);
assert_eq!(arena.add(ExprNode::Constant(f64::from_bits(0u64))).0,34);
assert_eq!(arena.add(ExprNode::BinaryOp { op: BinOp::Sub, left: ExprId(33), right: ExprId(34) }).0,35);
let variables = vec![
VarInfo { name: "x0".into(), var_type: VarType::Continuous, offset:0, size:1, shape:vec![], lb:vec![f64::from_bits(4613937818241073152u64)], ub:vec![f64::from_bits(4618441417868443648u64)] },
VarInfo { name: "a0".into(), var_type: VarType::Binary, offset:1, size:1, shape:vec![], lb:vec![f64::from_bits(0u64)], ub:vec![f64::from_bits(4607182418800017408u64)] },
VarInfo { name: "b0".into(), var_type: VarType::Binary, offset:2, size:1, shape:vec![], lb:vec![f64::from_bits(0u64)], ub:vec![f64::from_bits(4607182418800017408u64)] },
VarInfo { name: "x1".into(), var_type: VarType::Continuous, offset:3, size:1, shape:vec![], lb:vec![f64::from_bits(4613937818241073152u64)], ub:vec![f64::from_bits(4618441417868443648u64)] },
VarInfo { name: "a1".into(), var_type: VarType::Binary, offset:4, size:1, shape:vec![], lb:vec![f64::from_bits(0u64)], ub:vec![f64::from_bits(4607182418800017408u64)] },
VarInfo { name: "b1".into(), var_type: VarType::Binary, offset:5, size:1, shape:vec![], lb:vec![f64::from_bits(0u64)], ub:vec![f64::from_bits(4607182418800017408u64)] },
];
let constraints = vec![
ConstraintRepr { body:ExprId(13), sense:ConstraintSense::Eq, rhs:f64::from_bits(0u64), name:None },
ConstraintRepr { body:ExprId(19), sense:ConstraintSense::Eq, rhs:f64::from_bits(0u64), name:None },
ConstraintRepr { body:ExprId(21), sense:ConstraintSense::Eq, rhs:f64::from_bits(0u64), name:None },
ConstraintRepr { body:ExprId(25), sense:ConstraintSense::Eq, rhs:f64::from_bits(0u64), name:None },
ConstraintRepr { body:ExprId(28), sense:ConstraintSense::Le, rhs:f64::from_bits(0u64), name:None },
ConstraintRepr { body:ExprId(35), sense:ConstraintSense::Eq, rhs:f64::from_bits(0u64), name:None },
];
ModelRepr { arena, objective:ExprId(10), objective_sense:ObjectiveSense::Minimize, constraints, variables, n_vars:6 }
}
