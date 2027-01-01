# WO-0016 Canon takes the fallback, & approvals get one rule & one clock

**ID:** WO-0016
**Status:** DONE
**For:** Canon
**Size:** Medium: one core & one suite taken, one tool & one function of the kernel mended
**Waits for:** [WO-0015](WO-0015_PIPELINE_FALLBACK.md), for item 1, & HRConvert2 v4.4.9 & HRProprietary v5.1.7, both public, for item 5. The rest waits for nothing.
**Answers:** [MN-0009](../MEETINGS/MN-0009.md), [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md), [NCR-0012](../RECORDS/NCR/NCR-0012.md), & finding 10 of [REL-HRConvert2-v4.4.6](../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md)
**Opened:** 2026-12-21

## Why

The fallback comes to canon already proven on real files in HRConvert2. The rest is small, & has waited. Each item can ship in any version, with the others or apart.

## What to build

1. **The fallback, as HRConvert2 shipped it:** the Pipeline Core, the pipelines' declarations, the suite, & its lines in the documents. HRConvert2's reconciliation record says how to take it.
2. **WO-0008, as it stands.** In the same tool, NCR-0012: an argument `hrconvert2-approvals.py` does not know prints the usage & exits `2`. Today it runs the tool's write mode.
3. **The lost event.** Where several writers begin a new day's record at once, `openFileWithoutFollowing()` in the kernel can find no file, lose the race to make it, & drop the event. A writer that finds the name taken should open the file as an existing one, with the same checks of its device & inode. HRConvert2's v4.4.6 record describes it. The kernel's number moves, so each application's pin of it does too.
4. **Blender & Preview, where [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) has not brought them.** Without them the fallback has nothing to fall back to in canon.
5. **One copy of what both releases corrected.** HRConvert2 v4.4.9 & HRProprietary v5.1.7 each correct [NCR-0037](../RECORDS/NCR/NCR-0037.md) & [NCR-0040](../RECORDS/NCR/NCR-0040.md) in lines of their own, by the Owner's word in [MN-0010](../MEETINGS/MN-0010.md). Canon keeps the better of each & says which & why, & HRConvert2 takes the result at its next sync.
   - One difference a user can see: where a page of a scan cannot be read, v4.4.9 hands over nothing for that file, & v5.1.7 hands over the other pages. NCR-0040 is about a short text that looks whole.
   - **OCR leaves this item on 2026-12-22.** Both versions were held & change their OCR again, so canon takes HRConvert2's pipeline whole in v5.1.7, by [WO-0018](WO-0018_AFTER_THE_THREE_HOLDS.md). NCR-0037's part stays here.

## Tests, including the ones that must fail

- HRConvert2's fallback suite passes in canon, & fails on each fault its order plants.
- WO-0008's own tests, & an unknown argument to the tool refused with nothing written.
- A suite makes the file between the kernel's two looks at it, & the event is kept. With the old open put back it is lost, every time & not one run in fifty.
- For item 5, each release's own suite passes on the one copy.
- Every suite canon runs passes as before.

## Done means

Canon has shipped each item, & its Inspector saw the tests above. WO-0008 is DONE, & canon's part of NCR-0012, NCR-0016 items 1 & 4 & NCR-0017 is met.

2026-12-23, recorded by the Quality Manager. **Folded into [WO-0021](WO-0021_CANON_NEXT.md),** canon's next version: item 1 is its bite 3, item 2 its bite 1, item 3 its bite 4 & item 5 its bite 3. Item 4 is done: v5.1.7 has Blender & Preview.

2026-12-31, recorded by the Quality Manager. **Done,** in canon v5.2.1, released on 12/26, as WO-0021's bites 1, 3 & 4, & item 4 in v5.1.7. v5.2.1's status notes list it.
