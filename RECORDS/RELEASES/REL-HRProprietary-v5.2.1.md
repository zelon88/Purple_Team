# REL-HRProprietary-v5.2.1

**ID:** REL-HRProprietary-v5.2.1
**Product:** HRProprietary v5.2.1: Town_Archive's `canon/v5.2.1-final`, commit `25edbc27e79a33e19fd55433d7b672021a80739a`, tree `db368e9ad3c882d133182d77370a8db809571bf3`
**Engine:** canon, v5.2.1
**Result:** PASS
**Inspected:** 2026-12-25, 4:13 to 5:30 PM EST, 1 hour 17 minutes
**Inspector:** Claude Opus 5.5, maximum effort, as the Owner's hand-off states
**Built by:** Claude Opus 5.6, maximum effort: the Canon chat, v5.1.8, v5.1.9 & `25edbc2`, HRDyno's chat its part 1, & the former Quality Manager `93ec4c4`. The notes give no number of sessions
**Against:** v5.1.7, tag commit `457427e`, tree `2b193d7`, the tree of Town_Archive's `canon/v5.1.7-final`
**Linked:** [HOLD-0012](../HOLDS/HOLD-0012.md), [MN-0019](../../MEETINGS/MN-0019.md), MN-0021 & NCR-0090 in #144, [NCR-0081](../NCR/NCR-0081.md), [NCR-0086](../NCR/NCR-0086.md), the register in #146

## Received
All of it. The hand-off is `INSPECTION_PROMPT.md` word for word, & commit, tree & tag are as it says. `inspection_scope.py` reads its scope: 205 files, 58 words, 32 an approval, 48 a tool, 8 set up, 1 a page, 58 code. Since `93ec4c4`, HOLD-0012's final, only the 29 approval files changed, & `approval_check.py` gives 0 BEHIND: ground 2's correction is in it.
- **MN-0021, which the hand-off cites, & NCR-0090, which the release page links,** are in #144, open, & not on `main`. Finding 1.
- **`STATUS.md` says the Owner let ScanCore's folder be told,** at 3:39 PM, & NCR-0090 says so too. So nothing of it waits, & `INSPECTION_PRIVATE.md` holds logs alone.

## The cell's part
`inspect.py HRProprietary ../HRProprietary v5.1.7 25edbc2 --in=Town_Archive`, T-PURPLE-010 at `4681f31`, 4:27 to 5:03 PM, Ubuntu 24.04, PHP 8.3.6, bubblewrap 0.9.0. **No FAIL.** The install & upgrade lines first:

| Step | Verdict | What it said |
| :--- | :--- | :--- |
| install, a clean machine | PASS, 933 s | The installer exits 0, `-v` exits 0, the page answers 200. Not there: FFMPEG, FFprobe, trimesh & Calibre, whose hosts this workspace refuses, Rar, never installed by itself, 3D models for want of trimesh, & the themes Default & Original, as in v5.1.7 |
| upgrade, v5.1.7 to v5.2.1 by hand | PASS, 8 s | 0 settings lost or changed, 1 new. Accounts 1 & 1. The page answers 200. `-v` complains of nothing new |
| update, by `-u` | SKIP | NCR-0016 item 7 |
| use, end to end | SKIP | Canon has no such test |
| tree | PASS | `db368e9`, 407 files, no link by `git ls-tree`, none anybody may write |
| gates, 13 | 13 PASS | `engine-check.py` & `.sh`, messages & approvals on three examples, doccheck on the Example. Approvals: 55, 55 & 31 UNAUDITED, known |
| register | PASS & SKIP | `approval_check.py`: 32 records, 88 OK, 0 BEHIND, 55 OPEN, 0 FAIL. `drift_check.py` SKIP, canon |
| suites, 114 rows | SEE | 111 of 112 passed the first time, & 2 SKIP: `test_session_files` on HRDyno & the Starter, which hold no `convertCore.php` |
| `test_looking_glass` HRConvert2 | FLAKY | 1 of 3 failed: STOPPED, exit 75, *this machine is busy*. **The load was mine,** the planter beside it. Alone it passed, & its fault E121 was caught |

