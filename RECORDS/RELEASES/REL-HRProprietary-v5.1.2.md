# REL-HRProprietary-v5.1.2

**ID:** REL-HRProprietary-v5.1.2
**Product:** HRProprietary (canon Engine kit) v5.1.2
**Engine:** v5.1.2, canon, stamped plainly
**Result:** PASS
**Inspected:** 2026-12-08
**Inspector:** Claude Opus 5.5, in a fresh chat. Its effort setting is not visible to the Inspector; the Owner confirms it meets WI-002.
**Built by:** Claude Opus 5.5 at maximum effort, one chat, one context compaction, from the status notes
**Scope:** Patch, 14 files. Steps 1 to 5, step 6 for the touched files, & step 7. Every suite was re-run anyway, on both assemblies.
**Linked:** NCR-0004, WO-0002, NCR-0007

## Received

- `HRProprietary-dropin-44-v5.1.2-final.tar`, 14 files, base `main` at `6235cad`.
- Status notes `HRPROPRIETARY_V512_STATUS.md`, with Evidence.
- CHANGELOG entry: `Documentation/ENGINE_CHANGELOG.txt`, COMMIT 12/08/2026, v5.1.2.
- Engine reconciliation: none. Canon has no `ENGINE_RECONCILIATION_<APP>.txt`; the status notes name `DEVELOPMENT_NOTES.txt`, "EDGE FOLLOWS THE DEFAULT BRANCH. v5.1.2.", & the notes themselves. Finding 2.
- Stamps & their basis: the next PATCH, per the Owner on 2026-12-08, & named in the notes. The examples' own stamps unchanged, confirmed as the Owner's call during this inspection. Finding 1.

## Gates, as re-run by the Inspector

Unpacked over `6235cad` in a scratch tree, then assembled with `assemble-example.sh` as the Example (HRConvert2) & the Starter. PHP 8.3.6, Python 3, bubblewrap 0.9.0.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| `hrconvert2-check.py`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| `hrconvert2-check.sh`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| `hrconvert2-messages-cli.php`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| `hrconvert2-doccheck.py`, Example | Every check passed | Passed | ✓ |
| `hrconvert2-doccheck.py`, Starter | 38 NAMES findings, identical to a `6235cad` baseline run by the Inspector | 38, same as baseline | ✓ |
| `approvals --check`, Example | 93 findings, identical to the `6235cad` baseline | 93 | ✓ |
| `approvals --check`, Starter | 51 findings, identical to the `6235cad` baseline | 51 | ✓ |

## Suites, as re-run by the Inspector

Each inside `contained.sh`, `test_starter` inside `contained-install.sh`.

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| test_events | 440 | Pass | ✓ |
| test_events_load | 27 | Pass | ✓ |
| test_events_engine | 17 | Pass | ✓ |
| test_kernel | 170; 172 with an earlier Engine named | Pass | ✓, see note |
| test_kernel_without_engine | 11 | Pass | ✓ |
| test_install | 72 | Pass | ✓ |
| test_schedule | 201 | Pass | ✓ |
| test_quarantine | 176 | Pass | ✓ |
| test_identity | 50 / 50 | Pass, Example / Starter | ✓ |
| test_depends | 97 / 94 | Pass | ✓ |
| test_contract | 34 / 34 | Pass | ✓ |
| test_limits | 31 / 31 | Pass | ✓ |
| test_pages | 54 / 54 | Pass | ✓ |
| test_storage | 237 / 237 | Pass | ✓ |
| test_approvals | 102 / 102 | Pass | ✓ |
| test_gate | 149 / 149 | Pass | ✓ |
| test_encryption | 94 / 94 | Pass | ✓ |
| test_userkeys | 65 / 65 | Pass | ✓ |
| test_starter | 36 | Pass | ✓ |
| ScanCore check & test | every check; 98 cases | Pass | ✓ |

Notes:

- **test_kernel at 172.** The "v4.3.0 kit" the Evidence names is in no repository. The Inspector named HRProprietary `5e3ebc6`, v4.3.1, as the earlier Engine & got 172 of 172. Same count, different kit.
- **Scratch-tree trap.** The first `test_starter` run failed 8 of 36 with 28008, because `git archive` wrote the base with group-write modes & root rightly refused the tree. With checkout modes (`chmod -R go-w`) it passed 36 of 36, & every other suite was re-run on that tree with the same counts. Not a product defect. Raised in NCR-0007 so WI-003 says how to build the base.
- **Planted faults, re-planted by the Inspector.** F1, edge fetching `master` again: test_install failed 1 of 72, the Part 17 check. F3, engine.php's Environment Core pin left at v4.3.3: test_starter failed & stopped. Both caught, as the Evidence says.

