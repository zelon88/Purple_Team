# REL-HRProtect-v1.0.1

**ID:** REL-HRProtect-v1.0.1
**Product:** HRProtect v1.0.1, commit `54b3bbae8ed59a97feeabf9802d7eb0680dec6ef` in Town_Archive, marked `hrprotect/v1.0.1-final`, tree `eaa4b11f500b9c37f7ee0496ecb1441c46f6a7d1`
**Engine:** v5.1.7r
**Result:** PASS
**Inspected:** 2026-12-23, in about 70 minutes of work, of the 2 hours. The session stood still for two hours in the middle, & the Owner said to continue
**Inspector:** Claude Fable 5.2 at maximum effort, as the hand-off states both
**Built by:** Claude Fable 5.2 at maximum effort, in one chat & one session, whose context was summarized at least seven times
**Against:** v1.0.0, the newest tag, public `a1b36f7`, tree `753e4b3`
**Linked:** [CLR-0005](../CLEARANCES/CLR-0005.md), [NCR-0034](../NCR/NCR-0034.md), [NCR-0076](../NCR/NCR-0076.md). No hold

## Received

All of it, & the hand-off says what the notes say. `inspection_scope.py` gives the hand-off's scope: 118 files, 17 code, 56 a tool, 3 set up, 1 a page, 4 an approval & 37 words. How it came:

- The cell's images were made here, `base` in 65 seconds & `hrprotect-v1.0.0` in 34, because `fetch.sh` found no release named `test-cell` in Town_Archive that this session could read. `apt-get install -y mmdebstrap zstd`, as the cell's page gives it, found no `zstd` until `apt-get update` had run.
- The session's environment shut down once, 50 minutes in, & ended two runs, which were made again. When it came back the final, both repositories & the embargo list were as they had been.
- `TR-HRProtect.final.md` is the register as it would stand. Finding 4 is of three of its lines.
- By the Owner's word in the hand-off, what the tree itself says of the embargo list's rows 2 & 3 goes public with it. This record says of them what the CHANGELOG & the list allow, & no more.

## The cell's part

`inspect.py HRProtect <clone> v1.0.0 54b3bba --in=<Town_Archive>`, at Purple_Team `67f4617`. No FAIL, in 135 seconds.

| Step | Verdict | What it said |
| :--- | :--- | :--- |
| tree | PASS | `eaa4b11f500b9c37f7ee0496ecb1441c46f6a7d1`, 213 files, 0 links, 0 that anybody may write |
| gates | PASS | `engine-check.py`, 38 PHP files. `engine-check.sh`, 40. `engine-doccheck.py`, 40 plain text & 3 markdown documents. `engine-messages-cli.php`, 711 warnings & 173 errors, & 148 apart in 19 lines. `engine-approvals.py`, 0 to look at, 6 OFFPOLICY & 27 UNAUDITED, known |
| register | PASS | `approval_check.py`: 4 records, 6 OK, 0 BEHIND, 0 OUTSIDE, 27 OPEN, 0 FAIL. `drift_check.py`: 8 OK, 2 UNRECON, against canon at `457427e` |
| suites | PASS | 31 of 31 the first time, & 5 whose part of the Engine this tree does not hold. HRProtect's six: 285, 270, 148, 316, 304 & 242 |
| upgrade | PASS | By hand, as `README.md` says: 0 settings lost or changed, 0 new. The page answers 403. `-v` complains of nothing new |
| update | PASS | By `-u`: the same |
| use | SKIP | HRProtect has no end to end test that runs on an installation. `hrprotect-e2e.sh` makes its own, & passed 1,030 of 1,030 four times, below |
| install | PASS | The installer exits 0. `-v` exits 0 & the page answers 403 |

Each count is the Evidence's but one. A round of `hrprotect-suites.sh` counts 3,966 checks here & 3,958 there, because `test_folders-cli.php` makes 77 checks in the cell, 8 more than in the team's runner.

## Read, & tried

| What this version changes | What was read or tried | Found |
| :--- | :--- | :--- |
| Canon v5.1.7, 70 of the 118 files | `check_adoption.py` against `canon/v5.1.7-final`: `Every check passed.` 53 are canon's byte for byte, & 17 but for the mark `r`. Not read again | Nothing |
| `protectCore.php`, `versionInfo.php`, `config.php` & the three files of the contract | Each diff, whole: the version, seven pins, PHP Zlib out of HRProtect's half of the manifest, & comments. `--build --pins`: 23 pins, 22 match, 1 set by hand. `-v`: 1.0.1 on 5.1.7r, the manifest 1.0.1, the settings 1.0.0 | Nothing |
| *Harden how a quarantined file is put back.* Change 17 | Read whole, & tried. Seen on v1.0.0 first & then on the final, as WI-003 asks of a correction | It holds |
| *Harden how a scan's log is read.* Change 18 | The same | It holds |
| A file into the quarantine & back, & a scan with ScanCore | On the cell's upgraded server, twice. A scan of a folder with ScanCore found the test file & took it into the quarantine, & the other file was clean. Put back, the file was root's & 0640, as it had been. The second time is in the private note | As v1.0.0 does, line for line |
| The upgrade & the way back | Beside the cell's two: `-fp` from the tree of v1.0.1 over v1.0.0 as shipped, status 0. Then `-fp` from v1.0.0's tree: refused, status 1, naming `appCore.php`, & nothing changed. Then the two commands `README.md` gives: v1.0.0 on its own Engine, reading the events v1.0.1 left | As `README.md` says |
| The Engine's tools under their new names | Five old names, each from the tree's root: each ran the new tool & left as it does | Nothing |
| Changes 13 & 14, carried on `engine-doccheck.py` & `engine-messages-cli.php` | Each against canon's & against v1.0.0's copy. Canon's own doc checker, in a copy of this tree: 33 `NAMES` findings, ten for the six names v1.0.1 adds, as the reconciliation record says | Nothing |
| HRProtect's own tests & tools, & the adoption scripts | Each diff, & each tool calibrated, below. The three tests that install, with a file that fails standing where `bwrap` is: each left with 4 & its `STOPPED.` line | Finding 1 |
| The page | `pageCore.php` is canon's, & HRProtect draws no page with it. The page answers 403 | Nothing |

