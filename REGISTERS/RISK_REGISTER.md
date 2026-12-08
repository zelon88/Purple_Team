# Risk Register

**ID:** REG-002
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

Risks to the products & to the organization that are not yet fully controlled. Likelihood & impact are High, Medium or Low. A risk leaves this register when its control is automated & verified, & the closing record is named.

| ID | Risk | Likelihood | Impact | Control today | Next action |
| :--- | :--- | :---: | :---: | :--- | :--- |
| R-001 | Every dependency approval given in 2026 expires on 2027-01-01, at once. | High | High | `hrconvert2-approvals.py --check` reports expiry. | Renewal plan before the date, with the dependency approval chat. 53 findings are already open. |
| R-002 | Procedures held only in chat memory are lost, or followed differently by different chats. | Medium | High | SOP-001 & SOP-002 written. | Owner approves them; survey the other chats for more. |
| R-003 | An application lags canon on a security fix. | Medium | High | `drift_check.py` shows tool drift; reconciliation files show Engine drift. | Extend the drift check to Engine stamps (see AUD-0001). |
| R-004 | A documented security behaviour is untrue. | Medium | High | None. | CAPA-0002. |
| R-005 | Embargoed detail is published here by mistake. | Low | High | WI-001; `embargo_check.py`. | ASP-0004: run the check on every commit. |
| R-006 | A temporary upstream fork outlives its reason. | Medium | Medium | SOP-001. | ASP-0003. |
| R-007 | A page with injected script reads a signed-in key. | Low | High | Output escaping, `textContent`, framing policy. | ASP-0002. |
| R-008 | One person owns every decision; there is no deputy. | Medium | High | This repository, the documentation & the reconciliation records. | The Owner's call. Writing everything down is the mitigation available today. |
| R-009 | A fix sits on Bleeding Edge while installations on the default `'latest'` channel wait for the next tag. | Medium | High | None. Tagging is the Owner's decision. | Owner decides whether SOP-002 requires a tag as soon as a security fix ships. |
| R-010 | A reporter cannot find a private channel & reports in public, or not at all. | Medium | High | Policies & pointers; NCR-0005 open. | Enable private reporting; ASP-0007. |
