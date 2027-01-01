# REL-HRConvert2-v4.5.1

**ID:** REL-HRConvert2-v4.5.1
**Product:** HRConvert2 v4.5.1: Town_Archive's `hrconvert2/v4.5.1-final`, commit `9c0fe9a870ef573fc82f5e06d92a2ef0993dd12b`, tree `e10dd7981acdc4cd4deb4a8c6c1afdd39608c454`. It is `b5ae6ae` & the five CHANGELOG lines of the Owner's word at 3:48 PM
**Engine:** canon v5.2.1. Of the 73 Engine files this version changed, 54 carry canon's number with `ur` in their stamp line & 19 have none
**Result:** PASS
**Inspected:** 2027-01-01, 4:25 to 6:20 PM EST, 1 hour & 55 minutes, within the hand-off's 3 hours. The workspace restarted once, at about 5:49 PM, & one calibration was run again
**Inspector:** Claude Opus 5.5, maximum effort, as the hand-off states, M-003. Session https://claude.ai/code/session_01EZy3Cf9xqTZs98RTfmoTsr. The final was built on Opus 5.6, & [MN-0022](../../MEETINGS/MN-0022.md) has Opus 5.5 inspect what Opus 5.6 builds
**Built by:** Claude Opus 5.6, maximum effort: the HRConvert2 Builder, BUILD-0007, in one session by its commits' trailers, 26 commits on `hrconvert2/master`
**Against:** v4.5.0, tag commit `cf130c6`, tree `8b64bbc`, the tree of Town_Archive's `hrconvert2/master`
**Linked:** [WO-0026](../../WORK_ORDERS/WO-0026_HRCONVERT2_V451.md), [MN-0032](../../MEETINGS/MN-0032.md), [MN-0021](../../MEETINGS/MN-0021.md), [NCR-0091](../NCR/NCR-0091.md), [NCR-0092](../NCR/NCR-0092.md), [NCR-0107](../NCR/NCR-0107.md), [NCR-0108](../NCR/NCR-0108.md), [NCR-0111](../NCR/NCR-0111.md), [NCR-0112](../NCR/NCR-0112.md), the register in #179

## Received
All of it. The hand-off is `INSPECTION_PROMPT.md` word for word, & commit, trees & tag are as it says. No hold is open on HRConvert2. `inspection_scope.py` reads 177 files: 28 words, 35 a tool, 7 set up, 64 a page & 43 code. 48 are named by no new CHANGELOG line, & `STATUS.md` explains each.
- **274 files are canon v5.2.1's, blob for blob,** against the public tag `896f239` with `Example/HRConvert2` laid over the kit as `assemble-example.sh` lays it, & its `.github/FUNDING.yml`. None of them is among the 177, & they were read no further. ScanCore's 26 files are canon's.
- **The hand-off's 81 "Engine files" are the 81 that share a path with canon's & that v4.5.1 changed:** 73 are the Engine's, & each is in the v4.5.1 section of `ENGINE_RECONCILIATION_HRCONVERT2.txt`. 8 are HRConvert2's own: the core, `versionInfo.php`, the contract's two & four documents. `STATUS.md` names them, the contract's two as one.

## The cell's part
`inspect.py HRConvert2 ../hrconvert2 v4.5.0 9c0fe9a --in=Town_Archive --keep=try-it`, T-PURPLE-010 at Purple_Team `3d9f8ae`, 4:29 to 5:23 PM, Ubuntu 24.04, PHP 8.3.6, bubblewrap 0.9.0, from `fetch.sh hrconvert2-v4.5.0-tests`. **Every row is the Evidence's,** the Tester's cell on candidate 2 in `TESTS_c2.txt`, count for count:

| Step | Verdict | What it said |
| :--- | :--- | :--- |
| tree | PASS | `e10dd79`, 975 files, no link, none anybody may write |
| gates, 5 | PASS | `engine-check.sh` & `.py`, doccheck, messages, approvals: 55 UNAUDITED, known |
| register | PASS | `approval_check.py`: 31 records, 88 OK, 0 BEHIND, 0 OUTSIDE, 55 OPEN, 0 FAIL. `drift_check.py`: 10 OK against `896f239` |
| suites, 54 rows | PASS, 912 s | 52 of 52 the first time, every count the Tester's. test_quarantine & test_starter SKIP, each stopped by its own rule, no Quarantine pipeline & no assembled Starter, NCR-0091 |
| upgrade, v4.5.0 to v4.5.1 by hand | PASS, 9 s | 0 settings lost or changed, 0 new. Accounts 1 & 1. `-v` complains of nothing new |
| update, by `-u` | PASS, 10 s | The same |
| use, end to end | FAIL, 1232 s | 357 checks, 345 passed, 12 failed, the Tester's 357, 345 & 12. **All twelve are Part 10's ClamAV runs,** for the cell has no signatures, NCR-0107, & those runs name the files NotScanned. On the Tester's computer Part 10 passed, `TESTS_c2.txt` [21] & [23]. No other row failed. SKIP: 3.22 & 3.23, NumPy; 7.8, 7.11 & 9.1 to 9.4, the shipped settings; 11.32, no Rar |
| install, a clean machine | PASS, 983 s | The installer exits 0, `-v` exits 0, the page answers 200. Not there: FFMPEG, FFprobe, trimesh, Calibre & Rar, whose hosts this workspace refuses, & 3D models for want of trimesh, as on v4.5.0 |

