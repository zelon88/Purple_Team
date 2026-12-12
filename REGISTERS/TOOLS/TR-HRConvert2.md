# TR-HRConvert2 Tool Register

**Product:** HRConvert2
**Repository:** https://github.com/zelon88/HRConvert2
**Owning chat:** the HRConvert2 product chat
**Last updated:** 2026-12-11

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md). T-HRCONVERT2-001 to 008 were registered at commit `84bf0944196fe540d8768d6c09647baec99112ec`, where HRConvert2's v4.4.3 tag points. v4.4.4 changes 001, 003, 004 & 005, adds 009 to 014 under [NCR-0010](../../RECORDS/NCR/NCR-0010.md), & retires 007. Those entries are at commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, whose tree, `b16ff80f8c0b0ea47fe19dbb490cbaf783030b22`, is the tree REL-HRConvert2-v4.4.4 inspected, with v4.4.3's file modes kept. Before the push they named the drop in `HRConvert2-v4.4.4.tar.gz`, SHA-256 `7635221666a0dec0ef60ad5b429e8f92546b296fdb15c73d7967ee7e17521d82`, which the Inspector received.

v4.4.5 changes 014 alone. That entry is at commit `dbf0116d72fb0ce77eeb0fb088ca163f7aa35179`, HRConvert2 v4.4.5, whose tree, `094590fcdaf1bccce2ce3a834650c6d587d213bc`, is the tree REL-HRConvert2-v4.4.5 inspected. Before the push it named the v4.4.5 drop in, `HRConvert2-v4.4.5.tar.gz`, SHA-256 `03fb2edb4b533c660fc052742ae5c4d04469d2116042c89b0cee5f709e676d1a`. The drop in is cumulative over `84bf094` & carries v4.4.4's 37 files, so it gives the same tree unpacked over `84bf094` or over `2f9473c`. The 14 files that are 755 in the base arrive at 755, so it changes no mode, & committed as it stands, which is also with the base's file modes kept, it is git tree `094590fcdaf1bccce2ce3a834650c6d587d213bc`. With those 14 at 644, as v4.4.4's drop in shipped them, it would be `13b8bcf675994fdd91dbc2c99055c277340ea4e6`. Over `2f9473c` it changes 46 files: 35 new to the drop in, & 11 of v4.4.4's changed again.

v4.4.6 changes 005 & 010 to 014, & adds 015, the page validation tool REL-HRConvert2-v4.4.4 finding 1 asked for. Until v4.4.6 is pushed, those entries name the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, & each its blob in it, & they name the commit once it is pushed. The drop in is cumulative over `8c1df5a`, the merge of v4.4.5's pull request, whose tree is `094590fcdaf1bccce2ce3a834650c6d587d213bc`, v4.4.5's. It holds 65 files, 9 of them new. Each keeps `8c1df5a`'s mode, & each new file is 644. It supersedes the first v4.4.6 drop in, `HRConvert2-v4.4.6.tar.gz`, SHA-256 `fe767a6a304b52193a31fc0881bc8f08ed80f686f447856d547cd9fb8e4c9bca`, & the approvals E1 to E3 delivered over it, & differs from the first in `Documentation/CHANGELOG.txt` & the Model & Ebook records alone, so each tool here is the first's byte for byte. Unpacked over a `git -c tar.umask=022 archive` of `8c1df5a`, the first gave the tree the HRConvert2 chat tested, & this one gives that tree with those three files changed.

Thirteen tools in use are HRConvert2's own from v4.4.6, with one fixture, & T-HRCONVERT2-007 is retired. Until v4.4.6 there were twelve. Every other test, checker & harness in the repository is byte for byte canon's at `6235cad`, which holds HRProprietary v5.1.1, the canon HRConvert2 v4.4.3 & v4.4.4 carry. From v4.4.5 they are canon's at `5c3eb01`, which holds v5.1.4, byte for byte. There test_install & test_starter are v5.1.2's, which TR-HRProprietary says they become when v5.1.2 is pushed. That covers the checkers & approval tools under `Documentation/Build`, & the 19 suites with their library & runners under `Documentation/Build/Tests`. Canon registers those. No tool HRConvert2 carries from canon differs from canon's copy. ScanCore's two tools, bundled under `Resources/Pipelines/ScanCore/ScanCore/Documentation/Build`, are ScanCore's, & canon bundles the same copies.

Three of the four suites, 001 to 003, exercise canon's own code, which HRConvert2 carries unchanged: the Engine's `isPubliclyRoutableIP()`, & the kernel's `parseArgumentVector()` & `redeclare()`. No canon suite tests those three functions at `6235cad`, nor at `5c3eb01`. The fourth suite tests HRConvert2's copy of the OpenSCAD pipeline, which differs from canon's.

The repository holds one fixture, T-HRCONVERT2-014, from v4.4.4. Each suite carries its cases in its own file, & each probe works on the host & the file it is given.

No "Can fail" line below is a calibration. Each fault was planted by the HRConvert2 chat, which maintains these tools. From v4.4.4 each is declared in T-HRCONVERT2-014 & planted by T-HRCONVERT2-013, in a copy of the tree or in an installation kept for testing, never in the repository, so an Inspector plants the same faults & sees the same failures.

**Calibrated on 2026-12-11.** The Inspector for [REL-HRConvert2-v4.4.4](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.4.md) calibrated T-HRCONVERT2-001 to 004 & 009 to 014 under WI-003, each by its own command below: in the drop in unpacked over a `git -c tar.umask=022 archive` of `84bf094`, in scratch copies of that tree, & in an installation of the v4.4.3 tag upgraded to it. Each passed the tested tree, failed on the fault T-HRCONVERT2-014 declares for it or on one the Inspector planted, & passed again with the file put back byte for byte, & each failure named its check & what it saw. Each entry's *Calibrated* line names the tool's blob as delivered. T-HRCONVERT2-012 is calibrated in Chrome Headless Shell 158.0.8127.107 & 160.0.8195.19, driven by Playwright 1.63.0 for Python, & not in Chrome for Testing 160.0.8195.19's new headless mode, where it failed a good tree. T-HRCONVERT2-005 could not run in the Inspector's workspace, & 006 & 008 were not run, so those three stay PENDING. Every calibration expires on 2027-01-01.

**Calibrated on 2026-12-11, for v4.4.5.** The Inspector for [REL-HRConvert2-v4.4.5](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.5.md) calibrated T-HRCONVERT2-014's v4.4.5 copy under WI-003, & found every other entry's file to be the blob calibrated above, byte for byte. T-HRCONVERT2-005 again could not run, & 006 & 008 were not run.

**Calibrated on 2026-12-11, for v4.4.6.** The Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md) calibrated T-HRCONVERT2-010 to 015's v4.4.6 copies under WI-003, each by its own command: in the drop in unpacked over a `git -c tar.umask=022 archive` of `8c1df5a`, in scratch copies of it, & in installations of v4.4.5 & of the v4.4.4 tag upgraded to it. Each passed the tested tree, failed on a fault T-HRCONVERT2-014 declares or one the Inspector planted, & passed again with the file put back byte for byte. Every other entry's file is the blob calibrated above, byte for byte. T-HRCONVERT2-005 again could not run, & 006 & 008 were not run.

