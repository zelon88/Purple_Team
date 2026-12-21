# TR-HRProtect Tool Register

**Product:** HRProtect
**Repository:** https://github.com/zelon88/HRProtect
**Owning chat:** the HRProtect product chat
**Last updated:** 2026-12-21, by the Quality Manager, at v1.0.0's push

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md), for [NCR-0010](../../RECORDS/NCR/NCR-0010.md). Every entry is at commit `c7d3936cd638b5bd5bddc3bbc4d09383523fee4a`, HRProtect v1.0.0, the commit of its release pull request, #9, whose tree, `753e4b3eb25fbe1963f463d10bf1e49c061bbdcc`, is the tree REL-HRProtect-v1.0.0 inspected, with its CHANGELOG block dated the day of the push, as the record's *Decision* clears. Before the push the entries named the delivery: commit `2418f19e5029e6fe2fe99e34230e5b8596e8c1db` in Town_Archive, marked `hrprotect/v1.0.0-final`, whose tree is `94b67ad2cb6c468d1984867173b0d84a482f7958`. No file an entry names differs between the two, so each blob is the same at both. The entries were first registered on `933e7612cf338157a7e1f182ef94b4f51e5e200c`, candidate 5, by #78. Five files named here differ between that commit & the release: those of T-HRPROTECT-008, 010, 013 & 015, & `engine_document_additions.txt`, one of T-HRPROTECT-016's four files of text. The other twenty two are the same blob in both. Each entry was calibrated by [REL-HRProtect-v1.0.0](../../RECORDS/RELEASES/REL-HRProtect-v1.0.0.md), & expires 2028-01-01. Through v0.0.9 these tools were kept in an archive outside every repository, so none was registered.

Twenty entries. Seventeen are HRProtect's own: six unit suites, their runner, three runners that install the application, the mutation runner, the fault planter & its two declared lists, & the three adoption tools. Three are tools of canon's that HRProtect changed or added, which wait in `Documentation/ENGINE_RECONCILIATION_HRPROTECT.txt` as Changes 13, 14 & 15: its copies of `hrconvert2-doccheck.py` & `hrconvert2-messages-cli.php`, stamped `v5.0.0ur`, & `test_messages-cli.php`. Every other test, checker & harness under `Documentation/Build` is canon v5.1.5's, byte for byte, & is in [TR-HRProprietary](TR-HRProprietary.md). The Tests README there differs from canon's too, by what HRProtect adds to it, & is a document, not a tool.

Every count & *Can fail* line below was read on 2026-12-20 from a run on a `git -c tar.umask=022 archive` of `2418f19e5029e6fe2fe99e34230e5b8596e8c1db`, or on a copy of it that holds the one fault the line names, each tool by its own command below, with PHP 8.3.6, bubblewrap 0.9.0, Python 3 & ClamAV 1.5.5. A line that tells of anything seen before this commit says so. ENGINE was HRProprietary at `5775f81`, canon v5.1.5. EARLIER was HRProtect at public `4ea61b5`, which is v0.0.9.

## Summary

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRPROTECT-001 | `Documentation/Build/Tests/test_hrprotect_check-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-002 | `Documentation/Build/Tests/test_hrprotect_coverage-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-003 | `Documentation/Build/Tests/test_hrprotect_schedule-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-004 | `Documentation/Build/Tests/test_hrprotect_scan-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-005 | `Documentation/Build/Tests/test_hrprotect_events-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-006 | `Documentation/Build/Tests/test_hrprotect_detach-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-007 | `Documentation/Build/Tests/hrprotect-suites.sh` | Harness | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-008 | `Documentation/Build/Tests/hrprotect-e2e.sh` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-009 | `Documentation/Build/Tests/hrprotect-stop-as-systemd.sh` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-010 | `Documentation/Build/Tests/hrprotect-upgrade.sh` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-011 | `Documentation/Build/Tests/hrprotect-mutate.py`, with `hrprotect-mutate-guards.json` & `hrprotect-mutate-explained.txt` | Harness | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-012 | `Documentation/Build/Tests/hrprotect-plant.py` | Harness | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-013 | `Documentation/Build/Tests/hrprotect-faults.json` | Fixture | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-014 | `Documentation/Build/Tests/hrprotect-faults-check.json` | Fixture | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-015 | `Documentation/Build/Adoption/check_adoption.py` | Checker | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-016 | `Documentation/Build/Adoption/adopt.sh`, with `adopt_error_descriptions.py` & its four files of text | Harness | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-017 | `Documentation/Build/Adoption/sync_engine.py` | Harness | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-018 | `Documentation/Build/hrconvert2-doccheck.py`, HRProtect's copy | Checker | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-019 | `Documentation/Build/hrconvert2-messages-cli.php`, HRProtect's copy | Checker | CALIBRATED | 2028-01-01 |
| T-HRPROTECT-020 | `Documentation/Build/Tests/test_messages-cli.php` | Suite | CALIBRATED | 2028-01-01 |