## Traceability

- All 14 files appear in, or are covered by, the CHANGELOG entry. `README.txt` & `Documentation/Build/Tests/README.txt` are the "documents" its fourth line names. Every CHANGELOG line matches a change in the diff.
- Stamps: engine.php, the Environment Core (v4.3.3 → v5.1.2), the Setup Core (v5.1.0 → v5.1.2) & config-template.php (v5.1.0 → v5.1.2). Next PATCH under SOP-005 rules 1 & 2.
- Pins: engine.php's Environment Core pin, both examples' Engine & Setup Core pins, test_starter's `-v` rows & README's rows all moved. No pin of a changed component is left behind; a search for every `Required…Version` & core pin in the tree found none stale.
- config.php's minimum stays v5.1.0. No required setting changed, so rule 3 leaves it.
- The two example entry points changed for their pins & kept their own stamps (v4.3.0, v4.3.2). Rule 2 read literally says they move. The Owner ruled on 2026-12-08, during this inspection, that moving a pin does not restamp a kit example. Finding 1.
- The Engine change & its reason are in `DEVELOPMENT_NOTES.txt`, not in a reconciliation file, because Canon has none. Finding 2.

## Drift

`TOOLS/drift_check.py` run with the release tree as `HRProprietary`, beside fresh clones of HRConvert2 `84bf094`, HRCloud3 `8509e30`, HRProtect `d650759` & ScanCore `e943097`: **0 failures.** Two UNRECON lines, both HRProtect's `ur`-stamped tools, are declared drift & not this release's. The release touches none of the six shared tools.

## Embargo read

The Owner confirmed one open embargo on 2026-12-08. The 14 files, the CHANGELOG entry & `DEVELOPMENT_NOTES.txt`'s new note were read against it: nothing refers to it. The status notes' *Embargo* line names the embargoed fix by its subject. That is fine in a private ledger & must be cut before the notes are published. Finding 4.

## Diff read

Every changed line of all 14 files was read, about 480 diff lines.

- `environmentCore.php`, `resolveUpdateTarget()`: one URL, `archive/refs/heads/master.tar.gz` → `archive/HEAD.tar.gz`. No new input, host or setting. `$UpdateSourceRepository` is used as before. The comments are complete sentences (conventions 12 & 19).
- `setupCore.php`: the update path is unchanged in behaviour. `downloadUpdatePackage()` follows redirects (`curl -L`), & extraction takes the single top folder whatever its name (29012 otherwise). The notes' claim that nothing else needs to change holds.
- engine.php, config-template.php & the three documents: wording & stamps only. No new message, so no new ERROR_DESCRIPTIONS entry is needed.
- `test_install` Part 17 lifts `resolveUpdateTarget()` beside a `shell_exec` stand-in & asserts no network call. It holds the resolved address, not a download. Finding 3.
- Remaining `master` strings in the tree belong to ScanCore, whose default branch is `master` & whose source is out of bounds, or are unrelated words.
- The default branches were confirmed with `git ls-remote --symref`: HRProtect & HRProprietary `main`; HRConvert2 & HRCloud3 `master`. The Inspector's workspace could not reach GitHub's archive endpoint (proxy 403), so `archive/HEAD.tar.gz` itself was not fetched.

## Open items

