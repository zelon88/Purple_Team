# AUD-0004 HRConvert2's core, read by hand

**ID:** AUD-0004
**Status:** CLOSED
**Date:** 2026-12-23
**Auditor:** the HRConvert2 chat, Claude Opus 5.6 at maximum effort, in one session
**Scope:** `convertCore.php` of HRConvert2 v4.4.9 as released, `61c7304`, all 3,663 lines, & what its documents & `config.php` say of it. It is the hand inspection of [SOP-006](../../SOP/SOP-006_PLANNING_AND_QUALITY_CYCLE.md) & step 2 of [WI-002](../../WI/WI-002_QUALIFIED_MODELS.md) for a model new to the product.

## Question

Does the core do what its comments, `config.php` & the documents say, for a person who uses it? Each release is inspected for what it changes, so what no release touched had not been asked since before v4.0.0.

## What was read

- **In full, every line & every variable:** `convertCore.php`. Then each comment of `config.php`, `README.md`, `ABOUT_REST_API.txt`, `SECURITY.md` & `SECURITY.txt`, each held to the code.
- **In part:** `INSTALLATION_INSTRUCTIONS.txt`, but for the upgrade notes of v4.2.7 to v4.4.9. The kernel, the Files, Scan, ScanCore, ClamAV & OCR pipelines & the page's scripts, where the core led to them.
- **Not read:** the rest of the Engine, the other pipelines & the pages of the two interfaces.

Each finding was then seen on a server: a clean Ubuntu 24.04 installed as the documents say, or one with every converter. What did not hold up is left out.

## What was found

None is new in v4.4.9. Those that were followed back are in each release looked at to v3.7.0, or to v4.3.1. **Finding 6 was found wider as it was corrected:** NCR-0079 has each type, & three lists of formats that did not hold either.

| | What happens | Record |
| :---: | :--- | :--- |
| 1 | An upload writes over a file of the same name & says nothing | [NCR-0074](../NCR/NCR-0074.md) |
| 2 | A scan of a file that is gone says *No infection detected* | [NCR-0075](../NCR/NCR-0075.md) |
| 3 | A new server starts from a `config.php` that was left behind at v4.4.5 | [NCR-0077](../NCR/NCR-0077.md) |
| 4 | 128 of the 419 time zones PHP offers stop the whole application | [NCR-0076](../NCR/NCR-0076.md) |
| 5 | When the server's day turns, a visitor's files are out of reach | [NCR-0076](../NCR/NCR-0076.md) |
| 6 | A conversion type an administrator turned off is still done for a request that asks for it | [NCR-0079](../NCR/NCR-0079.md) |
| 7 | With URL download turned on, a fetch floods the browser with downloads | [NCR-0078](../NCR/NCR-0078.md) |
| 8 | A scan asked for where user scanning is off is answered as a finished one | [NCR-0075](../NCR/NCR-0075.md) |
| 9 | The logo above the file list loses the session | [NCR-0078](../NCR/NCR-0078.md) |
| 10 | One file that is gone ends a request for several | [NCR-0078](../NCR/NCR-0078.md) |
| 11 | An upload of several files answers for the last one alone | [NCR-0074](../NCR/NCR-0074.md) |
| 12 | A request whose tokens do not verify is served in a session nobody can open | [NCR-0078](../NCR/NCR-0078.md) |
| 13 | A rename pattern is counted in bytes, & the page counts characters | [NCR-0078](../NCR/NCR-0078.md) |
| 14 | An infected file found as it is converted stays in the session | [NCR-0078](../NCR/NCR-0078.md) |
| 15 | The name a result is given by default can lose its middle | [NCR-0078](../NCR/NCR-0078.md) |
| 16 | A language sent as a list breaks the page | [NCR-0078](../NCR/NCR-0078.md) |
| 17 | A broken interface does not fall back to the administrator's own default | [NCR-0078](../NCR/NCR-0078.md) |

**Beside them, 20 lines of `README.md`, `ABOUT_REST_API.txt`, `INSTALLATION_INSTRUCTIONS.txt`, `config.php` & two comments that are not so.** NCR-0077 & NCR-0078 have those that matter, & [CLR-0001](../CLEARANCES/CLR-0001.md) the words cleared for `SECURITY.md`. Six globals were set & never read, & two declarations left out what their pipelines do.

[WO-0022](../../WORK_ORDERS/WO-0022_HRCONVERT2_NEXT.md) & [WO-0024](../../WORK_ORDERS/WO-0024_CANON_AFTER_V518.md), part 1, order the corrections, but for finding 6's, which is in NCR-0079. HRConvert2 v4.5.0 has every one of them, canon's from its v5.2.1.

## What a tool could have caught

| What | Since HRConvert2 v4.5.0 |
| :--- | :--- |
| The shipped `config.php` against the one the Engine writes. Finding 3 & half of the lines that are not so | `hrconvert2-test-config-cli.php` |
| Every input the core acts on is in the list of requests that are answered without a page. Finding 7 | `hrconvert2-test-requests-cli.php`, Part 1 |
| Each type taken out of `--Allowed Conversion Types--` in turn, & a format out of each list, asked for by a request. Finding 6 | The same, Parts 3 & 5 |
| Two uploads of one name, a scan of a file that is gone, a selection with one file missing. Findings 1, 2 & 10 | `hrconvert2-test-e2e.py`, Part 7 |
| Every zone PHP offers, & one session across two days. Findings 4 & 5 | `test_sessions-cli.php`, from canon v5.2.1 |
| A global that is set & never read | **Nothing. A check for `engine-check.py`,** which is canon's |

## An idea, not a defect

A picture cannot be resized or turned & keep its format. [ASP-0015](../../ASPIRATIONS/ASP-0015_RESIZE_AND_KEEP_THE_FORMAT.md).
