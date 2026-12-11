# ASP-0012 Stakeholders with a veto, chosen by election

**ID:** ASP-0012
**Status:** IDEA
**Product:** All
**Answers:** R-008, QM-001 section 7
**Discussion:** MN-0004

## As conceived

The Owner, 2026-12-11: *"Maybe stakeholders have veto power with an election."*

A group of stakeholders, chosen by election, could veto a change to the quality policy, as a third key beside the Owner & the Quality Manager.

## Questions before it is SHAPED

- **Who are the stakeholders,** & who votes? Users, sponsors, field testers & contributors are different groups, & today none is defined.
- **What can they veto?** Changes to the quality policy only, or releases & disclosure timing too. A veto on disclosure timing would slow a security fix.
- **Terms, quorum & ties.** How long a seat lasts, how many must vote, & what stands when a vote fails. The current text should stand, as with the two keys.
- **Capture.** How an election stays fair when the electorate is small, & how a seat is lost.
- **When it starts.** With one maintainer, an electorate may not exist yet. A trigger, such as a number of regular contributors or a sponsor's request, may be better than a date.
- **How it relates to R-008.** A stakeholder group could also name who makes the Owner's decisions when he cannot.

## The Owner's answers, 2026-12-11

- **Who holds a stake today:** the Owner, wholly. The designated successor is a successor, not a stakeholder.
- **How to become one:** by offer to the Owner. Accepting money or terms is the Owner's alone, under QM-001 section 7.
- **The Quality Manager's chair** may become elected rather than appointed. The Owner holds both keys for now, & by design will not keep holding them as the project grows.
- **A share for the community** would be considered on sudden, large growth, such as 15,000 to 30,000 stars.

## Purple Team note

- **A veto only blocks.** Under the two keys, a disagreement leaves the current text standing, so a stakeholder with a veto can stop a change but never force one. That makes a stake safe to sell: a buyer can block the quality policy being weakened, but cannot buy the power to weaken it. A stake should never carry a say over disclosure timing or concessions, which protect users release by release.
- **Stars are a weak trigger on their own.** They can be bought, & Town_Crier's charter forbids buying them. Pair them with a signal that is harder to fake, such as regular outside contributors or sponsors.
- **What a stake is** needs defining before one is sold. The code is GPLv3, so a stake is a seat in governance, a share of income, or both, & not ownership of the code as users receive it. That is a legal question, for the Owner's counsel.
