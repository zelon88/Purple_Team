# TR-HRConvert2 Tool Register

**Product:** HRConvert2
**Repository:** https://github.com/zelon88/HRConvert2
**Owning chat:** the HRConvert2 product chat
**Last updated:** 2026-12-09

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md). Every entry is at commit `84bf0944196fe540d8768d6c09647baec99112ec`, where HRConvert2's v4.4.3 tag points.

Eight tools are HRConvert2's own. Every other test, checker & harness in the repository is byte for byte canon's at `6235cad`, which holds HRProprietary v5.1.1, the canon HRConvert2 v4.4.3 carries. That covers the checkers & approval tools under `Documentation/Build`, & the 19 suites with their library & runners under `Documentation/Build/Tests`. Canon registers those. No tool HRConvert2 carries from canon differs from canon's copy. ScanCore's two tools, bundled under `Resources/Pipelines/ScanCore/ScanCore/Documentation/Build`, are ScanCore's, & canon bundles the same copies.

Three of the eight exercise canon's own code, which HRConvert2 carries unchanged: the Engine's `isPubliclyRoutableIP()`, & the kernel's `parseArgumentVector()` & `redeclare()`. No canon suite tests those three functions at `6235cad`. The fourth suite tests HRConvert2's copy of the OpenSCAD pipeline, which differs from canon's.

The repository holds no fixtures. Each suite carries its cases in its own file, & each probe works on the host & the file it is given.

No "Can fail" line below is a calibration. Each fault was planted by the HRConvert2 chat, which maintains these tools, in a scratch copy of this commit's tree, never in the repository.

## Summary

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCONVERT2-001 | `Documentation/Build/hrconvert2-test-addresses-cli.php` | Suite | PENDING | |
| T-HRCONVERT2-002 | `Documentation/Build/hrconvert2-test-cliargs-cli.php` | Suite | PENDING | |
| T-HRCONVERT2-003 | `Documentation/Build/hrconvert2-test-redeclare-cli.php` | Suite | PENDING | |
| T-HRCONVERT2-004 | `Documentation/Build/hrconvert2-test-scad-cli.php` | Suite | PENDING | |
| T-HRCONVERT2-005 | `Documentation/Build/hrconvert2-test-egress.sh` | Harness | PENDING | |
| T-HRCONVERT2-006 | `.github/workflows/docker-build.yml`, step `Smoke test` | Harness | PENDING | |
| T-HRCONVERT2-007 | `Documentation/Build/bisect.sh` | Probe | PENDING | |
| T-HRCONVERT2-008 | `Documentation/Build/diagnose-bwrap.sh` | Probe | PENDING | |

The four suites run the same way. Each runs from the root of the tree, beside `convertCore.php`, as any user, & a suite started as root drops its privilege first & says so. Each lifts the functions it tests out of their source file & runs them alone, so it loads no configuration, writes nothing & needs no network. Each exits `0` when every case is right, `1` when any is wrong, & `2` when it cannot find its source file from where it was started.

## T-HRCONVERT2-001 `hrconvert2-test-addresses-cli.php`

- **Path:** [`Documentation/Build/hrconvert2-test-addresses-cli.php`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/hrconvert2-test-addresses-cli.php), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v4.0.6.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether `isPubliclyRoutableIP()`, the Engine's one judge of whether an address is public, gives the answer its table expects for 20 addresses: public, private & reserved, written in IPv4, IPv6 & IPv4-in-IPv6 forms.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-addresses-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Engine/engine.php`. Started as root, it drops to the sudo user or to nobody, who must be able to read that file. It takes under a second.
- **Checks:** 20. It prints `WRONG <address> got <answer>` for each wrong answer, & ends `20 addresses tested, N wrong`.
- **Can fail:** seen on 2026-12-09 at this commit. With the line deleted from `isPubliclyRoutableIP()` that judges an IPv4 address carried inside IPv6 as that IPv4 address, it printed five `WRONG <address> got true` lines & `20 addresses tested, 5 wrong`, & exited `1`. It passed again once the line was put back.
- **Twin:** none.
- **Limits:**
  - It judges only the 20 addresses in its table. A new form is seen only once it is added there.
  - It judges addresses as written. A host name, & what it resolves to, is not seen.
  - It lifts `isPubliclyRoutableIP()` & `addressIsInRange()` out of `engine.php` with a stand-in for `purgeSensitiveMemory()`, so the code that calls them is not seen.