Every suite written in PHP reports the same way, through canon's `testlib-cli.php`, T-HRPROPRIETARY-007. It prints `FAIL  <label>  [<detail>]` for each check that fails, & ends with `<suite>: N checks, P passed, F failed.` It exits `0` only where every check passed, `1` where any failed, & `4` after `STOPPED.` & a reason where it could not run. The three runners written in bash print `  FAIL  <label>` & end with a line of their own, given below.

Every tool here needs a tree that no account but root can write, as `git -c tar.umask=022 archive` writes one. `Documentation/Build/Tests/README_HRPROTECT.txt` in the tree declares each tool as this file does, & holds the record of every run through v0.0.9.

**The faults.** `hrprotect-faults.json`, T-HRPROTECT-013, declares seventeen faults, F100-01 to F100-17, & two controls, C100-01 & C100-02. `hrprotect-plant.py`, T-HRPROTECT-012, plants each in a copy of the tree & runs the tool that must catch it by that tool's own command. Every *Can fail* line below that names an F100 fault was read from that run. The six unit suites are proven by T-HRPROTECT-011 as well, which changes `protectCore.php` by rule.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 285 of 285 in each of ten rounds of T-HRPROTECT-007, by the command above alone. In a copy, with `coverageChanges()` calling a part that came back lost & one that went gained, I100-01: `261 passed, 24 failed`, the first `FAIL  a part that was ready & is off stopped watching`, exit `1`. Put back, 285.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 270 of 270 in each of ten rounds. In a copy, with `coverageShortfall()` no longer counting a part that is `unable`, I100-02: `257 passed, 13 failed`, the first `FAIL  & such a scanner is a part that is not watching`, exit `1`. Put back, 270.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 148 of 148 in each of ten rounds. In a copy, with a run on a schedule reading fifteen paths where it reads sixteen, I100-03: `145 passed, 3 failed`, the first `FAIL  sixteen paths are read`, exit `1`. Put back, 148.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 316 of 316 in each of ten rounds. In a copy, with `scanExitStatus()` ending a scan that found only suspicious files as clean, I100-04: `315 passed, 1 failed`, `FAIL  one file suspicious is 1, whatever else is so`, exit `1`. With the first of T-HRPROTECT-011's 172 mutants planted by hand, a file staged without being compared with what was examined: `309 passed, 7 failed`. Put back, 316 each time. T-HRPROTECT-011 gave this entry's counts whole.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 304 of 304 in each of ten rounds. F100-01, planted by T-HRPROTECT-012: `FAIL  the template & config.php are both of the version protectCore.php requires`, `303 passed, 1 failed`, exit `1`, & C100-01 passed 304. In a copy, with the path an event shows no longer made printable, I100-05: `302 passed, 2 failed`, the first `FAIL  a file is named twice, once for a person & once for a program`. Put back, 304.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 242 of 242 in each of ten rounds. In a copy, with `scanIdentifierIsValid()` taking eleven hexadecimal digits for twelve, I100-06: six `FAIL` lines, the first `FAIL  an identifier is a date, a time & twelve hexadecimal digits`, then `STOPPED. PHP raised "Undefined array key "ReportPath""`, exit `4`. With the 101st of T-HRPROTECT-011's 172 mutants planted by hand, the scan that began first not named: `241 passed, 1 failed`, `FAIL  where another scan began first, the operator is told which`. I100-01 fails it as well, `232 passed, 10 failed`. Put back, 242 each time.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-007 `hrprotect-suites.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-suites.sh`, as blob `2f161c2`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It runs every suite that can be run from HRProtect's root, each by its own command inside `contained.sh`, for as many rounds as it is told: seventeen of canon's, T-HRPROPRIETARY-011 to 018 & 020 to 028, with T-HRPROTECT-020 beside them, & T-HRPROTECT-001 to 006. It is how the Engine is exercised ten times for a version, as SOP-005 asks.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/hrprotect-suites.sh RESULTS [ROUNDS]`, where RESULTS is a folder that does not exist yet, named from the filesystem root.
- **Needs:** what each suite needs. Three of canon's need PHP extensions no entry names yet: mbstring for `test_userkeys-cli.php` & `test_kernel-cli.php`, & xml for `test_gate-cli.php`. Without the two, a round ends `NOT ALL PASSED. 3 of 24 suite runs did not exit 0.` NCR-0034.
- **Checks:** none of its own. One round is 24 suite runs & 3622 checks, counted from each suite's last line. It writes what each run printed to `RESULTS/round-N/`, one line for each run to `RESULTS/summary.txt`, & ends `ALL PASSED. …` or `NOT ALL PASSED. …`. It exits `0` only where every run exited `0`, `1` where one did not, & `4` after `STOPPED.` where it ran nothing.
- **Can fail:** with F100-02 planted, the fault of F100-01, it printed `NOT ALL PASSED. 1 of 24 suite runs did not exit 0.` & exited `1`. With the control C100-02 it printed `ALL PASSED. 24 suite runs in 1 round(s), with 3622 checks counted from the suites' own last lines.` & exited `0`.
- **Twin:** none. Each suite can be run alone, by the command its own entry gives.
- **Limits:**
  - It leaves out `test_starter-cli.php`, T-HRPROPRIETARY-019, which is run from the Starter's assembly, & `test_limits-cli.php`, T-HRPROPRIETARY-029, which loads the Identify pipeline HRProtect does not adopt. It names both in its summary.
  - A suite ended at forty minutes, or one that stopped itself, leaves no count.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. Ten rounds by the command above: `ALL PASSED. 240 suite runs in 10 round(s), with 36220 checks counted from the suites' own last lines.`, exit `0`, in 685 seconds on two processors, each suite with the same count in every round. Before `php-mbstring` & `php-xml` were installed, one round ended `NOT ALL PASSED. 3 of 24 suite runs did not exit 0.`: see *Needs*. F100-02, planted by T-HRPROTECT-012: `NOT ALL PASSED. 1 of 24 suite runs did not exit 0.`, exit `1`, & C100-02 `ALL PASSED.` From a copy holding I100-01, one round by hand: `NOT ALL PASSED. 2 of 24 suite runs did not exit 0.`, exit `1`, the two being T-HRPROTECT-001 & 006. Put back: `ALL PASSED. 24 suite runs in 1 round(s), with 3622 checks counted from the suites' own last lines.` It refused a results folder that was there already, one not named from the filesystem root, & 0 rounds, each with `STOPPED.` & `4`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-008 `hrprotect-e2e.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-e2e.sh`, as blob `7f259eb`
