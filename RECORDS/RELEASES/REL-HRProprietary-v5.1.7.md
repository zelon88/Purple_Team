# REL-HRProprietary-v5.1.7

**ID:** REL-HRProprietary-v5.1.7
**Product:** HRProprietary (canon Engine kit) v5.1.7: convention 22 checked, by WO-0001; HRConvert2 v4.4.8's library, help & Engine changes, a Model pipeline without MeshLab, & Blender & Preview, by WO-0012; HRCloud3 v1.1.1 to v1.1.5's changes to the Engine, with the App Core; the shared tools under the Engine's names, by ASP-0005; LibreOffice never unsandboxed; Python, pip & NumPy pinned; 64 bit alone; NCR-0037, 0038 & 0040's corrections; & four new suites
**Engine:** v5.1.7, canon, stamped plainly. The kernel & `engine.php` take v5.1.7. The Pipeline, Gate, Event & Email Cores are unchanged.
**Result:** HOLD, [HOLD-0009](../HOLDS/HOLD-0009.md)
**Inspected:** 2026-12-22, from 02:17 to 04:00 EST
**Inspector:** Claude Opus 5.6 (`claude-opus-5-6`) at maximum effort, as the Owner stated in the hand-off, in one session in the Claude app. The session's context was summarized once & its worker restarted once, at 03:26, & the work went on each time from its log. No subagent was used.
**Built by:** Claude Opus 5.5 at maximum effort, in one session, the Canon chat, from the status notes.
**Scope:** Patch by its number, & far more by what it carries: it changes the kernel, the sandbox's rules, accounts, storage & encryption. So WI-003's last row applies: every step, & every suite on both assemblies, from the final & from the base, & from an installation upgraded from the v5.1.6 tag.
**Linked:** [HOLD-0009](../HOLDS/HOLD-0009.md), [Purple_Team #102](https://github.com/zelon88/Purple_Team/pull/102), [TR-HRProprietary](../../REGISTERS/TOOLS/TR-HRProprietary.md), [NCR-0051](../NCR/NCR-0051.md), [NCR-0052](../NCR/NCR-0052.md), [NCR-0053](../NCR/NCR-0053.md), [NCR-0040](../NCR/NCR-0040.md), [NCR-0037](../NCR/NCR-0037.md), [NCR-0036](../NCR/NCR-0036.md), [NCR-0038](../NCR/NCR-0038.md), [NCR-0026](../NCR/NCR-0026.md), [NCR-0014](../NCR/NCR-0014.md), [CLR-0004](../CLEARANCES/CLR-0004.md), [CAPA-0002](../CAPA/CAPA-0002.md), [WO-0001](../../WORK_ORDERS/WO-0001_CONVENTION_22_CHECK.md), [WO-0012](../../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md), [REL-HRProprietary-v5.1.6](REL-HRProprietary-v5.1.6.md)

## Received

- **The delivery,** in Town_Archive, read with `git ls-remote` at 02:18 EST & again at 03:38:
  - `canon/v5.1.7-final` at `c003eb555bdba5a7a0d1b45bdd1ea67b689b04a1`, git tree `ba0105ef973b915563bf4695e5d8502272450cf2`, & `canon/v5.1.7` with it, as the notes name them.
  - The eight candidates, `canon/v5.1.7-c1` to `-c8`, each at the commit & tree the notes' table gives. The final is candidate 8 with two documents changed, 15 lines added & 5 removed.
  - The base, `canon/master`, at `e8447473a1a8df42cecc884c187c1a067f6470c7`, git tree `1fb43ca477b0f365f875faf1d3c7e0b3fa5be229`. That is the tree of HRProprietary's `main`, `fc58f42`, & of the v5.1.6 tag.
- **The trees,** each a `git -c tar.umask=022 archive` unpacked by root:
  - The final: SHA-256 `c09a9b75daedfa65d2a7e30a775688054fa59fbb44aa626e5d8acde672114696`. 375 files & 69 folders, 9 files mode 755, nothing group or other writable, no link.
  - The base: SHA-256 `86e4c0ad18a045fc5772254e4b2c424140c9a6bff5bb34db3781f18501a00e41`. 331 files & 63 folders.
  - Over the base the final changes 174 files & adds 44, & no mode. Nothing in `.github` changes. 20,125 lines added & 7,776 removed.
- **The three documents:** 19 entries in `ENGINE_CHANGELOG.txt`; canon's notes in `DEVELOPMENT_NOTES.txt`, & the two applications' own records, `ENGINE_RECONCILIATION_HRCONVERT2.txt` & `ENGINE_RECONCILIATION_HRCLOUD3.txt`, byte for byte as each released it; & the status notes, `STATUS.md`, written at 2:25 AM EST, with Evidence. The brief SOP-005 asks of a version that changes a security control is present, & private.
- **The stamps** & the rule behind each, in the notes' *Stamps, by SOP-005*. See *Traceability*.
- **The tools:** Purple_Team #102, open at `b2dc395`, registers 21 copies, each PENDING & named by its blob & SHA-256 in the delivery. Each matches. The other 14 are the same blob at `85ba8d5` & in the final. All 21 are calibrated here.
- **The hand-off:** the Quality Manager's prompt, in Town_Archive, & the Owner's message, which filled its three blanks.

## The hand-off's blanks, as the Owner filled them

In one message, at the start.

- **Model & effort:** "You are Claude Opus 5.6 on maximum effort." That is qualified for HRProprietary by WI-002. The session cannot read its own effort, or whether the app switched its model, so both are as stated.
- **Open embargoes:** answered privately. See *Embargo read*.
- **A tag:** "I mean to tag v5.1.7." Step 8 was done.
- **One thing was added while the inspection went on.** At 3:05 AM the Quality Manager wrote, in Town_Archive, that the ImageMagick the Example builds is known to read one page of a PDF, & asked for it to be confirmed in this tree & named here. The Inspector read that at 03:38, on looking again at where things stand. Finding 1.

## Where things stand

Read from the repositories at 02:18, 02:46, 03:38 & 04:00 EST, the last just before the push.

- **HRProprietary:** `main` is `fc58f42`, v5.1.6, whose tree is the base's, & tagged so. Nothing of v5.1.7 is pushed.
- **HRConvert2:** `master` is `12e6fa1`, tagged v4.4.8. **HRCloud3:** `32d0d3d`, tagged v1.1.5. Those are the commits v5.1.7 takes from. HRProtect `a1b36f7` & ScanCore `d096c62` did not move.
- **Purple_Team:** `main` is `1c0f2d8`. #99, #100 & #102 are open, the last at `b2dc395`, & this record is built on it.
- **Town_Archive:** the delivery's branches did not move.
- **No hold was open** on HRProprietary before this one.

## The host & the arrangement

- **The machine:** an Anthropic cloud workspace, & not the Owner's. Ubuntu 24.04.5 LTS, kernel 6.18.44, two processors & 7 GiB, no systemd as its first process & no AppArmor. PHP 8.3.6, bubblewrap 0.9.0-1ubuntu0.3 & Python 3.13.18.
- **So NCR-0034's arrangement could not be tried.** `test_sandbox_root-cli.php` passed 8 of 8 on each assembly by its own command, because nothing here restricts a user namespace. REL-HRProprietary-v5.1.6 has it on a host that does.
- **Packages installed for the inspection,** from Ubuntu's archive: bubblewrap; Ghostscript 10.02.1 & Blender 4.0.2; Apache 2.4.58 with PHP's module, FPM & CGI; & 7-Zip 23.01, each with what it needs. Apache's moved PHP from build `ubuntu0.24.04.14` to `.15`. The suites on the four assemblies ran on the first, & the calibrations, the upgrade & its suites on the second.
- **What needed more of a host** ran in a throwaway layer over this one, gone when it closed: the documented 3D Scenes install, & the build of ImageMagick.

## Gates, as re-run by the Inspector

Each by its registered command, on assemblies T-HRPROPRIETARY-010 made from the final & from the base.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `engine-check.py`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-002 `engine-check.sh`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-003 `engine-doccheck.py`, Example | 2 findings: a setting of HRConvert2's, named by Blender's approval 2 at line 128 of the ModelBlender & Preview records. The register's words, & the Quality Manager's. The base has none | The same 2 | ✓ |
| T-HRPROPRIETARY-003, Starter | 35 findings, those 2 & 33 for HRConvert2 functions the Starter does not carry. The base has 38 | 35 | ✓ |
| T-HRPROPRIETARY-004 `engine-messages-cli.php`, Example | Every check passed. 802 warnings, 439 errors & 810 documented warnings, where the base has 766, 415 & 774 | Passed | ✓ |
| T-HRPROPRIETARY-004, Starter | Every check passed. 774, 381 & 779, where the base has 739, 358 & 744 | Passed | ✓ |
| T-HRPROPRIETARY-005 `engine-approvals.py --check` | 139 findings on the Example, 83 `OFFPOLICY` & 56 `UNAUDITED`, & 64 on the Starter, 32 & 32. The base has 134 & 67 | 139 & 64 | ✓ |
| `approval_check.py HRProprietary`, from `1c0f2d8` | 83 OK, 0 BEHIND, 0 OUTSIDE, 56 OPEN & 0 FAIL, on each assembly & on the kit. The base has 17 FAIL | The same | ✓ |
| `--build --pins`, installed in T-HRPROPRIETARY-009 | Example: 67 pins, 64 match, 2 cannot be built & 1 is set by hand, exit `1`, where the base has 64 & 61. Starter: 21 pins, 19 match, exit `0` | The same | ✓ |

- **The old names.** Each of the shared tools, run by its old name & by its new one, gave the same output & exit status.
- `engine-check.py` & `engine-check.sh` first reported a stray folder on the Example, which a script of the Inspector's own had left in the scratch tree. Without it the tree is a fresh assembly's, & both pass.

## Suites, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, & test_starter, test_sandbox_root & test_listener inside T-HRPROPRIETARY-009, each by its registered command. **The final: 24 suites & 2,371 checks from the Example, 25 & 2,386 from the Starter, every one passed,** as the Evidence has it. *Upgraded* is the installation step 8 upgraded from the v5.1.6 tag.

| Suite | Final, Example / Starter | Base, Example / Starter | Upgraded | Matches Evidence |
| :--- | ---: | ---: | ---: | :---: |
| T-HRPROPRIETARY-011 test_events | 440 / 440 | 440 / 440 | 440 | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 / 27 | 27 / 27 | 27 | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 / 17 | 17 / 17 | 17 | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 185 / 179, & 187 / 181 with v4.3.1 named | 170 / 170, & 172 | 185 | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 / 11 | 11 / 11 | 11 | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 / 72 | 72 / 72 | 72 | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 / 201 | 201 / 201 | 201 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 / 176 | 176 / 176 | 176 | ✓ |
| T-HRPROPRIETARY-019 test_starter | 41, the Starter's | 36 | Not applicable | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 / 50 | 50 / 50 | 50 | ✓ |
| T-HRPROPRIETARY-021 test_depends | 99 / 96 | 97 / 94 | 99 | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 / 102 | 102 / 102 | 102 | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 / 149 | 149 / 149 | 149 | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 / 34 | 34 / 34 | 34 | ✓ |
| T-HRPROPRIETARY-025 test_pages | 67 / 67 | 54 / 54 | 67 | ✓ |
| T-HRPROPRIETARY-026 test_storage | 255 / 255 | 237 / 237 | 255 | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 115 / 115 | 94 / 94 | 115 | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 95 / 95 | 83 / 83 | 95 | ✓ |
| T-HRPROPRIETARY-029 test_limits | 37 / 34 | 31 / 31 | 37 | ✓ |
| T-HRPROPRIETARY-030 test_gate_programs | 44 / 44 | 45 / 45 | 44 | ✓ |
| T-HRPROPRIETARY-031 test_sandbox_root | 8 / 8 | 8 / 8 | 8 | ✓ |
| T-HRPROPRIETARY-032 test_administration | 60 / 60 | Not in the base | 60 | ✓ |
| T-HRPROPRIETARY-033 test_apps | 80 / 80 | Not in the base | 80 | ✓ |
| T-HRPROPRIETARY-034 test_pipeline_output | 32 / 32 | Not in the base | 32 | ✓ |
| T-HRPROPRIETARY-035 test_listener | 15 / 1 | Not in the base | 13 of 15, & 15 with one setting as shipped | ✓ |

- **test_listener on the upgraded installation.** 4.1 & 4.2 failed because the Inspector, as its administrator, had set `--Core Manager Subprocess Poll Interval--` to 1. The failure follows the setting: the release fails the same two with it at 1, & the upgraded installation passes 15 with it back at 5. At 1 the listener lets a silent connection go sooner & answers the job, which is better, & not what the suite expects. Finding 9, the suite's.

## Calibration under SOP-007

Each of the 21 copies passed on the tested tree, failed on a planted fault & passed again once it was put back. Each fault was planted in a scratch copy of its own, which differed from the assembly by that fault alone. Every fault the notes declare for these copies was planted, one at a time, & at least one of the Inspector's own for each copy.

**CALIBRATED on 2026-12-22, expiring 2028-01-01:** T-HRPROPRIETARY-001 to 005, 011, 014, 019, 021, 022, 024 to 030 & 032 to 035, for the blobs #102 names. What each failed is in its entry, in this pull request, which carries #102's commits unchanged.

- **Limits found by planting,** & written into the entries: the two checkers' `sandbox` check passes `\exec(` & the fixed phrase with no reason, & neither is in the tree; `engine-check.sh` passes a command written over after `sandboxCommand()` made it; `engine-approvals.py --check` does not compare a record's facts; & test_storage holds none of three refusals of the write action.
- **Each declared fault failed what the notes say it fails,** but one: test_kernel's fault in the kernel is the Inspector's own version of theirs, & failed 4 where theirs failed 10. v5.1.6's two managers put back, one at a time, failed 2 & 4 of 15, which NCR-0037's closure asks to see.
- The exact edits went to the Owner privately.

## A PDF through the ImageMagick the Example builds

The Evidence names no converter that ran, & a stand-in writes each output in the suites. So the pipelines were run with the programs themselves: the Example installed, asked over HTTP, as the web server's account, in the Engine's sandbox, with Tesseract 5.3.4, pdftotext 24.02.0 & Ghostscript 10.02.1.

ImageMagick 7.1.2-36, commit `dcec873`, was built by the Example's own `build-imagemagick-v7.sh`, which reported it pinned, hardened & with its secure policy.

| Asked for | v5.1.7, ImageMagick 7.1.2-36 | v5.1.6, the same ImageMagick | v5.1.7, an ImageMagick that reads every page |
| :--- | :--- | :--- | :--- |
| OCR of a scan of 3 pages, automatic | Page 1 | Blank pages, by NCR-0040 | Pages 1 to 3, in order |
| OCR of a scan of 11, automatic | Page 1 | Blank pages | Pages 1 to 11, in order |
| OCR of either, advanced | Page 1 | Page 1 | Every page, in order |
| A PDF of 3 pages to tif, tiff & gif | 1 page each | 1 page each | 3 pages each |
| Two scans of one name in one session | Each its own page 1 | Blank, or its own page 1 | Mixed, [NCR-0051](../NCR/NCR-0051.md) |

- **Each was called a success,** & neither the answer nor the log says that a page is missing. Finding 1.
- **HRConvert2 v4.4.8 builds the same commit,** & gave what v5.1.6 gave in the first four rows. It is public.
- **The last column's ImageMagick is 6.9.12-98,** Ubuntu's, answering as `magick`. It shows that both pipelines' own code is right for one PDF, & OCR's wrong for a second of the same name. Finding 2.
- **An installed 7.1.2-36 counts as current.** `--check-depends` reads it as `7.1` & says `ok`, whatever the script builds next.

## 3D Scenes on a host without NumPy, & no sandbox

- **HOLD-0005 item 1, in canon's copy.** On this Ubuntu 24.04.5 with Blender 4.0.2 & no `python3-numpy`, v5.1.7's `--check-depends` says NumPy is `absent` & `numpy is not importable: No module named 'numpy'`. The documented `--install-depends --subsystem="3D Scenes"` installs `python3-numpy` 1:1.26.4+ds-6ubuntu1 & says so, & NumPy reads `ok`. A glb & an fbx, refused before it, are converted after it, & a glb is drawn by both renderers.
- **WO-0012's second test, asked over HTTP.** Where no sandbox can be built & `--Require Sandbox--` is FALSE, v5.1.6 converts a picture with ImageMagick & reads one with Tesseract. v5.1.7 refuses both, & its log names the profile that is never run without one.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: the newest is v5.1.6 at `fc58f42`, which is also the previous version, so one route covers both orders. The Example updates from HRConvert2's repository, so, as for v5.1.6, the Inspector made the nearest installation.

1. **v5.1.6 installed** from its tag inside T-HRPROPRIETARY-009, with `--config --repair` & `-fp`, & its listener started. Seven settings were changed: accounts & updates on, `$SignInAttemptLimit` 50, `$UpdateConnectionTimeout` 900, `$CoreManagerSubprocessPollInterval` 1, & two that v5.1.7 takes out, `$LaTeXConversionTimeout` 45 & `$UsePyMeshLab` FALSE. Three accounts were made at the command line, an administrator, a disabled one & a user.
2. **Upgraded on `'latest'`** by its own `-u`, with no target. A curl stand-in of the Inspector's answered GitHub's API with v5.1.7 & then the tag's tarball, & was asked for nothing else outward. The package is the final's Example with the `config.php` its own `--config --repair` writes, packed as GitHub packs a tag: 366 files, SHA-256 `40ec4a8fa5c5b328ea8a9bba0041dd809651967f06d8b610ed2e6d8d32163cf7`.
3. **It reported** `Updated to v5.1.7.` & `5 configuration setting(s) were carried over.`, named six lists of formats as reset to the new defaults, kept the previous installation in `Last-Installed-Version`, & exited `0`. **It said nothing of the two retired settings, which an administrator had changed.** Finding 10.
4. **Accounts & data survived.** No file in the data location was lost, & the accounts are the same. The administrator & the user signed in with the passwords v5.1.6 had hashed, a wrong one was refused, & the disabled account was told so. An account added afterwards signed in.
5. **The upgraded installation is the release,** byte for byte, but its `config.php`, & nothing in it is group or other writable. v5.1.6's managers were still running & a job under them succeeded. After `-k` & `-l`, v5.1.7's took one.
6. **Every gate & suite passes from it,** as the table above has it, with the one setting said there.

The route rests on the Inspector's stand-in & package, registered nowhere, so it is a reading (NCR-0016 item 7). The registered suites run on the upgraded installation count.

## Traceability

- **Every file is accounted for:** each of the 218 is under one of the CHANGELOG's 19 entries, or explained in the notes. `--readme` & `--refresh`, run in a copy of the final's Example, change no file.
- **Every CHANGELOG line matches a change,** & two do not hold in use: "OCR reads every page of a scanned PDF, in order", by findings 1 & 2, & "ABOUT_AUTHENTICATION.txt gives the account", which finding 4's line contradicts.
- **Against the sources, as pushed:**
  - At candidate 2 each pipeline taken from HRConvert2 v4.4.8 is its code token for token, but for the guards' names, two declarations the notes explain & marks. What v5.1.7 changes in any of them after that is canon's own, & is under its own CHANGELOG entry. HRConvert2's FFMPEG & Assimp build scripts & the ten patches are byte for byte.
  - HRCloud3 v1.1.5's changes are in `engine.php`, the manifest & five Cores as its record says to take them, with canon's own lines of v5.1.6 & of stages 1 to 4 kept.
  - The parked Model pipeline is v5.1.6's, byte for byte, & no contract loads it, by its own name, its folder's or the two together.
- **Stamps:** each is the one SOP-005's rule gives, or the Owner's word the notes name, & every pin of a changed component moved with it. The Example's contract & `convertCore.php` take v5.1.7, as he asked. Three build scripts taken from HRConvert2 keep its stamps, & the notes do not say so ([NCR-0015](../NCR/NCR-0015.md) item 1).
- **What would be untrue if HRConvert2 v4.4.9 changed.** Six lines name it: `ENGINE_CHANGELOG.txt` 77; `DEVELOPMENT_NOTES.txt` 3530; & lines 52 & 337, & 52 & 348, of the ModelBlender & Preview records.
  - The first two say NumPy's & Python 3.12's version commands are v4.4.9's. They stay true while v4.4.9 is released with those two commands as `hrconvert2/v4.4.9-final`, `e0945d6`, has them.
  - The other four say what Blender does in HRConvert2 from v4.4.9, in the register's words for approval 2. They stay true while v4.4.9 has the second reader.
  - No line of v5.1.7's code depends on v4.4.9.
- **The dates.** v5.1.7's 19 entries read `COMMIT 12/21/2026` or `12/22/2026`. No tool or suite reads a date, & every checker gave the same result with them moved. So a tree that differs from the final in those lines' dates alone is still the one inspected. This one is held, & the corrected final's own notes say the same of it.

## Drift

`TOOLS/drift_check.py`, with the final's tree as `HRProprietary` beside fresh clones of the four products, gave 18 `FAIL`, & with the base's gave 0. Each is a shared tool by its old name, or `CODING_CONVENTIONS.txt`, in a product that carries canon v5.1.6's own copy. So nothing is undeclared: it is what the products have yet to take. The manifest names the tools as they were before ASP-0005. NCR-0053 item 4.

`drift_check.py` is registered in no TR file (NCR-0015), so its result is this step's reading.

## Embargo read

Read against the Owner's answer on open embargoes, given privately at the hand-off:
- the status notes whole, the brief & the 19 CHANGELOG entries;
- every added line whose wording is new, 1,718 of some 20,000, in code, comments, records, documents, suites & labels. The rest is text HRConvert2, HRCloud3 or canon has already published;
- #102's register text, & this record, the hold, the new records, the notes & the entries this pull request adds.

The Inspector's reading went to the Owner privately. This record names none of it, names no open embargo, & does not give their count.

## Diff read

**Read:** every changed line of candidates 1, 3, 6, 7 & 8 & of the final, each against the one before. Of candidates 2 & 5, what came from HRConvert2 v4.4.8 & HRCloud3 v1.1.5 was compared with each by tool, & what canon wrote or changed was read. Of candidate 4, the renames & the records' rewritten headers were compared by tool, & the rest read. No changed file starts with a byte order mark.

- **Convention 22.** The final's Example makes 107 calls that run a command: 10 take it from `sandboxCommand()`, 8 are in runners the checker names, & 89 say why not in the fixed words. Each reason, & each caller of each runner, was read.
- **Accounts.** The page, storage & encryption requests an account makes are sound as read. The command line's hash is not, finding 3.
- **LibreOffice** refuses where no sandbox was built, whatever the profile & the settings say, & T-HRPROPRIETARY-029 holds it.
- **The managers** leave `Approved` out where nobody answered, & every reader of a reply asks whether it is there.
- **OCR** reads the pictures it finds by the PDF's name, finding 2.
- **The installer** applies the host's architecture to the command it runs, & T-HRPROPRIETARY-021 holds it. No arm machine ran it here.
- **`hrconvert2-messages-cli.php`,** new, has none of the gates `ABOUT_QUALITY_CONTROL.txt` asks of a PHP build tool. Opened through PHP's own server & through Apache with its module, FPM & CGI, it stopped at an error before it ran anything. Finding 8.

## Open items

Each is met in the delivery & closes at the push of the version that passes, unless it says otherwise. A dated note is on each NCR & CAPA named.

- **WO-0001:** done. Both checkers hold the check, each of its five faults fails as planted, the two that must pass do, & the two documents say what it asks.
- **WO-0012:** items 1 to 9 & 11 are in the tree & item 10 is answered in the notes. Its six tests were seen here. Canon's half of WO-0007 is done with it.
- **ASP-0005:** done, with the old names kept as wrappers for one release.
- **NCR-0036:** met. 0 `OUTSIDE` & 0 `FAIL`, & both planted faults are named.
- **NCR-0037:** canon's part met.
- **NCR-0038:** canon's four lines are in, read against CLR-0004.
- **NCR-0014:** canon's part met. So is the gap REL-HRProprietary-v5.1.5's finding 4 named, a pass whose account was disabled.
- **NCR-0040:** not met in use, by findings 1 & 2. **Finding 1 has no record of its own yet.** It reached v5.1.6 & HRConvert2 v4.4.8, so SOP-003 asks for one. It bears on two products & the Quality Manager knew of it first, so the Inspector opened none, & NCR-0040's note holds the OCR half until there is one.
- **NCR-0026:** not met until finding 4's line is right.
- **HOLD-0005 item 1:** corrected in canon's copy, as above.
- **REL-HRProprietary-v5.1.6's findings:** 1, 2 & 5 are corrected. 3 is corrected in the README, & the suite still does not stop with its reason, [NCR-0034](../NCR/NCR-0034.md). 4 is corrected but for a registered planter, [NCR-0010](../NCR/NCR-0010.md). 6 was the register's.
- **Still open, & not v5.1.7's claim:** NCR-0009, whose citation is still there; NCR-0012, seen again: `--help` wrote a missing record; NCR-0017; WO-0008 & WO-0009.
- **[NCR-0031](../NCR/NCR-0031.md):** stamped & tested before the freeze, by the Owner's word. The full suite ran again after it.

## Claim clearances, step 9

**CLR-0004 names HRProprietary, & is re-confirmed for v5.1.7.**

- **No new function of the Engine's or a pipeline's can open a connection.** What is new is `git` in two build scripts, & two hosts the manifest names for builds, `files.pythonhosted.org` & `download.calibre-ebook.com`. Both are under `--install-depends`, which the clearance's table has. An app is served with `connect-src 'none'`.
- **Watched while it ran.** Under `strace`: the install, a page, an upload, a conversion, the listener for 40 seconds, `--status`, `-v`, `-c now`, the environment pass, the dependency check & `-u` as shipped, updates off. It reached nothing but this host: itself at `127.0.0.1` port 80, & its managers & the system's own services by local sockets. The control, `-u` with updates on, was caught looking up an address at once.
- **Cookies, databases & analytics:** the code v5.1.7 adds has none.
- **The front documents** use the cleared words, whole. "Security-first" & "no exceptions" are gone from them.
- **Not cleared, & not new:** `README.md` lines 9, 58 & 89 say that tools run in a sandbox, line 58 "for every tool, with no network unless it is asked for". CLR-0004 says it clears none of that. v5.1.7 changes none of the three. They need their conditions or a clearance of their own, which is the Quality Manager's.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **A PDF gives its first page alone, & is called a success.** The Example builds ImageMagick 7.1.2-36, which reads one page of any PDF: OCR by both methods, & a PDF to tif, tiff & gif. NCR-0040's correction, which v5.1.7 claims, does not reach an installation set up by the Example's own script. v5.1.6 does the same. The Quality Manager knew of it first, & named it to the Inspector. | Major | Yes, HOLD-0009 ground 1 |
| 2 | **OCR hands on pages of an earlier PDF of the same name.** Two scans called `scan.pdf` in one session can come back mixed, or the second as the first. Finding 1 hides it, & correcting finding 1 brings it out. Older in the advanced method, & new in the automatic one, which is what the page offers first. [NCR-0051](../NCR/NCR-0051.md). | Major | Yes, ground 2 |
| 3 | **Sign in's time tells an account whose password the command line set from a username no account has.** The command line's hash is bcrypt from v5.1.7, & a missing account is still checked against Argon2id: 125 ms against 347, with no overlap, where v5.1.6's overlap at 318 & 331. `ABOUT_AUTHENTICATION.txt` promises otherwise twice, & no suite holds it. No released version has it. [CAPA-0002](../CAPA/CAPA-0002.md). | Major | Yes, ground 3 |
| 4 | **Two documents date two v5.1.1 security corrections to v5.1.7:** `ABOUT_AUTHENTICATION.txt` 789 & 790, of the published advisory NCR-0026 is about, & `ERROR_DESCRIPTIONS.txt` 9901 & 9902. | Major | Yes, ground 4 |
| 5 | **Other restamped marks say what never was,** such as "from v5.1.7 until v5.1.7". [NCR-0052](../NCR/NCR-0052.md) items 2 & 3 list them. | Minor | No |
| 6 | **`README.txt` is wrong in three places.** It says the checkers carry HRConvert2's name, beside their new ones. Its steps to v5.1.7 leave out the Request Manager & most of the changed pipelines & modules. They also have each core pinned at v5.1.7, where the Pipeline, Gate, Event & Email Cores did not move. | Minor | No |
| 7 | **Small slips.** test_starter's stop message says v5.1.2 where it asks for v5.1.7, line 201. `ABOUT_COMPONENTS.txt` heads 17 pins "SIXTEEN PINS". `DEVELOPMENT_NOTES.txt`'s account of convention 22 names `hrconvert2-check.py`, & an exception of LibreOffice's that stage 3 took out. The notes count candidate 5 as 4,328 lines added, & it is 6,169. | Minor | No |
| 8 | **`hrconvert2-messages-cli.php` has none of the three gates a PHP build tool is asked for.** Nothing is reached through it. [NCR-0053](../NCR/NCR-0053.md) item 2. | Minor | No |
| 9 | **test_listener fails on a sound tree where one setting is not as shipped.** NCR-0053 item 3. | Minor | No |
| 10 | **`-u` drops a retired setting an administrator had changed, & does not say so.** It names the lists it resets. The updater is v5.1.6's own & is unchanged in v5.1.7, which takes five settings out. | Minor | No |
| 11 | **#102 gave T-HRPROPRIETARY-003 & 004 candidate 6's counts.** Corrected in this pull request. | Minor | No |

## Decision

**HOLD, [HOLD-0009](../HOLDS/HOLD-0009.md),** on findings 1 to 4. The hold says what releases each.

The delivery is otherwise what its notes say, & it is a large & careful one:
- `canon/v5.1.7-final`, `c003eb5`, git tree `ba0105e`, changes the 218 files its CHANGELOG covers over the base, `1fb43ca`, the tree of v5.1.6.
- Every gate gives the Evidence's result, & every suite passes with its counts on both assemblies. All 21 tools it changes or adds are calibrated.
- An installation of the v5.1.6 tag upgrades to it with its settings, accounts & data, & every suite passes from it.
- WO-0001, WO-0012 & ASP-0005 are in the tree as asked, & NCR-0014, 0036, 0037 & 0038 are met in it.
- CLR-0004 is re-confirmed. The embargo read went to the Owner.

Findings 1 to 3 have one thing in common: every suite passed over them. A stand-in stood where the real ImageMagick would have shown the first, each case began in a folder of its own, & nothing held the promise about time. The corrections are asked for with checks that fail without them, so that the next version is told.

Findings 5 to 11 are minor. Only 10 is something an administrator meets, & it is older than this version. They may go in the new final or a later one, as the Owner decides.

## Re-inspection, 2026-12-22: the corrected delivery

**Result:** PASS, on re-inspection of the corrected delivery, Town_Archive's `canon/v5.1.7-final`, commit `c86ccaaddadb6ae6bd366f9a423b0d1f295962c1`, git tree `2b193d718aba833858b667a794b685bc01fcf77f`

Each of HOLD-0009's four grounds is corrected, & each has a check that fails on the delivery it holds. Every gate & every suite gives the Evidence's result, & nothing found on the way is a reason to hold. HOLD-0009 is the Quality Manager's to close, & until it is closed the release is not merged. It follows HRConvert2 v4.4.9, which goes out first.

- **Inspector:** Claude Opus 5.6 at maximum effort, as the Owner stated in the hand-off, in a chat of its own that built nothing & did not do the first inspection.
- **Built by:** Claude Opus 5.5 to candidate 8, & Claude Opus 5.6 from candidate 9's rework to this final, each at maximum effort, by the notes.
- **Scope:** what changed from `c003eb5`, which HOLD-0009 holds: 124 files, +7336 −2325, seven of them new. Every gate & every suite again on both assemblies, the four grounds as the hold words them, the 22 tools the change left PENDING, & step 8, because the updater & the installer changed. The first inspection stands for every file that is the same byte for byte.
- **A tag:** the Owner means to tag v5.1.7. Step 8 was done.

### Received, & where things stand

- **The final** is one commit, as `git -c tar.umask=022 archive` gives it: SHA-256 `895435934cb3d584d42e2d0a14c442fe3fa75d00e395bc8abb8fa22cea2e9ea8`, 382 files, none group or other writable & no link. Its Evidence was run on `7b48dda`, which differs from it in the tests' `README.txt` alone.
- **The notes** have what SOP-005 asks for, the two models & their effort among it. The register's entries came as `canon-517-tools`, `0e0cda8`, which this pull request carries with `main` merged into it.
- **Read from the repositories at 20:34, 22:47 & 23:19 EST, the last just before the push:** HRProprietary's `main` is `fc58f42`, tagged v5.1.6, the newest tag. HRConvert2 is `12e6fa1`, v4.4.8; HRCloud3 `32d0d3d`, v1.1.5; HRProtect `a1b36f7`, v1.0.0; ScanCore `d096c62`; & Purple_Team's `main` `350fd05`. None moved.
- **`hrconvert2/v4.4.9-final` did,** from `e0945d6` to `6c10287`. It is `-c14` & three files more, a suite, its `README.txt` & the CHANGELOG, so every comparison below was made with it too.
- **The host** is the first inspection's kind: an Anthropic cloud workspace, Ubuntu 24.04.5, two processors & 8 GiB, no systemd as its first process & no AppArmor. PHP 8.3.6, bubblewrap 0.9.0, Python 3.13.18. What needed an installation, a web server or a converter ran in throwaway layers over it, each with only the ImageMagick that one of the two scripts built.

### HOLD-0009's four grounds

**1. Every page of a PDF, [NCR-0046](../NCR/NCR-0046.md): corrected.** ImageMagick 7.1.2-38, commit `66f4398`, was built by this final's own `build-imagemagick-v7.sh`, & 7.1.2-36 by the held one's. The Example was installed, served by Apache & asked over HTTP, with scans of the Inspector's own, a different word on each page.

| Asked for | Corrected, 7.1.2-38 | Corrected, 7.1.2-36 | Held, 7.1.2-36 |
| :--- | :--- | :--- | :--- |
| OCR of a scan of 3 pages, & of 11, automatic | Every page, in order | Every page, in order | Page 1 |
| The same, advanced | Every page, in order | Every page, in order | Page 1 |
| A PDF of 3 pages to tif, tiff & gif, & to webp & ico | 3 each | 3 each | 1 each |
| A scan of 3 whose second page is blank | The other two, in order | The same | Page 1 |
| A scan cut short | Every page, or an error | The same | No text, & no error |

- **An installation that already has 7.1.2-36** therefore gives every page too. `README.txt` says how to build the newer one, because the manifest still reads both as `7.1`.
- **The approvals follow what is built.** The four records that name the build, Image, OCR, Identify & Trace, name 7.1.2-38 at `66f4398`.
- **The check** is test_pdf_pages, T-HRPROPRIETARY-038: 19 of 19 with each version, & 17 of 19 fail on the held delivery with the 7.1.2-36 its script builds.

**2. No page of another PDF, [NCR-0051](../NCR/NCR-0051.md): corrected.** With 7.1.2-38, which reads every page, two PDFs of one name in one session, 5 pages & then 2, & 1 page & then 3, by both methods: each gave its own pages & nothing else. The held delivery, with the same ImageMagick, gave the second its own two & then the first's pages 3 to 5, & of 1 & then 3 the first's page alone. Two scans in one request keep apart as well. test_outputs, T-HRPROPRIETARY-039, holds both cases, & fails 56 of 126 on the held delivery.

**3. The time: corrected.** A wrong password over HTTP, medians in milliseconds, the order of the kinds shuffled:

| The account's password | Corrected, PHP with Argon2id, 110 each | Corrected, PHP without it, 80 each | Held, PHP with Argon2id, 25 each |
| :--- | ---: | ---: | ---: |
| Set by the command line | 533 | 370 | 94 |
| Set by a web request | 528 | 384 | 281 |
| No account of that name | 526 | 364 | 280 |

- **Any two of the corrected columns' kinds cannot be told apart:** the one is slower in 45 to 57 of 100 pairs. In the held column the first is faster than either other in every pair. An account a PHP before hashed at bcrypt's cost of 10, & one whose Argon2id hash the web server's PHP cannot read, take as long too.
- **The right password still signs in every account whose hash the web server's PHP can check,** & the hash is brought up to date then.
- **The check** is test_userkeys' Part 17, T-HRPROPRIETARY-028, by the work each check does & by the clock. It fails without the correction.

**4. The documents: corrected.** `ABOUT_AUTHENTICATION.txt` & `ERROR_DESCRIPTIONS.txt` say v5.1.1 of both corrections. `engine-doccheck.py`'s new `marks` check, T-HRPROPRIETARY-003, reports five lines in the held delivery, those two among them, & none here.

### Gates

Each by its registered command, on assemblies made from the final.

| Gate | Example | Starter | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 & 002, both code checkers | Every check passed | Every check passed | ✓ |
| T-HRPROPRIETARY-003 `engine-doccheck.py` | Every check passed | 33 findings, for HRConvert2 functions the Starter does not carry | ✓ |
| T-HRPROPRIETARY-004 `engine-messages-cli.php` | Every check passed. 808 warnings, 453 errors & 816 documented warnings | Every check passed | ✓ |
| T-HRPROPRIETARY-005 `engine-approvals.py --check` | 143 findings, 88 `OFFPOLICY` & 55 `UNAUDITED` | 64, 33 & 31 | ✓ |
| `approval_check.py HRProprietary`, from `350fd05` | 88 OK, 0 BEHIND, 0 OUTSIDE, 55 OPEN & 0 FAIL, on the kit too | The same | ✓ |
| `--build --pins`, installed | 67 pins, 64 match, 2 cannot be built & 1 is set by hand, exit `1` | 21 pins, 19 match, 1 is not shipped & 1 is set by hand, exit `0` | ✓ |

Each of the six shared tools, run by its old name, gave what its new one gives.

### Suites

**The corrected delivery: 2,840 checks in 29 suites from the Example & 2,633 in 29 from the Starter, every one passed,** suite by suite as the Evidence has them. *Upgraded* is the installation step 8 updated from v5.1.6.

| Suite | Example | Starter | Upgraded | Matches Evidence |
| :--- | ---: | ---: | ---: | :---: |
| T-HRPROPRIETARY-011 test_events | 440 | 440 | 440 | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | 27 | 27 | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | 17 | 17 | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 197 | 191 | 197 | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | 11 | 11 | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 | 72 | 72 | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | 201 | 201 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 | 176 | 176 | ✓ |
| T-HRPROPRIETARY-019 test_starter | Stops, & says why | 41 | Not applicable | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 | 50 | 50 | ✓ |
| T-HRPROPRIETARY-021 test_depends | 99 | 96 | 99 | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 | 102 | 102 | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 | 149 | 149 | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | 34 | 34 | ✓ |
| T-HRPROPRIETARY-025 test_pages | 67 | 67 | 67 | ✓ |
| T-HRPROPRIETARY-026 test_storage | 255 | 255 | 255 | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 115 | 115 | 115 | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 103 | 103 | 103 | ✓ |
| T-HRPROPRIETARY-029 test_limits | 41 | 38 | 41 | ✓ |
| T-HRPROPRIETARY-030 test_gate_programs | 44 | 44 | 44 | ✓ |
| T-HRPROPRIETARY-031 test_sandbox_root | 8 | 8 | 8 | ✓ |
| T-HRPROPRIETARY-032 test_administration | 61 | 61 | 61 | ✓ |
| T-HRPROPRIETARY-033 test_apps | 80 | 80 | 80 | ✓ |
| T-HRPROPRIETARY-034 test_pipeline_output | 36 | 36 | 36 | ✓ |
| T-HRPROPRIETARY-035 test_listener | 15 | 1 | 15 | ✓ |
| T-HRPROPRIETARY-036 test_folders | 77 | 77 | 77 | ✓ |
| T-HRPROPRIETARY-037 test_update | 20 | 20 | 20 | ✓ |
| T-HRPROPRIETARY-038 test_pdf_pages | 19, with 7.1.2-38 & with 7.1.2-36 | 1 | 19 | ✓ |
| T-HRPROPRIETARY-039 test_outputs | 126 | 120 | 126 | ✓ |
| T-HRPROPRIETARY-040 test_session_files | 198 | Stops, & says why | 198 | ✓ |

- **On the held delivery,** with 7.1.2-36: test_folders fails 46 of 77, test_session_files 123 of 198, test_outputs 56 of 126, test_update 13 of 20, test_kernel 9 of 197 & test_pdf_pages 17 of 19, as the Evidence says.
- **test_pdf_pages first failed 17 of 19 here on this delivery too.** The workspace keeps wrappers of its own in `/usr/local/bin`, `pdfinfo` among them, & the one for `pdfinfo` cannot start inside the Engine's sandbox. The pipelines said so & handed nothing over. In a layer without the wrappers it passed. It is the host's, & the tool's entry says it now.

### Planted faults, & calibration under SOP-007

- **Canon's 34 faults of this round** were each written by the Inspector from what the notes say of it, planted alone & caught. Where the notes give a count, the count is theirs, but for one of test_limits', which failed 1 & not 2 as the Inspector wrote it.
- **All 22 PENDING copies are CALIBRATED on 2026-12-22, expiring 2028-01-01:** T-HRPROPRIETARY-001 to 003, 007, 011, 013, 014, 017 to 019, 027 to 029, 031, 032 & 034 to 040. Each passed, failed on a planted fault & passed again put back. What each failed is in its entry, in this pull request.
- **Limits found by planting** are in the entries of 001 to 003, 028, 038 & 039, & [NCR-0070](../NCR/NCR-0070.md) has what they ask for. The exact edits went to the Owner privately.

### What the notes could not run, with a real file each

On the installed Example, over HTTP: LibreOffice 24.2.7, a docx to pdf & a txt to odt; XeLaTeX, a tex to pdf; Blender 4.0.2, an stl to blend & a picture of it; Assimp 6.0.6, built by the Example's script, an obj to dae. Each came out, beside what ImageMagick, Tesseract, FFmpeg & OpenSCAD make, & 7-Zip 26.06, Dasel 3.11.2 & yq 4.50.1 at their pinned versions. Not here, & so not run: mat2, Potrace, Inkscape, Pandoc 3.10 & Python 3.14 with trimesh.

- **[NCR-0062](../NCR/NCR-0062.md).** With HRConvert2's boot files put in the Example, an `iso_mbr-boot` & an `iso_gpt-boot` image each started ISOLINUX by BIOS in QEMU, from a CD, & the second from a disk too. An `iso_gpt-boot` & an `iso_gpt-boot-x86-64` image of an archive that brings GRUB started it by UEFI firmware. Each of the four for UEFI was refused, 13110, where the archive brings no loader. The held delivery's two started nothing. **As the Example ships, it makes none of the six,** finding 12.
- **[NCR-0063](../NCR/NCR-0063.md).** OpenSCAD's sandbox shows the Engine's own three accounts, account 1000 & a host named `sandbox`. The held one showed the host's 57 & its name. The model is the same, byte for byte.
- **[NCR-0047](../NCR/NCR-0047.md).** With `gs` set aside, `-v` says Ghostscript FAILED & OCR NOT READY, `--setup --check-depends` names it, & OCR & Image refuse with 15017 & 8006. With `pdfinfo` set aside it is 15018 & 8004. On a layer without the `ghostscript` package, `README.txt`'s own command, `--setup --install-depends --subsystem=OCR`, installed it.

### Step 8, an update

**The route,** as the first inspection made it: v5.1.6, the newest tag & the previous version, installed as the Example, with 7.1.2-36 & its listener on, & updated by its own `-u` on `'latest'`. A stand-in for curl of the Inspector's answered as GitHub does, with the final's Example & the `config.php` it writes itself, 373 files, SHA-256 `a2101a2ce61801efa574b60d6e368667caa0d698a83f1edb440d4a3b6aa63dc8`. It is a reading, & the registered suites run on what it left count.

- **Set before it:** five settings of one value; two values with a comment after them; three arrays changed, among them two written over several lines; one array only laid out another way; & two settings v5.1.7 drops. Four accounts: an administrator, a disabled one & a user hashed with Argon2id, & a user hashed with bcrypt by a PHP that has nothing else. A visitor's file & a user's.
- **After it:** the application is the package, byte for byte but for `config.php`, & nothing in it is group or other writable. No file in the data location was lost or changed. Each account signs in with its password, a wrong one is refused, & the disabled one is told so. The visitor's file was converted. v5.1.6's managers took a job, & after `-k` & `-l` v5.1.7's did.
- **Every suite passes from it,** with 7.1.2-36, & each of the five checkers gives what it gives above. test_listener passes 15 with `--Core Manager Subprocess Poll Interval--` at 1, which failed it the first time.
- **[NCR-0043](../NCR/NCR-0043.md): corrected, & v5.1.6 cannot show it,** because an update is run by the release it leaves. v5.1.6's `-u` kept the five & named six lists nobody had changed. It put the other seven settings back or dropped them, & said nothing. **v5.1.7's own `-u`,** run from there to a package made to look like the version after it, with the same changes made again & the two dropped settings written back, kept seven, the two with a comment among them, named the three arrays & the two dropped settings, & left out the array only laid out another way. Finding 13.

### Traceability

- **Every file answers to an entry.** Each of the 124 is under one of the CHANGELOG's 28 entries for v5.1.7, nine of them new, & no line of the 19 the first inspection read is gone. Each new entry was held to what the release does.
- **Stamps & pins:** what moved is what the notes' table says, the Authentication Manager, the settings' template & the pipelines & shared modules it names, each to v5.1.7. Every pin moved with its component. `build-imagemagick-v7.sh` keeps v4.3.0, as HRConvert2's does.
- **Against HRConvert2's final, `6c10287`,** beneath `Resources/Pipelines`, token by token with comments & stamps apart: 65 files are the same, & 12 differ, the ones the notes name & no other, each read by eye. The five policies & `build-imagemagick-v7.sh` are the same byte for byte.
- **What would be untrue if HRConvert2 v4.4.9 changed.** 59 lines name it, each true of `6c10287`:
  - **40 in 29 approval records,** in the register's words: that a dependency is approved as v4.4.9 & v5.1.7 build the sandbox, what Blender is for from v4.4.9, & what a server without Ghostscript did until it.
  - **`ENGINE_CHANGELOG.txt` 33 & `README.txt` 113,** that OCR's pipeline & Image's pages are v4.4.9's, with what the heads of three suites, the tests' `README.txt` 278 & seven headings of `DEVELOPMENT_NOTES.txt` say of the same work.
  - **`ENGINE_CHANGELOG.txt` 174 & `DEVELOPMENT_NOTES.txt` 3662,** of NumPy's & Python 3.12's version commands; `DEVELOPMENT_NOTES.txt` 1149, of what was started in QEMU; `README.txt` 367 & `ABOUT_ENGINE_CONTRACT.txt` 555, that HRConvert2's contract names no folder from then; & `engine-doccheck.py` 119, a setting's name.
  - No code of v5.1.7 needs v4.4.9 to be out.
- **The dates.** With every date of v5.1.7's entries moved to another day, each gate gives the same result, & no suite reads one. **So a tree that differs from `2b193d7` in those `COMMIT` lines alone is still the one inspected.** Any other difference makes it another.

### Drift

`TOOLS/drift_check.py`, as the first inspection ran it: 18 `FAIL`, line for line its result, & 0 with v5.1.6's tree. Nothing is undeclared.

### Embargo read

Read against the Owner's answer on open embargoes, given privately at the hand-off: the status notes, the CHANGELOG's new entries, every line the round adds, `canon-517-tools`, & this note, the hold's, the new record, the entries & the notes this pull request adds. The Inspector's reading went to the Owner privately. This note names none of it, names no open embargo, & does not give their count.

### Diff read

**Read by eye:** every line of code the 124 files change, stage by stage, the Engine's closest; the documents' changes; the Example's; & the new suites' heads & checks, test_pdf_pages & canon's own parts of test_kernel & test_userkeys whole. test_outputs, test_session_files & the middle of test_folders were read in part, & held to by planting. No defect was found by reading.

- **An update** reads `config.php` by PHP's own tokenizer & runs none of it. A file that ends in the middle of a setting is refused, 29007.
- **A wrong password** costs one check with Argon2id, where PHP has it, & bcrypt's at a cost of 12, whatever the account keeps. That is about twice what a sign in took, as the notes say, & the limit on attempts comes before it.
- **Each PHP build tool** has its three gates, `hrconvert2-messages-cli.php` among them.

### Open items

Each closes at the push, or as its record says. A dated note is on each NCR & CAPA named.

| Record | Here |
| :--- | :--- |
| NCR-0040, NCR-0046 & NCR-0051 | Canon's part met, grounds 1 & 2 |
| NCR-0026 & NCR-0052 | Met. The two documents say v5.1.1, the other lines are right, `README.txt` says how a mark is chosen, & a check holds part of it |
| NCR-0043 | Met in v5.1.7. An update to it is still v5.1.6's, finding 13 |
| NCR-0047 | Canon's part met: declared, approved for Image & OCR, installed by the documented command & named where it is missing |
| NCR-0053 | Items 2 & 3 met. Item 4 waits for v5.1.7 to be public |
| NCR-0062 & NCR-0063 | Canon's part met in the pipeline, finding 12 for the Example |

**The first inspection's findings:** 1 to 4 are the hold's grounds, corrected. 5 is NCR-0052's, corrected. 6, `README.txt`'s checkers' names, its steps & the cores that did not move, is right. 7's slips are each put right. 8 & 9 are NCR-0053's items 2 & 3. 10 is corrected in v5.1.7's own `-u`.

### Claim clearances, step 9

**CLR-0004 is re-confirmed.** None of the eight functions its table names has changed, & nothing the round adds opens a connection: what a search finds is suites asking this host, the manifest's *Source* fields & a policy that denies FTP. Ghostscript comes from the distribution's packages, the table's second row. `README.md` did not change, so what the first inspection says of its lines 9, 58 & 89 stands.

### Findings, on re-inspection

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 12 | **Canon's Example makes no bootable image,** though it offers six kinds & its documents & the Evidence say what boots. It ships no folder of boot files, & the pipeline asks for one before it looks at what the archive brings. v5.1.6 is the same, & HRConvert2 ships the folder. [NCR-0070](../NCR/NCR-0070.md) item 1. | Minor | No |
| 13 | **An update from v5.1.6 to v5.1.7 still puts back or drops what NCR-0043 names, & says nothing,** because v5.1.6 runs it. No document of v5.1.7 tells whoever updates to compare `config.php` with the one in `Last-Installed-Version`. [NCR-0043](../NCR/NCR-0043.md)'s note. | Minor | No |
| 14 | **Two marks in `ABOUT_AUTHENTICATION.txt` name HRConvert2's releases as canon's.** v5.1.6 has both. NCR-0070 item 2. | Minor | No |
| 15 | **Two things no suite holds,** that an account's encryption keys go with it & the most text one scan gives, & where the new `tools` check looks. NCR-0070 items 3 & 4. | Minor | No |

None blocks. The release does what it says in each case but 12's, where it refuses & says so, as v5.1.6 does. They are for a later version, because this round's list is closed.

### Decision

**PASS.** The corrected delivery, commit `c86ccaa`, git tree `2b193d7`, answers HOLD-0009's four grounds as it words them, each with a check that was seen to fail without the correction. Its gates & suites give the Evidence's numbers from both assemblies & from an installation updated from v5.1.6, its 22 changed or new tools are calibrated, & CLR-0004 stands.

What is pushed should have tree `2b193d7`, or that tree with v5.1.7's `COMMIT` dates moved & nothing else. The merge waits for the Quality Manager to close HOLD-0009, for HRConvert2 v4.4.9 to be public & for the Owner's acceptance.

## Pushed, 2026-12-23

Recorded by the Quality Manager. Release pull request: HRProprietary [#27](https://github.com/zelon88/HRProprietary/pull/27), commit `bf5b46d657eb73684e486dba2b88fb1b10f72730`, tree `2b193d718aba833858b667a794b685bc01fcf77f`, the tree that passed. The Owner merged it at 3:43 AM EST as `457427e`, with the gate green, & tagged it v5.1.7. [NCR-0069](../NCR/NCR-0069.md) goes out open, by his concession in [HOLD-0008](../HOLDS/HOLD-0008.md).
