# TR-HRProprietary Tool Register

**Product:** HRProprietary, the canon Engine kit
**Repository:** https://github.com/zelon88/HRProprietary
**Owning chat:** Canon, the HRProprietary chat
**Last updated:** 2027-01-01, by the Quality Manager, with *The smoke set*, as canon's Lead chose it for v5.2.2. Before that 2026-12-29, by the Quality Manager, with the own faults [REL-HRConvert2-v4.5.0](../../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md) planted in 001 & 004. Before that 2026-12-26, by the Quality Manager, at v5.2.1's push, with the calibrations of the 42 copies v5.2.1 changes or adds, from REL-HRProprietary-v5.2.1. Before that 2026-12-25, by the Canon chat, with v5.2.1's delivery. Before that 2026-12-23, by the Quality Manager, at v5.1.7's push. Before that 2026-12-22, by the Inspector for [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md), on its re-inspection, with the calibrations of the 22 copies v5.1.7's corrected delivery changes or adds. Before that the same day, by the Canon chat, with that delivery. Before that the same day, by the Inspector for [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md), with the calibrations of the 21 copies v5.1.7's delivery changes or adds. Before that 2026-12-21, by the Canon chat, with v5.1.7's delivery. Before that the same day, by the Quality Manager, at v5.1.6's push. Before that the same day, by the Inspector for [REL-HRProprietary-v5.1.6](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.6.md), with the calibrations of T-HRPROPRIETARY-019's v5.1.6 copy, 030 & 031, & by the Canon chat, with v5.1.6's delivery, & 2026-12-18, by the Quality Manager, at v5.1.5's push, & its expiries by MN-0006 the same day

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md). Every entry was first held at commit `5c3eb017bbd68326851e852eef17d58e34956db6`, the merge of canon v5.1.4, & each push since has moved them, as below. Each tool's file at the commit its entry names is byte for byte the copy calibrated. Canon's v5.1.2, v5.1.3 & v5.1.4 were pushed on 2026-12-10, as `eaf8d29`, `85e2236` & `5c3eb01`.

**v5.1.5, pushed,** changed two tools, T-HRPROPRIETARY-019 & T-HRPROPRIETARY-028. Every entry was then at commit `b8c53ea499bdaae813654f73a17fd1a8d0ec77a5`, HRProprietary v5.1.5, merged by #24 as `5775f81`, whose tree is `444efbc`, the tree [REL-HRProprietary-v5.1.5](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.5.md) inspected. The other 27 tools are the same blob at `5c3eb01` & at `b8c53ea`. Before the push, 019's & 028's v5.1.5 copies were named by the drop-in `HRProprietary-dropin-v5.1.5-final.tar`, SHA-256 `cb273bb08b5471b34c8cff3e15cd651dc3f7d3b4c52d42e7a701a491b4ef161e`.

**v5.1.6, pushed,** changed one tool, T-HRPROPRIETARY-019, & added two, T-HRPROPRIETARY-030 & T-HRPROPRIETARY-031, by [WO-0010](../../WORK_ORDERS/WO-0010_MODEL_PIPELINE_GATE.md) & [WO-0011](../../WORK_ORDERS/WO-0011_ROOT_SANDBOX_PROC_SYS.md). Every entry was then at commit `85ba8d5d424cee804874f5924de875a8434c38df`, HRProprietary v5.1.6, merged by #26 as `fc58f42`, whose tree is `1fb43ca`, the tree [REL-HRProprietary-v5.1.6](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.6.md) inspected. The other 28 tools are the same blob at `b8c53ea` & at this commit. Where an entry says "the delivery", it means Town_Archive's `canon/v5.1.6-final`, commit `d2bfa7d32a23897d9f0249e63d0ae77b9efe3cb4`, which has the same tree. The three entries' counts & *Can fail* lines are from runs on a `git -c tar.umask=022 archive` of it on 2026-12-21.

**v5.1.7's held delivery,** which was never pushed, renames five tools, changes twelve more & adds four, T-HRPROPRIETARY-032 & 033, which HRCloud3 brought to its copy of the Engine, & T-HRPROPRIETARY-034 & 035, the freeze's. The delivery is Town_Archive's `canon/v5.1.7-final`, commit `c003eb555bdba5a7a0d1b45bdd1ea67b689b04a1`, tree `ba0105ef973b915563bf4695e5d8502272450cf2`, which moved forward from `358200f` by candidates 7 & 8. Each entry it changes or adds names its blob & SHA-256 there. Each was PENDING for that copy, as SOP-007 asks before the push, & was calibrated on 2026-12-22 by the Inspector for [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md), which holds the delivery, [HOLD-0009](../../RECORDS/HOLDS/HOLD-0009.md). A copy the corrected delivery changes was PENDING again, & is calibrated in that copy too, as below. Its counts & *Can fail* lines are from runs on 2026-12-22 on a `git -c tar.umask=022 archive` of `canon/v5.1.7-c8`, `0247f13`, whose tools are the delivery's byte for byte: the delivery differs from it in the tests' `README.txt` & one sentence of `DEVELOPMENT_NOTES.txt` alone, & each count is candidate 6's run's but those of the three suites candidates 7 & 8 changed & the two they added. The other 14 tools are the same blob in the delivery as at `85ba8d5`. Purple_Team ASP-0005 gave the five checkers the Engine's names, `engine-*`. Each old name is kept one release as a wrapper that runs the new tool with the same arguments, & is no tool of its own.

**v5.1.7, corrected, & pushed.** Every entry was then at commit `bf5b46d657eb73684e486dba2b88fb1b10f72730`, HRProprietary v5.1.7, merged by #27 as `457427e`, whose tree is `2b193d7`, the tree [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md) passed. The five checkers have the Engine's names there, & each old name is a wrapper for one release. It changes 17 tools & adds five, T-HRPROPRIETARY-036 to 040, the last two of them HRConvert2's suites with canon's marks. **The corrected delivery** is Town_Archive's `canon/v5.1.7-final`, commit `c86ccaaddadb6ae6bd366f9a423b0d1f295962c1`, tree `2b193d718aba833858b667a794b685bc01fcf77f`. It moved forward from `c003eb5`, which HOLD-0009 holds & which every entry below calls *the delivery*. Each entry it changes or adds names its blob & SHA-256 there. Each was PENDING for that copy, as SOP-007 asks before the push, & was calibrated on 2026-12-22 by the Inspector for [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md), on its re-inspection. Its counts & *Can fail* lines are from runs on 2026-12-22 on a `git -c tar.umask=022 archive` of `7b48dda`, the commit before it, which differs from it in the tests' `README.txt` alone.

**v5.2.1, pushed.** Every entry is at commit `9a7eb95ef3a471025fbf3c9dae446242ea38000b`, HRProprietary v5.2.1, merged by #28 as `896f239`, whose tree is `db368e9`, the tree [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md) passed. Each blob was compared there. On 2026-12-25 its Inspector calibrated the 42 copies it changes or adds, each as its *Calibrated* says: 33 on a fault their team declared, four seen to refuse or fail as they should, & five on a fault of the Inspector's own. WI-003's own fault waits for the next Inspector who runs each of the other 37, & 35 of them since [REL-HRConvert2-v4.5.0](../../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md) planted its own in T-HRPROPRIETARY-001 & 004. It changes 27 tools & adds 15, T-HRPROPRIETARY-041 to 055, by [WO-0021](../../WORK_ORDERS/WO-0021_CANON_NEXT.md) & part 1 of [WO-0024](../../WORK_ORDERS/WO-0024_CANON_AFTER_V518.md). It holds v5.1.8 whole, which was finished & never released by itself. **The delivery** is Town_Archive's `canon/v5.2.1-final`, commit `25edbc27e79a33e19fd55433d7b672021a80739a`, tree `db368e9ad3c882d133182d77370a8db809571bf3`. Each entry it changes or adds names its blob & SHA-256 there, & was PENDING for that copy, as [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md) asks before the push. The other 13 are the same blob as at v5.1.7's push.

- **The counts** are what each suite said on 2026-12-23 in the test cell, T-PURPLE-010, on an archive of `93ec4c4`, the final before this one. Town_Archive's `NOTES/HRProprietary/v5.2.1/suites.txt` lists them. Every tool & every line of code is the same in both, because the delivery changes approval records alone. They are here to be compared with. **The evidence for the release is the Inspector's own run on the delivery,** [MN-0019](../../MEETINGS/MN-0019.md).
- **Every *Can fail* line for the delivery** is of 2026-12-23, as v5.1.8 & the corrections after it were built. Where it names a fault by a number, T-HRPROPRIETARY-052 planted it. *On this copy* means the same blob. Seven tools moved once more after v5.1.8, T-HRPROPRIETARY-007, 019, 029, 031, 036, 038 & 040, & the line of each says what moved.
- **`Documentation/Build/engine-faults.txt` declares the faults, 159 at v5.2.1,** so an Inspector may plant the same ones. On 2026-12-25 the text each one replaces was looked for in the delivery's files, & was there exactly once, so the planter refuses none. Nothing was planted that day.
- **No fault is declared for these of v5.2.1's:** T-HRPROPRIETARY-009, 010, 036, 038, 042 to 045 & 052. What is planted in T-HRPROPRIETARY-005, 007 & 053 is another suite's to catch. Each entry says which, or what it was seen to fail on, or what an Inspector planted before.

Canon owns the shared Engine tools, so this register holds every test & tool a product carries as a canon copy: six checkers, a sandbox probe, the suites' library, two contained runners, the example assembler, the fault planter, 38 suites, & HRDyno's three harnesses & two suites, which go into no product. That is 55 tools, from v5.2.1. A product registers none of them for its own copy.

**Moved on 2026-12-11**, by the Quality Manager, under [NCR-0021](../../RECORDS/NCR/NCR-0021.md) item 1. Every entry named `6235cad`, v5.1.1, until then. Between `6235cad` & `5c3eb01` three tools changed, & each is now the copy its Inspector calibrated:
- test_install, blob `3415eec`, v5.1.2's, with Part 17 & 72 checks;
- test_starter, blob `c9baa21`, v5.1.2's, with its version rows moved;
- `bisect.sh`, blob `cc66b3c`, taken into canon by v5.1.3.

The other 26 are the same blob at both commits. *Calibrated* lines that say "over `6235cad`" describe where the Inspector worked, & stay as written.

**Left out**, each for a reason:
- `Documentation/Build/hrconvert2-release-fetch.sh` is runtime code. The Dependency Core runs it to fetch & check a release binary a manifest entry names, & it measures nothing for a release.
- `Documentation/Build/add_to_engine_documents.py` writes an application's lines into the kit's documents, & measures nothing.
- `Documentation/Build/index.html` & `Documentation/Build/Tests/index.html` keep a web server from listing the folders.
- `Documentation/Build/Tests/README.txt` is a document. Its run record says what was run; the runs are the evidence.
- `scancore-check-cli.php` & `scancore-test-cli.php`, under `Resources/Pipelines/ScanCore/ScanCore/Documentation/Build`, are ScanCore's. Canon bundles ScanCore v2.0.0 as tagged, & ScanCore registers its own tools.
- Browser & HTML validation runs. No repository holds one yet ([AUD-0003](../../RECORDS/AUDITS/AUD-0003_CONVENTIONS_COVERAGE.md), [ASP-0009](../../ASPIRATIONS/ASP-0009_BROWSER_SUITE_IN_REPOSITORY.md)).

No "Can fail" line below is a calibration. Each names a fault the Canon chat planted in a scratch copy, never in a repository, & saw the tool fail on, with the date & the copy it was seen on. Where that copy differs from this commit's, the line says how. Two lines record a failure nobody planted, & say so. Every other line says "Not yet shown."

**Calibrated on 2026-12-10.** The Inspector for REL-HRProprietary-v5.1.2 calibrated, under WI-003, the 28 tools that release's Evidence relies on, every one but `bisect.sh`, in scratch copies of drop-in 44 over `6235cad`. Each was seen to pass the tested tree, to fail on a planted fault it exists to catch, & to pass again with the file put back byte for byte, & each failure named its check & what it saw. Each entry's *Calibrated* line declares its fault, so another Inspector can plant the same one. The Inspector for REL-HRProprietary-v5.1.3 calibrated `bisect.sh` the same day, in a scratch copy of drop-in 46 over `8b6ee18`. Every calibration expires on 2028-01-01, under SOP-007 & MN-0006.

## Summary