- **Owner:** the HRProtect product chat
- **Measures:** every command of HRProtect's, run against an installation made with `-fp` in memory, as an administrator runs it. From v1.0.0 its part 25 runs a scan through the sandbox root builds, with a file of the script's own where each scanner is, & holds that the file is refused each of three settings beneath `/proc/sys` that it tries to open to write to. The file writes nothing.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh bash Documentation/Build/Tests/hrprotect-e2e.sh TREE [ENGINE]`
- **Needs:** root, bubblewrap, PHP 8.1 or later with posix, `/DATA` & `/var/www/html` present for the runner to lay memory over. ENGINE, canon's own tree, for three checks that put a file of canon's into the installation to see it refused. ClamAV for the scenarios that use it, & `unshare` for two of its parts, each of which says what it skipped. No network. Under two minutes. A host where the web server's account may build a user namespace with bubblewrap inside the runner, & where the Engine asks for no bubblewrap of its own. Ubuntu 24.04 as shipped is not one: there every check that rests on a scan fails, 244 of 996, & nothing printed says why. NCR-0034.
- **Checks:** 996 with ENGINE named, ClamAV installed & `unshare` here, ending `End to end: 996 passed, 0 failed.` It exits `0` only where none failed.
- **Can fail:** with F100-14 planted, the pin of the Engine left at `v5.1.0r`, it printed `The command -fp was refused because the Engine is unavailable.` beneath `FAIL  -fp from the tree: status 1, expected 0`, ended `220 passed, 776 failed` & exited `1`. With F100-15, the row `ABOUT_COVERAGE.txt` shows left at `0.0.9`, it failed 1, `what it prints is what ABOUT_COVERAGE.txt shows, to the letter, …`. With F100-16, the shipped `config.php` without `$SignInUploadPassWindow`, it failed 776 & printed `Missing Variables: SignInUploadPassWindow`. With F100-17, the flag for `/proc/sys` taken out of `sandboxCommand()`, it failed 4, the first `FAIL  a scan whose scanner tries three settings of the kernel's, in the sandbox root built for ScanCore: status 1, expected 0`, & ended `992 passed, 4 failed`. The three checks of part 25 that something was put back were each seen to fail once, before this commit, in a copy whose script gave each a state it must refuse.
- **Twin:** none.
- **Limits:**
  - No web server answers inside the runner, so its web tests are skipped, & it says so.
  - systemd is not running there, so no unit is started.
  - Of a sandbox, part 25 tries three settings beneath `/proc/sys`, with each scanner, as root, & nothing else. One host with systemd & AppArmor has run it, the Inspector's for REL-HRProtect-v1.0.0, with the system's bubblewrap & the Engine taking the host for a container. The Engine's own copy of bubblewrap under its own AppArmor profile has not run it.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. The kernel is 6.8.0-155, with systemd & AppArmor, & `kernel.apparmor_restrict_unprivileged_userns` reads 1. By the command above alone: `End to end: 752 passed, 244 failed.`, exit `1`, because the web server's account can build no sandbox inside the runner there: see *Needs*. Started as `sudo systemd-run --scope --quiet --unit=hrp-inspection-docker-NAME -- aa-exec -p flatpak --` & the command above without its `sudo`, which changes nothing on the machine: `End to end: 996 passed, 0 failed.`, exit `0`, in 100 seconds, with part 25's fourteen checks among them & the web tests skipped. Planted by T-HRPROTECT-012, started the same way: F100-14 `220 passed, 776 failed` beneath `FAIL  -fp from the tree: status 1, expected 0`, F100-15 `995 passed, 1 failed`, F100-16 `220 passed, 776 failed` with `Missing Variables: SignInUploadPassWindow`, & F100-17 `992 passed, 4 failed`, the first `FAIL  a scan whose scanner tries three settings of the kernel's, in the sandbox root built for ScanCore: status 1, expected 0`, with 996 of 996 before the first & after the last. F100-17 once more by hand, the flag taken out of `sandboxCommand()` in a copy: the same four lines, two for each scanner, `992 passed, 4 failed`, exit `1`. Put back, 996 of 996. The host's three settings read `0`, `0` & `9223372036854775807` before & after every run. Outside its runner it printed `STOPPED.` & exited `4`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. By the command above alone, on a kernel that restricts unprivileged user namespaces: `31 passed, 6 failed, 11 run(s) were over before the signal`, exit `1`, for T-HRPROTECT-008's reason. Started as `sudo systemd-run --scope --quiet --unit=hrp-inspection-docker-NAME -- aa-exec -p flatpak --` & the command above without its `sudo`: 92 passed & 0 failed three times of three, with no run over before the signal & no 502, in 24, 30 & 22 seconds. F100-13, planted by T-HRPROTECT-012 started the same way: `FAIL  nothing in the log is an error, but the 502 of a pipeline that was asking its scanner for its version as the signal came`, `91 passed, 1 failed`, exit `1`, with 92 of 92 before & after. Outside its runner it printed `STOPPED.` & exited `4`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-010 `hrprotect-upgrade.sh`

- **Path:** `Documentation/Build/Tests/hrprotect-upgrade.sh`, as blob `27dd4b0`. New at v1.0.0, in place of the upgrade test of v0.0.9.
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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. By the command above alone, on a kernel that restricts unprivileged user namespaces: `126 as expected, 27 not.`, exit `1`, for T-HRPROTECT-008's reason. Started as `sudo systemd-run --scope --quiet --unit=hrp-inspection-docker-NAME -- aa-exec -p flatpak --` & the command above without its `sudo`, with EARLIER public `4ea61b5` & again the tree v0.0.9's release held, 164 files: `upgrade to v1.0.0 from v0.0.9: 153 as expected, 0 not.`, exit `0`, in 14 seconds each. Planted by T-HRPROTECT-012 started the same way: F100-10 `148 as expected, 5 not.`, the first `FAIL  it counts what is missing, & names both versions`, F100-11 `152 as expected, 1 not.`, `FAIL  the Environment Core of v1.0.0 fetches the default branch for -u=edge, whatever its name`, & F100-12 `151 as expected, 2 not.`, the first `FAIL  it shows the setting it adds, at the Engine's default`, with 153 before & after. Handed v1.0.0 twice, & v0.0.9 twice, it printed `STOPPED.`, named the tree that was not the one asked for, & exited `4`. Outside its runner, the same.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-011 `hrprotect-mutate.py`, with its two files

