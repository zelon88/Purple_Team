# WO-0008 One expiry rule & one clock for approvals

**ID:** WO-0008
**Status:** READY
**For:** Canon
**Size:** Small to Medium
**Answers:** NCR-0016 items 1 & 4, NCR-0017, MN-0003
**Opened:** 2026-12-10

## Why

- **Expiry.** ABOUT_DEPENDENCIES.txt step 5c says an approval expires on 1 January of the year after it is given, so the December audit's approvals would expire within weeks. MN-0003 adopts: **an approval given on or after 1 December expires on 1 January of the year after next.** December becomes the renewal window.
- **Clock.** The Engine judges today in PHP's time zone & `hrconvert2-approvals.py` in the host's, so they lapse an approval hours apart (NCR-0017).
- **Scope.** On a Starter assembly, `--check` sees only what that tree's manifest declares, & missed real lapses (NCR-0016 item 4).

## What to build

1. Step 5c, the tool's policy check & test_approvals all apply the December rule.
2. Both readers use one zone, named in ABOUT_DEPENDENCIES.txt, & a test holds them to one answer across a local midnight with the tool in its own zone.
3. `--check` says, in its summary, how many of the records' dependencies its manifest let it judge, so a partial view never reads as a clean one.

## Tests

- An approval given 12/01/2026 expires 01/01/2028 without an OFFPOLICY finding; one given 11/30/2026 expires 01/01/2027.
- Plant the time-zone difference back. The new test must fail.

## Done means

The v5.1.4 renewals pass `--check` with no OFFPOLICY finding, & NCR-0017 closes.

## Notes

2026-12-10, recorded by the Inspector on the Owner's word in the re-inspection of HRProprietary v5.1.4. The Owner kept PyMeshLab's approval of 12/10/2026, which runs to 01/01/2027, as its final approval. Under the December rule as written above, that section is OFFPOLICY, & *Done means* fails on it. The rule as built must let a final approval end on an earlier 1 January.

PyMeshLab's condition says *Approved through 01/01/2027 only. It is not renewed past that date.* It does not open with MN-0003's *Final approval.* So a check keyed on those words would not recognise it. Add a test with that section as it stands.
