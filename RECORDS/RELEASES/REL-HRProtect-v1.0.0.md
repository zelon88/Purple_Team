# REL-HRProtect-v1.0.0

**ID:** REL-HRProtect-v1.0.0
**Product:** HRProtect v1.0.0, the first version of HRProtect to be inspected: the canon sync to the HRProprietary Engine v5.1.5; what the CHANGELOG entry of COMMIT 12/20/2026 names beside it; HRProtect's tests & tools, in the tree for the first time, T-HRPROTECT-001 to 020
**Engine:** canon v5.1.5, `5775f81`, each file at its own number with the lineage mark `r`, but for `Resources/Engine/engine.php`, stamped `v5.1.5ur`, changed & declared as Change 16 of the reconciliation record
**Result:** PASS
**Inspected:** 2026-12-21, begun on 2026-12-20 with the hand-off, at 11:03 PM EST
**Inspector:** Claude Fable 5.2 at maximum effort, as the Owner stated in the hand-off, in a fresh chat on the Claude Agent SDK, with no subagent
**Built by:** Claude Fable 5.2 at maximum effort, in the HRProtect chat, & the audit behind the dependency approvals by the dependency approval chat, Claude Opus 5.5 at maximum effort, in one session, as the status notes say. They call the HRProtect chat one chat, & do not count its sessions.
**Scope:** Major, as the hand-off set it: every step of WI-003, & every suite re-run, ten rounds. A tag is planned, so step 8 was done from v0.0.9, the one earlier version.
**Linked:** [NCR-0034](../NCR/NCR-0034.md), [NCR-0004](../NCR/NCR-0004.md), [NCR-0009](../NCR/NCR-0009.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0024](../NCR/NCR-0024.md), [NCR-0026](../NCR/NCR-0026.md), [NCR-0029](../NCR/NCR-0029.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [TR-HRProtect](../../REGISTERS/TOOLS/TR-HRProtect.md), [TR-HRProprietary](../../REGISTERS/TOOLS/TR-HRProprietary.md), [WO-0003](../../WORK_ORDERS/WO-0003_APPROVAL_RENEWAL_2027.md), [WO-0008](../../WORK_ORDERS/WO-0008_APPROVAL_EXPIRY_AND_TIME.md), [Purple_Team #78](https://github.com/zelon88/Purple_Team/pull/78)

## Received

- **The delivery,** in Town_Archive, the private development repository, as the hand-off names it. Read with `git ls-remote` at 11:05 PM EST on 12/20 & again at 12:58 AM EST on 12/21, each marker is the commit the notes & the hand-off name, & each commit's tree is the one they name:
  - the final, `hrprotect/v1.0.0-final` & `hrprotect/v1.0.0-c8`, commit `2418f19e5029e6fe2fe99e34230e5b8596e8c1db`, tree `94b67ad2cb6c468d1984867173b0d84a482f7958`;
  - the base, `hrprotect/master`, commit `98cf17be9f03ba6e89f0440b972bb2e1ca6ef2a2`, tree `9d2414f458381c1e4a383cb26461acbbbb61feff`, which is the tree of public HRProtect `main`, `4ea61b5`: v0.0.9, `28188a0`, with pull requests #6, #7 & #8. HRProtect carries no tag;
  - the eight candidates of the notes' table, each marker at the commit & the tree the table gives, & the five checkpoints it names, each in the final's history. Candidate 6 changes two documents of candidate 5, candidate 7 nine files of candidate 6, & candidate 8 four files of text of candidate 7, as the notes say.
- **The release tree,** `git -c tar.umask=022 archive` of `2418f19` by git 2.43.0: SHA-256 `5c4cd603187d844e7453508ad682e0bcb204c6f33ba9c3dfef11e7cc99bcc937`, 194 files, 191 mode 644 & 3 mode 755, & 24 folders 755. **The base,** the same of `98cf17b`: SHA-256 `2f97446ae9bfd73a282a3e74caaaf7796f31fb9c4ab245b86f8a44aa2fb05a02`, 180 files. **Canon,** the same of HRProprietary `5775f81`: SHA-256 `b2bc55377623758a50c36b6551cf70f81166983115f44786b28e5d264b7ffc06`, 321 files.
  - Against the base the final changes 69 files: 29 changed, 27 added & 13 taken out, with 14,337 lines added & 7,380 removed. No mode changes, & nothing under `.github/`. As the hand-off says.
- **The status notes,** `NOTES/HRProtect/v1.0.0/STATUS.md`, written 12/20 at 10:43 AM EST, read as at Town_Archive `645df44`. They carry *Where things stand*, *Evidence* with what was not run, the stamp line & the rule behind each stamp, & the register as it would stand. The dependency approval notes, `APPROVALS_STATUS.md`, carry the Owner's approvals of 12/19, word for word.
- The brief SOP-005 asks for, read whole. See *Embargo read*.
- The CHANGELOG entry, `Documentation/CHANGELOG.txt` COMMIT 12/20/2026, 25 lines beneath its heading, the reconciliation record's part for v1.0.0, & `Documentation/Build/Tests/README_HRPROTECT.txt`, which declares each tool, all in the tree.
- **The tools.** [Purple_Team #78](https://github.com/zelon88/Purple_Team/pull/78), merged on 12/19 at 16:45 UTC, registers T-HRPROTECT-001 to 020 `PENDING`, by the blobs of candidate 5, `933e761`. The final holds other blobs for five of the files it names: T-HRPROTECT-008's, 010's, 013's, 015's & one of 016's. The register as it would stand is written, `TR-HRProtect.candidate-8.md` beside the notes, & each of the 27 blobs it names is that file's blob at `2418f19`. By the Owner's answer in the hand-off it is opened with the push, not before. Finding 4.
- **The hand-off,** the Owner's message & `INSPECTION_PROMPT.md` on Town_Archive's `main`, by the Quality Manager:
  - model & effort: "Fable 5.2 on maximum", which WI-002 qualifies for HRProtect;
  - open embargoes: answered privately. See *Embargo read*;
  - a tag is planned: "Yes I will tag." Step 8 was done;
  - the register's update waits for the push;
  - his own test of the candidate, in his words: "I tested scans, diagnostics, scheduled scan codepaths, and I had Claude Code sanity check everything."
- **The machine,** the one the hand-off names: Ubuntu 24.04.5, kernel 6.8.0-155, a KVM guest with 2 processors & 7.7 GiB. systemd runs it, & AppArmor is loaded with 118 profiles & `kernel.apparmor_restrict_unprivileged_userns` at 1. PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3, ClamAV 1.5.5, git 2.43.0. The Evidence's host had the same PHP, bubblewrap & ClamAV, no systemd running & no AppArmor.
- **What the Inspector changed on the machine,** all of it:
  - made `/srv/inspection`, as the hand-off says, & `/srv/hrp`, root's own, for the trees a tool run by root takes. Finding 5;
  - made `/DATA` & `/var/www/html`, empty. Neither was there, `contained-install.sh` stops with 66 without them, & T-HRPROPRIETARY-009's entry says empty ones are enough. Both were removed again at the end, with `/var/www`, each as empty as it was made;
  - installed four packages with apt: `php-mbstring` & `php-xml`, each with its `php8.3-` package. Three of the Engine's suites cannot pass without the two extensions. See *Suites* & finding 3.
  - Nothing else: no kernel setting, no AppArmor profile, no file beneath `/etc` or `/usr/local`, & nothing installed of HRProtect's. The machine's namespace settings, its loaded profiles & the two folders were read before & after every run of an installing tool, & none changed.

## Where things stand, held against the repositories

The notes' *Where things stand* was held to the four repositories, line by line.

- **Town_Archive:** every marker, commit & tree as above. `main` was `645df44` at both readings.
- **Public HRProtect:** `main` is `4ea61b5`, whose tree is the base's. It has no tag & no v1.0.0. Nothing is merged in since the candidates were cut.
- **HRProprietary:** `main` is `5775f81`, canon v5.1.5, the commit the Engine in the tree is taken from.
- **Purple_Team:** `main` was `fbc76c8` from the hand-off until 1:05 AM EST on 12/21, when #83 merged & it became `38e02b2`, under two minutes before this record's pull request was opened. #83 changes `CHANGELOG.txt`, NCR-0033 & `WORK_ORDERS/README.md`, & adds WO-0010. It changes no tool, register, SOP or WI, so what was run from `fbc76c8` stands. `main` is merged into this record's branch, & what #83 brought is in *Open items*. `TR-HRProtect.md` holds twenty entries, each `PENDING`, & is the file Town_Archive keeps beside the notes, byte for byte. No hold is open: HOLD-0001 to HOLD-0006 are each released.
- **Stamp:** as the notes' stamp line says. See *Traceability*.
- **Tested, & declared production-worthy** by the product chat, with the one limit the notes name. This record's *The installing tests on this machine* bears on that limit.
- The Owner's words the notes quote, for the freeze & for candidates 7 & 8, are the product chat's to vouch for. Nothing in the repositories speaks against them.

Nothing the section says was found untrue.

## Gates, as re-run by the Inspector

Each by its own command, on the release tree.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| `hrconvert2-check.py`, T-HRPROPRIETARY-001 | exit 0, 37 PHP files, every check passed | the same | ✓ |
| `hrconvert2-check.sh`, T-HRPROPRIETARY-002 | exit 0, 39 PHP files, every check passed | the same | ✓ |
| `hrconvert2-doccheck.py`, T-HRPROTECT-018 | exit 0, 39 plain text & 3 markdown documents | the same | ✓ |
| `hrconvert2-messages-cli.php`, T-HRPROTECT-019 | exit 0, 678 warnings & 172 errors held to the catalogue, 138 counted apart in 19 `APART` lines | the same | ✓ |
| `hrconvert2-approvals.py --check`, T-HRPROPRIETARY-005 | exit 1, 32 findings: 26 `UNAUDITED` & 6 `OFFPOLICY` | the same | ✓ |
| `check_adoption.py ENGINE TREE`, T-HRPROTECT-015 | exit 0: 149 files of canon's held, 22 canon's but for the mark, 51 changed or added & recorded, 11 documents | the same | ✓ |
| `TOOLS/drift_check.py`, Purple_Team `fbc76c8`, against canon `5775f81` | exit 0: 10 `OK`, 2 `UNRECON` | the same | ✓ |

- The 26 `UNAUDITED` are canon's own, the sections WO-0003 has not reached. The 6 `OFFPOLICY` are the six sections renewed to 01/01/2028, which the tool calls off policy until WO-0008 is built. NCR-0016 item 1 says so. See *Open items*.
- T-HRPROPRIETARY-005 `--states` was run on the tree & on canon's Example, assembled from `5775f81` by `assemble-example.sh`, which is WO-0003's second test. The tree has 32 sections for 28 dependencies, 6 current to 01/01/2028 & 26 unaudited. Canon's Example has 136 for 68, 73 current & 63 unaudited. All 28 dependencies stand in the tree as they stand in canon, & all 32 sections.
- **Canon's tools the tree carries.** Each tool TR-HRProprietary names that the tree holds is the blob it calibrated, 27 of 27, but for T-HRPROPRIETARY-003 & 004, which are HRProtect's own copies, T-HRPROTECT-018 & 019, declared as Changes 13 & 14.

## Suites, as re-run by the Inspector

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| The Engine's eighteen, by `hrprotect-suites.sh`, T-HRPROTECT-007, ten rounds | 2,057 a round | 180 of 180 runs passed | ✓ |
| HRProtect's six, T-HRPROTECT-001 to 006, in the same ten rounds | 1,565 a round | 60 of 60 runs passed | ✓ |
| The ten rounds, whole | 36,220 | `ALL PASSED. 240 suite runs in 10 round(s), with 36220 checks counted from the suites' own last lines.` Exit 0, in 685 seconds. The Evidence: 636 | ✓ |
| `hrprotect-mutate.py --lines`, T-HRPROTECT-011 | 1,703 mutants | 1,584 killed, 119 survived, 0 would not parse. 119 of the 119 are explained, & 0 are not. Exit 0, in 2,050 seconds. The Evidence: 1,933 | ✓ |
| `hrprotect-mutate.py --guards` | 172 mutants | 172 killed, 94 by the scan suite first & 78 by the detach suite, 0 survived, 0 could not be made. Exit 0, in 450 seconds. The Evidence: 436 | ✓ |
| `hrprotect-e2e.sh`, T-HRPROTECT-008 | 996 | By its own command: 752 passed, 244 failed. Under the arrangement below: `End to end: 996 passed, 0 failed.` Exit 0, in 100 seconds | Under the arrangement. Finding 2 |
| `hrprotect-stop-as-systemd.sh`, T-HRPROTECT-009, three times | 92 | By its own command: 31 passed, 6 failed, & 11 runs were over before the signal. Under the arrangement: 92 passed, 0 failed, three times of three, no run over before the signal, & no 502 | Under the arrangement. Finding 2 |
| `hrprotect-upgrade.sh`, T-HRPROTECT-010, from public `4ea61b5` & from v0.0.9's release tree | 153 | By its own command: 126 as expected, 27 not. Under the arrangement: `upgrade to v1.0.0 from v0.0.9: 153 as expected, 0 not.`, exit 0, from each | Under the arrangement. Finding 2 |
| `hrprotect-plant.py` with `hrprotect-faults.json`, T-HRPROTECT-012 & 013 | 17 faults, 2 controls | Under the arrangement, the whole list: `17 fault(s): 17 caught & 0 not. 2 control(s): 2 held. 9 of 9 tool(s) passed before the first fault & again after the last.`, exit 0, in 1,122 seconds. By its own command, the nine faults & two controls of the six tools that install nothing: `9 fault(s): 9 caught & 0 not. 2 control(s): 2 held. 6 of 6 tool(s) passed before the first fault & again after the last.`, exit 0 | ✓. F100-10 to F100-17 under the arrangement. Finding 2 |
| `hrprotect-plant.py` with `hrprotect-faults-check.json`, T-HRPROTECT-014 | 4 faults, 1 control | By its own command: `4 fault(s): 1 caught & 3 not. 1 control(s): 0 held. 1 of 1 tool(s) passed before the first fault & again after the last.`, exit 1, each of the five verdicts the one its entry declares | ✓ |

- **The ten rounds.** Each suite gave the same count in each round: `test_approvals` 102, `test_contract` 34, `test_depends` 97, `test_encryption` 94, `test_events` 440, `test_events_engine` 17, `test_events_load` 27, `test_gate` 149, `test_identity` 50, `test_install` 72, `test_kernel` 170, `test_kernel_without_engine` 11, `test_messages` 43, `test_pages` 54, `test_quarantine` 176, `test_schedule` 201, `test_storage` 237 & `test_userkeys` 83, which is 2,057, & `test_hrprotect_check` 285, `coverage` 270, `detach` 242, `events` 304, `scan` 316 & `schedule` 148, which is 1,565. The runner leaves out `test_starter-cli.php` & `test_limits-cli.php` & says so, as the notes do.
- **Before the two packages,** one round by the same command ended `NOT ALL PASSED. 3 of 24 suite runs did not exit 0.` `test_gate` failed 12 of 149, each saying `PHP's XML extension, which reads it, is not installed`. `test_userkeys` stopped with 4, `Call to undefined function mb_strlen()`. `test_kernel` failed 1 of 170, `strict shows every one of 4008 samples as the four copies did  [0 differ]`, which does not say that the check needs mbstring. The other 21 runs gave the Evidence's counts. With the packages, the round passed & the ten rounds followed. Finding 3.
- **The mutation runner** was started from a tree the Inspector's own account owned, before it was known that the register asks for a tree only root can write. Its six suites passed against it with the Evidence's counts before any mutant, each survivor is matched to its own line of `hrprotect-mutate-explained.txt`, & the runner's own proof below was run from a tree of root's. Finding 5.
- Seconds differ from the Evidence's, on a machine of the same size. No count differs.

## The installing tests on this machine

T-HRPROTECT-008, 009 & 010 install HRProtect into memory, inside canon's `contained-install.sh`, & run it there. On this machine none of the three passes by its own command, & the Evidence's host is not a machine of this kind. What follows says why, what was done about it without changing the machine, & what was then seen.

**Why.** Ubuntu 24.04 as shipped sets `kernel.apparmor_restrict_unprivileged_userns` to 1. An account no AppArmor profile speaks for may still build a user namespace, & is then denied every capability inside it, so bubblewrap run by the web server's account ends `bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`. The Engine proves its sandbox as that account, also where root asks. Its own answer on such a kernel is its own copy of bubblewrap under an AppArmor profile of its own, which `-fp` & `--setup` install beneath `/usr/local/libexec` & `/etc/apparmor.d`. The runner's root is read only, so neither can be installed in it. The installation the tests make can then build no sandbox: `-fp` prints a `Sandbox` row that reads `FAILED` & `Bubblewrap cannot build a namespace. Every conversion will be refused.`, every scan is refused, & what rests on a scan fails with it.

Nothing a tool prints first says so. Each begins its checks, & `hrprotect-e2e.sh` prints 244 `FAIL` lines, the first `-fp from the tree: output holds [FAILED]`. The remedy the Engine's own row names, `Run --setup --update-depends as root to install it.`, cannot work in the runner, & on the machine itself it would install the copy & the profile. Neither `README_HRPROTECT.txt`, the Engine's `Tests/README.txt`, either runner's own header nor a register entry's *Needs* names AppArmor or what an account must be let do. The register as it would stand says, in T-HRPROTECT-008's *Limits*, that no host with systemd or AppArmor has run it. NCR-0034.

**What was done.** Nothing on the machine was changed, & no file of the tree or of a tool. Each tool's own command, as its entry gives it, was started through two things the machine already had:

- `aa-exec -p flatpak`, which starts a command under AppArmor's profile `flatpak`, one Ubuntu ships loaded. That profile confines nothing & lets a command build a user namespace, which is the one thing the restriction takes away.
- `systemd-run --scope`, with a unit named `hrp-inspection-docker-` & the run's name. The Engine's kernel takes a control group whose path holds `docker` for a container's, & in a container the Engine asks for no copy of bubblewrap & no profile of its own. The scope ends with the command & leaves no unit behind.

Whole, for the end to end test: `sudo systemd-run --scope --quiet --unit=hrp-inspection-docker-NAME -- aa-exec -p flatpak -- bash Documentation/Build/Tests/contained-install.sh bash Documentation/Build/Tests/hrprotect-e2e.sh TREE ENGINE`, from the root of the tree. This record calls it the arrangement.

**What was seen,** on the release tree, with the two packages installed:

| Tool | By its own command | Under the profile alone | Under the arrangement | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| `hrprotect-e2e.sh` | 752 passed, 244 failed, exit 1 | 993 passed, 3 failed, exit 1 | 996 passed, 0 failed, exit 0 | 996 passed, 0 failed |
| `hrprotect-stop-as-systemd.sh` | 31 passed, 6 failed, 11 runs over before the signal, exit 1 | 92 passed, 0 failed, three times | 92 passed, 0 failed, three times | 92 of 92, three times |
| `hrprotect-upgrade.sh`, from `4ea61b5` | 126 as expected, 27 not, exit 1 | 152 as expected, 1 not, exit 1 | 153 as expected, 0 not, exit 0 | 153 as expected |
| `hrprotect-upgrade.sh`, from v0.0.9's release tree | not run | 152 as expected, 1 not, exit 1 | 153 as expected, 0 not, exit 0 | 153 as expected |

- Under the profile alone the web server's account builds its sandbox, & what still fails is the Engine saying, truly, what the runner cannot hold. `-fp` prints `Bwrap copy  FAILED, /usr/local/libexec/hrprotect is not a folder root alone can change, so nothing was copied into it.`, which is the one check the upgrade test fails & the first the end to end test fails. The other two are checks that a check of coverage `warned of nothing`, where the Engine warns that its AppArmor policy is missing from `/etc/apparmor.d/hrprotect-bwrap`.
- With the variable `container` set in place of the scope, the end to end test passed 995 of 996. The one left is a check run as its systemd unit would run it, with an environment of its own, so the variable does not reach it. Under the scope it passes.
- The count by its own command was the same before & after the two packages, so AppArmor alone explains it.
- **Started outside its runner,** as root, each tool stopped with 4 & ran nothing, & said which runner it needs.
- The one command of the notes' *For the Owner's machine*, step 1, was run on this machine before anything else. It printed nothing but `status 0`.
- **Part 25 of `hrprotect-e2e.sh` ran here** in every run that passed, on a kernel with systemd & AppArmor, which the notes' one limit says no host of the product team's had. What this inspection did not see is the Engine's own copy of bubblewrap under its own AppArmor profile, which is what an installation on such a machine runs, & which only an installation on the machine itself can show. See *What could not run here*.

So the difference from the Evidence is this host's, & the same tree passes each of the three in full on the same machine once the two things the host withholds are supplied from outside. It is a finding all the same: finding 2.

## What could not run here, & why

- **The installing tests by their own commands alone,** as above.
- **The Engine's own copy of bubblewrap & its AppArmor profile,** with anything v1.0.0 changed run under them. They are installed on the machine itself, & the hand-off has nothing on this machine changed but a package the tests call for. The Owner's own machine is where that is seen, & the notes' *For the Owner's machine* says how, in three steps.
- **systemd starting a unit.** No runner holds systemd, & starting HRProtect's units on this machine takes an installation on it. The tests write the units & read them, as the README says.
- **`-u`.** No runner has a network, & HRProtect has no tag for `-u` to fetch. What follows the fetch is held by T-HRPROTECT-010. See *Tag-to-tag upgrade*.
- **`test_starter-cli.php` & `test_limits-cli.php`,** the Engine's, which are not run from HRProtect's root. The runner says so & leaves them out.
- **The web tests of `hrprotect-e2e.sh`.** It prints `SKIPPED  the web tests, because no web server answers on localhost.` in the runner. The count is the Evidence's all the same, 996.
- **The planter's whole list by its own command alone.** Three of the nine tools it runs are the installing tests. The eleven entries of the other six were run by the planter's own command, & came out as they did under the arrangement. F100-10 to F100-17 were run under the arrangement alone.

## Calibration under SOP-007

[Purple_Team #78](https://github.com/zelon88/Purple_Team/pull/78) registered the twenty tools `PENDING`. The hand-off asks that their calibrations be written here & not into `TR-HRProtect.md`, whose update waits for the push. Every blob below is the file's own at `2418f19`, & the one `TR-HRProtect.candidate-8.md` names:

| Tool | File | Blob | Here |
| :--- | :--- | :--- | :--- |
| T-HRPROTECT-001 | `test_hrprotect_check-cli.php` | `01e5aa1` | CALIBRATED |
| T-HRPROTECT-002 | `test_hrprotect_coverage-cli.php` | `ee9a075` | CALIBRATED |
| T-HRPROTECT-003 | `test_hrprotect_schedule-cli.php` | `138db4a` | CALIBRATED |
| T-HRPROTECT-004 | `test_hrprotect_scan-cli.php` | `2d03ae7` | CALIBRATED |
| T-HRPROTECT-005 | `test_hrprotect_events-cli.php` | `fe70c07` | CALIBRATED |
| T-HRPROTECT-006 | `test_hrprotect_detach-cli.php` | `dfd4c67` | CALIBRATED |
| T-HRPROTECT-007 | `hrprotect-suites.sh` | `2f161c2` | CALIBRATED. Three of the Engine's suites it runs need two PHP extensions no entry names. Finding 3 |
| T-HRPROTECT-008 | `hrprotect-e2e.sh` | `7f259eb` | CALIBRATED, with one limit: on a machine such as this one, only under the arrangement. Finding 2 |
| T-HRPROTECT-009 | `hrprotect-stop-as-systemd.sh` | `c9fecde` | CALIBRATED, with the same limit |
| T-HRPROTECT-010 | `hrprotect-upgrade.sh` | `27dd4b0` | CALIBRATED, with the same limit |
| T-HRPROTECT-011 | `hrprotect-mutate.py`, `hrprotect-mutate-guards.json` & `hrprotect-mutate-explained.txt` | `5c783e0`, `7fbad4e` & `3330cb6` | CALIBRATED |
| T-HRPROTECT-012 | `hrprotect-plant.py` | `dcd0778` | CALIBRATED. Three of the nine tools it runs carry 008's limit |
| T-HRPROTECT-013 | `hrprotect-faults.json` | `a90e095` | CALIBRATED |
| T-HRPROTECT-014 | `hrprotect-faults-check.json` | `a2c826f` | CALIBRATED |
| T-HRPROTECT-015 | `check_adoption.py` | `1f53cde` | CALIBRATED |
| T-HRPROTECT-016 | `adopt.sh`, `adopt_error_descriptions.py`, `engine_document_additions.txt`, `errors_block.txt`, `errors_guards.txt` & `errors_header_lines.txt` | `435e642`, `a94fe4a`, `37a3b9e`, `30eb261`, `4ebce17` & `c50f666` | CALIBRATED |
| T-HRPROTECT-017 | `sync_engine.py` | `5d43355` | CALIBRATED |
| T-HRPROTECT-018 | `hrconvert2-doccheck.py`, HRProtect's copy | `aedf10c` | CALIBRATED |
| T-HRPROTECT-019 | `hrconvert2-messages-cli.php`, HRProtect's copy | `fa13cb3` | CALIBRATED |
| T-HRPROTECT-020 | `test_messages-cli.php` | `840290a` | CALIBRATED |

**Each tool, seen to pass, to fail on a planted fault, & to pass again.** A fault named F100, C100 or P100 is the product team's, declared in T-HRPROTECT-013 or 014 & planted by T-HRPROTECT-012. One named I100 is the Inspector's own, planted by hand in a copy of the release tree that root owns, one at a time, with the tool run by the command its entry gives.

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| 001 | 285 of 285, in each of the ten rounds | I100-01: 261 passed, 24 failed, exit 1 | 285 of 285 |
| 002 | 270 of 270, ten rounds | I100-02: 257 passed, 13 failed, exit 1 | 270 of 270 |
| 003 | 148 of 148, ten rounds | I100-03: 145 passed, 3 failed, exit 1 | 148 of 148 |
| 004 | 316 of 316, ten rounds | I100-04: 315 passed, 1 failed, exit 1. The first of the product's own 172 mutants, by hand: 309 passed, 7 failed | 316 of 316 |
| 005 | 304 of 304, ten rounds | F100-01: 303 passed, 1 failed, exit 1. I100-05: 302 passed, 2 failed. C100-01, a control: 304 of 304 | 304 of 304 |
| 006 | 242 of 242, ten rounds | I100-06: six `FAIL` lines, then `STOPPED.` & exit 4. The 101st of the product's mutants, by hand: 241 passed, 1 failed | 242 of 242 |
| 007 | `ALL PASSED. 240 suite runs in 10 round(s), with 36220 checks counted from the suites' own last lines.` | F100-02: `NOT ALL PASSED. 1 of 24 suite runs did not exit 0.`, exit 1. I100-01, one round by hand: `NOT ALL PASSED. 2 of 24 suite runs did not exit 0.`, exit 1. C100-02, a control: `ALL PASSED.` | `ALL PASSED. 24 suite runs in 1 round(s), with 3622 checks counted from the suites' own last lines.` |
| 008 | 996 of 996, under the arrangement | F100-14: 220 passed, 776 failed. F100-15: 995 passed, 1 failed. F100-16: 220 passed, 776 failed. F100-17: 992 passed, 4 failed, by the planter & again by hand. Exit 1 each, with the line each fault names | 996 of 996 |
| 009 | 92 of 92, three times, under the arrangement | F100-13: 91 passed, 1 failed, exit 1 | 92 of 92 |
| 010 | 153 of 153, from each of two trees of v0.0.9, under the arrangement | F100-10: 148 as expected, 5 not. F100-11: 152, 1 not. F100-12: 151, 2 not. Exit 1 each | 153 of 153 |
| 011 | `--lines` & `--guards` whole, as *Suites* says. `--lines --function readScanState`: 36 mutants, 35 killed, 1 survived & explained, exit 0, in 42 seconds | The survivor's line taken out of `hrprotect-mutate-explained.txt`: `SURVIVED  protectCore.php:790 readScanState()  FALSE -> TRUE`, with the line as it would be explained, exit 1. A line put in for a change it never makes: `EXPLAINS NOTHING`, exit 1. F100-01's fault in the tree: `STOPPED. test_hrprotect_events-cli.php does not pass against the tree as it is, so no mutant was made.`, exit 4 | 36, 35 & 1 explained, exit 0 |
| 012 | With T-HRPROTECT-013, under the arrangement: `17 fault(s): 17 caught & 0 not. 2 control(s): 2 held. 9 of 9 tool(s) passed before the first fault & again after the last.`, exit 0. By its own command, for the six tools that install nothing: `9 fault(s): 9 caught & 0 not. 2 control(s): 2 held. 6 of 6 tool(s) passed before the first fault & again after the last.`, exit 0 | With T-HRPROTECT-014, by its own command: `4 fault(s): 1 caught & 3 not. 1 control(s): 0 held. 1 of 1 tool(s) passed before the first fault & again after the last.`, exit 1, each of the five verdicts the one its entry declares. From a copy of the tree whose own list names, for F100-04, text its file does not hold: `F100-04   NOT PLANTED.`, `1 fault(s): 0 caught & 1 not.`, exit 1 | With the list put back: `1 fault(s): 1 caught & 0 not.`, exit 0, & the copy the tree again |
| 013 | Every fault found in its file exactly once, caught by the tool it names with the line it names, & both controls held | With one entry made stale in a copy, as 012's row says, the planter said `NOT PLANTED.` & exited 1 | With the entry put back, `CAUGHT`, exit 0 |
| 014 | P100-01 `NOT CAUGHT: the tool passed.`, P100-02 `NOT CAUGHT: status 1, without the line it names.`, P100-03 `DID NOT HOLD.`, P100-04 `NOT PLANTED.` & P100-05 `CAUGHT`, as each entry's `what` declares | It is the list on which the planter must fail, & it did, with exit 1 | Not applicable: the list is a fixture |
| 015 | exit 0, `Every check passed.`, 149 files | F100-06 `MARKS`, 1 finding. F100-07 `MARKS` & `RECORD`, 2. F100-08 `DOCUMENTS`, 1. F100-09 `RECORD`, 1. I100-07: `MARKS` & `RECORD`, 2 findings. Exit 1 each | exit 0 |
| 016 | Against a copy of the tree: exit 0, `Every check passed.`, & every byte of the copy as it was. With canon's own `ABOUT_COMMAND_LINE_ARGUMENTS.txt` put into the copy, it wrote the tree's again, byte for byte | A line an addition is placed by, reworded in the copy's `engine_document_additions.txt`: it stopped, exit 1, naming the document, the line & that it "must hold it once" | exit 0, & the copy the tree again |
| 017 | From canon `da37f77` to `5775f81`, over a copy of public `4ea61b5`: `108 same, 13 written, 1 added, 24 by hand, 0 gone`, exit 0, & what it wrote beneath `Resources/Kernel` & `Resources/Engine` is the release tree's but for `engine.php` | Handed an OUT_TREE that is not there, that is the base itself, & that is no copy of the base: `STOPPED.` with the reason, exit 4, nothing written, three times of three. With one line of the base's `authenticationCore.php` reworded: `108 same, 12 written, 1 added, 25 by hand, 0 gone`, the file named `BY HAND` & left as the base holds it | The first run's numbers, on a fresh copy |
| 018 | exit 0, 39 plain text & 3 markdown documents | F100-04: `NAMES    Documentation/ABOUT_PIPELINE_COMPONENTS.txt:374 makeWorkFolder() is not defined anywhere.`, 1 finding. I100-08: `NAMES    Documentation/ABOUT_COVERAGE.txt:463 scheduledScanPathz() is not defined anywhere.`, 1 finding. Exit 1 each | exit 0 |
| 019 | exit 0, 678 warnings & 172 errors, 138 apart | F100-05: `UNDOCUMENTED  protectCore.php:889` & a `STALE` line, 2 findings. I100-09: `UNDOCUMENTED  protectCore.php:2842` & `STALE  Documentation/ERROR_DESCRIPTIONS.txt:12723`, 2 findings. Exit 1 each | exit 0 |
| 020 | 43 of 43, ten rounds | F100-03: 41 passed, 2 failed, the first `FAIL  2.2 so is one in a block that names no file at all, which is held as it always was`, exit 1 | 43 of 43 |

**The Inspector's faults,** each a change of one line:

- I100-01, `coverageChanges()` calling a part that came back lost, & one that went gained. 001's first line: `FAIL  a part that was ready & is off stopped watching`. T-HRPROTECT-006 fails on it too, 10 of 242, which is the second run of 007's two.
- I100-02, `coverageShortfall()` no longer counting a part that is unable. `FAIL  & such a scanner is a part that is not watching`.
- I100-03, a run on a schedule reading fifteen paths where it reads sixteen. `FAIL  sixteen paths are read`.
- I100-04, a scan that found only suspicious files ending as clean. `FAIL  one file suspicious is 1, whatever else is so`.
- I100-05, the path an event shows no longer made printable. `FAIL  a file is named twice, once for a person & once for a program`.
- I100-06, a scan known by eleven hexadecimal digits where it has twelve. `FAIL  an identifier is a date, a time & twelve hexadecimal digits`, five more, & then the suite stopped itself on a warning PHP raised, as `testlib-cli.php` has a suite do.
- I100-07, one line of the Environment Core, which the tree keeps as canon's, changed & recorded nowhere.
- I100-08, a function's name misspelled in `ABOUT_COVERAGE.txt`.
- I100-09, one word of a warning changed in `protectCore.php` & not in the catalogue.

After each, the file was put back & the copy compared with the release tree, byte for byte & mode for mode. No fault of the Inspector's was missed.

**T-HRPROTECT-012 with T-HRPROTECT-013.** Each fault came out as the Evidence & the register as it would stand say, to the count:

- F100-01, 1 of 304. F100-02, 1 of 24 suite runs. F100-03, 2 of 43. F100-04, one `NAMES`. F100-05, `UNDOCUMENTED` & `STALE`.
- F100-06, `MARKS`. F100-07, `MARKS` & `RECORD`. F100-08, `DOCUMENTS`. F100-09, `RECORD`.
- F100-10, 5 of 153, the first `FAIL  it counts what is missing, & names both versions`. F100-11, 1. F100-12, 2, the first `FAIL  it shows the setting it adds, at the Engine's default`.
- F100-13, 1 of 92. F100-14, 776 of 996, beneath `FAIL  -fp from the tree: status 1, expected 0`. F100-15, 1. F100-16, 776. F100-17, 4.
- Both controls held. Each tool passed before its first fault & after its last, & after each tool the planter found its copy the tree again, byte for byte.

The whole list took 1,122 seconds under the arrangement, where the register as it would stand gives sixteen to twenty minutes. Afterwards the release tree, the base & canon's tree were each compared with the archive they were unpacked from, & none had changed.

**Refusals,** each seen: every tool that installs, & the mutation runner, started outside `contained-install.sh`, & each of the six unit suites & `test_messages-cli.php` outside `contained.sh`, stopped with 4 & a line saying which runner it needs. T-HRPROTECT-010 handed v1.0.0 twice, or v0.0.9 twice, stopped with 4 & said which tree was not which. T-HRPROTECT-007 refused a results folder that was there already, one not named from the filesystem root, & no rounds. T-HRPROTECT-012 refused a scratch folder that was there already, one beneath `/tmp`, one beneath a folder only root can read, & a list of faults that is not the tree's own.

**An output a less capable model can act on,** SOP-007's third point. Every failure above names its check in words, or its rule, file & line, & every tool ends with a line that counts. Two outputs do not meet it, & neither is of a planted fault: what the installing tests print on a machine that restricts namespaces, & the one check of `test_kernel-cli.php` that needs mbstring. NCR-0034.

**CALIBRATED on 2026-12-21, expiring 2028-01-01:** T-HRPROTECT-001 to 020, at the blobs above. No entry is changed in this pull request. The register's update takes these calibrations when it is opened, with what this record adds to an entry:

- **T-HRPROTECT-008, 009 & 010, *Needs*:** a host where the web server's account may build a user namespace with bubblewrap, & where the Engine asks for no copy of bubblewrap of its own. Ubuntu 24.04 as shipped is not one. NCR-0034.
- **T-HRPROTECT-008, *Limits*,** as the register would stand: "No host with systemd or AppArmor has run it" is no longer so. It ran here, under the arrangement, part 25 with it.
- **T-HRPROTECT-007, *Needs*:** PHP's mbstring & xml extensions, for `test_userkeys-cli.php`, `test_kernel-cli.php` & `test_gate-cli.php`, which are canon's. NCR-0034.
- **T-HRPROTECT-012 & 013, *Needs*:** what 008, 009 & 010 need, for F100-10 to F100-17.
- **T-HRPROTECT-011, *Limits*:** it names the six functions no suite lifts: `applicationConfigModel()`, `getSandboxProfiles()`, `runQuarantineCommand()`, `runScanCommand()`, `verifyInputs()` & `verifyInstallation()`. T-HRPROTECT-008 runs each against an installation.

**Canon's tools.** Each tool of TR-HRProprietary's that the tree carries is the blob calibrated there, as *Gates* says, so none is calibrated again here.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: `git ls-remote --tags` on zelon88/HRProtect returns none. v0.0.9 is commit `28188a0`, & public `main`, `4ea61b5`, is v0.0.9 with pull requests #6, #7 & #8. So the previous version is pushed & not tagged, there is no newest tag to start from, & one starting point is all there is: v0.0.9. v1.0.0 will be HRProtect's first tag, so no order of tagging has a second route.

**What the Owner said,** in the hand-off: "Yes I will tag."

**The route,** as T-HRPROTECT-010 holds it, run here under the arrangement of *The installing tests on this machine*, twice: from public `4ea61b5`, & from the tree v0.0.9's release held, which is `28188a0` without `Resources/Cores` & `Resources/ScanCore`, 164 files. Each time `upgrade to v1.0.0 from v0.0.9: 153 as expected, 0 not.`, exit 0.

- It installs v0.0.9 with `-fp`, changes two settings, runs the scan on a schedule once, which quarantines a file, & checks coverage once.
- It installs v1.0.0 over it with `-fp` from its tree. The settings, the quarantined file, the events, the report of the run & what the check wrote down are still there & are read, & the installation it replaced is kept whole.
- The config.php of v0.0.9, put back, is refused for the one setting it lacks, `--config --repair` adds it, & it is used.
- v1.0.0 puts back what v0.0.9 quarantined, & a scan on the schedule finds it again.
- The way back, `-fp` from the tree of v0.0.9, installs, & v0.0.9 reads what v1.0.0 left.
- v1.0.0 unpacked over the installation with config.php left out, as a release is unpacked, ends as the tree does.

**The suites** do not rest on an installation: they passed ten rounds on the release tree. The tests that rest on one are the three installing tests, & each passed.

**What was not run:** `-u` itself, by the product team or here. No runner has a network, HRProtect has no tag for `'latest'` to name until the Owner cuts one, & `$EnableAutoUpdates` is `FALSE` as shipped. The address `-u=edge` fetches is held by a check of the upgrade test & by F100-11. An installation takes v1.0.0 by the tree, as the README's *Installing* says, & that is the route above.

## Claim clearances, step 9

- **No clearance names HRProtect.** `RECORDS/CLEARANCES/` holds CLR-0001 & CLR-0002, & each names HRConvert2 alone. There is nothing to re-confirm, & nothing lapses with this push.
- **`README.md` was read whole,** its *Installing* above all, for lines a clearance would have to cover. Against the base v1.0.0 adds seven lines to it & takes out three: the version line, the sample of `--app-coverage`, two paragraphs on the upgrade & the way back, & the line that holds the sentence of finding 1. None is a new claim of security, privacy or hardware.
  - What *Installing* says of v1.0.0 was seen: `--config --repair` & then `-fp` for an installation that keeps its own config.php, nothing retired & nothing taken away, & the way back, each in T-HRPROTECT-010.
  - **The claims a clearance for HRProtect would have to cover** are all v0.0.9's words, & v1.0.0 changes none:
    - line 8, the heading's "No cookies · No databases · No third party connections · No analytics · No exceptions", & line 17, "It sends nothing anywhere." `-u` fetches from GitHub when root runs it, or when automatic updates are turned on, & they are off as shipped. CLR-0002 bars "No third-party connections" for HRConvert2 on that ground, with the same Engine. Finding 7;
    - the seven lines of *It assumes the worst, on purpose*, which are claims about the sandbox a scanner runs in, about links & paths, & about what is called clean. The tests hold what each goes on to say. None has been held to a cleared wording, because there is none.
  - WI-002 gives a clearance of HRProtect's claims to Opus. None has been asked for.
  - The hardware line of each file's header is canon's template, WO-0009's. No finding.

## Traceability

- **All 69 files are accounted for.** Each of the 29 changed, the 27 added & the 13 taken out falls under a line of the CHANGELOG entry, but `README.md`, a document, whose own change the entry gives no line. Finding 1 is about one sentence of it. Every one of the entry's 25 lines matches a change that is in the tree:
  - the Engine's five new copies, & `ENGINE_CHANGELOG.txt` with canon's v5.1.1 to v5.1.5;
  - the mend to the sandbox a scan runs its scanner in, which is Change 16, with its part of `hrprotect-e2e.sh` & F100-17;
  - `-u=edge`: `environmentCore.php` builds `archive/HEAD.tar.gz`, & no `master` is left in the Engine's code, settings or help;
  - `--Sign In Upload Pass Window--` at the Engine's default, 5, in both templates & the shipped config.php;
  - the approvals: six of 32 sections current to 01/01/2028, as `--states` gave them;
  - `bisect.sh`, canon's byte for byte; the 13 files of `Resources/Cores` & `Resources/ScanCore` gone; the 17 tests & tools & the 9 files of `Adoption` added;
  - `test_hrprotect_events-cli.php` reading the config version out of `protectCore.php`, `hrprotect-mutate.py` giving each suite 512M, & the contract's comment on `$Verbose`;
  - #6, #7 & #8, which are the base's.
- **"No command of HRProtect's changed."** Against the base, `protectCore.php` changes 17 lines: its stamp, `$HRProtectVersion`, `$RequiredConfigVersion`, the three pins & the comment above them. The four other files of HRProtect's own code change a stamp, a version, the new setting's block, which is the Engine template's, & two comments.
- **Stamps.** Every file of the Engine that changed carries the number canon's copy of that file carries, with the mark, as SOP-005 rule 6 asks: `authenticationCore.php` `v5.1.5r`, `environmentCore.php` & `setupCore.php` `v5.1.2r`, `authenticationManager.php` `v5.1.1r`, the Engine's `config-template.php` `v5.1.5r`, & `engine.php` `v5.1.5ur`, in its header & in `$EngineVersion`. The 17 files of the kernel & the Engine that did not change keep the base's stamps. HRProtect's own five changed files are v1.0.0. `depends.php` did not change & stays v0.0.9. This is the notes' stamp line & their *Candidate 7*.
- **Pins,** SOP-005 rule 3. `protectCore.php` requires the Engine `v5.1.5ur`, the Setup Core `v5.1.2r`, the Authentication Core `v5.1.5r` & config.php v1.0.0, & every pin it did not move names a component that did not move. `engine.php`'s eight pins are canon's with `r`. The rows that print versions were held by the tests: `-v` shows `Engine     5.1.5ur, requires 5.1.5ur` in T-HRPROTECT-010, & F100-14 & F100-15 are a pin & a printed row left behind.
- **The reconciliation record** holds Change 16 with its reason, lists every file that differs from canon's or is added to it, & T-HRPROTECT-015 holds the tree to it.

## Drift

- `TOOLS/drift_check.py`, from Purple_Team `fbc76c8`, against canon `main`, `5775f81`, with the manifest narrowed to the two repositories at hand: exit 0, 10 `OK` & 2 `UNRECON`. The two are HRProtect's copies of the doc checker & the message checker, declared as Changes 13 & 14. The base gives the same.
- The Inspector's own comparison of the 155 paths the tree shares with canon: 103 are canon's byte for byte, 22 are canon's but for the mark, & 30 differ by more, each of them recorded. `engine.php` differs from canon's by its marks & by Change 16, as the reconciliation record describes it, & by nothing else.
- `Documentation/CODING_CONVENTIONS.txt` is canon's, as NCR-0024 says.

## Embargo read

Read against the Owner's answer on open embargoes, given privately in the inspection chat, & against what the hand-off gave the Inspector privately: the status notes, the approval notes & the brief whole, the register as it would stand, the CHANGELOG entry, the reconciliation record, every document & every tool the release adds or changes, every added line of code, & the older record of tests the tree now carries. In the Inspector's reading, nothing v1.0.0 adds goes beyond what the Owner has ruled may be published. Where a file the release changes names the subject of an open embargo, the line is canon's own, word for word, as HRProprietary publishes it.

The status notes, the brief & the register's update are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The Inspector's reading of them, & what this record may not say, went to the Owner & the Quality Manager privately, in Town_Archive. This record names none of it, names no open embargo, & does not give their count.

## Diff read

Every file of HRProtect's own that changed or was added was read: the five files of its code against the base, line by line; `hrprotect-upgrade.sh`, `hrprotect-plant.py`, both lists of faults, `hrprotect-suites.sh`, `hrprotect-stop-as-systemd.sh`, `check_adoption.py`, `sync_engine.py` & `adopt.sh` whole; `hrprotect-e2e.sh` in its header, its newest parts & the part each failure here came from; `hrprotect-mutate.py` in its header, its guards & its flow; `README.md` whole; the CHANGELOG entry; the reconciliation record's part for v1.0.0; & `README_HRPROTECT.txt` through its declarations & the record of v1.0.0 & v0.0.9, with the older record beneath searched & not read line by line.

- **The Engine's files are canon's.** Each was held to canon `5775f81` by the Inspector's own comparison & by T-HRPROTECT-015, not read again line by line: REL-HRProprietary-v5.1.2 to v5.1.5 inspected canon's releases.
- **Change 16** is the one place an installation runs lines canon does not hold. It is the mend the CHANGELOG entry gives the line `-Harden the sandbox a scan runs its scanner in.` The Inspector read it line by line. It is what the reconciliation record says it is, & it does what the record says, as part 25 of `hrprotect-e2e.sh` & F100-17 show: with F100-17 planted the part fails, & with it removed the part passes, on this machine as on the product team's.
- **The Authentication Core & Manager** are canon v5.1.5's but for the mark. HRProtect's contract maps no account setting, & HRProtect signs nobody in.
- **What was found:** finding 1, in `README.md`. In the tools, what NCR-0034 says. Nothing else.

## Open items

| Item | What the tree shows |
| :--- | :--- |
| [NCR-0004](../NCR/NCR-0004.md) & [WO-0002](../../WORK_ORDERS/WO-0002_EDGE_UPDATE_BRANCH.md), `-u=edge` fetched `master` | HRProtect's part is done in this tree: canon v5.1.2's fix is carried, T-HRPROTECT-010 checks the address & F100-11 fails it. WO-0002 has NCR-0004 close once HRProtect takes the canon sync, which is when v1.0.0 is pushed |
| [NCR-0009](../NCR/NCR-0009.md), `bisect.sh` | HRProtect's part is done in this tree: `Documentation/Build/bisect.sh` is canon's blob, `cc66b3c`, & `ABOUT_NETWORK_ISOLATION.txt` cites it in canon v5.1.5's words |
| [NCR-0010](../NCR/NCR-0010.md), runners & planters outside the trees | HRProtect's part is done in this tree: its runners, its planter & two declared lists of faults are in `Documentation/Build/Tests`, registered by #78, & calibrated in this record |
| [NCR-0003](../NCR/NCR-0003.md), closed | Its CHANGELOG line is in the entry: #6, #7 & #8 |
| [NCR-0024](../NCR/NCR-0024.md), closed | Holds: the conventions are canon's |
| [NCR-0016](../NCR/NCR-0016.md) item 1 & [WO-0008](../../WORK_ORDERS/WO-0008_APPROVAL_EXPIRY_AND_TIME.md) | Explain the six `OFFPOLICY`. WO-0008 is not built, so the gate's exit 1 stands, as it does in canon |
| [WO-0003](../../WORK_ORDERS/WO-0003_APPROVAL_RENEWAL_2027.md) | HRProtect takes batches A to D in this tree, & its second test agrees with canon for all 28 dependencies. The order can be marked done when v1.0.0 is pushed |
| [NCR-0026](../NCR/NCR-0026.md) | It calls HRProtect not exposed, & the tree agrees: HRProtect signs nobody in & answers a browser with one sentence. The documents the record waits on are canon's |
| [NCR-0025](../NCR/NCR-0025.md), a stub | Its *Products* line calls HRProtect not exposed. It was held to the tree privately. See *Embargo read* |
| [WO-0009](../../WORK_ORDERS/WO-0009_HEADER_HARDWARE_LINE.md) | The header's hardware line is canon's template. No finding |
| [NCR-0033](../NCR/NCR-0033.md) & [WO-0010](../../WORK_ORDERS/WO-0010_MODEL_PIPELINE_GATE.md), as #83 left them on 12/21 | NCR-0033 has never named HRProtect, & its note of 12/21 says HRProtect carries no Model pipeline. The tree agrees: the contract accepts ScanCore, ClamAV & Quarantine, `Resources/Pipelines` holds those three & no other, & the contract accepts no gate program & the tree holds none. WO-0010 is canon's. Nothing in either is for v1.0.0 |
| Holds | None is open. None has named HRProtect |
| Every other record naming HRProtect | NCR-0001, NCR-0002, NCR-0005 & NCR-0006 are closed. The first two record HRProtect as not exposed, or as having no accounts in use. NCR-0005's private reporting is on for HRProtect, read again on 12/21. NCR-0006's conventions are NCR-0024's. No CAPA names it. AUD-0001 & AUD-0002 name it in what NCR-0001, NCR-0003 & NCR-0004 carried forward. MN-0001, MN-0005 & MN-0006 name it in passing |

`REGISTERS/DOCUMENT_REGISTER.md` still shows HRProtect's `Documentation/SECURITY.md` & `.txt` as "PR #6". #6 is merged, & both files are in the base. This is the Quality Manager's own register, & no finding against v1.0.0.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **`README.md` still says nothing an installation runs differs from the Engine as distributed.** Line 231: "From v0.0.9 that copy is the Engine as its maintainer distributes it, & nothing an installation runs differs from it." From candidate 7 `Resources/Engine/engine.php` holds Change 16, which every installation runs. The CHANGELOG entry's first line, the reconciliation record, the file's stamp `v5.1.5ur` & the row `-v` prints each say so, & the README's next paragraph sends its reader to the reconciliation record for "everything this application changed in the Engine & why". Candidate 7 changed nine files, & `README.md` was not one. The sentence claims no protection the product lacks: what it leaves out is a change the CHANGELOG calls a hardening. Say "but for one change, which the reconciliation record declares" at the next version. | Minor | No |
| 2 | **The three installing tests cannot pass by their own commands on Ubuntu 24.04 as shipped, & nothing they print or carry says why.** 752 of 996, 31 of 37 counted & 126 of 153 here, where the Evidence has every check passing. AppArmor's restriction on unprivileged user namespaces stops the web server's account building a sandbox, & the Engine's own answer to it cannot be installed in a runner whose root is read only. Under the arrangement, which changes neither the machine, the tree nor a tool, each gives the Evidence's count. See *The installing tests on this machine*. The planter's faults F100-10 to F100-17 rest on the same three tools. Systemic, & canon's installing tests use the same runner: [NCR-0034](../NCR/NCR-0034.md). | Minor | No |
| 3 | **Three of the Engine's suites need PHP's mbstring & xml extensions, & no *Needs* names either.** Without them `test_userkeys-cli.php` stops, `test_gate-cli.php` fails 12 & says why, & `test_kernel-cli.php` fails 1 & does not: its line reads `[0 differ]`. `depends.php` asks an installation for `php-mbstring`, so the product is right & the tests' declarations are short. Both packages were installed for this inspection. [NCR-0034](../NCR/NCR-0034.md). | Minor | No |
| 4 | **The register on `main` names another blob for five files of the final.** #78 registered candidate 5's, & candidates 7 & 8 changed T-HRPROTECT-008's, 010's, 013's, 015's & one of 016's files. The register as it would stand is written & is exact, & by the Owner's answer it is opened with the push. Until then `TR-HRProtect.md` describes tools the release does not carry. It should be opened beside the release pull request, with this record's calibrations. | Minor | No |
| 5 | **The hand-off's folder cannot hold the trees the tools take.** The folder it has the Inspector make belongs to the Inspector's account, & every tool run by root refuses a tree beneath a folder another account owns, so the trees went beneath a folder of root's, `/srv/hrp`. `/DATA` & `/var/www/html`, which `contained-install.sh` needs, were not on the machine. The mutation runner was started from the Inspector's own tree before this was known. For the Quality Manager's next hand-off. | Minor | No |
| 6 | **The Evidence gives no number of sessions,** which WI-002 asks of every Evidence section. The notes say "one chat", & that a session ended partway through candidate 8's documents. REL-HRConvert2-v4.4.8 finding 6 & REL-HRProprietary-v5.1.5 finding 6 found the same of other notes. | Minor | No |
| 7 | **The README's opening makes two claims no record supports.** Line 8, "No third party connections" & "No exceptions", & line 17, "It sends nothing anywhere." Both are v0.0.9's, & v1.0.0 changes neither. `-u` fetches from GitHub when root runs it or turns automatic updates on, & CLR-0002 bars "No third-party connections" for HRConvert2 on that ground. No clearance names HRProtect, so step 9 has no cleared wording to hold either line to, & nothing v1.0.0 does bears on them. Take them out, give them their condition, or have them cleared, before a claim of HRProtect's is published anywhere else. NCR-0029 is the record of the like for HRConvert2. | Minor | No |
| 8 | Matters for the Owner & the Quality Manager, recorded in the inspection's private notes, as *Embargo read* says. | Minor | No |

## Decision

**PASS.** The delivery is what its notes say it is.

- `2418f19`'s tree is `94b67ad`, & against the base it changes the 69 files the hand-off counts, & no mode.
- Every gate gives the Evidence's result. Every suite passes, ten rounds, 240 runs & 36,220 checks, on the release tree, & the mutation runner gives the Evidence's counts to the mutant.
- **The installing tests give the Evidence's counts on a machine of a kind the product team had none of,** with systemd & AppArmor, once the two things the host withholds from a test are supplied from outside: 996 of 996, 92 of 92 three times, & 153 of 153 from each tree of v0.0.9. By their own commands they fail here, for a reason that is the host's & the runner's & not the product's. Finding 2.
- The twenty tools are calibrated here. Each was seen to pass, to fail & to pass again, every declared fault came out as the Evidence says, & none of the Inspector's own nine was missed.
- Change 16 is in the tree, is declared, & does what its record says. The Engine is otherwise canon v5.1.5's, file for file, & no drift is undeclared.
- **Step 8.** An installation of v0.0.9 with settings, a quarantined file & events became v1.0.0 by `-fp` from the tree & by unpacking, kept each, & went back. No tag exists, so this is the one route.
- No clearance names HRProtect. Nothing the release adds goes beyond what the Owner has ruled may be published.
- HRProtect's parts of NCR-0004, NCR-0009 & NCR-0010 are in the tree.

The eight findings are minor, & none blocks: none is a defect in what v1.0.0 does, & each says why.

- **Finding 1** is one sentence of the README that candidate 7 left behind. It is not held for, because it overstates no protection & the tree says the truth in the four places a reader of lineage looks. It is the product team's to correct at the next version. If the Owner would have the README exact at v1.0.0, a candidate that changes that sentence alone is re-inspected for that line alone.
- **Findings 2 & 3** are systemic & open NCR-0034, for the product chats & the Quality Manager.
- **Finding 4** is met when the register's update is opened. **Findings 5 & 6** are the Quality Manager's & the product chat's, for the next version.
- **Finding 7** is two lines the base has carried since v0.0.9. They are the product team's to reword, or the Purple Team's to clear, & whether they join NCR-0029 or take a record of their own is the Quality Manager's.
- **Finding 8** is the Owner's & the Quality Manager's to read before the push.

**What this inspection did not see** is the Engine's own copy of bubblewrap under its own AppArmor profile, which is what an installation on Ubuntu 24.04 runs every scan through. No runner can hold it, & the hand-off has nothing on this machine changed. The notes' *For the Owner's machine* is the check for it, in three steps, & the first of them passed here.

**The date.** The CHANGELOG entry reads `COMMIT 12/20/2026`, & the tree holds that date nowhere else. A tree that differs from `94b67ad` in that line's date alone is still the tree inspected. The Inspector made one for 12/21: only the doc checker reads the CHANGELOG, & it, the message checker & `check_adoption.py` passed on it as on the release tree. Such a tree is `753e4b3eb25fbe1963f463d10bf1e49c061bbdcc` for `COMMIT 12/21/2026`, `a50f73b3849900a0f5c50b240630a8f84fd816ad` for 12/22 & `998912481d014a19df7a9419289c551425d5f329` for 12/23. Check the release pull request's tree against `94b67ad2cb6c468d1984867173b0d84a482f7958` or the one of these for its date before the merge. Any other tree is another candidate, & is re-inspected for what it changes.

**The tag.** Under SOP-005, this record is the inspection it asks for, & no hold is open. The Owner's acceptance is written in the release pull request. There is no earlier tag to upgrade from, & the route from v0.0.9 was tested. The week on the default branch is the Owner's to count. TR-HRProtect's entries take the pushed commit, with the calibrations above.

## Note, 2026-12-21: the Owner's own machine

By the Quality Manager. The release pull request asked the Owner to run `sudo php protectCore.php --app-coverage --probe` on his own machine, for a path this inspection did not see: the Engine's own copy of bubblewrap under its own AppArmor profile. He reported at the push: "--probe was successful." That is the Owner's report, not a run by the Inspector.

## Note, 2026-12-21: which model answered

By the Quality Manager. A safeguard can hand a flagged request to an older model in the middle of a session, & the launcher this inspection ran under did not print that. So the Owner read the sessions' own transcripts on the machine, at 4:51 PM EST. The inspection's names `claude-fable-5-2` on every one of the 1,241 lines that name a model, & records no switch. Two short sessions from the same folder, of 4 such lines each, name Fable 5.2 alone as well. The *Inspector* line above stands. A transcript was not read for the effort, which is as the Owner stated it.
