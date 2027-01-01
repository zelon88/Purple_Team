# TR-Purple_Team Tool Register

**Product:** none. These are this repository's own instruments.
**Repository:** https://github.com/zelon88/Purple_Team
**Owning chat:** the Quality Manager's
**Last updated:** 2027-01-01

Registered under [SOP-007](../../SOP/SOP-007_TEST_AND_TOOL_REGISTRATION.md), for [NCR-0015](../../RECORDS/NCR/NCR-0015.md) item 2. The Purple Team holds the products' tools to this register, so its own are held to it too.

**How they are calibrated.** `TOOLS/tests/run_negative_tests.sh` plants a fault for each thing a checker is there to catch, & expects the exit status & the words the checker's own page promises. It runs on every push & every pull request, & a push that fails it is red. That is a calibration at every change, so an entry's date is the last one a person looked at. The test cell needs root, so its own is by hand, below.

A tool here is the copy in this repository at the commit that is read. Git keeps each one, so no entry names a blob.

## Summary

| ID | Tool | Kind | Status | Expires |
| :--- | :--- | :--- | :--- | :--- |
| T-PURPLE-001 | `TOOLS/approval_check.py` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-002 | `TOOLS/drift_check.py`, with `drift_manifest.txt` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-003 | `TOOLS/embargo_check.py` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-004 | `TOOLS/link_check.py` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-005 | `TOOLS/record_check.py` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-006 | `TOOLS/publish_check.py` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-007 | `TOOLS/release_gate.py` | Gate | CALIBRATED | 2028-01-01 |
| T-PURPLE-008 | `TOOLS/inspection_scope.py` | Reader | CALIBRATED | 2028-01-01 |
| T-PURPLE-009 | `TOOLS/cell/cell.sh`, with `fetch.sh` & `relink.py` | Harness | CALIBRATED | 2028-01-01 |
| T-PURPLE-010 | `TOOLS/cell/inspect.py`, with `TOOLS/cell/inside/` | Harness | CALIBRATED | 2028-01-01 |
| T-PURPLE-011 | `TOOLS/document_check.py` | Checker | CALIBRATED | 2028-01-01 |
| T-PURPLE-012 | `TOOLS/weekly_lists.py` | Reader | CALIBRATED | 2028-01-01 |
| T-PURPLE-013 | `TOOLS/cell/runs.py`, with Town_Archive's workflow *Test run* | Harness | CALIBRATED | 2028-01-01 |

## T-PURPLE-001 to 007, & 011 The checkers

- **Measures, run & limits:** as each one's part of [`TOOLS/README.md`](../../TOOLS/README.md) says, & its own header.
- **Needs:** Python 3 & git. `publish_check.py` reads GitHub & Docker Hub. `record_check.py` needs a full clone, & `drift_check.py` canon's with its history.
- **Can fail:** 117 negative tests: 33 of `approval_check.py`, 21 of `drift_check.py`, 27 of `release_gate.py`, 12 of `document_check.py`, 9 of `record_check.py`, 7 of `embargo_check.py`, 5 of `publish_check.py` & 3 of `link_check.py`. Each hands the checker a good case or one with a fault planted, & expects one answer.
- **Twin:** none. Each reads plain text by a few rules, & its negative tests are what stands in for one.
- **Status:** CALIBRATED on 2026-12-23, by the Quality Manager, then Claude Opus 5.6. Expires 2028-01-01. [MN-0017](../../MEETINGS/MN-0017.md) has each calibrated again.
- **T-PURPLE-007, calibrated again on 2026-12-25** by the Quality Manager, Claude Opus 5.5, by a pass of its own beside the 16 tests it had, each of which was read & plants a real fault. It passed a good record & description. Of 11 faults planted, it failed on 9. It let a release merge past an open hold that marks its version, `v1.2.3r`, & held a release for an open hold on `v11.2.3`. Both are corrected, & three tests are added that fail on the gate before & pass after. Run on Purple_Team's own records, it passes every released version & fails every held one.
- **T-PURPLE-007's tree,** by the Owner's word of 4:33 AM on 12/25. It reads the tree of GitHub's test merge of a release pull request, & fails unless the record's last decision names it. Eight tests, six of which fail on the gate before. On our records it passes each released version's own tree, & fails v5.1.7 with the tree of the final that was held.
- **Its limit:** a record names the whole tree, 40 characters, in its last decision. A drop-in's record names an archive, & fails it until it names the tree the drop-in makes too.

## T-PURPLE-008 `inspection_scope.py`

