# Risk Register

**ID:** REG-002
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

Risks to the products & to the organization that are not yet fully controlled. Likelihood & impact are High, Medium or Low. A risk leaves this register when its control is automated & verified, & the closing record is named.

| ID | Risk | Likelihood | Impact | Control today | Next action |
| :--- | :--- | :---: | :---: | :--- | :--- |
| R-001 | Every dependency approval given in 2026 expires on 2027-01-01, at once. | High | High | `hrconvert2-approvals.py --check` reports expiry. | Renewed in every product: WO-0003 is DONE with HRProtect v1.0.0. MeshLab & PyMeshLab lapse by decision, WO-0007. Leaves when WO-0008 gives `--check` one expiry rule. |
| R-002 | Procedures held only in chat memory are lost, or followed differently by different chats. | Medium | High | QM-001, SOP-002, SOP-003, SOP-005, WI-001, WI-002 & WI-003 EFFECTIVE on 2026-12-11, & SOP-008 on 2026-12-21. The rest are DRAFT, pending work. | Owner approves the rest; survey the other chats for more. |
| R-003 | An application lags canon on a security fix. | Medium | High | `drift_check.py` shows tool drift; reconciliation files show Engine drift. | Extend the drift check to Engine stamps (see AUD-0001). |
| R-004 | A documented security behaviour is untrue. | Medium | High | None. | CAPA-0002. |
| R-005 | Embargoed detail is published here by mistake. | Low | High | WI-001; `embargo_check.py`. | ASP-0004: run the check on every commit. |
| R-006 | A temporary upstream fork outlives its reason. | Medium | Medium | SOP-001. | ASP-0003. |
| R-007 | A page with injected script reads a signed-in key. | Low | High | Output escaping, `textContent`, framing policy. | ASP-0002. |
| R-008 | One person owns every decision; there is no deputy. | Medium | High | This repository, the documentation & the reconciliation records. A successor is designated in the Owner's GitHub settings, which covers the repositories. A succession plan, held privately by the Owner since 2026-12-11, names who takes the Orchestrator's chair. The family's majority stake is held in trust, undivided, until every heir it names is 18. A chair held by someone under 18 is shared with a clerk qualified under WI-002. | A successor trustee: an adult who acts when the Owner cannot. A legal instrument for the plan to point to. The Owner's call, with counsel. |
| R-009 | A fix sits on Bleeding Edge while installations on the default `'latest'` channel wait for the next tag. | Medium | High | None. Tagging is the Owner's decision. | Owner decides whether SOP-002 requires a tag as soon as a security fix ships. |
| R-010 | A reporter cannot find a private channel & reports in public, or not at all. | Medium | High | Policies & pointers. Private reporting on all five repositories (NCR-0005, closed 2026-12-07). | ASP-0007. |
| R-011 | A credential a release depends on expires unnoticed, & a tagged release does not reach a channel. The Docker Hub token did, on 2026-12-18 ([NCR-0030](../RECORDS/NCR/NCR-0030.md)). | Medium | High | `TOOLS/publish_check.py`, every day: a release missing from Docker Hub fails six hours after it is published. | Renew the token in November & December with everything else (MN-0006), where Docker Hub lets its expiry be set. |
| R-012 | One dependency register feeds every product, so one mistake in it reaches them all. | Low | High | The Owner's merge is the approval. `TOOLS/approval_check.py` refuses to fill a product whose facts are not the ones approved. Canon's own tool & the Engine read each copy independently, & an Inspector reads each release. | The first season under [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), November & December 2027, or the triage of early 2027 if it comes first. |
