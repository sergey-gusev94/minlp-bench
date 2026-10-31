# Preserved official JC04 DATA evidence

This directory preserves both completed official DATA review packets and the original ROOT judgment for SCIP JC04 run `41048856763`. It translates storage only. It does not change votes, normalize authority, admit a registry row, or establish solver speed or correctness.

The original ROOT judgment accepts the recorded DATA and recommends OFF without an override. Its recorded admission gate remains pending. The preserved controls retain their exact original bytes, including their historical absolute paths and statements. Those paths are provenance; the transport map and immutable Git references provide the recoverable file authority here.

## Complete original file coverage

| Group | Original sealed outputs | Self-excluded controls | All original files | Exact copies | Lossless gzip | Immutable Git references |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Reviewer A | 22,336 | 2 | 22,338 | 65 | 10 | 22,263 |
| Reviewer B | 2,509 | 2 | 2,511 | 86 | 17 | 2,408 |
| ROOT judgment and script | 2 | 0 | 2 | 2 | 0 | 0 |
| Original release and task | 2 | 0 | 2 | 2 | 0 | 0 |
| Total | 24,849 | 4 | 24,853 | 155 | 27 | 24,671 |

The first two columns describe the reviewer manifests only for A and B; the two ROOT and release pairs are additional controls. Each original path has exactly one entry in `transport.json`. There are no omitted original files. `role-controls.json` supplies direct published paths, SHA-256 hashes and byte counts for both reviews, structured votes, receipts, complete original output manifests, and the ROOT/release controls.

The review reports, structured votes, receipts, and complete original output manifests are uncompressed byte-exact files under `a/` and `b/`. The ROOT judgment and original verification script are under `ROOT/`; the original task and release are under `release/`. New reviewer evidence, including failed checks, mutations and images, remains under each role's `outputs/` or `outputs-gzip/` tree. No reviewer analysis or original verification program was rerun by this collector.

## Recoverable storage

For an `immutable-published-Git-reference`, read the recorded blob from repository `sergey-gusev94/minlp-bench` at commit `636ec0144a52910bc9a98f7e78457dd47e7ba715`. The map records the exact path, blob object ID, mode, byte count and SHA-256. A's `published/` and B's `published636/` prefixes are stripped only after checking that the actual Git blob bytes equal the sealed original bytes. Existing Git objects carry the copied historical publication; the proposal does not duplicate that entire snapshot. No solver-source Git mapping is inferred.

For `copy`, the published file is the original content. For `gzip`, decompress the published file to recover the original content. Gzip uses a zero timestamp and is lossless. The map gives both stored and decoded SHA-256 hashes and byte counts. No original file here was a symlink. Original file hashes describe file content; preservation does not assert inode, owner, timestamp, executable-bit or link-topology equivalence. Git modes are checked for every immutable reference.

## Read-only verification

From any directory, run:

```sh
python -B /path/to/this-directory/verify-transport.py --repo /path/to/minlp-bench-git-checkout
```

The local Git object database must contain the immutable commit and its blobs. The verifier hashes every proposed physical file, decodes every copied/compressed original, reads all referenced Git blobs in batches, checks all original manifest members and exclusions, and binds the exact copied review controls to the original ROOT judgment. It does not need the original private review directories or current working-tree report bytes, and performs no network access or writes.

`transport.json` excludes itself from `package_files` to avoid a self-hash. The private application manifest and preservation seal bind its bytes. `package_files` binds every other physical file in this directory, including the verifier. The controls and transport are data inputs, not executable admission instructions. The saved original verification script is preserved as evidence and is not invoked.

This storage check adds no runtime or model attestation, no new independent DATA vote, and no claim about solver correctness outside the recorded finite evidence. ROOT retains report integration, normalization, admission and publication decisions.
