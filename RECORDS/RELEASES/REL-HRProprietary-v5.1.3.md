# REL-HRProprietary-v5.1.3

**ID:** REL-HRProprietary-v5.1.3
**Product:** HRProprietary (canon Engine kit) v5.1.3
**Engine:** v5.1.2, canon, stamped plainly. No Engine component changed, so none takes v5.1.3.
**Result:** PASS
**Inspected:** 2026-12-10
**Inspector:** Claude Opus 5.5 at maximum effort, as the Owner stated in the hand-off, in a fresh chat.
**Built by:** Claude Opus 5.5 at maximum effort, in the chat that built v5.1.2, with one context compaction on 2026-12-08 & none this round, from the status notes
**Scope:** Patch: 6 files changed over the base, 16 in the archive. Steps 1 to 7, every suite on both assemblies, & T-HRPROPRIETARY-006 calibrated. Step 8 does not apply: the Owner plans no tag for this release.
**Linked:** NCR-0009, NCR-0010, NCR-0013, NCR-0015, T-HRPROPRIETARY-006

## Received

- `HRProprietary-dropin-46-v5.1.3-final.tar`, SHA-256 `47cbd612d6a3d7ea69a416e539c61873b088d80b85a15511254df4826e9e64e8`. 16 files: v5.1.2's 14, `Documentation/Build/bisect.sh` & `Documentation/ABOUT_NETWORK_ISOLATION.txt`. No mode is group or other writable. **It holds no dependency approval record.**
- Drop-in 45, the pre-test archive, was attached first by mistake. The Owner withdrew it before it was unpacked, & it was not inspected.
- The status notes, `HRPROPRIETARY_V513_STATUS.md`, with Evidence. They carry no approval line.
- The Owner's approval, given in this inspection's chat in place of a line in the notes, as stated: *Justin Grimes (zelon88) approved for QC 12/10 @ 11:07am.* It came with the Owner's word that the wrong archive had been attached. Drop-in 46 followed at 11:08.
- The CHANGELOG entry: `Documentation/ENGINE_CHANGELOG.txt`, COMMIT 12/09/2026, v5.1.3.
- Canon's reconciliation record, as SOP-005 names it: DEVELOPMENT_NOTES.txt's *BISECT.SH IS CANON. v5.1.3.* & the status notes.
- The stamps: rule 1's next PATCH; rule 2, under which no Engine component changed, so nothing takes v5.1.3 & no pin moves; & bisect.sh keeping v4.0.0, which the notes leave to the Owner. Finding 1.
- The tools: TR-HRProprietary's 28 CALIBRATED entries, & T-HRPROPRIETARY-006 `bisect.sh`, PENDING, which the Evidence relies on. It is calibrated below. ScanCore's check & test, which the Evidence names, are registered nowhere. Finding 4.
- The hand-off: base `main` at `8b6ee18`, which is v5.1.2. No dependency approval renewals, which are v5.1.4's, so a changed approval record is a finding. The Owner's list of open embargoes, given privately, which no public record may identify. No tag is planned. Evidence counts only from TR-HRProprietary's tools, by register ID. Fix nothing.
- The base. The hand-off names `8b6ee18`. The notes name `6235cad`, as they were written before v5.1.2 was pushed. Both were built with `git -c tar.umask=022 archive`. Drop-in 46 replayed over each gives the same tree, byte for byte & mode for mode. Over `8b6ee18` it changes exactly the six files the notes name, & its other ten are the base's byte for byte.

## Gates, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, on assemblies T-HRPROPRIETARY-010 made from the release tree & from `8b6ee18`. Ubuntu 24.04.5, PHP 8.3.6, Python 3.13.18, bubblewrap 0.9.0. Every gate's output on the release matched the base's line for line, except the doc checker's line numbers on the Starter.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php`, Example & Starter | Every check passed, both | Passed, both | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Example | Every check passed | Passed | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py`, Starter | 38 findings, the base's names. 8 line numbers moved | 38, the same names. "One line number" moved | ✓, but see finding 3 |
| T-HRPROPRIETARY-005 `--check`, Example | 93 findings, the base's | 93 | ✓ |
| T-HRPROPRIETARY-005 `--check`, Starter | 51 findings, the base's | 51 | ✓ |

