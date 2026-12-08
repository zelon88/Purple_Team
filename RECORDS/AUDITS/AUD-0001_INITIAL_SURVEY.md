# AUD-0001 Initial survey

**ID:** AUD-0001
**Status:** CLOSED
**Date:** 2026-12-07
**Auditor:** Purple Team
**Scope:** The default branches of HRProprietary, HRConvert2, HRCloud3, HRProtect & ScanCore; the shared QC tools; the security policies; procedures held in chat memory.

## Method

Shallow clones of each repository. Presence of each controlled document. A byte comparison of the shared QC tools against canon. A link check of each security policy pointer. A search of every repository for the written form of procedures known from chat memory.

## Observations

1. **Two procedures existed only in chat memory.** Neither "fork, patch, build, point, pull" nor the quiet-fix disclosure process was written in any repository. Written as SOP-001 & SOP-002. Risk R-002.
2. **Three security policy links lead nowhere.** NCR-0003.
3. **HRProtect's doc checker & message checker differ from canon**, & both carry a `v5.0.0ur` stamp. This is declared drift, working as designed. No finding.
4. **The shared QC tools carry HRConvert2's name in every Engine product**, & canon's DEPENDENCY_APPROVALS.txt carries HRConvert2's header. Not a defect today. ASP-0005.
5. **HRProtect has not yet taken Engine v5.1.1.** It is not exposed by NCR-0001 or NCR-0002 today, because it does not yet serve signed-in pages. Tracked on NCR-0001.
6. **The supply chain audit workbook exists only in HRConvert2.** Whether it is the master for every product is to be confirmed with the Owner.

## Findings raised

NCR-0003. CAPA-0003.

## Not covered

ScanCore_Definitions, the upstream forks, the Docker images, & the content of each SECURITY.md. A later audit should compare each product's stated supported versions with what it actually ships.