- **Status:** PENDING

## T-HRCONVERT2-002 `hrconvert2-test-cliargs-cli.php`

- **Path:** [`Documentation/Build/hrconvert2-test-cliargs-cli.php`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/hrconvert2-test-cliargs-cli.php), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v3.9.9.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether the kernel's `parseArgumentVector()` reads 16 command lines as a table written by hand says, as the inline parsing it replaced did, & the same whatever their case.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-cliargs-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Kernel/kernel.php`. Started as root, it drops to uid 65534, which must be able to read that file. It takes under a second.
- **Checks:** 16 command lines, each checked three ways, & one check that its own comparison catches 5 planted wrong answers. It prints a `WRONG`, `DIFFERS` or `NOT CASE INSENSITIVE` line for each miss, then four count lines, then `PASS` or `FAIL`.
- **Can fail:** seen on 2026-12-09 at this commit. With `strtolower()` taken off the command in `parseArgumentVector()`, it printed `WRONG  command is lowercased: Command expected '--version' & got '--VERSION'.`, one `DIFFERS` line & 14 `NOT CASE INSENSITIVE` lines, then `16 vectors tested, 1 wrong`, `16 vectors compared against the inline parser, 1 disagreements`, `16 vectors re-parsed upper cased, 14 case sensitivities`, `the comparison caught 5 of 5 planted wrong answers` & `FAIL`, & exited `1`. It passed again once the call was put back.
- **Twin:** none.
- **Limits:**
  - It reads only its 16 command lines.
  - Agreement with the inline parser shows that nothing changed when the kernel's parser replaced it, not that either is right. The table written by hand is what holds the parser to its intent.
  - It lifts `parseArgumentVector()` alone, with a stand-in for `purgeSensitiveMemory()`, so what the kernel does with the answer is not seen.
- **Status:** PENDING

## T-HRCONVERT2-003 `hrconvert2-test-redeclare-cli.php`

- **Path:** [`Documentation/Build/hrconvert2-test-redeclare-cli.php`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/hrconvert2-test-redeclare-cli.php), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v4.0.6.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether the kernel's `redeclare()` leaves the expected value in four idioms the application uses it in: a chain of string appends, a string built up from empty, an array grown by merges & then de-duplicated, & an array element passed by reference.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-redeclare-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Kernel/kernel.php`. Started as root, it drops to the sudo user or to nobody, who must be able to read that file. It takes under a second.
- **Checks:** 4. It prints `FAIL <idiom>: <value>` for each wrong value, & ends `4 idioms tested, N failing`.
- **Can fail:** seen on 2026-12-09 at this commit. With the assignment in `redeclare()` moved above the purge, so that it shreds the value it was asked to store, it printed `FAIL string chain: ''` & `FAIL sessionParams: ''`. PHP then stopped with `Uncaught TypeError: array_merge(): Argument #1 must be of type array, null given` at the test's line 116, before its count line, & it exited `255`. It passed again once the assignment was put back.
- **Twin:** none.
- **Limits:**
  - It checks the value `redeclare()` leaves, not that the old value's bytes were overwritten.
  - It covers four idioms, with `redeclare()`, `purgeSensitiveMemory()` & `getChildFunction()` lifted out of the kernel, so the callers themselves are not seen.
  - A fault that empties an array can stop it before its count line, as the fault above did. It still exits non-zero, but the idioms after the stop are not reported.
- **Status:** PENDING

## T-HRCONVERT2-004 `hrconvert2-test-scad-cli.php`

