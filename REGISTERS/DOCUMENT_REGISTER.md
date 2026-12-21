# Document Register

**ID:** REG-001
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

Controlled documents that live in the product repositories. They stay where they are; this register says where each one is & who owns it, so a missing or diverging copy is visible. Surveyed 2026-12-07 against the default branch of each repository.

## Presence

| Document | HRProprietary | HRConvert2 | HRCloud3 | HRProtect | ScanCore |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Documentation/CODING_CONVENTIONS.txt` & `.md` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/ABOUT_QUALITY_CONTROL.txt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Documentation/ABOUT_DEPENDENCIES.txt` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/DEPENDENCY_APPROVALS.txt` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/SECURITY.md` & `.txt` | ✓ | ✓ | ✓ | PR #6 | ✓ |
| `.github/SECURITY.md` (pointer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Documentation/ERROR_DESCRIPTIONS.txt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Documentation/CHANGELOG.txt` | – | ✓ | ✓ | ✓ | ✓ |
| `Documentation/ENGINE_CHANGELOG.txt` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/ENGINE_RECONCILIATION_<APP>.txt` | ✓ all apps | ✓ own | ✓ all apps | ✓ own | – |
| `Documentation/DEVELOPMENT_NOTES.txt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Documentation/2026_SUPPLY_CHAIN_AUDIT.xlsx` | – | ✓ | – | – | – |
| `Resources/Engine/depends.php` | ✓ | ✓ | ✓ | ✓ | – |
| `Resources/Contract/depends.php` | – | ✓ | ✓ | ✓ | – |

`–` means the document does not apply to that repository. `✗` means it should exist & does not.

## Ownership

| Document | Canon source | Owning chat |
| :--- | :--- | :--- |
| CODING_CONVENTIONS | HRProprietary | Canon. The claude.ai Project instructions point to it & keep no copy (NCR-0006, closed). Every product carries it byte for byte, & `drift_check.py` watches each copy. |
| ABOUT_QUALITY_CONTROL & the shared QC tools | HRProprietary | Canon |
| ABOUT_DEPENDENCIES | HRProprietary | Canon, for what the Engine does with a record. How a dependency is approved is [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md)'s, once it is EFFECTIVE. |
| DEPENDENCY_APPROVALS | [REG-005](DEPENDENCIES/README.md), in this repository, once SOP-008 is EFFECTIVE | Dependency approval chat. The products' files are copies, filled by `approval_check.py`. |
| SECURITY | Each repository | Each product chat; policy set by [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) |
| ERROR_DESCRIPTIONS, CHANGELOG, DEVELOPMENT_NOTES | Each repository | Each product chat |
| ENGINE_CHANGELOG, ENGINE_RECONCILIATION_* | HRProprietary | Canon |
| 2026_SUPPLY_CHAIN_AUDIT.xlsx | HRConvert2 | Dependency approval chat. HRConvert2 v3.9.9 printed it with `--setup --output-supply-chain`, & the audit was then written into its blank columns. From 2027 it is kept as printed ([SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), *The season*). |

## Procedures held outside any repository

These existed only in chat memory before this repository. They are now written down here.

| Procedure | Now |
| :--- | :--- |
| Fork, patch, build, point, pull | [SOP-001](../SOP/SOP-001_UPSTREAM_DEFECTS.md) |
| Quiet fixes & coordinated disclosure | [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) |