**Expiry, 2026-12-18.** By [MN-0006](../../MEETINGS/MN-0006.md), a calibration given on or after 1 November expires on 1 January of the year after next. Every calibration here was given in December 2026, so each expires on 2028-01-01.

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-HRPROPRIETARY-001 | `Documentation/Build/engine-check.py`, was `hrconvert2-check.py` | Checker | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-002 | `Documentation/Build/engine-check.sh`, was `hrconvert2-check.sh` | Checker | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-003 | `Documentation/Build/engine-doccheck.py`, was `hrconvert2-doccheck.py` | Checker | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-004 | `Documentation/Build/engine-messages-cli.php`, was `hrconvert2-messages-cli.php` | Checker | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-005 | `Documentation/Build/engine-approvals.py`, was `hrconvert2-approvals.py` | Checker | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-006 | `Documentation/Build/bisect.sh` | Probe | CALIBRATED | 2028-01-01 |
| T-HRPROPRIETARY-007 | `Documentation/Build/Tests/testlib-cli.php` | Harness | CALIBRATED, & v5.1.7's copy, in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-008 | `Documentation/Build/Tests/contained.sh` | Harness | CALIBRATED | 2028-01-01 |
| T-HRPROPRIETARY-009 | `Documentation/Build/Tests/contained-install.sh` | Harness | CALIBRATED, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-010 | `Documentation/Build/Tests/assemble-example.sh` | Harness | CALIBRATED, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-011 | `Documentation/Build/Tests/test_events-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-012 | `Documentation/Build/Tests/test_events_load-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROPRIETARY-013 | `Documentation/Build/Tests/test_events_engine-cli.php` | Suite | CALIBRATED, & v5.1.7's copy, in the corrected delivery | 2028-01-01 |
| T-HRPROPRIETARY-014 | `Documentation/Build/Tests/test_kernel-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-015 | `Documentation/Build/Tests/test_kernel_without_engine-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROPRIETARY-016 | `Documentation/Build/Tests/test_install-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROPRIETARY-017 | `Documentation/Build/Tests/test_schedule-cli.php` | Suite | CALIBRATED, & v5.1.7's copy, in the corrected delivery | 2028-01-01 |
| T-HRPROPRIETARY-018 | `Documentation/Build/Tests/test_quarantine-cli.php` | Suite | CALIBRATED, & v5.1.7's copy, in the corrected delivery | 2028-01-01 |
| T-HRPROPRIETARY-019 | `Documentation/Build/Tests/test_starter-cli.php` | Suite | CALIBRATED, v5.1.6's copy, this commit's, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-020 | `Documentation/Build/Tests/test_identity-cli.php` | Suite | CALIBRATED | 2028-01-01 |
| T-HRPROPRIETARY-021 | `Documentation/Build/Tests/test_depends-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-022 | `Documentation/Build/Tests/test_approvals-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-023 | `Documentation/Build/Tests/test_gate-cli.php` | Suite | CALIBRATED, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-024 | `Documentation/Build/Tests/test_contract-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery | 2028-01-01 |
| T-HRPROPRIETARY-025 | `Documentation/Build/Tests/test_pages-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-026 | `Documentation/Build/Tests/test_storage-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-027 | `Documentation/Build/Tests/test_encryption-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-028 | `Documentation/Build/Tests/test_userkeys-cli.php` | Suite | CALIBRATED, v5.1.5's copy, this commit's, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-029 | `Documentation/Build/Tests/test_limits-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-030 | `Documentation/Build/Tests/test_gate_programs-cli.php` | Suite | CALIBRATED, v5.1.6's copy, & v5.1.7's, in the delivery | 2028-01-01 |
| T-HRPROPRIETARY-031 | `Documentation/Build/Tests/test_sandbox_root-cli.php` | Suite | CALIBRATED, & v5.1.7's copy, in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-032 | `Documentation/Build/Tests/test_administration-cli.php` | Suite | CALIBRATED, v5.1.7's, in the delivery & in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-033 | `Documentation/Build/Tests/test_apps-cli.php` | Suite | CALIBRATED, v5.1.7's, in the delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-034 | `Documentation/Build/Tests/test_pipeline_output-cli.php` | Suite | CALIBRATED, v5.1.7's, in the delivery & in the corrected delivery | 2028-01-01 |
| T-HRPROPRIETARY-035 | `Documentation/Build/Tests/test_listener-cli.php` | Suite | CALIBRATED, v5.1.7's, in the delivery & in the corrected delivery, inside `contained-install.sh`, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-036 | `Documentation/Build/Tests/test_folders-cli.php` | Suite | CALIBRATED, v5.1.7's, new in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-037 | `Documentation/Build/Tests/test_update-cli.php` | Suite | CALIBRATED, v5.1.7's, new in the corrected delivery | 2028-01-01 |
| T-HRPROPRIETARY-038 | `Documentation/Build/Tests/test_pdf_pages-cli.php` | Suite | CALIBRATED, v5.1.7's, new in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-039 | `Documentation/Build/Tests/test_outputs-cli.php` | Suite | CALIBRATED, v5.1.7's, new in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-040 | `Documentation/Build/Tests/test_session_files-cli.php` | Suite | CALIBRATED, v5.1.7's, new in the corrected delivery, & v5.2.1's, this commit's | 2028-01-01 |
| T-HRPROPRIETARY-041 | `Example/HRDyno/Documentation/Build/Tests/test_dyno-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-042 | `Example/HRDyno/Documentation/Build/Tests/test_dyno_engine-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-043 | `Example/HRDyno/hrdyno-start.sh` | Harness | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-044 | `Example/HRDyno/hrdyno-tests.sh` | Harness | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-045 | `Example/HRDyno/Documentation/Build/hrdyno-page-cli.php` | Harness | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-046 | `Documentation/Build/Tests/test_config-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-047 | `Documentation/Build/Tests/test_checkers-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-048 | `Documentation/Build/Tests/test_fallback-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-049 | `Documentation/Build/Tests/test_updater-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-050 | `Documentation/Build/Tests/test_looking_glass-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-051 | `Documentation/Build/Tests/test_headers-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-052 | `Documentation/Build/engine-plant-faults.py` | Harness | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-053 | `Documentation/Build/engine-changelog.py` | Checker | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-054 | `Documentation/Build/Tests/test_sessions-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |
| T-HRPROPRIETARY-055 | `Documentation/Build/Tests/test_container-cli.php` | Suite | CALIBRATED, v5.2.1's, new in it | |

The checkers run from the root of an application assembled from the kit by `assemble-example.sh`, or of an installation. A release runs them inside `contained.sh`, as written below. Counts are this commit's, from a full run on 2026-12-09.

## The smoke set

[SOP-009](../../SOP/SOP-009_PRODUCT_TEAMS.md) *The catalog*. It runs on every candidate, beside what failed on the candidate before it & what covers what changed. Canon's Lead, LEAD-0002, chose it on 2027-01-01, in v5.2.2's requirements, at about five minutes. It first runs on v5.2.2's candidate 4, inside that candidate's whole suite

| Tool | Entry | What it covers |
| :--- | :--- | :--- |
| The five gates, from the Example's assembly | T-HRPROPRIETARY-001 to 005 | The code's shape & pins, the documents, every message, the approvals |
| test_kernel | T-HRPROPRIETARY-014 | The kernel |
| test_checkers | T-HRPROPRIETARY-047 | The checkers |
| test_config | T-HRPROPRIETARY-046 | The configuration utility |
| test_session_files & test_folders | T-HRPROPRIETARY-040 & 036 | What each pipeline reads & writes in a session, & its folders |
| test_sandbox_root & test_limits | T-HRPROPRIETARY-031 & 029 | How a command is sandboxed & limited |
| test_outputs & test_pipeline_output | T-HRPROPRIETARY-039 & 034 | What a tool leaves, & what is taken from it |
| test_fallback | T-HRPROPRIETARY-048 | The next pipeline's try |
| test_sessions | T-HRPROPRIETARY-054 | Sessions, tokens & time zones |
| test_quarantine | T-HRPROPRIETARY-018 | The Quarantine pipeline |
| test_approvals | T-HRPROPRIETARY-022 | Approvals |
| test_starter, from the Starter's assembly | T-HRPROPRIETARY-019 | The Starter's acceptance |
| test_dyno & test_dyno_engine, from HRDyno's | T-HRPROPRIETARY-041 & 042 | HRDyno |

A version's new tests join it once they are registered. v5.2.2 adds test_clamav, test_messages & test_requests, which are registered before its final is inspected.

## T-HRPROPRIETARY-001 `engine-check.py`, was `hrconvert2-check.py`

- **Path:** [`Documentation/Build/engine-check.py`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-check.py), at commit `9a7eb95`. `hrconvert2-check.py` until v5.1.7, where that name is a wrapper. Canon's, stamped v5.0.1.
- **v5.1.7, in the delivery:** blob `e333f0068defeb7d34c59614cb6ceba8ce43e91e`, SHA-256 `3505777fd1bd129dae91ff3172b94a2214af028651f8428c3fe9364a45500b5f`, calibrated for this copy on 2026-12-22, below. Renamed `engine-check.py` by ASP-0005, its header naming the Engine, with a new check, `sandbox`, for convention 22, by WO-0001, & `Resources/Pipelines/UNAPPROVED` passed over by name, by WO-0012. 30 checks. *Can fail:* Seen on 2026-12-21, on the delivery's copy, in scratch copies of candidate 6's archive assembled as the Example, each plant in a copy of its own: WO-0001's five, a plain string handed to `exec()`, a command in backticks, `proc_open()` handed a command another function had from `sandboxCommand()`, a comment saying *is not sandboxed*, & the fixed phrase eleven lines above its call, each reported `SANDBOX` with its file & line, & it exited `1`. Its two that must pass, the OpenSCAD pipeline as it stands & a call that is only text in a string, each passed. `hrconvert2-check.py` is now a wrapper that runs it.
- **v5.1.7, in the corrected delivery:** blob `2181408d9966d5a1fd2566660120614dc171ab2a`, SHA-256 `42666b1dc969643aca01a3cd4b935d2043381dd82141b4b8a84a6ed669cb5622`, calibrated for this copy on 2026-12-22, below. A new check, `tools`, holds each PHP file beneath `Documentation/Build` to the three gates `ABOUT_QUALITY_CONTROL.txt` asks, [NCR-0053](../../RECORDS/NCR/NCR-0053.md) item 2. 31 checks. *Can fail:* Seen on 2026-12-22, on this copy: on the delivery HOLD-0009 holds it reports `TOOLS` three times for `hrconvert2-messages-cli.php`, the three gates that tool had not, & exits `1`. WO-0001's five are each reported again, & its two that must pass, pass.
- **v5.2.1, in the delivery:** blob `df100f9e857a0ec1e73908f4e3424479daa32b34`, SHA-256 `1b965387da28507a4a91b2d955bd18b0d8e1dc4fdbe516bc3619440c15163d05`, calibrated for this copy on 2026-12-25, below. Its `tools` check finds a suite that lifts, runs, reads, writes or loads anything but the library above `requireContainment()`, [NCR-0070](../../RECORDS/NCR/NCR-0070.md). It knows two functions an Example defines by their new names. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E90 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the source, by 29 named checks, for faults a person reading it will not reliably see. It reads the entry point & configuration model from the contract, so any application's tree is checked unchanged. ScanCore is checked with everything else.
- **Run:** `sudo bash Documentation/Build/Tests/contained.sh python3 -I Documentation/Build/hrconvert2-check.py`. Outside the runner, as any user: `python3 -I Documentation/Build/hrconvert2-check.py`. `--list` names the checks, & `--only <name>` runs one.
- **Needs:** Python 3 (3.13.18 used), & the tree's contract, `Resources/Contract/app-engine-config.php`. It writes nothing.
- **Checks:** 29, as `--list` names them. It ends `Every check passed.` on a clean tree, & exits `0`, `1` when any check fails, or `2` when asked something it cannot answer.
- **Can fail:** Not yet shown.
- **Twin:** `hrconvert2-check.sh`, T-HRPROPRIETARY-002, in shell & awk.
- **Limits:**
  - It reads the source & runs none of it, so a fault that only running shows is not seen.
  - It holds the rules its 29 checks name. AUD-0003 lists the conventions no checker holds yet.
  - Its `sandbox` check reads `exec(` & not `\exec(`, & passes the fixed phrase with no reason written after it. Each was planted on 2026-12-22 & passed. The delivery holds neither.
  - Its `tools` check finds `requireContainment()` wherever a suite names it, & not whether anything ran before it. A suite that asked for its runner after its first lift was planted on 2026-12-22 & passed. Every suite of the corrected delivery asks first, read by a script.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. It passed the tested tree. With engine.php's Environment Core pin left at v4.3.3, it reported `PIN       environmentCore.php is pinned at 4.3.3 & declares 5.1.2`, 1 finding, & exited `1`. With the pin put back, every check passed.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `e333f00`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. It passed the tested tree & the Starter's. WO-0001's five, written into `appCore.php`, were each reported `SANDBOX` with their file & line, & it exited `1`: a plain string handed to `exec()`, a command in backticks, `proc_open()` handed what another function had from `sandboxCommand()`, a comment that says *is not sandboxed*, & the fixed phrase eleven lines above its call. A call written inside a string passed. With the Example's Authentication Core pin left at v5.1.6 it reported `PIN       AuthenticationCore is pinned at 5.1.6 & authenticationCore.php declares 5.1.7`. Of the Inspector's own: a command from `sandboxCommand()` written over before it ran was reported `SANDBOX`, & a second `verifyFile()` was reported `DUPLICATE` in a pipeline's folder & passed over in `UNAPPROVED`. Put back, every check passed. Run by its old name, it gave the same output & exit status.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `2181408`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. It passed the tested tree & the Starter's. On the delivery HOLD-0009 holds it reported `TOOLS` three times for `hrconvert2-messages-cli.php`, & exited `1`. WO-0001's five were each reported `SANDBOX` with their file & line, & a call that is only text in a string passed. Of the Inspector's own: a build tool that drops the user before the group was reported `TOOLS`, & one in `Tests` with the first gate alone was reported twice. Put back, every check passed. Run by its old name, it gave the same output & exit status.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `df100f9`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E90, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
  - 2026-12-26, by the Inspector for [REL-HRConvert2-v4.5.0](../../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md), on HRConvert2 v4.5.0's copy, which is this one byte for byte. WI-003's own fault, `shell_exec()` outside `sandboxCommand()`, was caught & said, & it passed again with it taken out.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `df100f9`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-002 `engine-check.sh`, was `hrconvert2-check.sh`

- **Path:** [`Documentation/Build/engine-check.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-check.sh), at commit `9a7eb95`. `hrconvert2-check.sh` until v5.1.7, where that name is a wrapper. Canon's, stamped v5.0.1.
- **v5.1.7, in the delivery:** blob `6217b3f5e0165e79dc9f03f30d44d89a8aa35ca2`, SHA-256 `9366ba0b44a04fa465c26b4dca2f663fc0050f5068ddcbd6a86c4039012c028d`, calibrated for this copy on 2026-12-22, below. Renamed `engine-check.sh` by ASP-0005, with a coarser `sandbox` check of its own, by WO-0001, `UNAPPROVED` passed over, & each of the contract's lists read to its own `);`, which HRCloud3 v1.1.4 brought. 18 checks. *Can fail:* the same seven plants as T-HRPROPRIETARY-001's: each of the five reported `SANDBOX` with its file & line, & it exited `1`, & the two that must pass passed. `hrconvert2-check.sh` is now a wrapper that runs it.
- **v5.1.7, in the corrected delivery:** blob `21d5c762887dfe739de179de1ffc7b1c884a6b19`, SHA-256 `e1b2fd6f5e19f7132a16b4b7c939e3afd7b2e62673760fb06ea9af1cd751991a`, calibrated for this copy on 2026-12-22, below. The same new check, `tools`, written apart. 19 checks. *Can fail:* Seen on 2026-12-22, on this copy: on the same delivery the same three findings, & WO-0001's seven the same way.
- **v5.2.1, in the delivery:** blob `ac6f9743813380c8d67f037c8f59d13f128e0834`, SHA-256 `be032860a1d14c7eab60b1bf1cd43af85e5af1834a7fa1be3421846cc1f320aa`, calibrated for this copy on 2026-12-25, below. The same, in its own `tools`, written apart. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E91 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the same source, by 17 named checks of its own, as a second opinion. A disagreement with `hrconvert2-check.py` means one of the two is wrong. Its header names the Python authoritative.
- **Run:** `sudo bash Documentation/Build/Tests/contained.sh bash Documentation/Build/hrconvert2-check.sh`. `--list`, `--only <name>`, `--quiet` & `--no-scancore` work as its header says.
- **Needs:** bash & awk, & the `php` binary, which its first check, `syntax`, has parse every file.
- **Checks:** 17, as `--list` names them. It ends `Every check passed.` on a clean tree.
- **Can fail:** Not yet shown.
- **Twin:** `hrconvert2-check.py`, T-HRPROPRIETARY-001.
- **Limits:**
  - It has 17 checks to the Python's 29, so not every rule has a second opinion.
  - It reads the source & runs none of it.
  - Its `sandbox` check has T-HRPROPRIETARY-001's two limits, & passes a command from `sandboxCommand()` that is written over before it runs, which the Python reports.
  - Its `tools` check has T-HRPROPRIETARY-001's limit.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. It passed the tested tree. With the fault planted for T-HRPROPRIETARY-001, it reported the same PIN finding & exited `1`, so the twins agreed. Put back, every check passed.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `6217b3f`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. It passed the tested tree & the Starter's, & reported the same five & the same pin as T-HRPROPRIETARY-001, & exited `1`. Of the Inspector's own: `passthru()` handed a plain string was reported `SANDBOX`, & a second `verifyFile()` `DUPLICATE` in a pipeline's folder & passed over in `UNAPPROVED`. Put back, every check passed. Run by its old name, it gave the same output & exit status.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `21d5c76`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. It passed the tested tree & the Starter's, & reported everything T-HRPROPRIETARY-001 did: the same three on the delivery HOLD-0009 holds, WO-0001's five, & the Inspector's own two tools. It exited `1` for each. Put back, every check passed. Run by its old name, it gave the same output & exit status.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `ac6f974`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E91, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `ac6f974`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-003 `engine-doccheck.py`, was `hrconvert2-doccheck.py`

- **Path:** [`Documentation/Build/engine-doccheck.py`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-doccheck.py), at commit `9a7eb95`. `hrconvert2-doccheck.py` until v5.1.7, where that name is a wrapper. Canon's, stamped v5.0.0.
- **v5.1.7, in the delivery:** blob `39805b5b2f6861c2f6c1ea70f31e9c6b8b3e88c9`, SHA-256 `43ebd1ecee92f111eed78ab6a05acdf221c3d85dd4cfdb55bd3689765e1a1edc`, calibrated for this copy on 2026-12-22, below. Renamed `engine-doccheck.py` by ASP-0005, with `UNAPPROVED` passed over by name. 6 checks. On the Starter's assembly 35 NAMES findings, where v5.1.6's gave 38, & 2 on the Example's: Blender's approval 2, in the ModelBlender & Preview records, names a setting of HRConvert2's. The 33 & none written here before were candidate 6's. *Can fail:* not shown in v5.1.7. `hrconvert2-doccheck.py` is now a wrapper that runs it.
- **v5.1.7, in the corrected delivery:** blob `3c55f6af3ee35bdca3cb07213a43ce6092029f47`, SHA-256 `3a21631261c8d40be8e325b09d21e7e0e3e2dccca6932a565cfc9422e8f489de`, calibrated for this copy on 2026-12-22, below. A new check, `marks`, reports something said to be so from a release until the same one, two texts of which one ends at a release the other says nothing of, & an advisory or an NCR dated by a release the CHANGELOG does not have correct it, [NCR-0052](../../RECORDS/NCR/NCR-0052.md). 7 checks. *Can fail:* Seen on 2026-12-22, on this copy: on the delivery HOLD-0009 holds it reports `MARKS` five times, that hold's ground 4 among them, & exits `1`. On the Starter's assembly 33 NAMES findings, & none on the Example's, because it knows the setting Blender's approval 2 names as HRConvert2's.
- **v5.2.1, in the delivery:** blob `8a8274fc9ccdacd603fdabc35061c6c67bfa19af`, SHA-256 `e4c1d9a8a16cb8a89a4fa907df079c2d5631b32f62f3bbab334332498bdc9f20`, calibrated for this copy on 2026-12-25, below. Its `marks` check finds a mark that names a release no changelog in the tree holds, [NCR-0009](../../RECORDS/NCR/NCR-0009.md) & [NCR-0070](../../RECORDS/NCR/NCR-0070.md). *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E92 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the documentation, by six checks: each file opens with the standard header; each section is a rule, a title, a body & a rule; no trailing whitespace & no three blank lines together; `ERROR_DESCRIPTIONS.txt` holds one true entry per number, in order; every message the code raises is documented under its number; & every function & setting a document names still exists.
- **Run:** `sudo bash Documentation/Build/Tests/contained.sh python3 -I Documentation/Build/hrconvert2-doccheck.py`. `--list`, `--only <name>` & `--quiet` work as its header says. `--fix` writes repairs that cannot change what a document says, & is no part of a release run.
- **Needs:** Python 3 (3.13.18 used), & the tree's contract. Without `--fix` it writes nothing.
- **Checks:** 6, as `--list` names them. Each finding is a line such as `NAMES    <file>:<line> <what>`, & it ends `Every check passed.` or `N finding(s).` It exits `0`, `1` when any finding stands, or `2` when asked something it cannot answer.
- **Can fail:** Not yet shown by a planted fault. It does report real findings, as the first limit says.
- **Twin:** none.
- **Limits:**
  - On the Starter's assembly it reports 38 NAMES findings at this commit, for HRConvert2 functions the Starter does not carry. That is by design, so a release compares the count & the names with its base's.
  - It does not check that a build tool a document cites is present. NCR-0009 is that gap.
  - Its `marks` check reads documents, & no comment in code. The second thing it reports is a second text one message had until the same release. It does not report a mark that names an application's release as if it were canon's, as `ABOUT_AUTHENTICATION.txt` lines 187 & 198 do, [NCR-0070](../../RECORDS/NCR/NCR-0070.md).
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. It passed the tested tree, & gave the Starter's 38 findings. With the Environment Core's `verifyPhpConfiguration()` renamed, it reported `NAMES    Documentation/ABOUT_PIPELINE_COMPONENTS.txt:679 verifyPhpConfiguration() is not defined anywhere`, 1 finding, & exited `1`. Put back, every check passed.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `39805b5`, in scratch copies of the delivery's archive assembled as the Example & as the Starter, each fault in a copy of its own. On the tested trees it gave 2 findings & 35, as above. With `sendAppFramePolicy()` renamed in the App Core it gave one more on each, `NAMES    Documentation/ABOUT_APPS.txt:160 sendAppFramePolicy() is not defined anywhere.` Of the Inspector's own: a function nobody defines, named in the Trace pipeline's record, was reported, & named in the parked Model pipeline's it was passed over. Put back, 2 & 35. Run by its old name, it gave the same output & exit status.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `3c55f6a`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. It passed the tested tree, & gave the Starter's 33 findings. On the delivery HOLD-0009 holds it reported `MARKS` five times, ground 4's two documents among them, & exited `1`. Of the Inspector's own, each reported: a line that says something was so from v5.1.6 until v5.1.6; NCR-0040 dated v5.1.5; & a function & a setting nobody defines, two `NAMES`. Put back, every check passed. Run by its old name, it gave the same output & exit status.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `8a8274f`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E92, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `8a8274f`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-004 `engine-messages-cli.php`, was `hrconvert2-messages-cli.php`

- **Path:** [`Documentation/Build/engine-messages-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-messages-cli.php), at commit `9a7eb95`. `hrconvert2-messages-cli.php` until v5.1.7, where that name is a wrapper. Canon's, stamped v5.0.0. It was HRProtect's `tests/check_messages.php`, from HRProtect's v0.0.3.
- **v5.1.7, in the delivery:** blob `31cd0f1f56bcc77a46bd8ede4a77d27461acb2b4`, SHA-256 `97052e24b09aa57fe1e3623a990d45020e23b3df4d895fa117f4cd87b8e02893`, calibrated for this copy on 2026-12-22, below. Renamed `engine-messages-cli.php` by ASP-0005, with `UNAPPROVED` passed over by name. On the Example's assembly `802 warnings & 439 errors each have a line of their own, & each of the 810 warnings the catalogue documents has a call that agrees with it`, & on the Starter's 774, 381 & 779. The 793 & 801, & the 765 & 770, written here before were candidate 6's. *Can fail:* not shown in v5.1.7. `hrconvert2-messages-cli.php` is now a wrapper that runs it.
- **v5.2.1, in the delivery:** blob `bcbb13e1fb13fb48915cfe1467835e82805e861e`, SHA-256 `2fefa82172cce70c70365aafa895b3c5a2c67ced8e5bd2a5d569a557f3df2955`, calibrated for this copy on 2026-12-25, below. It ends with 2, NOT CHECKED & the reason, where the account it drops to cannot read a file, cannot list a folder or finds no message. It passed each until now. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E93 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** every `warningEntry()`, `errorEntry()` & `quickDie()` in the entry point & in `Resources`, & the third value handed to `refuseCommandForUser()`, held to `Documentation/ERROR_DESCRIPTIONS.txt` message by message, read with PHP's own tokenizer.
- **Run:** `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/hrconvert2-messages-cli.php`
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used).
- **Checks:** every message. At this commit, on the Example's assembly, it reports `762 warnings & 415 errors each have a line of their own, & each of the 771 warnings the catalogue documents has a call that agrees with it`, then `Every check passed.`
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - ScanCore has a catalogue of its own, & is not read.
  - A text joined from values it cannot see is read only as far as its literals. A variable given its value by `list()`, or added to with `.=`, is not read.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. It passed the tested tree. With the text of error 29001 changed in `resolveUpdateTarget()`, it reported `UNDOCUMENTED  Resources/Engine/Cores/environmentCore.php:510 raises error 29001 the catalogue has no line for` the new text, & exited `1`. Put back, every check passed.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `31cd0f1`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. It passed the tested tree & the Starter's, with the counts above. Of the Inspector's own: a warning with no line in the catalogue, in a new file of a pipeline's folder, was reported, `UNDOCUMENTED  Resources/Pipelines/Planted/planted.php:3 raises a warning the catalogue has no line for`, & it exited `1`; in `UNAPPROVED` the same file was passed over. Put back, every check passed. Run by its old name, it gave the same output & exit status.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `bcbb13e`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E93, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
  - 2026-12-26, by the Inspector for [REL-HRConvert2-v4.5.0](../../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md), on HRConvert2 v4.5.0's copy, which is this one byte for byte. WI-003's own fault, an error number the catalogue lacks, was caught & said, & it passed again with it taken out.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `bcbb13e`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-005 `engine-approvals.py`, was `hrconvert2-approvals.py`

- **Path:** [`Documentation/Build/engine-approvals.py`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-approvals.py), at commit `9a7eb95`. `hrconvert2-approvals.py` until v5.1.7, where that name is a wrapper. Canon's, stamped v5.1.0.
- **v5.1.7, in the delivery:** blob `bed90858c46b029b4b5b0b6305e089868a21ee67`, SHA-256 `b141d8013280708ee839f2ccdf6b772066d09084cc40be2f7d03c09c9114e4bd`, calibrated for this copy on 2026-12-22, below. Renamed `engine-approvals.py` by ASP-0005, its header & every record's naming the Engine, with `UNAPPROVED` passed over by name. With `--check`, 139 findings on the Example's assembly & 64 on the Starter's, OFFPOLICY & UNAUDITED alone, where v5.1.6's assemblies give 134 & 67 of the same two kinds. *Can fail:* not shown in v5.1.7. `hrconvert2-approvals.py` is now a wrapper that runs it.
- **v5.2.1, in the delivery:** blob `2c2a6af51f993134588cc4871e0df9a9526565b5`, SHA-256 `48c86acbc67ea7f3d71b78df91779d1beb27eb4e45cde7dbf62c9458a3afb5dd`, calibrated for this copy on 2026-12-25, below. One expiry rule & one clock, UTC, [WO-0008](../../WORK_ORDERS/WO-0008_APPROVAL_EXPIRY_AND_TIME.md). An argument it does not know prints the usage, writes nothing & exits 2, [NCR-0012](../../RECORDS/NCR/NCR-0012.md). `--check` says how many of the approvals it judged. On 2026-12-25, on the delivery assembled as the Example: 143 of 143 judged, & 55 findings, each an approval nobody has given yet. *Can fail:* Seen on 2026-12-23, on this copy: faults E21 & E23 to E25 of `engine-faults.txt`, planted in it by T-HRPROPRIETARY-052, each failed T-HRPROPRIETARY-022.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** with `--check`, every dependency approval record & README, beside each pipeline & in `Documentation`, against both halves of the manifest, & each approval's state: current, lapsed, unaudited or invalid.
- **Run:** `sudo bash Documentation/Build/Tests/contained.sh python3 -I Documentation/Build/hrconvert2-approvals.py --check`
- **Needs:** Python 3 (3.13.18 used), & both halves of the manifest, `Resources/Engine/depends.php` & `Resources/Contract/depends.php`.
- **Checks:** every record & every section of each. It reports its findings & ends `N finding(s). A finding is work to do, not a broken tree.`, & exits `1` while any finding stands. At this commit: 93 findings on the Example's assembly & 51 on the Starter's.
- **Can fail:** Not yet shown. The faults planted in its `--refresh` & `--readme` on 2026-12-04 were caught by test_approvals, T-HRPROPRIETARY-022. That shows the suite, not this check.
- **Twin:** the Dependency Core's own reading of the same records, in PHP. test_approvals holds the two to each other.
- **Limits:**
  - It never answers an audit question. It reports the answers people wrote.
  - It exits `1` whenever any finding stands, so its status alone cannot gate a release. A release compares its counts with the base's.
  - The v5.1.0 records' approvals lapse on 2027-01-02, so its counts change then without any code changing. Seen on 2026-12-10 with the clock moved: 93 findings on 2027-01-01, 136 on 2027-01-02.
  - It reports an approval only once it has lapsed. Nothing it prints warns of one about to. NCR-0013.
  - An argument it does not know runs its write mode (NCR-0012), so it is calibrated & run with `--check` or `--states` only.
  - `--check` does not hold a fact in a record to the manifest's. A Minimum version changed in the Trace pipeline's record left it at 139 on 2026-12-22. `--refresh` writes the manifest's facts again, & `approval_check.py` compares them.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. It gave the tested tree 93 findings, as this commit. With ScanCore's Expires on, in the ScanCore pipeline's record, set to 12/31/2026 & the clock at 2027-01-01 by libfaketime, it reported that approval `EXPIRED` & `OFFPOLICY`, 95 findings; `--states` gave it `lapsed`; & the Engine's `-v` agreed, 42 of 136 current. Put back, 93 findings, & 43 of 136 current.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `bed9085`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. With `--check` it gave 139 findings on the tested tree & 64 on the Starter's, OFFPOLICY & UNAUDITED alone. With ScanCore's Expires on set to 12/20/2026 it reported that approval `EXPIRED`, 140 findings; with one lapsed in the parked Model pipeline's record, 139. Put back, 139. Run by its old name, it gave the same output & exit status.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `2c2a6af`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E21, planted by T-HRPROPRIETARY-052, as test_approvals did, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `2c2a6af`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-006 `bisect.sh`

- **Path:** [`Documentation/Build/bisect.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/bisect.sh), at commit `9a7eb95`, blob `cc66b3c`. Taken into canon by v5.1.3, `85e2236`, under NCR-0009, byte for byte HRConvert2's & still stamped v4.0.0.
- **Owner:** Canon, the HRProprietary chat, since v5.1.3. HRConvert2's T-HRCONVERT2-007 is retired.
- **Measures:** in which of eight bubblewrap configurations, from a fixed base up to no sandbox at all, LibreOffice converts a given `.docx` to PDF as the web server's account.
- **Run:** as root, from the root of the tree: `sudo bash Documentation/Build/bisect.sh /path/to/any.docx`. `APACHE_USER` names an account other than `www-data`.
- **Needs:** root, bash, `su`, bubblewrap (0.9.0 used) able to make namespaces for the web server's account, LibreOffice (24.2.7.2 used), the web server's account & a `.docx`. No network.
- **Checks:** 8 stages. Each prints `RESULT   PASS, N byte PDF`, or `RESULT   FAIL` with up to six lines of what it printed, & the run ends `FIRST PASS.  <stage>`, or `NONE`.
- **Can fail:** seen on 2026-12-09, on canon's copy, byte for byte HRConvert2's. Known good first: stages 1, 3, 5, 6 & 7 converted, & 0, 2 & 4 did not. With `--ro-bind /usr /usr` taken out of its base, stages 0 to 6 each printed `RESULT   FAIL` & `bwrap: execvp /usr/bin/soffice: No such file or directory`, stage 7, the control, still converted, & it ended `FIRST PASS.  7  NO SANDBOX, control`. It exited `0` both times.
- **Twin:** none.
- **Limits:**
  - It gives no verdict. It exits `0` whatever the stages show, & `1` only when it is given no file.
  - Its stages are not in order of width. On 2026-12-09 it ended `FIRST PASS.  1  + WHOLE /etc read only`, though stage 3, `/etc/libreoffice` alone, also converted. Each stage's own line is the answer, as `ABOUT_NETWORK_ISOLATION.txt` says from v5.1.3.
  - It is written for LibreOffice. Another tool needs the script edited, as its header says.
  - Its base is its own copy, & does not follow the Engine's `sandboxCommand()`.
  - It leaves its work folder in `/tmp`, mode `0777`, & prints the command that removes it. Its usage line names an older file, `bisectSandbox2.sh`.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.3, in a scratch copy of drop-in 46 over `8b6ee18`, on the release's copy, which is HRConvert2's blob `cc66b3c` & not at a canon commit yet. LibreOffice 24.2.7.2 & bubblewrap 0.9.0. As released, stages 1, 3, 5, 6 & 7 converted & 0, 2 & 4 did not, & it ended `FIRST PASS.  1`. With `--ro-bind /usr /usr` taken out of its base, stages 0 to 6 each printed `RESULT   FAIL` & `bwrap: execvp /usr/bin/soffice: No such file or directory`, stage 7, the control, converted, & it ended `FIRST PASS.  7  NO SANDBOX, control`. Put back, as released. A reader acts on each stage's own line, not on `FIRST PASS.`, as *Limits* says.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRPROPRIETARY-007 `testlib-cli.php`

- **Path:** [`Documentation/Build/Tests/testlib-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/testlib-cli.php), at commit `9a7eb95`. HRProtect's from its v0.0.3, & the Engine's from v4.3.1.
- **v5.1.7, in the corrected delivery:** blob `a164704982cab02bf1a02d14e036026c79a3f54e`, SHA-256 `a80dfcbcb9d4a7eec246333df867e4800a01f48cedfc56666e2b041373f844c8`, calibrated for this copy on 2026-12-22, below. One new function, `functionsHeld()`, says which of the functions a suite names a tree holds, so a suite can be run on an earlier one. Nothing else changed.
- **v5.2.1, in the delivery:** blob `099ae2c80c0d9c9186bdfbdc34fac5a61deca7e3`, SHA-256 `a363352a3f551879a1ffbc0f7149dec8b5b768590f44c88254d55112c106995a`, calibrated for this copy on 2026-12-25, below. It says what a machine lacks, with `requireExtension()` & `requireSandboxAs()`, [NCR-0034](../../RECORDS/NCR/NCR-0034.md), & waits for a quiet one with `requireQuietMachine()`, whose own end is 75. It installs an application, serves it & asks it for a page, with `hostApplication()`, `runHosted()`, `startServing()`, `askServed()` & `stopServing()`, & holds an answer to `engine-headers.txt` with `headersRequired()` & `headersLacking()`. Since v5.1.8's copy, blob `f73d7ca`, it has the kernel issue a pair of tokens, with `issueTokens()`, reads an installation's secret with `readInstallSecret()`, serves with the PHP settings a suite names, & asks for a sandbox that shares `/proc` where one of its own is refused. *Can fail:* Seen on 2026-12-23, on v5.1.8's copy: faults E149 & E150 of `engine-faults.txt`, planted in it by T-HRPROPRIETARY-052, each failed T-HRPROPRIETARY-051. Not seen since on this one.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. Every suite loads it first. It refuses to run anywhere but inside `contained.sh` or `contained-install.sh`, stops a suite at the first warning or notice PHP raises, hands out every path a suite writes, & lifts real functions out of the tree under test. It refuses to lift one that removes, renames or runs anything unless the suite declares that call.
- **Run:** every suite loads it. It is not run alone.
- **Needs:** PHP 8.1 or later on the command line (8.3.6 used), inside one of the two runners.
- **Checks:** none of its own. It writes every suite's `FAIL  <label>  [<detail>]`, `STOPPED. <reason>` & `<suite>: N checks, P passed, F failed.` lines, & its exit codes: `0`, `1` & `4`.
- **Can fail:** seen on 2026-12-08, not planted. A draft of v5.1.2's test_install lifted `resolveUpdateTarget()` without declaring its `shell_exec` call. The library stopped the suite before it ran anything, with `STOPPED. The function resolveUpdateTarget in <file> calls shell_exec, & this suite did not say it expects that. It was not lifted & nothing was run.`, & exit `4`.
- **Twin:** none.
- **Limits:**
  - It decides whether a suite may run & how its result is written. What a suite checks is the suite's.
  - A stand-in takes a call's place for one check, so what the real call would have done at that moment is not seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. Every suite ran under it. A suite run outside the runners stopped with `STOPPED.` & exit `4` before anything ran. test_kernel, with `locateDependency()` lifted & its `shell_exec` left undeclared, stopped with `STOPPED. The function locateDependency in <file> calls shell_exec, & this suite did not say it expects that.` & exit `4`. Put back, 170 of 170.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `a164704`, in scratch copies of its archive assembled as the Example, each fault in a copy of its own. Every suite ran under it. Of the Inspector's own, in `functionsHeld()`: made to say that every function is held, test_kernel run on the delivery HOLD-0009 holds stopped with exit `4` & named `temporaryPathBeside`, which that tree does not define; made to say that none is, test_kernel & test_folders stopped with exit `4` on the tested tree. Put back, 197 of 197.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `099ae2c`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E149, planted by T-HRPROPRIETARY-052, as test_headers did, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `099ae2c`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-008 `contained.sh`

- **Path:** [`Documentation/Build/Tests/contained.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/contained.sh), at commit `9a7eb95`. HRProtect's until v4.3.1.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. It is the containment every suite & checker runs in: bubblewrap, with everything this machine has mounted bound read only, a new `/dev`, `/proc` & `/tmp`, an empty `/sys` & `/run`, two scratch filesystems in memory at `/mnt/scratch` & `/mnt/other`, process numbers of its own & no network. The command runs as root inside.
- **Run:** as root, from the root of the tree under test: `sudo bash Documentation/Build/Tests/contained.sh COMMAND [ARGUMENT ...]`
- **Needs:** root & bubblewrap (0.9.0 used). It holds no `rm`, `rmdir`, `unlink` or `mv`, & makes no folder on the machine.
- **Checks:** none. It exits `64` without root or a command, `69` without bubblewrap, `70` when `/tmp` cannot be opened inside, & otherwise with the command's own status.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It does not prove itself. Each suite looks at where it is before it runs anything.
  - A tree under test kept in `/mnt`, `/tmp`, `/sys` or `/run` is hidden from the command.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad`, where this tool is this commit's byte for byte. Every gate & suite ran in it, & a command's own exit status passed through. It refused without root, `64`, & with no bubblewrap on PATH, `69`, & ran nothing. Inside, a write to the tree & to `/etc` failed with `Read-only file system`, `/mnt/scratch` took one, only `lo` was up, & a connection that succeeds outside failed.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRPROPRIETARY-009 `contained-install.sh`

- **Path:** [`Documentation/Build/Tests/contained-install.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/contained-install.sh), at commit `9a7eb95`. HRProtect's until v4.3.1.
- **v5.2.1, in the delivery:** blob `721c11f9fa966f6bb39855178d143d6bb1cb1901`, SHA-256 `ffeb7b0eeaff8b7e80779abcd82265c9b58ab5242993e856dc52160963e7d5c0`, calibrated for this copy on 2026-12-25, below. `HRP_OUT` may name one new, empty folder a command can write in, at `/mnt/out` inside, & a folder of the system is refused. T-HRPROPRIETARY-047 holds what it refuses. No fault was planted in it.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. It is `contained.sh` with an installation's folders in memory as well: `/DATA` & `/var/www/html`, `/var/lib/clamav` where the machine has one, & a copy of every PHP configuration folder. test_starter installs, runs & forgets the Starter inside it.
- **Run:** as root, from the root of the tree under test: `sudo bash Documentation/Build/Tests/contained-install.sh COMMAND [ARGUMENT ...]`
- **Needs:** root, bubblewrap (0.9.0 used), & `/DATA` & `/var/www/html` present on the machine as folders. Empty ones are enough, & nothing is written to either.
- **Checks:** none. It exits `64` without root or a command, `66` when `/DATA` or `/var/www/html` is not a folder, `69` without bubblewrap, `70` when a step inside fails, & otherwise with the command's own status.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - Root inside can write below `/proc/sys`, which it cannot in `contained.sh`. No suite does.
  - The installation is memory, so what a real disk keeps across a restart is not seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad`, where this tool is this commit's byte for byte. test_starter ran in it. It refused without root, `64`, & with `/DATA` absent, `66`, & ran nothing. Inside, `/DATA` & `/var/www/html` took a write, & nothing reached the machine's own.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `721c11f`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it, & none was planted. It refused a run with no `/DATA` with 66, one not as root with 64, & one with no command with 64. WI-003's own fault waits for the next Inspector who runs it.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `721c11f`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-010 `assemble-example.sh`

- **Path:** [`Documentation/Build/Tests/assemble-example.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/assemble-example.sh), at commit `9a7eb95`. The Engine's, from v4.3.1.
- **v5.2.1, in the delivery:** blob `511de56419fd4ccc6f517f496dc31fdf2202a8be`, SHA-256 `c5994827e4268f165f4c6d2a9761fe0add829f496e74406160324ce36e6f564a`, calibrated for this copy on 2026-12-25, below. It takes HRDyno as a third example, copies all of an example's `Documentation`, & gives HRDyno the build scripts `Example/HRConvert2` keeps. *Can fail:* Seen on 2026-12-23. It refused a folder that exists, `73`, & an example there is not, a folder not named from the root & a run from outside the kit, `64` each, & made nothing.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. It assembles one of the kit's examples, HRConvert2 or the Starter, into an application the suites & the checkers can run in.
- **Run:** from the root of the kit: `bash Documentation/Build/Tests/assemble-example.sh /path/to/a/new/folder [HRConvert2|Starter]`
- **Needs:** bash & `cp`, & a folder that does not exist yet, named from the filesystem root. No root. It removes nothing.
- **Checks:** none. It prints `The <example> example is assembled at <folder>. Run the suites & the checkers from there.` & exits `0`, or `64`, `73` or `74` with a reason.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It keeps modes as it finds them. A kit unpacked from `git archive` has group write, & test_starter fails on it with 28008 until `chmod -R go-w` is run. The Canon chat met that on 2026-12-07, & so did the v5.1.2 Inspector.
  - It assembles only the kit's two examples.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad`, where this tool is this commit's byte for byte. It assembled both examples from the tested kit & from the base. It refused a folder that exists, `73`, a folder not named from the root, an example it does not know & a run from outside the kit, `64` each, & made nothing.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `511de56`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it, & none was planted. It refused a folder that exists with 73, & an unknown example, a relative folder & a run outside the kit with 64 each, & made nothing. WI-003's own fault waits for the next Inspector who runs it.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `511de56`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## How the suites run

