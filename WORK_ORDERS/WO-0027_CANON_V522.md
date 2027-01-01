# WO-0027 Canon v5.2.2: the products' changes to the Engine come home, & what canon's orders left

**ID:** WO-0027
**Status:** READY
**For:** Canon's new team, under [SOP-009](../SOP/SOP-009_PRODUCT_TEAMS.md). Its Lead, LEAD-0002, writes the version's requirements from this order & every open record that names canon, before its Builder starts
**Size:** Large, in two bites, with one freeze & one full suite, after bite 2
**Waits for:** nothing, for bite 1. Bite 2 waits for HRConvert2 v4.5.1's release
**Answers:** [WO-0024](WO-0024_CANON_AFTER_V518.md) part 2, [WO-0004](WO-0004_REPLACE_GENISOIMAGE_SYSLINUX.md) & [WO-0005](WO-0005_REPLACE_P7ZIP.md), & canon's part of each record below
**Opened:** 2026-12-31
**Measured against:** HRProprietary `main` at `896f239`, v5.2.1

## Why

- **Canon gets one order again.** v5.2.1 shipped [WO-0021](WO-0021_CANON_NEXT.md) as v5.1.8, but the few items its notes left out, & WO-0024's part 1 with it. What they left, & canon's two older orders still waiting, come here. The Owner asked on 12/31 for one order for canon's first version under SOP-009, as HRConvert2's team had [WO-0026](WO-0026_HRCONVERT2_V451.md).
- **The products are ahead of canon.** HRProtect v1.0.1 & HRConvert2 v4.5.0 are public with changes to the Engine that canon lacks, one of them NCR-0081's, which is Critical. HRConvert2 v4.5.1 gives every tool a folder of its own & corrects NCR-0094 to NCR-0103, & canon takes it next, by the Owner's word in [MN-0023](../MEETINGS/MN-0023.md), & on 12/29: "Then we can reconcile to canon hopefully pretty quick and bounce it over to HRCloud3".
- **Three of canon's own tests say what is not so:** test_sessions can call a failure a skip, NCR-0091; three of test_checkers' checks fail when it is started through sudo, as its runner says to, NCR-0092; & the planted fault E21 is called missed on a host behind UTC.

**The version number is v5.2.2,** by SOP-005's first rule, unless the Owner names another.

## Bite 1. Now: what is public, & canon's own

| | What | From | Record |
| :---: | :--- | :--- | :--- |
| 1 | **A file put back from the quarantine is made without following a link,** by HRProtect's lines, Change 17 of its reconciliation file. First, for it is Critical | HRProtect v1.0.1 | [NCR-0081](../RECORDS/NCR/NCR-0081.md) |
| 2 | **Everything else HRProtect's reconciliation file gives canon** | HRProtect v1.0.1 | WO-0024 part 2, item 6 |
| 3 | **The Scan pipeline & its core's corrections,** NCR-0075, & the functions NCR-0079 gives the Example | HRConvert2 v4.5.0 | [NCR-0075](../RECORDS/NCR/NCR-0075.md), [NCR-0079](../RECORDS/NCR/NCR-0079.md), WO-0024 part 2, item 5 |
| 4 | **Everything else the v4.5.0 section of HRConvert2's reconciliation file gives canon** | HRConvert2 v4.5.0 | – |
| 5 | **test_checkers' three checks expect the account the checker drops to,** `SUDO_UID`'s where it is given & 65534 where it is not, & the suite runs the checker both ways | Canon | [NCR-0092](../RECORDS/NCR/NCR-0092.md) |
| 6 | **test_sessions stops with 4 only where a converter is missing,** & says FAIL where the application answers an error | Canon | [NCR-0091](../RECORDS/NCR/NCR-0091.md) |
| 7 | **A suite holds the kernel's three checks that none holds today,** each by changing a name between the look & the open | Canon | [NCR-0087](../RECORDS/NCR/NCR-0087.md) |
| 8 | **The kernel's suite, run from HRProtect's root, ends what it started,** & waits on nothing without a limit. NCR-0080 sends it to WO-0024's part 2 as item 11, which that part never had | Canon | [NCR-0080](../RECORDS/NCR/NCR-0080.md) |
| 9 | **E21 is caught whatever the host's time zone.** Its entry expects test_approvals' check of a host ahead of UTC. On HRConvert2 v4.5.1's first candidate, on a host behind UTC, the suite failed the other check, & E21 was called missed | Canon | v4.5.1's `TESTS_c1.txt`, in Town_Archive |
| 10 | **`bisect.sh` comes into canon as a shared tool of the Engine's,** registered, so each product carries canon's copy | Canon | [NCR-0009](../RECORDS/NCR/NCR-0009.md) |
| 11 | **`engine-approvals.py --refresh` works at the kit's own root,** where today it leaves 29 records alone | Canon | v5.2.1's status notes, *For the Quality Manager*, 5 |
| 12 | **The lines v5.2.1 left that are not so:** `README.txt` lines 768 & 769, `ABOUT_NETWORK_ISOLATION.txt` lines 147 & 155, `ABOUT_AUTHENTICATION.txt` line 199, the two lines of `ENGINE_CHANGELOG.txt` that begin with *Harden*, now that NCR-0073 & NCR-0082 are public, & `CODING_CONVENTIONS.txt`, which calls itself HRConvert2's | Canon | v5.2.1's status notes, NCR-0009, WO-0024's note of 12/29 |

