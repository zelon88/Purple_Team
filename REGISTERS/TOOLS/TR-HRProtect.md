# TR-HRProtect Tool Register

**Product:** HRProtect
**Repository:** https://github.com/zelon88/HRProtect
**Owning chat:** the HRProtect product chat
**Last updated:** 2026-12-19, by the HRProtect product chat, with the delivery of v1.0.0

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md), for [NCR-0010](../../RECORDS/NCR/NCR-0010.md). HRProtect v1.0.0 is not pushed yet. Until it is, every entry names the delivery it was registered on: commit `933e7612cf338157a7e1f182ef94b4f51e5e200c` in Town_Archive, marked `hrprotect/v1.0.0-final`, whose tree is `d710109ba8c4f232d5c1c33cc4124e513e9bf080`, & each tool's blob in it. Under [SOP-005](../../SOP/SOP-005_RELEASE.md) the release pull request is one commit with that tree. Every entry is `PENDING`, & none has been calibrated. Through v0.0.9 these tools were kept in an archive outside every repository, so none was registered.

Twenty entries. Seventeen are HRProtect's own: six unit suites, their runner, three runners that install the application, the mutation runner, the fault planter & its two declared lists, & the three adoption tools. Three are tools of canon's that HRProtect changed or added, which wait in `Documentation/ENGINE_RECONCILIATION_HRPROTECT.txt` as Changes 13, 14 & 15: its copies of `hrconvert2-doccheck.py` & `hrconvert2-messages-cli.php`, stamped `v5.0.0ur`, & `test_messages-cli.php`. Every other test, checker & harness under `Documentation/Build` is canon v5.1.5's, byte for byte, & is in [TR-HRProprietary](TR-HRProprietary.md). The Tests README there differs from canon's too, by what HRProtect adds to it, & is a document, not a tool.

Every count & *Can fail* line below was read on 2026-12-19 from a run on a `git -c tar.umask=022 archive` of `933e7612cf338157a7e1f182ef94b4f51e5e200c`, or on a copy of it that holds the one fault the line names, each tool by its own command below, with PHP 8.3.6, bubblewrap 0.9.0, Python 3 & ClamAV 1.5.5. A line that tells of anything seen before this commit says so. ENGINE was HRProprietary at `5775f81`, canon v5.1.5. EARLIER was HRProtect at public `4ea61b5`, which is v0.0.9.

## Summary

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRPROTECT-001 | `Documentation/Build/Tests/test_hrprotect_check-cli.php` | Suite | PENDING | |
| T-HRPROTECT-002 | `Documentation/Build/Tests/test_hrprotect_coverage-cli.php` | Suite | PENDING | |
| T-HRPROTECT-003 | `Documentation/Build/Tests/test_hrprotect_schedule-cli.php` | Suite | PENDING | |
| T-HRPROTECT-004 | `Documentation/Build/Tests/test_hrprotect_scan-cli.php` | Suite | PENDING | |
| T-HRPROTECT-005 | `Documentation/Build/Tests/test_hrprotect_events-cli.php` | Suite | PENDING | |
| T-HRPROTECT-006 | `Documentation/Build/Tests/test_hrprotect_detach-cli.php` | Suite | PENDING | |
| T-HRPROTECT-007 | `Documentation/Build/Tests/hrprotect-suites.sh` | Harness | PENDING | |
| T-HRPROTECT-008 | `Documentation/Build/Tests/hrprotect-e2e.sh` | Suite | PENDING | |
| T-HRPROTECT-009 | `Documentation/Build/Tests/hrprotect-stop-as-systemd.sh` | Suite | PENDING | |
| T-HRPROTECT-010 | `Documentation/Build/Tests/hrprotect-upgrade.sh` | Suite | PENDING | |
| T-HRPROTECT-011 | `Documentation/Build/Tests/hrprotect-mutate.py`, with `hrprotect-mutate-guards.json` & `hrprotect-mutate-explained.txt` | Harness | PENDING | |
| T-HRPROTECT-012 | `Documentation/Build/Tests/hrprotect-plant.py` | Harness | PENDING | |
| T-HRPROTECT-013 | `Documentation/Build/Tests/hrprotect-faults.json` | Fixture | PENDING | |
| T-HRPROTECT-014 | `Documentation/Build/Tests/hrprotect-faults-check.json` | Fixture | PENDING | |
| T-HRPROTECT-015 | `Documentation/Build/Adoption/check_adoption.py` | Checker | PENDING | |
| T-HRPROTECT-016 | `Documentation/Build/Adoption/adopt.sh`, with `adopt_error_descriptions.py` & its four files of text | Harness | PENDING | |
| T-HRPROTECT-017 | `Documentation/Build/Adoption/sync_engine.py` | Harness | PENDING | |
| T-HRPROTECT-018 | `Documentation/Build/hrconvert2-doccheck.py`, HRProtect's copy | Checker | PENDING | |
| T-HRPROTECT-019 | `Documentation/Build/hrconvert2-messages-cli.php`, HRProtect's copy | Checker | PENDING | |
| T-HRPROTECT-020 | `Documentation/Build/Tests/test_messages-cli.php` | Suite | PENDING | |

