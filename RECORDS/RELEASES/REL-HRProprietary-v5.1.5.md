# REL-HRProprietary-v5.1.5

**ID:** REL-HRProprietary-v5.1.5
**Product:** HRProprietary (canon Engine kit) v5.1.5: the Authentication Core's three changes from HRConvert2 v4.4.7, the limit on attempts, a trade asked again & a pass for an upload, with `exchangeSignInKey()`'s number made optional in canon, & the new Engine setting `--Sign In Upload Pass Window--`
**Engine:** v5.1.5, canon, stamped plainly. `engine.php`, the Authentication Core & the Engine's `config-template.php` take v5.1.5. The kernel stays v5.1.0.
**Result:** PASS
**Inspected:** 2026-12-12
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the inspection chat, in a fresh chat.
**Built by:** Claude Opus 5.5 at maximum effort, in the canon chat, one round with no compaction, from the status notes. They give no session count.
**Scope:** Patch, by SOP-005 rule 1. v5.1.5 changes a security control, so WI-003's last row applies: every step, & every suite on both assemblies, on the base & on an installation upgraded from the v5.1.4 tag. test_userkeys ran ten more rounds on each assembly.
**Linked:** Purple_Team #63, [TR-HRProprietary](../../REGISTERS/TOOLS/TR-HRProprietary.md), [REL-HRConvert2-v4.4.7](REL-HRConvert2-v4.4.7.md), [NCR-0026](../NCR/NCR-0026.md), [NCR-0001](../NCR/NCR-0001.md), [NCR-0009](../NCR/NCR-0009.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0014](../NCR/NCR-0014.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0022](../NCR/NCR-0022.md), [NCR-0024](../NCR/NCR-0024.md), [CAPA-0002](../CAPA/CAPA-0002.md)

## Received

- The bundle `HRProprietary-v5.1.5-inspection.tar`, SHA-256 `b78e65651e2bc05bad827ca0978329bc58f651336be5c3cff53c68f4cf92e2d7`, 6,000,640 bytes, holding:
  - `HRProprietary-dropin-v5.1.5-final.tar`, SHA-256 `cb273bb08b5471b34c8cff3e15cd651dc3f7d3b4c52d42e7a701a491b4ef161e`, as the notes & #63 name it.
    - 14 files, owned 0/0, every name relative. No folder entry, no link, no absolute path & no `..`.
    - 13 files mode 644 & one 755, `Example/HRConvert2/convertCore.php`, each the base's mode. None is new.
    - Dated 2026-12-12, from 18:06 to 18:19 EST.
  - `HRProprietary-v5.1.5.tar.gz`, SHA-256 `01d23485a721e93f2f4186ea71eb786c36d9da2ec52325a9e6fe34c11db354ca`: the whole tree as tested, under one top folder, 321 files & 63 folders.
  - `HRProprietary-v5.1.5.changed-files.txt`, SHA-256 `76006ba14cd1c86db1647395ce36ec67d20e27ed579b64011b77eb1c0f53ea38`. It names the 14 files the drop-in holds, & no other.
  - The status notes, `HRPROPRIETARY_V515_STATUS.md`, SHA-256 `7cbb1e7c215aca0d330c8ba54f30c84839df6259d30aec9c8e76626951882880` as received, with Evidence, the Owner's approval of 7:26pm & the freeze of 6:09pm, each word for word.
  - The audit & security brief, `HRPROPRIETARY_V515_SECURITY_BRIEF.md`, SHA-256 `8a37b7bacebd14678451713f85be300ceb7b16bdf2dc007520b39faf640656b3`.
  - `TR-HRProprietary.md`, SHA-256 `7a2314b30eabfd222a02c21001ddb6a7ded79feb3a9c7b057f552f8681447ee0`: #63's file at its head, `ff0a68f`, byte for byte.