**Delivery 2, for v4.4.6.** `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, supersedes the first v4.4.6 drop in & the approvals E1 to E3, & differs from the first in `Documentation/CHANGELOG.txt` & the Model & Ebook records alone. So each tool in it is the copy calibrated above, byte for byte, & each calibration stands for it. Committed as it is unpacked over `8c1df5a`, it gives git tree `d6bf7a6b6f16b354ff97e7a8fc2898b1f94f528d`, which [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md) names, so the commit pushed can be checked against it. The first drop in gave `2ce2b2ba82a10240b2b684844b48418e2f38d24e`.

## Summary

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCONVERT2-001 | `Documentation/Build/hrconvert2-test-addresses-cli.php` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-002 | `Documentation/Build/hrconvert2-test-cliargs-cli.php` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-003 | `Documentation/Build/hrconvert2-test-redeclare-cli.php` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-004 | `Documentation/Build/hrconvert2-test-scad-cli.php` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-005 | `Documentation/Build/hrconvert2-test-egress.sh` | Harness | PENDING | |
| T-HRCONVERT2-006 | `.github/workflows/docker-build.yml`, step `Smoke test` | Harness | PENDING | |
| T-HRCONVERT2-007 | `Documentation/Build/bisect.sh` | Probe | RETIRED | |
| T-HRCONVERT2-008 | `Documentation/Build/diagnose-bwrap.sh` | Probe | PENDING | |
| T-HRCONVERT2-009 | `Documentation/Build/hrconvert2-run-suites.sh` | Harness | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-010 | `Documentation/Build/hrconvert2-test-e2e.py` | Harness | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-011 | `Documentation/Build/hrconvert2-test-dropin.py` | Harness | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-012 | `Documentation/Build/hrconvert2-test-signin.py` | Suite | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-013 | `Documentation/Build/hrconvert2-plant-faults.py` | Harness | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-014 | `Documentation/Build/hrconvert2-faults.txt` | Fixture | CALIBRATED | 2027-01-01 |
| T-HRCONVERT2-015 | `Documentation/Build/hrconvert2-test-html.py` | Harness | CALIBRATED | 2027-01-01 |

The four suites run the same way. Each runs from the root of the tree, beside `convertCore.php`, as any user, & a suite started as root drops its privilege first & says so. Each lifts the functions it tests out of their source file & runs them alone, so it loads no configuration, writes nothing & needs no network. Each exits `0` when every case is right, `1` when any is wrong, & `2` when it cannot find its source file from where it was started.

## T-HRCONVERT2-001 `hrconvert2-test-addresses-cli.php`

- **Path:** `Documentation/Build/hrconvert2-test-addresses-cli.php`, at commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4. HRConvert2's own, stamped v4.4.4, where its header was corrected to name `Resources/Engine/engine.php` & nothing else changed. Registered first at `84bf094`, stamped v4.0.6.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether `isPubliclyRoutableIP()`, the Engine's one judge of whether an address is public, gives the answer its table expects for 20 addresses: public, private & reserved, written in IPv4, IPv6 & IPv4-in-IPv6 forms.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-addresses-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Engine/engine.php`. Started as root, it drops to the sudo user or to nobody, who must be able to read that file. It takes under a second.
- **Checks:** 20. It prints `WRONG <address> got <answer>` for each wrong answer, & ends `20 addresses tested, N wrong`.
- **Can fail:** seen on 2026-12-09 at this commit. With the line deleted from `isPubliclyRoutableIP()` that judges an IPv4 address carried inside IPv6 as that IPv4 address, it printed five `WRONG <address> got true` lines & `20 addresses tested, 5 wrong`, & exited `1`. It passed again once the line was put back. Seen again on 2026-12-10 on the v4.4.4 tree, planted by T-HRCONVERT2-013 as fault F01, with the same count.
- **Twin:** none.
- **Limits:**
  - It judges only the 20 addresses in its table. A new form is seen only once it is added there.
  - It judges addresses as written. A host name, & what it resolves to, is not seen.
  - It lifts `isPubliclyRoutableIP()` & `addressIsInRange()` out of `engine.php` with a stand-in for `purgeSensitiveMemory()`, so the code that calls them is not seen.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, in a scratch copy of the drop in over `84bf094`, where this tool is blob `0015cf2`, as delivered. On the tested tree it printed `20 addresses tested, 0 wrong` & exited `0`. With F01 planted by T-HRCONVERT2-013 it printed `20 addresses tested, 5 wrong` & exited `1`, & so it did with the same fault under another name, the Inspector's own. Put back, it passed again.
- **Status:** CALIBRATED on 2026-12-11. Expires 2027-01-01.

## T-HRCONVERT2-002 `hrconvert2-test-cliargs-cli.php`

- **Path:** [`Documentation/Build/hrconvert2-test-cliargs-cli.php`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/hrconvert2-test-cliargs-cli.php), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v3.9.9.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether the kernel's `parseArgumentVector()` reads 16 command lines as a table written by hand says, as the inline parsing it replaced did, & the same whatever their case.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-cliargs-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Kernel/kernel.php`. Started as root, it drops to uid 65534, which must be able to read that file. It takes under a second.
- **Checks:** 16 command lines, each checked three ways, & one check that its own comparison catches 5 planted wrong answers. It prints a `WRONG`, `DIFFERS` or `NOT CASE INSENSITIVE` line for each miss, then four count lines, then `PASS` or `FAIL`.
- **Can fail:** seen on 2026-12-09 at this commit. With `strtolower()` taken off the command in `parseArgumentVector()`, it printed `WRONG  command is lowercased: Command expected '--version' & got '--VERSION'.`, one `DIFFERS` line & 14 `NOT CASE INSENSITIVE` lines, then `16 vectors tested, 1 wrong`, `16 vectors compared against the inline parser, 1 disagreements`, `16 vectors re-parsed upper cased, 14 case sensitivities`, `the comparison caught 5 of 5 planted wrong answers` & `FAIL`, & exited `1`. It passed again once the call was put back. Seen again on 2026-12-10 on the v4.4.4 tree, planted by T-HRCONVERT2-013 as fault F02. The file is unchanged in v4.4.4.
- **Twin:** none.
- **Limits:**
  - It reads only its 16 command lines.
  - Agreement with the inline parser shows that nothing changed when the kernel's parser replaced it, not that either is right. The table written by hand is what holds the parser to its intent.
  - It lifts `parseArgumentVector()` alone, with a stand-in for `purgeSensitiveMemory()`, so what the kernel does with the answer is not seen.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, in a scratch copy of the drop in over `84bf094`, where this tool is blob `5e26624`, this commit's byte for byte. On the tested tree it printed its counts with nothing wrong, `the comparison caught 5 of 5 planted wrong answers` & `PASS`, & exited `0`. With F02 planted it printed `16 vectors re-parsed upper cased, 14 case sensitivities` & exited `1`. Put back, it passed again.
- **Status:** CALIBRATED on 2026-12-11. Expires 2027-01-01.

## T-HRCONVERT2-003 `hrconvert2-test-redeclare-cli.php`

- **Path:** `Documentation/Build/hrconvert2-test-redeclare-cli.php`, at commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4. HRConvert2's own, stamped v4.4.4. Registered first at `84bf094`, stamped v4.0.6.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether the kernel's `redeclare()` leaves the expected value in four idioms the application uses it in: a chain of string appends, a string built up from empty, an array grown by merges & then de-duplicated, & an array element passed by reference.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-redeclare-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Kernel/kernel.php`. Started as root, it drops to the sudo user or to nobody, who must be able to read that file. It takes under a second.
- **Checks:** 4. It prints `FAIL <idiom>: <value>` for each wrong value, & `FAIL <idiom>: stopped by <error>` for an idiom that stops PHP, from v4.4.4, & always ends `4 idioms tested, N failing`.
- **Can fail:** seen on 2026-12-09 at this commit. With the assignment in `redeclare()` moved above the purge, so that it shreds the value it was asked to store, it printed `FAIL string chain: ''` & `FAIL sessionParams: ''`. PHP then stopped with `Uncaught TypeError: array_merge(): Argument #1 must be of type array, null given` at the test's line 116, before its count line, & it exited `255`. It passed again once the assignment was put back. v4.4.4 runs each idiom alone. The same fault, planted on 2026-12-10 by T-HRCONVERT2-013 as F03, printed four `FAIL` lines, the array merge's as `stopped by TypeError, array_merge(): Argument #1 must be of type array, null given`, & `4 idioms tested, 4 failing`, & exited `1`.
- **Twin:** none.
- **Limits:**
  - It checks the value `redeclare()` leaves, not that the old value's bytes were overwritten.
  - It covers four idioms, with `redeclare()`, `purgeSensitiveMemory()` & `getChildFunction()` lifted out of the kernel, so the callers themselves are not seen.
  - Until v4.4.4, a fault that emptied an array stopped it before its count line, as the first fault above did. From v4.4.4 an idiom that stops PHP is reported failing & the idioms after it still run.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, in a scratch copy of the drop in over `84bf094`, where this tool is blob `1ca3853`, as delivered. On the tested tree it printed `4 idioms tested, 0 failing` & exited `0`. With F03 planted it printed four `FAIL` lines, the array merge's as `stopped by TypeError, array_merge(): Argument #1 must be of type array, null given`, & `4 idioms tested, 4 failing`, & exited `1`, as *Can fail* says. Put back, it passed again.
- **Status:** CALIBRATED on 2026-12-11. Expires 2027-01-01.

## T-HRCONVERT2-004 `hrconvert2-test-scad-cli.php`