Every suite written in PHP reports the same way, through canon's `testlib-cli.php`, T-HRPROPRIETARY-007. It prints `FAIL  <label>  [<detail>]` for each check that fails, & ends with `<suite>: N checks, P passed, F failed.` It exits `0` only where every check passed, `1` where any failed, & `4` after `STOPPED.` & a reason where it could not run. The three runners written in bash print `  FAIL  <label>` & end with a line of their own, given below.

Every tool here needs a tree that no account but root can write, as `git -c tar.umask=022 archive` writes one. `Documentation/Build/Tests/README_HRPROTECT.txt` in the tree declares each tool as this file does, & holds the record of every run through v0.0.9.

**The faults.** `hrprotect-faults.json`, T-HRPROTECT-013, declares sixteen faults, F100-01 to F100-16, & two controls, C100-01 & C100-02. `hrprotect-plant.py`, T-HRPROTECT-012, plants each in a copy of the tree & runs the tool that must catch it by that tool's own command. Every *Can fail* line below that names an F100 fault was read from that run. The six unit suites are proven by T-HRPROTECT-011 as well, which changes `protectCore.php` by rule.

## T-HRPROTECT-001 `test_hrprotect_check-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrprotect_check-cli.php`, as blob `01e5aa1`
- **Owner:** the HRProtect product chat
- **Measures:** the check of coverage on a schedule: where it stands, what it writes down & believes of what was written, which parts it says stopped watching, & what the command prints.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_hrprotect_check-cli.php TREE`, where TREE is that root named from the filesystem root.
- **Needs:** root, bubblewrap, PHP 8.1 or later with posix. No network.
- **Checks:** 285, reported as above, ending `test_hrprotect_check: 285 checks, 285 passed, 0 failed.`
- **Can fail:** through T-HRPROTECT-011, which kills 1584 of the 1703 mutants it makes of `protectCore.php` by rule, with each survivor explained.
- **Twin:** none. `hrprotect-e2e.sh` runs the same command against an installation.
- **Limits:** it lifts functions out of `protectCore.php` & stands in for the Engine beneath them, so it sees no systemd, no installation & no scanner.
- **Status:** PENDING

## T-HRPROTECT-002 `test_hrprotect_coverage-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrprotect_coverage-cli.php`, as blob `ee9a075`
- **Owner:** the HRProtect product chat
- **Measures:** which parts are watching: each row of `--app-coverage`, what whole means, `--probe`, & a part the Engine does not offer.
- **Run:** as T-HRPROTECT-001, with this file's name.
- **Needs:** as T-HRPROTECT-001.
- **Checks:** 270, ending `test_hrprotect_coverage: 270 checks, 270 passed, 0 failed.`
- **Can fail:** through T-HRPROTECT-011.
- **Twin:** none.
- **Limits:** as T-HRPROTECT-001.
- **Status:** PENDING

## T-HRPROTECT-003 `test_hrprotect_schedule-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrprotect_schedule-cli.php`, as blob `138db4a`
- **Owner:** the HRProtect product chat
- **Measures:** HRProtect's two timers, the paths a run on a schedule reads, what a run writes down & its row.
- **Run:** as T-HRPROTECT-001, with this file's name.
- **Needs:** as T-HRPROTECT-001.
- **Checks:** 148, ending `test_hrprotect_schedule: 148 checks, 148 passed, 0 failed.`
- **Can fail:** through T-HRPROTECT-011.
- **Twin:** none.
- **Limits:** as T-HRPROTECT-001. No unit is started, because systemd is not running inside the runner.
- **Status:** PENDING

## T-HRPROTECT-004 `test_hrprotect_scan-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrprotect_scan-cli.php`, as blob `2d03ae7`
- **Owner:** the HRProtect product chat
- **Measures:** the scan in the foreground: what is typed, which scanners run, the walk, staging, the judge, the breaker, what is done with a finding, the report & the handler of commands.
- **Run:** as T-HRPROTECT-001, with this file's name.
- **Needs:** as T-HRPROTECT-001, & an account named www-data. It mounts a tmpfs beneath its scratch folder three times.
- **Checks:** 316, ending `test_hrprotect_scan: 316 checks, 316 passed, 0 failed.`
- **Can fail:** through T-HRPROTECT-011, by rule & by its 172 mutants written by hand, 94 of which this suite kills first.
- **Twin:** none.
- **Limits:** as T-HRPROTECT-001. The two scanner pipelines are stood in for.
- **Status:** PENDING

## T-HRPROTECT-005 `test_hrprotect_events-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrprotect_events-cli.php`, as blob `fe70c07`
- **Owner:** the HRProtect product chat
- **Measures:** what `protectCore.php` does with the Engine's Event Core: the pin, the contract & the setting, each event a scan, the quarantine & a check keeps, the two commands that read the record, & `-v`.
- **Run:** as T-HRPROTECT-001, with this file's name.
- **Needs:** as T-HRPROTECT-001.
- **Checks:** 304, ending `test_hrprotect_events: 304 checks, 304 passed, 0 failed.`
- **Can fail:** through T-HRPROTECT-011. With F100-01 planted, `Resources/config.php` left at v0.0.9, it printed `FAIL  the template & config.php are both of the version protectCore.php requires`, ended `303 passed, 1 failed` & exited `1`. With the control C100-01, a word of a comment changed, it passed 304 of 304.
- **Twin:** none.
- **Limits:** as T-HRPROTECT-001. At v0.0.9 one check held the config version as typed text. It reads it out of `protectCore.php` from v1.0.0.
- **Status:** PENDING

## T-HRPROTECT-006 `test_hrprotect_detach-cli.php`

- **Path:** `Documentation/Build/Tests/test_hrprotect_detach-cli.php`, as blob `dfd4c67`
- **Owner:** the HRProtect product chat
- **Measures:** a scan in the background, its state, its stopping & its signals, a scan on a schedule with the real scan folder & lock, & a check of coverage on a schedule with every function of coverage real.
- **Run:** as T-HRPROTECT-001, with this file's name.
- **Needs:** as T-HRPROTECT-001, & an account named www-data. It sends itself TERM, INT & HUP, & starts `sleep` three times.
- **Checks:** 242, ending `test_hrprotect_detach: 242 checks, 242 passed, 0 failed.`
- **Can fail:** through T-HRPROTECT-011, by rule & by its mutants written by hand, 78 of which this suite kills first.
- **Twin:** none.
- **Limits:** as T-HRPROTECT-001.
- **Status:** PENDING

## T-HRPROTECT-007 `hrprotect-suites.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-suites.sh`, as blob `2f161c2`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It runs every suite that can be run from HRProtect's root, each by its own command inside `contained.sh`, for as many rounds as it is told: seventeen of canon's, T-HRPROPRIETARY-011 to 018 & 020 to 028, with T-HRPROTECT-020 beside them, & T-HRPROTECT-001 to 006. It is how the Engine is exercised ten times for a version, as SOP-005 asks.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/hrprotect-suites.sh RESULTS [ROUNDS]`, where RESULTS is a folder that does not exist yet, named from the filesystem root.
- **Needs:** what each suite needs.
- **Checks:** none of its own. One round is 24 suite runs & 3622 checks, counted from each suite's last line. It writes what each run printed to `RESULTS/round-N/`, one line for each run to `RESULTS/summary.txt`, & ends `ALL PASSED. …` or `NOT ALL PASSED. …`. It exits `0` only where every run exited `0`, `1` where one did not, & `4` after `STOPPED.` where it ran nothing.
- **Can fail:** with F100-02 planted, the fault of F100-01, it printed `NOT ALL PASSED. 1 of 24 suite runs did not exit 0.` & exited `1`. With the control C100-02 it printed `ALL PASSED. 24 suite runs in 1 round(s), with 3622 checks counted from the suites' own last lines.` & exited `0`.
- **Twin:** none. Each suite can be run alone, by the command its own entry gives.
- **Limits:**
  - It leaves out `test_starter-cli.php`, T-HRPROPRIETARY-019, which is run from the Starter's assembly, & `test_limits-cli.php`, T-HRPROPRIETARY-029, which loads the Identify pipeline HRProtect does not adopt. It names both in its summary.
  - A suite ended at forty minutes, or one that stopped itself, leaves no count.
