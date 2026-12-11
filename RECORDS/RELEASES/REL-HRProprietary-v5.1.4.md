# REL-HRProprietary-v5.1.4

**ID:** REL-HRProprietary-v5.1.4
**Product:** HRProprietary (canon Engine kit) v5.1.4: WO-0003's dependency approval renewals, batches A to D
**Engine:** v5.1.2, canon, stamped plainly. No Engine component changed, so none takes v5.1.4.
**Result:** HOLD, [HOLD-0002](../HOLDS/HOLD-0002.md)
**Inspected:** 2026-12-10
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
**Built by:** Claude Opus 5.5 at maximum effort, in the dependency approval chat, one session, compacted once before Batch D, from the status notes
**Scope:** Patch: 28 records changed over the base, & the archive holds those 28. Steps 1 to 8, the hand-off's four WO-0003 checks, & every suite on both assemblies & on an installation upgraded from tag v5.1.1.
**Linked:** [HOLD-0002](../HOLDS/HOLD-0002.md), [NCR-0016](../NCR/NCR-0016.md), [NCR-0017](../NCR/NCR-0017.md), [WO-0003](../../WORK_ORDERS/WO-0003_APPROVAL_RENEWAL_2027.md), R-001, [HOLD-0001](../HOLDS/HOLD-0001.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0012](../NCR/NCR-0012.md), [NCR-0013](../NCR/NCR-0013.md), [NCR-0015](../NCR/NCR-0015.md)

## Received

- `HRProprietary-dropin-WO0003-ABCD-v5.1.4.tar`, SHA-256 `eb3d66b7b05b2fc72df65a91161800dca2cee3d4c9705d43ced95c8eb661d579`. 28 files, every one a `DEPENDENCY_APPROVALS.txt`, mode 644, dated 2026-12-10 at 00:20 & 00:49. No link, & nothing group or other writable.
- The status notes, `HRPROPRIETARY_V514_STATUS.md`, SHA-256 `c32498756d9e6ed9a88907cb102e241e6458577efc62cd331d98437b8d2ba075` as received, with Evidence. They mark every renewal as proposed & carry no approval line.
- The Owner's approval. It was given in this inspection's chat, & at the Owner's direction the Inspector entered it into the notes word for word, which makes their SHA-256 `0d8c512f6ce7ffdd998dad9fa2420e06e30c1564117403904172d35dadc0435c`: *Canon v5.1.4 approved for release and tag as HRProprietary v5.1.4 by Justin Grimes (zelon88) on 12/10 @ 1:22pm. I have reviewed the findings from the dependency audit contained within and approve them within their respective scope for the specified duration.* It names no batch. Finding 1.
- The CHANGELOG entry & canon's reconciliation note, **given as lines to paste in the notes rather than in the archive**. The README's history & upgrade lines are described rather than given in their final form. Finding 2.
- The stamps: rule 1's next PATCH. Under rule 2 no Engine component changed & no pin moves. Each record keeps v5.1.0 in its header, which is the approvals tool's version. The tool writes it into every record & puts it back on a refresh.
- The tools: TR-HRProprietary's 29 entries, every one CALIBRATED on 2026-12-10 & expiring 2027-01-01. None is PENDING, so none needed calibrating here. The Evidence also rests on a splice script & a profile-removal harness, which the notes say are registered nowhere. That evidence does not count.
- The hand-off:
  - Base: `main` at `1d5903a`, which is v5.1.3.
  - The Owner's list of open embargoes was given privately. No public record may identify any embargo on it, this one & the drop-in's records included, & every approval record is to be read for that.
  - Check WO-0003's batches four ways: `--check` & `--states`; each renewal's version, expiry & agreement across records; the planted expiry test; & the Owner's approval of each batch, by name.
  - A tag is planned, so step 8 applies.
  - Evidence counts only from TR-HRProprietary's tools, named by register ID. Fix nothing.
- The base. The hand-off names `1d5903a`. The notes, written before v5.1.2 & v5.1.3 were pushed, name `6235cad` & drop-in 46. None of the 28 records changed between those two commits. Both bases were built with `git -c tar.umask=022 archive`. Replayed over `1d5903a`, the drop-in changes exactly its 28 files & nothing else, & over `6235cad` it gives the same 28 files, byte for byte.

## WO-0003, as the hand-off asks

### 1. `--check` & `--states` on the release tree

T-HRPROPRIETARY-005, run by its registered command inside T-HRPROPRIETARY-008 on assemblies made by T-HRPROPRIETARY-010, on 2026-12-10.

| | Example | Starter |
| :--- | :--- | :--- |
| `--check`, base | 93, every one UNAUDITED | 51, every one UNAUDITED |
| `--check`, release | 132: 64 UNAUDITED & 68 OFFPOLICY | 67: 37 UNAUDITED & 30 OFFPOLICY |
| `--states`, release | 136 sections: 72 current, 64 never audited, none lapsed, none invalid | The same 136 states |

Batches A to D on the release tree:

- **Lapsed:** none today.
- **Invalid:** none.
- **Never audited:** one, Genisoimage in the Archiver's record. The release clears the other 29 of the 30 never-audited sections the v5.1.2 re-inspection listed in these batches.
- **Left to lapse on 2027-01-02:** MeshLab & PyMeshLab in the Model record, & Genisoimage & Syslinux Utils in the Archive record. Finding 3.
- **OFFPOLICY:** every 01/01/2028 renewal, 68 sections on the Example & 30 on the Starter. The tool holds an approval given in 2026 to 01/01/2027, as ABOUT_DEPENDENCIES.txt step 5c says, while WO-0003 asks for 01/01/2028. Each state stays current, & the Engine reads only Status & Expires on, so nothing is refused. Finding 4.

### 2. Each renewal

The section texts were compared byte for byte, section by section, against every other record & against the base. In all 28 records, only the 69 renewed sections differ from the base. Each renewed dependency reads the same in every record that names it. Every facts block, every field label & every other section is the base's, byte for byte.

