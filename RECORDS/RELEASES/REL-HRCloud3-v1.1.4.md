# REL-HRCloud3-v1.1.4

**ID:** REL-HRCloud3-v1.1.4
**Product:** HRCloud3 v1.1.4: apps, served sandboxed by a new App Core, with Notes the first; the Storage Core's `write` action; every page HRCloud3 draws kept out of every frame; signing out & account actions wait for a key trade under way; the Files page draws only the listing it asked for last; the sync to canon v5.1.4 with its 2026 renewals; & tools 016 to 018
**Engine:** canon v5.1.4, `5c3eb01`, with HRCloud3's kits, stamped v5.1.4ur. Seven files of `Resources/Engine` differ from canon's, & the reconciliation record declares each. The kernel & the pipelines are canon's byte for byte.
**Result:** PASS
**Inspected:** 2026-12-11
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat. The workspace restarted once, which stopped one run of the planter part way. Its copy was put back & checked, & the rest of that list was run again.
**Built by:** Claude Opus 5.5 at maximum effort, in one session of the HRCloud3 chat, compacted twice, as the status notes say.
**Scope:** Major, by WI-003's table. v1.1.4 changes security controls: a new core that serves code to browsers, a frame policy on every page, & two sign in fixes. So every step was done & every suite was re-run, but step 8, which the Owner skipped because no tag is planned.
**Linked:** [NCR-0023](../NCR/NCR-0023.md), [NCR-0021](../NCR/NCR-0021.md), [NCR-0020](../NCR/NCR-0020.md), [NCR-0019](../NCR/NCR-0019.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0014](../NCR/NCR-0014.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0009](../NCR/NCR-0009.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [HOLD-0003](../HOLDS/HOLD-0003.md), [REL-HRCloud3-v1.1.3](REL-HRCloud3-v1.1.3.md), [TR-HRCloud3](../../REGISTERS/TOOLS/TR-HRCloud3.md), [Purple_Team #53](https://github.com/zelon88/Purple_Team/pull/53)

## Received

- `HRCloud3-v1.1.4-complete.tar`, SHA-256 `a626a5953af95edd204f62cf216a5496a32b7dca30adaceafa41390fb4ce838b`, 12,646,400 bytes, the SHA-256 the notes give it.
  - 366 files, each 644, & 66 folders, each 755, owned 0/0, with no top-level folder. No link, no absolute path, no `..`, & nothing group or other writable.
  - Every file is dated 2026-12-11, from 02:02:10 to 16:49:05 EST. The last is ENGINE_RECONCILIATION_HRCLOUD3.txt, whose sentence the notes say changed at about 4:49 PM.
- `HRCloud3-v1.1.4-CHANGED.txt`, SHA-256 `560998ec81b45cf5fad51cc87a050dca2b03a5010a84dde31217bb574cfa5b8a`, 9,341 bytes, as the notes give it. It names 82 files, each with what changed & the rule behind its stamp. Finding 2.
- **Not received:** `HRCloud3-v1.1.4-dropin.tar`, SHA-256 `fcdc13c22159984a615883548d2271b3eeaec9a4c00c554a2df5f660f88feb81`, which the notes & #53 name, & `HRCloud3-v1.1.4-REMOVE.txt`, which the notes say is empty. The hand-off listed both as attached. The Owner was told at once, & neither came. Finding 1.
- The status notes, `claude/HRCLOUD3_V114_STATUS.md`, & the security brief, `claude/HRCLOUD3_V114_SECURITY_BRIEF.md`, each as last updated at 22:09 UTC on 2026-12-11, & as attached, SHA-256 `4bde0d643619a02d1d4a1ef41e99202dfe65b04c011e12af8f5efb48ced3c4e3` & `fb8201e0a05db24a483fb7f55b62e20b491cce0cd05631bab0d64149ecf258b0`. The notes carry Evidence, the freeze, every stamp's rule, & a section marked private under SOP-002, which this record keeps out, as the hand-off asks.
- The CHANGELOG entry & the reconciliation record, in the archive: `Documentation/CHANGELOG.txt`, COMMIT 12/11/2026, & `Documentation/ENGINE_RECONCILIATION_HRCLOUD3.txt` at v1.1.4.
- [Purple_Team #53](https://github.com/zelon88/Purple_Team/pull/53), *TR-HRCloud3: v1.1.4 tools*, a draft from the HRCloud3 chat at `1bf2cab`, opened with the delivery. It registers 016 to 018 & moves 001, 005, 008 & 015 to v1.1.4's copies, PENDING, each by its blob in the drop-in. Every blob it names is the blob of that file in the complete archive.
- The tools: TR-HRCloud3's 18 entries, & 28 of canon's files, which HRCloud3 carries byte for byte as canon has them at `5c3eb01`. 24 are the tools TR-HRProprietary registers & calibrates at that commit, two are files it names as measuring nothing, & two are guard pages.
- The hand-off:
  - Base: HRCloud3 `master` at `45847f0`, the merge of v1.1.3, built with `git -c tar.umask=022 archive`.
  - Major: every step & every suite. Calibrate T-HRCLOUD3-001, 005, 008, 015, 016, 017 & 018, & record any that cannot run here.
  - Check every NCR, CAPA, hold & work order naming HRCloud3, & REL-HRCloud3-v1.1.3's findings 4, 6, 10, 12 & 13.
  - Read the reconciliation record against the Engine's diff with canon v5.1.4. Drift is a finding only where it is undeclared.
  - Step 8 skipped, no tag planned. Step 9: confirm no clearance names HRCloud3.
  - Weigh the notes' private section & keep it out of every public record. Ask the Owner privately about open embargoes. Fix nothing.
- The base: `git -c tar.umask=022 archive` of `45847f06bb3256dbce99916c5e08704cd3396762` by git 2.43.0, SHA-256 `b268ac5d873e85acb2fe07d2e0f6f179482bafb0d131ace1c4ee40adfef8df99`, the notes' own, 352 files.
  - Over it the archive changes 68 files & adds 14, exactly CHANGED.txt's 82, NEW & CHANGED alike, & removes none.
  - Committed as it stands the archive is git tree `c0f9fba633178dc14d7f727aa194269b3172160c`, the tree the notes name. The same way, the base gives `31ad0a97e3930fb5eb1f7fb9ef72766df37b7848`, which is `45847f0`'s own tree, & the tree HOLD-0003 asked v1.1.3 to be pushed as.

## Where things stand, held against the repositories

WI-003 step 1. The notes give the state at 5:09 PM EST. Read with `git ls-remote` & the REST API at 02:22 UTC on 2026-12-12, 9:22 PM EST:

| Repository | The notes | At inspection |
| :--- | :--- | :--- |
| zelon88/HRCloud3 | `master` at `45847f0`, no tags, v1.1.4 not pushed | The same |
| zelon88/HRProprietary | `main` at `5c3eb01`, tags `v5.0.1` & `v5.1.1` | The same |
| zelon88/HRConvert2 | `master` at `8c1df5a`, v4.4.5, newest tag `v4.4.4` | **Moved:** `master` at `c267812`, the merge of #183, v4.4.6. Newest tag still `v4.4.4` |
| zelon88/HRProtect, zelon88/ScanCore | `d650759`, `e943097` | The same |
| zelon88/Purple_Team | `main` at `f7b62d2`; #53 a draft at `1bf2cab`; no hold open | **Moved:** `main` at `0aa543c`. #52, #54, #55 & #56 merged: HRConvert2 v4.4.6's records, HOLD-0004 placed & released by correction, & SOP-004's *A freeze given in advance*. #53 unchanged. No hold open |

Neither move bears on this release. The drift step below uses HRConvert2 as it is now.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. HRCloud3 carries each canon gate byte for byte as TR-HRProprietary registers it at `5c3eb01`, CALIBRATED, but `hrconvert2-check.sh`, whose copy is T-HRCLOUD3-018.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 107 PHP files | Every check passed, 107 | ✓ |
| T-HRCLOUD3-018 `hrconvert2-check.sh`, HRCloud3's copy | Every check passed, 109 PHP files | Every check passed, 109 | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, canon's at `5c3eb01`, run on the release tree | 1 finding, `PIN  the contract pins Notes & Resources/Pipelines/Notes/pipelineConfig.php is not installed`, exit 1. The fault T-HRCLOUD3-018 corrects | The same, in #53's entry | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Passed: 761 warnings & 359 errors, & 767 documented | The same | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | 38 findings, the base's by name, only line numbers moved | The same 38 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 69 findings, 39 UNAUDITED & 30 OFFPOLICY | The same | ✓ |

- **The new year,** by libfaketime 0.9.10 inside the runner. At 2026-12-31 23:59:55, 2027-01-01 00:00:05 & 2027-01-02 12:00 the release tree gave the same 69, line for line, & no EXPIRED. The base gave 53 UNAUDITED at the first two & 69 at the third, 16 of them EXPIRED. So nothing HRCloud3 carries expires at the new year, as the notes say. MeshLab & PyMeshLab, which end on 01/01/2027, are in a record whose dependencies HRCloud3's manifest does not declare, so `--check` does not judge them. NCR-0016 item 4.
- **`--build --pins`,** the Engine's own command, run on a copy installed in T-HRPROPRIETARY-009's memory after `--config --repair`: `28 pin(s). 26 match, 0 would change, 0 cannot be built, 1 not shipped & 1 are set by hand.` The App Core is 5.1.4ur & Notes 1.0.0, each OK. It is no registered tool, so it is a reading. T-HRPROPRIETARY-001's `pins` check, which passed, is the counted one, & T-HRCLOUD3-018's twin of it caught a planted pin below.

## Suites, as re-run by the Inspector

Through T-HRCLOUD3-007, `run-suites.sh`, from the release tree. It runs each suite by its registered command, test_install & test_hrcloud3 inside T-HRPROPRIETARY-009, `contained-install.sh`, & every other inside T-HRPROPRIETARY-008. All 21 ran whole in 2 minutes 16 seconds, & it exited 0.

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRCLOUD3-001 test_hrcloud3, v1.1.4's copy | 285 | Pass | ✓ |
| T-HRCLOUD3-016 test_apps, new | 80 | Pass | ✓ |
| T-HRCLOUD3-002 test_administration | 60 | Pass | ✓ |
| T-HRCLOUD3-003 test_storage | 255 | Pass | ✓ |
| T-HRCLOUD3-004 test_encryption | 115 | Pass | ✓ |
| T-HRCLOUD3-005 test_userkeys, v1.1.4's copy | 65 | Pass | ✓ |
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

**2,501 checks, every one passed,** as the Evidence says. In the planter's copy, once every fault was put back, T-HRCLOUD3-007 ran all 21 again with the same counts & exited 0. test_apps ends `apps: 80 checks, …` where every other suite names its file, as `test_hrcloud3: …`. That is cosmetic, & the runner & the planter read it.

## The browser check & the pages

T-HRCLOUD3-010 ran T-HRCLOUD3-008 inside T-HRCLOUD3-009, from the release tree, in Google Chrome for Testing 158.0.8127.107 in its new headless mode, driven by Playwright 1.63.0 for Python. The Evidence ran Chrome for Testing 153.0.8010.12. Each run printed `browser 158.0.8127.107, run from /usr/bin/google-chrome` before its count.

| Mode | Checks | Problems | Matches Evidence |
| :--- | ---: | ---: | :---: |
| none | 238 | 0 | ✓ |
| install | 242 | 0 | ✓ |
| user | 271 | 0 | ✓ |
| choice | 300 | 0 | ✓ |
| compress | 254 | 0 | ✓ |
| mark | 238 | 0 | ✓ |

- The six modes took 9 minutes 51 seconds, & `run-browsers.sh` exited 0.
- **vnu,** T-HRCLOUD3-011, vnu 20.6.30 & Java 21: `vnu read 346 page(s), & exited 0.`, as the Evidence says.
- **The found steps,** which raced in v1.1.3. Mode install was run three times & mode user five, once with a planted fault in the Storage Core's write action, which they do not reach. Every found step passed, & no run printed a `pageerror` or an `exception` line.
- The framing step read the sign in page's `net::ERR_BLOCKED_BY_RESPONSE` & two console lines, one naming `frame-ancestors 'self'` & one `frame-ancestors 'none'`.
- In mode none Notes's steps saw what the brief claims: the frame sandboxed to its scripts alone; Notes a page of no site that cannot read the page around it or the key; `fetch` refused, even to this site; a folder above its own, a name that climbs & an operation that is not one refused; its page opened in a tab of its own refused 403; & its frame kept from leaving for another site.

## Planted faults

By T-HRCLOUD3-012, `plant.py`, in a scratch copy of the release tree, with `HRC3_OLD_TREE` naming the base where a list plants in the upgrade test, & the browser faults in Chrome for Testing 158.0.8127.107.

- **`planter-check.json`:** P113-01 `SURVIVED`, P113-02 `KILLED ELSEWHERE`, P113-03 `CAUGHT`, P113-04 `NOT PLANTED` & P113-05 `KILLED`, each as its `Why` says, then `5 declared, 4 planted. 1 as declared: …` & exit `1`, as the Evidence says.
- **`v1.1.4.json`:** all 27 as declared: 24 faults each `KILLED` by the check it names, & C114-01 to C114-03 `SURVIVED`. As the Evidence says.
  - The workspace restarted while F114-14 ran, & the first run stopped there, with F114-01 to F114-13, C114-01 & C114-02 as declared. Only HRC3-Apps.js differed from the tree in its copy, & it was put back from the release archive, & the copy then matched the release tree file for file, as git tree `c0f9fba`. F114-14 to F114-24 & C114-03 were run again by the planter: `12 declared, 12 planted. 12 as declared: 11 killed by the check named, 1 controls survived. 0 not as declared.`, exit `0`.
  - test_userkeys caught F114-01, 03 & 04, test_administration F114-02, test_install F114-05, the upgrade test F114-06 to 08, test_apps F114-09 to 13 & 20, test_hrcloud3 F114-15 to 18 & 24, & the browser check F114-14, 19, 21 & 22 in mode none & F114-23 in mode user, each by the check named.
- **`v1.1.3.json`, but F113-29,** whose upgrade test begins at v1.1.2: `28 declared, 28 planted. 27 as declared: 25 killed by the check named, 2 controls survived. 1 not as declared.`, & exit `1`, as the Evidence says.
  - F113-01 to 08 failed test_administration's named checks, F113-10 test_hrcloud3's, F113-11 to 14 test_pages', F113-15 test_userkeys', F113-20 to 28 & 31 the browser check's in their modes, & F113-30 vnu over mode none's pages. Both controls survived.
  - F113-32, both of the Engine's framing headers taken out, is the one not as declared: the browser check passed it, 238 with no problem. Its framing step read the blocked response & one console line, naming `frame-ancestors 'none'`, the policy v1.1.4 adds. So the step still sees the frame refused, as it should, & `v1.1.4.json` declares the same fault as F114-24 for test_hrcloud3, which caught it.
- **The Inspector's own faults,** in a list of the Inspector's, kept outside the tree & not registered, so these are readings beside the declared lists:

| Fault | Planted | Tool | Seen |
| :--- | :--- | :--- | :--- |
| I114-01 | The App Core's frame gate reads `Sec-Fetch-Dest` alone, & not `Sec-Fetch-Site` | test_apps | `KILLED`: `FAIL  an app's page asked for into a frame of another site is refused, 403, in a sentence in a sandbox  [200 …` |
| I114-02 | `writeStorageFileOver()` writes over a file sealed with a key its user cannot open now, as ABOUT_APPS.txt says it never does | test_hrcloud3, test_storage & the browser check in mode user | `SURVIVED` in each: 285, 255 & 271 passed. Planted by hand, all 21 suites passed it through T-HRCLOUD3-007, 2,501. Finding 4 |
| I114-03 | A write over a file is never held to the user's quota | test_hrcloud3 | `SURVIVED`: 285 passed. Planted by hand, all 21 suites passed it, 2,501. Finding 4 |
| I114-04 | The app page is sent no `frame-src 'self'` | The browser check in mode none, & test_hrcloud3 | `KILLED` by each: `FAILED  apps-escape  Notes cannot send its frame to another site, …`, & `FAIL  & is sent a policy that keeps its frames on this site, …` |
| I114-05 | `signOut()` as v1.1.3 had it, word for word | The browser check in mode none | `KILLED`: `FAILED  signout  signing out waits while a trade of its key is under way, & sends nothing` |
| I114-06 | `frame-ancestors 'none'` sent in place of the Engine's framing policy, not beside it | test_hrcloud3 | Caught: `FAIL  every page is sent with a policy that keeps it out of a frame of a page of another site, beside its opener policy, …`, a check other than the one the Inspector guessed |

Once the last list ended, the planter's copy matched the release tree file for file, as git tree `c0f9fba`, & so did the Inspector's hand copy once each fault planted by hand was put back.

## Upgrade from v1.1.3

T-HRCLOUD3-015, from the base, the `git -c tar.umask=022 archive` of `45847f0`, to the release tree, inside T-HRPROPRIETARY-009: **13 of 13**, as the Evidence says, & 13 of 13 again in the planter's copy once every fault was put back.
- It installs v1.1.3 with Drive at the user level & Vault at the install level, compressing. alice uploads to both, makes a recovery key & keeps green, & root disables victor while he is signed in.
- v1.1.4 is unpacked into Application, & `--config --repair` & `-fp` run, as README.md says. config.php stays v1.1.1 & adds nothing. `-v` finds nothing failed, & names the Engine 5.1.4ur, the Setup & Environment Cores 5.1.2, the Authentication, Storage & App Cores 5.1.4ur & Notes. The Engine's own record approves Bubblewrap & Tar to 01/01/2028.
- alice's sign in from v1.1.3 is traded, & her pages are still green. victor, enabled by v1.1.4, signs in anew, & the sign in he held before v1.1.3 disabled him revives nothing. alice reads every file as it was.
- F114-06 to 08 each failed its named check, & C114-02 passed 13, through the planter, as above.

## Calibration under SOP-007

Each tool #53 moves or adds, PENDING, by its registered command, in the release tree or a scratch copy of it. Each passed the tested tree, failed on faults it exists to catch, & passed again with the file put back. Each failure names its check & what it saw, so a less capable model can act on it. Each is recorded in its TR-HRCloud3 entry, with its blob, in this pull request.

| Tool | Blob | Passed | Failed on | Passed again |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 test_hrcloud3, v1.1.4's copy | `4e310b3` | 285 | F114-15 to 18 & 24, each its named check, & the Inspector's I114-04 & I114-06. F113-10 too | 285 |
| T-HRCLOUD3-005 test_userkeys, v1.1.4's copy | `c22974f` | 65 | F114-01, 03 & 04, & F113-15, each its named check. C114-01 passed 65 | 65 |
| T-HRCLOUD3-008 the browser check, v1.1.4's `browsercheck.py` | `b6ede11`, with `6ab6504` & `0953513` | All six modes, in Chrome for Testing 158.0.8127.107 | F114-14, 19, 21 & 22 in mode none, F114-23 in mode user, the Inspector's I114-04 & I114-05 in mode none, & F113-20 to 28 & 31 in their modes. C113-02 passed 238 | none 238 & user 271 |
| T-HRCLOUD3-015 the upgrade test, v1.1.4's copy | `f50eb2c` | 13 | F114-06 to 08, each its named check. C114-02 passed 13 | 13 |
| T-HRCLOUD3-016 test_apps | `ca0321c` | 80 | F114-09 to 13 & 20, each its named check, & the Inspector's I114-01. C114-03 passed 80 | 80 |
| T-HRCLOUD3-017 `v1.1.4.json` | `c2083ec` | All three controls survived | All 24 faults killed by the check named | — |
| T-HRCLOUD3-018 `hrconvert2-check.sh`, HRCloud3's copy | `66acf50` | Every check, 109 PHP files, exit 0 | `PIN  the contract pins Fake & Resources/Pipelines/Fake/pipelineConfig.php is not installed` with `$EngineAcceptedPipelines = array('Fake' => 'v1.0.0');` on its one line, & `PIN  AppCore is pinned at 5.1.3ur & appCore.php declares 5.1.4ur` with the App Core's pin moved, each exit 1. Its twin, T-HRPROPRIETARY-001, gave the second the same words | Every check, exit 0 |

**All seven are CALIBRATED on 2026-12-11, & expire 2027-01-01.** The browser check was calibrated in Chrome for Testing 158.0.8127.107, a major version past the 153 its *Can fail* lines name. T-HRCLOUD3-002, 003, 004, 006, 007 & 009 to 014 are byte for byte the blobs calibrated for v1.1.3, so their calibrations stand.

## Traceability

- **Every file is accounted for.** Each of the 82 is in CHANGED.txt, NEW or CHANGED as it is, with what changed & the rule behind its stamp. The 27 pipelines' records, `bisect.sh`, the Setup & Environment Cores, the Authentication Manager, the config template, test_install, test_starter, ABOUT_NETWORK_ISOLATION.txt, DEVELOPMENT_NOTES.txt & ENGINE_CHANGELOG.txt are canon v5.1.4's byte for byte, as CHANGED.txt says.
- **Every CHANGELOG line matches a change.** Read against the diff, each of the entry's 28 lines describes code or a tool that is there. The appearance warning's line names ERROR_DESCRIPTIONS.txt's corrected description. The entry names no document but by what it holds, as earlier entries do, & CHANGED.txt explains each.
- **Stamps.** Every file of HRCloud3's own that changed is v1.1.4: `cloudCore.php`, `versionInfo.php`, the contract, the Default interface's nine changed files & two new ones, the language pack, README.md's account, the CHANGELOG, CREATING_INTERFACES.txt, the reconciliation record, test_hrcloud3, `browsercheck.py`, `upgrade-cli.php` & `v1.1.4.json`'s Release. Notes is v1.0.0 in `app.json`, `notes.js`, `notes.html` & `notes.css`, a new app's first. Under rule 6 the Engine's changed files take the kit's number, v5.1.4ur: `engine.php`, `appCore.php`, `storageCore.php`, `authenticationCore.php`, ABOUT_APPS.txt, ABOUT_STORAGE.txt, ABOUT_COMMAND_LINE_ARGUMENTS.txt, DEPENDENCY_APPROVALS.txt, test_userkeys, test_apps & `hrconvert2-check.sh`. ABOUT_COMPONENTS.txt, ABOUT_ENGINE_CONTRACT.txt & ERROR_DESCRIPTIONS.txt keep their own number with `ur`, v3.8.8ur, v3.8.9ur & v3.9.7ur. Every stamp is the one the notes' table names with its rule.
- **Rule 6 is read two ways in this tree,** as the notes say. They take the Owner's line of 4:37 PM, "Ok lets get it ready for final inspection. Proceed as you see fit.", which came after decision 2 named both readings, as leaving each as built. NCR-0019 item 3 is still the Owner's, & the release pull request's checklist asks him to name his call. ABOUT_COMMAND_LINE_ARGUMENTS.txt was v3.7.8ur at v1.1.3, on its own number, & takes the kit's now because v1.1.4 took canon v5.1.4's copy & put HRCloud3's lines back, which the reconciliation record says.
- **Pins.** `$RequiredEngineVersion`, `$RequiredAuthenticationCoreVersion` & `$RequiredStorageCoreVersion` moved to v5.1.4ur with their files, `$RequiredSetupCoreVersion` to v5.1.2, & new `$RequiredAppCoreVersion` is v5.1.4ur. `engine.php` pins the Authentication Manager at v5.1.1 & the Environment Core at v5.1.2, canon's. `$RequiredInterfaceVersion` & `$RequiredLanguageVersion` are v1.1.4, & `$EngineAcceptedApps` pins Notes at v1.0.0, which its manifest reports. Every pin matches the version its file declares. config.php's minimum stays v1.1.1, because no required setting was added. The suites, the upgrade test & `-v` read versions from the tree.
- **The reconciliation record against the Engine's diff with canon v5.1.4.** Its new APPS entry names everything the diff shows of apps: the new core, its three functions an application calls, the three in `engine.php` & the `answerEngineRequest()` call, `-v`'s row & section, both pin readers, & the Storage Core's action, field & two functions. It gives the reason, & the effect on the reference application, & says no function's arguments or returns changed, which the diff bears out. Its RECONCILED IN CANON v5.1.1 entry, its stamping & baseline paragraphs, its DOCUMENTS & TESTS lines & its STILL TO PROPOSE items cover the rest. The baseline it gives, each of canon v5.1.4's stamps, is canon's at `5c3eb01`, read file by file.
- **The three documents.** CHANGELOG & reconciliation record in the archive, status notes received, & a security brief, as SOP-005 asks of a change to a security control.

## Drift

`TOOLS/drift_check.py`, from Purple_Team `0aa543c`, with the release tree as `HRCloud3` beside fresh clones of HRProprietary `5c3eb01`, HRConvert2 `c267812`, HRProtect `d650759` & ScanCore `e943097`, gave **0 failures**, exit 0. It printed three UNRECON lines: HRCloud3's `hrconvert2-check.sh`, v5.1.4ur, which the reconciliation record declares & T-HRCLOUD3-018 registers, & HRProtect's two, declared & not this release's. Every `.github/SECURITY.md` link passed. `drift_check.py` is registered nowhere (NCR-0015), so this is a reading.

The manifest does not reach the Engine, so the Engine was compared with canon v5.1.4 directly. Seven files differ, as the notes say:
- `encryptionCore.php`, `pageCore.php` & `depends.php` are v1.1.3's byte for byte, & canon did not change them from v5.1.0 to v5.1.4.
- For the other four, canon's own changes from v5.1.0 to v5.1.4 were merged by `git merge-file` into v1.1.3's copy, & the result held against v1.1.4's:
  - `storageCore.php` differs by the write action & its stamp alone;
  - `engine.php` by its stamp, the Authentication Manager's pin, which is canon's, & apps;
  - `authenticationCore.php` by its stamp & by comments on the framing policy, which are canon's v5.1.1 words;
  - the Authentication Manager, the Setup & Environment Cores & the config template are canon's byte for byte, & HRCloud3's own change to the Manager in v1.1.2 is code for code what canon took at v5.1.1.
- The Kernel & the Pipelines are canon's byte for byte.
- Of the documents both carry, every line canon added from v5.1.0 to v5.1.4 is in HRCloud3's copy: ABOUT_COMMAND_LINE_ARGUMENTS.txt 4, ERROR_DESCRIPTIONS.txt 6, DEPENDENCY_APPROVALS.txt 104 & ABOUT_NETWORK_ISOLATION.txt 7, & test_userkeys 42, of which 40 are not blank, the notes' count. SECURITY.md, SECURITY.txt & Tests/README.txt are HRCloud3's own, as the notes say.

No drift is undeclared.

## Embargo read

Read against the Owner's private list of open embargoes, given in this chat when asked: the status notes & the brief whole, CHANGED.txt, the CHANGELOG entry, every changed & new document, & every added line of code. In the Inspector's reading, nothing the release adds identifies any open embargo. This record names no open embargo, & does not give their count.

The notes end with a section marked private under SOP-002. It was weighed, & nothing in it changes this decision. This record names none of it, as the hand-off asks.

## Diff read

**Read whole, every line:** `appCore.php`; `HRC3-Apps.js`; `appGui.php`; Notes's `app.json`, `notes.html`, `icon.svg` & the parts of `notes.js` that take & send messages or write to the page; ABOUT_APPS.txt; & every changed line of `engine.php`, `storageCore.php`, `cloudCore.php`, the contract, `versionInfo.php`, `launcherGui.php`, `header.php`, `footer.php`, `taskbar.php`, the language pack, the stylesheet, `HRC3-SignIn.js`, `HRC3-Files.js`, `HRC3-Functions.js`, `hrconvert2-check.sh`, test_userkeys against canon's, the CHANGELOG, the reconciliation record, CREATING_INTERFACES.txt, README.md, ERROR_DESCRIPTIONS.txt, ABOUT_STORAGE.txt, ABOUT_COMPONENTS.txt, ABOUT_ENGINE_CONTRACT.txt & ABOUT_COMMAND_LINE_ARGUMENTS.txt.

**Read in part:** `browsercheck.py`'s new loopback server, its route & its fix for finding 13; the new checks of test_apps' Parts 8 & 9 & test_hrcloud3's Part 16; `upgrade-cli.php`'s header & checks; `v1.1.4.json` whole; & Tests/README.txt's v1.1.4 run record.

Canon's `CODING_CONVENTIONS.txt`, v3.7.8 at `5c3eb01`, was read in full first, as the Project asks.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* The new interface components read `$PageData` & draw. Neither the App Core nor the write action holds markup.
- *Convention 7.* Every new function sits among the functions, before any logic.
- *Convention 8.* `listAppFiles()`, `readAppManifest()`, `answerAppFileRequest()` & `writeStorageFileOver()` run past 35 lines, & each returns a sanity check.
- *Conventions 9 & 10.* Each returned check is consumed. `verifyApp()` refuses an app whose list or manifest is not judged, & warns. `answerAppWhenAsked()` warns where a file was not sent whole. `writeStorageFile()` answers `upload-failed` where `writeStorageFileOver()`'s check fails, & logs nothing. Finding 5.
- *Convention 18.* No cookie, no browser storage, no database & no request to another site. Notes keeps everything through the page, & its policy connects to nothing. `Cross-Origin-Resource-Policy: cross-origin` lets another site load an app's files, which the Owner settled as decision 1, & is no connection of HRCloud3's.
- *Convention 21.* `App` is read through `sanitize()` & `AppFile` through `sanitizePath()`, & each is refused where sanitizing changed it, then held to a name or a path an app may hold. `StorageWriteMode` is read through `storageInput()`. `REQUEST_METHOD` & `Sec-Fetch-*` are read raw, & only compared with fixed words.
- *Convention 22, `escapeshellarg()`, `quickDie()`, version comparison & the BOM.* No command, halt or comparison is added to product code. No PHP, script, style, page or JSON file in the tree starts with a BOM.

**The App Core, against the brief:**
- **Accepted by name & version.** An app is read only where the contract names it, & its manifest's Version must be the pin exactly. Its folder, & every name in it, is looked at with `lstat`. A link, a file of another kind or a name outside the rules refuses the app whole, & so do more than 256 files or 64 MiB. Its manifest is read without running anything, & must name each of its nine keys once & nothing else.
- **What is sent.** A file is sent only where `listAppFiles()` found it, through a handle whose `dev` & `ino` match the path's `lstat`, so a file put in its place since is answered 404. A page is sent only where `Sec-Fetch-Dest` is `iframe` & `Sec-Fetch-Site` is `same-origin`, & 403 otherwise, a browser that sends neither included. Every answer is sent `nosniff`, `no-store`, `Referrer-Policy: no-referrer` & a sandbox policy beside the Engine's framing policy, & every refusal is plain text in the stricter of the two policies.
- **The frame.** The app page frames the app with `sandbox='allow-scripts'`, & the app's own policy sandboxes it again, so it is a page of no site. The app page is sent `frame-src 'self'`, & draws no frame where that could not be sent. Every page HRCloud3 draws is sent `frame-ancestors 'none'`, so a frame cannot show one, the app's frame included.
- **The page's half.** `HRC3-Apps.js` reads a message only where `event.source` is the frame's window & `event.origin` is `null`, & answers that window alone. It puts `Apps/<name>` before every folder an app names, checks every name as the Storage Core does, & never hands the app a key. At most 32 messages wait before it starts, & at most 8 storage actions run at once.
- **The write action.** Personal libraries alone, one file, new or over, never moved by the account's rules. A write over is whole in the space's incoming folder, encrypted as an upload is, & renamed over the file only where its name still names a file. A file that is locked or cannot be read is not written over. Finding 4 is about what holds that.

**The sign in fixes:**
- `signOut()` waits for a trade under way, then signs out the key the tab holds, & begins no trade for ten seconds after. I114-05, v1.1.3's `signOut()` word for word, fails the browser check's step, so the step tells the two apart.
- `changeKeys()` sends an account action once a trade under way is done, & counts it, so no trade begins until it is answered. F114-23 shows the step catching it.
- **Recorded, not a finding:** the sign out holds trades off for ten seconds, & its own request may wait thirty. A sign out the server holds past ten seconds could meet a trade begun after it. That needs the server to answer the trade first, though it was sent later, so it is far narrower than the race v1.1.4 closes. Holding trades until the sign out is answered, as `changeKeys()` does, would close it. For the HRCloud3 chat to weigh.

**Recorded, not findings:**
- README.md says an app's folder is one where "your quota, encryption & the trash hold for it as for anything of yours". A note deleted goes to the trash. A note written over does not, & ABOUT_APPS.txt says so plainly: "what was there is gone, as it is when an editor saves."
- ERROR_DESCRIPTIONS.txt documents each new warning, & the message checker holds each to its call.
- The two new guard pages are the Build folder's own, byte for byte.

## Open items

- **NCR-0009: met for HRCloud3.** v1.1.4 carries canon's `bisect.sh` & ABOUT_NETWORK_ISOLATION.txt byte for byte, so the citations lead to the tool. Dated note on NCR-0009.
- **NCR-0010: HRCloud3's part stays met.** v1.1.4's three new tools & four changed ones are registered by #53, opened with the delivery, & each is calibrated here. Dated note on NCR-0010.
- **NCR-0014: open for HRCloud3 still.** v1.1.4 carries canon v5.1.4's test_userkeys, whose Part 11 holds disable & enable & not a new password. With the Generation increment taken out of the password branch of `changeAccountByAdministrator()`, test_userkeys passed 65 of 65, test_administration 60 of 60 & test_hrcloud3 285 of 285. The correction is canon's. Dated note on NCR-0014.
- **NCR-0016 item 4:** latent & unchanged. HRCloud3 accepts no pipeline, & apps are not pipelines & declare no dependency.
- **NCR-0019: items 1, 2 & 4 were seen working,** but for finding 3. #53 came with the delivery & names its SHA-256 & each blob. Each browser run names its browser, & the entry names the build & mode. The framing step judges what the browser reports. Item 3 is the Owner's still. Dated note on NCR-0019.
- **NCR-0020:** item 2's race in HRCloud3's found steps, REL-HRCloud3-v1.1.3 finding 13, is corrected, & the Evidence names the mode, headless. Item 5: HRCloud3 still stamps its changed copies of the Engine's documents `ur`. Dated note on NCR-0020.
- **NCR-0021: seen working for HRCloud3.** The notes open with where things stand, held against the repositories above. Every canon tool HRCloud3 carries is TR-HRProprietary's copy at `5c3eb01`. HRCloud3 has no tag, & none is planned. Dated note on NCR-0021.
- **CAPA-0001:** HRCloud3's pages are sent `frame-ancestors 'none'` beside the Engine's two headers. test_hrcloud3 checks all three, & caught F114-24, both of the Engine's out. With F113-32's fault the browser's framing step now passes, as it should, because the page is still refused. The browser probe so shows that a frame is refused, & test_hrcloud3 & test_userkeys that the Engine's headers are sent. Item 4's second layer is not in HRCloud3. Dated note on CAPA-0001.
- **CAPA-0002 item 4,** which the notes leave to the Inspector. v1.1.4 fixes a sign out that left a tab signed in. The fix is in a page's script, which the upgrade test, PHP with no browser, cannot run. F114-21, & the Inspector's I114-05, which is v1.1.3's `signOut()` word for word, each fail the browser check's sign out step, so the old behaviour is seen to fail the control, which is SOP-003 step 6's verification. It is not an upgrade test, as item 4 words it, & no upgrade test could be one. For the Quality Manager, as item 4's wording. Dated note on CAPA-0002.
- **NCR-0004** does not affect HRCloud3, whose branch is `master`. **NCR-0012:** `hrconvert2-approvals.py` was run with `--check` alone. **R-001:** HRCloud3's approvals no longer lapse at the new year. **WO-0003:** HRCloud3 takes canon's renewals byte for byte, & adds no approval. Its own PHP Sodium & PHP Zlib stay NOT YET AUDITED.
- **New NCR-0023:** the write action's refusal of a locked file, & its quota, are held by no suite. Finding 4.
- **Holds:** none open, before or after this inspection.

**REL-HRCloud3-v1.1.3's findings the hand-off names:**

| # | Now |
| :---: | :--- |
| 4, the freeze | **Corrected.** The notes record "After this round you can go straight into testing.", 12/11/2026 at 12:13 EST, word for word, as a freeze the Owner gave in advance, & testing began on that round. SOP-004 names such an instruction a freeze from #56, merged at 19:06 the same day. The defects testing found were fixed inside the design, & the one value that changed, the app files' resource policy, was put to the Owner as decision 1. |
| 6, the stamps' rule | **Corrected in form.** Each stamp names its rule, & the two readings of rule 6 name the Owner's line. Which reading stands is the Owner's, NCR-0019 item 3. |
| 10, a failed write | **Corrected,** as the Owner chose on 12/10/2026. ERROR_DESCRIPTIONS.txt's appearance warning now says a write a full disk ends part way leaves a record the Engine cannot read, & the reconciliation record proposes the fix to canon, under STILL TO PROPOSE. The v1.1.3 brief in the Project now says the same, in a new residual risk 5. |
| 12, the drop-in not received | **Not corrected.** The notes say both archives were handed over, & only the complete one was received. Finding 1. |
| 13, the found steps' race | **Corrected.** The found steps wait for the Files page's title & its note before they read it. In three runs of mode install & five of mode user, every found step passed, & none printed a `pageerror` or an `exception` line. |

## Tag-to-tag upgrade, step 8

Skipped. The Owner plans no tag for v1.1.4, & HRCloud3 has none. The upgrade test from v1.1.3 ran as above.

## Claim clearances, step 9

CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRCloud3, so this release re-confirms none & lapses none.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The drop-in & REMOVE.txt were not received,** though the hand-off lists them & the notes say both archives were handed over this time. REL-HRCloud3-v1.1.3 finding 12 again. What was inspected is identified by the complete archive's SHA-256 & by its tree: over `45847f0` it is exactly the 82 files CHANGED.txt names, & git tree `c0f9fba633178dc14d7f727aa194269b3172160c`. Check the release pull request's tree against it before the merge, as HOLD-0003's release asked for v1.1.3. | Minor | No |
| 2 | **CHANGED.txt says `v1.1.4.json` holds "23 faults & 3 controls".** It holds 24 & 3: F114-24 was added after partial 11, & the notes, the brief, #53 & Tests/README.txt say 24. CHANGED.txt is a hand-off document, & nothing published carries the count. | Minor | No |
| 3 | **The browser & vnu counts behind #53's entries were read on partial 11's tree, not on the drop-in the entries name.** SOP-007 *From a checkout* asks that an entry's counts come from the drop-in it names. The four files that differ are ones neither tool reads, & the notes say so. Re-run here on the tree named, every count is the same. | Minor | No |
| 4 | **Two of the write action's promises are held by no suite.** ABOUT_APPS.txt & the brief say a write never goes over a file locked to its user, & that its quota is held to how much more it takes. With the first refusal taken out, I114-02, all 21 suites & the browser check in mode user passed. With the quota never consulted, I114-03, all 21 suites passed. The code keeps both today, as read. A regression would go unseen, as NCR-0014's did. New NCR-0023. | Minor | No |
| 5 | **Convention 10.** `writeStorageFile()` answers `upload-failed` where `writeStorageFileOver()`'s sanity check fails, & logs nothing, though the failure changes what the page is told. The check can fail only if the function's own bookkeeping is wrong, so it costs nothing today. | Minor | No |

## Decision

**PASS.** The archive is what its notes say it is.
- Over `45847f0` it changes 68 files & adds 14, exactly the 82 CHANGED.txt names, & committed it is git tree `c0f9fba`.
- Every gate gives the Evidence's result, & all 2,501 suite checks pass. In a current Chrome the browser check passes all six modes with the Evidence's counts, vnu finds no error, the upgrade from v1.1.3 passes, & every declared fault comes out as the Evidence says.
- Every tool the Evidence rests on is registered, by #53 or before it, & each of the seven PENDING ones is calibrated here.
- The Engine's changes are each in the reconciliation record, & no drift is undeclared. The App Core, the write action, the frame policy & the sign in fixes do what the brief says, & the Inspector's own faults in the App Core's gate, the frame policies & the sign out were each caught.
- Nothing the release adds identifies an open embargo, read against the Owner's private list.

What remains does not block. Findings 1 to 5 are minor. By finding 1, what was inspected is the tree, not the drop-in: check the release pull request's tree against `c0f9fba633178dc14d7f727aa194269b3172160c` before the merge. Finding 4 opens NCR-0023 for the HRCloud3 chat's next release. The register's entries reach `main` with #53, or with this record's pull request, which carries #53's two commits unchanged, & they take the commit at the push.