- **Path:** `Documentation/Build/Tests/hrprotect-mutate.py`, as blob `5c783e0`, with `hrprotect-mutate-guards.json`, as blob `7fbad4e`, & `hrprotect-mutate-explained.txt`, as blob `3330cb6`
- **Owner:** the HRProtect product chat
- **Measures:** whether a unit suite fails on each small wrong change to `protectCore.php`, made by rule or written by hand.
- **Run:** from the root of the tree, as root: `sudo bash Documentation/Build/Tests/contained-install.sh python3 -I -B Documentation/Build/Tests/hrprotect-mutate.py TREE [--lines] [--guards] [--function NAME] [--list]`
- **Needs:** as T-HRPROTECT-008 without ENGINE, & Python 3. It builds no sandbox as the web server's account, so it runs by its own command on a host that restricts namespaces, as it did on Ubuntu 24.04. About thirty five minutes for `--lines` & between seven & eight for `--guards`, on two processors. Nothing else heavy should run beside it, because a suite that runs past two minutes is ended with its mutant.
- **Checks:** `--lines`: 1703 mutants made by rule, ending `1703 mutants were run in 1933 seconds. 1584 killed, 119 survived. 0 more would not parse & were not counted.` & `Of the 119 that survived, 119 are explained in hrprotect-mutate-explained.txt & 0 are not.` `--guards`: `172 mutants written by hand were run in 436 seconds. 172 killed, 0 survived, 0 could not be made.` It exits `0` only where every survivor of `--lines` is explained, no reason in `hrprotect-mutate-explained.txt` explains nothing, & every mutant of `--guards` was made & killed.
- **Can fail:** by three faults planted by hand in a copy of this commit, one at a time, with the copy put back after each.
  - With the one line that explains the survivor of `readScanState()` taken out of `hrprotect-mutate-explained.txt`, `--lines --function readScanState` printed `Of the 1 that survived, 0 are explained in hrprotect-mutate-explained.txt & 1 are not.` & `  SURVIVED  protectCore.php:790 readScanState()  FALSE -> TRUE`, & exited `1`.
  - With a line put in there for a change it never makes, the same command printed `  EXPLAINS NOTHING  protectCore.php | readScanState | TRUE -> FALSE | $fileWasRead = FALSE;` & exited `1`.
  - With neither, it ended `36 mutants were run in 41 seconds. 35 killed, 1 survived. 0 more would not parse & were not counted.`, with the one explained, & exited `0`.
  - With the fault of F100-01 in `Resources/config.php`, `--lines --function eventPathFields` printed `STOPPED. test_hrprotect_events-cli.php does not pass against the tree as it is, so no mutant was made.` & exited `4`. Before this commit, at the stamp of v1.0.0, it stopped the same way on a check of T-HRPROTECT-005 that had a version typed into it, which is how that check was found.
  - T-HRPROTECT-012 does not run this tool, so these three faults are in no declared list.