T-HRPROPRIETARY-005 `--states` on the release gives the base's states line for line on both assemblies. On the Example's: 136 sections, 43 current & 93 never audited, none lapsed & none invalid.

## Suites, as re-run by the Inspector

Inside T-HRPROPRIETARY-008, & test_starter inside T-HRPROPRIETARY-009, from the release tree's assemblies. Every suite loads T-HRPROPRIETARY-007.

| Suite | Checks | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRPROPRIETARY-011 test_events | 440 | Pass | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass | ✓ |
| T-HRPROPRIETARY-014 test_kernel | 170; 172 with v4.3.1, `5e3ebc6`, named | Pass | ✓, see note |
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

Notes:

- **test_kernel at 172.** The "v4.3.0 kit" the Evidence names is in no repository. The Inspector named HRProprietary `5e3ebc6`, v4.3.1, as v5.1.2's Inspector did, & got 172 of 172.
- **The upgrade test** is the replay under *Received*: over either base, the drop-in gives one tree, & every gate & suite ran from it.
- **Planted faults.** The Evidence plants one, in bisect.sh. It was planted again below.
- **Browser & HTML runs.** Not run by the team, with a reason that holds: the six changed files are five documents & a probe, & no page, UI or language file is among them.

## Calibration under SOP-007

T-HRPROPRIETARY-006 `bisect.sh`, the release's copy, in a scratch copy of the release tree, run by its registered command: `sudo bash Documentation/Build/bisect.sh any.docx`, as root, with LibreOffice 24.2.7.2, bubblewrap 0.9.0, the `www-data` account & a one-page `.docx` LibreOffice wrote for the purpose.

| Run | Seen |
| :--- | :--- |
| As released | Stages 1, 3, 5, 6 & 7 converted, a 9443 byte PDF each. Stages 0, 2 & 4 failed, LibreOffice aborting with signal 6. It ended `FIRST PASS.  1  + WHOLE /etc read only (diagnostic, over permissive)` & exited `0`. |
| Planted: `--ro-bind /usr /usr` taken out of its base | Stages 0 to 6 each printed `RESULT   FAIL` & `bwrap: execvp /usr/bin/soffice: No such file or directory`. Stage 7, the control, converted. It ended `FIRST PASS.  7  NO SANDBOX, control` & exited `0`. |
| Put back, byte for byte | As released, stage for stage. |
| No file, & a file that does not exist | The usage line, naming `bisectSandbox2.sh`, & exit `1`, each. |

The runs agree with the Evidence & with the entry's *Can fail* line. Each stage's own line says what it saw & why, so a less capable model can act on it, as long as it reads those lines & not `FIRST PASS.`, which named a stage marked over permissive while stage 3 also converted. The entry's limits & ABOUT_NETWORK_ISOLATION.txt both say so. **CALIBRATED on 2026-12-10. Expires 2027-01-01.** Recorded in its entry. The three work folders it left in `/tmp`, mode `0777`, were removed afterwards, as it prints.

## Traceability

- Six files differ from `8b6ee18`:
  - `bisect.sh`: the CHANGELOG's third line. It is git blob `cc66b3c`, the blob HRConvert2 holds at `84bf094`, mode 644 in both, & its header says v4.0.0, as the line says.
  - `ABOUT_NETWORK_ISOLATION.txt`: the fourth line.
  - `ENGINE_CHANGELOG.txt`: the entry itself.
  - `DEVELOPMENT_NOTES.txt`, canon's reconciliation note; `README.txt`, the Build folder's list, a history line & an upgrade line; & `Documentation/Build/Tests/README.txt`, the run record's header, from the v5.1.2 kit to the v5.1.3 kit. The entry names none of the three. The notes explain each, & none is code.
