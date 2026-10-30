---
slug: "pia2026-treewidth-and-the-complexity-of"
title: "Treewidth and the complexity of box-constrained quadratic programs"
authors: "Del Pia, Alberto and Khajavirad, Aida"
year: "2026"
venue: "arXiv"
type: "preprint"
access: "open"
fulltext: "pymupdf4llm"
status: "read"
added: "2026-10-02"
candidate_id: "20261002-graph-priors-R1-N003"
relevance: "This box-QP result directly compares treewidth-based tractability claims, with exact forest dynamic programming and strong NP-hardness at treewidth two."
arxiv: "2609.35595"
url: "https://arxiv.org/abs/2609.35595v1"
source_url: "https://arxiv.org/pdf/2609.35595v1"
retrieved: "2026-10-02T05:32:36.308228Z"
source_sha256: "bcf59499917e40562ebecd00c7cee4ee966abe058054ce5f0662822079d99169"
---

## Summary

The authors study rational box-constrained quadratic programs `min xᵀQx + cᵀx` over `[0,1]^n`, with sparsity represented by the interaction graph of `Q`. They give an exact strongly polynomial dynamic program for forests, prove strong NP-hardness at treewidth two, and identify broader tractable classes that separate variables with nonpositive diagonal coefficients from the remaining continuous variables.

## Findings and locators

- When the interaction graph is a forest, a leaf-to-root dynamic program represents each subtree value function as a concave piecewise-quadratic function with linearly many arcs. The resulting exact algorithm uses `O(n²)` arithmetic operations and comparisons and is strongly polynomial in the Turing model. [[pia2026-treewidth-and-the-complexity-of]] p.3-4
- The tractability result is sharp in treewidth: the box-constrained QP is strongly NP-hard at treewidth two, even with integral coefficients bounded by `‖Q‖max ≤ 5` and `‖c‖∞ ≤ 4`. [[pia2026-treewidth-and-the-complexity-of]] p.3, p.20
- For broader graph classes, the paper uses the fact that a variable with nonpositive square coefficient can be fixed to a binary value in some optimum, then controls the resulting discrete and continuous parts and their interaction. [[pia2026-treewidth-and-the-complexity-of]] p.1-3
- The quadratic structure matters: minimizing a quartic over the unit box is strongly NP-hard even when its interaction graph is a path. [[pia2026-treewidth-and-the-complexity-of]] p.18

## Relevance and limits

This is a direct treewidth comparator for nonconvex box QP and establishes that treewidth one and two have different complexity. Its forest algorithm is specific to quadratic objectives and does not imply tractability for general polynomial or mixed-integer nonlinear programs.
