# WO-0021 Canon's next version: HRDyno comes in, & what has built up

**ID:** WO-0021
**Status:** IN PROGRESS
**For:** Canon
**Size:** Large, in four bites. Each can ship by itself.
**Waits for:** nothing for bites 1, 3 & 4. Bite 2 waits for the Owner's freeze of HRDyno's part 1.
**Answers:** [WO-0014](WO-0014_HRDYNO.md) part 1, [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md), [WO-0020](WO-0020_CONFIG_UTILITY_READS_AS_PHP_DOES.md), & the records each item names
**Opened:** 2026-12-23
**Measured against:** HRProprietary `main` at `457427e`, v5.1.7

## Why

Canon v5.1.7 is out, & what waited for it can come in. The products are ahead of canon again, HRDyno has an application for canon to be tried with, & the last round's inspections left small things. The Owner asked on 2026-12-23 for one order that holds all of it.

**The version number is v5.2.1,** the Owner's, of 12/23/2026. It was built as v5.1.8, & its files keep that stamp.

## How HRDyno comes in

HRDyno is an application in canon's own kit, `Example/HRDyno`. It is not a product & has no release. It comes in as a kit does:

1. **The Owner freezes part 1,** in HRDyno's chat, in one sentence.
2. **HRDyno's chat finishes it:** its stamps, every suite, its planted faults, its documents & its register entries. It marks `hrdyno/part1-final` in Town_Archive.
3. **Canon's chat merges that branch** into its own version branch, which begins at `canon/master`. Canon's master already has HRDyno's base in its history, so the merge brings HRDyno's lines alone. The Quality Manager tried it with candidate 5: no conflict, 16 files, & five of them canon's own documents & its assembler.
4. **One inspection covers both.** HRDyno gets none of its own.
5. **From then on canon's chat keeps it.** What canon adds to the library is one line in HRDyno's contract, & `test_dyno-cli.php` fails, by name, where that line is missing.

Parts 2 to 4 of WO-0014 come in the same way, each when the Owner asks for it.

## What to build

### Bite 1. The two tools that say more than is so

1. **[WO-0020](WO-0020_CONFIG_UTILITY_READS_AS_PHP_DOES.md), before anything else.** `--config --repair` never puts an administrator's setting back to its default. The Owner promised it first when he let three releases go out without it.
2. **The approvals tool:** [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md), one expiry rule & one clock, & [NCR-0012](../RECORDS/NCR/NCR-0012.md), an argument it does not know is refused with nothing written.
3. **The message checker fails where it could read nothing.** Run from a tree the account it drops to cannot read, it checks no message, says that every check passed & exits `0`. HRDyno's chat met it.

### Bite 2. HRDyno, part 1

As above. Then **`README.txt` is made right where HRDyno's chat found it unclear, wrong or silent,** 15 places, which its status notes list. That was half the reason to have a stranger build it.

### Bite 3. What the products hold & canon does not

| | What | From | Record |
| :---: | :--- | :--- | :--- |
| 1 | The fallback: the Pipeline Core, the pipelines' places in the order, `--Maximum Fallback Runtime--`, `test_fallback-cli.php` & its lines in the documents | HRConvert2 v4.4.9 | [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md) item 1 |
| 2 | One copy of the correction both made for a manager that does not answer. Say which was kept & why | HRConvert2 v4.4.9 | WO-0016 item 5, [NCR-0037](../RECORDS/NCR/NCR-0037.md) |
| 3 | The Storage Core that keeps a file whole on SMB & NFS shares & on XFS | HRCloud3 v1.1.6 | [NCR-0041](../RECORDS/NCR/NCR-0041.md), [NCR-0064](../RECORDS/NCR/NCR-0064.md) |
| 4 | **An upload asks the disk too.** Written here, once, in the same core. HRCloud3 takes it | Canon | [NCR-0065](../RECORDS/NCR/NCR-0065.md) |
| 5 | The App Core that hands an app the one file its user opened | HRCloud3 v1.1.6 | Its reconciliation record |
| 6 | Everything else the two reconciliation records leave for canon. The status notes say what becomes of each | Both | – |

HRProtect's changes come in once its next version is public.

### Bite 4. The small things