- **NCR-0004:** the claimed canon fix is present, tested, & caught by a planted fault. HRProtect, HRConvert2 & HRCloud3 still fetch `master` today (line 482 in each), as the notes expect. The NCR correctly stays open until HRProtect syncs.
- **NCR-0003** names HRProprietary. Today's drift check shows every pointer link absolute through `blob/HEAD` & resolving, which is its stated closure condition. Not this release's; noted for the Quality Manager.
- **NCR-0006, CAPA-0002:** not blocked by this release. No hold is open.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | Both example entry points changed, & their own stamps did not move, against SOP-005 rule 2 read literally. Ruled the Owner's call on 2026-12-08. The rule should say so: NCR-0007. | Minor | No |
| 2 | Canon has no Engine reconciliation document, which SOP-005 requires of every version. Its intent is in DEVELOPMENT_NOTES.txt & the status notes. Systemic: NCR-0007. | Minor | No |
| 3 | WO-0002's live test was not run, by the Owner's direction on 2026-12-08. Part 17 holds the address only, & the network fetch is unverified. HRProtect's canon sync is the first real exercise. | Minor | No |
| 4 | The status notes' *Embargo* line names the embargoed fix's subject. Strike it before the notes are published. | Minor | No |
| 5 | No browser or HTML run. The reason is given, & the Inspector confirmed that no UI, page or language file is among the 14 & that test_pages passes on both assemblies. These runs are not in any repository suite (AUD-0003, ASP-0009). | Minor | No |
| 6 | WI-003 does not fit a Canon release: its base is "the previous tagged release" (v5.0.1, which predates v5.1.0 & v5.1.1); SOP-005's delivery rule says "since the last tag", but Canon delivers per version against `main`; the drift step compares Canon with itself; & nothing says how to build a scratch base with checkout modes. Systemic: NCR-0007. | Minor | No |

## Decision

**PASS.** Every gate & every suite the Inspector re-ran on drop-in 44 over `6235cad` matched the Evidence. Both re-planted faults were caught, drift is clean, & the claimed NCR-0004 fix is in canon with a test that holds it. The open embargo is not referred to by anything shipped. The six findings are recorded above. None is evidence that the release fails to conform: two are rulings or gaps in a draft procedure, one is the Owner's own waiver, & one is about a document that is not published. NCR-0004 stays open until HRProtect takes the canon sync.

## Note, 2026-12-08

The Owner found that the first pass ran at medium effort, below WI-002's maximum. At the Owner's direction, steps 5 & 6 were done again at maximum effort in this chat. Steps 1 to 4 & 7 stand as recorded: their results are tool output, re-run & matched.

**Embargo read, again.** The Inspector read the following against the one open embargo the Owner confirmed: the whole status notes, the CHANGELOG entry, every changed line, & each of the 14 files whole, since a drop-in publishes whole files. Drop-in 44 adds no reference to the embargo, & every other line it ships is unchanged from `6235cad`. Finding 4 stands. One matter went to the Owner privately.

**Diff read, again.** Every changed line was read: 51 hunks across the 14 files, none sampled. Nothing new was found.

- `resolveUpdateTarget()`: only edge's address changed. The latest & tag paths are untouched, & the function still makes its one network call for latest alone.
- test_install Part 17's no-network check can fail, because the stand-in counts every call (`testlib-cli.php`, line 311).
- `hrconvert2-release-fetch.sh` names no branch & fetches no branch archive, as the notes say.
- No `refs/heads` address remains in the Engine. The only one left is the history line in DEVELOPMENT_NOTES.txt.
- Every new comment is a complete sentence. No function, message, setting or input was added, & the address still reaches the same host through `escapeshellarg()`, so none of AUD-0003's unchecked rules is engaged.

Findings 1 to 6 stand as written. The decision stands: **PASS.**

2026-12-08, note by the Quality Manager. The Owner reports the Inspector ran at medium effort. WI-002 requires maximum, so the Inspector was not qualified, & the record's line that the Owner confirms WI-002 does not hold. The gate & suite results are mechanical & were reproduced against the Evidence, so they stand as data. The judgment steps, 5 & 6, were done below the qualified effort. The Owner's disposition was re-inspection of steps 5 & 6 at maximum effort, recorded in the note above. NCR-0008 is closed.

## Re-inspection, 2026-12-10

**This re-inspection's decision is HOLD: [HOLD-0001](../HOLDS/HOLD-0001.md).** The header above is the decision of 2026-12-08. Record control lets nothing above be edited, so the new decision is here, & HOLD-0001 governs until it is released. [NCR-0013](../NCR/NCR-0013.md) asks for a better place for it.

- **Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
- **Hand-off:** inspect v5.1.2 under WI-003 from drop-in 44 & its status notes, over `main` at the v5.1.1 commit the drop-in names. Open embargoes exist & were listed privately; no public record may identify them, & every approval record in the release is to be read for that. The release carries dependency approval renewals under WO-0003, so also: run `--check` & `--states` & report every lapsed, invalid or never-audited approval in the batches it renews; for each renewal, check the exact version deployed, the 01/01/2028 expiry & one answer in every record; plant WO-0003's expiry test; see that the status notes show the Owner approving each batch, or record a finding; count evidence only from tools in TR-HRProprietary, by register ID. Fix nothing.
- **Scope:** Patch, 14 files. Every step, every suite on both assemblies, & every registered tool the Evidence relies on calibrated under SOP-007.
- **Linked:** HOLD-0001, NCR-0013, NCR-0014, WO-0003, WO-0002, NCR-0004.