| Batch | Dependency | Records | What the approval names | Deployed version named | Expires | One answer |
| :---: | :--- | ---: | :--- | :--- | :--- | :---: |
| A | Bubblewrap | 27 | 0.8 or later, as the Engine builds sandboxes at v5.1.1 | Debian 12's, 0.8.0-2+deb12u1. Not Ubuntu 24.04's | 01/01/2028 | ✓ |
| A | ClamAV | 2 | 1.4 or later, clamscan under its profile | Ubuntu's, 1.5.4. Not Debian 12's | 01/01/2028 | ✓ |
| A | ScanCore | 2 | v2.0.0 as bundled | v2.0.0 | 01/01/2028 | ✓ |
| B | Assimp | 1 | HRConvert2's own build of 6.0.6, as its script pins it | 6.0.6, by its pinned commit | 01/01/2028 | ✓ |
| B | PyMeshLab | 1 | HRConvert2's own build from its fork's release, pinned by SHA-256 | By its pinned hash. No version number | 01/01/2027 | ✓ |
| B | NumPy 3.14 | 1 | Whatever PyPI serves at install, unpinned | 2.5.4 on 12/10/2026 | 01/01/2028 | ✓ |
| B | Python 3.14 | 1 | The newest 3.14 at install, 3.14.10 or later | 3.14.10 | 01/01/2028 | ✓ |
| B | pip 3.14 | 1 | The newest at install, 26.2 or later | Not named beyond the floor | 01/01/2028 | ✓ |
| B | OpenSCAD | 1 | 2021.01 from the distribution | 2021.01 | 01/01/2028 | ✓ |
| B | MeshLab | 1 | Not renewed | | 01/01/2027 | |
| C | FFMPEG | 5 | HRConvert2's own build of release/6.1 at its pinned commit | By its pinned commit | 01/01/2028 | ✓ |
| C | ImageMagick | 4 | HRConvert2's own build of 7.1.2-36 | 7.1.2-36 | 01/01/2028 | ✓ |
| C | Inkscape | 1 | 1.2 or later from the distribution | 1.2.2 on both, & each package's fix | 01/01/2028 | ✓ |
| C | LibreOffice | 2 | No version. Headless, under its profile | Ubuntu 24.04's 24.2.7 & Debian 12's 7.4.7 | 01/01/2028 | ✓ |
| C | Calibre | 1 | HRConvert2's own copy of 9.13.0, pinned by SHA-256 | 9.13.0 | 01/01/2028 | ✓ |
| C | Tesseract | 1 | 4.0 or later from the distribution | 5.3.4 & 5.3.0 | 01/01/2028 | ✓ |
| C | Poppler Utils | 2 | 20.09 or later from the distribution | 24.02.0 & 22.12.0 | 01/01/2028 | ✓ |
| C | Dia | 1 | 0.97 or later from the distribution | Both platforms' snapshots | 01/01/2028 | ✓ |
| D | 7-Zip | 4 | HRConvert2's own build of 26.06, or a distribution's 7-Zip at 26.02 or later | 26.06, & Debian 12's p7zip-full 16.02+really26.02 | 01/01/2028 | ✓ |
| D | RAR | 3 | 5.0 or later, installed by hand, writing only | None can be: each host keeps what it was given. 7.00, 7.01 & 7.23 are named | 01/01/2028 | ✓ |
| D | Tar | 3 | The host's GNU tar, 1.30 or later | Both platforms' | 01/01/2028 | ✓ |
| D | Zip | 3 | 3.0 or later from the distribution, writing only | Both platforms' zip & unzip | 01/01/2028 | ✓ |
| D | PHP Zip | 2 | The platform's PHP zip extension & libzip | Both platforms'. Not the Docker image's PHP 8.5 build | 01/01/2028 | ✓ |
| D | Genisoimage | 2 | Not renewed | | 01/01/2027 in Archive. Never audited in Archiver | ✗ |
| D | Syslinux Utils | 1 | Not renewed | | 01/01/2027 | |

- **Expiry:** all 21 renewals to 2028 expire on 01/01/2028. PyMeshLab's expires on 01/01/2027, as the notes say.
- **One answer:** each of the 22 renewed dependencies gives one answer in every record that names it. Genisoimage's two records differ, & neither says why. Finding 9.
- **The exact deployed version:**
  - Eight approvals name it: ScanCore, Assimp, PyMeshLab, OpenSCAD, FFMPEG, ImageMagick, Calibre & 7-Zip's own build.
  - Fourteen approve a floor or the platform's package, & their answers name what each platform carries today.
  - Four leave today's version unnamed: Bubblewrap's on Ubuntu 24.04, ClamAV's on Debian 12, pip's, & PHP Zip's in the Docker image.
  - Finding 7.

### 3. The planted expiry test

The plant: in a scratch copy of the release tree, Bubblewrap's Expires on in the Archive record & LibreOffice's in the Document record were each set to 12/31/2026, & the copy was assembled by T-HRPROPRIETARY-010. The clock was moved with libfaketime 0.9.10, with TZ set to America/New_York, & PHP's zone was UTC, as php.ini set it. The Engine's `-v` ran on the Example, installed inside T-HRPROPRIETARY-009 the way test_starter installs the Starter.

| Tree | Local time | `--check`, Example | `--check`, Starter | `--states` | The Engine's `-v`, Example |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Planted | 12/31 18:59:55 | 132. Both OFFPOLICY only | 67. Bubblewrap OFFPOLICY only | Both current | 72 of 136 current |
| Planted | 12/31 19:00:05 | 132 | 67 | Both current | 70 of 136. `Archive LAPSED, Bubblewrap` & `Document LAPSED, LibreOffice` |
| Planted | 01/01 00:00:05 | 134. Both EXPIRED | 68. Bubblewrap EXPIRED. LibreOffice not seen | Both lapsed | 70 of 136, both LAPSED |
| As released | 01/01 00:00:05 | 132 | 67 | Current | 72 of 136 |
| As released | 01/02 00:00:05 | 136. EXPIRED for MeshLab, PyMeshLab, Genisoimage & Syslinux Utils | 67. None of the four | The four lapsed | 68 of 136 from 01/01 19:00:05, with `3D Model LAPSED, MeshLab & PyMeshLab` & `Archive LAPSED, Genisoimage & Syslinux Utils` |