- **Path:** `Documentation/Build/hrconvert2-test-scad-cli.php`, at commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4. HRConvert2's own, stamped v4.4.4, where its header was corrected to name the pipeline & nothing else changed. Registered first at `84bf094`, stamped v4.0.6. It tests HRConvert2's copy of `Resources/Pipelines/Scad/pipeline.php`.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether `sanitizeSCAD()` finds every statement that reads a file in 18 OpenSCAD inputs, & whether `rectifySCAD()` leaves none live, verifies itself & keeps the line count in 11 more.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-scad-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Pipelines/Scad/pipeline.php`. Started as root, it drops to the sudo user or to nobody, who must be able to read that file. It does not need OpenSCAD. It takes under a second.
- **Checks:** 29, 18 for the scan & 11 for the rewrite. It prints a `MISS` line for each wrong case, & ends `18 evasions tested, N wrong` & `11 rewrites tested, N wrong`.
- **Can fail:** seen on 2026-12-09 at this commit. With `'include'` taken out of the keywords `sanitizeSCAD()` looks for, it printed eight `MISS <case> expected N found M` lines, `18 evasions tested, 8 wrong` & `11 rewrites tested, 0 wrong`, & exited `1`. It passed again once the keyword was put back. Seen again on 2026-12-10 on the v4.4.4 tree, planted by T-HRCONVERT2-013 as fault F04, with the same counts.
- **Twin:** none.
- **Limits:**
  - It covers its 29 cases. A new way of writing a statement is seen only once it is added there.
  - OpenSCAD never runs, so what OpenSCAD itself would read is not seen.
  - It lifts three functions out of the pipeline, with stand-ins for `errorEntry()`, `getExtension()` & `purgeSensitiveMemory()`, so the rest of the pipeline is not seen.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, in a scratch copy of the drop in over `84bf094`, where this tool is blob `74c1536`, as delivered. On the tested tree it printed `18 evasions tested, 0 wrong` & `11 rewrites tested, 0 wrong` & exited `0`. With F04 planted it printed `18 evasions tested, 8 wrong` & exited `1`. Put back, it passed again.
- **Status:** CALIBRATED on 2026-12-11. Expires 2027-01-01.

## T-HRCONVERT2-005 `hrconvert2-test-egress.sh`

- **Path:** `Documentation/Build/hrconvert2-test-egress.sh`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `4bf22c4`. HRConvert2's own, stamped v4.4.6. It answers `--help` with its usage, & refuses an argument it does not know with its usage & exit `2`, & nothing else changed. The commit is named here once v4.4.6 is pushed. At commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, it is blob `9c57b76`, stamped v4.4.4. Registered first at `84bf094`, stamped v3.9.3.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether, on this host, pasta & bubblewrap with `Documentation/Build/hrconvert2-egress.sh` as the sandbox's entry point let `curl` reach a pinned address & refuse one that was not pinned.
- **Run:** as the web server's account, from the root of the tree: `sudo -u www-data bash Documentation/Build/hrconvert2-test-egress.sh`. It changes to the root of the tree itself. `--help` prints its usage, from v4.4.6.
- **Needs:** bash, pasta (the passt package), bubblewrap, nftables & curl; an account that can read the tree; a host that can open a tap device, which a container often cannot; & outbound DNS & HTTPS to github.com. It gives up after 60 seconds.
- **Checks:** 2. The pinned destination must answer `200`, `301` or `302`, & the unpinned one must be refused, which from v4.4.4 it reads from curl's exit status. It prints both answers, then `EGRESS FILTER PROVED ON THIS HOST` & exits `0`, or `not proved` with pasta's output & exits `1`. It exits `2` when a tool is missing or github.com does not resolve.
- **Can fail:** Not yet shown. T-HRCONVERT2-014 declares the fault as F06, the filter's policy set to accept, & T-HRCONVERT2-013 plants it where pasta can run. Not seen in the HRConvert2 chat's workspace, where pasta cannot open a tap device, nor in the workspace of the Inspector for REL-HRConvert2-v4.4.4, where pasta did not finish as the web server's account or as root. Nor, on 2026-12-11, in the HRConvert2 chat's workspace for v4.4.6, for the same reason.
- **Twin:** none.
- **Limits:**
  - Until v4.4.4 its second check could not pass. On a refused or timed out request, curl prints `000` & exits non-zero, so the `|| echo REFUSED` after it adds `REFUSED`, & the check reads `000REFUSED`, which it did not accept. Seen on 2026-12-09 with curl 8.5.0, by running that line alone. [NCR-0011](../../RECORDS/NCR/NCR-0011.md). From v4.4.4 the check reads curl's exit status, & a refused request, which exits 1 to 99, passes it. Shown on that line alone, not yet end to end.
  - It proves a design the application does not run at this commit. `hrconvert2-egress.sh` is started by this test alone, & `ABOUT_NETWORK_ISOLATION.txt` says `sandboxCommand` is not taught it until this test passes.
  - It tries one pinned destination, github.com, & one unpinned one, `http://1.1.1.1/`.
- **Status:** PENDING

## T-HRCONVERT2-006 `docker-build.yml` smoke test

