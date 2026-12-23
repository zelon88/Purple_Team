# WO-0012 Canon takes HRConvert2 v4.4.8, & runs what its approvals approve

**ID:** WO-0012
**Status:** DONE
**For:** Canon
**Size:** Large
**Waits for:** nothing. HRConvert2's reconciliation kit is in Town_Archive.
**Answers:** [NCR-0036](../RECORDS/NCR/NCR-0036.md), canon's half of [WO-0007](WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md), canon's part of [NCR-0014](../RECORDS/NCR/NCR-0014.md) & [NCR-0026](../RECORDS/NCR/NCR-0026.md), & SOP-008's move of the procedure
**Opened:** 2026-12-21
**Measured against:** HRProprietary v5.1.6, `fc58f42`, & HRConvert2 v4.4.8, `12e6fa1`

## Why

Canon's library has drifted from the product it came from, & so has its kit.

- **23 of its 29 pipelines differ from HRConvert2's.** 20 of them differ by 40 lines or fewer, & 16 want one & the same change.
- **16 approved sections are not true of its kit,** `Example/HRConvert2`, because the audits read HRConvert2's code. NCR-0036 lists each. HRConvert2's own copies meet every approval, so taking them settles all 16.
- **Its Model pipeline still runs MeshLab & PyMeshLab,** whose approvals end on 01/01/2027. This is wanted before then. No product runs canon's Model pipeline, so nothing breaks for a user if it is late.

This order was opened for the approvals alone. It took in the reconciliation the same day, by the Owner's word ([MN-0009](../MEETINGS/MN-0009.md)), because the two change the same files, & apart they would be changed & inspected twice.

## What must hold

1. **What canon made its own stays canon's:** comments that name no application, the gate programs' guard, & the optional number of `exchangeSignInKey()`.
2. **HRConvert2's kit says what to take, & this order says what must be true afterwards.** Where the two differ, say so in the status notes.

**Advice, & not a condition:** take the reconciliation as a stage of its own, with its own marker in Town_Archive, whatever else the Owner puts in the version. A fault found later then has one place to look.

## What to build

1. **The library.** Each of the 23, & the shared modules, as HRConvert2 v4.4.8 has it. The change 16 of them share: a converter that ran to its end & left nothing is not asked again, as `pipelineRetryIsDue()` decides. Identify & Stream differ in comments & stamps alone.
2. **The Model pipeline without MeshLab,** HRConvert2's, with trimesh & its sandbox profile. Canon's old one is parked in `Resources/Pipelines/UNAPPROVED`, as HRConvert2 parked its own. Canon takes that folder's rule as a convention: the checkers & the approvals tool pass over it by name, & `ABOUT_PIPELINE_COMPONENTS.txt` says what a parked pipeline is.
3. **Blender & Preview:** the ModelBlender & Preview pipelines, `Shared/blender.php`, & the profile, manifest entries & error numbers they need. These may ship with the rest or later, as the Owner says. Nothing else here needs them, & the fallback in [WO-0016](WO-0016_CANON_TAKES_THE_FALLBACK.md) does.
4. **The kit runs what its approvals approve.** `Example/HRConvert2` takes HRConvert2's sandbox profiles, FFmpeg's pinned build, & its declarations of Calibre & Assimp. `imagemagick`, `tesseract` & `mat2` then set RequireSandbox.
5. **The approvals come from the register,** & need not be in HRConvert2's kit. `hrconvert2-approvals.py --refresh`, then `approval_check.py HRProprietary <tree> --fill`, as [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md) says. Canon runs several of these for the first time, so the dependency approval chat judges each of canon's uses on a candidate, by a pull request here, before the version is final.
6. **The help** HRConvert2 rebuilt at v4.4.4: `-h` as one table by section, & `--help-all`. It is all that keeps HRConvert2's `engine.php` marked `ur`. A suite of canon's takes its checks.
7. **What v5.1.6's inspection left for canon,** in [REL-HRProprietary-v5.1.6](../RECORDS/RELEASES/REL-HRProprietary-v5.1.6.md): finding 2, a sentence of `ABOUT_THE_GATE.txt` that is HRConvert2's & not canon's, which the new Model pipeline changes anyway; finding 3, what `test_sandbox_root-cli.php` needs of its host, in the tests' `README.txt`; & finding 1, two stamps. **The Example's contract, `app-engine-config.php`, & its `convertCore.php` each take this release's number,** by the Owner's word of 12/12 & 12/21, whether or not another item changes the contract.
8. **Small things in the same files:**
   - NCR-0026: a new `ENGINE_CHANGELOG.txt` entry naming GHSA-m3wr-pvgw-v8p9 & v5.1.1, & the account of it in `ABOUT_AUTHENTICATION.txt`. HRConvert2's v4.4.4 record offers the paragraph.
   - NCR-0014: a check in `test_userkeys-cli.php` that an administrator's new password ends every sign in made with the old one.
   - HRConvert2 v4.4.8's two checks of a pass in the same suite, & its two paragraphs on a proxy that holds an upload.
   - Error 13013 in `ERROR_DESCRIPTIONS.txt`, for a server that cannot create a rar archive: say that RARLAB allows 40 days of trial use, & that whoever keeps RAR longer needs a licence from RARLAB. The same entry says Debian & Ubuntu do not package RAR. Both do, in non-free & in multiverse. ([WO-0006](WO-0006_RAR_DECISION.md))