- Every line of the entry matches a change. "No part of the Engine changed" holds: nothing under `Resources/` or `Example/` differs from the base.
- Stamps: nothing stamped moved. engine.php, the Environment & Setup Cores & config-template.php stay v5.1.2, & README's rows with them. The examples' entry points keep v4.3.0 & v4.3.2. That is rule 2 for every Engine component. bisect.sh is finding 1.
- Pins: none moves, because no pinned component changed. Both code checkers' pin checks passed.
- config.php's minimum is unchanged, because no setting changed.
- **No approval record changed.** None is in the archive, & T-HRPROPRIETARY-005's `--check` & `--states` on the release are the base's line for line, as the hand-off expects.

## Drift

`TOOLS/drift_check.py` with the release tree as `HRProprietary`, beside fresh clones of HRConvert2 `84bf094`, HRCloud3 `8509e30`, HRProtect `d650759` & ScanCore `e943097`: **0 failures**, & two UNRECON lines, HRProtect's `ur`-stamped doc & message checkers, declared & not this release's. None of the six shared tools differs from the base.

`drift_check.py` is Purple_Team's own & is registered in no TR file, so under the hand-off its result is this step's reading, not counted evidence. Purple_Team's negative tests, 30 of 30, passed in this inspection. NCR-0015.

The manifest does not list bisect.sh yet, as the notes expect. Its blob was compared directly: it is HRConvert2's. HRCloud3 & HRProtect carry none.

## Embargo read

Read against the Owner's private list of open embargoes: the status notes, the CHANGELOG entry, every changed line of the six files, & bisect.sh whole. Nothing this release adds or changes refers to any of them. The other ten files are the base's byte for byte, so the release publishes no line `main` does not already hold.

The notes' *Embargo* line does not match the Owner's list for this inspection. Finding 6. This record names no open embargo, & its count is not given.

## Diff read

Every changed line was read, none sampled: 7 hunks in the five documents, 33 lines added & 7 removed, by `diff -ru` of the base & the release tree, & bisect.sh's 128 lines whole.

- **bisect.sh** is what its entry says. It runs as root & hands LibreOffice to the web server's account through `su`, under bubblewrap with a base of its own in seven stages, & with no sandbox in the eighth, the control. It defines no function, reaches no network & takes no input but the file it is given. It writes only in its work folder in `/tmp`, which it leaves at mode `0777` & open to every local account, a limit its entry & the notes' brief both state. The Engine & installations never run it, & no gate reads it: the code checkers read PHP. Its header is HRConvert2's, its usage line names `bisectSandbox2.sh`, & its closing hint, "add:  --strace  is not available, so instead", does not read as a sentence. Each is kept byte for byte so that canon & HRConvert2 hold one copy, & DEVELOPMENT_NOTES.txt makes reworking it a work order of its own. Recorded, not a finding.
- **ABOUT_NETWORK_ISOLATION.txt.** The new paragraph says what the Inspector saw bisect.sh do: stages not in order of width, `FIRST PASS.` naming a wider stage than one that also converted, & a probe written for LibreOffice. It keeps an older claim. Finding 8.
- **The Example's convertCore.php**, lines 1821 & 1822, still says the probe removes one permission at a time. Finding 7.
- **README, DEVELOPMENT_NOTES, the CHANGELOG & the run record:** wording, a history line, an upgrade line & a header. Every new sentence is complete.
- No function, message, setting, input or pin was added, so none of AUD-0003's unchecked rules is engaged. No security control changed, as the notes' brief says.

## Open items

