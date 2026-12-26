# Hand Inspection Register

**ID:** REG-003
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-23, approved by the Owner

Each line is one component read in full, by hand, under [SOP-006](../SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md). Choose next whatever has never been read, then whatever was read longest ago.

| Component | Product | Last read | Version | By | Record | Findings |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `convertCore.php`, every line | HRConvert2 | before v4.0.0 | | | ABOUT_QUALITY_CONTROL.txt | Fourteen functions missing a separator. Led to the `frame` check. |
| One function's statics, during a pass | Engine | v4.2.4 | | | ABOUT_QUALITY_CONTROL.txt | `verifySystemdRun` purged its own statics. Led to the `static` check. |
| The Default interface's page frame, upload page & sign in page: `header.php`, `footer.php`, `taskbar.php`, `convertGui1.php` & `engineGui.php`, 865 lines, every line & variable, then compared with the Original interface's | HRConvert2 | 2026-12-11 | v4.4.6 | Claude Opus 5.5, maximum effort | `claude/HRCONVERT2_V446_STATUS.md` in the Project. No AUD- record yet. | No page named its language; a pack's words sat between single quotes in a script; the upload page's OCR lists followed no setting; the footer's header opened with its application. Following `json_encode()` found an upload whose name is not UTF-8 emptying the file list's tools. All fixed in v4.4.6. Proposed for a tool: vnu's warnings reported apart from its errors, & a check that an interface's `json_encode()` into a script carries `JSON_INVALID_UTF8_SUBSTITUTE`. |
| `convertCore.php`, every line & variable, 3,663 lines. Then each comment of `config.php`, `README.md`, `ABOUT_REST_API.txt`, `SECURITY.md` & `SECURITY.txt`, held to the code | HRConvert2 | 2026-12-23 | v4.4.9 | Claude Opus 5.6, maximum effort | [AUD-0004](../RECORDS/AUDITS/AUD-0004_HRCONVERT2_CORE_BY_HAND.md) | Seventeen, none new in v4.4.9. Among them: an upload written over a file of its name, a file that was gone called clean, a type that was turned off still done for a request, 128 time zones that stopped the application, & a visitor's files out of reach once the server's day turned. HRConvert2 v4.5.0 has each corrected. Five checks came of it. Proposed for a tool: a global that is set & never read. |

Rows before this register are reconstructed from ABOUT_QUALITY_CONTROL.txt & are incomplete.
