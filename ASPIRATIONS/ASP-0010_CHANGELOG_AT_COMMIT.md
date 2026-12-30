# ASP-0010 Every code change reaches the changelog

**ID:** ASP-0010
**Status:** SHAPED
**Product:** HRProprietary
**Answers:** AUD-0003, convention 11

A check run before a commit or a release: if the diff touches a code file & neither CHANGELOG.txt nor ENGINE_CHANGELOG.txt changed, it fails. It reads the diff only, never the entries, so it cannot rewrite history.

2026-12-09, MN-0002. Approved for Canon.

2026-12-23, recorded by the Quality Manager. Not in canon yet. It is offered to the Owner in [WO-0021](../WORK_ORDERS/WO-0021_CANON_NEXT.md).

2026-12-30, recorded by the Quality Manager. **Approved by the Owner,** for canon's version after its reconcile from HRConvert2 v4.5.1 & HRProtect v1.1.1, [MN-0029](../MEETINGS/MN-0029.md).
