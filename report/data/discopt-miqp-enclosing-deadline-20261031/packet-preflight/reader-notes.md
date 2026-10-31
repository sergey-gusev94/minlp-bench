# Reader notes

The first reader counted test function definitions rather than parametrized cases. It completed the byte/source/review checks first, then stopped at that incorrect metadata assertion. Its exact script, stdout/stderr and accumulated check record are preserved. The r2 reader uses the literal AST parameter lists: 25 functions produce27 cases. It passes all checks. No author test-count correction was needed.

One initial aggregate display truncated the long runtime cargo-input map. The data reader subsequently checked the complete map programmatically; the complete review texts and implementation/failure reports were reread in bounded output. A later overbroad static string search across retained review runtime copies produced truncated output; it was not counted as completed source coverage. The two relevant NumPy-C-API skip sites were then read directly from the retained test source. No production module or test was executed.
