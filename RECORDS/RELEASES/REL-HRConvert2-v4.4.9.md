# REL-HRConvert2-v4.4.9

**ID:** REL-HRConvert2-v4.4.9
**Product:** HRConvert2 v4.4.9: the pipeline fallback of [WO-0015](../../WORK_ORDERS/WO-0015_PIPELINE_FALLBACK.md), Blender second on 22 of the Model pipeline's pairs, & a notice on the page where a second choice made a file; HOLD-0005 item 1's NumPy probe; the kernel's `copyFileWithoutFollowing()`; how a converter's output is taken; NCR-0040's & NCR-0037's corrections; NCR-0038 item 5's & NCR-0033 correction 3's words; REL-HRConvert2-v4.4.8 finding 7's two checks; T-HRCONVERT2-010, 013 & 014's v4.4.9 copies, & 017 to 022
**Engine:** canon v5.1.2, stamped v5.1.2ur, with the Kernel & the Pipeline Core v5.1.0ur & two managers v4.1.3ur, each changed & declared in the reconciliation file. Four of canon's suites are changed copies, declared with them.
**Result:** HOLD
**Inspected:** 2026-12-22
**Inspector:** Claude Opus 5.6 at maximum effort, as the Owner stated in the hand-off, in a fresh chat
**Built by:** Claude Opus 5.5 at maximum effort, in one session of the HRConvert2 chat, & the dependency approvals by the dependency approval chat, Claude Opus 5.6 at maximum effort, as the notes say
**Scope:** Major, by WI-003's table. v4.4.9 changes security controls, so every step was done & every suite re-run, ten rounds, on the final & on the base. A tag is planned, so step 8 was done from the v4.4.8 tag by three routes.
**Linked:** [HOLD-0008](../HOLDS/HOLD-0008.md), [NCR-0046](../NCR/NCR-0046.md), [NCR-0047](../NCR/NCR-0047.md), [NCR-0048](../NCR/NCR-0048.md), [NCR-0040](../NCR/NCR-0040.md), [NCR-0037](../NCR/NCR-0037.md), [NCR-0038](../NCR/NCR-0038.md), [NCR-0033](../NCR/NCR-0033.md), [NCR-0029](../NCR/NCR-0029.md), [NCR-0011](../NCR/NCR-0011.md), [NCR-0010](../NCR/NCR-0010.md), [NCR-0020](../NCR/NCR-0020.md), [NCR-0022](../NCR/NCR-0022.md), [NCR-0031](../NCR/NCR-0031.md), [NCR-0032](../NCR/NCR-0032.md), [HOLD-0005](../HOLDS/HOLD-0005.md), [CAPA-0001](../CAPA/CAPA-0001.md), [CAPA-0002](../CAPA/CAPA-0002.md), [CLR-0001](../CLEARANCES/CLR-0001.md), [CLR-0002](../CLEARANCES/CLR-0002.md), [TR-HRConvert2](../../REGISTERS/TOOLS/TR-HRConvert2.md), [REL-HRConvert2-v4.4.8](REL-HRConvert2-v4.4.8.md), [Purple_Team #100](https://github.com/zelon88/Purple_Team/pull/100), [Purple_Team #103](https://github.com/zelon88/Purple_Team/pull/103)

## Received

- **The delivery,** in Town_Archive, the private development repository, as the hand-off names it. Read with `git ls-remote` at 2:07 AM EST, each marker is the commit the notes & the hand-off name, & each commit's tree is the one they name:
  - the final, `hrconvert2/v4.4.9-final` & `hrconvert2/v4.4.9-c6`, commit `e0945d6dfe5d2a4225279052c3ceaba48d632471`, tree `97a2d4ae01b13a11e11a38c973d840a4538b1e65`;
  - the base, `hrconvert2/master`, commit `1aa4604a92e8e84a058d9cbd289e08c5d60d6457`, tree `375616c50e3d04cfbed7f8081cce0754cc41f75f`, which is public `master`'s tree at `12e6fa1`, the v4.4.8 tag.
- **The base tree,** `git -c tar.umask=022 archive` of `1aa4604`: SHA-256 `145c3ad847d340d3b90b72db250afd06d2f680ff9fd824ad35ef9296e0302982`, 924 files. **The release tree,** the same of `e0945d6`: SHA-256 `1842fe20964af2d863541505767a7d271d37d5b69d4df45a2f35c656d20bb676`, 926 files, 639 mode 644 & 287 mode 755, & 133 folders 755. Nothing is group or other writable, & nothing is a link.
  - Against the base it changes 106 files, 2 of them new: 3,020 lines added & 367 removed. No mode changes, & nothing under `.github/`.
  - The Inspector packed the 105 but `Resources/config.php` from the release tree as a drop in, SHA-256 `a2191f731627bf927f434b4f61e818c1b0d1924e74d7c81751ea62095d365da8`. The notes name their own by another sum, & the same 105 files.
- **The status notes,** `NOTES/HRConvert2/v4.4.9/STATUS.md`, with the design beside them. They carry Evidence, the stamps & the rule behind each, & the tools whose blobs changed.
- **The three documents:** the CHANGELOG entry, COMMIT 12/22/2026, the reconciliation file's v4.4.9 section, & the notes. The brief SOP-005 asks of a version that changes a security control is private, & was read privately. See *Embargo read*.
- **The tools:** [Purple_Team #100](https://github.com/zelon88/Purple_Team/pull/100) registers T-HRCONVERT2-010, 013 & 014's v4.4.9 copies & 017 to 022, each `PENDING`, by its blob in the final. This record's pull request carries its commit, `2b9e81e`, unchanged.
- **The hand-off,** the Owner's message & `INSPECTION_PROMPT.md`, by the Quality Manager: model & effort, which WI-002 qualifies for HRConvert2; open embargoes, answered privately; & a tag, planned.
- **The date.** No code, tool or test reads the CHANGELOG's `COMMIT` line, so a tree that differs from `97a2d4a` in that date alone is the release inspected here.

## Where things stand, held against the repositories

WI-003 step 1. The notes give the state as of 1:51 AM EST. Read with `git ls-remote` & the REST API at 2:07 AM, & again at 4:35 AM:

| Repository | The notes & the hand-off | At inspection |
| :--- | :--- | :--- |
| zelon88/HRConvert2 | `master` at public `12e6fa1`, v4.4.9 not pushed | The same. The newest tag is v4.4.8, at `12e6fa1` |
| zelon88/Purple_Team | `main` at `e5eb317`, #98 merged. The register pull request, #100 | The same at 2:07. **Moved:** #101, on who plans direction, merged at 2:12 AM, & `main` is `1c0f2d8`. It asks nothing of the release. #102 & #103, canon v5.1.7's tools & its inspection, are open. #103 is a HOLD, & findings 1 & 3 here are two of its grounds |
| zelon88/Town_Archive | The markers above | The same |
| zelon88/HRProprietary | Canon's own version, unreleased | `main` at `fc58f42`, v5.1.6 |

HRCloud3 is at `32d0d3d`, HRProtect at `a1b36f7` & ScanCore at `d096c62`, which the drift step uses.

## Gates, as re-run by the Inspector

Each by its registered command, from the release tree & from the base. Ubuntu 24.04.5, PHP 8.3.6, Python 3.12.3, bubblewrap 0.9.0.

| Gate | Inspector's result | Product team's result | Match |
| :--- | :--- | :--- | :---: |
| T-HRPROPRIETARY-001 `hrconvert2-check.py` | Every check passed, 172 PHP files. The base: the same | Passed | ✓ |
| T-HRPROPRIETARY-002 `hrconvert2-check.sh` | Every check passed, 174 PHP files. The base: the same | Passed | ✓ |
| T-HRPROPRIETARY-003 `hrconvert2-doccheck.py` | Every check passed, 74 plain text & 11 markdown documents. The base: the same | Passed, 74 & 11 | ✓ |
| T-HRPROPRIETARY-004 `hrconvert2-messages-cli.php` | Every check passed. 786 warnings & 442 errors, each with a line of its own, & 793 documented. The base: 767, 439 & 775 | 786 & 442, each documented | ✓ |
| T-HRPROPRIETARY-005 `hrconvert2-approvals.py --check` | 139 findings, 56 UNAUDITED & 83 OFFPOLICY, the base's line for line | The same 139 | ✓ |
| T-HRPROPRIETARY-005 `--states` | 139 sections: 83 current, each to 01/01/2028, & 56 unaudited | 83 & 56 | ✓ |
| `approval_check.py HRConvert2`, from Purple_Team `e5eb317` | 83 OK, 0 BEHIND, 0 OUTSIDE, 56 OPEN, 0 FAIL. `--fill`, in a copy, filled 0 sections & changed no file. The base: 77 OK, 6 BEHIND | 83 OK, 56 OPEN, 0 FAIL | ✓ |

## Suites, as re-run by the Inspector

T-HRCONVERT2-009, `hrconvert2-run-suites.sh --rounds=10`, on the release tree. **ALL PASSED, 194 suite runs.** The Evidence has the same.

| Suite | Checks, every round | Result | Matches Evidence |
| :--- | ---: | :--- | :---: |
| T-HRCONVERT2-017 test_kernel, HRConvert2's copy | 185 | Pass ×10 | ✓ |
| T-HRCONVERT2-018 test_gate, HRConvert2's copy | 149 | Pass ×10 | ✓ |
| T-HRCONVERT2-019 test_approvals, HRConvert2's copy | 102 | Pass ×10 | ✓ |
| T-HRCONVERT2-020 test_limits, HRConvert2's copy | 31 | Pass ×10 | ✓ |
| T-HRCONVERT2-021 test_fallback | 56, & 58 with v4.4.8's tree named | Pass ×10 | ✓ |
| T-HRCONVERT2-022 test_outputs | 25 | Pass ×10 | ✓ |
| T-HRCONVERT2-016 test_userkeys, HRConvert2's copy | 85 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-024 test_contract | 34 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-021 test_depends | 97 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-027 test_encryption | 94 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-011 test_events | 440 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-013 test_events_engine | 17 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-012 test_events_load | 27 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-020 test_identity | 50 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-016 test_install | 72 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-015 test_kernel_without_engine | 11 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-025 test_pages | 54 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-017 test_schedule | 199. 201 on a host that systemd runs, & the base's the same there | Pass ×10 | ✓ |
| T-HRPROPRIETARY-026 test_storage | 237 | Pass ×10 | ✓ |
| T-HRPROPRIETARY-018 test_quarantine & 019 test_starter | Skipped by their own rules | Skipped | ✓ |
| T-HRCONVERT2-001 addresses | 20, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-002 command lines | 16 vectors, 0 wrong | Pass | ✓ |
| T-HRCONVERT2-003 `redeclare()` idioms | 4, 0 failing | Pass | ✓ |
| T-HRCONVERT2-004 OpenSCAD | 18 evasions & 11 rewrites, 0 wrong | Pass | ✓ |

**The base,** `--rounds=10`: **ALL PASSED, 174 suite runs.** Each suite gives the count above but test_kernel, which has 170 there. test_fallback & test_outputs are new in v4.4.9.

**The first choices.** test_fallback, given v4.4.8's tree, found the first choice of every pair v4.4.8 converts the same here, & every such pair still converted. That is WO-0015's advice, & its test.

## Calibration under SOP-007

Every blob is the one #100 names:

| Tool | File | Blob | Here |
| :--- | :--- | :--- | :--- |
| T-HRCONVERT2-010 | `hrconvert2-test-e2e.py` | `927eea0` | CALIBRATED, with two limits. Below |
| T-HRCONVERT2-013 | `hrconvert2-plant-faults.py` | `e4a1bcc` | CALIBRATED, with one limit. Below |
| T-HRCONVERT2-014 | `hrconvert2-faults.txt` | `4e62ff8` | CALIBRATED |
| T-HRCONVERT2-017 | `Tests/test_kernel-cli.php` | `764eea3` | CALIBRATED |
| T-HRCONVERT2-018 | `Tests/test_gate-cli.php` | `7bb71c1` | CALIBRATED |
| T-HRCONVERT2-019 | `Tests/test_approvals-cli.php` | `b14f9d0` | CALIBRATED |
| T-HRCONVERT2-020 | `Tests/test_limits-cli.php` | `774834a` | CALIBRATED |
| T-HRCONVERT2-021 | `Tests/test_fallback-cli.php` | `9b8426f` | CALIBRATED |
| T-HRCONVERT2-022 | `Tests/test_outputs-cli.php` | `c3f7268` | CALIBRATED, with three limits. Below |

T-HRCONVERT2-001 to 004, 009, 011, 012, 015 & 016 are blobs `0015cf2`, `5e26624`, `1ca3853`, `74c1536`, `75be6d2`, `d83c2cc`, `79f37a8`, `9d4e703` & `4a9a387`, the copies calibrated before, to 2028-01-01. 005 is `4bf22c4`, 008 `19b7536` & 006's workflow `f6b6da0`, unchanged & `PENDING`. HRConvert2's copies of canon's other tools are the blobs TR-HRProprietary names.

**Each tool, seen to pass, to fail on a planted fault, & to pass again.** The Inspector's own are I449-01 to I449-07, each planted by T-HRCONVERT2-013 & put back byte for byte.

| Tool | Passed | Failed | Passed again |
| :--- | :--- | :--- | :--- |
| 010 | 58 of 58, Parts 1 to 3, with NumPy & a picture drawn, on route C's installation. 55 of 55 without NumPy, on route A's. 46 of 46 on route B's, whose updater resets the model lists. 29 of 29 with accounts off & no 3D subsystem | F11 `FAIL  1.8`, F12 & F13 `2.3`, F19 `2.5`, F28 `3.15`, F29 `3.16`, F31 `3.9`, F32 `3.13`, F33 `3.19`, F34 `3.20`, F35 `3.21`, F36 `3.17`, F44 & F45 `3.26`, F46 `3.24`, F47 `3.25` & F48 `3.28`, each as declared. I449-01, no Cross-Origin-Opener-Policy sent with accounts on, `FAIL  2.2` | Each, with its fault taken out |
| 013 | Every fault but F06 caught & passed again. Below | The Inspector's list of four, exit `1`: `CAUGHT`, `MISSED`, `REFUSED` & `NO PASS`, each where it belongs. Below | F49 again: `1 faults, 1 caught & passed again`, exit `0` |
| 014 | Every fault but F06 found exactly once & caught by the tool it names | F50's text to find changed to one the code does not hold: `REFUSED`, & never planted, exit `1` | The list put back, `2 faults, 2 caught & passed again` |
| 017 | 185 of 185 | I449-02, one rule of the kernel's new function taken out: 184 of 185, failing one of its new checks. F49 | 185 of 185 |
| 018 | 149 of 149 | I449-03, a program that could not judge a file taken to have passed it: 145 of 149, 4.18, 4.19, 5.17 & 5.18 | 149 of 149 |
| 019 | 102 of 102 | I449-04, an approval that lapses on the day it expires on: 99 of 102, 2.2, 2.5 & 3.1 | 102 of 102 |
| 020 | 31 of 31 | I449-05, an answer that only reads as true kept as a sandbox that was built: 30 of 31 | 31 of 31 |
| 021 | 56 of 56, & 58 of 58 with v4.4.8's tree named | I449-06, a place that cannot be read no longer taking the pair from its pipeline: 54 of 56, 1.6 & 1.7. F37 to F43 | 56 of 56 |
| 022 | 25 of 25 | I449-07, the method one file fell back to used for the files after it: 24 of 25, 1.8. F50 to F57 | 25 of 25 |

**T-HRCONVERT2-013's faults,** 56 of the 57 declared, every one but F06: `CAUGHT`, & passed again.
- 21 in a scratch copy of the release tree: F01 to F05, F37 to F43 & F49 to F57. `21 faults, 21 caught & passed again, 0 not, 0 skipped.`
- 35 on route C's installation, F07 to F36 & F44 to F48, in two runs. The first, with the listener running, caught 22: F07 to F27 & F30. The second, with it stopped, caught the other 13: `13 faults, 13 caught & passed again, 0 not, 0 skipped.`
- **On two cores with the listener running, F28, F29 & F31 to F33 were first `NO PASS`.** The tool each names failed without the fault too, because the runs' own load had the product refuse conversions, & its log says the server is at its resource budget. That is `--Enable Resource Awareness--` doing what it says. The Inspector ended that run there, seen to have left nothing planted, & with the listener stopped each was caught. Recorded in 010's & 013's *Limits*.
- Every file of the installation's Application folder was the release's again afterwards, but `config.php`, which was as it had been.
- **The Inspector's list of four,** exit `1`: F01's fault under another name `CAUGHT`; a comment changed, `MISSED`, as it should be; a text in no file, `REFUSED`; & a fault whose tool fails without it, `NO PASS`.
- **The copy it plants in,** moved back to `/tmp`, v4.4.8's place for it: F37 & F49 `NO PASS`, because `contained.sh` covers `/tmp`, & exit `1`. Put back in `/var/tmp`, F49 was caught, as both were above. So v4.4.9's change to it is seen to be needed.
- From a tree that declares no version it planted nothing, & exited `2`.

**CALIBRATED on 2026-12-22, expiring 2028-01-01:** T-HRCONVERT2-010, 013 & 014's v4.4.9 copies, & 017 to 022. The entries are updated in this pull request. A calibration says a tool does what its entry says. It does not say the release passes: none of these tools holds findings 1 to 4, & 010's & 022's *Limits* now say so.

**T-HRCONVERT2-005 & F06,** the egress test, which stays `PENDING`. From the tree as released it exits `1`, & F06 is `NO PASS`. With the filter's execute bit set in a scratch copy it proved the filter, F06 was caught, & it passed again. Finding 5. NCR-0011.

**Not run, & why:** T-HRCONVERT2-006, the Docker smoke test, runs on GitHub when the release is pushed, & its workflow is unchanged. T-HRCONVERT2-008 is unchanged, & the Evidence relies on it for nothing. arm64, which this workspace is not.

## The hosted tests

Each by its registered command:

| Tool | Inspector's result | Evidence | Match |
| :--- | :--- | :--- | :---: |
| T-HRCONVERT2-010 `--expect-version=4.4.9`, with NumPy | 58 of 58, the picture among them. 3.22 & 3.23 skipped, since NumPy is there | 57 of 57, with the picture skipped too, as that host has no ImageMagick | ✓ |
| T-HRCONVERT2-010, without NumPy | 55 of 55, Part 3's 23 & 3.22 & 3.23 among them. 3.9, 3.10, 3.13, 3.14 & 3.26 skipped | Part 3, 23 of 23, with NumPy hidden | ✓ |
| T-HRCONVERT2-011 Part 1 | 7 of 7, 105 files | 7 of 7, 105 files | ✓ |
| T-HRCONVERT2-011 Part 2, from the v4.4.8 tag | 8 of 8, the listener restarted by systemd & seen | 7 of 7, no listener running | ✓ |
| T-HRCONVERT2-010, with accounts off & no 3D subsystem | 29 of 29, 2.2 among them | Not run so | |
| T-HRCONVERT2-012, Parts 1 to 7 | 50 of 50, on routes B & C | 50 of 50 | ✓ |
| T-HRCONVERT2-015 `--languages=all`, with the account | 936 of 936. vnu read 624 pages | 936 of 936, 624 pages | ✓ |
| T-HRCONVERT2-013, every fault but F06 | 56 of 56 caught & passed again | 55 of 57 on candidate 5, F06 & F19 not, & F19 caught on candidate 6 | ✓ |

- **The hosts** are Ubuntu 24.04.5 installations of the Inspector's, each run by systemd, with Apache 2.4.58 & mod_php 8.3.6, prefork. So the listener ran as its service, which REL-HRConvert2-v4.4.8's workspace could not have.
- **The browser:** Playwright 1.63.0 for Python, in Chromium 159.0.8154.112, headless. The Evidence names Chromium 158.0.8127.36, headless. Pages were validated by vnu 26.01.03 on OpenJDK 21.0.13.1, the Evidence's build.
- **The converters** were built or installed by the release's own commands: ImageMagick 7.1.2-36, 7-Zip 26.06, Assimp 6.0.6, & NumPy & trimesh into Python 3.14.10. Python alone was not the documented download: finding 6.
- In these runs `Operation Failed!` came from the resource budget alone, when this workspace's two cores were loaded, & each such run was made again with nothing else running.

## OCR on real scans

What the Evidence could not run, because its host had no ImageMagick & no Ghostscript, as its notes say. Here ImageMagick is **7.1.2-36, built on the installation by the release's own `build-imagemagick-v7.sh`**, which is the version & the commit it pins & [DR-ImageMagick](../../REGISTERS/DEPENDENCIES/DR-ImageMagick.md)'s approval 1 is for. Ghostscript 10.02.1, Poppler 24.02.0 & Tesseract 5.3.4 are Ubuntu's. The scans are PDFs whose pages are pictures of the words *PAGE NUMBER* & a number, with no text layer. Each was uploaded & read over HTTP.

**On that installation the final hands over one page:**

| Scan | Automatic, 0 | Simple, 1 | Advanced, 2 |
| :--- | :--- | :--- | :--- |
| Three pages | **Page 1 alone** | Three blank pages, as documented | **Page 1 alone** |
| Eleven pages | **Page 1 alone** | Eleven blank pages | **Page 1 alone** |
| Three pages, the second blank | **Page 1 alone** | Three blank pages | **Page 1 alone** |
| One page | The page | A blank page | The page |
| A PDF of three pages that holds its text | All three | All three | **Page 1 alone** |

Each is a success to the user, with no notice, & the log does not say that pages were left out. v4.4.8 there gives blank pages by 0 & page 1 by 2.

**The Image pipeline loses them too.** A PDF of three pages gave one picture to tif, tiff, gif, webp & ico, each of which holds several. It is v4.4.8's pipeline, byte for byte. To jpg & png it takes the first page by design.

**Why.** ImageMagick 7.1.2-36 reads one page of any PDF. It names Ghostscript's output by one name, where 7.1.2-35 before it, & 7.1.2-37 & 7.1.2-38 after it, put each page's number in the name: `coders/pdf.c` there appends `%d`, & in 7.1.2-36 does not, read in ImageMagick's own repository. PDFs made by LibreOffice, XeTeX, Ghostscript & the Inspector were each read as one page, under the pipeline's policy & under an empty one. The Inspector then built the same commit with that one line put back, & nothing else changed: five pages of a five page PDF came out. The tree has said so since v4.2.8, in DEVELOPMENT_NOTES line 1387: *ImageMagick 7 with Ghostscript 10 renders only a PDF's first page.* It reached public releases of two products, so it is [NCR-0046](../NCR/NCR-0046.md).

**With that build, both pipelines do what they say for one file to a request:** the scan of three gives pages 1 to 3, the one of eleven 1 to 11 in order, & the one with a blank page 1 & 3, by the automatic & the advanced method, & the PDF gives three pictures to each of the five. v4.4.8's OCR there gives page 3 of three & page 10 of eleven, NCR-0040's own table. Two more faults show there, on the final, which 7.1.2-36 hides because every PDF then has one page:

- **Two scans in one request.** The second is handed over with every page twice, 1, 1, 2, 2, 3, 3, where the two are as long, & with the pages they share twice where the first is shorter. Where the first is longer the second is refused, 15005 & 15011, & is not in the answer. The list of a scan's pages is emptied before the request's files & not for each file. ABOUT_REST_API has `pdfworkSelected` take "a name or list of names". A page sends one file to a request, & a workflow reads each file by itself: run on the same two, it handed over each one right.
- **A second PDF of a name the session has read before.** The pages of the first are still there & are read with the second's. A scan of five pages, then another of three under the same name, gives the three & pages 4 & 5 of the first. One of a single page, then one of three, gives the text of the first. The advanced method did as much in v4.4.8. From v4.4.9 the automatic one, the default, does too, because it now reaches those lines. The Inspector for HRProprietary v5.1.7 found the same in both products, & [#103](https://github.com/zelon88/Purple_Team/pull/103) opens NCR-0051 on it.

**It needs Ghostscript, which nothing of the release's names.** ImageMagick runs `gs` to read any PDF. No manifest entry, approval, install document or line of `-v` names it. [NCR-0047](../NCR/NCR-0047.md).
- With `gs` set aside on the installation that has that build, the automatic & the advanced method each refused the scan, `OCR Operation Failed!`, & the Image pipeline refused a PDF to jpg. `-v` said `ImageMagick, images OK` & `OCR READY`. The one trace was ImageMagick's own `sh: 1: gs: not found`, in the log, & the entry for error 15005 does not name it. With `gs` put back, each converted.
- On a clean Ubuntu 24.04, by a simulated install of every distribution package the manifest & the ImageMagick script name, it came with Inkscape's packages & with no others. So a complete `--install-depends` has Ghostscript, & one that leaves the SVG subsystem out does not. The Inspector had installed it by hand.
- That is older than v4.4.9 for the advanced method & for Image. From v4.4.9 the automatic method, the default, asks for it too, wherever it is handed a scan.

test_outputs holds none of findings 1 to 3. Its ImageMagick is a script that writes a page for each page, its one request of two files pairs a scan with a PDF that holds its text, & each of its scans has a name of its own.

## A manager that does not answer, NCR-0037

On an installation with its listener run by systemd, one manager at a time was frozen with `SIGSTOP` & a picture converted. The base is v4.4.8's installation, asked the same.

| Frozen | Final, as shipped | Final, `--Require Resource Awareness--` on | v4.4.8, as shipped |
| :--- | :--- | :--- | :--- |
| Nothing | Converted, 0.2 s | Converted, 0.2 s | Converted, 0.2 s |
| The Core Manager | Converted, 8.3 s | Refused, 8.1 s | **Refused**, 8.1 s |
| The Request Manager | Converted, 12.2 s | Refused, 12.1 s | Converted, 12.2 s |
| The Resource Manager | Converted, 4.2 s | Refused, 4.1 s | **Refused**, 4.1 s |
| The Worker Manager | Converted, 0.3 s | Converted, 0.3 s | Converted, 0.2 s |

As the Evidence has it, & as ABOUT_RESOURCE_RATE_LIMITING says. The log names the manager & says the job went on without resource awareness. No tool of HRConvert2's holds it: finding 8.

## 3D Scenes, HOLD-0005 item 1

On the installation upgraded by hand, Ubuntu 24.04.5 with Blender 4.0.2, installed by v4.4.8's own command, which printed `NumPy present` & installed none:
- `--setup --check-depends` now says `NumPy absent`, `numpy is not importable: No module named 'numpy'`, where v4.4.8 says `unknown-version`.
- The documented `--setup --install-depends --subsystem="3D Scenes"` printed `NumPy installed`, & `python3-numpy` 1:1.26.4+ds-6ubuntu1 was. `--check-depends` then says `ok`, 1.26. Run again, it printed `present` & installed nothing.
- T-HRCONVERT2-010 passed on it with NumPy installed, 58 of 58. On the installation upgraded by the drop in test, which has none, it passed 55 of 55, & skipped by name what needs NumPy.
- INSTALLATION_INSTRUCTIONS, ERROR_DESCRIPTIONS' 9102 & 9208, & NumPy's records say what the product does. **HOLD-0005 item 1 is corrected.** Dated note.

## Tag-to-tag upgrade, step 8

**The tags,** read from the repository: v4.4.8 at `12e6fa1` is the newest, then v4.4.7. The previous version is the newest tag, so one starting point covers both orders.

**The starting point.** The v4.4.8 tag, cloned into `/opt/HRConvert2` & installed by `-fp` from there, on Ubuntu 24.04.5 run by systemd, Apache 2.4.58 with mod_php 8.3.6, prefork. By v4.4.8's own commands: ImageMagick 7.1.2-36, 7-Zip 26.06, Assimp 6.0.6, pip, NumPy & trimesh into Python 3.14.10, & 3D Scenes. The listener ran as its service. Five settings were changed, accounts among them, x3d, wrl & dxf were added to the model input lists & blend to the outputs by hand, as INSTALLATION_INSTRUCTIONS says, three accounts were made, one an administrator & one disabled, & a signed in user's three files & a visitor's session were left. 91 data files were listed with their SHA-256. Each route started from a snapshot of it.

- **Route A, the drop in test.** T-HRCONVERT2-011 Part 2: 8 of 8, the eighth the listener it restarts. The Evidence has 7 of 7 with none running.
- **Route B, v4.4.8's own `-u`, as an installation on `'latest'` updates.** `$EnableAutoUpdates` set TRUE first. A `curl` stand-in of the Inspector's, first on `PATH`, answered GitHub's API for the latest release with `v4.4.9`, & the tag's tarball, packed as GitHub packs a tag, SHA-256 `c007912d1f238cb43194195319a9336450868109a6f95cd72e093111b6dfb4e2`. It was asked those two, & everything else went to curl itself. The updater reported `Updated to v4.4.9.` & `6 configuration setting(s) were carried over.`, named the three model lists it reset to the new defaults, as INSTALLATION_INSTRUCTIONS says it does, & kept v4.4.8 in `Last-Installed-Version`.
- **Route C, by hand, as INSTALLATION_INSTRUCTIONS' v4.4.9 note says.** Before `--config --repair`, every command refused with 28000 & named `MaximumFallbackRuntime`. The repair added that one setting & kept a backup, `-fp` exited `0`, & the listener was restarted.

**What every upgraded installation showed:**
- **It is the release.** Its Application folder is the release tree, byte for byte, but `config.php`, the release's own `DATA/index.html`, &, on A & C, `.github`, which the documented route leaves out. On B no file is group or other writable, & every file is root's.
- **Settings survived,** each of the five, & the sixth on B. `$MaximumFallbackRuntime = 2` is there on each.
- **Accounts & data survived:** the same three accounts, roles & states, & every listed file as it was, but two of the application's own short lived records, which had ended & which its sweep takes.
- **The listener** ran before & after. On A the test restarted it, & on B & C the Inspector did, as `-fp`'s own last lines & the v4.4.9 note say. Until then it ran v4.4.8's managers.
- **Everything passes from it.** `-v` exits `0` & reports 4.4.9, with 83 of 139 approvals current. Then:
  - Route A: T-HRCONVERT2-010, 55 of 55, without NumPy, as v4.4.8's 3D Scenes install leaves it.
  - Route B: T-HRCONVERT2-009, one round, `ALL PASSED. 23 suite runs.`, test_schedule's 201 among them, from a copy of the upgraded Application folder on the same host, because test_install's runner covers `/DATA`, where an installation lies. From `/DATA` itself every other suite passed too. T-HRCONVERT2-010, 46 of 46, with what the reset model lists no longer offer skipped by name, & T-HRCONVERT2-012, 50 of 50.
  - Route C: T-HRCONVERT2-010, 58 of 58, T-HRCONVERT2-012, 50 of 50, T-HRCONVERT2-015, 936 of 936, & T-HRCONVERT2-013's 35 faults.

Route B rests on the Inspector's stand-in, registered nowhere, so it is a reading, as NCR-0020 item 3 says.

## Claim clearances, step 9

- **CLR-0001, re-confirmed.** `--Require Sandbox--` ships TRUE & `--Require Sandbox On Docker--` FALSE. The README's Docker command carries `--cap-add SYS_ADMIN`, & its sandbox lines are the cleared wording. The OCR & LaTeX pipelines' commands, which v4.4.9 changes around, each still run through `sandboxCommand()` & are refused without it.
- **CLR-0002, re-confirmed.** No line that is served or run sets a cookie, uses the browser's storage or opens a database. The places that can open a connection are v4.4.8's, & the code names no address v4.4.8's does not. No page loads anything from another host.
- **The README & both installation documents.** The README & DOCKER_BUILD_INSTRUCTIONS are v4.4.8's, byte for byte, & INSTALLATION_INSTRUCTIONS gains the v4.4.9 note alone. No line on either clearance's subject says more than its cleared wording.
- **The README's supply chain bullet, line 223, says more than the records do, in two places.** Finding 4.
  - It is still headed *An audited supply chain*. NCR-0029's last note holds that this says more than the records do, that v4.4.8 went out with it on the Owner's word of 12/19 that "it will be fixed first thing in 449", & that the NCR closes when an inspection shows it corrected. It is not. 56 of the release's 139 approval sections are not audited, as then.
  - It says "Every dependency is declared in one manifest". Ghostscript is not, as *OCR on real scans* has it. That is new to this inspection. HOLD-0006 & its release looked at what the sentence says of versions.

## Traceability

- **Every file is accounted for.** Each of the 106 is in the CHANGELOG entry: the 52 packs under the three new strings, the contract under its pins, & each changed document in its last line. Each CHANGELOG line matches a change.
- **Stamps & pins** are the ones the notes name, each by the rule they name, & every pin of a changed component moved with it. The notes' table leaves out two headers, `OCR/pipeline.php` & `LaTeX/pipeline.php`, v4.3.5 to v4.4.9. Finding 7.
- **The language packs,** by a check of the Inspector's own: 52 packs, 26 languages, each with its stamp & the three new strings alone changed, the same in both interfaces, in UTF-8 with no BOM, each string's placeholders kept & none left in English.
- **The reconciliation file's** v4.4.9 section names each canon file v4.4.9 changes & why.

## Drift

`TOOLS/drift_check.py`, with the release tree as `HRConvert2` beside HRProprietary `main` at `fc58f42`, HRCloud3 `32d0d3d`, HRProtect `a1b36f7` & ScanCore `d096c62`: **0 failures,** exit `0`. 31 are OK & 3 UNRECON, HRCloud3's & HRProtect's. With public `master` in the release's place it says the same. The Engine files v4.4.9 changes are declared, each `ur`.

## Embargo read

Read against the Owner's answer on open embargoes, given privately in the inspection chat: the status notes & the brief whole, the CHANGELOG entry, the reconciliation file's v4.4.9 section, every changed & new document, every added line of code & of the tools, & #100. The Inspector's reading went to the Owner privately, in Town_Archive. In the Inspector's reading, nothing v4.4.9 adds goes beyond what the Owner has ruled may be published.

The status notes & the brief are published when the Owner chooses, & SOP-005 leaves their reading against open embargoes to the Owner before then. This record names no open embargo, & does not give their count.

## Diff read

**Read whole:** the Pipeline Core's, the Kernel's, both managers', `engine.php`'s & `convertCore.php`'s changes; the OCR & LaTeX pipelines; ModelBlender's, Model's, OCR's & LaTeX's declarations; the manifest's 3D Scenes & the contract; both interfaces' changes; the end to end test's, the planter's & the six suites' changes, & the faults added; every document's changes, & the approval records' new text. The packs were read by the check above.

**What the gates cannot see, against AUD-0003's list:** over the 1,141 added lines of code, no `global` names a lowercase variable, no function is defined inside a block, no input is read raw, no program is started & nothing halts. The one command that changes, NumPy's & Python 3.12's version command, escapes its program. Each new function over 35 lines hands back a check its caller reads. Every code change is in the CHANGELOG.

**The fallback,** with the design:
- A gate's refusal ends the conversion, & each candidate is gated as itself before its pipeline is handed the file. Every attempt shares one window, & each turn is an even share of what is left of it. What a failed attempt wrote is removed & seen to be gone, or the conversion ends with 34012.
- The first choice of every pair is v4.4.8's. Blender's 22 pairs are the ones DR-Blender's approval 2 judges.
- The notice is one element whose name & word are escaped, & an interface that does not know it passes it by.

## Open items

- **WO-0015:** what it asks to be built is in the tree, & its tests were seen to pass & to fail as it asks: test_fallback, 3.26 & 3.27, F37 to F45. Its *Done means* waits for a release that carries it.
- **HOLD-0005, item 1:** corrected. Dated note.
- **NCR-0040:** its second correction is there: the automatic method goes on to the advanced one where the simple one finds nothing but white space. Its first is there in the pipeline's own lines, for one scan to a request, & not on an installation. Findings 1 to 3. Dated note.
- **NCR-0037:** HRConvert2's part is in the tree & works. Dated note.
- **NCR-0038, item 5:** `ABOUT_ENCRYPTION.txt`'s `--Levels--` says what the correction asks. Dated note.
- **NCR-0033, correction 3:** the CHANGELOG's second line says plainly what v4.4.8's "Harden handling of OBJ files." was. The record is closed.
- **REL-HRConvert2-v4.4.8, finding 7:** corrected. 3.25 holds the `blender` profile's environment, & F47 fails it. 2.2 follows `--Enable Authentication--`: it passed with accounts on & with them off, & the Inspector's I449-01 fails it.
- **NCR-0029:** not corrected as its last note asks. Finding 4. Dated note.
- **NCR-0011:** the egress test was seen to pass & to fail for the first time, & cannot from the tree as released. Finding 5. Dated note.
- **NCR-0010:** HRConvert2's part stays met: every tool v4.4.9 changes or adds came registered with the delivery. Dated note.
- **NCR-0020, item 3, & NCR-0022, item 3:** recur. Finding 6. Dated notes.
- **NCR-0032, item 1:** v4.4.9 adds no subsystem, & corrects the version command that could not fail. F48 holds it.
- **NCR-0009, 0014 to 0018, 0026, 0027 & 0036:** v4.4.9 changes nothing they name. `config.php`'s Docker options are still the ones NCR-0018 names.
- **NCR-0031:** recurs. v4.4.9 was stamped in candidate 1, at 8:53 PM on 12/21, & the Owner's freeze came at 11:40 PM. Dated note.
- **CAPA-0001 & CAPA-0002:** dated notes.
- **New:** [NCR-0046](../NCR/NCR-0046.md), a PDF's first page alone, in public releases of two products; [NCR-0047](../NCR/NCR-0047.md), Ghostscript, which nothing names; & [NCR-0048](../NCR/NCR-0048.md), how finding 4 reached the inspection. How finding 1 did is NCR-0053's first item, in #103. Finding 2 is in no released version, so it needs none, & finding 3 is NCR-0051, in #103.
- **Holds:** none was open on HRConvert2. HOLD-0008 is new.

## Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 1 | **A PDF still gives its first page alone, & is called a success.** 7.1.2-36, the ImageMagick the release's script builds & its approval names, reads one page of any PDF. So OCR gives page 1 of a scan of three & of one of eleven, by the automatic & the advanced method, & a PDF of three pages gives one picture to tif, tiff, gif, webp & ico. The CHANGELOG says OCR "hands over the text of every page of a scan". It also needs Ghostscript, which nothing of the release's names, & without which every scan is refused while `-v` says `OCR READY`. [NCR-0046](../NCR/NCR-0046.md), [NCR-0047](../NCR/NCR-0047.md). | Major | Yes, HOLD-0008 |
| 2 | **Two scans in one OCR request are not handed over each as itself.** Where ImageMagick gives every page, the second is handed over with pages twice, or refused. The REST API documents a list of names. New in v4.4.9. | Major | Yes, HOLD-0008 |
| 3 | **A scan can be handed over with an earlier scan's pages.** Where ImageMagick gives every page, a second PDF of a name the session has read before is read with the first's pages still there, & can come out as the first's text. The advanced method did so before v4.4.9, & the automatic one, the default, does from it. NCR-0051, in #103. | Major | Yes, HOLD-0008 |
| 4 | **The README's supply chain bullet still says more than the records do.** Its heading is *An audited supply chain*, & 56 of 139 approval sections are not audited. NCR-0029 records that, that v4.4.8 went out with it on the Owner's word, & that v4.4.9 corrects it first. The README is v4.4.8's, byte for byte, & no work order carried the correction. & it says every dependency is declared in one manifest, where Ghostscript is not. [NCR-0029](../NCR/NCR-0029.md), [NCR-0048](../NCR/NCR-0048.md). | Major | Yes, HOLD-0008 |
| 5 | **The egress test cannot pass from the tree as released.** T-HRCONVERT2-005 runs `hrconvert2-egress.sh` by itself, & the file is committed without its execute bit, mode 644, as in v4.4.8: `bwrap: execvp /egress.sh: Permission denied`. With the bit set in a scratch copy it passed, `EGRESS FILTER PROVED ON THIS HOST`, & F06 was caught. The application does not run the filter, so nothing a user has is affected. | Minor | No |
| 6 | **Two results rest on a stand-in, for this workspace.** It cannot reach `www.python.org`, so Python 3.14 is 3.14.10 built from CPython's own repository at its tag, with the release's own options, rather than its download. & route B rests on a `curl` stand-in. Systemic: NCR-0022 item 3 & NCR-0020 item 3. | Minor | No |
| 7 | **The notes' stamps table leaves out two headers,** `OCR/pipeline.php` & `LaTeX/pipeline.php`, v4.3.5 to v4.4.9. Both are right in the tree. | Minor | No |
| 8 | **No tool of HRConvert2's holds NCR-0037's correction.** It was seen by hand, by the team & here. WO-0017 gives canon the suite that starts a listener, & HRConvert2 takes it when it takes canon. | Minor | No |

## Decision

**HOLD, [HOLD-0008](../HOLDS/HOLD-0008.md).** Otherwise the delivery is what its notes say it is.
- `e0945d6`'s tree is `97a2d4a`, & against `1aa4604` it changes the 106 files its notes name.
- Every gate gives the Evidence's result, & every suite passes, ten rounds, 194 runs.
- **The fallback works as designed,** & no pair's first choice changed. The new notice, the shared window, the removal of what a failed attempt left & the gate's last word were each seen to hold, & to fail with their rule taken out.
- HOLD-0005 item 1, NCR-0037, NCR-0038 item 5, NCR-0033 correction 3 & REL-HRConvert2-v4.4.8 finding 7 are corrected.
- The nine tools of #100 are calibrated here.
- **Step 8.** An installation of the v4.4.8 tag with settings, accounts, data & a running listener became the release by the drop in test, by hand & by its own `-u` on `'latest'`, & kept them.
- CLR-0001 & CLR-0002 are re-confirmed.

It is held for findings 1 to 4, each Major by SOP-003: the product does the wrong thing, or its README misleads, with no direct exposure. **A claimed fix is not there:** what NCR-0040 asks first, the text of every page, does not happen on an installation the release's own commands make, & nothing tells the user. Findings 2 & 3 come out as soon as finding 1 is corrected, so the three go together. Finding 4 is the README saying more than the records do, in one place by a correction promised for this version, & HOLD-0006 held v4.4.8 on the same bullet. HOLD-0008 says exactly what releases each, by correction, or by concession, which is the Owner's alone.

Findings 5 to 8 are minor, & none blocks: none is a defect in what v4.4.9 does to a user's file. 5 & 7 are the product team's to correct, & 6 & 8 have their records.

The tag waits for HOLD-0008's release & the Owner's acceptance in the release pull request. A correction gives a new tree, which its re-inspection names, & TR-HRConvert2's entries take the commit that is pushed.

## Re-inspection, 2026-12-23: the new final

**Result:** HOLD, on re-inspection of the new final

HOLD-0008's four grounds are corrected, & the check that holds each was seen to fail on the held final. Every gate & suite gives the Evidence's result. **One command in the upgrade note holds it.** The note tells an administrator to build ImageMagick again to close 13 published advisories, & on a server that was upgraded its command builds the old version again: [NCR-0067](../NCR/NCR-0067.md), finding 9. One line corrects it, or the Owner may let it go by a concession written into the hold.

- **Inspector:** Claude Opus 5.6 at maximum effort, as the Owner stated in the hand-off, in a fresh chat that built nothing & did not make the first inspection. Its context was carried on by a summary when it filled. It did the work itself, with no subagent.
- **Built by,** as the notes say: Claude Opus 5.5 to candidate 6 & the start of 7, & Claude Opus 5.6 from there, in one HRConvert2 chat. The approvals are the dependency approval chat's, Claude Opus 5.6. Each at maximum effort.
- **Scope:** what changed from `e0945d6`, by the steps of WI-003 it touches. The first inspection's numbers stand for every file that is the same byte for byte. A tag is planned, & the updater & the installer changed, so step 8 was walked again.
- **Received:**
  - The final, `hrconvert2/v4.4.9-final` & `hrconvert2/v4.4.9-c15`, commit `6c102875add828cf13b0bb68a00d10051abf0d84`, git tree `0f0f915666ff1dd513d8c8f80a24d73ba33ef9d0`. `git -c tar.umask=022 archive` of it is SHA-256 `1cf7087377d4e8c030e2bab09f0e36676335ea653f69c5353ec3a32627326409`: 931 files, 643 mode 644 & 288 mode 755, none group or other writable & none a link.
  - From `e0945d6`: 129 files, 5 of them new & none removed, 7,952 lines in & 2,243 out. One changes its mode alone, `hrconvert2-egress.sh`, & nothing under `.github/` changes. From the base, 208 files, 7 new. The notes' own counts, stage by stage as well.
  - `STATUS.md`, the brief & the plan beside it, & the Quality Manager's prompt, in Town_Archive. The register's entries came as `hrconvert2-v4.4.9-tools-2`, `5e9f88b`, which this pull request carries with `main` merged into it.
  - The Owner's word that the list of open embargoes, given privately, is whole, & that he means to tag v4.4.9.
- **The host:** an Anthropic cloud workspace, Ubuntu 24.04.5, two processors & 8 GiB. Installations ran in systemd containers made from Ubuntu's archive, each with Apache 2.4.58, PHP 8.3.6 & bubblewrap 0.9.0. It could not reach python.org or SourceForge, so CPython 3.14.11 was built from its repository by the release's own steps, & Ubuntu's FFmpeg 6.1.1 stood in for the release's build.
- **The date line.** The CHANGELOG reads `COMMIT 12/22/2026`. Of this tree with that one line changed & nothing else, the git tree is `e6e4c691bf6ad2618f3f736b5b3925e014682f68` for `12/23/2026` & `8bad738c28286a699e5dfe4d631662f688a270cb` for `12/24/2026`. No code, tool or test reads the line, so either would be the tree inspected here. A release that corrects finding 9 has another.

### Where things stand

Read with `git ls-remote` & the REST API at 9:37 & 10:05 PM EST on 12/22, & at 1:37 AM on 12/23, just before the push. HRConvert2's `master` is `12e6fa1`, with v4.4.8 its newest tag. HRProprietary is `fc58f42`, HRCloud3 `32d0d3d`, HRProtect `a1b36f7` & ScanCore `d096c62`. None moved, & neither did a marker of this release's. Purple_Team's `main` did, from `350fd05` to `0ac195e`: canon v5.1.7's re-inspection, a PASS, & HRCloud3 v1.1.6's, a HOLD. Neither asks anything of this release.

### HOLD-0008's four grounds

Each was asked over HTTP, with scans of the Inspector's own, a word & a number on every page. *Clean* is an Ubuntu 24.04.5 with what the release's own setup installs for Images & OCR & nothing more, & the ImageMagick its script builds. The held final ran on a host of the same kind.

| Asked for | The new final, clean, 7.1.2-38 | The new final, 7.1.2-36 | Held, 7.1.2-36 | Held, 7.1.2-38 |
| :--- | :--- | :--- | :--- | :--- |
| **1.** Scans of 3 & of 11 pages, automatic & advanced | Every page, in order | The same | Page 1 | Every page |
| **1.** PDFs of 3 pages to tif, tiff, gif, webp & ico | 3 pictures each | The same | 1 each | 3 each |
| **2.** Two scans in one request, as long as each other, the shorter first & the longer first, by both methods | Each its own pages, once | The same | Page 1 of each | Fails all six |
| **3.** A second PDF of the name, with fewer pages & with more, by both methods | Its own pages alone | The same | Page 1 | Fails all four |
| T-HRCONVERT2-010's Part 4 | 37 of 37 | 37 of 37 | 34 of 37 fail | Not run to its end, its checks of grounds 2 & 3 among those that fail |

- **The check of ground 1** is that Part 4, which hands the installed ImageMagick real PDFs through both pipelines. **A suite holds grounds 2 & 3,** T-HRCONVERT2-022, & fails 59 of its 126 checks on the held final's lines.
- **What is built is what is approved.** The script, the manifest, the approvals, INSTALLATION_INSTRUCTIONS, ERROR_DESCRIPTIONS & DEVELOPMENT_NOTES name 7.1.2-38 at `66f4398`, & 7.1.2-36 for what came before, alike. The script's SHA-256 is the one ImageMagick's approval 2 holds.
- **Ghostscript.** The documented install brings it. Taken away, `-v` says FAILED, a scan & a picture of a PDF are refused with 15017 & 8006, & `--setup --install-depends --subsystem=Images` puts it back.
- **4. The README's bullet** is headed *A supply chain you can check*, & says that each dependency has a record "which says whether it has been audited and approved yet". 88 of the 143 sections are approved & 55 are not audited, as the records say.

### Gates & suites

Each by its registered command, on the final's tree.

| Gate | Result | Match |
| :--- | :--- | :---: |
| T-HRPROPRIETARY-001 & 002, both code checkers | Every check passed, 172 & 174 PHP files | ✓ |
| T-HRPROPRIETARY-003, the doc checker | Every check passed, 74 text & 11 markdown documents | ✓ |
| T-HRPROPRIETARY-004, the message checker | Every check passed. 792 warnings & 454 errors, 800 documented | ✓ |
| T-HRPROPRIETARY-005 `--check` | 143 findings, 88 `OFFPOLICY` & 55 `UNAUDITED` | ✓ |
| `TOOLS/approval_check.py HRConvert2 <tree>` | 88 OK, 0 BEHIND, 0 OUTSIDE, 55 OPEN & 0 FAIL. `--fill` changes no file | ✓ |

**Every suite passes, 26 of 26, each count the Evidence's:** test_approvals 102, test_contract 34, test_depends 97, test_encryption 94, test_events 440, test_events_engine 17, test_events_load 27, test_fallback 56, test_folders 69 & 77 where Ubuntu's Apache is in its place, test_gate 149, test_identity 50, test_install 72, test_kernel 197, test_kernel_without_engine 11, test_limits 31, test_outputs 126, test_pages 54, test_schedule 201, test_session_files 198, test_storage 237, test_update 20 & test_userkeys 85, & HRConvert2's own four. test_fallback's 5.5, which measures a time, failed once while two builds ran beside it, & passed three times on an idle machine.

**On the held final's tree** test_session_files fails 123, test_outputs 59, test_folders 46 of 77, test_update 13 & test_kernel 9, as the Evidence says.

**T-HRCONVERT2-010, whole,** with every subsystem but E-Books installed, on 7.1.2-38: 115 of 115, with 3.22 & 3.23 skipped because NumPy is there. LibreOffice, XeLaTeX & Assimp each did one plain conversion more, read back & right: a text to pdf & docx, a list to xlsx, a tex to pdf, & an obj to dae, stl & glb.

**The egress test, T-HRCONVERT2-005, passes from the tree as released,** for the first time: `EGRESS FILTER PROVED ON THIS HOST`, exit `0`. F06 was caught. [NCR-0011](../NCR/NCR-0011.md).

### Planted faults, & calibration under SOP-007

- **The 83 new since the held final,** F58 to F140: 74 in copies of the tree & 9 in an installation, each caught by the tool it names, & passed again. So were the 21 older ones of the tree, & F06. The other 35 are the first inspection's, & were not repeated.
- **Sixteen of the Inspector's own.** Fourteen were caught. The two that were not are of things their suites do not measure, & are *Limits* of T-HRCONVERT2-020 & 024 now.

| Tool | Blob | Passed | Failed on | Passed again |
| :--- | :--- | :--- | :--- | :--- |
| T-HRCONVERT2-005 | `4bf22c4` | Proved | F06. The filter without its execute bit, as the held final has it; & the pinned address refused too | Proved |
| T-HRCONVERT2-009 | `eb242ad` | 26 of 26 | F05 & the 90 others that name it. test_folders run in the wrong runner; & a suite that failed a check & exited `0` | Yes |
| T-HRCONVERT2-010 | `ac6302e` | 115 | F65, F78, F97, F106, F108, F119, F126, F135 & F136, each its named check. A scan's pages handed over last first, 4.1; a boot file not told where the image begins, 5.1; & a render run as another account, 6.5 | Each part |
| T-HRCONVERT2-014 | `c6aabfd` | 105 faults caught | A copy with one text spoiled, `REFUSED`, & one fault that changes nothing, `MISSED`, exit `1` | Yes |
| T-HRCONVERT2-017 | `168ff3b` | 197 | Its 3 declared, F49, F138 & F140, & a rule of the kernel's new function taken out: 196 of 197 | 197 |
| T-HRCONVERT2-020 | `1ee1256` | 31 | A sandbox taken for built by any answer that reads as true, 30 of 31; & OCR not saying that it was refused one, 30 of 31 | 31 |
| T-HRCONVERT2-022 | `f8b138d` | 126 | Its 32 declared, & a scan's pages put together last first, 110 of 126 | 126 |
| T-HRCONVERT2-023 | `8a0887a` | 198 | Its 43 declared, & one rule it holds taken out: 195 of 198 | 198 |
| T-HRCONVERT2-024 | `db7dce5` | 94 | An encrypted file's last chunk sealed as any other: 89 of 94 | 94 |
| T-HRCONVERT2-025 | `7c65735` | 440 | The kernel's new function refusing every file it wrote whole: stopped, exit `4` | 440 |

**All ten are CALIBRATED on 2026-12-23, & expire 2028-01-01.** 013, 018, 019 & 021 are the blobs the first inspection calibrated. 006 & 008 were not run. The Docker image has still not been seen built. The release's own pull request builds it.

### Traceability, drift & embargo

- **Every file is accounted for.** Each of the 129 traces to the CHANGELOG's entry, by its name, its pipeline or its words, & every line of the entry matches a change.
- **Stamps & pins** are the notes' table, held to what each file declares: 17 pipelines, 2 shared modules & 52 language packs, the core, the contract & the interfaces at v4.4.9; & the kernel, the Engine, its cores & managers as the reconciliation file says. `build-imagemagick-v7.sh` keeps v4.3.0, because its approval holds it by its bytes. That is an exception to SOP-005's rule 2 & the Owner's call.
- **Drift.** `TOOLS/drift_check.py`, as the first inspection ran it: 0 failures, 31 OK & 3 declared UNRECON lines, its result exactly.
- **Embargo read.** Against the Owner's list, given privately: `STATUS.md`, the CHANGELOG's entry, every line the round adds, `hrconvert2-v4.4.9-tools-2`, & what this pull request adds, by their meaning & not by a search for names. The Inspector's reading is in Town_Archive, `NOTES/HRConvert2/v4.4.9/INSPECTION_PRIVATE.md`. This note names no open embargo, & does not say how many there are.

### Diff read

Canon's `CODING_CONVENTIONS.txt` was read in full first. **Every line of the 129 files' diffs was read,** stage by stage, the converters' pipelines closest, & OCR's, Image's & the shared modules whole. No defect was found by reading.

- **The Engine's & the kernel's 28 changed functions** were held to canon v5.1.7's final, `c86ccaa`, token by token with comments & stamps aside. 27 are canon's. `sandboxCommand()` differs by one line, for a sandbox that root builds, as before this round.
- **The freeze's stage** moved nothing but stamps, pins & the two documents that name them, by a check of the Inspector's own.
- **test_folders, test_update & the tests' library** are canon's final's byte for byte.

### Open items

A dated note is on each record named.

| Record | Here |
| :--- | :--- |
| [NCR-0046](../NCR/NCR-0046.md), [NCR-0047](../NCR/NCR-0047.md) & [NCR-0051](../NCR/NCR-0051.md) | Met, grounds 1 & 3 |
| [NCR-0029](../NCR/NCR-0029.md) | Met, ground 4 |
| [NCR-0048](../NCR/NCR-0048.md) | This version carries what its open records promised for it. Closing it is the Quality Manager's |
| [NCR-0043](../NCR/NCR-0043.md) | Met in v4.4.9's own `-u`. An update to v4.4.9 is still v4.4.8's, finding 10 |
| [NCR-0062](../NCR/NCR-0062.md), corrections 1 & 2 | Met. Images were started in QEMU 8.2.2: both kinds for BIOS from a CD & the hybrid from a USB disk & a hard disk; & by UEFI firmware, `iso_gpt-boot-x86-64` from a CD & `iso_gpt-boot` from a CD & a USB disk, with a GRUB the archive brought. Without one the four for UEFI are refused, 13110. v4.4.8's, made of the same archives, say `Could not read from CDROM` & `No bootable device` |
| [NCR-0063](../NCR/NCR-0063.md) | Met. T-HRCONVERT2-010's Part 6 looks inside that sandbox, & fails with the host's lines put back |
| [NCR-0011](../NCR/NCR-0011.md) | Met, & the test is calibrated |

**The first inspection's findings:** 1 to 4 are the hold's grounds, corrected, & 5 is corrected. 7's two headers are in the notes' table now. 6 & 8 have their records.

### Step 8, the upgrade

v4.4.8 is the newest tag & the previous version, so one route covers both orders. It was installed from its clone, with 7.1.2-36, its listener on, three accounts, one of them disabled, a user's files & a visitor's. Nine settings were changed: two plain values, three with a comment after them, three arrays written over several lines & one on one line. One setting more was the administrator's own. The registered route is T-HRCONVERT2-011's. The other two are by hand & by a stand-in for curl that answers as GitHub does, & are readings.

| Route | What came of it |
| :--- | :--- |
| **The drop in,** T-HRCONVERT2-011 | Part 1, 7 of 7 with a drop in of the 206 files whose bytes changed. Part 2, 8 of 8. Every setting, account & file kept |
| **By hand,** as the v4.4.9 note says | Until `--config --repair` every command stops with 28000 & names the setting. Then every setting, account & file was kept, `-v` exits `0`, & the installation is the release's tree but for `config.php`. NumPy & Ghostscript, taken away, came back by the note's two commands. **The note's command for ImageMagick built 7.1.2-36 again,** finding 9. With the installation's own script it was 7.1.2-38, & T-HRCONVERT2-010 passed 108 of 108, with accounts on & no 3D Models there. Every suite passes from the upgraded tree |
| **v4.4.8's own `-u`,** on `'latest'` | `Updated to v4.4.9.`, exit `0`. Accounts & files kept, & the tree is the release's. Six settings went back to the default, one more was dropped, & nothing said so, finding 10 |
| **v4.4.9's own `-u`,** run next on the first route's installation | It kept the values with a comment after them, & named each array it put back & the setting it dropped |

### Claim clearances, step 9

- **[CLR-0001](../CLEARANCES/CLR-0001.md) is re-confirmed.** `config.php`'s two settings are as its evidence says, the same 13 sandbox profiles refuse to run without one, & every program a changed pipeline hands a user's file to, PDFInfo & Ghostscript among them, runs in the sandbox. README lines 40, 169 & 221, which speak of it, did not change.
- **[CLR-0002](../CLEARANCES/CLR-0002.md) is re-confirmed.** Nothing the 129 files add uses a cookie, a browser's storage, a database or another host.
- **The README's line on bootable images** says what was started above. **INSTALLATION_INSTRUCTIONS** says nothing either clearance bars.

### Findings

Numbered on from the first inspection's.

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 9 | **The upgrade note's command builds the old ImageMagick again.** INSTALLATION_INSTRUCTIONS line 425 runs the script in `/opt/HRConvert2`, the clone the server was installed from, & no upgrade moves it. As printed, on a server upgraded from v4.4.8, it built 7.1.2-36 & said the installation was complete. The note gives it to close 13 published advisories. New in this final. [NCR-0067](../NCR/NCR-0067.md) | Major | Yes, HOLD-0008, unless the Owner lets it go by concession |
| 10 | **An update from v4.4.8 by its own `-u` still puts back or drops what NCR-0043 names, & says nothing,** because v4.4.8 runs it. No document of v4.4.9 tells whoever updates to compare `config.php` with the one in `Last-Installed-Version`. The same as REL-HRProprietary-v5.1.7 finding 13. [NCR-0043](../NCR/NCR-0043.md)'s note | Minor | No |
| 11 | **A model asked for in one of six formats Blender cannot write goes to its pipeline first,** is refused with 9104, & is then made by the Model pipeline. The user is given the right file, & the log an error. v4.4.8 does the same. [NCR-0068](../NCR/NCR-0068.md) | Minor | No |

10 & 11 are older than this round, & are for a later version.

### Decision

**HOLD,** by [HOLD-0008](../HOLDS/HOLD-0008.md), for finding 9.

The new final is the commit, the tree & the files its notes name. It answers the hold's four grounds as the hold words them, its numbers are the Evidence's, its ten tools are calibrated, & an installation of v4.4.8 becomes it with its settings, accounts & data.

Finding 9 is in what this final adds, & it is the kind of fault HOLD-0006 held v4.4.8 on: a document that misleads, Major by SOP-003. It is the one instruction that moves the servers there are today to the ImageMagick this release approves, & followed as printed it does not. v4.4.9 loses no conversion by it, & leaves a server no worse than v4.4.8 did. So there is a case for releasing it as it is & giving the right command in what the release tells its users. That case is the Owner's to weigh.

If it is corrected, what is to be inspected again is that one document: the tree's diff, the documents' checker, the embargo read of the lines, & the command run once, as printed, on a server that was upgraded. The rest of this record stands for every file that is the same byte for byte.

## Re-inspection, 2026-12-23: NCR-0067's correction

**Result:** HOLD, on re-inspection of NCR-0067's correction

NCR-0067 is corrected, & nothing else changed. The note's command, run as the installed document prints it on a server upgraded from v4.4.8, built ImageMagick 7.1.2-38. **Another step of the same note holds it.** `--config --repair`, which the note has whoever upgrades by hand run once, can put a setting of the administrator's back to its default. By it, a server set to keep files for good lost one: [NCR-0069](../NCR/NCR-0069.md), finding 12.

Finding 12 is outside what changed & older than this round. The Quality Manager's prompt for this look sends such a finding to a later version, unless it can lose a user's file. This one can. The Owner was told of it at once, & what is done about it is his to decide.

- **Inspector:** the one who wrote the note above, Claude Opus 5.6 at maximum effort, in the same chat. It built none of what answers it. It did the work itself, with no subagent.
- **Scope:** what changed from `6c10287`, as HOLD-0008's note says & the Owner asked for at 1:59 AM EST on 12/23. He said again that the list of open embargoes is whole, & that he means to tag v4.4.9.
- **Received:** the final, `hrconvert2/v4.4.9-final` & `hrconvert2/v4.4.9-c16`, commit `f4fc48d97b90f2e7179353b0b5307bb7755d091b`, git tree `f188aea737495d33cd985dc0b0ac05d4aae949c5`, one commit after `6c10287`. `git -c tar.umask=022 archive` of it is SHA-256 `a3bd8b95541d8d2c38d1d55064315e6248217193b1064858de87bd0e72e7878b`: 931 files, 643 mode 644 & 288 mode 755, as before.
- **Where things stand,** at 2:17 AM: HRConvert2's `master` is `12e6fa1`, with v4.4.8 its newest tag. HRProprietary, HRCloud3, HRProtect & ScanCore are where the note above has them. Purple_Team's `main` is `c98c702`, with HRCloud3's register entries added since #115.
- **The date line** reads `COMMIT 12/23/2026`. With `12/24/2026` there & nothing else changed, the git tree is `11fc9e14a7b71d066308616b84f3cabb94c33fec`, & would be the tree inspected here.

### The five steps

| Step | Result |
| :--- | :--- |
| **1. The difference** from `6c10287` | 2 files, 9 lines in & 8 out: the CHANGELOG's date line, & in `INSTALLATION_INSTRUCTIONS.txt` three commands & the words before them. Lines 318, 337 & 426 name the script in `/DATA/HRConvert2/Application/Documentation/Build`. Every other file is the same byte for byte, with its name & mode |
| **2. The documents' checker,** T-HRPROPRIETARY-003 | Every check passed, 74 text & 11 markdown documents |
| **3. Embargo read** of the changed lines & the commit's message | Against the Owner's list, given privately, by their meaning. None speaks of anything on it |
| **4. Line 426, run once as printed** | On a server installed from the v4.4.8 clone & upgraded by hand, by an administrator's account with `sudo`, with the line taken out of the document the upgrade had installed. Exit `0` in 145 seconds. `magick -version` said 7.1.2-36 before & 7.1.2-38 after, at the commit its approval names. The installation's folder was the same afterwards, name for name & byte for byte |
| **5. The two older commands** | Both scripts are there, & are the release's byte for byte. `ffmpeg-build.sh` finds the script it needs beside itself, & builds in `/var/tmp`, by reading. They were not run |

`/opt/HRConvert2` is still named where the guide speaks of a new installation, lines 36 to 182, & in the README's two commands for one. No document has an upgraded server run a script from it.

No suite, gate, browser or planted fault was run again, & no tool was calibrated, because no file they read has changed.

### Finding 12, & a correction to the note above

**The note above says that by hand "every setting, account & file was kept".** That was so of that server. It is not so of the repair. Three of its settings had a comment behind the value, & the repair added four settings there, where one was new: the three others were the settings after those three. The Inspector compared the values PHP loads. The three were at their defaults, so nothing differed, & the four additions were not looked at.

They were looked at this time, & tried where they matter: NCR-0069 has the servers, what each was set to & what became of it. The code is the same in v4.4.8, whose administrators meet it too when they run the repair. v4.4.9 has every administrator who upgrades by hand run it.

### Findings

| # | Finding | Severity | Blocks release |
| :---: | :--- | :--- | :---: |
| 9 | [NCR-0067](../NCR/NCR-0067.md), from the note above. Corrected | Major | No longer |
| 12 | **The configuration repair puts the setting after a commented one back to its default,** & says that no existing value is changed. A file set to be kept was lost by it, & a server closed to strangers let one in. Older than this round. [NCR-0069](../NCR/NCR-0069.md) | Major | Yes, HOLD-0008, unless the Owner lets it go by concession |

### Decision

**HOLD,** by [HOLD-0008](../HOLDS/HOLD-0008.md), for finding 12 alone.

WI-003 asks that an upgrade keep an installation's data & settings, & by this step it may not. It takes a comment behind a value & a changed setting after it, so few servers will meet it, & the repair shows the names of what it adds. But a file can be gone before anybody compares the two, & the step is one the release's own note asks for.

**One sentence in that note would answer it for v4.4.9,** & was seen to work: move such a comment to a line of its own before the repair. If that is the correction, what is inspected again is the changed lines alone. The rest of this record stands.

## Pushed, 2026-12-23

Recorded by the Quality Manager. Release pull request: HRConvert2 [#189](https://github.com/zelon88/HRConvert2/pull/189), commit `948c1e993699786729b24bf60958fc9314bf94a5`, tree `f188aea737495d33cd985dc0b0ac05d4aae949c5`, the tree inspected last. The Owner merged it at 3:32 AM EST as `61c7304`, whose tree is the same. It goes out by his concession in [HOLD-0008](../HOLDS/HOLD-0008.md), with [NCR-0069](../NCR/NCR-0069.md) open.

**T-HRCONVERT2-006, which no inspection could run, ran on #189 & passed on both architectures.** Its output was read, & the image for amd64 had no FFMPEG. That is no fault of v4.4.9's, which does not change what builds it, & v4.4.8's pull request had the same: [NCR-0071](../NCR/NCR-0071.md). But for that, each image reports what v4.4.8's published one does, & Ghostscript & PDFInfo beside it.

**Tagged.** Recorded by the Quality Manager, 2026-12-23. The Owner tagged `61c7304` as v4.4.9 & published it at 4:26 AM EST, with the notes that open with NCR-0069's steps. The tag's own build was read: FFMPEG is in both images. Docker Hub had `v4.4.9` for linux/amd64 & linux/arm64 by 4:35.