### Received

- `HRProprietary-dropin-44-v5.1.2-final.tar`, uploaded as `HRProprietary-dropin-44-v5.1.2-final1.tar`, SHA-256 `5beb123a6bdd4d59e4c116417bb63e7b3ee2daa3f89d9706639383ab4bc1ef51`. 14 files, each dated 2026-12-08: the 14 the status notes list. No mode is group or other writable. **It holds no dependency approval record**, no expiry of 01/01/2028 & no mention of WO-0003.
- The status notes, with one line more than on 2026-12-08: *Justin Grimes (zelon88) Approved 12/10/2026 @ 1:15am.* It names no batch. The notes name WO-0002 as their work order, & no other.
- The CHANGELOG entry, & Canon's reconciliation record as SOP-005 now names it: DEVELOPMENT_NOTES.txt's *EDGE FOLLOWS THE DEFAULT BRANCH. v5.1.2.* & the status notes.
- The stamps: the next PATCH under rule 1, the Owner's call of 2026-12-08, & the examples keeping their own under rule 2, which now says so.
- The tools: all 29 entries of TR-HRProprietary, at `6235cad`, PENDING. Two the Evidence names are registered nowhere, ScanCore's check & test. The round runner & fault planter behind the Evidence are in no repository (NCR-0010).
- The base: `6235cad`, which is now also tag v5.1.1, built with `git -c tar.umask=022 archive`. Replayed over it, the drop-in changes exactly its 14 files.

### WO-0003

**1. `--check` & `--states` on the release tree, on 2026-12-10.** T-HRPROPRIETARY-005, by its registered command, on the Example's assembly. The Starter's gives the same states. The 30 records hold 136 sections for 68 dependencies: 43 current, 93 never audited, none lapsed & none invalid. `--check` gives 93 findings, every one UNAUDITED, line for line the base's. In batches A to D:

| Batch | Dependency | Records naming it | Current | Never audited |
| :---: | :--- | ---: | ---: | ---: |
| A | Bubblewrap | 27 | 15 | 12 |
| A | ScanCore | 2 | 1 | 1 |
| A | ClamAV | 2 | 1 | 1 |
| B | Assimp, MeshLab, PyMeshLab, NumPy 3.14, Python 3.14, pip 3.14 & OpenSCAD | 1 each | 1 each | 0 |
| C | FFMPEG | 5 | 4 | 1 |
| C | ImageMagick | 4 | 2 | 2 |
| C | LibreOffice | 2 | 1 | 1 |
| C | Poppler Utils | 2 | 1 | 1 |
| C | Inkscape, Calibre, Tesseract & Dia | 1 each | 1 each | 0 |
| D | 7-Zip | 4 | 1 | 3 |
| D | RAR | 3 | 1 | 2 |
| D | Tar | 3 | 1 | 2 |
| D | Zip | 3 | 1 | 2 |
| D | PHP Zip | 2 | 1 | 1 |
| D | Genisoimage | 2 | 1 | 1 |
| D | Syslinux Utils | 1 | 1 | 0 |

The 30 sections never audited:

- Bubblewrap: `Documentation`, & the Archiver, Data, Email, Extractor, Graph, Identify, LaTeX, Markup, Metadata, PDF & Trace pipelines.
- ScanCore & ClamAV: the Scan pipeline.
- FFMPEG: Metadata. ImageMagick: Identify & Trace. LibreOffice: OCR. Poppler Utils: PDF.
- 7-Zip: Archiver, Extractor & Identify. RAR & Zip: Archiver & Extractor. Tar: `Documentation` & Archiver. PHP Zip: OCR. Genisoimage: Archiver.

Every current approval in A to D expires on 01/01/2027. No record explains why its answer differs from another record's for the same dependency.

**2. The renewals.** There are none. No record in the release tree differs from the base's, & none names an expiry of 01/01/2028. So no renewal can be checked for the version deployed, its expiry, or one answer across its records. Of the approvals that stand, none names the version deployed: the manifest facts give a minimum version or none.

