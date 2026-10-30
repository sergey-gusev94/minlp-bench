# Precise Huang method comparison

Both completed full reviews pass the complete pump-head-band note at
SHA-256 `03851bd6d7ad29d230cf951e7ef45e2b1d444201d4bc5a8d93e54cab4ddef14a`.
The second requests one nonblocking prior-work clarification, recorded here
without changing that frozen mathematical source.

Huang's printed Example 5.41 uses a DIFFERENT pump polynomial and box:
its coefficients are approximately (25.9267,18.1348,22.1276,-42.6895),
with speed in [0.85,1] and flow in [0.4,0.7]. Its numerical Table 5.1
rows cannot be copied verbatim and called valid for station D.

The precise containment statement used here is: every valid affine
box-domain cost underestimator correctly instantiated for the literal
station-D polynomial and box is implied by the entire joint cubic/power
box hull in baseline B. Each six-atom source point satisfies that epigraph
pointwise. This is a comparison with Huang's METHOD, not an assertion
that his printed example uses our coefficients, box, or cut rows.

Polytope-specific or further physics-restricted underestimators are not
automatically implied by this box baseline. The exact local source and
page locators are recorded in the note and the second complete review.
No numerical certificate, global-validity deduction, source mapping or
strength claim changes in this clarification. External priority and
practical solver benefit remain unresolved.
