# WO-0022 HRConvert2 v4.5.0: what reading it by hand found, & what v4.4.9 left

**ID:** WO-0022
**Status:** READY
**For:** HRConvert2
**Size:** Large, in small corrections
**Waits for:** nothing
**Answers:** [NCR-0073](../RECORDS/NCR/NCR-0073.md), [NCR-0074](../RECORDS/NCR/NCR-0074.md), [NCR-0075](../RECORDS/NCR/NCR-0075.md), [NCR-0077](../RECORDS/NCR/NCR-0077.md), [NCR-0078](../RECORDS/NCR/NCR-0078.md), [NCR-0079](../RECORDS/NCR/NCR-0079.md), [NCR-0082](../RECORDS/NCR/NCR-0082.md), the records in part B, & what [WO-0018](WO-0018_AFTER_THE_THREE_HOLDS.md) left for later
**Opened:** 2026-12-23

## Why

HRConvert2's chat read v4.4.9 by hand. None of the faults it found is new, & two of them can hurt a user today: an upload can write over a file, & a scan can call a file clean that it never saw. Beside them is what v4.4.9 left, so that whoever plans the version finds all of it here.

**This version holds corrections & no feature.** It is HRConvert2's first built whole on Claude Opus 5.6, & [WI-002](../WI/WI-002_QUALIFIED_MODELS.md) gives a new model a release of its own.

## What to build

### A. From the hand inspection

| | What must be so | Record |
| :---: | :--- | :--- |
| A1 | **An upload takes the next free name,** as everything else that puts a file in a session does, & its answer names each file as it was kept. `placeSessionFile()` does the first already | NCR-0074 |
| A2 | **A file with no verdict is never called clean.** The report says that it was not scanned, & why. The line is in the Scan pipeline, which canon takes afterwards | NCR-0075 |
| A3 | **The release ships the `config.php` the Engine writes** from the templates. The comments of the eleven settings say what is so | NCR-0077 |
| A4 | A fetch is answered in one line & no page. Its box is drawn where a file is uploaded | NCR-0078 item 1 |
| A5 | A scan that is turned off is refused in words | NCR-0075 |
| A6 | The logo above the file list comes back to the same session. The tokens are never in an address | NCR-0078 item 2 |
| A7 | An upload of several files is answered for each of them | NCR-0074 |
| A8 | **A request that acts on files is refused where the tokens it sent did not verify.** The core can tell, because the pair it gets back is not the pair it sent. The kernel stays as it is. A signed in user's files do not hang on the tokens, so such a request goes on as today | NCR-0078 item 4 |
| A9 | A rename pattern is counted in characters | NCR-0078 item 5 |
| A10 | An infected file found as it is converted leaves the session, by the rule its copy goes by, & the user is told which file it was | NCR-0078 item 6 |
| A11 | A language that is not text is refused, as every other input is | NCR-0078 item 8 |
| A12 | The administrator's default interface is tried before `Default` | NCR-0078 item 9 |
| A13 | Where every visitor must sign in, a request with no sign in is refused in words | NCR-0078, its note |
| A14 | **A type an administrator turned off is refused where each operation is run,** & so is a format taken out of any list, whatever a page draws. The page draws no Archive controls where Archive is off | [NCR-0079](../RECORDS/NCR/NCR-0079.md) |

**Five more are in the Engine,** WO-0024 part 1: the time zones, the turn of the day, a file that is gone, a workflow's names & a result's default name. Canon's chat has written them, & `canon/v5.2.1-final` has them. That is the one copy of canon this version takes.

**The lines that are not so:**

- **`README.md`:** PHP 8.1. Under *Updates*, in place of *Your configuration is kept*: "Your settings are kept. A list you changed goes back to the new release's, and the update names it." **The Owner approves these words as he freezes.**
- **`ABOUT_REST_API.txt`:** a `download` request answers with each file's address, one to a line, as the document has said all along. Without it a caller cannot find what was made, so here the code follows the document. The four lines beside it say what is so.
- **`SECURITY.md` & `SECURITY.txt`:** [CLR-0001](../RECORDS/CLEARANCES/CLR-0001.md)'s cleared words, with their conditions, & nothing of the network.
- **`INSTALLATION_INSTRUCTIONS.txt` & the core's two comments** say what is so.
- **The six globals nothing reads, the Stream tab of the workflow builder, the two formats OCR's declaration leaves out & the spelling,** as the hand inspection lists them.

### B. What v4.4.9 left