- **Path:** [`.github/workflows/docker-build.yml`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/.github/workflows/docker-build.yml), job `test`, step `Smoke test`, lines 103 to 149, at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v4.1.7.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether the Docker image built from the checkout starts, & answers a request for `convertCore.php` within 60 tries a second apart, on amd64 & on arm64.
- **Run:** by GitHub Actions. A pull request to master runs it on both architectures & publishes nothing. A push to master, a `v*.*.*` tag or a start by hand from the Actions tab runs it too, & then publishes the image to Docker Hub once both pass. To run it locally, from the root of the tree with Docker, build with `docker build -f Documentation/Build/Dockerfile -t temp-test-image .` & then run the step's script, lines 105 to 149.
- **Needs:** GitHub's `ubuntu-latest` & `ubuntu-24.04-arm` runners; Docker with Buildx; the actions `actions/checkout@v4`, `docker/setup-buildx-action@v3` & `docker/build-push-action@v6`; & the network, to build the image. With a warm cache each job took under five minutes at this commit, & the step itself about ten seconds.
- **Checks:** 1 on each architecture, 2 in all, reported as the result of the `test (linux/amd64, …)` & `test (linux/arm64, …)` jobs. A pass prints `The application answered after Ns.` Pass or fail, it then prints the container's state, its logs, its `-v` output & HRConvert2's logs, each in a group of its own. A failure ends `::error::The smoke test failed. The groups above explain why.`, after `::error::The container exited after Ns without answering.` when the container stopped. Both passed at this commit in [run 48215344727](https://github.com/zelon88/HRConvert2/actions/runs/48215344727), the v4.4.3 tag's build.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It shows that the image starts & answers. It converts nothing & runs no suite.
  - Any answer below HTTP 400 passes it, & no answer within its 60 tries fails it.
  - It prints `-v` & the logs for a reader, & their exit codes never fail it.
  - It runs the container with `SYS_ADMIN` added, so a container without it is not seen.
  - The `publish` job builds the image again from the same cache, so the image published is the image tested only where every layer came from that cache.
- **Status:** PENDING

## T-HRCONVERT2-007 `bisect.sh`

- **Path:** [`Documentation/Build/bisect.sh`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/bisect.sh), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v4.0.0, until canon took it in at v5.1.3, byte for byte, under [NCR-0009](../../RECORDS/NCR/NCR-0009.md). From then it is canon's, & canon registers it.
- **Owner:** the HRConvert2 product chat
- **Measures:** in which of eight bubblewrap configurations, from a fixed base up to no sandbox at all, LibreOffice can convert a given `.docx` to PDF as the web server's account.
- **Run:** as root, from the root of the tree: `sudo bash Documentation/Build/bisect.sh /path/to/any.docx`. `APACHE_USER` names an account other than `www-data`.
- **Needs:** root, bash, bubblewrap & LibreOffice; the web server's account; & a `.docx` to convert. No network.
- **Checks:** 8 stages. Each prints `RESULT   PASS, N byte PDF`, or `RESULT   FAIL` with up to six lines of what the stage printed, & the run ends `FIRST PASS.  <stage>`, or `NONE`.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It gives no verdict. It exits `0` whatever the stages show, & `1` only when it is given no file.
  - It runs a fixed list of stages that add to its base. It does not remove one permission at a time, as `ABOUT_NETWORK_ISOLATION.txt` describes it.
  - Its stages do not run from narrowest to widest. Stages 1 & 2 bind all of `/etc` & `/var`, wider than stages 3 to 6, so `FIRST PASS` can name a wider stage than the narrowest that worked. Each stage's own line is the answer.
  - It is written for LibreOffice. Another dependency needs the script edited, as its header says.
  - Its base flags are its own copy & do not follow the Engine's `sandboxCommand()`, which has changed since it was written.
  - It leaves its work folder in `/tmp`, mode `0777`, & prints the command that removes it. Its usage line names an older file, `bisectSandbox2.sh`.
- **Status:** RETIRED on 2026-12-10. HRConvert2's copy is canon v5.1.3's, & SOP-007 has a product register nothing it carries from canon. Canon's v5.1.3 status notes asked for it.

## T-HRCONVERT2-008 `diagnose-bwrap.sh`

- **Path:** [`Documentation/Build/diagnose-bwrap.sh`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/diagnose-bwrap.sh), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v3.7.9.
- **Owner:** the HRConvert2 product chat
- **Measures:** which namespaces bubblewrap can create on this host, as root, as the web server's account & through HRConvert2's own copy of bubblewrap, beside the kernel & AppArmor settings that decide it.
- **Run:** as root, from the root of the tree: `sudo bash Documentation/Build/diagnose-bwrap.sh`. `APACHE_USER`, `COPY` & `PROFILE` name another account, another path for the copy & another name for its AppArmor profile. It reads nothing in the tree & changes nothing on the host.
- **Needs:** root, bash & bubblewrap, & the web server's account. HRConvert2's own copy of bubblewrap & its AppArmor profile are reported when present, & the copy is probed when installed. No network.
- **Checks:** 12 probes: 1 as root, 10 as the web server's account, & 1 through the copy when it is installed. Each prints its label & `exit N` with what bubblewrap wrote. Before them it prints three kernel settings, the bubblewrap version, the AppArmor profiles that name bubblewrap & the copy's state, & after them, how to read the results.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It gives no verdict & always exits `0`. A reader decides what each exit means.
  - Each probe runs `/usr/bin/true`, so a tool that fails inside a namespace that opened is not seen.
  - It probes two accounts, root & the web server's. Others are not seen.
- **Status:** PENDING

## T-HRCONVERT2-009 `hrconvert2-run-suites.sh`

- **Path:** `Documentation/Build/hrconvert2-run-suites.sh`, at commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4. HRConvert2's own, stamped v4.4.4.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether every suite a release of HRConvert2 is tested with passes, from the root of the tree it is in: canon's suites in `Documentation/Build/Tests`, each inside `contained.sh`, & `test_install` inside `contained-install.sh`, for as many rounds as asked, & HRConvert2's own `hrconvert2-test-*-cli.php` once.
- **Run:** as root, from anywhere: `sudo bash Documentation/Build/hrconvert2-run-suites.sh --rounds=10`. `--logs=FOLDER` names a folder that must not exist yet, & a suite's name, such as `test_gate`, runs that suite alone. `--help` prints its usage.
- **Needs:** root, bash, PHP & bubblewrap, as `contained.sh` does, & `/DATA` & `/var/www/html` present, as `test_install` does. No network.
- **Checks:** one line a suite a round, `PASS`, `FAIL` or `SKIP`, with its exit status, its time & its own count line. It skips `test_starter`, which runs from an assembly of the Starter, & `test_quarantine`, which tests a pipeline HRConvert2 does not carry, & says why. The summary ends with the runs that passed & failed, & is written to `summary.txt` in the log folder. It exits `0` when every suite passed in every round, `1` when any failed, & `2` when it could not start.
- **Can fail:** seen on 2026-12-10 on the v4.4.4 tree, planted by T-HRCONVERT2-013 as fault F05, which is F01's fault in `engine.php`. Run as `hrconvert2-run-suites.sh hrconvert2-test-addresses`, it printed `FAIL  hrconvert2-test-addresses` & exited `1`, & passed again once the fault was taken out.
- **Twin:** none.
- **Limits:**
  - A suite passes on its exit status & its last count line. A suite that exits `0` with a count line that reports no failure is a pass, whatever else it printed.
  - It runs no tool that needs more than a tree: the end to end, drop in, sign in & egress tests are run on their own.
  - It runs the tree it is in. It does not check that the tree is the release.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, in the drop in's tree over `84bf094` & a scratch copy of it outside `/tmp`, where this tool is blob `75be6d2`, as delivered. With `--rounds=10` it printed `ALL PASSED. 174 suite runs.` & exited `0`. With F05 planted it printed `FAIL  hrconvert2-test-addresses` & exited `1`. With `printableText()` no longer replacing DEL in `Resources/Kernel/kernel.php`, T-HRPROPRIETARY-014's declared fault, `--rounds=2 test_kernel test_pages` printed `FAIL  test_kernel` with `test_kernel: 170 checks, 168 passed, 2 failed.` in each round, test_pages passing, & `2 of 4 suite runs FAILED.`, & exited `1`. Put back, it printed `ALL PASSED. 4 suite runs.` & exited `0`.
- **Status:** CALIBRATED on 2026-12-11. Expires 2027-01-01.

## T-HRCONVERT2-010 `hrconvert2-test-e2e.py`

- **Path:** `Documentation/Build/hrconvert2-test-e2e.py`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `911432c`. HRConvert2's own, stamped v4.4.6. Part 2 converts a model by each of the Model pipeline's routes through trimesh: an obj to an stl, Assimp then trimesh, an stl to a ply, trimesh alone, & an off to a glb, trimesh then Assimp. The commit is named here once v4.4.6 is pushed. At commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, it is blob `05b027c`, stamped v4.4.4.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether an installation does what every release is checked for, from its command line & over HTTP as a browser sends it: `-v` names the version & counts its failures truly, `-h` is one table by section, `--help-all` holds every option, an option typed alone names its command, `--pipeline --verify` passes, the page gives a session & the framing headers accounts call for, & a file of each kind the installation can convert is uploaded & converted.
- **Run:** as root, on the machine the installation is on, from the root of a tree: `sudo python3 Documentation/Build/hrconvert2-test-e2e.py --expect-version=4.4.6`. `--url`, `--hosted`, `--data` & `--parts=1,2` name another installation or run one part. `--help` prints its usage.
- **Needs:** Python 3.9 or later, curl & root, & an installation served on this machine. It writes the files it uploads in a new folder in `/tmp`, & what the installation makes of them in a session the installation sweeps. It changes no setting & no file of the installation.
- **Checks:** Part 1, 21 on the command line, 8 of them one for each option `--help-all` must list. Part 2, 4 over HTTP & one a kind of conversion: a subtitle, a sound, a picture, a document, & from v4.4.6 a model by each of three routes, each said to be skipped where `-v` does not report its tools ready, so 32 at most. It prints `FAIL  <check>` for each failure & ends `hrconvert2-test-e2e: N checks, P passed, F failed.`
- **Can fail:** seen on 2026-12-10 against an installation upgraded from v4.4.3 with accounts on, planted by T-HRCONVERT2-013. F11, `--help-all` no longer dispatched: `FAIL  1.8 --help-all exits 0 & holds every row -h does`, exit `1`. F12, `X-Frame-Options` taken out of `sendFramingPolicy()`, & F13, `frame-ancestors` taken out: `FAIL  2.3 with accounts on, the page is sent frame-ancestors 'self' & X-Frame-Options: SAMEORIGIN`, exit `1`. Each passed again once its fault was taken out. Seen again on 2026-12-11 against an installation of v4.4.5 upgraded to the v4.4.6 drop in, with accounts on, planted by T-HRCONVERT2-013: F11, `FAIL  1.8 --help-all exits 0`; F12 & F13, `FAIL  2.3 with accounts on`; & F19, new, trimesh's program writing nothing, `FAIL  2.5 a model in stl converts over HTTP to ply`. Each exited `1`, & passed again once its fault was taken out. On the drop in it passed 31 of 31, a picture skipped, because that host has no ImageMagick.
- **Twin:** none.
- **Limits:**
  - It converts one file of each kind, not every pair a family offers.
  - It reads the framing headers on the page it is served. It does not frame the page; T-HRCONVERT2-012 does.
  - A kind whose tools are not ready is skipped, & a skip counts as no check, so a host missing a tool passes with fewer checks.
  - A model route through trimesh is converted only where `-v` reports 3D models ready, which from v4.4.6 needs trimesh installed by `--setup --install-depends --subsystem="3D Models"`. Each route converts one small solid, & the ply & glb are judged by their first bytes, the stl by its size.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, against an installation of the v4.4.3 tag upgraded to the drop in, with accounts on, where this tool is blob `05b027c`, as delivered. Upgraded each of three ways, the installation passed it: `hrconvert2-test-e2e: 28 checks, 28 passed, 0 failed.`, exit `0`, a picture & a model skipped because `-v` reported neither ready on that host. With F11 planted it printed `FAIL  1.8 --help-all exits 0`, & with F12 & F13 `FAIL  2.3 with accounts on`, & exited `1` each. Put back, each passed again.
- **Calibrated, v4.4.6's copy:** 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md), where this tool is blob `911432c`, as delivered. On installations of v4.4.5 upgraded to the drop in by T-HRCONVERT2-011 & by hand, & of the v4.4.4 tag upgraded by its own `-u`, with accounts on & trimesh installed, it printed `hrconvert2-test-e2e: 31 checks, 31 passed, 0 failed.`, a picture skipped. trimesh ran in the Inspector's stand-in for Python 3.14, CPython 3.13.18, because this workspace could not reach `www.python.org`. Planted by T-HRCONVERT2-013, F11 printed `FAIL  1.8`, F12 & F13 `FAIL  2.3`, & F19 `FAIL  2.5 a model in stl converts over HTTP to ply`, & a fault of the Inspector's, the bridge's middle file written as a 3ds, `FAIL  2.5`. Each exited `1` & passed again once taken out.
- **Status:** CALIBRATED, for v4.4.6's copy, blob `911432c`, on 2026-12-11. Expires 2027-01-01. The first *Calibrated* line is v4.4.4's copy's, which expires 2027-01-01 too.

## T-HRCONVERT2-011 `hrconvert2-test-dropin.py`

- **Path:** `Documentation/Build/hrconvert2-test-dropin.py`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `d83c2cc`. HRConvert2's own, stamped v4.4.6. Part 2 upgrades by the route INSTALLATION_INSTRUCTIONS gives, REL-HRConvert2-v4.4.4 finding 11. The commit is named here once v4.4.6 is pushed. At commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, it is blob `7078c03`, stamped v4.4.4.
- **Owner:** the HRConvert2 product chat
- **Measures:** Part 1, whether a drop in unpacked over the release it was cut against leaves exactly the new release, but for `Resources/config.php`, which a drop in never holds, & carries only files that changed, none reaching outside the folder it is unpacked into. Part 2, whether the upgrade an administrator makes with it works, by the route INSTALLATION_INSTRUCTIONS gives from v4.4.6: unpacked with `--touch`, keeping `config.php` & leaving `.github` out, every file it holds given the time it was unpacked, `--config --repair` every time, `-fp` from `/`, a listener that is running restarted, & `-v` naming the new version. Until v4.4.6 it unpacked without `--touch`, ran `--config --repair` only where every command refused with `28000`, & restarted the web server & never the listener.
- **Run:** Part 1, as any user: `python3 Documentation/Build/hrconvert2-test-dropin.py --archive=FILE --base=FOLDER --release=FOLDER`. Part 2, as root: `sudo python3 Documentation/Build/hrconvert2-test-dropin.py --archive=FILE --installed=FOLDER --hosted=FOLDER --expect-version=V`, & `--restart="COMMAND"` for a command of the host's own, such as a web server's restart, which the route does not ask for. `--help` prints its usage.
- **Needs:** Python 3.9 or later & tar. Part 2 also needs root & an installation kept for testing, because it upgrades it.
- **Checks:** Part 1, 7. Part 2, 7, 8 where a listener runs, & 9 with `--restart`. It ends `hrconvert2-test-dropin: N checks, P passed, F failed.`
- **Can fail:** seen on 2026-12-10. Part 1 with the 27 file archive sent before testing, against the final v4.4.4 tree, printed `FAIL  1.7 over the base every file is the release's, but for Resources/config.php` with the files that differed, & exited `1`. With the final archive it passed. No fault for it is declared in T-HRCONVERT2-014 yet, because the list cannot name an archive & a base on another machine. Seen on 2026-12-11 with the v4.4.6 drop in: Part 1, against a release folder copied before the archive's last notes, printed `FAIL  1.7 over the base every file is the release's, but for Resources/config.php`, naming the four files that differed, & exited `1`. With the release folder copied again it passed 7 of 7, 65 files, & Part 2, from v4.4.5, passed 7 of 7.
- **Twin:** none.
- **Limits:**
  - Part 1 compares files by content. Modes & owners are `-fp`'s, & Part 2 runs it.
  - Part 2 upgrades one installation, from whatever release it holds. Each release it crosses is not tested on its own.
  - Until v4.4.6 Part 2 unpacked without `--touch` & restarted the web server, so it did not walk the documented route. REL-HRConvert2-v4.4.4, finding 11. From v4.4.6 it does, & a command of the host's own is `--restart`'s.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, where this tool is blob `7078c03`, as delivered. Part 1, the drop in over a `git -c tar.umask=022 archive` of `84bf094` against the release tree, passed 7 of 7, 37 files. It failed on three of the Inspector's: an archive without `hrconvert2-test-signin.py`, `FAIL  1.5`; an archive holding `Resources/config.php`, `FAIL  1.1` & `FAIL  1.3`; & a release folder with a line added to `Documentation/CHANGELOG.txt`, `FAIL  1.7`, naming that file. Each exited `1`. Part 2, over an installation of the v4.4.3 tag with accounts on, passed 6 of 6. With an archive whose `convertCore.php` does not parse it printed `FAIL  2.4 -fp from / finishes` & `FAIL  2.6 -v names 4.4.4`, each with PHP's parse error, & exited `1`. Over the v4.4.3 installation restored, it passed 6 of 6 again.
- **Calibrated, v4.4.6's copy:** 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md), where this tool is blob `d83c2cc`, as delivered. Part 1, the drop in over a `git -c tar.umask=022 archive` of `8c1df5a` against the release tree, passed 7 of 7, 65 files. It failed on three of the Inspector's: an archive without `hrconvert2-test-html.py`, `FAIL  1.5`; one holding `Resources/config.php`, `FAIL  1.1` & `FAIL  1.3`; & a release folder with a line added to `Documentation/CHANGELOG.txt`, `FAIL  1.7`. Each exited `1`, & the real pair passed 7 of 7 again. Part 2, over an installation of v4.4.5 with accounts on, passed 7 of 7. With an archive whose `convertCore.php` does not parse it printed `FAIL  2.4`, `FAIL  2.5` & `FAIL  2.8` & exited `1`. From the restored installation, the real archive passed 7 of 7 again.
- **Status:** CALIBRATED, for v4.4.6's copy, blob `d83c2cc`, on 2026-12-11. Expires 2027-01-01. The first *Calibrated* line is v4.4.4's copy's, which expires 2027-01-01 too.

## T-HRCONVERT2-012 `hrconvert2-test-signin.py`

- **Path:** `Documentation/Build/hrconvert2-test-signin.py`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `64fef1b`. HRConvert2's own, stamped v4.4.6. Every context closes through `close_context()`, which lets every route go first, REL-HRConvert2-v4.4.4 finding 2, & Part 2 checks a form sent out of the page, finding 6. The commit is named here once v4.4.6 is pushed. At commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, it is blob `5a38185`, stamped v4.4.4.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether signing in works in a real browser with accounts on, & holds against the two ways a sign in was lost or stolen: a page left as its key is traded, & a page framed by another site, with the server's headers & with them taken off in the browser. This is the browser probe CAPA-0001 item 3 asks for.
- **Run:** from anywhere, as any user that can reach the installation: `HRC2_TEST_PASSWORD=... python3 Documentation/Build/hrconvert2-test-signin.py --user=NAME`. `--url` & `--parts=1,2,3,4` name another installation or run some parts. The password is read from the environment, never the command line. `--help` prints its usage.
- **Needs:** Python 3.9 or later, Playwright for Python & its Chromium, & an installation with accounts on & one account. It signs that account in several times, & changes no setting. The other site is made up inside the browser, at `https://framer.invalid`, & nothing leaves the browser.
- **Checks:** 27 in 4 parts: signing in & the trade, 5; leaving a page while a key is traded, 12, of which 2.9 to 2.12 are new in v4.4.6: a form sent to `_BLANK`, to a window by name & by its button's `formtarget` carries no key, & one sent into a frame of the page still does; frames, 8; signing out, 2. It prints `FAIL  <check>` for each failure & ends `hrconvert2-test-signin: N checks, P passed, F failed.`
- **Can fail:** seen on 2026-12-10 against an installation upgraded from v4.4.3, planted by T-HRCONVERT2-013 in the served `HRC2-SignIn.js` or the installed Authentication Core. F07, a trade begun while a form takes the page away: `FAIL  2.5`. F08, a form a script sends not waiting for a trade under way: `FAIL  2.2`. F09, a refused worker not replaced: `FAIL  2.8`. F10, a framed page taken for one that is not: `FAIL  3.4`. F14, neither framing header sent: `FAIL  3.1 with the server's headers, a page of another site cannot frame the page`. Each exited `1`, & each passed again once its fault was taken out. F14 first found 3.1 blind, see Limits, & was caught once 3.1 was fixed. With v4.4.3's own script served instead, 10 of the 23 failed: 2.2 to 2.6, 2.8 & 3.4 to 3.7. Seen again on 2026-12-11 against an installation of v4.4.5 upgraded to the v4.4.6 drop in, planted by T-HRCONVERT2-013: F07 `FAIL  2.5`, F08 `FAIL  2.2`, F09 `FAIL  2.8`, F10 `FAIL  3.4` & F14 `FAIL  3.1`, as before, & two new. F15, the old rule for a form's target: `FAIL  2.9 a form sent to _BLANK carries no key`. F16, a key an earlier sending left in a form: `FAIL  2.11 a form its button sends to a window by name carries no key, & none an earlier sending left in it`. Each exited `1` & passed again once taken out. On the drop in it passed 27 of 27, in Chrome Headless Shell 158.0.8127.36 driven by Playwright 1.63.0 for Python.
- **Twin:** none.
- **Limits:**
  - One browser, Chromium. A browser without `location.ancestorOrigins` takes another path through `framedByAnotherSite()`, which is not seen.
  - The trade & the navigation are held inside the browser, at the moments it chooses. Other timings are not seen.
  - A refused timer worker is simulated by the page's own script, because the browser's routes do not reach a worker's script.
  - 3.1 fetches the installation's pages through the browser's route, as the checks with the headers taken off do. A browser refuses a page of another site that frames a local address by its own rules, whatever the headers say, so until F14 found it on 2026-12-10, 3.1 could not fail. It passes now only where the page was fetched & still not framed.
  - Part 3 judges that a frame was refused, & not which header refused it. With either header alone taken out of `sendFramingPolicy()` it passed 8 of 8. T-HRCONVERT2-010's check 2.3 fails with either taken out, & holds both.
  - In Chrome for Testing 160.0.8195.19, in its new headless mode, it failed 3 of 30 clean runs of Part 2 on a good tree. One ended in an uncaught `Route.fulfill: Fetch response has been disposed` & no count line, because a held trade's route is answered after its context closes. Two came in one round of T-HRCONVERT2-013, which keeps no output of a run with the fault taken out. In Chrome Headless Shell 158 & 160 it never failed a good tree. REL-HRConvert2-v4.4.4, finding 2.
  - On 2026-12-11 the HRConvert2 chat saw the same uncaught error in Chrome Headless Shell 158.0.8127.36, the mode Playwright 1.63.0 for Python starts by default, on an installation upgraded from v4.4.4 to v4.4.5. 2 of 4 whole runs ended in it after Part 1, with no count line, & the other 2 gave 23 of 23. Earlier that day, in the same browser, 1 whole run passed, & so did T-HRCONVERT2-013's 10 runs with a fault taken out, 6 of them Part 2's. So the headless shell can show the race too.
  - The same day the Inspector for REL-HRConvert2-v4.4.5 saw no run fail on installations of v4.4.5: 13 whole runs in Chrome Headless Shell 158.0.8127.107 & 6 in Chrome for Testing 158.0.8127.107's new headless mode, & every clean run of T-HRCONVERT2-013. The race prints no `FAIL` line, so a run that ends without a count line is the tool's & is run again, & a `FAIL` line is read as the product's.
  - It changes no setting, but an installation keeps what any sign in leaves. Run with T-HRCONVERT2-010 on an installation upgraded from v4.4.3, the two left sign in records, sessions & log lines on the disk, & the account's last sign in time changed. REL-HRConvert2-v4.4.4, finding 4.
  - From v4.4.6 every context closes through `close_context()`, which calls `unroute_all(behavior='ignoreErrors')` first, so a trade still held as its context closes no longer ends the run. On 2026-12-11 the HRConvert2 chat ran it whole 12 times on partial 2 of v4.4.6, & once each on the v4.4.6 candidate & the final drop in, in Chrome Headless Shell 158.0.8127.36: 27 of 27 every time, & none ended without a count line.
  - The Inspector for REL-HRConvert2-v4.4.6 saw no run fail a good tree: 3 whole runs in Chrome Headless Shell 158.0.8127.107 & 6 in Chrome for Testing 158.0.8127.107's new headless mode, on installations of v4.4.6, & every clean run of T-HRCONVERT2-013.
  - 2.9 to 2.12 send no form by the page's base target, & none by `form.submit()` with a key an earlier sending left in it, though ABOUT_AUTHENTICATION.txt says both. Planted by the Inspector for REL-HRConvert2-v4.4.6, the base target no longer read & `submit()` no longer taking out a stale key were each `MISSED`, & a probe of the Inspector's saw each break the rule. REL-HRConvert2-v4.4.6, finding 3.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, against an installation of the v4.4.3 tag upgraded to the drop in, in Chrome Headless Shell 158.0.8127.107 & 160.0.8195.19 driven by Playwright 1.63.0 for Python, where this tool is blob `5a38185`, as delivered. On installations upgraded by the drop in & by v4.4.3's own `-u` it printed `hrconvert2-test-signin: 23 checks, 23 passed, 0 failed.` & exited `0`, in each of three browsers. Planted by T-HRCONVERT2-013, F07 printed `FAIL  2.5`, F08 `FAIL  2.2`, F09 `FAIL  2.8`, F10 `FAIL  3.4` & F14 `FAIL  3.1`, each exiting `1` & passing again once taken out, in both shells. Against the installed v4.4.3 it failed 10 of 23, 2.2 to 2.6, 2.8 & 3.4 to 3.7, in each browser. Not calibrated in Chrome for Testing 160.0.8195.19's new headless mode, where it failed a good tree, as *Limits* says.
- **Calibrated, v4.4.6's copy:** 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md), where this tool is blob `64fef1b`, as delivered, through Playwright 1.63.0 for Python. On installations of v4.4.5 & of the v4.4.4 tag upgraded to the drop in, it printed `hrconvert2-test-signin: 27 checks, 27 passed, 0 failed.` in Chrome Headless Shell 158.0.8127.107, & in 6 of 6 runs in Chrome for Testing 158.0.8127.107's new headless mode. Planted by T-HRCONVERT2-013, F07 to F10 & F14 printed their declared lines, F15 `FAIL  2.9` & F16 `FAIL  2.11`, each exiting `1` & passing again once taken out. Two faults of the Inspector's were `MISSED`: see *Limits*.
- **Status:** CALIBRATED, for v4.4.6's copy, blob `64fef1b`, on 2026-12-11. Expires 2027-01-01. The first *Calibrated* line is v4.4.4's copy's, which expires 2027-01-01 too.

## T-HRCONVERT2-013 `hrconvert2-plant-faults.py`

- **Path:** `Documentation/Build/hrconvert2-plant-faults.py`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `e75c268`. HRConvert2's own, stamped v4.4.6. It keeps what each run printed, REL-HRConvert2-v4.4.4 finding 2. The commit is named here once v4.4.6 is pushed. At commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, it is blob `1c98658`, stamped v4.4.4.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether each tool T-HRCONVERT2-014 names catches the fault declared for it & passes again once it is taken out. It is the reference the other tools are calibrated with, as NCR-0010 asks.
- **Run:** as root, from anywhere: `sudo python3 Documentation/Build/hrconvert2-plant-faults.py --installed=/DATA/HRConvert2/Application --hosted=/var/www/html/HRProprietary/HRConvert2`. `--only=F01,F02` plants some, & `--faults=FILE` names another list. `--help` prints its usage.
- **Needs:** Python 3.9 or later & root, & what each fault's tool needs, which its `Needs` names. A fault planted in a tree is planted in one copy of it in a new folder in `/tmp`. A fault planted in an installation is planted in that installation's file, which is written back byte for byte & checked, so name only one kept for testing.
- **Checks:** one line a fault: `CAUGHT`; `MISSED`, or `NO PASS` where it was caught & did not pass again; `REFUSED` where its text is not found exactly once; `SKIPPED` where its installation was not named or its programs are missing; or `PROBLEM` where a file could not be written back. It ends `hrconvert2-plant-faults: N faults, C caught & passed again, P not, S skipped.` It exits `0` when every fault planted was caught & passed again, `1` otherwise, & `2` when it could not start.
- **Can fail:** seen on 2026-12-10. With two faults of its own, one planted in a comment no tool can see & one whose text is in no file, it printed `MISSED` & `REFUSED`, ended `2 faults, 0 caught & passed again, 2 not, 0 skipped.` & exited `1`. Seen again on 2026-12-11 with the v4.4.6 drop in. With three faults of the HRConvert2 chat's own, a comment changed, a text in no file & F01's fault under another name, it printed `MISSED`, `REFUSED` & `CAUGHT`, ended `3 faults, 1 caught & passed again, 2 not, 0 skipped.` & exited `1`. With every fault of T-HRCONVERT2-014 but F06, on an installation of v4.4.5 upgraded to the drop in, it ended `19 faults, 19 caught & passed again, 0 not, 0 skipped.` & exited `0`, & every file of the installation matched the drop in afterwards.
- **Twin:** none.
- **Limits:**
  - A fault is caught on the tool's exit status & one line of its output. A tool that fails for another reason, & prints that line, counts as caught.
  - It plants one fault at a time. Two faults that hide each other are not seen.
  - Until v4.4.6 it kept no output of a run with the fault taken out, so a `NO PASS` could not be explained afterwards. REL-HRConvert2-v4.4.4, finding 2. From v4.4.6 it keeps each run's output, with the fault & with it taken out, in a new folder of its own in `/tmp`, & a `NO PASS` line says how the run taken out ended.
- **Calibrated:** 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, where this tool is blob `1c98658`, as delivered. With every fault of T-HRCONVERT2-014 but F06, in a scratch copy of the drop in over `84bf094` & an installation of the v4.4.3 tag upgraded to it, it printed `hrconvert2-plant-faults: 13 faults, 13 caught & passed again, 0 not, 0 skipped.` & exited `0`, & every file of the installation matched its list afterwards. With a list of the Inspector's, a comment changed, a text in no file, a text in its file twice, F01's fault under another name & each framing header taken out alone, it printed `MISSED`, `REFUSED`, `REFUSED`, `CAUGHT`, & `MISSED` for each header alone, ended `6 faults, 1 caught & passed again, 5 not, 0 skipped.` & exited `1`, every file written back byte for byte.
- **Calibrated, v4.4.6's copy:** 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md), where this tool is blob `e75c268`, as delivered. With every fault of T-HRCONVERT2-014 but F06, on an installation of v4.4.5 upgraded to the drop in, it printed `hrconvert2-plant-faults: 19 faults, 19 caught & passed again, 0 not, 0 skipped.` With seven faults of the Inspector's it printed `MISSED` for the page's base target no longer read & for `submit()` no longer taking out a stale key, both missed by T-HRCONVERT2-012, `MISSED` for a comment, `REFUSED` for a text in no file, & `CAUGHT` for F19's fault under another name, for the Original taskbar's Start Over given its name & for the bridge's middle file written as a 3ds, ended `7 faults, 3 caught & passed again, 4 not, 0 skipped.` & exited `1`. With F15 to F20 alone, on an installation of v4.4.5 updated to v4.4.6 by its own `-u`, it ended `6 faults, 6 caught & passed again, 0 not, 0 skipped.` Every file of each installation matched its list afterwards, & each run's output was kept in a folder of its own in `/tmp`.
- **Status:** CALIBRATED, for v4.4.6's copy, blob `e75c268`, on 2026-12-11. Expires 2027-01-01. The first *Calibrated* line is v4.4.4's copy's, which expires 2027-01-01 too.

## T-HRCONVERT2-014 `hrconvert2-faults.txt`

- **Path:** `Documentation/Build/hrconvert2-faults.txt`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `f41e116`. HRConvert2's own, stamped v4.4.6. Every fault names its tool by register ID, REL-HRConvert2-v4.4.4 finding 4, F11 to F13 run T-HRCONVERT2-010 with `--expect-version=4.4.6`, & F15 to F20 are new. The commit is named here once v4.4.6 is pushed. At commit `dbf0116d72fb0ce77eeb0fb088ca163f7aa35179`, HRConvert2 v4.4.5, it is blob `c3c0cdc`, stamped v4.4.5, & at commit `2f9473c0b24311bdcc8d4faa96d210f3de2981e4`, HRConvert2 v4.4.4, blob `79e4938`, stamped v4.4.4.
- **Owner:** the HRConvert2 product chat
- **Measures:** nothing itself. It declares the faults T-HRCONVERT2-013 plants: each fault's file, the text it replaces, the tool that must catch it, its command & a line that tool must print.
- **Run:** read by T-HRCONVERT2-013.
- **Needs:** nothing.
- **Checks:** 20 faults, F01 to F20. F01 to F05 are planted in a copy of the tree, F06 too, F07 to F10, F15 & F16 in the hosted installation, & F11 to F14 & F17 to F20 in the installed Application folder. F15 & F16 plant the old form rule & a key left in a form, for T-HRCONVERT2-012. F17, F18 & F20 plant Start Over's name, a file's name & a script library that is not there, for T-HRCONVERT2-015. F19 plants a trimesh program that writes nothing, for T-HRCONVERT2-010.
- **Can fail:** a fault whose text is not found exactly once is refused by T-HRCONVERT2-013, so a fault the code has moved away from is said, never planted somewhere else.
- **Twin:** none.
- **Limits:**
  - It holds the faults written for these tools. A tool is no better calibrated than the faults declared for it.
  - Until v4.4.6, F05 & F07 to F14 named their tool by file alone, though its header asked for the register ID as well. REL-HRConvert2-v4.4.4, finding 4. From v4.4.6 every fault names both.
  - F11 to F13 name the version T-HRCONVERT2-010 must see, because it runs only when told one, so each version changes them. On 2026-12-11 v4.4.4's list, planted on an installation upgraded to v4.4.5, gave F11 `NO PASS`: caught, & failing again once taken out, because its Part 1 expected v4.4.4. F12 & F13 run Part 2 alone, which reads no version, & passed. v4.4.5's list then gave `13 faults, 13 caught & passed again, 0 not, 0 skipped.`
  - F11 to F13 & F19 name v4.4.6, because T-HRCONVERT2-010 runs only when told a version.
- **Calibrated:**
  - 2026-12-11, by the Inspector for REL-HRConvert2-v4.4.4, where this list is blob `79e4938`, as delivered. Planted by T-HRCONVERT2-013, every fault but F06 was found exactly once & caught by the tool it names, which printed the line it declares. Faults of the Inspector's whose text is in no file, or in its file twice, were refused & never planted.
  - 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.5](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.5.md), where this list is blob `c3c0cdc`, SHA-256 `c4f8a0072fa460cdddc85989c81b0235b213e49c98d5746bae4b6b1a2ee3bee8`, as delivered in the v4.4.5 drop in. Planted by T-HRCONVERT2-013 on an installation of v4.4.4 upgraded to the drop in, every fault but F06 was found exactly once & caught by the tool it names, which printed the line it declares: `13 faults, 13 caught & passed again, 0 not, 0 skipped.`, exit `0`. v4.4.4's list on the same installation gave F11 `NO PASS`, exit `1`. A list of the Inspector's gave `MISSED` for a comment no tool reads, `REFUSED` for a text in no file & for one in its file 203 times, `MISSED` for F01's fault with an Expect line the tool never prints, `NO PASS` for F11's with v4.4.4 expected, & `CAUGHT` for F01's under another name, exit `1`. Every file of the installation was written back byte for byte.
  - 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md), where this list is blob `f41e116`, as delivered in the v4.4.6 drop in. Planted by T-HRCONVERT2-013 on an installation of v4.4.5 upgraded to the drop in, every fault but F06 was found exactly once & caught by the tool it names, which printed the line it declares: `19 faults, 19 caught & passed again, 0 not, 0 skipped.` F15 to F20 alone, on another installation, gave `6 faults, 6 caught & passed again, 0 not, 0 skipped.` A fault of the Inspector's whose text is in no file was `REFUSED` & never planted.