On the Example, both `--check` & `-v` report the planted approval lapsed on January 1st, as WO-0003 asks. Two limits came with it:
- The Engine judges the day in PHP's zone & the tool in the host's. On a New York host, the Engine lapses an approval at 19:00 on the day it expires, & the tool five hours later. [NCR-0017](../NCR/NCR-0017.md).
- The Starter's `--check` judges only what its manifest declares, which is 24 of the records' 68 dependencies, & only Bubblewrap & Tar of the 25 in batches A to D. So it missed the planted LibreOffice lapse, & the four lapses of 01/02. The Starter's `-v` has no approvals section, since it accepts no pipeline. Finding 6.

### 4. The Owner's approval, by batch

The notes as received show no approval of any batch. The Owner's approval, now in the notes, names no batch. It approves "the findings from the dependency audit … within their respective scope". The notes leave twelve decisions to the Owner, & the approval answers none of them by name. Three of them change what is approved:
- Decision 8: Genisoimage & Syslinux Utils lapse, or are bridged.
- Decision 9: 7-Zip from Debian 12's `p7zip-full` package, which the Owner's own condition of 11/02 ruled out by name.
- Decision 10: a RAR licence for every server that keeps RAR, which spends money.

Approving or renewing a dependency is the Owner's alone (Quality Manual, section 7), & WO-0003 has the Owner approve each batch before it is pushed. This is a finding, as the hand-off directs, & ground 1 of HOLD-0002, as the same gap was ground 2 of HOLD-0001.

## Gates, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, on assemblies T-HRPROPRIETARY-010 made from the release tree & from `1d5903a`. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0-1ubuntu0.3. Every gate's output on the release matched the base's line for line, but for the folder each names, except T-HRPROPRIETARY-005's.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py`, Example & Starter | Every check passed, both | Not reported | n/a |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, Example & Starter | Every check passed, both | Not reported | n/a |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php`, Example & Starter | Every check passed, both | Not reported | n/a |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Example | Every check passed | Not reported | n/a |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Starter | 38 findings, the base's names & line numbers | Not reported | n/a |
| T-HRPROPRIETARY-005 `--check`, Starter | 67, from the base's 51 | 67, from 51, as "canon" | ✓ |
| T-HRPROPRIETARY-005 `--check`, Example | 132, from the base's 93 | Not reported. The notes give 129 from 90 on an HRConvert2 copy made with an unregistered splice script | n/a |
| T-HRPROPRIETARY-005 `--states` | As in WO-0003 check 1 | The same counts | ✓ |

## Suites, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, with test_starter inside T-HRPROPRIETARY-009. Every suite loads T-HRPROPRIETARY-007. The third column is the installation upgraded from v5.1.1 under step 8, below.

| Suite | Example / Starter | Upgraded installation | Result | Matches Evidence |
| :--- | ---: | ---: | :--- | :---: |
| T-HRPROPRIETARY-011 test_events | 440 | 440 | Pass | Not run by the team |
| T-HRPROPRIETARY-012 test_events_load | 27 | 27 | Pass | Not run by the team |
| T-HRPROPRIETARY-013 test_events_engine | 17 | 17 | Pass | Not run by the team |
| T-HRPROPRIETARY-014 test_kernel | 170. 172 with v4.3.1, `5e3ebc6`, named | 170 & 172 | Pass | Not run by the team |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | 11 | Pass | Not run by the team |
| T-HRPROPRIETARY-016 test_install | 72 | 72 | Pass | Not run by the team |
| T-HRPROPRIETARY-017 test_schedule | 201 | 201 | Pass | Not run by the team |
| T-HRPROPRIETARY-018 test_quarantine | 176 | 176 | Pass | Not run by the team |
| T-HRPROPRIETARY-020 test_identity | 50 / 50 | 50 | Pass | Not run by the team |
| T-HRPROPRIETARY-021 test_depends | 97 / 94 | 97 | Pass | Not run by the team |
| T-HRPROPRIETARY-022 test_approvals | 102 / 102 | 102 | Pass | ✓, 102 |
| T-HRPROPRIETARY-023 test_gate | 149 / 149 | 149 | Pass | Not run by the team |
| T-HRPROPRIETARY-024 test_contract | 34 / 34 | 34 | Pass | Not run by the team |
| T-HRPROPRIETARY-025 test_pages | 54 / 54 | 54 | Pass | Not run by the team |
| T-HRPROPRIETARY-026 test_storage | 237 / 237 | 237 | Pass | Not run by the team |
| T-HRPROPRIETARY-027 test_encryption | 94 / 94 | 94 | Pass | Not run by the team |
| T-HRPROPRIETARY-028 test_userkeys | 65 / 65 | 65 | Pass | Not run by the team |
| T-HRPROPRIETARY-029 test_limits | 31 / 31 | 31 | Pass | Not run by the team |
| T-HRPROPRIETARY-019 test_starter | 36 | Not applicable | Pass | Not run by the team |

On the base, every suite gave the same counts, & every output matched line for line. The team ran test_approvals alone & named the rest as not run, because only records changed. SOP-005 allows less than the full suite only in an emergency. Finding 11.

## Tag-to-tag upgrade, step 8

The Owner plans a tag. No installation updates from HRProprietary's own tags: the kit's Example updates from HRConvert2's repository, & the Starter names no update source. So the Inspector made the nearest installation.

