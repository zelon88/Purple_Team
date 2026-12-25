# SOP-001 Upstream Defects: Fork, Patch, Build, Point, Pull

**ID:** SOP-001
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-25, approved by the Owner in his comment on #141. Marked so on 2026-12-23 without his word, as AUD-0007 F4 found.

## Purpose

When a dependency has a defect, our users cannot wait for its maintainers, & our product code must not fill up with temporary, version-specific workarounds that outlive the bug they were written for. This procedure fixes the dependency itself, outside the product, & gives the fix a planned exit.

## Scope

Every defect found in a program or library a HonestRepair product runs or links, security defects included. For a security defect, [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md) governs what is said publicly & when.

## Procedure

1. **Report.** Report the defect upstream. A security defect is reported privately. Credit, including a CVE, is accepted but never forced on the maintainers. The Owner sends it.
2. **Choose.** Four ways out, the first that fits:
   - The sandbox or an existing control already contains it. Record that, & wait for upstream.
   - A released version without the defect is approved in its place, under [SOP-008](SOP-008_DEPENDENCY_APPROVAL.md).
   - Another dependency does the work, & this one is retired. MeshLab went that way, by [WO-0007](../WORK_ORDERS/WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md).
   - We carry the fix ourselves, by the steps below. That is the most work, & the last choice.
3. **Fork.** Fork the upstream project into its own repository under zelon88, detached from any product's source.
4. **Patch.** Fix the defect in the fork, on a branch named for the upstream issue. Offer the patch upstream.
5. **Build.** Build from the fork, recorded the same way as any other dependency build. A product's own build script may carry a patch instead of a fork, where the patch is small, as HRConvert2's Assimp does.
6. **Point.** Point the product's dependency manifest at that build. The manifest entry names the upstream issue & the condition for pointing back.
7. **Pull.** When upstream ships the fix, point the product back at the stock package & retire the fork branch or the patch.

## Rules

- No temporary, version-specific workaround code for an upstream bug goes into a product.
- A fork may only carry the patches this procedure put there. It is not a place for features.
- A product pointed at a fork or a patched build is reviewed at every dependency approval. The approval expires on January 1st like any other.

No product points at a fork of ours today. HRConvert2's PyMeshLab was the last, until v4.4.6.

## Controls

| Control | Automated |
| :--- | :--- |
| Every manifest entry that points at a fork names its upstream issue & exit condition. | No, & nothing to read until one does. See [ASP-0003](../ASPIRATIONS/ASP-0003_FORK_EXIT_CHECK.md). |
| What a product builds is what was approved: its version, its build script & its patches. | Yes: [`approval_check.py`](../TOOLS/approval_check.py), each week & at every inspection. |
| Approvals expire on January 1st. | Yes: `approval_check.py` names each with 60 days or less to run. |
