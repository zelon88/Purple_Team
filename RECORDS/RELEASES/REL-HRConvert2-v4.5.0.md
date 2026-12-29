# REL-HRConvert2-v4.5.0

**ID:** REL-HRConvert2-v4.5.0
**Product:** HRConvert2 v4.5.0: Town_Archive's `hrconvert2/v4.5.0-final`, commit `066f456e4bd30aa12dd0d2b92277a75508d7e4bf`, tree `8b64bbc193341463d2f736bbe6100d53f6fdb38d`
**Engine:** canon v5.2.1, & 21 files at canon's number with `ur`
**Result:** PASS
**Inspected:** 2026-12-26, 1:27 to 2:21 PM EST, 54 minutes. The workspace then stopped & restarted, & came back at 4:59 PM, past the 2-hour limit. The record was written after, from what was done before. *Decision* has the rest
**Inspector:** Claude Opus 5.5, maximum effort, as the Owner's hand-off states. The final was built on Opus 5.6, & [MN-0022](../../MEETINGS/MN-0022.md) has Opus 5.5 inspect what Opus 5.6 builds. Held back on 12/26 when the Quality Manager's correction said otherwise, & filed on 12/28 by MN-0022, as it was written
**Built by:** Claude Opus 5.6, maximum effort: the HRConvert2 chat, in one chat carried on by summaries. The notes give no number of sessions
**Against:** v4.4.9, tag commit `61c7304`, tree `f188aea`, the tree of Town_Archive's `hrconvert2/v4.4.9-final`
**Linked:** [HOLD-0013](../HOLDS/HOLD-0013.md), [MN-0021](../../MEETINGS/MN-0021.md), [MN-0022](../../MEETINGS/MN-0022.md), [NCR-0093](../NCR/NCR-0093.md), [NCR-0086](../NCR/NCR-0086.md), [NCR-0090](../NCR/NCR-0090.md), [NCR-0091](../NCR/NCR-0091.md), [NCR-0092](../NCR/NCR-0092.md), [AUD-0004](../AUDITS/AUD-0004_HRCONVERT2_CORE_BY_HAND.md), the register in #150

## Received
All of it. The hand-off is `INSPECTION_PROMPT.md` word for word, & commit, trees & tag are as it says. `inspection_scope.py` reads 328 files: 85 words, 31 an approval, 60 a tool, 10 set up, 65 a page & 77 code. #150 is merged.
- **962 files. 330 are canon v5.2.1's, blob for blob,** against the public tag `896f239` with `Example/HRConvert2` laid over the kit as `assemble-example.sh` lays it. Three differ in mode alone, as `STATUS.md` says. 202 of the 328 changed files are among the 330, & were read no further.
- **47 share a name with canon's & differ:** the 21 `STATUS.md` lists, & the 26 it calls HRConvert2's own. 585 have no namesake.

## The cell's part
`inspect.py HRConvert2 ../HRConvert2 v4.4.9 066f456 --in=Town_Archive --keep=try-it`, T-PURPLE-010 at Purple_Team `809e304`, 1:40 to 2:13 PM, Ubuntu 24.04, PHP 8.3.6, bubblewrap 0.9.0. **One FAIL, the update.** Install & upgrade first:

| Step | Verdict | What it said |
| :--- | :--- | :--- |
| install, a clean machine | PASS, 981 s | The installer exits 0, `-v` exits 0, the page answers 200. Not there: FFMPEG, FFprobe, trimesh with Python 3.14, Calibre & Rar, whose hosts this workspace refuses, & 3D models for want of trimesh |
| upgrade, v4.4.9 to v4.5.0 by hand | PASS, 9 s | 0 settings lost or changed, 0 new. Accounts 1 & 1. `-v` complains of nothing new |
| update, by `-u` | **FAIL**, 10 s | 4 settings changed: `$MaximumPerConversionResources` & the three model lists go back to v4.5.0's, & the update names each, as README.md now says. The 4 an administrator changed are kept. Finding 1 |
| use, end to end | PASS, 457 s | 144 of 144, the Evidence's count |
| tree | PASS | `8b64bbc`, 962 files, no link, none anybody may write |
| gates, 5 | PASS | `engine-check.py` & `.sh`, doccheck, messages, approvals: 55 UNAUDITED, known |
| register | PASS | `approval_check.py`: 31 records, 88 OK, 0 BEHIND, 55 OPEN, 0 FAIL. `drift_check.py`: 10 OK against `896f239` |
| suites, 43 rows | PASS | 43 of 43 the first time. Every count is the Evidence's but test_folders, 77 here & 69 there: v4.4.9's notes say 77 is where Ubuntu's Apache is installed, & it is here |

