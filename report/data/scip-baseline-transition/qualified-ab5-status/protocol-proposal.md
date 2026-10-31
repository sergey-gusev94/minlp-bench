Insert the following paragraph after “automatically rescore old outcomes. Retain all adverse evidence.” and before the artifact-upload paragraph:

Keep at least one qualified next job queued whenever one is eligible. Use qualified work from the unaffected solver during another solver's source hold. An unchanged-source supplementary control may be the only next queued job while its last intended predecessor runs, after earlier predecessors have executed. On the single benchmark runner, its actual start must follow that predecessor. Once the control is confirmed running, qualified following work may queue behind it. Do not rely on FIFO among multiple unstarted jobs to establish the control boundary. Preserve and review data in parallel; final performance judgment and report/PDF work do not gate submission. Required data reviews still precede accepted or published decisions. Known correctness, source, profile or provenance issues hold affected work. New-source comparison, tag move, fresh self-comparison and freeze gates remain mandatory.

Replace only the SCIP Current status table status cell with:

historical; AB5 core qualified, replacement validation pending

Replace the Current status paragraphs with:

Source `820448400fca8c211672399974035ce8f2b3eeac` failed required comparison `40742083242`: both final audits found 26 newly wrong results and two new LP errors. Data identity passed separately. This source remains rejected for promotion; its earlier qualifications and failed measurements are retained as history.

Replacement source `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` is core-qualified and published on the dedicated fix and holding branches under the accepted source packet. Its qualification retains four inherited diagnostics—three LP errors and one timeout—with the recorded numerical limitation; it does not claim 62 passing native cases or global bug freedom. Replacement comparison `40771432260` is running; no result is asserted. The annotated baseline tag remains at `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. A tag move, new self-comparison and freeze remain separate pending steps.

All 20 SCIP feature branches require their own replacement-source qualification and runtime checks, separately from core baseline validation. The approved workload retains 15 historical full comparisons to repeat and five first decisions, with no whole-experiment exemption. Earlier judgments, measurements and ledger rows remain unchanged. Original 48-worker self-comparisons retain their historical source/profile roles and do not substitute for the replacement source's required self-comparison. Unaffected Discopt work may continue under its unchanged source and standing authorization. No PR merge is authorized.
