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
