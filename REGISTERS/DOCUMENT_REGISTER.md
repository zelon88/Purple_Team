# Document Register

**ID:** REG-001
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-23, approved by the Owner

Every controlled document: this repository's own, & those that live in the product repositories & stay there. It says where each one is & who owns it, so a missing or diverging copy is visible.

## This repository's own

`TOOLS/document_check.py` holds this table to the documents on every push: each is in its folder, with its header, & listed here with the status it has.

| ID | Document | Status |
| :--- | :--- | :--- |
| [QM-001](../QUALITY_MANUAL.md) | Quality Manual | EFFECTIVE |
| [SOP-001](../SOP/SOP-001_UPSTREAM_DEFECTS.md) | Upstream Defects: Fork, Patch, Build, Point, Pull | EFFECTIVE |
| [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) | Disclosure | EFFECTIVE |
| [SOP-003](../SOP/SOP-003_NONCONFORMANCE_AND_CAPA.md) | Nonconformance & Corrective / Preventive Action | EFFECTIVE |
| [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) | Orchestration: choosing the next job | EFFECTIVE |
| [SOP-005](../SOP/SOP-005_RELEASE.md) | Release & Versioning | EFFECTIVE |
| [SOP-006](../SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md) | Planning & Quality Cycle | EFFECTIVE |
| [SOP-007](../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md) | Test & Tool Registration & Calibration | EFFECTIVE |
| [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md) | Dependency Approval | EFFECTIVE |
| [SOP-009](../SOP/SOP-009_PRODUCT_TEAMS.md) | Product Teams | EFFECTIVE |
| [SOP-010](../SOP/SOP-010_MODEL_QUALIFICATION.md) | Model Qualification | EFFECTIVE |
| [WI-001](../WI/WI-001_EMBARGOED_RECORD_STUB.md) | Writing an Embargoed Record Stub | SUPERSEDED |
| [WI-002](../WI/WI-002_QUALIFIED_MODELS.md) | Qualified Models & Effort | EFFECTIVE |
| [WI-003](../WI/WI-003_RELEASE_INSPECTION.md) | Release Inspection | EFFECTIVE |
| [CTL-001](../CONTROLS/CONTROL_MATRIX.md) | Control Matrix | EFFECTIVE |
| [REG-001](DOCUMENT_REGISTER.md) | Document Register | EFFECTIVE |
| [REG-002](RISK_REGISTER.md) | Risk Register | EFFECTIVE |
| [REG-003](HAND_INSPECTION.md) | Hand Inspection Register | EFFECTIVE |
| [REG-004](TOOLS/README.md) | Tool Register | EFFECTIVE |
| [REG-005](DEPENDENCIES/README.md) | Dependency Register | EFFECTIVE |
| [REG-006](MODELS.md) | Model & Chair Register | EFFECTIVE |

Work orders, aspirations & meeting notes are listed in their own folders. Records are not documents: each is numbered in its folder in [`RECORDS/`](../RECORDS), & `record_check.py` holds it to what it was.

## In the product repositories

Surveyed 2026-12-23 against each default branch: HRProprietary `457427e`, HRConvert2 `61c7304`, HRCloud3 `5007800`, HRProtect `a1b36f7` & ScanCore `d096c62`.

| Document | HRProprietary | HRConvert2 | HRCloud3 | HRProtect | ScanCore |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `README.md` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `README.txt`, how an application is built on the Engine | ✓ | – | – | – | – |
| `Documentation/INSTALLATION_INSTRUCTIONS.txt` | – | ✓ | – | – | – |
| `Documentation/CODING_CONVENTIONS.txt` & `.md` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/ABOUT_QUALITY_CONTROL.txt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Documentation/ABOUT_DEPENDENCIES.txt` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/DEPENDENCY_APPROVALS.txt` | ✓ | ✓ | ✓ | ✓ | – |
| `Documentation/SECURITY.md` & `.txt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `.github/SECURITY.md` (pointer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| `.github/workflows/release_gate.yml` | ✓ | ✓ | ✓ | ✓ | ✓ |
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
| ABOUT_DEPENDENCIES | HRProprietary | Canon, for what the Engine does with a record. How a dependency is approved is [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md)'s. |
| DEPENDENCY_APPROVALS | [REG-005](DEPENDENCIES/README.md), in this repository | Dependency approval chat. The products' files are copies, filled by `approval_check.py`. |
| SECURITY | Each repository | Each product chat; policy set by [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) |
| README, INSTALLATION_INSTRUCTIONS, ERROR_DESCRIPTIONS, CHANGELOG, DEVELOPMENT_NOTES | Each repository | Each product chat |
| ENGINE_CHANGELOG, ENGINE_RECONCILIATION_* | HRProprietary | Canon |
| release_gate.yml | [`TOOLS/templates/`](../TOOLS/templates) here | The Quality Manager |
| 2026_SUPPLY_CHAIN_AUDIT.xlsx | HRConvert2 | Dependency approval chat. HRConvert2 v3.9.9 printed it with `--setup --output-supply-chain`, & the audit was then written into its blank columns. From 2027 it is kept as printed ([SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md), *The season*). |

## Procedures that lived in a chat

Each existed only in a chat's memory before this repository, & is now written down.

| Procedure | Now |
| :--- | :--- |
| Fork, patch, build, point, pull | [SOP-001](../SOP/SOP-001_UPSTREAM_DEFECTS.md) |
| Disclosure | [SOP-002](../SOP/SOP-002_COORDINATED_DISCLOSURE.md) |
| Which job comes next, & the freeze | [SOP-004](../SOP/SOP-004_ORCHESTRATION.md) |
| How a dependency is audited & approved | [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md) |
