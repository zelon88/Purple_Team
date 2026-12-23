# WO-0013 HRProtect never builds a scanner's sandbox as root

**ID:** WO-0013
**Status:** IN PROGRESS
**For:** HRProtect
**Size:** Large: a design for the Owner to freeze, then the scan's staging, its sandbox & how a scan is stopped
**Answers:** NCR-0035, correction 2
**Opened:** 2026-12-21

## Why

HRProtect runs every scan as root, by design, so it can read every account's files. So root builds each scanner's sandbox, & the kernel judges what the scanner does as root's. v1.0.0 mends the worst of that: the host's kernel settings are read only in a sandbox root builds. The scanner is still root's in the lesser ways [NCR-0035](../RECORDS/NCR/NCR-0035.md) names.

The Owner decided on 12/19 that the whole fix is HRProtect's next version: never build a scanner's sandbox as root. This order holds that decision, so it does not rest on a closed record & a chat's notes.

## What to build

1. **No scanner's sandbox is built by root.** An account that is not root builds it, whichever scanner runs & however the scan was started. The design is HRProtect's to propose, from its private notes for v1.0.0, & the Owner's to freeze under [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) before the full suite runs.
2. **A scan still reads every account's files,** still stops when it is told to, & leaves nothing behind.
3. **`ABOUT_SCANNING.txt`** says which account builds the sandbox & which reads the files.
4. **What canon would need.** If a change belongs in the Engine, the reconciliation record says so, & the Quality Manager writes canon's order.
5. **What v1.0.0's inspection left,** in [REL-HRProtect-v1.0.0](../RECORDS/RELEASES/REL-HRProtect-v1.0.0.md): findings 1 & 7, three lines of `README.md`; findings 2 & 3, the tests' needs, with [NCR-0034](../RECORDS/NCR/NCR-0034.md); & finding 6, the number of sessions in the Evidence.

## Tests, including the ones that must fail

- A scan with each scanner shows that the process that builds its sandbox is not root's, & that what the scanner writes is not root's either. With the change taken out, each check fails.
- Part 25 of `hrprotect-e2e.sh`, which holds the kernel settings, passes as before, & F100-17 still fails it for as long as the flag stays.
- A scan by hand, on a schedule & as a systemd unit each finds the test file in a folder only its owner may read.
- A scan stopped partway leaves no process, mount or copy behind.

## Done means

An HRProtect release carries it, & its inspection under WI-003 saw the tests pass & fail as above. The approvals of ClamAV & ScanCore for HRProtect are then judged again under [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), which ends an approval for a use when another account runs it.

2026-12-23, recorded by the Quality Manager. HRProtect's chat has it.
