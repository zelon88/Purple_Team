# ASP-0006 A standard test kit for every reader of untrusted files

**ID:** ASP-0006
**Status:** SHAPED
**Product:** HRProprietary
**Answers:** HRCloud3 v1.1.2 suggested SOP checks

Every new code path that opens a file it did not create gets the same tests: a FIFO, a symlink, a hard link, a file swapped between check & open, & a file too large to read whole. HRCloud3 v1.1.2's log reader needed a new check to prove a FIFO is never even opened. Canon could hold these as one reusable QC test so no application has to reinvent them.

2026-12-09, MN-0002. Distinct from the Gate Core; see MN-0002. Its tests join the tool register.