- **Twin:** T-HRPROTECT-012 proves the tools this cannot reach.
- **Limits:** the lines of `protectCore.php` that are in no function, the six functions no suite lifts, which it names, & every file of canon's.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. `--lines` whole: `1703 mutants were run in 2050 seconds. 1584 killed, 119 survived. 0 more would not parse & were not counted.` & `Of the 119 that survived, 119 are explained in hrprotect-mutate-explained.txt & 0 are not.`, exit `0`. `--guards`: `172 mutants written by hand were run in 450 seconds. 172 killed, 0 survived, 0 could not be made.`, 94 killed first by the scan suite & 78 by the detach suite, exit `0`. Both were run from a tree the Inspector's own account owned, which this register does not allow for: the six suites passed against it first with their counts, & each survivor is matched to its own line. From a copy that root owns, by the command above: `--lines --function readScanState` ended `36 mutants were run in 42 seconds. 35 killed, 1 survived.` with the one explained, exit `0`. With the survivor's line taken out of `hrprotect-mutate-explained.txt`: `Of the 1 that survived, 0 are explained in hrprotect-mutate-explained.txt & 1 are not.` & `SURVIVED  protectCore.php:790 readScanState()  FALSE -> TRUE`, exit `1`. With a line put in for a change it never makes: `EXPLAINS NOTHING  protectCore.php | readScanState | TRUE -> FALSE | $fileWasRead = FALSE;`, exit `1`. With F100-01's fault in the copy, `--lines --function eventPathFields`: `STOPPED. test_hrprotect_events-cli.php does not pass against the tree as it is, so no mutant was made.`, exit `4`. With each put back, exit `0`, & the copy was the tree again. Outside its runner it printed `STOPPED.` & exited `4`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-012 `hrprotect-plant.py`, the fault planter

- **Path:** `Documentation/Build/Tests/hrprotect-plant.py`, as blob `dcd0778`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** whether each tool fails on the faults a declared list says it must catch. It plants each fault in a copy of the tree, one at a time, runs the tool by its own command, holds it to exiting other than `0` with the line the fault names, & writes the file back. Each tool must pass before its first fault & again after its last, with the copy the tree again, byte for byte & mode for mode.
- **Run:** from the root of the tree, as root: `sudo python3 -I -B Documentation/Build/Tests/hrprotect-plant.py TREE ENGINE EARLIER SCRATCH [--faults=FILE] [--only=ID[,ID]] [--list]`
- **Needs:** Python 3, & what each tool it runs needs. SCRATCH, a folder that does not exist yet, which every account can read, outside `/tmp`, `/DATA`, `/var/www/html`, `/mnt`, `/run` & `/sys`. Sixteen to twenty minutes on two processors.
- **Checks:** one verdict for each entry: `CAUGHT`, `NOT CAUGHT` or `NOT PLANTED` for a fault, & `HELD` or `DID NOT HOLD` for a control. It ends with a line that counts them, & exits `0` only where every fault was caught, every control held & every tool passed before & after, `1` otherwise, & `4` after `STOPPED.` where it ran nothing.
- **Can fail:** with T-HRPROTECT-014 it printed `NOT CAUGHT: the tool passed.` for P100-01, `NOT CAUGHT: status 1, without the line it names.` for P100-02, `DID NOT HOLD.` for P100-03, `NOT PLANTED.` for P100-04 & `CAUGHT` for P100-05, then `4 fault(s): 1 caught & 3 not. 1 control(s): 0 held. 1 of 1 tool(s) passed before the first fault & again after the last.`, & exited `1`. With T-HRPROTECT-013 it printed `17 fault(s): 17 caught & 0 not. 2 control(s): 2 held. 9 of 9 tool(s) passed before the first fault & again after the last.` & exited `0`. Each time the copy it planted in was the tree again afterwards, byte for byte & mode for mode. Once, on a working copy before this commit, files of the tree it was reading from were changed while it ran, & it printed `THE COPY IS NOT THE TREE AGAIN` & exited `1`.
- **Twin:** T-HRPROTECT-011, for the unit suites.
- **Limits:**
  - A fault nobody declared. It shows that each tool can fail, & not that it fails wherever it should.
  - A fault whose text its file does not hold exactly once is `NOT PLANTED`, & is planted nowhere else.
  - TREE must not change while it runs. It compares the copy with TREE after each tool.
  - `--faults` takes a list of the tree's own, named from its root. Any other is refused, so a list is tried by putting it in a copy of the tree.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. With T-HRPROTECT-014, by the command its entry gives: the five verdicts as declared, `4 fault(s): 1 caught & 3 not. 1 control(s): 0 held. 1 of 1 tool(s) passed before the first fault & again after the last.`, exit `1`. With T-HRPROTECT-013, started as `sudo systemd-run --scope --quiet --unit=hrp-inspection-docker-NAME -- aa-exec -p flatpak --` & the command above without its `sudo`, because three of its nine tools install: `17 fault(s): 17 caught & 0 not. 2 control(s): 2 held. 9 of 9 tool(s) passed before the first fault & again after the last.`, exit `0`, in 1,122 seconds. By the command above alone, with `--only=` naming F100-01 to F100-09 & both controls: `9 fault(s): 9 caught & 0 not. 2 control(s): 2 held. 6 of 6 tool(s) passed before the first fault & again after the last.`, exit `0`, in 315 seconds. From a copy of the tree whose own list names, for F100-04, text its file does not hold: `F100-04   NOT PLANTED. Documentation/Build/hrconvert2-doccheck.py holds the text it is found by 0 time(s).`, `1 fault(s): 0 caught & 1 not.`, exit `1`. With the list put back: `CAUGHT`, exit `0`, & the copy was the tree again. `--list` named 19 entries. It refused a scratch folder that was there already, one beneath `/tmp`, one beneath a folder only root can read, & a list of faults outside the tree, each with `STOPPED.` & `4`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-013 `hrprotect-faults.json`

