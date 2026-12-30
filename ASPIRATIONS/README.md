# Aspirations

The Purple Team's proposals: improvements to the products, the tools & the quality system that are not yet work. The Owner approves, defers or closes each one, & the decision is recorded in meeting notes.

The Owner's own ideas live in the Owner's GitHub Discussions. When the Owner brings one to the Purple Team, it is recorded in [`MEETINGS/`](../MEETINGS), & may become a proposal here.

An idea usually changes a great deal between its first sketch & the feature that ships, & that is the process working. Each aspiration keeps its first sketch so the difference can be seen.

## Lifecycle

| Status | Meaning |
| :--- | :--- |
| `IDEA` | Written down. Not yet thought through. |
| `SHAPED` | Thought through enough to know its size & which product owns it. |
| `READY` | A work order exists. See [`WORK_ORDERS/`](../WORK_ORDERS). |
| `DONE` | Built. The record adds **As built**, beside **As conceived**, & the version it shipped in. |
| `CLOSED` | Not built, with the reason: superseded, overtaken, or misguided. A normal outcome. |

## Shape

```
# ASP-0000 Title

**ID:** ASP-0000
**Status:** IDEA
**Product:** which product, or All
**Answers:** a record, a risk, or nothing
**Discussion:** a link, if one exists

## As conceived
The first sketch, kept as it was written.

## As built
Added when DONE.
```

## Index

| ID | Title | Status |
| :--- | :--- | :--- |
| [ASP-0001](ASP-0001_SECURITY_HEADER_BASELINE.md) | Security response header baseline for every app that serves pages | SHAPED |
| [ASP-0002](ASP-0002_SCRIPT_CSP.md) | A script Content-Security-Policy with nonces | SHAPED |
| [ASP-0003](ASP-0003_FORK_EXIT_CHECK.md) | Every manifest entry pointing at a fork names its exit | SHAPED |
| [ASP-0004](ASP-0004_AUTOMATE_THIS_REPOSITORY.md) | Run this repository's checks without anyone remembering to | DONE |
| [ASP-0005](ASP-0005_ENGINE_NAMED_QC_TOOLS.md) | Give the shared QC tools Engine names | DONE |
| [ASP-0006](ASP-0006_UNTRUSTED_READER_TEST_KIT.md) | A standard test kit for every reader of untrusted files | SHAPED |
| [ASP-0007](ASP-0007_REPOSITORY_SECURITY_CHECKLIST.md) | A security checklist every repository passes, checked by a tool | SHAPED |
| [ASP-0008](ASP-0008_BOUNDARY_RULE_CHECKS.md) | Checks for the boundary rules | SHAPED |
| [ASP-0009](ASP-0009_BROWSER_SUITE_IN_REPOSITORY.md) | Browser & HTML validation in the repository's suites | CLOSED |
| [ASP-0010](ASP-0010_CHANGELOG_AT_COMMIT.md) | Every code change reaches the changelog | SHAPED |
| [ASP-0011](ASP-0011_SHORT_STRAW_BOARD.md) | The short-straw board | SHAPED |
| [ASP-0012](ASP-0012_STAKEHOLDER_VETO.md) | Stakeholders with a veto, chosen by election | IDEA |
| [ASP-0013](ASP-0013_QC_APPLICATION.md) | A QC application that runs the whole Engine | READY |
| [ASP-0014](ASP-0014_DISSIMILAR_TWINS.md) | A tool that gates a release has a twin | IDEA |
| [ASP-0015](ASP-0015_RESIZE_AND_KEEP_THE_FORMAT.md) | Resize or turn a picture & keep its format | IDEA |
| [ASP-0016](ASP-0016_CHAT_IDENTITY_AND_SIGNING.md) | Every chat has an identity, & signs what it writes | CLOSED |
| [ASP-0017](ASP-0017_WEEKLY_AND_MONTHLY_CHECKS.md) | Weekly & monthly quality checks that do some of the paperwork | SHAPED |