- **Path:** [`Documentation/Build/hrconvert2-test-scad-cli.php`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/hrconvert2-test-scad-cli.php), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v4.0.6. It tests HRConvert2's copy of `Resources/Pipelines/Scad/pipeline.php`.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether `sanitizeSCAD()` finds every statement that reads a file in 18 OpenSCAD inputs, & whether `rectifySCAD()` leaves none live, verifies itself & keeps the line count in 11 more.
- **Run:** from the root of the tree: `php Documentation/Build/hrconvert2-test-scad-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), & `Resources/Pipelines/Scad/pipeline.php`. Started as root, it drops to the sudo user or to nobody, who must be able to read that file. It does not need OpenSCAD. It takes under a second.
- **Checks:** 29, 18 for the scan & 11 for the rewrite. It prints a `MISS` line for each wrong case, & ends `18 evasions tested, N wrong` & `11 rewrites tested, N wrong`.
- **Can fail:** seen on 2026-12-09 at this commit. With `'include'` taken out of the keywords `sanitizeSCAD()` looks for, it printed eight `MISS <case> expected N found M` lines, `18 evasions tested, 8 wrong` & `11 rewrites tested, 0 wrong`, & exited `1`. It passed again once the keyword was put back.
- **Twin:** none.
- **Limits:**
  - It covers its 29 cases. A new way of writing a statement is seen only once it is added there.
  - OpenSCAD never runs, so what OpenSCAD itself would read is not seen.
  - It lifts three functions out of the pipeline, with stand-ins for `errorEntry()`, `getExtension()` & `purgeSensitiveMemory()`, so the rest of the pipeline is not seen.
- **Status:** PENDING

## T-HRCONVERT2-005 `hrconvert2-test-egress.sh`

- **Path:** [`Documentation/Build/hrconvert2-test-egress.sh`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/hrconvert2-test-egress.sh), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v3.9.3.
- **Owner:** the HRConvert2 product chat
- **Measures:** whether, on this host, pasta & bubblewrap with `Documentation/Build/hrconvert2-egress.sh` as the sandbox's entry point let `curl` reach a pinned address & refuse one that was not pinned.
- **Run:** as the web server's account, from the root of the tree: `sudo -u www-data bash Documentation/Build/hrconvert2-test-egress.sh`. It changes to the root of the tree itself.
- **Needs:** bash, pasta (the passt package), bubblewrap, nftables & curl; an account that can read the tree; a host that can open a tap device, which a container often cannot; & outbound DNS & HTTPS to github.com. It gives up after 60 seconds.
- **Checks:** 2. The pinned destination must answer `200`, `301` or `302`, & the unpinned one must be refused. It prints both answers, then `EGRESS FILTER PROVED ON THIS HOST` & exits `0`, or `not proved` with pasta's output & exits `1`. It exits `2` when a tool is missing or github.com does not resolve.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - Its second check cannot pass as written. On a refused or timed out request, curl prints `000` & exits non-zero, so the `|| echo REFUSED` after it adds `REFUSED`, & the check reads `000REFUSED`, which it does not accept. Seen on 2026-12-09 with curl 8.5.0, by running that line alone. A working filter therefore reads as `not proved`.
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

- **Path:** [`Documentation/Build/bisect.sh`](https://github.com/zelon88/HRConvert2/blob/84bf0944196fe540d8768d6c09647baec99112ec/Documentation/Build/bisect.sh), at commit `84bf0944196fe540d8768d6c09647baec99112ec`. HRConvert2's own, stamped v4.0.0. [NCR-0009](../../RECORDS/NCR/NCR-0009.md) proposes that canon take it in.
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
- **Status:** PENDING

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

## Not registered here

These are in the repository & are not registered here, for the reason given with each.

- `Documentation/Build/hrconvert2-egress.sh` is the filter T-HRCONVERT2-005 tests.
- The build scripts & their patches, the installer `hrconvert2-setup.sh`, & the Docker image's own files build or configure HRConvert2. The image's `HEALTHCHECK` & the entrypoint's test of the Apache configuration serve an administrator watching a running container.
- `-v` & the other commands of `convertCore.php` belong to the kernel, which is canon's.

## Outside this register

HRConvert2's status notes also cite evidence from tools kept in the HRConvert2 chat's workspace. They are not in the repository, so they cannot be registered here.

- the runners that run canon's suites from HRConvert2's root;
- the end to end runs, which install a release under Apache & drive it over HTTP;
- the drop-in checks, which unpack a release over the one before it;
- the fault planters & mutation runs, with their lists of faults.

Under SOP-007 their evidence counts only once they are committed to the repository & registered.