| | What | Record |
| :---: | :--- | :--- |
| 1 | **The Docker check judges what `-v` says,** & libtool comes from GNU's own server. First of all, because until then somebody reads each image by hand before a tag | [NCR-0071](../RECORDS/NCR/NCR-0071.md) |
| 2 | **A container started as our documents say builds its sandbox.** Neither option they name does. Each names the options that work, says what they take away from Docker's own protection, & has the profile an Ubuntu host needs: the README, the two instructions, `SECURITY.md` & `.txt`, & `config.php`'s comment. `SYS_ADMIN` goes. With canon's sixth, WO-0024 part 1, `systempaths=unconfined` is not needed. The build's own check loads that profile on GitHub's machine, starts the image by the README's command & fails where `-v` says that the sandbox does not work | [NCR-0018](../RECORDS/NCR/NCR-0018.md) |
| 3 | A model Blender cannot write does not go to Blender's pipeline first | [NCR-0068](../RECORDS/NCR/NCR-0068.md) |
| 4 | The pictures that come out wrong, or are refused without a reason | [NCR-0061](../RECORDS/NCR/NCR-0061.md) |
| 5 | A page reloaded again before it is back stays signed in, or the document says that it does not. Take HRCloud3's correction for the first reload, if `HRC2-SignIn.js` needs it | [NCR-0066](../RECORDS/NCR/NCR-0066.md), [NCR-0045](../RECORDS/NCR/NCR-0045.md) |
| 6 | A user whose picture takes more memory than an image is allowed is told why | WO-0018 |
| 7 | *Canon's, WO-0024 part 2.* The Engine builds the Scad pipeline's sandbox, & not the pipeline | [NCR-0063](../RECORDS/NCR/NCR-0063.md) |
| 8 | Whether any conversion needs ImageMagick's HDRI, which makes each picture take four times the memory. Then an approval | WO-0018 |

### C. Canon v5.2.1

Whole, as it stands. The twelve functions leave the core, the contract maps the two lists canon's `README.txt` names, the tools go by canon's new names, & each page HRConvert2 draws itself is held to `engine-headers.txt` with `headersLacking()`, which [CAPA-0001](../RECORDS/CAPA/CAPA-0001.md) waits for. The configuration utility comes with it, [NCR-0069](../RECORDS/NCR/NCR-0069.md).

**With canon's lines for a file that is gone,** both interfaces read the line that names it, `left-out`, & show it in each language. Until they do, only the log says which file was left out.

## In which order

1. **A & B, now, on v4.4.9.** Build nothing in the twelve functions, because the sync takes them away: `verifyFile()`, `placeSessionFile()`, `findFreeOutputName()`, `getFiles()`, `extensionIsDangerous()`, `loadFilesPipeline()`, `pipelineIsOffered()`, `operationFamilyFormats()`, `metadataOperationFormats()`, `previewOperationFormats()`, `coverResolvedImageMagickPolicy()` & `resolveImageMagickConfigDir()`.
2. **The Owner freezes.** The list is closed from then on.
3. **C, & the Engine's six.** Nothing of it waits for canon's inspection.
4. **The stamps, one full test & the documents.** Then the chat's own look at the whole difference, as it proposed, & the final.

The record of the hand inspection is AUD-0004, written by the chat, & comes with this version's register entries, as [SOP-006](../SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md) has it.

## Left out

[WO-0019](WO-0019_UEFI_IMAGES_THAT_BOOT.md), bootable images for UEFI, stays an order of its own. [ASP-0015](../ASPIRATIONS/ASP-0015_RESIZE_AND_KEEP_THE_FORMAT.md) is a feature, & waits for the version after.

## Tests, including the ones that must fail

- **Each item of A:** a check that fails on v4.4.9. For A1, A2, A7, A8 & A10 it is in the end to end test, which does what a person does, [CAPA-0005](../RECORDS/CAPA/CAPA-0005.md).
- **A3:** a check that fails where the shipped `config.php` & the one the Engine writes differ.
- **A4:** a check that every input the core acts on is in the list of requests that are answered without a page.
- **B, item 1:** the smoke test fails on an image without FFMPEG, & on one whose every command refuses.
- **B, items 3 to 6:** a check of each, seen to fail on v4.4.9.

## Done means

Each item has shipped, or has an order of its own, & its record is closed.

2026-12-23, recorded by the Quality Manager. **Written again,** with the hand inspection's findings sorted. Part B is the order as it stood this morning, with its numbers, & its item 7 went to canon.

2026-12-23, recorded by the Quality Manager. **The version is v4.5.0,** & not v4.4.10, by the Owner: "we've never done a pin like that 4.4.10 I think we should bump to 4.5.0." [SOP-005](../SOP/SOP-005_RELEASE.md) rule 1 has it for every product. What the version holds does not change.

2026-12-23, recorded by the Quality Manager. **B2 is worded again,** because the option it asked for does not work, & part C has the line for a file that is gone. Canon's five are built: `canon/v5.1.9-c2`, & its notes say how each fits. **Parts A & B are built as well,** `hrconvert2/v4.5.0-c1`, but for A13 & what B2 has now. The chat found A13 as it worked.

2026-12-23, recorded by the Quality Manager. **It waits for nothing,** by the Owner's word in [MN-0013](../MEETINGS/MN-0013.md). Part C had this version wait for canon v5.1.8's inspection, which was my doing. The sync is prepared & tested, so it goes in as this version's own copy of the Engine, marked `ur` where canon has not released it, & the chat goes on to its final. **A14 was built & kept out of this order,** as a finding to be told later. It is in it now.

2026-12-23, recorded by the Quality Manager. **The Engine it takes is `canon/v5.2.1-final`, & no other,** by the Owner's word in [MN-0013](../MEETINGS/MN-0013.md). It is the code this version is prepared with, under one number. A file of it that is canon's byte for byte is read in canon's inspection, & not again in this one's.