- **Measures:** what changed between two commits of a product, sorted into words, approvals, tools, set up, pages & code. By that it says who looks at a correction, & at what.
- **Run:** `python3 TOOLS/inspection_scope.py <repository> <from> <to> [--held]`
- **Needs:** Python 3, git & PHP. Without PHP it calls a changed comment code, which asks for more & never for less.
- **Can fail:** 17 negative tests. One line of code beside a document, an approval, a list of faults, a setting, a page & a file of a kind it does not know each send the correction to the Inspector or the right check, & never to words alone.
- **Seen on what went out:** from HRConvert2's second final to its last, `6c10287` to `f4fc48d`, it says words alone. From HRCloud3's, `c24beaf` to `d34d9de`, it says code.
- **Twin:** none.
- **Limits:** it reads paths & comments, & not meaning. It cannot tell that a document's new line promises too much. A person reads each line it lists.
- **Status:** CALIBRATED on 2026-12-23, by the Quality Manager. Expires 2028-01-01.

## T-PURPLE-009 `cell.sh`

- **Measures:** nothing. It gives each test a machine nothing else has touched.
- **Run:** as root, as [its page](../../TOOLS/cell/README.md) says. `cell.sh` alone prints every command.
- **Needs:** root, a kernel with overlayfs, `mmdebstrap` to build & `zstd` to pack. `fetch.sh` needs `gh` & Python 3 too.
- **Can fail:** a name that leaves its folder, an image that is not there or that something rests on, a file whose SHA-256 is another's, & a command that fails inside a machine each give their own exit status. What was written in a machine is gone after a reset. `TOOLS/cell/tests/cell_tests.sh` holds each, 31 tests, in two seconds. It is run by hand, because it needs root.
- **Twin:** none.
- **Limits:** *What it cannot see*, on its page: no systemd, no AppArmor of its own, & this computer's kernel.
- **Status:** CALIBRATED on 2026-12-23, by the Quality Manager. Expires 2028-01-01.
- **2026-12-25:** tried in use on its first two inspections, canon v5.2.1's & HRConvert2 v4.5.0's, [MN-0021](../../MEETINGS/MN-0021.md). Until both have seen it do what its page says, a row it gives is evidence, & never the verdict alone.
- **2026-12-29:** both trials are done, & neither saw it do all its page says: [NCR-0091](../../RECORDS/NCR/NCR-0091.md), & [REL-HRConvert2-v4.5.0](../../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md) Findings 1 & 2. A row it gives stays evidence, & never the verdict alone, until they are corrected & it is tried again.
- **2026-12-31, NCR-0107 corrected & calibrated again,** by the Quality Manager, Claude Opus 5.5, at the Owner's word of 4:45 PM EST. `fetch.sh` fetches by GitHub's REST API, which our sessions may use. The new `relink.py` puts back the links our sessions' tar saves as plain files, in the store's own images alone. An image found here is used only where it is the store's, by its SHA-256. Seen to fail: `relink_tests.py`, eight negative tests, & `fetch.sh` stopping with 2 over a base made here. Seen to work: `hrconvert2-v4.5.0-tests` fetched into an empty cell, every link, device, attribute, file & owner as its archives hold them, & `test_pdf_pages` on v4.5.0, 19 of 19, in a machine made from it.

## T-PURPLE-010 `inspect.py`

- **Measures:** whether a release still does what the version people run today does: its gates, its suites, its install, & an upgrade by hand & by `-u`.
- **Run:** as root: `python3 TOOLS/cell/inspect.py <Product> <clone> <newest tag> <final>`, after `prepare`.
- **Needs:** T-PURPLE-009, Python 3 & git. The install needs the network.
- **Checks:** one row for each, with one of seven verdicts, which its header explains. `suites.txt` holds each suite's own count.
- **Can fail:** seen on 2026-12-23 on HRCloud3 v1.1.6, with one fault planted for each step:

  | Planted | What it said |
  | :--- | :--- |
  | A link & a `config.php` in the tree | `tree` FAIL, 1 link & a config.php the release has none of |
  | One separator taken out of `storageCore.php` | `gates` FAIL, naming the function |
  | `storageNameIsUsable()` calls every name usable | `suites` FAIL, `test_storage` |
  | The same failing check in both versions' `test_pages` | `suites` OLDER |
  | One more failing check in the final's alone | `suites` FAIL |
  | `-fp` puts one text setting back to its default | `upgrade` FAIL, 1 setting lost |
  | `--install-complete` stops | `install` FAIL |

  It then agreed with the records of three releases that had passed, HRCloud3 v1.1.6, HRConvert2 v4.4.9 & HRProprietary v5.1.7: no `FAIL`, & every suite passed.