1. **v5.1.1 installed.** The kit at tag v5.1.1, `6235cad`, was assembled as the Example by its own T-HRPROPRIETARY-010, & installed inside T-HRPROPRIETARY-009 with `--config --repair` & `-fp`. Its `-v` reported Engine 5.1.1 & 43 of 136 approvals current.
2. **Settings & data given.** Four settings were changed in its `config.php`: `$EnableAutoUpdates`, `$ApplicationTitle`, `$RequireCurrentDependencyApprovals` & `$UpdateConnectionTimeout`. Two accounts were added, & one of them was made an administrator & the other disabled.
3. **Upgraded on 'latest'.** The installation ran its own `-u`, on `'latest'`. The network was the one thing replaced: a curl stand-in of the Inspector's answered `'latest'` with v5.1.4 & served the release as a product would publish it. That package was the release's assembled Example with the default `config.php` its own `--config --repair` writes, packed as GitHub packs a tag, with one top folder & modes through umask 002. SHA-256 `cdf7ccd548e5cc25cff8f0b9e99c7689bdb1069a24e26bf54f15c71c159a2df7`.
4. **What v5.1.1's updater did:** downloaded, merged, swapped & validated. It reported `Updated to v5.1.4` & `4 configuration setting(s) were carried over`, & kept the previous installation in `Last-Installed-Version`.
5. **Settings survived.** All four settings kept their values.
6. **Data survived.** `--account --list` was the same, line for line. No file in the data location was lost. Two log files grew, & every earlier byte of each was kept. Nothing else changed.
7. **The upgraded installation is the release.** Its tree is the release package's, byte for byte, except `config.php`'s four carried settings. Its 30 records are the release's. Its `-v` reports Engine 5.1.2 & 72 of 136 current, & matches a fresh install of the release with the same settings, line for line. Both, & v5.1.1 before the upgrade, report the same 25 failed checks: converters this workspace lacks, the kit's missing interface folders & no Apache.
8. **Every gate & suite passes from it.** The suites refuse a tree they can write, so they ran from a copy of the upgraded installation inside T-HRPROPRIETARY-008. Every gate & suite passed with the release's counts, as the table above shows.

The suites are registered, & their passes count. The upgrade's route rests on the Inspector's curl stand-in, which is registered nowhere, so under the hand-off the route is the Inspector's reading. SOP-005's field test, on a real installation, remains open to the Owner. Finding 16.

## Traceability

- **All 28 files are covered by the entry.** Its line names 28 records, & no other file differs from `1d5903a`.
- **The CHANGELOG lines against the change:**
  - "renewed to 01/01/2028" & "28 records" match.
  - "PyMeshLab ... through 01/01/2027 only" & "not renewed" match.
  - "No code changed" matches.
  - "Answers ... that the code or upstream contradicted are replaced" does not. Every answer in the 69 renewed sections was rewritten, but for pip's one-word 3f. Nine of the 25 approvals replaced were given on 11/05, not on 11/02 or 11/04. Finding 8.
- **Stamps & pins:** none moved. Both code checkers' pin checks passed. config.php's minimum is unchanged.
- **The three documents.** The release changes `ENGINE_CHANGELOG.txt`, `DEVELOPMENT_NOTES.txt` & `README.txt`, & the archive holds none of the three. Finding 2. Taken as given, the lines would conform. The Inspector pasted them into a scratch copy, with the README lines placed beside v5.1.3's. On that copy T-HRPROPRIETARY-003 passed on the Example & gave the Starter's 38 findings, with seven line numbers in DEVELOPMENT_NOTES.txt moved by nine. That is a reading of the given text, not of the documents that would be pushed.
- **A refresh round trip.** Run once in scratch copies of both assemblies, `--refresh` rewrote the records & left all 30 byte for byte. `--refresh` is the tool's write mode, which its entry does not calibrate (NCR-0012), so this is a reading.
- **WO-0003's other deliverable.** The work order asks whether the supply chain workbook is generated from the records. The notes answer only in a friction item. Finding 14.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRProprietary` beside fresh clones of HRConvert2 `84bf094`, HRCloud3 `8509e30`, HRProtect `d650759` & ScanCore `e943097`, gave **0 failures**. Its two UNRECON lines are HRProtect's `ur`-stamped doc & message checkers, which are declared & are not this release's. The drift manifest does not cover approval records. WO-0003's second test, `--states` on each product after its canon sync, is the products' to run.

`drift_check.py` is registered in no TR file ([NCR-0015](../NCR/NCR-0015.md)), so its result is this step's reading, not counted evidence.

## Embargo read

Read against the Owner's private list of open embargoes:
- the status notes whole, & the lines they give to paste;
- all 30 approval records in the release tree. Each of the 22 renewed dependencies' sections was read whole once, since it reads the same in every record that names it.

Every other section, & every record's header, is the base's byte for byte, so the drop-in publishes nothing `main` does not already hold. In the Inspector's reading, nothing the release adds identifies any open embargo. Every renewal's conditions are written in terms of versions, builds & sandbox profiles.

This record names no open embargo, & does not give their count.

## Diff read

The whole change was read, with no sampling. `diff -ru` of the base & the release tree shows 127 hunks, with 3,319 lines added & 2,532 removed, all within the 69 renewed sections.

**Facts checked against the code:**
- **Sandbox profiles,** in HRConvert2 `84bf094`'s `getSandboxProfiles()`. RequireSandbox is set on libreoffice, imagemagick, tesseract, inkscape, dia, calibre, pymeshlab, assimp & ffmpeg, & not on openscad, clamav, scancore, archive or poppler. The clamav profile adds `/var/lib/clamav` & `/etc/clamav`, & the scancore profile adds `/etc/php`. That is as the records say.
- **Pins,** in HRConvert2's build scripts & manifest: Assimp 6.0.6 by commit, ImageMagick 7.1.2-36, FFmpeg's release/6.1 at a pinned commit, & 7-Zip's Fallback of 26.06 by SHA-256 on a floor of 26.02, with the Package `p7zip-full p7zip-rar`. That is as the records say.
- **ScanCore.** The v2.0.0 tag, `0b43329`, matches the pipeline copy in canon & in each product byte for byte. v2.0.0 calls no ctype function, as its 1e says. HRProtect also carries an older second copy at `Resources/ScanCore`, which the record's 3d does not mention. The notes write it up for HRProtect's chat.
- **Sandbox code.** The Engine's sandbox code is unchanged since v5.1.1, so Bubblewrap's condition holds for the release's Engine.

