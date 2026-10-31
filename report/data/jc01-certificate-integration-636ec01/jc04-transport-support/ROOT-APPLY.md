# ROOT application

This proposal adds only `report/data/jc04-official-DATA-41048856763/`. It changes no normalization, registry, report, solver, source history, benchmark or vote. Apply it separately from the other report proposals.

1. Verify this private packet using `python -B verify.py --repo /home/sgusev/worktrees/minlp-campaign-report` from this directory. This command only reads the proposal and immutable Git objects.
2. Check that every destination in `application-manifest.json` is absent. Every entry is ADD with a null preimage. If ROOT already applied this exact proposal, compare every destination byte hash instead; do not overwrite differing files.
3. Copy each manifest `source` under this private directory to its manifest `path` under the report repository, preserving bytes. Do not copy the private parent directory or original reviewer trees.
4. Run the published `verify-transport.py --repo <report-repository>` against the copied directory. Preserve access to immutable commit `636ec0144a52910bc9a98f7e78457dd47e7ba715` and its blobs; no private original paths are needed for verification.
5. For normalization, consume the proposed `report/data/jc04-official-DATA-41048856763/role-controls.json`. It provides exact uncompressed review, structured vote, receipt and complete output-manifest paths for a/b, plus the ROOT judgment and release/task controls. Do not substitute paths inside compressed records or copied historical publication snapshots.
6. ROOT separately performs any authorized normalization, actual-report integration checks, review and publication. This collector has not performed those steps or changed their authority.

Rollback of this storage-only addition removes only the listed newly added paths, after checking that they still match this manifest. No pre-existing file requires restoration. Keep referenced Git objects; deleting this proposed directory does not alter them.

The proposal seal excludes `manifest.json`, `ready.json` and `verification.json` from its own file map to avoid self-reference. `ready.json` binds `manifest.json` and the final verification result. `manifest.json` binds the application manifest, proposal scripts, logs and all proposed physical files. The application manifest binds every proposed path, including `transport.json`; that map binds all other proposed physical files and all recoverable originals. No source review receipt or manifest was altered to accommodate transport.