**The cell is on trial, by MN-0021, & its rows are evidence here, & never the verdict alone.** What it was seen to do:
- **On v5.1.7 against v5.1.6,** as its page has it of 12/23: no `FAIL`, & 58 of 58 suites passed the first time on two examples, with one SKIP. Gates PASS, the register PASS, the upgrade SEE, for what v5.1.7 added & v5.1.6 never installed: Assimp, Blender, GXPS Utils & trimesh. I stopped its clean install for time. v5.1.7's documented install is what `prepare` did at 4:17 PM: `-v` exits 0 & the page answers 200.
- **A fault planted in a copy of the final,** E155, `engine-faults.txt`'s Find & Replace committed as `303d105`, tree `7a10219`: the cell wrote *A FAIL* & named `test_sessions` on HRDyno & the Starter, 2 of 30 failed each. **On the HRConvert2 tree it wrote SKIP:** the suite printed FAIL 1.1 & 1.2, then STOPPED with status 4, saying the machine had no converter, which it had. The cell reads 4 as *not there*, & v5.1.7 has no `test_sessions`, so the failure went into the count of what the tree does not hold. Finding 10. On the final, no log under a PASS or SKIP row holds a FAIL line, so nothing was hidden here.
- **One suite outside it:** `test_kernel`, on this workspace, from the final's Example: 203 checks, 203 passed. Its row in `suites.txt`: 203, 203.
- **Every suite in the tree has a row,** 40 by name, 114 in all, but `test_starter` on the HRConvert2 & HRDyno trees, which it leaves out with no row. Finding 5.
- Each row that is not PASS is finding 4. **It did what its page says, but for findings 4, 5 & 10.**

Every count in `suites.txt` is in the logs, Town_Archive's `NOTES/HRProprietary/v5.2.1/INSPECTION_PRIVATE.md`. No earlier count was used.

**The tools, each of the 42 PENDING in #146, calibrated by SOP-007.** Each blob #146 names is the final's, & the 13 entries it does not mark are their calibrated copies, byte for byte. Each of the 42 passed on the final, above or by hand, & was seen to fail & to say what failed. Faults planted by `engine-plant-faults.py` in cell machines of the v5.1.7 image, each in a copy of its own, each taken out & every suite run again & passed:

| Tools | Fault | Seen |
| :--- | :--- | :--- |
| `engine-check.py`, `engine-check.sh`, `engine-doccheck.py`, `engine-messages-cli.php` | E90, E91, E92, E93 | CAUGHT |
| `engine-approvals.py` & `test_approvals`; `testlib-cli.php` & `test_headers`; `engine-changelog.py` & `test_checkers` | E21; E149; E151 & E94 | CAUGHT |
| `test_events`, `_kernel`, `_starter`, `_depends`, `_gate`, `_pages`, `_storage`, `_encryption`, `_userkeys`, `_limits`, `_sandbox_root`, `_administration`, `_apps`, `_outputs`, `_session_files`, `_dyno`, `_config`, `_fallback`, `_updater`, `_sessions`, `_container` | E74, E77, E10, E26, E39, E73, E50, E70, E53, E11, E81, E71, E55, E30, E35, E100, E1, E42, E6, E155, E178 | CAUGHT |
| `test_listener`, `test_looking_glass` | E80, E121 | CAUGHT, alone. E121 was MISSED first, beside the cell's run, *this machine is busy* |
| `test_folders`, `test_dyno_engine`, `test_pdf_pages`, which have none declared | Mine: a served folder's rules that leave `FollowSymLinks` on; Image writing under another name; a PDF's last page lost | CAUGHT |
| `hrdyno-page-cli.php`, none declared | Mine: its Host check taken out. `test_dyno` failed it | CAUGHT |
| `hrdyno-start.sh` & `hrdyno-tests.sh` | `--test=test_dyno` on a copy with E100: *FAILED, 1 of 231*, the check named, exit 1. On the final, `--test=test_dyno_engine` 33 checks, exit 0 | Fails |
| `engine-plant-faults.py` | Mine: a comment reworded, which nothing can catch. It said MISSED, with the suite's own count, & exit 1. So it did of E121 when busy, & why | Fails |
| `assemble-example.sh`, `contained-install.sh` | Refusals: a folder that exists 73, an unknown example, a relative folder & a run outside the kit 64 each, & nothing made. No `/DATA` 66, not root 64, no command 64 | Fails |