Every suite runs as root, from the root of an application assembled from the kit:

```
bash Documentation/Build/Tests/assemble-example.sh /path/to/a/new/folder [HRConvert2|Starter|HRDyno]
cd /path/to/a/new/folder
sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/<suite>-cli.php
```

test_starter runs from the Starter's assembly inside `contained-install.sh` instead. Eleven other suites install an application, or need a `/proc` of their own, & run inside `contained-install.sh` as well: test_config, test_container, test_folders, test_headers, test_listener, test_looking_glass, test_pdf_pages, test_sandbox_root, test_sessions, test_updater & HRDyno's test_dyno_engine. **Each suite's header gives its command.** HRDyno is there from v5.2.1, & its own two suites run from its assembly alone.

- **Needs, for all of them:**
  - root, bubblewrap (0.9.0 used) & PHP 8.1 or later on the command line (8.3.6 used);
  - a tree with checkout modes, no group or other write, kept out of `/mnt`, `/tmp`, `/sys` & `/run`;
  - no network, because the runner takes it away.
- **Needs, for some,** which the tests' `README.txt` lists & a suite that lacks one says, from v5.2.1, [NCR-0034](../../RECORDS/NCR/NCR-0034.md) items 1, 2 & 4:
  - PHP's mbstring, for test_userkeys, test_administration & one check of test_kernel, its xml, for twelve checks of test_gate, & its sodium, pcntl & zlib, for the suites of encryption, accounts, storage & the looking glass;
  - Python 3, for test_approvals, test_checkers & test_contract, & git, for one check of test_checkers;
  - the web server's account, `www-data`, for the suites of encryption, accounts & storage & for every one that installs, & util-linux's `setpriv`, `setsid` & bash;
  - **an account that may build a sandbox inside the runner:** `nobody` for test_sandbox_root, & the web server's for test_pdf_pages, test_sessions, test_container & test_dyno_engine. Ubuntu 24.04's AppArmor denies it, & the test cell, T-PURPLE-010, allows it;
  - a machine with little else to do, for test_listener & test_looking_glass. Each waits up to five minutes for one, & ends with `75` where there is none. That is neither a pass nor a failure.
- **Checks:** each suite prints `FAIL  <label>  [<detail>]` for a check that fails, & ends `<suite>: N checks, P passed, F failed.` It exits `0` when every check passed, `1` when any failed, `4` after `STOPPED.` & a reason when it could not run, & `75` after them when the machine was too busy. `HRP_STOP_AT_FIRST_FAILURE=1` ends it at its first failed check.
- **Counts:** "Example" is the HRConvert2 assembly, & "Starter" is the Starter's, & from v5.2.1 HRDyno's is named. A suite run from more than one is one tool.
- **Limits, for all of them:**
  - A suite tests the tree it runs from. On the kit that is an assembled example, so code an application adds is tested only where that application runs the suite.
  - No network runs inside the runner. test_folders asks an Apache of the suite's own, & test_headers, test_pdf_pages, test_sessions & test_container PHP's own web server, each on the loopback. No other suite sees anything over HTTP.
  - Most suites lift functions out of their files & run them alone, with stand-ins where a check needs a fault at a chosen moment. The code that calls a lifted function is seen only where a check runs it.

## T-HRPROPRIETARY-011 `test_events-cli.php`

- **Path:** [`Documentation/Build/Tests/test_events-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_events-cli.php), at commit `9a7eb95`. HRProtect's from its v0.0.7, & the Engine's from v4.3.1.
- **v5.1.7, in the delivery:** blob `9831a248804c95d2e4ac4cb43023c7a5aaef6851`, SHA-256 `b67a9caccb372a25279688968e8079fb66cbd1f5cf9577bb4d6d67d254e96bf6`, calibrated for this copy on 2026-12-22, below. Part 15 passes over a line that holds nothing, as the Event Core's reader does. 440 checks. *Can fail:* seen on 2026-12-21, not planted, on candidate 5's copy, which counted such a line: one run in four failed `the record holds 1000 lines & every one is a whole event`, with 1001, where the writer that made the day's file wrote a line break before its event, as `recordEvent()` says it may.
- **v5.1.7, in the corrected delivery:** blob `d90c42d59c363535cea096ca88c6d1d2e1a1e1db`, SHA-256 `f95fe55d4175af5c0c52cd20aca5fe6b403f1933848c817247b911277eb5188b`, calibrated for this copy on 2026-12-22, below. It lifts two functions the kernel gains, & no check changed. Checks: 440 & 440, five times in a row from the Example's.
- **v5.2.1, in the delivery:** blob `4c082b2dc817f1ab7798b672611b0dce1d6eb7d4`, SHA-256 `b7a3b855697de3957e5477cfc7f6dcf031f521586b5631b73a999d310ef03538`, calibrated for this copy on 2026-12-25, below. Two writers begin one day's record at the same moment, every time, & no event is lost, [WO-0016](../../WORK_ORDERS/WO-0016_CANON_TAKES_THE_FALLBACK.md) item 3. Checks: 441, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E74 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Event Core, held to every rule it has, loaded from the tree's own core.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 440.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** it holds the core alone. engine.php's loading of it is test_events_load's & test_events_engine's.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 440 passed on the tested tree. With `eventKindIsValid()` accepting a kind of one word, 4 of 440 failed, among them `a kind with one word is refused`. Put back, 440.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `9831a24`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 440 passed on the tested tree & on the Starter's. With `eventKindIsValid()` accepting a kind of one word, 4 of 440 failed, the first `a kind with one word is refused`. Of the Inspector's own: an event written with no line break after it failed 11, & the suite stopped with exit `4`. Put back, 440.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `d90c42d`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 440 passed on each tested tree. With `eventKindIsValid()` accepting a kind of one word, 4 of 440 failed, the first `a kind with one word is refused`. Put back, 440.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `4c082b2`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E74, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `4c082b2`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-012 `test_events_load-cli.php`

- **Path:** [`Documentation/Build/Tests/test_events_load-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_events_load-cli.php), at commit `9a7eb95`. HRProtect's suite of that name, for the Engine's copy of its functions.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what engine.php does where the Event Core is not ready, with the kernel's loader a stand-in.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 27.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** the loader is a stand-in, so the real load is test_events_engine's to see.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 27 passed on the tested tree. With `eventCoreStanding()` no longer refusing a core of another version, 1 of 27 failed, `a core of another version is refused, & says what it reports & what is required`. Put back, 27.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRPROPRIETARY-013 `test_events_engine-cli.php`