- **Status:** PENDING

## T-HRPROTECT-008 `hrprotect-e2e.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-e2e.sh`, as blob `bedfece`
- **Owner:** the HRProtect product chat
- **Measures:** every command of HRProtect's, run against an installation made with `-fp` in memory, as an administrator runs it.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh bash Documentation/Build/Tests/hrprotect-e2e.sh TREE [ENGINE]`
- **Needs:** root, bubblewrap, PHP 8.1 or later with posix, `/DATA` & `/var/www/html` present for the runner to lay memory over. ENGINE, canon's own tree, for three checks that put a file of canon's into the installation to see it refused. ClamAV for the scenarios that use it. No network. Under two minutes.
- **Checks:** 982 with ENGINE named & ClamAV installed, ending `End to end: 982 passed, 0 failed.` It exits `0` only where none failed.
- **Can fail:** with F100-14 planted, the pin of the Engine left at `v5.1.0r`, it printed `The command -fp was refused because the Engine is unavailable.` beneath `FAIL  -fp from the tree: status 1, expected 0`, ended `216 passed, 766 failed` & exited `1`. With F100-15, the row `ABOUT_COVERAGE.txt` shows left at `0.0.9`, it failed 1, `what it prints is what ABOUT_COVERAGE.txt shows, to the letter, …`. With F100-16, the shipped `config.php` without `$SignInUploadPassWindow`, it failed 766 & printed `Missing Variables: SignInUploadPassWindow`.
- **Twin:** none.
- **Limits:**
  - No web server answers inside the runner, so its web tests are skipped, & it says so.
  - systemd is not running there, so no unit is started.