- **Status:** CALIBRATED, for v4.4.6's copy, blob `f41e116`, on 2026-12-11. Expires 2027-01-01, as do v4.4.4's & v4.4.5's copies'.

## T-HRCONVERT2-015 `hrconvert2-test-html.py`

- **Path:** `Documentation/Build/hrconvert2-test-html.py`, in the v4.4.6 drop in, `HRConvert2-v4.4.6-complete.tar.gz`, SHA-256 `86a70f1d063f6cc549c4e6b90fe29e34383c1643289041cdb944be6353291c61`, where it is blob `9d4e703`. HRConvert2's own, new in v4.4.6, stamped v4.4.6. The commit is named here once v4.4.6 is pushed.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether every page a user reaches is valid HTML, as the server sent it & as the browser held it once its scripts had drawn it, by the Nu Html Checker, errors alone, & whether any error reached the browser's console on the way to it, which CODING_CONVENTIONS rule 16 forbids. It is the page validation tool REL-HRConvert2-v4.4.4 finding 1 & NCR-0020 item 1 asked for.
- **Run:** from anywhere, as any user that can reach the installation: `HRC2_VNU=/path/to/vnu.jar HRC2_TEST_PASSWORD=... python3 Documentation/Build/hrconvert2-test-html.py --user=NAME --languages=all`. `--url` names another installation, `--guis` the interfaces, Default & Original by default, & `--languages` the languages, the installation's own by default. The password is read from the environment, never the command line. `--help` prints its usage.
- **Needs:** Python 3.9 or later, Playwright for Python & its Chromium, Java 11 or later & the Nu Html Checker's `vnu.jar`, & an installation. It reaches each page as a user does, in a browser context of its own for each interface & language: the upload page; the same page once the session holds files, which it uploads through the page; the file list, by Continue, with the list its script fetches drawn in it; the sign in page, by the bar's button; & the upload page & the file list signed in, where an account is named. It uploads nine small files it makes itself, one of each kind the file list draws panels of its own for, & nothing signed in. It changes no setting, signs the account out again, & keeps the pages & what vnu said of them in a new folder in `/tmp`.
- **Checks:** three a page: `N.1` as sent & `N.2` as drawn, by vnu, & `N.3` that no error reached the console on the way to it, which takes in a script that would not run & a file a page asked for that did not come. A page that could not be reached is one failed check, `N.0`. A page the installation does not offer, as the sign in page where accounts are off, is said to be skipped & counts as no check. It prints `FAIL  <check>` with the first errors vnu or the console gave, & ends `hrconvert2-test-html: N checks, P passed, F failed.` It exits `0` when every check passed, `1` when any failed, & `2` when it could not start: no browser, no Java, no `vnu.jar`, or no page at the address.
- **Can fail:** seen on 2026-12-11 against an installation of v4.4.5 upgraded to the v4.4.6 drop in, with an account named, planted by T-HRCONVERT2-013. F17, Start Over's panel given its name again: `FAIL  2.1 the upload page once the session holds files, as sent, in Default`. F18, a file's row given its name again, which only the page as drawn holds: `FAIL  3.2 the file list, as drawn, in Default`. F20, the page pointed at a script library that is not there: `FAIL  1.3 no error reached the console by the upload page, in Default`. Each exited `1` & passed again once taken out. Its first copy, which had no console check, failed v4.4.5's markup 12 of 24 in the installation's own language, & 168 of 624 in every language with the markup fixed & the packs not. On the drop in it passed 936 of 936 with `--languages=all`, 26 languages in both interfaces, & 36 of 36 in the installation's own, in Chrome Headless Shell 158.0.8127.36 driven by Playwright 1.63.0 for Python, with vnu 26.01.03 on OpenJDK 21.0.13.1.
- **Twin:** none. vnu judges the markup, & the browser runs the scripts.
- **Limits:**
  - One browser, Chromium. A page another browser draws differently is not seen.
  - Errors alone. vnu's warnings are not counted, so a page with no language, which WCAG 2.1's 3.1.1 asks for, passed until v4.4.6 gave every page one.
  - A panel opened only by a click, & a panel for a kind whose tools `-v` does not report ready, are not drawn, so neither is seen. On a host without ImageMagick the image & SVG panels are not drawn, & they were found by reading.
  - An error in the console is charged to the next page kept, so an error on the way to a page is named by that page, & one after the last page, signing out, is not seen.
  - Each page is drawn with the nine files it uploads, in one session, & signed in with what the account holds. A page drawn from other files is not seen.
