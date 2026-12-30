# ASP-0014 A tool that gates a release has a twin

**ID:** ASP-0014
**Status:** IDEA
**Product:** Every product, & Purple_Team
**Answers:** [MN-0002](../MEETINGS/MN-0002.md) item 4

## As conceived

A tool that gates a release or guards a boundary has a second, independent implementation that shares none of its code, such as `engine-check.py` & `engine-check.sh`, or a written reason for having none. Two that agree are unlikely to be wrong in the same way.

It stood in SOP-007 as *Proposed, awaiting the Owner* from 2026-12-09 to 2026-12-23. A procedure in force holds what we do, so it waits here.

**What is known since:** the two code checkers do not check the same things. With one separator taken out of a function, `engine-check.py` failed & `engine-check.sh` passed, on 2026-12-23. So a twin is worth what it was built to see, & each pair needs its own list of what both catch.

2026-12-30, recorded by the Quality Manager. **Approved by the Owner,** for after HRConvert2 v4.5.1's release cycle, [MN-0029](../MEETINGS/MN-0029.md).
