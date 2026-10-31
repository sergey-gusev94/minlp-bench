# Preserved research correction

Before report review, the reviewer sent parent an erroneous preliminary message: “row -4*x0+x1>=0” for st_miqp3. Parent caught the direction error from the accepted decoded source. The correct row is -4*x0+x1<=0. No source file, decoder output, solver result or original evidence was changed to make this correction.

Primary-source confirmation: raw st_miqp3.nl lines14–15 are r then 1 0. Baseline nl_parser.rs1055–1060 maps bound type1 to upper cb.ub, and1480–1488 constructs ConstraintSense::Le for finite upper/open lower. The accepted decoded rows[0].bounds has code1/lower null/upper0 and native_row_map sense<=. Exact parser bytes now join source-bindings.json. No parser was executed. The source diagnostic must use the <= row throughout. The initial-findings.md report contains no row direction and needs no edit; the mistaken message is retained here, rather than silently disappearing.