- **Calibrated:** 2026-12-11, by the Inspector for [REL-HRConvert2-v4.4.6](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.6.md), where this tool is blob `9d4e703`, as delivered, through Playwright 1.63.0 for Python in Chrome Headless Shell 158.0.8127.107, & OpenJDK 21.0.13.1. On an installation of v4.4.5 upgraded to the drop in, with an account named, it printed `hrconvert2-test-html: 36 checks, 36 passed, 0 failed.` in the installation's own language, with vnu 26.01.03 & again with 26.12.9, & 936 of 936 with `--languages=all`. Planted by T-HRCONVERT2-013, F17 printed `FAIL  2.1` as sent, F18 `FAIL  3.2` as drawn & F20 `FAIL  1.3`, & a fault of the Inspector's, the Original taskbar's Start Over given its name, `FAIL  2.1` in Original. Each exited `1` & passed again once taken out.
- **Status:** CALIBRATED on 2026-12-11, blob `9d4e703`. Expires 2027-01-01.

## Not registered here

These are in the repository & are not registered here, for the reason given with each.

- `Documentation/Build/hrconvert2-egress.sh` is the filter T-HRCONVERT2-005 tests.
- `Documentation/Build/bisect.sh` is canon's from v5.1.3. See T-HRCONVERT2-007.
- The build scripts & their patches, the installer `hrconvert2-setup.sh`, & the Docker image's own files build or configure HRConvert2. The image's `HEALTHCHECK` & the entrypoint's test of the Apache configuration serve an administrator watching a running container.
- `-v` & the other commands of `convertCore.php` belong to the kernel, which is canon's.

