# ASP-0007 A security checklist every repository passes, checked by a tool

**ID:** ASP-0007
**Status:** PROPOSED
**Answers:** NCR-0005, AUD-0002

A read-only `TOOLS/posture_check.py` would query each product repository through the GitHub API & fail when private reporting, secret scanning or push protection is off, or when the policy files are missing. It runs anywhere `gh` is signed in.
