# Reviewer A commands and outcomes

Read-only `cat`, `sed`, `nl`, `rg`, `wc`, `sha256sum`, and frozen `git show`/`git grep` calls inspected the scopes listed in `review.md`. No saved program was executed or imported. `check_review.py` uses subprocess only for immutable `git show` byte comparison.

From `reviews/round1/A`:

- `python check_review.py > check-run.txt 2>&1`: exit 0. First independent whole-source/math audit; earlier metadata was current at launch.
- `python check_review.py > check-run-final.txt 2>&1`: exit 0. Binds final 72-file content manifest after the frozen expression-owner metadata addition.
- `python check_review.py > check-run-sealed.txt 2>&1`: exit 0. Same sealed content binding plus additional terminal/value-bracket/overflow fixtures. Final receipt is `receipt.json`.
- `sha256sum check_review.py receipt.json`: exit 0; final digests are recorded in `review.md`.

A `cat check-run-final.txt` display command run from the packet root failed with file not found; it did not run a check or change a file. Reading `reviews/round1/A/check-run-final.txt` from that root then succeeded.

Only this review directory was written. No own mathematical/source assertion failed. Authored checks retain the prior passing stdout files; the final program adds checks to that sequence.