- **The three documents,** in the drop-in & quoted in the notes: `ENGINE_CHANGELOG.txt`'s COMMIT 12/12/2026, & canon's reconciliation record, two notes in `DEVELOPMENT_NOTES.txt`. The brief SOP-005 asks of a version that changes a security control is present.
- **The stamps** & the rule behind each, in the notes: rule 1's next PATCH, rule 2 for the three Engine files, rule 3 for the pins, & the examples' own stamps unchanged. See *Traceability*.
- **The tools:** TR-HRProprietary's 29 entries, each CALIBRATED on 2026-12-10 & expiring 2027-01-01. #63 makes T-HRPROPRIETARY-019 & 028 PENDING for their v5.1.5 copies, blobs `5a1dc8a` & `85e3b09`, which are the drop-in's. Both are calibrated here.
- **The hand-off:** the base & how to build it, the size of the inspection, the five faults the canon chat planted, given privately, what to look at hard, the baselines & what two tools need.
- **The base,** a `git -c tar.umask=022 archive` of `5b21cc6`: SHA-256 `f2d3dff1c67a4ea355779249544d2a33f61d21c6b02af47e445822b846734c69`. 321 files & 63 folders, 312 files mode 644 & 9 mode 755, nothing group or other writable. Git tree `e63de15`.
- **The tree inspected.**
  - The drop-in over the base changes exactly its 14 files, & no mode. It is the bundle's tree, byte for byte & mode for mode.
  - Committed as it stands, it is git tree `444efbc33732a5bb51dd4d2e7c177b7a7837b52f`. The commit pushed as v5.1.5 can be checked against it.
  - `git diff --stat` against the base: 713 lines added & 106 removed.

## The hand-off's blanks, as the Owner filled them

In the inspection chat, before 19:45 EST.

- **Model & effort:** "Opus 5.5, maximum effort". Claude Opus 5.5 at maximum effort is qualified for HRProprietary by WI-002, as it stands after #64. v5.1.5 changes no code or record of ScanCore or HRProtect.
- **Open embargoes:** answered privately, in the inspection chat. See *Embargo read*.
- **A tag:** "I tagged 514 just now and will tag 515 asap". Step 8 was done.

## Where things stand

Read from the repositories at 19:45 & again at 20:22 EST. The notes give no time.

