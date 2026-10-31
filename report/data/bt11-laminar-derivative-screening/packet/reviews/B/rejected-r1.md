# Preserved review B finding on the first core

Core SHA256: 6e3e00ca3a3af9b35bdaf86dba2e4e2c2142deaa46873646c7a5d38a2f069331.

Disposition: required correction; no PASS vote for this core. During my independent T1/T7 review I found that T1's O((M+1)(H+n^2)) TOTAL allocated-record bound counts matrix storage but omits cubic elimination arithmetic temporaries under the packet's own TOTAL definition. Ordinary exact dense Gaussian elimination, including the checker’s list-comprehension/Fraction temporaries, requires the conservative O((M+1)(H+n^3)) total charge used for work. I sent this finding to the author before reading the author's consolidated correction record. The error concerns anchor cost accounting; it does not refute the finite enclosure mathematics.

The author adopted the cubic TOTAL charge and retained the old core/render. I independently checked the corrected text and PDF page 2, and the final review binds the corrected final core. This preserved finding is not a separate review vote.
