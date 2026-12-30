# ASP-0011 The short-straw board

**ID:** ASP-0011
**Status:** SHAPED
**Product:** Purple_Team
**Answers:** SOP-004

A tool that answers "which product needs attention next?" the way the Owner does by eye, & writes the answer to `REGISTERS/BOARD.md`.

For each product: the canon Engine version it carries & whether it is `ur`, the size of its unreconciled diff against canon, its newest tag & how far Bleeding Edge is past it, open NCRs by severity, READY work orders, & days since its last commit. It sorts them by SOP-004's rules & names the short straw.

Read-only, from clones, like `drift_check.py`. Run at the start of a session, it gives an orchestrator, human or not, the same picture in a minute.

2026-12-09, MN-0002. Approved. The Owner will direct it closely.

2026-12-30, recorded by the Quality Manager. **The Clerk keeps it, in Town_Hall,** with the Owner's regular planning, & not as a board of its own here, by the Owner's word: "I think if we consolidate our regular activity in town hall, this builds and maintains itself." It starts after HRConvert2 v4.5.1's release cycle, [MN-0029](../MEETINGS/MN-0029.md).