1. **[NCR-0070](../RECORDS/NCR/NCR-0070.md), all four items.**
2. **An update installs an application that ships no `config.php`,** & keeps every setting it has. HRCloud3's documents can then promise `-u`. [NCR-0042](../RECORDS/NCR/NCR-0042.md) has the case.
3. **The lost event,** WO-0016 item 3.
4. **The tests say what they need of their host,** & stop with that reason. [NCR-0034](../RECORDS/NCR/NCR-0034.md), items 1, 2 & 4.
5. **A declared fault list of canon's own, & a planter,** as the products have. [NCR-0010](../RECORDS/NCR/NCR-0010.md).
6. **`ABOUT_AUTHENTICATION.txt`, line 199,** cites a tool canon does not carry. [NCR-0009](../RECORDS/NCR/NCR-0009.md).
7. **`max_execution_time` is worked out in one unit.** `verifyPhpConfiguration()` adds `$StreamWatchTimeout`, which `config.php` has in minutes, to seconds, so a stream allowed 21 minutes or more is cut short.
8. **What HRDyno's notes list for canon beside these:** settings nothing reads, two comments that are out of date, a warning for a role the application never gave, & a pipeline offered while its tool is too old to run.
9. **[WO-0009](WO-0009_HEADER_HARDWARE_LINE.md),** the header line.
10. **What v5.1.7 said goes next:** the five wrappers under the old tool names, once each product has taken the new ones, & the pin of NumPy's 32 bit build.

## The Owner's to add, or leave

- **[WO-0017](WO-0017_LOOKING_GLASS.md), the looking glass.**
- **The functions every application copies.** The library calls seven functions that only the Example defines. HRDyno's chat finds that four belong in the Engine, two in the Pipeline Core & one in the library. The Quality Manager recommends it: three applications hold copies today, & nothing keeps them alike. HRConvert2 gives up its own at its next sync.
- **[ASP-0001](../ASPIRATIONS/ASP-0001_SECURITY_HEADER_BASELINE.md),** the header baseline, which [CAPA-0001](../RECORDS/CAPA/CAPA-0001.md) waits for, & [ASP-0010](../ASPIRATIONS/ASP-0010_CHANGELOG_AT_COMMIT.md), a check that a code change reaches the changelog.

## Tests, including the ones that must fail

- Each order & record above names its own.
- **Bite 1, item 3:** the checker run from a tree its account cannot read fails, & says so.
- **Bite 2:** with one pipeline, one gate program, one core's pin & one manifest entry taken out of HRDyno, each in a scratch copy, `test_dyno-cli.php` fails & names it.
- **Bite 3:** each product's own suite for what it hands over passes in canon, & fails on the faults that product declares for it.
- **Bite 4, item 7:** with 21 & with 60 minutes allowed, the limit is longer than the stream.

## Done means

Each item has shipped in a canon release, or has an order of its own, & its inspection saw the tests above. WO-0016 & WO-0020 are DONE with it, & so is part 1 of WO-0014.

2026-12-23, recorded by the Quality Manager. **Canon's chat has it,** by the Owner's word, all four bites, & with his freeze given in advance. By 5:38 AM EST bites 1, 2 & 3 were built, HRDyno's part 1 merged among them. HRDyno is tested in canon's one full run, & inspected with canon. *The Owner's to add, or leave* is left out of v5.1.8.

2026-12-23, recorded by the Quality Manager. **v5.1.8's final holds all four bites,** but for the few items its notes leave out with a reason, **& everything under *The Owner's to add, or leave*.** The last sentence of the note above is not so: the Owner's instructions to canon's chat ended with "The Owner section is approved in full including all 3 items especially WO-0017 Looking Glass." What it leaves out is in [WO-0024](WO-0024_CANON_AFTER_V518.md), part 2. The records it answers are brought up to date once it is public.

2026-12-23, recorded by the Quality Manager. **It is released as v5.2.1, with the first part of [WO-0024](WO-0024_CANON_AFTER_V518.md),** by the Owner's word in [MN-0013](../MEETINGS/MN-0013.md). v5.1.8 goes out by itself no more, & its inspection is v5.2.1's. The final is `canon/v5.2.1-final`, `93ec4c4`.