- **HRProprietary:** `main` is `5b21cc6`, as the notes say. The Owner cut the v5.1.4 tag at `5b21cc6` during this inspection, after the notes were written. The tags are v5.1.4, v5.1.1 at `6235cad` & v5.0.1 at `e30a92f`. Nothing of v5.1.5 is pushed.
- **HRConvert2:** `master` is `1b007f3`, the merge of #185 at 17:35, v4.4.7 as `c46f5bb`, git tree `8c8f8ca`, the tree REL-HRConvert2-v4.4.7 inspected. Its newest tag is still v4.4.6. The notes name v4.4.7's inspection, & not its push.
- **Purple_Team:** `main` moved from `f0c8351` to `937650a` at 19:59, with #64. #63 is open at `ff0a68f`, opened at 19:28 EST, the only open pull request.
- HRCloud3 `c4d20bd` & HRProtect `4ea61b5` did not move. ScanCore moved to `d096c62` at 19:59, adding only its release gate workflow.
- No hold is open, as the notes say.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, on assemblies T-HRPROPRIETARY-010 made from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6 with sodium & pcntl, Python 3.13.18, bubblewrap 0.9.0-1ubuntu0.3. Every output on the release matched the base's line for line, but for the counts & line numbers below & the folder each names.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Example | Every check passed | Passed | ✓ |
| T-HRPROPRIETARY-003, Starter | 38 findings, the base's by file & name. 22 of them, in `ERROR_DESCRIPTIONS.txt`, moved down 27 lines | The base's 38 | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php`, Example | Every check passed. 766 warnings & 415 errors each with a line of their own, & 774 documented warnings each with a call. The base gives 762, 415 & 771 | Passed | ✓ |
| T-HRPROPRIETARY-004, Starter | Every check passed. 739, 358 & 744, where the base gives 735, 358 & 741 | Passed | ✓ |
| T-HRPROPRIETARY-005 `--check` | 134 findings on the Example & 67 on the Starter, the base's line for line | 134 & 67 | ✓ |

T-HRPROPRIETARY-004's four new calls are the three new warnings, & the warning that attempts reached the limit, which `claimAttempt()` now raises beside `recordFailedAttempt()`.

## Suites, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, & test_starter inside T-HRPROPRIETARY-009, each by its registered command. *Upgraded* is the installation step 8 upgraded from the v5.1.4 tag, run from a copy.

| Suite | Release, Example / Starter | Base | Upgraded | Result | Matches Evidence |
| :--- | ---: | ---: | ---: | :--- | :---: |
| T-HRPROPRIETARY-011 test_events | 440 | 440 | 440 | Pass | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | 27 | 27 | Pass | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | 17 | 17 | Pass | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170, & 172 with `5e3ebc6`, v4.3.1, named | 170 & 172 | 170 & 172 | Pass | ✓. The Evidence names "the v4.3.0 kit" |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | 11 | 11 | Pass | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 | 72 | 72 | Pass | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | 201 | 201 | Pass | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 | 176 | 176 | Pass | ✓ |
| T-HRPROPRIETARY-019 test_starter | 36 | 36 | Not applicable | Pass | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 / 50 | 50 / 50 | 50 | Pass | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 / 94 | 97 / 94 | 97 | Pass | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 / 102 | 102 / 102 | 102 | Pass | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 / 149 | 149 / 149 | 149 | Pass | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 / 34 | 34 / 34 | 34 | Pass | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 / 54 | 54 / 54 | 54 | Pass | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 / 237 | 237 / 237 | 237 | Pass | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 / 94 | 94 / 94 | 94 | Pass | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 83 / 83, & 83 in each of ten more rounds on each | 65 / 65 | 83 | Pass | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 / 31 | 31 / 31 | 31 | Pass | ✓ |

- Every count but test_userkeys's is the base's, & every output matched the base's line for line but test_userkeys's total.
- From the upgraded installation every gate & suite gave the release's output line for line, but three checkers counting one more PHP file, its `config.php`.

## Calibration under SOP-007

T-HRPROPRIETARY-019 & 028 are PENDING in #63 for their v5.1.5 copies. Each fault below was planted in a copy of the assembly of its own, which differed from the assembly in that one file, by that one edit, & each copy was run by the tool's registered command.

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| T-HRPROPRIETARY-019, blob `5a1dc8a` | 36 of 36 on the Starter's assembly | S1, the Starter's Authentication Core pin left at v5.1.1: 3 of 36, exit `1`. The first is `each of the Engine's cores is the version the Starter pins`, & its detail names the cause: `Authentication Core FAILED, reports 5.1.5, requires 5.1.1`. S2, `engine.php` declaring v5.1.4 against the Starter's pin of v5.1.5: 8 failed, then `STOPPED.`, exit `4`, & its details say `The Engine component reports v5.1.4 & this core requires v5.1.5.` | 36, with S1 put back |
| T-HRPROPRIETARY-028, blob `85e3b09` | 83 of 83 on each assembly, & 83 in each of ten more rounds on each | The canon chat's five, as the hand-off gave them privately: two faults in the limit on attempts failed 6 & 1 of 83, a trade asked again making a new key 3, a pass not spent 3, & a pass's window ignored 1. Each exited `1`, as the Evidence & #63 say. The Inspector's own: I1, canon's optional number made required again, stopped it at its first trade sent with the key alone, `STOPPED. Nothing caught ArgumentCountError, "Too few arguments to function exchangeSignInKey(), 1 passed in …/test_userkeys-cli.php on line 195 and exactly 2 expected"`, exit `4`. I2 & I6, two more faults in the limit on attempts, failed 2 & 1 of 83. I5, `tradeSecret()` keyed with a constant in place of the sign in's random bytes, failed 1 of 83, `a trade's number is read only as 32 lower case hexadecimal digits, & the secret it makes needs all three of its parts`. | 83, with F1 & I6 put back |

Two of the Inspector's faults passed every check, & each is now in the entry's *Limits*:
- I3, `spendUploadPass()` taking every sign in for live: 83 of 83. Finding 4.
- I4, NCR-0014's fault, the Generation increment taken out of the password branch of `changeAccountByAdministrator()`: 83 of 83. NCR-0014.

The exact edits of every fault planted here went to the Owner privately, as the canon chat's did.

**CALIBRATED on 2026-12-12, expiring 2027-01-01:** T-HRPROPRIETARY-019 & 028's v5.1.5 copies. Their entries are updated in this pull request, which builds on #63 & carries its commit unchanged. T-HRPROPRIETARY-028's entry now names PHP's pcntl extension among its needs. Finding 5.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: v5.1.4 at `5b21cc6`, which is also the previous version, so one route covers both orders. No installation updates from HRProprietary's own tags: the kit's Example updates from HRConvert2's repository (NCR-0016 item 7). So, as for v5.1.4, the Inspector made the nearest installation.