- **Status:** PENDING

## T-HRPROTECT-009 `hrprotect-stop-as-systemd.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-stop-as-systemd.sh`, as blob `c9fecde`
- **Owner:** the HRProtect product chat
- **Measures:** a run on a schedule sent TERM as systemd sends it to a service it stops, at nine moments, with each scanner it finds.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh bash Documentation/Build/Tests/hrprotect-stop-as-systemd.sh TREE`
- **Needs:** as T-HRPROTECT-008 without ENGINE. About half a minute. It is run three times for a version, because a signal lands where it lands.
- **Checks:** 92, ending `stopped as systemd stops a service: 92 passed, 0 failed, N run(s) were over before the signal, & in M the signal ended the command that reads ClamAV's version.`
- **Can fail:** with F100-13 planted, the warning of a scan a signal stopped raised as an error of HRProtect's own, it printed `FAIL  nothing in the log is an error, but the 502 of a pipeline that was asking its scanner for its version as the signal came`, ended `91 passed, 1 failed` & exited `1`.
- **Twin:** none.
- **Limits:** what systemd then says of the unit. An error 502 from the ClamAV pipeline is allowed & counted, where the signal ended ClamAV's version command, as `ABOUT_SCANNING.txt` says.
- **Status:** PENDING

## T-HRPROTECT-010 `hrprotect-upgrade.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-upgrade.sh`, as blob `80a9ff4`. New at v1.0.0, in place of the upgrade test of v0.0.9.
- **Owner:** the HRProtect product chat
- **Measures:** the upgrade to v1.0.0 from v0.0.9, by each way in, & the way back. It shows v0.0.9's old behaviour first: the Engine v5.1.0r, & an Environment Core that fetches a branch named `master` for `-u=edge`.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh bash Documentation/Build/Tests/hrprotect-upgrade.sh EARLIER TREE`
- **Needs:** as T-HRPROTECT-008 without ENGINE. EARLIER, the tree of v0.0.9, as its release held it or as the public repository holds it. About fifteen seconds.
- **Checks:** 153 expectations, ending `upgrade to v1.0.0 from v0.0.9: 153 as expected, 0 not.` It exits `0` only where none failed, & `4` after `STOPPED.` where it is handed any other two releases.
- **Can fail:** with F100-10 planted, `protectCore.php` still requiring the config.php of v0.0.9, it failed 5, the first `FAIL  it counts what is missing, & names both versions`. With F100-11, the Environment Core fetching `master`, it failed 1, `the Environment Core of v1.0.0 fetches the default branch for -u=edge, whatever its name`. With F100-12, the Engine's template giving the new setting another default, it failed 2, the first `it shows the setting it adds, at the Engine's default`.
- **Twin:** none.
- **Limits:**
  - An upgrade from any release but v0.0.9.
  - A timer that is enabled through an upgrade, because systemd is not running there.
  - `-u`, because nothing there reaches a network. It reads the address out of the installed Environment Core.
- **Status:** PENDING

## T-HRPROTECT-011 `hrprotect-mutate.py`, with its two files

- **Path:** `Documentation/Build/Tests/hrprotect-mutate.py`, as blob `5c783e0`, with `hrprotect-mutate-guards.json`, as blob `7fbad4e`, & `hrprotect-mutate-explained.txt`, as blob `3330cb6`
- **Owner:** the HRProtect product chat
- **Measures:** whether a unit suite fails on each small wrong change to `protectCore.php`, made by rule or written by hand.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh python3 -I -B Documentation/Build/Tests/hrprotect-mutate.py TREE [--lines] [--guards] [--function NAME] [--list]`
- **Needs:** as T-HRPROTECT-008 without ENGINE, & Python 3. About thirty five minutes for `--lines` & between seven & eight for `--guards`, on two processors. Nothing else heavy should run beside it, because a suite that runs past two minutes is ended with its mutant.
- **Checks:** `--lines`: 1703 mutants made by rule, ending `1703 mutants were run in 1972 seconds. 1584 killed, 119 survived. 0 more would not parse & were not counted.` & `Of the 119 that survived, 119 are explained in hrprotect-mutate-explained.txt & 0 are not.` `--guards`: `172 mutants written by hand were run in 440 seconds. 172 killed, 0 survived, 0 could not be made.` It exits `0` only where every survivor of `--lines` is explained, no reason in `hrprotect-mutate-explained.txt` explains nothing, & every mutant of `--guards` was made & killed.
- **Can fail:** by three faults planted by hand in a copy of this commit, one at a time, with the copy put back after each.
  - With the one line that explains the survivor of `readScanState()` taken out of `hrprotect-mutate-explained.txt`, `--lines --function readScanState` printed `Of the 1 that survived, 0 are explained in hrprotect-mutate-explained.txt & 1 are not.` & `  SURVIVED  protectCore.php:789 readScanState()  FALSE -> TRUE`, & exited `1`.
  - With a line put in there for a change it never makes, the same command printed `  EXPLAINS NOTHING  protectCore.php | readScanState | TRUE -> FALSE | $fileWasRead = FALSE;` & exited `1`.
  - With neither, it ended `36 mutants were run in 40 seconds. 35 killed, 1 survived. 0 more would not parse & were not counted.`, with the one explained, & exited `0`.
  - With the fault of F100-01 in `Resources/config.php`, `--lines --function eventPathFields` printed `STOPPED. test_hrprotect_events-cli.php does not pass against the tree as it is, so no mutant was made.` & exited `4`. Before this commit, at the stamp of v1.0.0, it stopped the same way on a check of T-HRPROTECT-005 that had a version typed into it, which is how that check was found.
  - T-HRPROTECT-012 does not run this tool, so these three faults are in no declared list.
