//! Implied-bound propagation across linear constraints (B1 of the
//! presolve roadmap).
//!
//! ## What this pass does
//!
//! For every constraint whose body is a degree-≤1 polynomial, derive an
//! implied bound on each of its variables from the row activity under the
//! current scalar variable bounds, and tighten the running bound vector.
//!
//! For a row `Σ c_i x_i + c0  ⊙  rhs` with `⊙ ∈ {≤, =, ≥}` and current
//! per-variable intervals `x_i ∈ [lb_i, ub_i]`, define the activity
//! contribution interval of variable `i`
//!
//! ```text
//!     a_i = c_i · [lb_i, ub_i]
//! ```
//!
//! and the activity interval of the rest of the row
//!
//! ```text
//!     R_i = Σ_{k≠i} a_k + c0.
//! ```
//!
//! For a `≤` constraint, isolating `c_i x_i ≤ rhs − R_i` yields an
//! implied bound on `x_i`. For `≥` the bound is dual; for `=` both
//! bounds apply. The pass intersects every such implied bound with
//! the running vector.
//!
//! ## Distinction from `fbbt`
//!
//! [`super::fbbt::fbbt_with_cutoff`] is a general DAG-walking
//! propagator: it is correct for arbitrary expressions but pays
//! proportional cost in tree-traversal overhead. This pass is the
//! linear specialisation: one O(nnz) sweep per constraint, no DAG
//! descent. It often establishes the same fixed point on linear
//! subproblems orders of magnitude faster, and provides cross-row
//! propagation as a single deterministic sweep — the same constraint
//! tightens every variable in its row in one pass.
//!
//! Nonlinear and partially-nonlinear rows are simply skipped; FBBT
//! handles those.
//!
//! ## Scope (intentional, conservative)
//!
//! - Only rows whose body is a degree-≤1 polynomial in scalar
//!   variable leaves.
//! - Each leaf must resolve to a scalar `Variable` block (size == 1).
//!   Indexed accesses into vector variables are skipped to keep the
//!   pass simple; a future revision can add the bound-vector
//!   bookkeeping to handle them.
//! - One sweep over constraints per call. Iterating to a fixed point
//!   is the orchestrator's responsibility.
//!
//! ## Determinism
//!
//! Constraints are scanned in `model.constraints` order; within each
//! constraint, leaves are visited in arena-id order. No `HashMap`
//! iteration on the hot path.

use super::fbbt::Interval;
use crate::exact_affine::Context;
use crate::expr::ModelRepr;

/// Statistics for exact affine implied-bound propagation.
#[derive(Debug, Clone, Default)]
pub struct ImpliedBoundsStats {
    /// Rows whose complete exact projection succeeded.
    pub linear_rows_examined: usize,
    /// Scalar bounds changed by committed row deltas.
    pub bounds_tightened: usize,
    /// Rows producing an exact empty intersection.
    pub rows_flagged_infeasible: usize,
}