How Changes 17 & 18 were seen to hold is in Town_Archive, `NOTES/HRProtect/v1.0.1/INSPECTION_PRIVATE.md`.

**The 17 tools that waited are calibrated.** In machines made from `hrprotect-v1.0.0-tests`, with no network & `/etc/apache2` moved aside. The team's faults, by the hand-off's command: `10 fault(s): 10 caught & 0 not`, 10 of 10 tools passing before & after, in 13 minutes 44 seconds. Mine are I101-01 to I101-18: ten as one list through `hrprotect-plant.py`, each `CAUGHT`, & eight by hand. `hrprotect-mutate.py --guards`: 172 of 172 killed, in 431 seconds. `TR-HRProtect.final.md`, on Town_Archive's `main` at `f802521`, has every line.

| T-HRPROTECT | Passes | Its team's fault | Mine |
| :--- | :--- | :--- | :--- |
| 001, the check suite | 285 of 285 | A mutant of 011's, by rule: 198 & 87 | I101-11: 282 & 3 |
| 003, the schedule suite | 148 of 148 | A mutant of 011's, by rule: 17 fail, then `STOPPED.` | I101-12: 146 & 2 |
| 004, the scan suite | 316 of 316 | `--guards`: it kills 94 first | I101-13: 314 & 2 |
| 005, the events suite | 304 of 304 | F100-01: 303 & 1 | I101-01: 303 & 1 |
| 006, the detach suite | 242 of 242 | `--guards`: it kills 78 first | I101-14: 239 & 3 |
| 007, `hrprotect-suites.sh` | `ALL PASSED`, 31 runs, three times | F101-10: `NOT ALL PASSED. 1 of 31` | I101-04: the same line. Finding 1 |
| 008, `hrprotect-e2e.sh` | 1,030 & 0, four times | F101-07: 1,029 & 1 | I101-10: 1,027 & 3 |
| 009, `hrprotect-stop-as-systemd.sh` | 92 & 0, four times, no run over before its signal | F100-13: 91 & 1 | I101-09: 74 & 18 |
| 010, `hrprotect-upgrade.sh` | 158 as expected, four times | F101-05: 157 & 1 | I101-08: 157 & 1 |
| 012, `hrprotect-plant.py` | Ten of ten caught, exit 0 | With 014: its five verdicts, exit 1 | I101-16 `NOT CAUGHT`, I101-17 `DID NOT HOLD`, exit 1 |
| 013, `hrprotect-faults.json` | Eleven of its twenty faults, each found once & caught | The same | I101-18: `NOT PLANTED`, exit 1 |
| 015, `check_adoption.py` | `Every check passed.`, 168 files | F101-02: `MARKS`, 1 finding | I101-07: `GUARDS`, 1 finding |
| 016, `adopt.sh` | Exit 0, & the copy unchanged | F100-08, through 015: `DOCUMENTS` | I101-15: it stopped, exit 1 |
| 018, `engine-doccheck.py` | `Every check passed.` | F101-11: `NAMES`, 3 findings | I101-05: `NAMES`, 1 finding |
| 019, `engine-messages-cli.php` | `Every check passed.` | F100-05: 2 findings | I101-06: 2 findings |
| 020, `test_messages-cli.php` | 43 of 43 | F100-03: 41 & 2 | I101-02: 41 & 2 |
| 021, `test_quarantine-cli.php` | 177 of 177 | F101-08: 175 & 2 | I101-03: 167 & 10 |

## What it says

