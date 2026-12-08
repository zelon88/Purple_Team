# Hand Inspection Register

**ID:** REG-003
**Status:** DRAFT
**Owner:** Justin Grimes (zelon88)

Each line is one component read in full, by hand, under [SOP-006](../SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md). Choose next whatever has never been read, then whatever was read longest ago.

| Component | Product | Last read | Version | By | Record | Findings |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `convertCore.php`, every line | HRConvert2 | before v4.0.0 | | | ABOUT_QUALITY_CONTROL.txt | Fourteen functions missing a separator. Led to the `frame` check. |
| One function's statics, during a pass | Engine | v4.2.4 | | | ABOUT_QUALITY_CONTROL.txt | `verifySystemdRun` purged its own statics. Led to the `static` check. |

Rows before this register are reconstructed from ABOUT_QUALITY_CONTROL.txt & are incomplete.
