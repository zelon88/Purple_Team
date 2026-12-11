# REL-HRCloud3-v1.1.3

**ID:** REL-HRCloud3-v1.1.3
**Product:** HRCloud3 v1.1.3: settings save as they change, each account keeps its appearance, a library's level is changed through a dialog, & the tools behind the Evidence are committed under NCR-0010
**Engine:** canon v5.1.0 with HRCloud3's kits, stamped v5.1.0ur. v1.1.3 changes the Authentication Core & the Page Core.
**Result:** HOLD, [HOLD-0003](../HOLDS/HOLD-0003.md)
**Inspected:** 2026-12-10
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
**Built by:** not stated. The status notes name no model, no effort & no number of sessions. Finding 3.
**Scope:** Major, by WI-003's table. v1.1.3 changes a security control: a new key-only action in the Authentication Core that writes the account record. So every step was done, & every suite was re-run, except step 8, which the Owner skipped because no tag is planned.
**Linked:** [HOLD-0003](../HOLDS/HOLD-0003.md), [NCR-0019](../NCR/NCR-0019.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0001](../NCR/NCR-0001.md), [NCR-0014](../NCR/NCR-0014.md), [CAPA-0001](../CAPA/CAPA-0001.md), [TR-HRCloud3](../../REGISTERS/TOOLS/TR-HRCloud3.md)

## Received

- `HRCloud3-v1.1.3-dropin.tar`, SHA-256 `531e88cd13ba863ff33c9179bb95ef7d597beed326900e34e400b617a1aa5976`, 2,324,480 bytes. 36 files, each mode 644, & 16 folders, each 755. No link, & nothing group or other writable.
- `HRCloud3-v1.1.3-CHANGED.txt`, SHA-256 `da0af387ef1c331e913802c8547487b151d54925f0438a8da3a22c40ee309afc`, which names each of the 36 files & what changed in it.
- The status notes, `HRCLOUD3_V113_STATUS.md`, SHA-256 `33eae42859c9911f60dca46b4edce001a57bc4f2a54340985786b20a53303784` as received, with Evidence. They carry no approval line. They record no design freeze, & name no model or effort. Findings 3 & 4.
- The security brief, `HRCLOUD3_V113_SECURITY_BRIEF.md`, SHA-256 `7cd9d4fe85fce28e33e3aeccbed75d6fc21f64805d00c31b149551bcbe823cb5`, as SOP-005 asks of a change to a security control. Its three suggested SOP checks are the Quality Manager's to weigh.
- The CHANGELOG entry & the Engine reconciliation record, both in the archive: `Documentation/CHANGELOG.txt`, COMMIT 12/10/2026, & `Documentation/ENGINE_RECONCILIATION_HRCLOUD3.txt` at v1.1.3.
- The stamps, as CHANGED.txt & the notes give them: every application file v1.1.3, & the Authentication Core & the Page Core v5.1.0ur. Neither names the rule behind a stamp. Finding 6.
- The tools:
  - TR-HRCloud3's five suites, PENDING. Calibrated below.
  - 14 of canon's suites, & canon's checkers & harnesses, which HRCloud3 carries byte for byte as TR-HRProprietary registers them at `6235cad`, CALIBRATED to 2027-01-01. The SHA-256 of each was compared.
  - 14 new files: 11 tools & 3 guard pages, each guard page byte for byte the Build folder's own. The 11 tools, & HRCloud3's changed copy of `test_pages-cli.php`, have no entry in any register, & no pull request registers them. The only open pull request is #25, HRConvert2's. Finding 1.
- The hand-off:
  - Base: HRCloud3 `master` at `8509e30`, which the drop-in names, & which was `master`'s head at inspection. The REMOVE list is empty.
  - Every step & every suite, because a security control changed.
  - Calibrate every PENDING tool the release relies on, & record any that cannot run here, & why.
  - Check NCR-0010's claimed fix, NCR-0001's write-up under GHSA-m3wr-pvgw-v8p9, & every other NCR, CAPA & hold naming HRCloud3.
  - Read the reconciliation record against the Engine's diff. Drift against canon is a finding only where it is undeclared.
  - Step 8: no tag is planned, so skip it. Step 9: confirm that no clearance names HRCloud3.
  - Ask the Owner privately about open embargoes before passing. The Owner gave the list privately, in this chat, when asked. No public record may identify an embargo on it.
  - Fix nothing.
- The base: `git -c tar.umask=022 archive` of `8509e30260a9616704eb33893600f8c0abafaac0`, SHA-256 `a4be91168b8dc3d02718ab5c104d2bc96312e26177dbf8e9c955ae02a026eece`, 338 files.
  - Over it the drop-in changes 22 files & adds 14, exactly its 36.
  - The tree holds 352 files, each 644, & 65 folders, each 755, as the notes say.

## Gates, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. HRCloud3 carries each gate byte for byte as canon registers it, so each is calibrated.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, both trees, 105 PHP files | Passes | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, both trees, 107 PHP files | Passes | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 1,110 warnings & errors, & 757 documented warnings each with a call that agrees: the base's 1,109 & 756, & the appearance warning | Passes | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | 38 findings, the base's by name. 22 of their line numbers in ERROR_DESCRIPTIONS.txt moved by five, the appearance warning's lines | The same 38 as v1.1.2 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 53 findings, the base's line for line | The same 53 | ✓ |

The Engine's own `--build --pins` was run on a copy in T-HRPROPRIETARY-009's memory, after `--config --repair`. It gave 26 pins: 24 match, 1 not shipped & 1 set by hand, with the Authentication Core & the Page Core at v5.1.0ur, as the notes say. It is the product's own command & no registered tool, so this is a reading. T-HRPROPRIETARY-001's `pins` check, which passed, is the counted one.

## Suites, as re-run by the Inspector

