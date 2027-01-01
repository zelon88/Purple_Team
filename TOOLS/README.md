# Tools

Cross-repository checks. They read & report. One of them writes, & only when told to: `approval_check.py`. Product QC tools stay canon in the HRProprietary Engine & are not copied here.

Every tool exits `0` when clean, `1` when it finds something, & `2` when it could not run. Every message says what to do next.

## approval_check.py

```
python3 TOOLS/approval_check.py                                  Check the dependency register itself.
python3 TOOLS/approval_check.py <Product> <tree>                 Hold a product's approval records to the register.
python3 TOOLS/approval_check.py <Product> <tree> --fill          Write the register's approvals into those records.
python3 TOOLS/approval_check.py <Product> <tree> --facts "<Dependency>" [profile ...]
python3 TOOLS/approval_check.py --index [folder of clones]       Write the register's index.
```

Holds the `DEPENDENCY_APPROVALS.txt` files a product ships to the [dependency register](../REGISTERS/DEPENDENCIES/README.md), under [SOP-008](../SOP/SOP-008_DEPENDENCY_APPROVAL.md). It fails where a product ships an approval the register never gave, ships one for a use no scope names, or runs something other than what was approved: another version, build, build script, package, source, licence or sandbox profile. It reads PHP as text & runs none of it. `--fill` never writes where the facts differ. `--facts` prints what an approval would be given for.

It cannot read an approval's conditions, & cannot see which account runs a dependency or whose files reach it. Those are judged by a person, & written on the register's scope line.

## document_check.py

```
python3 TOOLS/document_check.py
```

Fails when a controlled document is in the wrong folder, is named for another ID, lacks a field its header needs or has a status its kind does not use, & when the [document register](../REGISTERS/DOCUMENT_REGISTER.md), the work orders' README or the aspirations' README leaves one out or gives it another status. It reads headers & tables, & not what a document says.

## embargo_check.py

```
python3 TOOLS/embargo_check.py
```

Fails if any record in `RECORDS/` marked `EMBARGOED` carries a line other than those [WI-001](../WI/WI-001_EMBARGOED_RECORD_STUB.md) allows. Run it before every commit. It cannot judge whether a title says too much; you must.

Since 2026-12-25 no record is a stub & WI-001 is superseded, so it has nothing to check. Retiring it is a change to a registered tool, under SOP-007.

## drift_check.py

```
mkdir ../clones && cd ../clones
git clone https://github.com/zelon88/HRProprietary
git clone --depth 1 https://github.com/zelon88/HRConvert2
git clone --depth 1 https://github.com/zelon88/HRCloud3
git clone --depth 1 https://github.com/zelon88/HRProtect
git clone --depth 1 https://github.com/zelon88/ScanCore
cd - && python3 TOOLS/drift_check.py ../clones
```

Reads [`drift_manifest.txt`](drift_manifest.txt) & reports. Its `policy` rule holds `.github/SECURITY.md` to absolute links, because GitHub shows that file at `/security/policy`, where a relative link resolves to a 404.


| Result | Meaning |
| :--- | :--- |
| `OK` | The copy matches canon, or the link resolves. |
| `UNRECON` | The copy differs from canon & carries an `ur` stamp. Declared drift. Does not fail. |
| `BEHIND` | An older copy of canon's, unchanged. The product takes canon's at its next sync. Does not fail. It needs canon's clone with its history. |
| `FAIL` | Undeclared drift, a missing file, or a link to nothing. |
| `NOTE` | Information only. |

## inspection_scope.py

```
python3 TOOLS/inspection_scope.py <repository> <newest tag> <final>                 A first inspection.
python3 TOOLS/inspection_scope.py <repository> <held final> <corrected> --held      A re-inspection.
```

Says what an inspection looks at, from what changed between two commits: which kinds of file, which pipelines, each file's stamp before & after, & which files the CHANGELOG does not name. For a correction it says what the Inspector who held it looks at. It decides scope under [WI-003](../WI/WI-003_RELEASE_INSPECTION.md), & judges nothing. With `--quiet` it prints the decision alone.

