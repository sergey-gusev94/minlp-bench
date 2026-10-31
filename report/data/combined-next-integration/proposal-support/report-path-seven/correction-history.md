# Proposal assembly findings and corrections

These are assembly checks, not new scientific or DATA findings. Original packet failures and corrections remain unchanged in the exhaustive evidence inventory.

- The supplied working directory is the harness repository. Read-only inspection found the required report HEAD in `/home/sgusev/worktrees/minlp-campaign-report`; only a plain external file mirror was created.
- IM10 `report.tex` is a standalone article wrapper. Its full unchanged `theory.tex` is included as the report proof leaf; the wrapper and all dependencies are preserved in the inventory.
- The first PDF build showed three overfull paragraphs: a long kill-record name and two slash-separated phrases in DC08. Breakable paths and a local `sloppy` group resolve these without changing sealed proof bytes. Final build has no overfull/undefined/duplicate warnings.
- Readback found two line-wrapped Discopt totals and a separately generated final impact table still at the earlier checkpoint. Both current tables and current counts now agree; book R1 is unchanged. The original report README is explicitly checkpoint-dated beneath current totals.
- The first standalone table-regeneration invocation lacked the read-only historical Git object-store environment and failed before writing. It was repeated with the documented `GIT_DIR`; no repository change occurred.
- The first copy audit caught an exact-hash reference to the tools README, whose current text this proposal updates. The original bytes now have a stable exact publication copy. `inventory-reference-corrections.json` records that correction. The final reversible copy audit passes.
- All subsequent application and actual-report review gates remain ROOT-owned. No original author seal/readiness flag was changed.
