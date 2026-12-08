# SOP-001 Upstream Defects: Fork, Patch, Build, Point, Pull

**ID:** SOP-001
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

## Purpose

When a dependency has a defect, our users cannot wait for its maintainers, & our product code must not fill up with temporary, version-specific workarounds that outlive the bug they were written for. This procedure fixes the dependency itself, outside the product, & gives the fix a planned exit.

## Scope

Every defect found in a program or library a HonestRepair product runs or links, security defects included. For a security defect, [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md) governs what is said publicly & when.

## Procedure

1. **Report.** Report the defect upstream. A security defect is reported privately. Credit, including a CVE, is accepted but never forced on the maintainers.
2. **Fork.** Fork the upstream project into its own repository under zelon88, detached from any product's source. Existing examples: zelon88/PyMeshLab, zelon88/vcglib.
3. **Patch.** Fix the defect in the fork, on a branch named for the upstream issue. Offer the patch upstream.
4. **Build.** Build from the fork, recorded the same way as any other dependency build.
5. **Point.** Point the product's dependency manifest at the fork's build. The manifest entry names the upstream issue & the condition for pointing back.
6. **Pull.** When upstream ships the fix, point the product back at the stock package & retire the fork branch.

## Rules

- No temporary, version-specific workaround code for an upstream bug goes into a product. If the sandbox or an existing control already contains the risk, record that & wait for upstream instead.
- A fork may only carry the patches this procedure put there. It is not a place for features.
- A product pointed at a fork is reviewed at every dependency approval. The approval expires on January 1st like any other.

## Controls

| Control | Automated |
| :--- | :--- |
| Every manifest entry that points at a fork names its upstream issue & exit condition. | Planned. See [ASP-0003](../ASPIRATIONS/ASP-0003_FORK_EXIT_CHECK.md). |
| Approvals expire on January 1st. | Partly: `hrconvert2-approvals.py --check` reports them. |
