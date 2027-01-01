# WO-0008 One expiry rule & one clock for approvals

**ID:** WO-0008
**Status:** DONE
**For:** Canon
**Size:** Small to Medium
**Answers:** NCR-0016 items 1 & 4, NCR-0017, MN-0003
**Opened:** 2026-12-10

## Why

- **Expiry.** ABOUT_DEPENDENCIES.txt step 5c says an approval expires on 1 January of the year after it is given, so the December audit's approvals would expire within weeks. MN-0003 adopted: **an approval given on or after 1 December expires on 1 January of the year after next.** [MN-0006](../MEETINGS/MN-0006.md) moves the start to 1 November, so November & December are the renewal window.
- **Clock.** The Engine judges today in PHP's time zone & `hrconvert2-approvals.py` in the host's, so they lapse an approval hours apart (NCR-0017).
- **Scope.** On a Starter assembly, `--check` sees only what that tree's manifest declares, & missed real lapses (NCR-0016 item 4).

## What to build

1. Step 5c, the tool's policy check & test_approvals all apply MN-0006's rule: Expires on is 1 January, no later than the year after next for an approval given on or after 1 November, & no later than the next 1 January for one given before. An earlier 1 January is allowed.
2. Both readers use one zone, named in ABOUT_DEPENDENCIES.txt, & a test holds them to one answer across a local midnight with the tool in its own zone.
3. `--check` says, in its summary, how many of the records' dependencies its manifest let it judge, so a partial view never reads as a clean one.

## Tests

- An approval given 11/01/2026 expiring 01/01/2028 has no OFFPOLICY finding. One given 10/31/2026 expiring 01/01/2028 has one. One given 12/10/2026 expiring 01/01/2027, like PyMeshLab's, has none.
- Plant the time-zone difference back. The new test must fail.

## Done means

The v5.1.4 renewals pass `--check` with no OFFPOLICY finding, & NCR-0017 closes.

## Notes

2026-12-10, recorded by the Inspector on the Owner's word in the re-inspection of HRProprietary v5.1.4. The Owner kept PyMeshLab's approval of 12/10/2026, which runs to 01/01/2027, as its final approval. Under the December rule as written above, that section is OFFPOLICY, & *Done means* fails on it. The rule as built must let a final approval end on an earlier 1 January.

PyMeshLab's condition says *Approved through 01/01/2027 only. It is not renewed past that date.* It does not open with MN-0003's *Final approval.* So a check keyed on those words would not recognise it. Add a test with that section as it stands.

2026-12-18, recorded by the Quality Manager. [MN-0006](../MEETINGS/MN-0006.md) moves the window's start from 1 December to 1 November, & the rule & tests above now say so. Built as a latest date, it also answers the note above: a final approval, or any approval, may end on an earlier 1 January. No date in an approval record changes.

2026-12-21, recorded by the Quality Manager. Best built with NCR-0012, which is in the same tool: [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md) item 2.

2026-12-23, recorded by the Quality Manager. It is in [WO-0021](WO-0021_CANON_NEXT.md), bite 1.

2026-12-31, recorded by the Quality Manager. **Done,** in canon v5.2.1, released on 12/26, as WO-0021's bite 1. v5.2.1's status notes list it.
