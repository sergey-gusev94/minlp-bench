//! Bounded exact affine views of an immutable scalar source model.
//!
//! A context borrows its source and never consults variable bounds during
//! extraction. All roots, projections and point checks share its work limits.
//! Refusal grants no authority to use an approximate alternative extractor.

use crate::expr::{BinOp, ConstraintSense, ExprId, ExprNode, ModelRepr, UnOp};
use crate::presolve::fbbt::Interval;
use std::collections::BTreeMap;
use std::time::Instant;

const LIMIT: i128 = (1i128 << 126) - 1;

/// An unavailable exact proof. None of these outcomes is a numerical fact.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Refusal {
    /// A fully inspected operator is outside scalar affine arithmetic.
    NotAffine,
    /// Source identity, layout, graph or finite leaf validation failed.
    Source,
    /// A checked rational intermediate exceeds the fixed representation.
    Arithmetic,
    /// An exact value cannot be represented by a binary64 point coefficient.
    Export,
    /// The cumulative work, payload, depth or outer deadline was exhausted.
    Budget,
}

type Result<T> = std::result::Result<T, Refusal>;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
struct Rational {
    n: i128,
    d: i128,
}

impl Rational {
    const ZERO: Self = Self { n: 0, d: 1 };
    const ONE: Self = Self { n: 1, d: 1 };

    fn new(n: i128, d: i128) -> Result<Self> {
        if n < -LIMIT || n > LIMIT || d == 0 || d < -LIMIT || d > LIMIT {
            return Err(Refusal::Arithmetic);
        }
        let (n, d) = if d < 0 { (-n, -d) } else { (n, d) };
        let (mut a, mut b) = (n.abs(), d);
        while b != 0 {
            (a, b) = (b, a % b);
        }
        Ok(Self { n: n / a, d: d / a })
    }

    fn from_f64(x: f64) -> Result<Self> {
        if !x.is_finite() {
            return Err(Refusal::Source);
        }
        if x == 0.0 {
            return Ok(Self::ZERO);
        }
        let bits = x.to_bits();
        let exp = ((bits >> 52) & 2047) as i32;
        let mut sig = (bits & ((1u64 << 52) - 1)) | if exp == 0 { 0 } else { 1u64 << 52 };
        let mut power = if exp == 0 { -1074 } else { exp - 1023 - 52 };
        let trailing = sig.trailing_zeros();
        sig >>= trailing;
        power += trailing as i32;
        let (n, d) = if power >= 0 {
            if power > 125 || (sig as i128) > (LIMIT >> power) {
                return Err(Refusal::Arithmetic);
            }
            ((sig as i128) << power, 1)
        } else {
            if -power > 125 {
                return Err(Refusal::Arithmetic);
            }
            (sig as i128, 1i128 << -power)
        };
        Self::new(if bits >> 63 != 0 { -n } else { n }, d)
    }

    fn export(self) -> Result<f64> {
        if self.n == 0 {
            return Ok(0.0);
        }
        if !(self.d as u128).is_power_of_two() {
            return Err(Refusal::Export);
        }
        let n = self.n.unsigned_abs();
        let trailing = n.trailing_zeros();
        let odd = n >> trailing;
        let width = 128 - odd.leading_zeros();
        if width > 53 {
            return Err(Refusal::Export);
        }
        let exponent = width as i32 - 1 + trailing as i32 - self.d.trailing_zeros() as i32;
        let significand = (odd as u64) << (53 - width);
        let bits = ((self.n < 0) as u64) << 63
            | ((exponent + 1023) as u64) << 52
            | (significand & ((1u64 << 52) - 1));
        let value = f64::from_bits(bits);
        if Self::from_f64(value)? != self {
            return Err(Refusal::Export);
        }
        Ok(value)
    }

    fn add(self, other: Self, work: &mut Work) -> Result<Self> {
        work.charge(1, 0)?;
        let a = self.n.checked_mul(other.d).ok_or(Refusal::Arithmetic)?;
        let b = other.n.checked_mul(self.d).ok_or(Refusal::Arithmetic)?;
        let d = self.d.checked_mul(other.d).ok_or(Refusal::Arithmetic)?;
        // Check unreduced intermediates, including cancellation cross-products.
        Self::new(a, 1)?;
        Self::new(b, 1)?;
        Self::new(d, 1)?;
        Self::new(a.checked_add(b).ok_or(Refusal::Arithmetic)?, d)
    }

