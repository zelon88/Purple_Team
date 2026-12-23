# REL-HRCloud3-v1.1.6

**ID:** REL-HRCloud3-v1.1.6
**Product:** HRCloud3 v1.1.6: a file opened from the Files page with an app, the bar above it, & Images & Music, the first apps that do; a version for each file, & a hold on a file while it is written over; Notes v1.0.1, which asks which to keep; REL-HRCloud3-v1.1.5's findings 1 & 2; HRAI's find, NCR-0039; NCR-0038's lines; & tool 020
**Engine:** canon v5.1.5, `5775f81`, with HRCloud3's kits. Of `Resources/Engine`, seven files differ from canon's, & the reconciliation record declares each. The kernel & the pipelines are canon's byte for byte. v1.1.6 changes two of the seven, the Storage Core, v5.1.0ur, & HRCloud3's own App Core, v5.1.4ur.
**Result:** HOLD, [HOLD-0007](../HOLDS/HOLD-0007.md)
**Inspected:** 2026-12-22
**Inspector:** Claude Opus 5.6 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
**Built by:** Claude Opus 5.5 at maximum effort, in one session of the HRCloud3 chat, carried on by a summary each time its context filled, as the status notes say.
**Scope:** Major, by WI-003's table. v1.1.6 changes a security control: what an app in its sandbox may be handed. So every step was done & every suite was run again. The Owner means to tag it, so step 8 was done.
**Linked:** [HOLD-0007](../HOLDS/HOLD-0007.md), [NCR-0041](../NCR/NCR-0041.md), [NCR-0042](../NCR/NCR-0042.md), [NCR-0043](../NCR/NCR-0043.md), [NCR-0044](../NCR/NCR-0044.md), [NCR-0045](../NCR/NCR-0045.md), [NCR-0014](../NCR/NCR-0014.md), [NCR-0020](../NCR/NCR-0020.md), [NCR-0031](../NCR/NCR-0031.md), [NCR-0037](../NCR/NCR-0037.md), [NCR-0038](../NCR/NCR-0038.md), [NCR-0039](../NCR/NCR-0039.md), [NCR-0040](../NCR/NCR-0040.md), [CAPA-0002](../CAPA/CAPA-0002.md), [CLR-0003](../CLEARANCES/CLR-0003.md), [CLR-0007](../CLEARANCES/CLR-0007.md), [REL-HRCloud3-v1.1.5](REL-HRCloud3-v1.1.5.md), [TR-HRCloud3](../../REGISTERS/TOOLS/TR-HRCloud3.md), [Purple_Team #99](https://github.com/zelon88/Purple_Team/pull/99)

## Received

No archive. The release is a commit in Town_Archive, as SOP-005 has read since 12/18.

- **The final,** the branch `hrcloud3/v1.1.6-final`, commit `498ab0b0440003e6c1537ffe6b251ab0134504fc`, git tree `66aa4f2ba76811296f374de47403371abbe65a34`, as the prompt & the notes name it. `git -c tar.umask=022 archive` of it, by git 2.43.0, is SHA-256 `dadfed180452aa58750d5cce75ff733a1b32dcb321b9b98c547d8b286628792b`, the notes' own: 381 files, each 644, & no link.
- **The base,** `hrcloud3/master`, commit `53e0ba6e4070e3841441e3708022e0f017f969fa`, git tree `46e1b3c1780fd83ae0f4589d98d32551c423cd1a`, archived the same way, SHA-256 `4a9a723ecae992b1a42fcefaa0895f0ef9a85d0a76c278496a8ce16f81fa21e8`. It is public `32d0d3d`, v1.1.5, file for file.
- **The change:** 46 files, 13 new & 33 changed, 2,773 lines in & 235 out, no mode changed, none removed & nothing under `.github/`. The notes' own count.
- The status notes, `STATUS.md`, as written at 1:40 AM EST & last updated at 1:49, & the security brief, read in Town_Archive. The notes carry Evidence, the freeze & the two fixes after it in the Owner's words, every stamp with its rule, & what was not run. They ask that the brief be kept out of public text, & this record keeps it out.
- The CHANGELOG entry & the reconciliation record, in the tree: `Documentation/CHANGELOG.txt`, COMMIT 12/21/2026, & `Documentation/ENGINE_RECONCILIATION_HRCLOUD3.txt` at v1.1.6.
- [Purple_Team #99](https://github.com/zelon88/Purple_Team/pull/99), open at `1c79dd8`, opened at 06:36 UTC with the delivery, as SOP-007 *Registering* asks. It moves T-HRCLOUD3-001, 005, 008, 015 & 016 to v1.1.6's copies & registers 020, each PENDING, each by the tree's SHA-256 & its blob in it. Every blob it names is that file's blob in the final. This record's pull request carries its commit unchanged.
- The hand-off, in Town_Archive's `INSPECTION_PROMPT.md`, & the Owner's message, which gave the Inspector's model & effort, the open embargoes, privately, & that he means to tag v1.1.6.

**The date line.** The CHANGELOG reads `COMMIT 12/21/2026`. The Owner may move it to the day of the push. Of the final with that one line changed & nothing else, the git tree is `598fc02c0a03cd6ac35c099b61f300fd64c68376` for `COMMIT 12/22/2026` & `3cc6a5e15d70feb426432bb27b205f9fae574bc7` for `COMMIT 12/23/2026`. Either would be the tree inspected here. A release over this hold is another tree.

## Where things stand, held against the repositories

WI-003 step 1. The notes give the state at 1:40 & 1:49 AM EST. Read with `git ls-remote` & the REST API at 06:54 UTC, 1:54 AM EST, & again at 10:35 UTC, 5:35 AM EST:

| Repository | The notes | At inspection |
| :--- | :--- | :--- |
| zelon88/HRCloud3 | `master` at `32d0d3d`, one tag, `v1.1.5`, on it | The same |
| zelon88/HRProprietary | v1.1.6 is on canon v5.1.5, `5775f81` | `main` at `fc58f42`, v5.1.6, tagged. The notes say v1.1.6 takes no canon |
| zelon88/HRConvert2 | – | `master` at `12e6fa1`, tagged `v4.4.8` |
| zelon88/HRProtect, zelon88/ScanCore | – | `a1b36f7`, tagged `v1.0.0`, & `d096c62` |
| zelon88/Purple_Team | #99 opened with the delivery | #99 open at `1c79dd8`. **Moved:** #98 merged at 06:47 UTC & #101 at 07:12, so `main` is at `1c0f2d8`. Open: #100 & #102, two other products' tools, & #103 & #104, their inspections, both HOLD |

The moves do not bear on this release.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the final's tree & from the base's. Ubuntu 24.04, PHP 8.3.6, Python 3.13, bubblewrap 0.9.0. HRCloud3 carries each canon gate byte for byte as TR-HRProprietary registers it, but `hrconvert2-check.sh`, whose copy is T-HRCLOUD3-018.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 107 PHP files | Every check passed, 107 | ✓ |
| T-HRCLOUD3-018 `hrconvert2-check.sh`, HRCloud3's copy | Every check passed, **109** PHP files | Every check passed, 107, in one row for both | Observation 1 |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | 38 findings, exit 1, in the final & the base, the same but for their line numbers | 38, the base's | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed: 769 warnings, 359 errors, 774 documented. The base 768, 359 & 773 | The same | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 69 findings, 39 UNAUDITED & 30 OFFPOLICY, in the final & the base, line for line the same | 69, the base's | ✓ |
| `TOOLS/approval_check.py HRCloud3 <tree>`, Purple_Team's, at `e5eb317` | `30 record(s), 71 OK, 2 BEHIND, 0 OUTSIDE, 64 OPEN, 0 FAIL`, the same on both. The two `BEHIND` are LibreOffice in Document & OCR: each holds approval 1, in date, & the register is at 2. One `NOTE`: this tree does not say Tar's sandbox profile | Not in the notes | – |

The approvals again, with the clock moved to each side of the new year & to 2027-01-02: the same 69 on both trees at 2026-12-31 23:59:55, 2027-01-01 00:00:05 & 2027-01-02 12:00 UTC, line for line, & none expired. libfaketime 0.9.10 was seen to move the clock inside the runner.

`--build --pins`, in an installation of the final: 30 pins, 28 match, 0 would change, 0 cannot be built, 1 not shipped & 1 set by hand. The Evidence's.

## Suites, as re-run by the Inspector

T-HRCLOUD3-007, `run-suites.sh`, as root, from each tree. Every suite passed on both.

| Suite | Final | Base | Matches Evidence |
| :--- | ---: | ---: | :---: |
| administration | 60 | 60 | ✓ |
| approvals | 102 | 102 | ✓ |
| apps, T-HRCLOUD3-016 | 124 | 80 | ✓ |
| contract | 34 | 34 | ✓ |
| depends | 94 | 94 | ✓ |
| encryption | 115 | 115 | ✓ |
| events | 440 | 440 | ✓ |
| events_engine | 17 | 17 | ✓ |
| events_load | 27 | 27 | ✓ |
| gate | 149 | 149 | ✓ |
| identity | 50 | 50 | ✓ |
| install | 72 | 72 | ✓ |
| kernel | 170 | 170 | ✓ |
| kernel_without_engine | 11 | 11 | ✓ |
| limits | 31 | 31 | ✓ |
| pages | 67 | 67 | ✓ |
| quarantine | 176 | 176 | ✓ |
| schedule | 201 | 201 | ✓ |
| storage | 255 | 255 | ✓ |
| userkeys, T-HRCLOUD3-005 | 94 | 91 | ✓ |
| hrcloud3, T-HRCLOUD3-001 | 306 | 291 | ✓ |
| **All 21** | **2,595** | **2,533** | ✓ |

Run again in the course of the inspection, each with every count the same: all 21 from the installation upgraded under step 8; test_hrcloud3 under `strace`, for step 9; & test_userkeys, test_apps & test_administration in the planter's copy once every fault was out of it. The Evidence ran them eleven times.

## The browser check & the pages

T-HRCLOUD3-010 ran T-HRCLOUD3-008 inside T-HRCLOUD3-009, from the final's tree, in Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright 1.63.0 for Python, one mode at a time & beside nothing else. The Evidence ran 153.0.8010.12, & the notes say the product team could not get 158.

| Mode | Checks passed | Problems | Evidence |
| :--- | ---: | :--- | :--- |
| none | 284, in each of three runs | 0 in two. In the third 1, the tool's own | 284, 0 |
| install | 272 | 0 | 272, 0 |
| user | 306, in two runs of three. The other stopped after 70 | 0 in two. In the other 3, & the cause is the product's: finding 4 | 306, 0 |
| choice | 330 | 0 | 330, 0 |
| compress | 284 | 0 | 284, 0 |
| mark | 284 | 1, the tool's own | 284, 0 |

- **Every check passes in every mode.**
- **One run of mode user stopped at a reload, because HRCloud3 signed the page out.** The log says why: "A spent sign in key for alice was presented to be exchanged again, so the sign in was ended." Nobody else had held it. Two runs of the planter's stopped at the same place, so it was three runs of the 40 that came to it. The Inspector then brought it about on purpose, on v1.1.6 & v1.1.5 alike: finding 4, [NCR-0045](../NCR/NCR-0045.md).
- **Some runs of none & mark end with an exception of the check's own,** `Route.fulfill: Route is already handled!`, & exit 1, though the final has passed every check. The step that loses a trade takes its route away while the page's next trade is still in it. Of the 19 runs that came to that step, 11 ended so. One was the base's, which was run in mode none alone & passed its 253 checks. With two lines added to a copy of the check, which wait for a trade under way first, mode none ended 284 passed & 0 problems. Finding 8.
- **It needs the machine to itself.** Run beside other work, on two cores, modes install & user lost a choice the check had just made, in a step that takes the folder it is leaving for the one it is opening. By itself each passed that step every time. Finding 8.
- **T-HRCLOUD3-011, vnu,** read the 433 pages of the six modes & found no error. The Evidence's count.

## Planted faults

By T-HRCLOUD3-012, `plant.py`, each list in a scratch copy of the final, with `HRC3_OLD_TREE` naming the base, & the browser faults in Chrome for Testing 158.0.8127.107, by themselves. Each list was planted in parts, the suites' faults first, & each ended as the Evidence says.

- **`v1.1.6.json`:** all 25. 22 killed by the check each names, & 3 controls survived. C116-03, the browser check's control, was caught by the tool's own race three times & survived the fourth, 284 passed & 0 problems.
- **`v1.1.5.json`:** all 17. 15 killed by the check each names, & 2 controls survived.
- **`v1.1.4.json`:** 23, all but the four the notes leave out as well, F114-06 to F114-08 & F114-16. 20 killed by the check each names, & 3 controls survived. F114-21 & F114-22 were each planted twice, because the first time HRCloud3 signed the page out at a reload before their step came, finding 4.
- **`planter-check.json`:** `SURVIVED`, `KILLED ELSEWHERE`, `CAUGHT`, `NOT PLANTED` & `KILLED`, each as its `Why` says, & exit `1`, as it must.
- **The Inspector's own faults,** in a list kept outside the tree & not registered, so these are readings beside the declared lists:

| Fault | Planted | Tool | Seen |
| :--- | :--- | :--- | :--- |
| I116-01 | `openedNameIsUsable()` takes `..` for a name | test_apps | `KILLED`: `FAIL  a form whose AppOpenFolder is "..\/Photos" names no file` |
| I116-02 | What a refused write over sent is left in `Incoming` | test_hrcloud3 | `KILLED`: `FAIL  one that names a version written over since is refused, changed, with no version, & what was written since is kept` |
| I116-03 | A pass refused because its account was disabled is not spent | test_userkeys | `KILLED`: `FAIL  a pass whose account was disabled since it was given signs nothing in, & leaves no keys, though its sign in's record held it, & is spent` |
| I116-04 | The Files page is told of no app that opens files | The upgrade test | `KILLED`: `FAIL  her Files page is told of Images & Music, & what each opens` |
| I116-05 | The app page's bar goes back to the Files page, & not to the folder the file is in | The browser check in mode none | `SURVIVED`: 284 passed, 0 problems. Finding 7 |
| I116-06 | A write over does not wait for one under way, & is answered `busy` at once | test_hrcloud3 | `SURVIVED`: 306 passed. Finding 7 |
| I116-07 | NCR-0014's fault: a new password an administrator gives leaves the Generation where it was | test_userkeys, test_administration & test_hrcloud3 | `SURVIVED` in each: 94, 60 & 306 passed. NCR-0014 is open still |
| I116-08 | Images zooms in by half again, & not by a quarter | The browser check in mode none | `KILLED`: `FAILED  open-images  it zooms in, & fits again: 150%` |
| – | `v1.1.6.json` itself, with F116-03 naming another fault's check & F116-05's text one character out | T-HRCLOUD3-012 | `KILLED ELSEWHERE` & `NOT PLANTED`, C116-01 `SURVIVED`, & exit `1` |

Once each list ended, the planter's copy matched the final file for file.

## Upgrade from v1.1.5

T-HRCLOUD3-015, from the base to the final, inside T-HRPROPRIETARY-009: **16 of 16**, as the Evidence says, & 16 of 16 again in the planter's copy once every fault was out of it. It installs v1.1.5, unpacks v1.1.6 over it, repairs it as README.md says, & holds that config.php is kept, two sign ins are traded, a pass still signs an upload in, a picture opens with Images, & a note from v1.1.5 is written over at its version & refused at the one before. F116-15 failed its named check through the planter, & the Inspector's I116-04 the one it names.

The upgrade an installation on `'latest'` makes is under *Tag-to-tag upgrade, step 8*.

## Calibration under SOP-007

Each tool #99 moves or adds, PENDING, by its registered command, in the final's tree or a scratch copy of it. Each passed the tested tree, failed on faults it exists to catch, one of them the Inspector's, & passed again with the file put back. Each failure names its check & what it saw, so a less capable model can act on it. Each is recorded in its TR-HRCloud3 entry, with its blob, in this pull request.

| Tool | Blob | Passed | Failed on | Passed again |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 test_hrcloud3, v1.1.6's copy | `397dc71` | 306 | F116-07 to 14, 21 & 22, F115-05 to 08 & F114-15, 17, 18 & 24, each its named check, & the Inspector's I116-02. C116-02 & C115-02 passed 306 | 306, from the installation upgraded from v1.1.5 |
| T-HRCLOUD3-005 test_userkeys, v1.1.6's copy | `294d93a` | 94 | F116-01 & 02, F115-01 to 04 & F114-01, 03 & 04, each its named check, & the Inspector's I116-03. C115-01 & C114-01 passed 94 | 94 |
| T-HRCLOUD3-008 the browser check, v1.1.6's `browsercheck.py` | `07929ce`, with `6ab6504` & `0953513` | none 284, install 272, user 306, choice 330 & compress 284, in Chrome for Testing 158.0.8127.107. mark 284, & then the tool's own race | F116-16 to 20, F115-10 to 15 & F114-14, 19 & 21 to 23, each its named check, & the Inspector's I116-08. C116-03 passed 284 | none 284, twice, & user 306, each with 0 problems |
| T-HRCLOUD3-015 the upgrade test, v1.1.6's copy | `301d72f` | 16 | F116-15 & F115-09, each its named check, & the Inspector's I116-04. C114-02 passed 16 | 16 |
| T-HRCLOUD3-016 test_apps, v1.1.6's copy | `69d1618` | 124 | F116-03 to 06 & F114-09 to 13 & 20, each its named check, & the Inspector's I116-01. C116-01 & C114-03 passed 124 | 124 |
| T-HRCLOUD3-020 `v1.1.6.json` | `fb97a73` | 22 faults, each killed by the check it names, & 3 controls survived | An entry that names another fault's check, & one whose text is not in its file, each reported as such | — |

**All six are CALIBRATED on 2026-12-22, & expire 2028-01-01,** by MN-0006. T-HRCLOUD3-002 to 004, 006, 007, 009 to 014 & 017 to 019 are byte for byte the blobs their entries name, so their calibrations stand. A correction of this hold that changes one of the six moves its entry again, & only that one is calibrated anew.

## Traceability

- **Every file is accounted for.** Each of the 46 is in the notes' *Stamps*, with its stamp & the rule behind it, but `Documentation/Build/Tests/README.txt`, which carries no stamp & which the notes name elsewhere.
- **Every CHANGELOG line matches a change,** read against the diff. The entry's heading says more than the change does: finding 3.
- **Stamps.** Each is the one its rule gives. HRCloud3's own changed files are v1.1.6, Notes v1.0.1, Images & Music v1.0.0. By SOP-005 rule 6 an Engine file HRCloud3 changes keeps canon's own number for that file, with `ur`: `storageCore.php` v5.1.0ur, ABOUT_STORAGE.txt v5.0.0ur, ABOUT_ENCRYPTION.txt & test_userkeys v5.1.0ur, ERROR_DESCRIPTIONS.txt v3.9.7ur, each canon's number in v5.1.5. The App Core, ABOUT_APPS.txt & test_apps are HRCloud3's own additions to the Engine & stay v5.1.4ur. The Owner settled the two that go below v1.1.5's: "Pins look good." What the rule leads to is finding 5.
- **Pins.** `$HRCloud3Version` v1.1.6, the Storage Core v5.1.5ur to v5.1.0ur, the interface & its language pack to v1.1.6, & the contract's Notes v1.0.1, Images & Music v1.0.0. Every pin matches the version its file declares, as T-HRPROPRIETARY-001's `pins` check, the upgrade test's `-v` & `--build --pins` show.
- **config.php's minimum stays v1.1.1.** v1.1.6 adds no setting. The comment above it now says it is advisory, & why: REL-HRCloud3-v1.1.5 finding 1, corrected.
- **The reconciliation record against the Engine's diff with canon v5.1.5.** Its new entry for v1.1.6 names what the diff shows of the Storage Core & the App Core: the version & the hold, their four functions, what `writeStorageFile()`, `writeStorageFileOver()`, `sendStorageFile()`, `storageInput()` & `answerStorageAction()` gained, the `open` permission, `Opens` & the four functions behind them, the two warnings, the documents & the tests. It gives each its reason.
- **The three documents.** The CHANGELOG & the reconciliation record in the tree, the status notes, & a security brief, as SOP-005 asks of a change to a security control.
- **The freeze.** The Owner froze candidate 1, `c0329ae`, at 10:13 PM on 12/21. That tree still carries v1.1.5's stamps, CHANGELOG & reconciliation record, & v1.1.6's came after it, in `a0ea947`. So [NCR-0031](../NCR/NCR-0031.md) was kept to. Two fixes were added after the freeze at the Owner's word, & the full pass is on the tree that holds them.

## Drift

`TOOLS/drift_check.py`, from Purple_Team `e5eb317`, with the final's tree as `HRCloud3` beside fresh clones of HRProprietary `fc58f42`, HRConvert2 `12e6fa1`, HRProtect `a1b36f7` & ScanCore `d096c62`: **0 failures**, exit 0. It printed three UNRECON lines, each declared: HRCloud3's `hrconvert2-check.sh`, T-HRCLOUD3-018, & HRProtect's doc checker & message checker.

The manifest does not reach the Engine, so the Engine was compared with canon v5.1.5, `5775f81`, directly:
- Of `Resources/Engine`, seven files differ. `appCore.php` is HRCloud3's own. `authenticationCore.php`, `encryptionCore.php`, `pageCore.php`, `depends.php` & `engine.php` are v1.1.5's byte for byte. `storageCore.php` differs from v1.1.5's by the version, the hold, what calls them, & its stamp.
- The kernel & all 186 files of the pipelines are canon v5.1.5's byte for byte.
- Against canon `main`, v5.1.6, the same, & canon's new gate programs & changed Model pipeline, which v1.1.6 says it does not take. HRCloud3 accepts no pipeline.

No drift is undeclared.

## Embargo read

Read against the Owner's list of open embargoes, given privately: every line v1.1.6 adds, in its code, its tools, its two apps, its documents & `v1.1.6.json`; the CHANGELOG entry; the status notes; & #99. Read by their meaning, & not by a search for names. In the Inspector's reading nothing v1.1.6 adds bears on an open embargo. What was checked is in Town_Archive, `NOTES/HRCloud3/v1.1.6/INSPECTION_PRIVATE.md`.

The status notes are published when the Owner chooses, after he has read them against the brief, as they say. This record names no open embargo, & does not say how many there are.

## Diff read

Canon's `CODING_CONVENTIONS.txt`, v3.7.8 at `fc58f42`, was read in full first, as the Project asks. HRCloud3's copy is canon's byte for byte.

**Read whole, every line:** the diffs of all 46 files; `holdStorageFile()`, `releaseStorageFile()`, `storageFileVersion()`, `storagePathVersion()` & `writeStorageFileOver()`; `requestedAppOpen()`, `openedNameIsUsable()`, `appOpensAreUsable()`, `openingApps()` & `readAppManifest()`; `appGui.php`, `HRC3-Apps.js` & `HRC3-Files.js`'s part in opening a file; Images & Music, every file; & Notes's script.

**The hold & the version, on a local disk.** They do what ABOUT_APPS.txt says, seen by tests of the Inspector's own, kept outside the tree & not registered:
- **Two writes at once.** An installation was sent eight writes at the same moment that name the same version, six times over. One was written each time, seven were answered `changed`, what was kept was the one written, whole, & the version answered was its own. The same with Drive encrypted at the install level.
- **Writes that name none.** Eight at once were each written, in turn, & forty at once too. With Drive encrypted three of the forty were answered `unavailable`: the look at the file before the hold found it replaced meanwhile, as in v1.1.5, & nothing was lost.
- **Between the look & the lock.** With another process replacing the file without a pause, `holdStorageFile()` was asked 208,230 times. It held 103,248 times at a version it was given, & never at another.
- **Every way out lets go.** After held, `changed`, `missing` & `busy`, & for a link & a folder, the file could be locked again at once & no handle was left open. A process killed while it held left nothing held.
- **A file held by another** for one second was waited for & written. One held for longer was answered `busy` after 2.2 seconds, & could be read meanwhile.
- **A version that cannot be one,** empty, short, long, in capitals, with a line end or sent as a list, was answered `action-invalid` & wrote nothing.
- Nothing was left in `Incoming` after any of it.

**On a network share they do not:** finding 1, [NCR-0041](../NCR/NCR-0041.md).

**An app is handed the file its user chose, & no other.** `requestedAppOpen()` reads the form alone, never the address, checks each name whole, & hands a file only to an app whose manifest asks to open its kind. The page opens that file whatever an app names. test_apps & the browser check hold each, F116-03 to 06 & F116-17, & the Inspector's I116-01.

**Images & Music, handed what they do not expect.** In Chrome for Testing 158, an SVG with scripts, event handlers, outside pictures, styles & frames, a web page named `.png`, `.svg` & `.mp3`, a picture & a sound cut short, empty files, & a file whose name is markup: none ran anything in the page or the app, & none asked another host for anything. Each app showed what it could, or said it could not.

**Notes.** *Keep mine* writes what was typed, & what is typed while it works. The rest is finding 3.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* No markup is added to a core. `appGui.php` prints what it is handed & escapes each value.
- *Convention 5.* Every new local is purged, one argument each.
- *Convention 7.* Every new function sits among the functions, before any logic.
- *Convention 8.* The one new function over 35 lines is `holdStorageFile()`, 42. It makes a sanity check & acts on it, but does not return it, & its preface says it does: finding 6.
- *Conventions 9 & 10.* `writeStorageFile()` warns where `writeStorageFileOver()`'s check fails, & `holdStorageFile()` where its own does.
- *Convention 18.* No cookie, no browser storage, no database & no request to another host.
- *Convention 21.* The three fields that name a file to open are checked whole & refused where a sanitizer would change them, as the Storage Core's are, & `StorageWriteExpect` is held to 32 lower case hexadecimal digits.
- *Convention 22, `escapeshellarg()`, `quickDie()` & the BOM.* No command or halt is added to product code, & no changed file starts with a BOM. The two new guard pages are the other guard pages byte for byte.

## Open items

Every NCR, CAPA, hold & work order that names HRCloud3 was read. Any under embargo was read privately, under *Embargo read*.

- **NCR-0039: corrected in v1.1.6.** HRAI was asked for 16 files named by the Inspector, which begin or end with the digits & letters v1.1.5 dropped, or with an accented, Greek, Chinese or picture character, each as it is, in curly quotes & in straight ones. v1.1.6 found 48 of 48, & v1.1.5 26. F116-21 & F116-22 each failed its check. The closure is met once v1.1.6 is pushed. Dated note on NCR-0039.
- **NCR-0038: HRCloud3's part is there.** README.md, SECURITY.md & SECURITY.txt carry CLR-0003's words, & *No exceptions* is gone. ABOUT_ENCRYPTION.txt says every name in a library above none is sealed, & what the disk still shows. Read against CLR-0003 & CLR-0007 under step 9. Dated note on NCR-0038.
- **NCR-0031: kept to,** under *Traceability*. Dated note on NCR-0031.
- **NCR-0037: open for HRCloud3 still,** & not claimed. `coreManager.php` & `requestManager.php` are v1.1.5's byte for byte. HRCloud3 ships with its listener off.
- **NCR-0014: open for HRCloud3 still.** I116-07 passed test_userkeys 94, test_administration 60 & test_hrcloud3 306. The correction is canon's. Dated note on NCR-0014.
- **NCR-0040** names HRCloud3 to say it runs no OCR, & it does not: `$EngineAcceptedPipelines` is `array()`. So with **NCR-0036** & **NCR-0016 item 4.**
- **NCR-0010: HRCloud3's part stays met.** #99 came with the delivery, & every tool v1.1.6 changes or adds is registered by it & calibrated here.
- **NCR-0020 item 2,** a browser check that can fail a good tree: seen again, finding 8. Dated note on NCR-0020.
- **NCR-0026:** HRCloud3 keeps its CHANGELOG lines & its account of the advisory in ABOUT_AUTHENTICATION.txt, which v1.1.6 does not touch.
- **NCR-0009, NCR-0015 & NCR-0027:** unchanged by v1.1.6.
- **CAPA-0001:** unchanged. test_hrcloud3 caught F114-18 & F114-24 again, & test_userkeys F114-04.
- **CAPA-0002:** v1.1.6's promises have their checks, but those findings 1, 3 & 7 name, & one of v1.1.5's, finding 4. Dated note on CAPA-0002.
- **HOLD-0003,** v1.1.3's, was released by correction & bears on nothing here. No hold was open on HRCloud3 before this inspection.

**REL-HRCloud3-v1.1.5's findings:**

| # | Now |
| :---: | :--- |
| 1, config.php's minimum & the comment above it | **Corrected.** The comment says it is advisory, that the kernel requires each setting by its name, & why the minimum moves only with the application's half |
| 2, a pass whose account was disabled or given a new password | **Corrected.** test_userkeys' Part 15 holds both, & I115-06's gap as well. F116-01 & F116-02 each failed its check |
| 3, the stamps before the freeze | **Kept to,** above |
| Recorded there & not a finding: `-u` & HRCloud3 | Run here, & a finding now: finding 2 |

## Tag-to-tag upgrade, step 8

The Owner means to tag v1.1.6, so it was done. HRCloud3's repository has one tag, `v1.1.5`, on `32d0d3d`, read at the inspection. It is the previous version & the newest tag, so one route covers both orders.

**By the registered test.** T-HRCLOUD3-015 begins at `32d0d3d`'s tree: 16 of 16, above.

**As an installation on `'latest'` would, by v1.1.5's own `-u`.** The walk is the Inspector's own & registered nowhere, as [NCR-0016](../NCR/NCR-0016.md) item 7 & [NCR-0020](../NCR/NCR-0020.md) item 3 say of every such walk.

1. **The installation:** v1.1.5, with Drive kept at the user level, a second library at the install level, compressing, `--Enable Automatic Updates--` on & another value changed; accounts of alice, dana, an administrator, & erin, disabled; files in each library, a picture, & a note, an app's data; & alice & dana signed in still.
2. **`-u`, with nothing named,** as `'latest'` gives. A stand-in for curl, first on `PATH`, answered GitHub's API with v1.1.6, & the tag's tarball, made from `498ab0b` as GitHub makes one. It was asked those two & nothing else.
3. **It did not update.** It stopped with error 29006, exit 1, because the release holds no `config.php`. Nothing was lost or changed: the installation, the hosted location & the data were as they had been, file for file, & v1.1.5 went on running. Finding 2, [NCR-0042](../NCR/NCR-0042.md).
4. **By the route README.md gives,** the same installation was then upgraded: v1.1.6 unpacked over `Application`, `--config --repair` & `-fp`, each exit 0. It became the final, file for file but its `config.php`, which was kept byte for byte. No file of the data was lost or changed. Each account was as it had been, erin disabled still. Both sign ins were traded as they were. alice read every file as it was, wrote over her note at its version, was refused at the one before, & opened her picture with Images. Nothing installed was group or other writable.
5. **Every suite passed from the upgraded installation:** 21 suites, 2,595 checks. test_hrcloud3 refuses a tree that holds a `config.php`, so it ran from a copy without one.

**A control.** The same `-u`, given the same package with v1.1.6's default `config.php` in it, updated the installation, & put its libraries back to their defaults without a word: [NCR-0043](../NCR/NCR-0043.md).

So an installation on `'latest'` is not upgraded by its own `-u`, & keeps everything it has. One upgraded by hand keeps everything too.

## Claim clearances, step 9

CLR-0003 & CLR-0007 name HRCloud3. Each was checked again on the final.

**CLR-0003, HRCloud3 contacts nobody unless it is asked to: its evidence holds for v1.1.6.**
- **Watched while it ran.** T-HRCLOUD3-001 passed its 306 checks under `strace`, which recorded every `connect()`, `sendto()`, `sendmsg()` & `sendmmsg()` call: 10,503, from 2,114 processes. None was toward an internet address: each was on the machine itself, `AF_UNIX` or `AF_NETLINK`. So did `-v`, `-c now`, `-fp`, the hourly environment pass, & `-u` as it ships, which says updates are off.
- **The control.** `-u` with updates turned on was caught by the same trace at once, trying to look up an address.
- **In the browser.** No mode of T-HRCLOUD3-008 reported a request to another host, & nor did the Inspector's hostile pictures & sounds.
- **Cookies, databases & analytics.** No line of the code v1.1.6 ships sets a cookie, uses the browser's storage, opens a database or names an analytics service.
- **HRAI.** Asked six things, four of them holding a marked word, with `--Verbose--` on. None of 625 files, 498 lines of log among them, held either word.
- **The lines on the subject** are README.md's, SECURITY.md's & SECURITY.txt's, each in the cleared words. None says a barred one.

**CLR-0007, a user's files & their names encrypted with their own key: its evidence holds for v1.1.6.**
- **On the disk.** alice made a folder, a file, a note & a picture, each name & text holding a mark of its own, & opened the picture with Images. Every folder an installation can write in was searched for the six, as text, hex, base64 & UTF-16. With Drive at none, the control, each was found. At the user level none was, in 625 files, & at the install level none, in 624. She read them back whole each time. The search was seen to find each form where one was planted.
- **The suites.** test_encryption 115, test_userkeys 94 & T-HRCLOUD3-001 306, on the same tree. As shipped, `Drive` & `Shared` are each at `none`.
- **The lines on the subject.** ABOUT_ENCRYPTION.txt's *Levels* says now that every name in a library above none is sealed, & what the disk still shows, as its *What It Does Not Protect* does. That is NCR-0038's correction. README.md's heading & its section *Keeping a Library Encrypted* stand as cleared. One older line of README.md says more than the clearance: finding 9.

**Neither lapses for want of evidence.** Each is to be confirmed again for the release that answers this hold, on the parts it changes.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **A write over a file loses it on an SMB share, & never happens on NFS.** From v1.1.6 the file being replaced is held open & locked while the new one is renamed into its place. On a library kept on an SMB share the write is answered `upload-failed`, & neither the old file nor the new is left. On NFS it is answered `busy` every time. v1.1.5 writes both. Seen with HRCloud3 v1.1.5 & v1.1.6 side by side on a mount of each kind, in a virtual machine with Ubuntu 24.04's own kernel & Samba 4.19.5. ABOUT_STORAGE.txt lets a library live on "a mount of its own". [NCR-0041](../NCR/NCR-0041.md) | Major | Yes, HOLD-0007 |
| 2 | **`-u` installs no HRCloud3 release, & SECURITY.md & SECURITY.txt say it installs the newest.** It stops with error 29006 & changes nothing, because no release holds a `config.php`. The two files, which v1.1.6 changes, give `-u` as the way a security fix arrives, & README.md says `-u=edge` installs the default branch. [NCR-0042](../NCR/NCR-0042.md) | Major | Yes, HOLD-0007 |
| 3 | **Notes still writes over, or drops, what the release says it never does.** The CHANGELOG's heading, README.md & ABOUT_APPS.txt say a note changed elsewhere is never written over unseen, & that nothing typed is lost. In Chrome for Testing 158: (a) a note made in Notes, & changed somewhere else before anything is typed in it here, is written over by the first thing typed, & Notes says `Saved.`, because a new note has no version until its first save; (b) so is a note deleted somewhere else that Notes keeps again as a new file; (c) what is typed after *Show theirs* is pressed, & before the server answers, is in neither note & no longer in the box, & the page does not ask before it is left. ABOUT_APPS.txt says a note made here has no version until its first write, & not what follows from it | Major | Yes, HOLD-0007 |
| 4 | **A reload can sign a user out, & tell them their sign in was used somewhere else.** README.md says that a trade of the key whose answer is lost "to a page you left during it, no longer signs you out". It still does when the trade begins after the page is left & before the next one arrives, because Chrome does not hand the next page what the old one writes into the tab by then. The next page trades a key that is spent, & the server ends the sign in as it would for a copied key. With the next page 8 seconds away, a reload or an address signed the user out 10 times of 10, & with it 2 seconds away 7 of 18. With no trade begun meanwhile it was 0 of 8. v1.1.5 does the same, count for count. Nothing is exposed. [NCR-0045](../NCR/NCR-0045.md) | Major | Yes, HOLD-0007 |
| 5 | **One stamp names two builds, so the exact pin cannot tell them apart.** `storageCore.php` `v5.1.0ur` is also v1.1.1 to v1.1.3's, & `appCore.php` `v5.1.4ur` v1.1.4 & v1.1.5's, each with other bytes. With v1.1.5's App Core in v1.1.6, `-v` says `App Core  OK, 5.1.4ur`, & the Files page is blank. The stamps are what SOP-005 rule 6 gives, & the Owner settled them, so it is the rule's. [NCR-0044](../NCR/NCR-0044.md) | Minor | No |
| 6 | **`holdStorageFile()` does not return the sanity check its preface says it does.** It is 42 lines, so convention 8 asks for one. It makes one, acts on it & warns, & returns the handle & the finding alone. Return it, or say it is consumed there | Minor | No |
| 7 | **Two of the release's promises have no check that holds them.** That a write over waits about two seconds for one under way, as ABOUT_APPS.txt, the CHANGELOG & T-HRCLOUD3-001's own words say: with the wait taken out, I116-06, T-HRCLOUD3-001 passed 306. & that the bar above an app goes back to the file's folder: with the folder taken out of it, I116-05, T-HRCLOUD3-008 passed all 284 of mode none, because the picture it opens is at the top of Drive, where Files opens by itself. Both were seen kept: a write over waited its two seconds, & the bar went back to a folder two down, three times of three. [CAPA-0002](../CAPA/CAPA-0002.md) | Minor | No |
| 8 | **The browser check can fail a good tree by two races of its own.** `trade-lost-left` takes its route away while a trade is in it, & then ends modes none & mark with an exception: 11 runs of 19 here, v1.1.5's one run among them. `organize-choose` looks for a name that is in the folder it is leaving as well as in the one it opens, & can choose it in the old list: in six runs beside other work on two cores, & in none by itself. Neither is new in v1.1.6. [NCR-0020](../NCR/NCR-0020.md) item 2 | Minor | No |
| 9 | **README.md says of the user level that a copy of the data location & the installation "opens none of it".** CLR-0007 clears *without your password or your recovery key*, & bars any guarantee, because a weak password can be guessed from a copy. The line is v1.0.3's, in the list of what it added. ABOUT_ENCRYPTION.txt says it right | Minor | No |

**Observations,** which ask for nothing:
1. The Evidence gives 107 PHP files for both checkers in one row. T-HRCLOUD3-018 counts 109, as it did for v1.1.5.
2. A version is a digest of the device, the inode, the size, the time in whole seconds & the first 4 KiB. On a plain library, a file written twice more within one second, with its size & its first 4 KiB as they were, came back to its first version, 400 times of 400, because the disk gave the inode again. No page writes that fast. An encrypted file never does, because it begins with random bytes.
3. Chrome 158 refused Images the keyboard's focus three times, once for each picture shown in the Inspector's hostile steps, & said so in its console. Opened by itself four times more, a picture took the focus each time, `+` zoomed it with nothing clicked, & nothing was logged.

## Decision

**HOLD,** by [HOLD-0007](../HOLDS/HOLD-0007.md), for findings 1 to 4.

Finding 1 is why. A library on a home server's network share is a place HRCloud3's documents offer, & there v1.1.6 destroys a file its user saves, where v1.1.5 kept it. Finding 2's lines are older than v1.1.6, but they are its security policy, & the walk that a tag asks for shows they are not so. Finding 3 is a hole in what the release is named for. Finding 4 is v1.1.5's as well, & v1.1.6 changes nothing of it. But README.md says it no longer happens, & the user it happens to is told that their sign in was used somewhere else.

The rest is what the notes say it is:
- The final is the commit, the tree & the 46 files they name. Every gate gives the Evidence's result, all 21 suites pass 2,595 checks, & every check of the browser passes in all six modes in Chrome for Testing 158. Every declared fault was caught by the check it names, & every control survived. The upgrade from v1.1.5 passes 16 of 16.
- On a disk of the server's own, the hold & the version did all they promise under every test here. An app is handed the one file its user chose. Images & Music ran nothing they were handed.
- NCR-0039 is corrected, HRCloud3's part of NCR-0038 is there, & REL-HRCloud3-v1.1.5's findings are answered.
- Each of #99's six tools is calibrated, so a re-inspection is of what the correction touches.

HOLD-0007 says what releases it. v1.1.5, as published & tagged, is not affected by findings 1 or 3. It has 2 & 4.

## Re-inspection, 2026-12-23: the second final

**Result:** HOLD, on re-inspection of the second final

The hold's four grounds are corrected as it found them, & the checks that hold them were seen to fail on the first final. What v1.1.6 promises of a write over was then held to a disk whose power was cut, & to a share with no room left. On both, a save over a note can still leave neither the old text nor the new: [NCR-0064](../NCR/NCR-0064.md), finding 10. v1.1.5 does the same. The Owner had closed this round's list, but for a way to lose a user's file, which was his to decide. He was told at 9:25 PM EST on 12/22, & of the second half of it at 9:50. He had not answered when this was written, so the result is what the evidence gives. He may still release v1.1.6 as it is, by a concession written into the hold.

- **Inspector:** Claude Opus 5.6 at maximum effort, as the Owner stated in the hand-off, in a fresh chat that built nothing & did not make the first inspection. Its context was carried on by a summary twice.
- **Built by,** as the notes say: Claude Opus 5.6 at maximum effort, in the HRCloud3 chat, over the first final, which Claude Opus 5.5 built.
- **Scope:** what changed from `498ab0b`, by the steps of WI-003 it touches. The first inspection's numbers stand for every file that is the same byte for byte.
- **Received:**
  - The final, `hrcloud3/v1.1.6-final`, commit `c24beafbe812c4bf942f13d90832f7f58172ea1f`, git tree `3c8f462084f94aec3aa9fb7cf4544edced9a879e`. `git -c tar.umask=022 archive` of it, by git 2.43.0, is SHA-256 `46ae989950af7ec4169053c7ea8c37d81d7acd151923e93a811342d385af4bec`, the notes' own: 383 files, each 644, & no link.
  - From `498ab0b`: 21 files, 2 of them new, 2,019 lines in & 295 out, no mode changed & nothing under `.github/`. From the base, 51 files, 15 new & 36 changed, 4,588 in & 326 out. The notes' own counts.
  - The status notes & the security brief, as written at 7:27 PM EST, `FIXES.md`, & the Quality Manager's prompt, in Town_Archive. [Purple_Team #112](https://github.com/zelon88/Purple_Team/pull/112), which merged as this inspection began, so its record is built on `main`.
  - The Owner's word that the list of open embargoes, given privately, is whole, & that he means to tag v1.1.6.
- **Where things stand.** At 8:33 PM EST every marker, commit & tag was where the notes & the prompt say, but for Purple_Team, whose #110 to #112 had merged. Every blob TR-HRCloud3 names is that file's blob in the final.
- **The date line.** The CHANGELOG reads `COMMIT 12/22/2026`. Of this tree with that one line changed & nothing else, the git tree is `3d6a41693cd97c130ad9d0052b3e81b9bca8820d` for `12/23/2026` & `4424f45dafb1aa99a5346eb718d6f51a516a171e` for `12/24/2026`. Either would be the tree inspected here. A release that corrects finding 10 has another.

### The four grounds

**1. A write over on a share, NCR-0041: corrected as the hold found it.** T-HRCLOUD3-021 passed 14 of 14 on Samba 4.19.5's share at SMB 3.1.1, mounted with the server's inode numbers & with `noserverino`, on the kernel's NFS server's at 4.2 & at 3, & on ext4. On `498ab0b` it fails 12 of 14 on SMB & 9 on NFS 4.2. The rest is by tests of the Inspector's own, not registered, with HRCloud3 behind Apache 2.4.58 & PHP's own module:

| A write over | The new final, on SMB, NFS 4.2, NFS 3 & ext4 | `498ab0b`, on SMB | `498ab0b`, on NFS 4.2 |
| :--- | :--- | :--- | :--- |
| Eight times, each naming the last version, & once naming none | Written each time | The note is gone from the first on | `busy` each time |
| Naming an older version | `changed`, & the note as it was | The note is gone | `busy` |
| While 6 MB of the file are downloaded, three times | Written, read so at once & after, & the download whole | `upload-failed`, & the file gone once the download ended | `busy` |
| From six pages at once, naming one version, ten times | One written each time, & kept. The other five `changed` | The note is gone | `busy` |
| Of a record a library keeps, ten times, as another program reads it | Kept 10 of 10 | Kept 5 of 10 | Kept 10 of 10 |

- **Stopped.** A write over was killed just before each change it makes to a disk, one after another, with a sweep after each: 30 changes on SMB, 15 on NFS 4.2, both again with a download of the file under way, & 31 on SMB with the library at the user level. Every time the note held the old text or the new. Killed between the old file being set aside & the new one taking its name, nothing had the name until the sweep, which put the old one back & said so. No file on the share held the note's name in the clear.
- **The two machines.** T-HRCLOUD3-021 passed first on Ubuntu 24.04's own kernel, 6.8.0-163-generic, in a virtual machine, on SMB & on NFS 4.2. Everything above was then tried on a kernel built from that one's source, which runs as a program, & so at full speed.
- **What it does not hold yet** is an NFS share with too little room left for the account, where a write over is answered `written` & leaves neither text. That is the second half of finding 10.

**2. `-u`, NCR-0042: corrected.** `-u`, `-u=edge`, `-u=<tag>` & `--update` were run from an installation of v1.1.5 & from one of the new final, with updates turned on & a stand-in for curl that answers as GitHub does. Each downloaded the release, stopped at error 29006, exited `1` & changed nothing, file for file, but the command line's own log. As shipped, with updates off, `-u` stops before it asks for anything, with error 29009. README.md's *Upgrading*, which the two security files name now, was walked over v1.1.5 by hand: step 8, below. One older line of README.md still counts self updating among what the Engine already gives HRCloud3: finding 12.

**3. Notes: corrected.** In Chrome for Testing 158.0.8127.107, with somebody typing through each case & a second device writing: the hold's three cases, & the notes' two more. Each of the seven ways they can end, *Keep mine* & *Show theirs* among them, was run six times. Nothing typed was lost, nothing written on the other device was written over unseen, & *New note* made one note however often it was pressed. On `498ab0b` the same test lost words, wrote over the other device's, or made notes nobody asked for, in all seven.

**4. A reload, NCR-0045: corrected.** With the page's own timer, as the first inspection had it:

| How the page is left | The next page comes after | The new final, signed out | `498ab0b`, signed out |
| :--- | ---: | :--- | :--- |
| A reload | 8 seconds | 0 of 5 | 5 of 5 |
| An address | 8 seconds | 0 of 5 | 5 of 5 |
| A link, & one of the page's own buttons | 8 seconds | 0 of 5 each | |
| A reload | 2 seconds | 0 of 18 | 6 of 18 |
| An address | 2 seconds | 0 of 18 | |

No trade was begun while a next page was awaited, & the log held no warning. A page that says it is being left & stays, as for a download, traded its key again after 22 & 23 seconds, then every six, & was signed in still. A copy of a spent key still ends the sign in, whether it is sent with another number or with none, & so does the old key sent again with its own number once the new one has been traded. A page reloaded again before it is back is another matter, & older: finding 13.

### What else changed

- **Findings 6 to 9 are answered.** `holdStorageFile()` returns its sanity check, & its caller acts on it. The wait of about two seconds & the folder the bar goes back to each have a check, seen to fail as F116-31 & F116-40, which are I116-06 & I116-05. The browser check's two races are gone, & a third in its trash step: no run of it here met one. README.md's line on the user level is in CLR-0007's words.
- **A library's own records on SMB** are written again until they have their name, for about two seconds. In the table above, & held by F116-42.
- **T-HRCLOUD3-021, the share test,** does what TR-HRCloud3 says of it. It is calibrated below.
- **Two pages at once:** a write over that looks for a file while another has it set aside waits, & is not answered `missing`. T-HRCLOUD3-021 did it 15 times on each share, & the Inspector's own test 15 times with six pages. F116-43 to F116-45 hold it.
- **The stamps & documents** are under *Traceability*.

### Gates, suites & pages

Each by its registered command, on the final's tree. Ubuntu 24.04, PHP 8.3.6, Python 3.13, bubblewrap 0.9.0. PHP was moved by Ubuntu's own update to `8.3.6-0ubuntu0.24.04.15` as `php-cgi` was installed, before anything ran.

| Check | Result | The first final |
| :--- | :--- | :--- |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 107 PHP files | The same |
| T-HRCLOUD3-018 `hrconvert2-check.sh` | Every check passed, 109 PHP files | The same |
| T-HRPROPRIETARY-003, the doc checker | 38 findings, exit 1, the base's | The same but for their line numbers |
| T-HRPROPRIETARY-004, the message checker | Every check passed: 770 warnings, 359 errors, 775 documented | 769, 359 & 774. The new warning is the lock's, & is documented |
| T-HRPROPRIETARY-005 `--check` | 69 findings, 39 UNAUDITED & 30 OFFPOLICY, the base's line for line | The same |
| `TOOLS/approval_check.py HRCloud3 <tree>`, at `350fd05` & again at `a29414c` | `30 record(s), 66 OK, 7 BEHIND, 0 OUTSIDE, 64 OPEN, 0 FAIL` | 71 OK & 2 BEHIND at `e5eb317`. The register moved, & not HRCloud3: the seven are LibreOffice twice, ImageMagick four times & Tesseract, & HRCloud3 runs none of them |
| T-HRCLOUD3-007, every suite | All 21 pass, 2,621 checks, each count the Evidence's | 2,595 |
| T-HRCLOUD3-001 & 003 of this final, on `498ab0b`'s code | 4 of 308 & 22 of 279 fail, as the Evidence says, a write over on NFS & on SMB among them | |
| T-HRCLOUD3-008 of this final, on `498ab0b`'s code, in mode none | 10 checks fail: the hold's three cases of ground 3, what is typed as a new note is made, ground 4's reload & address, & a page that stays after all | |
| T-HRCLOUD3-008 to 010, in Chrome for Testing 158.0.8127.107, one mode at a time & beside nothing else | none 317, install 296, user 330, choice 354, compress 308 & mark 317, with no problem in any. The Evidence's counts | 284, 272, 306, 330, 284 & 284 |
| T-HRCLOUD3-011, vnu | 541 pages, no error | 433 |
| T-HRCLOUD3-015, the upgrade test, from the base | 16 of 16 | 16 of 16 |

Not run again, as the prompt allows, because no number here differs from the Evidence's: its ten rounds, the second browser, `v1.1.5.json` & `v1.1.4.json`.

### Planted faults

By T-HRCLOUD3-012, in scratch copies of the final, the browser's in Chrome for Testing 158.0.8127.107, in two copies side by side. **`v1.1.6.json`:** all 48. 44 of its 45 faults were killed by the check each names, & its 3 controls survived. The other is F116-38, NCR-0045. Planted alone, twice, it was killed by the check it names. Beside another run it was killed by the check next to that one: observation 3. Each copy matched the final file for file afterwards. The Inspector's own faults, in a list kept outside the tree & not registered:

| Fault | Planted | Tool | Seen |
| :--- | :--- | :--- | :--- |
| I116-09 | A write over tries the lock for 0.4 seconds, & not two | T-HRCLOUD3-001 | `KILLED`: `FAIL  a write over a file another write holds waits for it about two seconds, & is answered busy, whether it names a version or not, & changes nothing` |
| I116-10 | The old file is let go before what was written has its name | T-HRCLOUD3-003 | Caught, by another check than the one the Inspector named: `FAIL  where something takes the name in the moment nothing has it, the write is answered upload-failed, & the file as it was is put back beside what took its name` |
| I116-11 | A file of more than 4 KiB is known by its inode & its time, & not by what it holds | T-HRCLOUD3-003 | `KILLED`: `FAIL  the version of a file of up to 1 MiB is what it holds, to its last byte, wherever it is & whenever it was written, & reading it leaves the handle where it was` |
| I116-12 | A page that stays after all holds its trades until its key is dead | T-HRCLOUD3-008 in mode none | `KILLED`: `FAILED  trade-left-stayed  a page the browser said was being left, & which was not, holds its trades & then trades its key before its life is over` |
| I116-13 | What was written is copied to the note's name, & not given it whole. By hand | T-HRCLOUD3-021 on SMB | 1 of 14 failed: `FAIL  a note is written over twelve times while another program reads it over & over, which finds one whole text or none, & never part of one`, with 33 reads of part of one |
| – | `v1.1.6.json` itself, with F116-24 naming another fault's check & F116-27's text one character out | T-HRCLOUD3-012 | `KILLED ELSEWHERE` & `NOT PLANTED`, C116-01 `SURVIVED`, & exit `1` |

### Calibration under SOP-007

Each tool #112 left PENDING: it passed the tested tree, failed on faults it exists to catch, one of them the Inspector's, & passed again with the file put back. Each is recorded in its TR-HRCloud3 entry, with its blob, in this pull request.

| Tool | Blob | Passed | Failed on | Passed again |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 test_hrcloud3 | `67ea5e1` | 308 | F116-07 to 11, 13, 14, 21, 22, 31 & 33, each its named check, & I116-09. C116-02 passed 308 | 308 |
| T-HRCLOUD3-003 test_storage | `b0c9f60` | 279 | F116-12, 23 to 30, 32 & 42 to 45, each its named check, & I116-10 & I116-11 | 279 |
| T-HRCLOUD3-008 the browser check | `4b30b77`, with `6ab6504` & `0953513` | The six modes above | F116-16 to 20, 34 to 37 & 39 to 41, each its named check, F116-38 as above, & I116-12. C116-03 passed 317 | none 317 & user 330 |
| T-HRCLOUD3-020 `v1.1.6.json` | `d020e2d` | 45 faults caught & 3 controls survived | A copy with one entry that names another fault's check, & one whose text is not in its file, each reported as such | – |
| T-HRCLOUD3-021 the share test | `2f90d9b` | 14 on SMB, twice over, NFS 4.2, NFS 3 & ext4 | On SMB: F116-25, by hand, 6 of 14, the loss of a file while it is downloaded among them, & I116-13. On `498ab0b`, 12 & 9 | 14 on SMB & on NFS 4.2 |

**All five are CALIBRATED, & expire 2028-01-01:** 008 on 2026-12-23, & the other four on 2026-12-22. T-HRCLOUD3-005, 015 & 016 are the same byte for byte as the blobs the first inspection calibrated. A correction that changes one of the five moves its entry again.

### Traceability, drift & embargo

- **Every file is accounted for.** Each of the 21 is in the CHANGELOG's entry, the reconciliation record or both, but `Build/Shares/index.html`, the guard page every folder has, whose blob is the other folders'. Every line the entry gained matches a change, & nothing changed that neither says. The two lines it reworded, on the version & the lock, say what the code does now.
- **Stamps.** The four new since `498ab0b` are what SOP-005's rule gives: `HRC3-SignIn.js` & `share-cli.php` v1.1.6, ABOUT_AUTHENTICATION.txt v4.2.0ur & `test_storage-cli.php` v5.0.0ur, each canon v5.1.5's own number. Every pin matches the version its file declares, as `-v` & the pin check show.
- **The reconciliation record** names the ten functions new in the Storage Core & each it changed, & gives each its reason, & so does the code.
- **The freeze** came at 3:46 PM EST, & the stamps, the documents & the full pass after it, as [NCR-0031](../NCR/NCR-0031.md) asks.
- **Drift.** `TOOLS/drift_check.py` with the same four clones: 0 failures, exit 0, & the same three declared UNRECON lines as the first time. Of `Resources/Engine`, `storageCore.php` alone changed since `498ab0b`. The Authentication Core, `engine.php` & the kernel are v1.1.5's byte for byte, & the pipelines canon v5.1.5's.
- **Embargo read.** Against the Owner's list, given privately: every line added since `498ab0b`, `STATUS.md` & #112, by their meaning, & not by a search for names. In the Inspector's reading none bears on an open embargo. What was checked is in Town_Archive, `NOTES/HRCloud3/v1.1.6/INSPECTION_PRIVATE.md`. This record names no open embargo, & does not say how many there are.

### Diff read

Canon's `CODING_CONVENTIONS.txt`, v3.7.8 at `fc58f42`, was read in full first. HRCloud3's copy is canon's byte for byte. All 21 files' diffs were read, every line, & with them, whole: every function of the Storage Core that a write over goes through, from `storeUploadedFileAt()` to `replaceStoredFileAside()`, with `placeStorageItem()`, `returnStoredFile()` & what recovers a stopped write; `writeStorageRecord()`; `notes.js`; & `HRC3-SignIn.js` to the end of `hook()`.

- **What replaces a file on a share does what its prefaces say.** The lock is on this server's own disk. The disk is asked with an empty file of the write's own. The old file is set aside only once the new one & a record of where the old one goes back to are on the disk. A rename whose answer was lost is judged by the version of what has the name. No path was found by which that way loses a file.
- **What replaces a file in one step does not hand it to the disk first.** `replaceStoredFile()` says nothing of it, & no caller does it. That is finding 10, & how it was looked for.
- **A page being left.** `leave()` holds its trades until its key has one interval to live, 24 seconds after the page came by default, & ABOUT_AUTHENTICATION.txt says what a page slower than that may meet.

### Open items

- **[NCR-0041](../NCR/NCR-0041.md)** is corrected in this final, seen on real shares. It closes with a release.
- **[NCR-0042](../NCR/NCR-0042.md)** is corrected in this final, but for the line in finding 12.
- **[NCR-0045](../NCR/NCR-0045.md)** is corrected in this final, seen with & without its check. HRConvert2's page trades by the same steps, & that part of it is open.
- **[NCR-0044](../NCR/NCR-0044.md)** is the Owner's to settle. `storageCore.php` is v5.1.0ur still, with other bytes than any build before it, as the rule has it.
- [NCR-0014](../NCR/NCR-0014.md) & [NCR-0037](../NCR/NCR-0037.md) are open & not claimed.

### Tag-to-tag upgrade, step 8

`v1.1.5` is the one tag. T-HRCLOUD3-015 walks the route from it, 16 of 16. By hand, as README.md's *Upgrading* says: v1.1.5 was unpacked from a zip as GitHub makes one, with Drive at the user level, a second library at none, a storage reserve of the operator's own, a note, a larger file & something in the trash of each, two accounts & three sign ins open. v1.1.6 was unpacked over `Application`, then `--config --repair` & `-fp`. Both exited 0, & so did `-v`. config.php was the same to the byte, & so was every file of the libraries, the keys & the accounts. All three sign ins went on. Every file read back, the sealed ones with no password asked, & a note from v1.1.5 was written over by its version, & refused at the one before.

`-u` installs no release of HRCloud3, as its documents say now. Ground 2 has the walk.

### Claim clearances, step 9

- **[CLR-0003](../CLEARANCES/CLR-0003.md)** holds for this final. T-HRCLOUD3-001 passed its 308 checks under `strace`, & none of the 10,787 `connect()` & `sendto()` calls that 2,163 of its processes made was toward an internet address. Of what the two security files' new lines name, `-u` alone goes out, & only when it is asked to.
- **[CLR-0007](../CLEARANCES/CLR-0007.md)** holds for this final. README.md's line on the user level gives the condition now. With the library on an SMB share at the user level, no file the share held had the note's name in the clear, the record of a write stopped halfway among them.

Both stay confirmed for v1.1.5 until a release carries this work.

### Findings

Numbered on from the first inspection's.

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 10 | **A save over a note can leave neither the old text nor the new.** What a page sent is renamed over the file before it is handed to the disk, & nothing asks whether the disk kept it. On a disk formatted as XFS, a power cut within about half a minute of a save left the note at 0 bytes. On an NFS share whose server had too little room left for the account, the save was answered `written`, & the note held the first part of the new text. v1.1.5 does both. README.md & ABOUT_APPS.txt promise the old file or the new one, "the power going included". [NCR-0064](../NCR/NCR-0064.md) | Major | Yes, HOLD-0007, unless the Owner lets it go by concession |
| 11 | **An upload to the same NFS share is answered as uploaded, with only part of it kept.** Older than v1.1.6, & canon's Storage Core has the same lines. [NCR-0065](../NCR/NCR-0065.md) | Major | No |
| 12 | **README.md still counts self updating among what the Engine already gives HRCloud3,** under *What the Engine Already Gives It*, while *Upgrading*, further down, says `-u` installs no release yet. [NCR-0042](../NCR/NCR-0042.md) | Minor | No |
| 13 | **A page reloaded again before it is back signs its user out,** & says nothing of why. Nothing is lost or exposed. v1.1.5 does the same, & it is not NCR-0045's cause. [NCR-0066](../NCR/NCR-0066.md) | Minor | No |

**Observations,** which ask for nothing:
1. As shipped, with updates off, `-u` stops with error 29009 & tells its operator to turn them on & run it again. The three documents name 29006, which is what comes once they have.
2. On an SMB share mounted with `noserverino`, a file of more than 1 MiB is answered `changed` each time a write names the version the last write was answered with. ABOUT_APPS.txt says it may be, & nothing is lost by it.
3. T-HRCLOUD3-008's check that a page left by a reload comes back signed in takes it for signed in as soon as it is drawn so, before its first trade is answered. Beside other work it can pass with F116-38 planted. The check next to it, that the old page began no trade, does not, so the run fails either way. Its *Limits* say so now.
4. On NFS a file written over while it is downloaded shows its user a second one beside it, named `.nfs` & a number, until the download ends. That is the old file, which the kernel's own NFS client sets aside. Nothing is lost by it.
5. **Not tried here:** an SMB server other than Samba, a real NAS, two servers on one share, a file server that loses its own power, & any browser but Chrome.

### Decision

**HOLD,** by [HOLD-0007](../HOLDS/HOLD-0007.md), for finding 10.

The hold's four grounds are corrected as it found them, & so are the first record's findings 6 to 9. The final is the commit, the tree & the 21 files its notes name, & every gate, suite & mode gives the Evidence's result.

Finding 10 is why it stays held. It is in what this final changed, `replaceStoredFile()`, & against what this final promises. A save is answered `written`, or the power goes a moment after one, & the note is gone, old text & new. What releases it is in [NCR-0064](../NCR/NCR-0064.md) & in the hold's notes, & one step corrected both halves of it in a scratch copy.

v1.1.5 loses a note the same two ways, & v1.1.6 makes neither worse. It mends other faults that v1.1.5 has, one of which loses a file as well. So there is a case for releasing it as it is & correcting this next. That case is the Owner's to weigh, & not the Inspector's: a release that can lose a user's file, & says it cannot, does not conform.

If it is corrected, what is to be inspected again is the correction, the checks that hold it, & the documents it touches. The rest of this record stands for every file that is the same byte for byte.

## Re-inspection, 2026-12-23: the third final

**Result:** PASS, on re-inspection of the third final

[NCR-0064](../NCR/NCR-0064.md) is corrected, & nothing in what changed holds v1.1.6. What a page sends to be saved over a note is on the disk, & the disk has said so, before anything touches the note. Where the disk does not hold all of it, the save is refused & the note is as it was. The power was cut 245 times, during a save & after one, & 168 saves were sent to a share with too little room left. Each left the old text or the new one, whole.

**v1.1.6 goes out with [NCR-0069](../NCR/NCR-0069.md) open,** by the Owner's concession in [HOLD-0008](../HOLDS/HOLD-0008.md), which names this version. In HRCloud3 that fault can leave a user's new files unencrypted, which the record he conceded it on does not say. He was told at 2:45 AM EST, & had not answered when this was written. Finding 14 has it.

- **Inspector:** the one who wrote the note above, Claude Opus 5.6 at maximum effort, in the same chat. It built none of what answers the hold.
- **Built by,** as the notes say: Claude Opus 5.6 at maximum effort, in the HRCloud3 chat.
- **Scope:** what changed from `c24beaf`, & nothing else, by the Quality Manager's prompt & the Owner's word. The two notes above stand for every file that is the same byte for byte.
- **Received:**
  - The final, `hrcloud3/v1.1.6-final`, commit `d34d9dec35677a576b7b7752a3046ae22fbf5013`, git tree `3f625cddaa8fcaf66876c137f4d7ef58358fa6a2`, one commit after `c24beaf`. `git -c tar.umask=022 archive` of it is SHA-256 `a8ed23ac7077b8b7016523218303f82c28a36a0e1ea4a2c08acdf79f23fee84d`, the notes' own: 383 files, each 644, & no link.
  - From `c24beaf`: eight files, 185 lines in & 28 out. They are `storageCore.php`, `test_storage-cli.php`, `v1.1.6.json` & five documents. None is new, & no page, script or mode is changed. From the base, 51 files, 15 new & 36 changed, as before.
  - The status notes & the security brief, as written at 2:05 AM EST, `FIXES.md`'s part 8 & the Quality Manager's prompt, in Town_Archive, & Purple_Team #116.
  - The Owner's word that the list of open embargoes, given privately, is whole, & that he still means to tag v1.1.6.
- **Where things stand,** at 2:41 AM EST: HRCloud3's public `master` & its one tag, `v1.1.5`, are the base, `32d0d3d`. Every blob TR-HRCloud3 names for v1.1.6 is that file's blob in this final.
- **The date line** reads `COMMIT 12/23/2026`. With `12/24/2026` there & nothing else changed, the git tree is `3c16165d1909da41307287790e63cbfa981708ff`, & would be the tree inspected here.

### The changed lines, read

- **`storageFileIsOnDisk()`** opens what was sent where it waits, hands it to the disk with `fsync()`, & reads its size only where that said yes. The size is held to what the page sent. A sealed file is held to its own header, which is whole only at the length it names.
- **`writeStorageFileOver()`** asks it once: after what was sent is whole, & before the note is held, before the disk is asked whether it replaces an open file, & before anything is renamed. So it covers both ways a file is replaced. A no is answered `upload-failed`, with a warning of its own, & what was sent is taken away.
- **The rest** is what those two ask for. `replaceStoredFile()` is changed in its preface alone, & `replaceStoredFileAside()` not at all. The reconciliation record's eleven functions & three warnings are the code's, & the tests' README gives the counts seen here.

**Two questions the Quality Manager asked:**
- **What holds `replaceStoredFileAside()`'s own `fsync()` now? Nothing, & nothing needs to.** With it taken out, I116-16, T-HRCLOUD3-003 passes whole. The older check that held it now sees the save refused one step sooner. What that function hands to the disk is there already, because its one caller is reached only once the disk has said so. A second caller would have to ask first, as `replaceStoredFile()`'s preface says. The record that the next sweep needs goes by `writeStorageRecord()`, whose own `fsync()` has checks.
- **Does Ubuntu's `php.ini` refuse `fsync()`? No.** `disable_functions` is empty in each `php.ini` Ubuntu 24.04 installs, for Apache, the CGI & the command line. No document of HRCloud3's has an administrator put it there.

### NCR-0064's two halves

**The power.** HRCloud3 was installed as README.md says, on an XFS disk of its own, with alice's note in a library at none, one at the install level, one at the install level that compresses, & one at the user level. One note was saved over, & the disk cut off with nothing flushed. Then the server was started on what the disk held, & alice signed in & read her note.

| The power goes | The third final | `c24beaf`, the same way |
| :--- | :--- | :--- |
| 4 seconds after the save, where another program had handed a file of its own to the disk | The new text, 12 of 12 | 0 bytes, 4 of 4 |
| 27 seconds after the save, on a disk in use for ten seconds before it | The new text, 12 of 12 | 0 bytes, 4 of 4 |
| At 27 moments up to 120 ms after the save is sent, while another program hands file after file to the disk | The old text or the new, 108 of 108 | 0 bytes, 14 of 28 |
| At 24 moments up to 90 ms after it is sent, as it is answered, & 27 seconds after it on a disk just mounted | The old text, 110 of 110 | Not tried |
| A whole machine's, 26 seconds after the save, at none | The new text, 3 of 3 | 0 bytes, 4 of 4, in the note above |

Each cut but the last three had a server started on what it left. There her next save was written every time, & the log had nothing to say. So a save answered `written` can still be undone by a power cut in the next half minute, & the old text is back then, whole.

**The share.** On an NFS server that holds HRCloud3's account to a quota, on 4.2 & on 3, at the same four levels, six saves each of 186,000 to 3,149,728 bytes, with less room left than each needed. All 48 were answered `upload-failed`. The old text was whole, nothing was left in the incoming folder, & one warning said why. Each was written once there was room. Seven of the same saves to `c24beaf` lost seven notes.

**The size alone would not have shown it.** One of those seven left `c24beaf`'s note at all 3,149,728 bytes, with neither text in it: the server had no room for a part & kept what came after. So 120 more saves of random sizes went to a scratch copy that writes down what the disk answers. Each was refused, with the old text whole. In 22 of them the size was right, & only the disk's own answer said that a part was lost.

**It refuses nothing that it should keep.** 315 saves of 0 to 3,000,000 bytes, on either side of each size the sealed format turns on, in five libraries on ext4, one for each level & for compression, were written & read back at the version they were answered with. The middle one took 31 ms, & 28 with `c24beaf`.

### Evidence re-run

| Check | This inspection | The Evidence |
| :--- | :--- | :--- |
| T-HRPROPRIETARY-001 `hrconvert2-check.py`, & T-HRCLOUD3-018 `hrconvert2-check.sh` | Every check passed, 107 PHP files | The same |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | 38 findings, `c24beaf`'s but for line numbers | The same |
| The message checker, `hrconvert2-messages-cli.php` | 771 warnings & 359 errors have a line each, & 776 documented warnings a call. One warning more, this correction's | The same |
| `hrconvert2-approvals.py --check` | 69 findings, `c24beaf`'s line for line | The same |
| `TOOLS/approval_check.py` & `TOOLS/drift_check.py` | 66 OK, 7 BEHIND, 0 OUTSIDE, 64 OPEN, 0 FAIL, as before. 0 failures | |
| Every suite, by T-HRCLOUD3-007 | 21 suites, 2,624 checks, each passed, exit `0` | The same |
| T-HRCLOUD3-021, the share test | 14 of 14 on SMB 3.1.1 & on NFS 4.2 | 14 of 14 on each, & with `noserverino`, on NFS 3 & on ext4 |
| T-HRCLOUD3-003 of this final, on the older finals' code | 3 of 282 fail on `c24beaf`, the three new ones, & 25 on `498ab0b` | 3 & 25 |

Not run again, by the prompt, because nothing they read has changed: the browser check, the page validation, the upgrade test, the declared faults planted for other tools, & the clearances.

### Calibration

| Tool | On the final | What it was seen to catch | Passed again |
| :--- | :--- | :--- | :--- |
| T-HRCLOUD3-003 `test_storage-cli.php`, `e604786` | 282 of 282 | F116-46 to F116-50, & the 14 older faults it must catch, each by the check `v1.1.6.json` names. The Inspector's own, I116-15, which reads the size before the disk is asked & not after, by the last of the three new checks | 282 |
| T-HRCLOUD3-020 `v1.1.6.json`, `cf79f5d` | Each of its 53 texts is in the final once, & 48 of its entries are as they were | F116-46 to F116-50, each `KILLED`. The Inspector's own is in the list: a copy whose F116-47 names another fault's check & whose F116-49 is one character out came out `KILLED ELSEWHERE` & `NOT PLANTED`, exit `1` | – |

A third fault of the Inspector's, I116-14, took a cut file for a whole one where its header names the right length. It survived because it changes nothing: a cut file's header is handed on with no length. Every copy matched the tree file for file afterwards.

### README.md's two lines

- ***Installing* says Debian or Ubuntu Linux.** The Owner's word is that Red Hat & Rocky are not supported. Everything in these three notes ran on Ubuntu 24.04. Debian was not tried here, because its packages cannot be reached from this workspace.
- ***What the Engine Already Gives It* no longer counts self updating.** That was the last line of [NCR-0042](../NCR/NCR-0042.md). README.md, SECURITY.md & SECURITY.txt now say one thing of `-u`.

### Traceability & embargo

- **Traceability.** Every changed line belongs to NCR-0064, to NCR-0042 or to the line on Debian & Ubuntu. Nothing else went in. No stamp moved, by the version rule: each of the files had its stamp from the second final.
- **Embargo read.** Against the Owner's list, given privately: every changed line, the commit's message, #116 & this note, by their meaning. In the Inspector's reading none bears on an open embargo. What was checked is in Town_Archive, `NOTES/HRCloud3/v1.1.6/INSPECTION_PRIVATE.md`. This record names no open embargo, & does not say how many there are.

### Findings

Numbered on from the note above.

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 10 | [NCR-0064](../NCR/NCR-0064.md), from the note above. Corrected | Major | No longer |
| 12 | [NCR-0042](../NCR/NCR-0042.md)'s last line, from the note above. Corrected | Minor | No |
| 14 | **By NCR-0069's fault, the repair can turn a library's encryption off.** In HRCloud3's `config.php` the setting after `$MarkPageComponents` is `$Libraries`. With a comment behind the value of the first, `--config --repair` put the second back to its default. Drive had been kept with each user's own key. The next file saved there was in the clear on the disk, `-v` said OK & nothing was logged. A library the administrator had added was gone from the pages, with its files still on the disk. Files sealed before stayed sealed, & opened. v1.1.5 does the same. [NCR-0069](../NCR/NCR-0069.md)'s note of this date has it whole | Major | No, by the Owner's concession for NCR-0069 |

**Observations,** which ask for nothing of this release:
1. Finding 14 is outside what changed. It is here because the prompt has what exposes a user's file told to the Owner at once. What v1.1.6 tells its users opens with NCR-0069's step, & would serve them better by naming the libraries.
2. What the note above has as *read, & not tried* is as it was: where something has the old file open on NFS, Linux's own client takes two steps, & a power cut between them would leave the old text under a name that begins `.nfs`. The text is not lost by it.
3. [NCR-0065](../NCR/NCR-0065.md) & [NCR-0066](../NCR/NCR-0066.md) are as they were, for a later version. NCR-0065's note says what the share showed of a file's size.

### Decision

**PASS.** The final is the commit, the tree & the eight files its notes name. NCR-0064 is corrected in both halves, each seen on a real disk & a real share, & each with checks that fail on the code it holds. README.md's two lines are right. Every check named above gives the Evidence's result.

So all that [HOLD-0007](../HOLDS/HOLD-0007.md) was placed or kept for is corrected in this tree. Closing it is the Quality Manager's. Whether his concession stands with finding 14 known is the Owner's to say, before he tags.

## Pushed, 2026-12-23

Recorded by the Quality Manager. Release pull request: HRCloud3 [#19](https://github.com/zelon88/HRCloud3/pull/19), commit `51acf12dca3413c09f8eb9f3d4e32fc7953d7c0d`, tree `3f625cddaa8fcaf66876c137f4d7ef58358fa6a2`, the tree that passed. The Owner merged it at 3:35 AM EST as `5007800`, with the gate green, & tagged it v1.1.6. [NCR-0069](../NCR/NCR-0069.md) goes out open, by his concession in [HOLD-0007](../HOLDS/HOLD-0007.md).
