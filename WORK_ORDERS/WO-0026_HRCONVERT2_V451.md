# WO-0026 HRConvert2 v4.5.1: every tool writes in a folder of its own, & a workflow hands on what a scan found

**ID:** WO-0026
**Status:** IN PROGRESS
**For:** HRConvert2's new team, [MN-0023](../MEETINGS/MN-0023.md). Its Lead writes the version's requirements from this order before its Builder starts
**Size:** Medium. 16 pipelines, the Engine & the full suite
**Waits for:** nothing. The base is HRConvert2 v4.5.0, `cf130c6`, git tree `8b64bbc`
**Answers:** [NCR-0073](../RECORDS/NCR/NCR-0073.md) correction item 3, [NCR-0090](../RECORDS/NCR/NCR-0090.md), [NCR-0094](../RECORDS/NCR/NCR-0094.md)
**Opened:** 2026-12-29

## Why

- **16 of HRConvert2's pipelines let their tool write in the folder that holds the session's own files,** a signed in user's among them. The sandbox mounts the output's folder writable. So a converter a hostile file had taken over could change files it was never given, & a file a tool is still making shows in the user's list. NCR-0073's correction item 3 is the cure, for a later version.
- **ScanCore writes its log in the temporary folder** where eight other parts make their work folders, NCR-0090. A ScanCore that had been taken over could put a link in the place of one.
- **The Owner chose the cure on 12/25, for canon:** every tool nested, by one rule with nothing special to forget or remember. On 12/29 he put it in HRConvert2 first, & canon takes it at its next reconcile, MN-0023.
- **The Owner's acceptance of v4.5.0 found what may be a fault** in how a workflow's steps hand on a virus scan, NCR-0094.

Canon's chat wrote the design in its brief of v5.2.1, under *What cures it*: Town_Archive's `NOTES/HRProprietary/v5.2.1/SECURITY_BRIEF_PRIVATE.md`. This order names that brief, so HRConvert2's team may read it.

## What to build

| | What | Answers |
| :---: | :--- | :--- |
| 1 | **ScanCore's log goes in a new folder of its own,** made for each scan & removed after it, as the ClamAV pipeline makes one. The change is in our pipeline, `Resources/Pipelines/ScanCore/pipeline.php`. ScanCore's own source, `Resources/Pipelines/ScanCore/ScanCore/`, stays canon v5.2.1's to the byte | NCR-0090 |
| 2 | **The Engine gives every tool a folder of its own to write in, & takes the finished file out of it.** Three things make it a cure: the tool may write in its folder & in nothing above it; the folder is new for each run & removed after it; & no other tool may write in the folder that holds them. The Engine makes the folder, hands it to the tool, takes the result out by `placeSessionFile()` & removes the folder. So no pipeline names an output in a session's folder, & a new one has nothing to forget. Canon read 16 that write in the session's folder today, in its Example: Archive, Archiver, Audio, Document, Drawing, Ebook, Email, Graph, Image, Markup, OCR, Stream, Subtitle, SVG, Trace & Video. HRConvert2's own reading decides its list | NCR-0073, item 3 |
| 3 | **Nothing hands a tool any other folder to write in.** `sandboxCommand()` refuses it, or `engine-check.py` finds the call, or both, so a pipeline that forgets fails before it ships | NCR-0073, item 3 |
| 4 | **A workflow's steps hand on what a scan found.** Find what a step after a scan is given, with a file the scan flags & one it passes, & correct what is wrong. If nothing is, say so & why | NCR-0094 |

**What would make it worse,** as canon's brief has it: one lasting folder for each dependency, where one run leaves something for the next, or folders made where any tool may still write.

**Where no sandbox is built, a folder of its own holds nothing back.** In a container started without README.md's two options, with `--Require Sandbox On Docker--` off as it ships, a tool runs unprotected & may write wherever the web server's account may. The requirements say what v4.5.1 claims there, & `-v` & the documents say the same. Whether a container refuses such a conversion by default instead is the Owner's to decide.

**The Engine's files are changed in HRConvert2's own copy,** marked `ur` & written in its reconciliation file for canon, as Town_Archive's README & [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) say.

## Not in this version