## Bite 2. Once HRConvert2 v4.5.1 is released: its Engine

**Everything the v4.5.1 section of HRConvert2's reconciliation file gives canon.** The Lead reads that file at v4.5.1's release & names each change in the requirements. Its candidates name these today:

- **Every tool writes in a folder of its own,** made for each run & removed after it, & nothing hands a tool any other folder to write in. It is the Owner's rule for every tool, of 12/25. ScanCore's log is its first case, [NCR-0090](../RECORDS/NCR/NCR-0090.md), & the rule answers WO-0024 part 2, item 9. NCR-0073, item 3.
- **A workflow's steps hand on what a scan found,** in `workflowCore.php`. [NCR-0094](../RECORDS/NCR/NCR-0094.md).
- **The sweep & the listener:** requests that sweep at once all answer, the sweep leaves what a running operation uses, one folder it cannot open makes no page fail, & the listener ends no operation before its own time. NCR-0095, NCR-0096, NCR-0100 & NCR-0102.
- **A scanner reports an archive it could not read inside as not read in full,** & a file it named infected & then failed on as infected. NCR-0097.
- **What replacing a container, & installing over an installation, keep,** as far as it is the Engine's. NCR-0098 & NCR-0101.
- **NCR-0103,** item 3.
- **Canon's fault list takes the new text for E6, E46, E47, E192 & E193,** which v4.5.1 changed. HRConvert2's F205, F41, F42, F209 & F210 plant each in its place today.

## The Owner's to add, or leave

What WO-0024's part 2 holds, but the three items the bites take, with canon's two orders still waiting, & one question v5.2.1 left:

1. **An update keeps a list an administrator changed.** Today each goes back to the new release's, & is named. The Quality Manager recommends it, first of these. [REL-HRConvert2-v4.5.0](../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md) finding 1 is the same.
2. **A pipeline is not offered while its tool is too old to run.**
3. **The Engine builds the Scad pipeline's sandbox,** & not the pipeline. [NCR-0063](../RECORDS/NCR/NCR-0063.md).
4. **The code checkers find a global that is set & never read.** [CAPA-0005](../RECORDS/CAPA/CAPA-0005.md) action 5.
5. **The six wrappers under the tools' old names go,** once HRConvert2 & HRCloud3 run the new ones.
6. **NumPy's 32 bit `arm` build,** once its command is approved.
7. **A name with two dots together keeps its extension.** `photo..jpg` cannot be uploaded today, & the answer does not say why.
8. **xorriso in the place of Genisoimage & Syslinux's utilities,** WO-0004, & **Debian's 7zip package in the place of p7zip-full,** WO-0005. Each wants a dependency approval first, which is the Owner's.
9. **A sandbox shares the `/proc` it stands in only in a container.** Today it does wherever the kernel refuses it one of its own, as v5.2.1's status notes tell under *For the Quality Manager*, 4. Canon's chat advised holding it to containers.

## Not in this version

- **The Owner's multi-stage pipelines,** of 12/31. They change the Pipeline & Workflow Cores, & begin as an aspiration once this reconcile is done.
- **ScanCore's own source,** which is Fable's, under [WI-002](../WI/WI-002_QUALIFIED_MODELS.md).
- **HRDyno's parts 2 to 4,** [WO-0014](WO-0014_HRDYNO.md), which come in when the Owner asks.
- **HRCloud3:** nothing new since v1.1.6, which v5.1.8 took. HRCloud3's next version, [WO-0023](WO-0023_HRCLOUD3_NEXT.md), takes canon's Engine.

## Tests, including the ones that must fail

- **Each record above names its own,** & each fails on v5.2.1.
- **Bite 1, item 1:** a file put back from the quarantine, with a link that leads nowhere in the place of its name, is written through the link on v5.2.1, & refused on v5.2.2.
- **Item 5:** test_checkers passes started both ways, through sudo & not, on v5.2.2, & fails through sudo on v5.2.1.
- **Item 9:** E21 is caught on a host behind UTC, & on one ahead of it.
- **What each product hands over:** its own suite for it passes in canon, & fails on the faults that product declares for it, as WO-0021's bite 3 asked.
- **Bite 2's last item:** each of the five is planted on canon's new tree, & not refused, & caught.
- **The full suite on the final,** by a Tester, with both fault lists. A final that differs only in documents from a candidate whose run was the whole suite runs the gates alone, [MN-0032](../MEETINGS/MN-0032.md).

## Done means