- **Path:** [`Documentation/Build/Tests/test_events_engine-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_events_engine-cli.php), at commit `9a7eb95`. The Engine's, from v4.3.1.
- **v5.1.7, in the corrected delivery:** blob `2321cc49376456cb9b180e290a61103fa5ab0382`, SHA-256 `ba68948e8004c0d054ff5905b7f40428f1ba0567e144dbad21ad7837b0baa249`, calibrated for this copy on 2026-12-22, below. It lifts two functions the kernel gains, & no check changed. Checks: 17 & 17.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** that the kernel loads the real Event Core by the path engine.php names, & that events are kept & read back.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 17.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** it holds the load & a round trip. The core's rules are test_events'.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 17 passed on the tested tree. With `loadEventCore()` naming `eventCores.php`, 4 checks failed, the first `the core is ready, & nothing was said`, & it stopped with exit `4`. Put back, 17.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `2321cc4`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 17 passed on each tested tree. With `loadEventCore()` naming `eventCores.php`, 6 checks failed, the first `the core is ready, & nothing was said`, & it stopped with exit `4`. Put back, 17.
- **Status:** CALIBRATED on 2026-12-10, & on 2026-12-22 for v5.1.7's copy, blob `2321cc4`, in the corrected delivery. Each expires 2028-01-01.

## T-HRPROPRIETARY-014 `test_kernel-cli.php`

- **Path:** [`Documentation/Build/Tests/test_kernel-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_kernel-cli.php), at commit `9a7eb95`. HRProtect's from its v0.0.7, & the Engine's from v4.3.1.
- **v5.1.7, in the delivery:** blob `a18d6a7b029883ea8eda7dd40f46fb64bed3836e`, SHA-256 `390c4856498294277c902a0e5a920e79e71bb9590a14bb2657022b84581fc3e7`, calibrated for this copy on 2026-12-22, below. A new part holds a function the kernel gains in v5.1.7, & the Example's use of it where the tree is the Example. 185 checks from the Example's assembly & 179 from the Starter's. *Can fail:* Seen on 2026-12-21, on the delivery's copy, in scratch copies of candidate 6's archive assembled as the Example: two planted faults, one in the kernel's new function & one in the Example's use of it, failed 10 & 6 checks.
- **v5.1.7, in the corrected delivery:** blob `fbcb6939c1377a26e17ad918d901380605940e3e`, SHA-256 `f842ea595d31e5321c90a9ae7132c561854f9101181fa7e46eabb324337718f5`, calibrated for this copy on 2026-12-22, below. New checks of how the kernel makes, opens, writes & copies a file, by a name as long as a filesystem allows too. Checks: 197 & 191. *Can fail:* Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: ten faults in the kernel's own functions & one in the Example's use of one, each failed it.
- **v5.2.1, in the delivery:** blob `adc2a7bebc616cc960efba0e594e1b683516db5f`, SHA-256 `70c169239d7cb62674c7f7f869b00b9f1a71649fe5ec9fdae4397342f5033edd`, calibrated for this copy on 2026-12-25, below. What a call drops is said once, however much it was handed. It holds the Engine's own judgment of a name & a format, which was the Example's. Checks: 203, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E77 & E110 & E111 of `engine-faults.txt`, 3 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** an application's argument, `sanitizePath()`, `printableText()`, a worker of the application's own & a file the kernel opens. Handed an earlier Engine's tree as well, it holds `sanitize()`, `sanitizeString()` & the Workflow Core's `printableWorkflowText()` to that Engine's.
- **Run:** from the Example's assembly, as in *How the suites run*. For the comparison: `sudo bash Documentation/Build/Tests/contained.sh php Documentation/Build/Tests/test_kernel-cli.php "$PWD" /path/to/an/earlier/engine/tree`
- **Needs:** as in *How the suites run*, & for the comparison an earlier Engine's tree. From [NCR-0034](../../RECORDS/NCR/NCR-0034.md): PHP's mbstring for one check, which says so without it.
- **Checks:** 170, & 172 with an earlier Engine named.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** the comparison runs only when an earlier tree is named. The "v4.3.0 kit" the Canon chat names is kept outside any repository. The v5.1.2 Inspector named HRProprietary `5e3ebc6`, v4.3.1, & got the same 172.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 170 passed on the tested tree, & 172 with v4.3.1 named as the earlier Engine. With `printableText()` no longer replacing DEL, 2 of 170 failed, `a control character is shown as a question mark` & the comparison of 4008 samples. Put back, 170.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `a18d6a7`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 185 passed on the tested tree, 179 on the Starter's, & 187 & 181 with v4.3.1, `5e3ebc6`, named as the earlier Engine. A fault in the kernel's new function failed 4 of 185, one in the Example's use of it 6, & one more of the Inspector's own in the function 1. Put back, 185. The edits went to the Owner privately.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `fbcb693`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 197 passed on the tested tree & 191 on the Starter's. On the delivery HOLD-0009 holds 9 of 197 failed. Canon's nine faults in how the kernel makes, opens & writes a file, each written by the Inspector from what the notes say of it, failed 1 to 11, HRConvert2's F138 6, & one in the Example's use of the kernel 6. Of the Inspector's own: a name as long as a filesystem allows that could no longer be made failed 1, & one more in the kernel 4. Put back, 197. The edits went to the Owner privately.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `adc2a7b`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E77, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `adc2a7b`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-015 `test_kernel_without_engine-cli.php`

- **Path:** [`Documentation/Build/Tests/test_kernel_without_engine-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_kernel_without_engine-cli.php), at commit `9a7eb95`. The Engine's, from v4.3.1.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what the kernel says where the Engine cannot run, & where an installation is beside it.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 11.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** it holds the kernel's own words. Nothing the Engine does is run.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 11 passed on the tested tree. With `refuseCommandWithoutEngine()` answering `0`, 2 of 11 failed, among them `a refused command exits 1 & is logged`. Put back, 11.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRPROPRIETARY-016 `test_install-cli.php`

- **Path:** [`Documentation/Build/Tests/test_install-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_install-cli.php), at commit `9a7eb95`. The Engine's, from v4.3.2.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** `-fp` installing a release into Application, with a rename, a removal or a mode failing where a check needs one to, & nothing removed from Application before the new one is in place.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 72 at this commit. Part 17, from v5.1.2, holds the addresses `-u=edge` & a tag resolve to, & that neither asks the network.
- **Can fail:**
  - Seen on 2026-12-04, on v5.1.0's copy, this commit's byte for byte. `codeMissingFromTree()` looking for a retired path, & leaving out a name that only begins like one, each failed the check written for it.
  - Seen on 2026-12-08, on v5.1.2's copy in drop-in 44. Edge fetching `master` again failed 1 of 72, `-u=edge fetches the default branch of HRProtect & of HRConvert2 alike, & names no branch`. A tag that lost its v failed 1 of 72, `-u=v#.#.# still fetches exactly that tag`.
- **Twin:** none.
- **Limits:** it lifts the Setup Core's install functions with stand-ins for renaming, running, changing modes & removing, so a failing disk is made, not met. No release is downloaded.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, on v5.1.2's copy, which is not at a commit yet. 72 passed on the tested tree. With edge fetching master again, 1 of 72 failed, `-u=edge fetches the default branch of HRProtect & of HRConvert2 alike, & names no branch`. Put back, 72.
- **Status:** CALIBRATED on 2026-12-10, for v5.1.2's copy, blob `3415eec`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-017 `test_schedule-cli.php`

- **Path:** [`Documentation/Build/Tests/test_schedule-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_schedule-cli.php), at commit `9a7eb95`. The Engine's half of HRProtect's suite of that name, from v4.3.2.
- **v5.1.7, in the corrected delivery:** blob `15c90bd0a66252d4f0c5d5f0adcc1ecaed6d832a`, SHA-256 `963931d11fb6297b36e59102a255b618ba85e1356ce624417fffa5b027d934c5`, calibrated for this copy on 2026-12-22, below. It lifts a function the kernel gains. No check changed. Checks: 201 & 201.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** a command an application puts on a schedule: what a timer may be named, the record it is held to, the two units written for it, how they are installed, & what systemd is asked.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 201.
- **Can fail:** seen on 2026-12-04, on v5.1.0's copy, this commit's byte for byte. In the timer state v5.1.0 added: `n/a` kept as the last run, Result read with no end anchor, a four-digit Status, & the service asked under the timer's name. Each failed the check written for it.
- **Twin:** none.
- **Limits:** no systemd runs inside the runner, so what systemd is asked is held, & a timer firing is not seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 201 passed on the tested tree. With `listener` allowed as an application's timer name, 3 of 201 failed, among them `the Engine's own two names are no application's`. Put back, 201.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `15c90bd`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 201 passed on each tested tree. With `listener` allowed as an application's timer name, 3 of 201 failed, the first `the Engine's own two names are no application's`. Put back, 201.
- **Status:** CALIBRATED on 2026-12-10, & on 2026-12-22 for v5.1.7's copy, blob `15c90bd`, in the corrected delivery. Each expires 2028-01-01.

## T-HRPROPRIETARY-018 `test_quarantine-cli.php`

- **Path:** [`Documentation/Build/Tests/test_quarantine-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_quarantine-cli.php), at commit `9a7eb95`. HRProtect's suite of that name with a section of the Engine's own, from v4.3.2.
- **v5.1.7, in the corrected delivery:** blob `9dfab4d657b41fb66a1ed781105e31bb523fd2df`, SHA-256 `ebb8d78ea9214df9584d969a6f72549b1fd577cb9d35e504e6543e683701e29d`, calibrated for this copy on 2026-12-22, below. It lifts a function the kernel gains. No check changed. Checks: 176 & 176.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Quarantine pipeline & the kernel's `enterFolderWithoutFollowing()`, with a race or a fault made to happen where a check needs one.
- **Run:** from the Example's assembly, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 176.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** each race happens at the moment a stand-in chooses, so a race at another moment is not seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 176 passed on the tested tree. With `quarantineIdIsValid()`'s pattern unanchored at its end, 1 of 176 failed, `identifiers`. Put back, 176.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `9dfab4d`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 176 passed on each tested tree. With `quarantineIdIsValid()`'s pattern unanchored at its end, 1 of 176 failed, `identifiers`. Put back, 176.
- **Status:** CALIBRATED on 2026-12-10, & on 2026-12-22 for v5.1.7's copy, blob `9dfab4d`, in the corrected delivery. Each expires 2028-01-01.

## T-HRPROPRIETARY-019 `test_starter-cli.php`

- **Path:** [`Documentation/Build/Tests/test_starter-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_starter-cli.php), at commit `9a7eb95`. The Engine's acceptance test, from v4.3.2. v5.1.5 changed it, blob `5a1dc8a`. v5.1.6 changes its eight Engine rows to v5.1.6, & nothing else: blob `94d31816bc0eef9e7f53efce7a31eea0d8624780`, this commit's, which ran 36 checks, every one passed, from the Starter's assembly on 2026-12-21.
- **v5.1.7, in the delivery:** blob `4ada924823f948eab48fcef1d83e9d1973f6aa78`, SHA-256 `c3b95889051c608d57b463557b1924998960b237da4da97dffeb18afa0516b4f`, calibrated for this copy on 2026-12-22, below. It holds `-h`'s sections in order, `--help-all` to every row of `-h`, & an option `--pipeline` does not know exiting `2`, by WO-0012, & the Authentication Core's row at 5.1.7. 41 checks. *Can fail:* Seen on 2026-12-21, on the delivery's copy, in scratch copies of candidate 6's archive assembled as the Starter: with `--pipeline` asking whether a pipeline loaded before it reads the option, as candidate 5 did, 1 of 41 failed, `--pipeline with an option it does not know lists the ones it does & exits 2`.
- **v5.1.7, in the corrected delivery:** blob `fc97d37b3c94fc5d72feffd3ac0fea8f11616ea5`, SHA-256 `08ae989b3a005be38ae535f96d3d38a89e0261665f97011d761ae0ea982a2284`, calibrated for this copy on 2026-12-22, below. It stops with the version it asks for, [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md) finding 7. Checks: 41.
- **v5.2.1, in the delivery:** blob `9589be8e21436dcbf1606386285648f93cacbcec`, SHA-256 `a2d0c700df11a1473f79556665665ce39cbf6d430548018a99984677b3ef5f7d`, calibrated for this copy on 2026-12-25, below. It holds each tier & core at the version the delivery pins, & that an application which serves no folder is told so & warned of nothing. Checks: 44, from the Starter's assembly. *Can fail:* Seen on 2026-12-23, on v5.1.8's copy, blob `315d803`, planted by T-HRPROPRIETARY-052: fault E10 of `engine-faults.txt` was caught. This copy asks for v5.2.1 of the kernel, the Engine, its Environment Core & its Workflow Core, & nothing else moved. Not seen since on this one.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Starter, the smallest application the Engine runs, installed & run: `--config --repair`, `-v`, `-h`, `-fp` & its own command, with its Environment Core gone as well, & in strict contract mode with two values left out.
- **Run:** from the Starter's assembly: `sudo bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Tests/test_starter-cli.php`
- **Needs:** as in *How the suites run*, & what `contained-install.sh` needs. From [NCR-0034](../../RECORDS/NCR/NCR-0034.md): a web server's account.
- **Checks:** 36.
- **Can fail:**
  - Seen on 2026-12-04, on v5.1.0's copy, which differs from this commit's only in its version rows. A bootstrap script that is not shipped refused, the same script counted as a pin that failed, & `--check-depends` named as `--pipeline`'s each failed it.
  - Seen on 2026-12-08, on v5.1.2's copy in drop-in 44. engine.php's Environment Core pin left at v4.3.3, & the Starter's Setup Core pin left at v5.1.0, each failed it, & it exited `4`.
  - Seen on 2026-12-08, not planted. With its version rows left at the stamps before v5.1.2, 10 of 36 failed.
- **Twin:** none.
- **Limits:**
  - It installs the Starter, which accepts no pipeline, so nothing is converted.
  - Its version rows name what the Starter pins, so they move with every stamp.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Starter, on v5.1.2's copy, which is not at a commit yet. 36 passed on the tested tree. With engine.php's Environment Core pin left at v4.3.3, checks failed & it stopped with exit `4`, & what it printed names the cause: `It reports v5.1.2 & the Engine requires v4.3.3.` Put back, 36.
  - 2026-12-12, by the Inspector for REL-HRProprietary-v5.1.5, on v5.1.5's copy, blob `5a1dc8a`, in scratch copies of the drop-in over `5b21cc6` assembled as the Starter. 36 passed on the tested tree. With the Starter's Authentication Core pin left at v5.1.1, 3 of 36 failed & it exited `1`. The first is `each of the Engine's cores is the version the Starter pins`, & what it printed names the cause: `Authentication Core FAILED, reports 5.1.5, requires 5.1.1`. With `engine.php` declaring v5.1.4 against the Starter's pin of v5.1.5, 8 failed & it stopped with exit `4`, & what it printed says `The Engine component reports v5.1.4 & this core requires v5.1.5.` Put back, 36.
  - 2026-12-21, by the Inspector for REL-HRProprietary-v5.1.6, on v5.1.6's copy, blob `94d3181`, in scratch copies of the delivery's archive assembled as the Starter, each fault in a copy of its own. 36 passed on the tested tree. With the Starter's Engine pin left at v5.1.5, 8 of 36 failed, the first `-v names the Starter & each tier, at the version each pin requires`, & what it printed names the cause: `The Engine component reports v5.1.6 & this core requires v5.1.5. It was refused.` With `engine.php` declaring v5.1.5 against the Starter's pin of v5.1.6, 8 failed, the same first, & what it printed says `The Engine component reports v5.1.5 & this core requires v5.1.6.` Each then stopped with exit `4`, PHP raising `chdir(): No such file or directory` at line 37. Put back, 36. The exact edits went to the Owner privately.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `4ada924`, in scratch copies of the delivery's archive assembled as the Starter, each fault in a copy of its own. 41 passed on the tested tree. With `--pipeline` asking whether a pipeline loaded before it reads the option, 1 of 41 failed, `--pipeline with an option it does not know lists the ones it does & exits 2`. Of the Inspector's own: the Starter's Authentication Core pin left at v5.1.6 failed 3, the first `each of the Engine's cores is the version the Starter pins`, & `--help-all` printing what `-h` prints failed 1, `--help-all holds the options of --setup, --config & --pipeline, beneath each`. Put back, 41.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `fc97d37`, in scratch copies of its archive assembled as the Starter, each fault in a copy of its own. 41 passed on the tested tree. With `--pipeline` asking whether a pipeline loaded before it reads the option, 1 of 41 failed. Of the Inspector's own: with the Environment Core naming its version twice, it stopped with exit `4` & said `The installed Environment Core does not declare v5.1.7 once.`, the message finding 7 of the record was about. Put back, 41.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `9589be8`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E10, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `9589be8`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-020 `test_identity-cli.php`

- **Path:** [`Documentation/Build/Tests/test_identity-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_identity-cli.php), at commit `9a7eb95`. The Engine's, from v4.3.3.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** how the kernel names the account running it, & what it decides about root by that: the tree check, root's home, the folders root holds, the sweep, the Dependency Core's scratch folder & the loader `-fp` writes. A second PHP runs without posix & without `/proc`, & the tree's entry point is run as root that way. No `whoami`, `id` or `getent` may run.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 50 & 50.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** as in *How the suites run*.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 50 passed on the tested tree, & 50 on the Starter's. With `findAccountDatabaseEntry()` keeping a carriage return, 1 of 50 failed, `an entry is found by any field, & a carriage return is not part of its last`. Put back, 50.
- **Status:** CALIBRATED on 2026-12-10. Expires 2028-01-01.

## T-HRPROPRIETARY-021 `test_depends-cli.php`

