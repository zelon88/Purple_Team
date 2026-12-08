# Purple_Team

Quality Control Archive for HonestRepair Software.

This repository is the quality system for every HonestRepair product: the HRProprietary Engine, HRConvert2, HRCloud3, HRProtect, ScanCore & whatever comes next. It holds no product code. It holds the procedures we work by, the records of what went wrong & how we fixed it, & the checks that keep it from happening again.

The name says how we work. The red pass asks how a product, a procedure or a person's assumption fails, drifts or gets abused. The blue pass names the control that catches it. A finding is closed only when that control runs without anyone having to remember it.

## Aims

1. Improve the quality & durability of every HonestRepair product.
2. Improve organizational stability & trust: anything the products depend on is written down here, not held in one person's head or one chat's memory.
3. Automate both: every procedure names the check that enforces it.

## Layout

| Folder | What it holds |
| :--- | :--- |
| [`QUALITY_MANUAL.md`](QUALITY_MANUAL.md) | Policy, scope, roles, document & record control, the ISO 9001 / AS9100 map. Start here. |
| [`SOP/`](SOP) | Standard operating procedures. What we do & who does it. |
| [`WI/`](WI) | Work instructions. Step by step, for one task. |
| [`CONTROLS/`](CONTROLS) | The control matrix: each risk, the control against it, & whether that control is automated. |
| [`REGISTERS/`](REGISTERS) | Living lists: controlled documents across all repositories, & the risk register. |
| [`RECORDS/`](RECORDS) | Nonconformance reports, corrective & preventive actions, audits, management reviews. |
| [`TOOLS/`](TOOLS) | Cross-repository checks. Product QC tools stay canon in the Engine. |
| [`ASPIRATIONS/`](ASPIRATIONS) | Forward-looking proposals. The owner promotes them to Discussions. |
| [`CHANGELOG.txt`](CHANGELOG.txt) | Every change to this repository. |

## Running the checks

```
python3 TOOLS/embargo_check.py
python3 TOOLS/drift_check.py <folder holding clones of the product repositories>
```

See [`TOOLS/README.md`](TOOLS/README.md).

## Security

This repository is public. Vulnerabilities still under coordinated disclosure appear here only as embargoed stubs. To report a vulnerability, use the **Security** tab of the affected product's repository.

## License

GPLv3. See [`LICENSE`](LICENSE).
