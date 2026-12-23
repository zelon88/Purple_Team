# ASP-0010 Every code change reaches the changelog

**ID:** ASP-0010
**Status:** SHAPED
**Product:** HRProprietary
**Answers:** AUD-0003, convention 11

A check run before a commit or a release: if the diff touches a code file & neither CHANGELOG.txt nor ENGINE_CHANGELOG.txt changed, it fails. It reads the diff only, never the entries, so it cannot rewrite history.

2026-12-09, MN-0002. Approved for Canon.

2026-12-23, recorded by the Quality Manager. Not in canon yet. It is offered to the Owner in [WO-0021](../WORK_ORDERS/WO-0021_CANON_NEXT.md).
