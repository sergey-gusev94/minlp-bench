# Original preparation execution

The original program was passed inline to `tools.exec_command` as a Bash heredoc, `python - <<'PY'`, followed by the exact text now retained as `check-stdin.py`, followed by the closing delimiter `PY`. The inline text was recoverable in full from this agent's tool-call record and was copied without code changes. No physical script file existed at that first execution; this file retains those original executed stdin bytes after the fact.

The original tool result had chunk identifier `1ce29c`, exit code `0`, wall time `3.5684235380000002` seconds, and output token count `49`. Its complete reported output is retained in `original-stdout.txt`. The result reported no stderr separately and displayed no error. No rerun was performed to generate that receipt. The wall time is an execution receipt, not a solver or performance comparison.

These are local review preparation artifacts for `reviews/prep-math.md`. They are supplementary finite exact-math evidence and do not replace its proof or constitute final packet approval.