9. **`ABOUT_DEPENDENCIES.txt`** keeps the manifest, the record's format, the commands & what the Engine does with a lapse. *Adopting*, *Owning*, *Removing* & *Auditing* give way to a short section that names SOP-008 & where to find it. The records' headers keep naming this document, so no record is rewritten for it.
10. **An answer for the Owner, in the status notes: can everything we fetch ourselves be pinned?** SOP-008 lets an approval say "or later" only for a package from the distribution's own signed archive. Today the manifest takes the newest Python 3.14, pip & NumPy on the day of the install. Say what pinning each by version & hash would cost, on x86_64, on arm64 & on 32 bit arm, where PyPI has no NumPy wheel. Weigh the other side as well: a pin means a security fix in one of them reaches a user only with our next release. The Owner decides the rule again on that answer.
11. **Nothing HRConvert2 left for canon is dropped.** Its reconciliation record has a section on what it saw & left for the Engine's maintainer in v4.4.4, v4.4.6 & v4.4.7. The status notes say what becomes of each. The lost event is WO-0016's.

## Tests, including the ones that must fail

Each fault is planted in a scratch copy.

- `python3 TOOLS/approval_check.py HRProprietary <tree>` prints 0 `OUTSIDE` & 0 `FAIL`. With RequireSandbox taken out of `imagemagick`, & with the old `ffmpeg-build2.sh` put back, it prints `FAIL`, by name.
- On a host where no sandbox can be built, with `--Require Sandbox--` FALSE, the Example refuses to run ImageMagick & Tesseract, & says why. The base runs them.
- A suite hands a pipeline a converter that ends & leaves nothing, & sees it asked once. With the old loop put back, it is asked `--File Operation Retry Count--` times, & the suite fails.
- Nothing outside `UNAPPROVED` names MeshLab or PyMeshLab as a dependency. A contract that names the parked pipeline does not load it.
- With the Generation left alone in the password branch of `changeAccountByAdministrator()`, `test_userkeys-cli.php` fails.
- Every suite canon runs passes as before.

## Done means

A canon release carries it, & its Inspector saw the tests above. NCR-0036 & NCR-0026 close, canon's part of NCR-0014 is met, & so is its half of WO-0007. [WO-0014](WO-0014_HRDYNO.md) then has what it starts from.

2026-12-23, recorded by the Quality Manager. **Done.** HRProprietary v5.1.7 is public with it, #27, & its inspection saw the tests. NCR-0026 & NCR-0036 are closed, & canon's parts of NCR-0014 & WO-0007 are met.
