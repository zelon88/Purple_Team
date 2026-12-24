# WO-0009 A header that makes no hardware claim of its own

**ID:** WO-0009
**Status:** READY
**For:** Canon
**Size:** Small
**Answers:** NCR-0029
**Opened:** 2026-12-18

## Why

Every file's header block copies canon's template, `Documentation/CODING_CONVENTIONS.txt` lines 18 to 20, which names a Raspberry Pi Model B+ as the minimum hardware. NCR-0029 found no record behind that claim, & HRConvert2's own documents contradict it in part. In HRConvert2 the line is in 182 files' headers. Changing them all at once would change 14 registered tools, each of which must then be calibrated again under SOP-007, 4 of them shared with every product, & 3 Engine files that would drift from canon. A header comment should not cost a calibration round.

## What to build

1. Replace the template's two hardware lines with one that makes no claim of its own & points to the application's README, where its requirements are kept & checked. The Owner approves the words.
2. Say in the conventions that a file's header is brought up to the template when the file next changes for another reason, & that no file is changed for its header alone.

## Done means

Canon's `CODING_CONVENTIONS.txt` carries both. Each product takes it with its next copy of canon's conventions, which for HRConvert2 is NCR-0024's correction 2.

2026-12-23, recorded by the Quality Manager. It is in [WO-0021](WO-0021_CANON_NEXT.md), bite 4.

2026-12-23, recorded by the Quality Manager. **The Owner approved the words,** as canon v5.1.8's final has them: "See the application's README, where its requirements are kept & checked." His answer: "Yes that's fine". Canon's part is done once v5.2.1 is public, which has it from v5.1.8.