    fn neg(self, work: &mut Work) -> Result<Self> {
        work.charge(1, 0)?;
        Self::new(-self.n, self.d)
    }

    fn mul(self, other: Self, work: &mut Work) -> Result<Self> {
        work.charge(1, 0)?;
        Self::new(
            self.n.checked_mul(other.n).ok_or(Refusal::Arithmetic)?,
            self.d.checked_mul(other.d).ok_or(Refusal::Arithmetic)?,
        )
    }

    fn div(self, other: Self, work: &mut Work) -> Result<Self> {
        work.charge(1, 0)?;
        Self::new(
            self.n.checked_mul(other.d).ok_or(Refusal::Arithmetic)?,
            self.d.checked_mul(other.n).ok_or(Refusal::Arithmetic)?,
        )
    }
}

#[derive(Default)]
struct Work {
    ops: usize,
    entries: usize,
    payload: usize,
    edges: usize,
    deadline: Option<Instant>,
}

impl Work {
    fn charge(&mut self, ops: usize, entries: usize) -> Result<()> {
        self.poll()?;
        let payload = entries.checked_mul(128).ok_or(Refusal::Budget)?;
        if ops > 1_000_000 - self.ops
            || entries > 262_144 - self.entries
            || payload > 32 * 1024 * 1024 - self.payload
        {
            return Err(Refusal::Budget);
        }
        self.ops += ops;
        self.entries += entries;
        self.payload += payload;
        Ok(())
    }
    fn poll(&self) -> Result<()> {
        if self.deadline.is_some_and(|d| Instant::now() >= d) {
            Err(Refusal::Budget)
        } else {
            Ok(())
        }
    }
}

/// Exact domain-independent affine identity, usable only with its source context.
#[derive(Clone, Debug)]
struct Form {
    constant: Rational,
    terms: BTreeMap<usize, Rational>,
}

impl Form {
    fn constant(x: Rational) -> Self {
        Self {
            constant: x,
            terms: BTreeMap::new(),
        }
    }
    fn copy(&self, work: &mut Work) -> Result<Self> {
        work.charge(0, self.terms.len() + 1)?;
        Ok(self.clone())
    }
    fn scale(mut self, x: Rational, work: &mut Work) -> Result<Self> {
        self.constant = self.constant.mul(x, work)?;
        for value in self.terms.values_mut() {
            *value = value.mul(x, work)?;
        }
        self.terms.retain(|_, x| x.n != 0);
        Ok(self)
    }
    fn add(mut self, other: &Self, work: &mut Work) -> Result<Self> {
        self.constant = self.constant.add(other.constant, work)?;
        work.charge(0, other.terms.len())?;
        for (&column, &value) in &other.terms {
            let result = self
                .terms
                .get(&column)
                .copied()
                .unwrap_or(Rational::ZERO)
                .add(value, work)?;
            if result.n == 0 {
                self.terms.remove(&column);
            } else {
                self.terms.insert(column, result);
            }
        }
        Ok(self)
    }
    /// Export exact point coefficients. No coefficient threshold is applied.
    fn numerical_view(&self) -> Result<(f64, Vec<(usize, f64)>)> {
        Ok((
            self.constant.export()?,
            self.terms
                .iter()
                .map(|(&j, &a)| Ok((j, a.export()?)))
                .collect::<Result<_>>()?,
        ))
    }
}

/// Complete outcome of one exact row projection.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Projection {
    /// Number of scalar bounds changed by this row's atomic delta.
    pub changes: usize,
    /// This row proves a constant contradiction or a newly empty intersection.
    pub contradiction: bool,
    /// The row has no nonzero variable coefficients.
    pub constant_row: bool,
}

