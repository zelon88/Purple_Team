# SOP-007 Test & Tool Registration & Calibration

**ID:** SOP-007
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-25, approved by the Owner in his comment on #141. Marked so on 2026-12-23 without his word, as AUD-0007 F4 found.

## Purpose

A measurement is only as good as the instrument that took it. Every test, checker & harness that produces evidence for a release is registered, calibrated before it is relied on, & calibrated again on a schedule. This is ISO 9001 clause 7.1.5, monitoring & measuring resources, applied to code.

## Scope

Anything whose output appears in an Evidence section, a release record or an audit: test suites, static checkers, doc & message checkers, approval tools, install & containment harnesses such as `contained.sh`, probes such as `bisect.sh`, browser & HTML validation runs, & the fixtures they depend on.

## Ownership

- **The product team owns each tool:** its specification & its code. Both stay in the product's repository. Nothing is copied here.
- **Canon owns the shared Engine tools.** A product that carries a canon copy registers nothing for it. `drift_check.py` already shows when its copy differs.
- **The Purple Team owns the register & the calibration.** It inspects each tool for fitness, quality, effectiveness & usefulness, & never takes it over.
- **The Purple Team's own instruments,** this repository's checks & the test cell, are in [`TR-Purple_Team.md`](../REGISTERS/TOOLS/TR-Purple_Team.md) & held to the same rules. Their negative tests are their calibration, & run on every push.

## Registering

A tool is registered by a pull request to this repository that adds or updates its product's register file, [`REGISTERS/TOOLS/TR-<Product>.md`](../REGISTERS/TOOLS), from the [template](../REGISTERS/TOOLS/TEMPLATE.md). One entry per tool. It records where the tool lives, at which commit, what it measures, how to run it, what it needs, & the evidence that it can fail.

Registration must stay cheap. An entry can be short, & a tool can be registered as `PENDING` & used at once.

- **It names everything the tool needs of its host:** each package & PHP extension, & what an account must be let do. ([NCR-0034](../RECORDS/NCR/NCR-0034.md).)

- **With the delivery.** A release's new tools, & every registered tool it changes, are registered by a pull request opened with the delivery, before the inspection. Until the push, each entry names the delivery it was registered on, by its Town_Archive commit & tree or a drop-in's SHA-256, & its blob in it. ([NCR-0019](../RECORDS/NCR/NCR-0019.md) item 1.)
- **At the push.** When the release is merged, its entries take the commit in the same step. The Quality Manager does it, at the merge of the release pull request, for every product, Canon included, unless the product's chat has already opened that pull request. ([NCR-0021](../RECORDS/NCR/NCR-0021.md) item 1.)
- **From a checkout.** An entry's counts & its *Can fail* lines are read from a run on a checkout, or a `git -c tar.umask=022 archive`, of the commit or drop-in it names, not from a workspace tree. (NCR-0019 item 4.)

## Rogue tests

A test that is run but not registered is a rogue test. **Evidence from a rogue test does not count** toward a release. That is the whole rule. It is not a penalty: register the test & its evidence counts again.

## Relinquishing at first article inspection

Every tool a release's Evidence relies on is relinquished to the Inspector at first article inspection, at the commit the release used, & is inspected with the release code it tested. **A `PENDING` tool's evidence counts once it is calibrated, & not before.** The Inspector calibrates it during that inspection. A release cannot pass on evidence from a tool that is not both registered & calibrated by the end of it.

## Calibration

A tool is `CALIBRATED` when an Inspector, under [WI-003](../WI/WI-003_RELEASE_INSPECTION.md) or a dedicated calibration pass, has seen it:

1. pass on a known-good tree;
2. **fail on a planted fault** that it exists to catch, & pass again once the fault is removed;
3. give an output a less capable model can act on.

A tool that has never been seen to fail is not calibrated, however long it has passed.

**A tool that judged nothing has not passed.** Where it cannot run, or finds nothing it could read, it says which & ends with a status of its own, neither a pass nor a failure.

**Browser tools.** A tool driven through a browser names, in its entry, the browser, its build & its mode it was calibrated with. A new major version of that browser needs a new calibration, as an expiry does. A probe of a refusal judges what the browser reports about it, such as a response it blocked, & never how the browser names a frame or a page. (NCR-0019 item 2.)

## Expiry

Every calibration expires on **January 1st**, the same day as dependency approvals & claim clearances, so all three are renewed in one season, November & December. A calibration given on or after November 1st expires on January 1st of the year after next. One given earlier in the year expires on the next January 1st. ([MN-0006](../MEETINGS/MN-0006.md).) Expiries are batched by product, so each product team handles its whole batch in one exchange with the Purple Team. An expired tool is used as `PENDING` until it is calibrated again.

## Status

| Status | Meaning |
| :--- | :--- |
| `PENDING` | Registered, not yet calibrated. Its evidence counts only once it is calibrated. |
| `CALIBRATED` | Seen to pass & to fail as it should. The date & expiry are recorded. |
| `EXPIRED` | Past January 1st. Treated as `PENDING`. |
| `RETIRED` | No longer used. The entry stays, so old evidence can still be traced to the tool that produced it. |

## Upgrades

**The upgrade of every product is measured by one instrument,** the test cell's `inspect.py`, T-PURPLE-010. It walks both routes a user takes: by hand as the documents say, & by `-u`, with a registered stand-in for GitHub, because no tag exists before the push. A product's own upgrade test stands beside it & is registered by its team.
