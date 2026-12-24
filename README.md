<p align="center">
  <img src="ASSETS/Purple_Team_banner.png" alt="Purple_Team" width="560"/>
</p>

<h3 align="center">We attack our own software, in public, and write down how we stopped ourselves.</h3>

<p align="center">
  The quality system behind every HonestRepair product.<br>
  <strong>HRProprietary Engine</strong> · <strong>HRConvert2</strong> · <strong>HRCloud3</strong> · <strong>HRProtect</strong> · <strong>ScanCore</strong>
</p>

<p align="center">
  <a href="QUALITY_MANUAL.md"><strong>Quality Manual</strong></a> ·
  <a href="RECORDS/NCR">Nonconformances</a> ·
  <a href="CONTROLS/CONTROL_MATRIX.md">Control Matrix</a> ·
  <a href="WORK_ORDERS">Work Orders</a> ·
  <a href="ASPIRATIONS">Aspirations</a>
</p>

---

## 🟣 Why a Purple Team?

HonestRepair software runs on servers we will never see, for people we will never meet. They cannot audit us, so we audit ourselves, and we do it where anyone can watch.

Red teams break things. Blue teams defend them. A purple team does both at once, on every finding:

- **🔴 The red pass** asks how a product, a procedure or an assumption fails, drifts or gets abused.
- **🔵 The blue pass** names the control that catches it.
- **🟣 A finding closes** only when that control runs without anyone having to remember it, and has been seen to fail against the defect it targets.

No product code lives here. What lives here is everything that keeps the product code honest.

---

## 🎯 Aims

1. **Durability.** Improve the quality and durability of every HonestRepair product.
2. **Trust.** Anything the products depend on is written down here, not held in one person's head or one chat's memory.
3. **Automation.** Every procedure names the check that enforces it.

---

## 🗂️ What Is Here

| Folder | What it holds |
| :--- | :--- |
| [`AGENTS.md`](AGENTS.md) | The boot sequence for any model that works here. |
| [`QUALITY_MANUAL.md`](QUALITY_MANUAL.md) | Policy, scope, roles, authority, document & record control, the ISO 9001 / AS9100 map. Start here. |
| [`SOP/`](SOP) | Standard operating procedures. What we do & who does it. |
| [`WI/`](WI) | Work instructions. Step by step, for one task. |
| [`CONTROLS/`](CONTROLS) | Each risk, the control against it, & whether that control is automated. |
| [`REGISTERS/`](REGISTERS) | Every [approved dependency](REGISTERS/DEPENDENCIES/README.md), controlled documents across every repository, & the risk register. |
| [`RECORDS/`](RECORDS) | Nonconformance reports, corrective & preventive actions, holds, release records, claim clearances, audits & management reviews. |
| [`TOOLS/`](TOOLS) | Cross-repository checks, & the [test cell](TOOLS/cell/README.md) every inspection runs in. Product QC tools stay canon in the Engine. |
| [`MEETINGS/`](MEETINGS) | Meeting notes: what the Owner & the Purple Team discussed, decided & assigned. |
| [`WORK_ORDERS/`](WORK_ORDERS) | Jobs ready to hand to the chat that owns the code. |
| [`ASPIRATIONS/`](ASPIRATIONS) | Ideas & directions, from first sketch to shipped or closed. |
| [`ASSETS/`](ASSETS) | The Purple_Team logo & banner. |
| [`CHANGELOG.txt`](CHANGELOG.txt) | Every change to this repository. |

Every document says at its top whether it is in force. `EFFECTIVE` is procedure, approved by the Owner. `DRAFT` is guidance until he approves it.

---

## ⚙️ Running The Checks

```
python3 TOOLS/embargo_check.py
python3 TOOLS/link_check.py
python3 TOOLS/document_check.py
python3 TOOLS/drift_check.py <folder holding clones of the product repositories>
python3 TOOLS/release_gate.py <Product> <version> --pr-body <file>
python3 TOOLS/approval_check.py [<Product> <clone>]
python3 TOOLS/inspection_scope.py <clone> <newest tag> <final>
sudo python3 TOOLS/cell/inspect.py <Product> <clone> <newest tag> <final>
bash TOOLS/tests/run_negative_tests.sh
```

Every check exits `0` when clean, `1` when it finds something & `2` when it could not run. See [`TOOLS/README.md`](TOOLS/README.md).

---

## 🔐 Security

This repository is public, & so is what we find wrong in our own products: each has its record here, in full, with what to do about it. A flaw we find in somebody else's software goes to its maintainers first. [SOP-002](SOP/SOP-002_COORDINATED_DISCLOSURE.md) says how.

To report a vulnerability, use **Security → Report a vulnerability** on the affected product's repository. Every report is read, & every reporter is credited.

---

## 📜 License

[GNU General Public License v3.0](LICENSE).

<p align="center">
  <sub>Built by <a href="https://github.com/zelon88">@zelon88</a>, who would rather find it first.</sub>
</p>

<p align="center">
  <strong>&lt;3 Open-Source</strong>
</p>
