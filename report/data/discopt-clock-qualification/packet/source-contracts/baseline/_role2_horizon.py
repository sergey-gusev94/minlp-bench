def _role2_horizon(seconds):
    """:func:`_role2_budget` for a callee whose budget parameter is a plain
    ``float`` rather than ``Optional[float]`` — ``math.inf`` is the no-clock value
    there, since every such callee compares elapsed time *against* it.

    Under ``deterministic`` this is the role-1 remainder rather than ``math.inf``
    (#1371); ``math.inf`` survives only when no role-1 deadline is set at all.
    """
    if not _tuning().deterministic:
        return seconds
    remaining = _role1_remaining()
    return math.inf if remaining is None else remaining