**3. The planted expiry test.** In a scratch copy, ScanCore's Expires on in the ScanCore pipeline's record was set to 12/31/2026. The clock was moved with libfaketime 0.9.10. The Engine's `-v` ran on an installed copy, inside T-HRPROPRIETARY-009.

| Tree | Date | `--check` | `--states`, that approval | The Engine's `-v` |
| :--- | :--- | :--- | :--- | :--- |
| As tested | 2026-12-10 | 93 | current | 43 of 136 current |
| As tested | 2027-01-01 | 93 | current | 43 of 136 current |
| As tested | 2027-01-02 | 136, every current approval `EXPIRED` | lapsed | 0 of 136 current |
| Planted | 2026-12-10 | 94, `OFFPOLICY` for it | current | 43 of 136 current |
| Planted | 2027-01-01 | 95, `EXPIRED` & `OFFPOLICY` for it | lapsed | 42 of 136 current, & `ScanCore  LAPSED, ScanCore.` |
| Put back | 2027-01-01 | 93 | current | 43 of 136 current |

Both readers reported the planted approval lapsed on January 1st, as WO-0003 asks, & they agree on the day. An approval holds through the day it expires on, so every approval in the release lapses on 2027-01-02, not on January 1st as WO-0003's *Why* says (NCR-0013).

**4. The Owner's approval.** The status notes show none for any batch. Their one approval line names none. A finding, as the hand-off directs.

**5. Register IDs.** Every gate, suite & harness below is named by its register ID & was run by its registered command.

### Gates, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, on assemblies made by T-HRPROPRIETARY-010. PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. Each gate was run on the base's assemblies too, & every output matched the release's line for line.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Example | Every check passed | Passed | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Starter | 38 findings, the base's | 38, the baseline's | ✓ |
| T-HRPROPRIETARY-005 `--check`, Example | 93 findings, the base's | 93 | ✓ |
| T-HRPROPRIETARY-005 `--check`, Starter | 51 findings, the base's | 51 | ✓ |

### Suites, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, & test_starter inside T-HRPROPRIETARY-009. Every suite loads T-HRPROPRIETARY-007.

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRPROPRIETARY-011 test_events | 440 | Pass | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170; 172 with v4.3.1, `5e3ebc6`, named | Pass | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 | Pass | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 201 | Pass | ✓ |
| T-HRPROPRIETARY-018 test_quarantine | 176 | Pass | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 / 50 | Pass, Example / Starter | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 / 94 | Pass | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 / 34 | Pass | ✓ |
| T-HRPROPRIETARY-029 test_limits | 31 / 31 | Pass | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 / 54 | Pass | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 / 237 | Pass | ✓ |
| T-HRPROPRIETARY-022 test_approvals | 102 / 102 | Pass | ✓ |
| T-HRPROPRIETARY-023 test_gate | 149 / 149 | Pass | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 / 94 | Pass | ✓ |
| T-HRPROPRIETARY-028 test_userkeys | 65 / 65 | Pass | ✓ |
| T-HRPROPRIETARY-019 test_starter | 36 | Pass | ✓ |
| ScanCore's check & test | Not run | Registered nowhere, so not counted | — |

The upgrade test is the replay above: the drop-in over `6235cad` changes its 14 files & nothing else, & every gate & suite ran from that tree.

### Calibration under SOP-007

Each tool was seen to pass the tested tree, to fail on the planted fault below, & to pass again with the file put back byte for byte, in scratch copies of drop-in 44. Each failure named its check & what it saw. The register's entries hold the detail. Every calibration expires on 2027-01-01.

