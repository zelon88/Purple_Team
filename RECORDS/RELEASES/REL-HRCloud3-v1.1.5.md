# REL-HRCloud3-v1.1.5

**ID:** REL-HRCloud3-v1.1.5
**Product:** HRCloud3 v1.1.5: the sync to canon v5.1.5, with its hardened limit on attempts, a trade asked again with its number & a pass for each upload; a pass that keeps the keys its sign in keeps, so a long upload at the user level is sealed with its user's key; the page's trade number & pass; NCR-0023's two checks; REL-HRCloud3-v1.1.4 finding 5's warning; & tool 019
**Engine:** canon v5.1.5, `5775f81`, with HRCloud3's kits, stamped v5.1.5ur. Seven files of `Resources/Engine` differ from canon's, & the reconciliation record declares each. The kernel & the pipelines are canon's byte for byte.
**Result:** PASS
**Inspected:** 2026-12-18
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
**Built by:** Claude Opus 5.5 at maximum effort, in one session of the HRCloud3 chat, compacted at least once during testing, its workspace restarted once during the final pass's planter runs, as the status notes say.
**Scope:** Major, by WI-003's table. v1.1.5 changes security controls: canon v5.1.5's Authentication Core, a pass that keeps a user's keys, & the page's trade number & pass. So every step was done & every suite was re-run, but step 8, which the Owner skipped because no tag is planned.
**Linked:** [NCR-0023](../NCR/NCR-0023.md), [NCR-0031](../NCR/NCR-0031.md), [NCR-0014](../NCR/NCR-0014.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0019](../NCR/NCR-0019.md), [NCR-0021](../NCR/NCR-0021.md), [NCR-0026](../NCR/NCR-0026.md), [NCR-0027](../NCR/NCR-0027.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [REL-HRCloud3-v1.1.4](REL-HRCloud3-v1.1.4.md), [REL-HRProprietary-v5.1.5](REL-HRProprietary-v5.1.5.md), [TR-HRCloud3](../../REGISTERS/TOOLS/TR-HRCloud3.md), [Purple_Team #72](https://github.com/zelon88/Purple_Team/pull/72)

## Received

- `HRCloud3-v1.1.5-delivery.tar`, SHA-256 `bfe91378b0ea73a1311d3a87c1dc832b2072dd2d2de9ef6012f7d3249e06aab3`, 16,629,760 bytes, the SHA-256 the hand-off gives it. It holds four files, each with the SHA-256 the hand-off gives it, & the notes give the two archives' the same. REL-HRCloud3-v1.1.4 finding 1 is answered.
  - `HRCloud3-v1.1.5-dropin.tar`, SHA-256 `6242e065fc1ac9988648175fd2ee4a109a1dcec850213cf7e2d6b2729593ffdf`, 3,840,000 bytes: 26 files, each 644, & 14 folders, each 755, owned 0/0, with no top-level folder.
  - `HRCloud3-v1.1.5-complete.tar`, SHA-256 `cc18f6218f8fa94e6f3031976a7a9b9e85c10131f4c29406ab6e729f82666ee6`, 12,769,280 bytes: 368 files, each 644, & 67 folders, each 755, owned 0/0, with no top-level folder. The base's files are dated 2026-12-12 02:51, the time of `c4d20bd`, & the release's from 11:11 to 13:49 EST on 2026-12-18.
  - Neither archive holds a link, an absolute path, a `..` or anything group or other writable.
  - `HRCloud3-v1.1.5-CHANGED.txt`, SHA-256 `3aa830ad3502d438d3aee5d830ad385aa64550d8758c20b01127fdf6ea5cbade`, 7,207 bytes. It names 26 files, each NEW or CHANGED with what changed & the rule behind its stamp.
  - `HRCloud3-v1.1.5-REMOVE.txt`, empty, as the notes say.
- The status notes, `claude/HRCLOUD3_V115_STATUS.md`, as last updated at 20:54 UTC, & the security brief, `claude/HRCLOUD3_V115_SECURITY_BRIEF.md`, as written at 20:19 UTC, read from the Project. The notes carry Evidence, the freeze word for word, every stamp's rule, the Owner's five calls & a section marked private under SOP-002, which this record keeps out, as the hand-off asks.
- The CHANGELOG entry & the reconciliation record, in the archive: `Documentation/CHANGELOG.txt`, COMMIT 12/18/2026, & `Documentation/ENGINE_RECONCILIATION_HRCLOUD3.txt` at v1.1.5.
- [Purple_Team #72](https://github.com/zelon88/Purple_Team/pull/72), *TR-HRCloud3: v1.1.4's commit, & v1.1.5's tools, with the delivery*, open at `927f2d9`, opened by the HRCloud3 chat at 20:17 UTC with the delivery, as SOP-007 *Registering* asks.
  - Its first commit names `b86982c`, HRCloud3 v1.1.4, for entries 001, 005, 008 & 015 to 018. `b86982c`'s tree is `c0f9fba633178dc14d7f727aa194269b3172160c`, the tree REL-HRCloud3-v1.1.4 passed, & each blob those entries name is that file's blob at `b86982c`.
  - Its second moves 001, 002, 005, 008 & 015 to v1.1.5's copies & registers 019, PENDING, each by the drop-in's SHA-256 & its blob in it. Every blob it names is that file's blob in the complete archive.
- The tools: TR-HRCloud3's 19 entries, & 28 of canon's files, which HRCloud3 carries byte for byte as canon has them at `5775f81`, whose tree is `b8c53ea`'s. 24 are tools TR-HRProprietary registers & calibrates at `b8c53ea`, two are files it names as measuring nothing, & two are guard pages.
- The hand-off:
  - Base: HRCloud3 `master` at `c4d20bd`, v1.1.4 (`b86982c`) with the release gate's workflow, built with `git -c tar.umask=022 archive`.
  - Major: every step & every suite. Calibrate T-HRCLOUD3-001, 002, 005, 008, 015 & 019, & record any that cannot run here.
  - Weigh the browser check's new stand-in for Apache, the moment each request began handed to PHP by a file PHP runs first.
  - Check every NCR, CAPA, hold & work order naming HRCloud3, & REL-HRCloud3-v1.1.4's findings 1 to 5. NCR-0023, restored by #68, is the one v1.1.5 claims to correct.
  - Read the reconciliation record against the Engine's diff with canon v5.1.5, `5775f81`. Drift is a finding only where it is undeclared.
  - Step 8 skipped: no tag is planned, & HRCloud3 has never been tagged. Step 9: confirm no clearance names HRCloud3.
  - Weigh the notes' private section & keep it out of every public record. Ask the Owner privately about open embargoes. Fix nothing.
- **The base:** `git -c tar.umask=022 archive` of `c4d20bd12cb5e4e252f7ade61c5106cf6e4d2e17` by git 2.43.0, SHA-256 `4e295aca4c15e013b61cec16ffee1eb4ea55b2ec3febd33e7a0bd76809c53b12`, the notes' own, 367 files.
  - Over it the drop-in changes 25 files & adds one, `Documentation/Build/Faults/v1.1.5.json`: exactly CHANGED.txt's 26, NEW & CHANGED alike. It removes none.
  - The drop-in over the base is the complete archive, file for file & byte for byte. Committed as it stands it is git tree `46e1b3c1780fd83ae0f4589d98d32551c423cd1a`, the tree the notes name. The same way, the base gives `53bc42090858307db6de87e8bc717ae716f47771`, which is `c4d20bd`'s own tree.

## Where things stand, held against the repositories

WI-003 step 1. The notes give the state at 3:19 PM EST. Read with `git ls-remote` & the REST API at 22:07 & 22:17 UTC on 2026-12-18, 5:07 & 5:17 PM EST:

| Repository | The notes | At inspection |
| :--- | :--- | :--- |
| zelon88/HRCloud3 | `master` at `c4d20bd`, no tags, v1.1.5 not pushed | The same |
| zelon88/HRProprietary | `main` at `5775f81`, tagged `v5.1.5` | The same. Tags `v5.0.1`, `v5.1.1`, `v5.1.4` & `v5.1.5` |
| zelon88/HRConvert2 | `master` at `3d22565` | The same. Newest tag `v4.4.7` |
| zelon88/Purple_Team | `main` at `704611f`; #72 open | `main` the same; #72 open at `927f2d9`. **Moved:** #73 opened at 21:09 UTC, NCR-0030 for HRConvert2's Docker Hub image |

The move does not bear on this release. #73 takes NCR-0030, so this record's new NCR is NCR-0031. HRProtect is at `4ea61b5` & ScanCore at `d096c62`, which the notes do not name & the drift step uses.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. HRCloud3 carries each canon gate byte for byte as TR-HRProprietary registers it at `b8c53ea`, CALIBRATED, but `hrconvert2-check.sh`, whose copy is T-HRCLOUD3-018.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 107 PHP files | Every check passed, 107 | ✓ |
| T-HRCLOUD3-018 `hrconvert2-check.sh`, HRCloud3's copy | Every check passed, 109 PHP files | Every check passed, 109 | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, canon's, run on the release tree | 1 finding, `PIN  the contract pins Notes & Resources/Pipelines/Notes/pipelineConfig.php is not installed`, exit 1. Canon's copy is unchanged since `5c3eb01`, & this is the fault T-HRCLOUD3-018 corrects | As T-HRCLOUD3-018's entry says | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Passed: 768 warnings & 359 errors, & 773 documented. The base gives 761, 359 & 767 | The same | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | 38 findings, the base's by name, only line numbers moved | The same 38 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 69 findings, 39 UNAUDITED & 30 OFFPOLICY, the base's line for line | The same | ✓ |

**The new year,** by libfaketime 0.9.10 inside the runner, seen first to move the clock there for `date`, Python & PHP. At 2026-12-31 23:59:55, 2027-01-01 00:00:05 & 2027-01-02 12:00 the release tree & the base each gave the same 69, line for line, & no EXPIRED. So nothing HRCloud3 carries expires at the new year, as the notes say.

`--build --pins`, a reading in the Evidence, was not repeated. T-HRPROPRIETARY-001's `pins` check, which passed, is the counted one.

## Suites, as re-run by the Inspector

Through T-HRCLOUD3-007, `run-suites.sh`, from the release tree. It runs each suite by its registered command, test_install & test_hrcloud3 inside T-HRPROPRIETARY-009, `contained-install.sh`, & every other inside T-HRPROPRIETARY-008. All 21 ran whole in 1 minute 55 seconds, & it exited 0.

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRCLOUD3-001 test_hrcloud3, v1.1.5's copy | 291 | Pass | ✓ |
| T-HRCLOUD3-016 test_apps | 80 | Pass | ✓ |
| T-HRCLOUD3-002 test_administration, v1.1.5's copy | 60 | Pass | ✓ |
| T-HRCLOUD3-003 test_storage | 255 | Pass | ✓ |
| T-HRCLOUD3-004 test_encryption | 115 | Pass | ✓ |
| T-HRCLOUD3-005 test_userkeys, v1.1.5's copy | 91 | Pass | ✓ |
| T-HRCLOUD3-006 test_pages | 67 | Pass | ✓ |
| T-HRPROPRIETARY-011 test_events | 440 | Pass | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170 | Pass | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 | Pass | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | Pass | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 | Pass | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 | Pass | ✓ |
| T-HRPROPRIETARY-021 test_depends | 94 | Pass | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 | Pass | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 | Pass | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | Pass | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 | Pass | ✓ |
| T-HRPROPRIETARY-019 test_starter | Not run | HRCloud3 carries no Starter, as the notes say | — |

**2,533 checks, every one passed,** as the Evidence says. In the planter's copy, once every fault below was put back, T-HRCLOUD3-007 ran all 21 again with the same counts & exited 0.

## The browser check & the pages

T-HRCLOUD3-010 ran T-HRCLOUD3-008 inside T-HRCLOUD3-009, from the release tree, in Google Chrome for Testing 158.0.8127.107, headless, driven by Playwright 1.63.0 for Python. The Evidence ran Chrome for Testing 153.0.8010.12. Each run printed `browser 158.0.8127.107, run from /usr/bin/google-chrome` before its count.

| Mode | Checks | Problems | Matches Evidence |
| :--- | ---: | ---: | :---: |
| none | 253 | 0 | ✓ |
| install | 243 | 0 | ✓ |
| user | 277 | 0 | ✓ |
| choice | 301 | 0 | ✓ |
| compress | 255 | 0 | ✓ |
| mark | 253 | 0 | ✓ |

- The six modes took 10 minutes 12 seconds, & `run-browsers.sh` exited 0.
- **vnu,** T-HRCLOUD3-011, vnu 20.6.30 & Java 21: `vnu read 355 page(s), & exited 0.`, as the Evidence says.
- **Twice more,** as the Evidence ran them: modes none & user passed whole twice each in the planter's copy once every fault was put back, 253 & 277 each time, every slowed upload 16.3 seconds & two trades, & vnu found no error in the 118 pages the first round saved.
- **The slowed upload,** new in v1.1.5. In modes none & user it took 16.3 seconds, & the page traded its key twice while it arrived. It asked for one pass, was sent once the pass was given, was answered 200 & kept, & the page stayed signed in. In mode user it is kept in Drive sealed with her key at the user level, opened again by `shownames.php` with sodium alone.
- **The lost trade,** new in v1.1.5. The trade's answer was lost to the network & then to a page left during the trade. Each time the tab held the key & its number beside each other, the page asked again with both, was answered with the key the lost answer carried, & stayed signed in.

**The stand-in for Apache, weighed.** From v1.1.5 the browser check's server takes the moment it has read a request's first line & headers, before its body, & hands it to PHP as `REQUEST_TIME_FLOAT` through a file PHP runs first, `auto_prepend_file`. php-cgi alone takes that moment once the whole body has arrived.
- Apache's PHP module hands PHP the moment Apache read the request's first line, before its body, which is what the Authentication Core's `spendUploadPass()` says & what a pass is judged by. The stand-in's moment comes once the headers have arrived as well, a little later than Apache's, & still before the body. So it stands in for an idle Apache on the side that matters: the pass is judged from before the body.
- It does not stand in for an Apache whose workers are all busy, where the first line may wait to be read, nor for a server that buffers the body, which the brief's residual risk 2 & ABOUT_AUTHENTICATION.txt name. It changes only the harness. The product reads `$_SERVER['REQUEST_TIME_FLOAT']` as it would under Apache.
- **It is seen to matter.** The Inspector's I115-05, the stand-in's file taken out so PHP takes php-cgi's own moment, failed `files-slow-upload  it was signed in by its pass & kept, & the page stays signed in`: the upload was answered 403, as canon says a long upload is where PHP is run another way. So the step tells Apache's moment from a later one, & its passes rest on the stand-in handing the earlier.

## Planted faults

By T-HRCLOUD3-012, `plant.py`, in a scratch copy of the release tree, with `HRC3_OLD_TREE` naming the base where a list plants in the upgrade test, & the browser faults in Chrome for Testing 158.0.8127.107.

- **`v1.1.5.json`:** all 17 as declared: `17 declared, 17 planted. 17 as declared: 15 killed by the check named, 2 controls survived. 0 not as declared.`, exit `0`, in 21 minutes. test_userkeys caught F115-01 to 04, test_hrcloud3 F115-05 to 08, the upgrade test F115-09, & the browser check F115-10 to 14 in mode none & F115-15 in mode user, each by the check named. C115-01 passed test_userkeys 91 & C115-02 test_hrcloud3 291. As the Evidence says.
- **`v1.1.4.json`, but F114-06 to 08,** whose upgrade test begins at v1.1.3: `24 declared, 24 planted. 24 as declared: 21 killed by the check named, 3 controls survived. 0 not as declared.`, exit `0`. test_userkeys caught F114-01, 03 & 04, test_administration F114-02, test_install F114-05, test_apps F114-09 to 13 & 20, test_hrcloud3 F114-15 to 18 & 24, & the browser check F114-14, 19, 21 & 22 in mode none & F114-23 in mode user. C114-02 ran v1.1.5's upgrade test, 12 of 12. As the Evidence says.
- **`planter-check.json`:** P113-01 `SURVIVED`, P113-02 `KILLED ELSEWHERE`, P113-03 `CAUGHT`, P113-04 `NOT PLANTED` & P113-05 `KILLED`, each as its `Why` says, then `5 declared, 4 planted. 1 as declared: …` & exit `1`, as it must.
- **F115-06 & F115-07 are I114-02 & I114-03.** F115-06 takes `else if ($fileState === 'locked') $WriteOutcome = 'locked';` out of `writeStorageFileOver()` & adds `'locked'` to the states its last test lets through, & F115-07 replaces the quota's call to `storageWriteAllows()` with `array(TRUE, '')`, each as REL-HRCloud3-v1.1.4 & NCR-0023 describe the Inspector's fault. Each was killed by the check v1.1.5 adds for it.
- **The Inspector's own faults,** in a list of the Inspector's, kept outside the tree & not registered, so these are readings beside the declared lists. `11 declared, 11 planted. 4 as declared: …`, because seven were planted to see whether anything holds them:

| Fault | Planted | Tool | Seen |
| :--- | :--- | :--- | :--- |
| I115-01 | NCR-0014's fault: `changeAccountByAdministrator()`'s password branch leaves the Generation where it was | test_userkeys, test_administration & test_hrcloud3 | `SURVIVED` in each: 91, 60 & 291 passed. NCR-0014 is open still |
| I115-02 | `spendUploadPass()` takes every sign in for live, so a pass of an account disabled or given a new password since still signs in, & from v1.1.5 opens its user's keys | test_userkeys & test_hrcloud3 | `SURVIVED` in each: 91 & 291 passed. Finding 2 |
| I115-03 | `checkSignInPassword()` counts an account that is not an administrator's before it refuses it | test_administration | `KILLED`: `FAIL  for administration, an account that is not an administrator's is answered admin-only whatever password it gave, which is never checked or counted, & each is a warning` |
| I115-04 | `checkSignInPassword()` never takes back the claim of a right password | test_administration | Caught, by a check other than the one named: `FAIL  for keys, any account's own password is its own, a wrong one is counted & logged as v5.1.0 logs it, & checkKeyPassword() is the same` |
| I115-05 | The browser check's server hands PHP php-cgi's own moment, once the body has arrived | The browser check in mode none | `KILLED`: `FAILED  files-slow-upload  it was signed in by its pass & kept, & the page stays signed in`, answered 403 |
| I115-06 | `signedInUserKeys()` opens a pass's keys without holding the pass's sign in to the request's | test_userkeys | `SURVIVED`: 91 passed. See *Diff read* |
| I115-07 | A pass is never spent, so an upload sent again is signed in again | test_hrcloud3 | `KILLED`: `FAIL  & the same upload sent again with its spent pass is refused, 403, answered signed-out, kept nowhere & logged` |
| I115-08 | A pass is never late | test_userkeys | `KILLED`: `FAIL  a request begun before its pass was given, or more than PassWindow seconds after, is not signed in by it, & the pass is spent all the same` |

Once each list ended, the planter's copy matched the release tree file for file.

## Upgrade from v1.1.4

T-HRCLOUD3-015, from the base, the `git -c tar.umask=022 archive` of `c4d20bd`, to the release tree, inside T-HRPROPRIETARY-009: **12 of 12** in 8 seconds, as the Evidence says, & 12 of 12 again in the planter's copy once every fault was put back.
- It installs v1.1.4 with Drive at the user level & Vault at the install level, compressing. alice uploads to both, makes a recovery key & types her password wrong once, & dana, an administrator, signs in.
- v1.1.5 is unpacked into Application. Before the repair `-v` halts with 28000 & names the one setting config.php lacks, `--Sign In Upload Pass Window--`. `--config --repair` adds it, 5, & nothing else, & config.php keeps every value set & stays v1.1.1. `-fp` exits 0.
- `-v` finds nothing failed, & names v1.1.5, the Engine & the Authentication Core 5.1.5ur, the Setup & Environment Cores 5.1.2, the Storage Core 5.1.5ur, & the App Core 5.1.4ur & Notes.
- Her sign in from v1.1.4 is traded as it was, & again with a trade's number, & the trade asked again is answered with the same key. A pass signs in an upload to Drive sent with a key two trades spent, & Drive keeps it sealed with her key. Her wrong password under v1.1.4 keeps her from nothing, & she reads every file as it was.
- F115-09, `issueUploadPass()` keeping no keys beside a pass, failed its named check through the planter, & C114-02 passed 12.

## Calibration under SOP-007

Each tool #72 moves or adds, PENDING, by its registered command, in the release tree or a scratch copy of it. Each passed the tested tree, failed on faults it exists to catch, & passed again with the file put back. Each failure names its check & what it saw, so a less capable model can act on it. Each is recorded in its TR-HRCloud3 entry, with its blob, in this pull request.

| Tool | Blob | Passed | Failed on | Passed again |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 test_hrcloud3, v1.1.5's copy | `49e70f8` | 291 | F115-05 to 08 & F114-15 to 18 & 24, each its named check, & the Inspector's I115-07. C115-02 passed 291 | 291 |
| T-HRCLOUD3-002 test_administration, v1.1.5's copy | `bd55703` | 60 | F114-02, its named check, `planter-check.json` as each fault declares, & the Inspector's I115-03 & I115-04 | 60 |
| T-HRCLOUD3-005 test_userkeys, v1.1.5's copy | `ef23461` | 91 | F115-01 to 04 & F114-01, 03 & 04, each its named check, & the Inspector's I115-08. C115-01 & C114-01 passed 91 | 91 |
| T-HRCLOUD3-008 the browser check, v1.1.5's `browsercheck.py` | `90a1235`, with `6ab6504` & `0953513` | All six modes, in Chrome for Testing 158.0.8127.107 | F115-10 to 14 & F114-14, 19, 21 & 22 in mode none, F115-15 & F114-23 in mode user, & the Inspector's I115-05 in mode none | none 253 & user 277, twice each |
| T-HRCLOUD3-015 the upgrade test, v1.1.5's copy | `7f0f99d` | 12 | F115-09, its named check. C114-02 passed 12 | 12 |
| T-HRCLOUD3-019 `v1.1.5.json` | `a1aa75c` | Both controls survived | All 15 faults killed by the check named | — |

**All six are CALIBRATED on 2026-12-18, & expire 2028-01-01,** by MN-0006. The browser check was calibrated in Chrome for Testing 158.0.8127.107, a major version past the 153 the Evidence used. T-HRCLOUD3-003, 004, 006, 007, 009 to 014 & 016 to 018 are byte for byte the blobs calibrated for v1.1.3 or v1.1.4, so their calibrations stand. Nothing the Evidence relies on could not be run here.

## Traceability

- **Every file is accounted for.** Each of the 26 is in CHANGED.txt, NEW or CHANGED as it is, with what changed & the rule behind its stamp. The config template, test_starter, DEVELOPMENT_NOTES.txt & ENGINE_CHANGELOG.txt are canon v5.1.5's byte for byte, as CHANGED.txt says.
- **Every CHANGELOG line matches a change.** Read against the diff, each of the entry's 14 lines describes code or a tool that is there. The entry names no document but by what it holds, as earlier entries do, & CHANGED.txt explains each.
- **Stamps.** Every file of HRCloud3's own that changed is v1.1.5: `cloudCore.php` & `$HRCloud3Version`, `versionInfo.php`, the contract, `uiVersionInfo.php`, `HRC3-SignIn.js`, the CHANGELOG, CREATING_INTERFACES.txt, the reconciliation record, test_hrcloud3, `browsercheck.py`, `upgrade-cli.php` & `v1.1.5.json`'s Release. Under rule 6 the Engine's changed files take the kit's number, v5.1.5ur: `engine.php`, `authenticationCore.php`, `storageCore.php`, ABOUT_AUTHENTICATION.txt, ABOUT_ENCRYPTION.txt, test_userkeys & test_administration. ERROR_DESCRIPTIONS.txt keeps its own number, v3.9.7ur. README.md & Tests/README.txt carry no stamp. Every stamp is the one the notes' table names with its rule. Which number `ur` follows is still the Owner's, NCR-0019 item 3.
- **Pins.** `$RequiredEngineVersion`, `$RequiredAuthenticationCoreVersion` & `$RequiredStorageCoreVersion` moved to v5.1.5ur with their files, & `$RequiredInterfaceVersion` to v1.1.5. The App Core, the Page & Encryption Cores, the language pack & Notes did not change, & their pins did not move. Every pin matches the version its file declares, as T-HRPROPRIETARY-001's `pins` check & the upgrade test's `-v` show.
- **config.php's minimum stays v1.1.1,** though v1.1.5 adds a required setting. The notes name it as the Owner's first call, & the freeze kept it. So it stands, under rule 5. The comment above `$RequiredConfigVersion` in `cloudCore.php` still says to raise it whenever a setting is added to either half of the template. Finding 1.
- **The reconciliation record against the Engine's diff with canon v5.1.5.**
  - Its new entry, A PASS KEEPS THE KEYS ITS SIGN IN KEEPS, names everything the diff shows of it: new `passKeyRing()`, the changes to `issueUploadPass()`, `spendUploadPass()`, `signedInUserKeys()` & `adoptAuthenticationIdentity()`, the new global `$UploadPassRing`, the two warnings & the pin. It gives the reason & the effect on the reference application, & says no function's arguments or returns changed, which the diff bears out.
  - Its ADMINISTRATION note names how `checkSignInPassword()` counts from v1.1.5, its APPS note `writeStorageFile()`'s warning, & its DOCUMENTS & TESTS paragraph each document & test that changed. The baseline paragraph names canon v5.1.5, `5775f81`, & each stamp it gives is canon's there.
- **The three documents.** CHANGELOG & reconciliation record in the archive, status notes received, & a security brief, as SOP-005 asks of a change to a security control.
- **The freeze.** The notes record the Owner's "Yes" at 12:39 PM, word for word, answering a question that named v1.1.5 as built & the full pass to come. The full suite, the browser runs & the planted faults came after it. The stamps & the reconciliation record came before it. Finding 3.

## Drift

`TOOLS/drift_check.py`, from Purple_Team `704611f`, with the release tree as `HRCloud3` beside fresh clones of HRProprietary `5775f81`, HRConvert2 `3d22565`, HRProtect `4ea61b5` & ScanCore `d096c62`, gave **1 failure**, exit 1: `FAIL  HRConvert2/Documentation/CODING_CONVENTIONS.txt  Differs from canon with no ur stamp.`, HRConvert2's, under NCR-0024 correction 2. It printed three UNRECON lines: HRCloud3's `hrconvert2-check.sh`, v5.1.4ur, which the reconciliation record declares & T-HRCLOUD3-018 registers, & HRProtect's two, declared & not this release's. HRCloud3's CODING_CONVENTIONS.txt & every `.github/SECURITY.md` link passed. `drift_check.py` is registered nowhere (NCR-0015), so this is a reading, & it gives the Evidence's result.

The manifest does not reach the Engine, so the Engine was compared with canon v5.1.5 directly. Seven files differ, as the notes say:
- `appCore.php` is HRCloud3's own, & `encryptionCore.php`, `pageCore.php` & `depends.php` are v1.1.4's byte for byte, & canon did not change them from v5.1.4 to v5.1.5.
- For the other three, canon's own changes from v5.1.4 to v5.1.5 were merged by `git merge-file` into v1.1.4's copy, & the result held against v1.1.5's:
  - `engine.php` differs from canon v5.1.5 by exactly what v1.1.4's differed from canon v5.1.4, & its stamp;
  - `storageCore.php`, which canon did not change, differs from v1.1.4's by the warning & its stamp alone;
  - `authenticationCore.php` differs from canon v5.1.5 by v1.1.4's changes, merged around canon's new code, & by v1.1.5's two: a pass that keeps keys, & `checkSignInPassword()` counting as canon's `checkKeyPassword()` counts, line for line. canon's new action list & cleanup lists are kept whole, with HRCloud3's names beside them.
- The kernel, the pipelines, the config template & every other Engine file are canon v5.1.5's byte for byte.
- Of the documents both carry, every line canon added from v5.1.4 to v5.1.5 is in HRCloud3's copy or extended where HRCloud3 adds to it, but Tests/README.txt's run record for canon's Example, as the notes say. ABOUT_AUTHENTICATION.txt keeps v1.1.3's account of GHSA-m3wr-pvgw-v8p9, & the CHANGELOG its lines (NCR-0026).

No drift is undeclared.

## Embargo read

Read against the Owner's answer on open embargoes, given privately in the inspection chat: the status notes & the brief whole, CHANGED.txt, the CHANGELOG entry, every changed & new document, every added line of code & of the tools, `v1.1.5.json`, & #72. The Inspector's reading went to the Owner privately, in the inspection chat. In the Inspector's reading, nothing v1.1.5 adds goes beyond what the Owner has ruled may be published. Where a document the release changes names the subject of an open embargo, the line is v1.1.4's, word for word.

The status notes & the brief are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The notes end with a section marked private under SOP-002. It was weighed, & nothing in it changes this decision. This record names none of it, names no open embargo, & does not give their count.

## Diff read

Canon's `CODING_CONVENTIONS.txt`, v3.7.8 at `5775f81`, was read in full first, as the Project asks. HRCloud3's copy is canon's byte for byte.

**Read whole, every line:** `passKeyRing()`, `issueUploadPass()`, `spendUploadPass()`, `signedInUserKeys()`, `checkSignInPassword()`, `checkKeyPassword()` & every changed line of `adoptAuthenticationIdentity()` & `authenticationInput()`; the change to `writeStorageFile()`; every changed line of `engine.php`, `cloudCore.php`, the contract, both version files, `HRC3-SignIn.js`, test_hrcloud3, test_administration, the CHANGELOG, the reconciliation record, CREATING_INTERFACES.txt, README.md, ABOUT_AUTHENTICATION.txt, ABOUT_ENCRYPTION.txt & ERROR_DESCRIPTIONS.txt.

**Read in part:** `browsercheck.py`'s stand-in, its slowed upload, its lost trade & its trash step; test_userkeys' Parts 15 & 16; `upgrade-cli.php`'s header & checks; `v1.1.5.json` whole; & Tests/README.txt's v1.1.5 run record.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* No markup is added to a core, & the page script draws nothing new.
- *Convention 7.* `passKeyRing()` sits among the functions, before any logic.
- *Convention 8.* `passKeyRing()` is under 35 lines. `checkSignInPassword()` returns its sanity check as before. `signedInUserKeys()`, `issueUploadPass()` & `spendUploadPass()` stay under 35 lines with HRCloud3's lines in them.
- *Conventions 9 & 10.* `passKeyRing()` returns an empty ring where the keys did not open or wrap, & warns, & the pass is given without them. `signedInUserKeys()` warns where a pass's keys did not open. `writeStorageFile()` now warns where `writeStorageFileOver()`'s sanity check fails, as finding 5 of REL-HRCloud3-v1.1.4 asked.
- *Convention 5.* Every new local is purged, one argument each, & the keys opened in `passKeyRing()` are shredded, as `exchangeKeyRing()` shreds them.
- *Convention 18.* No cookie, no browser storage beyond the tab's name the page already keeps its key in, no database & no request to another site.
- *Convention 21.* `SignInPass` is read through `authenticationInput()` as a key is, & the trade's number through its `nonce` kind, canon's.
- *Convention 22, `escapeshellarg()`, `quickDie()`, version comparison & the BOM.* No command, halt or comparison is added to product code. No changed file starts with a BOM.

**The pass that keeps keys, against the brief:**
- **On the disk.** A pass keeps the keys its sign in keeps for the key that asked for it, opened with that key & wrapped again for the pass's own secret, which only the page holds. The record keeps the SHA-256 of the secret & no key. A pass asked for with the key before the newest wraps what is kept for that key. test_userkeys looks for the user's key & the pass's secret on the disk & finds neither, & F115-01 & F115-02 fail its checks.
- **In a request.** `spendUploadPass()` leaves the ring in `$UploadPassRing` only where the pass signs the request in, & `adoptAuthenticationIdentity()` empties it for every request first. `signedInUserKeys()` opens it only where the request's key no longer signs it in, it carries an upload, & the pass it presents is of the sign in the request is signed in as. F115-03 & F115-05 fail their checks.
- **Spent & ended.** A pass is spent as it is judged, under the sign in's lock, & its ring leaves the record with it, or among the newest 16. A pass of a sign in that has ended signs nothing in, because `spendUploadPass()` asks `signInIsLive()`. That is held for a sign out, which removes the record, & not for an account disabled or given a new password, as in canon. Finding 2.
- **Recorded, not a finding:** I115-06 shows that the test of the pass's sign in against the request's in `signedInUserKeys()` is held by no suite. It matters only to a request that carries a valid key of one sign in & a valid pass of another at once, which only the holder of both could send, & then it keeps one account's keys from another's folder. For the HRCloud3 chat to weigh.

**`checkSignInPassword()`.** It counts each check as canon v5.1.5's `checkKeyPassword()` counts it, line for line, & answers an account that is not an administrator's admin-only before anything is counted, as v1.1.4 did. test_userkeys' Part 16 & test_administration hold it, & the Inspector's I115-03 & I115-04 were each caught.

**The page's script.**
- Each trade is sent with a number of its own from the browser's own source of randomness, kept beside the key in the tab until any answer comes, & asked again with both where none came. A number belongs to the key it was made for, & goes with it.
- Every request a script sends that carries a file takes a pass first, as `changeKeys()` sends an account action, so no trade begins until the pass is answered. A request the page cancels while it waits is not sent.
- Where the pass is answered signed-out, the page ends the sign in & sends the upload with neither key nor pass, as HRConvert2 v4.4.7's `HRC2-SignIn.js` does.

**Recorded, not findings:**
- **`-u` & HRCloud3, read & not run.** `updateApplication()` merges the installed config.php with the package's own `Resources/config.php`, & HRCloud3's release holds none, so by the code `-u` stops at 29006 before it changes anything. README.md documents the unpack, `--config --repair` & `-fp` route, which the upgrade test walks, & its v1.1.4 lines say `-u=edge` fetches the default branch. That is as in v1.1.4, & not v1.1.5's change. REL-HRProprietary-v5.1.5 finding 2 is the same matter from canon's side. For the HRCloud3 chat to weigh.
- ERROR_DESCRIPTIONS.txt documents each new warning, & the message checker holds each to its call.
- README.md's "An upload stays signed in however long it takes" holds under the web stack HRCloud3 supports, Apache's PHP module, & ABOUT_AUTHENTICATION.txt says where it does not.

## Open items

Every NCR, CAPA, hold & work order that names HRCloud3 was read. Any under embargo was read privately, under *Embargo read*.

- **NCR-0023: corrected in v1.1.5.** test_hrcloud3's Part 11 now holds that a write over a locked file is answered `locked` & leaves the file as it was, & its Part 16 that a write over is held to the quota by how much more it takes, kept where only the difference fits & refused `quota` where it does not. I114-02 & I114-03, as F115-06 & F115-07, each failed its check here. The closure is met once v1.1.5 is pushed with these suites. Closing it is the Quality Manager's. Dated note on NCR-0023.
- **NCR-0014: open for HRCloud3 still.** I115-01 passed test_userkeys 91, test_administration 60 & test_hrcloud3 291. The correction is canon's. Dated note on NCR-0014.
- **NCR-0010: HRCloud3's part stays met.** #72 came with the delivery, & every tool v1.1.5 changes or adds is registered by it & calibrated here. Dated note on NCR-0010.
- **NCR-0019: items 1, 2 & 4 seen working.** #72 names the drop-in's SHA-256 & each blob. Each browser run names its browser, & the entries the build & the mode. Every count, the browser's & vnu's included, was read on the drop-in named, which answers REL-HRCloud3-v1.1.4 finding 3. Item 3 is the Owner's still. Dated note on NCR-0019.
- **NCR-0021: seen working for HRCloud3.** The notes open with where things stand at 3:19 PM, & one thing had moved by the inspection, #73, which does not bear on the release. HRCloud3 has no tag. Every canon tool it carries is TR-HRProprietary's at `b8c53ea`. Dated note on NCR-0021.
- **NCR-0026:** HRCloud3 keeps its CHANGELOG lines & its account of GHSA-m3wr-pvgw-v8p9 in ABOUT_AUTHENTICATION.txt through the sync to canon v5.1.5, whose copy still lacks it. Canon's part is open.
- **NCR-0027:** HRCloud3 carries the release gate's workflow from `c4d20bd`, #17. Whether a ruleset requires it could not be read from this workspace. The release pull request's description is to carry the Owner's acceptance, so the gate sees it.
- **NCR-0024:** HRCloud3's CODING_CONVENTIONS.txt matches canon's, & the drift check passes it. **NCR-0009:** met, unchanged. **NCR-0016 item 4:** latent & unchanged, as HRCloud3 accepts no pipeline. **NCR-0004:** HRCloud3 is not affected. **NCR-0015:** the drift step is a reading.
- **CAPA-0001:** unchanged. test_hrcloud3 caught F114-18 & F114-24 again, & test_userkeys F114-04, so the suites show which headers are sent, & the browser's framing step that a frame is refused.
- **CAPA-0002 item 4.** The pass that keeps keys has an upgrade test that shows the old behaviour: F115-09, `issueUploadPass()` keeping no keys, fails the upgrade test's check of a long upload signed in by a pass from a v1.1.4 sign in. The new promises & finding 2's gap are in a dated note on CAPA-0002.
- **WO-0003 & R-001:** v1.1.5 changes no approval, & `--check` gives the same 69 before & after 01/01/2027. HRCloud3's own PHP Sodium & PHP Zlib stay NOT YET AUDITED.
- **New NCR-0031:** two releases in a row stamped & wrote documents before the freeze. Finding 3.
- **Holds:** none open, before or after this inspection.

**REL-HRCloud3-v1.1.4's findings:**

| # | Now |
| :---: | :--- |
| 1, the drop-in & REMOVE.txt not received | **Corrected.** One bundle held all four files, each with the SHA-256 the hand-off gives, & the drop-in over the base is the complete archive. |
| 2, CHANGED.txt's count of faults | **Corrected.** CHANGED.txt says `v1.1.5.json` holds 15 faults & 2 controls, which it does. |
| 3, browser & vnu counts read on another tree | **Corrected.** #72's paragraph names one tree for every v1.1.5 count, the drop-in named over `c4d20bd`, & every count re-run here on that tree is the same. |
| 4, the write action's two promises | **Corrected.** NCR-0023, above. |
| 5, convention 10 | **Corrected.** `writeStorageFile()` warns where `writeStorageFileOver()`'s check fails, & ERROR_DESCRIPTIONS.txt documents it. No fault reaches it, because the check fails only where the function's own bookkeeping is wrong, & `v1.1.5.json` says so. |

## Tag-to-tag upgrade, step 8

Skipped. The Owner plans no tag for v1.1.5, & HRCloud3 has none, read from the repository, so no installation is on `'latest'`. The upgrade test from v1.1.4 ran as above.

## Claim clearances, step 9

CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRCloud3, so this release re-confirms none & lapses none, & no line of HRCloud3's README or installation documents is read against one.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **config.php's minimum & the comment above it disagree.** `cloudCore.php` says to raise `$RequiredConfigVersion`, with `$ConfigVersion`, "whenever a setting is added to or taken from either half of the template", because a repair stamps config.php with it. v1.1.5 adds `--Sign In Upload Pass Window--` to the Engine's half & keeps v1.1.1, by the Owner's first call, so a repaired config.php holds v1.1.5's setting & says v1.1.1. Nothing fails: the setting is required, & every command halts with 28000 until the repair adds it, as the upgrade test shows. The call is recorded in the notes alone. Make the comment & the pin agree at the next release, & say which in the CHANGELOG or the comment. | Minor | No |
| 2 | **No suite holds that a pass signs nothing in once its account is disabled or given a new password,** in HRCloud3 as in canon, REL-HRProprietary-v5.1.5 finding 4. With `spendUploadPass()` taking every sign in for live, I115-02, test_userkeys passed 91 & test_hrcloud3 291. The code asks `signInIsLive()`, so nothing is exposed. From v1.1.5 such a pass would also open its user's keys, so the HRCloud3 chat could hold it in its own Part 15 without waiting for canon's Part 14. [CAPA-0002](../CAPA/CAPA-0002.md). | Minor | No |
| 3 | **The stamps & the reconciliation record came before the freeze.** The freeze was given at 12:39 PM. In the archive every code file stamped v1.1.5 or v5.1.5ur, `cloudCore.php`, the two version files, the contract, `HRC3-SignIn.js`, `engine.php` & the Authentication & Storage Cores, was last changed between 11:14 & 11:28, & ENGINE_RECONCILIATION_HRCLOUD3.txt at 11:54. SOP-005, AGENTS.md section 6 & SOP-004 step 2, a DRAFT, put stamping & the three documents after the freeze. The full suite, the browser runs & the planted faults came after it, which is what the freeze protects. REL-HRProprietary-v5.1.5 finding 7 found the same, so it is systemic: new [NCR-0031](../NCR/NCR-0031.md). | Minor | No |

## Decision

**PASS.** The archive is what its notes say it is.
- Over `c4d20bd` it changes 25 files & adds one, exactly the 26 CHANGED.txt names, & committed it is git tree `46e1b3c`.
- Every gate gives the Evidence's result, & all 2,533 suite checks pass. In a current Chrome the browser check passes all six modes with the Evidence's counts, vnu finds no error in 355 pages, the upgrade from v1.1.4 passes 12 of 12, & every declared fault comes out as the Evidence says.
- Every tool the Evidence rests on is registered, by #72 or before it, & each of the six PENDING ones is calibrated here.
- NCR-0023's correction is there, & each of its checks failed on the Inspector's own fault. The pass that keeps keys, the counted password check & the page's script do what the brief says, & the Inspector's faults in them were each caught, but I115-02, finding 2, & I115-06, recorded under *Diff read*.
- The Engine's changes are each in the reconciliation record, & no drift is undeclared. The stand-in for Apache hands PHP the moment the browser check's passes rest on, & is seen to matter.
- Nothing the release adds goes beyond what the Owner has ruled may be published, read against the Owner's private list.

What remains does not block. Findings 1 to 3 are minor, & finding 3 opens NCR-0031 for the Quality Manager. NCR-0023 is met once v1.1.5 is pushed. Check the release pull request's tree against `46e1b3c1780fd83ae0f4589d98d32551c423cd1a` before the merge. The register's entries reach `main` with #72, or with this record's pull request, which carries #72's two commits unchanged, & they take the commit at the push.
