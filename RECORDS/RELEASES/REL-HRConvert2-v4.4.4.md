# REL-HRConvert2-v4.4.4

**ID:** REL-HRConvert2-v4.4.4
**Product:** HRConvert2 v4.4.4: the sign in script takes up & keeps no key in a page another site frames, & survives a page left as its key is traded; -h is one table by section, & --help-all is new; the HTML fixes; & the tools behind the Evidence committed under NCR-0010
**Engine:** canon v5.1.1, stamped v5.1.1ur. v4.4.4 changes `engine.php` alone.
**Result:** PASS
**Inspected:** 2026-12-11
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat, whose context was compacted once during the inspection.
**Built by:** Claude Opus 5.5 at maximum effort, in the HRConvert2 chat, one session, compacted during the round, from the status notes
**Scope:** Major, by WI-003's table. v4.4.4 changes a security control: how the sign in script treats a page another site frames, & how a key trade races a form. So every step was done, & every suite was re-run, ten rounds. A tag is planned, so step 8 was done, by three routes.
**Linked:** [NCR-0020](../NCR/NCR-0020.md), [NCR-0019](../NCR/NCR-0019.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0011](../NCR/NCR-0011.md), [NCR-0012](../NCR/NCR-0012.md), [NCR-0018](../NCR/NCR-0018.md), [NCR-0001](../NCR/NCR-0001.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [CLR-0001](../CLEARANCES/CLR-0001.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [TR-HRConvert2](../../REGISTERS/TOOLS/TR-HRConvert2.md), Purple_Team pull request #25

## Received

- `HRConvert2-v4.4.4.tar.gz`, SHA-256 `7635221666a0dec0ef60ad5b429e8f92546b296fdb15c73d7967ee7e17521d82`, 847,702 bytes.
  - 37 files, each mode 644 & owned 0/0, every name under `./`. No folder entry, no link, no absolute path & no `..`.
  - Dated 2026-12-09 23:19 to 2026-12-10 00:30 UTC.
  - No `Resources/config.php`.
- `HRConvert2-v4.4.4.changed-files.txt`, SHA-256 `6db5b1874560bbdea6be1ccb3ce2572f70fc169194ab32fad56fe0794bc3075c`. It names the 37 files the archive holds, & no other.
- The status notes, `HRCONVERT2_V444_STATUS.md`, SHA-256 `30a24e797301949397dee3e6d8b72aa32570e7cb5d64e1508e3fd70fcd5449dd` as received, with Evidence. They name every stamp & the rule behind it, & the model & effort. They record no design freeze. Finding 10.
- The audit & security brief, `HRCONVERT2_V444_SECURITY_BRIEF.md`, SHA-256 `f5d5ef3aa145a21bb1b8cead7d45302c9f1c7f3aadf8c369cb2d924a519b4ca7`, as SOP-005 asks of a change to a security control.
- The CHANGELOG entry & the Engine reconciliation file, both in the archive: `Documentation/CHANGELOG.txt`, COMMIT 12/10/2026, & `Documentation/ENGINE_RECONCILIATION_HRCONVERT2.txt`, section v4.4.4.
- The tools:
  - Pull request #25, a draft at `23937f2`, opened 2026-12-10 05:33 UTC, after the archive's newest file. It adds T-HRCONVERT2-009 to 014, updates 001 to 005 & retires 007, every one PENDING. Every one of HRConvert2's own tools the Evidence relies on is in it, & each entry describes the file delivered: its stamp, its options, its checks & its output. The entries name no SHA-256, so they cannot tell this archive from the two v4.4.4 archives before it. Finding 3. Each file's SHA-256 is below, under *Calibration*.
  - Canon's checkers, harnesses & 19 suites, which HRConvert2 carries byte for byte as TR-HRProprietary registers them at `6235cad`, CALIBRATED to 2027-01-01. The SHA-256 of each was compared. `bisect.sh` is canon's at `85e2236`, byte for byte, blob `cc66b3c`, so T-HRCONVERT2-007's retirement stands.
  - The HTML evidence comes from a run of the Nu HTML checker in the HRConvert2 chat's workspace, registered nowhere, as the notes say. Finding 1.
- The hand-off:
  - Base: HRConvert2 tag v4.4.3, `84bf094`, which is also `master`'s head. Build it from a checkout or with `git -c tar.umask=022 archive`, unpack the drop-in over it & keep `config.php`.
  - Every step & every suite, because a security control changed.
  - Calibrate each PENDING tool the release relies on, & name the browser & its version for every browser run. Test T-HRCONVERT2-012's framing checks in a current Chrome with the protection in & out, since HRCloud3's probe could not be calibrated in Chrome for Testing 158 (NCR-0019 item 2). Record any tool that cannot run here, & why.
  - Check NCR-0001's to-dos for HRConvert2, CAPA-0001's second layer & its verification, NCR-0010, NCR-0011, NCR-0012 & NCR-0018, & every other NCR, CAPA & hold naming HRConvert2.
  - Read the reconciliation file against the Engine's diff. Drift is a finding only where it is undeclared.
  - Step 8: a tag is planned, so upgrade an installation of the v4.4.3 tag to this release. Step 9: re-check CLR-0001 & CLR-0002, with the README & `config.php` Docker wording NCR-0018 records, & that no page loads anything from another host.
  - Ask the Owner privately about open embargoes before passing. The Owner gave the list privately, in this chat, when asked. No public record may identify an embargo on it.
  - Fix nothing.
- The base: `git -c tar.umask=022 archive` of `84bf0944196fe540d8768d6c09647baec99112ec`, SHA-256 `ea8b0132e4f9209f5a588082d0416baddf5f7c6d26757da8319b85625e1f6d8c`. 890 files & 128 folders: 603 files 644, 287 files 755, each folder 755.
  - Over it the drop-in changes 31 files & adds 6, exactly its 37. Each of the 31 differs from the base.
  - The tree holds 896 files. Nothing is group or other writable, & nothing is a link. `config.php` is the base's.
  - 14 of the 31 are 755 in the base & arrive 644, so a commit of the drop-in records 14 mode changes, among them `convertCore.php`. `-fp` gives an installation its own modes either way.
  - **The tree inspected,** committed as it was unpacked, is git tree `050ac7b98f47063586e2349e182c79122be8d98a`, with the 14 mode changes. With v4.4.3's modes kept it is `b16ff80f8c0b0ea47fe19dbb490cbaf783030b22`. The commit pushed as v4.4.4 can be checked against either, as HOLD-0003's release does for HRCloud3. A tree that is neither is not the release inspected here.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. Every output matched the base's line for line, but for the folder each names & the message checker's counts.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 167 PHP files, both trees | Passes | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, 169 PHP files, both trees | Passes | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | Every check passed, 72 plain text & 11 markdown documents, both trees | Passes | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 756 warnings & 420 errors each with a line of its own, & 765 documented warnings each with a call that agrees: the base's 755 & 764, & the help's new warning | 756 & 420, one warning more than v4.4.3 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 90 findings, the base's line for line | The same 90 as v4.4.3 | ✓ |

The Evidence names the checkers by file & runs them outside `contained.sh`, not by register ID & registered command. Finding 9.

## Suites, as re-run by the Inspector

T-HRCONVERT2-009, `hrconvert2-run-suites.sh --rounds=10`, from the release tree. It runs each canon suite inside T-HRPROPRIETARY-008, & test_install inside T-HRPROPRIETARY-009, by its registered command, & HRConvert2's own four once. **ALL PASSED, 174 suite runs**, as the Evidence says.

| Suite | Checks, every round | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRPROPRIETARY-022 test_approvals | 102 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-011 test_events | 440 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-016 test_install | 69 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 65 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | Skipped | HRConvert2 carries no Quarantine pipeline | ✓ |
| T-HRPROPRIETARY-019 test_starter | Skipped | Runs from the Starter's assembly | ✓ |
| T-HRCONVERT2-001 addresses | 20, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-002 command lines | 16 vectors, 0 wrong, 0 disagreements, 0 case sensitivities, 5 of 5 planted answers caught | Pass | ✓ |
| T-HRCONVERT2-003 `redeclare()` idioms | 4, 0 failing | Pass | ✓ |
| T-HRCONVERT2-004 OpenSCAD | 18 evasions & 11 rewrites, 0 wrong | Pass | ✓ |

- **1,848 canon checks a round, 18,480 in ten.** On the base, by the same commands, every suite gave the same counts.
- **The Evidence's ten rounds ran on an earlier tree,** before the HTML fixes & one document's header, as the notes say. These ran on the delivered tree, with the same counts.
- **The installation's tools,** against installations upgraded from v4.4.3, step 8 below:
  - T-HRCONVERT2-011 Part 1, the archive over the base against the release tree: 7 of 7, 37 files. Part 2, over the installed v4.4.3 with accounts on: 6 of 6, as the Evidence says.
  - T-HRCONVERT2-010: 28 of 28, where the Evidence has 29 of 29. Both skip the picture. This host also skips the model, because `-v` does not report 3D models ready: HRConvert2's own model tools need Python 3.14, which this workspace cannot fetch from python.org. The tool counts no check for a skipped kind. Finding 13.
  - T-HRCONVERT2-012: 23 of 23 in each of three browsers, below.
  - T-HRCONVERT2-013 with T-HRCONVERT2-014, every fault but F06: 13 faults, 13 caught & passed again, as the Evidence says.

## Calibration under SOP-007

Each PENDING tool the release relies on, by its registered command. A fault in a tree was planted in a copy of the release tree, & a fault in an installation in the installation upgraded from v4.4.3. The planter compares each file's SHA-256 once it has put the file back, & reported no file it could not restore. After the full list, every file of the installation was compared with its list, & matched.

The browsers, through Playwright 1.63.0 for Python:
- **Chrome Headless Shell 158.0.8127.107**, Playwright's own, which this workspace's `chromium.launch()` runs, & the version HRCloud3's first probe failed in.
- **Chrome Headless Shell 160.0.8195.19** & **Chrome for Testing 160.0.8195.19**, the full browser in its new headless mode. 160.0.8195.19 is Stable in Chrome for Testing's list of 2026-12-09 22:13 UTC. Each was put where Playwright looks for its own build, so the tool ran unchanged.

| Tool | Fault planted | Seen with the fault | Put back |
| :--- | :--- | :--- | :--- |
| T-HRCONVERT2-001 | F01 | `20 addresses tested, 5 wrong`, exit 1 | Exit 0 |
| T-HRCONVERT2-002 | F02 | `16 vectors re-parsed upper cased, 14 case sensitivities`, exit 1 | Exit 0 |
| T-HRCONVERT2-003 | F03 | Four `FAIL` lines, the array merge's `stopped by TypeError, array_merge(): Argument #1 must be of type array, null given`, & `4 idioms tested, 4 failing`, exit 1, as its entry says | Exit 0 |
| T-HRCONVERT2-004 | F04 | `18 evasions tested, 8 wrong`, exit 1 | Exit 0 |
| T-HRCONVERT2-009 | F05, & the Inspector's: `printableText()` no longer replacing DEL, T-HRPROPRIETARY-014's declared fault, in a scratch copy outside `/tmp` | F05: `FAIL  hrconvert2-test-addresses`, exit 1. The second, `--rounds=2 test_kernel test_pages`: `FAIL  test_kernel ... 170 checks, 168 passed, 2 failed.` in each round, test_pages passing, `2 of 4 suite runs FAILED`, exit 1 | Exit 0, `ALL PASSED` |
| T-HRCONVERT2-010 | F11, F12 & F13 | `FAIL  1.8 --help-all exits 0 ...` for F11, & `FAIL  2.3 with accounts on ...` for F12 & F13, exit 1 | Exit 0 |
| T-HRCONVERT2-011 | Part 1: an archive without `hrconvert2-test-signin.py`; an archive holding `config.php`; a release folder with one line added to the CHANGELOG. Part 2: an archive whose `convertCore.php` does not parse | `FAIL  1.5`; `FAIL  1.1` & `FAIL  1.3`; `FAIL  1.7` naming `Documentation/CHANGELOG.txt`; `FAIL  2.4` & `FAIL  2.6` with PHP's parse error. Exit 1 each | Part 1, 7 of 7. Part 2, over v4.4.3 restored, 6 of 6 |
| T-HRCONVERT2-012 | F07, F08, F09, F10 & F14, in each of the three browsers | `FAIL  2.5`, `2.2`, `2.8`, `3.4` & `3.1` respectively, exit 1, in every browser | Exit 0, but see the note below |
| T-HRCONVERT2-013 | The Inspector's own list: a comment no tool reads, a text in no file, a text in its file more than once, & F01's fault under another name | `MISSED`, `REFUSED`, `REFUSED` & `CAUGHT`, exit 1. The same run planted each framing header's removal alone, the two rows of the frames table below with one header out, & ended `6 faults, 1 caught & passed again, 5 not, 0 skipped.` | Every file written back, SHA-256 equal |
| T-HRCONVERT2-014 | As T-HRCONVERT2-013's | A fault whose text is not there exactly once is refused & never planted | |

The files calibrated, as delivered:

| Tool | File | SHA-256 |
| :--- | :--- | :--- |
| T-HRCONVERT2-001 | `hrconvert2-test-addresses-cli.php` | `392396e9b70d26148ae027e1a4f4fd744314b081a5c715446a8889f212d30e48` |
| T-HRCONVERT2-002 | `hrconvert2-test-cliargs-cli.php`, unchanged from `84bf094` | `f53f153ccd59158bbeaa25a55a9e51c760fa9c036132fb88ef7fe3ac7a2336de` |
| T-HRCONVERT2-003 | `hrconvert2-test-redeclare-cli.php` | `6d26a90fd5bffebb5b001a29c7f2a5e53d8ae7bfec50d15edd1de40c490fce3b` |
| T-HRCONVERT2-004 | `hrconvert2-test-scad-cli.php` | `9140422c45c9ddd357fecd90d259b535e890e8a813de0a5a42384439760a3da3` |
| T-HRCONVERT2-005 | `hrconvert2-test-egress.sh`, not calibrated | `6760f73ef1be734358d0b2e10c66e5fceff53924942aae2d7c221e2d5c495f21` |
| T-HRCONVERT2-009 | `hrconvert2-run-suites.sh` | `b6ef255b7d5a2da824f6b438bc1a0c466bbc0ab3ed9bf1a88a50000650e734fb` |
| T-HRCONVERT2-010 | `hrconvert2-test-e2e.py` | `070c2a703cba03f1dd2e4c8a035ddf76debc84c40d9741d3545ba598d172cc6f` |
| T-HRCONVERT2-011 | `hrconvert2-test-dropin.py` | `f81b2bf3e653871dab7c054443afa41d6479d05708de6a2b1210d929a5c6a2ea` |
| T-HRCONVERT2-012 | `hrconvert2-test-signin.py` | `81d63dd665cefa4ffb65e41d649cb74847e09d8a91c1a59731182f32a2b2720a` |
| T-HRCONVERT2-013 | `hrconvert2-plant-faults.py` | `536f000f54decc07622224ff3a3c0b02b94903a610ec22dd6ac66f18c1d99c90` |
| T-HRCONVERT2-014 | `hrconvert2-faults.txt` | `309d35444a804a5d4d693084bb78c04b32fed810e854136eec56ccd12cc3dde9` |

**T-HRCONVERT2-012 in full Chrome 160.** In the two headless shells, Part 2 passed every clean run: five of five alone in each, & every run the planter made. In Chrome for Testing 160 in its new headless mode:
- **Alone,** 14 of 15 clean runs of Part 2 passed. One ended with an uncaught `Route.fulfill: Fetch response has been disposed` & no count line, exit 1. The trace shows a held trade's route answered after its context was closed, so that failure is the tool's own.
- **In the planter's first round,** F07 & F08 were caught & did not pass again, & F09 was caught & passed again. The planter keeps no output of a run with the fault taken out, so what failed there is not known.
- **In two more rounds of the planter,** & in three rounds of the Inspector's own that repeated its steps for F07 & F08 & kept every output, each fault was caught & passed again: 10 clean runs straight after a faulted one, 10 passed.
- **The whole runs** on the installations upgraded by routes A & B passed, Part 2 among them.
- So the tool failed a good tree in 3 of 30 clean runs of Part 2 there. A check that fails on a good tree teaches people to ignore it. Finding 2.

**CALIBRATED on 2026-12-11, & expiring 2027-01-01:** T-HRCONVERT2-001, 002, 003, 004, 009, 010, 011, 013 & 014, & T-HRCONVERT2-012 in Chrome Headless Shell 158.0.8127.107 & 160.0.8195.19. Each failure named its check & what it saw. In Chrome for Testing 160's new headless mode T-HRCONVERT2-012 passed, failed on each fault & passed again, but it also failed a good tree, so it is not calibrated there until finding 2 is corrected. The entries are in #25, which names no commit yet, so each entry takes its *Calibrated* line from this section when #25 is merged with v4.4.4's commit. Finding 3.

**Not calibrated, & why:**
- **T-HRCONVERT2-005**, the egress test. pasta does not complete in this workspace: as the web server's account & as root it ran past its own timeout & had to be stopped. Nothing here or in the builder's workspace has seen it pass or fail since NCR-0011's fix. The Evidence relies on it for nothing, & CLR-0001 bars every claim of network isolation. NCR-0011 stays open.
- **T-HRCONVERT2-006**, the Docker smoke test, runs on GitHub when v4.4.4 is pushed. This workspace has no Docker. The Evidence relies on it for nothing.
- **T-HRCONVERT2-008**, `diagnose-bwrap.sh`, is unchanged & the Evidence relies on it for nothing.

## The sign in check's frames in a current Chrome

T-HRCONVERT2-012 Part 3. 3.1 frames the page from `https://framer.invalid` with the server's own answer, fetched through the browser's route, & passes only where the page was fetched & is not shown. 3.3 to 3.7 take the headers off in the browser, as a browser that ignores them would.

| Installation | Chrome Headless Shell 158 | Chrome Headless Shell 160 | Chrome for Testing 160 |
| :--- | :--- | :--- | :--- |
| v4.4.4 as released | 8 of 8 | 8 of 8 | 8 of 8 |
| v4.4.3 as tagged | 3.4 to 3.7 fail: the framed page takes up the key it was named with, is signed in, & keeps a key | The same | The same |
| v4.4.4, both headers out, F14 | `FAIL  3.1` | `FAIL  3.1` | `FAIL  3.1` |
| v4.4.4, the framed refusal out, F10 | `FAIL  3.4` | `FAIL  3.4` | `FAIL  3.4` |
| v4.4.4, `frame-ancestors` alone out | | 8 of 8, so `X-Frame-Options` alone keeps the frame out | |
| v4.4.4, `X-Frame-Options` alone out | | 8 of 8, so `frame-ancestors` alone keeps it out | |

- **The check discriminates in a current Chrome.** With the protection in it passes. With both headers out 3.1 fails, & with the script's refusal out 3.4 does.
- **It does not depend on how a browser names a refused frame,** which is what failed HRCloud3's first probe. It looks for the page's sign in link in any frame.
- **CAPA-0001's verification cannot be met as written.** It takes `frame-ancestors` out & expects the probe's frame to load, but `X-Frame-Options` still keeps it out, as the table shows, & as HRCloud3's re-inspection saw in Chrome for Testing 158. HRConvert2's F12 to F14 take each header out for the header check, & both for the probe. NCR-0020 item 4, & a dated note on CAPA-0001.

## HTML, screenshots & requests, as readings

The Nu HTML checker is a tool registered nowhere, & so are the Inspector's screenshots & request log. None of this counts under SOP-007. It is recorded so that the product team sees what this workspace saw. The pages were fetched from a fresh visitor's session: both interfaces' upload pages, & their sign in, register & recover pages.

| | vnu 26.1.11, the Evidence's | vnu 26.12.9, current |
| :--- | :--- | :--- |
| v4.4.3, eight pages | 18 errors, 88 warnings | 18 errors, 94 warnings |
| v4.4.4, eight pages | **0 errors, 82 warnings**, as the Evidence says | 0 errors, 88 warnings |

- **The warnings** are the Evidence's kinds: `type` on scripts & styles, `align` on divs, & no `lang`. vnu 26.12.9 adds one to each sign in page: it has headings & none of level 1.
- **A fifth named div is left.** `taskbar.php` in both interfaces still gives `startOverOptionsDiv` a `name`. The taskbar shows it only where the session holds a file, so a fresh visitor's pages pass, & a page served once a file is uploaded does not: the upload page then has 1 error, & the file list page 4. The notes checked the file list page with no file listed, & carry forward only its icons' `alt`. Finding 5.
- **Screenshots,** in Chrome Headless Shell 160: both upload pages at 1280 & 390 pixels wide, & both sign in pages at 1280, are identical, pixel for pixel, between v4.4.3 & v4.4.4.
- **Requests,** in the same browser: 153 requests in each version, every one to `localhost`.

## Tag-to-tag upgrade, step 8

**The installation.** HRConvert2 tag v4.4.3 was cloned into `/opt/HRConvert2` at `84bf094` & installed by `-fp` from that tree, which installs a release unpacked anywhere: 884 files into `/DATA/HRConvert2/Application` & the hosted location published. This workspace already holds most of the tools the installer would fetch, & it could not fetch all the rest, so the installer's dependency stage was not run. Apache 2.4.58 with mod_php 8.3.6, prefork. `-v` reported HRConvert2 4.4.3, Engine 5.1.1 & both interfaces 4.3.2.

**Settings & data given.**
- Five settings changed in `config.php`: `$EnableAuthentication`, `$UserStorageQuota`, `$ApplicationTitle`, `$UpdateConnectionTimeout` & `$DeleteThreshold`.
- Three accounts, one made an administrator & one disabled.
- A file uploaded by a signed in user & one by a visitor.
- The whole installation was kept as a snapshot, SHA-256 `76402c35b3f82e46a305672e3484d1f7176f545568b690a7c742be50c7a4707c`, & each route below started from it. Route B turned on `$EnableAutoUpdates` first, a sixth setting, because `-u` needs it.

**Route B, the way an installation on `'latest'` updates.**
- The installation ran its own `-u`. The network was the one thing replaced: a `curl` stand-in of the Inspector's, first on `PATH`, answered the two requests the update made: GitHub's API for the latest release, with `v4.4.4`, & the tag's tarball.
- The tarball was packed as GitHub packs a tag: the drop-in over `84bf094` committed in a scratch clone, never pushed, & archived with one top folder, `HRConvert2-4.4.4/`, & git's own modes, 664 & 775. SHA-256 `68180dcff233b8f6961e1b27d0e84ad3227eccbab6899f1678bbea1724245001`, 896 files.
- v4.4.3's updater reported `Updated to v4.4.4.` & `6 configuration setting(s) were carried over.`, & kept the old installation in `Last-Installed-Version`.
- **Settings survived:** `config.php` is the one it had before, byte for byte.
- **Data survived.** A list of 134 files in the data location was taken before the update: the account records, the salt & the secrets, the Engine's log, & the user's & the visitor's files & folders. After the update, & after every test below had run on it, 132 were as they were. The Engine's log for the command line had grown & kept every earlier byte. The test account's record differed in its last sign in time alone, which the sign in tests set. Both uploaded files are there.
- **The upgraded installation is the release:** its tree is the release tree, byte for byte, but `config.php`, with no file group or other writable. `-v` reports HRConvert2 4.4.4, Engine 5.1.1ur, both interfaces 4.4.4, & matches route A's report line for line, but for the automatic updates it turned on.
- **Everything passes from it.** The suites ran from a copy of the upgraded `Application` folder: all 17 & HRConvert2's four, with the release's counts. T-HRCONVERT2-010 gave 28 of 28, & T-HRCONVERT2-012 23 of 23 in each of the three browsers.

**Route A, the drop in.** T-HRCONVERT2-011 Part 2 over the same snapshot: 6 of 6. The installation then gave the same `-v`, settings, accounts & data, & T-HRCONVERT2-010, 012 & 013 passed on it, as above.

**Route C, the drop in as INSTALLATION_INSTRUCTIONS says it.** By hand, over the same snapshot: `tar --touch` keeping `config.php`, then `-fp`, & no restart of the web server. The very next page was v4.4.4's. T-HRCONVERT2-010 gave 28 of 28, & T-HRCONVERT2-012 23 of 23 in Chrome Headless Shell 160. T-HRCONVERT2-011 Part 2 unpacks without `--touch` & restarts the web server, so the registered tool walks a different route from the documented one. Finding 11.

Routes B & C rest on the Inspector's own hands & stand-in, registered nowhere, so each route is a reading. The tools run on the installations are registered, & their passes count. SOP-005's field test, on a real installation that has been on v4.4.3, remains the Owner's. NCR-0020 item 3.

## Claim clearances, step 9

- **CLR-0001, the bubblewrap sandbox: re-confirmed for v4.4.4.**
  - v4.4.4 changes no pipeline, no sandbox code & no setting. `engine.php` changes only the help, & `convertCore.php` only its comment on `bisect.sh` & its version pins.
  - `config.php` is v4.4.3's byte for byte: `$RequireSandbox` is TRUE & `$RequireSandboxOnDocker` FALSE by default. `getSandboxProfiles()` is unchanged but its comment, so every profile that set RequireSandbox still does.
  - `README.md` is unchanged: line 166 starts the container with `--cap-add SYS_ADMIN`, & line 169 says what is refused or unprotected without it. INSTALLATION_INSTRUCTIONS' Docker option says the same.
  - AUD-0003's trace of convention 22 at eight call sites stands, because no call site changed.
  - **NCR-0018 is unchanged & still open.** `config.php`'s comment on `--Require Sandbox On Docker--` still gives `--security-opt seccomp=unconfined` & `apparmor=unconfined`, & `DOCKER_BUILD_INSTRUCTIONS.txt` still says seccomp works instead on some hosts. The clearance follows the README, as its note says, & v4.4.4 gives no ground to suspend it.
- **CLR-0002, no cookies, database, CDN, analytics or telemetry: re-confirmed for v4.4.4.**
  - No `setcookie`, `document.cookie`, `localStorage`, `sessionStorage`, `mysqli`, `PDO` or `sqlite` in the application's PHP or JavaScript, in either tree, & none in any added line.
  - No page loads anything from another host. In Chrome Headless Shell 160, both interfaces' upload & sign in pages made 153 requests, every one to `localhost`, in v4.4.3 & in v4.4.4. No `src` in a page served names another host, & the addresses in the interfaces' scripts & styles are comments, & an SVG namespace in a string.
  - Each page's links to another host are v4.4.3's: the terms & privacy pages on honestrepair.net, which CLR-0002 names, & on the upload pages the author's & the project's pages on GitHub.
  - Accounts still keep their key in the request body & the page's memory. v4.4.4 adds no outbound address. GitHub, for updates only, is still the one.

## Traceability

- **Every file is accounted for.** The CHANGELOG entry names every code change: the framed refusal, the trade fix, the worker fallback, the help, the HTML fixes, the version files, the new tools & the changed ones, & `convertCore.php`'s comment. Its last line names every other document the archive changes, & its pins line records a decision & changes no file.
- **Every CHANGELOG line matches a change,** with two that read wider than the code:
  - "The upload page & the sign in pages pass the Nu HTML checker" holds for a fresh visitor only. Finding 5.
  - "A form sent to a new tab carries no key" is said in ABOUT_AUTHENTICATION.txt & the script's comment. The code leaves out `target="_blank"` alone, so a form sent to a named window that opens a new tab still carries the key. No form in either interface names a target. Finding 6.
- **HRCloud3's fix, "taken as it is".** HRC2-SignIn.js's trade fix, worker fallback & `submit()` override are HRCloud3 v1.1.0's, `a3ade2f`, the same code but for names & comments. HRCloud3's copy is unchanged to `8509e30`, & carries no framed refusal, as the reconciliation file says.
- **Stamps,** each the rule the notes name:
  - `convertCore.php`'s header & `$HRConvertVersion`, & `Resources/versionInfo.php`: v4.4.4, rules 1 & 2.
  - Both interfaces' `$GuiVersion` & `$RequiredGuiVersion`: v4.4.4, rules 2 & 3. Both `HRC2-SignIn.js`: v4.2.0 to v4.4.4.
  - The six new tools & the four changed: v4.4.4. `hrconvert2-test-cliargs-cli.php` & `diagnose-bwrap.sh` are unchanged.
  - `engine.php` & `$RequiredEngineVersion`: v5.1.1ur, rule 6. T-HRPROPRIETARY-001's `pins` check passed.
  - The language packs & `$RequiredLanguageVersion` stay v4.3.0, `config.php` v4.2.8, & the Authentication Core v5.1.1, each unchanged.
  - The templates & stylesheets keep their own header stamps, as the notes say, & `uiVersionInfo.php` carries the interfaces' number.
  - Four of the Engine's documents change & keep canon's stamps, with no `ur`: ABOUT_AUTHENTICATION.txt v4.2.0, which was canon's byte for byte until v4.4.4, ABOUT_COMMAND_LINE_ARGUMENTS.txt v3.7.8, ABOUT_QUALITY_CONTROL.txt v3.9.0 & ERROR_DESCRIPTIONS.txt v3.9.7. HRCloud3 stamps its changed copies `ur`. The reconciliation file declares all four. Finding 12, & NCR-0020 item 5.
- **The three documents,** & the brief, are present.
- **The reconciliation file against the Engine's diff.** Its v4.4.4 section names every change in `engine.php`: `showHelpInfo()`'s new argument, the six new functions, `dispatchEngineCommand()`'s `--help-all` line, & the two `printHelpRows()` calls, under `--setup` & an option `--pipeline` does not know. The section gives the reason, the new warning & how canon takes it, & the diff bears it out. It also gives the account of GHSA-m3wr-pvgw-v8p9, the documents changed, & the password matter it leaves for the Engine's maintainer. Its statement that canon v5.1.2 to v5.1.4 "are not on GitHub as this is written" was true when the archive was built, & all three were merged on 12/10.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRConvert2` beside HRProprietary `main` at `5c3eb01`, HRCloud3 `8509e30`, HRProtect `d650759` & ScanCore `e943097`, gave **0 failures**. Run again once HRCloud3's head had moved to `45847f0`, & each other repository's was as before, it gave the same output line for line. HRConvert2's six shared tools are canon's byte for byte. The two UNRECON lines are HRProtect's, declared, & not this release's. `drift_check.py` is registered nowhere (NCR-0015), so this is a reading.

The manifest does not reach the Engine, so the Engine was compared directly with canon v5.1.1, `6235cad`:
- `engine.php` is the only Engine file that differs, & the reconciliation file declares it. The base's Engine & Kernel are canon's byte for byte.
- The four Engine documents v4.4.4 changes are declared there too.
- Canon has moved on to v5.1.4. HRConvert2 plans that sync for its next round.

No drift is undeclared.

## Embargo read

Read against the Owner's private list of open embargoes: the status notes & the brief whole, the changed-files list, the CHANGELOG entry, every added line of the 31 changed files, & the 6 new files. In the Inspector's reading, nothing the archive adds identifies any open embargo. The one advisory it names, GHSA-m3wr-pvgw-v8p9, is published.

The status notes are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The Inspector's reading of them went to the Owner privately, in the inspection chat.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line:** `HRC2-SignIn.js`, both copies identical; `engine.php`; `convertCore.php`; the version files; both interfaces' `convertGui1.php`, `convertGui2.php`, `footer.php`, `taskbar.php` & stylesheet; the four changed tools; the six new ones; & the nine changed documents. `diff -ru` of the base & the release tree gives 84 hunks in the 31 changed files, & the 6 new files hold 1,410 lines. No added line ends in white space, & no file starts with a BOM.

**The security change, against the brief:**
- **`framedByAnotherSite()`.** A page whose top is itself is not framed. Otherwise every origin in `location.ancestorOrigins` must be the page's own, & every parent up to the top must answer `location.origin` with it. A parent the script may not read throws, & counts as another site's. A frame of a frame of another site is caught both ways.
- **Where it is used.** `stored()` reads no key in such a page, `keep()` keeps none & clears the name, & `start()` treats the tab as untrusted & clears a prefixed name at once. The sign in page's `answer()` keeps through `keep()`, so a sign in made inside the frame keeps nothing, & the page goes home signed out. `keep()` is the only place that writes `window.name`.
- **The trade race.** `exchange()` begins nothing for ten seconds after a form that leaves the page is sent. A form a script sends waits for a trade under way, as one a user sends did. A trade that never answers lets the form go after `ask()`'s 30 second timeout.
- **The worker.** `onerror` replaces a worker that cannot start with the page's own timer, only while signed in.
- **New tabs.** `submit()` & the submit listener leave `target="_blank"` alone. Finding 6.
- **Forms that never leave.** Every form of the interfaces' pages posts to the core & leaves, but the upload form, which the upload script sends, & the sign in page's, which a page holding no key sends by script. Downloads are static files, & conversions are requests a script sends. So no form holds trades for a page that stays.

**The help.** The table, `--help-all` for any user, & an unknown `--pipeline` option's exit 2 were run here: `--help-all` as `www-data` & as `nobody` exits 0 with every section. HRConvert2 gives the help no arguments of its own, so no section named for it is printed, though ABOUT_COMMAND_LINE_ARGUMENTS.md says one follows. Finding 7.

**The HTML fixes.** No script, style or template refers to a `name` or `id` taken out. No style is written for `h3`, & `h2.hrc2-subheading` keeps an `h3`'s size & margins, so the pages are drawn as before, as the screenshots show.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* The templates change markup only, & the core prints help text to a terminal.
- *Convention 7.* The six new functions sit among the functions, before `showHelpInfo()`.
- *Convention 8.* `engineHelpSections()`, about 70 lines, returns its sanity check, & `showHelpInfo()` warns where it fails, with the new ERROR_DESCRIPTIONS line.
- *Conventions 18, 21 & 22.* No cookie, store, input, command or outbound address is added.
- *The rest:* no `escapeshellarg()`, `quickDie()`, version comparison or BOM is engaged.

**The tools, read for what they do on a host:**
- The runner writes only its log folder.
- The end to end test writes its uploads in `/tmp` & a session of its own.
- The drop in test's Part 2 changes the installation it is given, as it says.
- The planter writes each fault into the file named & writes it back, & leaves its copy of the tree in `/tmp`.
- The sign in test changes no setting, but signs an account in, & the installation keeps a record of each sign in.
- Each new tool prints its usage for `--help` & exits 2 on an argument it does not know, as NCR-0012 asks.
- ABOUT_QUALITY_CONTROL.txt says each tool it lists does that, & lists the egress test. The egress test reads no argument: `--help` runs the test. The four PHP suites read no argument either, but no document claims it of them. Finding 4.
- ABOUT_QUALITY_CONTROL.txt says the runner, the end to end test & the sign in test change nothing an installation keeps, & the sign in test's usage says it changes no file. On route B's installation, once those tests had run, the data location held 21 sign in records, 102 session files & logs it had not held before, & the test account's record had a new last sign in time. Finding 4.

## Open items

- **NCR-0001: its to-dos are done for HRConvert2.** The CHANGELOG has a new entry naming GHSA-m3wr-pvgw-v8p9, & v4.4.3's entry is unchanged. ABOUT_AUTHENTICATION.txt gives the full account: both attacks, `sendFramingPolicy()`'s two headers, the warning where headers were already sent, the date & the workaround. Each matches NCR-0001.
- **CAPA-0001.** HRConvert2's header check, T-HRCONVERT2-010's 2.3, & its browser probe, T-HRCONVERT2-012's Part 3, were each seen to fail on the verification's faults & pass again, in Chrome 158 & 160. Item 4's second layer is committed in HRConvert2, & not in HRCloud3, even at its v1.1.3, `45847f0`. Item 1's baseline is still to come in canon. Dated note on CAPA-0001.
- **CAPA-0002.** Item 4 is met for v4.4.4's sign in fixes: T-HRCONVERT2-012 against the installed v4.4.3 shows the old behaviour, 10 of 23 failing, 2.2 to 2.6, 2.8 & 3.4 to 3.7, in all three browsers, as the Evidence says. Of the security behaviours ABOUT_AUTHENTICATION.txt adds, the framed refusal & the trade race each have a check, & the new tab has none. Finding 6.
- **NCR-0010: its three items are met in form for the tools it names for HRConvert2.** Its runner, end to end, drop in & sign in tests & planter are committed, with a declared fault list, registered PENDING by #25, & calibrated here. Item 2 is complete once #25 is merged. Its HTML run is still a workspace tool, which NCR-0010 does not name for HRConvert2: NCR-0020 item 1. Dated note on NCR-0010.
- **NCR-0011: fixed in code, & still open.** The second check reads curl's exit status. No workspace, the builder's or this one, has run the test since. Dated note on NCR-0011.
- **NCR-0012:** the new tools follow it. HRConvert2's `hrconvert2-approvals.py` is canon's, unfixed, & was run with `--check` alone.
- **NCR-0018:** unchanged & open. See step 9.
- **NCR-0019:** item 1 is met by #25 being open before the push, but #25 names no SHA-256, though the record says it does. Item 2: the Evidence names no browser version, & this record names three. Item 3: see Finding 12. Item 4: the entries' counts were read here from this archive over `84bf094`, & each matched. Dated note on NCR-0019.
- **NCR-0009 & NCR-0015:** HRConvert2's `bisect.sh` is unchanged, v4.0.0 & canon's byte for byte, & `convertCore.php` now describes it as it is, as canon v5.1.3 asked.
- **NCR-0002, closed:** v4.4.4 leaves the Authentication Core as Engine v5.1.1 has it, & changes only the help in `engine.php`.
- **NCR-0003, closed, & CAPA-0003:** v4.4.4 changes nothing under `.github`, & `drift_check.py` finds both of HRConvert2's policy links absolute, on `HEAD`, & leading to a file that exists.
- **NCR-0005** is a repository setting, which the NCR records as on for HRConvert2. Nothing in the archive bears on it, & this session could not read the setting.
- **NCR-0016 item 7:** step 8 here took the route that item records for Canon, a stand-in of the Inspector's for the network. NCR-0020 item 3.
- **R-001 & NCR-0017:** v4.4.4 carries v4.4.3's approval records unchanged, so its approvals lapse on 2027-01-02, by the tool, & on the evening before by the Engine on a host west of UTC. Canon v5.1.4's renewals reach HRConvert2 only at its next sync, which must be pushed before then.
- **NCR-0004:** HRConvert2's branch is `master`, so it is not affected.
- **Holds:** none names HRConvert2. HOLD-0003, HRCloud3's, was released by correction on 2026-12-11.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The HTML evidence comes from a tool registered nowhere.** The Nu HTML checker was run in the builder's workspace, so under SOP-007 its 18 & 0 errors do not count, though SOP-005 asks HTML runs of a product that serves pages. HRConvert2 commits no page validation tool, so there is nothing to calibrate. It does not block, & the difference from HOLD-0003 is the reason. HOLD-0003 held HRCloud3 v1.1.3 because the evidence for its changed page & scripts, browser, HTML & upgrade alike, rested on unregistered tools alone. Here the changed pages & the changed script are served, driven & upgraded by registered tools calibrated in this inspection, in three browsers, & only the checker's verdict on the markup is uncounted. The markup changes were read whole in the diff, & the Inspector's reading gives the Evidence's counts in its version & in the current one. Nothing the release does rests on that verdict but the CHANGELOG's line, & finding 5 narrows it. For HRConvert2: commit & register a page validation tool before the next release that changes a page, as HRCloud3 registered T-HRCLOUD3-011. Systemic: NCR-0020 item 1. | Minor | No |
| 2 | **T-HRCONVERT2-012 can fail a good tree in full Chrome 160.** In Chrome for Testing 160's new headless mode it failed 3 of 30 clean runs of Part 2. One is the tool's own: an uncaught Playwright error, because a held trade's route is answered after its context closes. The other two came in the planter's first round, which keeps no output of a run with the fault taken out, so what failed is not known. In both headless shells, which Playwright runs by default, it never failed a good tree, & it is calibrated in those. For HRConvert2: let the route go before the context closes, & have the planter keep the output of each run. Systemic, as a browser's mode decides a verdict: NCR-0020 item 2. | Minor | No |
| 3 | **Pull request #25 names no archive.** Its entries say "the v4.4.4 drop in over `84bf094`" with no SHA-256, & three such archives were made. Its entries match this archive's files, whose SHA-256 is recorded here, & each entry takes its commit & this record's *Calibrated* line when #25 is merged. | Minor | No |
| 4 | **Three statements about the tools say more than the tools do.** ABOUT_QUALITY_CONTROL.txt says the egress test prints its usage for `--help` & refuses an argument it does not know, & it reads no argument: `--help` runs it. It says the runner, the end to end test & the sign in test change nothing an installation keeps, & the sign in test's usage says it changes no file, & the two tests between them leave sign in records, sessions & log lines, & a new last sign in time. `hrconvert2-faults.txt` says each fault names its tool by register ID & file, & F05 & F07 to F14 name the file alone, because their IDs came with #25, opened after the archive was built. Reword, or teach the egress test, & give the IDs. | Minor | No |
| 5 | **A fifth named div is left.** `taskbar.php` in both interfaces gives `startOverOptionsDiv` a `name`, so any page served once the session holds a file has an HTML error: the upload page 1, & the file list page 4 with its icons. The CHANGELOG's "pass the Nu HTML checker" holds for a fresh visitor only, & the notes' carried-forward item names only the icons. It was in v4.4.3 too. | Minor | No |
| 6 | **"A form sent to a new tab carries no key"** is said wider than the code does it. ABOUT_AUTHENTICATION.txt & the script's comment say it, & the code leaves out `target="_blank"` alone, so a form sent to a named window that opens one still carries the key. No form of either interface does that, & no check tests the statement, as CAPA-0002 asks of a documented security behaviour. Reword, or have `leaves()` decide it & test it. | Minor | No |
| 7 | **ABOUT_COMMAND_LINE_ARGUMENTS.md says HRConvert2's own arguments follow under a section named for it.** HRConvert2 gives the help none, so no such section is printed. | Minor | No |
| 8 | **The Evidence names no browser or version** for its sign in runs, "Chromium through Playwright", as NCR-0019 item 2 found of HRCloud3. This record names three. | Minor | No |
| 9 | **The Evidence names the checkers by file**, run outside `contained.sh`, not by register ID & registered command, as SOP-005 asks. Each was re-run here by its registered command, with the Evidence's results. | Minor | No |
| 10 | **The notes record no design freeze** under SOP-004, & are out of date: they say canon v5.1.2 to v5.1.4 wait to be pushed, & all three have been on `main` since 12/10. The release pull request's checklist asks for the freeze. Correct the notes before they are published. | Minor | No |
| 11 | **T-HRCONVERT2-011 Part 2 walks a different route from INSTALLATION_INSTRUCTIONS.** It unpacks without `--touch` & restarts the web server. The instructions unpack with `--touch`, which is what makes PHP read the new files, & restart only the listener. The Inspector walked the documented route by hand, & it works. The tool's entry describes what it does. | Minor | No |
| 12 | **Four of the Engine's documents change & keep canon's stamps** with no `ur`, so ABOUT_AUTHENTICATION.txt now differs from canon's under canon's own number. The reconciliation file declares all four. HRCloud3 stamps its changed copies `ur`. The Owner's call, under SOP-005 rule 5. Systemic: NCR-0020 item 5. | Minor | No |
| 13 | **T-HRCONVERT2-010 gives 28 of 28 here, where the Evidence has 29 of 29.** Both runs skip the picture, & this one skips the model as well: `-v` does not report 3D models ready, because HRConvert2's own model tools need Python 3.14, which this workspace cannot fetch. The tool counts no check for a kind it skips. The host's, not the release's. | Minor | No |

## Decision

**PASS.** The archive is what its notes say it is.
- Over `84bf094` it changes the 31 files & adds the 6 that the changed-files list names, & nothing else.
- Every gate gives the Evidence's result, & every suite passes, ten rounds, 174 runs, with the Evidence's counts.
- The tools the Evidence relies on are canon's, or are registered PENDING in #25 & were calibrated here: seen to pass, to fail on a planted fault, & to pass again. The one exception is the HTML run, registered nowhere, finding 1. The egress test, which the Evidence does not rely on, could not run here.
- The security change is what the brief says, & is declared:
  - The sign in check discriminates in a current Chrome. It fails with either layer of the framing protection out, & with each fix of the trade race undone, & 10 of its 23 checks fail on v4.4.3.
  - The one Engine file changed is declared, & no drift is undeclared.
- An installation of the v4.4.3 tag, with settings & data, upgraded by its own `-u` on `'latest'`, by the drop in test & by the documented drop in. Each time it became the release byte for byte but `config.php`, kept its settings & data, & passed every suite & check run on it.
- CLR-0001 & CLR-0002 are re-confirmed. NCR-0001's write-up is in place, & nothing the archive adds identifies an open embargo.

The thirteen findings are minor, & none blocks.
- Findings 1, 2, 11 & 12 are systemic, & go to NCR-0020 with CAPA-0001's verification: HTML runs that only HRCloud3 registers, a browser's mode deciding a sign in check, no registered route for step 8, & the `ur` stamp on a changed Engine document.
- Findings 4 to 7 are the product team's to correct in its next release, & finding 3 in #25 before it is merged.
- Findings 8 to 10 are the status notes', & 10 should be corrected before they are published.
- Finding 13 is this host's.

The tag waits for the Owner's acceptance, & for SOP-005's week on the default branch unless the Owner counts v4.4.4 a security fix. The upgrade from the previous tag, the one condition this inspection can meet, was tested.