- **Twin:** T-HRPROTECT-012 proves the tools this cannot reach.
- **Limits:** the lines of `protectCore.php` that are in no function, the six functions no suite lifts, which it names, & every file of canon's.
- **Status:** PENDING

## T-HRPROTECT-012 `hrprotect-plant.py`, the fault planter

- **Path:** `Documentation/Build/Tests/hrprotect-plant.py`, as blob `dcd0778`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** whether each tool fails on the faults a declared list says it must catch. It plants each fault in a copy of the tree, one at a time, runs the tool by its own command, holds it to exiting other than `0` with the line the fault names, & writes the file back. Each tool must pass before its first fault & again after its last, with the copy the tree again, byte for byte & mode for mode.
- **Run:** from the root of the tree, as root: `sudo python3 -I -B Documentation/Build/Tests/hrprotect-plant.py TREE ENGINE EARLIER SCRATCH [--faults=FILE] [--only=ID[,ID]] [--list]`
- **Needs:** Python 3, & what each tool it runs needs. SCRATCH, a folder that does not exist yet, which every account can read, outside `/tmp`, `/DATA`, `/var/www/html`, `/mnt`, `/run` & `/sys`. About seventeen minutes on two processors.
- **Checks:** one verdict for each entry: `CAUGHT`, `NOT CAUGHT` or `NOT PLANTED` for a fault, & `HELD` or `DID NOT HOLD` for a control. It ends with a line that counts them, & exits `0` only where every fault was caught, every control held & every tool passed before & after, `1` otherwise, & `4` after `STOPPED.` where it ran nothing.
- **Can fail:** with T-HRPROTECT-014 it printed `NOT CAUGHT: the tool passed.` for P100-01, `NOT CAUGHT: status 1, without the line it names.` for P100-02, `DID NOT HOLD.` for P100-03, `NOT PLANTED.` for P100-04 & `CAUGHT` for P100-05, then `4 fault(s): 1 caught & 3 not. 1 control(s): 0 held. 1 of 1 tool(s) passed before the first fault & again after the last.`, & exited `1`. With T-HRPROTECT-013 it printed `16 fault(s): 16 caught & 0 not. 2 control(s): 2 held. 9 of 9 tool(s) passed before the first fault & again after the last.` & exited `0`. Each time the copy it planted in was the tree again afterwards, byte for byte & mode for mode. Once, on a working copy before this commit, files of the tree it was reading from were changed while it ran, & it printed `THE COPY IS NOT THE TREE AGAIN` & exited `1`.
- **Twin:** T-HRPROTECT-011, for the unit suites.
- **Limits:**
  - A fault nobody declared. It shows that each tool can fail, & not that it fails wherever it should.
  - A fault whose text its file does not hold exactly once is `NOT PLANTED`, & is planted nowhere else.
  - TREE must not change while it runs. It compares the copy with TREE after each tool.