- **NCR-0092,** in a machine of the cell: test_checkers as root, 14 of 14, & with `SUDO_UID` & `SUDO_GID` 1000, 11 of 14: 1.3, 1.4 & 1.7 fail, naming user 1000. That is NCR-0092's three. The release page says four, 1.6 too, which is the Tester's run through `sudo` from root, 10 of 14.
- **The cell met no sandbox outage, but its machines keep every sandbox's first process as a zombie,** & by every sign that is what stopped the Tester's. Finding 1.

## Read, & tried
| What this version changes | What was read or tried | Found |
| :--- | :--- | :--- |
| The Engine, 73 files | All of `engine.php`'s diff, & the kernel's, the Setup, Pipeline & Workflow Cores', ClamAV's & ScanCore's pipelines, the authentication & resource managers & archive extraction: tool folders, holds, sweeps, placing a file, held names, detached workers, the listener's time, the refusals, the config's adoption | Nothing new or worse. Finding 2 is what a refusal says |
| The core, both interfaces & 52 packs | Read. Every pack has `$Gui2Text269` to `273` & says v4.5.1. German: 105 strings corrected in each, the stamp the 106th | As the CHANGELOG says |
| `config.php` | Diffed. Two defaults changed, `$RequireSandboxOnDocker` to TRUE & `$MaxExpectedRuntime` to 7200, & the comments of twelve settings | As the CHANGELOG says. `$ConfigVersion` stays v4.2.8, which is what it means by config.php's |
| Docker, `entrypoint.sh`, `.dockerignore`, the workflow | Read. A pull request runs the layer & container tests on both architectures, & `publish` needs them & never runs on a pull request | Finding 3 |
| Errors 507, 508, 4007, 28011, 34013 & 34014; 34012 & 37001 | Each raised where the final says, & not in v4.5.0. 34012 & 37001 are raised nowhere now | Finding 4 is a comment |
| Tried as an administrator, v4.5.0's release first, on the cell's own machines | A v4.5.0 server closed to visitors, a whole release unpacked over its hosted location, then `-fp` as root. v4.5.0's release: the defaults back, & a visitor let in to upload. The final's: *Settings Kept. 6 of them are not this release's default*, & a visitor asked to sign in, before `-fp` & after | R15 holds. NCR-0101 is seen on v4.5.0 & not on the final |
| Tried as a visitor over HTTP | ScanCore on a 7z whose names are encrypted: v4.5.0 *No infection detected*; the final *Incomplete ... convert it to a zip & scan the zip*. A txt to pdf, the session's folder listed every 50 ms: no name but the finished file | As the release page says |
| Tried with every process of a machine taken | A png to jpg, then the same with a cgroup of 60 processes full of zombies, then again once they were gone | Made, refused, made. Finding 2 |
| Tried where Bubblewrap cannot run | A txt to pdf, & `-v` | 2004, *refused because no sandbox could be built! Install or repair Bubblewrap, as README.md says*, the notice `no-sandbox` with its number, & `-v` naming the errors that refuse | As MN-0027 asks |
| The browser & HTML checks, on the upgraded server | T-HRCONVERT2-012 with accounts on & an account of mine: 54 of 54. T-HRCONVERT2-015, both interfaces: its own language 16 of 18, signed in 34 of 36, & German, French, Arabic, Chinese & Russian 80 of 90 | Each failure is 3.2's `width2` & `height2`, v4.5.0's finding 3, older |

## Calibrated: #179's twelve & nine
Each passed on the final, failed on a fault its team declared & on one of mine, said what failed, & passed again once the fault was taken out, but where the row says otherwise. Faults were planted by the final's `hrconvert2-plant-faults.py` in a copy: the checkers' on this computer, & each suite's in a cell machine of its own, one fault to a machine command, through `hrconvert2-run-suites.sh`. Town_Archive's private notes have every line it printed.