Each by its registered command, from the release tree, & run whole: test_hrcloud3 inside T-HRPROPRIETARY-009, & every other inside T-HRPROPRIETARY-008.

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRCLOUD3-001 test_hrcloud3 | 271 | Pass | ✓ |
| T-HRCLOUD3-002 test_administration | 60 | Pass | ✓ |
| T-HRCLOUD3-003 test_storage | 255 | Pass | ✓, in "every other suite" |
| T-HRCLOUD3-004 test_encryption | 115 | Pass | ✓, in "every other suite" |
| T-HRCLOUD3-005 test_userkeys | 60 | Pass | ✓ |
| test_pages, HRCloud3's copy, registered nowhere | 67 | Pass, not counted | ✓ |
| T-HRPROPRIETARY-025 test_pages, canon's registered copy, against v1.1.3's Page Core | 54 | Pass | Not run by the team |
| T-HRPROPRIETARY-011 test_events | 440 | Pass | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170 | Pass | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass | ✓ |
| T-HRPROPRIETARY-016 test_install | 69 | Pass | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | Pass | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 | Pass | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 | Pass | ✓ |
| T-HRPROPRIETARY-021 test_depends | 94 | Pass | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 | Pass | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 | Pass | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | Pass | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 | Pass | ✓ |
| T-HRPROPRIETARY-019 test_starter | Not run | HRCloud3 carries no Starter, as the notes say | — |

Notes:

- **2,399 checks, every one passed,** as the Evidence says. test_storage, test_encryption & canon's 14 give the Evidence's 1,941 together. 2,332 of the 2,399 come from registered tools, & all of those but T-HRCLOUD3-001, 002 & 005's are byte for byte the copies their entries name.
- **test_pages.** v1.1.3's Part 9, 13 checks, is held only by HRCloud3's copy, which no entry covers. Canon's registered copy passes 54 of 54 against v1.1.3's Page Core, so the Page Core's v5.0.0 behaviour is intact by a counted tool.
- **The Evidence's own runs.** It names no tool by register ID, & ran the suites through `run-suites.sh`, which is registered nowhere. Finding 3.
- **On the base,** every suite passed with v1.1.2's counts, 50 for test_administration & 54 for test_pages, except T-HRCLOUD3-001. At its own registered commit it failed 2 of 263, because the repository's `.github` is published. Finding 7.

## Calibration under SOP-007

The five PENDING suites, in a scratch copy of the release tree, each by its registered command & run whole. Each fault was written into the file, the suite run, the file put back byte for byte & its SHA-256 compared, & the suite run again. Each is recorded in its TR-HRCloud3 entry.

| Tool | Fault planted | Seen with the fault | Put back |
| :--- | :--- | :--- | :--- |
| T-HRCLOUD3-001 test_hrcloud3, v1.1.3's copy | F113-10: `adoptAuthenticationIdentity()` names no appearance | 3 of 271 failed, the first `every page she is signed in to is drawn with them, whatever its request carries`. Exit 1 | 271, exit 0 |
| T-HRCLOUD3-002 test_administration, v1.1.3's copy | F113-01: a choice may hold dots & slashes | 4 of 60 failed, the first `an account keeps no choice where its record keeps none, keeps something that is no choice, or keeps no list of them`. Exit 1 | 60, exit 0 |
| T-HRCLOUD3-002, again | F113-05: a language that is no choice, sent beside a color that is one, is passed over | 5 of 60 failed, the first `a page that sends no choice, or one that is not a choice beside one that is, is appearance-invalid, & nothing of either is kept`. Exit 1 | 60, exit 0 |
| T-HRCLOUD3-003 test_storage | Its entry's fault: compression no longer refused to a library that keeps nothing encrypted | 1 of 255 failed, `a library's Compression is off, on or offered, offered by a personal library alone, & only where its files are encrypted, ...`. Exit 1 | 255, exit 0 |
| T-HRCLOUD3-004 test_encryption | Its entry's fault: every eighth chunk tried, not every sixteenth | 1 of 115 failed, `after four chunks in a row that do not shrink only every sixteenth is tried, ...`. Exit 1 | 115, exit 0 |
| T-HRCLOUD3-005 test_userkeys, v1.1.3's copy | Its entry's fault, & F113-15: `required` no value of `--Recovery Keys--` | 1 of 60 failed, `--Recovery Keys-- is read as offered, required or forbidden, & anything else is offered, ...`. Exit 1 | 60, exit 0 |

Each failure names its check & what it saw, so a less capable model can act on it. **All five are CALIBRATED on 2026-12-10, & expire 2027-01-01.** T-HRCLOUD3-001, 002 & 005 were calibrated on v1.1.3's copies, which their entries do not describe yet.

## Tools registered nowhere, as the Inspector ran them

Each was run from the release tree, or from a scratch copy of it, by the command its header gives. Under SOP-007 none of this counts until each tool has an entry. It is recorded so that a tool registered unchanged need not be run again, & so the product team sees what this workspace saw.

Chrome is Google Chrome for Testing 158.0.8127.107, driven by Playwright 1.63.0 for Python. vnu is 20.6.30, from html5validator 0.4.2, as the brief names it.

| Tool | Run | Seen |
| :--- | :--- | :--- |
| `Tests/run-suites.sh` | `sudo bash Documentation/Build/Tests/run-suites.sh <results>` | All 20 suites, 2,399 checks, each exit 0, & the runner exited 0. It runs test_install in `contained-install.sh`, where it gives 69 too. Through the planter, each suite fault below ended it with exit 1, & C113-01 with exit 0. |
| `Browser/run-browsers.sh`, `browsercheck.sh`, `browsercheck.py`, `shownames.php` & `contained-out.sh` | `sudo bash Documentation/Build/Browser/run-browsers.sh <results>`, all six modes | Each mode's count is the Evidence's: 206, 212, 240, 269, 224 & 206. In each, every check passed but the framing step, so each exited 1, where the Evidence has no problem in any mode. See *The browser check's framing step*. |
| `Browser/validate-pages.sh` | `bash Documentation/Build/Browser/validate-pages.sh <results>`, over the 308 pages those runs saved | No error, & exit 0, as the Evidence says. With F113-30 planted, vnu named `Element “div” not allowed as child of element “button”`, & it exited 1. Over the 46 pages of mode none drawn once the file was put back, no error, & exit 0. |
| `Faults/plant.py` with `planter-check.json` | `sudo python3 -I -B Documentation/Build/Faults/plant.py <copy> Documentation/Build/Faults/planter-check.json <results>` | P113-01 SURVIVED, P113-02 KILLED ELSEWHERE, P113-03 CAUGHT, P113-04 NOT PLANTED & P113-05 KILLED, as each one's Why says. It printed `5 declared, 4 planted.` & exited 1, as the Evidence says. |
| `Faults/plant.py` with `v1.1.3.json` | The same, with `HRC3_OLD_TREE` naming the base | 27 declared & 27 planted. 26 came out as declared: each of the 25 faults was killed by the check it names, & C113-01 survived. C113-02, the browser check's control, came out CAUGHT, failed by the framing step alone. The Evidence has all 27 as declared. Every file was put back byte for byte. |
| `Upgrade/upgrade-cli.php` | `sudo bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Upgrade/upgrade-cli.php <base> <release tree>` | 11 of 11 passed, as the Evidence says, from the base with its `.github`. Through the planter, F113-29 failed `once she keeps green, every page she is signed in to is green whatever it carries, ...`. Run again once the file was put back, 11 of 11. |
| HRCloud3's `Tests/test_pages-cli.php` | Its own command | 67 of 67. With F113-11 planted by hand, 3 of 67 failed, the first `each choice the account keeps is drawn with, in place of the request's`. Put back, 67. Through the planter, F113-11 to F113-14 each failed the check it names. |

