# REL-HRProprietary-v5.1.6

**ID:** REL-HRProprietary-v5.1.6
**Product:** HRProprietary (canon Engine kit) v5.1.6: Change 16 of HRProtect v1.0.0, `sandboxCommand()` binding `/proc/sys` read only where root builds a sandbox, by WO-0011; HRConvert2 v4.4.8's seven gate programs in the pipeline library, named by the Model pipeline & accepted & pinned by `Example/HRConvert2`, by WO-0010; & two new suites, `test_gate_programs-cli.php` & `test_sandbox_root-cli.php`
**Engine:** v5.1.6, canon, stamped plainly. `engine.php` takes v5.1.6. The kernel stays v5.1.0, & every core is unchanged.
**Result:** PASS
**Inspected:** 2026-12-21, from 16:32 to 17:29 EST
**Inspector:** Claude Opus 5.5 (`claude-opus-5-5`) at maximum effort, as the Owner stated in the hand-off, in one session on the Claude Agent SDK in the Owner's terminal, through the Quality Manager's launcher. The session's context was summarized twice, at 16:52 & 17:19, & the work went on each time.
**Built by:** Claude Opus 5.5 at maximum effort, in one session, the Canon chat, from the status notes.
**Scope:** Patch, by SOP-005 rule 1. v5.1.6 changes two security controls, the sandbox & the gate, so WI-003's last row applies: every step, & every suite on both assemblies, from the final & from the base, & from an installation upgraded from the v5.1.5 tag.
**Linked:** [Purple_Team #86](https://github.com/zelon88/Purple_Team/pull/86), [TR-HRProprietary](../../REGISTERS/TOOLS/TR-HRProprietary.md), [WO-0010](../../WORK_ORDERS/WO-0010_MODEL_PIPELINE_GATE.md), [WO-0011](../../WORK_ORDERS/WO-0011_ROOT_SANDBOX_PROC_SYS.md), [NCR-0033](../NCR/NCR-0033.md), [NCR-0035](../NCR/NCR-0035.md), [NCR-0034](../NCR/NCR-0034.md), [NCR-0022](../NCR/NCR-0022.md), [NCR-0010](../NCR/NCR-0010.md), [CAPA-0002](../CAPA/CAPA-0002.md), [REL-HRProprietary-v5.1.5](REL-HRProprietary-v5.1.5.md), [REL-HRProtect-v1.0.0](REL-HRProtect-v1.0.0.md), [REL-HRConvert2-v4.4.8](REL-HRConvert2-v4.4.8.md)

## Received

- **The delivery,** in Town_Archive, read with `git ls-remote` at 16:32 EST:
  - `canon/v5.1.6-final` & `canon/v5.1.6-c3`, both at `d2bfa7d32a23897d9f0249e63d0ae77b9efe3cb4`, git tree `1fb43ca477b0f365f875faf1d3c7e0b3fa5be229`, as the notes name them, & `canon/v5.1.6` with them.
  - `canon/v5.1.6-c1` at `10f46b5`, tree `649a25d`, & `canon/v5.1.6-c2` at `9c6baf1`, tree `7b4f2a5`, as the notes name them. c3 is c2 with `Documentation/Build/Tests/README.txt` alone changed, 7 lines added & 1 removed.
  - The base, `canon/master`, at `24f6c5d1bbe8b4acc79116aa4821494e28139a72`, git tree `444efbc33732a5bb51dd4d2e7c177b7a7837b52f`. That is the tree of HRProprietary's `main`, `5775f81`, & of the v5.1.5 tag.
- **The trees,** each a `git -c tar.umask=022 archive` unpacked by root:
  - The final: SHA-256 `1fe6f89bccf3095db4400fbe603d0cabe1b89876ef584dbae2d72860e30ae787`. 331 files & 64 folders, 9 files mode 755, nothing group or other writable, no link.
  - The base: SHA-256 `2c06d8a48fa96f472ce24165b8fa3bd04a92fc32b8d556741b359f23e33d280a`. 321 files & 63 folders, 9 files mode 755, nothing group or other writable.
  - Over the base the final changes 13 files & adds 10, the 23 the notes' *Files* names, & no mode. Nothing in `.github` changes. 2,137 lines added & 50 removed.
- **The three documents,** in the tree & in Town_Archive's `NOTES/HRProprietary/v5.1.6/`: `ENGINE_CHANGELOG.txt`'s COMMIT 12/21/2026; canon's reconciliation record, two notes in `DEVELOPMENT_NOTES.txt` & a line under *Cores*; & the status notes, `STATUS.md`, written at 1:25, 1:51 & 2:02 AM EST, with Evidence. The brief SOP-005 asks of a version that changes a security control is present, & private.
- **The stamps** & the rule behind each, in the notes' *Stamps, by SOP-005*. See *Traceability*.
- **The tools:** Purple_Team #86, open at `9a585cc`, registers T-HRPROPRIETARY-019's changed copy & 030 & 031, each PENDING & named by its blob in the delivery. The other 28 are the same blob at `b8c53ea` & in the final, & each of the three is the blob #86 names: `94d3181`, `50ee321` & `0c1a34f`, with the SHA-256 it gives for 030 & 031. All three are calibrated here.
- **The hand-off:** the Quality Manager's prompt of 2:26 AM EST, in Town_Archive, & four questions, which the Owner answered before anything was read.

## The hand-off's blanks, as the Owner filled them

In the Owner's terminal, at 16:32 EST, in one message.

- **Model & effort:** "Opus 5.5 on maximum." Claude Opus 5.5 at maximum effort is qualified for HRProprietary by WI-002.
  - The session ran on the launcher in Town_Archive as it stood at `6567f61`, byte for byte: model `claude-opus-5-5`, effort `max`. At 16:49, during the inspection, the Quality Manager changed the launcher to turn automatic model switching off & print any switch, & at 17:21 WI-002's rule that a script on the Agent SDK does both was merged, with #87. The copy running this session is the earlier one, & does neither.
  - So the session's transcript was read, as the Quality Manager read REL-HRProtect-v1.0.0's. Read at 17:29, each of its 285 requests asks for `claude-opus-5-5` at effort `max`, & each of the 582 lines of its replies names `claude-opus-5-5` as the model that answered, at `max`. No field names another model, so no request was answered by another, & the effort is read, not only stated.
- **Open embargoes:** answered privately. See *Embargo read*.
- **A tag:** "I will tag 5.1.6." Step 8 was done.
- **The new suites ship publicly:** "Yes, ship the sui". The message ends there, & answers yes.

## Where things stand

Read from the repositories at 16:32, at 16:58 & at 17:25 EST, & before the push. The notes are as of 2:02 AM.

- **HRProprietary:** `main` is `5775f81`, v5.1.5, whose tree is the base's. The tags are v5.1.5 at `5775f81`, v5.1.4 at `5b21cc6`, v5.1.1 at `6235cad` & v5.0.1 at `e30a92f`. Nothing of v5.1.6 is pushed.
- **HRConvert2:** `master` is `12e6fa1`, tagged v4.4.8, the commit the gate programs were taken from. **HRProtect:** `main` is `a1b36f7`, tagged v1.0.0, the commit Change 16 was taken from. HRCloud3 `32d0d3d` & ScanCore `d096c62` did not move.
- **Purple_Team:** `main` was `02f1cc8`. #86 is open at `9a585cc`.
  - #87 was opened at 16:49, during the inspection, & merged at 17:21, so `main` is `7fbfe39`: two rules for WI-002, & MN-0007. It changes no tool, register or SOP, & in it HRProprietary stays on Opus 5.5 through v5.1.6.
  - #88 was opened at 17:19, & is open: SOP-008 & the dependency register, a line of WI-003's step 2, & NCR-0036 & WO-0012, which find that canon from v5.1.4 ships approvals of what its own kit does not run. NCR-0036 says v5.1.6 changes none of the three things it rests on, & so it is: `getSandboxProfiles()` in the Example's `convertCore.php` is untouched, & neither `ffmpeg-build2.sh` nor the manifest changes. #88 is not merged, so this inspection is made under WI-003 as `main` has it.
- **Town_Archive:** `main` moved from `6567f61` to `10fe258` during the inspection, with the launcher's change & notes in the Quality Manager's plan. The delivery's branches did not move.
- **The base** is called the Quality Manager's in the notes. Its one commit is the Canon chat's. Finding 5.
- No hold is open.

## The host & the arrangement

- **The machine:** Ubuntu 24.04.5 LTS, kernel 6.8.0-155-generic, systemd 255.4-1ubuntu8.19, AppArmor with `kernel.apparmor_restrict_unprivileged_userns` at 1, Ubuntu's default. Two virtual processors & 7.7 GiB under KVM. PHP 8.3.6 with sodium, pcntl, posix, mbstring & xml; bubblewrap 0.9.0-1ubuntu0.3; util-linux 2.39.3; ClamAV 1.5.5; & Python 3.12.3, where the Evidence names 3.13.18. Every tool that runs in Python gave the Evidence's result.
- **Packages:** none installed. The last change apt records is the machine's unattended upgrade at 06:27, before the inspection.
- **Folders:** `/DATA`, `/var/www` & `/var/www/html` were not there. Each was made empty with `sudo install -d -m 755` at 16:36, as T-HRPROPRIETARY-009's entry allows, & each was taken out with `sudo rmdir`, still empty, at 17:27, with no unit or mount left. `/srv/inspection` & `/srv/hrp` were left alone & not read.
- **The arrangement.** `test_sandbox_root-cli.php`, by its registered command, passed 5 of 8 on each assembly of the final. 2.2, 2.3 & 2.4, which run a sandbox as the account `nobody`, each failed with bubblewrap's `loopback: Failed RTM_NEWADDR: Operation not permitted`, which AppArmor's restriction of unprivileged user namespaces gives.
  - Run again under the arrangement the prompt names, `sudo systemd-run --scope --quiet --unit=hrp-inspection-docker-NAME -- aa-exec -p flatpak -- bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Tests/test_sandbox_root-cli.php`, from the root of each assembly, it passed 8 of 8 on each, exit `0`.
  - Under the profile alone, with no scope, it passed 8 of 8 on the Example. So the restriction alone explains the three.
  - No unit was left behind. Every other suite & checker passed by its own command, & none ran under the arrangement. Finding 3.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, on assemblies T-HRPROPRIETARY-010 made from the final & from the base. Every output on the final matched the base's line for line, but for the counts & line numbers below & the folder each names.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Example | Every check passed | Passed | ✓ |
| T-HRPROPRIETARY-003, Starter | 38 findings, the base's by file & name. 7 in `DEVELOPMENT_NOTES.txt` & 22 in `ERROR_DESCRIPTIONS.txt` moved down | The base's 38 | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php`, Example | Every check passed. 766 warnings & 415 errors each with a line of their own, & 774 documented warnings each with a call, the base's, in 98 files where the base has 91 | Passed | ✓ |
| T-HRPROPRIETARY-004, Starter | Every check passed. 739, 358 & 744, the base's | Passed | ✓ |
| T-HRPROPRIETARY-005 `--check` | 134 findings on the Example & 67 on the Starter, the base's line for line | 134 & 67 | ✓ |
| `--build --pins`, in T-HRPROPRIETARY-009 after `--config --repair` | Example: 64 pins, 61 match, 2 cannot be built & 1 is set by hand, exit `1`, where the base has 56 & 53. Every new pin is OK: the Gate Core 5.1.0, the Engine 5.1.6, the Model pipeline 5.1.6 & the seven gate programs 5.1.6. Starter: 21 pins, 19 match, exit `0`, the Engine 5.1.6 | The same | ✓ |

## Suites, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, & test_starter & test_sandbox_root inside T-HRPROPRIETARY-009, each by its registered command. *Upgraded* is the installation step 8 upgraded from the v5.1.5 tag, run from a copy.

| Suite | Final, Example / Starter | Base, Example / Starter | Upgraded | Result | Matches Evidence |
| :--- | ---: | ---: | ---: | :--- | :---: |
| T-HRPROPRIETARY-011 test_events | 440 / 440 | 440 / 440 | 440 | Pass | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 / 27 | 27 / 27 | 27 | Pass | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 / 17 | 17 / 17 | 17 | Pass | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170 / 170, & 172 with `5e3ebc6`, v4.3.1, named | 170 / 170, & 172 | 170, & 172 | Pass | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 / 11 | 11 / 11 | 11 | Pass | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 / 72 | 72 / 72 | 72 | Pass | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 / 201 | 201 / 201 | 201 | Pass | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 / 176 | 176 / 176 | 176 | Pass | ✓ |
| T-HRPROPRIETARY-019 test_starter | 36, the Starter's | 36 | Not applicable | Pass | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 / 50 | 50 / 50 | 50 | Pass | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 / 94 | 97 / 94 | 97 | Pass | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 / 102 | 102 / 102 | 102 | Pass | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 / 149 | 149 / 149 | 149 | Pass | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 / 34 | 34 / 34 | 34 | Pass | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 / 54 | 54 / 54 | 54 | Pass | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 / 237 | 237 / 237 | 237 | Pass | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 / 94 | 94 / 94 | 94 | Pass | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 83 / 83 | 83 / 83 | 83 | Pass | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 / 31 | 31 / 31 | 31 | Pass | ✓ |
| T-HRPROPRIETARY-030 test_gate_programs | 45 / 45 | Not in the base | 45 | Pass | ✓ |
| T-HRPROPRIETARY-031 test_sandbox_root | 5 of 8 / 5 of 8 by its command, 8 / 8 under the arrangement | Not in the base | 5 of 8, & 8 under the arrangement | Pass under the arrangement | ✓ under the arrangement. Finding 3 |

- Every suite in both trees gave the base's output line for line.
- From the upgraded installation every gate & suite gave the final's output line for line, but three checkers counting one more PHP file, its `config.php`, & `--build --pins`'s `--config --repair` finding that `config.php` there.

## Calibration under SOP-007

T-HRPROPRIETARY-019's v5.1.6 copy, 030 & 031 are PENDING in #86. Each fault below was planted in a copy of the assembly of its own, which differed from the assembly in that one file, by that one edit, & each copy was run by the tool's registered command. T-HRPROPRIETARY-031 was run again under the arrangement, as *The host & the arrangement* says.

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| T-HRPROPRIETARY-019, blob `94d3181` | 36 of 36 on the Starter's assembly | I1, the Starter's Engine pin left at v5.1.5: 8 failed, the first `-v names the Starter & each tier, at the version each pin requires`, & what it printed names the cause, `The Engine component reports v5.1.6 & this core requires v5.1.5. It was refused.` I2, `engine.php` declaring v5.1.5 against the Starter's pin of v5.1.6: 8 failed, the same first, & what it printed says `The Engine component reports v5.1.5 & this core requires v5.1.6.` Each then stopped, exit `4`, PHP raising `chdir(): No such file or directory` at line 37 | 36, each put back |
| T-HRPROPRIETARY-030, blob `50ee321` | 45 of 45 on each assembly | HRConvert2's F34, a library named as the OBJ itself kept: 11 of 45 on each assembly, 2.1 to 2.8, 2.10, 2.19 & 2.20. Its F35, only a space or a tab taken after `mtllib`: 4 of 45 on the Example's, 2.7, 2.9, 2.10 & 2.20. The Inspector's own: I1, the OBJ's own name compared in its own case only, 1 of 45, 2.2 `a library named as the OBJ itself in another case is left out, & the gate says it left 1 out`. I2, `off.php`'s guard naming HRConvert2 again, 1 of 45, 3.3 `off.php opened directly stops, & says Application-34000, because nothing has named the application`. Each exited `1` | 45, each put back |
| T-HRPROPRIETARY-031, blob `0c1a34f` | 8 of 8 on each assembly, under the arrangement | HRProtect's F100-17, the flag taken out: 2 of 8, 1.1 & 1.2, the open let through, & 3.1 found the setting unchanged. The Inspector's own: I1, the flag placed before `--proc /proc`: 2 of 8, 1.1 & 1.2, the open let through. I2, the flag set where `$RunningAsRoot` is not TRUE: 3 of 8, 1.1, 1.2 & 2.1. Each exited `1`. By its own command each failed those & 2.2 to 2.4 too | 8, each put back |

- **The new suites on the base.** Each added to a copy of v5.1.5's assembly: test_gate_programs stopped at once, exit `4`, saying the tree holds no OBJ gate program, & test_sandbox_root failed 1.1 & 1.2 under the arrangement, the open let through. So each holds what v5.1.5 lacked.
- The host's `kernel.panic` was 0 before every run & after.
- The exact edits of every fault planted here went to the Owner privately.

**CALIBRATED on 2026-12-21, expiring 2028-01-01:** T-HRPROPRIETARY-019's v5.1.6 copy, 030 & 031. Their entries are updated in this pull request, which builds on #86 & carries its commit unchanged. T-HRPROPRIETARY-031's entry now names what it needs of its host. Finding 3.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: v5.1.5 at `5775f81`, which is also the previous version, so one route covers both orders. The Example updates from HRConvert2's repository, which its contract names for `$UpdateSourceRepository` (NCR-0016 item 7). So, as for v5.1.5, the Inspector made the nearest installation.

1. **v5.1.5 installed.** The kit at the v5.1.5 tag, whose tree is the base's, assembled as the Example by T-HRPROPRIETARY-010, copied to `/var/www/html/HRProprietary/HRConvert2` inside T-HRPROPRIETARY-009, & installed with `--config --repair` & `-fp` into `/DATA/HRConvert2/Application`. Each exited `0`.
2. **Settings & data given.** Five settings changed in its `config.php`: `$EnableAuthentication`, `$EnableAutoUpdates`, `$SignInAttemptLimit`, `$UpdateConnectionTimeout` & `$RequireCurrentDependencyApprovals`. Two accounts added with `--account --add`, one made an administrator & the other disabled. `-v` reported the Engine 5.1.5, & no Gate Core.
3. **Upgraded on `'latest'`.** The installation ran its own `-u`, with no target, as `$AutoUpdateTargetVersion = 'latest'` gives. The network was the one thing replaced. A curl stand-in of the Inspector's, first on `PATH`, answered GitHub's API for the latest release with v5.1.6, & the tag's tarball. It was asked those two & nothing else, the second with the carried timeout of 900.
4. **The package.** The final's assembled Example with the `config.php` its own `--config --repair` writes, packed as GitHub packs a tag: one top folder, `HRConvert2-5.1.6/`, & git's modes, 664 & 775. 322 files, SHA-256 `92496697c29f49aa74ab0e3050d4835a41413144e64699b8cfb42acc278c30e1`. Its `config.php` is v5.1.5's default byte for byte, because v5.1.6 adds no setting. So route B of REL-HRProprietary-v5.1.5, a package lacking a new setting, has nothing to test.
5. **What v5.1.5's updater did:** downloaded, merged, swapped, validated & ran the new release's `-fp`. It reported `Updated to v5.1.6.` & `5 configuration setting(s) were carried over.`, kept the previous installation in `Last-Installed-Version`, & exited `0`.
6. **Settings, accounts & data survived.** `config.php` is the one it had, byte for byte. `--account --list` was the same, line for line. No file in the data location was lost, & none was added but `Last-Installed-Version`, which is the v5.1.5 assembly with the `config.php` it ran with. Two log files grew, & every earlier byte of each was kept.
7. **The upgraded installation is the release, & carries, accepts & pins the gate.** Its Application folder is the package's tree, byte for byte, but `config.php`'s five carried settings, & nothing in it is group or other writable. Each gate program reports v5.1.6, the contract accepts the seven at v5.1.6 & pins the Model pipeline at v5.1.6, & `convertCore.php` pins the Gate Core at v5.1.0. `-v` changed in three lines, the Engine & the component the Engine supplies, each now 5.1.6, & the protection canary's random name, & gained two: `Gate Core OK, 5.1.0`, & *Gate programs*, each of the seven `OK, 5.1.6`.
8. **Every gate & suite passes from it,** run from a copy, as the tables above show.

The route rests on the Inspector's stand-in & package, registered nowhere, so it is a reading (NCR-0016 item 7). The tools run on the upgraded installation are registered, & their passes count. SOP-005's field test, on a real installation, remains the Owner's.

## Traceability

- **Every file is accounted for.**
  - In the CHANGELOG entry: `engine.php` under its first two lines; both examples & `test_starter-cli.php` under the pins' line; the seven programs & `index.html` under their two lines; `pipelineConfig.php` under the Model pipeline's; the Example's contract & `convertCore.php` under the Example's line; `ABOUT_THE_GATE.txt` & `ERROR_DESCRIPTIONS.txt` under the documents' line; the two suites under their own.
  - Explained in the notes: `Model/README.md`, written by `hrconvert2-approvals.py --readme` in an assembly, `DEVELOPMENT_NOTES.txt`, the tests' `README.txt`, & `README.txt`'s rows, history line, Gate Core row, library paragraph, adoption steps & upgrade paragraph. `--readme`, run in a copy of the final's Example, wrote its 29 pipeline READMEs & changed no file.
- **Every CHANGELOG line matches a change.** Root's sandbox binds `/proc/sys` read only straight after `--proc /proc`, & another account's is built as before, flag for flag. The programs name no application, & one opened directly says `Application-34000`. The OBJ program leaves the lines the entry names out of the copy, as T-HRPROPRIETARY-030 shows. Finding 2 is a sentence of `ABOUT_THE_GATE.txt`, not a CHANGELOG line.
- **Against the sources, as pushed:**
  - `sandboxCommand()`, with its comment block, is HRProtect `a1b36f7`'s byte for byte, & `engine.php` differs from HRProtect's only in stamps & marks.
  - Each gate program's code is HRConvert2 `12e6fa1`'s line for line, but its guard & its `$GateProgramVersion`. The guard is the same in all seven, & does in line what the kernel's `applicationLabel()` does. Their comments change only the header, the version notes, a history phrase taken out of each, the guard's note, & where a reader is sent, from HRConvert2's notes to `ABOUT_THE_GATE.txt`. `index.html` is HRConvert2's & the library's other pages', byte for byte.
  - `$PipelineGates` is HRConvert2 v4.3.9's, `bfed5e0`, exactly. `pipeline.php` is untouched, at v4.2.1.
- **Stamps, each the rule the notes name:**
  - v5.1.6, rule 2: `engine.php`'s header & `$EngineVersion`, the seven programs, & the Model pipeline's `pipelineConfig.php`. The kernel, every core & every other component are unchanged.
  - Rule 3: both examples pin the Engine at v5.1.6. test_starter's eight rows expect it. `README.txt`'s three rows name it. The Example pins the Model pipeline & the seven programs at v5.1.6, & the Gate Core, unchanged, at v5.1.0. Every pin `--build --pins` reads is OK.
  - `app.php` changed only to move a pin, & keeps v4.3.2, as rule 2 says.
  - **The Example's contract & `convertCore.php` changed for more than a pin, & keep v4.2.7 & v4.3.0.** The contract accepts the seven programs, & `convertCore.php` adds the Gate Core's pin. The notes cite rule 2's example clause, "as v5.1.5 kept them". The Owner's word on REL-HRProprietary-v5.1.5's finding 1 was that the contract takes canon's number at its next change, & this is that change. Finding 1.
  - The tests keep their own stamps, & every document its own, as in every release before.
- **The reconciliation record against the diff.** The *Sandbox* note says Change 16 is taken line for line, & it is. The *Pipelines* note names the source, its commit & each program's version, the guard, & the examples' part, & each is so. Its sentence that before v5.1.6 every `mtllib` line reached Assimp's material library parser is NCR-0033's account of canon.
- **The date.** The CHANGELOG entry reads `COMMIT 12/21/2026`, & the tree holds that date nowhere else. A tree that differs from `1fb43ca` in that line's date alone is still the tree inspected: only the doc checker reads the CHANGELOG, & it, the message checker & `hrconvert2-check.py` gave the same output on both assemblies of a 12/22 copy as on the final's. Such a tree is `6ec344f14899d727f59ee1ae06b7b0aa537e1544` for `COMMIT 12/22/2026`, `be493b232ecbddf44d572feb02c3026b33e586ff` for 12/23 & `4f458bb0f27a89d6c0e04a02c7bf5c7c6769b194` for 12/24. Any other tree is another candidate, & is re-inspected for what it changes.

## Drift

`TOOLS/drift_check.py`, with the final's tree as `HRProprietary` beside fresh clones of HRConvert2 `12e6fa1`, HRCloud3 `32d0d3d`, HRProtect `a1b36f7` & ScanCore `d096c62`, gave **0 failures**, & the base gave the same output line for line.

- Its three `UNRECON` lines are HRCloud3's `hrconvert2-check.sh` & HRProtect's doc & message checkers, each declared & not this release's.
- HRConvert2's `CODING_CONVENTIONS.txt`, NCR-0024's, is now canon's.
- v5.1.6 changes none of the manifest's shared files.

`drift_check.py` is registered in no TR file (NCR-0015), so its result is this step's reading, not counted evidence.

## Embargo read

Read against the Owner's answer on open embargoes, given privately at the hand-off:
- the status notes whole, the brief, the notes' *Files* & the CHANGELOG entry;
- every added line of the 23 files: the code's comments, each gate program's comments word for word against HRConvert2's at `12e6fa1`, both suites' comments & labels, & every document, against what HRConvert2 has published in its own programs, `ABOUT_THE_GATE.txt` & `DEVELOPMENT_NOTES.txt`;
- #86's register text, & this record, the dated notes & the register entries this pull request adds.

The Inspector's reading went to the Owner privately. In it, nothing v5.1.6 adds says more than HRConvert2, NCR-0033 & NCR-0035 have published, & the new suites ship publicly by the Owner's word. The status notes & the brief are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. This record names none of it, names no open embargo, & does not give their count.

## Diff read

**Read whole, every changed line** of the 23 files: 2,137 lines added & 50 removed, the two new suites whole. No file starts with a byte order mark, & no added line ends in white space, holds a tab or holds anything but ASCII.

**`sandboxCommand()`.** Seven lines: its header comment's line, `$RunningAsRoot` among its globals, `$kernelSettingsFlag` declared, set to ` --ro-bind /proc/sys /proc/sys` where `$RunningAsRoot` is TRUE, placed straight after `--proc /proc`, & purged. Placed after `--proc`, the bind lies over the `/proc` the sandbox makes, which is what makes it hold. T-HRPROPRIETARY-031 holds the order, & caught I1, which moves the flag before it.

**The gate programs.** Read against HRConvert2's as above. The guard reads `$ApplicationName`, else `$DefaultApplicationName` trimmed, else `Application`, as `applicationLabel()` & `defaultApplicationName()` do, & nothing is loaded where it stops. `gatePlainName()`, which the OBJ program's rule rests on, refuses `.`, `..`, `/`, `\`, `:` & NUL, as written & as a URL would decode it.

**The Model pipeline & the examples.** `$PipelineGates` names eight inputs to seven programs. The contract accepts the seven, each at v5.1.6, & `convertCore.php` pins the Gate Core, with its global & its comment. The Starter accepts no pipeline & changes only its Engine pin. Without the acceptance & the pin the gate fails closed: T-HRPROPRIETARY-023's 5.9 & 3.6 to 3.10 hold each half.

**The suites.** `test_gate_programs-cli.php` builds its own records & hands each OBJ to `gateUpload()` as the Pipeline Core hands the Model pipeline its input, & holds the outcome, the copy byte for byte, the warning & its count, & the staged file unchanged. `test_sandbox_root-cli.php` lifts `sandboxCommand()` with stand-ins, as `test_limits-cli.php` does, runs what it returns through the machine's bubblewrap, & opens one kernel setting & writes nothing. Each says what it is in the tests' `README.txt`, & the sources it names, HRConvert2's end to end parts 3.20 & 3.21 & HRProtect's part 25, are where it says.

**The documents.** `ERROR_DESCRIPTIONS.txt` documents the new refusal & its file. `README.txt`'s new lines each match the code & the tests. `ABOUT_THE_GATE.txt` names, for each format, the reader its program judges as. Canon's `pipeline.php`, v4.2.1, chooses its reader by the output as well as the input, so the sentence is true of HRConvert2's pipeline from v4.3.9 until v4.4.6, where it came from, & says more than canon's does. Finding 2. Its detail, & what the Inspector read to weigh it, went to the Owner privately.

## Open items

- **NCR-0033:** its closure asks that HRProprietary carry an OBJ gate that leaves the line out, or be recorded as not exposed. v5.1.6's tree carries it, accepted & pinned in the Example, & T-HRPROPRIETARY-030 holds it, calibrated with F34. HRCloud3 is recorded as not exposed. So it can close at v5.1.6's push. Dated note.
- **NCR-0035:** its closure asks that HRProprietary carry the mend, or be recorded as not exposed. v5.1.6's tree carries Change 16 byte for byte, & T-HRPROPRIETARY-031 holds it, calibrated with F100-17. So canon's part can close at v5.1.6's push. HRProtect's whole fix is its next version's, as the record says. Dated note.
- **NCR-0034:** T-HRPROPRIETARY-031 is a new instance, finding 3. Dated note.
- **NCR-0022 item 2:** met again, finding 1. Dated note.
- **NCR-0010:** the Evidence names suites by file again, & has no upgrade test, finding 4. Dated note.
- **NCR-0016 item 7:** step 8 ran by the same kind of stand-in, & is a reading.
- **NCR-0015:** `drift_check.py` is still registered nowhere.
- **CAPA-0002:** v5.1.6's promises & their checks. The sandbox root's flag is held by T-HRPROPRIETARY-031, & the OBJ program's rules by 030. The other six programs' rules, which `ABOUT_THE_GATE.txt` describes, are held by no suite canon carries: 030 loads each & opens each directly, as its *Limits* say. Dated note.
- **WO-0010 & WO-0011:** each is done in v5.1.6's tree, as *Traceability* shows.
- **Bubblewrap's approval,** in every pipeline's `DEPENDENCY_APPROVALS.txt`, asks for a fresh audit "when the Engine changes the flags every sandbox carries". v5.1.6 adds `--ro-bind /proc/sys /proc/sys` only where root builds the sandbox, as HRProtect v1.0.0 did, & it only takes something away. The Inspector reads that as outside the condition. An approval is the Owner's to give, so this is the Owner's to say.
- **NCR-0036,** in #88 & not on `main`: v5.1.6 neither mends nor worsens it, as *Where things stand* says.
- **The notes' *Open*:** a ruling on the library's other `HRConvert2-34000` guards is the Owner's, & nothing in this release turns on it.
- **Holds:** none is open.

## Claim clearances, step 9

CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRProprietary, so this release re-confirms none & lapses none. `README.txt`'s new lines were read for security, privacy & hardware claims. Each says what the code & the suites show, & none says more.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The Example's contract & `convertCore.php` changed for more than a pin, & keep their stamps.** The contract accepts the seven gate programs & stays v4.2.7. `convertCore.php` adds the Gate Core's pin & stays v4.3.0. SOP-005 rule 2's exception covers a kit example's file that changed only to move a pin. The notes cite it, "as v5.1.5 kept them". The Owner's word on REL-HRProprietary-v5.1.5's finding 1 was "Stays 427 for 515 and we fix next release": the contract takes canon's number at its next change, & v5.1.6 is that change. The Owner's word, before the push, under rule 5. A stamp changed after inspection is re-inspected for its version rows & pins only. [NCR-0022](../NCR/NCR-0022.md) item 2. | Minor | No |
| 2 | **`ABOUT_THE_GATE.txt` says more of canon's Model pipeline than its `pipeline.php` does.** It names, for each format, the reader the gate program judges as, & says that reader is the one behind the Model pipeline. Canon's `pipeline.php`, v4.2.1, untouched here, chooses the reader by the output as well as the input, so for some inputs & outputs the reader is not the one named. The sentence is HRConvert2's, true of its pipeline from v4.3.9 until v4.4.6. The gate is a layer & the sandbox the boundary, & no route is less judged than at v5.1.5, which judged none. Canon's to correct. Its detail went to the Owner privately. | Minor | No |
| 3 | **T-HRPROPRIETARY-031 does not say what it needs of its host, & fails without saying why where it lacks it.** On Ubuntu 24.04's default, where AppArmor keeps unprivileged user namespaces from an account, its three checks run as `nobody` fail with bubblewrap's own error, & it gave 5 of 8. Under the arrangement it gave 8 of 8. It stops with a reason where root's sandbox cannot run, & not where another account's cannot. Its entry now names the need, in this pull request. The tests' `README.txt` is canon's to correct. [NCR-0034](../NCR/NCR-0034.md). | Minor | No |
| 4 | **The Evidence falls short of SOP-005 in two places.** It has no upgrade test from v5.1.5, & it names each suite by its file, where v5.1.5's named each by its register ID. Step 8 & this record's tables make each good, & neither hides a defect. [NCR-0010](../NCR/NCR-0010.md). | Minor | No |
| 5 | **The notes call `canon/master` the Quality Manager's, & its one commit is the Canon chat's.** Its message says Town_Archive held no `canon/master` yet, so the chat made the base. Town_Archive's README gives `<product>/master` to the Quality Manager. Its tree is `5775f81`'s, `444efbc`, so nothing rests on who wrote it. | Minor | No |
| 6 | **TR-HRProprietary's *How the suites run* gives its needs & limits "for all 19", & there are 21 suites.** T-HRPROPRIETARY-030 refers to it, & 031 names its own. The Quality Manager's to word. | Minor | No |

## Decision

**PASS.** The delivery is what its notes say it is.
- `canon/v5.1.6-final`, `d2bfa7d`, git tree `1fb43ca`, changes the 23 files its notes name over the base, `444efbc`, the tree of v5.1.5, & no mode.
- Every gate gives the Evidence's result, & every suite passes with the Evidence's counts on both assemblies, on the base, & from an installation that v5.1.5's own `-u` upgraded with its settings, accounts & data intact. test_sandbox_root passes under the arrangement the prompt names, which this host needs, & finding 3 says why.
- `sandboxCommand()` is HRProtect v1.0.0's, & the seven programs are HRConvert2 v4.4.8's but their guard. The upgraded installation carries, accepts & pins them.
- T-HRPROPRIETARY-019's v5.1.6 copy, 030 & 031 are calibrated here, & each fails on faults it exists to catch, F34, F35 & F100-17 among them, & on the Inspector's own.
- No claim clearance names HRProprietary. The embargo read found nothing that blocks.

The six findings are minor, & none blocks: none is a defect in what v5.1.6 does.
- Finding 1's stamps are the Owner's word before the push. Finding 2 is a document's sentence, canon's to correct, & the Owner's to weigh with its private detail.
- Findings 3, 4 & 6 are the tests', the notes' & the register's, & 3 is corrected in its entry here. Findings 1, 3 & 4 add to open NCRs. Finding 5 is the Quality Manager's to weigh.

The tag needs the Owner's acceptance, written in the release pull request, which canon's release gate reads. SOP-005 has a version carrying a security fix tagged once it passes & is pushed, without its week. The commit pushed should have tree `1fb43ca477b0f365f875faf1d3c7e0b3fa5be229`, or one of *The date*'s, & TR-HRProprietary's entries take that commit. NCR-0033 & NCR-0035's parts for canon close by it.

## Owner's word on finding 1 & on Bubblewrap's approval, 2026-12-21

Recorded by the Quality Manager. Release pull request: HRProprietary #26, commit `85ba8d5d424cee804874f5924de875a8434c38df`, tree `1fb43ca477b0f365f875faf1d3c7e0b3fa5be229`, the tree inspected.

At 17:35 EST the Quality Manager asked the Owner, in the Purple Team chat, whether to leave the two stamps for WO-0012 & to go without a fresh audit of Bubblewrap. At 17:37 he answered "Yes".

- **Finding 1.** Under SOP-005 rule 5, the Example's contract keeps v4.2.7 & its `convertCore.php` v4.3.0 for v5.1.6. [WO-0012](../../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) changes both files, & gives both that release's number. **Why his word of 12/12 was missed:** it was written in REL-HRProprietary-v5.1.5, in NCR-0022 & in release pull request #24, & not in WO-0010, the order that changed the contract next. The Quality Manager wrote that order, & the miss is the Quality Manager's.
- **Bubblewrap's approval holds as given.** v5.1.6's flag is added only where root builds the sandbox, & only takes something away, so it is not a change to "the flags every sandbox carries".

## The Owner's acceptance, 2026-12-21

Recorded by the Quality Manager. The Owner merged HRProprietary #26 at 17:48 EST, as `fc58f42`, whose tree is `1fb43ca`, the tree inspected. The release gate had passed on it. His acceptance: "Approved for release. Cannot test engine fully without first pushing back to a capable product. We will create a "Dyno" app soon to ease the logistics of pre-release engine-level testing." His tag decision: "Yes, tag as v5.1.6."

So he accepted it on this inspection, untried by hand, & said so. SOP-005 asks him to try each release, & canon holds nothing to try. The first hand test of v5.1.6 comes with the first product that takes it. [WO-0014](../../WORK_ORDERS/WO-0014_HRDYNO.md) is written to close that gap.