- **Status:** PENDING

## T-HRPROTECT-013 `hrprotect-faults.json`

- **Path:** `Documentation/Build/Tests/hrprotect-faults.json`, as blob `e6c37fd`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It declares the faults v1.0.0's tools were shown to fail on: sixteen faults & two controls, of nine tools. F100-01 & C100-01 are for T-HRPROTECT-005, F100-02 & C100-02 for 007, F100-03 for 020, F100-04 for 018, F100-05 for 019, F100-06 to F100-09 for 015, F100-10 to F100-12 for 010, F100-13 for 009, & F100-14 to F100-16 for 008. Each entry says what it is, in `what`.
- **Run:** with T-HRPROTECT-012, as its entry says.
- **Needs:** the tree it was written for. Each fault's text must be in its file exactly once.
- **Checks:** none.
- **Can fail:** with it, T-HRPROTECT-012 printed `CAUGHT` for every fault & `HELD` for both controls, & exited `0`.
- **Twin:** none.
- **Limits:** a fault is only as strong as the line it names. A version adds its own entries & mends the ones its stamp moved.
- **Status:** PENDING

## T-HRPROTECT-014 `hrprotect-faults-check.json`

- **Path:** `Documentation/Build/Tests/hrprotect-faults-check.json`, as blob `a2c826f`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It is the planter's own proof: five entries, each run by T-HRPROTECT-005, which must come out as one of each thing the planter can say. P100-01 changes a comment & is declared a fault. P100-02 is F100-01 naming a line no check prints. P100-03 is F100-01 declared a control. P100-04 names text its file does not hold. P100-05 is F100-01 as declared. The planter must then exit `1`.
- **Run:** `sudo python3 -I -B Documentation/Build/Tests/hrprotect-plant.py TREE ENGINE EARLIER SCRATCH --faults=Documentation/Build/Tests/hrprotect-faults-check.json`
- **Needs:** what T-HRPROTECT-005 needs. Under a minute.
- **Checks:** none. Each entry's `what` says the verdict it must get.
- **Can fail:** every verdict came out as its entry declares, as T-HRPROTECT-012's entry says.
- **Twin:** none.
- **Limits:** it proves the planter's verdicts with one tool.
- **Status:** PENDING

