# WO-0016 Canon takes the fallback, & approvals get one rule & one clock

**ID:** WO-0016
**Status:** READY
**For:** Canon
**Size:** Medium: one core & one suite taken, one tool & one function of the kernel mended
**Waits for:** [WO-0012](WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) & [WO-0015](WO-0015_PIPELINE_FALLBACK.md), each shipped
**Answers:** [MN-0009](../MEETINGS/MN-0009.md), [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md), [NCR-0012](../RECORDS/NCR/NCR-0012.md), & finding 10 of [REL-HRConvert2-v4.4.6](../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md)
**Opened:** 2026-12-21

## Why

This is canon's second bite. New behaviour comes in by itself, once the reconciliation has shipped, so a fault in it is not looked for among 23 changed pipelines. The fallback arrives already proven on real files in HRConvert2. The rest is small, & has waited.

## What to build

1. **The fallback, as HRConvert2 shipped it:** the Pipeline Core, the place a pair may have of its own in the order, the suite, & its lines in the documents. HRConvert2's reconciliation record says how to take it.
2. **WO-0008, as it stands.** In the same tool, NCR-0012: an argument `hrconvert2-approvals.py` does not know prints the usage & exits `2`. Today it runs the tool's write mode.
3. **The lost event.** Where several writers begin a new day's record at once, `openFileWithoutFollowing()` in the kernel can find no file, lose the race to make it, & drop the event. A writer that finds the name taken should open the file as an existing one, with the same checks of its device & inode. HRConvert2's v4.4.6 record describes it. The kernel's number moves, so each application's pin of it does too.
4. **Blender & Preview, if WO-0012 left them.** Without them the fallback has nothing to fall back to in canon.

## Tests, including the ones that must fail

- HRConvert2's fallback suite passes in canon, & fails on each fault its order plants.
- WO-0008's own tests, & an unknown argument to the tool refused with nothing written.
- A suite makes the file between the kernel's two looks at it, & the event is kept. With the old open put back it is lost, every time & not one run in fifty.
- Every suite canon runs passes as before.

## Done means

A canon release carries it, & its Inspector saw the tests above. WO-0008 is DONE, & canon's part of NCR-0012, NCR-0016 items 1 & 4 & NCR-0017 is met.