- **Twin:** the product teams' own runs, in their status notes.
- **Limits:** those of T-PURPLE-009. It changes one number, one text & one switch before an upgrade, & no array. It does not run the browser checks, the fault planters, or a product's tests that need systemd.
- **Status:** CALIBRATED on 2026-12-23, by the Quality Manager. Expires 2028-01-01.
- **2026-12-25:** tried in use on its first two inspections, canon v5.2.1's & HRConvert2 v4.5.0's, [MN-0021](../../MEETINGS/MN-0021.md). Until both have seen it do what its page says, a row it gives is evidence, & never the verdict alone.
- **2026-12-29:** both trials are done, & neither saw it do all its page says: [NCR-0091](../../RECORDS/NCR/NCR-0091.md), & [REL-HRConvert2-v4.5.0](../../RECORDS/RELEASES/REL-HRConvert2-v4.5.0.md) Findings 1 & 2. A row it gives stays evidence, & never the verdict alone, until they are corrected & it is tried again.
- **2026-12-31, NCR-0091 corrected & calibrated again,** by the Quality Manager, Claude Opus 5.5, at the Owner's word of 1:12 PM EST. A suite that printed a failed check failed, whatever status it ended with. One that ends 75, the computer too busy, is run again alone once the others are done, & is BUSY in `suites.txt` & SEE in the table if it never has a quiet computer. Every suite of a tree has a row. Seen to fail before the correction & pass after it:

  | Planted in a copy of HRCloud3 v1.1.6, never pushed | Before | After |
  | :--- | :--- | :--- |
  | `test_planted`, new, fails a check & then stops with 4, as `test_sessions` did in v5.2.1 | SKIP | FAIL, naming the check |
  | `test_limits` ends 75 every time | FAIL | SEE, & BUSY |
  | `test_starter`, which stops with 4 on any tree but the Starter's | No row | SKIP, with its own reason |

  `test_pages`, made to fail a check & then stop, was FAIL both times, because the release's copy passes. On HRCloud3 v1.1.6 as released it agrees with its record: 21 of 21 suites, no FAIL, & `test_starter` SKIP. `suites_tests.py` plants the same ways to end, & four more, in nine negative tests that need no machine. Findings 1 & 2 of REL-HRConvert2-v4.5.0 are not corrected yet, so its rows stay evidence, & never the verdict alone.

## T-PURPLE-012 `weekly_lists.py`

- **Measures:** nothing that passes or fails. It lists what the records let slip: what waits on the Owner, what has gone quiet, calibrations near their expiry, & tags & release records that do not match. SOP-006 *Weekly & monthly*, [ASP-0017](../../ASPIRATIONS/ASP-0017_WEEKLY_AND_MONTHLY_CHECKS.md).
- **Run:** `python3 TOOLS/weekly_lists.py [repository] [--today YYYY-MM-DD] [--tags FILE]`. `checks.yml` runs it each Monday, & shows the lists in the run's summary.
- **Needs:** Python 3 & git. It reads the products' tags from GitHub, or from `--tags`.
- **Can fail:** 19 negative tests. Each list fills when its fault is planted, for an audit as for an NCR, & empties when the fault is answered as our records answer it: the Owner's word written after, a hold released, a record that says why a version has no tag. A header's field, & another product's words, do not empty it.
- **Seen on our records:** on 2026-12-30 it lists NCR-0099 as waiting on the Owner, & nothing else. Its first run had listed ten tags & five records. Four causes were the tool's, & are corrected: it read a release record's first result & not its last, counted no released hold, read no record for why a version has no tag, & read a header's field as a record's last word. Three were the records': NCR-0102 & NCR-0104 lacked the Owner's word of 12/30, & ASP-0013 that its part 1 shipped in canon v5.2.1. Each is noted.
- **Twin:** the monthly session of SOP-006, which walks Purple_Team by hand with the lists beside it, once it starts.
- **Limits:** it reads words, not meaning. A record that leaves the Owner a question in other words is not listed as waiting. It reads only a record's last word, so a question above a later dated note is taken as answered by it. A work order's commits are in the products & Town_Archive, which it does not read, so a work order is quiet when its notes are. Two versions of one product unreleased at once are in Town_Archive, & are the Clerk's to name.
- **Status:** CALIBRATED on 2026-12-30, by the Quality Manager, Claude Opus 5.5. Expires 2028-01-01.
- **2026-12-30, audits,** at the Clerk's ask, through the Owner at 3:12 PM EST. Open audits are listed beside NCRs, holds & CAPAs, & a heading that starts with a date is a dated note, as AUD-0005 writes its own. A sentence also ends after closing quotes & bold marks. Four negative tests more. On our records it listed AUD-0006 & AUD-0007 as waiting on the Owner, beside NCR-0099. AUD-0006's question had been answered on 12/25, & it is closed with a note.

