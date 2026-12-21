# WO-0012 Canon's kit runs what its approvals approve

**ID:** WO-0012
**Status:** READY
**For:** Canon
**Size:** Small to Medium: two profiles & two scripts to take, six sections to settle, one document to shorten
**Answers:** NCR-0036, & SOP-008's move of the procedure
**Opened:** 2026-12-21

## Why

Canon ships 16 approved sections that are not true of its own kit, `Example/HRConvert2`, because the audits read HRConvert2's code & the kit is behind it. NCR-0036 lists each. And the procedure for approving a dependency now lives in Purple_Team, as [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), while canon's `ABOUT_DEPENDENCIES.txt` still carries the old steps.

Begun after v5.1.6, which is pushed. It touches the same document & tool as [WO-0008](WO-0008_APPROVAL_EXPIRY_AND_TIME.md), so the two are best built together.

## What to build

1. **The sandbox profiles.** In `Example/HRConvert2/convertCore.php`, `imagemagick` & `tesseract` set RequireSandbox, as HRConvert2's have since v4.3.1. Take `mat2`'s with them, which changed for the same reason.
2. **FFmpeg's build.** `ffmpeg-build.sh` & `ffmpeg-build2.sh` are HRConvert2's v4.3.1, which fetch one pinned commit & check it.
3. **The other six sections,** in the Model & Ebook records. Where the version takes HRConvert2's Model pipeline ([WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md)) or its Calibre, it takes their approvals with `--fill`. Where it does not, those sections read NOT YET AUDITED, because the approval was never given for what canon runs. Say which in the status notes: taking an approval out is the Owner's to accept.
4. **`ABOUT_DEPENDENCIES.txt`** keeps the manifest, the record's format, the commands & what the Engine does with a lapse. *Adopting*, *Owning*, *Removing* & *Auditing* give way to a short section that names SOP-008 & where to find it. The records' headers keep naming this document, so no record is rewritten for it.
5. **The register's scope lines** for canon change with 1 to 3, by a pull request to Purple_Team, which the Quality Manager reads.

6. **An answer for the Owner, in the status notes: can everything we fetch ourselves be pinned?** SOP-008 lets an approval say "or later" only for a package from the distribution's own signed archive. Today the manifest takes the newest Python 3.14, pip & NumPy on the day of the install. Say what pinning each by version & hash would cost, on x86_64, on arm64 & on 32 bit arm, where PyPI has no NumPy wheel. Weigh the other side as well: a pin means a security fix in one of them reaches a user only with our next release. The Owner decides the rule again on that answer.

7. **What v5.1.6's inspection left for canon,** in [REL-HRProprietary-v5.1.6](../RECORDS/RELEASES/REL-HRProprietary-v5.1.6.md): finding 2, a sentence of `ABOUT_THE_GATE.txt` that is HRConvert2's & not canon's; finding 3, what `test_sandbox_root-cli.php` needs of its host, in the tests' `README.txt`; & finding 1, two stamps. **The Example's contract, `app-engine-config.php`, & its `convertCore.php` each take this release's number,** by the Owner's word of 12/12 & 12/21, whether or not another item changes the contract.

## Tests, including the ones that must fail

- `python3 TOOLS/approval_check.py HRProprietary <tree>` prints 0 `OUTSIDE` & 0 `FAIL`.
- Take RequireSandbox out of `imagemagick` again, & put the old `ffmpeg-build2.sh` back, each in a scratch copy. Each must `FAIL`, by name.
- On a host where no sandbox can be built, with `--Require Sandbox--` FALSE, the Example refuses to run ImageMagick & Tesseract, & says why. The base runs them.
- Every suite canon runs passes as before.

## Done means

A canon release carries it, & its Inspector saw the tests above. NCR-0036 then closes.