- **Path:** [`Documentation/Build/Tests/test_depends-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_depends-cli.php), at commit `9a7eb95`. The Engine's, from v4.3.4.
- **v5.1.7, in the delivery:** blob `ef071819e3055451aaea5b4205462068558bbbb0`, SHA-256 `059dd84a7ea1c786b498f5736e727060b2bd6f9c4f6d99cb38ee4e362b262a33`, calibrated for this copy on 2026-12-22, below. Part 12 holds `installOneDependency()` installing the entry the host has, with an architecture's override applied, from an override that names the host's own architecture, so it needs no machine of another. 99 checks from the Example's assembly & 96 from the Starter's. *Can fail:* Seen on 2026-12-22, on the delivery's copy, in a scratch copy of candidate 8's archive assembled as the Example: with candidate 7's Dependency Core put back, 1 of 99 failed, 12.1, the manifest's first command run where the override names x86_64.
- **v5.2.1, in the delivery:** blob `e771798a0c364cbe57ced65c1b9c592f8bab7521`, SHA-256 `6b4ecccea7c806df5e44131047f3358c36f222ccddd8c75954fcf9324c5dd99c`, calibrated for this copy on 2026-12-25, below. `--subsystem` names whole words. Checks: 102 from the Example's assembly, 99 from the Starter's & 102 from HRDyno's. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E26 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the dependency manifest, read by the Dependency Core's own functions; every program the Engine runs by name, which its half must declare; every program a pipeline runs, which it must declare; & from v5.1.0, what an install of a subsystem covers from another.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 97 & 94.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** a stand-in says what is installed. Nothing is installed or removed & no package manager runs, so a real install is not seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 97 passed on the tested tree, & 94 on the Starter's. With `compareVersionMinimum()` refusing an equal patch, 1 of 97 failed, `APT offering exactly the floor installs as before`. Put back, 97.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `ef07181`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 99 passed on the tested tree, & 96 on the Starter's. With candidate 7's Dependency Core put back, 1 of 99 failed, `12.1 on an x86_64 host, an entry whose override names x86_64 is built by the override's command`. Of the Inspector's own: `installOneDependency()` applying arm64's rules on every host failed the same one. Put back, 99.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `e771798`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E26, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `e771798`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-022 `test_approvals-cli.php`

- **Path:** [`Documentation/Build/Tests/test_approvals-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_approvals-cli.php), at commit `9a7eb95`. The Engine's, from v5.1.0.
- **v5.1.7, in the delivery:** blob `c3e3e71e09a8f4bc221d3dc89394d87c1397d0bf`, SHA-256 `3480a3f0cb0f1b296210e76cd02cb1350609875e3bbc6d3c00249726d33db21e`, calibrated for this copy on 2026-12-22, below. It names the approvals tool by its new name. 102 checks. *Can fail:* not shown in v5.1.7.
- **v5.2.1, in the delivery:** blob `12b96d8ce01006f36dd40c48f3a7dc01754310e1`, SHA-256 `af865afefe84a01381b6e03844e0a0df5a4cb7dd8cc98c585003b72623bbfc71`, calibrated for this copy on 2026-12-25, below. It holds the Engine & the tool to one date with the host & PHP on either side of UTC, the expiry rule at each of its edges, & what each wrong argument writes, which is nothing. Checks: 126, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E20 to E25 & E112 & E113 of `engine-faults.txt`, 8 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the dependency approval records as the Dependency Core reads & judges each, held to `hrconvert2-approvals.py --states` on records written to be hard to read & on every record in the tree; what a record lets the Pipeline Core offer & run, with `--Require Current Dependency Approvals--` TRUE & FALSE; the warnings, `--setup --check-depends`' table & `-v`'s section.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 102 & 102.
- **Can fail:** seen on 2026-12-04, on v5.1.0's copy, this commit's byte for byte. `hrconvert2-approvals.py`'s `--refresh` writing over a record that names a dependency the manifest does not hold, & `--readme` doing the same, each failed the check written for it.
- **Twin:** none. It is what holds the two readers of the records to each other.
- **Limits:** a record both readers take the same wrong way passes.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 102 passed on the tested tree, & 102 on the Starter's. With `approvalState()` lapsing an approval on the day it expires, 3 of 102 failed, among them `2.2 Current Today is current` & `3.1 the tool & the Engine judge the hard record alike`. Put back, 102.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `c3e3e71`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 102 passed on the tested tree, & 102 on the Starter's. With `approvalState()` lapsing an approval on the day it expires, 3 of 102 failed, 2.2, 2.5 & 3.1. Of the Inspector's own: the approvals tool lapsing one so failed 1, `3.1 the tool & the Engine judge the hard record alike`. Put back, 102.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `12b96d8`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E21, planted by T-HRPROPRIETARY-052, as engine-approvals.py did, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `12b96d8`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-023 `test_gate-cli.php`

- **Path:** [`Documentation/Build/Tests/test_gate-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_gate-cli.php), at commit `9a7eb95`. The Engine's, from v5.1.0, from the parts of HRConvert2's own gate suite that need none of its gate programs.
- **v5.2.1, in the delivery:** blob `58e5fee36ca906a5fdce91531f22619f10a7d6b7`, SHA-256 `ec461307f970417fbee8542e8499d4e8a5f815e79bc98eeb7a83ede0b4d9246f`, calibrated for this copy on 2026-12-25, below. It follows the dispatcher's fallback, & holds that an upload or an input the gate refuses is counted once. Checks: 151, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E39 & E144 of `engine-faults.txt`, 2 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Gate Core: each block alone, at the edge of each rule & past the budget, what a gate program declares, the allowlist, loading, refusing & `-v`; `gateUpload()` with each verdict; & the Pipeline Core handing a candidate the copy a program rewrote, refusing, trying the next & raising 34011.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*. From [NCR-0034](../../RECORDS/NCR/NCR-0034.md): PHP's xml for twelve checks, each of which says so without it.
- **Checks:** 149 & 149.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - It writes its own gate programs, so the gate programs an application ships are not run here.
  - It does not hold the end of the allowlist's version pattern. With the pattern's `$` dropped, all 149 checks passed on 2026-12-10, so a pin with text after its numbers is not held.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 149 passed on the tested tree, & 149 on the Starter's. With `filterAllowlist()` no longer checking a program's name, 2 of 149 failed, 3.6 & `3.7 getAcceptedGatePrograms() refuses a name that is not plain`. Put back, 149. A first plant, in the version pattern, passed every check: see *Limits*.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `58e5fee`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E39, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `58e5fee`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-024 `test_contract-cli.php`

- **Path:** [`Documentation/Build/Tests/test_contract-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_contract-cli.php), at commit `9a7eb95`. The Engine's, from v4.3.4.
- **v5.1.7, in the delivery:** blob `a70cf6d6e17ed7aa76582e8fa558ab0e321bfbc0`, SHA-256 `ed9ec76db982d7b9fc0733b12b7c87a46296a526628e133aecbbf51ec7b40d45`, calibrated for this copy on 2026-12-22, below. It names the checkers by their new names. 34 checks. *Can fail:* not shown in v5.1.7.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** strict contract mode: the six values, what sets one in a contract's text, & an Engine that does not start without one. Each code checker's check named `strict`, run as a program from folders the suite writes, must name exactly what the Engine names.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 34 & 34.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** it holds the six values strict mode has. A seventh is held only once the suite names it.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 34 passed on the tested tree, & 34 on the Starter's. With `strictContractNames()` missing `EngineSettingDefaults`, 10 of 34 failed, the first `strictContractNames() lists the six values, in the order they are reported`. Put back, 34.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `a70cf6d`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 34 passed on the tested tree, & 34 on the Starter's. With `strictContractNames()` missing `EngineSettingDefaults`, 10 of 34 failed, the first `strictContractNames() lists the six values, in the order they are reported`. Of the Inspector's own: `engine-check.sh` saying nothing of a value the contract does not set failed 2, among them `both report all six where the contract sets none`. Put back, 34.
- **Status:** CALIBRATED on 2026-12-10, & on 2026-12-22 for v5.1.7's copy, blob `a70cf6d`, in the delivery. Each expires 2028-01-01.

## T-HRPROPRIETARY-025 `test_pages-cli.php`

- **Path:** [`Documentation/Build/Tests/test_pages-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_pages-cli.php), at commit `9a7eb95`. HRCloud3's suite for the Page Core, the Engine's from v5.0.0.
- **v5.1.7, in the delivery:** blob `56235cab09516ab5d0fece56fea5dc90d22fcc48`, SHA-256 `297b7dc1ecc5387a04471caa6c76fe725eeb5bb4fd50891e6ad601742ddb421b`, calibrated for this copy on 2026-12-22, below. It takes HRCloud3 v1.1.3's Part 9: the appearance an account keeps, on the request's rung of each ladder. 67 checks. *Can fail:* not shown in canon. HRCloud3's planted faults on its own copy are in its register.
- **v5.2.1, in the delivery:** blob `3038068b1f152670a3c815c61ad97685a8c1a273`, SHA-256 `d5d40f0d621c10ba1f36c740349b5e47b225c1b1889a21d7d64641511f47dcbd`, calibrated for this copy on 2026-12-25, below. One comment's line, & no check changed. Checks: 67, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E73 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Page Core against interfaces it writes: names, the contract's pages & assets, the interface, language & color ladders, inheritance from the base, exact versions, building a page, the interfaces a page offers, the provenance log, component markers & `-v`.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 54 & 54.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** a page is built as text & no browser renders it, so its HTML's validity & its console are not seen (ASP-0009). No kit example carries the Page Core yet.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 54 passed on the tested tree, & 54 on the Starter's. With `interfaceNameIsUsable()`'s pattern unanchored at its end, 1 of 54 failed, `an interface is 1 to 64 letters, digits & underscores`. Put back, 54.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `56235ca`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 67 passed on the tested tree, & 67 on the Starter's. With `interfaceNameIsUsable()`'s pattern unanchored at its end, 1 of 67 failed, `an interface is 1 to 64 letters, digits & underscores`. Of the Inspector's own: the color an account keeps left out failed 2, the first `each choice the account keeps is drawn with, in place of the request's`. Put back, 67.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `3038068`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E73, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `3038068`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-026 `test_storage-cli.php`

- **Path:** [`Documentation/Build/Tests/test_storage-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_storage-cli.php), at commit `9a7eb95`. HRCloud3's suite for the Storage Core, the Engine's from v5.0.0.
- **v5.1.7, in the delivery:** blob `199ff055f6a35d71c94270770bc43ecc7980ac44`, SHA-256 `02a28a9ab94ac6043f6d5a20ade614d3a35755f229f9d17ca4a770d5a42d3ec1`, calibrated for this copy on 2026-12-22, below. It takes HRCloud3 v1.1.1's & v1.1.4's parts: compression, & the write action. 255 checks. *Can fail:* not shown in canon. HRCloud3's planted faults on its own copy are in its register.
- **v5.2.1, in the delivery:** blob `68ed31ab4f3000d6c99d55e408f8e563235052e7`, SHA-256 `3391b60bf4a8a6728bf99f19de8d06cea3a16b3d8260fcdde503781058fc913d`, calibrated for this copy on 2026-12-25, below. HRCloud3 v1.1.6's new parts, [NCR-0041](../../RECORDS/NCR/NCR-0041.md) & [NCR-0064](../../RECORDS/NCR/NCR-0064.md), & canon's own for an upload & a copy, [NCR-0065](../../RECORDS/NCR/NCR-0065.md). Checks: 286, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E50 to E52 & E59 to E67 of `engine-faults.txt`, 12 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Storage Core against libraries it makes: spaces & who may write them, quotas, the trash, sweeps & `-v`; libraries at the install level & personal ones at the user level, encrypted & converted, with a page or a run interrupted at each moment that matters; sealed names; & the rules that organize files.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 237 & 237.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:**
  - Each interruption happens at the moment a stand-in chooses. No kit example carries the Storage Core yet, so it runs against libraries it makes, not an application's.
  - It does not hold three things `writeStorageFileOver()` & the write action do: refuse a library that is not a personal one, answer a file whose user's key is not open with a sign in, & look at the file again just before it is replaced. With each taken out on 2026-12-22, all 255 passed.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 237 passed on the tested tree, & 237 on the Starter's. With `storageNameIsUsable()` accepting `..`, 4 of 237 failed, the first naming `accepted ".."`. Put back, 237.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `199ff05`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 255 passed on the tested tree, & 255 on the Starter's. With `storageNameIsUsable()` accepting `..`, 4 of 255 failed, the first naming `accepted ".."`. Of the Inspector's own: a file whose name says it is compressed already tried all the same failed 5. Put back, 255. Three more of the Inspector's own passed every check: see *Limits*.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `68ed31a`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E50, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `68ed31a`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-027 `test_encryption-cli.php`

- **Path:** [`Documentation/Build/Tests/test_encryption-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_encryption-cli.php), at commit `9a7eb95`. HRCloud3's suite for the Encryption Core, the Engine's from v5.1.0.
- **v5.1.7, in the delivery:** blob `ac3210765427297de44bc70cfd678e4c4c0175a4`, SHA-256 `f8adfa5c24b48b508086a8cb403e72f3420ff7d09d5eaa43b1e9f0d4dbf04d58`, calibrated for this copy on 2026-12-22, below. It takes HRCloud3 v1.1.1's Part 14: the compressed format, read back by an opener of the suite's own. 115 checks. *Can fail:* not shown in canon. HRCloud3's planted faults on its own copy are in its register.
- **v5.1.7, in the corrected delivery:** blob `e5b0ad9e1f2933e84f2d1057bcf83760c5e9eaba`, SHA-256 `dc86cb028706ef3a065eb318afb7beda1dae62536f6ef7495726d146f6d11938`, calibrated for this copy on 2026-12-22, below. It lifts two functions the kernel gains, & no check changed. Checks: 115 & 115.
- **v5.2.1, in the delivery:** blob `ba26d628f3059cb88fce19a67571debd8a6127d5`, SHA-256 `4483e6030a518632e1ca9f879763953153ccbc49a92a02ba01a18cbf727a126c`, calibrated for this copy on 2026-12-25, below. It says what PHP lacks through the library. No check changed. Checks: 115, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E70 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the Encryption Core: its format, read back by an opener of the suite's own; files of every length that matters, damaged, cut, spliced or swapped; short reads & shredding; the data key made, kept, repaired & refused; a user's key wrapped & refused; recovery keys; sealed boxes; & sealed names, opened with sodium alone.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*, with PHP's sodium extension.
- **Checks:** 94 & 94.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** every key is made in the run, in a Secrets folder the suite makes, so a key from a real installation is not seen.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 94 passed on the tested tree, & 94 on the Starter's. With `encryptionCountBytes()` writing a count most significant byte first, 4 checks failed, the first `a count is written as eight bytes, least significant first, & read back as it was`, & it stopped with exit `4`. Put back, 94.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `ac32107`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 115 passed on the tested tree, & 115 on the Starter's. With a count's bytes written in the other order, 4 failed, the first `a count is written as eight bytes, least significant first, & read back as it was`, & the suite stopped with exit `4`. Of the Inspector's own: the mark of a compressed file's index changed failed 9 of 115. Put back, 115.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `e5b0ad9`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 115 passed on each tested tree. With a count's bytes read in the other order, 8 failed, the first `a count is written as eight bytes, least significant first, & read back as it was`, & it stopped with exit `4`. Put back, 115.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `ba26d62`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E70, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `ba26d62`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-028 `test_userkeys-cli.php`

- **Path:** [`Documentation/Build/Tests/test_userkeys-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_userkeys-cli.php), at commit `9a7eb95`. HRCloud3's suite for each user's own key, the Engine's from v5.1.0. v5.1.5 changed it, blob `85e3b09`, which is this commit's.
- **v5.1.7, in the delivery:** blob `c93d33531b3a48b8f0b283791c768c479c756f9a`, SHA-256 `ae9c440a1d22c6b9a8076d5aa7d91ec828ace450801f264051332c01b8418263`, calibrated for this copy on 2026-12-22, below. It takes HRConvert2 v4.4.8's two checks of a pass, NCR-0014's check of an administrator's new password, & HRCloud3 v1.1.5's Parts 15 & 16, a pass that keeps keys & the limit on a password a page gives again. 95 checks. *Can fail:* Seen on 2026-12-21, on the delivery's copy, in scratch copies of candidate 6's archive assembled as the Example: with the Generation left alone in the password branch of `changeAccountByAdministrator()`, 1 of 95 failed, `an administrator's new password ends every sign in made with the old one, & moves the Generation on once`.
- **v5.1.7, in the corrected delivery:** blob `b4bca1ee89b8dc53c0a29507b774c8d40c34880b`, SHA-256 `6e556b248e7c5514d765a24894e3d6178715296aa0ba776537dd8d7c757bac57`, calibrated for this copy on 2026-12-22, below. Part 17, new, holds how long a wrong password takes to refuse, whichever scheme keeps an account's & where there is no account, by the work each check does, with a PHP that has Argon2id & as one without it, & by the clock. [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md) finding 3. Checks: 103 & 103. *Can fail:* Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: five faults in how a password is hashed & checked, the check put back as the held delivery made it among them, failed 3, 3, 2, 2 & 1.
- **v5.2.1, in the delivery:** blob `97431a1d6bfabccd4fbbdea46da02eab9f1cf17f`, SHA-256 `3103dd3815e6f93632786ffa22f54355821b5fffc6b425bcbc30e2a20cee4670`, calibrated for this copy on 2026-12-25, below. HRCloud3 v1.1.6's new part, & it says what PHP lacks. Checks: 106, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E53 & E54 of `engine-faults.txt`, 2 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** each user's own key, through the Authentication Core's own functions, against accounts it makes: given at sign in, kept, wrapped again, locked, recovered & never written over; `--Recovery Keys--`; the terms of service & the privacy policy; & from v5.1.1, an account disabled & enabled again.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*, with PHP's sodium extension, & from v5.1.5's copy its pcntl extension as well. Without pcntl, one check fails, & its detail says why. From [NCR-0034](../../RECORDS/NCR/NCR-0034.md): PHP's mbstring, without which it stops & says so.
- **Checks:** 65 & 65. In v5.1.5's copy, 83 & 83: Parts 13 & 14 hold the limit on attempts, a trade asked again & a pass for an upload.
- **Can fail:** seen on 2026-12-07, on v5.1.1's copy, this commit's byte for byte. Disable & enable reverted to leaving an account's Generation alone, so a disabled account's sign ins outlived it, & Part 11's check failed.
  - Seen on 2026-12-12, on v5.1.5's copy in the drop-in above, each in a copy of the Example's assembly run with T-HRPROPRIETARY-008: two faults in the limit on attempts failed 6 & 1 of 83; a trade asked again making a new key failed 3; a pass not spent failed 3; & a pass's window ignored failed 1. Each exited `1`.
- **Twin:** none.
- **Limits:**
  - It runs the Authentication Core's functions against accounts it makes, so a sign in over HTTP is not seen.
  - Until v5.1.7's copy it did not hold `--account --password` ending every sign in made with the old password. With the Generation increment taken out of `changeAccountByAdministrator()`'s password branch, all 65 checks passed on 2026-12-10, & all 83 on v5.1.5's copy on 2026-12-12. NCR-0014. v5.1.7's copy holds it: the same fault fails 1 of 95.
  - v5.1.5's copy does not hold that a pass signs nothing in once its account is disabled or given a new password. With `spendUploadPass()` taking every sign in for live, all 83 checks passed on 2026-12-12. Its check for an ended sign in signs out first, which removes the record, so the pass is never found. The core calls `signInIsLive()`, so nothing is exposed. REL-HRProprietary-v5.1.5 finding 4, & REL-HRConvert2-v4.4.7 finding 6 for HRConvert2's copy. v5.1.7's copy holds it: the same fault fails 3 of 95.
  - Until the corrected delivery's copy it did not hold that a wrong password takes as long to refuse for an account as for a username no account has. In v5.1.7's delivery it did not, for an account whose password the command line set, & every suite passed. [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md) finding 3. Part 17 holds it.
  - It does not hold that an account's encryption keys go when the account does, & neither does T-HRPROPRIETARY-032. With `removeAccountByAdministrator()` leaving them, every check of both passed on 2026-12-22. [NCR-0070](../../RECORDS/NCR/NCR-0070.md).
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 65 passed on the tested tree, & 65 on the Starter's. With a disable no longer moving the account's Generation on, 1 of 65 failed, Part 11's `disabling an account & enabling it again ends every sign in it had, & moves its Generation on once for each`. Put back, 65. A first plant, in the password branch, passed every check: see *Limits* & NCR-0014.
  - 2026-12-12, by the Inspector for REL-HRProprietary-v5.1.5, on v5.1.5's copy, blob `85e3b09`, in scratch copies of the drop-in over `5b21cc6` assembled as the Example, each fault in a copy of its own. 83 passed on the tested tree & 83 on the Starter's, & 83 in each of ten more rounds on each. Each of the canon chat's five faults failed it as its *Can fail* line says, 6, 1, 3, 3 & 1 of 83, each with exit `1`. Of the Inspector's own: canon's optional number made required again stopped it at its first trade sent with the key alone, `STOPPED. Nothing caught ArgumentCountError, "Too few arguments to function exchangeSignInKey(), 1 passed … and exactly 2 expected"`, exit `4`; two more faults in the limit on attempts failed 2 & 1 of 83; & `tradeSecret()` keyed with a constant in place of the sign in's random bytes failed 1, `a trade's number is read only as 32 lower case hexadecimal digits, & the secret it makes needs all three of its parts`. Put back, 83. Two more passed every check: see *Limits*. The exact edits went to the Owner privately.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `c93d335`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 95 passed on the tested tree, & 95 on the Starter's. With the Generation left alone in the password branch of `changeAccountByAdministrator()`, 1 of 95 failed, `an administrator's new password ends every sign in made with the old one, & moves the Generation on once`, which is NCR-0014's check. Of the Inspector's own: `spendUploadPass()` taking every sign in for live failed 3, two of them a pass given before its account was disabled or took a new password; & the keys a pass keeps wrapped for the sign in's key in place of the pass failed 3. Put back, 95.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `b4bca1e`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 103 passed on each tested tree. With an account bcrypt keeps no longer checked with Argon2id too, 2 of 103 failed, `a wrong password is refused with the same work whatever the account keeps` & the clock's. Of the Inspector's own: a hash of a lower cost checked with less work failed 2, the second where the web server's PHP has no Argon2id. Each ran with nothing else on the machine. Put back, 103.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `97431a1`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E53, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `97431a1`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-029 `test_limits-cli.php`

- **Path:** [`Documentation/Build/Tests/test_limits-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_limits-cli.php), at commit `9a7eb95`. The Engine's, from v5.0.0.
- **v5.1.7, in the delivery:** blob `fdc1633d213b6f3fa3e83923213f862811e1845b`, SHA-256 `51fd037909bbd9b6166a31f2530776769e04c8f2496b4ce74c165734a8642a3c`, calibrated for this copy on 2026-12-22, below. From candidate 7 it lifts the OCR pipeline expecting the `unlink()` the pipeline makes now, & nothing else of it changed. Part 4 holds LibreOffice refused where no sandbox was built, & two new parts hold WO-0012's last tests: a converter that left nothing is asked once, & the Example's imagemagick, tesseract & mat2 are refused where no sandbox can be built. 37 checks from the Example's assembly & 34 from the Starter's, which holds none of the Example's profiles. *Can fail:* Seen on 2026-12-21, on the delivery's copy, in scratch copies of candidate 6's archive assembled as the Example, each fault in a copy of its own, one check each: the shared LibreOffice module's refusal taken out; v5.1.6's attempt loop put back in the Audio pipeline, which asked its converter 3 times; & RequireSandbox taken out of the Example's imagemagick profile.
- **v5.1.7, in the corrected delivery:** blob `4e6a0b87c9f7836d52fbe5cc4ddfd8cca073e173`, SHA-256 `f91df27fc32b63095f9a44b38c5ef1ae4d18574493b149de61c65e60f410b75e`, calibrated for this copy on 2026-12-22, below. Its OCR part follows the pipeline v5.1.7 takes from HRConvert2, & asks each of that pipeline's tools whether it is run where no sandbox can be built. Checks: 41 & 38. *Can fail:* Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: OCR running a command the sandbox refused, & its page split going on though it was refused, failed 2 each, & the three faults its entry names below 1 each.
- **v5.2.1, in the delivery:** blob `6c7f9c5451e8076c4f48b62888123ba10177df72`, SHA-256 `94e7b13c628e5b76b35bfa6b3194b5b4c1d2cb4701f66cd652378c268e37ee30`, calibrated for this copy on 2026-12-25, below. A refused command is handed back empty, a profile's environment reaches a tool without a sandbox, & PHP's own time limit is longer than the longest stream, at 21 & at 60 minutes too. Checks: 44 from the Example's assembly, 41 from the Starter's & 41 from HRDyno's. *Can fail:* Seen on 2026-12-23, on v5.1.8's copy, blob `2cb2f40`, planted by T-HRPROPRIETARY-052: faults E11 & E36 to E38 of `engine-faults.txt`, 4 in all, were each caught. In this copy its stand-in for the sandbox's launcher gives one answer more, & nothing else moved. Not seen since on this one.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the limits a command runs under: a command in a user scope, run for real through a stand-in `systemd-run`, & its time limit; whether `sandboxCommand()` built a sandbox & what `sandboxWasBuilt()` keeps; the LibreOffice module's command with & without one; the OCR page split refused; Identify's watchdog leaving nothing running; & the three sweeps `--File Deletion Age Threshold--` decides.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 31 & 31.
- **Can fail:** Not yet shown.
- **Twin:** none.
- **Limits:** `systemd-run` is a stand-in, so a real scope's limits are not seen being enforced.
- **Calibrated:** 2026-12-10, by the Inspector for REL-HRProprietary-v5.1.2, in a scratch copy of drop-in 44 over `6235cad` & assembled as the Example, where this tool is this commit's byte for byte. 31 passed on the tested tree, & 31 on the Starter's. With a threshold of 0 sweeping after all, 4 of 31 failed, the first `a threshold of 0 sweeps nothing, & is no warning`. Put back, 31.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `fdc1633`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 37 passed on the tested tree, & 34 on the Starter's. One of 37 failed for each: the shared LibreOffice module's refusal taken out; v5.1.6's attempt loop put back in the Audio pipeline, which ran its converter 3 times; & RequireSandbox taken out of the Example's imagemagick profile. Of the Inspector's own, one each: a converter that left nothing always asked again, & RequireSandbox taken out of the mat2 profile. Put back, 37.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `4e6a0b8`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 41 passed on the tested tree & 38 on the Starter's. OCR running a command the sandbox refused failed 2 of 41, & its page split run though it was refused 1, by the Inspector's own wording of that fault. The shared LibreOffice module's refusal taken out failed 1, & RequireSandbox taken out of the Example's imagemagick profile 1. Of the Inspector's own: RequireSandbox taken out of the tesseract profile failed 1. Put back, 41.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `6c7f9c5`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E11, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `6c7f9c5`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-030 `test_gate_programs-cli.php`

- **Path:** [`Documentation/Build/Tests/test_gate_programs-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_gate_programs-cli.php), at commit `9a7eb95`, blob `50ee321129d1ace99bf9c65745ce0d875d980866`, new in v5.1.6. SHA-256 `7fed6024f2075c2deda92a98eff4a3c315b6132f05716eabd00d54a4987a1f17`. The Engine's own, for the gate programs canon took from HRConvert2 v4.4.8.
- **v5.1.7, in the delivery:** blob `724e1b3371e4f8ac20924ea3afff57d16ba8c712`, SHA-256 `e22a9b3095142103f75287d46319d230d3eefde694b03d73779c3b9ebfa5dd85`, calibrated for this copy on 2026-12-22, below. Part 3 holds the Model pipeline's six inputs, ModelBlender's & Preview's 3ds, & every program in the folder opened directly, because the Model pipeline reads no 3ds or dae from v5.1.7. 44 & 44 checks. *Can fail:* Seen on 2026-12-21, on the delivery's copy, in scratch copies of candidate 6's archive assembled as the Example: HRConvert2's F34 failed 11 of 44 & its F35 4 of 44, as on v5.1.6's copy.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the library's gate programs, run by the Gate Core. The OBJ program's declarations & its load. OBJ files handed to `gateUpload()` as the Pipeline Core hands the Model pipeline its input, each check holding the outcome, the copy byte for byte, the warning & its count, & the staged file unchanged: the OBJ's own name in another case, quoted, percent encoded & on a line a carriage return ends, white space up to 0x20 before `mtllib` & after it, plain names kept, & paths, drives, schemes & the folder above left out. The Model pipeline's `$PipelineGates`, each program it names loaded at its version & judging its input, & each program opened directly, refusing & naming the application.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 45 & 45.
- **Can fail:** Seen on 2026-12-21, on the delivery's copy, in a scratch copy of the delivery's archive assembled as the Example. HRConvert2's F34, planted in `obj.php`, a library named as the OBJ itself kept, failed 11 of 45: 2.1 to 2.8, 2.10, 2.19 & 2.20. Its F35, only a space or a tab taken after `mtllib`, failed 4 of 45: 2.7, 2.9, 2.10 & 2.20.
- **Twin:** HRConvert2's `hrconvert2-test-e2e.py`, parts 3.20 & 3.21, which hold the same two faults through Blender in an installation.
- **Limits:**
  - The OBJ program alone is held to its rules. The other six are loaded, & opened directly, & nothing more.
  - No reader runs, so what Assimp, MeshLab or Blender would make of a copy is not seen.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProprietary-v5.1.6, on the delivery's copy, blob `50ee321`, in scratch copies of the delivery's archive assembled as the Example, & for F34 as the Starter too, each fault in a copy of its own. 45 passed on each tested tree. HRConvert2's F34 failed 11 of 45 on each assembly, & its F35 4 of 45, each as *Can fail* says. Of the Inspector's own: the OBJ's own name compared in its own case only failed 1 of 45, 2.2 `a library named as the OBJ itself in another case is left out, & the gate says it left 1 out`; & `off.php`'s guard naming HRConvert2 again failed 1, 3.3 `off.php opened directly stops, & says Application-34000, because nothing has named the application`. Each exited `1`. Put back, 45 on each. Added to v5.1.5's assembly, it stopped at once with exit `4`, saying the tree holds no OBJ gate program. The exact edits went to the Owner privately.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `724e1b3`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 44 passed on the tested tree, & 44 on the Starter's. HRConvert2's F34 failed 11 of 44 & its F35 4. Of the Inspector's own: ply left out of the Model pipeline's `$PipelineGates` failed 1, 3.1. Put back, 44.
- **Status:** CALIBRATED on 2026-12-21, for blob `50ee321`, which is this commit's, & on 2026-12-22 for v5.1.7's copy, blob `724e1b3`, in the delivery. Each expires 2028-01-01.

## T-HRPROPRIETARY-031 `test_sandbox_root-cli.php`

- **Path:** [`Documentation/Build/Tests/test_sandbox_root-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_sandbox_root-cli.php), at commit `9a7eb95`, blob `0c1a34ffc21476170b503e994f1a3f40a2f60f0e`, new in v5.1.6. SHA-256 `41a8bc3c3f406876c520bd03a2df9a98c94b6da7a689b011a0fa39d3d50c77ff`. The Engine's own, for Change 16 of HRProtect v1.0.0.
- **v5.1.7, in the corrected delivery:** blob `150b76361980130065d7015247cedb6d964e7587`, SHA-256 `9113f56dffaf149b3b325435a6c73a2f09d7bb372a7f49f2f9836c9fc210813b`, calibrated for this copy on 2026-12-22, below. It lifts the Engine as v5.1.7 has it. No check changed. Checks: 8 & 8.
- **v5.2.1, in the delivery:** blob `7668de702360e7dc2dcc29bdcf51098372066c06`, SHA-256 `703f571216e7076d130618d4a1fa65e7348fd914993edf0e1ea29002e39ca625`, calibrated for this copy on 2026-12-25, below. It stops & says why where `nobody` may build no sandbox, [NCR-0034](../../RECORDS/NCR/NCR-0034.md) item 1. No check changed. Checks: 8, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on v5.1.8's copy, blob `e32fb05`, planted by T-HRPROPRIETARY-052: fault E81 of `engine-faults.txt` was caught. In this copy its stand-in for the sandbox's launcher gives one answer more, & nothing else moved. Not seen since on this one.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** `sandboxCommand()`, lifted out of `engine.php` with stand-ins for what it asks of the host, as `test_limits-cli.php` lifts it, & the command it returns run through the machine's bubblewrap. Built by root: `/proc/sys` bound read only once, straight after `--proc /proc`, a tool refused a kernel setting it opens to write, `Read-only file system`, & still reading it. Built by another account: root's command but for the flag, & the same open refused, `Permission denied`, as it is in root's sandbox run by that account. Last, the setting is what it was.
- **Run:** from the Example's assembly & from the Starter's: `sudo bash Documentation/Build/Tests/contained-install.sh php Documentation/Build/Tests/test_sandbox_root-cli.php`
- **Needs:** what `contained-install.sh` needs, bubblewrap & `setpriv`, the account `nobody`, 65534, & a `/proc/sys/kernel/panic` to read. It stops outside `contained-install.sh`, where a sandbox cannot make a `/proc` of its own. It needs a host where `nobody` may build a user namespace with bubblewrap inside the runner, which Ubuntu 24.04's default does not allow: there 2.2, 2.3 & 2.4 fail with bubblewrap's `loopback: Failed RTM_NEWADDR: Operation not permitted`, & it does not stop to say why. REL-HRProprietary-v5.1.6 records the arrangement it passed under on such a host. [NCR-0034](../../RECORDS/NCR/NCR-0034.md).
- **Checks:** 8 & 8.
- **Can fail:** Seen on 2026-12-21, on the delivery's copy, in a scratch copy of the delivery's archive assembled as the Example. With the flag taken out of `sandboxCommand()`, as HRProtect's F100-17 takes it, 2 of 8 failed, 1.1 & 1.2. The tool's open was let through, & 3.1 found the setting unchanged.
- **Twin:** HRProtect's `hrprotect-e2e.sh`, part 25, which holds the same flag through a scan, with F100-17.
- **Limits:**
  - The stand-ins build the sandbox with no identity, account, profile or overlay flags of an application's, & `limitCommand()` hands the command back as it was.
  - Root may write beneath `/proc/sys` inside `contained-install.sh`. The tool opens one setting & writes nothing.
  - It does not hold the other files of `/proc` that NCR-0035's correction 2 names.
- **Calibrated:** 2026-12-21, by the Inspector for REL-HRProprietary-v5.1.6, on the delivery's copy, blob `0c1a34f`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own, each run by this command & again under the arrangement the record gives, on Ubuntu 24.04.5 with its default restriction. Under the arrangement 8 passed on the tested tree, & on the Starter's. HRProtect's F100-17 failed 2 of 8, 1.1 & 1.2, the open let through, & 3.1 found the setting unchanged. Of the Inspector's own: the flag placed before `--proc /proc` failed 1.1 & 1.2, the open let through; & the flag set where `$RunningAsRoot` is not TRUE failed 3, 1.1, 1.2 & 2.1. Each exited `1`. By this command each failed those & 2.2 to 2.4 as well. Put back, 8 under the arrangement. Added to v5.1.5's assembly, 1.1 & 1.2 failed under the arrangement, the open let through. The host's `kernel.panic` was what it was before every run & after. The exact edits went to the Owner privately.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `150b763`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 8 passed on each tested tree. With the read only mount taken out of `sandboxCommand()`, 2 of 8 failed, 1.1 & 1.2, the open let through. Put back, 8.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `7668de7`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E81, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `7668de7`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-032 `test_administration-cli.php`

- **Path:** `Documentation/Build/Tests/test_administration-cli.php`, at commit `9a7eb95`, blob `87c95e3ed2d0d6a70fdb82a98bd6a6bf82943dd5`, new in v5.1.7 & changed in v5.2.1. SHA-256 `3302685ce64e1436535fa21b476c9d88222458a611e7f369296deb818b6fc361`. HRCloud3's, from its v1.1.2, which canon takes with HRCloud3's changes to the Engine to its v1.1.5. HRCloud3 registers its own copy as T-HRCLOUD3-002.
- **v5.1.7, in the corrected delivery:** blob `c125bb9871e8bb16346cac15a11dcc4e001fb02f`, SHA-256 `65b0971b1efeebb01f183de4272c819eb0cd0a0b8da81733dad484dd87bb354f`, calibrated for this copy on 2026-12-22, below. One new check, of what an account's removal takes, & two marks corrected by NCR-0052. Checks: 61 & 61. *Can fail:* Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: an account's removal that leaves something of it behind failed 1.
- **v5.2.1, in the delivery:** blob `87c95e3ed2d0d6a70fdb82a98bd6a6bf82943dd5`, SHA-256 `3302685ce64e1436535fa21b476c9d88222458a611e7f369296deb818b6fc361`, calibrated for this copy on 2026-12-25, below. An account's removal takes the record of its encryption keys, [NCR-0070](../../RECORDS/NCR/NCR-0070.md), & it says what PHP lacks. Checks: 62, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E71 & E72 of `engine-faults.txt`, 2 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what the Authentication Core gives an administrator's page, through the core's own functions against accounts it makes: the four account actions & `SignInAccount`, the password a page gives again for keys & for administration, refused for a user before it is checked or counted, & counted & limited for an administrator, each change & each refusal, a record made an administrator's between two looks, every account described, `--account`'s disable & enable ending sign ins, the newest warnings & errors read back out of logfiles it writes, & the appearance a user's own page keeps in their account.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 60 & 60.
- **Can fail:** Not yet shown in canon. HRCloud3's planted faults on its own copy are in T-HRCLOUD3-002.
- **Twin:** none.
- **Limits:**
  - No page is drawn. What an interface shows of what it is handed is the application's.
  - The framing policy is read through stand-ins for `header()` & `headers_sent()`, so no browser enforces it here.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `83af655`, in scratch copies of the delivery's archive assembled as the Example, & as the Starter for one, each fault in a copy of its own. 60 passed on each tested tree. With `--account --disable` leaving the Generation alone, 1 of 60 failed, `--account --disable moves the account's Generation on, so its sign ins end, & --account --enable moves it on again, so none comes back`. Of the Inspector's own: an administrator's own account no longer told apart from another failed 1, on the Starter's; & the Generation moved on for a sign out alone, on an administrator's page, failed 3. Put back, 60.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `c125bb9`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 61 passed on each tested tree. With an account's removal leaving something of it behind, 1 of 61 failed. Of the Inspector's own: with its files left behind, the same check failed. Put back, 61.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `87c95e3`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E71, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `87c95e3`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-033 `test_apps-cli.php`

- **Path:** `Documentation/Build/Tests/test_apps-cli.php`, at commit `9a7eb95`, blob `2c50f65a359d50cb11f38e63b835eee094556336`, new in v5.1.7 & changed in v5.2.1. SHA-256 `3058162ab807b506c94e94ff5ca93eb465bd283811dfbf12ea9949d5a36cc2b8`. HRCloud3's, from its v1.1.4, which brought the App Core, with canon's two changes: it names the Engine's default entry point, `app.php`, & it writes a Notes of its own where the tree carries none, as neither of canon's examples does. HRCloud3 registers its own copy as T-HRCLOUD3-016.
- **v5.2.1, in the delivery:** blob `2c50f65a359d50cb11f38e63b835eee094556336`, SHA-256 `3058162ab807b506c94e94ff5ca93eb465bd283811dfbf12ea9949d5a36cc2b8`, calibrated for this copy on 2026-12-25, below. HRCloud3 v1.1.6's new part, an app that may open the one file its user opened. Checks: 124, from each of the three assemblies. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E55 to E58 of `engine-faults.txt`, 4 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the App Core, held to `ABOUT_APPS.txt`, against apps it writes: what may name an app's file, the allowlist, what a folder may hold & every way it may not, the manifest & every way it is refused, an app refused once a request with a warning, what a page is told of each app, the app a request names, every status, header & body a browser is sent for an app's file, & the policy the page that frames an app is sent.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 80 & 80. It ends `apps: N checks`, as HRCloud3's copy does.
- **Can fail:** Not yet shown in canon. HRCloud3's planted faults on its own copy are in T-HRCLOUD3-016.
- **Twin:** none.
- **Limits:**
  - Headers & bodies are read through stand-ins, so no browser enforces a policy here.
  - The page's half of apps, which answers what an app asks, is an interface's, & is not here.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `6e1ee9c`, in scratch copies of the delivery's archive assembled as the Example, & as the Starter for one, each fault in a copy of its own. 80 passed on each tested tree. With an app's page given to any frame, whatever site holds it, 1 of 80 failed, `an app's page asked for into a frame of another site is refused, 403, in a sentence in a sandbox`. Of the Inspector's own: an app of another version accepted failed 3, on the Starter's, the first `a manifest like Wrong's says nothing, & says it reports v2.0.0 & the application requires v1.0.0`. Put back, 80.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `2c50f65`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E55, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `2c50f65`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-034 `test_pipeline_output-cli.php`

- **Path:** `Documentation/Build/Tests/test_pipeline_output-cli.php`, at commit `9a7eb95`, blob `1a05a7787f484045361db943155a3e71b8b6f8ce`, new in v5.1.7. SHA-256 `ea4726d737ed2db6a87d2feb30cd78506a5a1f9d8671b8087cfbae2977063325`. The Engine's own.
- **v5.1.7, in the corrected delivery:** blob `1a05a7787f484045361db943155a3e71b8b6f8ce`, SHA-256 `ea4726d737ed2db6a87d2feb30cd78506a5a1f9d8671b8087cfbae2977063325`, calibrated for this copy on 2026-12-22, below. It holds the OCR pipeline v5.1.7 takes from HRConvert2, whose rule is that a page that cannot be read ends the scan with an error, & four new checks of how a scan's text is handed over. Checks: 36 & 36. *Can fail:* Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: candidate 6's LaTeX pipeline put back failed 4 & its shared LibreOffice module 2; one page counted of every scan failed 16, no line's end after a page's text 15, a page that cannot be read passed over 2, & two faults in what the LaTeX & OCR pipelines hand over 2 each.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what the LaTeX & OCR pipelines take from a converter & hand on, & what the shared LibreOffice module copies, through `typesetLaTeX()`, `ocrFiles()`, `makeLibreOfficeInput()` & `convertWithLibreOffice()` lifted out of the tree, with the kernel's & the Pipeline Core's functions they take a file with: the PDF TeX writes, the line its log says it stopped at & a second pass, with the user's folder on the conversion's filesystem & on the other scratch filesystem; the pages of a scanned PDF by each OCR method, in the order of their numbers, a PDF that holds its text by both methods that read one, & a selection of both, [NCR-0040](../../RECORDS/NCR/NCR-0040.md).
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*. It uses both scratch filesystems `contained.sh` makes.
- **Checks:** 32 & 32.
- **Can fail:** Seen on 2026-12-22, on the delivery's copy, in scratch copies of candidate 7's archive assembled as the Example, each fault in a copy of its own: candidate 6's LaTeX pipeline put back, 4 of 32; its OCR pipeline, 12; its shared LibreOffice module, 2; OCR's pages taken in the order of their names, 1, the eleventh read third; the automatic method's look for text taken out, 2, a scan & a selection given blank pages. With all three of candidate 6's files, 18.
- **Twin:** none.
- **Limits:**
  - No converter runs. A stand-in for each writes what the converter would, so a real converter's output is not seen here.
  - The Tesseract stand-in reads its page's number from the picture ImageMagick's stand-in wrote, so no recognition is tried.
  - What a version of ImageMagick makes of a PDF is therefore not seen. The one the Example builds, 7.1.2-36, gives the first page alone, & all 32 pass. REL-HRProprietary-v5.1.7 finding 1. T-HRPROPRIETARY-038 runs the real one.
  - Each case has a session of its own, so a second PDF of one name in one session is not seen. [NCR-0051](../../RECORDS/NCR/NCR-0051.md). T-HRPROPRIETARY-039 reads two of one name in one.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `a543349`, in scratch copies of the delivery's archive assembled as the Example, & as the Starter for one, each fault in a copy of its own. 32 passed on each tested tree. Each fault *Can fail* names failed as many here: 4, 12, 2, 1, 2 & 18 of 32. One of the Inspector's own, on the Starter's, failed 2. Put back, 32. Its edit went to the Owner privately.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `1a05a77`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 36 passed on each tested tree. Candidate 6's LaTeX pipeline failed 4 of 36 & its shared LibreOffice module 2. One page counted of every scan failed 16, no line's end after a page's text 15, a page that cannot be read passed over 2, & two faults in what the LaTeX & OCR pipelines hand over 2 each, as canon's did. Of the Inspector's own: the method one file fell back to used for every file after it failed 1. Put back, 36. Two of the edits went to the Owner privately.
- **Status:** CALIBRATED on 2026-12-22, for blob `a543349`, in the delivery, & `1a05a77`, in the corrected delivery. Each expires 2028-01-01.

## T-HRPROPRIETARY-035 `test_listener-cli.php`

- **Path:** `Documentation/Build/Tests/test_listener-cli.php`, at commit `9a7eb95`, blob `568ff7d07804cbf59eff29fd0e5cbce94e976644`, new in v5.1.7 & changed in v5.2.1. SHA-256 `883b85bf27851a23956209645b4d2cefbbf0dd90a8a69e9a1b14983589e3703a`. The Engine's own, & the first suite that starts a listener.
- **v5.1.7, in the corrected delivery:** blob `98033c694bf847dfe181144a0b363848b9f5f6a0`, SHA-256 `af11157898c8b35e61941ff9599565c59d67f153136536e46f95469b2eccd17d`, calibrated for this copy on 2026-12-22, below. It gives the installation it makes the poll interval two of its checks rest on, so an installation whose own is another passes too, NCR-0053 item 3. Checks: 15 & 1. v5.1.6's Core & Request Managers put back failed 2 & 4, as before.
- **v5.2.1, in the delivery:** blob `568ff7d07804cbf59eff29fd0e5cbce94e976644`, SHA-256 `883b85bf27851a23956209645b4d2cefbbf0dd90a8a69e9a1b14983589e3703a`, calibrated for this copy on 2026-12-25, below. It waits for a quiet machine & lifts what a job asks the listener now. No check changed. Checks: 15 from the Example's assembly, 1 from the Starter's & 1 from HRDyno's. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: fault E80 of `engine-faults.txt` was caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the listener, against [NCR-0037](../../RECORDS/NCR/NCR-0037.md)'s table: the application installed as an administrator would, `--config --repair`, `-fp` & `-l`, each manager held up in turn with STOP, & the Core Manager by a silent connection too, while a job asks for a budget through the tree's own `requestConversionBudget()`, with `--Require Resource Awareness--` off & then on, & `-k` stopping every manager.
- **Run:** from the Example's assembly, inside `contained-install.sh`, as its header says. From the Starter's it records one check, because the Starter hands its work downward & opens no listener.
- **Needs:** `contained-install.sh`, & `kill` from procps. About 38 seconds, because it waits out each manager it holds up.
- **Checks:** 15 & 1.
- **Can fail:** Seen on 2026-12-22, on the delivery's copy, in scratch copies of candidate 7's archive assembled as the Example, each fault in a copy of its own: v5.1.6's Core Manager put back, 2 of 15, the Resource Manager held up; v5.1.6's Request Manager, stamped to load, 4 of 15, the Core Manager held up & a silent connection to it. With both, 6, each job refused in 4 s, 2 s & 4 s, as NCR-0037's table has it.
- **Twin:** none.
- **Limits:**
  - The job is the Engine's own function, run by root in the suite, & not a conversion a web request starts.
  - Timing is read against `--Manager Socket Timeout--` with two seconds to spare, so a machine much slower than this one could fail it.
  - 4.1 & 4.2 expect `--Core Manager Subprocess Poll Interval--` at its default, 5. An administrator may set 1. The Core Manager then lets a silent connection go after 2 seconds, the job is answered in 1.7, & both fail on a sound tree. Seen on 2026-12-22, on an installation upgraded to v5.1.7 & on the delivery, each with that setting. The corrected delivery's copy gives the installation it makes that setting's default, so this is the earlier copy's limit.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on v5.1.7's copy, blob `4a97fde`, in scratch copies of the delivery's archive assembled as the Example, each fault in a copy of its own. 15 passed on the tested tree, & 1 on the Starter's. v5.1.6's Core Manager put back failed 2 of 15, 3.3.1 & 3.3.2, & its Request Manager, stamped to load, 4: 3.2.1, 3.2.2, 4.1 & 4.2. Of the Inspector's own: the job taking no answer for a refusal failed 4, 3.1.1, 3.2.1, 3.3.1 & 4.1. Put back, 15.
  - 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `98033c6`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 15 passed on the tested tree, & 1 on the Starter's. v5.1.6's Core Manager, stamped to load, failed 2 of 15, 3.3.1 & 3.3.2, & its Request Manager 4: 3.2.1, 3.2.2, 4.1 & 4.2. Of the Inspector's own: a listener that gives no usable answer refusing a job that does not require awareness failed 4, 3.1.1, 3.2.1, 3.3.1 & 4.1. Put back, 15. From an installation whose own poll interval is 1, which failed the delivery's copy, 15 of 15.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `568ff7d`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E80, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. It was run alone. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `568ff7d`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-036 `test_folders-cli.php`

- **Path:** `Documentation/Build/Tests/test_folders-cli.php`, at commit `9a7eb95`, blob `044a13b193afe2f33ca28a3fa4e98d371cd96f6e`, new in v5.1.7 & changed in v5.2.1. SHA-256 `32f25cb7b7f75b3e9ffb11a7e082b51344490dbc0518188435c403a278a58fd8`. The Engine's own.
- **v5.2.1, in the delivery:** blob `044a13b193afe2f33ca28a3fa4e98d371cd96f6e`, SHA-256 `32f25cb7b7f75b3e9ffb11a7e082b51344490dbc0518188435c403a278a58fd8`, calibrated for this copy on 2026-12-25, below. It follows the folders a request has from v5.1.8, & lifts two functions more of the Engine's sandbox. No check is left out. Checks: 77, from each of the three assemblies. *Can fail:* Not yet shown on this copy, & no fault is declared for it. What failed the copy before it is below.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what v5.1.7's CHANGELOG says it hardens in the Engine. Its own header says how, & this entry says more once v5.1.7 is public.
- **Run:** inside `contained-install.sh`, from the Example's assembly & from the Starter's.
- **Needs:** `contained-install.sh`, root, `unshare`, `mount` & `setsid`, & Apache as Debian & Ubuntu install it. Without Apache it makes 8 checks fewer, & says so.
- **Checks:** 77 & 77.
- **Can fail:** Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: 13 of canon's own & four of HRConvert2's, F79, F80, F137 & F139, each failed it.
- **Twin:** none.
- **Limits:**
  - No request is made over HTTP but those its own Apache answers, on the loopback address.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `55b1bf0`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 77 passed on each tested tree. On the delivery HOLD-0009 holds 46 of 77 failed. Canon's 13, each written by the Inspector from what the notes say of it, failed it, 1 to 6 checks each, & HRConvert2's F79, F80, F137 & F139 failed 4, 6, 4 & 1. Four of the Inspector's own failed 3, 1 & 1 from the Example's assembly & 6 from the Starter's. Put back, 77. The edits went to the Owner privately.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `044a13b`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it. It passed on the final, failed on the Inspector's own fault, a served folder's rules that leave `FollowSymLinks` on, & said what failed, & passed again with it taken out.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `044a13b`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-037 `test_update-cli.php`

- **Path:** `Documentation/Build/Tests/test_update-cli.php`, at commit `9a7eb95`, blob `fb7e04762df3936bdf5be0a83922597c26cd90dd`, new in v5.1.7. SHA-256 `fe59f5b06c2b77db7093e671b917555f9679a87e9f5cf0e9196c5507457c9007`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what an update keeps of an administrator's settings, resets & drops, through `mergeConfigFile()` & `readConfigSettings()`, against configuration files it writes, with a setting of each shape, each merged file read by PHP itself, & the Engine's own template. [NCR-0043](../../RECORDS/NCR/NCR-0043.md).
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*.
- **Checks:** 20 & 20.
- **Can fail:** Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: on the delivery HOLD-0009 holds, 13 of 20 failed. A dropped setting that is not named failed 1, & HRConvert2's F81 failed 2.
- **Twin:** none.
- **Limits:**
  - It runs the merge & not `-u` itself, which downloads a release. The Inspector ran `-u` itself, on a package of his own, for [REL-HRProprietary-v5.1.7](../../RECORDS/RELEASES/REL-HRProprietary-v5.1.7.md).
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `fb7e047`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 20 passed on each tested tree. On the delivery HOLD-0009 holds 13 of 20 failed. A dropped setting that is not named failed 1, & HRConvert2's F81 2. Of the Inspector's own: an array on several lines reset & not named failed 2, & the old release's stamp carried over failed 3, from the Starter's. Put back, 20.
- **Status:** CALIBRATED on 2026-12-22, for blob `fb7e047`, in the corrected delivery. Expires 2028-01-01.

## T-HRPROPRIETARY-038 `test_pdf_pages-cli.php`

- **Path:** `Documentation/Build/Tests/test_pdf_pages-cli.php`, at commit `9a7eb95`, blob `925f575876eb0ec9c9a679b50b1590368a5ff689`, new in v5.1.7 & changed in v5.2.1. SHA-256 `694077964098e1183aae59fc3e46569698fef49b216e125a7345039e919d9d2b`. The Engine's own, & the first suite that runs the converters an application installs.
- **v5.2.1, in the delivery:** blob `925f575876eb0ec9c9a679b50b1590368a5ff689`, SHA-256 `694077964098e1183aae59fc3e46569698fef49b216e125a7345039e919d9d2b`, calibrated for this copy on 2026-12-25, below. It installs & serves the application through T-HRPROPRIETARY-007, which has the kernel issue its tokens, so it signs none. No check changed. Checks: 19 from the Example's assembly, 1 from the Starter's & 1 from HRDyno's. *Can fail:* Not yet shown on this copy, & no fault is declared for it. What failed the copy before it is below.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** every page of a PDF, against [HOLD-0009](../../RECORDS/HOLDS/HOLD-0009.md): the application installed as an administrator would, served by PHP's own web server as the web server's account, sent scans of 3, 11, 127, 128 & 130 pages & two of one name, & asked for their text & for pictures of them. A gif & a webp of a PDF whose pages are ink alone, of three sizes, are read as a viewer shows them. Its first check names the ImageMagick that ran.
- **Run:** inside `contained-install.sh`, from the Example's assembly. From the Starter's it records one check, because the Starter converts nothing.
- **Needs:** `contained-install.sh`, & ImageMagick 7, Ghostscript, PDFInfo, pdftotext & Tesseract, real ones. About three minutes.
- **Checks:** 19, & 1 from the Starter's. With ImageMagick 7.1.2-38, with 7.1.2-36, & with 7.1.2-38 on a clean Ubuntu 24.04 where the Example's own `--setup --install-depends` had put each tool.
- **Can fail:** Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: the delivery HOLD-0009 holds, with the 7.1.2-36 its script builds, failed 17 of 19. Three faults in how the pages of a gif & a webp are kept apart & given room failed 2 each.
- **Twin:** none.
- **Limits:**
  - It holds for the ImageMagick that ran, & no other. Its last line says which.
  - Tesseract reads large capital words on white. It does not say how well a poor scan is read.
  - It runs the host's own tools inside the Engine's sandbox. On a host whose `/usr/local/bin/pdfinfo` is a wrapper for a program the sandbox does not show, 17 of 19 failed on a sound tree. Seen on 2026-12-22, in the workspace this was inspected in.
  - Its PDFs of 127, 128 & 130 pages are made into a tif, & none into a webp. T-HRPROPRIETARY-039 holds the two policies to one figure.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `4824e74`, in scratch copies of its archive assembled as the Example, each fault in a copy of its own. 19 of 19 on the tested tree with ImageMagick 7.1.2-38, & 19 with 7.1.2-36, each built by the script of the tree that names it. The delivery HOLD-0009 holds, with the 7.1.2-36 its script builds, failed 17 of 19. The pages of a gif not taken away before the next is shown failed 2, 3.4 & 3.5, & a canvas no larger than the first page the same 2. Of the Inspector's own: a policy that lets 64 pictures be read, where the pipeline counts on 128, failed 2, 4.1 & 4.2. Put back, the tree is the one that passed, byte for byte.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `925f575`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it. It passed on the final, failed on the Inspector's own fault, a PDF's last page lost, & said what failed, & passed again with it taken out.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `925f575`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-039 `test_outputs-cli.php`

- **Path:** `Documentation/Build/Tests/test_outputs-cli.php`, at commit `9a7eb95`, blob `7aec5e1dbb951fae417035ced8ee132f6d30741c`, new in v5.1.7 & changed in v5.2.1. SHA-256 `9695a1ede43ef6105ea34d6e0b843c2fa4bd37de82beb876c4a497ce5e364f60`. HRConvert2's, from its v4.4.9, with canon's marks.
- **v5.2.1, in the delivery:** blob `7aec5e1dbb951fae417035ced8ee132f6d30741c`, SHA-256 `9695a1ede43ef6105ea34d6e0b843c2fa4bd37de82beb876c4a497ce5e364f60`, calibrated for this copy on 2026-12-25, below. The most text one scan may give is held at its edge, [NCR-0070](../../RECORDS/NCR/NCR-0070.md). Checks: 127 from the Example's assembly, 121 from the Starter's & 121 from HRDyno's. *Can fail:* Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E30 to E32 of `engine-faults.txt`, 3 in all, were each caught.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** how the OCR & LaTeX pipelines take what their tools leave, & the pages of a PDF OCR & Image hand over, with a stand-in for each tool: a scan by each method, two in one request, two of one name, a page or a count that does not come, a picture ImageMagick could not finish, as Image, Trace & Identify take it, & what a webp is made under.
- **Run:** from the Example's assembly & from the Starter's, as in *How the suites run*.
- **Needs:** as in *How the suites run*. It uses both scratch filesystems `contained.sh` makes.
- **Checks:** 126 & 120. The Starter's tree holds no `convertCore.php`, so it is not asked for the check of the policies Image carries.
- **Can fail:** Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: three of canon's own, & HRConvert2's F50 to F64, F74 to F77, F86, F94 to F96, F105, F114 & F127 to F133, each failed it.
- **Twin:** none.
- **Limits:**
  - No converter runs. T-HRPROPRIETARY-038 is the one that runs them.
  - It does not hold the most text one scan may give. With that limit taken out of the OCR pipeline, all 126 passed on 2026-12-22. [NCR-0070](../../RECORDS/NCR/NCR-0070.md).
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `63c9b33`, in scratch copies of its archive assembled as the Example & as the Starter, each fault in a copy of its own. 126 passed on the tested tree & 120 on the Starter's. On the delivery HOLD-0009 holds 56 of 126 failed. Canon's three failed 6, 1 & 25, & five of HRConvert2's, F50, F59, F114, F127 & F131, failed 16, 6, 2, 4 & 8. Of the Inspector's own: a scan of one page more than is allowed read after all failed 1; text Tesseract was stopped in the middle of, taken, failed 1, from the Starter's; & a webp's policy that lets 64 pictures be read failed 1. Put back, 126.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `7aec5e1`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E30, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `7aec5e1`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-040 `test_session_files-cli.php`

- **Path:** `Documentation/Build/Tests/test_session_files-cli.php`, at commit `9a7eb95`, blob `c619dc6bdd052b88f4ed5ef371f4f72a23e72399`, new in v5.1.7 & changed in v5.2.1. SHA-256 `feaa254a33942369405777f23a3d4b3d22ac4aacc6e3a5a71a02449ddb237149`. HRConvert2's, from its v4.4.9, with canon's marks.
- **v5.2.1, in the delivery:** blob `c619dc6bdd052b88f4ed5ef371f4f72a23e72399`, SHA-256 `feaa254a33942369405777f23a3d4b3d22ac4aacc6e3a5a71a02449ddb237149`, calibrated for this copy on 2026-12-25, below. It holds more of how a session's files are made & placed, a bootable image that needs no boot file of ours, [NCR-0070](../../RECORDS/NCR/NCR-0070.md), what a failed attempt leaves, which is nothing, & that OpenSCAD's own sandbox has the `/proc` the launcher found, [NCR-0018](../../RECORDS/NCR/NCR-0018.md). Checks: 234 from the Example's assembly. From the Starter's & HRDyno's it stops & says why, because neither holds a convertCore.php. *Can fail:* Seen on 2026-12-23, each planted by T-HRPROPRIETARY-052 & caught: fault E35 of `engine-faults.txt` on v5.1.8's copy, blob `09588be`, & E183 on the copy after it, blob `f787bb6`, which differs from this one in one version's number alone.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** what v5.1.7's CHANGELOG says it hardens in the pipelines, the bootable images of NCR-0062 & what OpenSCAD is shown, NCR-0063, with a stand-in for each tool. This entry says more once v5.1.7 is public.
- **Run:** from the Example's assembly, as in *How the suites run*. From the Starter's it stops & says so, because the Starter holds no `convertCore.php`.
- **Needs:** as in *How the suites run*. It uses both scratch filesystems `contained.sh` makes.
- **Checks:** 198 from the Example's.
- **Can fail:** Seen on 2026-12-22, on this copy, in scratch copies of the corrected delivery's archive assembled as the Example, each fault in a copy of its own: HRConvert2's F66 to F73, F82 to F85, F87 to F93, F98 to F104, F107, F109 to F113, F115 to F118, F120 to F125 & F134, each failed it.
- **Twin:** none.
- **Limits:**
  - Where a tree ships no boot files, as canon's Example ships none, it writes stand-ins for them. Whether an image boots is not seen here.
- **Calibrated:** 2026-12-22, by the Inspector for REL-HRProprietary-v5.1.7, on its re-inspection, on the corrected delivery's copy, blob `c776c04`, in scratch copies of its archive assembled as the Example, each fault in a copy of its own. 198 passed on the tested tree. From the Starter's it stopped with exit `4` & said why. On the delivery HOLD-0009 holds 123 of 198 failed. Seven of HRConvert2's, F66, F70, F83, F98, F115, F120 & F134, failed 1, 1, 2, 3, 3, 24 & 6. Two of the Inspector's own failed 85 & 50. Put back, 198. The edits went to the Owner privately.
  - 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `c619dc6`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E35, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `c619dc6`, which is this commit's, & before that for each copy *Calibrated* names. Expires 2028-01-01.

## T-HRPROPRIETARY-041 `test_dyno-cli.php`

- **Path:** [`Example/HRDyno/Documentation/Build/Tests/test_dyno-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Example/HRDyno/Documentation/Build/Tests/test_dyno-cli.php), at commit `9a7eb95`, blob `87568582e7c6eb6d7842c868274797a86c26f77c`, new in v5.2.1. SHA-256 `0f39adbb20fafd6031394ef13b3c73386fe7f0cc2d644e9b7c2ce7f0a7be6e1a`. HRDyno's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** that HRDyno accepts everything canon ships. It reads the tree & asks HRDyno for each thing by name: every pipeline, shared module & gate program in the contract, at the version it declares; the kernel, the Engine & every core but three pinned in `dynoCore.php`; every dependency the library names, with the script that builds it; & every sandbox profile & function the library asks an application for. Last it starts the page's program, & holds it to this machine, its key, the names it was handed & ending with what started it.
- **Run:** from HRDyno's assembly, as in *How the suites run*. Or from the root of the kit: `sudo bash Example/HRDyno/hrdyno-start.sh --test=test_dyno`
- **Needs:** as in *How the suites run*.
- **Checks:** 231, from HRDyno's assembly.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E100 to E103 of `engine-faults.txt`, 4 in all, were each caught.
- **Twin:** none.
- **Limits:**
  - It does not see a profile a pipeline names through a variable, as Identify's & Metadata's are.
  - It runs none of the library. T-HRPROPRIETARY-042 does.
  - It asks for the page over a plain connection, so how a browser shows it is not seen.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `8756858`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E100, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `8756858`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-042 `test_dyno_engine-cli.php`

