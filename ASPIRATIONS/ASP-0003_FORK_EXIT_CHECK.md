# ASP-0003 Every manifest entry pointing at a fork names its exit

**ID:** ASP-0003
**Status:** SHAPED
**Product:** Every product with a dependency manifest
**Answers:** SOP-001

A check that fails when a dependency manifest points at a zelon88 fork without naming the upstream issue & the condition for pointing back. It keeps temporary forks temporary. It belongs in the approvals tool, which already reads the manifests.

2026-12-09, MN-0002. Approved for Canon once SOP-007's tool register exists.

2026-12-23, recorded by the Quality Manager. No product's manifest points at a fork of ours any more. The one that did, PyMeshLab's, left with [WO-0007](../WORK_ORDERS/WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md). There is nothing for the check to read until one does. The Quality Manager suggests closing it, & opening it again with the next fork.