- **Path:** `Documentation/Build/Tests/hrprotect-faults.json`, as blob `a90e095`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It declares the faults v1.0.0's tools were shown to fail on: seventeen faults & two controls, of nine tools. F100-01 & C100-01 are for T-HRPROTECT-005, F100-02 & C100-02 for 007, F100-03 for 020, F100-04 for 018, F100-05 for 019, F100-06 to F100-09 for 015, F100-10 to F100-12 for 010, F100-13 for 009, & F100-14 to F100-17 for 008. Each entry says what it is, in `what`.
- **Run:** with T-HRPROTECT-012, as its entry says.
- **Needs:** the tree it was written for. Each fault's text must be in its file exactly once. F100-10 to F100-17 are of the three tools that install, & need what T-HRPROTECT-008 needs of the host.
- **Checks:** none.
- **Can fail:** with it, T-HRPROTECT-012 printed `CAUGHT` for every fault & `HELD` for both controls, & exited `0`.
- **Twin:** none.
- **Limits:** a fault is only as strong as the line it names. A version adds its own entries & mends the ones its stamp moved.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. With it, T-HRPROTECT-012 found each of the seventeen faults in its file exactly once & printed `CAUGHT` for each, with the line the entry names, & `HELD` for both controls, exit `0`: the whole list started as T-HRPROTECT-012's entry says, on a kernel with systemd & AppArmor, & F100-01 to F100-09 with both controls by the planter's own command alone. Each tool failed by the count the register gives for its fault: F100-01 1 of 304, F100-02 1 of 24 runs, F100-03 2 of 43, F100-04 one `NAMES`, F100-05 `UNDOCUMENTED` & `STALE`, F100-06 `MARKS`, F100-07 `MARKS` & `RECORD`, F100-08 `DOCUMENTS`, F100-09 `RECORD`, F100-10 5 of 153, F100-11 1, F100-12 2, F100-13 1 of 92, F100-14 776 of 996, F100-15 1, F100-16 776 & F100-17 4. F100-17 was caught on this kernel as on the product team's: with the flag for `/proc/sys` taken out, each scanner's stand-in opened a setting to write, & the first line was `FAIL  a scan whose scanner tries three settings of the kernel's, in the sandbox root built for ScanCore: status 1, expected 0`. In a copy of the tree, with F100-04's `find` altered so that its file no longer holds it: `NOT PLANTED.`, exit `1`. Put back: `CAUGHT`, exit `0`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. With it, by the command above, T-HRPROTECT-012 printed `NOT CAUGHT: the tool passed.` for P100-01, `NOT CAUGHT: status 1, without the line it names.` for P100-02, `DID NOT HOLD. A control, & the tool left with status 1.` for P100-03, `NOT PLANTED. Resources/config.php holds the text it is found by 0 time(s).` for P100-04 & `CAUGHT, with status 1 & the line it names` for P100-05, each as its `what` declares, then `4 fault(s): 1 caught & 3 not. 1 control(s): 0 held. 1 of 1 tool(s) passed before the first fault & again after the last.`, & exited `1`. It is a fixture the planter must fail on, & it did.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-015 `check_adoption.py`