No run removed anything, & each wrote only into its results folder, except that `plant.py` writes each fault into the copy it is handed & writes it back, as its header says. Finding 11.

## The browser check's framing step

The step frames the sign in page from a page of its own, & passes only where it finds a frame named `hrc3Framed` whose address begins `chrome-error:`. In this workspace's Chrome:

| Tree | The step's line | Mode none's last line |
| :--- | :--- | :--- |
| As released | `FAILED  framed  a page of another site that holds the sign in page in a frame is refused it: no frame` | `205 check(s) passed, 1 problem(s).` |
| Both headers taken out of `sendFramingPolicy()` | The same, ending `refused it: http://localhost/HRProprietary/HRCloud3/cloudCore.php` | `205 check(s) passed, 1 problem(s).` |

- **The release does refuse the frame.** The step's own record shows the page served, 200. The Inspector's own probe of the same Chrome framed a page from another origin through a route, as the step does:
  - with the two headers, Chrome gave `net::ERR_BLOCKED_BY_RESPONSE` & a console line naming `frame-ancestors`, & the frame had the name `''` & the address `''`;
  - without them the frame loaded, named, at the page's address.
- **So the step cannot see the refusal in this Chrome.** It reads a refused frame by how an older Chrome named one. It fails with the protection & without it, & its summary is the same either way.
- **The Chrome the builder saw pass is not known,** because the Evidence names no browser version. Finding 3.
- **The registered header checks hold the protection meanwhile.** test_administration's Part 9 & test_hrcloud3's each failed with the headers taken out, & passed with them put back. See the dated note on CAPA-0001.

## Traceability