37 faults in all, 35 caught, & two MISSED as above. **WI-003's own fault was planted for the five tools with none declared, & not for the 37 others,** for the time. Calibration is the Quality Manager's to write into the register.

## Read, & tried
I read the code diff by function, `engine.php`, the kernel, the Setup, Storage, Pipeline, Environment & App Cores, the managers, the looking glass, the Example's core & the four pipelines whose change is more than a `global` line, against the conventions & what each says it does. Not every line of 5,197: the Storage Core's new locking & HRDyno's core were read by their entry points.

| What this version changes | What was read or tried | Found |
| :--- | :--- | :--- |
| The new setting, `--config --repair` | By hand, on a v5.1.7 installation of the cell, the final's Example unpacked over it, `config.php` kept. `-v`, `-fp` & a page each stop with 28000 naming `MaximumFallbackRuntime`. The repair lists it alone, & writes it & the stamp, & `diff` shows nothing else. `-fp` runs, & `-v` exits 0 | As the page says |
| A session's day, NCR-0076: the kernel's `verifyTime()`, `signSessionToken()`, `verifyTokens()` & `verifySesHash()` | Read: the day signed with the first token, compared in constant time, & the folder named for it. Under America/Sao_Paulo v5.1.7's `-v` ends with error 4. v5.2.1's exits 0, & under Asia/Dubai & US/Eastern | Corrected |
| A sandbox that shares `/proc`, NCR-0018 & NCR-0086 | Read `verifySandboxLauncher()`, `sandboxScratchFlags()` & Scad: its own `/proc` is asked for first, a shared one, read only, only where each bubblewrap is refused, & `--unshare-user` alone there. `-v` names it. The cell is no container: `test_container` holds it | As written, & as approvals 5 & 6 cover |
| The twelve functions, WO-0021 | Read `verifyFile()`, `placeSessionFile()`, `findFreeOutputName()`, `getFiles()` & the notice lines: names sanitized, dangerous ones refused, a link or a taken name passed over, nothing written over, a name escaped | Nothing new |
| A fetched file, NCR-0073; ScanCore's log, NCR-0082 | Read `fetchUserSuppliedURL()`, Stream & ScanCore's pipeline: a fetched file placed by `placeSessionFile()`, the log read without following & no longer than ScanCore writes. `test_session_files` holds both, with a stand-in | Nothing new |
| The fallback window, WO-0015 & WO-0016 | Read `runConversion()`: each candidate is judged at its gate, & a refusal ends the conversion | Nothing new |
| The Storage Core on a share, NCR-0041, 0064 & 0065 | Read `writeStorageFileOver()`, `storageHandleIsNamed()` & `writeStorageRecord()` | Nothing new |
| The looking glass, WO-0017; `runAsAccount()` | Read: what is handed over is JSON of depth 8 & 128 KiB at most, & each value is a number in bounds or a listed word. The account is taken for good & checked. Tried `--status --watch` to no terminal: one frame of dashes, exit 0 | As claimed |
| HRDyno, WO-0014 | Read its page: 127.0.0.1 alone, the Host checked, the key compared in constant time. Ran it, above | Nothing new |
| The page, HRDyno's `Resources/Contract/index.html` | Byte for byte the protection page v5.1.7 ships 53 times. Canon registers no browser or HTML tool | Finding 7 |
| Thirteen pipelines, each converted with once | Document, Drawing, Image, SVG & Scad in the cell, by `test_dyno_engine`, & Archive by `hrdyno-start.sh`, which lends 7-Zip. Not Audio, Subtitle, Video, Stream, Ebook, Model, ScanCore | Finding 6 |

