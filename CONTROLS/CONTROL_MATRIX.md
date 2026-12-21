# Control Matrix

**ID:** CTL-001
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

Each row is something that must not happen, the control that stops or catches it, & whether that control runs without anyone remembering it. A control counts as **Automated** only once it has been seen to fail against the defect it targets.

| ID | Must not happen | Control | Where | Automated |
| :--- | :--- | :--- | :--- | :--- |
| C-001 | Code that breaks the coding conventions reaches a repository. | Static analysis gate, two checkers that must agree. | Each product, `hrconvert2-check.py` & `.sh` | Yes, when run |
| C-002 | A message the code can log is missing from the error catalogue. | Message checker. | `hrconvert2-messages-cli.php` | Yes, when run |
| C-003 | Documentation cites a function or file that does not exist. | Doc checker. | `hrconvert2-doccheck.py` | Yes, when run |
| C-004 | A dependency is used without a current approval. | Approvals tool; the register, which names each approval with 60 days or less to run. | `hrconvert2-approvals.py --check`; `TOOLS/approval_check.py` | Yes, on every push here, & when run in a product |
| C-005 | An application's shared QC tools drift from canon without saying so. | Drift check; `ur` stamps declare expected drift. | `TOOLS/drift_check.py` | Yes, when run |
| C-006 | A security policy link leads nowhere, in the file tree or on the Security tab. | Drift check, link & policy rules. | `TOOLS/drift_check.py` | Yes, when run |
| C-007 | Embargoed detail appears in this public repository. | Stub-only records. | WI-001, `TOOLS/embargo_check.py` | Yes, when run |
| C-008 | An Engine change made in an application is lost. | Reconciliation records; canon merges. | `ENGINE_RECONCILIATION_*.txt` | No |
| C-009 | A security fix regresses on upgrade. | An upgrade test showing the old behaviour. | Each product's suites | Partly |
| C-010 | A page can be framed or opened by another site to take a key. | Opener & framing policy; header tests & browser probe. | Engine; HRCloud3 suites | Partly, see ASP-0001 |
| C-011 | A documented security behaviour is untrue. | A named test per statement. | CAPA-0002 | No |
| C-012 | A reader of untrusted files follows a link, blocks on a FIFO, or reads a swapped file. | FIFO, link & swap tests. | HRCloud3 log reader; ASP-0006 | Partly |
| C-013 | A product ships an approval that is not true of what it runs. | Each approval's scope & facts, held to each product's manifest, build scripts & sandbox profiles. A condition is still judged by a person. | [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), `TOOLS/approval_check.py` | Yes, every week & at every inspection |

"When run" means the control works but nothing runs it automatically yet. ASP-0004 proposes how.

Rule-by-rule coverage of the coding conventions is in [AUD-0003](../RECORDS/AUDITS/AUD-0003_CONVENTIONS_COVERAGE.md).