- **Every file is accounted for.** Each of the 36 files is in CHANGED.txt with what changed. The CHANGELOG entry names every code change: both cores, the action & its fields, the settings page, both scripts, the language pack, the tools & the four suites. Its `-v1.1.3.` & interface lines cover the version files, & its line on what Show it now does covers the stylesheet. The guard pages come with the tools' folders. README.md, Tests/README.txt & the Engine's documents are documents, & the entry says they were documented.
- **Every CHANGELOG line matches a change.** Read against the diff, each line describes code that is there. One reads wider than the code, in context only: "No setting is disabled while it saves" follows the line on settings that save as they change, which none disables, while a library's level, which keeps a button, still disables its radio buttons while a change is in flight, as it did before.
- **Stamps.** Every application file whose content changed is v1.1.3: `cloudCore.php`, `Resources/versionInfo.php`, `settingsGui.php`, `HRC3-Functions.js`, `HRC3-SignIn.js`, `HRCloud3.css`, the language pack & `uiVersionInfo.php`. The Authentication Core stays v5.1.0ur, & the Page Core moves from v5.0.0 to v5.1.0ur, under rule 6. Finding 6.
- **Pins.** `$RequiredPageCoreVersion`, `$RequiredInterfaceVersion`, `$RequiredLanguageVersion` & the application's version moved with their files. `$RequiredAuthenticationCoreVersion` stays v5.1.0ur with its file. config.php's minimum stays v1.1.1, because no setting was added. The suites read versions from the tree.
- **The reconciliation record against the Engine's diff.** Its new section, *APPEARANCE KEPT IN AN ACCOUNT. NEW IN v1.1.3.*, names every change the diff shows in both cores: four new functions in the Authentication Core, changes to `authenticationInput()`, `answerAuthenticationAction()` & `adoptAuthenticationIdentity()`, two new functions in the Page Core, & changes to `choosePageColor()` & `preparePages()`, with the warning. It gives the reason, the effect on the reference application & how canon takes it, & says that no function's arguments or returns changed, which the diff bears out. It also records GHSA-m3wr-pvgw-v8p9 in full, the documents v1.1.3 changes, the new tools, & a proposal for an output folder in canon's `contained-install.sh`.
- **The three documents.** CHANGELOG & reconciliation record in the archive, status notes received, & a security brief.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRCloud3` beside fresh clones of HRProprietary `5c3eb01`, HRConvert2 `84bf094`, HRProtect `d650759` & ScanCore `e943097`, gave **0 failures**. HRCloud3's six shared tools are canon's byte for byte. Its two UNRECON lines are HRProtect's, declared, & not this release's. `drift_check.py` is registered nowhere (NCR-0015), so this is a reading.

The drift manifest does not reach the Engine, so the Engine was compared directly with canon v5.1.0, `1945c66`, which HRCloud3 carries:
- Seven Engine files differ: the Authentication, Encryption, Page & Storage Cores, the Authentication Manager, `depends.php` & `engine.php`. Each is in a section of the reconciliation record, v1.1.3's or an earlier one's.
- The Kernel & the Pipelines are canon's byte for byte.
- Of the Engine's documents, v1.1.3 changes ABOUT_AUTHENTICATION.txt, ABOUT_PAGES.txt & ERROR_DESCRIPTIONS.txt, & the record names all three.
- Canon has moved on to v5.1.4 since. HRCloud3 plans that sync as v1.1.4.

No drift is undeclared.

## Embargo read

Read against the Owner's private list of open embargoes: the status notes & the brief whole, CHANGED.txt, the CHANGELOG entry, every added line of the 22 changed files, & the 14 new files. In the Inspector's reading, nothing the release adds identifies any open embargo. The one advisory it names, GHSA-m3wr-pvgw-v8p9, is published. The archive also carries the whole of ERROR_DESCRIPTIONS.txt, whose lines but the appearance warning's are the base's byte for byte & already public.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line:** both cores, `cloudCore.php`, the two version files, `settingsGui.php`, `HRC3-Functions.js`, `HRC3-SignIn.js`, the stylesheet & the language pack. Also every changed line of the four suites & of the eight changed documents, & of these new files: `run-suites.sh`, `run-browsers.sh`, `validate-pages.sh`, `browsercheck.sh`, `plant.py`, both fault lists, & `contained-out.sh` against canon's `contained-install.sh`. `diff -ru` of the base & the release tree gives 104 hunks.

**Read in part:** `browsercheck.py`'s header, its answering of requests & its framing & level steps; `upgrade-cli.php`'s header & helpers; `shownames.php`'s header & its guard.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* The settings page holds markup & presentation alone, & neither core gains markup.
- *Convention 7.* Every new function sits among the functions, before any logic. The new PHP tools put their command-line guard first, as every suite does, & the checkers do not read `Documentation`.
- *Convention 8.* The new functions run 7 to 28 lines, & `preparePages()` 28. `answerAuthenticationAction()`, 112 lines, & `adoptAuthenticationIdentity()`, 68, were already longer than 35 in canon, & return no sanity check. v1.1.3 adds to both. Canon's, recorded.
- *Convention 18.* No cookie, no browser storage, & no request to another site. A choice is kept in the account, or in the page's own variables & the forms it posts.
- *Convention 21.* Each new field is read through `authenticationInput()`, sanitized & refused where sanitizing changed it. `authenticationFieldWasSent()` reads `$_POST` raw, but only to tell whether a field is there & not empty. It never uses, logs or keeps the value.
- *Convention 22, `escapeshellarg()`, `quickDie()`, version comparison & the BOM.* No command, halt or comparison is added to product code. No file in the tree starts with a BOM.

**The security change, against the brief:**
- **Write, read & use.** A choice must match `^[A-Za-z0-9_\-]{1,64}$` with the end anchored, & sanitizing must leave it as sent. `accountAppearance()` holds it to that again as it reads the record. `savedPageChoices()` holds it to the interface, language & color patterns. `preparePages()` asks for it only where it is offered: `SupportedInterfaces`, `SupportedLanguages` or `pageColorsOffered()`. Each list always names its base, so an empty list never means "all" for an interface or a language.
- **Refused whole.** The action is answered `appearance-invalid` where any field sent is not a choice, or none is, before the key is presented. `setAccountAppearance()` itself refuses a call that gives no usable choice, & keeps only the usable ones, so refusing a request whole is the action's.
- **A stolen key.** It is presented & not spent, as `setAccountFileLifetime()`'s is. The record is changed under its lock & read again there, & only `Appearance` is set. What can be chosen is what the administrator offers, so a key reaches nothing but its own account's look.
- **No cross-site request.** The key travels in the request body, & no cookie exists.
- **The ladders.** A saved choice stands on the request's rung, so `AllowUserSelectable*` still decides, & a saved interface that cannot be used is a warning, & the default follows. test_pages' Part 9 & test_hrcloud3's checks hold each of these.
- **A failed write.** The brief says such a record "is left as it was". Finding 10.

**The settings page & its scripts:**
- **One save in flight.** `keepOnChange()` keeps one save in flight per control, & sends the latest choice once it is answered. It never disables the control, & puts back the value the server keeps where a save is refused.
- **The level's dialog.** The level is chosen, & then changed with a button marked `aria-disabled`, never disabled, after a modal dialog that names what the change does, filled with `textContent`. Escape leaves its return value empty, Cancel sets it to `cancel`, & only `confirm` sends the change. Finding 9.
- **The sign in script.** `HRC3SignIn.go()` carries the page's choices only where the fields given do not name them. The server judges them as it judges any request's.

**Recorded, not findings:**
- README.md says the Apache configuration refuses `.github` & `.git` in the hosted location. The Setup Core writes a `<Directory>` block for each, so the claim holds.
- The new warning is documented in ERROR_DESCRIPTIONS.txt, & the message checker holds it to its call.
- `contained-out.sh` is canon's `contained-install.sh` line for line, with the out folder & its refusals added, as its header & the reconciliation record say.
- The two new PHP tools answer a web request with 404 before they run anything. The three new guard pages are the Build folder's own, byte for byte.

## Open items

- **NCR-0010: not fixed for HRCloud3.**
  - Items 1 & 3 are met in form: the runner, browser check, page validation, upgrade test & planter are in `Documentation/Build`, with two declared fault lists.
  - Item 2 is not: nothing is registered.
  - The browser check cannot pass in a current Chrome. Findings 1 & 2, & a dated note on NCR-0010.
- **NCR-0001: its write-up is in place for HRCloud3.**
  - The CHANGELOG has a new entry naming GHSA-m3wr-pvgw-v8p9, & v1.1.2's entry is unchanged.
  - ABOUT_AUTHENTICATION.txt's framing section & the reconciliation record give the full account, & README.md a short one. Each matches NCR-0001. Finding 8 is about wording alone.
- **NCR-0014: open for HRCloud3 too.** NCR-0014's fault survives all three of HRCloud3's suites that reach the Authentication Manager. Not v1.1.3's change. Dated note on NCR-0014.
- **CAPA-0001: HRCloud3's part of the verification was seen,** for the two header checks. Its browser probe is committed but unregistered, & cannot discriminate in a current Chrome. Dated note on CAPA-0001.
- **CAPA-0002:** item 4 asks for an upgrade test of each security fix. v1.1.3 fixes none, & its upgrade test is registered nowhere.
- **NCR-0009:** HRCloud3's ABOUT_NETWORK_ISOLATION.txt still cites `bisect.sh` at lines 172 & 177, & carries none. Canon has carried it since v5.1.3, & HRCloud3 takes it at its sync. Not v1.1.3's.
- **NCR-0016 item 4:** HRCloud3 still accepts no pipeline & declares none of their dependencies, so the gap stays latent. **R-001:** HRCloud3's approvals still lapse on 2027-01-02, & the notes plan v1.1.4's canon sync before then.
- **NCR-0002, NCR-0003 & NCR-0005** are closed. **NCR-0004** does not affect HRCloud3, whose branch is `master`. **NCR-0012:** `hrconvert2-approvals.py` was run with `--check` alone.
- **Holds:** none was open before HOLD-0003.

## Tag-to-tag upgrade, step 8

Skipped. The Owner plans no tag for v1.1.3. `upgrade-cli.php`, from v1.1.2 to v1.1.3, was run as a reading, below the tools registered nowhere.

## Claim clearances, step 9

CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRCloud3, so this release re-confirms none & lapses none.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The tools behind much of the Evidence are registered nowhere.** They give its planted faults, browser runs, page validation & upgrade test, & run its suites: the eleven v1.1.3 adds, & HRCloud3's changed copy of test_pages. No pull request registers them, though the hand-off expected one, & the notes leave it until after the push. Under SOP-007 their evidence does not count, & a release cannot pass on it. v1.1.3 changes the settings page & both of its scripts, so its browser & HTML evidence & its upgrade test rest on these tools alone. NCR-0010's item 2 is not met for HRCloud3. Systemic: NCR-0019 item 1. | Major | Yes, HOLD-0003 |
| 2 | **The browser check fails its framing step on the release tree in a current Chrome,** in all six modes, where the Evidence has no problem. The release refuses the frame, but the step cannot see it, & it fails with the protection & without it. So the tool committed for another chat to run cannot be calibrated there, & its result differs from the Evidence's. Systemic: NCR-0019 item 2. | Major | Yes, HOLD-0003 |
| 3 | **The Evidence falls short of SOP-005.** It names no model, effort or number of sessions, which WI-002 gathers. It names no tool by register ID & no registered command, since every suite ran through `run-suites.sh`. It gives 16 of its 20 suites as one count, 1,941, & it names no browser version. Every count was re-run here, & the registered ones count. | Minor | No |
| 4 | **The notes record no design freeze under SOP-004.** The Owner approved the plan before the build, which is not the freeze. The release pull request's checklist asks for one. | Minor | No |
| 5 | **The notes & the brief are out of date.** They put canon's 2026 renewals "three commits deep in the inspection queue", but canon v5.1.2 to v5.1.4 passed inspection & have been on `main`, at `5c3eb01`, since 2026-12-10. Correct them before the notes are published. | Minor | No |
| 6 | **The stamps' rule is not named.** The notes & CHANGED.txt name each stamp but not the rule that gave it, as SOP-005 rule 5 asks. The Page Core is v5.0.0 in canon v5.1.0, & takes v5.1.0ur, the kit's number, where ERROR_DESCRIPTIONS.txt keeps its own, v3.9.7ur. Rule 6 allows both. The Owner's call before the push, & a restamp is re-inspected for its version rows & pins. Systemic: NCR-0019 item 3. | Minor | No |
| 7 | **At its registered commit, `8509e30`, T-HRCLOUD3-001 fails 2 of 263,** because the repository's `.github` is published. The entry's count came from a workspace tree. Corrected by v1.1.3, whose copy installs without `.git` & `.github`, & whose README.md says to move both out of the web root. Systemic: NCR-0019 item 4. | Minor | No |
| 8 | **ABOUT_AUTHENTICATION.txt runs GHSA-m3wr-pvgw-v8p9's two attacks together.** The indented "sign the user in as somebody else." follows "keep the sign in alive." with nothing to mark a second item, & "the advisory was published" comes twice in the paragraph's last sentence. The facts match NCR-0001. Reword before the push. | Minor | No |
| 9 | **An unknown submitter confirms a change of level.** Where the browser reports none, the level dialog's form closes it as `confirm`. In a browser that has `<dialog>` but no `SubmitEvent.submitter`, such as Chromium before 81, Cancel would change the level. The browser check runs a current Chrome, where this cannot happen. The safe default is `cancel`. | Minor | No |
| 10 | **The brief overstates a failed write.** It says an account record that cannot be written "is left as it was". That holds where the record cannot be opened or read, as test_administration's stand-ins show. Canon's `saveAuthenticationRecord()` empties the record before it writes, so a write that fails part way leaves JSON the Engine cannot parse. Canon's, & every account change shares it, but v1.1.3 writes the record each time a user changes an appearance. For the brief's residual risks, & for Canon. | Minor | No |
| 11 | **`plant.py` writes outside its results folder.** Tests/README.txt & the brief say each new tool writes only into the results folder it is handed. `plant.py` also writes each fault into the copy of the tree it is handed, & puts it back, as its own header says. Reword. | Minor | No |

## Decision

**HOLD, [HOLD-0003](../HOLDS/HOLD-0003.md).** The archive is what its notes say it is.
- Over `8509e30` it changes the 22 files & adds the 14 that CHANGED.txt names.
- Every gate gives the Evidence's result, & all 2,399 suite checks pass. 2,332 of them come from registered tools, & the five PENDING suites among those were calibrated here.
- The Engine change is declared in the reconciliation record. It holds a choice to a narrow shape when it is written, read & used, & test_administration's Part 10 & test_hrcloud3's checks hold it, each seen to fail on planted faults.
- NCR-0001's write-up is in place, & nothing the release adds identifies an open embargo.

Two things stop it:
- The tools behind its planted faults, browser & HTML runs & upgrade test are registered nowhere. That evidence cannot count, & NCR-0010's fix is not all there.
- In a current Chrome the browser check fails its framing step on the release tree in every mode, though the release refuses the frame. So it cannot be calibrated, & its result differs from the Evidence.

Both are cheap to correct: a register pull request from the HRCloud3 chat, & a delivery that changes the browser check's framing step. Every other tool's reading is recorded above, so the re-inspection should be small. Findings 3 to 11 do not block, & 5 & 8 should be corrected before the notes & the documents are published.

## Re-inspection, 2026-12-11: delivery 2

**Result:** PASS, on re-inspection of delivery 2, `HRCloud3-v1.1.3-complete.tar`, SHA-256 `aca1dd1e83f132a0ebb1ce1636cb9d9ce740ac5ade61a7f123764945b6a4c3c0`

Both of [HOLD-0003](../HOLDS/HOLD-0003.md)'s grounds are corrected, & each of its three items is met, as its note of this date records. The hold stays `OPEN` until the Quality Manager closes it, & while it is open `release_gate.py` refuses v1.1.3 on it.

- **Inspector:** Claude Opus 5.5 at maximum effort, as the first hand-off stated, in the chat of the first inspection, which built nothing. Its context was compacted once between the two inspections, & every reading below was made after that.
- **Built by,** as the revised notes now say: Claude Opus 5.5 at maximum effort, in one session of the HRCloud3 chat, compacted at least once, the second delivery made in the same chat after a pause.
- **Scope:** Major, as before. What changed since delivery 1, read whole; every gate & all 20 suites run again; the browser check, page validation, upgrade test & both fault lists run again in a current Chrome; & each tool [Purple_Team #38](https://github.com/zelon88/Purple_Team/pull/38) registers calibrated, as HOLD-0003's item 3 asks. Step 8 skipped, as before.
- **Received:**
  - `HRCloud3-v1.1.3-complete.tar`, SHA-256 `aca1dd1e83f132a0ebb1ce1636cb9d9ce740ac5ade61a7f123764945b6a4c3c0`, 12,195,840 bytes, with no top-level folder: 352 files, each 644, & 65 folders, each 755. No link, & nothing group or other writable. Committed as it stands, the tree is git tree `31ad0a97e3930fb5eb1f7fb9ef72766df37b7848`, worked out the way that gives `8509e30`'s own tree, `37867c4`, from that commit's archive.
  - The revised status notes & brief, read from the Project as `claude/HRCLOUD3_V113_STATUS.md` & `claude/HRCLOUD3_V113_SECURITY_BRIEF.md`, each as last updated at 04:19 UTC on 2026-12-11.
  - #38, *TR-HRCloud3: v1.1.3 tools*, a draft from the HRCloud3 chat at `aeb395c`.
  - **Not received:** the second drop-in, `HRCloud3-v1.1.3-dropin.tar`, SHA-256 `dfb7ecdee0c071ccd80733a307d6eb3237cae204c4d0972d76f231ae8f56d7e7`, which the notes & #38 name, & the second CHANGED.txt. Finding 12.
  - The Owner's list of open embargoes, given privately on 2026-12-10, stands. WI-003 asks again only where the Inspector has not been told.

### What changed, & how it reads

- **Replay.** Against the first delivery's tree, exactly the seven files the notes name differ. Against a `git -c tar.umask=022 archive` of `8509e30`, the tree changes 22 files & adds 14, the same 36 paths as before, & removes none. So a drop-in of those 36 files over `8509e30` gives this tree, as the notes say. Of the tools #38 registers, only `browsercheck.py` & `v1.1.3.json` differ from the first delivery, as #38 says.
- **`HRC3-Functions.js`.** The level dialog's form closes it as `cancel` where the submit names no button, or one with no value, so only Confirm sends a change. Finding 9 is corrected.
- **`browsercheck.py`:**
  - The framing step frames the sign in page from a page of its own, & passes only where the browser reports both the page's response blocked, as `net::ERR_BLOCKED_BY_RESPONSE`, & a console line naming `frame-ancestors` or `X-Frame-Options`. It waits up to five seconds for both, & reads no frame's name or address.
  - A new check submits the level dialog with `requestSubmit()` & no button, & expects it closed as `cancel` with no level sent.
  - It prints `browser <version>, run from <path>` before its count, & keeps both in `browsercheck.json`.
- **`v1.1.3.json`** adds F113-31, the dialog's default put back to `confirm`, & F113-32, both headers taken out of `sendFramingPolicy()`. Its other 27 entries are the first delivery's.
- **The documents.** ABOUT_AUTHENTICATION.txt sets GHSA-m3wr-pvgw-v8p9's two attacks apart, numbered, & says "the advisory was published" once: finding 8 is corrected. CREATING_INTERFACES.txt adds the dialog's default. Tests/README.txt says that `plant.py` writes into the copy it is handed, which corrects finding 11, & its run record names the second delivery & Chrome for Testing 153. The CHANGELOG's v1.1.3 entry gains two lines, each matching a change.
- **The Engine is unchanged** since delivery 1, & so is the reconciliation record. No pin, stamp, setting, message or input moved.

### Gates & suites

- **Gates,** each by its registered command inside T-HRPROPRIETARY-008: delivery 1's verdicts & output, line for line, but the tree's path. Both code checkers pass over 105 & 107 PHP files. The message checker passes: 751 warnings & 359 errors, & 757 documented. doccheck gives the same 38 findings, & `approvals --check` the same 53.
- **Suites,** each by its registered command: all 20 pass, 2,399 checks, each count delivery 1's & the Evidence's. T-HRCLOUD3-007 ran all twenty again with the same counts, & so did the planter's copy once every fault was put back.

### The browser check, in Chrome for Testing 158.0.8127.107

Driven by Playwright 1.63.0 for Python, through T-HRCLOUD3-010 & 009, from the tree's root.

| Mode | As delivered | Both headers taken out of `sendFramingPolicy()`, the first of three runs |
| :--- | :--- | :--- |
| none | 206 passed, no problem | 205 passed, 1 problem: the framing step |
| install | 212 passed, no problem | 148 passed, 3 problems: the framing step, & the found step's race, which ended the run |
| user | 240 passed, no problem | 239 passed, 2 problems: the framing step, & the found step's race |
| choice | 270 passed, no problem | 269 passed, 1 problem: the framing step |
| compress | 224 passed, no problem | 223 passed, 1 problem: the framing step |
| mark | 206 passed, no problem | 205 passed, 1 problem: the framing step |

- Every run printed `browser 158.0.8127.107, run from /usr/bin/google-chrome`.
- As delivered, the framing step read the sign in page's `net::ERR_BLOCKED_BY_RESPONSE` & the console's `Framing 'http://localhost/' violates the following Content Security Policy directive: "frame-ancestors 'self'". The request has been blocked.` Without the headers it printed `FAILED  framed  a page of another site that holds the sign in page in a frame is refused it, as the browser reports: nothing`.
- The new check of the level dialog read `[true, "cancel", 0]`.
- **vnu,** through T-HRCLOUD3-011: 308 pages, no error.
- **Each header alone,** a reading in mode none: with `Content-Security-Policy: frame-ancestors 'self'` alone, & with `X-Frame-Options: SAMEORIGIN` alone, the framing step passed, the second reading `Refused to display 'http://localhost/' in a frame because it set 'X-Frame-Options' to 'sameorigin'.` test_administration & test_hrcloud3 each failed 1 check with either header alone, the header checks CAPA-0001 cites. So the step sees a refusal, & the two suites see that both headers are sent.
- **The found steps' race.** In modes install & user, `found_steps()` reloads the Files page. A reload first draws the sign in page, which trades the key & loads again signed in, as HRC3-SignIn.js says it does. The step waits for that first page's `load`, then reads `document.getElementById('hrc3FilesNote').textContent` with no guard, though only the Files page holds that element. In the first run without the headers the read came first in both modes. User printed `pageerror  user-found  Cannot read properties of null (reading 'textContent')` & went on. Install printed the same with an `exception` line, & ended after 148 checks. Run again, three times as delivered & twice more without the headers, neither mode showed it: as delivered both passed whole, & without the headers each failed the framing step alone. So it showed in one run of seven of the two modes, & is the step's timing, not the headers'. HRC3-Files.js reads `hrc3FilesNote` only on the Files page, so the error is the check's own. Finding 13.

### Faults planted

By T-HRCLOUD3-012, in a scratch copy of the tree, in Chrome for Testing 158.0.8127.107:
- `planter-check.json`: P113-01 `SURVIVED`, P113-02 `KILLED ELSEWHERE`, P113-03 `CAUGHT`, P113-04 `NOT PLANTED` & P113-05 `KILLED`, each as its `Why` says, then `5 declared, 4 planted.` & exit `1`, as on 2026-12-10.
- `v1.1.3.json`: `29 declared, 29 planted. 29 as declared: 27 killed by the check named, 2 controls survived. 0 not as declared.`, & exit `0`, as the Evidence says.
  - F113-31 failed `a submit whose button the browser does not name closes the dialog as cancel, & sends nothing: [true, "confirm", 1]` in mode choice, & three later checks of the level failed after it.
  - F113-32 failed the framing step in mode none, its one problem.
  - C113-02, a changed comment, passed 206.
- The copy matched the tree file for file afterwards. Run again in it, all 20 suites, the upgrade test, modes none & choice, & vnu over their 108 pages passed.

**Upgrade,** T-HRCLOUD3-015, from the archive of `8509e30` to this tree: 11 of 11, as the Evidence says.

### Calibration under SOP-007

Each tool #38 registers, PENDING, as HOLD-0003's item 3 asks. The two that changed were calibrated anew, & the rest were run again too, since every reading was cheap. Each is recorded in its entry, with its blob, in this pull request.

| Tool | Blob | Passed | Failed on | Passed again |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCLOUD3-006 test_pages, HRCloud3's copy | `7aaf4c1` | 67 | F113-11 to F113-14, each its named check | 67 |
| T-HRCLOUD3-007 `run-suites.sh` | `e40f9b8` | 20 suites, 2,399 checks, exit 0 | Every suite fault, exit 1. Refusals 64, 64 & 66, & a suite that is not there | 2,399, exit 0 |
| T-HRCLOUD3-008 the browser check | `0a87d8d`, `6ab6504`, `0953513` | All six modes | F113-32's change, in all six. F113-31 & F113-20 to F113-28 | none & choice |
| T-HRCLOUD3-009 `contained-out.sh` | `5c14d5e` | Every browser run | Refusals 64, 64 & 69, & 66 for seven bad `HRC3_OUT`s. Only `/mnt/out` reached the machine | Every browser run after |
| T-HRCLOUD3-010 `run-browsers.sh` | `ca76631` | All six modes, exit 0 | Both headers out, exit 1. Every browser fault. Refusals 64, 64 & 66, an unknown mode & a mode folder in use | none & choice, exit 0 |
| T-HRCLOUD3-011 `validate-pages.sh` | `46fa9a8` | 308 pages | F113-30, seven pages. Refusals 64, 66 & 69 | 108 pages |
| T-HRCLOUD3-012 `plant.py` | `828ec9b` | `v1.1.3.json`, all 29 as declared, exit 0 | `planter-check.json`, each verdict as declared, exit 1. Five refusals, 64 each | The copy matched the tree |
| T-HRCLOUD3-013 `v1.1.3.json` | `c7984bc` | Both controls survived | All 27 faults killed by the check named | — |
| T-HRCLOUD3-014 `planter-check.json` | `2a1bf98` | — | Each of its five verdicts, exit 1 | — |
| T-HRCLOUD3-015 `upgrade-cli.php` | `6cc5fbc` | 11 of 11 | F113-29, its named check | 11 of 11 |

Each failure names its check, or its refusal & why, so a less capable model can act on it, but for finding 13's race. **All ten are CALIBRATED on 2026-12-11, & expire 2027-01-01.** T-HRCLOUD3-001 to 005 are byte for byte as the first delivery held them, so their calibrations of 2026-12-10 stand.

### #38, against what was seen here

- Every entry's command, needs, counts & exits match what was run here, but for two lines: T-HRCLOUD3-011 also exits `64` & `69`, & T-HRCLOUD3-009's *Can fail*, "Not yet shown", is shown now. Each *Calibrated* line says so.
- Each *Can fail* line is the builder's, in Chrome for Testing 153.0.8010.12. Each failure one names was seen here in 158, in the same words.
- The header says the Inspector receives the drop-in it names. The Inspector received the complete archive. Finding 12.
- Every line the first inspection wrote is kept, but one label: T-HRCLOUD3-001's *At this commit* is *At `8509e30`* now, which is right, since its *Path* names the drop-in.
- This pull request carries #38's two commits unchanged, so merging either brings in both.

### Open items

- **NCR-0010: item 2 is met for HRCloud3,** once #38 is merged, or this pull request. Items 1 & 3 were met in form on 2026-12-10, & each committed tool is calibrated now. Dated note on NCR-0010. It stays open for the other products.
- **CAPA-0001: item 3's browser probe is registered & calibrated** for HRCloud3: the framing step passes with the headers & fails without them in Chrome for Testing 158. Dated note on CAPA-0001.
- **NCR-0019** is the Quality Manager's, & unchanged. This delivery does for HRCloud3 what its item 2 proposes: the step judges what the browser reports of a refusal, & each run names its browser.
- **Unchanged since the first inspection,** & not this delivery's: NCR-0014, NCR-0009, NCR-0016 item 4, R-001 & CAPA-0002.
- **Holds:** HOLD-0003 alone.

### Drift, embargo & step 9

- **Drift:** `TOOLS/drift_check.py` with this tree as `HRCloud3`, beside HRProprietary `5c3eb01`, HRConvert2 `84bf094`, HRProtect `d650759` & ScanCore `e943097`, each still its repository's head, gave the first inspection's output line for line: 0 failures, & HRProtect's two declared UNRECON lines. The Engine is unchanged, so its comparison with canon v5.1.0 stands.
- **Embargo:** the seven changed files, the revised notes & brief, & #38's register text were read against the Owner's private list. In the Inspector's reading, nothing they add identifies any open embargo. This note names none, & gives no count.
- **Step 9:** CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRCloud3.

### Findings, as they stand

| # | Now | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | Corrected. #38 registers each tool, & each is calibrated here. | Major | No |
| 2 | Corrected. The browser check passes all six modes in Chrome for Testing 158, & its framing step fails in all six without the headers. | Major | No |
| 3 | Corrected. The Evidence names the model, the effort & the sessions, each suite by register ID & command, & the browser & its version. | Minor | No |
| 4 | Unchanged. The notes record no design freeze, & leave it to the Owner. | Minor | No |
| 5 | Corrected. | Minor | No |
| 6 | Corrected in form: each stamp names its rule. Which reading of rule 6 to use is the Owner's, decision 7 in the notes & NCR-0019 item 3. | Minor | No |
| 7 | Unchanged at `8509e30`, & corrected in v1.1.3's copy. #38 labels the line. | Minor | No |
| 8 | Corrected. | Minor | No |
| 9 | Corrected. | Minor | No |
| 10 | Unchanged, by the Owner's choice: v1.1.4 corrects the documents. The notes add a second place, ERROR_DESCRIPTIONS.txt's description of the appearance warning. | Minor | No |
| 11 | Corrected. | Minor | No |
| 12 | **The drop-in #38 & the notes name was not received.** The Inspector received the complete archive, so the drop-in's SHA-256 is not confirmed here. The tree is tied to what was inspected instead: it is git tree `31ad0a9`, & each calibrated tool is named by its blob, so the pushed commit can be held to both. Hand the drop-in over, or check the commit's tree at the push. | Minor | No |
| 13 | **The browser check's found steps race the page a reload first draws.** In modes install & user they read an element only the Files page holds, with no guard, while the sign in page that carries the key on may still be drawn. It showed in both modes in one run of seven, without the framing headers, as a `pageerror` line, & in install as an `exception` line that ended the run. It can fail a tree where nothing is wrong, & cannot pass one where something is, but its line reads as an error the page threw, which it did not. For the HRCloud3 chat: guard those reads, or wait for the Files page's title after each reload, as `go_to()` waits for a page's. A changed browser check is calibrated again. Recorded in T-HRCLOUD3-008's *Limits*. | Minor | No |

### Decision

**PASS.** Delivery 2 is what its notes say it is.
- It changes the seven files the notes name, & nothing else, & over `8509e30` it is the same 36 paths.
- Every gate gives delivery 1's result, & all 2,399 suite checks pass.
- Every tool its Evidence rests on is registered by #38 & calibrated here. Its planted faults come out as declared, its pages validate, & its upgrade passes.
- In a current Chrome the browser check passes all six modes, & its framing step fails in each without the headers.
- Nothing it adds identifies an open embargo.

Both of HOLD-0003's grounds are corrected, & its note says what shows it. The Quality Manager closes it. What remains is non-blocking: findings 4, 6, 7 & 10 are as before, & 12 & 13 are new & cheap. The register's entries reach `main` with #38 or this pull request. v1.1.3 is pushed as git tree `31ad0a9`, & #38's entries then name the commit.