- **Anything in ScanCore's own source.** It is Fable's, under [WI-002](../WI/WI-002_QUALIFIED_MODELS.md), & waits for Fable's quota. If an item cannot be met without it, the Lead stops & tells the Owner & the Quality Manager.
- **ScanCore writing nothing on the host,** the brief's third row. It can follow whenever somebody wants it.
- **What v4.5.0's status notes leave for a later version,** under *For the Quality Manager* item 6, unless the Owner adds it. What goes into a version is his.
- **The findings [REL-HRConvert2-v4.5.0](../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md) left for the next version,** unless the Owner adds them. Each is Minor or an observation:
  - 3: the HTML check fails 3.2 on a PDF's row, where two ids appear twice. v4.4.9 fails the same;
  - 4: test_fallback's 8.3 sees only pairs some pipeline declares both ends of. Its *Limits* says so now;
  - 5: T-HRCONVERT2-030 has no declared fault;
  - 6: T-HRCONVERT2-006, the Docker smoke test, has never been seen to fail;
  - 7: the CHANGELOG names neither of two changed tools.

  4 & 5 are tests that v4.5.1's own proofs lean on.

## Tests, including the ones that must fail

- **Item 1:** a stand-in in ScanCore's place tries to put a link in the place of another part's work folder. It succeeds on v4.5.0 & fails on v4.5.1.
- **Item 2:** for each pipeline, a stand-in in its tool's place tries to change a file of the session's beside its input, & to replace the folder above its own. On v4.5.0 it changes the file for each of the 16, & on v4.5.1 for none. A file still being made never shows in the session's list.
- **Item 3:** the check fails on v4.5.0's tree, naming each pipeline it finds. It passes on v4.5.1's, & fails again on one planted pipeline that hands a tool the session's folder.
- **Item 4:** a workflow that scans, then converts or identifies, is run with a file the scan flags & one it passes, & shows what the next step got. It fails on v4.5.0 if the fault is there.
- **The full suite** on the final, as every version runs it.

The Inspector sees each fail before its correction & pass after it, as NCR-0090's closure asks.

## Done means

HRConvert2 v4.5.1 is released with items 1 to 4, inspected. NCR-0094 is corrected or shown to be no fault. NCR-0090 & NCR-0073's item 3 then wait only for canon's next reconcile.

2026-12-29, recorded by the Quality Manager. **The Owner set v4.5.1's scope,** [MN-0027](../MEETINGS/MN-0027.md): this order's four items, findings 4 & 5 of those listed above, & `--Require Sandbox On Docker--` shipped TRUE. Findings 3, 6 & 7, & NCR-0078's item about OCR & the Archiver, wait. HRConvert2's Lead wrote the requirements from this order, R1 to R10, in Town_Archive's `NOTES/HRConvert2/v4.5.1/REQUIREMENTS.md`. Its Builder is BUILD-0007, once the Owner seats it.

2026-12-29, recorded by the Quality Manager. **v4.5.1 also corrects [NCR-0095](../RECORDS/NCR/NCR-0095.md), [NCR-0096](../RECORDS/NCR/NCR-0096.md) & [NCR-0097](../RECORDS/NCR/NCR-0097.md),** three faults its Builder found in bite 1, by the Owner's word at 11:19 PM EST on 12/29: "can you draft me a prompt for build-0007 to get ncr 0095, 96, and 97 fixed in convert 451? Then we can reconcile to canon hopefully pretty quick and bounce it over to HRCloud3", & at 11:23 PM, "Sorry lead 0001", for the prompt goes to the Lead. The Lead adds their requirements. Canon reconciles from v4.5.1 next, & HRCloud3 takes the Engine's corrections from canon.

2026-12-30, recorded by the Quality Manager. **v4.5.1 also corrects [NCR-0098](../RECORDS/NCR/NCR-0098.md),** Critical, by the Owner's word to the Lead at 12:16 AM EST. The Lead's requirements are now R1 to R14. R11 to R14 answer NCR-0095 to NCR-0098, & R5.5 carries MN-0027's rule for what a refusal says. The Lead's decisions 5 to 8 are for the Owner to overturn. R12.4 also corrects [NCR-0100](../RECORDS/NCR/NCR-0100.md), which decision 5 makes reachable as shipped. [NCR-0101](../RECORDS/NCR/NCR-0101.md), the same install by an administrator's hand, is in v4.5.1 too, by the Owner's word at 12:52 AM EST on 12/30, "Yes i will have that fixed in 521", corrected at 12:53 AM, "451 sorry".
