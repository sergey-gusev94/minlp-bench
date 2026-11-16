#include "../lowdim.cpp"
#include <cassert>
#include <iostream>
using namespace lowdim;
static bool contains(I a, Q x) { return Q(a.l) <= x && x <= Q(a.h); }
static LDOutput run(std::vector<LDNode> &tape, int root, std::vector<double> &lo, std::vector<double> &hi,
                    std::vector<double> &point, std::vector<LDRow> rows = {}) {
   LDInput in{tape.data(),
              int(tape.size()),
              int(lo.size()),
              root,
              lo.data(),
              hi.data(),
              rows.data(),
              int(rows.size()),
              60,
              1e-9,
              0,
              -INFINITY,
              0};
   LDOutput out{};
   out.point = point.data();
   ld_minimize(&in, &out);
   return out;
}
int main() {
   // Exact arithmetic really is exact in the benchmark's GMP/MPFR-off build.
   Q big = Q(1);
   for (int j = 0; j < 120; ++j)
      big *= 2;
   assert(big + 1 - big == 1);
   assert(contains(rational(Q(1) / 3), Q(1) / 3));
   for (double x : {-100., -1., -.125, 0., .125, 1., 100.}) {
      I e = exp(I(x));
      assert(e.l <= std::exp(x) && std::exp(x) <= e.h);
   }
   for (double x : {1e-200, .5, 1., 2., 1e200}) {
      I l = log(I(x));
      assert(l.l <= std::log(x) && std::log(x) <= l.h);
   }
   I den = I(1) + I(1);
   I z = (I(2) - I(1)) / (I(2) + I(1));
   assert(z.l <= 1. / 3 && z.h >= 1. / 3);
   assert(root(I(0, 1)).l == 0);
   Budget exponent_budget;
   budget = &exponent_budget;
   exp(I(-1024));
   budget = nullptr;
   assert(exponent_budget.ops >= 13); // exponent range reduction is charged

   // Exact powers cannot grow uncharged through many oversized operands.
   Budget exact_budget;
   budget = &exact_budget;
   Program too_large;
   too_large.nodes = {{LD_CONST, -1, -1, 1e300}, {LD_POW, 0, -1, 32}};
   bool bit_refused = false;
   try {
      too_large.exact(1);
   } catch (const Refused &) {
      bit_refused = true;
   }
   budget = nullptr;
   assert(bit_refused && exact_budget.elapsed() < .05);
   // Natural, mean-value and Taylor bounds, including indefinite and singular
   // face systems. Unresolved faces retain a lower bound rather than vanish.
   Vec g{};
   Mat H{};
   std::array<double, 3> rho{1, 1, 1};
   H[0][0] = I(-2);
   H[1][1] = I(0);
   assert(quadratic_lower(g, H, rho, 2) <= -1);
   std::vector<LDNode> t{{LD_VAR, -1, -1, 0}, {LD_POW, 0, -1, 2}};
   std::vector<double> lo{-1}, hi{1}, point(1, 99);
   auto r = run(t, 1, lo, hi, point);
   assert(r.status == LD_GAP && r.lower <= 0 && r.upper >= 0 && r.upper - r.lower <= 1e-9 && point[0] == 0);
   // Packed scalar tapes preserve the exact expression and objective sign.
   std::vector<int> op{2, 1, 7};
   std::vector<int64_t> pa{-1, -1, 0}, pb{-1, -1, 1}, ptr(4, 0);
   std::vector<double> constants{0, 2, 0};
   LDPacked packed{op.data(), pa.data(), pb.data(), constants.data(), nullptr, ptr.data(), 3, 0, 2};
   LDInput packed_input{nullptr, 0, 1, 1, lo.data(), hi.data(), nullptr, 0, 60, 1e-9, 0, -INFINITY, 0};
   LDOutput packed_result{};
   packed_result.point = point.data();
   assert(ld_minimize_packed(&packed, &packed_input, &packed_result) == LD_GAP);
   assert(packed_result.lower <= 0 && packed_result.upper >= 0 && point[0] == 0);
   packed_input.objective = -1;
   assert(ld_minimize_packed(&packed, &packed_input, &packed_result) == LD_GAP);
   assert(packed_result.lower <= -1 && packed_result.upper >= -1);
   packed_input.objective = 1;
   // A long left-deep sum is balanced, rather than refused for recursion depth.
   op = {1}; pa = {-1}; pb = {-1}; constants = {0};
   for (int i = 1; i < 600; ++i) {
      op.push_back(3); pa.push_back(i - 1); pb.push_back(0); constants.push_back(0);
   }
   ptr.resize(601, 0);
   packed = {op.data(), pa.data(), pb.data(), constants.data(), nullptr, ptr.data(), 600, 0, 599};
   assert(ld_minimize_packed(&packed, &packed_input, &packed_result) == LD_GAP);
   assert(packed_result.lower == 0 && packed_result.upper == 0);
   point[0] = 99;
   pa[599] = 599; // forward/self reference: no partial result or point write
   assert(ld_minimize_packed(&packed, &packed_input, &packed_result) == LD_REFUSED);
   assert(point[0] == 99);
   // A resource refusal never writes a caller's point.
   LDInput in{t.data(), int(t.size()), 1, 1, lo.data(), hi.data(), nullptr, 0, 60, 1e-9, 0, -INFINITY, .05};
   LDOutput refused{};
   point[0] = 99;
   refused.point = point.data();
   ld_minimize(&in, &refused);
   assert(refused.status == LD_REFUSED && point[0] == 99);
   // Unsupported floating-point modes refuse without touching the point.
   in.probe_seconds = 0;
   int rounding = std::fegetround();
   std::fesetround(FE_UPWARD);
   ld_minimize(&in, &refused);
   std::fesetround(rounding);
   assert(refused.status == LD_REFUSED && point[0] == 99);
#if defined(__SSE2__)
   auto control = _mm_getcsr();
   _mm_setcsr(control | (1u << 15) | (1u << 6));
   ld_minimize(&in, &refused);
   _mm_setcsr(control);
   assert(refused.status == LD_REFUSED && point[0] == 99);
#endif
   // A host number cannot become a pruning incumbent. old_lower controls
   // admission only, even when it is inconsistent with this source problem.
   in.old_lower = 100;
   in.probe_seconds = 0;
   ld_minimize(&in, &refused);
   assert(refused.lower <= 0 && refused.upper >= 0);
   // An actual cover/upper crossing is a failed certificate, never clamped.
   Program broken;
   broken.d = 1;
   broken.root = 1;
   broken.nodes = t;
   broken.box = {I(-1, 1)};
   Search crossing(broken);
   crossing.U = 0;
   Cell bad;
   bad.box[0] = I(-1, 1);
   bad.lower = 1;
   bool failed = false;
   try {
      crossing.bound(bad);
   } catch (const std::logic_error &) {
      failed = true;
   }
   assert(failed);
   // Constant-pivot core elimination is separate from native acceptance.
   // y=2*x, objective (y-1)^2; bounded decoder ensures an actual upper witness.
   t = {{LD_VAR, -1, -1, 0}, {LD_VAR, -1, -1, 1},    {LD_CONST, -1, -1, -2}, {LD_MUL, 2, 0, 0},
        {LD_ADD, 1, 3, 0},   {LD_CONST, -1, -1, -1}, {LD_ADD, 1, 5, 0},      {LD_POW, 6, -1, 2}};
   lo = {0, 0};
   hi = {1, 2};
   point.resize(2);
   r = run(t, 7, lo, hi, point, {{4, 0, 0}});
   assert(r.status == LD_GAP && r.dimension == 1 && r.nonlinear_definitions == 1 && r.lower <= 0 &&
          r.upper >= 0);
   assert(std::abs(point[0] - .5) < 1e-6 && std::abs(point[1] - 1) < 1e-6);
   // A ranged definition is not silently treated as equality.
   r = run(t, 7, lo, hi, point, {{4, -1e-6, 1e-6}});
   assert(r.status == LD_REFUSED);
   // Perturbed 1-D radial counterexample: the stored distance can be q+p.
   // The exact kernel derivative in s is finite at zero. A first-order value
   // allowance covers negative p whenever the NATIVE contract proves s>=0.
   I a(2.23606797749979), b(1.66666666666667), A(1);
   I L = A * (abs(I(2) * b - square(a)) + b / I(2.718281828459045));
   L.h = up(L.h); // use a safe 1/e upper below
   L = A * (abs(I(2) * b - square(a)) + b * exp(I(-1))) / I(2);
   auto K = [&](I s) {
      I r = root(s);
      return (I(1) + a * r + b * s) * exp(-a * r);
   };
   double y = 1e-4, p = -9e-9;
   I q = square(I(y)), stored = q + I(p);
   assert(stored.l > 0);
   I difference = K(stored) - K(q);
   assert(abs(difference).h <= (L * I(std::abs(p))).h + 1e-13);
   bool negative_refused = false;
   try {
      K(I(-1e-10));
   } catch (const Refused &) {
      negative_refused = true;
   }
   assert(negative_refused);
   assert(Q(a.l) * Q(a.l) - 3 * Q(b.l) != 0); // rounded coefficients must stay literal
   // The radial Hessian enclosure remains finite on a cell containing a centre.
   Program radial;
   radial.d = 1;
   radial.root = 0;
   radial.nodes = {{LD_CONST, -1, -1, 0}};
   Function f(radial);
   f.radial = true;
   Atom atom;
   atom.weight = I(1);
   atom.a = a;
   atom.b = b;
   atom.C = a * (square(a) - I(3) * b);
   atom.D = square(a) * b;
   atom.metric[0][0] = I(1);
   SquareTerm term;
   term.weight = I(1);
   term.linear[0] = I(1);
   atom.squares.push_back(term);
   f.atoms.push_back(atom);
   std::array<I, 3> box{};
   box[0] = I(-1e-9, 1e-9);
   auto jet = f.eval(box, true);
   assert(jet.h[0][0].finite());
   // Linking-row payment is signed and includes every row. Missing native
   // envelope, including an unmapped gcd/aggregation, is a hard refusal.
   t = {
       {LD_VAR, -1, -1, 0}, {LD_POW, 0, -1, 2}, {LD_CONST, -1, -1, -1}, {LD_MUL, 2, 0, 0}, {LD_ADD, 1, 3, 0}};
   lo = {-1};
   hi = {1};
   LDInput block{t.data(), 5, 1, 4, lo.data(), hi.data(), nullptr, 0, 60, 1e-8, 0, -INFINITY, 0};
   LDInput blocks[] = {block, block};
   double lambda[] = {-1}, side[] = {1}, eta[] = {.1};
   LDPhaseInput phase{blocks, 2, 1, lambda, side, eta, 0, 60, 0};
   LDPhaseOutput pr{};
   assert(ld_phase_bound(&phase, &pr) == LD_REFUSED);
   phase.certified_envelope = 1;
   for (int sign : {-1, 1}) {
      t[2].value = sign;
      lambda[0] = sign;
      side[0] = -sign;
      assert(ld_phase_bound(&phase, &pr) == LD_BOUND);
      assert(pr.lower <= .4 && pr.lower > .39999);
      // At the accepted edge sum(x)=+/-0.9, f=0.405. Omitting the
      // linking-row allowance would incorrectly publish 0.5.
      assert(pr.lower <= .405 && pr.lower + .1 > .405);
   }
   lambda[0] = 1e308;
   side[0] = 1e308;
   assert(ld_phase_bound(&phase, &pr) == LD_REFUSED);
   std::cout << "certified lowdim: all arithmetic and producer checks passed\n";
}