| Tool | Planted fault | Seen |
| :--- | :--- | :--- |
| 001 & 002, the twin checkers | engine.php's Environment Core pin left at v4.3.3 | The same `PIN` finding from both |
| 003 doc checker | `verifyPhpConfiguration()` renamed | `NAMES` for the document that names it |
| 004 message checker | error 29001's text changed | `UNDOCUMENTED` 29001 |
| 005 approvals | WO-0003's expiry test, above | `EXPIRED` & `OFFPOLICY` |
| 007 test library | a suite outside the runners; a lifted `shell_exec` left undeclared | `STOPPED.` & exit 4, each |
| 008 `contained.sh` | no root; no bubblewrap; a write to the tree & `/etc`; a connection | 64; 69; read only; refused, only `lo` up |
| 009 `contained-install.sh` | no root; no `/DATA` | 64; 66 |
| 010 `assemble-example.sh` | a folder that exists; a relative folder; an unknown example; outside the kit | 73; 64 each; nothing made |
| 011 test_events | a kind of one word accepted | 4 of 440 failed |
| 012 test_events_load | a core of another version not refused | 1 of 27 |
| 013 test_events_engine | the Event Core named wrongly | 4 failed, stopped |
| 014 test_kernel | DEL left in printable text | 2 of 170 |
| 015 test_kernel_without_engine | a refused command answering 0 | 2 of 11 |
| 016 test_install | edge fetching master again | 1 of 72 |
| 017 test_schedule | `listener` allowed as a timer name | 3 of 201 |
| 018 test_quarantine | a quarantine identifier unanchored at its end | 1 of 176 |
| 019 test_starter | engine.php's Environment Core pin left at v4.3.3 | failed & stopped, naming both versions |
| 020 test_identity | a carriage return kept in an account entry | 1 of 50 |
| 021 test_depends | an equal patch version refused | 1 of 97 |
| 022 test_approvals | an approval lapsing on its expiry day | 3 of 102 |
| 023 test_gate | a program's name no longer checked | 2 of 149 |
| 024 test_contract | one strict value left out | 10 of 34 |
| 025 test_pages | an interface name unanchored at its end | 1 of 54 |
| 026 test_storage | `..` accepted as a name | 4 of 237 |
| 027 test_encryption | a count written most significant byte first | 4 failed, stopped |
| 028 test_userkeys | a disable not moving the Generation on | 1 of 65 |
| 029 test_limits | a threshold of 0 sweeping | 4 of 31 |

Two first plants were not caught, & are recorded rather than replaced quietly. test_gate passed 149 of 149 with the allowlist's version pattern unanchored at its end, a limit now in its entry. test_userkeys passed 65 of 65 with the Generation increment taken out of the branch `--account --password` runs, so the promise `-h` makes for it is held by no suite: NCR-0014.

### Traceability

- All 14 files appear in, or are covered by, the CHANGELOG entry, & every line of it matches a change. `README.txt` & `Documentation/Build/Tests/README.txt` are among the documents its fifth line names: the first says the default branch & moves its version rows, & the second records the runs.
- Stamps: engine.php v5.1.1 → v5.1.2, the Environment Core v4.3.3 → v5.1.2, the Setup Core v5.1.0 → v5.1.2 & config-template.php v5.1.0 → v5.1.2. Each is SOP-005 rule 1's next PATCH & rule 2's release number, & the notes name each with its rule.
- Pins: engine.php's Environment Core pin, both examples' Engine & Setup Core pins, test_starter's `-v` rows & README's rows all moved. Both code checkers' `pins` check holds them, & failed when one was planted stale.
- The examples' entry points changed only for their pins & kept their own stamps, as rule 2 now says. config.php's minimum stays v5.1.0, because no required setting changed, as rule 3 says.

### Drift

`TOOLS/drift_check.py` with the release tree as `HRProprietary`, beside fresh clones of HRConvert2 `84bf094`, HRCloud3 `8509e30`, HRProtect `d650759` & ScanCore `e943097`: **0 failures**, & two UNRECON lines, HRProtect's `ur`-stamped doc & message checkers, declared & not this release's. The release touches none of the six shared tools.

### Embargo read

Read against the open embargoes the Owner listed: the status notes, the CHANGELOG entry & every changed line, whole; each of the 14 files, searched whole for what the open embargoes concern, with every hit read in context, since a drop-in publishes whole files; & the 30 approval records in the release tree, each searched whole, with every audited section's conditions & audit answers read. The drop-in itself carries no approval record. The approval records refer to none of the open embargoes. One matter went to the Owner privately on 2026-12-10, & is ground 3 of HOLD-0001.