| Tool | Declared | Mine |
| :--- | :--- | :--- |
| 009 runner | F215, & every declared fault below, through it | Each of mine below, through it |
| 010 end to end | F11, 1.8 | A shape's icon given the name of a user's picture: 11.45. Part 11 alone, 124 of 124 once taken out, in 37 s under a reaper of mine, Finding 1 |
| 013 & 014 planter & faults | The declared below, each caught. F171 to F241 are new | One whose text is in no file: REFUSED, exit 1. One no tool can see, a comment: MISSED, exit 1 |
| 021 test_fallback | F196 | ModelBlender no longer kept from off to dxf: FAIL |
| 022 test_outputs | F55 | OCR's text written through whatever link is there: FAIL |
| 028 image suite | F231 & F232 | A checkout of the workflow that keeps its token: WRONG |
| 029 requests | F149, 6.1 | Original's words for the no-sandbox notice gone: 4.5 |
| 032 test_updater | F203 | The kept copy of a config.php put aside cut to its first 64 bytes: FAIL |
| 033 layers | F230, 1.2, in folder mode | `.dockerignore` no longer leaving `.github` out: 1.2. **Its image mode is not calibrated: Docker** |
| 034 languages | F239, 1.2 | A French string that names a variable: 1.2 |
| 035 refusals | F211 | The cost said without "& the network": 2.4 |
| 036 container | **Not calibrated: Docker.** Name it in the release's pull request | |
| 037 test_sweeps | F215 | A folder nested too deep for the sweep to name left in place: FAIL |
| 038 test_budgets | F222 | An operation that never asks the listener for more time, for it always thinks enough is left: FAIL |
| 039 test_scanners | F224 | ClamAV's encrypted verdict known for a zip alone: FAIL |
| 040 test_reinstall | F198 | A release given the installation's config.php whole, so nothing is merged or named: FAIL |
| 041 test_scans | F176 | A page not told that an operation passes its files on: FAIL |
| 042 test_tool_folders | F182 | A stream's held name given to another file: FAIL |
| 043 test_no_sandbox | F206 | A page told the container's fix where Bubblewrap's is meant: FAIL |
| 044 testtools | Through the five suites that load it, F215, F222, F224, F182 & F206 | Through the same five, mine above |

- **My first trees had `git archive`'s modes, 664 & 775,** & test_reinstall's 3.2 refused them as it should: root runs no installation another account could change. Its two faults were run again on the cell's modes. The other suites passed on both.
- **test_scans & test_budgets want a quiet machine,** & F222's run taken out was BUSY beside my others, exit 75. Both suites were run again, alone, & caught F176 & mine, then F222 & mine. The workspace restarted at about 5:49 PM, during my fault for test_scans, which was run again.

## What it says
- **The CHANGELOG.** No line says *Harden*. Every line for a fault says *Fix* & names its record, the five added at 3:48 PM among them, as the Builder's table has them: NCR-0094 & NCR-0097, WO-0026 twice, NCR-0100 & NCR-0104 in *Fix* words. The diff from v4.5.0 adds the entry & the header's stamp, & changes no released entry. The release page's changelog is the entry word for word.
- **The release page, line by line.** Each line is so where it can be seen here: an upgrade keeps FALSE & 900, tried; a release over a server keeps its settings, tried; a 7z is named Incomplete by ScanCore, tried; `Engine/config-<date & time>.php` is in the data location, by reading & test_reinstall; 7200 ships, & 900 is 15 minutes & a grace of 60 seconds, the 16 it says; the errors & the five strings; F171 to F241 are new, & F41 & F42 changed. *Still wrong in this version* is NCR-0097, NCR-0111, NCR-0112 & NCR-0092, each open, & NCR-0092 as run above. It leaves out NCR-0108, Finding 5. Its links to our records & README's anchor resolve. The one to v4.5.0's release page was not read: the fetch service's limit on GitHub refused it twice. Its first warning says what to do, & no more, as SOP-002 asks.
- **The advisory,** `ADVISORY_NCR-0098.md`: its *Fixed in v4.5.1* is so as far as it can be seen outside Docker. The rest of it rests on a container, below.
- **SOP-002.** The hand-off says what waits, & the Quality Manager has what I found of it, in Town_Archive's private notes. This record names none of it.

## What rests on what cannot be shown here
For the Owner's hand test, with the pull request's run before it:
- **A container,** R5, R14, R16 & R17: that one started without README's two options refuses, with the container's fix named; that a replaced one keeps its volume's settings, & a mounted `config.php` is used; that no layer holds `.git`, `.github`, the token or the install secret; & that its start writes no error that is none. test_container, test_reinstall, test_no_sandbox & T-033 in folder mode passed here, & none starts an image. **T-HRCONVERT2-033's image mode & 036 need Docker: name them in the release's pull request,** on both architectures.
- **A RAR by `rar`,** in no machine here: 11.32 SKIP. An e-book by Calibre & a model by trimesh did convert in the cell's Part 11, on the upgraded image, though a clean install here has neither.
- **The egress test,** pasta, & **an NFS data location.**
- **ClamAV with signatures.** Part 10's ClamAV runs passed on the Tester's computer alone.