/// One operation's exact authority, with an immutable source and cumulative budget.
pub struct Context<'a> {
    model: &'a ModelRepr,
    work: Work,
    memo: Vec<Option<Result<Form>>>,
    active: Vec<bool>,
    height: Vec<usize>,
}

impl<'a> Context<'a> {
    /// Validate original column blocks and reserve bounded extraction storage.
    /// The caller supplies the existing outer deadline; this function never resets it.
    pub fn new(model: &'a ModelRepr, deadline: Option<Instant>) -> Result<Self> {
        let nodes = model.arena.len();
        if nodes > 16_384 || model.variables.len() > 16_384 || model.constraints.len() > 16_384 {
            return Err(Refusal::Budget);
        }
        let mut work = Work {
            deadline,
            ..Work::default()
        };
        work.charge(
            nodes,
            nodes + model.variables.len() + model.constraints.len(),
        )?;
        let mut offset = 0usize;
        for v in &model.variables {
            work.poll()?;
            if v.offset != offset
                || v.size != 1
                || !v.shape.is_empty()
                || v.lb.len() != 1
                || v.ub.len() != 1
            {
                return Err(Refusal::Source);
            }
            offset = offset.checked_add(v.size).ok_or(Refusal::Source)?;
        }
        if offset != model.n_vars {
            return Err(Refusal::Source);
        }
        Ok(Self {
            model,
            work,
            memo: vec![None; nodes],
            active: vec![false; nodes],
            height: vec![0; nodes],
        })
    }

    /// The borrowed immutable native source. Python source capture is a separate obligation.
    pub fn source(&self) -> &ModelRepr {
        &self.model
    }

    /// Export one admitted scalar view, charging every exported map entry.
    pub fn affine_view(&mut self, root: ExprId) -> Result<(f64, Vec<(usize, f64)>)> {
        let form = self.extract(root)?;
        self.work
            .charge(form.terms.len() + 1, form.terms.len() + 1)?;
        let view = form.numerical_view()?;
        self.work.poll()?;
        Ok(view)
    }

    /// Derive a scalar form without bound substitution. Shared edges retain multiplicity.
    fn extract(&mut self, root: ExprId) -> Result<Form> {
        let mut stack = vec![(root, false, 0usize)];
        while let Some((id, done, depth)) = stack.pop() {
            self.work.poll()?;
            if id.0 >= self.memo.len() {
                return Err(Refusal::Source);
            }
            if self.memo[id.0].is_some() {
                continue;
            }
            if done {
                self.active[id.0] = false;
                let children = self.children(id)?;
                let height = children
                    .iter()
                    .map(|c| self.height[c.0] + 1)
                    .max()
                    .unwrap_or(0);
                self.height[id.0] = height;
                if height > 1024 {
                    self.memo[id.0] = Some(Err(Refusal::Budget));
                    return Err(Refusal::Budget);
                }
                // A structurally nonlinear sibling cannot hide an invalid source.
                let refusal = children.iter().find_map(|c| match self.memo[c.0].as_ref() {
                    Some(Err(e)) if *e != Refusal::NotAffine => Some(*e),
                    _ => None,
                });
                let form = match refusal {
                    Some(e) => Err(e),
                    None => self.combine(id),
                };
                self.memo[id.0] = Some(form);
                continue;
            }
            if depth > 1024 {
                return Err(Refusal::Budget);
            }
            if self.active[id.0] {
                return Err(Refusal::Source);
            }
            self.active[id.0] = true;
            let children = self.children(id)?;
            if children.len() > 65_536 - self.work.edges {
                return Err(Refusal::Budget);
            }
            self.work.edges += children.len();
            self.work.charge(1, children.len() + 1)?;
            stack.push((id, true, depth));
            for child in children.into_iter().rev() {
                self.work.poll()?;
                stack.push((child, false, depth + 1));
            }
        }
        self.copy(root)
    }