- **NCR-0091.** No row is SKIP. Two suites of the tree have no row: test_quarantine & test_starter. By hand each stops with 4 by its own rule, no Quarantine pipeline & no assembled Starter, & prints no FAIL line.
- **One suite outside the cell:** test_checkers, by hand on this computer as root, 14 of 14, its row's count.
- **NCR-0092:** test_checkers again with `SUDO_UID` & `SUDO_GID` 1000: 11 of 14. 1.3, 1.4 & 1.7 fail, naming user 1000, & nothing else does, as the release page says.

**The cell's second trial, MN-0021.**
- **v4.4.9 against v4.4.8,** as its README did on 12/23: the tree, 5 gates, 26 of 26 suites, the upgrade, the update & 100 of 100 end to end PASS. **The register's two rows FAIL:** `approval_check.py` 52 OK, 30 BEHIND & 6 FAIL, & `drift_check.py` 2 OK & 8 FAIL, because the step holds an old release to today's register & today's canon. Finding 2. Its install was cut off by the restart.
- **F153 planted** by `hrconvert2-plant-faults.py` in a copy of the final, committed locally as `d12d221` & never pushed, & the cell run on it with `--only=tree,suites`. test_fallback's log reads `FAIL 8.3 ... Model obj>dae: ModelBlender is asked before Model`, 63 of 64. The restart came before the cell wrote that step's rows.
- So in this inspection the cell did what its page says, but for the register step on an old release. Its rows are taken here beside my own runs, & never alone.

## Read, & tried
| What this version changes | What was read or tried | Found |
| :--- | :--- | :--- |
| `convertCore.php`, 962 lines | All of its diff, against the conventions & its purpose. The twelve functions it gave up are each defined in the Engine or the library, & no global it dropped is read anywhere | Nothing wrong |
| The 21 ahead of canon | Each diffed with canon v5.2.1's copy | Only the lines `STATUS.md` names, & `ur` in every header but the README's |
| Contract, manifest & `config.php` | Read. Lists & ceilings held to v4.4.9's | As INSTALLATION_INSTRUCTIONS says: x3d, wrl & dxf read & dae not; blend written & ctm & wrl not; five ceilings gone. PHP Zlib is the Engine's manifest's |
| Both interfaces, their scripts & 52 packs | Read. Each pack has 264 to 268 & says v4.5.0 | Text is put in a page as text. Finding 3 is older |
| Docker, `entrypoint.sh`, the workflow, `ffmpeg-build2.sh` | Read. Every `docker run` in the documents gives the two options, & none tells a reader to use `SYS_ADMIN` | Not shown here, below |
| Tried as a visitor over HTTP, v4.4.9 first, on the cell's own machines | A name sent twice: written over, then `same_1.txt`. Two files at once: each answered. A download: nothing, then each address, which fetches. A file gone: 14002 ends the request, then a `left-out` line. Tokens that do not verify: kept where nobody reaches, then 38 & nothing kept. A fetch, off: a 562-line page, then 39 in 3 lines. A language sent as a list: 500, then the page. 30 Japanese characters as a pattern: error 6, then renamed. The logo: a link, then a form, & no address holds a token. ScanCore on a gone file: *No infection detected*, then *not scanned*. Archive & OCR taken out: OCR made a file, then both refused & logged. Every visitor to sign in: answered with nothing, then 40. A clear png to ppm & pcx: black, then white. A gif of 70: *could not read*, then *64, a minimum*. `--status --watch` draws | Each as claimed |
| Not tried by me | A scan asked for when it is off, & an infected file found as it is converted: e2e's 7.8 & 7.11 SKIP at the shipped settings, & the Evidence's 23 of 23 & 24 of 24 with them changed are 010's, calibrated here. An OpenEXR & a Radiance HDR, a picture too large, a session past midnight & the 128 time zones, `--config`'s reading & `--pipeline --check-depends` | test_outputs, test_sessions & test_config passed. The limit came first |
| One conversion with each pipeline that can run here | Document, LaTeX, Scad, SVG, Data, Image, Identify, Archive, Scan & ScanCore made what they should | Model's obj to stl fails on both versions, for want of trimesh. Audio, Video, Subtitle, Stream & Ebook cannot be tried here |
| The browser & HTML checks | T-HRCONVERT2-012, 54 of 54. T-HRCONVERT2-015 in the installation's own language, both interfaces, 34 of 36 | Finding 3 |

