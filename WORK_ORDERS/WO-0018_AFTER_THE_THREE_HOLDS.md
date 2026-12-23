# WO-0018 What the three holds of December 22nd ask for, & who writes it

**ID:** WO-0018
**Status:** DONE
**For:** HRConvert2, Canon, HRCloud3 & the dependency approval chat. The Quality Manager's part is at the end.
**Size:** Medium for HRConvert2 & Canon, Small to Medium for HRCloud3
**Waits for:** nothing, to begin. HRConvert2 & Canon each take the other's part before their new finals.
**Answers:** [HOLD-0007](../RECORDS/HOLDS/HOLD-0007.md), [HOLD-0008](../RECORDS/HOLDS/HOLD-0008.md), [HOLD-0009](../RECORDS/HOLDS/HOLD-0009.md), & the records each names
**Opened:** 2026-12-22

## Why

HRCloud3 v1.1.6, HRConvert2 v4.4.9 & HRProprietary v5.1.7 were each held on the same night. Two of them share most of what holds them, because they run the same pipelines & the same Engine. [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) has each item go to one chat, so this order says which.

It also carries what the inspections leave for later. A correction kept only in a note was missed twice ([NCR-0048](../RECORDS/NCR/NCR-0048.md)).

**The holds say what releases each version, & this order changes none of it.** What is not a hold's ground goes into these versions or later ones, as the Owner decides.

## What to build

**The pipelines, the build scripts & the manifest are written by HRConvert2's chat. The Engine is written by Canon's.** Each then takes the other's lines.

| # | What | Record | Written by | Taken by |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **Every page of a PDF,** from OCR & from the Image pipeline, on a server that keeps ImageMagick 7.1.2-36 as well | HOLD-0008 & HOLD-0009, ground 1. [NCR-0046](../RECORDS/NCR/NCR-0046.md) | HRConvert2 | Canon |
| 2 | ImageMagick 7.1.2-38 is what the script builds, once it is approved | The same | HRConvert2 | Canon, the script byte for byte |
| 3 | Ghostscript is declared for Images & OCR, & approved | [NCR-0047](../RECORDS/NCR/NCR-0047.md) | HRConvert2 | Canon |
| 4 | Each file of an OCR request comes back as itself | HOLD-0008, ground 2 | HRConvert2 | Canon, with the pipeline |
| 5 | No page of an earlier PDF | HOLD-0008, ground 3, & HOLD-0009, ground 2. [NCR-0051](../RECORDS/NCR/NCR-0051.md) | HRConvert2 | Canon |
| 6 | The README's supply chain bullet | HOLD-0008, ground 4. [NCR-0029](../RECORDS/NCR/NCR-0029.md) | HRConvert2 | – |
| 7 | The egress script's execute bit, & two headers the notes' stamps table leaves out | REL-HRConvert2-v4.4.9, findings 5 & 7. [NCR-0011](../RECORDS/NCR/NCR-0011.md) | HRConvert2 | – |
| 8 | A wrong password takes as long to refuse for an account as for a username no account has | HOLD-0009, ground 3 | Canon | – |
| 9 | The two documents that date v5.1.1's corrections to v5.1.7, the other marks, the rule & the check | HOLD-0009, ground 4. [NCR-0052](../RECORDS/NCR/NCR-0052.md) | Canon | – |
| 10 | `-u` keeps an array setting written on several lines, or names it. It names a retired setting that had been changed | [NCR-0043](../RECORDS/NCR/NCR-0043.md), & REL-HRProprietary-v5.1.7, finding 10 | Canon | HRConvert2 |
| 11 | README.txt, the small slips, the three gates of `hrconvert2-messages-cli.php`, & test_listener's setting | REL-HRProprietary-v5.1.7, findings 6 to 9. [NCR-0053](../RECORDS/NCR/NCR-0053.md), items 2 & 3 | Canon | – |
| 12 | A write over a file on a network share | HOLD-0007, ground 1. [NCR-0041](../RECORDS/NCR/NCR-0041.md) | HRCloud3 | – |
| 13 | What the documents say of `-u` | HOLD-0007, ground 2. [NCR-0042](../RECORDS/NCR/NCR-0042.md) | HRCloud3 | – |
| 14 | Notes keeps its promise in three more cases | HOLD-0007, ground 3 | HRCloud3 | – |
| 15 | A reload never signs a user out | HOLD-0007, ground 4. [NCR-0045](../RECORDS/NCR/NCR-0045.md) | HRCloud3 | – |
| 16 | A check for two promises, the browser check's two races, a return value & a README line | REL-HRCloud3-v1.1.6, findings 6 to 9 | HRCloud3 | – |

