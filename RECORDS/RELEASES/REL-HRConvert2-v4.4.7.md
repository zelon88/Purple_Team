# REL-HRConvert2-v4.4.7

**ID:** REL-HRConvert2-v4.4.7
**Product:** HRConvert2 v4.4.7: a sign out & a save of how long files are kept wait for a trade under way; a trade whose answer is lost is asked again with its number & answered with the same key; an upload is signed in by a pass, & the new Engine setting `--Sign In Upload Pass Window--`; the limit on attempts hardened; the grace's wording; T-HRCONVERT2-012 & 014's v4.4.7 copies & new 016
**Engine:** canon v5.1.2, stamped v5.1.2ur, as in v4.4.6. The Authentication Core is canon's v5.1.1 changed, stamped v5.1.1ur, & `Resources/Engine/config-template.php` canon's v5.1.2 changed, stamped v5.1.2ur. `engine.php` stays v5.1.2ur, changed again. Each is declared in the reconciliation file. The kernel is canon's v5.1.0.
**Result:** PASS
**Inspected:** 2026-12-12
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat
**Built by:** Claude Opus 5.5 at maximum effort, in the HRConvert2 chat that built v4.4.6, one session, compacted during the round, from the status notes & the Owner's hand-off
**Scope:** Patch, by SOP-005 rule 1. v4.4.7 changes security controls in the Engine's Authentication Core, so WI-003's last row applies: every step, & every suite ran ten rounds. A tag is planned, so step 8 was done from the v4.4.6 tag by three routes.
**Linked:** [NCR-0024](../NCR/NCR-0024.md), [NCR-0006](../NCR/NCR-0006.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0011](../NCR/NCR-0011.md), [NCR-0014](../NCR/NCR-0014.md), [NCR-0018](../NCR/NCR-0018.md), [NCR-0021](../NCR/NCR-0021.md), [NCR-0022](../NCR/NCR-0022.md), [NCR-0023](../NCR/NCR-0023.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [CLR-0001](../CLEARANCES/CLR-0001.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [TR-HRConvert2](../../REGISTERS/TOOLS/TR-HRConvert2.md), [REL-HRConvert2-v4.4.6](REL-HRConvert2-v4.4.6.md), Purple_Team pull request #60

## Received

- The bundle `HRConvert2-v4.4.7-inspection.tar`, SHA-256 `f03a6a12ce286b9cd3d4f0865f7be4486890116b138c3c808f6f164176d0da3a`, 1,228,800 bytes, holding:
  - `HRConvert2-v4.4.7.tar.gz`, SHA-256 `a984abb00bc45e619aad6255156168276a34e3e36b45ca4b72d5baebbea82e63`, 865,930 bytes, the SHA-256 the hand-off & Purple_Team #60 name.
    - 24 files, owned 0/0, every name under `./`. No folder entry, no link, no absolute path & no `..`.
    - 18 files mode 644 & 6 mode 755, each `862857b`'s mode. None is new.
    - Every file is dated 2026-12-12 14:26:59 EST: after the Owner's instruction of 12:37, & before the notes' account of 14:45.
    - No `Resources/config.php`.
  - `HRConvert2-v4.4.7.changed-files.txt`, SHA-256 `412150b76b69fc4160c2262724d49be4a5aff8ac12c45831fcc904424cec75f7`. It names the 24 files the archive holds, each marked M, & no other. Each mark is true against `862857b`.
  - `REPOSITORY-ONLY-Resources-config.php`, SHA-256 `a70dbe338b78cc4175b9ba10be9824c827605ee27fbb9215c43b586c82c0d288`, blob `c3bc88e`, as #60 names. `862857b`'s `Resources/config.php` & 11 lines: `$SignInUploadPassWindow = 5` & its documentation. Mode 755, as the base's.
  - The status notes, `HRCONVERT2_V447_STATUS.md`, SHA-256 `39d6776060251f49456c1c940ce5766269b9cb28da97b8ff5139eeee777483e6` as received, with Evidence.
  - The audit & security brief's inspection copy, SHA-256 `356b56c8dc35dc9b4bdd6adf4eeb6506dafd00b1de72a2a0f51e486c280c73dc`. The full brief is a private Project document, read privately. See *Embargo read*.
  - The hand-off, `INSPECTOR_PROMPT.md`, the register patch & the register, & the product chat's run logs in `evidence/`, which count for nothing here.
- The CHANGELOG entry, `Documentation/CHANGELOG.txt` COMMIT 12/12/2026, & the reconciliation file's v4.4.7 section, both in the archive.
- **The freeze.** It was given in advance, as SOP-004 allows. The notes record the Owner's words of 12/12/2026 at 12:37, word for word: "Ok i like what we've built. Pass the number of seconds through to engine config as a setting default to 5. Then leave me a partial, then unless you have anything outstanding, go straight into testing. No freeze this time." Every file in the archive is dated after it. The Owner's hand-off adds that the version was "frozen several times during dev for direction setting and discussion".
- **Where things stand,** read from the repositories at 14:44 & 15:52 EST, against the notes' account of 14:45:
  - HRConvert2 `master` is `862857b`, the merge of #184, the release gate. The newest tag is v4.4.6 at `c267812`, then v4.4.4 at `37be228` & v4.4.3 at `84bf094`. There is no v4.4.5 tag & no v4.4.7 tag. Nothing of v4.4.7 is pushed. As the notes say.
  - Purple_Team `main` is `a63ae93`, & #60 is open at `80b429f`, mergeable, its embargo, negative test & link checks passing & its drift job skipped, as it is on any pull request. The notes say #60 was opened at 14:36, & GitHub says 14:38. #60 is the only open pull request.
  - Canon's `main` is `5b21cc6`: `5c3eb01`, v5.1.4, with `.github/workflows/release_gate.yml` added.
  - Nothing had moved by 15:52.
- **The tools:** Purple_Team #60 registers T-HRCONVERT2-012 & 014's v4.4.7 copies & new T-HRCONVERT2-016 `PENDING`, naming this archive by its SHA-256 & each tool by its blob in it. The bundle's patch, applied to `a63ae93`'s register, gives #60's register byte for byte. Every blob is the one #60 names. See *Calibration*.
- **The base,** a `git -c tar.umask=022 archive` of `862857b`: SHA-256 `1665279ac4810cd8f787c1747712571b85269bb2ef057e7bb3eab96a4573c72e`. 906 files & 130 folders: 619 files 644, 287 files 755, & nothing group or other writable. Its git tree is `671e4b6`, the v4.4.6 tag's `d6bf7a6` with the release gate's workflow added.
- **The tree inspected.**
  - The archive over the base, with the repository's `config.php` as `Resources/config.php`, gives 906 files: exactly the 24 files changed & `config.php`, & nothing removed. No mode changes, & nothing group or other writable.
  - Committed as it stands, it is git tree `8c8f8ca40a71e1238cbfa228f6ddd739170e50e3`, as the hand-off & #60 say. The commit pushed as v4.4.7 can be checked against it.
  - `diff -ruN` of the base & the release tree: 1,559 lines added & 151 removed, `config.php`'s 11 among them.

## The hand-off's blanks, as the Owner filled them

The Owner filled them in the inspection chat on 12/12/2026 at 14:44 EST.

- **Model & effort:** "Built with Opus 5.5 maximum effort, frozen several times during dev for direction setting and discussion." Claude Opus 5.5 at maximum effort is qualified for HRConvert2 by WI-002.
- **Open embargoes:** answered privately, in the inspection chat. See *Embargo read*.
- **A tag:** "For immediate tag as v4.4.7." Step 8 was done.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. Every output of 001 to 005 matched the Evidence's logs line for line, but for the folder each names.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 167 PHP files | Passed | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, 169 PHP files | Passed | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | Every check passed, 72 plain text & 11 markdown documents | Passed | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 760 warnings & 420 errors each with a line of their own, & 768 documented warnings each with a call that agrees. The base gives 756 & 765 | 760 & 420, where v4.4.6 had 756 | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 129 findings: 56 UNAUDITED & 73 OFFPOLICY, the base's line for line | The same 129 | ✓ |

Run under `sudo` from root, 004 kept user 0, because `sudo` sets `SUDO_UID` to 0 there. Run again as root without `sudo`'s variables, it dropped to 65534, as the Evidence's log does, & printed that log line for line. The difference is the workspace's.

## Suites, as re-run by the Inspector

T-HRCONVERT2-009, `hrconvert2-run-suites.sh --rounds=10`, on the release tree. **ALL PASSED, 174 suite runs.** The Evidence has the same.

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
| T-HRPROPRIETARY-016 test_install | 72 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 | Pass ×10 | ✓ |
| T-HRCONVERT2-016 test_userkeys, HRConvert2's copy | 83 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | Skipped | HRConvert2 carries no Quarantine pipeline | ✓ |
| T-HRPROPRIETARY-019 test_starter | Skipped by the runner | Skipped | ✓ |
| T-HRCONVERT2-001 addresses | 20, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-002 command lines | 16 vectors, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-003 `redeclare()` idioms | 4, 0 failing | Pass | ✓ |
| T-HRCONVERT2-004 OpenSCAD | 18 evasions & 11 rewrites, 0 wrong | Pass | ✓ |

- Every count but test_userkeys's is REL-HRConvert2-v4.4.6's. Canon's suites, harnesses & tests are canon's at `5c3eb01`, byte for byte, but `Documentation/Build/Tests/test_userkeys-cli.php`, which is T-HRCONVERT2-016, & the tests' `README.txt`, which v4.4.7 changes & declares.
- **The Evidence's ten rounds ran on the candidate,** its log naming `check-candidate`, & its last run of test_userkeys came before the comment-only changes to the core & the suite. These ten ran on the release tree. Finding 4.

## Calibration under SOP-007

Every blob is the one #60 names:

| Tool | File | Blob | Here |
| :--- | :--- | :--- | :--- |
| T-HRCONVERT2-012 | `hrconvert2-test-signin.py` | `79f37a8` | CALIBRATED, with two behaviours it does not check. Below |
| T-HRCONVERT2-014 | `hrconvert2-faults.txt` | `b2d0868` | CALIBRATED, with F19 not seen here. Below |
| T-HRCONVERT2-016 | `Tests/test_userkeys-cli.php` | `d012138` | CALIBRATED, with one path it does not see. Below |

T-HRCONVERT2-001 to 004, 009, 010, 011, 013 & 015 are blobs `0015cf2`, `5e26624`, `1ca3853`, `74c1536`, `75be6d2`, `911432c`, `d83c2cc`, `e75c268` & `9d4e703`, the copies calibrated to 2027-01-01. 005 is `4bf22c4`, 008 `19b7536` & 006's workflow `f6b6da0`, unchanged.

**Browsers.** Playwright 1.63.0 for Python, in Chrome Headless Shell 158.0.8127.107, which this workspace's `chromium.launch()` runs by default, on every browser run below. The Evidence names Chromium 158.0.8127.36. Pages were validated by vnu 26.01.03 (`138d57f`) on OpenJDK 21.0.13.1, the Evidence's build.

**The installation.** The v4.4.6 tag, `c267812`, cloned into `/opt/HRConvert2` & installed by `-fp` from there, under Apache 2.4.58 with mod_php 8.3.6, prefork. Five settings changed, three accounts registered through the page & confirmed with `--account --confirm`, one made an administrator & one disabled, a visitor's upload & a signed in one. Upgraded by T-HRCONVERT2-011 Part 2 to the release, route A of step 8.

**Each tool, seen to pass, to fail on a planted fault, & to pass again.**

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| 012 | 50 of 50, Parts 1 to 7, three whole runs on route A's installation & one each on routes B & C | F07 `FAIL  2.5`, F21 `FAIL  4.3`, F22 `FAIL  5.2`, F23 `FAIL  4.6`, F24 `FAIL  6.2`, F25 `FAIL  7.3`, F26 `FAIL  6.3` & F27 `FAIL  7.4`, each as declared, & F08 to F10 & F14 to F16 as before. The Inspector's I01, a page no longer reading the tab's trade number, `FAIL  6.6`; I02, the refusal sent without 403, `FAIL  7.5`; I05, the upload sent without its pass, `FAIL  7.3` | Each, with its fault taken out |
| 014 | Every fault but F06 found exactly once, 26, & each caught by the tool it names but F19. Below | The Inspector's I07, a text in no file, `REFUSED` & never planted | As 013 |
| 016 | 83 of 83 in each of the ten rounds, & in a scratch copy before & after every mutation | Twelve mutations of the core, each put back byte for byte: nine caught, two missed & a comment missed, as it should be. Below | 83 of 83 |

After each planter run every file of the installation's Application & hosted folders, 1,292, matched its SHA-256 from before the run.

**T-HRCONVERT2-013 on route A's installation,** every fault but F06: `26 faults, 25 caught & passed again, 1 not, 0 skipped.` F19 was `MISSED`: 3D models are not ready on this host, because Python 3.14 is built from `www.python.org`, which this workspace cannot reach, so T-HRCONVERT2-010 skipped the routes F19 breaks & exited 0, & its line says so. F19 names no `Needs`, so the planter calls that `MISSED` where `SKIPPED` would be true. REL-HRConvert2-v4.4.6 saw F19 caught, with the same Find & Replace. Finding 3.

**The Inspector's own list for 012, I01 to I07,** planted by T-HRCONVERT2-013 on route A's installation: `7 faults, 3 caught & passed again, 4 not, 0 skipped.`
- I01, I02 & I05: `CAUGHT`, above.
- I03, a pass that signs in an upload whenever it began: `MISSED`. 012 checks the window's open side over HTTP, 7.3, & not its refusals. 016 caught the same fault, J11 below. So the window is held by the two tools together.
- I04, a second press of sign out sending a second sign out: `MISSED`. The CHANGELOG & DEVELOPMENT_NOTES say a second press sends nothing. It is not a security behaviour, & no ABOUT file promises it.
- I06, a comment changed: `MISSED`, as it should be. I07: `REFUSED`.

**016's mutations, J1 to J10,** in a scratch copy of the release tree, by the suite's registered command:
- J1, a claim not counted: exit `1`, 7 failing, Part 13's first check among them, as the Evidence's first mutation.
- J2, `withdrawAttempt()` never finding its claim: exit `4`, the suite stopped in an earlier part, as the Evidence's second.
- J4, a pass spent by a request that carries no upload; J5, a trade asked again answered whatever the new key's life; J6, a spent key with any number taken for a trade asked again; J7, an attempt whose record cannot be opened refused with no warning; J8, a sign in keeping 17 passes; J11, a pass signing in an upload whenever it began: each exit `1`, failing the one check written for it.
- J9, `spendUploadPass()` taking every sign in for live & handing back its record as the account's: exit `1`, failing Part 14's first check, because the account it handed back was not lena's.
- J12, `spendUploadPass()` taking every sign in for live & reading its account all the same: `MISSED`. 016's check that a pass signs nothing in once its sign in is over signs out first, which removes the record, so the pass is never found. A sign in that ended with its record still on disk, as a disabled account's or one given a new password, is not tried. The core does call `signInIsLive()`, & an empty account record downstream keeps J12 itself from signing an upload in, so this is a check missing, not a defect. Finding 6.
- J3, `issueUploadPass()` giving a pass to any key `presentSignInKey()` takes, without its check under the lock: `MISSED`. `presentSignInKey()` refuses such a key a moment before, so only a key traded twice between the two reads would get a pass. The reconciliation file & the brief describe the check, & no ABOUT file. Recorded in the entry's *Limits*.
- J10, a comment changed: `MISSED`, as it should be.

**CALIBRATED on 2026-12-12, expiring 2027-01-01:** T-HRCONVERT2-012 & 014's v4.4.7 copies, & 016. The entries are updated in this pull request, which builds on #60.

**Not run, & why:**
- **T-HRCONVERT2-005,** the egress test. Its real run, as the web server's account, printed its pinned address & did not finish, & was stopped at 100 seconds, exit `124`. It was seen neither to pass nor to fail. F06 was not planted. NCR-0011 stays open.
- **T-HRCONVERT2-006,** the Docker smoke test, runs on GitHub when the release is pushed. Its workflow is unchanged.
- **T-HRCONVERT2-008** is unchanged, & the Evidence relies on it for nothing.

## The hosted tests

On route A's installation, each by its registered command:

| Tool | Inspector's result | Evidence | Match |
| :--- | :--- | :--- | :---: |
| T-HRCONVERT2-010 `--expect-version=4.4.7` | 28 of 28. A picture, & the three model routes, skipped, because `-v` reports neither ready on this host | 31 of 31, a picture skipped | Finding 3 |
| T-HRCONVERT2-011 Part 1, `--base` the plain `862857b` archive | 7 of 7, 24 files | 7 of 7, 24 files | ✓ |
| T-HRCONVERT2-011 Part 2, from the v4.4.6 tag | 7 of 7 | 7 of 7, from an installation of v4.4.6 | ✓ |
| T-HRCONVERT2-012, Parts 1 to 7 | 50 of 50 | 50 of 50 | ✓ |
| T-HRCONVERT2-015 `--languages=all`, with the account | 936 of 936. vnu read 624 pages | 936 of 936, 624 pages | ✓ |
| T-HRCONVERT2-013, every fault but F06 | 25 of 26 caught & passed again, F19 not | 26 of 26 | Finding 3 |

## The sign in changes, a security control

Read whole in the diff, & seen over HTTP.

- **Sign out & the save** go through `askWithKey()`, which waits for a trade under way, presents the key that trade was traded for, & lets no trade begin until it is answered. Both interfaces' `HRC2-SignIn.js` are the same, byte for byte. F21 to F23 & 012's Parts 4 & 5 hold it.
- **A trade asked again.** Each trade carries a number of 16 random bytes from the browser, kept beside the key in memory & in `window.name` until any answer. The core makes the new secret as an HMAC-SHA256 of the spent secret & the number, keyed with 32 random bytes the sign in keeps as `TradeSalt`, & keeps neither the number nor a secret. A trade asked again with the same key & number is answered with the key the lost answer carried while it lives & has not been traded. Any other number, or none, ends the sign in with the warning, as before. 012's Part 6 & 016's Part 14 hold it, & J5 & J6 above.
  - In the Inspector's first whole run, the log held two trades asked again, one for each of Part 6's two losses. The Evidence's first run logged three. That count follows the browser's timing, & every run passed.
- **A pass for an upload.** The page asks for a pass just before an upload a script sends with a file, & sends it beside the key. The core keeps a hash of each pass & when it was given, its newest 16, & spends a pass as its upload is judged. It signs in an upload whose key no longer does, where the upload began inside `--Sign In Upload Pass Window--`, 5 seconds by default, held to at least 1 & at most a key's life.
  - Over HTTP, each Part 7 run left exactly two refusal warnings, for its copy & its forged pass, & two files in the account's folder, & nothing in a visitor's session or the hosted DATA folder.
  - The Inspector's probe of both interfaces, a visitor's upload & a signed in one in each, sent one pass request for each signed in upload.
- **Behind a proxy that buffers an upload,** a long signed in upload is refused. nginx 1.24.0 in front of Apache, with nginx's defaults, gave 012's Parts 1 & 7 9 of 10: `FAIL  7.3 & it was kept as the signed in user's` with `(403, False)`, on the sound core, & three refusal warnings in the log. With `proxy_request_buffering off;` & HTTP/1.1 to Apache, the same run gave 10 of 10. nginx hands Apache the request's first line only once the whole body has arrived, so `REQUEST_TIME_FLOAT` comes after the window. The documents name only PHP run another way, such as PHP-FPM behind such a proxy. Finding 2. The proxy was the Inspector's, registered nowhere, so this is a reading. The tool it ran is registered.
- **The limit on attempts** is read in *Diff read*.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: v4.4.6 at `c267812` is the newest, then v4.4.4 & v4.4.3. v4.4.5 was never tagged, & is superseded (NCR-0023). The previous version is the previous tag, so one starting point covers both orders.

**The starting point.** The v4.4.6 tag's installation above, with its five settings, three accounts & two uploads, kept as a snapshot, SHA-256 `6c6a4860eb6d1b5c6c3617ce157de0d82e10211bcd8c10e06c5374d95bf7c434`, from which each route started. Its 42 data files outside Application were listed with their SHA-256 first. `-v` reported 4.4.6, the Authentication Core 5.1.1 & 73 of 129 current.

**Route A, the drop in test.** T-HRCONVERT2-011 Part 2: 7 of 7. No listener runs here, so none was restarted.

**Route C, the drop in as INSTALLATION_INSTRUCTIONS says it.** By hand: `tar --touch` keeping `config.php` & leaving out `.github`, then:
- `-v` refused with error 28000, naming `SignInUploadPassWindow`, exit `1`, as the notes say, & the page showed the same error.
- `--config --repair` asks for YES, & added `$SignInUploadPassWindow = 5` with a backup. Without the YES it wrote nothing.
- `-fp`, & no restart.

**Route B, v4.4.6's own `-u`, as an installation on `'latest'` updates.**
- `$EnableAutoUpdates` set TRUE first, a sixth setting, because `-u` needs it.
- The network was the one thing replaced. A `curl` stand-in of the Inspector's, first on `PATH`, answered GitHub's API for the latest release with `v4.4.7`, & the tag's tarball. It was asked those two & nothing else.
- The tarball was packed as GitHub packs a tag: the release tree committed in a scratch clone, never pushed, whose tree is `8c8f8ca`, archived with one top folder, `HRConvert2-4.4.7/`, & git's own modes, 664 & 775. SHA-256 `901cbf98075af91b902800b59888354d181f13d19c2577727e7075e4fac090a9`, 906 files.
- v4.4.6's updater reported `Updated to v4.4.7.` & `6 configuration setting(s) were carried over.`

**What every upgraded installation showed:**
- **It is the release.** Its Application folder is the release tree, byte for byte, but `config.php`, the release's own `DATA/index.html`, & on routes A & C `.github`, which the documented route leaves out, & `--config --repair`'s backup of `config.php`. No file is group or other writable, & every file is root's.
- **Settings survived.** On routes A & C, `config.php` is the one it had, with the five settings, & `$SignInUploadPassWindow = 5` added under a comment saying why, & nothing else changed. On B, it is the release's `config.php`, which holds the new setting, with the six settings carried over & nothing else changed. So `-u` adds the setting by itself, as the notes say.
- **Accounts survived:** the same three accounts, roles & states.
- **Data survived.** Every listed file was there & as it was, but root's command line log, which had grown & kept every earlier byte.
- **Everything passes from it.** `-v` reports 4.4.7, the Authentication Core 5.1.1ur & both interfaces 4.4.7, & differs from v4.4.6's in nothing else, but route B's no longer listing automatic updates as switched off. On A, B & C, T-HRCONVERT2-010 gave 28 of 28 & T-HRCONVERT2-012 50 of 50. On B both interfaces show the changed title, & B kept v4.4.6 in `Last-Installed-Version`.

Routes B & C rest on the Inspector's stand-in & hands, registered nowhere, so each is a reading. The tools run on the installations are registered, & their passes count.

## Claim clearances, step 9

- **CLR-0001, the bubblewrap sandbox: re-confirmed for v4.4.7.**
  - v4.4.7 changes no pipeline, sandbox profile or command. `config.php` keeps `$RequireSandbox` TRUE & `$RequireSandboxOnDocker` FALSE, & `README.md` is unchanged: line 166 starts the container with `--cap-add SYS_ADMIN`, & line 169 says what is refused or unprotected without it.
  - No line v4.4.7 adds runs a command.
  - **NCR-0018 is unchanged & open,** & the clearance follows the README, as its note says.
- **CLR-0002, no cookies, database, CDN, analytics or telemetry: re-confirmed for v4.4.7.**
  - No added line holds `setcookie`, `document.cookie`, `localStorage`, `sessionStorage`, `mysqli`, `PDO`, `sqlite` or an address. The trade's number rides in `window.name`, beside the key, which NCR-0001's design already keeps there, & `window.name` is never sent.
  - The Inspector's probe, both interfaces, a visitor's upload, a sign in, a signed in upload with its pass & a sign out in each, in Chrome Headless Shell 158.0.8127.107: 239 requests, every one to `http://localhost`. No cookie was set, & local & session storage & `document.cookie` stayed empty. The probe is registered nowhere, so that count is a reading.

## Traceability

- **Every file is accounted for.** Each of the 24 is in the CHANGELOG entry: the contract's one new name under the new setting's line, & `versionInfo.php` under "-v4.4.7.". The repository's `config.php` is under the new setting's line too. Each CHANGELOG line matches a change. "-u adds it" was seen on route B, & "A second press of sign out sends nothing" in the code.
- **Stamps,** each the rule the notes & the hand-off name:
  - v4.4.7, rules 1 to 3: `convertCore.php`'s header & `$HRConvertVersion`, `$Version` in `versionInfo.php`, `$GuiVersion` in both interfaces' `uiVersionInfo.php` & the `$RequiredGuiVersion` pin, `app-engine-config.php`, both `HRC2-SignIn.js`, `hrconvert2-test-signin.py` & `hrconvert2-faults.txt`.
  - The Authentication Core v5.1.1 to v5.1.1ur, in its header & `$AuthenticationCoreVersion`, & `$RequiredAuthenticationCoreVersion` pins v5.1.1ur, rule 6. `config-template.php` v5.1.2 to v5.1.2ur, rule 6. `engine.php` stays v5.1.2ur, changed again, rule 6, & `$RequiredEngineVersion` with it.
  - `test_userkeys-cli.php` keeps canon's v5.1.0, its own lines marked from v5.1.1ur, as the hand-off says.
  - The kernel v5.1.0, the manifest v4.4.6, the packs v4.3.0 & the Authentication Manager v5.1.1 are unchanged.
  - **`config.php`.** Its content changes in the repository & its stamps do not: the header v4.1.7 & `$ConfigVersion` v4.2.8, with `$RequiredConfigVersion` v4.2.8. Rule 3 lets the minimum move where a required setting is added, & does not make it. v4.3.4, v4.3.5, v4.3.8 & v4.4.3 each added an Engine setting without moving it. The Engine's template moves to v5.1.2ur & the file written from it does not, the question NCR-0022 item 2 holds open.
  - Every document keeps its own stamp, as in every release before, & `versionInfo.php`'s & `uiVersionInfo.php`'s headers stay v4.2.7 & v4.2.6, as REL-HRConvert2-v4.4.6 found.
- **The three documents** are present, & the brief SOP-005 asks of a version that changes a security control.
- **The reconciliation file against the diff.**
  - It names the core, `engine.php`, the template, the suite & the tests' README, & every function changed or added, & what changed in each.
  - It says which caller still counts as before, as the code shows, where the notes say every caller is converted. Finding 4.
  - Its *Engine's documents* names five documents & not `DEVELOPMENT_NOTES.txt`, canon's, which gains three notes on the core's changes. Finding 5.
  - It leaves canon three questions: HRCloud3's suites calling `exchangeSignInKey()` with one argument, a library sealed at the user level, & PHP run another way.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRConvert2` beside HRProprietary `main` at `5b21cc6`, HRCloud3 `c4d20bd`, HRProtect `4ea61b5` & ScanCore `e943097`, gave **0 failures**. HRConvert2's six shared tools are canon's byte for byte, & its policy links resolve. The other UNRECON lines are HRCloud3's & HRProtect's, & not this release's.

**HRConvert2's `Documentation/CODING_CONVENTIONS.txt` differs from canon's, & nothing declares it.**
- It differs at lines 313 to 315, on pipeline timeouts, as it has since v4.3.5. v4.4.7 does not touch it. The reconciliation file does not name it.
- `drift_check.py` reports it `UNRECON`, declared, because the file "carries an ur stamp". The stamp it finds is `v4.3.1ur` at line 260, an example in the conventions' own text, which canon's copy carries too. So every copy of that file that differs from canon is reported declared.
- Seen: with convention 22 inverted in a scratch copy of HRCloud3's copy, "A dependency command may run unsandboxed", `drift_check.py` reported `UNRECON` & `0 failure(s)`.
- NCR-0006 closed on 12/12 with this check named as its prevention. Finding 1, & [NCR-0024](../NCR/NCR-0024.md).

`drift_check.py` is registered nowhere (NCR-0015), so this is a reading.

The Engine was compared with canon's at `5c3eb01` directly: the Authentication Core, `config-template.php` & `engine.php` are the files of `Resources/Engine` & `Resources/Kernel` that differ, & each is declared.

## Embargo read

Read against the Owner's answer on open embargoes, given privately in the inspection chat:
- the status notes whole, the changed-files list, the CHANGELOG entry & the reconciliation file's v4.4.7 section;
- every added line of the 24 files & of the repository's `config.php`, every changed document among them;
- the brief's inspection copy, & the full brief;
- this record, NCR-0024, the notes & the register entries this pull request adds.

The status notes & the brief are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The Inspector's reading of them, & of the text the release publishes, went to the Owner privately, in the inspection chat.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line:** the Authentication Core, `engine.php`, both templates, the contract, `convertCore.php`, the four version files, both `HRC2-SignIn.js`, the two tests & the fault list, the repository's `config.php`, & the 12 changed documents: 1,559 lines added & 151 removed. No file starts with a BOM, no added line ends in white space, & no line v4.4.7 adds runs a command.

**The limit on attempts.** `claimAttempt()`, `withdrawAttempt()` & the refusal of an attempt whose record cannot be opened or written were read whole, with every caller the reconciliation file names, & each does what the reconciliation file says. 016's Part 13 holds them, & caught J1, J2 & J7 above.

**The trade & the pass.** `exchangeSignInKey()` releases or saves its lock on every path, & `saveAuthenticationRecord()` closes the handle even where it fails, so the new `releaseAuthenticationRecord()` after a failed save does nothing. `tradeSecret()` refuses any part that is not what a trade sends & keeps. `spendUploadPass()` spends a pass before it judges its time, & only for a request that carries an upload. The refusal answers 403 with a signed-out reply, & the request reaches nothing of the application. Every caller of `exchangeSignInKey()` in the tree passes two arguments.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* No HTML is added to the core. The refusal is the Engine's JSON reply.
- *Convention 7.* The six new functions are at the top level, each placed by `frame`.
- *Convention 8.* `exchangeSignInKey()`, 57 lines, now returns a sanity check, & `answerAuthenticationAction()` consumes it. `claimAttempt()` & `spendUploadPass()` are 31 & 32 lines. `answerAuthenticationAction()`, `adoptAuthenticationIdentity()` & `signInAccount()` were canon's & over 35 lines without one before v4.4.7, & grow by 11, 9 & 2. Seen, & canon's.
- *Convention 11.* Every code change is in the CHANGELOG entry.
- *Conventions 18 & 21.* No cookie or store is added. `SignInNonce` & `SignInPass` are read by `authenticationInput()`, through `sanitize()` & a pattern. `$_FILES` is only counted, & `REQUEST_TIME_FLOAT` is cast.
- *Convention 22, `escapeshellarg()` & `quickDie()`:* no command, shell argument or halt is added, but the suite's forked children's `exit(0)`.

**A security reading,** with the brief:
- The number travels only in the page's requests & the tab, beside the key, & a copy of the accounts folder holds neither it nor any secret. 016's Part 14 checks the folder.
- A pass needs a key that signs in, under the lock, & a sign in keeps 16. A copy of an upload, & a request held open from before its pass, are refused. Seen, J4, J8, J11, 7.4 & 7.5.
- Long uploads behind a proxy that buffers them are refused, & nothing gets in that way. Finding 2.

## Open items

- **NCR-0010:** v4.4.7's new tool, 016, & the two it changes are registered by #60 with the delivery, & calibrated here. Dated note.
- **NCR-0011:** the egress test did not finish here either. Stays open. Dated note.
- **NCR-0014:** HRConvert2 is open still. With the Generation increment taken out of the password branch of `changeAccountByAdministrator()`, in a scratch copy of the release tree, 016 passed 83 of 83. v4.4.7 does not change the Authentication Manager. Dated note.
- **NCR-0018:** unchanged & open. See step 9.
- **NCR-0021:** the three corrections are seen working again: the canon tools HRConvert2 carries are TR-HRProprietary's at `5c3eb01`, the tags were read from the repository, & the notes open with where things stand. Dated note.
- **NCR-0022:** item 2, the repository's `config.php` changes & keeps its stamps while the Engine's template moves. Item 3, the documented install still reaches `www.python.org`, which this workspace refuses, & two numbers differ for it. Finding 3. Dated note.
- **NCR-0023:** HRConvert2 now carries the release gate's workflow, merged by #184 at `862857b`, so v4.4.7's release pull request is the first HRConvert2 release the gate reads. Branch protection, & the Owner's comment on #183, cannot be read from here, & both are the Owner's. Dated note.
- **NCR-0006, closed:** its closure names `drift_check.py` as prevention, which cannot fail on the conventions' text file. [NCR-0024](../NCR/NCR-0024.md). A dated note, appended, as record control asks.
- **CAPA-0001:** F12, F13 & F14 were caught again on v4.4.7. Dated note.
- **CAPA-0002:** most of the new promises ABOUT_AUTHENTICATION makes have a check, in 012 or 016. Three do not: that a pass signs nothing in once its sign in has ended with its record still on disk (finding 6), & that a refused upload is kept nowhere & is warned of, which this inspection saw only by reading the log & the folders. Dated note.
- **REL-HRConvert2-v4.4.6's findings:** v4.4.7 claims none. Finding 3 there, the base target & `submit()` paths, is open: 2.9 to 2.12 are unchanged. Finding 5 recurs as finding 5 here.
- **Holds:** none is open.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **HRConvert2's `CODING_CONVENTIONS.txt` differs from canon's, undeclared, & the drift check cannot see it.** Lines 313 to 315 differ, as since v4.3.5, & no reconciliation file names it. `drift_check.py` calls the copy declared because canon's own text carries the example stamp `v4.3.1ur`. With convention 22 inverted in a product copy it reported `UNRECON` & 0 failures. Take canon's copy at the next release. The check is NCR-0024. | Minor | No |
| 2 | **A proxy that buffers an upload in front of Apache refuses long signed in uploads, & the documents name only PHP run another way.** nginx 1.24.0's defaults failed 012's 7.3 with 403 on the sound core, & `proxy_request_buffering off;` passed it. ABOUT_AUTHENTICATION, ERROR_DESCRIPTIONS' warning & INSTALLATION_INSTRUCTIONS should name a buffering proxy in front of Apache, nginx's default among them, & the setting that stops it. The refusal is safe & logged, & Apache's own module is the supported stack. | Minor | No |
| 3 | **Two numbers differ from the Evidence, because this workspace cannot build Python 3.14.** T-HRCONVERT2-010 gave 28 of 28 with the model routes skipped, where the Evidence has 31 of 31, & the planter 25 of 26 with F19 `MISSED`, where the Evidence has 26 of 26. F19 names no `Needs`, so the planter says `MISSED` where `SKIPPED` would be true; `Needs: python3.14` would say so. Systemic: NCR-0022 item 3. | Minor | No |
| 4 | **The notes are inexact in three places.** They say every caller is converted, where the reconciliation file says which one is not, as the code shows. The Evidence's ten rounds ran on the candidate, & test_userkeys' last run preceded the comment-only changes, where the Evidence says it ran on the release tree. The browser's mode is not named, which SOP-005 asks for, & #60's entry names it. #60's entry for 016 reads its *Can fail* line from the candidate's tree, where SOP-007 asks for the drop in it names. Each is corrected here by the Inspector's own runs, & none hides a defect. | Minor | No |
| 5 | **The reconciliation file's v4.4.7 section does not name `DEVELOPMENT_NOTES.txt`,** canon's, which gains three notes on the core's changes & one on the sign in test. REL-HRConvert2-v4.4.6 finding 5 found the same. | Minor | No |
| 6 | **No check holds that a pass signs nothing in once its account is disabled or given a new password.** ABOUT_AUTHENTICATION has a pass sign an upload in only where "the sign in goes on", & a sign in end when its account is disabled or given a new password. 016's check for an ended sign in signs out, which removes the record, so the pass is never found. With J12 planted, `spendUploadPass()` taking every sign in for live, 016 still passed 83 of 83, & 012 does not try it. The code calls `signInIsLive()`, so nothing is exposed. Add a check to Part 14, a pass given before its account is disabled & one before a new password, & plant J12. CAPA-0002's kind, & NCR-0002's. | Minor | No |

## Decision

**PASS.** The archive is what its notes say it is.
- Over `862857b` it changes the 24 files its list names, & with the repository's `config.php` it gives tree `8c8f8ca`.
- Every gate gives the Evidence's result, & every suite passes, ten rounds, 174 runs, on the release tree.
- **The sign in changes work as documented:** a sign out & a save wait for a trade under way, a trade whose answer is lost is answered with the same key, a slow upload is signed in by its pass, & a copy of it & a forged pass are refused with 403 & leave nothing. The limit on attempts holds as its documents say.
- 012 & 014's v4.4.7 copies & 016 are calibrated here, each with its limits recorded.
- **Step 8.** An installation of the v4.4.6 tag with settings, accounts & data became the release by the drop in test, by hand & by its own `-u` on `'latest'`, & kept its settings, accounts & data. `-u` added the new setting by itself.
- CLR-0001 & CLR-0002 are re-confirmed. The embargo read found nothing that blocks.

The six findings are minor, & none blocks: none is a defect in what v4.4.7 does, & each says why. Finding 1 is systemic, & goes to NCR-0024. Finding 3 is systemic, & goes to NCR-0022. Findings 1, 2, 4, 5 & 6 are the product team's to correct in a later release, finding 6's check canon's too when it takes the core, & the drift check in finding 1 is the Quality Manager's.

The tag needs the Owner's acceptance, written in the release pull request, which the release gate now reads. SOP-005 has a security fix tagged at once once it passes & is pushed, without its week. The commit pushed should have tree `8c8f8ca`, & TR-HRConvert2's entries take that commit.

## Correction, 2026-12-18

Recorded by the Quality Manager. The tags paragraph & the dated note on NCR-0023, & the NCR-0023 in this record's links mean the release gate record, which was issued as NCR-0023 in error & is now [NCR-0027](../NCR/NCR-0027.md). NCR-0023 is again the HRCloud3 write action's, as it was first. [NCR-0028](../NCR/NCR-0028.md) records how it happened. The rest of this record stands as written.
