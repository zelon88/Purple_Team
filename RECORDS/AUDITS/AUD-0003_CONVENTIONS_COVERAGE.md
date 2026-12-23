# AUD-0003 Coding conventions coverage

**ID:** AUD-0003
**Status:** CLOSED
**Date:** 2026-12-08
**Auditor:** Purple Team
**Scope:** The 22 numbered conventions & the headline rules of the detailed standards in canon's `Documentation/CODING_CONVENTIONS.txt` (HRProprietary `main`), against the checks in `hrconvert2-check.py`, `hrconvert2-check.sh`, `hrconvert2-doccheck.py`, `hrconvert2-messages-cli.php` & the suites in `Documentation/Build/Tests`.

## Question

For each rule: which check fails when it is broken? A rule with no such check is enforced by attention, & ABOUT_QUALITY_CONTROL.txt already records what that costs: "Convention five had been enforced by attention alone," until a check found one hundred & twenty violations the day it existed.

## Key

| Mark | Meaning |
| :--- | :--- |
| **E** | Enforced. A named check fails when the rule is broken. |
| **P** | Partial. A check covers part of the rule, or runs only in a chat session & not from the repository. |
| **N** | None. The rule could be checked & is not. |
| **J** | Judgment. The rule asks for judgment by design. A reviewer, not a checker, holds it. |

## The 22 conventions

| # | Rule, in short | Mark | Enforced by | Note |
| :---: | :--- | :---: | :--- | :--- |
| 1 | UI pages hold no core logic | N | | A heuristic is possible: a UI file calls no core function except the ones its GUI contract hands it. |
| 2 | The core holds no UI | N | | A heuristic is possible: no HTML literal in a core file. |
| 3 | Only uppercase-first names are global | P | `undefined`, `globals`, `static` | Nothing fails a lowercase name in a `global` statement. Cheap to add. |
| 4 | Lowercase locals stay in their function | E | `undefined`, `locals` | Python checker only. |
| 5 | Every local purged, one argument each | E | `locals`, `purge`, `return` | Python only. "Never collect targets into an array" is not checked. |
| 6 | Prefer `redeclare()`; track scope | J | | The rule says so. |
| 7 | Functions first, never nested in logic | N | | `frame` skips functions it cannot place. `describeEnvironment()` in environmentCore.php is defined inside an `if`, deliberately & with no written exemption. |
| 8 | A function over ~35 lines returns a sanity check | N | | Length is countable. Whether the extra return is a sanity check is not. A length report would at least list candidates. |
| 9 | A returned check is consumed | P | `pairs` | A pair is never assigned whole. Whether it is then validated is judgment, as the rule says. |
| 10 | A failed sanity check that alters behaviour is logged | J | | |
| 11 | Every code change is in CHANGELOG.txt | N | | Checkable at commit time: a commit that touches code & not the changelog fails. |
| 12 | Comments are complete sentences | E | `sentence` | Python only. |
| 13 | Every function has a preface | E | `frame`, `sentence` | `frame` checks the preface is there; `sentence` checks it reads as one. Neither checks it describes the function. |
| 14 | No generic parameter names | E | `name` | Python only. |
| 15 | Batch, test & push only complete code | P | The suites | Nothing stops an untested push. Process, not code. |
| 16 | No HTML, JS or PHP errors in a pushed build | P | PHP: `syntax`. HTML & JS: chat-session browser runs | vnu & headless Chrome runs are reported in status documents but are **not in any repository's suites**, so no one can repeat them from the repository. |
| 17 | Every warning & error is documented | E | `errno`, `messages-cli` | |
| 18 | No cookies, databases, third party connections or analytics | N | | A survey on 2026-12-08 found no `setcookie`, PDO, mysqli or sqlite in canon. That is true today by attention. |
| 19 | No all-capitals comment line | E | `caps` | |
| 20 | A pattern repeated more than twice becomes a function | J | | |
| 21 | `sanitize()` every input; `sanitizePath()` every path | N | | Checkable: every read of `$_GET`, `$_POST`, `$_REQUEST`, `$_FILES` or an argument vector passes through one of the two. |
| 22 | No dependency command runs unsandboxed | N | | **The highest-value gap.** See below. |

**Totals:** 7 enforced, 4 partial, 8 checkable & unchecked, 3 judgment.

## Detailed standards, headline rules

| Rule | Mark | Enforced by |
| :--- | :---: | :--- |
| Early boot order; nothing used before it loads | E | `order` |
| A guarded file refuses direct loading | E | `guard` |
| The Engine never calls application code; the kernel calls only itself | E | `contract`, `kernel` |
| An owner changes only through `changeOwnerWithoutFollowing()` | E | `owner` |
| Version pins match the files they point at | E | `pins` |
| One exit per function | E | `exit` |
| Every shell argument through `escapeshellarg()`, no exceptions | N | |
| A converter runs through `runPipelineCommand()` | N | |
| `quickDie()` is the only halt | N | Canon has three CLI `exit()` calls in the kernel & Engine that set a process status. Each reads as deliberate & commented. Nothing tells a deliberate one from a stray one. |
| Do not guard a log call on `$LogFile` | N | |
| Language packs are UTF-8 with no BOM | N | None found today. One line of Python would hold it. |
| Never repeat a closing tag `footer.php` supplies | P | vnu would report it, but see convention 16. |
| Compare versions numerically, strip a leading `v` | N | |
| Fall back before erroring; endonyms in language selectors | J | |

## Convention 22 in detail

Canon has 136 calls to `exec`, `shell_exec`, `system`, `passthru`, `proc_open` or `popen` under `Resources`. Eight pipeline call sites were traced by hand: seven run a command built by `sandboxCommand()`, & the eighth, OpenSCAD, builds its own bubblewrap sandbox & carries the exception comment the convention requires. **No violation was found.** But the rule that guards the security boundary is held by hand across 136 sites, & a new pipeline is one forgotten wrapper from running a hostile-file parser with the network up.

A check is practical: for each such call, the command variable must be assigned from `sandboxCommand()` or `runPipelineCommand()` in the same function, or a comment within the few lines above must say why not. It would be negative-tested by planting an unwrapped `exec()` in a test copy of a pipeline.

## Findings raised

None. No rule was found broken. The gaps are proposals, not nonconformances: ASP-0008, ASP-0009 & ASP-0010.

NCR-0006 is extended: the Project's copy of the conventions also lacks convention 21's `sanitizePath()` sentence & the later detailed standards, such as `quickDie()` as the only halt.

## Recommended order

1. **Convention 22 check.** The boundary rule. ASP-0008.
2. **Conventions 18 & 21, & `escapeshellarg()`.** Same check family, same file walk. ASP-0008.
3. **Browser & HTML validation in the repository's suites**, so convention 16 can be repeated by anyone. ASP-0009.
4. **Changelog-at-commit check** for convention 11. ASP-0010.
5. **Small ones:** lowercase `global`, BOM, numeric version compare. Each one is a few lines.

2026-12-23, recorded by the Quality Manager. **Convention 22 has a check** from HRProprietary v5.1.7: `engine-check.py` & `engine-check.sh` report a dependency command run outside the sandbox. [WO-0001](../../WORK_ORDERS/WO-0001_CONVENTION_22_CHECK.md). Conventions 18 & 21 still have none, [ASP-0008](../../ASPIRATIONS/ASP-0008_BOUNDARY_RULE_CHECKS.md).
