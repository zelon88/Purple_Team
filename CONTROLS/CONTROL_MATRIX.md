# Control Matrix

**ID:** CTL-001
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-25, approved by the Owner in his comment on #141. Marked so on 2026-12-23 without his word, as AUD-0007 F4 found.

Each row is something that must not happen, the control that stops or catches it, & whether that control runs without anyone remembering it. A control counts as **Automated** only once it has been seen to fail against the defect it targets.

| ID | Must not happen | Control | Where | Automated |
| :--- | :--- | :--- | :--- | :--- |
| C-001 | Code that breaks the coding conventions reaches a repository. | Static analysis gate, two checkers that must agree. | Canon's `engine-check.py` & `.sh`, in each product | Yes, at every inspection, by the test cell |
| C-002 | A message the code can log is missing from the error catalogue. | Message checker. | `engine-messages-cli.php` | Yes, at every inspection, by the test cell |
| C-003 | Documentation cites a function or file that does not exist. | Doc checker. | `engine-doccheck.py` | Yes, at every inspection, by the test cell |
| C-004 | A dependency is used without a current approval. | Approvals tool; the register, which names each approval with 60 days or less to run. | `engine-approvals.py --check`; `TOOLS/approval_check.py` | Yes, on every push here, every week for each product, & at every inspection |
| C-005 | An application's shared QC tools drift from canon without saying so. | Drift check; `ur` stamps declare expected drift. | `TOOLS/drift_check.py` | Yes, every week, & at every inspection |
| C-006 | A security policy link leads nowhere, in the file tree or on the Security tab. | Drift check, link & policy rules. | `TOOLS/drift_check.py` | Yes, every week, & at every inspection |
| C-007 | A fault of ours is kept from the people who run it, or a working exploit is published. | Each finding recorded in full the day it is known, with no code that does it. | SOP-002 | No. The Quality Manager's sweep, & whoever writes a record |
| C-008 | An Engine change made in an application is lost. | Reconciliation records; canon merges. | `ENGINE_RECONCILIATION_*.txt` | No |
| C-009 | A security fix regresses on upgrade. | An upgrade test showing the old behaviour. | Each product's suites; the test cell's two upgrades | Partly |
| C-010 | A page can be framed or opened by another site to take a key. | Opener & framing policy; header tests & browser probe. | Engine; HRCloud3 suites | Partly, see ASP-0001 |
| C-011 | A documented security behaviour is untrue. | A named test per statement. | CAPA-0002 | No |
| C-012 | A reader of untrusted files follows a link, blocks on a FIFO, or reads a swapped file. | FIFO, link & swap tests. | HRCloud3 log reader; ASP-0006 | Partly |
| C-013 | A product ships an approval that is not true of what it runs. | Each approval's scope & facts, held to each product's manifest, build scripts & sandbox profiles. A condition is still judged by a person. | [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), `TOOLS/approval_check.py` | Yes, every week & at every inspection |
| C-014 | An upgrade loses a setting, an account or a page. | The upgrade by hand & by `-u`, from the version people run, with settings an administrator changed. | [`TOOLS/cell/inspect.py`](../TOOLS/cell/README.md) | Yes, at every inspection. It changes no array & no setting that shares its line, which are [NCR-0043](../RECORDS/NCR/NCR-0043.md)'s & [NCR-0069](../RECORDS/NCR/NCR-0069.md)'s |
| C-015 | A release that does not conform reaches the default branch. | The release gate, on the release pull request. | `TOOLS/release_gate.py` | Yes. Only HRConvert2's branch rule asks for it before a merge |
| C-016 | A tagged release does not reach Docker Hub. | The publish check. | `TOOLS/publish_check.py` | Yes, every day |
| C-017 | A controlled document is out of its folder, its header or its index. | The document check. | `TOOLS/document_check.py` | Yes, on every push |
| C-018 | An inspection holds a release for something it did not bring. | What can hold a release; the scope, read from the difference. | [WI-003](../WI/WI-003_RELEASE_INSPECTION.md), `TOOLS/inspection_scope.py` | Partly. The Quality Manager reads each ground |

Rule-by-rule coverage of the coding conventions is in [AUD-0003](../RECORDS/AUDITS/AUD-0003_CONVENTIONS_COVERAGE.md).