The notes' *Embargo* line is out of date: the one embargo it names, v5.1.1's framing fix, was published on 2026-12-09 as [GHSA-m3wr-pvgw-v8p9](https://github.com/zelon88/HRProprietary/security/advisories/GHSA-m3wr-pvgw-v8p9), & the line does not match the Owner's list for this inspection. This record names no open embargo, & its count is not given.

### Diff read

Every changed line of the 14 files was read, none sampled: 40 hunks & 130 lines added or removed, by `diff -ru` of the base & the release tree.

- `resolveUpdateTarget()`: edge's address alone changed, to `archive/HEAD.tar.gz`. latest & a tag resolve as before, & only latest asks the network. The Setup Core's `downloadUpdatePackage()` fetches it with `curl -q -L -f -s` & `escapeshellarg()`, & the update takes the one top folder the archive holds, or raises 29012.
- engine.php, config-template.php & the two examples: stamps, pins & the `-h` line. The documents: wording, the README's upgrade rows & the test record.
- test_install Part 17 holds the two addresses & a tag, & that neither asks the network. test_starter's rows follow the stamps. Both held their faults when planted.
- Every new comment is a complete sentence. No function, message, setting or input was added.
- The archive address returned 403 from this workspace's proxy, so `archive/HEAD.tar.gz` was not fetched here either.

### Open items

- **NCR-0004:** the canon fix is present & held by test_install. HRProtect, HRConvert2 & HRCloud3 still build edge's address on master, line 482 of each Environment Core. HRProtect's & HRProprietary's default branch is `main`, & HRConvert2's & HRCloud3's `master`. The NCR rightly stays open until HRProtect syncs.
- **NCR-0010:** the Evidence's runner & planter are still workspace-only. This inspection used registered tools alone, & declares every fault it planted, in the register.
- **NCR-0012:** `hrconvert2-approvals.py` was run with `--check` & `--states` only.
- **NCR-0009** & **CAPA-0002** are not this release's. NCR-0014 adds one promise to CAPA-0002's list.
- No other hold was open.

### Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 7 | The release was handed off as carrying WO-0003's renewals, & carries none: no approval record is in the archive, every approval in the tree is the base's & expires on 01/01/2027, & the notes name WO-0002 alone. No renewal can be checked for its version, expiry or agreement across records. | Major | Yes, HOLD-0001 |
| 8 | The status notes show no approval of any WO-0003 batch by the Owner. Their approval line of 12/10/2026 names none. | Major | Yes, HOLD-0001 |
| 9 | A matter sent to the Owner privately on 2026-12-10. | Recorded privately | Yes, HOLD-0001 |
| 10 | On the release tree, batches A to D hold no lapsed or invalid approval today, & 30 sections never audited across 13 dependencies, none explained. Every current approval lapses together on 2027-01-02, seen with the clock moved, & `--check` warns of none beforehand. This is R-001 & WO-0003's work, not this release's. | Major | No |
| 11 | The Evidence names no tool by register ID & gives no tool's own command, as SOP-005 has asked since 2026-12-09. The notes were written on 2026-12-08. Every count was re-run here by registered tools, by ID. | Minor | No |
| 12 | ScanCore's check & test are registered nowhere, so that Evidence line does not count. The release changes nothing of ScanCore's. | Minor | No |
| 13 | The status notes' *Embargo* line is out of date, as above. Correct it before the notes are published. It supersedes finding 4, whose embargo has since been published. | Minor | No |
| 14 | `--account --password` promises to end every sign in made with the old password, & no suite holds it. Not this release's. NCR-0014. | Minor | No |
| 15 | test_gate does not hold the end of the allowlist's version pattern. Recorded in T-HRPROPRIETARY-023's limits. | Minor | No |
| 16 | As findings 3 & 5: WO-0002's live test was not run, by the Owner's direction, & the address was not fetched here; no browser or HTML run, & no page, UI or language file is among the 14. | Minor | No |
| 17 | Procedure gaps this inspection met: nothing holds a hand-off against its archive; a re-inspection cannot change a record's header; SOP-007 reads two ways on a PENDING tool; December calibrations last weeks; WO-0003 names the wrong lapse day. NCR-0013. | Minor | No |

### Decision

**HOLD, [HOLD-0001](../HOLDS/HOLD-0001.md).** Drop-in 44 matches its Evidence: every gate, every suite on both assemblies, the drift check, & two of its four planted faults, re-planted, all from tools calibrated in this inspection. It does not carry what it was handed off as carrying. The archive holds no approval renewal, & the status notes record no batch approved by the Owner, so WO-0003's renewals are not in this release. A pass would let it be pushed as though they were, with every approval still due to lapse on 2027-01-02. A further matter went to the Owner privately. The hold is released by correction when the archive & the hand-off agree, through the renewals delivered & inspected or the hand-off corrected, & when the Owner has disposed of the private matter, as HOLD-0001 sets out.