**Recorded, not findings:**
- PHP Zip is approved to parse every packaged office upload unsandboxed, inside the converting process, with no size check. The record says so & proposes moving the work into a sandboxed process (decision 12). The sandbox is the boundary under the Quality Manual, section 1, so this approval rests on the platforms' libzip alone. It is the Owner's to accept, as written.
- The Tar & Bubblewrap answers in canon's `Documentation` record speak of HRConvert2, though that record serves the Engine, which every product runs. A product taking them should read them that way.
- ScanCore's record cites its own check & test, which are registered nowhere (REL-HRProprietary-v5.1.3, finding 4).
- No function, message, setting, input or pin was added, so none of AUD-0003's unchecked rules is engaged. No security control changed, as the notes' brief says.

## Open items

- **R-001 & WO-0003:** not closed by this release. Finding 3.
- **NCR-0013:** its items 5 & 6 were met again. By the tool, the approvals not renewed lapse on 2027-01-02. By the Engine, on a host west of UTC, they lapse the evening before. `--check` warns of none of them ahead.
- **NCR-0012:** `hrconvert2-approvals.py` was run with `--check` & `--states`, except for one `--refresh` in scratch copies, recorded as a reading.
- **NCR-0010:** the Evidence's splice script & profile-removal harness live only in the builder's workspace.
- **NCR-0015:** `drift_check.py` is still unregistered.
- **NCR-0004, NCR-0006, NCR-0009, NCR-0014 & CAPA-0001 to CAPA-0003:** not this release's.
- **Holds:** none was open before HOLD-0002. HOLD-0001 was released by correction on 2026-12-10.
- **The notes' own *Findings* & *Write-ups*:** these concern code outside this release. The Inspector reproduced the notes' findings 1 & 2: [NCR-0017](../NCR/NCR-0017.md) & finding 6. The rest is left to the Owner & the chats the notes name.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | The status notes show no approval of any WO-0003 batch by name. The Owner's approval of 12/10, entered at the Owner's direction, names none, & it leaves open three decisions that change what is approved: 8, 9 & 10. | Major | Yes, HOLD-0002 |
| 2 | The archive does not carry the three documents the release changes. `ENGINE_CHANGELOG.txt`, `DEVELOPMENT_NOTES.txt` & `README.txt` arrive as lines to paste, & README's lines are described rather than given. The tree pushed would hold changes no inspection saw. v5.1.3 is `main` at `1d5903a` now, so the three can be delivered. | Major | Yes, HOLD-0002 |
| 3 | Four approvals in batches B & D lapse on 2027-01-02: MeshLab & PyMeshLab in the Model record, & Genisoimage & Syslinux Utils in the Archive record. The Engine lapses them at midnight UTC, which is 19:00 on 01/01 in New York. With `--Require Current Dependency Approvals--` TRUE, the 3D Model & Archive pipelines are refused from then on. The notes put the Archive pipeline to the Owner as decision 8, & say nothing of the Model pipeline. This release does not finish WO-0003, & R-001 stays open. | Major | No. The Owner's decision, before 2027-01-01 |
| 4 | Every 01/01/2028 renewal is OFFPOLICY by canon's own rule: 68 findings on the Example & 30 on the Starter. No record can clear them without breaking WO-0003. The Engine is unaffected. Decision 3, & [NCR-0016](../NCR/NCR-0016.md). | Minor | No |
| 5 | The Engine & the tool judge today in different zones, & their lapses differ by the host's offset from UTC. Not this release's. [NCR-0017](../NCR/NCR-0017.md). | Minor | No |
| 6 | `--check` judges only the dependencies its tree's manifest declares. On the Starter that is 24 of 68, & 2 of the 25 in batches A to D. test_approvals documents it, but WO-0003's first test does not say which assembly it means, & HRCloud3 carries the pipelines while declaring none of their dependencies. Not this release's. [NCR-0016](../NCR/NCR-0016.md). | Minor | No |
| 7 | The exact deployed version. Eight approvals name it, & fourteen approve a floor or the platform's package. So they cover versions no one audited, though WO-0003 says an approved vendor is not an approved artifact. For four, today's version goes unnamed: Bubblewrap's on Ubuntu 24.04, ClamAV's on Debian 12, pip's, & PHP Zip's in the Docker image. WO-0003 names no reference platform. [NCR-0016](../NCR/NCR-0016.md). | Minor | No |
| 8 | The CHANGELOG line says the answers the code or upstream contradicted were replaced. All but one of the answers in the 69 sections were rewritten, & nine of the approvals replaced were given on 11/05. | Minor | No |
| 9 | Genisoimage's two records differ: current to 01/01/2027 in Archive, & never audited in Archiver. Neither record says why, as WO-0003 asks for every dependency in its mixed row. Part of decision 8. | Minor | No |
| 10 | Some approvals carry conditions the Engine cannot read. Assimp, PyMeshLab & Calibre approve HRConvert2's artifacts & say that the artifact canon declares runs outside them. ClamAV, Poppler Utils, 7-Zip, RAR & Zip hold only inside a sandbox their profile does not require. Bubblewrap, ClamAV, Python 3.14 & pip hold only above the manifest's floor. The Engine reads each as current, & each record says so. [NCR-0016](../NCR/NCR-0016.md). | Minor | No |
| 11 | The Evidence falls short of SOP-005 in four ways. It names no tool by register ID or command. It gives no count for the Example, & no result from the code, doc & message checkers. It ran less than the full suite without an emergency. It rests in part on two tools registered nowhere. Every count was re-run here by registered tools, & all pass. NCR-0010. | Minor | No |
| 12 | The notes record no design freeze. SOP-004's freeze took effect on 12/10, after this version was built, & the Owner's approval is not one. The release pull request's checklist asks for one. | Minor | No |
| 13 | The notes are out of date: they name `6235cad` as the base & drop-in 46 as unpushed. The replay shows no effect. Correct them before the notes are published. | Minor | No |
| 14 | WO-0003 asks the Owner one question: is the workbook generated from the records, or kept by hand? The notes answer it only in a friction item, which says the first answer was wrong. | Minor | No |
| 15 | WI-002 does not say whether an audit record of ScanCore, written in canon, is ScanCore work (decision 6). No ScanCore code changed. [NCR-0016](../NCR/NCR-0016.md). | Minor | No |
| 16 | Step 8 fits a Canon release badly. No installation updates from HRProprietary's tags, & the Starter has no update source. The route ran on the Inspector's own curl stand-in, which is registered nowhere, & the suites refuse a writable installation. The suites' passes count, & the route is a reading. [NCR-0016](../NCR/NCR-0016.md). | Minor | No |