1. **v5.1.4 installed.** The kit at the v5.1.4 tag, assembled as the Example by its own T-HRPROPRIETARY-010, copied to `/var/www/html/HRProprietary/HRConvert2` inside T-HRPROPRIETARY-009, & installed with `--config --repair` & `-fp` into `/DATA/HRConvert2/Application`.
2. **Settings & data given.** Five settings changed in its `config.php`: `$EnableAuthentication`, `$EnableAutoUpdates`, `$SignInAttemptLimit`, `$UpdateConnectionTimeout` & `$RequireCurrentDependencyApprovals`. Two accounts added with `--account --add`, one made an administrator & the other disabled. `-v` reported Engine 5.1.2 & the Authentication Core 5.1.1.
3. **Upgraded on `'latest'`.** The installation ran its own `-u`, with no target, as `$AutoUpdateTargetVersion = 'latest'` gives. The network was the one thing replaced. A curl stand-in of the Inspector's, first on `PATH`, answered GitHub's API for the latest release with v5.1.5, & the tag's tarball. It was asked those two & nothing else.
4. **The package.** The release's assembled Example with the `config.php` its own `--config --repair` writes, packed as GitHub packs a tag: one top folder, `HRConvert2-5.1.5/`, & git's modes, 664 & 775. 312 files, SHA-256 `accbca7b0ced9d4b1e34b4861c4cfe48b834f8d31271a0f883aca69d0ef5798f`.
5. **What v5.1.4's updater did:** downloaded, merged, swapped, validated & ran the new release's `-fp`. It reported `Updated to v5.1.5.` & `5 configuration setting(s) were carried over.`, & kept the previous installation in `Last-Installed-Version`.
6. **The new setting was added.** `config.php` is the one it had, with its five settings, & `--Sign In Upload Pass Window--` added with its documentation & `$SignInUploadPassWindow = 5;`, & nothing else changed. So the update adds the setting itself, as the notes expected. It does so through the package's own `config.php`: route B, below.
7. **Accounts & data survived.** `--account --list` was the same, line for line. No file in the data location was lost, & none was added but `Last-Installed-Version`. Two log files grew, & every earlier byte of each was kept.
8. **The upgraded installation is the release.** Its Application folder is the package's tree, byte for byte, but `config.php`'s five carried settings, & nothing in it is group or other writable. `-v` changed in three lines, the Engine, the Authentication Core & the component the Engine supplies, each now 5.1.5, & in the protection canary's random name.
9. **Every gate & suite passes from it,** run from a copy inside T-HRPROPRIETARY-008, as the tables above show.

**Route B, a package whose `config.php` lacks the new setting.** The same route, with route A's package less the setting's 11 lines in `config.php`, SHA-256 `145dc8974f8923e59a7c8028bc2642ebd95b37bf50c0a3f0d772c8b031232904`.
- v5.1.4's `-u` exited `1` & reported `The update failed validation & was rolled back. The previous version is running.`
- The release, run with that `config.php`, refuses with `HRConvert2-28000`, `The config.php file is missing 1 required setting(s). … Missing Variables: SignInUploadPassWindow`. That is what validation saw.
- The installation stayed v5.1.4. Its `config.php` & accounts were as they were, no data file was lost, & two logs grew, keeping every earlier byte.
- So `-u` adds a new setting only through the package's `config.php`: `mergeConfigFile()` keeps the new file's settings, & `-fp` repairs no configuration. Finding 2.

Both routes rest on the Inspector's stand-in & packages, registered nowhere, so each is a reading (NCR-0016 item 7). The tools run on the upgraded installation are registered, & their passes count. SOP-005's field test, on a real installation, remains the Owner's.

## Traceability

- **Every file is accounted for.**
  - In the CHANGELOG entry: the Authentication Core under its three lines; `engine.php` & `config-template.php` under the new setting's line; the Example's contract under its own line; both examples & `test_starter-cli.php` under the pins' line; `ERROR_DESCRIPTIONS.txt` & `ABOUT_AUTHENTICATION.txt` under the documents' line; `test_userkeys-cli.php` under its own.
  - Explained in the notes: the tests' `README.txt`, `DEVELOPMENT_NOTES.txt`, canon's reconciliation record, & `README.txt`'s rows, canon statement, history line & upgrade paragraph.