- **NCR-0009:** canon's step is here. bisect.sh is in canon, byte for byte, registered as T-HRPROPRIETARY-006 & calibrated above. The NCR rightly stays open: HRProtect & HRCloud3 each cite it at line 172 of ABOUT_NETWORK_ISOLATION.txt & carry none. Its *Products* line names HRProtect & not HRCloud3. For the Quality Manager, with the drift manifest's new `shared` line the notes ask for.
- **NCR-0010:** the Evidence's runner & fault planter are still workspace-only, as the notes say. This inspection used registered tools alone, & declares the one fault it planted.
- **NCR-0012:** `hrconvert2-approvals.py` was run with `--check` & `--states` only.
- **NCR-0013:** its first item, met again mildly. The hand-off's base & the notes' differ because v5.1.2 was pushed in between, & the replay shows it changes nothing. The hand-off's other claim holds against the archive: it carries no renewal & no approval record.
- **NCR-0004, NCR-0006, NCR-0014, CAPA-0001 & CAPA-0002** are not this release's.
- No hold is open. HOLD-0001 was released by correction on 2026-12-10.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | bisect.sh keeps HRConvert2's stamp, v4.0.0. SOP-005 rule 2, read literally, gives every component whose file changed the release's number, & v5.0.1 restamped the checkers it changed. The Quality Manual, section 7, leaves a published stamp to the Owner. The notes name the question as the Owner's & record no ruling. Keeping v4.0.0 changes no published stamp, which no one else may do. The Owner's call before the push. A restamp is re-inspected for its version rows & pins only, under rule 5. Systemic: NCR-0015. | Minor | No |
| 2 | The Evidence names no tool by register ID & gives no tool's own command, as SOP-005 asks. Every count was re-run here by registered tools, by ID. NCR-0010. | Minor | No |
| 3 | The Evidence says the document edit moved one line number among the doc checker's 38 Starter findings. Eight moved: one in ABOUT_NETWORK_ISOLATION.txt, by the rewritten paragraph, & seven in DEVELOPMENT_NOTES.txt, nine lines down, by the new note. The count & the names match, against `8b6ee18` & against `6235cad`. | Minor | No |
| 4 | ScanCore's check & test are registered nowhere, so that Evidence line does not count. The release changes nothing of ScanCore's. | Minor | No |
| 5 | The status notes are out of date: they name `6235cad` as the base & say v5.1.2 is not pushed, & they call TR-HRProprietary's 29 tools PENDING. v5.1.2 has been `main` at `8b6ee18` since 2026-12-10, & 28 of the tools were calibrated that day. The replay shows no effect on the tree. Correct the notes before they are published. | Minor | No |
| 6 | The status notes' *Embargo* line does not match the Owner's list for this inspection. Correct it before the notes are published. | Minor | No |
| 7 | The kit's Example still describes bisect.sh as removing one permission at a time, in convertCore.php at lines 1821 & 1822, against the corrected document. The notes declare it HRConvert2's code, for HRConvert2 to correct, & the kit takes it at its next sync. | Minor | No |
| 8 | ABOUT_NETWORK_ISOLATION.txt still says, under *NOTHING ABOUT A SANDBOX PROFILE IS GUESSED.*, that getSandboxProfiles() records bisect.sh's result for each tool, & the Example's comment says every entry was arrived at by bisection. The probe is written for LibreOffice & must be edited for any other tool, & the Evidence shows it run for LibreOffice alone. No document in the release tree, or in HRConvert2 at `84bf094`, records a run for any other profile. The claim predates v5.1.3, which narrowed the description & kept it. Record the other profiles' runs, or say how each was found. | Minor | No |
| 9 | WI-003 step 4's instrument, `drift_check.py`, is registered in no TR file, though its output is in every release record, so a hand-off counting only registered tools leaves the step uncounted. Systemic: NCR-0015. | Minor | No |

## Decision

**PASS.** Drop-in 46 over `8b6ee18` changes the six files its notes name & nothing else, & replays to the same tree over `6235cad`. Every gate & every suite the Inspector re-ran, on both assemblies & by registered tools, matched the Evidence's counts. The one planted fault the Evidence relies on was planted again & caught, & T-HRPROPRIETARY-006 is calibrated. No Engine component, pin, setting or approval record changed, drift is clean, & nothing the release adds refers to an open embargo. NCR-0009's canon step is in place. The nine findings are minor. Finding 1 is a stamp the Owner may still change before the push, & the rest are documents, evidence wording & procedure gaps, none of which shows the archive failing to conform.
