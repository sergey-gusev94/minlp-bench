# Run data

Each run the report uses has a directory `<name>/<run-id>/`, where `<name>`
is the feature name (the `<name>` of `feat/<name>`) or `<solver>-baseline`
for baseline runs, and `<run-id>` is the GitHub Actions run ID.

Copy the files right after the run, because GitHub deletes artifacts after
their retention period:

```sh
gh run download <run-id> -R sergey-gusev94/minlp-bench -n bench-<run-id> -D /tmp/bench-<run-id>
mkdir -p report/data/<name>/<run-id>
cp /tmp/bench-<run-id>/{summary.json,instances.csv,report.md,run.json} \
  report/data/<name>/<run-id>/
```

`results.jsonl` is not copied; it stays in the artifact and on the server.

The artifact holds no solver output, so it does not show where a feature
activated. If a chapter needs that evidence, the user extracts it from the
solver output on the server, under
`~/minlp-bench-data/runs/<run-id>-<solver>-<set>/work/`, and stores it here
as `activated.txt`, one instance per line; the chapter states how the list
was obtained.
