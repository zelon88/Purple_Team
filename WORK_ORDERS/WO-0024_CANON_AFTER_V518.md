# WO-0024 Canon after v5.1.8: five faults of the Engine's, & what v5.1.8 left

**ID:** WO-0024
**Status:** READY
**For:** Canon
**Size:** Part 1 Small. Part 2 Medium.
**Waits for:** nothing. Part 1 is built, & goes out in v5.2.1. A correction to that, if its inspection asks for one, comes first.
**Answers:** [NCR-0076](../RECORDS/NCR/NCR-0076.md), items 3, 5 & 7 of [NCR-0078](../RECORDS/NCR/NCR-0078.md), [NCR-0018](../RECORDS/NCR/NCR-0018.md), & what [WO-0021](WO-0021_CANON_NEXT.md) left
**Opened:** 2026-12-23

## Why

HRConvert2's chat read v4.4.9 by hand, & five of what it found is the Engine's. **Canon writes them, once,** because every product boots through the same kernel, & because `verifyFile()` is canon's from v5.1.8. HRConvert2's next version takes them, & HRCloud3 & HRProtect with the first canon sync that has them.

## Part 1. The five, in one small candidate, now

Built on `canon/v5.1.8-final`, as v5.1.9's three candidates. **It is in v5.2.1,** with v5.1.8, by the Owner's word in [MN-0013](../MEETINGS/MN-0013.md).

| | What must be so | Record |
| :---: | :--- | :--- |
| 1 | **Every time zone PHP offers works.** `verifyTime()` asks PHP for the zones it knows, & not for its abbreviations | NCR-0076 item 1 |
| 2 | **A session's files are in reach for as long as the sweep keeps them,** whatever the server's day does meanwhile | NCR-0076 item 2 |
| 3 | `verifyFile()` refuses a file that is gone & halts nothing, as its header says. A request for several goes on, & says which it left out | NCR-0078 item 3 |
| 4 | The Workflow Core counts an option's name in characters | NCR-0078 item 5 |
| 5 | The name a result is given by default loses its last extension & nothing else | NCR-0078 item 7 |
| 6 | **In a container the sandbox is built with the least the host has to give up.** Where it may not mount a `/proc` of its own, it is shown the one it stands in, read only, & `-v` says so. What the Engine says of Docker names options that work: its report, `config.php`'s comment & the error descriptions | NCR-0018 |

**On 2.** How is canon's to choose. Two ways can be seen.

- **The Engine looks for the session under each day the sweep still keeps,** & makes a folder only where it finds none. No token changes, so nobody's session ends as it is installed. Where files are kept for good, `--File Deletion Age Threshold--` at 0, there is no last day to look at.
- **The day a session began is part of what its tokens sign.** It needs no looking & no limit. Each session that is open as it is installed ends, once.

Either way:

- a token opens its own session & no other, & is checked before the disk is asked anything;
- one session never has two folders;
- the log's daily name still turns with the day;
- HRCloud3's & HRProtect's sign ins are as they were.

**On 6.** Added on 2026-12-23, after the five were built, so it is a candidate of its own.

- **Its own `/proc` is tried first,** & nothing changes wherever that is given. The other is asked only where the first is refused, by the probe that finds the sandbox today.
- **What it costs:** a converter that was taken over could read the names & command lines of the container's other processes. It could not read their memory, their open files or their environment. The Quality Manager tried each.
- **Bubblewrap's `--disable-userns` cannot be had with it,** & the Engine goes on without that already where it is refused.
- **A filter of our own is better than none.** Docker's default with ten calls more let the sandbox be built, so a host need not turn the filter off: `pivot_root`, `mount`, `umount`, `umount2`, `clone`, `clone3`, `unshare`, `setns`, `sethostname` & `setdomainname`. Whether the kit ships such a file is canon's to say, with its reasons.

## Part 2. The Owner's to add, or leave

1. **An update keeps a list an administrator changed.** Today each goes back to the new release's & is named, so a type that was turned off is on again. A list nobody changed would still take the release's. One that was changed is kept as it is written, & the update names what the release's has & it lacks. The Quality Manager recommends it, first of these. The products' documents can then promise what HRConvert2's README does.
2. **A pipeline is not offered while its tool is too old to run.** WO-0021 bite 4 item 8. Canon's notes on v5.1.8 have a way to do it.
3. **The Engine builds the Scad pipeline's sandbox,** & not the pipeline. [WO-0018](WO-0018_AFTER_THE_THREE_HOLDS.md) left it for later, after [NCR-0063](../RECORDS/NCR/NCR-0063.md).
4. **The code checkers find a global that is set & never read.** [CAPA-0005](../RECORDS/CAPA/CAPA-0005.md) action 5.
5. **HRConvert2 v4.5.0's Scan pipeline & its core's corrections,** in the library & the Example, once it is public. [NCR-0075](../RECORDS/NCR/NCR-0075.md).
6. **HRProtect's changes to the Engine,** by its reconciliation file. First of them Change 17, [NCR-0081](../RECORDS/NCR/NCR-0081.md), which the library still lacks.
7. **The six wrappers under the tools' old names go,** once HRConvert2 & HRCloud3 run the new ones.
8. **NumPy's 32 bit `arm` build,** once its command is approved.
9. **Where the scanners' scratch folder is, in a DATA folder that is served.** HRCloud3's proposal, which wants thinking through first.
10. **A name with two dots together keeps its extension.** `photo..jpg` cannot be uploaded today, & the answer does not say why.
11. **`test_kernel-cli.php` always ends.** [NCR-0080](../RECORDS/NCR/NCR-0080.md).
12. **What the manifest says PHP Zlib is for names ScanCore too.** A scanner's documents are written from it, & they no longer say that a compressed file is read with it, or that a scan calls one incomplete without it. [REL-HRProtect-v1.0.1](../RECORDS/RELEASES/REL-HRProtect-v1.0.1.md), finding 3.

## Tests, including the ones that must fail

Each of part 1's fails on v5.1.8.

- **1:** every zone PHP lists goes through `verifyTime()`. 128 of 419 fail there today.
- **2:** two files, & then the next day: they are listed, converted & scanned. A session older than the sweep keeps is not found again. Another session's token opens nothing.
- **3:** three files, the second gone: two results, & a line that names the third.
- **4:** 64 characters of three bytes each pass, & 65 do not.
- **5:** `v1.pngs.png` to gif is `v1.pngs.gif`.
- **6:** in a fresh container whose filter allows the sandbox & whose `/proc` Docker covers, the sandbox is built, & a picture & a document convert in it. On v5.1.8 they are refused.

## Done means

Part 1 is in a release of canon's & in HRConvert2's. Each item of part 2 has shipped, or has an order of its own.

2026-12-23, recorded by the Quality Manager. **Part 1's first five are built,** `canon/v5.1.9-c2`, & HRConvert2 can take them. Item 6 & part 2's item 10 are new today.

2026-12-23, recorded by the Quality Manager. **Nobody waits for this order,** by [MN-0013](../MEETINGS/MN-0013.md). Part 1 sent to canon what HRConvert2's chat had found & could have written, & HRConvert2 then stood still for it. All six are written now, `canon/v5.1.9-c3`, & HRConvert2 takes them into its own copy. From here on what a product finds in the Engine it corrects itself, & canon reconciles.

2026-12-23, recorded by the Quality Manager. **Part 1 is in `canon/v5.2.1-final`, & nothing of part 2 is.** The Owner made one version of it & v5.1.8, [MN-0013](../MEETINGS/MN-0013.md). There is no v5.1.9.
