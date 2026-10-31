def _native_kernel_seed(model, lb, ub, sign, off, n_orig, outer_deadline=None, source=None):
    """Return ``(internal_value, point)`` — a genuinely-attained incumbent to seed the
    native solve (``internal_value`` in kernel-internal minimize units, ``point`` the
    verified original-variable vector) — or ``(None, None)`` if no verified feasible
    point is available.

    Draws candidate feasible points from :func:`_native_kernel_seed_candidates`,
    RIGOROUSLY re-verifies each against the original model
    (:func:`_native_kernel_verify_point`), maps its TRUE objective to internal units via
    ``internal = sign * model_obj - offset`` (the inverse of the producer's
    ``model = sign * (internal + offset)``, exact since ``sign in {+1,-1}``), and keeps
    the BEST (lowest internal value = tightest sound cutoff) over all candidates found
    before the deadline. A heuristic's own reported objective is never trusted directly.
    The verified point is returned too so the driver can report it if the seeded full
    solve proves optimality without ever improving on (and thus re-recording) the seed.
    A verified feasible objective is only ever an *upper bound*: seeding it can prune and
    cutoff-propagate but can never loosen a bound or invent an incumbent, so an
    unverifiable candidate is simply dropped and the full solve runs unseeded."""
    deadline = _role2_horizon(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))
    if outer_deadline is not None:
        deadline = min(deadline, float(outer_deadline))
    if time.perf_counter() >= deadline:
        return None, None
    best_internal: Optional[float] = None
    best_point = None
    for x_cand in _native_kernel_seed_candidates(model, lb, ub, n_orig, deadline):
        if x_cand.shape[0] < n_orig:
            continue
        point = x_cand[:n_orig].copy()
        ok, model_obj = _native_kernel_verify_point(model, point, source=source)
        if not ok:
            continue
        internal = sign * float(model_obj) - off
        if not math.isfinite(internal):
            continue
        if best_internal is None or internal < best_internal:
            best_internal = internal
            best_point = point
    if best_internal is None:
        return None, None
    return best_internal, best_point
