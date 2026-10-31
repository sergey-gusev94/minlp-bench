Insert the following three lines into ROOT's current `report/main.tex`, after the OT05 theory chapter if it is being integrated in the same batch, before `\appendix`:

```tex
\include{chapters/im08-bt02-bt10-im08}
\include{chapters/im08-bt02-bt10-bt02}
\include{chapters/im08-bt02-bt10-bt10}
```

These are insertion instructions only. No full `main.tex` replacement is supplied. The captured preimage is context, not an equality condition on the evolving report worktree. Preserve current JC04 results, clock updates and FVextra work.

No new main-preamble package is needed. The included bodies require existing amsmath/amssymb; wrappers require existing seqsplit, and paths use the existing xurl/hyperref setup. No theorem environments are added. The only wrapper macro is locally scoped and adds text line-break opportunities inside `\texttt`; it changes no mathematical statement or authored bytes. Geometry remains 11pt A4, 2.5cm margins. The source BT02 leaf's own 3em emergency stretch remains confined to its existing group. No broad geometry, global sloppy setting or font reduction hides overflow.

The three author labels were checked against the current chapter/topic/feature tree and have no collisions. The three wrapper labels use the `chap:im08-bt02-bt10-` prefix. ROOT must recheck include/label uniqueness in the actual final report and rebuild it.
