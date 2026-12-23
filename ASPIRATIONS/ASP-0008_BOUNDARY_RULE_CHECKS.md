# ASP-0008 Checks for the boundary rules

**ID:** ASP-0008
**Status:** SHAPED
**Product:** HRProprietary
**Answers:** AUD-0003

Four rules guard the security boundary & none has a check: convention 22 (no unsandboxed dependency command), convention 21 (`sanitize()` & `sanitizePath()` on input), convention 18 (no cookies, databases, third party connections or analytics), & "every shell argument through `escapeshellarg()`". Each is one more check in `hrconvert2-check.py`, & ideally in the Bash second opinion, in Canon, negative-tested by planting a violation. Convention 22 first.

2026-12-09, MN-0002. Approved for build once the tool register exists.

2026-12-23, recorded by the Quality Manager. **One of the four is built:** convention 22, in HRProprietary v5.1.7, by [WO-0001](../WORK_ORDERS/WO-0001_CONVENTION_22_CHECK.md). Conventions 18 & 21 & `escapeshellarg()` have none.