    fn children(&mut self, id: ExprId) -> Result<Vec<ExprId>> {
        let source = self.model;
        let node = source.arena.get(id);
        let count = match node {
            ExprNode::BinaryOp { .. } | ExprNode::MatMul { .. } => 2,
            ExprNode::UnaryOp { .. } | ExprNode::Index { .. } | ExprNode::Sum { .. } => 1,
            ExprNode::FunctionCall { args, .. } => args.len(),
            ExprNode::SumOver { terms } => terms.len(),
            _ => 0,
        };
        self.work.charge(0, count)?;
        Ok(match node {
            ExprNode::BinaryOp { left, right, .. } | ExprNode::MatMul { left, right } => {
                vec![*left, *right]
            }
            ExprNode::UnaryOp { operand, .. } | ExprNode::Sum { operand, .. } => vec![*operand],
            ExprNode::Index { base, .. } => vec![*base],
            ExprNode::FunctionCall { args, .. } => args.clone(),
            ExprNode::SumOver { terms } => terms.clone(),
            _ => vec![],
        })
    }

    fn copy(&mut self, id: ExprId) -> Result<Form> {
        let form = self
            .memo
            .get(id.0)
            .and_then(|x| x.as_ref())
            .ok_or(Refusal::Source)?;
        match form {
            Ok(x) => x.copy(&mut self.work),
            Err(e) => Err(*e),
        }
    }

    fn combine(&mut self, id: ExprId) -> Result<Form> {
        let source = self.model;
        match source.arena.get(id) {
            ExprNode::Constant(x) => {
                self.work.charge(1, 1)?;
                Ok(Form::constant(Rational::from_f64(*x)?))
            }
            ExprNode::Variable {
                index, size, shape, ..
            } => {
                let v = source.variables.get(*index).ok_or(Refusal::Source)?;
                if *size != v.size || *shape != v.shape {
                    return Err(Refusal::Source);
                }
                self.work.charge(0, 2)?;
                let mut form = Form::constant(Rational::ZERO);
                form.terms.insert(v.offset, Rational::ONE);
                Ok(form)
            }
            ExprNode::UnaryOp {
                op: UnOp::Neg,
                operand,
            } => {
                let value = self.copy(*operand)?;
                value.scale(Rational { n: -1, d: 1 }, &mut self.work)
            }
            ExprNode::BinaryOp { op, left, right } => {
                // Inspect both children before any constant-zero shortcut.
                let a = self.copy(*left);
                let b = self.copy(*right);
                // A source/arithmetic refusal is stronger than structural non-affinity.
                let (a, b) = match (a, b) {
                    (Err(e), _) if e != Refusal::NotAffine => return Err(e),
                    (_, Err(e)) if e != Refusal::NotAffine => return Err(e),
                    (a, b) => (a?, b?),
                };
                match op {
                    BinOp::Add => a.add(&b, &mut self.work),
                    BinOp::Sub => {
                        let b = b.scale(Rational { n: -1, d: 1 }, &mut self.work)?;
                        a.add(&b, &mut self.work)
                    }
                    BinOp::Mul if a.terms.is_empty() => b.scale(a.constant, &mut self.work),
                    BinOp::Mul if b.terms.is_empty() => a.scale(b.constant, &mut self.work),
                    BinOp::Div if b.terms.is_empty() && b.constant.n != 0 => {
                        let scale = Rational::ONE.div(b.constant, &mut self.work)?;
                        a.scale(scale, &mut self.work)
                    }
                    BinOp::Div if b.terms.is_empty() && b.constant.n == 0 => Err(Refusal::Source),
                    _ => Err(Refusal::NotAffine),
                }
            }
            ExprNode::SumOver { terms } => {
                let mut sum = Form::constant(Rational::ZERO);
                for term in terms {
                    let value = self.copy(*term)?;
                    sum = sum.add(&value, &mut self.work)?;
                }
                Ok(sum)
            }
            ExprNode::Parameter { .. }
            | ExprNode::ConstantArray(..)
            | ExprNode::Index { .. }
            | ExprNode::MatMul { .. }
            | ExprNode::Sum { .. } => Err(Refusal::Source),
            _ => Err(Refusal::NotAffine),
        }
    }

    /// Evaluate an admitted original row at exact stored binary64 coordinates.
    pub fn point_value(&mut self, root: ExprId, point: &[f64]) -> Result<f64> {
        let form = self.extract(root)?;
        let mut value = form.constant;
        for (&column, &coefficient) in &form.terms {
            let x = Rational::from_f64(*point.get(column).ok_or(Refusal::Source)?)?;
            value = value.add(coefficient.mul(x, &mut self.work)?, &mut self.work)?;
        }
        self.work.poll()?;
        value.export()
    }