- **Path:** [`Example/HRDyno/Documentation/Build/Tests/test_dyno_engine-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Example/HRDyno/Documentation/Build/Tests/test_dyno_engine-cli.php), at commit `9a7eb95`, blob `3de09873a7a22e79dbe6324fbaa36a4cfcded8b5`, new in v5.2.1. SHA-256 `f50e1eb3200a67b2bab44ab59019d60eac1ef6eb898f59b67438d25d7ba6ff90`. HRDyno's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the real Engine with the real tools the machine has. HRDyno is installed as an administrator would, & nine of the Engine's commands each exit `0` with nothing raised by PHP. Then a small sample goes to another format & back through each pipeline that converts, as the web server's account & in the Engine's own sandbox, & what comes back must carry the sample's mark.
- **Run:** from HRDyno's assembly, inside `contained-install.sh`, as its header says. Or from the root of the kit: `sudo bash Example/HRDyno/hrdyno-start.sh --test=test_dyno_engine`, which lends HRDyno the tools another application on this Engine built on the machine, so it tries more pipelines.
- **Needs:** `contained-install.sh`, `setpriv`, the web server's account, & a host where that account may make a namespace inside the runner, [NCR-0034](../../RECORDS/NCR/NCR-0034.md). Any converter may be missing, or too old, & is then a line that begins SKIP.
- **Checks:** 27, from HRDyno's assembly.
- **Can fail:** Seen on 2026-12-23, on this copy: with the Graph pipeline's option for Graphviz broken 1 of 32 failed, & it exited `1`.
- **Twin:** none.
- **Limits:**
  - The count follows the tools the machine has.
  - It asks for one conversion of each pipeline, & for no operation & no scan.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `3de0987`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it. It passed on the final, failed on the Inspector's own fault, Image writing under another name, & said what failed, & passed again with it taken out.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `3de0987`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-043 `hrdyno-start.sh`

- **Path:** [`Example/HRDyno/hrdyno-start.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Example/HRDyno/hrdyno-start.sh), at commit `9a7eb95`, blob `438600f3e3580fd1421d6b8b71a52d74a06912c2`, new in v5.2.1. SHA-256 `d8247261c55aa3d308ad7484a3e7ea285517335ac0e3e402b67f4a3f555ec01c`. HRDyno's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. It assembles HRDyno, installs it in memory & opens a shell there, or runs every suite the kit holds with `--test`, or shows what `-v` prints to a browser on that machine with `--page`.
- **Run:** from the root of the kit: `sudo bash Example/HRDyno/hrdyno-start.sh`, with `--test`, `--test=NAME`, `--page` or `--persist` after it.
- **Needs:** root, bubblewrap, PHP's command line, & `/DATA` & `/var/www/html` to mount over.
- **Can fail:** Seen on 2026-12-23: with the Graph pipeline's option for Graphviz broken, `--test=test_dyno_engine` named the suite & exited `1`.
- **Twin:** none.
- **Limits:**
  - What it opens is gone when it ends, unless `--persist` is given.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `438600f`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it, & none was planted. With hrdyno-tests.sh, `--test=test_dyno` on a copy with E100 said *FAILED, 1 of 231*, named the check, & exited 1. On the final, `--test=test_dyno_engine` ran 33 checks & exited 0. WI-003's own fault waits for the next Inspector who runs it.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `438600f`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-044 `hrdyno-tests.sh`

