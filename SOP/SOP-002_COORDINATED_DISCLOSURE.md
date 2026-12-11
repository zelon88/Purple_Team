# SOP-002 Coordinated Disclosure & Quiet Fixes

**ID:** SOP-002
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner

## Purpose

Protect users first, then tell the whole story. A vulnerability is fixed for our users as soon as we can, before the details are public, & documented in full once it is safe to.

## Scope

Every vulnerability in a HonestRepair product or in a dependency one runs, whether a reporter sends it to us or we find it ourselves.

## Supported versions

Security fixes are made for the latest tagged release, the `latest` Docker image & Bleeding Edge, the default branch. Older tags get no backports. Each product's `Documentation/SECURITY.md` states this to the public.

## Procedure

1. **Receive.** Reports arrive through the affected repository's **Security** tab. Every report is accepted & answered. A finding of our own is treated the same way.
2. **Record privately.** The full record is kept private: a draft security advisory on the affected repository, or a document the Owner holds. This repository gets a stub only, per [WI-001](../WI/WI-001_EMBARGOED_RECORD_STUB.md).
3. **Fix canon first.** If the Engine is affected, the fix lands in HRProprietary at once & is noted in the reconciliation record. Each affected application then adopts it.
4. **Ship quietly.** The mitigation ships to users without waiting for upstream or for the disclosure date. Its CHANGELOG entry & documentation stay vague & terse, for example *"Harden handling of OFF files."*
5. **Track adoption.** The stub's **Products** field lists every affected product. The record stays open until each one has shipped the fix or is recorded as not exposed.
6. **Publish.** On the disclosure date, which the Owner sets, the full account is published: in the advisory, in the product documentation, & here, where the stub is replaced by the full record.
7. **Credit.** Reporters are credited publicly once the fix ships, unless they ask not to be.

## Rules

- Disclosure timing is the Owner's decision alone.
- Anyone who asks the Owner directly what a quiet fix changed may be told. That is the Owner's discretion & does not loosen what goes in public text.
- The reconciliation record may name the code that changed. It does not describe the attack.

## Controls

| Control | Automated |
| :--- | :--- |
| No embargoed detail in this public repository. | Yes: [`embargo_check.py`](../TOOLS/embargo_check.py). This is a convenience layer. Keeping the detail out is the boundary. |
| Every affected product adopts the fix. | Partly: [`drift_check.py`](../TOOLS/drift_check.py) shows which applications lag canon. |
