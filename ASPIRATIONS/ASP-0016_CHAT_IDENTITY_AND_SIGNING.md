# ASP-0016 Every chat has an identity, & signs what it writes

**ID:** ASP-0016
**Status:** CLOSED
**Product:** Every product, Purple_Team & Town_Archive
**Answers:** [CAPA-0006](../RECORDS/CAPA/CAPA-0006.md) & [NCR-0084](../RECORDS/NCR/NCR-0084.md)

## As conceived

The Owner, at 3:14 PM EST on 12/25/2026, [MN-0021](../MEETINGS/MN-0021.md): "Can you create an aspiration for assigning identifiers to chats? So they cannot be silently upgraded or replaced. Maybe we need a Town Archive chat that basically acts as a keyholder? Maybe we can implement private / public code signing with that chat and issue commit keys to roles and identities. So if someone takes over the repo, but not claude.ai and tries to inject their stuff as QM, it will be noticable. Or if someone tries to replace QM quietly in claude.ai, that will be caught."

He calls the Opus 5.6 Quality Manager QM-0002 in the same message. That is where it begins. One chat was QM-0001 on Opus 5.5 until 12/21, QM-0002 on Opus 5.6 until 12/24, & is QM-0003 on Opus 5.5 since.

**At 3:39 PM he showed where it would bite.** Canon's chat had asked him whether it should tell ScanCore's folder in NCR-0073, which is the Quality Manager's record to write. It asked, & wrote nothing. He said: "under our proposed key system that PR should get caught even if I told him "go ahead" blindly. He is not QM, and that is a QM thing." At 3:42 PM: "I don't think canon should be granted anything special. I am showing you a liability I think the proposal I just made is designed to cover."

So a role's bounds must hold whatever is said in a chat, the Owner's own words there included. Today they hold only while each chat keeps to them & the Owner reads every pull request before he merges it.

## Purple Team note

What it would take, in four parts. The first two need no key, & are most of what is asked.

1. **An identity register.** Each chat that holds a role gets an identifier, as QM-0003, with its role, project, model & effort, its session link, the day it began & the identity it replaced. **A change of model is a new identity,** as the Owner held on 12/21, & WI-002's probation begins it.
2. **What each commit declares.** Every commit carries its session link & its model already, in its trailers. A check holds them to the register. A commit that names no identity, or a model its identity does not have, is flagged. A model knows which it is from its own instructions, so an honest one is never upgraded silently: its next commit says so.
3. **A key for each identity.** The chat makes an SSH signing key in its own workspace, & signs every commit with it. The private key never leaves that workspace, & never appears in a chat. The public key goes into an `allowed_signers` file, by a pull request the Owner merges, & a check verifies every commit against that file. GitHub's own *Verified* mark is not needed for it.
4. **The Owner is the root, & no chat is.** The `allowed_signers` file changes only with the Owner's own signature, from a key he keeps on a machine of his or a hardware key. A chat's workspace & conversation belong to whoever holds the claude.ai account, & a workspace's files last up to 30 days. So a key a chat holds cannot be the one that vouches for the others. **A keyholder chat in Town_Archive can be the clerk:** it drafts each change to the register & the file, retires keys, & sweeps the history for commits that are unsigned, or signed by a retired key. It vouches for nothing.
5. **A key signs only its role's files.** The register names, for each role, the paths it may change, as a `CODEOWNERS` file does. A commit outside them is flagged, whoever signed it. **A go-ahead given in a chat is not the Owner's signature:** only his own key lets a role reach past its files, for one commit. Parts 1, 2 & 5 catch it with no key at all, from what each commit declares; the keys make a declaration hard to forge.
6. **Nothing is granted in conversation.** A role is a row in the register, & a new role or a promotion is a new row the Owner signs. What a chat is promised or told grants it nothing, & no chat is given more than its role has.

## What it would catch

| Who | Caught? |
| :--- | :--- |
| Somebody who takes the repositories, & not claude.ai, & pushes as the Quality Manager | **Yes.** No key in the file signs their commits, & they cannot add one without the Owner's |
| A new chat that calls itself the Quality Manager | **Yes.** It has no Quality Manager's key |
| A chat whose model is changed | **Yes, by its declaration,** & not by its key, which stays in the workspace |
| Somebody who holds the claude.ai account | **Partly.** They can use a chat that holds a key, & cannot register a new identity without the Owner's |
| Somebody who holds the Owner's own key | No |
| A model that lies about which model it is | No |
| A chat that writes outside its role, on a go-ahead given in that chat | **Yes.** Its key may sign only its role's files |
| A chat promised a new role | **Only by a row the Owner signs.** Nothing said in a chat grants a role |

## What it costs

- A key lost with its workspace means a new identity, registered again.
- The Owner signs each change to the register on a machine he controls. GitHub's mobile app cannot sign.
- The check is a tool, registered & calibrated under SOP-007. It warns before it blocks.
- **A merge without reading still gets past it,** until the check is required on `main`. That is a repository setting, & the Owner's.

## Questions before it is SHAPED

1. Does the Owner keep a signing key of his own, & where?
2. Which repositories hold the register: Purple_Team alone, or Town_Archive too, where most commits are?
3. Are Inspectors & Testers, who live for one task, registered, or named only by their session links?

2026-12-26, recorded by the Quality Manager. **Parts 1, 2, 5 & 6 are drafted as rules, without keys,** in [SOP-009](../SOP/SOP-009_PRODUCT_TEAMS.md) *Who a chat is* & *What each role may change*, & in the [model & chair register](../REGISTERS/MODELS.md)'s chairs. Not in force until the Owner approves them, after the release cycle of December 2026. Parts 3 & 4, the keys, stay here.

2026-12-29, recorded by the Quality Manager. **Closed, by the Owner's word,** [MN-0025](../MEETINGS/MN-0025.md): the keys are dropped. Every chat acts on GitHub as the Owner, & can share whatever it holds with the others, so a key would show that it was used, & not who used it. He & the Quality Manager weighed it apart, & each found it would not stop what [CAPA-0006](../RECORDS/CAPA/CAPA-0006.md) is about, collusion & sandbagging among it. Parts 1, 2, 5 & 6 stay, as rules in SOP-009 & the register. Parts 3 & 4 are not built.
