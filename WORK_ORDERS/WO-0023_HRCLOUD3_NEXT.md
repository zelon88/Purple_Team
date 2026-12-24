# WO-0023 HRCloud3's next version: the canon sync, & what v1.1.6 left

**ID:** WO-0023
**Status:** READY
**For:** HRCloud3
**Size:** Medium
**Waits for:** nothing
**Answers:** the records below
**Opened:** 2026-12-23

## Why

HRCloud3 still carries canon v5.1.5. Its own Storage & App Cores go to canon by WO-0021, so the sync that brings them back brings the rest as well.

## What to build

| | What | Record |
| :---: | :--- | :--- |
| 1 | **The canon sync,** to canon as it stands when this version is begun. `canon/v5.2.1-final` has WO-0021 whole & WO-0024's first part. The Model pipeline without MeshLab comes with it | [WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md) |
| 2 | The repair keeps every value, as README.md's *Upgrading* says. Until then that line is not so | [NCR-0069](../RECORDS/NCR/NCR-0069.md) |
| 3 | An upload to a full NFS share is refused, & never called finished | [NCR-0065](../RECORDS/NCR/NCR-0065.md) |
| 4 | A manager that does not answer no longer refuses the job. An update reads every setting | [NCR-0037](../RECORDS/NCR/NCR-0037.md), [NCR-0043](../RECORDS/NCR/NCR-0043.md) |
| 5 | A page reloaded again before it is back stays signed in, or the document says that it does not | [NCR-0066](../RECORDS/NCR/NCR-0066.md) |

## Tests, including the ones that must fail

- **Item 2:** a comment behind `$MarkPageComponents`, & a library kept at the user level. After a repair the library is as it was. It fails on v1.1.6.
- **Item 3:** an upload larger than the room left is refused, on a share & on a stand-in. It fails on v1.1.6.

## Done means

Each item has shipped, & its record has HRCloud3's part closed.

2026-12-23, recorded by the Quality Manager. **[NCR-0076](../RECORDS/NCR/NCR-0076.md), item 1, is HRCloud3's too:** a server set to one of 128 time zones does not run it. Canon writes the correction, [WO-0024](WO-0024_CANON_AFTER_V518.md) part 1. The sync takes the newest canon that has passed its inspection as it begins. Where that one does not have it yet, it comes with the sync after.

2026-12-23, recorded by the Quality Manager. **It waits for nothing,** by [MN-0013](../MEETINGS/MN-0013.md). What it needs of the Engine it takes from canon as canon stands, inspected or not, or builds in its own copy. That goes for NCR-0076's correction as well, above.