## Outside this register

From v4.4.4 the runners, the end to end & drop in checks, the browser check & the fault planter are in the repository, as T-HRCONVERT2-009 to 014, & from v4.4.6 the page validation tool, as T-HRCONVERT2-015.

One suite stays outside: HRConvert2's gate suite. At the Purple Team's request its fixtures are kept out of every repository, encrypted or not, until the Owner releases them, & the suite is not cited as evidence meanwhile. Canon's `test_gate`, 149 checks with made-up programs, tests the Gate Core & runs from HRConvert2's root through T-HRCONVERT2-009.

## Notes

2026-12-11, recorded by the Inspector for [REL-HRConvert2-v4.4.4](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.4.md), at the Owner's request. The entries above came in pull request #25, from the HRConvert2 chat, & are carried unchanged but for what this note lists.
- Each entry that named the v4.4.4 drop in now names it by its SHA-256, & the header gives its git tree.
- T-HRCONVERT2-001 to 004 & 009 to 014 carry their *Calibrated* lines, so their evidence counts. T-HRCONVERT2-005, 006 & 008 stay PENDING.
- The *Limits* of 011 to 014 gain what the inspection saw, 005's *Can fail* names the Inspector's workspace too, & 012's *Needs* no longer says it changes no file.
- At the push, each entry names the commit, & the commit's tree is checked against the git tree in the header.

2026-12-11, recorded by the Inspector for [REL-HRConvert2-v4.4.5](../../RECORDS/RELEASES/REL-HRConvert2-v4.4.5.md). The entries #44 brought are carried unchanged but for what this note lists.
- The header's v4.4.5 paragraph said the drop in, committed as it stands, is tree `13b8bcf`, with 14 mode changes. The drop in delivered carries those 14 files at the base's 755, so as it stands it is `094590f`, the tree the paragraph named for the base's modes. The paragraph now says so. REL-HRConvert2-v4.4.5 finding 2.
- T-HRCONVERT2-014's v4.4.5 copy is CALIBRATED, with its *Calibrated* line, & the summary says so.
- T-HRCONVERT2-012's *Limits* gain what the inspection saw of the race.
- At the push, T-HRCONVERT2-014 names the commit, & the commit's tree is checked against `094590f`.
