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
