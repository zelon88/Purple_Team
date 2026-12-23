# ASP-0005 Give the shared QC tools Engine names

**ID:** ASP-0005
**Status:** DONE
**Product:** HRProprietary
**Answers:** AUD-0001 observation 4

Every Engine application carries `hrconvert2-check.py` & its siblings, & canon's DEPENDENCY_APPROVALS.txt carries HRConvert2's header. To a developer outside HonestRepair, & to the Engine's planned customers, an Engine product shipping another product's tool names looks like a copy-paste. Canon could rename them for the Engine & keep the old names as thin wrappers for one release. Canon's decision.

2026-12-09, MN-0002. Approved once ASP-0003 & the tool register are done.

## As built

2026-12-23, recorded by the Quality Manager. In HRProprietary v5.1.7, #27: `engine-check.py`, `engine-check.sh`, `engine-doccheck.py`, `engine-messages-cli.php`, `engine-approvals.py` & `engine-release-fetch.sh`. Each old name runs the new one for one release. As conceived, but for the approvals file's header, which [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md) settled by keeping the approvals here.