- **Every CHANGELOG line matches a change.** "The number is optional" is the default `''`. "An installation runs --config --repair once" holds for a drop-in, & step 8 shows when `-u` adds the setting without it. "ABOUT_AUTHENTICATION.txt says how the limit works" is true, & the file gains more besides, as *Diff read* says.
- **Against HRConvert2 v4.4.7 as pushed,** `c46f5bb`:
  - The Authentication Core is HRConvert2's byte for byte, but its 34 lines that say v5.1.1ur, which say v5.1.5, & canon's one change: `$tradeNonce = ''` & a sentence in its preface.
  - `test_userkeys-cli.php` is HRConvert2's T-HRCONVERT2-016, but its stamps & four calls of `exchangeSignInKey()` with the key alone, which canon's suite made before v5.1.5 & still makes.
  - The tests' `README.txt` is HRConvert2's, but its stamps & its run record.
  - `ERROR_DESCRIPTIONS.txt` gains HRConvert2 v4.4.7's 27 lines, stamps changed. The template's setting is HRConvert2's text, & `engine.php`'s model line is, but a stamp in its comment.
- **Stamps, each the rule the notes name:**
  - v5.1.5, rules 1 & 2: `engine.php`'s header & `$EngineVersion`, the Authentication Core's header & `$AuthenticationCoreVersion`, & `config-template.php`'s header. The kernel v5.1.0, the Environment & Setup Cores v5.1.2 & every other component are unchanged.
  - Rule 3: both examples pin the Engine & the Authentication Core at v5.1.5. test_starter's rows expect both. `README.txt`'s rows of the Engine, the Authentication Core & the Engine's settings, & its canon statement, name v5.1.5. Both code checkers' pin checks passed. `config.php`'s minimum stays at v5.1.0, as the rule allows.
  - `convertCore.php` & `app.php` changed only to move pins, & keep v4.3.0 & v4.3.2, as rule 2 says.
  - **The Example's contract changed to map the new setting, & keeps v4.2.7.** That is more than a pin, & rule 2's exception covers only a pin. Finding 1.
  - The tests keep their own stamps, & every document its own, as in every release before.
- **The reconciliation record against the diff.**
  - The first note names `claimAttempt()` & `withdrawAttempt()`, counts ten functions that claim first, & names the two old functions kept, each with its one caller. The code agrees: exactly ten claim first, `registerAccount()` still reads `attemptIsAllowed()` first, & `unlockAccountKeys()` counts a recovery key that unlocks nothing with `recordFailedAttempt()`.
  - The second names canon's one change & why, & what HRCloud3 must build before it asks for passes.
  - The new setting is in the notes, the CHANGELOG & `README.txt`, & the second note does not name it. The notes are half of canon's record under SOP-005, so it is recorded.
- **The freeze & the approval.** The notes record the Owner's freeze of 6:09pm & approval of 7:26pm, word for word, with each time. Every code file & the CHANGELOG entry, already stamped v5.1.5, are dated 18:06, three minutes before the freeze. Finding 7.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRProprietary` beside fresh clones of HRConvert2 `1b007f3`, HRCloud3 `c4d20bd`, HRProtect `4ea61b5` & ScanCore `d096c62`, gave **1 failure**, & the base gave the same output line for line.

- The failure is HRConvert2's `Documentation/CODING_CONVENTIONS.txt`, which differs from canon's with no `ur` stamp. It is [NCR-0024](../NCR/NCR-0024.md)'s, now that the check can fail on it, & not this release's.
- Its three `UNRECON` lines are HRCloud3's `hrconvert2-check.sh` & HRProtect's doc & message checkers, each declared & not this release's.
- v5.1.5 changes none of the manifest's shared files.

`drift_check.py` is registered in no TR file (NCR-0015), so its result is this step's reading, not counted evidence.

## Embargo read

Read against the Owner's private answer on open embargoes:
- the status notes whole, the brief, the changed-files list & the CHANGELOG entry;
- every added line of the 14 files: the code's comments, both tests' comments & labels, & every document;
- #63's register text, & this record, NCR-0026, the dated notes & the register entries this pull request adds.