- **Path:** [`Example/HRDyno/hrdyno-tests.sh`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Example/HRDyno/hrdyno-tests.sh), at commit `9a7eb95`, blob `87807b7fd27b4e53098bdee9ae146167ab62a772`, new in v5.2.1. SHA-256 `e1f569f6b3d1f4708d08edb47dabc0423ad7d67a204ae35e5d48c51fbb03eebb`. HRDyno's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. It runs the suites T-HRPROPRIETARY-043 names, each as its own header says, & exits `1` where one failed.
- **Run:** by T-HRPROPRIETARY-043, inside its sandbox.
- **Needs:** as T-HRPROPRIETARY-043.
- **Can fail:** Seen with T-HRPROPRIETARY-043, whose exit is this one's.
- **Twin:** none.
- **Limits:**
  - It reads each suite's header, so a suite whose header does not give its command is reported & not run.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `87807b7`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it, & none was planted. With hrdyno-start.sh, `--test=test_dyno` on a copy with E100 said *FAILED, 1 of 231*, named the check, & exited 1. On the final, `--test=test_dyno_engine` ran 33 checks & exited 0. WI-003's own fault waits for the next Inspector who runs it.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `87807b7`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-045 `hrdyno-page-cli.php`

- **Path:** [`Example/HRDyno/Documentation/Build/hrdyno-page-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Example/HRDyno/Documentation/Build/hrdyno-page-cli.php), at commit `9a7eb95`, blob `0946ea81826d35e285c158ba9041ec46377cd919`, new in v5.2.1. SHA-256 `a09da3fb244df7877d4967ce9e0d83f3575740d185f875ba1501e8c09b86d7dd`. HRDyno's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** nothing by itself. It shows what `-v` prints & how each suite went to a browser on that machine, for as long as the command runs.
- **Run:** by T-HRPROPRIETARY-043, with `--page`.
- **Needs:** as T-HRPROPRIETARY-043, & a browser on the same machine.
- **Can fail:** T-HRPROPRIETARY-041 holds its look at the host name, its look for what started it & its escaping, & each taken out failed that suite.
- **Twin:** none.
- **Limits:**
  - It answers this machine alone.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `0946ea8`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it. It passed on the final, failed on the Inspector's own fault, its Host check taken out, which test_dyno failed, & said what failed, & passed again with it taken out.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `0946ea8`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-046 `test_config-cli.php`

- **Path:** [`Documentation/Build/Tests/test_config-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_config-cli.php), at commit `9a7eb95`, blob `ad80b2205f99adfdf1f4f93b19e9d60a9155583c`, new in v5.2.1. SHA-256 `2c5d770251a690bcb1ee64480e35d0c0a1f381744fd995e5fd66a722feeed85d`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** `--config` & `-v` on a `config.php` an administrator has written in, [NCR-0069](../../RECORDS/NCR/NCR-0069.md) & [WO-0020](../../WORK_ORDERS/WO-0020_CONFIG_UTILITY_READS_AS_PHP_DOES.md): repaired & reset with a comment behind a value, behind an array on several lines & with two settings on a line. PHP says what each file sets, & its text is compared byte for byte. With v5.1.7's reading put back in its copy, the look the utility takes before it writes must stop what follows.
- **Run:** from any of the three assemblies, inside `contained-install.sh`.
- **Needs:** `contained-install.sh`.
- **Checks:** 65, from each of the three assemblies.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E1 to E4 of `engine-faults.txt`, 4 in all, were each caught.
- **Twin:** none.
- **Limits:**
  - It holds the Engine's utility, & not what an application's own command does to its settings.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `ad80b22`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E1, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `ad80b22`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-047 `test_checkers-cli.php`