- **Path:** `Documentation/Build/Adoption/check_adoption.py`, as blob `1f53cde`
- **Owner:** the HRProtect product chat
- **Measures:** whether the tree's copy of the Engine is canon's as it is distributed, by the eight rules its header lists: KEPT, MARKS, GUARDS, RECORDS, DOCUMENTS, RECORD, ARGUMENTS & MODES.
- **Run:** from the root of the tree: `python3 -I -B Documentation/Build/Adoption/check_adoption.py ENGINE TREE`
- **Needs:** Python 3 & ENGINE. Neither root nor bubblewrap. It reads both trees & changes neither.
- **Checks:** every file canon distributes, 149 at v5.1.5 with HRProtect's three pipelines. It prints one line for each finding, beginning with its rule, a count for each rule & `N finding(s).`, or `Every check passed.` It exits `0` only with no finding.
- **Can fail:** with F100-06 planted, a pin in `engine.php` without its `r`, it printed `  MARKS      Resources/Engine/engine.php differs from the Engine's, & a pin it holds carries no lineage mark: …` & exited `1`. With F100-07, a line of the Environment Core put back to canon v5.1.0's, MARKS & RECORD. With F100-08, a line of canon's taken out of `ABOUT_LOGGING.txt`, DOCUMENTS. With F100-09, an added file left out of the record's list, RECORD.
- **Twin:** in part. Purple_Team's `drift_check.py` holds the files its manifest names to canon's, by a rule of its own, & shares no code with this.
- **Limits:** whether a changed function still does what it did. It leaves `Documentation/SECURITY.md` & `SECURITY.txt` out, which are each repository's own. At v0.0.9 it passed a pin that had lost its mark, which is what F100-06 holds it to. As first registered it held a file HRProtect changed to no text of canon's, so it passed a pin without its mark in one: seen, once `engine.php` was such a file. It holds each pin of such a file to a mark now.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. Exit `0`, `Every check passed.`, 149 files, with ENGINE canon `5775f81`. Planted by T-HRPROTECT-012: F100-06 `MARKS`, 1 finding; F100-07 `MARKS` & `RECORD`, 2; F100-08 `DOCUMENTS`, 1; F100-09 `RECORD`, 1; exit `1` each, & exit `0` before & after. In a copy, with one line of `Resources/Engine/Cores/environmentCore.php` changed & recorded nowhere, I100-07: `MARKS  Resources/Engine/Cores/environmentCore.php differs from the Engine's, & its stamp or the version it declares does not carry ur` & a `RECORD` line, `2 finding(s).`, exit `1`. Put back, exit `0`. On a copy whose CHANGELOG entry is dated a day later & nothing else, exit `0`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-016 `adopt.sh`, with `adopt_error_descriptions.py`

- **Path:** in `Documentation/Build/Adoption`: `adopt.sh`, as blob `435e642`, `adopt_error_descriptions.py`, `a94fe4a`, `engine_document_additions.txt`, `37a3b9e`, `errors_block.txt`, `30eb261`, `errors_guards.txt`, `4ebce17`, & `errors_header_lines.txt`, `c50f666`
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It writes HRProtect's own part into the documents canon distributes & into its error catalogue, each from canon's copy, sets one mode, & ends by running T-HRPROTECT-015.
- **Run:** `bash Documentation/Build/Adoption/adopt.sh ENGINE TREE`. It writes in TREE, so it is run against a copy.
- **Needs:** Python 3, ENGINE, & canon's `add_to_engine_documents.py`, which the tree carries.
- **Checks:** none of its own. Each tool it runs stops it where a place an addition names is not found exactly once, or where a line of canon's would be lost. Run against a copy of the tree, it leaves every byte of the copy as it was.
- **Can fail:** T-HRPROTECT-015 holds what it wrote, & F100-08 is a line of canon's missing from a document it writes.
- **Twin:** none.
- **Limits:** it does not write a pipeline's record. Canon's `hrconvert2-approvals.py`, T-HRPROPRIETARY-005, does.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. Against a copy of the tree, with ENGINE canon `5775f81`: exit `0`, `Every check passed.`, & every byte of the copy as it was. With canon's own `ABOUT_COMMAND_LINE_ARGUMENTS.txt` put into the copy, it wrote the tree's file again, byte for byte. With a line an addition is placed by reworded in the copy's `engine_document_additions.txt`: it stopped, exit `1`, `Documentation/ABOUT_COMMAND_LINE_ARGUMENTS.txt holds the line "systemd service & a timer for each. Nothing enables a timer." 0 times, & it must hold it once.` With the file put back: exit `0`, & the copy was the tree again.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-017 `sync_engine.py`