## What it says
- **The release page, `RELEASE_NOTES.md`, every line.** It tells `--config --repair` & 28000 first, then NCR-0081, NCR-0090 & NCR-0086. The three the hand-off names are in its order, & NCR-0090 stands between, by `FIXES.md` item 5 & the Owner's word of 3:39 PM. Each step of *Do this first* was tried, above. `Sandbox, Docker` & `Sandbox /proc` are lines `-v` prints, & `--Require Sandbox On Docker--` ships `FALSE`, by reading. That HRProtect v1.0.1's Quarantine `pipeline.php` runs here with no pin changed rests on `STATUS.md`'s trial, & on canon's `pipelineConfig.php` holding the pin, v4.3.1. Nothing on it waits under SOP-002, & it holds no exploit. **Its links to NCR-0090 & to this record lead nowhere** until #144 & this pull request are merged. Finding 1.
- **The two *Harden* lines,** `ENGINE_CHANGELOG.txt` 118 & 119, & `README.txt` 501 the same, say nothing of what was wrong, as SOP-002 step 4 has asked since 12/25. **The page is enough for this release:** it says what each means & names NCR-0073 & NCR-0082, which are public & whole. Finding 2.
- **`README.txt` 766 to 768,** new, have an application on v5.1.7 raise its pins of the kernel & the Engine to v5.1.8, & say the Workflow Core did not move. Each is v5.2.1, & Scad. `STATUS.md` lists it as left by the Owner's word, & the page gives the four. Finding 3.
- **The documents' other new lines** I read for the install & upgrade, the container & `/proc`, & what each correction claims: `ABOUT_NETWORK_ISOLATION.txt`, the Engine's `config-template.php`, `README.txt` & `ENGINE_CHANGELOG.txt`. Each line I held to the code or a trial is so.
- **CLR-0004,** the Engine contacts nobody unless asked, still holds: the new code opens no connection but HRDyno's page, on 127.0.0.1. No other clearance's subject changed.
- **ScanCore's folder:** v5.2.1 still maps `ScannerScratchFolder` to `ConvertTempDir`, the Example's contract line 363 & HRDyno's 192, as v5.1.7 does, line 359. Read, & no further.

## Trace
- **Stamps & pins** are those `STATUS.md` names by SOP-005's rule. Every core, kernel & Engine pin in the three examples names what its file declares. The Starter's `app.php` moved only pins & keeps v4.3.2, by rule 2. Suites & documents keep theirs, as v5.1.8's notes say.
- **The CHANGELOG:** each of the 29 files the scope finds no name for is under an entry by its subject: the stamps, the approvals written again, the headers, the looking glass, the twelve functions, approvals by UTC, `--subsystem`, the served role & the tests.
- **The reconciliation record,** `DEVELOPMENT_NOTES.txt`, has v5.1.8's & v5.2.1's sections, & `STATUS.md` the rest.