- **Path:** [`Documentation/Build/Tests/test_checkers-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_checkers-cli.php), at commit `9a7eb95`, blob `8dbbf322450bccaf9a8ab418df882138d95ede58`, new in v5.2.1. SHA-256 `3f97d7edac339833f86228da691ab1a256417371a0710872073cacab6378d119`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the shared checkers, each on a tree made to be caught & on one it cannot check: the message checker, the marks & the tools checks, `engine-changelog.py` on repositories made for the run, & the folders `contained-install.sh` refuses as `HRP_OUT`.
- **Run:** from any of the three assemblies, as in *How the suites run*.
- **Needs:** Python 3, & git for one check, which is skipped & said so without it.
- **Checks:** 14, from each of the three assemblies.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E94 to E96 & E151 to E154 of `engine-faults.txt`, 7 in all, were each caught.
- **Twin:** none.
- **Limits:**
  - `engine-approvals.py` is T-HRPROPRIETARY-022's.
  - Started through sudo from an account, as `contained.sh`'s header says, checks 1.3, 1.4 & 1.7 fail on a tree that is right, because they expect user 65534. Read such a failure that names the sudo account as a pass. [NCR-0092](../../RECORDS/NCR/NCR-0092.md).
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `8dbbf32`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E151 & E94, planted by T-HRPROPRIETARY-052, as engine-changelog.py did, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `8dbbf32`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-048 `test_fallback-cli.php`

- **Path:** [`Documentation/Build/Tests/test_fallback-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_fallback-cli.php), at commit `9a7eb95`, blob `10ce8f63d3d20f1dbcd38fc571fbf757dc9c1165`, new in v5.2.1. SHA-256 `3e6b3372443146e3771add5907823962844e124ee158c0a782395a479f4b183f`. HRConvert2's, from its v4.4.9, with canon's marks & a part of its own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the fallback from one pipeline to the next, [WO-0015](../../WORK_ORDERS/WO-0015_PIPELINE_FALLBACK.md) & [WO-0016](../../WORK_ORDERS/WO-0016_CANON_TAKES_THE_FALLBACK.md): the order pipelines are asked in, the window every attempt shares, what a failed attempt leaves, which is nothing, what the user is told, & how each conversion is counted for the looking glass.
- **Run:** from the Example's assembly, as in *How the suites run*. From the Starter's & HRDyno's it runs the parts that need no function of the Example's.
- **Needs:** as in *How the suites run*.
- **Checks:** 63, from each of the three assemblies.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E42 to E48 & E141 to E143 of `engine-faults.txt`, 10 in all, were each caught.
- **Twin:** none.
- **Limits:**
  - Its pipelines are stand-ins, so what a real converter leaves half way is not seen.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `10ce8f6`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E42, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `10ce8f6`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-049 `test_updater-cli.php`

- **Path:** [`Documentation/Build/Tests/test_updater-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_updater-cli.php), at commit `9a7eb95`, blob `2784697130a303bfa57353b505440fde40804d9a`, new in v5.2.1. SHA-256 `93d3898a2d3bdd7436ae9c74bae54eb1f1f5a00f72866435370bb5266b2672a0`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** an update itself, [NCR-0042](../../RECORDS/NCR/NCR-0042.md): the application installed, its settings changed as an administrator changes them, & `-u` walked to releases made for the run, packed as GitHub packs one, with a curl of its own to answer for GitHub. One brings no `config.php` & needs a setting nobody had, one needs one it cannot add & is rolled back, one brings a link in its place & one brings a `config.php`.
- **Run:** from any of the three assemblies, inside `contained-install.sh`.
- **Needs:** `contained-install.sh` & `tar`.
- **Checks:** 13, from each of the three assemblies.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E6 & E7 of `engine-faults.txt`, 2 in all, were each caught.
- **Twin:** none.
- **Limits:**
  - GitHub is a stand-in, so what a real download does is not seen.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `2784697`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E6, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `2784697`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-050 `test_looking_glass-cli.php`

- **Path:** [`Documentation/Build/Tests/test_looking_glass-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_looking_glass-cli.php), at commit `9a7eb95`, blob `70b1cf5773877b871c3be309318b4ee50f38b9bf`, new in v5.2.1. SHA-256 `62387a5a6b9e13e00c516f670f5858b4b63d2e71f117c51de28d58d8ff0679c4`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** `--status --watch`, against the six rules of [WO-0017](../../WORK_ORDERS/WO-0017_LOOKING_GLASS.md): the application installed & its listener started, with a marked name wherever a person or an administrator may give one, & every byte written searched for it. It is watched on a terminal of its own & off one, as root & as the web server's account, ended by Ctrl-C, by q, by a stop signal & by an error of PHP's, with each manager held up in turn & with the listener stopped or an earlier release's. Then the suite answers for the listener, with words, escape sequences & numbers out of bounds where figures belong. Last, ten thousand looks leave its memory & the listener's as a hundred did.
- **Run:** from the Example's assembly, inside `contained-install.sh`. From the Starter's & HRDyno's, which open no listener, it runs the parts that need none.
- **Needs:** `contained-install.sh`, PHP's pcntl & posix, `setsid`, bash & `stty`, & **a quiet machine:** it waits up to five minutes for one, & where there is none ends with 75, which is neither a pass nor a failure. About 100 seconds.
- **Checks:** 54 from the Example's assembly, 20 from the Starter's & 20 from HRDyno's.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E120 to E140 of `engine-faults.txt`, 21 in all, were each caught.
- **Twin:** none.
- **Limits:**
  - It reads a terminal as bytes, so how a terminal program shows them is not seen.
  - 5.3 compares times, with three quarters of a second to spare.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `70b1cf5`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E121, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. Run beside the cell it was MISSED first, *this machine is busy*, & run alone it was caught. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `70b1cf5`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-051 `test_headers-cli.php`

- **Path:** [`Documentation/Build/Tests/test_headers-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_headers-cli.php), at commit `9a7eb95`, blob `8dbdee25cdafb947b63bea6a90d02c07f09d7a9f`, new in v5.2.1. SHA-256 `e41f6e61db9ddc67637758487d6fbaf478317685ae651ca2f9e3c2b17f98b7ca`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the headers an answer must carry while accounts are on, [CAPA-0001](../../RECORDS/CAPA/CAPA-0001.md) & [ASP-0001](../../ASPIRATIONS/ASP-0001_SECURITY_HEADER_BASELINE.md), against `Documentation/Build/engine-headers.txt`: what a visitor is answered, each page of the sign in, a sign in refused, one let in, a user who signed in, & a visitor where nobody may enter without signing in. Part 1 holds the comparison itself to what it should find.
- **Run:** from the root of **any application's tree** that carries it, `testlib-cli.php` & `engine-headers.txt`, inside `contained-install.sh`, as its header says.
- **Needs:** `contained-install.sh`, `setpriv`, `setsid` & the web server's account.
- **Checks:** 32 from the Example's assembly, 7 from the Starter's & 8 from HRDyno's.
- **Can fail:** Seen on 2026-12-23, on this copy, planted by T-HRPROPRIETARY-052: faults E145 to E150 of `engine-faults.txt`, 6 in all, were each caught. On HRConvert2 v4.4.9 & HRCloud3 v1.1.6 as released, 32 of 32 each. With any one of the three headers taken out of the Engine, 12 of 32 fail on each of them, & on canon's Example.
- **Twin:** none.
- **Limits:**
  - Canon's Example has no interface, so it answers with the error that says so.
  - It does not see a page only its application knows how to ask for, or what a browser does with a header. T-HRCONVERT2-012 & T-HRCLOUD3-008 do the last.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `8dbdee2`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E149, planted by T-HRPROPRIETARY-052, as testlib-cli.php did, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `8dbdee2`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-052 `engine-plant-faults.py`

- **Path:** [`Documentation/Build/engine-plant-faults.py`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-plant-faults.py), at commit `9a7eb95`, blob `177aae72c1052a93680e600b25a37aaa16822b9f`, new in v5.2.1. SHA-256 `6f67b227612b8b2a997975694a34fbcd1ca4fd525c8340ae99ebce60b2852bd6`. HRConvert2's planter, T-HRCONVERT2-013, written again for the Engine's suites.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** whether each suite & checker fails where it should, [NCR-0010](../../RECORDS/NCR/NCR-0010.md). It plants the faults `engine-faults.txt` declares, one at a time in a copy of the tree, says whether the suite each names caught it by the words it was to say, takes it out by the file's digest, & at the end every suite it ran must pass again.
- **Run:** from the root of the kit or of an application, as root: `sudo python3 Documentation/Build/engine-plant-faults.py`, with `--suite=`, `--only=` or `--faults=` after it. `--list` plants nothing.
- **Needs:** root, Python 3, & what each suite it runs needs. An hour & a quarter for the 118 faults of v5.1.8 on two processors, & more for v5.2.1's 159.
- **Can fail:** Seen on 2026-12-23. It said MISSED of four faults: two were another suite's to hold, one wanted a new check, & on one its suite never ended, which it says as well. It said REFUSED of one whose text was no longer in its file.
- **Twin:** none.
- **Limits:**
  - A fault for another example than the tree holds is SKIPPED, & said so.
  - It is the calibration of the others, so what it is held to is its own words, which test_checkers does not read.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `177aae7`, in cell machines of the v5.1.7 image, each fault in a copy of its own. None is declared for it. On the Inspector's own fault, a comment reworded, which nothing can catch, it said MISSED, with the suite's own count, & exited 1, as it did of E121 when the machine was busy, & it said why.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `177aae7`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-053 `engine-changelog.py`

- **Path:** [`Documentation/Build/engine-changelog.py`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/engine-changelog.py), at commit `9a7eb95`, blob `4f99d9edd0eb1c137e85fd949ccac3204b6370b4`, new in v5.2.1. SHA-256 `e7a53c0c6c5f4b37d2dbf9c09aa388e0a3e221d84f1d467d82c9989117d3597f`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** whether a change to the code reached a changelog, convention 11 & [ASP-0010](../../ASPIRATIONS/ASP-0010_CHANGELOG_AT_COMMIT.md). It asks git which files a change touches & how many lines each gained, & reads none of them.
- **Run:** from the root of a tree git keeps: `python3 Documentation/Build/engine-changelog.py`, with `--staged` for what the next commit would hold, or `--since=REVISION` for a release.
- **Needs:** Python 3 & git.
- **Can fail:** Seen on 2026-12-23: with one suite changed & staged, & no changelog, it named the file & exited `1`. T-HRPROPRIETARY-047 holds it to more, & faults E151 to E154 of `engine-faults.txt`, planted in it, each failed that suite.
- **Twin:** none.
- **Limits:**
  - It says that a changelog gained a line, & never that the line names the change.
  - Every file but a document or a picture is code to it. A list kept as `.txt` is a document.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `4f99d9e`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E151 & E94, planted by T-HRPROPRIETARY-052, as test_checkers did, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `4f99d9e`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-054 `test_sessions-cli.php`

- **Path:** [`Documentation/Build/Tests/test_sessions-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_sessions-cli.php), at commit `9a7eb95`, blob `6a8be9f3a2748b16acaf1d6bc44d31b0411736d5`, new in v5.2.1. SHA-256 `89b38e5e00f289cea35b4962561b0d25a3d0d5e3db7263e0cb70ed42411d936d`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** a session, [NCR-0076](../../RECORDS/NCR/NCR-0076.md) & [NCR-0078](../../RECORDS/NCR/NCR-0078.md). Every time zone PHP lists is accepted. A pair of tokens opens one folder on the day its session began & on later days, & opens nothing with any part of it changed. What a workflow's step names is counted in characters. A file that is gone is refused, & the others of its request go on. Then the application is installed & served twice at once, from two zones that are never on the same day: what a visitor uploads on the one day is listed, converted & scanned on the next, & a request for three files with the second gone makes two & names the one it left out.
- **Run:** inside `contained-install.sh`, from the Example's assembly. From the Starter's & HRDyno's, which take no request to convert a file, it runs its first four parts.
- **Needs:** `contained-install.sh`, the web server's account, leave for that account to build a sandbox inside the runner, `setpriv` & `setsid`, & from the Example's assembly one of ImageMagick, FFMPEG, Inkscape & LibreOffice, as the application asks for it. Where a machine lacks what it needs it stops & says what. About eight seconds.
- **Checks:** 48 from the Example's assembly, 30 from the Starter's & 30 from HRDyno's.
- **Can fail:** Seen on 2026-12-23, on blob `59bb7f3`, which differs from this one in its header's version alone, planted by T-HRPROPRIETARY-052: faults E155 to E177 of `engine-faults.txt`, 23 in all, were each caught. On v5.1.8 30 of 47 checks failed, one or more for each thing it holds.
- **Twin:** none.
- **Limits:**
  - It makes one conversion, the first of four the machine has a tool for, & its check names which.
  - Its scan is ScanCore's, with one definition of the suite's own. ClamAV is not asked.
  - Where the application answers an error, it prints FAIL & then stops with 4, blaming converters the machine has, & the test cell writes that SKIP. Read its log. [NCR-0091](../../RECORDS/NCR/NCR-0091.md).
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `6a8be9f`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E155, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `6a8be9f`, which is this commit's. Expires 2028-01-01.

## T-HRPROPRIETARY-055 `test_container-cli.php`

- **Path:** [`Documentation/Build/Tests/test_container-cli.php`](https://github.com/zelon88/HRProprietary/blob/9a7eb95ef3a471025fbf3c9dae446242ea38000b/Documentation/Build/Tests/test_container-cli.php), at commit `9a7eb95`, blob `09643acb9988e8e42d5e01c7050388db5e30157d`, new in v5.2.1. SHA-256 `b7d59ff633e2941222d4708a0c191cd93d687e6bc529765fb9c2e8e037d08916`. The Engine's own.
- **Owner:** Canon, the HRProprietary chat
- **Measures:** the sandbox in a container, [NCR-0018](../../RECORDS/NCR/NCR-0018.md) & [NCR-0086](../../RECORDS/NCR/NCR-0086.md). It covers the parts of `/proc` Docker covers in a container, & the kernel then refuses a sandbox a `/proc` of its own, as it does there. It holds that every bubblewrap is asked for one of its own before any is asked to share; what a tool that shares one can see of three processes outside its sandbox, & that it can change nothing; what the Engine makes of a bubblewrap that refuses, each way it can; that every conversion the machine has a tool for is made after `/proc` is covered as before; & what `-v`, `-fp`, `config.php` & the errors tell whoever starts a container.
- **Run:** inside `contained-install.sh`, from each of the three assemblies. The Starter & HRDyno take no request to convert a file, so there it asks for none.
- **Needs:** `contained-install.sh`, where root covers the runner's own `/proc` & no other, the web server's account, leave for that account to build a sandbox inside the runner, `setpriv` & `setsid`, & from the Example's assembly one of ImageMagick, LibreOffice, FFMPEG, Inkscape & OpenSCAD, as the application asks for it. Where a machine lacks what it needs it stops & says what. 15 seconds here, & 41 in the test cell.
- **Checks:** 29 from the Example's assembly, 28 from the Starter's & 28 from HRDyno's.
- **Can fail:** Seen on 2026-12-23, on blob `0e3757a`, which differs from this one in its header's version alone, planted by T-HRPROPRIETARY-052: faults E178 to E182 & E184 to E195 of `engine-faults.txt`, 17 in all, were each caught. On v5.1.8 23 of the 29 failed, each conversion among them.
- **Twin:** none.
- **Limits:**
  - Docker's seccomp & AppArmor filters are not in it, because only a container has them.
  - Which conversions it asks for follows the tools the machine has, & its check names them.
- **Calibrated:** 2026-12-25, by the Inspector for [REL-HRProprietary-v5.2.1](../../RECORDS/RELEASES/REL-HRProprietary-v5.2.1.md), on v5.2.1's copy, blob `09643ac`, in cell machines of the v5.1.7 image, each fault in a copy of its own. It passed on the final, failed on E178, planted by T-HRPROPRIETARY-052, & said what failed, & passed again with it taken out. WI-003's own fault was not planted in it, for the time, & the next Inspector who runs it plants one.
- **Status:** CALIBRATED on 2026-12-25, for v5.2.1's copy, blob `09643ac`, which is this commit's. Expires 2028-01-01.