## Decision

**HOLD, [HOLD-0002](../HOLDS/HOLD-0002.md).** The archive is what its notes say it is. Over `1d5903a` it changes 28 records & nothing else, & each of the 22 renewed dependencies reads the same in every record that names it. Every gate & suite passes on both assemblies, & on an installation that v5.1.1's own `-u` upgraded with its settings & data intact. The planted expiry test is reported on January 1st, & nothing the release adds identifies an open embargo.

Two things stop it, & neither needs a record to change:
- The notes show no approval of any batch by name. The approval of 12/10 names none & leaves three decisions open that change what is approved, & approving a dependency is the Owner's alone.
- The archive does not carry the three documents the release changes, so the tree pushed would not be the tree inspected.

Both can be corrected well before 2027-01-01. Separately, four approvals still lapse on 2027-01-02, & that is the Owner's to decide before then (finding 3). The tag waits for the hold to be lifted & for SOP-005's week on the default branch, unless the Owner decides otherwise.

## Re-inspection, 2026-12-10: delivery 2 & the Owner's approval

**The decision is still HOLD, [HOLD-0002](../HOLDS/HOLD-0002.md).** Ground 2 is corrected. The Owner has approved each batch by name. That approval changes records the builder has not delivered yet, so ground 1 waits for them.

- **Inspector:** Claude Opus 5.5 at maximum effort, as the first hand-off stated, in the chat of the first inspection, which built nothing.
- **Scope:** what changed since delivery 1, the Owner's approval, & WI-003 step 9, which was added after the first inspection.
- **Received:**
  - `HRProprietary-dropin-v5.1.4.tar`, SHA-256 `c9c45fb6e822fd921ab750fb60371c54a5503be314e9b66517ede8cd89378a31`. 31 files, mode 644, nothing group or other writable.
  - The status notes for this delivery, SHA-256 `d64d01f1b8496cc5719c3e240b2697507d01e5310f8ed8530b2aadca59854b8d` as received.
  - The Owner's approval line, given in the inspection chat at 3:08pm.
  - The Owner's answers to that line's bracketed decisions, chosen in the chat from options the Inspector put.
  - The Inspector entered the line & the answers into the notes word for word, which makes their SHA-256 `718d64a58e27d5ed776a121e73a66f0adb76754dbffa4a24655f21efedd6287e`.

### What was checked

- **Replay.** Over `1d5903a` the drop-in changes exactly its 31 files. Its 28 records are delivery 1's, byte for byte.
- **The three documents,** 25 lines added & none removed:
  - `ENGINE_CHANGELOG.txt`: an entry above v5.1.3's, dated 12/10/2026. Its counts match the change: 69 sections in 28 records, 40 replacing approvals of 11/02, 11/04 & 11/05 & 29 first approvals, & every answer new but pip 3.14's 3f.
  - `DEVELOPMENT_NOTES.txt`: the note *A RENEWAL IS ONE ANSWER PER DEPENDENCY. v5.1.4.*, after the note on refreshing a record.
  - `README.txt`: a history line & an upgrade paragraph, each after v5.1.3's.
- **Gates & suites.** Each was run by its registered command, inside T-HRPROPRIETARY-008, or T-HRPROPRIETARY-009 for test_starter, on both assemblies. Every gate & all 19 suites gave delivery 1's counts & verdicts, & every output but the doc checker's matched delivery 1's line for line.
  - T-HRPROPRIETARY-003 passed on the Example, & gave the Starter the base's 38 findings by name, seven line numbers in `DEVELOPMENT_NOTES.txt` moved by ten, as the notes' Evidence says.
  - T-HRPROPRIETARY-005 gave 132 on the Example & 67 on the Starter, as before.
- **`README.txt`** is read by no registered tool. It sits at the kit's root, & no assembly carries it (the notes' friction item 24). Read by hand, it has no trailing whitespace, no two blank lines together & nothing but ASCII, & each new line takes the form of v5.1.3's.
- **Evidence.** The notes now name every tool by register ID with its command, & ran every suite on both assemblies, with the counts the Inspector got.
- **Drift:** 0 failures, & the same two UNRECON lines.
- **Embargo.** The three documents & the new notes were read against the Owner's private list. In the Inspector's reading, nothing they add identifies any open embargo.
- **Step 9, claim clearances.** CLR-0001 & CLR-0002 name HRConvert2. No clearance names HRProprietary, so this release re-confirms none & lapses none.

### The Owner's approval

It names batches A, B, C & D, & settles every open decision:

- **Decision 8.** Genisoimage & Syslinux Utils are bridged to 01/01/2028 as their final approval, & xorriso replaces them under WO-0004. **Records change.**
- **Decision 9.** As MN-0003 says, Debian 12's `p7zip-full` is approved for 2027 as its final approval, & WO-0005 replaces it. **Records change.**
- **Decision 10.** RAR is renewed as written, & the choice between a licence & dropping RAR output is WO-0006's. No record changes.
- **The December rule** is adopted (MN-0003, WO-0008). Every 2028 expiry is now on the Owner's policy. Canon's step 5c & the tool keep the old rule until WO-0008 ships, so `--check` still prints its OFFPOLICY lines.
- **PyMeshLab.** The 12/10 rewrite is withdrawn, & its 11/05 approval stands, to run out on 01/01/2027. Both rules allow that expiry. **The record changes.**
- **MeshLab & PyMeshLab** lapse at the start of 2027, & with them the 3D Model pipeline wherever current approvals are required. That is the Owner's decision (MN-0003), & WO-0007 replaces the pipeline.

### What still releases HOLD-0002

A third delivery over `1d5903a`, inspected for its changes alone, carrying:

