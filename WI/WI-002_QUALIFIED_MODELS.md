# WI-002 Qualified Models & Effort

**ID:** WI-002
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-11, approved by the Owner

In manufacturing, a special process such as welding or heat treatment is done only by a qualified operator, because the result cannot be fully inspected afterwards. Code written by a model is the same: no test proves the absence of a subtle regression. So the operator is qualified.

## Rules

| Work | Qualified | Effort |
| :--- | :--- | :--- |
| All products, by default | Claude Opus 5.5 or greater | Maximum |
| ScanCore & HRProtect: their code, & the records their product chats write | Claude Fable 5.2 or greater, only | Maximum |
| Dependency approval audits, for every product | Claude Opus 5.5 or greater | Maximum |
| Claim clearances, for every product | Claude Opus 5.5 or greater | Maximum |
| Plumbing, in every repository | Claude Opus 5.5 or greater | Maximum |
| Town_Hall, the Owner's Clerk | Claude Opus 5.5 or greater | Maximum |
| Town_Crier, marketing | Claude Sonnet, the latest | Extra |

- **Plumbing** is the repository machinery that is the same in every repository & runs no product code, such as `.github/SECURITY.md` & the release gate workflow. The Purple Team owns it, because the gate judges the product teams, & keeps the template for each piece in Purple_Team. A product team may propose a change to it, by an NCR or a pull request to Purple_Team, & does not edit its own copy. Plumbing in ScanCore & HRProtect is not their code, so Fable is not needed for it.
- **A dependency approval audit** researches third-party software & writes approval sections, which the Owner approves one by one. It may read any product's code, ScanCore's & HRProtect's included, to see how a dependency is used, & changes none of it. A defect it finds in ScanCore or HRProtect is written up for their Fable chat.
- **A claim clearance** checks a public claim against a product's code & documents, & writes a `CLR-` record. It may read ScanCore's & HRProtect's, & changes none of them. A defect it finds there is written up for their Fable chat.
- **Town_Crier** writes no code & ships nothing. Every security or privacy claim it publishes is cleared word for word by a CLR record, so its model is the Owner's choice of cost.

- **Canon may extract the Engine from a Fable product.** For any other product, the product chat extracts its own reconciliation kit for Canon. For HRProtect, because Fable costs substantially more quota, the order is reversed: the Owner gives the Canon chat the complete HRProtect drop-in install, & Canon extracts the Engine from it.
  - Canon reads the whole tree but changes **only Engine files**. HRProtect's own code & the bundled ScanCore are out of bounds, as ScanCore's source always is to Canon.
  - A defect Canon spots outside the Engine is written up for the HRProtect chat, not fixed in place.
  - HRProtect's `ENGINE_RECONCILIATION_HRPROTECT.txt` still carries the Fable chat's intent, & Canon reads it first. Without it, Canon sees what changed but not why.
  - The canon Engine goes back into HRProtect through the HRProtect chat, on Fable.
- **The builder & the Inspector move to a new model together.** Once a product is inspected on a newer model, its building chat moves to that model at its next clean break. The Inspector is never the older of the two ([MN-0011](../MEETINGS/MN-0011.md)).
- **A building chat changes model only at a clean break:** between versions, or where a hold has reopened one. Anywhere else a change can cost context. It changes in place, which keeps the chat's history, or in a new session that starts from the last status notes & reconciliation file. Either way it reads its status notes again first, & checks what the older model built instead of trusting it. The Evidence says which candidates each model built.
- **After a change of model, set the effort to maximum before the first message.** The app can start a newly chosen model at its default, & the default for Opus 5.5 & Opus 5.6 is medium.
- **Automatic model switching stays off.** Left on, a request a safeguard flags is answered by an older model, & the session stays on that model until someone changes it back. A cybersecurity flag on Fable 5.2, Opus 5.5 or Opus 5.6 goes to Opus 4.8, which no row above qualifies. What a session reads can raise a flag, not only what is typed. Turned off, the session stops & waits for the Owner. If no qualified model can answer, the work pauses, as *Contingency* says. It is turned off in each place a session runs:
  - **The Claude app:** Settings > Capabilities, *Switch models when a message is flagged*.
  - **Claude Code:** the same name in `/config`, set to *Ask each time*, or `"switchModelsOnFlag": false` in its settings file.
  - **A script on the Agent SDK:** the script passes that setting itself, & prints any switch it is told of. A session on an API key does not take the app's setting.
- **Less than maximum effort** only for a task scoped tightly by a supervisor who knows the code, & never across files the supervisor has not scoped.

## Why