- **Read against the tree & the runs:** every line v1.0.1 adds or changes in `README.md`, the two security documents, the three pipelines' `README.md`, `ABOUT_COVERAGE.txt`, the CHANGELOG, `README_HRPROTECT.txt`, the reconciliation record, & what HRProtect adds to the Engine's documents. Each is so, but for findings 2 & 3.
- **[CLR-0005](../CLEARANCES/CLR-0005.md) is confirmed again.** Its cleared wording stands at `README.md` lines 8 & 17, `SECURITY.md` line 69 & `SECURITY.txt` line 86, word for word. Watched under `strace` with a network to reach, as shipped: `-fp`, `-v`, a scan that found & quarantined the test file, the quarantine's list, a restore, `--app-coverage` & its `--probe`, `-u`, `-c now` & both commands of the schedule. No process of HRProtect's tried to reach another host. `apache2 -t`, which `-fp` runs, asked the machine's resolver twice for the machine's own name, as it does at v1.0.0. `-u` answers that automatic updates are off.
- **The embargo read.** Every open row of `EMBARGOES_PRIVATE.md`, against the 893 lines the final adds that canon's v5.1.7 does not hold, & against this record. Of rows 2 & 3 the tree says more than the list lets a line say, & goes public as it is, by the Owner's decision. No line of HRProtect's touches another row. Row by row, it is in the private note.

## Trace

- **Files.** 70 are canon's. Of the 26 the CHANGELOG's new lines do not name, 13 are canon's, 4 are the approval records its line on them covers, 6 are suites its two lines on suites cover, 2 are the files its lines on HRProtect's additions are written from, & 1 is `versionInfo.php`.
- **Stamps & pins, by SOP-005.** Each file of HRProtect's own that changed & carries a stamp carries v1.0.1: `protectCore.php`, `config.php` & its template, `app-engine-config.php`, `depends.php` with its pin, `check_adoption.py`, five unit suites & the five `hrprotect-` tools. Canon's files keep canon's numbers, with `r`. The five HRProtect changed carry `ur` on canon's own number: v5.1.7ur twice, v4.3.1ur, v5.0.0ur & v4.3.2ur. The settings stay at v1.0.0, because none is added, & `--config --repair` writes nothing.
- **The reconciliation file.** Change 16 is closed, as canon took it. Changes 17 & 18 are new, each on the line that lists its file. Changes 13, 14 & 15 wait. `check_adoption.py` holds that list to the files that differ.
- **The CHANGELOG has no line of its own for Change 18.** It names it twice in passing. That is the plan's order, & the embargo list would let it the line above.

## Findings

| # | Finding | Severity | Which of the four, or next version |
| :---: | :--- | :--- | :--- |
| 1 | **Canon's `test_kernel-cli.php`, which v1.0.1 carries byte for byte, does not always end when it is run from HRProtect's root.** Its section for `copyFileWithoutFollowing()` starts a writer through `timeout 12` & ends it at once. `timeout` of coreutils 9.4, ended within about two milliseconds of its start, can be gone with what it started still running, & the suite then waits on that for good. Seen once in the 7 runs of it that the cell's part & `hrprotect-suites.sh` made, where it had waited more than 23 minutes when the session's environment shut down. Then by itself, 20 times, each ended at 40 seconds: 14 passed 191 of 191, & 6 had not ended. The team's ten rounds each passed. `hrprotect-suites.sh` gives a suite forty minutes, & I did not see that limit act | Major, of a test | Next version, & canon's. By step 1, a suite that fails & then passes is a finding about the test |
| 2 | `README_HRPROTECT.txt`, under *WHAT HAS BEEN RUN AT v1.0.1*, says the approvals tool counts 27 unaudited, one more than at v1.0.0, *because the record of the ScanCore pipeline names PHP Zlib now*. The count is so. The reason is not: that record named PHP Zlib at v1.0.0. The one more is in `Documentation/DEPENDENCY_APPROVALS.txt`, the record of the Engine's half | Minor | Next version |
| 3 | `Resources/Pipelines/ScanCore/README.md`, line 25, & that pipeline's approval record now give PHP Zlib the purpose the Engine's manifest gives it, which is of a library that compresses. They no longer say what ScanCore reads with it, or that a scan reports a compressed member as incomplete without it. `ABOUT_DEPENDENCIES.txt` still does. It is what canon's tool writes once the entry is the Engine's | Minor | Next version |
| 4 | `TR-HRProtect.final.md`: the Path lines of T-HRPROTECT-001, 003 & 004 say each suite lifts two more functions of the kernel's. Each lifts one, `temporaryPathBeside`. 005 & 006 lift two. The tree's own documents have it right, & each calibration says so beside its line | Minor | The register's, before it is opened |

## Seen, & not pursued

- Two older lines carry wording CLR-0005 bars: rule 18 of canon's `CODING_CONVENTIONS.txt`, & line 15 of the bundled ScanCore's own `README.md`. Each is as v1.0.0 has it.
- `-fp`, refusing the tree of an older version, ends with a line about a drop-in, which is not the way back `README.md` gives. It is canon's line.
- One more is in the private note, because the embargo list binds it.

## Decision

**PASS.** Nothing this version changes is new or worse than v1.0.0, & both of its corrections hold. In the cell's part every gate & suite passed, & each of the 17 tools that waited passed, failed on a fault of its team's & failed on one of mine. The one run that did not end waited on canon's own suite, which passed 14 times of 20 by itself, & the fault is that test's. One line is not so, finding 2, & two say less than they did, finding 3. Holding the version for either would protect nobody, & would keep installations on a version without its two corrections. What the tree says of the embargo list's rows 2 & 3 is the Owner's to publish, & he has decided it.
