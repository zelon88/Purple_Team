# SOP-008 Dependency Approval

**ID:** SOP-008
**Status:** EFFECTIVE
**Owner:** Justin Grimes (zelon88)
**Effective:** 2026-12-21, approved by the Owner

## Purpose

HonestRepair software runs other people's software on our users' machines. Each piece is looked at hard before a product may run it, what was found is written down, & the Owner says yes or no. This is ISO 9001 clause 8.4, externally provided products, & AS9100D clause 8.4.1.1, which asks for a defined approval process & one register that says what is approved, for what use & until when.

## Scope

Every dependency a product's manifest names, in `Resources/Engine/depends.php` or `Resources/Contract/depends.php`, whether it is installed, built, bundled or expected on the host.

## Three rules

1. **An approval covers a use, not a name.** It was given for one set of facts, run one way. Another product, another pipeline or another build is another use, & is not covered until somebody has looked.
2. **Nobody inspects their own audit.** The dependency approval chat audits. The Owner approves. The Quality Manager keeps the register & the tool. The Inspector holds each release to it.
3. **Each product ships its own copy.** The Engine reads the approvals on the user's server, so they travel with the product. No product ever fetches them, from here or from anywhere.

## Where it is

| What | Where | Who writes it |
| :--- | :--- | :--- |
| Each approval: its use, its facts, its scope & the audit's answers | [The dependency register](../REGISTERS/DEPENDENCIES/README.md), REG-005 | The dependency approval chat, by pull request |
| The copies a product ships | `Resources/Pipelines/<Name>/DEPENDENCY_APPROVALS.txt` & `Documentation/DEPENDENCY_APPROVALS.txt`, in the product | [`approval_check.py --fill`](../TOOLS/README.md#approval_checkpy), run by the product's chat. Nobody writes an approval in them by hand. |
| The manifest's facts in those copies | The same files | Canon's `hrconvert2-approvals.py --refresh`, run by the product's chat |
| What the Engine does with an approval that has lapsed | Canon's `Documentation/ABOUT_DEPENDENCIES.txt` | Canon |

## Adopting a dependency

*Adopting* means: we approve this dependency for use as it is. The dependency approval chat does steps 1 to 6.

**1. See whether we have reported a flaw in it that its maintainers have not published.** The list is in Town_Archive, `NOTES/HonestRepair/EMBARGOES_PRIVATE.md`. If it is there, the record says what we do about it, & leaves out what the flaw is, under [SOP-002](SOP-002_COORDINATED_DISCLOSURE.md) *Somebody else's software*. Nobody has to be asked.

**2. Answer every question.** Each is a line of the record, so the codes are fixed.

| | Question | Find out |
| :--- | :--- | :--- |
| 1a | Security design is amenable to ours | Does its idea of security suit ours? |
| 1b | Recent CVEs, issues or exploits | What is open against the version we want, on each platform we install on? What has its maker fixed since that version, & what has been reported broken in it? |
| 1c | Development activity & breakage risk | Is it maintained? How often will the features we need break? |
| 1d | What it needs to function | Network? Files? System calls? Which other programs does it run, & is each of them declared & approved? |
| 1e | Can it be sandboxed or isolated | Which profile holds it, & does the profile set RequireSandbox? |
| 1f | Security options & hardened configuration | What does a hardened setup look like, & is it ours? |
| 1g | Could another dependency do this better | More safely? More simply? |
| 1h | Origin & supply chain risk | Who makes it, & can we trust how it reaches us? |
| 1i | Dependency traps for existing installs | What does it do to a server that already runs us? |
| 2a | System package versus a source build | What does each give us? |
| 2b | Build flags, libraries & features | What do we turn on or leave out? |
| 2c | Minimum version & version edge cases | What is the oldest version that works, & the oldest that is safe? |
| 2d | Licensing implications of the build | Does any flag or library change the licence? |
| 3a | Distribution method | Bundled, system package or source build? |
| 3b | Download source used | The most official one, & only that. |
| 3c | How an installer obtains this version | By which command? |
| 3d | Inspection of any bundled binary or code | What was read, & what was it compared with? |
| 3e | Sanity check of the build system | Whose machine built it? |
| 3f | Build script provided | Which, & does it pin what it fetches? |

**3. Name what was read.** The audit gives the exact version it read on each reference platform, Ubuntu 24.04 & the base of HRConvert2's Docker image. The [supply chain report](#the-season) of an installation there says what that is. Ubuntu Pro is not assumed, so a flaw fixed only for its subscribers is an open flaw.

An approval says **"or later"** only where the distribution's own signed archive brings the later version. A build of ours, or anything we fetch from elsewhere, is approved by its pin alone. **What an administrator installs by hand, such as RAR, is approved from a floor:** nothing of ours installs or fetches it, so there is nothing to pin. The Owner settled this on 2026-12-21, & looks at it again once canon has answered [WO-0012](../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md), if there is a technical reason to. An approval given before then keeps its wording until its next audit. Three say more than this allows: NumPy 3.14, pip 3.14 & Python 3.14.

**Then run it, for what we run it for.** The audit takes the version a product builds or installs, by the product's own command, hands it each kind of file a pipeline does, & looks at what comes out. A file that holds several of something, such as a PDF of several pages, is one of them. Reading finds what others have reported, & running finds what it does for us. ImageMagick 7.1.2-36 was approved on its advisories & its licence, & read one page of any PDF ([NCR-0046](../RECORDS/NCR/NCR-0046.md)).

**4. Judge each use.** For every product & pipeline that will run it, answer these five from that product's own code, not from another's:

- Are its facts the ones being approved? `python3 TOOLS/approval_check.py <Product> <tree> --facts "<Dependency>" <profile>` prints them.
- Which sandbox profile holds it, & what happens where no sandbox can be built?
- Which account runs it, & which account builds the sandbox? Root building one changes what it holds back ([NCR-0035](../RECORDS/NCR/NCR-0035.md)).
- Whose files does it read: a stranger's upload, the server's own, or only ours?
- Is every condition of the approval true there?

**5. Write the approval** in the register, with its facts, a scope line for each product, & its answers. The register's README says what each standing means. Conditions name the approval they bind & the event that calls for a fresh audit.

**6. Open one pull request here.** Its description lists each approval by dependency & number, what is new in it, & every decision it leaves to the Owner, each with a recommendation. `python3 TOOLS/approval_check.py` passes first.

**7. The Owner's merge is the approval** of what the description lists, & of nothing else. If he answers a decision another way, the chat changes the pull request before he merges it. `Approved on` is the day of the merge, & the chat moves the date first if that day passes.

## Putting it in a product

An approval waits for no release of canon. Each product takes it in its own next version:

1. `hrconvert2-approvals.py --refresh` writes the manifest's facts, as before.
2. `python3 TOOLS/approval_check.py <Product> <tree> --fill`, from this repository, writes the approvals. It leaves a section as it is where the product's facts are not the ones approved, & says which fact.
3. The product's CHANGELOG names the approvals taken. The version is built, inspected & released like any other.

No release is made only to carry approvals, unless one would otherwise lapse in a product before its next version.

The checks run the same tool every week against each product's default branch, & the Inspector runs it on every release:

| It prints | It means |
| :--- | :--- |
| `OK` | The product ships the register's approval, & runs what was approved. |
| `BEHIND` | It ships an older approval that is still in date. Its next version takes the new one. |
| `OUTSIDE` | It ships an approval the register says does not cover it. There is an NCR. |
| `OPEN` | Not yet audited, here & in the register. |
| `FAIL` | Anything else. It says what. |

## When something changes

An approval holds for the facts it was given. Any of these ends it for that use, before the change ships: a new minimum or maximum version; a new way of building or fetching it, or a changed build script; a new program, package, source or licence; a move to the other half of the manifest; a changed sandbox profile; another account running it; another kind of file reaching it; a pipeline or a product using it for the first time.

Then either **audit it again**, which makes the next approval, or **judge that it still holds** & say why on the scope line. Both come by the same pull request, & the Owner's merge approves either. A Purpose reworded changes nothing.

## The season

Every approval expires on 1 January, with every calibration & every claim clearance. One given on or after 1 November runs to the 1 January after next, one given earlier runs to the next, & a final approval may end on an earlier one ([MN-0006](../MEETINGS/MN-0006.md)). The work is done in November & December. The register's own check names each approval that has 60 days or less to run.

**The season opens with the supply chain report.** `--setup --output-supply-chain`, run in an installation, writes a sheet of every dependency its manifest names, with the version the host really has. It is run on each reference platform, & kept as printed, in `REGISTERS/DEPENDENCIES/REPORTS/`, named for the application, the platform & the year. It is evidence of what the audit read, so nobody edits it. Its eight blank columns were the audit until 2026, & are left blank, because the register is the audit now.

HRConvert2 prints it, because its manifest names every dependency HRCloud3 & HRProtect run. The day a product declares one HRConvert2 does not, that product prints its own as well, until an application that carries them all exists ([ASP-0013](../ASPIRATIONS/ASP-0013_QC_APPLICATION.md)).

## Retiring & replacing

- **A condition that says "switch to something else" becomes a work order the day it is written** ([NCR-0016](../RECORDS/NCR/NCR-0016.md) item 9).
- **A last approval says so:** *Final approval. Not renewed after 01/01/2028.*
- **When a product stops running a dependency,** its line leaves the scope. When the last line is gone, the approval comes out of the file, its History line reads `RETIRED` with the date & the reason, & the file stays. A removed dependency is still history.

## Owning a dependency

*Owning* means: we fork it & carry it ourselves, because it is unmaintained, unreliable or safer that way. The research is the same. Its Status is `OWNED` & its Expires on is `NOT APPLICABLE, OWNED`. It is audited again whenever third party code comes back into it. A fork kept only until an upstream fix lands is [SOP-001](SOP-001_UPSTREAM_DEFECTS.md)'s, & expires like any other.

## Moving from the old way

- **It starts, for each product, with the first version begun after 2026-12-21.** HRProprietary v5.1.6 was built & inspected under the old way.
- **No approval was given, renewed or withdrawn by making the register.** Every text in it is one the Owner had approved, word for word.
- **`CARRIED` lines are debts.** Each is judged when its product's next version touches that pipeline, & all of them before 1 January 2028.
- **Canon's `ABOUT_DEPENDENCIES.txt` still holds the old steps,** until [WO-0012](../WORK_ORDERS/WO-0012_CANON_KIT_MATCHES_ITS_APPROVALS.md) points them here. Where the two differ, this one wins.