## Trace
- **Stamps & pins** follow SOP-005: the 73 Engine files at canon's number with `ur` or no stamp, & the core, both interfaces, every pack, the contract's two & `config.php` v4.5.1. The manifest stays v4.5.0, as nothing in it changed. `approval_check.py` holds the records.
- **The 48 files no new line names** are the tests, faults & documents `STATUS.md` lists, each explained by a line that names what it holds.
- **The reconciliation file** names each of the 73, in its v4.5.1 section.

## Findings
| # | Finding | Severity | Which of the four, or *next version* |
| :---: | :--- | :--- | :--- |
| 1 | **The cell's machines have no init.** A machine's PID 1 is `timeout`, which waits on its own child alone. Each sandbox's first process outlives the bubblewrap that started it, so each stays a zombie, holding a process & a user & PID namespace of www-data's, until the machine's command ends: 5,061 by Part 11 of `use`, & 0 once it ended. **By every sign that is what stopped the Tester's:** run [9] ran eight faults' end to end runs in one machine command, was refused a sandbox, 8002, in its last two minutes, & each fault passed alone. A machine with no process left refuses at the version check instead, 8001, tried, so theirs ran short of namespaces first, or all but short of processes. It also keeps a stream's worker listed by `ps -p` once it has ended, so the Engine waits its 15 minutes on 11.5: `use` took 1232 s, the Tester's 1302, & Part 11 took 37 s under a reaper of mine | Minor | Next version: T-PURPLE-010. A PID 1 that reaps, as my `reaper.py` does, is one way |
| 2 | **A server out of processes is told the wrong cause.** With every process of a machine taken, a png to jpg failed at the version check, 8001, *The installed ImageMagick version is missing, unidentifiable, or too old!*, & a txt to pdf with 2001, LibreOffice's. By reading, one whose sandbox alone cannot start is told 8002's *Install or repair Bubblewrap*. So the refusal is right & its words are not. **A busy server does not pile up zombies:** its init, & the container's PID 1, Apache, reap each | Minor | Next version |
| 3 | **The Dockerfile's new comment** says an image with `--Require Sandbox On Docker--` FALSE has "a few tools" run without a sandbox. 13 of the 26 profiles leave it to that setting. `config.php`, where it is set, says it right. `STATUS.md` set it aside | Minor | Next version |
| 4 | **The Archiver's comments** say its errors end at 4006, where 4007 is new. `STATUS.md` set it aside | Observation | Next version |
| 5 | **The release page leaves NCR-0108 out of *Still wrong in this version*.** It is open in the final's ClamAV pipeline, blob `df77c08`, & where it happens the page's *A file no scanner read in full is named so*, & the lines of the CHANGELOG & four documents that say such a file is named NotScanned, are not so: the file is called infected. `STATUS.md` says so of the documents. It fails closed, & NCR-0108's containment, scan again, is what an administrator needs | Minor | The release page, before it is published |

## Seen, & not pursued
- A 7z named Incomplete is told to be converted to a zip & scanned, which one whose names are encrypted cannot be.
- The final places a converted file with mode 0700, as an upload has, where v4.5.0 gave 0644.
- test_updater's 6.1 found the kept copy 0600 with `keepSetAsideConfig()` planted to write it 0644, my first fault for 032. Something else sets it, or it reads another copy.
- Seven older faults, F76, F87, F100, F104, F112, F114 & F117, follow code that moved. The CHANGELOG names F41 & F42 alone of the faults it changed.
- T-HRCONVERT2-015 in every language, as `TESTS_c2.txt` [28] has it, was not run again here: five & the installation's own.

## Decision
**PASS.** Every step of WI-003 was done within the limit, & nothing v4.5.1 brings or makes worse holds it. The cell's one FAIL is Part 10's ClamAV runs in a cell that has no signatures, NCR-0107, which passed on the Tester's computer, & every other row is the Evidence's, count for count. What this version corrects was tried on v4.5.0 & then on the final wherever it can be tried here, a release over a closed server, a 7z ScanCore cannot read & a server whose Bubblewrap cannot run, & each was wrong before & right after. Nineteen of #179's twenty-one tools are calibrated, & 033 in folder mode. 033's image mode & 036 need Docker, & go to the release's pull request & the Owner's hand test, with the rest of what rests on a container. The lines it adds that are not so, Findings 3 to 5, are each named in its own notes & leave nobody less protected, so holding it would protect nobody; Finding 5 the release page can take before it is published. The Tester's outage was, by every sign, the cell's, Finding 1. A busy server would not meet it, though one out of processes is told the wrong cause, Finding 2.