## Calibrated: #150's sixteen
Each passed on the final, failed on a fault its team declared & on one of mine, & said what failed, but where the row says otherwise. Faults were planted with `hrconvert2-plant-faults.py`, & canon's with `engine-plant-faults.py`, each in a copy.

| Tool | Declared | Mine |
| :--- | :--- | :--- |
| 002 cliargs | F02 | Second target no longer lowercased: 2 WRONG |
| 006 smoke test | Not calibrated: GitHub's runners & Docker Hub. Finding 6 | |
| 009 runner | F153 & F154 | Mine below, each through it |
| 010 end to end | F158, 7.1 | A language not refused: 7.17 |
| 012 sign in | F169, 8.1 | No hold on leaving: 8.1 & 8.2 |
| 013 & 014 planter & faults | One whose text is in no file: REFUSED, exit 1 | One no tool can see: MISSED, exit 1 |
| 021 test_fallback | F153 | stl to dae no longer kept from Blender: FAIL. **Not** off to blend: Finding 4 |
| 022 test_outputs | F154 | An OpenEXR not read as light |
| 026 image check | On `-v` of this server, its lacks named: passes. The workflow's list: 10 WRONG | Another version's report: WRONG |
| 027 config | F150, 1.2 | A value, not a comment: 1.2 |
| 028 image suite | F151 & F152 | FFMPEG on the amd64 image's list |
| 029 requests | F141, 1.3 | Preview run with Model off: 3.1 |
| 030 test_pdf_pages | None declared. Finding 5 | An upload answered with the name sent: FAIL |
| 031 test_sessions | E155, canon's | A sent pair never taken to name its session: FAIL |
| 032 test_updater | E7, canon's | The arrays put back not named: FAIL |

**Canon's,** whose own fault waits: one planted in T-HRPROPRIETARY-001, `shell_exec()` outside `sandboxCommand()`, & one in 004, an error number the catalogue lacks. Each was caught & passed again. The other 35 still wait, & Town_Archive's note names them.

## What it says
- **The CHANGELOG.** No line says *Harden*. The three *Fix* lines are the Quality Manager's, each naming its NCR, & every other line for a fault names its record but one, Finding 7. The release page's changelog is the entry word for word.
- **The release page, line by line.** Each line is so where it can be seen here: the four answers of the API, the upgrade by hand, the update's put-back lists, NCR-0092 as run above, & NCR-0090's settings as `config.php` ships them, `--User Virus Scanning--` TRUE & the other two FALSE, & LaTeX allowed. It tells NCR-0090, NCR-0092 & NCR-0086, & a `/proc` shared outside a container. Its links to our records & documents resolve. The two release pages on GitHub it links were not read: the fetch was limited, & then the workspace stopped.
- **ScanCore's folder, NCR-0090.** By reading, as `STATUS.md` says: the contract's line 363 hands ScanCore `ConvertTempDir`, & the eight make their folders there. No further.
- **CLR-0002 holds:** neither page sets a cookie, no script reads one or keeps storage, & no outside resource is loaded.
- **SOP-002:** the hand-off says nothing waits, & nothing I found does.

## What rests on what cannot be shown here
For the Owner's hand test:
- **Docker,** NCR-0086 & NCR-0018: a container started with the two options builds its sandbox, an Ubuntu host needs the profile, `-v` says OK & SHARED, & the page's warning. NCR-0071: the smoke test refuses an image that lacks a converter, T-HRCONVERT2-006, whose first run is GitHub's. test_container & 028 passed here, & neither starts an image.
- **A `/proc` shared outside a container.** The cell's machines give a sandbox one of its own, so the shared path did not run.
- **The egress test,** T-HRCONVERT2-005 & F06, & **arm64**, T-HRCONVERT2-008.
- **An e-book & a stream,** & Audio, Video & Subtitle, which need FFMPEG, & libtool from `ftp.gnu.org`, which only FFMPEG's build fetches. trimesh's routes of Model.