The status notes & the brief are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The Inspector's reading of them, & of the text the release publishes, went to the Owner privately, in the inspection chat.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line** of the 14 files: 713 lines added & 106 removed. No file starts with a byte order mark, & no added line ends in white space, holds a tab or holds anything but ASCII.

**The Authentication Core.**
- *The limit on attempts.* `claimAttempt()`, `withdrawAttempt()` & the refusal of an attempt whose record cannot be opened or written were read whole, with every caller. Each does what `ABOUT_AUTHENTICATION.txt` & the first note say. A refused attempt counts nothing, & an attempt one subject refuses is taken back from the other. The Authentication Manager's sweep, unchanged, removes a record that holds no failure, as the document says. test_userkeys' Part 13 holds the limit, & caught the four faults planted in it.
- *A trade asked again.* `exchangeSignInKey()` releases or saves its lock on every path, & its new sanity check is consumed by `answerAuthenticationAction()`. `tradeSecret()` refuses any part that is not what a trade sends & keeps. A trade asked again is answered only while the key it handed out lives & has not been traded, & no number & no secret is kept.
- *A pass for an upload.* `issueUploadPass()` takes the lock & needs the current or previous key. `spendUploadPass()` spends a pass as it judges it, & only for a request that carries an upload. An upload that presents a pass & is not signed in is refused with 403 & reaches nothing of the application.

**Canon's one change.** `exchangeSignInKey($signInKey, $tradeNonce = '')`. A trade with the key alone keeps no random bytes & cannot be asked again, & spends a key as v5.1.4 does, & a spent key traded again still ends the sign in. The page's path always passes two values, the number or `''`, so nothing reachable from a page changes. test_userkeys holds both forms: its four calls with the key alone pass, I1 stopped it, & Part 14 holds a trade sent with `''`. HRCloud3's suites, which call it with the key alone & read two values, run as canon's own suite does.

**`ABOUT_AUTHENTICATION.txt`.** Taken from HRConvert2's file, & two pieces left out, as the notes say. Finding 3.
- *Left out:* HRConvert2's section on framing, & a line on HRConvert2 v4.4.4's page script, the worker that cannot start.
- *Taken that is not v4.4.7's:* two sections on HRConvert2's page script, from its v4.4.4 & v4.4.6. The second cites `hrconvert2-test-signin.py`'s checks 2.9 to 2.12, which canon does not carry.
- *What canon's file still lacks:* any account of the framing policy the Authentication Core has sent since v5.1.1, which NCR-0001's closure asks of every product's `ABOUT_AUTHENTICATION.txt`. HRConvert2's reconciliation file left canon to word it. Not this release's: [NCR-0026](../NCR/NCR-0026.md).

**`ERROR_DESCRIPTIONS.txt`.** Three new warnings & two entries extended, each matched to its call by T-HRPROPRIETARY-004. The entry left out, HRConvert2's warning that the help holds an empty row, is raised by HRConvert2's `engine.php` & not canon's, so leaving it out is right. An entry with no call would fail T-HRPROPRIETARY-004.

**The examples, the template & `engine.php`** change only as *Traceability* says.

**What the gates cannot see, against AUD-0003's list:**
- *Conventions 1 & 2.* No HTML is added to the core. The refusal is the Engine's JSON reply.
- *Convention 7.* The six new functions are at the top level.
- *Convention 8.* `exchangeSignInKey()`, 57 lines, gains a sanity check, & `answerAuthenticationAction()` consumes it. `claimAttempt()` & `spendUploadPass()` are 31 & 32 lines. `registerAccount()`, `signInAccount()`, `answerAuthenticationAction()` & `adoptAuthenticationIdentity()` were canon's & over 35 lines without one before, & grow by 1, 2, 11 & 9. Seen, & canon's, as REL-HRConvert2-v4.4.7 found.
- *Convention 11.* Every code change is in the CHANGELOG entry.
- *Convention 19.* One comment opens with a sentence in capitals, as the headers of three of canon's files do. The `caps` check passes, because the line is not all capitals.
- *Conventions 18 & 21.* No cookie, store or address is added. `SignInNonce` & `SignInPass` are read by `authenticationInput()`, through `sanitize()` & a pattern. `$_FILES` is only counted, & `REQUEST_TIME_FLOAT` is cast.
- *Convention 22, `escapeshellarg()` & `quickDie()`.* No command, shell argument or halt is added to the core.

