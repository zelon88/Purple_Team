# ASP-0001 Security response header baseline

**ID:** ASP-0001
**Status:** SHAPED
**Product:** HRProprietary, & every application that serves pages
**Answers:** CAPA-0001

Write down, once, the response headers every HonestRepair page must carry while accounts are on, & check every application against that list automatically.

- A baseline file in the Engine names each header & its required value.
- Each application's suite reads the headers of real pages through CGI & compares them with the baseline.
- A headless browser probe confirms the behaviour, not just the header text.
- A new header joins the baseline once, & every application is checked against it from then on.

Cost: one baseline file & one shared test in canon. HRCloud3 v1.1.2 already has most of the test.

2026-12-09, MN-0002. Approved for Canon: bring HRCloud3 v1.1.2's header tests up to a canon baseline.

2026-12-23, recorded by the Quality Manager. Not in canon yet. It is offered to the Owner in [WO-0021](../WORK_ORDERS/WO-0021_CANON_NEXT.md).

2026-12-30, recorded by the Quality Manager. **Approved by the Owner,** for canon's version after its reconcile from HRConvert2 v4.5.1 & HRProtect v1.1.1, [MN-0029](../MEETINGS/MN-0029.md). CAPA-0001 waits for it.
