# Global optimality certificates for discretized control problems

The anonymous standalone manuscript develops global verification for Euler transcriptions: exact smooth transfer, regular-switch tangency and continuous layer construction, positive/zero/negative switching-window results, lifted control-parameter certificates, and singular-arc discretization tests. All scientific statements and proofs are contained in the manuscript and its appendices.

- [Read the paper](main.pdf).
- [Download standalone submission sources](submission-source.zip).
- [Read the saved numerical companion](companion/README.md).
- [Read the source coverage and corrections](evidence/COVERAGE.md).
- [Read the primary-source literature audit](evidence/literature-review.md).
- [Read the targeted verification report](verification/REPORT.md).

The paper is a theory companion to the MINLPLib certificate manuscript. It develops general transfer and switching results rather than repeating that benchmark campaign. The author and date fields are empty. No journal acceptance, external peer review, or verification of an entire numerical solver run is claimed.

## Build and check

With pdfLaTeX, BibTeX, and latexmk:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
python verification/check_manuscript.py
```

The symbolic check of the exact illustrative identities additionally requires SymPy:

```sh
python verification/check_identities.py
```

These checks concern this manuscript only. The source check validates references, saved-data integrity, and the numerical table against its original record; it does not replace proof review. The symbolic check runs no optimization or experiment. The paper's saved numerical illustration was not rerun during preparation, and it is identified as numerical rather than a rigorous stage certificate.

To regenerate the standalone source archive after rebuilding and checking:

```sh
python verification/package_sources.py
```

The archive includes the manuscript, bibliography, proofs, saved companion, and verification scripts. It excludes historical research notes, internal author/reviewer evidence, and third-party literature originals. It builds without the repository or the local literature knowledge base. The bibliography and original source-access limitations are recorded in the literature audit; the paper does not use unread source text to support detailed theorem comparisons.

The artifact sizes and SHA-256 digests are in [artifacts.json](artifacts.json). A clean external build was checked during packaging. The complete claim-to-source map and independent mathematical review records remain in `evidence/`.