**Recorded, not findings:**
- A server that hands PHP a request only once its body has arrived refuses a long upload with a pass, & the documents say so for PHP run another way. REL-HRConvert2-v4.4.7 finding 2 asked HRConvert2 to name a buffering proxy in front of Apache, & canon's text is HRConvert2's.
- One matter was sent to the Owner privately. Its detail stays out of this repository. It concerns code this release does not change, so it does not block it.

## Open items

- **NCR-0001, closed:** its closure left each product's CHANGELOG entry for the advisory & its full account in `ABOUT_AUTHENTICATION.txt` to do. Canon has neither. New [NCR-0026](../NCR/NCR-0026.md).
- **NCR-0009:** canon's `ABOUT_AUTHENTICATION.txt` now cites a tool canon does not carry. Dated note.
- **NCR-0010:** the Evidence counts only registered tools, & names its workspace scripts as readings. ScanCore's 98 cases are not so marked. Dated note.
- **NCR-0014:** open still for canon. 83 of 83 with the fault planted. Dated note.
- **NCR-0016 item 7:** step 8 ran by the same stand-in, & found that `-u` adds a setting only through the package's `config.php`. Dated note.
- **NCR-0022 item 2:** the Example's contract is a kit example's file that changed for more than a pin. Dated note.
- **NCR-0023:** canon's release gate workflow is merged at `5b21cc6`, so v5.1.5's release pull request is the first of canon's the gate reads.
- **NCR-0024:** the drift check now fails on HRConvert2's copy of the conventions, as *Drift* says. Not this release's.
- **CAPA-0002:** v5.1.5's new promises & their checks. Dated note.
- **REL-HRConvert2-v4.4.7's findings for canon:** finding 6's check was not added when canon took the core (finding 4 here). Finding 2's proxy wording is HRConvert2's to change first.
- **Holds:** none is open.
- **The notes' *Open*:** the `-u` path is confirmed by step 8, as a reading, & the WI-001 stub is filed by this pull request.

## Claim clearances, step 9

CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRProprietary, so this release re-confirms none & lapses none.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The Example's contract changed for more than a pin, & keeps its stamp.** It maps the new setting & stays v4.2.7. SOP-005 rule 2's exception covers a kit example's file that changed only to move a pin. The notes cite v5.1.1 & v5.1.2, which changed only pins. Canon kept the contract at v4.2.7 through four changes before SOP-005, while the Example's `depends.php` took canon's number at each of its changes. Neither the rule nor the Owner names this stamp. The Owner's word, before the push, under rule 5. Systemic: [NCR-0022](../NCR/NCR-0022.md) item 2. | Minor | No |
| 2 | **`-u` adds the new setting only where the package's own `config.php` holds it, & canon does not say so.** With a package whose `config.php` held it, v5.1.4's `-u` added it. With one that did not, the release refused with 28000 at validation & the update rolled back, with nothing lost. `README.txt`'s upgrade paragraph & the reconciliation note tell an application to map the setting & run `--config --repair`, & not that an application which ships a `config.php` for its updater must add the setting to it. HRConvert2's has it, & no other product both maps the sign in settings & ships a `config.php` today, so it is a note for the next that does. | Minor | No |
| 3 | **`ABOUT_AUTHENTICATION.txt` takes HRConvert2's text unevenly.** The notes leave out the framing section as not v4.4.7's, & take two sections that are not v4.4.7's either, HRConvert2 v4.4.4's & v4.4.6's page script. They leave out a v4.4.4 line as HRConvert2's own page script, & take a section of the same. The v4.4.6 section cites `hrconvert2-test-signin.py`, which canon does not carry: NCR-0009's kind. Of the three, the framing section alone describes canon's own code, & canon's file still lacks it: [NCR-0026](../NCR/NCR-0026.md). | Minor | No |
| 4 | **No check holds that a pass signs nothing in once its account is disabled or given a new password.** REL-HRConvert2-v4.4.7 finding 6 asked for one in canon's copy too when canon took the core. With `spendUploadPass()` taking every sign in for live, test_userkeys passed 83 of 83, because its check for an ended sign in signs out, which removes the record. The core calls `signInIsLive()`, so nothing is exposed. Add the check to Part 14 & plant I3. [CAPA-0002](../CAPA/CAPA-0002.md). | Minor | No |
| 5 | **T-HRPROPRIETARY-028's entry, as #63 leaves it, does not name pcntl among its needs.** v5.1.5's copy calls PHP's pcntl extension, & without it one check fails, & its detail says why. Corrected in this pull request's entry. | Minor | No |
| 6 | **The Evidence falls short of SOP-005 in four places.** The upgrade from v5.1.4 was read, not run. The model line gives no session count, as WI-002 asks. ScanCore's 98 cases come from tools registered nowhere, & are not marked uncounted as the workspace scripts are. test_kernel's 172 names "the v4.3.0 kit", kept outside any repository. Each is made good here by registered tools or step 8, & none hides a defect. NCR-0010. | Minor | No |
| 7 | **The stamps & the CHANGELOG entry came before the freeze.** Every code file, stamped v5.1.5, & `ENGINE_CHANGELOG.txt` are dated 18:06, & the Owner froze partial 2 at 6:09pm. SOP-004 step 2, a DRAFT, & AGENTS.md section 6 put stamping & the three documents after the freeze. The full suite & the planted faults came after it, which is what the freeze protects. | Minor | No |
| 8 | **The notes' opening gives no time, & leaves out what had moved.** SOP-005 has notes open with where things stand as of a stated time. HRConvert2 v4.4.7 was pushed at 17:35 & is not tagged. The v5.1.4 tag & Purple_Team #64 came after the notes. Bring the opening up to date before the notes are published. | Minor | No |
| 9 | A matter sent to the Owner privately, as *Diff read* says. | Minor | No |