- **Path:** `Documentation/Build/Adoption/sync_engine.py`, as blob `5d43355`. New at v1.0.0.
- **Owner:** the HRProtect product chat
- **Measures:** nothing by itself. It writes canon's own files of a later release over a copy of the tree, each with its lineage mark, & is what brought HRProtect from canon v5.1.0 to v5.1.5.
- **Run:** `python3 -I -B Documentation/Build/Adoption/sync_engine.py OLD_ENGINE NEW_ENGINE BASE_TREE OUT_TREE`, where OUT_TREE is a copy of BASE_TREE, which it writes in.
- **Needs:** Python 3, the two releases of canon & the tree as it stands.
- **Checks:** before it writes a file, it applies its rule to the old release & holds the result to the base tree, byte for byte. A file where that fails is left alone & named, with everything else it could not write by rule. From canon `da37f77`, v5.1.0, to `5775f81`, over a copy of public `4ea61b5`, it ended `108 same, 13 written, 1 added, 24 by hand, 0 gone`, & what it wrote for the kernel & the Engine is this commit's, byte for byte, but for `engine.php`, which HRProtect changed by Change 16.
- **Can fail:** as it was first written, before this commit, its rule marked every line of a stamp's shape, & that proof failed for two files of canon v5.1.0 & named both. Handed an OUT_TREE that is not there, that is the base itself, or that is no copy of the base, it prints `STOPPED.` with the reason & exits `4`, having written nothing. T-HRPROTECT-015 holds what it writes.
- **Twin:** none.
- **Limits:** a file HRProtect changed, a document it adds to, a record or a pin of `protectCore.php`. It names each as left to do by hand.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. From canon `da37f77` to `5775f81`, over a copy of public `4ea61b5`: `108 same, 13 written, 1 added, 24 by hand, 0 gone`, exit `0`, & beneath `Resources/Kernel` & `Resources/Engine` what it wrote is this commit's, byte for byte, but for `engine.php`. Handed an OUT_TREE that is not there: `STOPPED. OUT_TREE is …, which holds no protectCore.php. Nothing was written.`, exit `4`. Handed the base itself: `STOPPED. OUT_TREE is a copy of BASE_TREE that this writes in, & the two named are one folder. Nothing was written.`, exit `4`. Handed the tree it had just written: `STOPPED. OUT_TREE is not a copy of BASE_TREE, in Documentation/ABOUT_AUTHENTICATION.txt & 13 more. Nothing was written.`, exit `4`. With one line of the base's `authenticationCore.php` reworded, in the base & its copy: `108 same, 12 written, 1 added, 25 by hand, 0 gone`, the file named `BY HAND … changed in the Engine` & left as the base holds it. The base it read was unchanged afterwards.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. Exit `0`, 39 plain text & 3 markdown documents. F100-04, planted by T-HRPROTECT-012: `NAMES    Documentation/ABOUT_PIPELINE_COMPONENTS.txt:374 makeWorkFolder() is not defined anywhere.`, `1 finding(s).`, exit `1`. In a copy, with a function's name misspelled in `ABOUT_COVERAGE.txt`, I100-08: `NAMES    Documentation/ABOUT_COVERAGE.txt:463 scheduledScanPathz() is not defined anywhere. Name what the code calls it now`, `1 finding(s).`, exit `1`. Put back, exit `0`. On a copy whose CHANGELOG entry is dated a day later & nothing else, exit `0`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

## T-HRPROTECT-019 `hrconvert2-messages-cli.php`, HRProtect's copy

- **Path:** `Documentation/Build/hrconvert2-messages-cli.php`, as blob `fa13cb3`, stamped `v5.0.0ur`. Canon's T-HRPROPRIETARY-004 with Change 14: a block of the catalogue that only files the tree does not hold raise is counted apart, as `APART`, & a misnamed file of canon's is `MISNAMED`. Unchanged since HRProtect v0.0.9.
- **Owner:** the HRProtect product chat, until canon takes Change 14
- **Measures:** what T-HRPROPRIETARY-004 measures, from the root of an application that carries part of the pipeline library.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-messages-cli.php`. It gives up root, so the tree must be one every account can read.
- **Needs:** PHP 8.1 or later with posix.
- **Checks:** at v1.0.0, 678 warnings & 172 errors held to the catalogue, & 138 counted apart. It ends `Every check passed.` or `N finding(s).`
- **Can fail:** with F100-05 planted, the catalogue's line for a warning of HRProtect's reworded, it printed `  UNDOCUMENTED  protectCore.php:889 raises a warning the catalogue has no line for: …` & a `STALE` line, `2 finding(s).`, & exited `1`. T-HRPROTECT-020 is its suite.
- **Twin:** none.
- **Limits:** as T-HRPROPRIETARY-004.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. Exit `0`, 678 warnings & 172 errors held to the catalogue, & 138 counted apart in 19 `APART` lines. F100-05, planted by T-HRPROTECT-012: `UNDOCUMENTED  protectCore.php:889 raises a warning the catalogue has no line for: …` & `STALE         Documentation/ERROR_DESCRIPTIONS.txt:12612 documents a warning no call in the tree agrees with: …`, `2 finding(s).`, exit `1`. In a copy, with one word of a warning changed in `protectCore.php` & not in the catalogue, I100-09: `UNDOCUMENTED  protectCore.php:2842 …` & `STALE         Documentation/ERROR_DESCRIPTIONS.txt:12723 …`, `2 finding(s).`, exit `1`. Put back, exit `0`.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.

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
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProtect-v1.0.0, on a `git -c tar.umask=022 archive` of `2418f19` that root owns, on Ubuntu 24.04.5 with PHP 8.3.6, bubblewrap 0.9.0, Python 3.12.3 & ClamAV 1.5.5. 43 of 43 in each of ten rounds. F100-03, planted by T-HRPROTECT-012: `FAIL  2.2 so is one in a block that names no file at all, which is held as it always was` & `FAIL  4.5 a rule ends what a sentence said, so a block after it that names no file is held`, `41 passed, 2 failed`, exit `1`, with 43 of 43 before & after.
- **Status:** CALIBRATED on 2026-12-21. Expires 2028-01-01.