Canon v5.2.2 is released with both bites, & inspected, & canon's part of each record above is corrected. HRCloud3 & HRProtect can take its Engine at their next sync.

2026-12-31, recorded by the Quality Manager. **By the Owner's word,** at 11:07 PM EST: "Do you think it would become another logistical nightmare to start canons next lead with a WO? We know the shape and convert has hit every step of the new build team process", & at 11:11 PM: "Yes please one work order from the open ones as you suggested sounds better and cleaner for the build team". WO-0008, WO-0016, WO-0020 & WO-0021 are `DONE`, in v5.2.1, & WO-0004, WO-0005 & WO-0024 are `CLOSED` into this order. Canon's Lead is LEAD-0002, seated by its row in [REGISTERS/MODELS.md](../REGISTERS/MODELS.md). Its Builder is the Owner's to seat: BUILD-0001, the chat that built v5.2.1, or a new chair, as HRConvert2's team began with BUILD-0007.

2026-12-31, recorded by the Quality Manager. **The Owner merged this order at 11:32 PM EST,** & seated LEAD-0002 with it, in canon's chat that was BUILD-0001, moved to Opus 5.5 in place, as [REGISTERS/MODELS.md](../REGISTERS/MODELS.md) records. The Lead names each requirement that touches code it wrote as BUILD-0001, & the Quality Manager reads those with it. Canon's Builder is a new chair on Opus 5.6, once the Owner seats it.

2027-01-01, recorded by the Quality Manager. **E21, bite 1's item 9, is missed on a host at UTC too,** on GitHub's machine, in T-PURPLE-013's calibration on v4.5.0: its suite failed 3.5, the check of a host behind UTC, where its entry expects another.

2027-01-01, recorded by the Quality Manager. **Two records from what HRProtect left to canon,** which the Lead found no record held. [NCR-0108](../RECORDS/NCR/NCR-0108.md), Major: the ClamAV pipeline calls a file infected where its sandbox could not be built, in every product since canon's v5.1.0. [NCR-0109](../RECORDS/NCR/NCR-0109.md), Minor, six more. Each is the Owner's to add to bite 1. The Quality Manager advises adding NCR-0108. The Lead's `v5.2.2/REQUIREMENTS.md` has its advice on the nine & three more.

2027-01-01, recorded by the Quality Manager. **The Owner's word on what v5.2.2 adds,** at 12:31 AM EST, to the Quality Manager's question whether canon's Lead should add the items it advises, & NCR-0108: "Yes cannons lead should add those items." So **the nine's items 1, 4, 7 & 9 go in,** with the Lead's items 10 & 11, more lines of item 12's kind: the four lines that cite tools the kit does not carry, & NCR-0070's line in `ABOUT_RESOURCE_RATE_LIMITING.txt`. [NCR-0108](../RECORDS/NCR/NCR-0108.md) goes in too. Item 3 is decided at bite 2. Items 2, 5, 6 & 8, & the Example's libtool address, NCR-0071, are left. The Lead writes each as a requirement before the Builder builds it. BUILD-0008 was seated by the merge of #175.

2027-01-01, recorded by the Quality Manager. **Candidate 4 is bite 1, whole, & the first a Tester runs.** Canon's Builder marked `canon/v5.2.2-c4`, `3250677`, tree `7f57021`, at 4:44 PM EST, by the Owner's yes at 4:39 PM. It is candidate 3 with one section of one document put right. Candidate 3 is superseded, because no Tester had started on it, [MN-0033](../MEETINGS/MN-0033.md), so the run counts from v5.2.1. Its Tester runs the whole suite, the five gates, E21 & the 70 faults from E196 on, & each test that fails on v5.2.1 on the base too. The Lead's smoke set is registered in [TR-HRProprietary](../REGISTERS/TOOLS/TR-HRProprietary.md). What the Builder found on the way is [NCR-0114](../RECORDS/NCR/NCR-0114.md), with its order for documents, [WO-0028](WO-0028_HARDENED_WEB_SERVICE_DOCUMENTS.md), & NCR-0112's tenth item. It also told the Quality Manager that a search of Town_Archive printed lines of HRConvert2 v4.5.1's notes, which its prompt does not name, & that it used nothing of them. Nothing came of it.

2027-01-01, recorded by the Quality Manager. **Bubblewrap's approvals 5 & 6 get their fresh audit in v5.2.2's final inspection.** DR-Bubblewrap's condition has a fresh audit due when the Engine changes how it chooses between the flags it builds a sandbox with, & R17 does. The audits on record, AUD-0006 & #139, are of v5.2.1. The Owner had told canon's Builder at 3:59 PM EST that Bubblewrap is all set. Asked whether canon's final Inspector should read R17 against the approval in the inspection, he answered at 6:39 PM EST: "Yes". So v5.2.2's inspection prompt has the Inspector read R17 against approvals 5 & 6, & REL-HRProprietary-v5.2.2 says what it found. The register's scope line then says why each holds, or what changes, by a pull request he merges, SOP-008.