1. Genisoimage, in the Archive & Archiver records, & Syslinux Utils, in the Archive record, approved to 01/01/2028 as their final approval. Each condition names the approval it binds, such as *Final approval. Not renewed after 01/01/2028.* (MN-0003), & both Genisoimage records give one answer.
2. 7-Zip, in its four records, approving Debian 12's `p7zip-full` for 2027 as its final approval, with the condition naming it.
3. PyMeshLab's section in the Model record, as it stands at `1d5903a`, byte for byte.
4. The three documents brought into line with 1 to 3. The CHANGELOG's counts & its not-renewed line, & the note in DEVELOPMENT_NOTES.txt, still say what delivery 2 holds.

Each changed section's Approved on would read 12/10/2026, the day of the Owner's approval. With all four in place & the clock at 2026-12-10, the Example's assembly should give these results:

- **`--states`:** 136 sections, 73 current & 63 never audited.
- **`--check`:** 134 findings, 71 of them OFFPOLICY & 63 UNAUDITED, until WO-0008 ships. The Starter's stays at 67.
- **On 2027-01-02:** only MeshLab & PyMeshLab lapsed.

### Findings, as they stand

| # | Now | Blocks release |
| :---: | :--- | :---: |
| 1 | The approval by batch is given. The records it changes are not delivered yet. | Yes, HOLD-0002 |
| 2 | Corrected by delivery 2. The documents change again with the records. | No |
| 3 | Archive: settled by decision 8 once delivered. 3D Model: the Owner's decision, MN-0003 & WO-0007. | No |
| 4 | The conflict is settled by the December rule. Step 5c & the tool lag until WO-0008. | No |
| 5, 6, 7, 10, 15 & 16 | Unchanged. NCR-0016 & NCR-0017, & WO-0008 answers 5 & 6. | No |
| 8 | Corrected. The counts change again with the records. | No |
| 9 | Settled by decision 8 once delivered. | No |
| 11 | Corrected for delivery 2. | No |
| 12 | Unchanged. The notes record no design freeze. | No |
| 13 | Corrected. The notes name `1d5903a`. | No |
| 14 | Answered. `--setup --output-supply-chain` writes a template of the manifest's facts, & nothing reads the approval records into it. | No |

### Decision

**HOLD, [HOLD-0002](../HOLDS/HOLD-0002.md), unchanged.** Delivery 2 is what its notes say it is: the first archive's 28 records & the three documents, with every gate & suite as before. Ground 2 is corrected. The Owner's approval meets ground 1's first test, approval by batch name, & its decisions rewrite eight sections in five records: Archive, Archiver, Extractor, Identify & Model. The hold is released by correction once a third delivery carries those changes & they pass inspection.

## Re-inspection, 2026-12-10: delivery 3

**This re-inspection's decision is PASS, & [HOLD-0002](../HOLDS/HOLD-0002.md) is released by correction.** Record control keeps this record's header, which still reads HOLD. `TOOLS/release_gate.py` reads that header, so it will refuse the release pull request until NCR-0013 item 2 is settled. See *The release gate*, below.

- **Inspector:** Claude Opus 5.5 at maximum effort, as the first hand-off stated, in the chat of the first inspection, which built nothing.
- **Scope:** what changed since delivery 2, & step 8 run again on this tree.
- **Received:**
  - `HRProprietary-dropin-v5.1.4.tar`, SHA-256 `e222b65dc8bdf464de778b3549ad9785307fce94e59fa6d335c29db9ff82b404`. 31 files, mode 644, nothing group or other writable.
  - The status notes for this delivery, SHA-256 `aa74dda2b6f03be61c6cbbec48788d36293ba81ed01c70979f7ff02084748109` as received. The builder wrote them from Purple_Team at `8ffc994`, which does not hold the note on delivery 2, so they do not carry the Owner's approval of 3:08pm.
  - The Inspector entered that approval into them word for word, & the Owner's answers as he chose them, which makes their SHA-256 `129faa2c371dcb01345c06cee82f9dbab4a90a872405b2bebdcb3abd74c297a9`.
  - The Owner's answer on PyMeshLab, given in the chat on this delivery: *Keep delivery 3's PyMeshLab.*

### What was checked

- **Replay.** Over `1d5903a` the drop-in changes exactly its 31 files.
  - 24 of its records are delivery 2's, byte for byte, the Model record among them.
  - In Archive, Archiver, Extractor & Identify, exactly seven sections changed, & no facts block, field label, section order or other text.
  - `README.txt` is delivery 2's, byte for byte.
- **The seven sections,** read whole:
  - **Genisoimage**, in Archive & Archiver, & **Syslinux Utils**, in Archive: ADOPTED, approved on 12/10/2026, expiring 01/01/2028. Each condition opens *Final approval. Not renewed after 01/01/2028, as Purple_Team MN-0003 decided, & WO-0004 replaces it with xorriso.* Every answer is new. Both platforms' package versions are named. Genisoimage reads the same in both records.
  - **7-Zip**, in all four records: only its condition changed. It now says that the `p7zip-full` package, which on Debian 12 carries 7-Zip 26.02, has its final approval & is not renewed after 01/01/2028, as MN-0003 decided, & that WO-0005 replaces it. The four read the same.
- **The documents.**
  - The CHANGELOG entry now names Genisoimage & Syslinux Utils among the renewals, & names the three final approvals with MN-0003, WO-0004 & WO-0005.
  - Its counts match the records: 72 sections in 28 records, 42 replacing approvals of 11/02, 11/04 & 11/05, & 30 first approvals.
  - The DEVELOPMENT_NOTES note's last sentence records MN-0003's reading of "do not approve again".
- **Gates & suites.** Each ran by its registered command on both assemblies, inside T-HRPROPRIETARY-008, or T-HRPROPRIETARY-009 for test_starter. All 19 suites gave delivery 2's counts & verdicts, & every gate gave delivery 2's verdict. Two gates' outputs moved:
  - T-HRPROPRIETARY-005 on the Example gives 134: 63 UNAUDITED & 71 OFFPOLICY. The UNAUDITED line for Genisoimage in Archiver is gone, & three OFFPOLICY lines are added, one for each new 2028 expiry. The Starter's stays at 67.
  - T-HRPROPRIETARY-003 gives the Starter the base's 38 names, with seven line numbers in `DEVELOPMENT_NOTES.txt` moved by eleven, as the notes say.
