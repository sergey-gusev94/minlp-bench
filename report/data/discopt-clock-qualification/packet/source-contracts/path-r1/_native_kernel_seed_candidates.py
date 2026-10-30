def _native_kernel_seed_candidates(model, lb, ub, n_orig, deadline):
    """Yield candidate feasible points (flat) for the native-kernel seed, from the SAME
    NLP heuristics the trusted spatial path uses to find its first incumbent — general
    across the covered subset (MINLP *and* pure-continuous). Each yielded point is only
    a CANDIDATE; the caller re-verifies it rigorously before it may seed anything.

    Strategy: solve the continuous NLP relaxation once (from the presolved-box
    midpoint) for a warm continuous base, then FIX the presolve-pinned integers to
    their box value and ENUMERATE the FREE integers (span > 0.5 in the presolved box)
    over the two values BRACKETING each one's relaxation value
    (:func:`_native_seed_bracket`), running a sub-NLP per combo. This lands genuine
    integer-feasible points a single nearest-rounding sub-NLP misses on tightly-coupled
    integers (tanksize: rounding the relaxation is integer-infeasible, but 5 free
    binaries enumerate to 32 sub-NLPs, several feasible). A continuous multistart is
    added for the pure-continuous case.

    The bracket is what makes the enumeration general (#902). It previously crossed the
    literal ``(0.0, 1.0)`` over every free integer — correct for the binaries the #764
    seed was graduated on, but on an all-general-integer model it pinned each variable
    to 0 or 1 regardless of its box, so on nvs17/19/24 (``[0, 200]`` integers) every
    candidate was a ``{0,1}`` corner point and the best verified seed came out ~71% off
    the reference optimum. On a binary box the bracket still yields exactly ``{0, 1}``,
    so this generalizes the enumeration without perturbing that class."""
    if time.perf_counter() >= deadline:
        return

    import itertools

    from discopt.modeling.core import VarType

    lb = np.asarray(lb, dtype=np.float64)
    ub = np.asarray(ub, dtype=np.float64)
    lb_c, ub_c = _clip_start_box(lb, ub)
    midpoint = 0.5 * (lb_c + ub_c)

    # Flat integer positions (scalar-variable covered subset: flat index == var index).
    int_pos = [
        i for i, v in enumerate(model._variables) if v.var_type in (VarType.INTEGER, VarType.BINARY)
    ]
    free_int = [i for i in int_pos if i < n_orig and (ub[i] - lb[i]) > 0.5]

    ev = None
    backend = None
    xr = None
    _seed_yielded = 0
    try:
        from discopt.solvers.nlp_backend import get_nlp_solver

        # Via the dispatcher (#75): a direct NLPEvaluator(...) both bypasses the
        # selected backend and imports jax unconditionally.
        ev = _make_evaluator(model)
        backend = get_nlp_solver("auto")
        r = backend(
            ev,
            midpoint,
            options={
                "print_level": 0,
                "max_iter": 500,
                "max_wall_time": max(1e-3, min(4.0, deadline - time.perf_counter())),
            },
        )
        if getattr(r, "x", None) is not None:
            xr = np.asarray(r.x, dtype=np.float64)
    except Exception as exc:  # pragma: no cover - defensive
        logger.debug("native seed relaxation solve failed: %s", exc)

    base = xr.copy() if xr is not None else midpoint.copy()
    # Pin presolve-fixed integers to their box value in the continuous base.
    for i in int_pos:
        if i < base.shape[0] and i not in free_int:
            base[i] = float(np.round(0.5 * (lb[i] + ub[i])))

    try:
        from discopt._relax.primal_heuristics import subnlp

        if len(free_int) <= _NATIVE_SEED_MAX_FREE_INTEGERS:
            # Per-free-integer candidate values: the two integers bracketing this
            # variable's continuous-relaxation value, nearest first (#902). On a binary
            # box this is exactly ``(0.0, 1.0)`` — the graduated behaviour — and on a
            # general-integer box it tracks the relaxation instead of pinning to 0/1.
            cand_vals = [
                _native_seed_bracket(float(base[i]), float(lb[i]), float(ub[i]))
                for i in free_int
                if i < base.shape[0]
            ]
            enum_idx = [i for i in free_int if i < base.shape[0]]
            for combo in itertools.product(*cand_vals) if cand_vals else [()]:
                if time.perf_counter() >= deadline:
                    break
                x0 = base.copy()
                for idx, val in zip(enum_idx, combo):
                    x0[idx] = val
                try:
                    cand = subnlp(
                        model,
                        x0,
                        evaluator=ev,
                        backend=backend,
                        time_budget=_role2_budget(
                            max(1e-3, min(3.0, deadline - time.perf_counter()))
                        ),
                    )
                except Exception as exc:  # pragma: no cover - defensive
                    logger.debug("native seed subnlp raised: %s", exc)
                    cand = None
                if cand is not None and cand[0] is not None:
                    _seed_yielded += 1
                    yield np.asarray(cand[0], dtype=np.float64)
        elif time.perf_counter() < deadline:
            # Too many free integers to enumerate. The legacy fallback is a single
            # nearest-rounding sub-NLP — and on a disjunctive (GDP) model that is
            # precisely the wrong move (#823). Indicators partitioned by
            # ``sum_k y_k == 1`` do not survive independent rounding: (0.4, 0.35,
            # 0.25) rounds to all zeros and (0.6, 0.55) to two ones, both of which
            # contradict a constraint the model states outright, so the sub-NLP is
            # infeasible and the kernel gets NO seed at all. This is the path the
            # class actually takes — the GDPlib big-M models carry 20/61/138 free
            # binaries against a cap of 10 — so disjunct selection is tried first.
            #
            # Sound by construction: these are only CANDIDATES, and every one is
            # rigorously re-verified against the original model by
            # ``_native_kernel_verify_point`` before it may seed anything.
            if _gdp_config_primal_enabled():
                # Both markers are INFO on purpose: without an *entering* marker a
                # differential arm showing no change cannot distinguish "searched and
                # found nothing" from "the gate never opened" (CLAUDE.md §6). The
                # count is emitted from ``finally`` so it is reported even when the
                # consumer abandons this generator after the first candidate.
                logger.info("GDP config subNLP (native): entering disjunct selection")
                _cf_n = 0
                try:
                    from discopt._relax.primal_heuristics import one_hot_config_subnlp

                    for _cf_x, _ in one_hot_config_subnlp(
                        model,
                        xr if xr is not None else base,
                        backend=backend,
                        evaluator=ev,
                        deadline=_gdp_config_deadline(deadline, time.perf_counter()),
                    ):
                        _cf_n += 1
                        yield np.asarray(_cf_x, dtype=np.float64)
                except Exception as exc:  # pragma: no cover - defensive
                    logger.debug("native seed one-hot config raised: %s", exc)
                finally:
                    logger.info("GDP config subNLP: %d feasible point(s)", _cf_n)
            if xr is not None and time.perf_counter() < deadline:
                try:
                    cand = subnlp(
                        model,
                        xr,
                        evaluator=ev,
                        backend=backend,
                        time_budget=_role2_budget(
                            max(1e-3, min(4.0, deadline - time.perf_counter()))
                        ),
                    )
                except Exception as exc:  # pragma: no cover - defensive
                    logger.debug("native seed subnlp raised: %s", exc)
                    cand = None
                if cand is not None and cand[0] is not None:
                    yield np.asarray(cand[0], dtype=np.float64)
    except Exception as exc:  # pragma: no cover - defensive
        logger.debug("native seed subnlp import/setup failed: %s", exc)

    # #1871: the enumeration repairs only the continuous variables around each
    # bracketed integer assignment, and on ``nous1`` all four sub-NLPs end
    # infeasible. The Python tree's first incumbent there comes from its root
    # integer local search, which the seed never ran. Run it when the enumeration
    # found nothing; its points go through the same verification as every other.
    if (
        int_pos
        and _seed_yielded == 0
        and backend is not None
        and _kernel_seed_ils_enabled()
        and time.perf_counter() < deadline
    ):
        from discopt._relax.primal_heuristics import integer_local_search

        KERNEL_SEED_ILS_STATS["fired"] += 1
        ils = integer_local_search(
            model,
            xr if xr is not None else base,
            backend=backend,
            evaluator=ev,
            deadline=deadline,
            box=(lb, ub),
        )
        if ils is not None and ils[0] is not None:
            KERNEL_SEED_ILS_STATS["found"] += 1
            yield np.asarray(ils[0], dtype=np.float64)

    if not int_pos and time.perf_counter() < deadline:
        try:
            from discopt._relax.primal_heuristics import continuous_multistart

            cand = continuous_multistart(
                model,
                n_starts=int(min(64, max(16, 2 * int(n_orig)))),
                evaluator=ev,
                deadline=deadline,
            )
            if cand is not None and cand[0] is not None:
                yield np.asarray(cand[0], dtype=np.float64)
        except Exception as exc:  # pragma: no cover - defensive
            logger.debug("native seed multistart raised: %s", exc)