/// Propagate exact affine rows without nonzero dropping or rounded activities.
/// A refused row publishes no partial update. All rows share one bounded context.
pub fn propagate_implied_bounds(model: &ModelRepr, bounds: &mut [Interval]) -> ImpliedBoundsStats {
    let mut stats = ImpliedBoundsStats::default();
    let Ok(mut context) = Context::new(model, None) else {
        return stats;
    };
    for row in 0..model.constraints.len() {
        if let Ok(outcome) = context.project(row, bounds) {
            stats.linear_rows_examined += 1;
            stats.bounds_tightened += outcome.changes;
            if outcome.contradiction {
                stats.rows_flagged_infeasible += 1;
            }
        }
    }
    stats
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::expr::{
        BinOp, ConstraintRepr, ConstraintSense, ExprArena, ExprId, ExprNode, ModelRepr,
        ObjectiveSense, VarInfo, VarType,
    };

    fn scalar_var(arena: &mut ExprArena, name: &str, idx: usize) -> ExprId {
        arena.add(ExprNode::Variable {
            name: name.into(),
            index: idx,
            size: 1,
            shape: vec![],
        })
    }

    fn vinfo(name: &str, offset: usize, lb: f64, ub: f64) -> VarInfo {
        VarInfo {
            name: name.into(),
            var_type: VarType::Continuous,
            offset,
            size: 1,
            shape: vec![],
            lb: vec![lb],
            ub: vec![ub],
        }
    }

    fn lin(arena: &mut ExprArena, c: f64, var: ExprId) -> ExprId {
        let cn = arena.add(ExprNode::Constant(c));
        arena.add(ExprNode::BinaryOp {
            op: BinOp::Mul,
            left: cn,
            right: var,
        })
    }

    fn add(arena: &mut ExprArena, a: ExprId, b: ExprId) -> ExprId {
        arena.add(ExprNode::BinaryOp {
            op: BinOp::Add,
            left: a,
            right: b,
        })
    }

    /// `2 x + y ≤ 10` with `x ∈ [0, 10], y ∈ [0, 10]` should not
    /// tighten anything: the row is satisfied at every corner.
    #[test]
    fn loose_row_does_not_tighten() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let body = {
            let lhs = lin(&mut arena, 2.0, x);
            let rhs = lin(&mut arena, 1.0, y);
            add(&mut arena, lhs, rhs)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Le,
                rhs: 100.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, 0.0, 10.0), vinfo("y", 1, 0.0, 10.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(0.0, 10.0); 2];
        let stats = propagate_implied_bounds(&model, &mut bounds);
        assert_eq!(stats.bounds_tightened, 0);
        assert_eq!(bounds[0].lo, 0.0);
        assert_eq!(bounds[0].hi, 10.0);
        assert_eq!(bounds[1].lo, 0.0);
        assert_eq!(bounds[1].hi, 10.0);
    }

    /// `2 x + y ≤ 5` with `x ∈ [0, 10], y ∈ [0, 10]`: the row
    /// implies `x ≤ 2.5` (when `y = 0`) and `y ≤ 5` (when `x = 0`).
    #[test]
    fn tight_le_row_pushes_down_uppers() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let body = {
            let lhs = lin(&mut arena, 2.0, x);
            let rhs = lin(&mut arena, 1.0, y);
            add(&mut arena, lhs, rhs)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Le,
                rhs: 5.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, 0.0, 10.0), vinfo("y", 1, 0.0, 10.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(0.0, 10.0); 2];
        let stats = propagate_implied_bounds(&model, &mut bounds);
        assert_eq!(stats.bounds_tightened, 2);
        assert!((bounds[0].hi - 2.5).abs() < 1e-9);
        assert!((bounds[1].hi - 5.0).abs() < 1e-9);
        assert_eq!(bounds[0].lo, 0.0);
        assert_eq!(bounds[1].lo, 0.0);
    }

    /// `x + y ≥ 8` with both in `[0, 5]`: implies `x ≥ 3, y ≥ 3`.
    #[test]
    fn ge_row_pushes_up_lowers() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let body = {
            let lhs = lin(&mut arena, 1.0, x);
            let rhs = lin(&mut arena, 1.0, y);
            add(&mut arena, lhs, rhs)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Ge,
                rhs: 8.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, 0.0, 5.0), vinfo("y", 1, 0.0, 5.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(0.0, 5.0); 2];
        let stats = propagate_implied_bounds(&model, &mut bounds);
        assert_eq!(stats.bounds_tightened, 2);
        assert!((bounds[0].lo - 3.0).abs() < 1e-9);
        assert!((bounds[1].lo - 3.0).abs() < 1e-9);
    }

    /// `2 x − y = 4` with `x ∈ [1, 5], y ∈ [0, 10]`:
    ///   `y = 2 x − 4`   → `y ∈ [−2, 6] ∩ [0, 10] = [0, 6]`
    ///   `x = (y + 4) / 2` → `x ∈ [2, 7] ∩ [1, 5] = [2, 5]`
    /// After one sweep, both endpoints tighten.
    #[test]
    fn eq_row_tightens_both_sides() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let body = {
            let lhs = lin(&mut arena, 2.0, x);
            let rhs = lin(&mut arena, -1.0, y);
            add(&mut arena, lhs, rhs)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Eq,
                rhs: 4.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, 1.0, 5.0), vinfo("y", 1, 0.0, 10.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(1.0, 5.0), Interval::new(0.0, 10.0)];
        let _ = propagate_implied_bounds(&model, &mut bounds);
        // After the sweep, x ≥ 2 (forced by y ≤ 10 ⇒ 2x = y + 4 ≤ 14
        // is loose; tighter is y ≥ 0 ⇒ 2x ≥ 4 ⇒ x ≥ 2), and y ≤ 6
        // (forced by x ≤ 5).
        assert!((bounds[0].lo - 2.0).abs() < 1e-9, "x.lo = {}", bounds[0].lo);
        assert_eq!(bounds[0].hi, 5.0);
        assert_eq!(bounds[1].lo, 0.0);
        assert!((bounds[1].hi - 6.0).abs() < 1e-9, "y.hi = {}", bounds[1].hi);
    }

    /// Negative coefficient on the variable being bounded:
    /// `−x + y ≥ −3` with `x ∈ [0, 10], y ∈ [0, 1]` rearranges to
    /// `x ≤ y + 3`, hence `x ≤ 4`. The negative-coefficient code
    /// path must flip the inequality direction when dividing by `c`.
    #[test]
    fn negative_coeff_correct_sign() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let body = {
            let lhs = lin(&mut arena, -1.0, x);
            let rhs = lin(&mut arena, 1.0, y);
            add(&mut arena, lhs, rhs)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Ge,
                rhs: -3.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, 0.0, 10.0), vinfo("y", 1, 0.0, 1.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(0.0, 10.0), Interval::new(0.0, 1.0)];
        let stats = propagate_implied_bounds(&model, &mut bounds);
        assert!((bounds[0].hi - 4.0).abs() < 1e-9, "x.hi = {}", bounds[0].hi);
        assert_eq!(bounds[0].lo, 0.0);
        assert_eq!(bounds[1].lo, 0.0);
        assert_eq!(bounds[1].hi, 1.0);
        assert!(stats.bounds_tightened >= 1);
    }

    /// Nonlinear rows are skipped silently.
    #[test]
    fn nonlinear_row_skipped() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let two = arena.add(ExprNode::Constant(2.0));
        // x^2 + 1 ≤ 5  → max_total_degree == 2, skipped.
        let body = arena.add(ExprNode::BinaryOp {
            op: BinOp::Pow,
            left: x,
            right: two,
        });
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Le,
                rhs: 5.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, -5.0, 5.0)],
            n_vars: 1,
        };
        let mut bounds = vec![Interval::new(-5.0, 5.0)];
        let stats = propagate_implied_bounds(&model, &mut bounds);
        assert_eq!(stats.linear_rows_examined, 0);
        assert_eq!(stats.bounds_tightened, 0);
    }

    /// Two rows feeding each other should each contribute. One sweep
    /// is enough on this fixture; the orchestrator iterates if needed.
    #[test]
    fn cross_row_propagation_in_one_sweep() {
        // x + y ≤ 5;  x − y ≤ 1;  both vars in [0, 10].
        // Activity-only implications:
        //   row 1:  x ≤ 5,  y ≤ 5
        //   row 2:  x ≤ 11 (loose),  y ≥ −1 (loose)
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let r1 = {
            let a = lin(&mut arena, 1.0, x);
            let b = lin(&mut arena, 1.0, y);
            add(&mut arena, a, b)
        };
        let r2 = {
            let a = lin(&mut arena, 1.0, x);
            let b = lin(&mut arena, -1.0, y);
            add(&mut arena, a, b)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![
                ConstraintRepr {
                    body: r1,
                    sense: ConstraintSense::Le,
                    rhs: 5.0,
                    name: None,
                },
                ConstraintRepr {
                    body: r2,
                    sense: ConstraintSense::Le,
                    rhs: 1.0,
                    name: None,
                },
            ],
            variables: vec![vinfo("x", 0, 0.0, 10.0), vinfo("y", 1, 0.0, 10.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(0.0, 10.0); 2];
        let stats = propagate_implied_bounds(&model, &mut bounds);
        assert_eq!(stats.linear_rows_examined, 2);
        assert!(stats.bounds_tightened >= 2);
        assert!((bounds[0].hi - 5.0).abs() < 1e-9);
        assert!((bounds[1].hi - 5.0).abs() < 1e-9);
    }

    /// Idempotence: a second call on already-tightened bounds reports
    /// zero new tightenings and produces identical bounds.
    #[test]
    fn idempotent_on_second_call() {
        let mut arena = ExprArena::new();
        let x = scalar_var(&mut arena, "x", 0);
        let y = scalar_var(&mut arena, "y", 1);
        let body = {
            let lhs = lin(&mut arena, 2.0, x);
            let rhs = lin(&mut arena, 1.0, y);
            add(&mut arena, lhs, rhs)
        };
        let model = ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![ConstraintRepr {
                body,
                sense: ConstraintSense::Le,
                rhs: 5.0,
                name: None,
            }],
            variables: vec![vinfo("x", 0, 0.0, 10.0), vinfo("y", 1, 0.0, 10.0)],
            n_vars: 2,
        };
        let mut bounds = vec![Interval::new(0.0, 10.0); 2];
        let _ = propagate_implied_bounds(&model, &mut bounds);
        let snapshot: Vec<(f64, f64)> = bounds.iter().map(|b| (b.lo, b.hi)).collect();
        let stats2 = propagate_implied_bounds(&model, &mut bounds);
        assert_eq!(stats2.bounds_tightened, 0);
        let after: Vec<(f64, f64)> = bounds.iter().map(|b| (b.lo, b.hi)).collect();
        assert_eq!(after, snapshot);
    }
}