## cell/

The test cell: one clean machine, built once, for every inspection. [Its own page](cell/README.md) says how it is used & what it cannot see.

## link_check.py

```
python3 TOOLS/link_check.py
```

Fails when a relative link in any Markdown file here leads to nothing.

## publish_check.py

```
python3 TOOLS/publish_check.py
```

Fails when a product's newest GitHub release is not on Docker Hub, or Docker Hub's `latest` is another image, once six hours have passed since the release. It reads GitHub & Docker Hub, & runs every day in the checks. `--from DIR` reads saved answers instead, for the negative tests. ([NCR-0030](../RECORDS/NCR/NCR-0030.md).)

## record_check.py

```
python3 TOOLS/record_check.py
```

Fails when two records share an ID, when a record's file is named for another ID, or when a record's heading, ID, title, opened date or date differs from the commit that added it. Notes, a new Status & a new Result may be added. An embargoed stub's heading & title may change when it is published in full. It reads the git history, so it needs a full clone, & exits 2 on a shallow one.

## release_gate.py

```
python3 TOOLS/release_gate.py <Product> <version> [--pr-body <file>] [--purple-team <root>] [--tree <sha>]
```

Checks that a release may be merged: its release record says PASS, or its hold is released by a written concession that names the commit held; no hold is open; the tree the pull request would put on the default branch is the one the record's last decision names; & the release pull request's checklist is ticked with the Owner's acceptance written in their own words. In the workflow it reads that tree from GitHub's test merge of the pull request, so the workflow passes nothing for it. Elsewhere `--tree` gives it, & without it the tree is not checked, & the tool says so. [`templates/`](templates) holds the pull request template & the workflow a product repository copies to run it.

## weekly_lists.py

```
python3 TOOLS/weekly_lists.py [repository] [--today YYYY-MM-DD] [--tags FILE]
```

The Monday lists of SOP-006 *Weekly & monthly*, in Markdown: open records whose last word leaves something to the Owner; open NCRs, holds, CAPAs & audits, & work orders in progress, with no dated note for 14 days; calibrations that expire within 60 days, or have; & tags with no passing release record, & passing release records with no tag. It reads each product's tags with `git ls-remote`, or from `--tags`, a file of `<Product> <tag>` lines, for the negative tests. It changes nothing, & exits 1 when any list holds something, which the Monday run does not fail on.

- **Waiting** is found by the words our records use: "the Owner's to say", "for the Owner to decide", "waits on the Owner", "awaiting the Owner" & "To the Owner", in a record's last dated note, or the whole record where it has none. A heading that starts with a date, as audits write theirs, is a dated note too. A header's field is not read. Write the Owner's word in a dated note after it, & the record leaves the list.
- **Passing** is a release record whose last **Result:** is PASS, or a version a released hold names.
- **A missing tag is explained** where its release record says "no tag for this release", "No tag is planned" or "**Tag:** none", or where it, or any record or meeting that names the product, says "no tag for v1.2.3", "v1.2.3 was never tagged" or "v1.2.3's tag is superseded".

## Automation

`.github/workflows/checks.yml` runs the embargo check, the negative tests, the link check, the record check, the document check & the dependency register's own check on every push & pull request. It runs the drift check every Monday, & holds each product's approvals to the register with it, & on demand from the Actions tab. The Monday run also shows the weekly lists in its summary, & does not fail on them. It uses no third party action, not even `actions/checkout`: every step is git & Python against public repositories.

## Negative tests

Every tool was seen to fail before it was trusted. See `tests/run_negative_tests.sh`, & for the cell, which needs root, `cell/tests/cell_tests.sh`. How the cell writes each suite, & puts back an image's links, need no machine: for the negative tests, `cell/tests/suites_tests.py` plants each way a suite can end, `cell/tests/relink_tests.py` each way a link can come out of an archive, & `cell/tests/runs_tests.py` each way a part of a run can fail to be read as passed. Each is registered in [TR-Purple_Team](../REGISTERS/TOOLS/TR-Purple_Team.md).