## T-HRPROTECT-015 `check_adoption.py`

- **Path:** `Documentation/Build/Adoption/check_adoption.py`, as blob `c57e718`
- **Owner:** the HRProtect product chat
- **Measures:** whether the tree's copy of the Engine is canon's as it is distributed, by the eight rules its header lists: KEPT, MARKS, GUARDS, RECORDS, DOCUMENTS, RECORD, ARGUMENTS & MODES.
- **Run:** from the root of the tree: `python3 -I -B Documentation/Build/Adoption/check_adoption.py ENGINE TREE`
- **Needs:** Python 3 & ENGINE. Neither root nor bubblewrap. It reads both trees & changes neither.
- **Checks:** every file canon distributes, 149 at v5.1.5 with HRProtect's three pipelines. It prints one line for each finding, beginning with its rule, a count for each rule & `N finding(s).`, or `Every check passed.` It exits `0` only with no finding.
- **Can fail:** with F100-06 planted, a pin in `engine.php` without its `r`, it printed `  MARKS      Resources/Engine/engine.php carries the mark on its stamp & not on every pin it holds, …` & exited `1`. With F100-07, a line of the Environment Core put back to canon v5.1.0's, MARKS & RECORD. With F100-08, a line of canon's taken out of `ABOUT_LOGGING.txt`, DOCUMENTS. With F100-09, an added file left out of the record's list, RECORD.
- **Twin:** in part. Purple_Team's `drift_check.py` holds the files its manifest names to canon's, by a rule of its own, & shares no code with this.
- **Limits:** whether a changed function still does what it did. It leaves `Documentation/SECURITY.md` & `SECURITY.txt` out, which are each repository's own. At v0.0.9 it passed a pin that had lost its mark, which is what F100-06 holds it to.
- **Status:** PENDING

## T-HRPROTECT-016 `adopt.sh`, with `adopt_error_descriptions.py`

- **Path:** in `Documentation/Build/Adoption`: `adopt.sh`, as blob `435e642`, `adopt_error_descriptions.py`, `a94fe4a`, `engine_document_additions.txt`, `596151f`, `errors_block.txt`, `30eb261`, `errors_guards.txt`, `4ebce17`, & `errors_header_lines.txt`, `c50f666`
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It writes HRProtect's own part into the documents canon distributes & into its error catalogue, each from canon's copy, sets one mode, & ends by running T-HRPROTECT-015.
- **Run:** `bash Documentation/Build/Adoption/adopt.sh ENGINE TREE`. It writes in TREE, so it is run against a copy.
- **Needs:** Python 3, ENGINE, & canon's `add_to_engine_documents.py`, which the tree carries.
- **Checks:** none of its own. Each tool it runs stops it where a place an addition names is not found exactly once, or where a line of canon's would be lost. Run against a copy of the tree, it leaves every byte of the copy as it was.
- **Can fail:** T-HRPROTECT-015 holds what it wrote, & F100-08 is a line of canon's missing from a document it writes.
- **Twin:** none.
- **Limits:** it does not write a pipeline's record. Canon's `hrconvert2-approvals.py`, T-HRPROPRIETARY-005, does.
- **Status:** PENDING

## T-HRPROTECT-017 `sync_engine.py`

- **Path:** `Documentation/Build/Adoption/sync_engine.py`, as blob `5d43355`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It writes canon's own files of a later release over a copy of the tree, each with its lineage mark, & is what brought HRProtect from canon v5.1.0 to v5.1.5.
- **Run:** `python3 -I -B Documentation/Build/Adoption/sync_engine.py OLD_ENGINE NEW_ENGINE BASE_TREE OUT_TREE`, where OUT_TREE is a copy of BASE_TREE, which it writes in.
- **Needs:** Python 3, the two releases of canon & the tree as it stands.
- **Checks:** before it writes a file, it applies its rule to the old release & holds the result to the base tree, byte for byte. A file where that fails is left alone & named, with everything else it could not write by rule. From canon `da37f77`, v5.1.0, to `5775f81`, over a copy of public `4ea61b5`, it ended `108 same, 13 written, 1 added, 24 by hand, 0 gone`, & what it wrote for the kernel & the Engine is this commit's, byte for byte.
- **Can fail:** as it was first written, before this commit, its rule marked every line of a stamp's shape, & that proof failed for two files of canon v5.1.0 & named both. Handed an OUT_TREE that is not there, that is the base itself, or that is no copy of the base, it prints `STOPPED.` with the reason & exits `4`, having written nothing. T-HRPROTECT-015 holds what it writes.
- **Twin:** none.
- **Limits:** a file HRProtect changed, a document it adds to, a record or a pin of `protectCore.php`. It names each as left to do by hand.
- **Status:** PENDING

