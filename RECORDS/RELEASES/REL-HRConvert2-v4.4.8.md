# REL-HRConvert2-v4.4.8

**ID:** REL-HRConvert2-v4.4.8
**Product:** HRConvert2 v4.4.8: 3D Scenes, Blender 4.0 with its Python 3.12, NumPy & Mesa, which converts models in the new ModelBlender pipeline & draws them in the new Preview operation, under the new sandbox profile `blender`; the gltf & obj gate programs v4.4.8; MeshLab 2's pipeline built & parked in UNAPPROVED; NCR-0029's corrections to the README & both instructions; canon's `CODING_CONVENTIONS.txt`; REL-HRConvert2-v4.4.7 findings 2, 3, 5 & 6; T-HRCONVERT2-010, 013, 014 & 016's v4.4.8 copies
**Engine:** canon v5.1.2, stamped v5.1.2ur, as in v4.4.7. v4.4.8 changes no file of `Resources/Engine` or `Resources/Kernel`. `test_userkeys-cli.php`, canon's suite, stays v5.1.1ur, changed again & declared in the reconciliation file.
**Result:** HOLD
**Inspected:** 2026-12-19
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat
**Built by:** Claude Opus 5.5 at maximum effort, in the HRConvert2 chat, & the two dependency approval records by the dependency approval chat, Claude Opus 5.5 at maximum effort, as the status notes say. They do not say how many sessions. Finding 6.
**Scope:** Major, by WI-003's table. v4.4.8 changes security controls, two gate programs & a new sandbox profile, so every step was done & every suite re-run, ten rounds. A tag is planned, so step 8 was done from the v4.4.7 tag by three routes.
**Linked:** [HOLD-0005](../HOLDS/HOLD-0005.md), [HOLD-0006](../HOLDS/HOLD-0006.md), [NCR-0032](../NCR/NCR-0032.md), [NCR-0029](../NCR/NCR-0029.md), [NCR-0024](../NCR/NCR-0024.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0011](../NCR/NCR-0011.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0021](../NCR/NCR-0021.md), [NCR-0022](../NCR/NCR-0022.md), [NCR-0031](../NCR/NCR-0031.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [CLR-0001](../CLEARANCES/CLR-0001.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [TR-HRConvert2](../../REGISTERS/TOOLS/TR-HRConvert2.md), [REL-HRConvert2-v4.4.7](REL-HRConvert2-v4.4.7.md), [Purple_Team #77](https://github.com/zelon88/Purple_Team/pull/77)

## Received

- **The delivery,** in Town_Archive, the private development repository, as the hand-off names it. Read with `git ls-remote` at 11:47 & 13:10 EST, each marker is the commit the notes & the hand-off name, & each commit's tree is the one they name:
  - the final, `hrconvert2/v4.4.8-final` & `hrconvert2/v4.4.8`, commit `f3716ed4516f4e94d8cfe02a3caddace422e8800`, tree `9c6b9fb90d0d8b6647b5d24a6cabf9e2afb96c64`;
  - its parent, the merge `2a94f3b`, tree `865bba7`, of the approvals, `7de7942`, tree `51765b1`, & `hrconvert2/master`, `3329059`, tree `1c9e2da`, which is public `3d22565`'s tree;
  - candidate 4, `4003076`, tree `b4d3db8`, & candidates 3 & 2, `5515000` & `307f7ee`. The base the candidates were cut over, `f251b8b`, has public `d0c9b12`'s tree, `d4c3c64`.
- **The base,** `git -c tar.umask=022 archive` of `3329059` by git 2.43.0: SHA-256 `7b26fea6e0d7f5812a24bd7a107cf3debed03fbbf1ea770c1aefd4b0beefe6ef`, 907 files. **The release tree,** the same of `f3716ed`: SHA-256 `173d9f7a61c9debd60e98b3f098d88c0492c70ec799fc3bf4d53d92e55d0f1b7`, 924 files, 637 mode 644 & 287 mode 755, & 133 folders 755. Nothing is group or other writable.
  - Against the base it changes 104 files, 17 of them new: 5,288 lines added & 207 removed. No mode changes, & nothing under `.github/`. The 104 are candidate 4's drop in list, & against candidate 4 the final changes six files & no code, as the notes say.
  - The Inspector packed the 104 from the release tree as a drop in, `HRConvert2-v4.4.8-dropin.tar.gz`, SHA-256 `e7a991715bcb48c6987d436b150a1b4889ff8a121bc60651f1597157c7f95bd8`: 65 files 644 & 39 755, owned 0/0. Routes A & C of step 8 unpack it, & T-HRCONVERT2-011 Part 1 held it to the base & the release tree.
- **The status notes,** `NOTES/HRConvert2/v4.4.8/STATUS.md`, as at `7d19803`, & the Project's frozen `claude/HRCONVERT2_V448_STATUS.md` for the work before Town_Archive. They carry Evidence, the stamps & the rule behind each, & the tools whose blobs changed. The notes say they were rewritten at 9:05 AM, & their commit is dated 8:59:37 AM. Finding 6.
- The approvals notes, `APPROVALS_STATUS.md`, with the Owner's approval of the two records at 12:43 AM, word for word. The brief SOP-005 asks of a version that changes a security control is private, & was read privately. See *Embargo read*.
- The CHANGELOG entry, `Documentation/CHANGELOG.txt` COMMIT 12/19/2026, & the reconciliation file's v4.4.8 section, in the tree.
- **The tools:** [Purple_Team #77](https://github.com/zelon88/Purple_Team/pull/77) registers T-HRCONVERT2-010, 013, 014 & 016's v4.4.8 copies `PENDING`, each by its blob in the final. Every blob it names is that file's blob at `f3716ed`. It was merged at 16:45 UTC, before this inspection began, so this record's pull request builds on `main`.
- **The hand-off,** the Owner's message & `INSPECTION_PROMPT.md` on Town_Archive's `main`, by the Quality Manager:
  - model & effort: Claude Opus 5.5 at maximum effort, which WI-002 qualifies for HRConvert2;
  - open embargoes: answered privately. See *Embargo read*;
  - a tag is planned. Step 8 was done.

## Where things stand, held against the repositories

WI-003 step 1. The notes give the state as of 9:05 AM EST. Read with `git ls-remote` & the REST API at 11:47 & 13:10 EST:

| Repository | The notes | At inspection |
| :--- | :--- | :--- |
| zelon88/HRConvert2 | `master` at public `3d22565`, v4.4.8 not pushed | The same. The newest tag is v4.4.7 at `1b007f3`, then v4.4.6, v4.4.4 & v4.4.3 |
| zelon88/HRProprietary | Not named | `main` at `5775f81`, v5.1.5 |
| zelon88/Purple_Team | The register pull request & the inspection to come | `main` at `c3e658d`. **Moved:** #77, the register pull request, opened at 14:25 UTC & merged at 16:45 UTC, & #78, TR-HRProtect's, merged after it. No pull request is open |
| zelon88/Town_Archive | The markers above | The same markers. **Moved:** the QM wrote `INSPECTION_PROMPT.md` at 9:29, & corrected its stated time at 12:09, & added HRProtect v1.0.0's notes |

None of the moves bears on the release. HRCloud3 is at `32d0d3d`, HRProtect at `4ea61b5` & ScanCore at `d096c62`, which the drift step uses.

## Gates, as re-run by the Inspector

Each by its registered command, inside T-HRPROPRIETARY-008, `contained.sh`, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 172 PHP files. The base: 167 | Passed | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, 174 PHP files. The base: 169 | Passed | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | Every check passed, 74 plain text & 11 markdown documents. The base: 72 & 11 | Passed | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 767 warnings & 439 errors each with a line of their own, & 775 documented. The base: 760, 420 & 768 | 767 & 439, each documented | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 139 findings, 56 UNAUDITED & 83 OFFPOLICY. Against the base's 129, ten more OFFPOLICY, five in each new record, each `expires on 01/01/2028. An approval given in 2026 expires on 01/01/2027.` | The same 139 | ✓ |
| T-HRPROPRIETARY-005 `--states` | 139 sections: 83 current, each to 01/01/2028, & 56 unaudited | 83 current & 56 unaudited | ✓ |

The OFFPOLICY lines wait on WO-0008, as in v4.4.7.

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
| T-HRCONVERT2-016 test_userkeys, HRConvert2's copy | 85 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | Skipped | HRConvert2 carries no Quarantine pipeline | ✓ |
| T-HRPROPRIETARY-019 test_starter | Skipped by the runner | Skipped | ✓ |
| T-HRCONVERT2-001 addresses | 20, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-002 command lines | 16 vectors, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-003 `redeclare()` idioms | 4, 0 failing | Pass | ✓ |
| T-HRCONVERT2-004 OpenSCAD | 18 evasions & 11 rewrites, 0 wrong | Pass | ✓ |

Every count is REL-HRConvert2-v4.4.7's but test_userkeys's, which has two checks more. Canon's suites, harnesses & tests are canon's at `5c3eb01`, byte for byte, but `test_userkeys-cli.php`, which is T-HRCONVERT2-016, & the tests' `README.txt`, which v4.4.8 changes & declares. Of the three files canon changed between `5c3eb01` & `5775f81`, those two are HRConvert2's own copies, & the third is test_starter, which the runner skips.

## Calibration under SOP-007

Every blob is the one #77 names:

| Tool | File | Blob | Here |
| :--- | :--- | :--- | :--- |
| T-HRCONVERT2-010 | `hrconvert2-test-e2e.py` | `842f104` | CALIBRATED, with two limits. Below |
| T-HRCONVERT2-013 | `hrconvert2-plant-faults.py` | `950dcea` | CALIBRATED |
| T-HRCONVERT2-014 | `hrconvert2-faults.txt` | `e50530d` | CALIBRATED |
| T-HRCONVERT2-016 | `Tests/test_userkeys-cli.php` | `4a9a387` | CALIBRATED, with one rule it cannot see apart. Below |

T-HRCONVERT2-001 to 004, 009, 011, 012 & 015 are blobs `0015cf2`, `5e26624`, `1ca3853`, `74c1536`, `75be6d2`, `d83c2cc`, `79f37a8` & `9d4e703`, the copies calibrated before, to 2028-01-01. 005 is `4bf22c4`, 008 `19b7536` & 006's workflow `f6b6da0`, unchanged & `PENDING`.

**Browsers.** Playwright 1.63.0 for Python, in Chrome Headless Shell 158.0.8127.107, which this workspace's `chromium.launch()` runs by default, on every browser run below. The Evidence names Chromium 158.0.8127.36 & no mode. Pages were validated by vnu 26.01.03 (`138d57f`) on OpenJDK 21.0.13.1, the Evidence's build.

**The installation.** The v4.4.7 tag, `1b007f3`, cloned into `/opt/HRConvert2` & installed by `-fp` from there, under Apache 2.4.58 with mod_php 8.3.6, prefork. `--setup --install-depends --subsystem="3D Models"` built Assimp 6.0.6 & installed pip, NumPy & trimesh into Python 3.14, which here is the Inspector's stand-in: see *The hosted tests*. Five settings changed, three accounts registered through the page & confirmed with `--account --confirm`, one made an administrator & one disabled, a visitor's upload & a signed in one. Upgraded by T-HRCONVERT2-011 Part 2 to the release, route A of step 8. Then 3D Scenes was installed as INSTALLATION_INSTRUCTIONS says, see *3D Scenes*, x3d, wrl & dxf were added to both model input lists by hand & blend to the outputs, & NumPy was installed by hand, as the Evidence's host had it.

**Each tool, seen to pass, to fail on a planted fault, & to pass again.**

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| 010 | 52 of 52, Parts 1 to 3, with NumPy, & 50 of 50 without it, on route A's installation. 44 of 44 on routes B & C | F28 `FAIL  3.15`, F29 `3.16`, F31 `3.9`, F32 `3.13`, F33 `3.19`, F34 `3.20`, F35 `3.21` & F36 `3.17`, each as declared, & F11 `1.8`, F12 & F13 `2.3` & F19 `2.5` as before. The Inspector's I48-01, Blender's program no longer switching on the 3ds add-on, `FAIL  3.6 a 3ds converts to stl` | Each, with its fault taken out |
| 013 | Every fault but F06 caught & passed again, 35, exit `0`. Below | The Inspector's list, exit `1`: two `CAUGHT`, two `MISSED` & two `REFUSED`, & a fault naming `{version}` from a tree that declares none, exit `2`, nothing planted. Below | F01, F11 & F34 again: `3 faults, 3 caught & passed again`, exit `0` |
| 014 | Every fault but F06 found exactly once & caught by the tool it names | The Inspector's faults whose text is in no file, or in its file 188 times, `REFUSED` & never planted | As 013 |
| 016 | 85 of 85 in each of the ten rounds, & in a scratch copy before & after every mutation | Three mutations of the core caught, one missed for a reason below, & a comment missed, as it should be | 85 of 85 |

**T-HRCONVERT2-013 on route A's installation,** every fault but F06, from 12:24 to 12:48 EST: `hrconvert2-plant-faults: 35 faults, 35 caught & passed again, 0 not, 0 skipped.` Each tool printed the line its fault declares. F19 was caught, because the stand-in answers as Python 3.14. Afterwards every file of the installation's Application & hosted folders, 1,308 outside the sessions it serves, matched its SHA-256 from before the run, & so after each run below. The Evidence has `36 faults, 35 caught & passed again, 1 not`, F06 among them.

**The Inspector's own list, I48-01 to I48-06,** planted by T-HRCONVERT2-013 on the same installation: `6 faults, 2 caught & passed again, 4 not, 0 skipped.`, exit `1`.
- I48-01, the 3ds add-on left off: `CAUGHT`, above.
- I48-02, the Preview camera turned to look up at a model from below: `MISSED`. 010 holds a picture to its format & not to what it shows. Recorded in the entry's *Limits*.
- I48-03, a comment changed: `MISSED`, as it should be. I48-04, a text in no file, & I48-05, a text in its file 188 times: `REFUSED`. I48-06, F01's fault under another name: `CAUGHT`.
- In a scratch copy of the release tree whose `convertCore.php` declares an empty version, a fault naming `{version}` printed `Fault V48-01 names {version}, & …/convertCore.php declares no $HRConvertVersion this can read.` & exited `2`, & nothing of the installation changed.

**016's mutations, K1 to K4,** in a scratch copy of the release tree, by the suite's registered command, each put back byte for byte:
- K1, `spendUploadPass()` taking every sign in it finds for live & reading its account all the same, REL-HRConvert2-v4.4.7's J12: exit `1`, 83 of 85, failing the two Part 14 checks written for it. REL-HRConvert2-v4.4.7 finding 6 is corrected.
- K3, `signInIsLive()` no longer asking for the account's generation: exit `1`, 82 of 85, failing the new password check above, & two older ones.
- K2, `signInIsLive()` no longer asking whether the account is disabled: `MISSED`, 85 of 85. Disabling an account moves its generation on, so the generation rule refuses the pass first, & the suite cannot see the disabled rule apart from it. Nothing is exposed. Recorded in the entry's *Limits*.
- K4, a comment changed: `MISSED`, as it should be.

**CALIBRATED on 2026-12-19, expiring 2028-01-01:** T-HRCONVERT2-010, 013, 014 & 016's v4.4.8 copies. The entries are updated in this pull request.

**Not run, & why:**
- **T-HRCONVERT2-005,** the egress test, & F06. The Evidence's host could not run them either. NCR-0011 stays open.
- **T-HRCONVERT2-006,** the Docker smoke test, runs on GitHub when the release is pushed. Its workflow is unchanged.
- **T-HRCONVERT2-008** is unchanged, & the Evidence relies on it for nothing.

## The hosted tests

Each by its registered command:

| Tool | Inspector's result | Evidence | Match |
| :--- | :--- | :--- | :---: |
| T-HRCONVERT2-010 `--expect-version=4.4.8`, NumPy installed by hand | 52 of 52. A picture skipped, as this host has no ImageMagick, & 3.22 & 3.23 | 52 of 52, the same skipped | ✓ |
| T-HRCONVERT2-010, NumPy not installed | 50 of 50, Part 3's 19. 3.22 & 3.23 passed, & 3.9, 3.10, 3.13 & 3.14 were skipped | Part 3, 19 of 19, with NumPy hidden | ✓ |
| T-HRCONVERT2-011 Part 1, `--base` the plain `3329059` archive | 7 of 7, 104 files | 7 of 7, 104 files | ✓ |
| T-HRCONVERT2-011 Part 2, from the v4.4.7 tag | 7 of 7. With `--restart="apachectl graceful"`, from the same starting point, 8 of 8 | 8 of 8 | Finding 5 |
| T-HRCONVERT2-012, Parts 1 to 7 | 50 of 50, on routes A, B & C | 50 of 50 | ✓ |
| T-HRCONVERT2-015 `--languages=all`, with the account | 936 of 936. vnu read 624 pages | 936 of 936, 624 pages | ✓ |
| T-HRCONVERT2-013, every fault but F06 | 35 of 35 caught & passed again | 35 of 36, F06 not | ✓ |

- **011 Part 2's eighth check.** Check 2.6 restarts a listener that systemd runs, & this workspace runs no systemd, so it said `No listener is running, so none was restarted.` Check 2.7 runs the command `--restart` names. The Evidence's eighth is one of the two. Finding 5.
- **Python 3.14 is the Inspector's stand-in,** CPython 3.13.18 answering as 3.14.10, as for REL-HRConvert2-v4.4.6 & v4.4.7, because the documented install builds it from `www.python.org`, which this workspace's network refuses. So every check that runs trimesh, 010's model routes & F19, is a reading. NCR-0022 item 3. Finding 5.
- **010 with accounts off.** On the v4.4.7 tag before accounts were switched on, 010 gave 30 of 31: `FAIL  2.2 the page is sent Cross-Origin-Opener-Policy: same-origin`. ABOUT_AUTHENTICATION has that header sent only while accounts are on, & v4.4.8's copy holds 2.2 the same way. So 010 fails a sound installation with accounts off. Every run in this record, & every calibration before, had accounts on. Finding 7.
- **3D models.** `--setup --install-depends --subsystem="3D Models"` on the v4.4.7 tag printed `sh: 1: Syntax error: "(" unexpected`, from pip 3.14's version command, whose pattern reaches the shell unquoted. It finished, & pip's version was read. The line is v4.4.3's & unchanged. Recorded, not a finding of this release.

## 3D Scenes

The new subsystem, installed as INSTALLATION_INSTRUCTIONS says it, on route A's installation, Ubuntu 24.04.5 with no python3-numpy installed: `sudo php convertCore.php --setup --install-depends --subsystem="3D Scenes"`, answered YES.

- It printed `Blender installed`, `NumPy present`, `Python 3.12 present`, `Mesa present` & `Installed 1 dependency.`, & exited `0`.
- **NumPy was not installed.** python3-numpy was not on the host, & Blender's Python could not import it. `--setup --check-depends` reported `NumPy unknown-version … reported: Blender 4.0.2`, & each conversion & picture of a glb, a gltf or an fbx Blender was asked for was refused, logged as `HRConvert2-9102 … NumPy is not usable, so Blender reads & writes no glb, no gltf & no fbx! It is unknown-version, & said: Blender 4.0.2.`, & 9208 the same.
- **Seen again from a clean start,** at 12:52 EST, with python3-numpy removed:
  - NumPy's version command, the manifest's, run by hand: Blender printed its banner, `ModuleNotFoundError: No module named 'numpy'` & `Blender quit`, & exited `0`. With `--python-exit-code 1`, which `buildBlenderCommand()` gives every program a pipeline hands Blender, it exited `1`.
  - `--setup --install-depends --subsystem="3D Scenes"`: `NumPy present` & `Installed 0 dependencies.`
  - `--setup --update-depends --subsystem="3D Scenes"`: `NumPy upgraded` & `Upgraded 4 dependencies.`
  - python3-numpy was still not installed after each.
- **Why.** A library's version command is its presence test: the Dependency Core takes one that exits `0` as present, & one whose output holds no version as `unknown-version`, which `--install-depends` leaves as it is. NumPy's command passes Blender no `--python-exit-code`, so a failed import exits `0`.
- **What the documents say.** INSTALLATION_INSTRUCTIONS has the command install Blender "with its Python 3.12, NumPy & Mesa beside it". DEVELOPMENT_NOTES has it install "the four". NumPy's approval record, in both pipelines, answers 3c, *How an installer obtains this version*: "installs python3-numpy with the package manager, after Blender", & 1i that `-v` reports it `unknown-version` where it is missing. ERROR_DESCRIPTIONS' 9102 says a missing NumPy reads `absent with No module named 'numpy'`, & 9102 & 9208 each give the same command as the remedy.
- **The notes** saw the probe: *Seen, outside the release* says it reads unknown-version where Blender's Python has no NumPy, that 9102 says absent, & that changing a probe is outside the round's list, "so it is left for v4.4.9". The Evidence's host had python3-numpy before the install, which reported all six present.
- **What still works.** The Model pipeline takes the four pairs it shares with ModelBlender, glb & gltf to fbx & back, where Blender refuses them, as the CHANGELOG says & the notes saw on candidate 3. Every other pair Blender converts, & every picture of a model but a glb, a gltf or an fbx, goes on. Every refusal is logged & safe.
- **The Python & its expat.** Python 3.12's approval names libpython3.12t64 3.12.3-1ubuntu0.19 or later, & its 1b the system's expat at 2.6.1-2ubuntu0.9. This host's image had 0ubuntu0.18 & 0ubuntu0.8, & the install left both as they were, because each was present. `-v` counted the approval current. `--update-depends` brought both to the approved versions. NCR-0016 item 3's kind.

Finding 1.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: v4.4.7 at `1b007f3` is the newest, then v4.4.6, v4.4.4 & v4.4.3. The previous version is the newest tag, so one starting point covers both orders.

**The starting point.** The v4.4.7 tag's installation above, with its five settings, three accounts & two uploads, kept as a snapshot, SHA-256 `7838bcd8e83c048bea17f22d09cb4c9e928132a7372d1c9db1900ec8e6bcf78f`, from which each route started. Its 66 data files outside Application were listed with their SHA-256 first. `-v` reported 4.4.7, the Authentication Core 5.1.1ur & 73 of 129 current, in 29 records.

**Route A, the drop in test.** T-HRCONVERT2-011 Part 2: 7 of 7, & 8 of 8 again with `--restart`, above.

**Route C, the drop in as INSTALLATION_INSTRUCTIONS says it.** By hand: `tar --touch` into the Application folder, keeping `config.php` & leaving out `.github`. `-v` then reported 4.4.8 with no repair, as the notes say, & `-fp` from `/` corrected one location.

**Route B, v4.4.7's own `-u`, as an installation on `'latest'` updates.**
- `$EnableAutoUpdates` set TRUE first, a sixth setting, because `-u` needs it.
- The network was the one thing replaced. A `curl` stand-in of the Inspector's, first on `PATH`, answered GitHub's API for the latest release with `v4.4.8`, & the tag's tarball. It was asked those two & nothing else, the tarball with `--max-time 1200`, the changed `--Update Connection Timeout--`.
- The tarball was packed as GitHub packs a tag: the release tree with one top folder, `HRConvert2-4.4.8/`, & git's own modes, 664 & 775. SHA-256 `7e504620c295e7577ed017e58de0ff18cd352cb353610a0f99a576591b1414a2`, 924 files.
- v4.4.7's updater reported `Updated to v4.4.8.`, `6 configuration setting(s) were carried over.`, & kept v4.4.7 in `Last-Installed-Version`.

**What every upgraded installation showed:**
- **It is the release.** Its Application folder is the release tree, byte for byte, but `config.php`, the release's own `DATA/index.html`, & on routes A & C `.github`, which the documented route leaves out. No file is group or other writable, & every file is root's.
- **Settings survived.** On routes A & C, `config.php` is the one it had, with the five settings, & nothing else changed. On B it is the release's `config.php` with the six settings carried over, & nothing else changed. v4.4.8 adds no setting.
- **Accounts survived:** the same three accounts, roles & states.
- **Data survived.** Every listed file was there & as it was, but the command line's two logs, which had grown & kept every earlier byte.
- **Everything passes from it.** `-v` reports 4.4.8, both gate programs & the manifest 4.4.8, both interfaces 4.4.8 with 26 of 26 packs each, & 83 of 139 current, in 31 records. On B & C, T-HRCONVERT2-010 gave 44 of 44, Part 3's checks of the formats only Blender reads said to be skipped because the kept `config.php` offers none, as INSTALLATION_INSTRUCTIONS has an administrator add them by hand, & T-HRCONVERT2-012 50 of 50.

Routes B & C rest on the Inspector's stand-in & hands, registered nowhere, so each is a reading. The tools run on the installations are registered, & their passes count.

## Claim clearances, step 9

- **CLR-0001, the bubblewrap sandbox: re-confirmed for v4.4.8.**
  - `config.php` is unchanged: `$RequireSandbox` TRUE & `$RequireSandboxOnDocker` FALSE.
  - The README now carries the cleared wording, at lines 40 & 221, & its Docker command with `--cap-add SYS_ADMIN` & what is refused or unprotected without it at lines 166 & 169.
  - Each command v4.4.8 adds that reads an upload runs Blender through `sandboxCommand()` with the profile `blender`, which sets `RequireSandbox`, so it is refused where the sandbox cannot be built, in Docker too: ModelBlender's `convertModelsWithBlender()` & Preview's `previewOneModel()`. The manifest's version commands run Blender outside the sandbox, on nothing an upload holds, as NumPy's record says.
  - NCR-0018 is unchanged & open.
- **CLR-0002, no cookies, database, CDN, analytics or telemetry: re-confirmed for v4.4.8.**
  - No added line holds `setcookie`, `document.cookie`, `localStorage`, `sessionStorage`, `mysqli`, `PDO` or `sqlite`. The addresses it adds are the manifest's & the records' *Source* lines, & the parked MeshLab 2 pipeline's `ACTIVATE.md`. Blender, NumPy & Mesa come from the distribution's archive.
  - The Inspector's probe, in both interfaces: a visitor's upload & its picture by the new Preview button, a sign in, a signed in upload & its picture, & a sign out, in Chrome Headless Shell 158.0.8127.107 on route B's installation. 476 requests, every one to `http://localhost`. No cookie was set, & local & session storage & `document.cookie` stayed empty at every stage. The probe is registered nowhere, so that count is a reading.
- **The README & both instructions, read against both clearances.** NCR-0029's three claims are gone: the sandbox lines carry their conditions, "Nothing ever leaves it" is out, & the hardware names what HRConvert2 is developed & tested on, with the Docker image's two platforms. The README's promise of no cookies, database or analytics is within CLR-0002's cleared wording, & no line says what either clearance bars.
- **One line says more than CLR-0001's cleared wording.** README line 221 adds that each converter "sees only its own input and output". Each profile binds the conversion's own input & output, & no other user's file, & it also shows the converter the system's own folders, `/usr` among them, read only, as `engine.php` builds every profile. The line was v4.4.7's, which said "with no network at all" too, & v4.4.8 takes that out. Finding 3.
- **One security line the clearances do not cover says more than the product does.** README line 222: "Every model but an FBX is judged by a gate program for its format before the reader that converts it opens it". From v4.4.8 the README's 3D row, line 196, offers x3d, wrl & dxf, & ABOUT_THE_GATE at lines 162 to 165 & ModelBlender's own declaration say Blender reads x3d, wrl, dxf & fbx as each arrives, judged by no program. The line is v4.4.7's & true of it. The CHANGELOG's headline says the README claims only what is recorded. Finding 2.

## Traceability

- **Every file is accounted for.** Each of the 104 is in the CHANGELOG entry: the 52 packs under the five new strings, `HRC2-Functions.js` & `convertGui2.php` in both interfaces under the Preview button, the contract under its pins, & the seven files of `UNAPPROVED` under MeshLab 2's line & the headline. Each CHANGELOG line matches a change.
- **Stamps,** each the rule the notes name:
  - v4.4.8, rules 1 & 2: `convertCore.php`'s header & `$HRConvertVersion`, `versionInfo.php`, both `uiVersionInfo.php`, all 52 packs, the manifest's `$DependsVersion`, `app-engine-config.php`, `obj.php` & `gltf.php`, ModelBlender, Preview, `Shared/blender.php`, the parked ModelMeshLab2, `hrconvert2-test-e2e.py`, `hrconvert2-plant-faults.py`, & `hrconvert2-faults.txt`, which the notes' table leaves out.
  - Pins, rule 3: `$RequiredGuiVersion`, `$RequiredLanguageVersion`, & the contract's ModelBlender, Preview, `blender.php`, `obj.php` & `gltf.php`, & `$RequiredDependsVersion`, v4.4.6 to v4.4.8, which the notes' table leaves out. Finding 6.
  - `config.php`'s minimum & the template's `$ConfigVersion` stay v4.2.8: no required setting is added. `config-template.php` changes & keeps its header's v4.1.7, & the repository's `config.php` does not change, NCR-0022 item 2's kind.
  - `test_userkeys-cli.php` keeps canon's v5.1.0 & v5.1.1ur, rule 6, declared. The kernel v5.1.0, the Engine v5.1.2ur & the Authentication Core v5.1.1ur are unchanged.
- **The three documents** are present, & the brief, privately.
- **The reconciliation file** names the eight canon documents v4.4.8 changes, `DEVELOPMENT_NOTES.txt` among them, the suite & the tests' README, & v4.4.7's six DEVELOPMENT_NOTES entries. REL-HRConvert2-v4.4.7 finding 5 is corrected.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRConvert2` beside HRProprietary `main` at `5775f81`, HRCloud3 `32d0d3d`, HRProtect `4ea61b5` & ScanCore `d096c62`, gave **0 failures**. With HRConvert2's `master`, `3d22565`, in its place, it exited `1`: `FAIL HRConvert2/Documentation/CODING_CONVENTIONS.txt`. So the drift job fails on `master`'s copy & does not on the release's. HRConvert2's `CODING_CONVENTIONS.txt` is canon's at `5775f81`, blob `9f6a698`, byte for byte. NCR-0024 item 2 is corrected for HRConvert2. The UNRECON lines are HRCloud3's & HRProtect's, & not this release's.

`drift_check.py` is registered nowhere (NCR-0015), so this is a reading. No file of `Resources/Engine` or `Resources/Kernel` changes, so the Engine drifts from canon no further than v4.4.7, as the reconciliation file says.

## Embargo read

Read against the Owner's answer on open embargoes, given privately in the inspection chat:
- the status notes whole, the frozen Project notes, the approvals notes, the CHANGELOG entry & the reconciliation file's v4.4.8 section;
- every added line of the 104 files, every changed document among them, & the five new texts of each pack;
- the brief & the private notes;
- this record, HOLD-0005, NCR-0032, the dated notes & the register entries this pull request adds.

The status notes & the brief are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. The Inspector's reading of them, & of the text the release publishes, went to the Owner privately, in the inspection chat & in Town_Archive.

This record names no open embargo, & does not give their count.

## Diff read

**Read whole:** `Shared/blender.php`; ModelBlender's & Preview's `pipeline.php` & `pipelineConfig.php`; `gltf.php` & `obj.php`; the core's changes, the `blender` profile, the Preview operation & its registry entry, & `-v`'s line; the manifest's 3D Scenes; both records' Blender, Python 3.12, NumPy, Mesa & Bubblewrap sections; both interfaces' changes; the README, both instructions, ABOUT_THE_GATE, & what DEVELOPMENT_NOTES & ERROR_DESCRIPTIONS add. **Sampled:** the other documents, the tools' changes, & the parked MeshLab 2 pipeline, which nothing loads. No file starts with a BOM, & no added line ends in white space.

**What the gates cannot see, against AUD-0003's list:**
- *Convention 8.* Every new function over 35 lines returns a sanity check its caller reads: `convertModelsWithBlender()`, 101 lines, `previewModels()`, 85, `previewOneModel()`, 56, & `gateObjJudgeText()`, 43. `blenderPreviewProgram()` & `blenderConversionProgram()` are 78 & 35 lines of Python handed back as text.
- *Conventions 21 & 22.* Each argument handed Blender is escaped with `escapeshellarg()` & follows `--`, where Blender stops reading its own. Blender runs only through `sandboxCommand()` with its profile, & every program a pipeline hands it ends with status 1 on a Python error, so a failure is seen. Each path read comes from the work folder the pipeline made, or the copy the gate wrote.
- *Convention 11.* Every code change is in the CHANGELOG entry.
- *Convention 12 & the rest:* comments in sentences, & every new variable purged.

**A security reading,** with the brief:
- Blender reads only a copy of the upload, alone in a work folder of its own, & writes only into an empty one. A blend is refused before anything opens it, by the pipeline & by Blender's own program, & is never an input.
- Each new reader is behind the gate where a gate program exists for its format, & 3.15, 3.19 to 3.21, F28 & F33 to F35 hold the gates. x3d, wrl, dxf & fbx are read with no gate program, inside the sandbox, as ABOUT_THE_GATE says, & the README says otherwise: finding 2.
- The `blender` profile gives Blender's Python an empty `PYTHONPATH` & `PYTHONNOUSERSITE` 1, which the Python 3.12 approval's condition rests on. No tool names either variable, so none would see it taken out. Finding 7.
- **ABOUT_THE_GATE is inexact in two places.** Its program list still says 3ds.php & dae.php "judge nothing until a reader of either comes back", & that an fbx is read by Assimp, where from v4.4.8 Blender reads 3ds, judged by 3ds.php, & fbx, as lines 162 to 165 of the same document say. Finding 4.

## Open items

- **NCR-0029:** its three corrections are in v4.4.8, & step 9 under the new rule shows the README & both instructions no longer make the three claims. It also found the README's gate line, outside the three: finding 2. The closure is the Quality Manager's. Dated note.
- **NCR-0024:** item 2 is corrected for HRConvert2. Dated note.
- **REL-HRConvert2-v4.4.7's findings v4.4.8 claims:** 2, the proxy that holds an upload, is corrected in ABOUT_AUTHENTICATION, ERROR_DESCRIPTIONS & INSTALLATION_INSTRUCTIONS; 3, `{version}` & F19's `Needs`, is corrected, & F19 was caught here; 5, the reconciliation file, is corrected; 6, Part 14's two checks, is corrected, & K1 shows it.
- **NCR-0010:** v4.4.8's four changed tools were registered by #77 with the delivery, & each is calibrated here. Dated note.
- **NCR-0011:** the egress test was not run. Stays open. Dated note.
- **NCR-0016:** item 3's kind, in the Python 3.12 approval. See *3D Scenes*. Dated note.
- **NCR-0021:** the three corrections are seen working again. Dated note.
- **NCR-0022:** item 3, the stand-in for Python 3.14, recurs, finding 5, & item 2's kind recurs in the template. Dated note.
- **NCR-0031:** the notes record no design freeze for the candidates tested on 12/18, & v4.4.8 was stamped from partial 1, that day. The freeze for the final round was given in advance, as SOP-004 allows. Dated note.
- **NCR-0014:** unchanged & open. v4.4.8's new check gives the password by the user's own path, not the administrator's.
- **NCR-0018, NCR-0026, NCR-0027 & NCR-0030:** v4.4.8 changes nothing they name. The release gate & the Docker workflow are unchanged, & read the release pull request & the tag when they come.
- **CAPA-0001:** F12, F13 & F14 were caught again on v4.4.8. Dated note.
- **CAPA-0002:** v4.4.8's new promises have checks but one. Finding 7. Dated note.
- **New, [NCR-0032](../NCR/NCR-0032.md):** how findings 1 & 2 reached the inspection.
- **Holds:** none was open. HOLD-0005 is new.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **The documented 3D Scenes install leaves NumPy out where python3-numpy is not installed, & says it is present.** On Ubuntu 24.04.5 without it, `--setup --install-depends --subsystem="3D Scenes"` printed `NumPy present`, & `--update-depends` `NumPy upgraded`, & neither installed it. Blender then reads, writes & draws no glb, gltf or fbx, with 9102 & 9208. NumPy's version command exits `0` when its import fails, so the Dependency Core takes it as present & `unknown-version`, & leaves it. INSTALLATION_INSTRUCTIONS, DEVELOPMENT_NOTES & NumPy's record, 3c, say the command installs it, 9102 says a missing NumPy reads `absent`, & 9102's & 9208's remedy is the same command. The notes saw the probe & left it for v4.4.9, & the Evidence's host had python3-numpy. The refusals are safe, & the Model pipeline still takes the four pairs it shares, as the CHANGELOG says. See *3D Scenes*. | Major | Yes, HOLD-0005 |
| 2 | **The README says every model but an FBX is judged by a gate program, & from v4.4.8 x3d, wrl & dxf are judged by none.** Line 222, in its security section. Line 196 now offers x3d, wrl & dxf, & ABOUT_THE_GATE & ModelBlender's declaration say Blender reads them, & fbx, as they arrive. An installation that adds them as INSTALLATION_INSTRUCTIONS says reads them with no gate program, inside the sandbox, which `RequireSandbox` keeps. The CHANGELOG's headline says the README claims only what is recorded. | Major | Yes, HOLD-0005 |
| 3 | **The README's sandbox line says more than CLR-0001's cleared wording.** Line 221 adds that each converter "sees only its own input and output". Each profile binds the conversion's own input & output & no other user's file, & also shows the converter the system's own folders, read only, so the words hold for what a user uploads & not as written. Step 9 records any line on a clearance's subject that says more than its cleared wording. Take it out, or have it cleared. | Minor | No |
| 4 | **ABOUT_THE_GATE's program list is inexact.** It says 3ds.php & dae.php judge nothing until a reader of either comes back, & that fbx is read by Assimp, where Blender reads 3ds, judged by 3ds.php, & fbx from v4.4.8, as the same document says at lines 162 to 165. | Minor | No |
| 5 | **Two results differ from the Evidence, or rest on a stand-in, for this workspace.** T-HRCONVERT2-011 Part 2 gave 7 of 7 where the Evidence has 8 of 8, because check 2.6 restarts a listener systemd runs, & this workspace runs no systemd. With `--restart`, 8 of 8. Python 3.14 is the Inspector's stand-in, so the checks that run trimesh are readings. Systemic: NCR-0022 item 3. | Minor | No |
| 6 | **The notes are incomplete in four places.** They do not say how many sessions built v4.4.8, which WI-002 asks of every Evidence section. They name the browser & its build & not its mode, which SOP-005 asks for, as REL-HRConvert2-v4.4.7 finding 4 found. Their stamps table leaves out `hrconvert2-faults.txt`'s v4.4.8 & the pin `$RequiredDependsVersion`, v4.4.6 to v4.4.8. They give their state as of 9:05 AM, & their commit is dated 8:59 AM. None hides a defect, & the Inspector's runs stand in for each. | Minor | No |
| 7 | **A promise of the product's, & one of 010's checks, have no sound check.** No tool holds the `blender` profile's empty `PYTHONPATH` & `PYTHONNOUSERSITE`, which the CHANGELOG & the Python 3.12 approval name. And 010's check 2.2 fails a sound installation with accounts off, which sends no Cross-Origin-Opener-Policy by design: 30 of 31 on the v4.4.7 tag. Add a check of the profile's environment, & have 2.2 follow `--Enable Authentication--`. CAPA-0002's kind. | Minor | No |

## Decision

**HOLD, [HOLD-0005](../HOLDS/HOLD-0005.md).** Otherwise the delivery is what its notes say it is.
- `f3716ed`'s tree is `9c6b9fb`, & against `3329059` it changes the 104 files its notes name.
- Every gate gives the Evidence's result, & every suite passes, ten rounds, 174 runs, on the release tree.
- **Blender works as documented once NumPy is there:** every pair & picture Part 3 holds, a blend refused, each gate before Blender, & Blender's programs inside the `blender` profile. Without NumPy it refuses what it should, & says why.
- 010, 013, 014 & 016's v4.4.8 copies are calibrated here, each with its limits recorded.
- **Step 8.** An installation of the v4.4.7 tag with settings, accounts & data became the release by the drop in test, by hand & by its own `-u` on `'latest'`, & kept its settings, accounts & data.
- CLR-0001 & CLR-0002 are re-confirmed. NCR-0029's three claims are gone, & NCR-0024's item 2 & REL-HRConvert2-v4.4.7 findings 2, 3, 5 & 6 are corrected.

It is held for findings 1 & 2. Each is Major by SOP-003: the documented install leaves NumPy out & reports it present, two documents, NumPy's records & two error descriptions mislead an administrator about it, & the README misleads its reader about the gate. Neither exposes a user's data. HOLD-0005 says exactly what releases each, by correction, or by concession, which is the Owner's alone.

Findings 3 to 7 are minor, & none blocks: none is a defect in what v4.4.8 does to a user's file, & each says why. Finding 5 is systemic & goes to NCR-0022, & finding 7 to CAPA-0002. Findings 3, 4, 6 & 7 are the product team's to correct, & finding 6's mode recurs from v4.4.7. NCR-0032 records how findings 1 & 2 reached the inspection.

The tag waits for HOLD-0005's release & the Owner's acceptance in the release pull request. The commit pushed should have tree `9c6b9fb` if nothing changes, & a correction gives a new tree, which its re-inspection names. TR-HRConvert2's entries take that commit.

## Re-inspection, 2026-12-19

By `INSPECTION_PROMPT.md`'s *Re-inspection*, in the same chat, from 9:54 PM EST. The Owner chose at 9:29 PM to correct HOLD-0005's item 2 by its documents & to release item 1 by concession. His hand-off gives the answer on open embargoes the first inspection asked for.

**The concession, item 1.** On Purple_Team's `main`, HOLD-0005's *Release* section carries the Owner's concession for the NumPy install, written by the Quality Manager in `ac69172` & given by the Owner's merge of #79, `38a3206`, at 9:51 PM. Finding 1 stands, & v4.4.9 corrects it, as the concession says.

**The tree.** `hrconvert2/v4.4.8-final` & `hrconvert2/v4.4.8-c5` name candidate 5, `cf78f6028b24b5dfe4e32fbe7c80de2f40ea0839`, git tree `e91b481c37a86afcd52a7ce1c9924a7c2535e77c`, whose parent is `f3716ed`. Against `f3716ed` it changes `README.md` & `Documentation/ABOUT_THE_GATE.txt` alone: 9 lines added & 7 removed, no mode & nothing else. No line of the CHANGELOG changes. Against the base it changes the same 104 paths. Its `git -c tar.umask=022 archive`, SHA-256 `aa33657524e16c26cda1cc3c20a1b88bce9b5d95da3437dbb0f1eaad54c51f82`, holds 924 files, 637 mode 644 & 287 mode 755, & nothing group or other writable.

**Item 2, & findings 3 & 4: corrected.**
- **README line 222** says every model but an fbx, an x3d, a wrl or a dxf is judged by a gate program for its format before the reader that converts it opens it, & that from v4.4.8 Blender reads those four with no gate program, inside the sandbox. That is what the pipelines declare: the Model pipeline's `$PipelineGates` names a program for each input but fbx, & ModelBlender's & Preview's for each but x3d, wrl, dxf & fbx. Together their inputs are the eleven the README's 3D row offers. ABOUT_THE_GATE says the same at lines 160 to 165. HOLD-0005's item 2 is met.
- **README line 221** carries CLR-0001's cleared wording, word for word as the promise table's line 40, with "and" for "&". Each converter's view is no longer claimed. Finding 3 is corrected.
- **ABOUT_THE_GATE's program list** is exact: the Model pipeline names five programs, Blender reads 3ds for ModelBlender & Preview, judged by 3ds.php, dae.php judges nothing, & fbx is read by the Model pipeline's Assimp & by Blender, with x3d, wrl & dxf, which no program names. Finding 4 is corrected.

**The documents' checker,** T-HRPROPRIETARY-003, blob `f9551c1`, inside `contained.sh` on the new tree: `Checking 74 plain text & 11 markdown documents`, `Every check passed.`, exit `0`. No code, tool or record changed, so nothing else was run again & no tool is calibrated again.

**Step 9, again.**
- **CLR-0001 & CLR-0002** stay re-confirmed: their lines in the README & both instructions are unchanged but line 221, which now is CLR-0001's cleared wording. No line says more than either cleared wording, or what either bars.
- **The README's security section, read line by line against the product's own documents.** Each line is borne out by a document, the sandbox & the gate as above, the archives by ABOUT_PIPELINE_COMPONENTS & DEVELOPMENT_NOTES, a stream's address by ABOUT_NETWORK_ISOLATION, a fetched file by the CHANGELOG, the accounts & the install secret by ABOUT_AUTHENTICATION, updates by ABOUT_COMMAND_LINE_ARGUMENTS, & reports by the Security Policy, **but one.**
- **The supply chain line,** line 223: "Every dependency is declared in one manifest with minimum and maximum versions." The manifest is two halves, the Engine's `Resources/Engine/depends.php` & HRConvert2's `Resources/Contract/depends.php`, which declare 73 dependencies. 43 give a minimum version & 30 leave it empty, which ABOUT_DEPENDENCIES line 78 says means any version will do. Six give a maximum, all HRConvert2's: Python 3.14, trimesh, Blender, Python 3.12, Dasel & yq. Its line 89 calls the maximum optional. The line is older than v4.4.8: HRConvert2's half gave four of its 45 a maximum in v4.4.7. The first inspection read this section for the gate & the sandbox, & did not hold this line to the manifest. The reading this re-inspection asks for finds it. Finding 8.

**The embargo read,** of the changed lines alone, against the Owner's answers on open embargoes, given privately. They describe none, & neither does anything this pull request adds. The Inspector's reading went to the Owner privately, in the inspection chat & in Town_Archive. This record names no open embargo, & does not give their count.

**Findings of the re-inspection:**

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 8 | **The README says every dependency is declared with minimum & maximum versions, & the manifest gives six of its 73 a maximum & 43 a minimum.** Line 223, in the security section, *An audited supply chain*. ABOUT_DEPENDENCIES calls the maximum optional, & an empty minimum any version. It is the README misleading its reader about a control, the kind of HOLD-0005's item 2, in the same section. v4.4.8's CHANGELOG headline says the README & instructions claim only what is recorded, & its notes say the headline holds of candidate 5. The line was in v4.4.7 too. | Major | Yes, HOLD-0006 |

Findings 1 to 7 stand as written. Item 1 is conceded, & findings 2, 3 & 4 are corrected. [NCR-0032](../NCR/NCR-0032.md) item 3 covers how finding 8 reached here: a dated note records it.

**Decision.** HOLD-0005's own grounds are met, & its status is the Quality Manager's. Finding 8 is Major by SOP-003, as item 2 was, & is a release claim that does not hold, so v4.4.8 is held again, by [HOLD-0006](../HOLDS/HOLD-0006.md), which says exactly what releases it. Its correction is one line of a document. The commit pushed should have the tree a re-inspection names, `e91b481` if the Owner concedes finding 8 & nothing else changes.

**Result:** HOLD, [HOLD-0006](../HOLDS/HOLD-0006.md), on re-inspection of candidate 5, Town_Archive's `cf78f60`, git tree `e91b481`

## Re-inspection of candidate 6, 2026-12-19

By HOLD-0006's *What releases it*, in the same chat, from 10:14 PM EST, at the Owner's word that candidate 6 is marked for it.

**Finding 8's counts, corrected before this pull request merged.** The first re-inspection counted HRConvert2's half of the manifest alone, & counted the `MinimumVersion` field where 11 of its 49 leave it empty. Finding 8, HOLD-0006, NCR-0032's note & the CHANGELOG line now give the whole manifest: 73 dependencies, 43 with a minimum & six with a maximum. The finding stands as it was: the line said more than the manifest.

**The tree.** `hrconvert2/v4.4.8-final` & `hrconvert2/v4.4.8-c6` name candidate 6, `142f19e29f3b8a01c5aa330266a6ac80b2be9808`, git tree `375616c50e3d04cfbed7f8081cce0754cc41f75f`, whose parent is candidate 5, `cf78f60`. Against it, it changes one line of `README.md` & nothing else, no mode & no CHANGELOG line. Against the base it changes the same 104 paths. Its `git -c tar.umask=022 archive`, SHA-256 `d0b0fe5469cbf721711812c76238ce3b3d0b65271e6d0191c69d09befd2bde60`, holds 924 files, 637 mode 644 & 287 mode 755, & nothing group or other writable.

**Finding 8: corrected.** README line 223 says every dependency is declared in one manifest, "many with a minimum version and some with a maximum". The manifest's two halves declare 73, 43 with a minimum & six with a maximum, as ABOUT_DEPENDENCIES lines 51 to 78 & 89 describe them. The line says of the manifest only what the manifest & ABOUT_DEPENDENCIES say, & the CHANGELOG's headline holds of it. HOLD-0006 is met.

**The documents' checker,** T-HRPROPRIETARY-003, blob `f9551c1`, inside `contained.sh` on the new tree: `Checking 74 plain text & 11 markdown documents`, `Every check passed.`, exit `0`. No code, tool or record changed, so nothing else was run again & no tool is calibrated again.

**Step 9's read of the security section, again.** Line 223 was read whole against the product's own documents. Its manifest is as above. An approval record ships beside every pipeline, the two parked in `UNAPPROVED` included. Each approval in them expires on a 1 January, so every dependency comes up for audit together, as ABOUT_DEPENDENCIES' *The Approval Record* says. The 83 given in December 2026 expire on 01/01/2028, by [MN-0006](../../MEETINGS/MN-0006.md)'s ruling 2, & their OFFPOLICY lines wait on WO-0008, as above. Each of the four builds it names is pinned in its build script, 7-Zip by checksum & the others by commit. The section's other lines are byte for byte candidate 5's, which the first re-inspection read line by line. Each line is borne out. CLR-0001 & CLR-0002 stay re-confirmed: no line about either changed.

**The embargo read,** of the changed line, against the Owner's answers on open embargoes, given privately. It describes none, & neither does anything this pull request adds. The reading went to the Owner privately, in the inspection chat & in Town_Archive. This record names no open embargo, & does not give their count.

**Decision.** PASS.
- **Every Major finding is answered.** Finding 1 is released by the Owner's concession in HOLD-0005, & v4.4.9 corrects it. Findings 2 & 8 are corrected. HOLD-0005 is released, & HOLD-0006 is met. Its status is the Quality Manager's to set, before the release pull request.
- **Findings 3 & 4 are corrected.** Findings 5 to 7 are minor, & stand with the reasons given: none is a defect in what v4.4.8 does to a user's file. Finding 5 is NCR-0022's, finding 7 CAPA-0002's, & findings 6 & 7 are the product team's, listed for v4.4.9 in its notes.
- **Everything else stands** as the first inspection recorded it: every gate, every suite, the four tools calibrated, the upgrade from the v4.4.7 tag by three routes, & both clearances. Candidate 6 differs from the tree they ran on, `9c6b9fb`, in two documents alone, the README & ABOUT_THE_GATE.

What follows is SOP-005's, from the release pull request on. Its one commit should have tree `375616c`. Candidate 6 changes no tool, so each blob TR-HRConvert2 names for the four is the blob pushed.

**Result:** PASS, on re-inspection of candidate 6, Town_Archive's `142f19e`, git tree `375616c`
