# Reviewer development record

All failures below affected reviewer-only code or read-only inspection. They were not subject defects, native runs or passing evidence. No shared input changed. Saved attempts and their logs remain in this packet.

- `recover-attempt1.py`: an immutable Git reference is a dictionary. Passing it directly as a Git argument raised TypeError after the TAR objects had been authenticated. The corrected recovery selects its blob field and completes all object verification.
- `check-data-attempt1.py`: blank reference strings need the same missing-data handling as `unknown`. The initial direct float conversion failed. The corrected independent classifier accepts missing metadata as missing, not as a finite value.
- `check-data-attempt2.py`: higher bounds are better but missing remains worse. Negating the lower-is-better comparator mishandled newly present bounds. The corrected comparison negates finite bound values and retains missing semantics.
- `check-data-attempt3.py`: layout-order PDF text interleaves wrapped names with other cells. An identifier substring assertion failed after source-level row comparisons passed. Raw-order extraction preserves complete cell strings.
- `check-data-attempt4.py`: concatenating two separate change-code minus signs before dash normalization changed them into one en dash. Each cell is normalized separately in the completed pass. Every full actual PDF cost/quality row now matches contiguously.
- `check-composition-attempt1.py`: protected inventory includes untracked files. Assuming every protected path had an index entry raised KeyError. The corrected check requires exact bytes and absence from the staged-difference set for every path.
- `check-ot04-attempt1.py`: a sentinel/nonfinite-step record deliberately lacks finite-step sign fields. The corrected check respects that distinction; all exact finite brackets, nonexit and refusal cases still receive their required independent checks.
- `check-custody-extra-attempt1.py`: the old physical inventory includes explicit omitted entries without object fields. The corrected check authenticates retained object entries and separately closes the old omission inventory through pinned copies/inherited objects.
- `check-custody-extra-attempt2.py`: all1844 omission identities are pinned;1842 require new copies and two already have inherited objects. The corrected distinction reproduces1677 distinct new streams/51351774 logical copied bytes.
- `final-supplement-attempt1.py`: the failed native shell log prints `command <parameters> not available`, not the command's entire input string. The corrected assertion checks that actual diagnostic and absence of a solver status. The four valid control parses had already agreed.

Small interactive schema inspections also failed when a search glob was nonexistent or an expected selected record did not exist under the guessed method name (`finite` versus the old `float_opt`). They made no writes and did not provide coverage; corrected explicit schema reads followed. Several long initial combined tool reads were truncated; the relevant missing scientific passages were read subsequently in bounded sections. No complete-read claim relies on truncated output alone.

The final binding pass repeats the frozen working/index/private-original checks after all substantive assessment work. Its original start record is retained separately. No native or scientific retained program was run to repair any reviewer failure.
