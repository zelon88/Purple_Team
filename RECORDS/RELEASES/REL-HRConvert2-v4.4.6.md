# REL-HRConvert2-v4.4.6

**ID:** REL-HRConvert2-v4.4.6
**Product:** HRConvert2 v4.4.6: the Model pipeline on Assimp & trimesh 5.2.4 in PyMeshLab's place, under a new `trimesh` sandbox profile; the manifest's trimesh entry; PyMeshLab's pipeline parked whole in `Resources/Pipelines/UNAPPROVED`; a refusal at upload for a name that is not UTF-8; HRC2-SignIn.js's rule for a form sent out of the page; the page fixes T-HRCONVERT2-015 & the hand inspection found; & tools 010 to 015
**Engine:** canon v5.1.2, stamped v5.1.2ur, as in v4.4.5. `engine.php` is the only file of `Resources/Engine` & `Resources/Kernel` that differs from canon's at `5c3eb01`, & the reconciliation file declares it. The kernel is canon's v5.1.0.
**Result:** HOLD, [HOLD-0004](../HOLDS/HOLD-0004.md)
**Inspected:** 2026-12-11
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat, compacted once during the inspection.
**Built by:** Claude Opus 5.5 at maximum effort, in the HRConvert2 chat that built v4.4.5, one session, compacted during the round, from the status notes
**Scope:** Patch, by SOP-005 rule 1. The hand-off asked for every step & every suite, because v4.4.6 replaces a dependency & its sandbox profile, changes the manifest, adds a refusal at upload & changes a security control. So every step was done & every suite ran ten rounds. A tag is planned, so step 8 was done from v4.4.5 at `8c1df5a` by three routes & from the v4.4.4 tag by one.
**Linked:** [HOLD-0004](../HOLDS/HOLD-0004.md), [NCR-0022](../NCR/NCR-0022.md), [NCR-0021](../NCR/NCR-0021.md), [NCR-0020](../NCR/NCR-0020.md), [NCR-0018](../NCR/NCR-0018.md), [NCR-0017](../NCR/NCR-0017.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0012](../NCR/NCR-0012.md), [NCR-0011](../NCR/NCR-0011.md), [NCR-0010](../NCR/NCR-0010.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [CLR-0001](../CLEARANCES/CLR-0001.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [WO-0007](../../WORK_ORDERS/WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md), [TR-HRConvert2](../../REGISTERS/TOOLS/TR-HRConvert2.md), [REG-003](../../REGISTERS/HAND_INSPECTION.md), [REL-HRConvert2-v4.4.5](REL-HRConvert2-v4.4.5.md), [REL-HRConvert2-v4.4.4](REL-HRConvert2-v4.4.4.md), Purple_Team pull request #52

## Received

- `HRConvert2-v4.4.6.tar.gz`, SHA-256 `fe767a6a304b52193a31fc0881bc8f08ed80f686f447856d547cd9fb8e4c9bca`, 948,524 bytes, the SHA-256 Purple_Team #52 names.
  - 65 files, owned 0/0, every name under `./`. No folder entry, no link, no absolute path & no `..`.
  - 39 files mode 644 & 26 mode 755. Each of the 56 changed files keeps `8c1df5a`'s mode, & each of the 9 new files is 644.
  - Every file is dated 2026-12-11 13:19:35 to 13:19:36 EST: after the Owner's waiver at 12:26, & before the notes' account of 13:35.
  - No `Resources/config.php`.
- `HRConvert2-v4.4.6.changed-files.txt`, SHA-256 `b32ada1c26ee26f9dc41372e4a2505d21174d1ec7c16529cf29dd01662ef660e`. It names the 65 files the archive holds, 9 new & 56 changed, & no other.
- The status notes, `HRCONVERT2_V446_STATUS.md`, SHA-256 `045bc34c353084b208e09c0b6cca8673de2c16e7616fb409ae5a92452dd6ef06` as received, with Evidence. The Project's copy was the same text when this record was written.
  - They name every stamp & the rule behind it, the model & effort, the browser, its build & its mode, & a hand inspection.
  - **They carry no audit & security brief.** v4.4.6 changes a security control, & SOP-005 asks for one. Finding 2.
- The CHANGELOG entry, `Documentation/CHANGELOG.txt` COMMIT 12/11/2026, & the Engine reconciliation file's v4.4.6 section, both in the archive.
- **The freeze.** There was no stop for it. The notes record, in place of a freeze sentence, the Owner's words of 12/11/2026 at 12:26, word for word: "Let's do it as suggested in 446 with a quality pass on the UI. Then we keep going with it in 447. Name UNAPPROVED. You can do 446 as suggested with quality pass and immediately start testing no freeze. BTW we clarified what freeze means". The waiver is the Owner's. The notes hold to it: the archive was built & tested after it, & every file in it is dated after 12:26.
- **Where things stand,** read from the repositories at 19:03 UTC & again at 20:39 UTC, against the notes' account of 13:35 EST:
  - HRConvert2 `master` is `8c1df5a`. The newest tag is v4.4.4, at `37be228`, then v4.4.3 at `84bf094`. v4.4.5 is pushed & not tagged. Nothing of v4.4.6 is pushed. As the notes say.
  - Purple_Team `main` is `f7b62d2`, & #52 is open at `8a7453c`. As the notes say.
  - "GitHub's latest release is v4.4.4" could not be read: `api.github.com` answered this workspace 403. The newest tag is v4.4.4, which is consistent with it.
- The tools:
  - Purple_Team #52, open, registers T-HRCONVERT2-005 & 010 to 014 PENDING for their v4.4.6 copies & adds 015, the page tool, PENDING, each naming this archive by its SHA-256 & its blob in it. Every blob is the one #52 names. See *Calibration*.
  - Canon's checkers, harnesses & 19 suites are canon's at `5c3eb01`, byte for byte, as in v4.4.5.
- The hand-off:
  - Base: HRConvert2 `master` at `8c1df5a`, the merge of pull request #182, v4.4.5 (`dbf0116`). Its tree is `094590f`, the tree REL-HRConvert2-v4.4.5 passed. Confirmed.
  - Every step & every suite. Install trimesh by the documented command & see pip check the pin. Every model route, the refusals, a point cloud & the three kinds of file the notes name. UNAPPROVED. The approvals, with the registered tool & `--states`, & WO-0007. Every tool's blob, & each tool the release relies on calibrated. The hand inspection against the diff. The open items. The reconciliation file against the diff. Step 8, from `8c1df5a` & from the newest tag. Step 9, CLR-0001 & CLR-0002.
  - Ask the Owner privately about open embargoes before passing. See *Embargo read*.
  - Fix nothing.
- **The base,** a `git -c tar.umask=022 archive` of `8c1df5a`: SHA-256 `01b1b4d42f2ed47050aa14a6c3a9afbc57cacb5d4da1efa91d4e5aeb311283f2`. 896 files & 128 folders: 609 files 644, 287 files 755, & nothing group or other writable. Its git tree is `094590f`.
- **The tree inspected.**
  - Unpacked over the base, keeping `config.php`, the archive gives 905 files: exactly its 65 changed or added, & nothing removed. No mode changes, & nothing group or other writable.
  - Committed as it is unpacked, that is git tree `2ce2b2ba82a10240b2b684844b48418e2f38d24e`. The commit pushed as v4.4.6 can be checked against it. TR-HRConvert2's header names it in this pull request.
  - `diff -ruN` of the base & the release tree: 2,928 lines added & 762 removed.

## Approvals, as the hand-off asks

### 1. What moved, record by record

Read section by section, byte for byte, against v4.4.5's records, with a comparison script of the Inspector's. The script is registered nowhere, so this is a reading of the files, & the files are what it reads.

- **The Model record.** PHP XML, PyMeshLab, libGL & libOpenGL are gone. trimesh is new, NOT YET AUDITED. NumPy 3.14's & Python 3.14's facts changed, their Purpose naming trimesh. Every other section, & every approval block & audit answer in the record, is v4.4.5's byte for byte.
- **The Ebook record.** libOpenGL's facts alone changed: its Subsystem is Ebooks, & its Purpose names Calibre. Its audit answers, which still name PyMeshLab's readers, did not change. The section is unaudited.
- **Nothing else moved** in any of the 29 records: every header, every *About This Record*, every section's place, every approval block & every audit answer elsewhere is v4.4.5's, byte for byte.
- A 30th record, `UNAPPROVED/ModelMeshLab/DEPENDENCY_APPROVALS.txt`, is v4.4.5's Model record byte for byte. Neither `--check` nor `--states` reads it.

### 2. `--states` & `--check`, by the registered tool

T-HRPROPRIETARY-005, inside T-HRPROPRIETARY-008, on the release tree & on the base.

| | Sections | Current | Never audited | `--check` findings |
| :--- | ---: | ---: | ---: | :--- |
| HRConvert2 v4.4.6 | 129 | 71 | 58 | 129: 58 UNAUDITED & 71 OFFPOLICY |
| v4.4.5, the base | 132 | 72 | 60 | 131: 60 UNAUDITED & 71 OFFPOLICY |

The one difference is the Model record's. It loses PyMeshLab, current to 01/01/2027, & PHP XML, libGL & libOpenGL, each unaudited, & gains trimesh, unaudited. The Evidence gives the same.

### 3. A refresh

`--refresh` & `--readme` in a scratch copy of the release tree rewrote all 29 records & 28 READMEs byte for byte, & touched nothing in UNAPPROVED. That is the tool's write mode, which no calibration covers (NCR-0012), so this is a reading. `--help` ran the write mode too, as NCR-0012 says.

### 4. WO-0007, & whether the new pipeline is approved

WO-0007 asks for "every dependency it runs declared, audited & approved before it ships". The new Model pipeline runs Assimp, trimesh, Python 3.14 & NumPy, through Bubblewrap, & pip installs trimesh.

- **trimesh is not approved.** Its section is NOT YET AUDITED.
- **NumPy's, Python 3.14's & pip's approvals do not cover what they serve now.** Each is current to 01/01/2028, & each condition names PyMeshLab as the one thing it serves:
  - NumPy 3.14: "imported by PyMeshLab inside the pymeshlab sandbox profile & by nothing else", & "A fresh audit is due if anything but PyMeshLab imports it." trimesh imports it now, under the trimesh profile.
  - Python 3.14: "used only to run PyMeshLab under the pymeshlab sandbox profile." It runs trimesh now.
  - pip 3.14: "used only to install NumPy & PyMeshLab into Python 3.14 during setup." It installs trimesh now.
- **Neither the notes nor any record shows the Owner's approval.** The notes list each as open: "Each is an approval chat's audit & your approval."
- **The Engine cannot see it.** It reads an approval's status & expiry, & not its condition (NCR-0016 item 3), so `-v` counts all three current. With `--Require Current Dependency Approvals--` set TRUE, `-v` withheld the Model pipeline for "Grep & trimesh hold no current approval", & for nothing else. Once trimesh & Grep are approved, the Engine offers the pipeline, whatever the three conditions say. `config.php` was put back byte for byte afterwards.
- Assimp & Bubblewrap are current to 01/01/2028, & their conditions are unchanged. Grep is unaudited in the Model record, as it was in v4.4.5. Whether WO-0007 holds it is the Owner's to say.

So the release ships a pipeline whose dependencies are not all approved, which WO-0007 forbids. That is HOLD-0004's ground. Finding 1.

### 5. The turn of the year

libfaketime, TZ America/New_York, PHP's zone UTC. `--check` by its registered command inside T-HRPROPRIETARY-008, whose clock was the faked one, & `-v` on the installation upgraded by route B2 below.

| New York time | T-HRPROPRIETARY-005 `--check` | The Engine's `-v` |
| :--- | :--- | :--- |
| 12/31 23:59:55 | 129 | 71 of 129 current |
| 01/01 19:00:05 | 129 | 71 of 129 current |
| 01/02 00:00:05 | 129 | 71 of 129 current |

Nothing lapses. PyMeshLab was the one approval to 01/01/2027, & no record the tools read holds it now. Every other section of the Model record runs to 01/01/2028 or is unaudited.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. Every output of 001 to 004 matched the base's line for line, but for the folder each names.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 167 PHP files | Passed | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, 169 PHP files | Passed | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | Every check passed, 72 plain text & 11 markdown documents | Passed | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 756 warnings & 420 errors each with a line of their own, & 765 documented warnings each with a call that agrees | 756 & 420, as v4.4.5 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 129 findings: 58 UNAUDITED & 71 OFFPOLICY. The base gives 131 | 129, where v4.4.5 gave 131 | ✓ |

The PHP file counts are v4.4.5's, so no parked file is linted.

## Suites, as re-run by the Inspector

T-HRCONVERT2-009, `hrconvert2-run-suites.sh --rounds=10`, on the release tree. **ALL PASSED, 174 suite runs.** The Evidence has 173 of 174.

| Suite | Checks, every round | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRPROPRIETARY-022 test_approvals | 102 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-011 test_events | 440 | Pass ×10, & 60 more rounds alone | The Evidence has one failed round, 436 of 440. Below |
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
| T-HRPROPRIETARY-019 test_starter | Skipped by the runner | Skipped | ✓ |
| T-HRCONVERT2-001 addresses | 20, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-002 command lines | 16 vectors, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-003 `redeclare()` idioms | 4, 0 failing | Pass | ✓ |
| T-HRCONVERT2-004 OpenSCAD | 18 evasions & 11 rewrites, 0 wrong | Pass | ✓ |

The Evidence gives the runs, & test_install's 72, & not each suite's count. Every count here is the one REL-HRConvert2-v4.4.5 recorded, & canon's suites, harnesses & tests are canon's at `5c3eb01`, byte for byte.

**test_events, & whose failure it is.** The Evidence's one failure, in round 2, kept 999 of 1000 events when four writers began a new day's record at once.
- Not reproduced here: 70 rounds on the release tree passed, 10 in the full run & 60 alone.
- The cause the notes give is in canon's kernel, which the release carries byte for byte: `openFileWithoutFollowing()` calls `lstat()`, finds no file, & creates it with `fopen(…, 'xe')`. Where another writer made the file in between, that `fopen()` fails & the event is lost. Read in the code, the window is there as described.
- So it is canon's failure, not the product's & not the tool's. The tool reported it truly. The reconciliation file leaves it for canon with a fix. Finding 10.

A first full run was cut short in round 4 by a restart of this workspace, with 71 passes & no failure, & is not counted. The Evidence's suites ran on the first cut over `37be228`, whose tree, the notes say, differs from the final one in the fault list, CHANGELOG, DEVELOPMENT_NOTES & the reconciliation file alone. These ran on the final tree.

## Calibration under SOP-007

Every blob is the one #52 names:

| Tool | File | Blob | Here |
| :--- | :--- | :--- | :--- |
| T-HRCONVERT2-005 | `hrconvert2-test-egress.sh` | `4bf22c4` | Could not run. Below |
| T-HRCONVERT2-010 | `hrconvert2-test-e2e.py` | `911432c` | CALIBRATED |
| T-HRCONVERT2-011 | `hrconvert2-test-dropin.py` | `d83c2cc` | CALIBRATED |
| T-HRCONVERT2-012 | `hrconvert2-test-signin.py` | `64fef1b` | CALIBRATED, with two paths it does not check. Below |
| T-HRCONVERT2-013 | `hrconvert2-plant-faults.py` | `e75c268` | CALIBRATED |
| T-HRCONVERT2-014 | `hrconvert2-faults.txt` | `f41e116` | CALIBRATED |
| T-HRCONVERT2-015 | `hrconvert2-test-html.py` | `9d4e703` | CALIBRATED |

T-HRCONVERT2-001 to 004 & 009 are blobs `0015cf2`, `5e26624`, `1ca3853`, `74c1536` & `75be6d2`, calibrated by REL-HRConvert2-v4.4.4 to 2027-01-01. 008 is `19b7536` & 006's workflow `f6b6da0`, unchanged.

**Browsers.** Playwright 1.63.0 for Python, on every browser run:
- **Chrome Headless Shell 158.0.8127.107,** which this workspace's `chromium.launch()` runs by default. Every run below names no other browser.
- **Chrome for Testing 158.0.8127.107 in its new headless mode,** put where Playwright looks for its headless shell, so a tool ran unchanged. Named where used.
- The Evidence ran Chrome Headless Shell 158.0.8127.36.

**Each tool, seen to pass, to fail on a planted fault, & to pass again.**

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| 010 | 31 of 31 on routes A, B & C below, the picture skipped, every model route converted | F11 `FAIL  1.8`, F12 & F13 `FAIL  2.3`, F19 `FAIL  2.5 a model in stl converts over HTTP to ply`, & the Inspector's I07, the bridge's middle file written as a 3ds, `FAIL  2.5` | Each, with its fault taken out |
| 011 | Part 1, 7 of 7, 65 files. Part 2, 7 of 7 from v4.4.5 | Part 1: an archive without `hrconvert2-test-html.py`, `FAIL  1.5`; one holding `Resources/config.php`, `FAIL  1.1` & `FAIL  1.3`; a release folder with a CHANGELOG line added, `FAIL  1.7`. Part 2: an archive whose `convertCore.php` does not parse, `FAIL  2.4`, `2.5` & `2.8`. Each exited `1` | Part 1, 7 of 7. Part 2, 7 of 7 from the restored v4.4.5 |
| 012 | 27 of 27 on routes A, B & C, & 6 of 6 runs in Chrome for Testing's new headless mode | F07 to F10 & F14, as declared, F15 `FAIL  2.9`, F16 `FAIL  2.11` | Each, with its fault taken out |
| 013 | v4.4.6's list, every fault but F06: `19 faults, 19 caught & passed again, 0 not, 0 skipped.` | The Inspector's list of seven: `7 faults, 3 caught & passed again, 4 not, 0 skipped.`, exit `1`. Below | F15 to F20 alone, on another installation: `6 faults, 6 caught & passed again, 0 not, 0 skipped.` |
| 014 | Every fault but F06 found exactly once & caught by the tool it names, which printed the line it declares | A fault whose text is in no file, `REFUSED`, never planted | As 013 |
| 015 | 36 of 36 in the installation's own language, by vnu 26.01.03 & by 26.12.9; 936 of 936 with `--languages=all` | F17 `FAIL  2.1` as sent, F18 `FAIL  3.2` as drawn, F20 `FAIL  1.3` console, & the Inspector's I06, the Original taskbar's name, `FAIL  2.1` in Original | Each, with its fault taken out |

After each planter run, every file of the installation's Application & hosted folders matched its SHA-256 from before the run: 1,291 files on route A's installation & 1,296 on route B2's.

**The Inspector's own list, I01 to I07,** planted by T-HRCONVERT2-013 on route A's installation:
- I01, `HRC2-SignIn.js` no longer reading the page's base target: **MISSED** by 012.
- I02, the `submit()` path no longer taking out a key an earlier sending left: **MISSED** by 012.
- I03, a comment changed: `MISSED`, as it should be. I04, a text in no file: `REFUSED`. I05, F19's fault under another name: `CAUGHT`. I06 & I07: `CAUGHT`, above.

I01 & I02 each break the documented rule. With both planted, the Inspector's own browser probe, registered nowhere, saw a form sent by the base target, & two sent by `form.submit()` with a stale key, carry the key out of the page. With the file put back it saw 7 of 7 cases as the rule says. So 012 is calibrated for what it checks, & does not check two paths ABOUT_AUTHENTICATION.txt describes. Finding 3.

**CALIBRATED on 2026-12-11, expiring 2027-01-01:** T-HRCONVERT2-010 to 015, v4.4.6's copies. The entries are updated in this pull request.

**Not run, & why:**
- **T-HRCONVERT2-005,** the egress test. `--help` printed its usage & exited `0`, & `--bogus` was refused with its usage & exit `2`, as v4.4.6 says. Its real run, as the web server's account, printed its pinned address & did not finish, & was stopped at 150 seconds, exit `124`. It was seen neither to pass nor to fail. NCR-0011 stays open.
- **T-HRCONVERT2-006,** the Docker smoke test, runs on GitHub when the release is pushed. This workspace has no Docker. Its workflow is unchanged.
- **T-HRCONVERT2-008** is unchanged, & the Evidence relies on it for nothing.

## The sign in rule, a security control

HRC2-SignIn.js, the same in both interfaces, decides where a form is sent: its button's `formtarget`, else the form's `target`, else the page's `<base target>`. `_self`, `_top` & `_parent`, in any case, & an empty target keep it in the page. `_blank` in any case, & a name no frame of the page carries, send it out. A form sent out loses any key an earlier sending left in it, on the submit event & in the `submit()` override alike.

- Read whole in the diff. The rule matches ABOUT_AUTHENTICATION.txt's new paragraph.
- T-HRCONVERT2-012's 2.9 to 2.12 pass, & catch F15 & F16, above.
- The Inspector's probe, in Chrome Headless Shell 158.0.8127.107, saw 7 of 7 cases behave as the rule says: a base target naming a window; `_Blank`; `submit()` to a named window with a stale key; a button's `_blank` over the form's `_self`; " _self" with a leading space, kept in the page; `_BLANK` by `submit()` with a stale key; & a frame of the page, which keeps its key.

## The Model pipeline

**The host.** Assimp 6.0.6, HRConvert2's own build, made by the documented command. Python 3.14 could not be installed: its source is on `www.python.org`, which this workspace's network refused with 403. So **a stand-in of the Inspector's** answered as `/usr/local/bin/python3.14`: CPython 3.13.18 in a clean virtual environment holding pip 26.3.1 & NumPy 2.5.5 alone, answering `-V` as 3.14.10 so the Engine's window lets it stand in. The Evidence ran Python 3.14.10. Every check below that runs trimesh rests on that stand-in, so each is a reading. Finding 8.

**trimesh's install, by the documented command,** `sudo php convertCore.php --setup --install-depends --subsystem="3D Models"`, answered YES:
- It built Assimp, then installed trimesh with pip: `Installed 2 dependencies.` pip installed trimesh 5.2.4 & nothing else.
- The pinned wheel is 757,713 bytes & its SHA-256 is the pin. It holds no compiled code, needs Python 3.10 or later, requires NumPy alone, & is MIT.
- **pip checks the pin.** With the installed manifest's hash changed by one digit, the same command printed `trimesh FAILED`, pip's `THESE PACKAGES DO NOT MATCH THE HASHES`, expected against got, & `Installed 0 dependencies.` Put back byte for byte, it printed `Installed 1 dependency.`
- **The window.** With the installed wheel's version written as 5.3.0, `-v` called it too new, 5.2.3 outdated, & 5.2.9 & 5.2.4 OK. Put back byte for byte.
- `-v` then: `trimesh, models OK, optional`, `3D models READY`, 71 of 129 current, `3D Model NOT YET AUDITED, Grep & trimesh`.
- With trimesh taken away, `-v` said `trimesh, models FAILED, not installed, optional`. Assimp's routes still converted, obj to glb & fbx to 3ds, & the routes through trimesh were refused with 9002, as INSTALLATION_INSTRUCTIONS says. Put back.

**Every route converts.** A script of the Inspector's uploaded a small solid in each of seven formats through the page & converted it to each format the pipeline writes, over HTTP, as the page does. **91 of 91 pairs converted & looked right:** 40 by Assimp alone, 6 by trimesh alone, 33 trimesh then Assimp, & 12 Assimp then trimesh, the last two each through a glb.

**The refusals,** where `config.php` still lists the formats, as an upgraded one does:
- 3ds & dae to stl: 9005. dxf, wrl & ctm, from an stl & from an obj: 9004. trimesh never ran for any of them.
- A point cloud, a ply of no face, to stl & to off: 9000, "The model holds no face, so nothing was written.", one attempt, no file, & no work folder left behind.

**The three kinds of file the gate passes & trimesh refuses,** each passed by its gate program & each failing with 9000, nothing written: a ply whose header is Latin-1; an off holding Latin-1 text; a text stl whose first line holds a Latin-1 byte; & a binary stl one byte longer than its triangles. Read directly with NumPy & trimesh alone, each failed as the notes say.

**What the gate refuses is never read.** A short stl, an off whose face names a point it lacks, a ply whose header is broken & a stl whose Latin-1 byte makes it read as binary: each log says "The Model pipeline never opened it.", & no trimesh run follows.

**Each converter runs sandboxed.** All four call sites go through `sandboxCommand()`, trimesh under the `trimesh` profile & Assimp under `assimp`, & each profile sets RequireSandbox. The command a conversion ran was `bwrap --unshare-all`, as account 1000, with the upload's folder bound read only & the output's folder writable, under `prlimit --as=2147483648` & `timeout 300`. With `$RequireSandbox` set FALSE & bubblewrap moved aside, each of the four routes was refused with 9003 & nothing was written: the log said the trimesh profile "is never run without it" where trimesh came first, & that the conversion "cannot be isolated" where Assimp did. Put back.

**What a fresh installation offers.** The repository's `config.php`, which the drop in never carries, still lists 3ds & dae as model inputs & dxf, wrl & ctm as outputs. The convert page offers each, from `config.php`, for a model upload. Read in route B2's installation, whose `config.php` holds them: an stl was offered dxf, wrl & ctm, & a 3ds was offered conversions, & each is refused. INSTALLATION_INSTRUCTIONS tells an administrator who upgrades to take them out by hand. Nothing tells one who installs v4.4.6 fresh. Finding 4.

## UNAPPROVED

- **`UNAPPROVED/ModelMeshLab` is v4.4.5's Model pipeline, byte for byte.** `pipeline.php.parked`, `pipelineConfig.php.parked`, `DEPENDENCY_APPROVALS.txt`, `README.md` & `index.html` are v4.4.5's files. The folder's own `index.html` is the Model folder's. The v4.4.4 tag's pipeline, configuration & README are the same, & its record differs, as the README's table says.
- **Nothing in it loads.** The Pipeline Core takes only names `$EngineAcceptedPipelines` pins, through `/^[A-Za-z0-9][A-Za-z0-9_-]*$/`, which refuses a slash. With `'UNAPPROVED/ModelMeshLab' => 'v4.4.5'` added to the pin list of an installation, `-v` was the same, line for line, 18 of 18 conversion pipelines: the pin was passed over without a word. Put back.
- **Nothing in it is linted:** no file ends in `.php`, & the gates count 167 & 169 PHP files, as v4.4.5. **Nothing is refreshed:** the refresh above left it untouched. **`-v` reports nothing of it.**
- **REACTIVATE.md is accurate against v4.4.5.** Its pin, v4.3.9, & its manifest version, v4.4.1, are v4.4.5's. The three manifest entries it gives are in v4.4.5's `depends.php` word for word, & the sandbox profile is v4.4.5's `getSandboxProfiles()` entry word for word, as are its `-v` lines.
- **Its README says nothing embargoed is kept there.** Read whole, with every new text of the release. See *Embargo read*.

## The hand inspection

The notes record an SOP-006 hand inspection of the Default interface at v4.4.6, 865 lines in five files, & #52 adds it to REG-003 with "No AUD- record yet".
- **The five files count 865 lines.** `engineGui.php` is unchanged in v4.4.6.
- **Each fix is in the diff, in both interfaces:** `lang` on `<html>`; the drop zone's words written by `json_encode()` with the JSON_HEX flags; the OCR lists drawn from `$PDFWorkArr` & the document outputs; the footer's header opening with its copyright; the refusal at upload, 6000, for a name that is not UTF-8; & `JSON_INVALID_UTF8_SUBSTITUTE` in the taskbar's & the file list's `configure()`.
- **Each was seen working.** The page names its language in all 26, in both interfaces. A Latin-1 name sent by curl was refused with 6000 & not stored, & "café-note.txt" was taken. `$gui1XpsArr` & `$gui1EbkArr` are unused, as the notes say.
- **No AUD- record exists,** though SOP-006 asks one of each pass, & REG-003's row points to the private Project notes. Finding 7.

## Tag-to-tag upgrade, step 8

**The host.** Apache 2.4.58 with mod_php 8.3.6, prefork, on Ubuntu 24.04.5. FFMPEG 6.1.1 & LibreOffice 24.2.7.2 from Ubuntu's archive. The installer's dependency stage was not run, but the 3D models subsystem above.

**v4.4.5, as `master` holds it.** `8c1df5a` was cloned into `/opt/HRConvert2` & installed by `-fp` from there: 890 files into `/DATA/HRConvert2/Application`, & the hosted location published. `-v` reported HRConvert2 4.4.5 & 72 of 132 current. Given:
- Five settings in `config.php`: `$EnableAuthentication`, `$UserStorageQuota`, `$ApplicationTitle`, `$UpdateConnectionTimeout` & `$DeleteThreshold`.
- Three accounts, one made an administrator & one disabled.
- A file uploaded by a visitor, & one by the administrator, signed in through the page.
- Kept as a snapshot, SHA-256 `9981585f2df19d3aa209fcf45143803015e57bc3c6a81f9195d4364ca5a8d13e`, & each route from v4.4.5 started from it. 32 files in its data location outside Application were listed with their SHA-256 first.

**Route A, the drop in test.** T-HRCONVERT2-011 Part 2: 7 of 7. No listener runs here, so none was restarted.

**Route C, the drop in as INSTALLATION_INSTRUCTIONS says it.** By hand: `tar --touch` keeping `config.php` & leaving out `.github`, `--config --repair`, which wrote nothing, & `-fp`. No restart.

**Route B2, v4.4.5's own `-u`, as an installation on `'latest'` updates.** `$EnableAutoUpdates` set TRUE first, a sixth setting, because `-u` needs it. The network was the one thing replaced: a `curl` stand-in of the Inspector's, first on `PATH`, answered GitHub's API for the latest release with `v4.4.6`, & the tag's tarball. It was asked those two & nothing else. v4.4.5's updater reported `Updated to v4.4.6.` & `6 configuration setting(s) were carried over.`
- The tarball was packed as GitHub packs a tag: the drop in over `8c1df5a` committed in a scratch clone, never pushed, whose tree is `2ce2b2b`, archived with one top folder, `HRConvert2-4.4.6/`, & git's own modes, 664 & 775. SHA-256 `174aec62177866967f161a3e780b3bc7e7c281068968a4e34dd20988ec4add73`, 905 files.

**Route B, from the v4.4.4 tag, the whole v4.4.6 tree, as `'latest'` would take it if v4.4.5 is never tagged.** `37be228` was installed the same way, 890 files, & given the same five settings & `$EnableAutoUpdates`, three new accounts & two new uploads. Snapshot SHA-256 `e034fb522d13f8eab3e20717df3359315c2b973432754bc7ca418758b16e62fe`, 29 data files listed. `-v` reported 4.4.4, Engine 5.1.1ur & 42 of 132 current. v4.4.4's own `-u`, against the same stand-in, reported `Updated to v4.4.6.` & carried over 6 settings. The stand-in was asked the same two requests & nothing else.

**What every upgraded installation showed:**
- **It is the release.** Its Application folder is the release tree, byte for byte, but `config.php` & the release's own `DATA/index.html`. No file or folder is group or other writable, & every file is root's. `-fp` gives 286 files the tree holds at 755 mode 644, the same on routes A & B, file for file, as it does on v4.4.5. Both `-u` routes hold the release's `.github`, as GitHub's tarball does, & do not publish it. Route B's hosted location matches route A's, file for file & mode for mode, but for each installation's own sessions.
- **Settings survived.** On routes A & C, `config.php` is the one it had before, byte for byte. On B & B2, the release's `config.php` with the six settings carried over, & nothing else changed. The release's `config.php` is v4.4.4's & v4.4.5's, so no array setting was reset, & none was named.
- **Accounts survived:** the same three accounts, roles & states.
- **Data survived.** Every listed file was there & as it was, but the logs, which had grown, & which kept every earlier byte where that was checked, on routes A & B. One exception, on routes A & C: the administrator's sign in record was gone. On the restored v4.4.5 snapshot, a single page request removed the same record, & route B2, checked before any page request, kept it. So that is the Engine's accounts sweep of an ended sign in, & not the upgrade.
- **Everything passes from it.** `-v` reports 4.4.6, Engine 5.1.2ur & 71 of 129 current. On A, B & C, T-HRCONVERT2-010 gave 31 of 31 & T-HRCONVERT2-012 27 of 27. B kept v4.4.4 in `Last-Installed-Version`, root's alone, without DATA.
- **The page.** Both interfaces name their language & show "HRConvert2 - Inspected Title 446" in all 26 languages. With `$ApplicationName` changed too, pages answered 31021 until `-fp`, as the notes say, & then showed both settings in every language & interface. REL-HRConvert2-v4.4.5's finding 7 is fixed.

**Which route covers which tagging order.** SOP-005 *Tags* has v4.4.5 tagged before v4.4.6 is merged.
- If it is, an installation on `'latest'` steps from the v4.4.5 tag to v4.4.6: routes A, B2 & C from `8c1df5a`.
- If it is not, `'latest'` goes from the v4.4.4 tag straight to v4.4.6: route B.
- An installation on v4.4.4 updating once both are tagged also lands on the whole v4.4.6 tree, by route B. v4.4.5's updater differs from v4.4.4's only in edge's address, two stamps & comments, & route B2 ran it.

Routes B & B2 rest on the Inspector's own stand-in, & route C on the Inspector's hands, registered nowhere, so each is a reading. The tools run on the installations are registered, & their passes count. NCR-0020 item 3.

## Claim clearances, step 9

- **CLR-0001, the bubblewrap sandbox: re-confirmed for v4.4.6.**
  - `config.php` is v4.4.5's, byte for byte: `$RequireSandbox` TRUE & `$RequireSandboxOnDocker` FALSE by default. `README.md` is v4.4.5's: line 166 starts the container with `--cap-add SYS_ADMIN`, & line 169 says what is refused or unprotected without it.
  - AUD-0003's trace of convention 22 is re-walked for the one pipeline that changed: the Model pipeline's four call sites, above, each sandboxed. Assimp's `listext` probe runs outside the sandbox, opens no file, & is v4.4.5's, as before.
  - The new `trimesh` profile sets RequireSandbox, so in Docker without `SYS_ADMIN` it is refused, as the cleared wording's "most converters are refused" allows. Seen above, with bubblewrap away.
  - **NCR-0018 is unchanged & open,** & the clearance follows the README, as its note says.
- **CLR-0002, no cookies, database, CDN, analytics or telemetry: re-confirmed for v4.4.6.**
  - No `setcookie`, `document.cookie`, `localStorage`, `sessionStorage`, `mysqli`, `PDO` or `sqlite` in the application's PHP or JavaScript, & none in any added line.
  - A visitor's upload & file list pages, & the sign in & the signed in pages, in both interfaces, in Chrome Headless Shell 158.0.8127.107: 332 requests, every one to `http://localhost`. No cookie was set, & local & session storage & `document.cookie` stayed empty. That count is a reading.
  - The one outbound address the release adds is PyPI's file host, for trimesh's pinned wheel, which pip fetches only when an administrator runs `--setup --install-depends`. pip already reached PyPI at setup in v4.4.5, for pip & NumPy. It is neither a CDN, analytics nor telemetry, & the barred wording already bars "never connects to the internet".

## Traceability

- **Every file is accounted for.** Each of the 65 is in the CHANGELOG entry, & each CHANGELOG line matches a change.
- **Stamps,** each the rule the notes name:
  - `convertCore.php`'s header & `$HRConvertVersion`, `versionInfo.php`, both interfaces' `uiVersionInfo.php` & `$RequiredGuiVersion`, the manifest & `$RequiredDependsVersion`, the Model pipeline & its pin: v4.4.6, rules 1 to 3.
  - `engine.php` & `$RequiredEngineVersion` v5.1.2ur & the kernel v5.1.0, unchanged. `$ConfigVersion` v4.2.8, unchanged, as no required setting moved, rule 3.
  - `Resources/Contract/config-template.php` changed, its three model arrays, & keeps its header's v4.1.7, the stamp `config.php`'s own header carries. Every release that changed it from v4.2.7 kept that stamp too. The same question as the packs': NCR-0022 item 2.
  - **The language packs.** 12 pack files changed, `bn`, `es`, `fr`, `pt`, `ru` & `uk` in both interfaces, each a string's markup put right: a link's address broken by a space, a stray `<`. Each keeps v4.3.0, as do `$LanguageVersion` & `$RequiredLanguageVersion`. DEVELOPMENT_NOTES says "The packs hold the same strings as before, so they stay v4.3.0." Rule 2 has every component whose file changed take the release's number, & the notes name no rule & no word of the Owner's for this. The core holds every pack to one exact version, so restamping 12 moves the pin, by rule 3, & then all 52. Finding 6.
  - The interface files' own headers have not moved since v3.8 or v4.2, & `uiVersionInfo.php`'s header says v4.2.6 while `$GuiVersion` is v4.4.6. Both predate v4.4.6, & the notes leave them to the Owner.
- **The three documents** are present. The brief is not. Finding 2.
- **The reconciliation file against the diff.**
  - "NO ENGINE FILE CHANGES. engine.php IS STILL v5.1.2ur": true. Every file of `Resources/Engine` & `Resources/Kernel` is v4.4.5's.
  - It corrects v4.4.5's section in place, as REL-HRConvert2-v4.4.5 finding 4 asked: two cores & the template, & 13 records.
  - Its *Engine's documents* names ABOUT_AUTHENTICATION, ABOUT_QUALITY_CONTROL, ABOUT_ENGINE_CONTRACT, ABOUT_NETWORK_ISOLATION & ABOUT_THE_GATE, & each says what that file now says. It does not name ERROR_DESCRIPTIONS.txt, which gains 6000 & 9000 to 9005, nor DEVELOPMENT_NOTES.txt, which gains 186 lines, though both are canon's documents & the notes say the section "names each". Finding 5.
  - The UNAPPROVED convention, the event race & WO-0007's canon half are left for canon, as it says.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRConvert2` beside HRProprietary `main` at `5c3eb01`, HRCloud3 `45847f0`, HRProtect `d650759` & ScanCore `e943097`, gave **0 failures**. HRConvert2's six shared tools are canon's byte for byte, & its policy links resolve. The UNRECON lines are HRProtect's, declared, & not this release's. `drift_check.py` is registered nowhere (NCR-0015), so this is a reading.

The Engine was compared with canon's at `5c3eb01` directly: `engine.php` is the only file of `Resources/Engine` & `Resources/Kernel` that differs, & it is declared. The canon documents v4.4.6 changes keep canon's stamps, & two of them are not declared. Finding 5.

HRConvert2's own copy of `CODING_CONVENTIONS.txt` differs from canon's at lines 313 to 315, on time limits. It is v4.4.5's, untouched by v4.4.6. The Project's instructions point to canon's, which this inspection read.

No drift in code is undeclared.

## Embargo read

Read for open embargoes:
- the status notes whole, the changed-files list & the CHANGELOG entry;
- every added line of the 65 files, UNAPPROVED's README & REACTIVATE.md among them.

The Owner's private list of open embargoes was asked for in the inspection chat & has not been given yet. So the read against that list is not done. The release is held on other grounds, & the read is done against the list before any pass.

The Inspector's own reading of those texts found nothing that describes a weakness not already public. The new texts describe the model routes, the parked pipeline, the upload refusal & the form rule, each in this record.

The status notes are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line:** `convertCore.php`, the Model pipeline & its configuration, the manifest, the Model & Ebook records, `app-engine-config.php`, the config template, both interfaces' `header.php`, `footer.php`, `taskbar.php`, `convertGui1.php`, `convertGui2.php`, `uiVersionInfo.php` & `HRC2-SignIn.js`, the 12 packs, UNAPPROVED's eight files, the six tools & the fault list, & the 12 changed documents. Four changed lines, a number box in each file list of each interface, keep the white space they ended in before, & no line gains any. No file starts with a BOM.

**The upload refusal.** `preg_match('//u', $file) !== 1` refuses a name that is not UTF-8 with 6000, beside the checks that were there. The file list writes a stand in for such a name that arrives another way, through `JSON_INVALID_UTF8_SUBSTITUTE`.

**The trimesh program** is one line of Python, run as `python3.14 -I -c '<program>' '/in/<file>' '/out/<file>'`, every argument through `escapeshellarg()`: it loads the model as a mesh, refuses one of no face, & exports. `-I` keeps the working folder & the environment out of its imports.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* No HTML is added to the core or to the Model pipeline. The interfaces' changes draw what the core hands them: its settings, written as JSON, & the OCR lists from its arrays.
- *Conventions 7 & 8.* The Model pipeline adds two functions, `verifiedTrimeshInterpreter()` & `buildTrimeshCommand()`, each at the top level & placed by `frame`, & each under 20 lines. The parked file's functions are v4.4.5's.
- *Convention 11.* Every code change is in the CHANGELOG entry.
- *Conventions 18, 21 & 22.* No cookie or store is added. No new input is read, & an upload's name is checked once more, at upload. The one dependency command added pins its source & its hash, & every model converter is sandboxed.
- *Every shell argument through `escapeshellarg()`.* The trimesh command's are, above, & the manifest's pip command's.

**A security reading,** since the notes carry no brief:
- The form rule closes a way a key left the page, `_BLANK` & a named window, & does not widen another. The probe above shows it.
- The upload refusal takes away a name the file list could not write, & nothing else.
- trimesh is pure Python, installed by address with its hash, `--no-deps` & `--isolated`, & run sandboxed under a memory limit, with no network.
- Nothing in UNAPPROVED can load.

**Seen, & not this release's.** The approvals tool writes the Model README's trimesh line as "5.2.4 or newer", where the manifest refuses 5.3. The tool writes every minimum so & reads no maximum. Canon's, as NCR-0012's tool.

**Seen, in `-v`.** It still lists `3ds.php` & `dae.php` as "judges 3ds" & "judges dae", & ABOUT_THE_GATE says, from v4.4.6, that they "judge nothing until a reader of either comes back". No pipeline names them now. Finding 9.

## Open items

- **REL-HRConvert2-v4.4.4's findings, which v4.4.6 claims.**
  - 1: met. T-HRCONVERT2-015 validates every page as sent & as drawn, & is calibrated here.
  - 2: met. Every context closes through `close_context()`, which lets every route go first, & the planter keeps each run's output. No run of 012 failed a good tree here: 3 runs in the headless shell on routes A, B & C, 6 in Chrome for Testing's new headless mode on B2, & every clean run of the planter.
  - 4: met. ABOUT_QUALITY_CONTROL says what each tool leaves behind, the egress test answers `--help` & refuses an unknown argument, & every fault names its tool by register ID & file.
  - 5: met. No `name` on a div or a paragraph is left, & 015 passes every page of a session holding files.
  - 6: met in the code & in the words, & partly in the test. `leaves()` & `elsewhere()` decide where a form goes, & ABOUT_AUTHENTICATION says so. 2.9 to 2.12 check four of the cases, & not the base target or `submit()` with a stale key. Finding 3.
  - 7: met. ABOUT_COMMAND_LINE_ARGUMENTS.md says HRConvert2 has no arguments of its own yet, so the help prints no section for it.
  - 11: met. Part 2 walks INSTALLATION_INSTRUCTIONS' route, with `--touch`, & restarts only a listener that runs.
- **REL-HRConvert2-v4.4.5's findings, which v4.4.6 claims.**
  - 4: met. DEVELOPMENT_NOTES & the reconciliation file say 13 records & two cores & the template.
  - 5: met. INSTALLATION_INSTRUCTIONS says the lapse comes "in the zone PHP keeps", from 19:00 on 01/01 on a New York host whose PHP keeps UTC. v4.4.6 no longer runs PyMeshLab, so the lapse no longer touches the Model pipeline.
  - 7: met. Above, in step 8.
- **NCR-0020 item 1:** met for HRConvert2. 015 is registered & calibrated. Dated note.
- **NCR-0011:** the egress test did not finish here either. Stays open. Dated note.
- **NCR-0018:** unchanged & open. See step 9.
- **NCR-0021:** the three corrections are seen working. Step 8 read the tags from the repository, & the record says which route covers which order. The notes open with where things stand, held here against the repositories. TR-HRProprietary names `5c3eb01`. Dated note.
- **NCR-0020:** item 2, the browser, its build & its mode are named in the Evidence & here, & no run failed a good tree in either mode. Item 3, the drop in test walks the documented route now, & step 8's `'latest'` routes rest on the Inspector's stand-in again. Dated note.
- **NCR-0016:** item 3, a new instance: NumPy, Python 3.14 & pip are current for the Engine while their conditions name a pipeline that no longer runs. Dated note.
- **NCR-0017:** v4.4.6 names the zone in INSTALLATION_INSTRUCTIONS, & at this turn of the year nothing in HRConvert2 lapses. Dated note.
- **NCR-0010:** HRConvert2's page validation tool is registered, so its part is complete. Dated note.
- **NCR-0012:** the approvals tool is canon's, unfixed. It ran with `--check` & `--states`, & `--refresh` & `--readme` once in a scratch copy, as a reading.
- **NCR-0004, NCR-0009, NCR-0015 & NCR-0019:** nothing in v4.4.6 bears on them.
- **CAPA-0001:** the header check & the browser probe caught F12 to F14 again on v4.4.6. Dated note.
- **CAPA-0002:** HRC2-SignIn.js's rule is a documented security behaviour, & two of its paths have no check. Finding 3.
- **CAPA-0003:** VERIFIED, waiting on NCR-0003. Nothing in v4.4.6 bears on it.
- **Holds:** none was open. HOLD-0003 is HRCloud3's, released. This record places HOLD-0004.
- **WO-0007, in progress.** v4.4.6 closes HRConvert2's first two parts of *Done means*: no HRConvert2 pipeline runs MeshLab or PyMeshLab, & their sections are out of the records the tools read, parked unread in UNAPPROVED. It leaves the third, every dependency of the new pipeline approved: finding 1. Canon's own Model pipeline still runs PyMeshLab, & is canon's half.
- **Tags & timing:** SOP-005 has v4.4.5 tagged before v4.4.6 is merged. Step 8 covers either order.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The new Model pipeline ships on dependencies that are not approved.** trimesh is NOT YET AUDITED. NumPy 3.14's, Python 3.14's & pip 3.14's approvals are current, & each condition names PyMeshLab as the one thing it serves, which it no longer does. NumPy's asks for a fresh audit if anything else imports it, & trimesh does. WO-0007 asks every dependency the new pipeline runs to be declared, audited & approved before it ships, & approving is the Owner's alone. Neither the notes nor the records show it, & the notes list it as open. The Engine counts the three current, because it reads no condition (NCR-0016 item 3). | Major | Yes, HOLD-0004 |
| 2 | **The notes carry no audit & security brief.** v4.4.6 changes a security control, HRC2-SignIn.js's rule, & adds a refusal at upload, a sandbox profile & a dependency. SOP-005 asks a version that changes a security control for a short brief. The notes describe each change, & this record reads them for security. Deliver the brief with the approvals. | Minor | No |
| 3 | **Two paths of the documented sign in rule have no check.** ABOUT_AUTHENTICATION.txt says the target is the button's, else the form's, else the page's base target, & that a key an earlier sending left is taken out first, & that 2.9 to 2.12 "send each". None sends a form by the base target, & none sends one by `form.submit()` with a key left in it. Planted, I01 & I02 were MISSED by T-HRCONVERT2-012, & a probe saw each break the rule. CAPA-0002 asks a test of each documented security behaviour. The code is right; add the two checks, & faults for them. | Minor | No |
| 4 | **A fresh installation offers model formats the pipeline always refuses.** The repository's `config.php` lists 3ds & dae as model inputs & dxf, wrl & ctm as outputs, & the convert page offers each. Every request for one is refused with 9005 or 9004. INSTALLATION_INSTRUCTIONS tells an upgrading administrator to take them out by hand. Nothing tells one who installs v4.4.6 fresh, & the pipeline's own comment says a format that works most of the time is worse than one never offered. The contract's config template drops them, & says `Resources/config.php` is what `--config --repair` writes from both templates & that the build checks it still is. The two now differ in those three arrays, & no check of the build compares them. The drop in cannot carry `config.php`, so its three arrays are the Owner's to commit, or the page could offer only what the pipeline reads & writes. | Minor | No |
| 5 | **The reconciliation file's v4.4.6 section does not name two canon documents the release changes.** ERROR_DESCRIPTIONS.txt gains 6000 & 9000 to 9005, & DEVELOPMENT_NOTES.txt 186 lines. The notes say the section names each. | Minor | No |
| 6 | **12 language pack files changed & keep v4.3.0.** SOP-005 rule 2 has every component whose file changed take the release's number, & the notes give a reason, not a rule or the Owner's word. Rules 2 & 3 cannot both be met here: the core holds every pack to one exact version, so restamping the 12 moves the pin & then all 52 packs. Systemic: NCR-0022 item 2. | Minor | No |
| 7 | **The hand inspection has no AUD- record.** SOP-006 asks one of each pass. #52's REG-003 row says "No AUD- record yet" & points to the private Project notes. Systemic: NCR-0022 item 1. | Minor | No |
| 8 | **The documented install of the pipeline's dependencies could not run in this workspace.** Python 3.14 is built from `www.python.org`, which the network refused, so every check that runs trimesh rests on the Inspector's stand-in, CPython 3.13.18 answering as 3.14.10, & is a reading. Nothing told the Owner beforehand which hosts the inspection would need. Systemic: NCR-0022 item 3. | Minor | No |
| 9 | **`-v` says `3ds.php` & `dae.php` judge 3ds & dae.** ABOUT_THE_GATE says they judge nothing now, & no pipeline names them. `-v` reads each program's own claim. | Minor | No |
| 10 | **Canon's kernel can lose an event when writers begin a day's record at once.** test_events failed once in the Evidence's ten rounds, & not in 70 here. The window is in `openFileWithoutFollowing()`, as the notes say. Canon's, & the reconciliation file carries it with a fix. | Minor | No |

## Decision

**HOLD, [HOLD-0004](../HOLDS/HOLD-0004.md).** The archive is what its notes say it is.
- Over `8c1df5a` it changes the 65 files its list names, & gives tree `2ce2b2b`.
- Every gate gives the Evidence's result, & every suite passes, ten rounds, 174 runs, where the Evidence's one failure is canon's race.
- **The Model pipeline works as the notes say:** every route converts, every dropped format is refused by its number, a point cloud writes nothing, the three kinds of file fail cleanly, & every converter is sandboxed. pip checks the pin.
- **UNAPPROVED is what it claims:** v4.4.5's pipeline, byte for byte, & nothing in it loads, is linted, refreshed or reported.
- **The sign in rule & the upload refusal** behave as documented. The records moved only as the notes say.
- Every tool the release relies on is calibrated here, but the egress test, which could not run.
- **Step 8.** An installation of v4.4.5 with settings, accounts & data became the release by the drop in test, by hand & by its own `-u` on `'latest'`, & one of the v4.4.4 tag by its own `-u`. Each kept its settings, accounts & data.
- CLR-0001 & CLR-0002 are re-confirmed. No drift in code is undeclared.

It is held because the new Model pipeline's dependencies are not approved, which WO-0007 requires before it ships, & which only the Owner can give. HOLD-0004 says exactly what releases it. The embargo read waits on the Owner's list, & is done before any pass.

The other nine findings are minor, & none blocks.
- Findings 6, 7 & 8 are systemic, & go to NCR-0022.
- Findings 2 to 5 & 9 are the product team's, finding 4's arrays the Owner's to commit.
- Finding 10 is canon's.

The tag waits for HOLD-0004's release, the Owner's acceptance, & SOP-005's week, unless the Owner decides otherwise. The commit pushed should have tree `2ce2b2b`, & TR-HRConvert2's entries take that commit.

## Re-inspection, 2026-12-11: the approvals E1 to E3 & the Owner's approval

**Result:** HOLD, [HOLD-0004](../HOLDS/HOLD-0004.md), on re-inspection of the approvals E1 to E3

HOLD-0004's first ground is corrected: the five sections are approved for what they serve from v4.4.6, & the records carry each. Grep still needs the Owner's word, & the second ground is not met: the approvals come as two files over v4.4.6's archive, & the CHANGELOG line that records them comes to paste.

- **Inspector:** Claude Opus 5.5 at maximum effort, in the chat of the first inspection, which built & audited nothing.
- **Scope:** HOLD-0004's grounds, & what changed since the first delivery: the approvals & the two records they change.
- **Received:**
  - `HRConvert2-v4.4.6-approvals-E1-E3.tar.gz`, SHA-256 `d7ccc7949ab9a3885126f443b1a457a5c6e9110349b32460ccbefcd2e2aa0171`, 16,036 bytes. Two files, `Resources/Pipelines/Model/DEPENDENCY_APPROVALS.txt` & `Resources/Pipelines/Ebook/DEPENDENCY_APPROVALS.txt`, each mode 644 & owned 0/0, under `./`, with no link, no absolute path & no `..`, & dated 2026-12-11 16:32:06 EST.
  - Its changed-files list, SHA-256 `1c4daba2228061097e6e9d32f18ab7e934a5ace9e739463bbbff0243b4e78270`, which names those two & no other.
  - The approvals notes, `HRCONVERT2_V446_APPROVALS_STATUS.md`, SHA-256 `f10ea48fb814a76085ab4b5db027d9ad3cacef0ba747ef08b6ffdc11f67b61e9` as received, from the dependency approval chat, Claude Opus 5.5 at maximum effort, one session. With them, its note for canon, SHA-256 `a0ca7343db2a4bed21cd2a9a0394efdbea4c1009fae6da914d63bd5d0f303cf6`, which changes nothing in this release.
  - **The Owner's approval,** given in the inspection chat on 12/11/2026 at 16:48 EST, word for word: "I approve the included records for the specified purpose and duration."
- **Where things stand,** read at 16:54 EST, as the approvals notes give it at 16:37: HRConvert2 `master` is `8c1df5a`, the newest tag v4.4.4 & v4.4.5 untagged, & nothing of v4.4.6 is pushed. Purple_Team `main` is `f7b62d2`, & this record's branch is not pushed. Canon's `main` is `5c3eb01`.

### What was checked

- **The tree.** Unpacked over the release tree, `2ce2b2b`, the drop-in changes its two records & nothing else, & gives git tree `65d181d447f4d37a448f05f028a57e9c9d3db86c`, as the notes say.
- **Every record, section by section,** against v4.4.6's, by the Inspector's comparison script, as in the first inspection. Five sections changed, trimesh, NumPy 3.14, Python 3.14 & pip 3.14 in the Model record & libOpenGL in the Ebook record, each in its approval record & audit answers alone. Every header, every facts block & every other section of all 30 records is v4.4.6's, byte for byte.
- **Each section against its proposal.** A second script of the Inspector's held each of the five, field by field, to the table the approvals notes propose for it: 125 fields, the six of each approval record & its 19 audit answers, each the same word for word. Both scripts are registered nowhere, so this is a reading of the files.
- **T-HRPROPRIETARY-005, inside T-HRPROPRIETARY-008:**
  - `--check`: 129 findings, 56 UNAUDITED & 73 OFFPOLICY, where v4.4.6 gives 58 & 71. Four lines moved: trimesh's & libOpenGL's UNAUDITED became OFFPOLICY, as the notes' Evidence gives them. The 73 OFFPOLICY lines wait on WO-0008.
  - `--states`: 129 sections, 73 current & 56 never audited. trimesh & libOpenGL move from unaudited to current, expiring 01/01/2028, & every other line is the same, NumPy 3.14's, Python 3.14's & pip 3.14's among them.
- **A refresh.** `--refresh` & `--readme` in a scratch copy wrote all 29 records & 28 READMEs byte for byte. A reading (NCR-0012).
- **T-HRPROPRIETARY-003:** every check passed. **T-HRPROPRIETARY-022,** test_approvals: 102 of 102, its Part 3 holding the Engine's reading to `--states` on every record, the five among them.
- **What the Engine reads.** With the two records on the installation upgraded by route B2, `-v` gave 73 of 129 current, `3D Model NOT YET AUDITED, Grep` & `E-Book NOT YET AUDITED, XZ Utils & libEGL`. With `--Require Current Dependency Approvals--` set TRUE it withheld the Model pipeline for "Grep holds no current approval" alone, & the E-Book pipeline for XZ Utils & libEGL, as the notes' decisions 3 & 4 say. No other line moved. Both records & `config.php` were put back byte for byte.
- **The clock,** libfaketime, the host in America/New_York & PHP in UTC. By `--states` the five are current at 00:00:05 on 01/02/2027 & at 23:59:55 on 01/01/2028, & lapsed at 00:00:05 on 01/02/2028. The Engine lapses them, with every approval to 01/01/2028, at 19:00:05 on 01/01/2028, midnight UTC (NCR-0017). As the notes say.
- **The wheel E1 approves,** read again: its SHA-256 is the pin. It holds 144 files, 114 of them Python & 138 in `trimesh/`, none compiled & no `.pth`, every RECORD hash matches, & it needs Python 3.10 & NumPy 1.21 alone. MIT. As E1 says.
- **Each condition against the code.**
  - trimesh is pinned by its SHA-256 & installed `--isolated --require-hashes --no-deps`, & the pipeline's program runs with `-I` under the `trimesh` profile, which sets RequireSandbox & AddressSpaceLimit. True.
  - Python 3.14 is built by `Documentation/Build/hrconvert2-python-build.sh`, which the tree holds, & pip installs itself, NumPy & trimesh by the commands the record names. True.
  - libOpenGL is loaded only by Calibre, whose `calibre` profile sets RequireSandbox. True.
  - **Not true of the code:** that trimesh is "never run without a sandbox", & runs "only by the Model pipeline's fixed program". The manifest's version command, `python3.14 -I -c 'import trimesh; print("trimesh " + trimesh.__version__)'`, imports it outside any sandbox. Logged while `-v` ran, it ran as root, from `sh`. It reads nothing an upload holds, & runs the pinned code. NumPy's record says the same of its own version command, & trimesh's says it is never run without a sandbox. Finding 11.
- **Embargo.** The approvals notes record that the Owner, asked privately for each batch, said none touches an open embargo. The Inspector read the two records' new answers. In that reading nothing they add describes a weakness not already public. The Owner's list for the release as a whole has still not been given to the Inspector, so the read against it waits, as before.

### The Owner's approval

- It approves "the included records", the two the drop-in holds, "for the specified purpose and duration": each section's condition, & its expiry on 01/01/2028.
- It names no batch & no decision, as NCR-0016 item 5's proposed form would. The records settle what it approves: E1, E2 & E3 as proposed, & decisions 2 & 5 as written, trimesh's 5.2.4 wheel alone, & Approved on 12/11/2026, the day the approval was given.
- Decisions 3 & 4 change no record. As written they approve nothing, so Grep, libEGL & XZ Utils stay unaudited.
- The approvals notes say nothing is approved until the Owner approves "by batch, in your own words, in these notes". The line was given in the inspection chat, & this note carries it. The approvals notes should carry it too.

### Against HOLD-0004

- **Item 1: met.** trimesh, NumPy 3.14, Python 3.14 & pip 3.14 are approved for what they serve from v4.4.6, after the fresh audit NumPy's condition asked for, & the records carry each, with the Owner's approval above.
- **Grep: open.** HOLD-0004 asks the Owner's word on whether WO-0007 holds it, & neither the line nor the notes give it. Grep runs only at setup, reading versions from what Python 3.14's & pip 3.14's version sources print, & reads nothing an upload holds. With current approvals required, it is now the one thing that withholds the Model pipeline.
- **Item 2: not met.**
  - The drop-in is two files over v4.4.6's archive. SOP-005 *Delivery* asks for a cumulative archive over the base, which supersedes the rest, & HOLD-0004 for v4.4.6's files with the changed records, "with the rest of v4.4.6 byte for byte".
  - A document that says otherwise is not delivered. v4.4.6's CHANGELOG entry says the Model record "names trimesh, not yet audited", & the line that records the approvals comes to paste. Pushed as delivered, the tree would hold a CHANGELOG that its own records contradict, in an entry that is never rewritten. HOLD-0002 held for lines to paste (NCR-0016 item 6). The approvals notes say the same, & offer to build the archive.
  - Everything item 2 asks of the records themselves passed, above.

### What releases it now

1. **The Owner's word on Grep:** that WO-0007 does not hold it, or an audit of it as E4 & his approval.
2. **One archive over `8c1df5a`:** v4.4.6's 65 files, with these two records as inspected here, byte for byte, & the CHANGELOG entry carrying the approvals line. On it, only the CHANGELOG, & any file that differs from what was inspected, is inspected again, & the tree is confirmed.

Or by concession, in HOLD-0004.

### Finding, on re-inspection

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 11 | **E1's record says trimesh is never run without a sandbox, & its condition that it runs only by the Model pipeline's program.** The manifest's version command imports it outside any sandbox, as root under `-v`. It reads no upload, & runs the code the pin approves. Have the version command read the version without importing trimesh, or have the record say what NumPy's says of its own version command, & the Owner approve that wording. | Minor | No |

## Note, 2026-12-11: the embargo read

The Owner gave his private list of open embargoes in the inspection chat on 12/11/2026 at 17:19 EST, & said none applies to this release.

Read against it:
- v4.4.6's status notes whole, its changed-files list & its CHANGELOG entry;
- every added line of the 65 files, UNAPPROVED's README & REACTIVATE.md among them, where a file copied byte for byte from v4.4.5, which is already public, adds nothing;
- the approvals notes, their note for canon, & the new answers in the two records E1 to E3 change;
- this record, HOLD-0004, NCR-0022 & the notes this pull request adds.

In the Inspector's reading, nothing v4.4.6 or the approvals add, & nothing these records say, identifies any open embargo. The Inspector's reading of the status notes & the approvals notes went to the Owner privately, in the inspection chat.

This record still names no open embargo, & does not give their count. The decision is unchanged: HOLD-0004 is open, for the Owner's word on Grep & the one cumulative archive.

## Re-inspection, 2026-12-11: delivery 2, the complete archive

**Result:** PASS, on re-inspection of delivery 2, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`

Both of HOLD-0004's conditions are met. The Owner's word on Grep is recorded in HOLD-0004 by the Quality Manager, & the one cumulative archive carries the approved records & the CHANGELOG line that records them, & passed every check below. HOLD-0004 is the Quality Manager's to close, & until it is closed the release is not merged.

- **Inspector:** Claude Opus 5.5 at maximum effort, in the chat of the first inspection, which built & audited nothing.
- **Scope:** HOLD-0004's two conditions, & what delivery 2 changes against what was inspected: the CHANGELOG, & the two records, against the E1 to E3 drop-in's.
- **Received:**
  - `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, 951,339 bytes. 65 files, every name, mode & owner the first archive's: 39 mode 644 & 26 mode 755, owned 0/0, under `./`, with no folder entry, no link, no absolute path & no `..`. Each dated 2026-12-11 18:01:45 EST.
  - Its changed-files list, SHA-256 `e1c92738c2246d07ea05a6550cc5954ee25d648b4b0f7162affa0f3d6b1f5a27`: 65 entries, 9 new & 56 changed, each mark true against `8c1df5a`, naming the archive's files & no other.
  - v4.4.6's status notes, updated for delivery 2 at 18:06 EST, SHA-256 `81163ee6f240433b7306d878f927bd8231175d6761c1744e3963cbae9d95c001` as received. Where they say things stand, they match the repositories at their time: Purple_Team #54 was merged at 18:11 EST, after it.
- **Condition 1, Grep: met.** The Quality Manager recorded the Owner's word in HOLD-0004, given in the Purple Team chat at 17:28 EST: WO-0007 does not hold Grep, & it goes to WO-0003's Q1 2027 triage.

### What was checked

- **Against the first archive,** file by file: exactly three differ, `Documentation/CHANGELOG.txt` & the Model & Ebook records. The other 62 are the first archive's, byte for byte.
- **The records** are the E1 to E3 drop-in's, byte for byte, the ones inspected in the note above: blobs `0f6d1a2` & `0230f1b`.
- **The CHANGELOG,** in v4.4.6's unpushed entry alone: one line loses ", & names trimesh, not yet audited", & one follows it, "-trimesh, NumPy 3.14, Python 3.14 & pip 3.14 are approved for the Model pipeline, & libOpenGL for Calibre, to 01/01/2028, by the Owner on 12/11/2026." It is true of the records, & names every change the two records hold. No other line moved, no line gains trailing white space, & the file starts with no BOM.
- **The tree.** Over a `git -c tar.umask=022 archive` of `8c1df5a`, keeping `config.php`, it gives git tree `d6bf7a6b6f16b354ff97e7a8fc2898b1f94f528d`, as the notes say. Against the E1 to E3 tree, `65d181d`, it differs in the CHANGELOG alone, every mode the same & nothing group or other writable.
- **T-HRPROPRIETARY-003,** inside T-HRPROPRIETARY-008: every check passed.
- **T-HRPROPRIETARY-005,** the same way: `--check` 129 findings, 56 UNAUDITED & 73 OFFPOLICY, & `--states` 129 sections, 73 current & 56 never audited, each the E1 to E3 tree's line for line.
- **T-HRCONVERT2-011:** Part 1, the archive over `8c1df5a` against the tree, 7 of 7, 65 files. Part 2, over the restored v4.4.5 installation with its settings, accounts & data, 7 of 7. That installation is the tree but for `config.php`, which is as it was, byte for byte, & the release's own `DATA/index.html`. `-v` gives 4.4.6, 73 of 129 current & `3D Model NOT YET AUDITED, Grep`.
- **From that installation,** T-HRCONVERT2-010 gave 31 of 31, a picture skipped, & T-HRCONVERT2-012 27 of 27, in Chrome Headless Shell 158.0.8127.107.
- **The tools** in the archive are the first's byte for byte, so every calibration of this inspection stands for them. Purple_Team #52, at `155d89f`, names this archive by its SHA-256 & each tool by the blob it holds here.
- **Everything else** in the first inspection stands for delivery 2, because no code, tool or page changed: the gates, the ten rounds of suites, the model routes & refusals, the sandbox, UNAPPROVED, the sign in rule, step 8 & step 9.
- **Embargo.** The new CHANGELOG line & the notes' delivery 2 section were read against the Owner's private list. In the Inspector's reading nothing in them identifies any open embargo.

### Findings, as they stand

- **1 is corrected.** The new pipeline's dependencies are approved, & the archive carries them.
- **2 is partly answered.** The approvals notes carry an audit & security brief for the five dependencies. The sign in rule & the upload refusal still have none, which the product team owes with its next notes.
- **3 to 11 are minor & open,** each with the reason given where it is recorded, & none blocks.

### Decision

**PASS.** Delivery 2 is the release the first inspection read, with the five approvals the Owner gave, & a CHANGELOG that says so. Both of HOLD-0004's conditions are met, & every check of what changed passed.

The tag waits for the Quality Manager to close HOLD-0004, for the Owner's acceptance, & for SOP-005's week unless the Owner decides otherwise. SOP-005 *Tags* has v4.4.5 tagged before v4.4.6 is merged. The commit pushed should have tree `d6bf7a6`, & TR-HRConvert2's entries take that commit.

## Note, 2026-12-21: finding 10

By the Quality Manager. The event canon's kernel can lose was in this record & in HRConvert2's reconciliation record, & in no work order. It is item 3 of [WO-0016](../../WORK_ORDERS/WO-0016_CANON_TAKES_THE_FALLBACK.md) now.