## T-HRPROTECT-018 `hrconvert2-doccheck.py`, HRProtect's copy

- **Path:** `Documentation/Build/hrconvert2-doccheck.py`, as blob `aedf10c`, stamped `v5.0.0ur`. Canon's T-HRPROPRIETARY-003 with Change 13: twenty six names an application may leave out. Unchanged since HRProtect v0.0.9.
- **Owner:** the HRProtect product chat, until canon takes Change 13
- **Measures:** what T-HRPROPRIETARY-003 measures, from the root of an application that carries part of the pipeline library.
- **Run:** from the root of the tree: `python3 -I -B Documentation/Build/hrconvert2-doccheck.py`
- **Needs:** Python 3.
- **Checks:** 39 plain text & 3 markdown documents at v1.0.0. It ends `Every check passed.` or `N finding(s).`
- **Can fail:** with F100-04 planted, one of the twenty six names taken out of its list, it printed `  NAMES    Documentation/ABOUT_PIPELINE_COMPONENTS.txt:374 makeWorkFolder() is not defined anywhere. …`, `1 finding(s).` & exited `1`.
- **Twin:** none.
- **Limits:** as T-HRPROPRIETARY-003.
- **Status:** PENDING

## T-HRPROTECT-019 `hrconvert2-messages-cli.php`, HRProtect's copy

- **Path:** `Documentation/Build/hrconvert2-messages-cli.php`, as blob `fa13cb3`, stamped `v5.0.0ur`. Canon's T-HRPROPRIETARY-004 with Change 14: a block of the catalogue that only files the tree does not hold raise is counted apart, as `APART`, & a misnamed file of canon's is `MISNAMED`. Unchanged since HRProtect v0.0.9.
- **Owner:** the HRProtect product chat, until canon takes Change 14
- **Measures:** what T-HRPROPRIETARY-004 measures, from the root of an application that carries part of the pipeline library.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-messages-cli.php`. It gives up root, so the tree must be one every account can read.
- **Needs:** PHP 8.1 or later with posix.
- **Checks:** at v1.0.0, 678 warnings & 172 errors held to the catalogue, & 138 counted apart. It ends `Every check passed.` or `N finding(s).`
- **Can fail:** with F100-05 planted, the catalogue's line for a warning of HRProtect's reworded, it printed `  UNDOCUMENTED  protectCore.php:888 raises a warning the catalogue has no line for: …` & a `STALE` line, `2 finding(s).`, & exited `1`. T-HRPROTECT-020 is its suite.
- **Twin:** none.
- **Limits:** as T-HRPROPRIETARY-004.
- **Status:** PENDING

## T-HRPROTECT-020 `test_messages-cli.php`

- **Path:** `Documentation/Build/Tests/test_messages-cli.php`, as blob `840290a`. HRProtect's, from its v0.0.9, Change 15. Canon does not hold it yet.
- **Owner:** the HRProtect product chat, until canon takes Change 15
- **Measures:** the message checker, T-HRPROTECT-019, run as a program against small applications the suite writes beneath its scratch folder, & against the tree it is run from.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_messages-cli.php`
- **Needs:** as T-HRPROTECT-001.
- **Checks:** 43, ending `test_messages: 43 checks, 43 passed, 0 failed.`
- **Can fail:** with F100-03 planted, the checker counting a block that names no file as another tree's, it printed `FAIL  2.2 so is one in a block that names no file at all, which is held as it always was`, ended `41 passed, 2 failed` & exited `1`. Eighteen faults were planted in the checker by hand at v0.0.9, & each failed it.
- **Twin:** none.
- **Limits:** it holds the checker's rules, & not the catalogue.
- **Status:** PENDING