## Findings
| # | Finding | Severity | Which of the four, or *next version* |
| :---: | :--- | :--- | :--- |
| 1 | MN-0021, which the hand-off cites, & NCR-0090, which the release page links, are in #144, open. The page's links to NCR-0090 & to this record lead nowhere until both are merged | Minor | Next version. Merge both before the page is published |
| 2 | v5.1.8's two *Harden* lines, `ENGINE_CHANGELOG.txt` 118 & 119, & `README.txt` 501, do not say what was wrong, as SOP-002 step 4 asks since 12/25. The page says it, & is enough | Minor | Next version: a line of its entry names NCR-0073 & NCR-0082 |
| 3 | `README.txt` 766 to 768, new, give v5.1.8 for the pins of the kernel & the Engine, & say the Workflow Core did not move. All three are v5.2.1, & Scad. An application that follows it is refused at start by the pin, & the page gives the four, so a hold protects nobody | Minor | Not so, & not held, by WI-003's test. Next version |
| 4 | The cell's rows that are not PASS, on the final: `drift_check.py` SKIP, canon's; update SKIP, NCR-0016 item 7; use SKIP, no such test; suites SEE, with `test_session_files` SKIP on HRDyno & the Starter; `test_looking_glass` FLAKY, under my load | Minor | Next version. The FLAKY is mine |
| 5 | The cell gives `test_starter` no row on the HRConvert2 & HRDyno trees, where MN-0021 has a suite it does not mean SKIPped. A suite's own status 75, *this machine is busy*, is written FAIL & then FLAKY, where SOP-007 has it neither a pass nor a failure | Minor | Next version: T-PURPLE-010 |
| 6 | Of the 13 pipelines whose code changed, Audio, Subtitle, Video, Stream, Ebook & Model were not converted with here: FFMPEG, Calibre & trimesh come from hosts this workspace refuses. Each but Stream changed one `global` line. ScanCore was not scanned by hand | Minor | Next version: an image from Town_Archive, as the cell's page says |
| 7 | A page changed, & canon registers no browser or HTML tool, TR-HRProprietary line 40. The page is byte for byte the protection page v5.1.7 ships 53 times | Minor | Next version, ASP-0009 |
| 8 | The notes give each part's model & effort, & not the number of sessions WI-002 asks the Evidence for | Minor | Next version |
| 9 | **A shared `/proc` is not a container's alone.** Where the kernel refuses a sandbox its own, on a host that is no container too, v5.2.1 shares the one it stands in, where v5.1.7 built none, & so refused those conversions by default. There a file whose tool opens a path it names may read another conversion's command line, & so that visitor's session folder. Approvals 5 & 6 cover it in their words, but give a container's reason. `STATUS.md` item 5 says the Owner was told on 12/23, & it stays. `-v` says SHARED. The release page speaks of a container alone | Minor | Next version: the Owner's, as the notes say. Not held: it is his decision, approved, & a hold keeps containers unsandboxed |
| 10 | **The cell can write a failing suite SKIP.** A suite that prints FAIL lines & ends with status 4, where the release has no copy of it, is counted as a part of the Engine the tree does not hold, & the table says SEE. `test_sessions` does so where the application answers an error: it stops with 4 & blames missing converters. Seen with E155 planted, above | Major | Not this release's. T-PURPLE-010 & T-HRPROPRIETARY-054. Until it is corrected, an Inspector greps each SKIP's log for FAIL |

## Seen, & not pursued
- Before the repair, a page answers 200 with error 28000's text, the config's versions & the setting's name in it.
- `ABOUT_NETWORK_ISOLATION.txt` 147 & 155 & the Quarantine pipeline's line 59, which `STATUS.md` lists as not so, are v5.1.7's lines.
- `-v` here says `Default` & `Original` FAILED, no folder, & 3D models NOT READY, as v5.1.7's does.

## Decision
**PASS.** v5.2.1 is fit to replace v5.1.7. Every gate & every suite passed once on the final, 111 of 112 the first time & the last alone, the upgrade from v5.1.7 by hand lost nothing, & the clean install ended well. Each correction tried was so, & each step the release page asks of an administrator works as it says. No fault this version brings or worsens was found in what was read or tried, but finding 9, which the Owner decided & approved. The 42 PENDING tools each failed on a planted fault & said what failed, so their evidence counts. For HOLD-0012, ground 2's approvals are in the final, 0 BEHIND, & this is ground 1's inspection; closing it is the Quality Manager's. Before the page is published, #144 & this record are merged, finding 1. Finding 9 is the Owner's decision, which he has made. The rest are for the next version, & finding 10 for the cell's.
