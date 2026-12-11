# REL-HRConvert2-v4.4.5

**ID:** REL-HRConvert2-v4.4.5
**Product:** HRConvert2 v4.4.5: the sync to canon v5.1.4. Engine v5.1.2's Environment Core, Setup Core & config template, so `-u=edge` installs the default branch; `engine.php` v5.1.2ur; the 72 approval sections canon v5.1.4 renewed, in 28 records; canon's test_install & test_starter; & the fault list's end to end runs for v4.4.5
**Engine:** canon v5.1.2, stamped v5.1.2ur. `engine.php` is canon v5.1.2's with v4.4.4's help, & no other Engine or Kernel file differs from canon's at `5c3eb01`.
**Result:** PASS
**Inspected:** 2026-12-11
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
**Built by:** Claude Opus 5.5 at maximum effort, in the HRConvert2 chat that built v4.4.4, one session, compacted during the round, from the status notes
**Scope:** Patch, by SOP-005 rule 1. The hand-off asked for every step & every suite, because v4.4.5 takes canon v5.1.2's Environment Core, Setup Core & `engine.php`, which change what `-u=edge` installs, & carries 72 renewed approval sections. So every step was done & every suite ran ten rounds. A tag is planned, so step 8 was done from v4.4.4 by three routes & from the v4.4.3 tag by two.
**Linked:** [NCR-0021](../NCR/NCR-0021.md), [NCR-0020](../NCR/NCR-0020.md), [NCR-0017](../NCR/NCR-0017.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0011](../NCR/NCR-0011.md), [NCR-0009](../NCR/NCR-0009.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0018](../NCR/NCR-0018.md), [NCR-0019](../NCR/NCR-0019.md), [CLR-0001](../CLEARANCES/CLR-0001.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [WO-0003](../../WORK_ORDERS/WO-0003_APPROVAL_RENEWAL_2027.md), [WO-0007](../../WORK_ORDERS/WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md), [WO-0008](../../WORK_ORDERS/WO-0008_APPROVAL_EXPIRY_AND_TIME.md), [TR-HRConvert2](../../REGISTERS/TOOLS/TR-HRConvert2.md), [REL-HRConvert2-v4.4.4](REL-HRConvert2-v4.4.4.md), [REL-HRProprietary-v5.1.4](REL-HRProprietary-v5.1.4.md), Purple_Team pull request #44

## Received

- `HRConvert2-v4.4.5.tar.gz`, SHA-256 `03fb2edb4b533c660fc052742ae5c4d04469d2116042c89b0cee5f709e676d1a`, 1,093,558 bytes, the SHA-256 TR-HRConvert2 names.
  - 72 files, owned 0/0, every name under `./`. No folder entry, no link, no absolute path & no `..`.
  - 58 files mode 644 & 14 mode 755. The 14 are the files the base holds at 755, `convertCore.php` among them, so the archive keeps the base's modes.
  - Dated 2026-12-10 04:19 to 2026-12-11 06:15 UTC, which is 01:15 in New York, before the freeze.
  - No `Resources/config.php`.
- `HRConvert2-v4.4.5.changed-files.txt`, SHA-256 `f051742d7fb34a0e44f977a52f4c25f6ba58b0b34646bf97f4a0b4d4e67e2b20`. It names the 72 files the archive holds, & no other.
- The status notes, `HRCONVERT2_V445_STATUS.md`, SHA-256 `e4848e42eca61fb723d502f33d9a0474ce1e60b58d34cbe157ff755a311b2363` as received, with Evidence.
  - They name every stamp & the rule behind it, the model & effort, the design freeze in the Owner's words, & the browser, its build & its mode.
  - They carry no audit & security brief, & none is asked: no sandbox, framing, sign in or approval code changes. The renewals change what the records say, not how the Engine reads them.
  - They are out of date in places. Finding 3.
- The CHANGELOG entry, `Documentation/CHANGELOG.txt` COMMIT 12/11/2026, & the Engine reconciliation file, `Documentation/ENGINE_RECONCILIATION_HRCONVERT2.txt` section v4.4.5, both in the archive.
- **The freeze.** The notes record the Owner's answer of 12/11/2026 at 03:05 EST, & every file in the archive is older than that.
- **Partial 1 & partial 2 were not received.** So "the final archive is partial 2 renamed, byte for byte" rests on #44 naming this SHA-256 before the inspection. The three files the notes say changed after partial 1 hold what the notes say: INSTALLATION_INSTRUCTIONS reports the lapse "after that day", the fault list's F11 to F13 run the end to end check for v4.4.5, & the CHANGELOG says so.
- The tools:
  - Purple_Team #44, merged at `55ae542`, registers T-HRCONVERT2-014 PENDING for its v4.4.5 copy, blob `c3c0cdc`, & names this archive by its SHA-256, as NCR-0019 item 1 asks.
  - Every other HRConvert2 tool is the blob REL-HRConvert2-v4.4.4 recorded, calibrated or not. See *Calibration*.
  - Canon's checkers, harnesses & 19 suites are canon's at `5c3eb01`, byte for byte, as is every one of canon's 34 files in `Documentation/Build`. Since `6235cad` only test_install, test_starter, `bisect.sh` & the Tests README changed. test_install & test_starter are blobs `3415eec` & `c9baa21`, the v5.1.2 copies REL-HRProprietary-v5.1.2 calibrated in drop-in 44, now at `eaf8d29` & `5c3eb01`. TR-HRProprietary still names `6235cad` & calls them "not at a commit yet". Finding 8.
- The hand-off:
  - Base: HRConvert2 v4.4.4, `master` at `37be228`, the merge of pull request #181, "tagged v4.4.4". Its tree is `b16ff80`, the tree REL-HRConvert2-v4.4.4 passed, & so is `2f9473c`'s.
  - **No v4.4.4 tag exists.** On 2026-12-11 at 10:07 UTC `git ls-remote --tags` lists v4.4.3, `84bf094`, as the newest. So the previous tag is v4.4.3, & step 8 was done from it as well as from v4.4.4. Finding 1.
  - Every step & every suite. Calibrate T-HRCONVERT2-014 & anything else PENDING or changed that the release relies on, name the browser & its version for every browser run, & tell T-HRCONVERT2-012's own error from a product failure.
  - Check the approvals against canon's at `5c3eb01`, make the `--states` comparison with the registered tool, & check the turn of the year.
  - Check NCR-0011, NCR-0018 & every NCR, CAPA & hold naming HRConvert2, & REL-HRConvert2-v4.4.4's findings.
  - Read the reconciliation file against the diff. Step 8 from v4.4.4 with settings, accounts & data. Step 9, CLR-0001 & CLR-0002.
  - Ask the Owner privately about open embargoes before passing. The Owner gave the list privately, in this chat, when asked. No public record may identify an embargo on it.
  - Fix nothing.
- The bases, each a `git -c tar.umask=022 archive`:
  - `37be228`: SHA-256 `f31975284c31b02ad3c05b72ab4f4f19d0ec084775d522b423299e0a7e41f214`. 896 files & 128 folders: 609 files 644, 287 files 755, each folder 755.
  - `84bf094`: SHA-256 `ea8b0132e4f9209f5a588082d0416baddf5f7c6d26757da8319b85625e1f6d8c`, REL-HRConvert2-v4.4.4's base, 890 files.
- **The tree inspected.**
  - Over `37be228` the drop-in changes 46 files: 35 new to the drop-in, & 11 of v4.4.4's changed again. Its other 26 are v4.4.4's, byte for byte.
  - Over `84bf094` it changes 66 files & adds 6, exactly its 72, & each of the 66 differs from the base.
  - Both give one tree, in content & in modes: 896 files, nothing group or other writable, no link, & `config.php` the base's.
  - Committed as it is unpacked, that is git tree `094590fcdaf1bccce2ce3a834650c6d587d213bc`. The archive changes no mode, so this is also the tree with the base's modes kept. The commit pushed as v4.4.5 can be checked against it.
  - TR-HRConvert2's header names `13b8bcf675994fdd91dbc2c99055c277340ea4e6` as this archive "committed as it stands, … with 14 mode changes". That tree comes only with the 14 files at 644, as v4.4.4's archive shipped them, & not from this archive. Finding 2.

## Approvals, as the hand-off asks

The Owner approved canon v5.1.4's renewals, batches A, B, C & D by name, on 12/10, as REL-HRProprietary-v5.1.4 records. HRConvert2 carries those answers & no answer of its own, so nothing new needs the Owner's approval.

### 1. Each renewed section is canon's

Read section by section, byte for byte, with a comparison script of the Inspector's, against v4.4.4's records & against canon's at `6235cad` & `5c3eb01`. The script is registered nowhere, so this is a reading of the files, & the files are what it reads.

- **72 sections in 28 records changed** over v4.4.4. In each, the approval record & the audit answers are canon's at `5c3eb01`, byte for byte.
- **Canon renewed exactly 72 sections, in the same 28 records**, across the same 24 dependencies, so no renewal was left behind & nothing else was taken.
- 23 dependencies run to 01/01/2028 & PyMeshLab to 01/01/2027, each approved on 12/10/2026.
- The 29th record, the Files pipeline's, names no dependency & did not change, in canon or here.

### 2. Every facts block is HRConvert2's own & unchanged

- Every facts block of every section, renewed or not, is v4.4.4's, byte for byte.
- Five dependencies' facts differ from canon's, each HRConvert2's on purpose:
  - Assimp's minimum, 6.0.6;
  - Calibre with no package, needing libEGL & libOpenGL;
  - PyMeshLab's source, HRConvert2's fork, needing libGL & libOpenGL;
  - & the purposes of Python 3.14 & Poppler Utils.
- Canon's answers for Assimp, PyMeshLab & Calibre name HRConvert2's own artifacts, so here they sit beside the facts they describe, which canon's own records do not (NCR-0016 item 3).

### 3. Nothing else moved

- Every record's header, every *About This Record*, every section name & its place, & the text between sections are v4.4.4's, byte for byte.
- The 14 records that were canon's at `6235cad` are canon's at `5c3eb01`, byte for byte.
- Of the 14 that differed, 13 differ still, by HRConvert2's own sections & facts. The Image record differed only in ImageMagick's answers, which canon v5.1.4 rewrote to name HRConvert2's build, so it is canon's byte for byte now. Finding 4.

### 4. `--states`, by the registered tool

T-HRPROPRIETARY-005 `--states`, inside T-HRPROPRIETARY-008, on the release tree & on canon's Example assembled from `5c3eb01` by T-HRPROPRIETARY-010. The two outputs were compared by a script of the Inspector's. The states are the tool's.

| | Sections | Current | Never audited | Lapsed or invalid |
| :--- | ---: | ---: | ---: | ---: |
| HRConvert2 v4.4.5 | 132 | 72 | 60 | 0 |
| Canon's Example at `5c3eb01` | 136 | 73 | 63 | 0 |

- **The two name 66 dependencies in common.** In the 126 sections both hold, every state & every expiry is the same, & each of the 66 has canon's state in every section that names it. This is WO-0003's second test, met for HRConvert2.
- Only HRConvert2 names PHP XML, XZ Utils, libEGL, libGL & libOpenGL, each never audited, as the notes & the reconciliation file say. Only canon names MeshLab & Xvfb. Coreutils & Python 3 are named by both, in different records.

### 5. `--check`

T-HRPROPRIETARY-005 `--check`, inside T-HRPROPRIETARY-008, on 2026-12-11:

- **131 findings: 60 UNAUDITED & 71 OFFPOLICY.** None lapsed, expired or invalid. v4.4.4 gives 90, every one UNAUDITED.
- The 30 never-audited sections v4.4.4 has & v4.4.5 does not are canon's 30 first approvals.
- The 71 OFFPOLICY lines are one for each renewal to 2028, because the tool still holds an approval given in 2026 to 01/01/2027. WO-0008 corrects the tool in canon. Canon's Example gives 134 at `5c3eb01` for the same reason.
- HRConvert2's own manifest declares every dependency its records name, so `--check` judges all 132 sections here (NCR-0016 item 4).

### 6. A refresh

`--refresh` in a scratch copy of the release tree rewrote all 29 records byte for byte. That is the tool's write mode, which no calibration covers (NCR-0012), so this is a reading.

### 7. The turn of the year

libfaketime 0.9.10, TZ America/New_York. PHP's zone is UTC, as php.ini sets it. `--check` ran by its registered command inside T-HRPROPRIETARY-008, & inside it the tool's clock was the faked one. `-v` ran on an installation of the release, upgraded from v4.4.4 by route A below, which this inspection kept for testing.

| New York time | T-HRPROPRIETARY-005 `--check` | The Engine's `-v` |
| :--- | :--- | :--- |
| 12/31 23:59:55 | 131 | 72 of 132 current |
| 01/01 00:00:05 | 131 | not run |
| 01/01 18:59:55 | not run | 72 of 132 current |
| 01/01 19:00:05 | not run | 71 of 132: `3D Model LAPSED, PyMeshLab` |
| 01/01 23:59:55 | 131 | not run |
| 01/02 00:00:05 | 132: `PyMeshLab expired on 01/01/2027` | 71 of 132: `3D Model LAPSED, PyMeshLab` |

- **The tool matches the notes:** 131 through 01/01, & 132 on 01/02 with PyMeshLab the one approval lapsed.
- **The Engine lapses it five hours sooner**, at 19:00 on 01/01 in New York, which is midnight UTC: NCR-0017, here on HRConvert2. INSTALLATION_INSTRUCTIONS tells an administrator that -v reports the lapse "after that day", which is true only in PHP's zone. Finding 5.
- **WO-0003's planted test, on HRConvert2's own records.** In a scratch copy, LibreOffice's expiry in the Document record was set to 12/31/2026: 131 findings at 23:59:55 on 12/31, & 132 at 00:00:05 on 01/01 with `LibreOffice expired on 12/31/2026`. Put back, the record was the release's byte for byte.

### 8. With current approvals required

A reading, on the installation upgraded from v4.4.4 by route B. With `--Require Current Dependency Approvals--` set TRUE, `-v` withheld 17 pipelines for approvals: Stream, OCR, Document, Vector Graphic, 3D Model, E-Book, Data File, LaTeX, Traced Image, Email, Markup, Graph, Identify, Scan, Metadata Scrubber, PDF Pages & ScanCore.
- Scan & ScanCore are withheld through Git, Curl, PHP & PHP Zlib, & the 3D Model pipeline through Grep, PHP XML, libGL & libOpenGL, as the notes & INSTALLATION_INSTRUCTIONS say.
- `config.php` was put back byte for byte afterwards.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base `37be228`. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. Every output of 001 to 004 matched the base's line for line, but for the folder each names.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 167 PHP files | The same | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, 169 PHP files | The same | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | Every check passed, 72 plain text & 11 markdown documents | The same | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 756 warnings & 420 errors each with a line of its own, & 765 documented warnings each with a call that agrees | The same, as v4.4.4 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 131 findings: 60 UNAUDITED & 71 OFFPOLICY. The base gives 90, all UNAUDITED | 131, 60 & 71; 90 at v4.4.4 | ✓ |

## Suites, as re-run by the Inspector

T-HRCONVERT2-009, `hrconvert2-run-suites.sh --rounds=10`, from the release tree. It runs each canon suite inside T-HRPROPRIETARY-008, & test_install inside T-HRPROPRIETARY-009, & HRConvert2's own four once. **ALL PASSED, 174 suite runs**, as the Evidence says.

| Suite | Checks, every round | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRPROPRIETARY-022 test_approvals | 102 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-011 test_events | 440 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 65 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | Skipped | HRConvert2 carries no Quarantine pipeline | ✓ |
| T-HRPROPRIETARY-019 test_starter | Skipped by the runner. 36 of 36 from canon's Starter assembled from `5c3eb01`, whose copy is the release's byte for byte | Skipped | ✓ |
| T-HRCONVERT2-001 addresses | 20, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-002 command lines | 16 vectors, 0 wrong, 0 disagreements, 0 case sensitivities, 5 of 5 planted answers caught | Pass | ✓ |
| T-HRCONVERT2-003 `redeclare()` idioms | 4, 0 failing | Pass | ✓ |
| T-HRCONVERT2-004 OpenSCAD | 18 evasions & 11 rewrites, 0 wrong | Pass | ✓ |

- **1,851 canon checks a round, 18,510 in ten.** On the base, by the same command, one round gave the same counts, but test_install's 69, which v5.1.2's Part 17 makes 72.
- **From the installation upgraded from v4.4.4 by route A,** a copy of its Application folder ran all 17 & HRConvert2's four once, with the release's counts.
- **The installation's tools,** on installations upgraded under step 8:
  - T-HRCONVERT2-011 Part 1, the archive over `84bf094` against the release tree: 7 of 7, 72 files. Part 2: 6 of 6, from v4.4.4 & from the v4.4.3 tag.
  - T-HRCONVERT2-010: 28 of 28 on each of the five upgraded installations, where the Evidence has 29 of 29. A picture & a model were skipped, because `-v` reports neither ImageMagick nor 3D models ready here. Finding 6.
  - T-HRCONVERT2-012: 23 of 23 in every run, below.
  - T-HRCONVERT2-013 with T-HRCONVERT2-014, every fault but F06: 13 faults, 13 caught & passed again, as the Evidence says.

## Calibration under SOP-007

**T-HRCONVERT2-014, the v4.4.5 copy:** `hrconvert2-faults.txt`, blob `c3c0cdc`, SHA-256 `c4f8a0072fa460cdddc85989c81b0235b213e49c98d5746bae4b6b1a2ee3bee8`, as delivered. It differs from v4.4.4's, blob `79e4938`, in its stamp & in F11 to F13's `--expect-version`, & nothing else.

| Run of T-HRCONVERT2-013 | Seen | Exit |
| :--- | :--- | :---: |
| v4.4.5's list, every fault but F06, on the installation upgraded from v4.4.4 by route A | `13 faults, 13 caught & passed again, 0 not, 0 skipped.` Each fault found exactly once & caught by the tool it names, which printed the line it declares | 0 |
| v4.4.4's list, F11 to F13, on the same installation | F11 `NO PASS`: caught, & failing again once taken out, because its run expects v4.4.4. F12 & F13 caught & passed again | 1 |
| The Inspector's own list: a comment no tool reads changed; a text in no file; a text in its file 203 times; F01's fault with an Expect line the tool never prints; F11's fault with v4.4.4 expected; & F01's fault under another name | `MISSED`, `REFUSED`, `REFUSED`, `MISSED`, `NO PASS` & `CAUGHT`, `6 faults, 1 caught & passed again, 5 not, 0 skipped.` | 1 |

After the first run & after the last, all 1,282 files of the installation's Application & hosted folders matched their SHA-256 from before the first. **CALIBRATED on 2026-12-11, expiring 2027-01-01.** The entry is updated in this pull request.

**Every other tool is the blob REL-HRConvert2-v4.4.4 calibrated,** & its SHA-256 matches that record's:

| Tool | File | Blob | Status |
| :--- | :--- | :--- | :--- |
| T-HRCONVERT2-001 | `hrconvert2-test-addresses-cli.php` | `0015cf2` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-002 | `hrconvert2-test-cliargs-cli.php` | `5e26624` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-003 | `hrconvert2-test-redeclare-cli.php` | `1ca3853` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-004 | `hrconvert2-test-scad-cli.php` | `74c1536` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-005 | `hrconvert2-test-egress.sh` | `9c57b76` | PENDING |
| T-HRCONVERT2-008 | `diagnose-bwrap.sh` | `19b7536` | PENDING |
| T-HRCONVERT2-009 | `hrconvert2-run-suites.sh` | `75be6d2` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-010 | `hrconvert2-test-e2e.py` | `05b027c` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-011 | `hrconvert2-test-dropin.py` | `7078c03` | CALIBRATED to 2027-01-01 |
| T-HRCONVERT2-012 | `hrconvert2-test-signin.py` | `5a38185` | CALIBRATED to 2027-01-01, in Chrome Headless Shell 158 & 160 |
| T-HRCONVERT2-013 | `hrconvert2-plant-faults.py` | `1c98658` | CALIBRATED to 2027-01-01 |

**The changed canon suite, seen on HRConvert2's tree.** test_install is calibrated already. In a scratch copy of the release tree, with the Environment Core's edge address put back to `refs/heads/master.tar.gz`, T-HRPROPRIETARY-016 inside T-HRPROPRIETARY-009 failed 1 of 72, `-u=edge fetches the default branch of HRProtect & of HRConvert2 alike, & names no branch`. Put back, 72 of 72.

**Not run, & why:**
- **T-HRCONVERT2-005**, the egress test. As the web server's account, pasta did not finish within the test's own 60 seconds, & the run was stopped at 120. Nothing in this workspace has seen it pass or fail. The Evidence relies on it for nothing, & CLR-0001 bars every claim of network isolation. NCR-0011 stays open.
- **T-HRCONVERT2-006**, the Docker smoke test, runs on GitHub when the release is pushed. This workspace has no Docker. Its workflow is unchanged.
- **T-HRCONVERT2-008** is unchanged, & the Evidence relies on it for nothing.

## The sign in check, & its race

T-HRCONVERT2-012 by its registered command, through Playwright 1.63.0 for Python:
- **Chrome Headless Shell 158.0.8127.107**, which this workspace's `chromium.launch()` runs by default.
- **Chrome for Testing 158.0.8127.107** in its new headless mode, put where Playwright looks for its own build, so the tool ran unchanged.

| Installation | Headless shell 158 | Chrome for Testing 158, new headless |
| :--- | :--- | :--- |
| Upgraded from v4.4.4, route A | 23 of 23 in 9 of 9 runs, & every clean run the planter made | 23 of 23 in 6 of 6 runs |
| Upgraded from v4.4.4, routes B & C | 23 of 23, one run each | |
| Upgraded from the v4.4.3 tag, routes A & B | 23 of 23, one run each | |

- **No run failed a good tree here.** The Evidence's two failed runs, in Chrome Headless Shell 158.0.8127.36, ended in an uncaught `Route.fulfill: Fetch response has been disposed` & no count line.
  - That is the tool's own error. REL-HRConvert2-v4.4.4 traced it to the tool answering a held trade's route after the browser context had closed, which is Playwright's error, raised in the tool. It names no check of the product.
  - A product failure prints `FAIL  <check>` & then the count line, as each planted fault did here.
  - So a run that ends in a traceback without a count line is the tool's, & is run again. A run that prints a `FAIL` line is the product's until shown otherwise.
  - The tool's fix is v4.4.6's, REL-HRConvert2-v4.4.4 finding 2.
- In the full browser, Chrome itself tried to reach `framer.invalid` & Google's accounts host, & this workspace's network refused both. Every page `framer.invalid` serves comes from the tool's route inside the browser, as its usage says, & `.invalid` never resolves.

## Tag-to-tag upgrade, step 8

**The host.** Apache 2.4.58 with mod_php 8.3.6, prefork, on Ubuntu 24.04.5. FFMPEG 6.1.1 & LibreOffice 24.2.7.2 were installed from Ubuntu's archive for the test. The installer's dependency stage was not run.

**v4.4.4, as `master` holds it.** `37be228` was cloned into `/opt/HRConvert2` & installed by `-fp` from there: 890 files into `/DATA/HRConvert2/Application`, & the hosted location published. `-v` reported HRConvert2 4.4.4, Engine 5.1.1ur & 42 of 132 approvals current.

**Settings, accounts & data given.**
- Five settings changed in `config.php`: `$EnableAuthentication`, `$UserStorageQuota`, `$ApplicationTitle`, `$UpdateConnectionTimeout` & `$DeleteThreshold`.
- Three accounts, one made an administrator & one disabled.
- A file uploaded by the administrator, signed in through the page in the browser, & one by a visitor.
- The whole installation was kept as a snapshot, SHA-256 `a40ef4bbce3f2d1a887fe7f4dbb9bab5b1f5c5aaf6e7a9052806c2d2219b970b`, & each route started from it.

**Route A, the drop in test.** T-HRCONVERT2-011 Part 2, with `apachectl -k restart`: 6 of 6. `-v` reported HRConvert2 4.4.5, Engine 5.1.2ur, its Environment Core 5.1.2, the Setup Core 5.1.2 & 72 of 132 current.

**Route B, the way an installation on `'latest'` updates.** `$EnableAutoUpdates` set TRUE first, a sixth setting, because `-u` needs it.
- The installation ran its own `-u`. The network was the one thing replaced: a `curl` stand-in of the Inspector's, first on `PATH`, answered the two requests the update made, GitHub's API for the latest release with `v4.4.5`, & the tag's tarball. It answered nothing else, & was asked nothing else.
- The tarball was packed as GitHub packs a tag: the drop-in over `37be228` committed in a scratch clone, never pushed, whose tree is `094590f`, & archived with one top folder, `HRConvert2-4.4.5/`, & git's own modes, 664 & 775. SHA-256 `7a6d0a0950f75cb0d2168a1da1bab0b2beefed5c05f2f3c813c17ca493698a5f`, 896 files.
- v4.4.4's updater reported `Updated to v4.4.5.` & `6 configuration setting(s) were carried over.`, & kept the old installation in `Last-Installed-Version`.

**Route C, the drop in as INSTALLATION_INSTRUCTIONS says it.** By hand: `tar --touch` keeping `config.php` & leaving out `.github`, `--config --repair`, which wrote nothing, & `-fp`. No restart. The next page request was served by Engine 5.1.2ur, as the web log says.

**From the v4.4.3 tag,** the path of an installation on `'latest'` today, because no v4.4.4 tag exists. `84bf094` was installed the same way, 884 files, & given the same settings, accounts & data: snapshot SHA-256 `396a25e4abf2831cbc9998452ae03515f2123c8c7c7b9df286bf8621ec42213c`. `-v` reported 4.4.3 & 42 of 132 current.
- Route A: 6 of 6.
- Route B: v4.4.3's own `-u` against the same stand-in reported `Updated to v4.4.5.` & carried over 6 settings.

**What each of the five upgraded installations showed:**
- **It is the release.** Its Application folder is the release tree, byte for byte, but `config.php`, with no file group or other writable & every file root's. Both route B installations also hold the release's `.github`, as GitHub's tarball does, & it is not published to the hosted location.
- **Settings survived:** `config.php` is the one it had before, byte for byte.
- **Accounts survived:** `--account --list` gave the same three accounts, roles & states. The administrator's & the test account's last sign in times moved with the tests.
- **Data survived.**
  - Before each upgrade, every file in the data location outside Application was listed with its SHA-256: 41 in the v4.4.4 snapshot & 29 in the v4.4.3 one, among them the account records, the salt, the secrets, the logs & both uploaded files.
  - After each upgrade, each was there & as it was, but the logs, which had grown. The command line log kept every earlier byte, as checked on route A from v4.4.4 & route B from v4.4.3.
  - One exception, on route C: the administrator's sign in record was gone. That browser had closed at 09:33 UTC, so the sign in had ended once its key went 30 seconds untraded, & the Engine's accounts sweep, which a web request runs at most once in ten minutes, removed the record. On the restored v4.4.4 snapshot a single page request removed the same record. So that is v4.4.4's own sweep, & not the upgrade. The account & its file remain.
- **Everything passes from it.** `-v` reports 4.4.5 & 72 of 132 current on each. T-HRCONVERT2-010 gave 28 of 28 & T-HRCONVERT2-012 23 of 23 on each, & the planter & the suites ran from route A's as above.

Routes B & C rest on the Inspector's own hands & stand-in, registered nowhere, so each route is a reading. The tools run on the installations are registered, & their passes count. SOP-005's field test, on a real installation that has been on the previous tag, remains the Owner's. NCR-0020 item 3.

## Claim clearances, step 9

- **CLR-0001, the bubblewrap sandbox: re-confirmed for v4.4.5.**
  - v4.4.5 changes no pipeline, no sandbox code & no setting. Over v4.4.4, `engine.php` changes four lines: its two stamps, the Environment Core's pin & the help's `-u=edge` row. The Environment Core changes the edge address & comments, & the Setup Core & the config template their stamps & comments.
  - `config.php` is v4.4.4's byte for byte: `$RequireSandbox` is TRUE & `$RequireSandboxOnDocker` FALSE by default. `convertCore.php` changes only its version & its two pins, so `getSandboxProfiles()` is unchanged.
  - `README.md` is unchanged: line 166 starts the container with `--cap-add SYS_ADMIN`, & line 169 says what is refused or unprotected without it. INSTALLATION_INSTRUCTIONS' Docker option is unchanged.
  - AUD-0003's trace of convention 22 at eight call sites stands, because no call site changed.
  - Bubblewrap's renewed condition holds for the release's Engine: the sandbox code is v5.1.1's.
  - **NCR-0018 is unchanged & still open.** `config.php`'s comment on `--Require Sandbox On Docker--` still gives `--security-opt seccomp=unconfined` & `apparmor=unconfined`, & `DOCKER_BUILD_INSTRUCTIONS.txt` & the Dockerfile are unchanged. The clearance follows the README, as its note says, & v4.4.5 gives no ground to suspend it.
- **CLR-0002, no cookies, database, CDN, analytics or telemetry: re-confirmed for v4.4.5.**
  - No `setcookie`, `document.cookie`, `localStorage`, `sessionStorage`, `mysqli`, `PDO` or `sqlite` in the application's PHP or JavaScript, & none in any added line.
  - v4.4.5 changes no page, script, style or language file. A fresh visitor's upload & sign in pages, in both interfaces, made 84 requests in Chrome Headless Shell 158, every one to `localhost`. That count is a reading.
  - The one outbound address the change touches is the edge update's, which moves from `archive/refs/heads/master.tar.gz` to `archive/HEAD.tar.gz`, on GitHub, for updates only.

## Traceability

- **Every file is accounted for.**
  - The CHANGELOG entry names the stamps, the Engine v5.1.2 cores & `engine.php`, the 72 sections in 28 records, test_install & test_starter, the fault list, ABOUT_NETWORK_ISOLATION, & the six other documents.
  - `Resources/Engine/config-template.php` & `Documentation/Build/Tests/README.txt` are not named in it, & the reconciliation file names both as canon's.
- **Every CHANGELOG line matches a change.** "Each record keeps HRConvert2's own facts" is true of every facts block. "72 sections in 28 records" & "runs to 01/01/2028, but PyMeshLab's" match the records.
- **Stamps,** each the rule the notes name:
  - `convertCore.php`'s header & `$HRConvertVersion`, & `Resources/versionInfo.php`: v4.4.5, rules 1 & 2.
  - `engine.php` & `$RequiredEngineVersion`: v5.1.1ur to v5.1.2ur, rule 6. `$RequiredSetupCoreVersion`: v5.1.0 to v5.1.2, the Setup Core's own stamp, rule 3. The Environment Core's pin in `engine.php`: v4.3.3 to v5.1.2, as canon's. T-HRPROPRIETARY-001's `pins` check passed.
  - The Environment Core, the Setup Core & the config template carry canon's v5.1.2, byte for byte.
  - `hrconvert2-faults.txt`: v4.4.5, & the version F11 to F13 expect, rules 2 & 3.
  - The records keep v5.1.0, the approvals tool's version, which the tool writes.
  - The interfaces stay v4.4.4, the language packs v4.3.0 & `config.php` v4.2.8, each unchanged.
  - The documents keep their stamps, as in v4.4.4. The four Engine documents v4.4.5 changes keep canon's, as canon itself did when v5.1.2 & v5.1.3 changed them: ABOUT_COMMAND_LINE_ARGUMENTS.txt v3.7.8, ABOUT_NETWORK_ISOLATION.txt v3.9.0, ERROR_DESCRIPTIONS.txt v3.9.7 & DEVELOPMENT_NOTES.txt v4.0.6. NCR-0020 item 5, the Owner's call.
- **The three documents** are present. No brief is needed.
- **The reconciliation file against the diff.**
  - `engine.php`: a three way merge of v4.4.4's changes onto canon v5.1.2 gives the release's file, but for its conflicts & one line. The stamp & `$EngineVersion` take v5.1.2ur. The old `-h` block v4.4.4 replaced is dropped, so canon's new `-u=edge` wording goes instead into the table's own row, v4.4.4's, which now says the default branch. It differs from canon v5.1.2's by the 311 lines it differed from v5.1.1's by, & nothing else, as the file says.
  - ABOUT_COMMAND_LINE_ARGUMENTS.txt, ABOUT_NETWORK_ISOLATION.txt, ERROR_DESCRIPTIONS.txt & DEVELOPMENT_NOTES.txt are each v4.4.4's with canon's v5.1.2 to v5.1.4 hunks merged without a conflict, & DEVELOPMENT_NOTES.txt adds HRConvert2's own note.
  - The records, the Tests, & what was not taken, ENGINE_CHANGELOG.txt, README.txt & Example/, are as it says.
  - Two statements are wider than the files: "the three cores & the template above" are two cores & the template, & "the 14 records that differ from canon's" are 13 now. Finding 4.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRConvert2` beside HRProprietary `main` at `5c3eb01`, HRCloud3 `45847f0`, HRProtect `d650759` & ScanCore `e943097`, gave **0 failures**. HRConvert2's six shared tools are canon's byte for byte, & its policy links resolve. The two UNRECON lines are HRProtect's, declared, & not this release's. `drift_check.py` is registered nowhere (NCR-0015), so this is a reading.

The manifest does not reach the Engine, so the Engine was compared with canon's at `5c3eb01` directly:
- `engine.php` is the only file of `Resources/Engine` & `Resources/Kernel` that differs from canon's, & the reconciliation file declares it.
- The Engine documents v4.4.5 changes, & the approval records that differ, are declared there too.
- What canon holds & HRConvert2 does not take, ENGINE_CHANGELOG.txt, README.txt & Example/, is declared as before.

No drift is undeclared.

## Embargo read

Read against the Owner's private list of open embargoes:
- the status notes whole, the changed-files list & the CHANGELOG entry;
- every added line of the 46 files changed over v4.4.4, the 72 renewed sections among them.

In the Inspector's reading, nothing the archive adds identifies any open embargo. The renewed sections are canon v5.1.4's text, already public on canon's `main`.

The status notes are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The Inspector's reading of them went to the Owner privately, in the inspection chat.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line:** `engine.php`, `convertCore.php`, `versionInfo.php`, the Environment Core, the Setup Core, the config template, test_install, test_starter, the Tests README, the fault list, & the eight changed documents. `diff -ru` of `37be228` & the release tree gives 45 hunks in those 18 files & 131 in the 28 records. No added line ends in white space, & no file starts with a BOM.

**The Engine's change.**
- `-u=edge` resolves to `https://github.com/<repository>/archive/HEAD.tar.gz`, which GitHub serves from the default branch. HRConvert2's is `master`, so what edge installs here does not change.
- A tag & `latest` resolve as before. `latest` is the one target that asks the network before downloading.
- The address reaches curl through `escapeshellarg()`, in `downloadUpdatePackage()`, which is unchanged.
- test_install's Part 17 holds both: it failed when the address was put back to `master` in this tree, above.

**The records,** read by section against canon's, as *Approvals* says. The PyMeshLab section's condition names its end, 01/01/2027.

**INSTALLATION_INSTRUCTIONS' new paragraph** says the drop-in needs no repair, which route C bore out, & explains PyMeshLab's expiry & WO-0007. Finding 5 qualifies its "after that day".

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1, 2, 7 & 8.* No function, template or page is added or changed.
- *Convention 11.* Every code change is in the CHANGELOG entry.
- *Conventions 18, 21 & 22.* No cookie, store, input or dependency command is added, & the one outbound address the change touches is GitHub's, as before.
- *Every shell argument through `escapeshellarg()`.* The edge address does, as above.

**Seen while upgrading, & not the release's.** `$ApplicationTitle` set in `config.php` does not reach the page. `buildGUI()` in `convertCore.php` does not take it as a global, so `header.php` prints the language pack's default. Both interfaces showed "Convert Anything!" on installations of v4.4.3, v4.4.4 & v4.4.5 that set it, & the setting's comment says it is the title shown. It is so since v4.3.1 at least. v4.4.5 does not touch it. Finding 7.

## Open items

- **REL-HRConvert2-v4.4.4's findings.**
  - 2, 4, 5, 6, 7 & 11 are unchanged in v4.4.5. The notes put them to v4.4.6, & v4.4.5 claims none fixed.
  - 1: v4.4.5 changes no page, so no HTML evidence is asked of it. HRConvert2 still has no page validation tool (NCR-0020 item 1).
  - 3 is corrected by #44, which names the archive by its SHA-256.
  - 8 & 9 are corrected in these notes: the browser, its build & its mode are named, & the checkers ran by register ID & command.
  - 10's freeze is recorded, & the notes are out of date again. Finding 3.
  - 12 is the Owner's call, & 13 the host's, as before.
- **NCR-0011:** the egress test did not finish here either. Stays open. Dated note.
- **NCR-0018:** unchanged & open. See step 9.
- **NCR-0017:** seen on HRConvert2, & now written into an administrator's document. Finding 5. Dated note.
- **NCR-0016:** item 3, HRConvert2's records pair canon's answers with HRConvert2's facts. Item 4, HRConvert2's `--check` judges every section its records hold. Dated note.
- **NCR-0009:** HRConvert2 carries canon's `bisect.sh` & canon v5.1.3's account of it. HRConvert2's part is met. Dated note.
- **NCR-0010:** HRConvert2's part is complete but for HTML, NCR-0020 item 1: #25's entries are on `main` at `2f9473c`.
- **NCR-0019:** items 1 & 2 are met for v4.4.5. #44 was opened with the delivery & names it by SHA-256, & the notes name the browser.
- **NCR-0020:** item 2, the mode is named, & no run failed a good tree here. Item 3, step 8 again rests on the Inspector's own stand-in for `'latest'`. Item 5, canon keeps its own stamps on the documents it changes as well. Dated note.
- **NCR-0004 & WO-0002:** HRConvert2 now carries the default branch edge address. It was never affected.
- **NCR-0012:** the approvals tool is canon's, unfixed. It ran with `--check` & `--states`, & `--refresh` once in a scratch copy, as a reading.
- **NCR-0006:** the claude.ai Project instructions given with this inspection point to canon's conventions & keep no copy, as its correction asks. Its closure is the Quality Manager's.
- **WO-0003:** HRConvert2 has taken batches A to D, & its `--states` agrees with canon's. HRConvert2's part is done when v4.4.5 is pushed.
- **WO-0007:** HRConvert2 has no ABOUT document for the Model pipeline, so the "until it ships" sentence is in INSTALLATION_INSTRUCTIONS' note for this drop-in.
- **WO-0008 & R-001:** the 71 OFFPOLICY lines wait on WO-0008. PyMeshLab lapses for the tool on 01/02, & for the Engine at midnight UTC, which is 19:00 on 01/01 in New York.
- **CAPA-0001:** HRConvert2's header check & browser probe caught F12 to F14 again on v4.4.5.
- **Holds:** none is open, & none names HRConvert2.
- **Tags & timing:** SOP-005 wants a week on the default branch before the tag, unless the Owner counts this a security fix. The Owner wants the tag before 01/01/2027, so v4.4.5 should be pushed by 12/24. The upgrade from the previous tag, the one condition this inspection can meet, was tested from v4.4.3, & from v4.4.4 should it be tagged first.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The hand-off says v4.4.4 is tagged, & it is not.** On 2026-12-11 at 10:07 UTC the newest tag is v4.4.3, `84bf094`, & `master` is `37be228`. Step 8 was done from both, so either tagging order is covered. If v4.4.4 is never tagged, an installation on `'latest'` goes from v4.4.3 straight to v4.4.5, the route tested here. Systemic: NCR-0021 item 2. | Minor | No |
| 2 | **TR-HRConvert2's header names the wrong tree for this archive "as it stands".** It says `13b8bcf`, with 14 mode changes. This archive carries those 14 files at 755, the base's modes, so as unpacked it gives `094590f`, the tree the header names for the base's modes. `13b8bcf` is the tree only with those 14 at 644. Corrected in this pull request, so the commit pushed is checked against `094590f`. | Minor | No |
| 3 | **The status notes are out of date.** They say v4.4.4 is not pushed & waits in #181, & that #44 is a draft. #181 was merged as `37be228` at 03:56 EST, after the freeze, #43 & #44 are merged, & v4.4.4 is not tagged. Correct them before they are published. Systemic: NCR-0021 item 3. | Minor | No |
| 4 | **Three statements about how the records were taken say more than the files do.** The notes, DEVELOPMENT_NOTES.txt & the reconciliation file say the 14 records that differed from canon's carry HRConvert2's own facts. 13 do. The Image record differed only in ImageMagick's answers & is canon's byte for byte now. The reconciliation file's "three cores & the template" are two cores & the template. The records themselves are as the CHANGELOG says. | Minor | No |
| 5 | **INSTALLATION_INSTRUCTIONS says `-v` reports PyMeshLab's lapse "after that day".** The Engine judges the day in PHP's zone, so on a New York host with PHP in UTC `-v` reported `3D Model LAPSED, PyMeshLab` from 19:00:05 on 01/01, the day itself, while the tool waits for 01/02. True in UTC only. NCR-0017's correction is canon's, & the sentence could name the zone until then. | Minor | No |
| 6 | **T-HRCONVERT2-010 gives 28 of 28 here, where the Evidence has 29 of 29.** Both skip the picture. This host also skips the model, because it has none of HRConvert2's own model tools, & the tool counts no check for a skipped kind. The host's, not the release's, as REL-HRConvert2-v4.4.4 finding 13. | Minor | No |
| 7 | **`$ApplicationTitle` does not reach the page,** in v4.4.3, v4.4.4 & v4.4.5. `buildGUI()` does not take it as a global, so the page shows the language pack's default, though `config.php` says the setting is the title shown. Not touched by v4.4.5. For the HRConvert2 chat, in its next release. | Minor | No |
| 8 | **TR-HRProprietary lags three canon pushes.** It names `6235cad` for every entry, calls test_install's & test_starter's v5.1.2 copies "not at a commit yet" & `bisect.sh` "not at `6235cad`", though `eaf8d29`, `85e2236` & `5c3eb01` hold them. HRConvert2 v4.4.5 relies on those copies. Each is the copy calibrated, byte for byte, so the evidence counts. Systemic: NCR-0021 item 1. | Minor | No |

## Decision

**PASS.** The archive is what its notes say it is.
- Over `37be228` it changes the 46 files the notes name, & over `84bf094` the 72 its list names. Both give one tree, `094590f`.
- Every gate gives the Evidence's result, & every suite passes, ten rounds, 174 runs, with the Evidence's counts.
- **The approvals are canon v5.1.4's,** which the Owner approved on 12/10:
  - each of the 72 renewed sections takes canon's answers byte for byte, & no renewal was left behind;
  - every facts block is HRConvert2's own & unchanged, & nothing else in any record moved;
  - the registered tool gives canon's state for all 66 dependencies the two name.
- **The turn of the year** lapses PyMeshLab alone, by the tool on 01/02 & by the Engine at midnight UTC.
- The one tool that changed, T-HRCONVERT2-014, is calibrated here, & every other tool the Evidence relies on is the copy already calibrated.
- **Step 8.** An installation of v4.4.4, & one of the v4.4.3 tag, each with settings, accounts & data, became the release by the drop-in test & by its own `-u` on `'latest'`, & v4.4.4's by the documented drop-in too. Each kept its settings, accounts & data, & passed every check run on it.
- CLR-0001 & CLR-0002 are re-confirmed. No drift is undeclared, & nothing the archive adds identifies an open embargo.

The eight findings are minor, & none blocks.
- Findings 1, 3 & 8 are systemic, & go to NCR-0021.
- Finding 2 is corrected in this pull request.
- Findings 4, 5 & 7 are the product team's, in its next release. Finding 5 waits on NCR-0017 in canon.
- Finding 6 is this host's.

The tag waits for the Owner's acceptance, & for SOP-005's week on the default branch unless the Owner decides otherwise. To land before 01/01/2027 it should be pushed by 12/24. The commit pushed should have tree `094590f`, & TR-HRConvert2's T-HRCONVERT2-014 entry takes that commit.