## Decision

**PASS.** The archive is what its notes say it is.
- Over `5b21cc6` it changes the 14 files its list names, & no mode, & it is git tree `444efbc`.
- Every gate gives the Evidence's result, & every suite passes with the Evidence's counts on both assemblies, on the base & from an installation that v5.1.4's own `-u` upgraded with its settings, accounts & data intact. test_userkeys passed ten more rounds on each assembly.
- The Authentication Core is HRConvert2 v4.4.7's, as pushed, with canon's one change, & that change keeps every caller that passes the key alone working as before.
- T-HRPROPRIETARY-019 & 028's v5.1.5 copies are calibrated here, & each fails on faults it exists to catch, the canon chat's five among them.
- Step 8 shows `-u` adding `--Sign In Upload Pass Window--` itself, through the package's `config.php`.
- No claim clearance names HRProprietary. The embargo read found nothing that blocks.

The nine findings are minor, & none blocks: none is a defect in what v5.1.5 does, & each says why.
- Findings 2, 3 & 4 are Canon's to correct in a later release, & NCR-0026 holds what canon's documents still owe NCR-0001.
- Finding 1's stamp is the Owner's word, & finding 9 the Owner's to weigh. Finding 8 is the notes', & the Owner's read before publishing brings it up to date.
- Finding 5 is corrected here. Findings 1 & 6 add to open NCRs. Finding 7 is the Quality Manager's to weigh against SOP-004, a DRAFT.

The tag needs the Owner's acceptance, written in the release pull request, which canon's release gate reads. SOP-005 has a version carrying a security fix tagged at once once it passes & is pushed, without its week. The commit pushed should have tree `444efbc33732a5bb51dd4d2e7c177b7a7837b52f`, & TR-HRProprietary's entries take that commit.

## Owner's word on finding 1, 2026-12-12

Recorded by the Quality Manager. The Owner, in the Purple Team chat at 22:24 EST: "Stays 427 for 515 and we fix next release". The Example's contract keeps v4.2.7 for v5.1.5 under SOP-005 rule 5, & takes canon's number at its next change. Release pull request: HRProprietary #24.

## Correction, 2026-12-18

Recorded by the Quality Manager. The dated note on NCR-0023 mean the release gate record, which was issued as NCR-0023 in error & is now [NCR-0027](../NCR/NCR-0027.md). NCR-0023 is again the HRCloud3 write action's, as it was first. [NCR-0028](../NCR/NCR-0028.md) records how it happened. The rest of this record stands as written.
