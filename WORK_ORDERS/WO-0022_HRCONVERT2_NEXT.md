# WO-0022 HRConvert2's next version: what v4.4.9 left

**ID:** WO-0022
**Status:** READY
**For:** HRConvert2
**Size:** Medium
**Waits for:** nothing. A canon sync, where the Owner wants one with it, waits for [WO-0021](WO-0021_CANON_NEXT.md).
**Answers:** the records below, & what [WO-0018](WO-0018_AFTER_THE_THREE_HOLDS.md) left for later
**Opened:** 2026-12-23

## Why

A correction kept only in a note is missed ([NCR-0048](../RECORDS/NCR/NCR-0048.md)). This holds each one that names HRConvert2 & has no order of its own, so that whoever plans the version finds them in one place. What goes in is the Owner's.

## What to build

| | What | Record |
| :---: | :--- | :--- |
| 1 | **The Docker check judges what `-v` says,** & libtool comes from GNU's own server. First, because until then somebody reads each image by hand before a tag | [NCR-0071](../RECORDS/NCR/NCR-0071.md) |
| 2 | `config.php`'s comment on `--Require Sandbox On Docker--` asks for what the README & the instructions ask for, `--cap-add SYS_ADMIN`. Tried on a fresh container | [NCR-0018](../RECORDS/NCR/NCR-0018.md) |
| 3 | A model Blender cannot write does not go to Blender's pipeline first | [NCR-0068](../RECORDS/NCR/NCR-0068.md) |
| 4 | The pictures that come out wrong, or are refused without a reason | [NCR-0061](../RECORDS/NCR/NCR-0061.md) |
| 5 | A page reloaded again before it is back stays signed in, or the document says that it does not. Take HRCloud3's correction for the first reload, if `HRC2-SignIn.js` needs it | [NCR-0066](../RECORDS/NCR/NCR-0066.md), [NCR-0045](../RECORDS/NCR/NCR-0045.md) |
| 6 | A user whose picture takes more memory than an image is allowed is told why | WO-0018 |
| 7 | The Engine builds the Scad pipeline's sandbox, & not the pipeline | WO-0018 |
| 8 | Whether any conversion needs ImageMagick's HDRI, which makes each picture take four times the memory. Then an approval | WO-0018 |

[WO-0019](WO-0019_UEFI_IMAGES_THAT_BOOT.md), bootable images for UEFI, stays an order of its own.

## Tests, including the ones that must fail

- **Item 1:** the smoke test fails on an image without FFMPEG, & on one whose every command refuses.
- **Items 3 to 6:** a check of each, seen to fail on v4.4.9.

## Done means

Each item has shipped, or has an order of its own, & its record is closed.
