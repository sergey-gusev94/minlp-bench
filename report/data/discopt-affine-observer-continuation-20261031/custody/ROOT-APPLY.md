Install only this frozen transport; do not run the original archived programs.

The target is `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-affine-observer-continuation-20261031/custody/`. It must be absent before application. No existing shared file needs an edit. Preserve the original 476 report files exact and UNSTAGED. ROOT may independently verify SEAL.json, OUTPUT-MANIFEST.json and every member hash using fresh stdlib byte reads, then copy these literal files to the target (ordinary copy2 is sufficient because portable original metadata is stored inside the archive and inventory):

- `OUTPUT-MANIFEST.json`
- `README.md`
- `ROOT-APPLY.md`
- `SEAL.json`
- `archive.json`
- `check-and-seal.py`
- `evidence.tar.gz.part001`
- `evidence.tar.gz.part002`
- `evidence.tar.gz.part003`
- `evidence.tar.gz.part004`
- `evidence.tar.gz.part005`
- `evidence.tar.gz.part006`
- `evidence.tar.gz.part007`
- `evidence.tar.gz.part008`
- `failures.md`
- `original-inventory.json`
- `package.py`
- `package.stderr`
- `package.stdout`
- `protected-after.json`
- `protected-before.json`
- `ready.json`
- `roundtrip.json`

`OUTPUT-MANIFEST.json` lists every ordinary output file with byte hash and metadata; it excludes itself and `SEAL.json` to avoid cycles. The full application file set is that table plus those two controls. Reject any unexpected extra file, missing member or hash mismatch. ROOT remains responsible for actual report integration, literal staging, publication and release decisions.

Recovery contract: concatenate the eight parts in the order stated by archive.json, verify each part and the complete gzip-stream hash, and read the PAX tar as data. The archive contains exactly the two labelled source roots and their physical entries. For recovery, retain recorded original hardlinks, create directories/regular files without executing them, and apply portable metadata from original-inventory.json; restore directory times after all child creation. Compare exact sets, every file hash and mode/uid/gid/ns-mtime/xattrs plus each declared original alias. package.py performed this full fresh recovery and removed the temporary verification tree. No external source path is needed to recover the frozen originals.

The original full-size source tar files and compiled libraries remain unchanged as opaque members. Normal gzip compression is used without a second content-dedup layer; eight parts are individually no larger than32MiB. Inventory atime/ctime/inode/device/nlink are observations, not promised new-filesystem identities. The prior source/report review scopes, holds and deferred code-readiness flags remain unchanged.