## T-PURPLE-013 `runs.py`

- **Measures:** nothing of its own. It runs a candidate's long runs, every round of every suite & every fault both planters declare for its tree, in parts at once on GitHub's machines, each part in a machine of T-PURPLE-009 made from an image of the store, & reports what the product's own runner & planters printed. So the 9.7 of candidate 1's 11.3 hours that were rounds & faults take under an hour. The Owner asked for it at 11:11 PM EST on 12/31: "If there is anything you need from me to just go ahead and start taking full advantage of that lmk. I want to start asap".
- **Run:** Town_Archive's workflow *Test run*, with the tree's ref & the image, & with `only` for the suites & faults named alone, such as what failed on the candidate before. By hand: `runs.py plan`, `runs.py part` as root, & `runs.py gather`, as its header says.
- **Needs:** T-PURPLE-009 with the image loaded, & Python 3. The workflow needs `gh` & the Owner's Actions minutes, about 12 hours of them for a whole run of HRConvert2.
- **Checks:** every suite ran every round it was planned for & passed, & every fault a planter was given was reported, & caught or skipped. A part with no logs, a round not run, a fault no planter reported, & a command that ended otherwise than 0, each fail the run, & `summary.txt` names each, [NCR-0091](../../RECORDS/NCR/NCR-0091.md).
- **Can fail:** thirteen negative tests, `TOOLS/cell/tests/runs_tests.py`, with no machine. Seen on 2026-12-31 in the Quality Manager's workspace: two parts on v4.5.0, in machines made from the store's `hrconvert2-v4.5.0-tests`, ran test_gate & test_kernel twice, an own suite once & four faults of both lists, each printed as the runner & the planters print it, & ALL PASSED. Candidate 2 of v4.5.1 splits into 20 parts of about 27 minutes each, by candidate 1's measured times, & no suite loses a round.
- **Twin:** the Tester's own run of R10.2's commands on its computer, which this takes the place of for the rounds & the faults planted in the tree, once it is calibrated.
- **Limits:** a machine holds the tools a release installed by its documents, so a candidate that needs a newer tool fails where its own install would have put one in. Faults planted in an installation, the end to end, sign in, page & egress tests, the variants, the gates & the drop in are not its, & the Tester runs them. It knows HRConvert2's tree alone so far.
- **Status:** CALIBRATED on 2027-01-01, by the Quality Manager, by the two runs below: one on v4.5.0 that agreed with its record, & one with a fault left planted, which it reported as failed. Expires 2028-01-01.
- **2027-01-01, calibrated on GitHub,** by the Quality Manager, Claude Opus 5.5, at the Owner's yes of 11:31 PM EST on 12/31 to the testing workflows, privately from Town_Archive. Both runs are kept in Town_Archive's release `test-runs`:
  - **Seen to fail,** run `53089031830`: v4.5.0 with F123 left planted, `purple-team/calibration-v4.5.0-f123`, with `only` test_session_files & test_gate, two rounds. test_session_files FAIL, 0 of 2 rounds, 16 of 234 checks failed in each, test_gate PASS, 2 of 2, & the run FAILED. 4 minutes long, 10 minutes of Actions.
  - **Seen to agree with v4.5.0's record,** run `53089665626`: v4.5.0's tree in its own image, ten rounds, 20 parts, none missing. 43 suites passed every round, 367 suite runs, as the record has it. HRConvert2's 113 faults planted in the tree were caught, but F06, skipped for want of pasta, as the record has it. Of canon's 155, 152 were caught. E21 was missed, on a host at UTC, which is WO-0027's bite 1 item 9. E41 was refused & E10 skipped, each for a suite HRConvert2's runner leaves out, & the plan leaves those out now, the one correction the run asked for. Nothing went unreported. 32 minutes long, & 310 minutes of Actions, as GitHub rounds each part up. test_pdf_pages, at 119 seconds a round here, made the longest part, so the next plan takes the times measured here.