- **States & lapses.** `--states` gives 136 sections, 73 current & 63 never audited, none lapsed & none invalid.
  - On 2027-01-02, with the clock moved, `--check` on the Example names only MeshLab & PyMeshLab expired.
  - The Engine's `-v` lapses only the 3D Model pipeline, for MeshLab & PyMeshLab. It gives 73 of 136 current at 18:59:55 on 01/01 in New York, & 71 at 19:00:05 (NCR-0017).
  - The Archive pipeline no longer lapses.
- **Step 8, run again on this tree.** The same route as before. The release package, the Example assembled from this tree with its unchanged default `config.php`, has SHA-256 `944abc96261a5d2eefd842c27332e3eaf2699a41f4009df647c2fb3752e05fdb`.
  - v5.1.1's own `-u` reported `Updated to v5.1.4` & carried over the four settings.
  - The accounts were the same, line for line. No data file was lost, & the two logs kept every earlier byte.
  - `-v` reported Engine 5.1.2 & 73 of 136 current.
  - The upgraded tree is this release's, but for the four settings in `config.php`. From a copy of it, every gate & all 19 suites gave this tree's results line for line.
  - The route rests on the Inspector's own curl stand-in, so it remains a reading (finding 16).
- **Drift:** 0 failures, & the same two UNRECON lines. **Step 9:** no clearance names HRProprietary.
- **Embargo:** the seven sections, the two changed documents & this delivery's notes were read against the open embargoes the Owner listed privately. In the Inspector's reading, nothing they add identifies any of them.

### The Owner's decisions, as the records now carry them

- **Batches A, B, C & D** are approved by name, in the notes.
- **Decision 8.** Genisoimage & Syslinux Utils carry their final approval to 01/01/2028, & WO-0004 replaces them.
- **Decision 9.** Debian 12's `p7zip-full` carries its final approval, & WO-0005 replaces it.
- **Decision 10.** RAR is renewed as written, & WO-0006 decides its future.
- **The December rule** is adopted, & WO-0008 brings canon's step 5c & tool into line. Until it ships, `--check` prints 71 OFFPOLICY lines on the Example & 30 on the Starter. The Engine is unaffected.
- **PyMeshLab.** Its approval of 12/10/2026 runs to 01/01/2027. The Owner chose this on delivery 3, in place of the earlier answer that withdrew the rewrite. WO-0008's December rule must therefore let a final approval end before the rule's date, or its *Done means* fails on this section. That is noted in WO-0008.
- **MeshLab & PyMeshLab** lapse at the start of 2027, & the 3D Model pipeline with them wherever current approvals are required (MN-0003, WO-0007).

### Diff read

- No function, message, setting, input or pin was added, & no security control changed.
- One matter was sent to the Owner privately on 2026-12-10. Its detail stays out of this repository. It concerns code this release does not change, so it does not block it.

### Findings, as they stand

| # | Now | Blocks release |
| :---: | :--- | :---: |
| 1 | Corrected. The notes carry the approval by batch name, & the records carry every decision it makes. | No |
| 2 | Corrected. The archive carries the three documents, consistent with the records. | No |
| 3 | Archive: corrected by decision 8. 3D Model: the Owner's decision, under MN-0003 & WO-0007. | No |
| 4 | The December rule is adopted. Step 5c & the tool lag until WO-0008, which must also allow PyMeshLab's earlier final expiry. | No |
| 5, 6, 7, 10, 15 & 16 | Unchanged: NCR-0016, NCR-0017 & WO-0008. | No |
| 8, 9, 11, 13 & 14 | Corrected or answered. | No |
| 12 | Unchanged. The notes record no design freeze, & the release pull request's checklist asks for one. | No |
| 17 | A matter sent to the Owner privately on 2026-12-10, as *Diff read* says. | No |

### The release gate

`TOOLS/release_gate.py` reads the first `**Result:**` field in this record, the header's. The header still says HOLD, & record control lets no one edit a decided record. Run on this branch, the gate gives: `REL-HRProprietary-v5.1.4 says "HOLD, [HOLD-0002](../HOLDS/HOLD-0002.md)", not PASS.`

NCR-0013 item 2 asked how a re-inspection that reaches another decision is recorded, & it is still open. Until the Quality Manager settles it, with the Owner's approval, the release pull request will fail the gate on this record's header. HOLD-0002 itself no longer stands in the way. [NCR-0016](../NCR/NCR-0016.md) records it again.

### Decision

**PASS.** Delivery 3 is what its notes say it is, & it carries every decision the Owner made on the renewals.
- Its seven changed sections name each final approval & the date it ends, as MN-0003 asks, & each dependency reads the same in every record that names it.
- Its documents match its records.
- Every gate & suite passes on both assemblies & on an installation upgraded from v5.1.1.
- Nothing it adds identifies an open embargo.

Both of HOLD-0002's grounds are corrected, & it is released. What remains is non-blocking & assigned, chiefly WO-0007 & WO-0008, & the design freeze is the Owner's sentence to give.

The tag waits for the Owner's acceptance & for SOP-005's week on the default branch, unless the Owner decides otherwise. The record's header has to be settled before the gate can pass.

## Quality Manager, 2026-12-10

**Result:** PASS, on re-inspection of delivery 3, `HRProprietary-dropin-v5.1.4.tar`, SHA-256 `e222b65dc8bdf464de778b3549ad9785307fce94e59fa6d335c29db9ff82b404`. [HOLD-0002](../HOLDS/HOLD-0002.md) is released by correction.

This line restates the Inspector's decision on delivery 3, above, in the form [`release_gate.py`](../../TOOLS/release_gate.py) reads, as the [release records README](README.md) now says. It decides nothing new. The header's HOLD stands as the first decision.