## Trace
- **Stamps & pins** follow SOP-005 as `STATUS.md`'s table gives them. The core pins the kernel, the Engine & each core at canon's number, the contract its 30 pipelines, 6 modules & 7 gates, & `approval_check.py` holds the records. `ffmpeg-build2.sh` keeping v4.3.1 is the Owner's exception, note 4.
- **The 31 files no new line names:** 27 are explained by a line that names what they hold, the Docker, the six old names, canon's v5.2.1 & the contract's. Two are not: Finding 7.
- **The reconciliation file** names the 21 & the core's NCR-0079 lines.

## Findings
| # | Finding | Severity | Which of the four, or *next version* |
| :---: | :--- | :--- | :--- |
| 1 | **The update by `-u` puts four lists back to v4.5.0's,** the cell's one FAIL. The update names each, & README.md, changed by this version, says a list goes back & is named, so it is so. For later: the cell writes FAIL for a documented put-back, & a list an administrator narrowed is put back too, which the release page tells only as *compare `config.php` with your copy* | Minor | Next version: T-PURPLE-010, & canon's update |
| 2 | **The cell's register step holds an old release to today's register & canon,** so the trial on v4.4.9 reads two FAIL where its README says none | Minor | Next version: T-PURPLE-010 |
| 3 | **The HTML check fails 3.2 on a PDF's row in both interfaces:** the ids `width2` & `height2` twice, the size boxes of its SVG & Image panels. v4.4.9 fails the same two. `STATUS.md` has 936 of 936 for T-HRCONVERT2-015 | Minor | Older, so next version |
| 4 | **test_fallback's 8.3 sees only pairs some pipeline declares both ends of.** With `off>blend` taken out of ModelBlender's exclusions it passed 64 of 64, & Blender is then asked for an off. Its *Limits* should say so | Minor | Next version: T-HRCONVERT2-021 |
| 5 | **T-HRCONVERT2-030 has no declared fault,** as the register says. It is calibrated here on mine alone | Minor | Next version: declare one |
| 6 | **T-HRCONVERT2-006 is not calibrated,** so nothing it shows counts yet. Its first run is GitHub's | Observation | Next version, & the Owner's hand test |
| 7 | **The CHANGELOG names neither of two changed tools:** `hrconvert2-test-cliargs-cli.php`, which now refuses a web request, & `hrconvert2-run-suites.sh`, which runs each suite by its header & calls 75 BUSY. Its line for the download's answer names no record. CODING_CONVENTIONS rule 11 | Minor | Next version |

## Seen, & not pursued
- The Image pipeline tells a user two limits for one policy: 128 for a PDF to webp, & 127 where ImageMagick says the list is too long. Not tried.
- By reading, a Model menu is the union of its family's pipelines' lists, so where trimesh & Blender are both offered a file's menu may name a format no one pipeline makes of it. Not tried, for want of trimesh.
- The interfaces' own header stamps did not move, as in v4.4.9.
- The manifest still names 32-bit ARM builds of dasel & yq.

## Decision
**PASS.** Every step of WI-003 was done before the limit, but the tries *Read, & tried* says were not, & nothing this version brings or makes worse holds it. The cell's one FAIL is the update doing what README.md now says, the HTML fault is v4.4.9's too, & the rest are findings about tools & words. Each correction tried was seen wrong on v4.4.9 & right on v4.5.0. Fourteen of the sixteen tools are calibrated, 030 on mine alone, for none is declared, & 006 not. What rests on Docker, the egress test, arm64, an e-book, a stream & FFMPEG is named above for the Owner's hand test.

**The limit.** My work ran from 1:27 to 2:21 PM. The workspace then stopped, restarted, & came back at 4:59 PM, so the limit passed with nothing running. Not done for it: the trial's install row, the planted run's rows, the two GitHub release pages, & 35 canon tools' own faults. Whether any of it is done again is the Quality Manager's. This inspection is HOLD-0013's other ground.