    /// Compute exact signed rest extrema and publish one entire row delta atomically.
    /// Nonrepresentable projected endpoints retain the incoming weaker endpoint.
    pub fn project(&mut self, row: usize, bounds: &mut [Interval]) -> Result<Projection> {
        let source = self.model;
        let c = source.constraints.get(row).ok_or(Refusal::Source)?;
        let form = self.extract(c.body)?;
        let rhs = Rational::from_f64(c.rhs)?;
        if form.terms.is_empty() {
            let difference = form
                .constant
                .add(rhs.neg(&mut self.work)?, &mut self.work)?;
            let contradiction = match c.sense {
                ConstraintSense::Eq => difference.n != 0,
                ConstraintSense::Le => difference.n > 0,
                ConstraintSense::Ge => difference.n < 0,
            };
            self.work.poll()?;
            return Ok(Projection {
                changes: 0,
                contradiction,
                constant_row: true,
            });
        }
        let mut products = Vec::new();
        self.work.charge(0, form.terms.len() * 8 + 2)?;
        for (&column, &coefficient) in &form.terms {
            let b = bounds.get(column).ok_or(Refusal::Source)?;
            let lo = Rational::from_f64(b.lo)?;
            let hi = Rational::from_f64(b.hi)?;
            let (lo, hi) = if coefficient.n > 0 {
                (lo, hi)
            } else {
                (hi, lo)
            };
            products.push((
                column,
                coefficient,
                coefficient.mul(lo, &mut self.work)?,
                coefficient.mul(hi, &mut self.work)?,
            ));
        }
        let mut prefix = vec![(form.constant, form.constant)];
        for &(_, _, lo, hi) in &products {
            let prev = *prefix.last().ok_or(Refusal::Source)?;
            prefix.push((
                prev.0.add(lo, &mut self.work)?,
                prev.1.add(hi, &mut self.work)?,
            ));
        }
        let mut suffix = (Rational::ZERO, Rational::ZERO);
        let mut delta = Vec::new();
        for (i, &(column, coefficient, lo, hi)) in products.iter().enumerate().rev() {
            let rest_lo = prefix[i].0.add(suffix.0, &mut self.work)?;
            let rest_hi = prefix[i].1.add(suffix.1, &mut self.work)?;
            let mut b = bounds[column];
            for (enabled, rest, upper) in [
                (c.sense != ConstraintSense::Ge, rest_lo, coefficient.n > 0),
                (c.sense != ConstraintSense::Le, rest_hi, coefficient.n < 0),
            ] {
                if enabled {
                    let endpoint = rhs
                        .add(rest.neg(&mut self.work)?, &mut self.work)?
                        .div(coefficient, &mut self.work)?;
                    match endpoint.export() {
                        Ok(x) => {
                            if upper {
                                b.hi = b.hi.min(x);
                            } else {
                                b.lo = b.lo.max(x);
                            }
                        }
                        Err(Refusal::Export) => {}
                        Err(e) => return Err(e),
                    }
                }
            }
            if b.lo != bounds[column].lo || b.hi != bounds[column].hi {
                delta.push((column, b));
            }
            suffix = (
                suffix.0.add(lo, &mut self.work)?,
                suffix.1.add(hi, &mut self.work)?,
            );
        }
        self.work.poll()?;
        let count = delta.len();
        let contradiction = delta
            .iter()
            .any(|(column, b)| bounds[*column].lo <= bounds[*column].hi && b.lo > b.hi);
        for (column, b) in delta {
            bounds[column] = b;
        }
        Ok(Projection {
            changes: count,
            contradiction,
            constant_row: false,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::expr::{ConstraintRepr, ExprArena, ObjectiveSense, VarInfo, VarType};

    fn model() -> ModelRepr {
        let mut arena = ExprArena::new();
        let x = arena.add(ExprNode::Variable {
            name: "x".into(),
            index: 0,
            size: 1,
            shape: vec![],
        });
        ModelRepr {
            arena,
            objective: x,
            objective_sense: ObjectiveSense::Minimize,
            constraints: vec![],
            variables: vec![VarInfo {
                name: "x".into(),
                var_type: VarType::Continuous,
                offset: 0,
                size: 1,
                shape: vec![],
                lb: vec![0.0],
                ub: vec![10.0],
            }],
            n_vars: 1,
        }
    }

    fn binary(m: &mut ModelRepr, op: BinOp, left: ExprId, right: ExprId) -> ExprId {
        m.arena.add(ExprNode::BinaryOp { op, left, right })
    }

    #[test]
    fn cancellation_nonzero_and_aliases_preserve_original_rows() {
        let mut m = model();
        let x = m.objective;
        let large = m.arena.add(ExprNode::Constant(9007199254740992.0));
        let shared = binary(&mut m, BinOp::Mul, large, x);
        let a = binary(&mut m, BinOp::Add, shared, x);
        let b = binary(&mut m, BinOp::Sub, a, shared);
        let zero = binary(&mut m, BinOp::Sub, b, x);
        let tiny = m.arena.add(ExprNode::Constant(2.0f64.powi(-54)));
        let tiny_x = binary(&mut m, BinOp::Mul, tiny, x);
        let nonzero = binary(&mut m, BinOp::Add, zero, tiny_x);
        m.constraints.push(ConstraintRepr {
            body: zero,
            sense: ConstraintSense::Eq,
            rhs: 0.0,
            name: Some("original".into()),
        });
        let mut ctx = Context::new(&m, None).unwrap();
        assert_eq!(
            ctx.extract(zero).unwrap().numerical_view().unwrap(),
            (0.0, vec![])
        );
        assert_eq!(
            ctx.extract(nonzero).unwrap().numerical_view().unwrap(),
            (0.0, vec![(0, 2.0f64.powi(-54))])
        );
        assert_eq!(ctx.point_value(nonzero, &[1.0]).unwrap(), 2.0f64.powi(-54));
        let mut bounds = vec![Interval::new(0.0, 10.0)];
        assert_eq!(ctx.project(0, &mut bounds).unwrap().changes, 0);
        assert_eq!(bounds[0].hi, 10.0);
        assert_eq!(m.constraints[0].body, zero);
    }

    #[test]
    fn rational_and_export_boundaries_are_refusals() {
        let mut w = Work::default();
        let third = Rational::ONE
            .div(Rational::from_f64(3.0).unwrap(), &mut w)
            .unwrap();
        assert_eq!(third.export(), Err(Refusal::Export));
        let large = Rational::from_f64(9007199254740992.0).unwrap();
        assert_eq!(
            large.add(Rational::ONE, &mut w).unwrap().export(),
            Err(Refusal::Export)
        );
        for x in [f64::MAX, f64::from_bits(1), f64::INFINITY, f64::NAN] {
            assert!(Rational::from_f64(x).is_err());
        }
        for x in [-0.0, 1.0, -1.0, 2.0f64.powi(-125), 2.0f64.powi(125), 1.5] {
            assert_eq!(Rational::from_f64(x).unwrap().export().unwrap(), x);
        }
        assert_eq!(
            Rational::new(LIMIT, 2)
                .unwrap()
                .div(Rational::new(LIMIT, 2).unwrap(), &mut w),
            Err(Refusal::Arithmetic)
        );
    }

    #[test]
    fn signed_projection_and_atomic_refusal() {
        for sign in [-1.0, 1.0] {
            let mut m = model();
            let x = m.objective;
            let coefficient = m.arena.add(ExprNode::Constant(sign * 3.0));
            let body = binary(&mut m, BinOp::Mul, coefficient, x);
            m.constraints.push(ConstraintRepr {
                body,
                sense: ConstraintSense::Eq,
                rhs: sign,
                name: None,
            });
            let mut ctx = Context::new(&m, None).unwrap();
            let mut bounds = vec![Interval::new(0.0, 10.0)];
            assert_eq!(ctx.project(0, &mut bounds).unwrap().changes, 0); // 1/3 cannot be fixed to its nearest float.
            assert_eq!((bounds[0].lo, bounds[0].hi), (0.0, 10.0));
        }
        let mut m = model();
        m.constraints.push(ConstraintRepr {
            body: m.objective,
            sense: ConstraintSense::Eq,
            rhs: 2.0,
            name: None,
        });
        let mut ctx = Context::new(&m, Some(Instant::now())).err();
        assert_eq!(ctx.take(), Some(Refusal::Budget));
        let mut ctx = Context::new(&m, None).unwrap();
        let mut bounds = vec![Interval::new(0.0, f64::INFINITY)];
        assert_eq!(ctx.project(0, &mut bounds), Err(Refusal::Source));
        assert_eq!((bounds[0].lo, bounds[0].hi), (0.0, f64::INFINITY));
    }

    #[test]
    fn unsupported_children_do_not_disappear_behind_zero() {
        let mut m = model();
        let zero = m.arena.add(ExprNode::Constant(0.0));
        let undefined = binary(&mut m, BinOp::Div, zero, zero);
        let product = binary(&mut m, BinOp::Mul, zero, undefined);
        let mut ctx = Context::new(&m, None).unwrap();
        assert_eq!(ctx.extract(product).unwrap_err(), Refusal::Source);
    }

    #[test]
    fn exact_rest_extrema_keep_tiny_and_cancelling_contributions() {
        for activity_case in [false, true] {
            let mut m = model();
            for i in 1..if activity_case { 3 } else { 2 } {
                m.variables.push(VarInfo {
                    name: format!("v{i}"),
                    var_type: VarType::Continuous,
                    offset: i,
                    size: 1,
                    shape: vec![],
                    lb: vec![0.0],
                    ub: vec![0.0],
                });
                m.n_vars += 1;
            }
            let x = m.objective;
            let y = m.arena.add(ExprNode::Variable {
                name: "y".into(),
                index: 1,
                size: 1,
                shape: vec![],
            });
            let body;
            let mut bounds;
            if activity_case {
                let z = m.arena.add(ExprNode::Variable {
                    name: "z".into(),
                    index: 2,
                    size: 1,
                    shape: vec![],
                });
                let c = m.arena.add(ExprNode::Constant(9007199254740992.0));
                let cz = binary(&mut m, BinOp::Mul, c, z);
                let xy = binary(&mut m, BinOp::Add, x, y);
                body = binary(&mut m, BinOp::Sub, xy, cz);
                bounds = vec![
                    Interval::new(0.0, 1.0),
                    Interval::new(9007199254740992.0, 9007199254740992.0),
                    Interval::new(1.0, 1.0),
                ];
            } else {
                let c = m.arena.add(ExprNode::Constant(2.0f64.powi(-54)));
                let cy = binary(&mut m, BinOp::Mul, c, y);
                body = binary(&mut m, BinOp::Add, x, cy);
                bounds = vec![
                    Interval::new(0.0, 1.0),
                    Interval::new(-2.0f64.powi(54), -2.0f64.powi(54)),
                ];
            }
            m.constraints.push(ConstraintRepr {
                body,
                sense: ConstraintSense::Eq,
                rhs: 0.0,
                name: None,
            });
            let mut ctx = Context::new(&m, None).unwrap();
            ctx.project(0, &mut bounds).unwrap();
            let expected = if activity_case { 0.0 } else { 1.0 };
            assert_eq!((bounds[0].lo, bounds[0].hi), (expected, expected));
        }
    }

    #[test]
    fn row_refusal_is_atomic_after_an_earlier_candidate_delta() {
        let mut m = model();
        let x = m.objective;
        m.variables.push(VarInfo {
            name: "y".into(),
            var_type: VarType::Continuous,
            offset: 1,
            size: 1,
            shape: vec![],
            lb: vec![0.0],
            ub: vec![1.0],
        });
        m.n_vars = 2;
        let y = m.arena.add(ExprNode::Variable {
            name: "y".into(),
            index: 1,
            size: 1,
            shape: vec![],
        });
        let body = binary(&mut m, BinOp::Add, x, y);
        m.constraints.push(ConstraintRepr {
            body,
            sense: ConstraintSense::Le,
            rhs: 1.0,
            name: None,
        });
        let mut ctx = Context::new(&m, None).unwrap();
        let form = ctx.extract(body).unwrap();
        let mut bounds = vec![Interval::new(0.0, 10.0), Interval::new(0.0, 10.0)];
        // Exhaust during projection, after all source extraction has completed.
        // Every possible interrupted step must leave the whole row unchanged.
        for remaining in 0..24 {
            let mut ctx = Context::new(&m, None).unwrap();
            ctx.memo[body.0] = Some(Ok(form.clone()));
            ctx.work.ops = 1_000_000 - remaining;
            let result = ctx.project(0, &mut bounds);
            if result == Err(Refusal::Budget) {
                assert_eq!((bounds[0].hi, bounds[1].hi), (10.0, 10.0));
            } else {
                assert!(result.is_ok());
                bounds = vec![Interval::new(0.0, 10.0), Interval::new(0.0, 10.0)];
            }
        }
    }

    #[test]
    fn memoized_subgraphs_cannot_bypass_root_depth_limits() {
        let mut m = model();
        let mut root = m.objective;
        for _ in 0..1000 {
            root = m.arena.add(ExprNode::UnaryOp {
                op: UnOp::Neg,
                operand: root,
            });
        }
        let suffix = root;
        for _ in 0..1000 {
            root = m.arena.add(ExprNode::UnaryOp {
                op: UnOp::Neg,
                operand: root,
            });
        }
        let mut ctx = Context::new(&m, None).unwrap();
        assert!(ctx.affine_view(suffix).is_ok());
        assert_eq!(ctx.affine_view(root), Err(Refusal::Budget));
        let mut ctx = Context::new(&m, None).unwrap();
        assert_eq!(ctx.affine_view(root), Err(Refusal::Budget));
    }

    #[test]
    fn nonaffine_siblings_and_unsupported_operators_preserve_source_refusal() {
        use crate::expr::MathFunc;
        let mut m = model();
        let x = m.objective;
        let nonlinear = binary(&mut m, BinOp::Mul, x, x);
        let nan = m.arena.add(ExprNode::Constant(f64::NAN));
        let sum = m.arena.add(ExprNode::SumOver {
            terms: vec![nonlinear, nan],
        });
        let abs = m.arena.add(ExprNode::UnaryOp {
            op: UnOp::Abs,
            operand: nan,
        });
        let sin = m.arena.add(ExprNode::FunctionCall {
            func: MathFunc::Sin,
            args: vec![nan],
        });
        let dangling = m.arena.add(ExprNode::FunctionCall {
            func: MathFunc::Sin,
            args: vec![ExprId(usize::MAX)],
        });
        let mut ctx = Context::new(&m, None).unwrap();
        for root in [sum, abs, sin, dangling] {
            assert_eq!(ctx.affine_view(root), Err(Refusal::Source));
        }
    }

    #[test]
    fn constant_rows_report_tautologies_and_contradictions_without_fixing() {
        let mut m = model();
        let constant = m.arena.add(ExprNode::Constant(2.0));
        for (sense, rhs) in [
            (ConstraintSense::Eq, 2.0),
            (ConstraintSense::Eq, 1.0),
            (ConstraintSense::Le, 3.0),
            (ConstraintSense::Le, 1.0),
            (ConstraintSense::Ge, 1.0),
            (ConstraintSense::Ge, 3.0),
        ] {
            m.constraints.push(ConstraintRepr {
                body: constant,
                sense,
                rhs,
                name: None,
            });
        }
        let mut ctx = Context::new(&m, None).unwrap();
        let mut bounds = vec![Interval::new(0.0, 10.0)];
        for row in 0..6 {
            assert_eq!(
                ctx.project(row, &mut bounds).unwrap(),
                Projection {
                    changes: 0,
                    contradiction: row % 2 == 1,
                    constant_row: true,
                }
            );
            assert_eq!((bounds[0].lo, bounds[0].hi), (0.0, 10.0));
        }
    }
}