**Item 1, as the Quality Manager measured it.** With the pipelines' own policy, on both versions:

| Asked of ImageMagick | 7.1.2-36 | 7.1.2-38 |
| :--- | :--- | :--- |
| A PDF of 3 or 11 pages, whole or as a range | 1 page | Every page |
| The same, each page by its number, `[0]`, `[1]` & on | Every page, in order | Every page, in order |
| A PDF of 130 or 200 pages, each by its number, in one command | **128 pages, & exit status 0** | **128 pages, & exit status 0** |

So a page asked for by its number comes on either version, & an exit status never says that all of them did. **Count the PDF's pages first, & compare what came with that.** Both products carry tools that count them.

**Canon's OCR.** Canon's OCR pipeline & HRConvert2's correct NCR-0040 in lines of their own. Both change again for items 1 & 5, so Canon takes HRConvert2's pipeline whole, & [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md) item 5 is done for OCR. Where T-HRPROPRIETARY-034 does not pass on it as it is, the status notes say which check & why.

## Later versions

- **Canon:** `-u` updates an application that ships no `config.php`, & keeps every setting & library it has. That is NCR-0042's other way, & HRCloud3's documents can promise `-u` again once it ships.
- **Canon:** HRCloud3 v1.1.6's Storage Core, which corrects both losses on an SMB share that [NCR-0041](../RECORDS/NCR/NCR-0041.md) has.
- **HRConvert2:** `HRC2-SignIn.js` trades a key by the steps NCR-0045 describes. Try them there, & take HRCloud3's correction if a reload signs a user out.
- **HRConvert2:** the pictures that come out wrong or are refused, [NCR-0061](../RECORDS/NCR/NCR-0061.md).
- **HRConvert2:** bootable images for UEFI, [WO-0019](WO-0019_UEFI_IMAGES_THAT_BOOT.md). Those for BIOS are in v4.4.9.
- **HRConvert2:** a user whose picture takes more memory than an image is allowed is told *Conversion Failed!* & no more. The log has the reason. Tell the user as well.
- **HRConvert2:** the Scad pipeline's sandbox is built by the Engine, & not by the pipeline, [NCR-0063](../RECORDS/NCR/NCR-0063.md).
- **HRConvert2, & then an approval:** `build-imagemagick-v7.sh` builds ImageMagick with HDRI, so each picture takes four times the memory it would without. Try whether any conversion needs it.

## For the Quality Manager

1. SOP-005 & SOP-008 ask for a correction, & for an audit, to be shown with the dependency the product builds. SOP-008 asks what programs a dependency runs itself. NCR-0053 item 1, & NCR-0047 correction 3. **Done** by the Owner's merge of *Three rules from the holds*.
2. A note that names the version a correction will come in goes into a work order the same day. NCR-0048. **Done** by the same merge.
3. `TOOLS/drift_manifest.txt` follows the tools' new names, once v5.1.7 is public. NCR-0053 item 4.
4. A changed copy of an Engine file that is changed again before the next canon sync needs a stamp of its own. That is SOP-005 rule 6, the Owner's. [NCR-0044](../RECORDS/NCR/NCR-0044.md).
5. `TOOLS/approval_check.py` fails a release that still builds what an older approval covers, though that approval is in date.

## Tests, including the ones that must fail

Each hold & each record names its own, & which version it must fail on. Beside those, for item 1: a PDF of 127, 128 & 130 pages, through both pipelines.

## Done means

The three versions are public, each with its hold released, & every later item is done or has an order of its own.

2026-12-23, recorded by the Quality Manager. HRConvert2 v4.4.9 is public, #189. Canon v5.1.7 & HRCloud3 v1.1.6 have their release pull requests open.

2026-12-23, recorded by the Quality Manager. **Done.** The three versions are public, each with its hold released. What this order kept for later is in an order: canon's in [WO-0021](WO-0021_CANON_NEXT.md), HRConvert2's in [WO-0022](WO-0022_HRCONVERT2_NEXT.md) & [WO-0019](WO-0019_UEFI_IMAGES_THAT_BOOT.md), & HRCloud3's in [WO-0023](WO-0023_HRCLOUD3_NEXT.md). Of the Quality Manager's part, items 1 to 3 are done. Item 4 is [NCR-0044](../RECORDS/NCR/NCR-0044.md), the Owner's. Item 5 is still to do, & is in no product's way.