From the Owner's observation across Diablo 2 & Diablo 3: less effort, or a lesser model, has shown lost context, poor documentation, regressions & bugs, & tokens lost to rollback.

## Gathering the evidence

The rule rests on observation, not data. That is an honest place to start, & cheap to improve. Every version's Evidence section records the model, the effort & the number of sessions. Every NCR records the version the defect came from. After a few months, an audit can compare escapes per version against model & effort, & either confirm the rule or refine it.

The first figures, of 2026-12-22. Each session ran at maximum effort, as the records state it, but the first inspection of HRProprietary v5.1.2, at medium ([NCR-0008](../RECORDS/NCR/NCR-0008.md)).

| Built on | Inspected on | Releases | Passed their first inspection |
| :--- | :--- | :---: | :---: |
| Opus 5.5 | Opus 5.5 | 13 | 9 |
| Opus 5.5 | Opus 5.6 | 3 | 0 |
| Fable 5.2 | Fable 5.2 | 1 | 1 |

## Contingency

If a qualified model is unavailable, the work it is qualified for pauses. It does not move to an unqualified model. Access can be withdrawn without warning: Fable & Mythos were suspended from June 12th to July 1st 2026. Plan ScanCore & HRProtect work with that in mind, & keep their status notes current enough that a pause costs nothing but time.

2026-12-12, recorded by the Quality Manager. **Plumbing, Town_Hall & Town_Crier added**, by the Owner's words in the Purple Team chat at 19:56 EST: "Plumbing can be Opus work. The minimum model for plumbing is Opus 5.5 maximum … Town hall Opus 5.5 maximum. Town crier is sonnet latest on extra." The Owner asked whether the Purple Team owns plumbing, & the Quality Manager answered that it does, for the reason above. The plumbing rule narrows the Fable rule, so under QM-001 section 7 it took both keys: the Owner ruled, & the Quality Manager agreed. HRProtect #7 & #8 & ScanCore #4, plumbing done on Opus before this note, fall within it.

2026-12-18, recorded by the Quality Manager. **Dependency approval audits added**, on the Owner's proposal in the Purple Team chat at 04:34 EST: "I think we can lax the language to allow Opus to do the audit." Fable's rule now covers ScanCore's & HRProtect's code & the records their product chats write. A dependency audit, for any product, is Opus 5.5 or greater at maximum effort, & reads code without changing it. It narrows the Fable rule, so under QM-001 section 7 it took both keys: the Owner proposed it, & the Quality Manager agreed, because the audit's subject is third-party software, its output is approved section by section by the Owner, & Fable keeps every change to the scanner's code. v5.1.4's audit of ScanCore's records on Opus (NCR-0016 item 8) falls within it.

2026-12-18, recorded by the Quality Manager. **Claim clearances added**, by the Owner's word in the Purple Team chat at 13:05 EST, "Opus", answering who clears claims about ScanCore & HRProtect. A clearance, for any product, is Opus 5.5 or greater at maximum effort, & reads code without changing it. It narrows the Fable rule, so it took both keys: the Owner ruled, & the Quality Manager agreed, on the grounds of the dependency audit exception above. [MN-0006](../MEETINGS/MN-0006.md) ruling 3.

2026-12-21, recorded by the Quality Manager. **Effort after a model change, & automatic model switching, added**, on the Quality Manager's proposal & by the Owner's word in the Purple Team chat at 16:46 EST: "Yes, update the docs. I disabled it." Each adds a control, so under QM-001 section 7 it took the Owner's approval alone. The first answers a slip the Owner caught the same day: the app put the Quality Manager's chat at medium effort when he changed its model, & nothing was written before he set it right. An inspection at medium effort was not caught in time on 2026-12-08 ([NCR-0008](../RECORDS/NCR/NCR-0008.md)). The second closes a gap found while Opus 5.6 was checked against this instruction: WI-003 has the Owner state the model an inspection starts on, & nothing said what may happen to it afterwards. [MN-0007](../MEETINGS/MN-0007.md).

2026-12-22, recorded by the Quality Manager. **The builder & the Inspector move together, & a hold is a clean break, added**, in the Purple Team chat. The Quality Manager asked whether to move the three building chats to Opus 5.6 for this round & write the rule here, & the Owner answered at 08:51 EST: "Yes". It relaxes *No model change mid-cycle*, so under QM-001 section 7 it took both keys. The Quality Manager agreed, because that rule's reason, that a change destroys context, is not what happened when this chat changed in place on 2026-12-21, & because a hold leaves what a new start needs: a frozen final, its status notes & one list of what to fix. [MN-0011](../MEETINGS/MN-0011.md).
